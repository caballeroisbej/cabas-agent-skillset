"""Export the matched transfer tasks without exposing the scoring keys."""
import argparse
import json
from .build import LEGACY, read, reference


def prompts(condition):
    result = {}
    for name, row in read('evals/transfer.json').items():
        ref = row.get('old', row['ref']) if condition == 'v1' else row['ref']
        guide = ''
        if condition != 'none' and (condition != 'v1' or ref in LEGACY):
            entry, content = reference(ref, v1=condition == 'v1', revision=condition == 'revision')
            guide = entry if name == 'literal' else entry + '\n' + content
        result[name] = {'task': row['task'], 'guide': guide}
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('condition', choices=('none', 'v1', 'revision', 'current'))
    print(json.dumps(prompts(parser.parse_args().condition), ensure_ascii=False, indent=2))
