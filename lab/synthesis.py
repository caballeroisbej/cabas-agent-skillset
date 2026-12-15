"""Only local vocabulary is eligible to become a draft. Evidence never supplies prose."""
from collections import defaultdict
from difflib import unified_diff
from hashlib import sha256
import re

from .build import OWNERS, reference

# Two cues within a short passage provide a lead for a falsifiable experiment.
# A lead is not an endorsement. Even a negation could match.
IDEAS = {
    'alternatives': ('arte', r'\b(?:concepts|alternatives|directions)\b', r'layout|composition|hierarchy',
                     'Compara las siluetas al tamaño de una miniatura.',
                     'Oculta colores y rótulos. ¿Qué alternativa cambia dónde se empieza?'),
    'form-recovery': ('compra', r'\b(?:form|checkout|fields?)\b', r'validation|recovery|errors?|preserve',
                      'Comprueba que el foco llega al primer dato que se debe corregir.',
                      'Envía dos campos vacíos con teclado y corrige solo el primero.'),
    'cost': ('compra', r'\b(?:price|pricing|fees?)\b', r'cost|total|checkout|shipping',
             'Tras cambiar una opción, contrasta el total anterior con el nuevo.',
             'Modifica una cantidad y vuelve al resumen sin perder las demás selecciones.'),
    'brand': ('direccion', r'\bbrand\b', r'audience|brief|direction|voice',
              'Al cambiar el tono, prueba la voz también en un error.',
              'Compara el titular y una incidencia realista bajo la misma dirección.'),
    'action': ('controles', r'\bbuttons?\b', r'primary action|verb|submit|label',
               'Prueba el estado pendiente con una segunda pulsación rápida.',
               'Repite el gesto antes de la respuesta y comprueba que el efecto ocurra una sola vez.'),
    'crop': ('arte', r'\bcrop\w*\b', r'focal|subject|portrait|viewport',
             'Si el encuadre cambia, compara qué parte del sujeto queda bajo los controles.',
             'Revisa dos anchos opuestos con la misma imagen y ubica el detalle que explica la oferta.'),
    'labels': ('mapa', r'\blabels?\b', r'diagram|edges?|arrows?',
               'Cuando dos rutas comparten un tramo, coloca la condición junto a la bifurcación.',
               'Sigue ambas rutas en escala de grises y localiza la primera decisión que las separa.'),
    'preference': ('gusto', r'\bpreferences?\b', r'feedback|override|project.scope',
                   'Antes de recordar una excepción, contrástala con otra pieza donde no debería aplicarse.',
                   'Una petición de marca local no debe reemplazar el criterio general.'),
    'parity': ('cambio', r'\b(?:parity|migration)\b', r'contract|rollback|replay|compatib',
               'Comprueba si una salida nueva sigue siendo legible al volver a la versión anterior.',
               'Lee una muestra escrita por la nueva versión con el lector anterior en un entorno aislado.'),
    'origin': ('evidencia', r'\b(?:sources?|claims?)\b', r'original|corroborat|duplicate|independent',
               'Cuando cambie el autor aparente, sigue la cadena hasta el dato inicial.',
               'Dos boletines traducidos que citan el mismo estudio conservan una sola fuente primaria.'),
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


def normalized_text(body):
    return body.decode('utf-8-sig').replace('\r\n', '\n').replace('\r', '\n')


def observe(body):
    text = normalized_text(body)
    if text.startswith('---\n'):
        if '\n---\n' not in text:
            return {}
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
    passages = defaultdict(set)
    seen = set()
    for sample in samples:
        if sample['sha256'] in seen:
            continue
        seen.add(sample['sha256'])
        for idea, (start, end) in sample['hits'].items():
            key = sample.get('passages', {}).get(idea)
            if key and key in passages[idea]:
                continue
            if key:
                passages[idea].add(key)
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
        skill = OWNERS[ref]
        path = f'skills/{skill}/references/{ref}.md'
        proposed = original.rstrip() + ' ' + sentence + '\n'
        if len(proposed.encode()) <= 1100:
            drafts.append(dict(id=ident, module=ref, owners=len(owners), evidence=links,
                               rule=sentence, test=test, patch=patch(path, original, proposed)))
    return sorted(drafts, key=lambda d: (-d['owners'], d['id']))
