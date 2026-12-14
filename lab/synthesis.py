"""Only local vocabulary is eligible to become a draft. Evidence never supplies prose."""
from collections import defaultdict
from difflib import unified_diff
from hashlib import sha256
import re

from .build import REFS, reference

# Two cues within a short passage provide a lead for a falsifiable experiment.
# A lead is not an endorsement. Even a negation could match.
IDEAS = {
    'last-input': ('motion', r'\b(?:revers\w*|interrupt\w*)\b', r'last (?:click|input)|focus|cancel|trigger',
                   'Incluye una secuencia de tres cambios de dirección y comprueba que prevalezca la última orden.',
                   'Invierte la trayectoria dos veces antes de que termine la primera transición y revisa el foco.'),
    'regression': ('test', r'\bregression\b', r'contract|broken|input|reproduc|test case',
                   'Convierte la condición exacta del fallo documentado en una entrada mínima y añade un caso vecino válido.',
                   'La corrección debe resolver el ejemplo roto y preservar el resultado del caso vecino.'),
    'fixture': ('test', r'\bmock(?:s|ed|ing)?\b', r'fixture|assert|implementation|unit under test',
                'Comprueba que la expectativa se calcula por una vía distinta del doble de prueba.',
                'Sustituye el dato simulado por otro válido sin tocar la expectativa. El resultado debe poder contradecirla.'),
    'pinning': ('repo', r'\b(?:pinning|pinned|pin)\b', r'commit|github action|sha\b',
                'Para rotar una acción, verifica que el commit pertenezca al proyecto mantenedor y anota su etiqueta.',
                'Contrasta el SHA del workflow con la etiqueta publicada y repite el job en un entorno de prueba.'),
    'focus-return': ('motion', r'\bfocus\b', r'\b(?:escape|trigger|modal|dialog|return focus|restore focus)\b',
                     'Si desaparece el disparador al cerrar, dirige el foco a una acción vecina todavía válida.',
                     'Elimina la fila que abrió el diálogo. Al cerrarlo, Tab debe continuar dentro de la lista.'),
    'reduced': ('motion', r'reduced[ -]motion', r'animation|transition|transform|overshoot|decorative loops',
                'Con movimiento reducido, verifica también la ruta sin eventos de fin de transición.',
                'Abre y cierra con duración cero. Ningún control debe quedar bloqueado.'),
    'overflow': ('ui', r'truncat|overflow|\bwrap\b', r'\btext\b|long (?:name|word)|label',
                 'Si dos opciones comparten prefijo, conserva visible el fragmento que permite distinguirlas.',
                 'En ancho estrecho, selecciona con teclado dos nombres que solo difieran al final.'),
    'defaults': ('ui', r'\bexisting\b', r'components?\b|design token|color palette',
                 'Al extender un componente, compara el nuevo estado con el control equivalente ya publicado.',
                 'Revisa la misma acción en dos vistas tras cambiar de tema.'),
    'cadence': ('video', r'stagger', r'delay|timing|duration|timeline',
                'Cuando el número de elementos cambie, limita la duración de la secuencia y recalcula el desfase.',
                'Pasa de dos a doce elementos sin invadir la siguiente marca de audio.'),
    'clock': ('video', r'\bframes?\b|playhead', r'fps|duration|timeline',
              'En un bucle, revisa la unión entre el último cuadro y el primero sin duplicar la pausa.',
              'Concatena dos vueltas y comprueba el ritmo en la costura.'),
    'evidence': ('test', r'\btests?\b', r'public interface|implementation detail|observable behavior|test behavior',
                 'Comprueba que la prueba sigue pasando al cambiar una implementación interna equivalente.',
                 'Cambia el contenedor manteniendo el rol y el resultado. Luego rompe el resultado.'),
    'redaction': ('access', r'\blogs?\b', r'credentials?|secrets?|sensitive data|redact',
                  'Verifica que los fallos de diagnóstico tampoco vuelvan a registrar datos excluidos.',
                  'Con un marcador ficticio en un dato excluido, verifica su ausencia del registro de error.'),
    'isolate': ('repo', r'\bci\b|github actions', r'\bfail(?:ure|ed|ing)',
                'Antes de reintentar, conserva la identidad del primer intento para distinguir una intermitencia.',
                'Contrasta dos intentos del mismo SHA y documenta el primer punto de divergencia.'),
}


def digest(data):
    return sha256(data).hexdigest()


def patch(path, before, after):
    return ''.join(unified_diff(before.splitlines(True), after.splitlines(True),
                                fromfile='a/' + path, tofile='b/' + path))


def observe(body):
    text = body.decode('utf-8')
    if text.startswith('---\n') and '\n---\n' in text:
        end = text.index('\n---\n') + 5
        text = '\n' * text.count('\n', 0, end) + text[end:]
    if '\0' in text:
        raise ValueError('binary input')
    hits = {}
    for ident, (_, first, second, _, _) in IDEAS.items():
        if ident in ('overflow', 'defaults') and not re.search(
                r'\b(typography|layout|palette|responsive|visual design|viewport)\b', text, re.I):
            continue
        if ident == 'clock' and not re.search(r'\b(fps|playhead|audio|rendering)\b', text, re.I):
            continue
        if ident == 'redaction' and not re.search(r'redact|sanitize|sensitive|privacy', text, re.I):
            continue
        for match in re.finditer(first, text, re.I):
            start = max(0, match.start() - 150)
            end = match.end() + 150
            other = re.search(second, text[start:end], re.I)
            if other:
                a = min(match.start(), start + other.start())
                b = max(match.end(), start + other.end())
                hits[ident] = (text.count('\n', 0, a) + 1, text.count('\n', 0, b) + 1)
                break
    return hits


def synthesize(samples):
    """Corroborate across owners and distinct files, ignoring repeated content."""
    evidence = defaultdict(list)
    seen = set()
    for sample in samples:
        if sample['sha256'] in seen:
            continue
        seen.add(sample['sha256'])
        for idea, (start, end) in sample['hits'].items():
            evidence[idea].append((sample['repo'], sample['url'] + f'#L{start}-L{end}'))
    drafts = []
    for ident, links in sorted(evidence.items()):
        owners = {repo.split('/')[0].lower() for repo, _ in links}
        if len(owners) < 2:
            continue
        ref, _, _, sentence, test = IDEAS[ident]
        original = reference(ref)[1]
        if sentence in original:
            continue
        skill = 'caba-diseno' if ref in REFS[:3] else 'caba-repo'
        path = f'skills/{skill}/references/{ref}.md'
        proposed = original.rstrip() + ' ' + sentence + '\n'
        if len(proposed.encode()) <= 1100:
            drafts.append(dict(id=ident, module=ref, owners=len(owners), evidence=links,
                               rule=sentence, test=test, patch=patch(path, original, proposed)))
    return sorted(drafts, key=lambda d: (-d['owners'], d['id']))
