#!/usr/bin/env python3
"""Validate the distribution-only feed. Does not verify signatures or network assets."""
import json
import re
import sys
from pathlib import Path

ADDON_ID = 'news-optimizer@newsoptimizer.invalid'
RELEASE_ROOT = 'https://github.com/blindpeer/news-optimizer/releases/download/'


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON key: {key}')
        result[key] = value
    return result


def validate(data):
    if not isinstance(data, dict) or set(data) != {'addons'}:
        raise ValueError('expected addons object only')
    addons = data['addons']
    if not isinstance(addons, dict) or set(addons) != {ADDON_ID}:
        raise ValueError('unexpected add-on identity')
    addon = addons[ADDON_ID]
    if not isinstance(addon, dict) or set(addon) != {'updates'} or not isinstance(addon['updates'], list):
        raise ValueError('expected updates list')
    previous = None
    for entry in addon['updates']:
        if not isinstance(entry, dict) or set(entry) != {'version', 'update_link', 'update_hash'}:
            raise ValueError('unexpected update fields')
        version = entry['version']
        if not isinstance(version, str) or not re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)', version):
            raise ValueError('expected project numeric X.Y.Z version')
        parsed = tuple(map(int, version.split('.')))
        if previous is not None and parsed <= previous:
            raise ValueError('versions must be strictly ascending')
        previous = parsed
        if entry['update_link'] != f'{RELEASE_ROOT}v{version}/News-Optimizer.xpi':
            raise ValueError('asset URL does not match exact release version')
        digest = entry['update_hash']
        if not isinstance(digest, str) or not re.fullmatch(r'sha256:[0-9a-f]{64}', digest) or digest == 'sha256:' + '0'*64:
            raise ValueError('expected actual SHA256 syntax, not a placeholder')
    return len(addon['updates'])


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError('usage: check_feed.py updates.json')
        data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'), object_pairs_hook=unique_object)
        count = validate(data)
    except (OSError, ValueError, TypeError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 10
    print(f'PASS: {count} feed entries; schema only, signature and network NOT_RUN')
    return 0


if __name__ == '__main__':
    sys.exit(main())
