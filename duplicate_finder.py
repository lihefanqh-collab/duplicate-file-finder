"""Find duplicate files without deleting or modifying anything."""
import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import stat


def scan(root, min_size=1):
    root = Path(root)
    if not root.is_dir():
        raise ValueError('root must be a directory')
    sizes, errors, seen = defaultdict(list), [], set()
    def walk_error(error):
        errors.append(str(error))
    for directory, dirs, names in os.walk(root, followlinks=False, onerror=walk_error):
        dirs.sort()
        for name in sorted(names):
            p = Path(directory) / name
            try:
                s = p.lstat()
                if not stat.S_ISREG(s.st_mode) or s.st_size < min_size:
                    continue
                key = (s.st_dev, s.st_ino)
                if s.st_ino and key in seen:
                    continue
                if s.st_ino:
                    seen.add(key)
                sizes[s.st_size].append((p, s))
            except OSError as e:
                errors.append(str(e))
    groups = []
    for size, items in sorted(sizes.items()):
        if len(items) < 2:
            continue
        hashes = defaultdict(list)
        for p, original in items:
            try:
                h = hashlib.sha256()
                with p.open('rb') as f:
                    before = os.fstat(f.fileno())
                    for chunk in iter(lambda: f.read(1024 * 1024), b''):
                        h.update(chunk)
                    after = os.fstat(f.fileno())
                signature = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns)
                if signature(original) != signature(before) or signature(before) != signature(after):
                    errors.append(f'Changed during scan: {p}')
                    continue
                hashes[h.hexdigest()].append(str(p))
            except OSError as e:
                errors.append(str(e))
        for digest, paths in sorted(hashes.items()):
            if len(paths) > 1:
                groups.append({'sha256': digest, 'size': size, 'potential_savings': size * (len(paths)-1), 'paths': sorted(paths)})
    groups.sort(key=lambda g: (-g['potential_savings'], g['paths']))
    return {'groups': groups, 'potential_savings': sum(g['potential_savings'] for g in groups), 'errors': errors}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory', type=Path)
    p.add_argument('--min-size', type=int, default=1)
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if a.min_size < 0:
        p.error('--min-size must be nonnegative')
    try:
        report = scan(a.directory, a.min_size)
    except (OSError, ValueError) as e:
        p.exit(2, f'{e}\n')
    if a.json:
        print(json.dumps(report, indent=2, ensure_ascii=True))
    else:
        for group in report['groups']:
            print(f"\n{group['size']} bytes; potential savings {group['potential_savings']} bytes")
            for path in group['paths']:
                print('  ' + ascii(path))
        print(f"Potential savings: {report['potential_savings']} bytes")
        for error in report['errors']:
            print('Warning:', ascii(error))
    return 2 if report['errors'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
