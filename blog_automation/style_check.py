"""스타일 검사 — 2026-11-30 "계속 같은 형식으로 발행된다" 대책.

    python -m blog_automation.style_check stock_drafts/<slug>.md

1) 설계서(office/work/<slug>-style.md 또는 office/style_history.json)의 레이아웃 부품 표시(class="ly-…")가 본문에 있는지
2) 직전 3편과 '뼈대'가 얼마나 겹치는지(소제목 번호·질문 비율, FAQ 소제목, 목차, 접기, 2단·격자, 말풍선, 표 수, 인용문…)
   겹침 0.7 이상이면 FAIL — 다시 쓴다.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def body_of(path):
    t = Path(path).read_text(encoding='utf-8')
    return t.split('---', 2)[-1] if t.startswith('---') else t


def features(html):
    h2 = re.findall(r'<h2[^>]*>(.*?)</h2>', html, re.S)
    h2 = [re.sub(r'<[^>]+>', '', h).strip() for h in h2]
    f = set()
    if h2:
        num = sum(1 for h in h2 if re.match(r'^\d+[.)]', h)) / len(h2)
        q = sum(1 for h in h2 if h.endswith('?') or h.endswith('요?')) / len(h2)
        f.add('h2:numbered' if num > .5 else 'h2:plain')
        f.add('h2:mostly-question' if q > .7 else ('h2:mixed' if q > .3 else 'h2:mostly-keyword'))
        f.add(f'h2:count-{min(len(h2), 9) // 3}')
    if any('자주 묻는' in h or h.startswith('FAQ') for h in h2):
        f.add('faq-section')
    if any(h == '목차' for h in h2) or 'href="#' in html:
        f.add('toc')
    for key, pat in [('details', '<details'), ('flex', 'display:flex'), ('grid', 'display:grid'), ('blockquote', '<blockquote'),
                     ('chat', 'border-radius:16px 16px'), ('dashed', 'dashed'), ('caption', '<caption'), ('timeline', 'border-left:3px solid')]:
        if pat in html:
            f.add(key)
    m = re.findall(r'class="(ly-[a-z]+)"', html)
    f.update('layout:' + x for x in set(m))
    nt = html.count('<table')
    f.add('tables:0' if nt == 0 else ('tables:1' if nt == 1 else 'tables:2+'))
    first = re.search(r'<(h2|div|table|blockquote|p|figure)[ >]', html)
    if first:
        f.add('first:' + first.group(1))
    return f


def jaccard(a, b):
    return len(a & b) / max(len(a | b), 1)


def draft_path(slug):
    for d in ('stock_drafts', 'stock_drafts/발행완료'):
        p = ROOT / d / f'{slug}.md'
        if p.exists():
            return p
    return None


def main():
    path = Path(sys.argv[1])
    slug = path.stem
    html = body_of(path)
    fails, notes = [], []
    # 1) 레이아웃 표시
    want = None
    sf = ROOT / 'office' / 'work' / f'{slug}-style.md'
    if sf.exists():
        m = re.search(r'class="(ly-[a-z]+)"', sf.read_text(encoding='utf-8'))
        want = m.group(1) if m else None
    if want and f'class="{want}"' not in html:
        fails.append(f'설계서의 레이아웃 부품({want})이 본문에 없음 — 설계서의 부품 HTML을 그대로 넣을 것')
    # 2) 직전 3편과 비교
    items = json.loads((ROOT / 'stock_beginner_series.json').read_text(encoding='utf-8'))['items']
    prev = [i['slug'] for i in items if i.get('made_at') and i.get('slug') and i['slug'] != slug][-3:]
    me = features(html)
    for ps in prev:
        p = draft_path(ps)
        if not p:
            continue
        sim = jaccard(me, features(body_of(p)))
        notes.append(f'{ps}: 겹침 {sim:.2f}')
        if sim >= 0.7:
            fails.append(f'직전 글 {ps}와 뼈대가 {sim:.0%} 같음 — 레이아웃 부품·소제목 모양·FAQ 위치를 설계서대로 바꿀 것')
    print(f'== {path}: {"FAIL" if fails else "OK"}  특징 {sorted(me)}')
    for n in notes:
        print('  ', n)
    for f in fails:
        print('  FAIL', f)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
