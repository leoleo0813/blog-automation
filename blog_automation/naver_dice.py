"""네이버 원고용 스타일 주사위 — 2026-12-02 사용자 요청 "네이버도 티스토리와 같은 로직으로 랜덤하게 글 디자인 변경".

네이버 스마트에디터는 붙여넣을 때 상자·테두리 CSS를 버리고 글자 색·굵기·크기·정렬·구분선·표·인용만 남긴다.
그래서 네이버 랜덤은 '붙여넣어도 남는 것'으로 모양을 바꾼다: 레이아웃 유형(글 순서), 소제목 표시·색·크기,
구분선 모양, 핵심 문장 모양, 목록 기호, 강조 색, 도입 정렬, 표 머리 색 + 그림 스킨(같은 글 티스토리 스킨과 다르게)
+ 영상 카드(공책) 색 조합.

    python -m blog_automation.naver_dice <slug>        # office/work/<slug>-naver-style.md + .json
    from blog_automation.naver_dice import load         # naver_html(..., style=load(slug))
"""
import json
import random
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'office' / 'work'
HIST = ROOT / 'office' / 'naver_style_history.json'

LAYOUTS = [
    ('요약 먼저', '첫 화면에 핵심 3줄 요약(목록) → 조건 → 계산 예시 → 신청 방법 → 주의 → 짧은 마무리'),
    ('묻고 답하기', '소제목을 전부 독자 질문으로(Q.), 각 소제목 아래 첫 문장이 답. 도입은 질문 2개.'),
    ('단계 따라가기', '1단계·2단계… 순서로 진행(준비물 → 단계별 → 결과 확인), 끝에 체크리스트'),
    ('사례로 풀기', '"만약 ~라면" 두 가지 경우 비교로 시작(가상 인물·A씨 표현 없이) → 규칙 정리 → 내 경우 고르기'),
    ('표 먼저', '도입 바로 뒤에 한눈에 보는 표 → 표의 줄마다 소제목으로 풀어 설명'),
    ('체크리스트형', '"이것만 확인하세요" 체크 항목 5~7개를 뼈대로, 항목마다 짧은 설명'),
    ('이야기형', '흔한 실수 하나로 시작하는 짧은 이야기 → 왜 그런지 → 제대로 하는 법 → 정리'),
]
HEAD = [   # (이름, 앞 표시, 색 후보에서 고름, 글자 크기)
    ('삼각형', '▶ ', 22), ('네모', '■ ', 22), ('체크', '✔ ', 22), ('괄호', '【{}】', 21), ('번호', '{n:02d}. ', 23), ('Q', 'Q. ', 22), ('없음', '', 24),
]
COLORS = [('초록', '#03a94f'), ('파랑', '#1c64d1'), ('주황', '#e8590c'), ('보라', '#7048e8'), ('먹색', '#343a40'), ('청록', '#0c8599'), ('빨강', '#c92a2a')]
SEP = [('선', '<hr>'), ('점', '<p style="text-align:center;color:#adb5bd">・ ・ ・</p>'), ('마름모', '<p style="text-align:center;color:{c}">◆ ◆ ◆</p>'),
       ('긴 줄', '<p style="text-align:center;color:#ced4da">────────────</p>'), ('없음', '')]
QUOTE = [('막대', '<p><b style="color:{c}">│ {t}</b></p>'), ('따옴표', '<p style="text-align:center;font-size:19px"><b style="color:{c}">❝ {t} ❞</b></p>'),
         ('굵은 줄', '<p style="color:{c}">━━━━━━━━━━</p><p><b>{t}</b></p><p style="color:{c}">━━━━━━━━━━</p>'),
         ('전구', '<p><b>💡 {t}</b></p>'), ('인용', '<blockquote><b>{t}</b></blockquote>')]
BULLET = [('점', '•'), ('체크', '✓'), ('화살표', '→'), ('동그라미 번호', '①'), ('대시', '–')]
SKINS = ['notebook', 'clean', 'card', 'editorial', 'blueprint']
CARD_PAL = ['공책', '모눈 파랑', '크라프트', '분홍 메모', '칠판']


def _hist():
    try:
        return json.loads(HIST.read_text(encoding='utf-8'))
    except Exception:
        return []


def _tistory_skin(slug):
    f = OUT / f'{slug}-style.md'
    if f.exists():
        m = re.search(r"fs\.skin\('([a-z]+)'", f.read_text(encoding='utf-8'))
        if m:
            return m.group(1)
    return ''


def roll(slug, seed=None):
    rnd = random.Random(seed if seed is not None else f'{slug}-naver-{datetime.now().isoformat()}')
    recent = _hist()[-3:]
    def pick(key, opts, name=lambda o: o[0]):
        used = [h.get(key) for h in recent]
        fresh = [o for o in opts if name(o) not in used] or opts
        return rnd.choice(fresh)
    t_skin = _tistory_skin(slug)
    st = {
        'layout': pick('layout', LAYOUTS),
        'head': pick('head', HEAD),
        'color': pick('color', COLORS),
        'sep': pick('sep', SEP),
        'quote': pick('quote', QUOTE),
        'bullet': pick('bullet', BULLET),
        'skin': pick('skin', [s for s in SKINS if s != t_skin], name=lambda o: o),
        'cards': pick('cards', CARD_PAL, name=lambda o: o),
        'intro_center': rnd.random() < .4,
        'em': rnd.choice(['color', 'bold']),
    }
    return st


def to_json(st):
    c = st['color'][1]
    return {'layout': st['layout'][0], 'head_name': st['head'][0], 'head_mark': st['head'][1], 'head_size': st['head'][2], 'color': c,
            'sep': st['sep'][1].replace('{c}', c), 'quote': st['quote'][1].replace('{c}', c), 'bullet': st['bullet'][1],
            'intro_center': st['intro_center'], 'em': st['em'], 'skin': st['skin'], 'cards': st['cards'],
            'quote_name': st['quote'][0], 'sep_name': st['sep'][0], 'bullet_name': st['bullet'][0], 'color_name': st['color'][0]}


def brief(slug, st):
    j = to_json(st)
    skin_code = ("from blog_automation import naver_style as ns\nns.set_palette('" + j['cards'] + "')\n"
                 "ns.figure('naver_packs/<slug>/<slug>-naver-1.png', 'bars', '제목', items=[...], source='자료: …')"
                 if j['skin'] == 'notebook' else
                 "from blog_automation import fig_skins as fs\nfrom pathlib import Path\nfs.FIG = Path('naver_packs/<slug>')   # 네이버 폴더로\n"
                 f"sk = fs.skin('{j['skin']}', accent='{j['color']}')\nsk.bars('<slug>-naver-1', '제목', '부제', [...], '자료: …')   # compare / steps")
    return f"""# {slug} 네이버 원고 설계서 (네이버 주사위)

네이버 원고는 티스토리와 **순서·문장·모양이 달라야** 한다. 아래 레이아웃 순서로 블록을 짜고,
`naver_pack.naver_html(title, blocks, out, tags, style=naver_dice.load('{slug}'))`로 만든다(소제목·구분선·핵심 문장·목록·강조 모양이 자동 적용).

| 항목 | 이번 선택 |
|---|---|
| **레이아웃** | **{j['layout']}** — {st['layout'][1]} |
| 소제목 표시 | {j['head_name']} ({j['head_mark'] or '표시 없음'}), {j['head_size']}px, 색 {j['color_name']} {j['color']} |
| 구분선 | {j['sep_name']} (소제목 앞마다) |
| 핵심 문장('q' 블록) | {j['quote_name']} |
| 목록 기호 | {j['bullet_name']} {j['bullet']} |
| 강조(<b>) | {'주색 굵게' if j['em'] == 'color' else '굵게만'} |
| 도입 정렬 | {'가운데' if j['intro_center'] else '왼쪽'} |
| **그림 스킨** | **{j['skin']}** (같은 글 티스토리 스킨과 다름) |
| 영상 카드 색 | {j['cards']} (naver_style.set_palette) |

## 그림 만드는 법
```python
{skin_code}
```
영상 카드: `ns.set_palette('{j['cards']}'); ns.make_cards(...)` → `naver_pack.make_video(..., card_dir=..., bg=ns.PAPER)`
"""


def load(slug):
    f = OUT / f'{slug}-naver-style.json'
    return json.loads(f.read_text(encoding='utf-8')) if f.exists() else None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    slug = sys.argv[1]
    st = roll(slug)
    text = brief(slug, st)
    if '--show' in sys.argv:
        print(text)
        return
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f'{slug}-naver-style.md').write_text(text, encoding='utf-8')
    (OUT / f'{slug}-naver-style.json').write_text(json.dumps(to_json(st), ensure_ascii=False, indent=1), encoding='utf-8')
    h = _hist()
    h.append({'slug': slug, 'at': datetime.now().isoformat(timespec='minutes'), 'layout': st['layout'][0], 'head': st['head'][0],
              'color': st['color'][0], 'sep': st['sep'][0], 'quote': st['quote'][0], 'bullet': st['bullet'][0], 'skin': st['skin'], 'cards': st['cards']})
    HIST.write_text(json.dumps(h[-30:], ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
