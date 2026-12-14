#!/usr/bin/env python3
"""Search prompt-first materials; open full prompts and necessary images after selection."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = 'skills/script-visual-assets/references/material-library'
ACCEPTED = 'user_accepted_final_prompt'
PENDING = 'pending_user_trial'
CATEGORIES = ('covers', 'costumes', 'characters')
IMAGE_SUFFIXES = {'.webp', '.jpg', '.jpeg', '.png'}


def safe_file(root, path):
    root = Path(root).resolve()
    rel = Path(path)
    if rel.is_absolute() or '..' in rel.parts:
        raise ValueError('Unsafe material path: ' + path)
    result = (root / rel).resolve()
    if not result.is_relative_to(root) or not result.is_file() or result.is_symlink():
        raise ValueError('Unavailable material file: ' + path)
    return result


def load_indexes(root=ROOT, category=None):
    if category is not None and category not in CATEGORIES:
        raise ValueError('Unknown category')
    catalog = json.loads(safe_file(root, LIBRARY + '/index.json').read_text(encoding='utf-8'))
    indexes = []
    for item in catalog['categories']:
        if category is None or item['id'] == category:
            data = json.loads(safe_file(root, item['index_path']).read_text(encoding='utf-8'))
            if data['category'] != item['id']:
                raise ValueError('Category/index mismatch')
            indexes.append(data)
    return indexes


def search(question='', category=None, limit=5, include_pending=False, root=ROOT):
    if not 1 <= limit <= 10:
        raise ValueError('Limit must be 1..10')
    q = ''.join(question.casefold().split())
    matches, accepted_count, pending_count = [], 0, 0
    for index in load_indexes(root, category):
        accepted_count += len(index.get('entries', []))
        pending_count += len(index.get('pending_records', []))
        records = [(e, ACCEPTED) for e in index.get('entries', [])]
        if include_pending:
            records += [(e, PENDING) for e in index.get('pending_records', [])]
        for entry, expected_status in records:
            if entry.get('status') != expected_status:
                raise ValueError('Material status mismatch: ' + entry.get('id', ''))
            tags = [t for t in entry['tags'] if ''.join(t.casefold().split()) in q]
            exact = bool(q and any(q in ''.join(str(entry[k]).casefold().split()) for k in ('id', 'title')))
            if q and not tags and not exact:
                continue
            score = sum(len(t) for t in tags) + (100 if exact else 0)
            metadata = {k:entry[k] for k in ('id','title','category','status','summary','tags','prompt_path','prompt_sha256','card_path','prompt_provenance')}
            if entry.get('reference_images'):
                metadata['reference_images'] = entry['reference_images']
            matches.append((score, metadata))
    matches.sort(key=lambda value: (-value[0], value[1]['id']))
    return {'category':category, 'matches':[e for _,e in matches[:limit]], 'matched_total':len(matches),
            'accepted_count':accepted_count, 'pending_count':pending_count,
            'pending_included':include_pending, 'prompt_bodies_read':0,
            'note':'只返回短索引和已登记参考图元数据；待试作词不是已认可最终词。命中后再读所选完整词及必要图，不自动加载图片。'}


def validate_image(root, entry, image):
    """Check declared files and provenance, not aesthetic quality or model reproduction."""
    required = ('source', 'recognition_quote', 'purpose', 'why_needed')
    if any(not isinstance(image.get(k), str) or not image[k].strip() for k in required):
        raise ValueError('Reference image needs source, approval, purpose and necessity')
    path = image.get('path', '')
    # A reference stays beside this entry's prompt, including pending records.
    if not path.startswith(Path(entry['prompt_path']).parent.as_posix() + '/'):
        raise ValueError('Reference image must belong to its material entry')
    p = safe_file(root, path)
    if p.suffix.lower() not in IMAGE_SUFFIXES:
        raise ValueError('Unsupported reference image format')
    body = p.read_bytes()
    if not body or len(body) != image.get('bytes') or hashlib.sha256(body).hexdigest() != image.get('sha256'):
        raise ValueError('Reference image bytes/hash mismatch')
    signatures = {
        '.png': body.startswith(b'\x89PNG\r\n\x1a\n'),
        '.jpg': body.startswith(b'\xff\xd8\xff'),
        '.jpeg': body.startswith(b'\xff\xd8\xff'),
        '.webp': body.startswith(b'RIFF') and body[8:12] == b'WEBP',
    }
    if not signatures[p.suffix.lower()]:
        raise ValueError('Reference image signature/extension mismatch')
    if any(type(image.get(k)) is not int or image[k] <= 0 for k in ('width', 'height')):
        raise ValueError('Reference image needs recorded dimensions')
    return path, len(body)


def validate(root=ROOT):
    root = Path(root).resolve()
    catalog = json.loads(safe_file(root, LIBRARY + '/index.json').read_text(encoding='utf-8'))
    storage_mode = catalog.get('storage_mode', 'text_only')
    if storage_mode not in ('text_only', 'prompt_first_optional_reference'):
        raise ValueError('Unknown material storage mode')
    indexes = load_indexes(root)
    if {e['category'] for e in indexes} != set(CATEGORIES):
        raise ValueError('All three material categories are required')
    ids, hashes = set(), set()
    counts = {'accepted':0,'pending':0}
    images = {}
    for index in indexes:
        for key, status, count_key in [('entries',ACCEPTED,'accepted'),('pending_records',PENDING,'pending')]:
            for e in index.get(key, []):
                if e['id'] in ids or e['status'] != status or e['category'] != index['category']:
                    raise ValueError('Duplicate id or invalid status/category')
                ids.add(e['id'])
                if not e['title'] or not e['tags'] or not e['summary']:
                    raise ValueError('Missing material metadata')
                prompt = safe_file(root,e['prompt_path']).read_bytes()
                if not prompt.strip() or hashlib.sha256(prompt).hexdigest() != e['prompt_sha256']:
                    raise ValueError('Prompt content/hash mismatch')
                safe_file(root,e['card_path'])
                if not e.get('recognition',{}).get('quote'):
                    raise ValueError('Missing user feedback basis')
                if status == ACCEPTED:
                    if e['prompt_provenance'] not in ('user_submitted_final','user_confirmed_final'):
                        raise ValueError('Unconfirmed reconstruction cannot enter accepted prompts')
                    if e['prompt_sha256'] in hashes:
                        raise ValueError('Duplicate accepted prompt')
                    hashes.add(e['prompt_sha256'])
                    if not e['prompt_path'].startswith(LIBRARY+'/'):
                        raise ValueError('Accepted prompt must be archived inside the library')
                elif not e['prompt_path'].startswith('pending-review/'):
                    raise ValueError('Trial prompt must remain in staging')
                refs = e.get('reference_images', [])
                if not isinstance(refs, list):
                    raise ValueError('Reference images must be a list')
                if refs and storage_mode != 'prompt_first_optional_reference':
                    raise ValueError('Text-only material catalog cannot declare images')
                local_paths = set()
                for ref in refs:
                    path, size = validate_image(root, e, ref)
                    if path in local_paths:
                        raise ValueError('Duplicate image declaration in one entry')
                    local_paths.add(path)
                    images[path] = size
                counts[count_key] += 1
    for p in (root/LIBRARY).rglob('*'):
        if p.is_file() and p.suffix.lower() not in ('.json','.md','.txt'):
            if p.relative_to(root).as_posix() not in images:
                raise ValueError('Undeclared non-text material asset: ' + str(p))
    return {'result':'PASS','categories':len(indexes),**counts,'storage_mode':storage_mode,
            'reference_images':len(images),'reference_image_bytes':sum(images.values())}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('question',nargs='?',default='')
    parser.add_argument('--category',choices=CATEGORIES)
    parser.add_argument('--limit',type=int,default=5)
    parser.add_argument('--include-pending',action='store_true',help='Explicit trial lookup only; does not grant approval')
    parser.add_argument('--validate',action='store_true')
    args=parser.parse_args()
    result=validate() if args.validate else search(args.question,args.category,args.limit,args.include_pending)
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
