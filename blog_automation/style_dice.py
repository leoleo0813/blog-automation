"""글마다 구조·양식·글씨체를 무작위로 바꾸는 '스타일 주사위' — 2026-11-25 사용자 요청
"계속 똑같은 양식과 폼으로 제작된다. AI티가 난다. 랜덤 시스템으로 본문 글의 구조, 양식, 글씨체 등 변경".

    python -m blog_automation.style_dice <slug>          # office/work/<slug>-style.md 에 이번 글 설계서를 쓴다
    python -m blog_automation.style_dice <slug> --show   # 화면에만 보여 주기

규칙(lint)은 그대로 지킨다: 질문형 소제목 2개 이상, 소제목 바로 아래 결론 <p>, 정의 문장, 3,500자 이상,
'함께 보면 좋은 글'. 그 안에서 순서·도입·상자 모양·소제목 모양·마무리·글꼴·색·그림 종류를 고른다.
직전 3편과 같은 조합은 피한다(office/style_history.json, 여러 PC 공통).
"""
import json
import random
import sys
from datetime import datetime
from pathlib import Path

try:
    from blog_automation.scene_art import SCENES as _SCENES
except Exception:   # 그림 부품을 못 읽어도 설계서는 만든다
    _SCENES = {}

ROOT = Path(__file__).resolve().parent.parent
HIST = ROOT / 'office' / 'style_history.json'
OUT = ROOT / 'office' / 'work'

# 글 전체 모양을 바꾸는 '레이아웃 유형'. 각 유형은 꼭 들어가야 하는 부품(HTML)과 표시(marker)가 있다 → style_check가 검사.
LAYOUTS = {
    '매거진형': {
        'how': '맨 위에 핵심 숫자 카드 3칸 → 큰 인용문 1개 → 소제목마다 얇은 줄로 구분 → 긴 설명·FAQ는 접기(<details>).',
        'marker': 'ly-magazine',
        'parts': ['<div class="ly-magazine" style="display:flex;flex-wrap:wrap;gap:10px;margin:18px 0;">'
                  '<div style="flex:1 1 150px;border:1px solid {c1};border-radius:12px;padding:12px 14px;"><div style="font-size:13px;color:#666;">항목</div>'
                  '<div style="font-size:26px;font-weight:700;color:{h2};">숫자</div></div> …(3칸)</div>',
                  '<blockquote style="border:0;margin:22px 0;padding:0 8px;font-size:21px;font-weight:700;color:{h2};text-align:center;">“핵심 한 문장”</blockquote>',
                  '<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">질문 또는 더 보기</summary><p>내용</p></details>'],
        'faq': '<details> 접기 안에 넣는다',
    },
    '대화형': {
        'how': '본문 대부분을 묻고 답하는 말풍선으로. 질문 말풍선(왼쪽·회색)과 답 말풍선(오른쪽·주색). 소제목은 질문형. 별도 FAQ 섹션 없이 대화 속에 녹인다.',
        'marker': 'ly-chat',
        'parts': ['<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 질문</p>'
                  '<p style="background:{bg};border:1px solid {c1};border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">답</p></div>'],
        'faq': '대화 안에 녹인다(별도 FAQ 소제목 없음)',
    },
    '가이드북형': {
        'how': 'STEP 카드로 진행. 카드 위에 "STEP 1/4" 진행 표시, 카드 안에 체크 항목. 마지막에 전체 체크리스트.',
        'marker': 'ly-guide',
        'parts': ['<div class="ly-guide" style="border:2px solid {c1};border-radius:14px;margin:18px 0;overflow:hidden;">'
                  '<div style="background:{c1};color:#fff;font-weight:700;padding:8px 14px;">STEP 1/4 · 제목</div>'
                  '<div style="padding:12px 16px;"><p>설명</p><p>☑ 확인할 것</p></div></div>'],
        'faq': '맨 끝에 짧게(3개)',
    },
    '리포트형': {
        'how': '처음에 비교표 → 2단 카드(좋은 점 / 주의할 점) → "결론" 상자 → 기준일 배지. 담백한 보고서 말투.',
        'marker': 'ly-report',
        'parts': ['<p class="ly-report" style="display:inline-block;background:{bg};color:{h2};font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;">기준일 2026-00-00 · 출처 기관</p>',
                  '<div style="display:flex;flex-wrap:wrap;gap:12px;margin:16px 0;"><div style="flex:1 1 220px;border-top:4px solid #2b8a3e;padding:10px 12px;background:#f4faf5;"><b>좋은 점</b>…</div>'
                  '<div style="flex:1 1 220px;border-top:4px solid #e8590c;padding:10px 12px;background:#fff6ef;"><b>주의할 점</b>…</div></div>',
                  '<div style="border:2px solid {h2};padding:12px 16px;margin:18px 0;"><b>결론</b> …</div>'],
        'faq': '결론 상자 다음에',
    },
    '스토리형': {
        'how': '"만약 이런 경우라면" 상황 카드(가상 인물·이름 없이) → 시간 순서 타임라인 → 영수증 모양 계산표 → 배운 점 상자.',
        'marker': 'ly-story',
        'parts': ['<div class="ly-story" style="display:flex;gap:12px;align-items:center;background:{bg};border-radius:12px;padding:12px 14px;margin:16px 0;">'
                  '<div style="font-size:34px;">🧑‍💼</div><div><b>만약 이런 경우라면</b><br>상황 한 줄(예: 지난해 월세 60만원을 냈는데 간소화에 안 보여요)</div></div>',
                  '<div style="border-left:3px solid {c1};padding-left:14px;margin:16px 0;"><p><b>1월</b> …</p><p><b>3월</b> …</p></div>',
                  '<div style="border:1px dashed #999;font-family:monospace;padding:12px 16px;max-width:420px;margin:16px auto;">항목 ……… 금액<br>합계 ……… 금액</div>'],
        'faq': '맨 끝에(4개)',
    },
    '카드뉴스형': {
        'how': '앞부분을 번호 카드 6~8장으로 요약(카드마다 큰 번호 + 2~3줄). 그 뒤에 자세한 설명 소제목들.',
        'marker': 'ly-cards',
        'parts': ['<div class="ly-cards" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:18px 0;">'
                  '<div style="border:1px solid {c1};border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:{c1};">01</div><p style="margin:4px 0;">2~3줄</p></div> …</div>'],
        'faq': '끝에',
    },
    '한눈요약형': {
        'how': '맨 위에 "한눈에 보기" 표 하나로 조건·금액·기한을 모두 → 아래는 소제목마다 짧게, 긴 설명은 <details> 접기.',
        'marker': 'ly-oneview',
        'parts': ['<table class="ly-oneview" style="width:100%;border-collapse:collapse;margin:16px 0;"><caption style="text-align:left;font-weight:700;color:{h2};padding:6px 0;">한눈에 보기</caption>'
                  '<tr><th style="background:{bg};border:1px solid #ddd;padding:8px;">항목</th><td style="border:1px solid #ddd;padding:8px;">내용</td></tr></table>',
                  '<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">자세히 보기</summary><p>내용</p></details>'],
        'faq': '끝에(<details> 접기)',
    },
}

DICE = {
    'layout': [(k, v['how']) for k, v in LAYOUTS.items()],
    'skin': [('clean', '흰 바탕·가로 막대'), ('card', '파스텔 카드·큰 숫자 타일'), ('editorial', '종이·명조·롤리팝 차트'),
             ('blueprint', '어두운 모눈·빗금 막대')],   # pop(예전 모양)은 '늘 같은 그림' 원인이라 뺀다
    'toc': [('목차 있음', 'toc'), ('목차 없음', '')],
    # 2026-12-18 사용자 요청 "일러스트 적용된 썸네일로 반영" — 효과 비교를 위해 일러스트/글자 썸네일을 번갈아(roll에서 직전 글과 반대로)
    'thumb': [('일러스트', '오른쪽에 주제 장면 그림(사람·건물·배경) + 왼쪽 제목'), ('글자', '큰 제목 + 형광 밑줄 + 메모 배지(그림 없음)')],
    'related': [('카드형', '관련 글 2~3개를 테두리 카드로'), ('목록형', '관련 글을 짧은 목록으로'), ('문장형', '본문 끝 문단 속에 자연스러운 링크로')],
    'intro': [
        ('질문형', '독자가 지금 궁금해할 질문 2개로 시작하고, 3줄 안에 답(핵심 숫자)을 준다.'),
        ('사례형', '"만약 월급 300만원에 중간에 퇴사했다면…"처럼 구체적인 상황 가정으로 시작한다(A씨·가상 인물 표현 금지).'),
        ('숫자형', '첫 문장을 핵심 숫자 하나로 시작한다(예: "1,000만원까지 17%"). 다음 문장에서 그 숫자의 뜻을 푼다.'),
        ('실수형', '"많이들 여기서 손해를 봐요"처럼 흔한 실수 하나로 시작해 이 글로 피하는 법을 약속한다.'),
        ('대화형', '짧은 문답 2~3줄(Q/A 또는 따옴표 대화)로 시작한다.'),
    ],
    'flow': [
        ('결론 먼저', '핵심 요약 → 조건 → 계산 → 신청·방법 → 실수 → Q&A'),
        ('단계 따라가기', '준비물 → 1단계 → 2단계 → 3단계 → 결과 확인 → 실수 → Q&A'),
        ('비교 중심', '두세 가지 경우 비교표 → 경우별 설명 → 내 경우 고르기 → 실수 → Q&A'),
        ('질문 사다리', '질문형 소제목 5~6개를 쉬운 질문에서 어려운 질문 순으로 이어 간다(각 소제목 아래 바로 답)'),
        ('사례 3개', '서로 다른 세 사람의 사례를 계산해 보며 규칙을 설명 → 정리표 → 실수 → Q&A'),
    ],
    'heading': [
        ('질문 위주', '소제목 대부분 질문형(예: "얼마 받나요?").'),
        ('번호+질문', '"1. 누가 받나요?"처럼 번호를 붙인 질문형과 번호 붙인 설명형을 섞는다(질문형 2개 이상).'),
        ('키워드+질문', '짧은 키워드형 소제목(예: "신청 기간")과 질문형을 번갈아 쓴다(질문형 2개 이상).'),
    ],
    'box': [
        ('왼쪽 줄 상자', '<div style="border-left:5px solid {c1};background:{bg};padding:12px 16px;margin:16px 0;">'),
        ('둥근 상자', '<div style="border:2px solid {c1};border-radius:14px;padding:14px 18px;margin:16px 0;">'),
        ('점선 메모', '<div style="border:2px dashed {c1};background:{bg};padding:12px 16px;margin:16px 0;">'),
        ('제목 띠 상자', '<div style="border:1px solid {c1};margin:16px 0;"><div style="background:{c1};color:#fff;font-weight:700;padding:6px 14px;">제목</div><div style="padding:12px 16px;">내용</div></div>'),
        ('그림자 카드', '<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;">'),
    ],
    'palette': [
        ('바다', {'c1': '#1f6feb', 'bg': '#eef5ff', 'mark': '#fff3a3', 'h2': '#163d7a'}),
        ('숲', {'c1': '#1e8a5a', 'bg': '#ecf8f1', 'mark': '#fff1a8', 'h2': '#145c3c'}),
        ('노을', {'c1': '#e0662f', 'bg': '#fff2ea', 'mark': '#ffe58a', 'h2': '#8a3412'}),
        ('보라', {'c1': '#7b4bc4', 'bg': '#f4eefc', 'mark': '#fff3a3', 'h2': '#4b2a80'}),
        ('먹색', {'c1': '#3b4250', 'bg': '#f2f3f5', 'mark': '#ffe9a6', 'h2': '#20242c'}),
    ],
    # 티스토리 에디터 글꼴 메뉴에 있는 글꼴(블로그에서 불러옴). 본문 전체가 아니라 소제목·상자 제목에만 쓴다.
    'font': [
        ('기본(스킨 글꼴)', ''),
        ('나눔고딕', "'Nanum Gothic', sans-serif"),
        ('나눔명조', "'Nanum Myeongjo', serif"),
        ('본고딕', "'Noto Sans KR', sans-serif"),
        ('본명조', "'Noto Serif KR', serif"),
    ],
    'list_style': [
        ('표 위주', '숫자 비교는 표로, 절차는 번호 목록으로.'),
        ('목록 위주', '표는 1개만, 나머지는 짧은 글머리표 목록으로.'),
        ('문단 위주', '표 1개 + 문단 설명 위주(문단은 2~3문장으로 짧게).'),
    ],
    'ending': [
        ('체크리스트', '마지막에 "오늘 할 일" 체크리스트 4~5개.'),
        ('한 줄 정리', '소제목별 한 줄 정리 목록.'),
        ('요약표', '조건·금액·기한을 한 표로 정리.'),
        ('다음 단계', '"이 글 다음에 할 일" 3단계와 관련 글 안내.'),
    ],
    'qa': [3, 4, 5, 6],
    'figures': [
        ('막대+비교+단계', ['bars', 'compare', 'steps']),
        ('비교+막대', ['compare', 'bars']),
        ('단계+막대+비교', ['steps', 'bars', 'compare']),
        ('막대+단계', ['bars', 'steps']),
        ('비교+단계+막대', ['compare', 'steps', 'bars']),
    ],
    'tone': [
        ('다정한 해요체', '해요체, 짧은 문장, 독자를 "~하신 분"으로.'),
        ('담백한 설명체', '해요체지만 감탄·이모지 없이 사실 위주.'),
        ('옆자리 선배', '해요체, 옆에서 알려 주듯 "~하면 편해요", "여기서 많이들 놓쳐요" 같은 조언 말투(해 본 척하는 경험담 금지).'),
    ],
}


def _hist():
    try:
        return json.loads(HIST.read_text(encoding='utf-8'))
    except Exception:
        return []


def roll(slug, seed=None):
    rnd = random.Random(seed if seed is not None else f'{slug}-{datetime.now().isoformat()}')
    recent = _hist()[-3:]
    pick = {}
    for k, opts in DICE.items():
        used = [h.get(k) for h in recent]
        names = [o[0] if isinstance(o, tuple) else o for o in opts]
        fresh = [o for o, n in zip(opts, names) if n not in used] or opts   # 직전 3편과 다른 것
        pick[k] = rnd.choice(fresh)
    last = (recent[-1].get('thumb') if recent else None) or '글자'   # 예전 글(기록 없음)은 글자 썸네일
    pick['thumb'] = DICE['thumb'][0] if last == '글자' else DICE['thumb'][1]
    return pick


def brief(slug, pick):
    pal = pick['palette'][1]
    box = pick['box'][1].format(**pal)
    font = pick['font'][1]
    fstyle = f'font-family:{font};' if font else ''
    lay = LAYOUTS[pick['layout'][0]]
    is_art = pick.get('thumb', ('글자',))[0] == '일러스트'
    art = ", art=True" if is_art else ''
    art_note = ("- 썸네일 일러스트: `art=True`면 제목 글자로 장면을 고른다. 더 맞는 장면이 있으면 이름으로 준다 — "
                + ', '.join(_SCENES) + " (예: `art='pension'`).\n") if is_art else "- 이번 썸네일은 글자형(art 없이). 제목 2줄, 둘째 줄이 형광 밑줄.\n"
    parts = '\n'.join(f'- `{p.format(**pal)}`' for p in lay['parts'])
    return f"""# {slug} 이번 글 설계서 (스타일 주사위)

작가·디자이너는 이 설계서를 그대로 따른다. **레이아웃 유형이 글 전체 모양을 정한다** — 예전 글의 뼈대(질문 소제목 줄줄이 → 상자 → FAQ)를 쓰지 않는다. 규칙(질문형 소제목 2개 이상, 소제목 바로 아래 결론 문장, 정의 문장, 3,500자 이상,
'함께 보면 좋은 글', 강조는 span)은 항상 지킨다. 예전 글과 같은 순서·같은 상자·같은 마무리를 그대로 베끼지 않는다.

| 항목 | 이번 선택 | 쓰는 법 |
|---|---|---|
| **레이아웃** | **{pick['layout'][0]}** | {pick['layout'][1]} |
| 도입 | {pick['intro'][0]} | {pick['intro'][1]} |
| 흐름 | {pick['flow'][0]} | {pick['flow'][1]} |
| 소제목 | {pick['heading'][0]} | {pick['heading'][1]} |
| 말투 | {pick['tone'][0]} | {pick['tone'][1]} |
| 표·목록 | {pick['list_style'][0]} | {pick['list_style'][1]} |
| 마무리 | {pick['ending'][0]} | {pick['ending'][1]} |
| Q&A | {pick['qa']}개 | |
| 색 | {pick['palette'][0]} | 주색 {pal['c1']}, 배경 {pal['bg']}, 소제목 글자색 {pal['h2']}, 강조 형광 {pal['mark']} |
| 글꼴 | {pick['font'][0]} | 소제목·상자 제목에만 적용 |
| 그림 | {pick['figures'][0]} | 그림 수 = {len(pick['figures'][1])}장, 순서 {', '.join(pick['figures'][1])} |
| **그림 스킨** | **{pick['skin'][0]}** | {pick['skin'][1]} — 썸네일·본문 그림 모두 이 스킨 |
| **썸네일** | **{pick['thumb'][0]}** | {pick['thumb'][1]} |
| 목차 | {pick['toc'][0]} | |
| 관련 글 | {pick['related'][0]} | {pick['related'][1]} |
| FAQ 위치 | {LAYOUTS[pick['layout'][0]]['faq']} | |

## 레이아웃 부품(꼭 쓴다 — 바깥 상자에 class="{LAYOUTS[pick['layout'][0]]['marker']}"를 그대로 둔다)
{parts}

## 그림·썸네일 만드는 법(디자이너)
```python
from blog_automation import fig_skins as fs
sk = fs.skin('{pick['skin'][0]}', accent='{pal['c1']}', theme='<테마>')
sk.thumbnail('<slug>', ['첫 줄', '둘째 줄'], '<life|chart>', '메모'{art})   # assets/thumbnails/<slug>.png
sk.bars('<slug>-1', '제목', '부제', [(이름, 값, 작은글), ...], '자료: …', unit='원')     # compare / steps 도 같은 방식
```

{art_note}
## 그대로 붙여 쓰는 코드
- 소제목: `<h2 style="color:{pal['h2']};{fstyle}">…</h2>`
- 강조: `<span style="background-color:{pal['mark']};padding:0 2px;">…</span>`
- 상자({pick['box'][0]}): `{box}` … `</div>`
"""


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    slug = sys.argv[1]
    pick = roll(slug)
    text = brief(slug, pick)
    if '--show' in sys.argv:
        print(text)
        return
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f'{slug}-style.md').write_text(text, encoding='utf-8')
    h = _hist()
    h.append({'slug': slug, 'at': datetime.now().isoformat(timespec='minutes'),
              **{k: (v[0] if isinstance(v, tuple) else v) for k, v in pick.items()}})
    HIST.parent.mkdir(parents=True, exist_ok=True)
    HIST.write_text(json.dumps(h[-30:], ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
