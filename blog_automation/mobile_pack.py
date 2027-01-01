"""폰으로 티스토리에 직접 올릴 때 쓰는 '복사 도우미' 페이지 만들기 — 2027-01-01 사용자 요청(PC를 못 쓸 때).

    python -m blog_automation.mobile_pack [slug ...] --out <파일.html>

slug를 안 주면 아직 업로드 안 된 새 글(시리즈 items, drafted)을 모은다. 없으면 빈 페이지.
본문은 PC 업로더와 같게: 맨 위 썸네일(저장소 주소 그림) + 원고 본문. 그림은 저장소 주소라 폰에서 따로 올릴 필요 없다.
폰에서 올린 뒤에는 office/uploaded.json에 기록해야 PC 오피스가 같은 글을 다시 올리지 않는다(채팅으로 알려 주면 Claude가 기록).
"""
import base64
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = 'https://raw.githubusercontent.com/leoleo0813/blog-automation/main/'


def front_matter(text):
    lines = text.splitlines()
    fm, i = {}, 1
    while i < len(lines) and lines[i].strip() != '---':
        m = re.match(r'^([A-Za-z_]+):\s?(.*)$', lines[i])
        if m and m.group(2) != '|':
            fm[m.group(1)] = m.group(2).strip()
        i += 1
    return fm, '\n'.join(lines[i + 1:]).strip()


def pending():
    d = json.loads((ROOT / 'stock_beginner_series.json').read_text(encoding='utf-8'))
    up = json.loads((ROOT / 'office' / 'uploaded.json').read_text(encoding='utf-8'))
    out = []
    for i in sorted(d['items'], key=lambda x: int(x.get('id', 0) or 0)):
        s = i.get('slug') or (Path(i['draft_path']).stem if i.get('draft_path') else None)
        if s and int(i.get('id', 0) or 0) >= 194 and i.get('status') == 'drafted' and i.get('gate_pass') and s not in up:
            out.append(s)
    return out, up


def post(slug, practice=False):
    p = ROOT / 'stock_drafts' / f'{slug}.md'
    if not p.exists():
        p = ROOT / 'stock_drafts' / '발행완료' / f'{slug}.md'
    fm, body = front_matter(p.read_text(encoding='utf-8'))
    title = fm.get('title', slug)
    thumb = ROOT / 'assets' / 'thumbnails' / f'{slug}.png'
    if thumb.exists():
        body = f'<p style="text-align:center;"><img src="{RAW}assets/thumbnails/{slug}.png" alt="{html.escape(title)}" style="max-width:100%;"></p>\n' + body
    body = re.sub(r'<p[^>]*>최종 검토일:[^<]*</p>\s*', '', body)   # 2027-01-01 사용자 요청: 최종 검토일 줄 빼기
    imgs = []   # 폰에서 저장해 티스토리에 직접 올릴 그림: 썸네일 + 본문 그림 + 쓰레드 카드
    if thumb.exists():
        imgs.append(('대표 이미지(썸네일)', 'assets/thumbnails/' + thumb.name, ''))
    for m in re.finditer(r'<img src="' + re.escape(RAW) + r'(assets/figures/[^"]+)"[^>]*alt="([^"]*)"', body):
        imgs.append((f'본문 그림 {len(imgs) + (0 if thumb.exists() else 1)}', m.group(1), m.group(2)))
    for c in sorted((ROOT / 'assets' / 'carousel').glob(f'{slug}-[0-9][0-9].png')):
        imgs.append((f'카드 {c.stem[-2:]}', 'assets/carousel/' + c.name, '쓰레드·SNS용'))
    images = [{'label': lb, 'url': RAW + rel, 'alt': alt, 'name': Path(rel).name,
               'data': 'data:image/png;base64,' + base64.b64encode((ROOT / rel).read_bytes()).decode()}
              for lb, rel, alt in imgs if (ROOT / rel).exists()]
    return {'slug': slug, 'title': title, 'body': body, 'tags': fm.get('tags', ''), 'images': images,
            'thumb': ('data:image/png;base64,' + base64.b64encode(thumb.read_bytes()).decode()) if thumb.exists() else '',
            'chars': len(re.sub(r'<[^>]+>', '', body)), 'practice': practice}


def build(posts):
    data = json.dumps(posts, ensure_ascii=False).replace('</', '<\\/')
    tpl = (Path(__file__).with_name('mobile_pack.html')).read_text(encoding='utf-8')
    return tpl.replace('/*DATA*/[]', data)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = Path(sys.argv[sys.argv.index('--out') + 1]) if '--out' in sys.argv else ROOT / 'office' / 'work' / 'mobile-upload.html'
    args = [a for a in args if a != str(out)]
    slugs, up = pending()
    practice = False
    if args:
        slugs = args
    # 새 글이 없으면 빈 페이지('올릴 글이 없어요'). 이미 발행한 글을 연습용으로 넣지 않는다(2027-01-01 중복 발행 사고).
    posts = [post(s, practice or s in up) for s in slugs]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(posts), encoding='utf-8')
    print(out, [p['slug'] for p in posts], '연습용' if practice else '')


if __name__ == '__main__':
    main()
