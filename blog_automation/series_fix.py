"""시리즈 JSON(stock_beginner_series.json) 자동 정리 — 2026-12-28.

제작 단계에서 새 글 항목이 가끔 잘못 들어간다(slug 칸 빠짐, items 대신 pending_corrections에 넣음, id 중복).
그러면 업로더가 "올릴 초안이 없어요"로 건너뛴다. 제작이 끝날 때마다 오피스가 이걸 돌려 바로잡는다.

    python -m blog_automation.series_fix        # 고칠 것이 있으면 고치고 무엇을 고쳤는지 출력
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES = ROOT / 'stock_beginner_series.json'


def _title(draft):
    try:
        m = re.search(r'^title:\s*(.+)$', (ROOT / draft).read_text(encoding='utf-8'), re.M)
        return m.group(1).strip().strip('"\'') if m else ''
    except OSError:
        return ''


def fix(write=True):
    text = SERIES.read_text(encoding='utf-8')
    d = json.loads(text)
    items = d.setdefault('items', [])
    notes = []
    # 1) items가 아닌 목록에 들어간 새 글 항목(drafted + draft_path)을 items로 옮긴다
    for key, val in list(d.items()):
        if key == 'items' or not isinstance(val, list):
            continue
        keep = []
        for it in val:
            if isinstance(it, dict) and it.get('draft_path') and it.get('status') == 'drafted' and 'id' in it:
                items.append(it)
                notes.append(f'{key} → items: {it.get("draft_path")}')
            else:
                keep.append(it)
        d[key] = keep
    # 2) slug·title 빠진 것 채우기, id 숫자로, 중복 id는 새 번호
    seen = set()
    nums = [int(i['id']) for i in items if str(i.get('id', '')).isdigit()]
    nxt = max(nums or [0]) + 1
    for it in items:
        if not it.get('slug') and it.get('draft_path'):
            it['slug'] = Path(it['draft_path']).stem
            notes.append(f'slug 채움: {it["slug"]}')
        if not it.get('title') and it.get('draft_path'):
            t = _title(it['draft_path'])
            if t:
                it['title'] = t
                notes.append(f'title 채움: {it.get("slug")}')
        if it.get('status') == 'drafted' and isinstance(it.get('gate_pass'), str):
            it['gate_pass'] = it['gate_pass'].lower() == 'true'
        if str(it.get('id', '')).isdigit():
            n = int(it['id'])
            if n in seen:
                it['id'] = n = nxt
                nxt += 1
                notes.append(f'id 중복 → {n}: {it.get("slug")}')
            elif it.get('status') == 'drafted' and isinstance(it['id'], str):
                it['id'] = n
            seen.add(n)
    if notes and write:
        indent = 1 if '\n "' in text[:300] else 2
        SERIES.write_text(json.dumps(d, ensure_ascii=False, indent=indent) + '\n', encoding='utf-8')
    return notes


if __name__ == '__main__':
    out = fix()
    print('\n'.join(out) if out else '고칠 것 없음')
