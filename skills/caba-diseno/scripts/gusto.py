"""Preferencias de esta copia. Solo texto, sin historial ni conexiones."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import tempfile

BASE = Path(__file__).resolve().parents[1] / 'references'
FIELDS = ('señal', 'ajuste', 'excepción')
LIMIT = 6


def validate(data):
    if (not isinstance(data, dict) or set(data) != {'aprender', 'criterios'}
            or type(data['aprender']) is not bool or not isinstance(data['criterios'], dict)):
        raise ValueError('Formato desconocido')
    if len(data['criterios']) > LIMIT:
        raise ValueError('Seis criterios como máximo. Consolida o retira uno primero.')
    if len(json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode()) > 1400:
        raise ValueError('Perfil extenso. Resume o consolida antes de añadir otro criterio.')
    for key, rule in data['criterios'].items():
        if not re.fullmatch('[a-z][a-z0-9-]{0,31}', key):
            raise ValueError('Clave inválida. Usa letras minúsculas sin acento, números y guiones.')
        if not isinstance(rule, dict) or set(rule) != set(FIELDS):
            raise ValueError('Se necesitan señal, ajuste y excepción')
        for value in rule.values():
            if (not isinstance(value, str) or not value.strip() or len(value) > 100
                    or not value.isprintable() or '://' in value):
                raise ValueError('Usa texto simple sin enlaces, entre 1 y 100 caracteres por campo.')


def update(args):
    path = BASE / 'gusto.local.json'
    if BASE.is_symlink() or path.is_symlink():
        raise ValueError('Se rechazan enlaces en el almacén')
    data = {'aprender': False, 'criterios': {}}
    if path.exists():
        if not path.is_file() or path.stat().st_size > 12_000:
            raise ValueError('Archivo inesperado')
        data = json.loads(path.read_text(encoding='utf-8'))
    validate(data)
    if args.action == 'poner':
        data['criterios'][args.clave] = dict(zip(FIELDS, args.valores))
    elif args.action == 'quitar':
        if args.clave not in data['criterios']:
            raise ValueError('No existe esa clave')
        del data['criterios'][args.clave]
    elif args.action == 'aprender':
        data['aprender'] = args.modo == 'si'
    validate(data)
    text = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if args.action != 'ver':
        with tempfile.NamedTemporaryFile('w', dir=BASE, prefix='.gusto-', delete=False, encoding='utf-8') as tmp:
            temp = Path(tmp.name)
            try:
                tmp.write(text)
                tmp.flush()
                os.replace(temp, path)
            finally:
                temp.unlink(missing_ok=True)
    if args.action == 'ver':
        return json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n'
    return 'Guardado.\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        'poner CLAVE SEÑAL AJUSTE EXCEPCIÓN · quitar CLAVE · aprender si|no · ver'))
    commands = parser.add_subparsers(dest='action', required=True)
    commands.add_parser('ver', help='Mostrar criterios')
    commands.add_parser('aprender', help='Recordar críticas directas en futuras revisiones').add_argument('modo', choices=('si', 'no'))
    put = commands.add_parser('poner', help='Añadir o corregir un criterio')
    put.add_argument('clave')
    put.add_argument('valores', nargs=3, metavar='TEXTO')
    commands.add_parser('quitar', help='Olvidar una clave').add_argument('clave')
    args = parser.parse_args()
    try:
        with open(__file__, 'rb') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            print(update(args), end='')
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
