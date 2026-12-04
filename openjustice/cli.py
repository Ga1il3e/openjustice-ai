import argparse
import json
from pathlib import Path
from .core import verify

def main():
    parser = argparse.ArgumentParser(description='Check supplied legal citation evidence')
    parser.add_argument('document', type=Path)
    args = parser.parse_args()
    try:
        result = verify(json.loads(args.document.read_text(encoding='utf-8')))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        parser.exit(2, f'Invalid input: {exc}\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['status'] == 'review_required' else 1

if __name__ == '__main__':
    raise SystemExit(main())
