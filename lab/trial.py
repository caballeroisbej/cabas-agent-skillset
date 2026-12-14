"""Export reproducible prompts for fresh sessions. Never calls an LLM."""
import argparse
import json

from .build import read, reference


def prompts(condition, followup=False):
    cases = read('evals/followup.json')['cases'] if followup else read('evals/cases.json')
    items = {}
    for name, task in cases.items():
        guidance = ''
        if condition != 'none':
            if name == 'control':
                guidance = reference('ui', pilot=condition != 'current')[0]
            else:
                entry, guide = reference(name, pilot=condition not in ('current', 'v1'), v1=condition == 'v1')
                parts = guide.strip().split('\n\n')
                if condition.startswith('omit-'):
                    parts.pop(int(condition[-1]))
                guidance = entry + '\n' + '\n\n'.join(parts)
        items[name] = {'task': task, 'guide': guidance}
    return items


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('condition', choices=['none', 'pilot', 'v1', 'current', 'omit-1', 'omit-2'])
    parser.add_argument('--followup', action='store_true')
    args = parser.parse_args()
    print(json.dumps(prompts(args.condition, args.followup), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
