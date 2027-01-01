"""키워드 자동 수집 — 씨앗 주제를 넣으면 실제로 검색되는 연관 키워드를 모아 '쓸 만한 후보'를 고른다. 2027-01-01.

    python -m blog_automation.collect_keywords 연말정산 기부금 실업급여

고르는 기준(office/PRODUCE.md ①):
  - 검색량: fill_search_volume.band()가 ★적정(기준~월 5,000)인 것만, 큰편(5,000~1만)은 뒤에 따로.
  - 수익성: 광고 클릭 수·광고 경쟁(높음>중간>낮음)이 높을수록 위로(광고 단가 신호).
  - 독자 나이: 40~70대(데이터랩 시크릿이 있으면 쏠림 지수를 재서 0.9 미만은 뺀다. 없으면 '미측정').
  - 이미 쓴 글과 키워드가 같으면 뺀다. 상품 추천·업체 이름 검색어(추천·순위·다이렉트·보험사 이름 등)는 뺀다.
  - 조건·방법·계산·서류 같은 정보형 검색어는 점수 2배.
결과: keyword_requests/collected.txt
"""
import json
import re
import sys
import time
from pathlib import Path

from blog_automation import naver_datalab, naver_keyword_tool as nk
from blog_automation.fill_search_volume import _threshold_for, band

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'keyword_requests' / 'collected.txt'
COMP = {'높음': 2, '중간': 1, '낮음': 0}
AGE_MIN = 0.9
# 40~70대 독자와 거리가 먼 말(학생·20대·게임·연예)은 미리 뺀다
YOUNG = ('청소년', '대학생', '수능', '알바몬', '게임', '아이돌', '20대', '대학교', '군인', '신입생', '청년', '어린이', '태아')
# 상품 고르기·가입 권유·업체 이름 검색은 뺀다(상품 추천·광고 클릭 유도 금지 규칙, 정보 글로 순위 잡기 어려움)
COMMERCIAL = ('추천', '순위', '비교', '다이렉트', '가입', '이벤트', '상담', '설계', '견적', '가격', '업체', '법인', '사무소', '변호사', '세무사',
              '삼성', '현대', '한화', 'db', 'kb', 'aig', '메리츠', '교보', '흥국', '롯데', '라이나', '동양', '미래에셋', '신한', '농협',
              '하나', '우리', '처브', 'ing', 'abl', '푸본', '카카오', '토스', '라이프', '생명', '화재', '손해보험', '보험사', '앱', '사이트')
# 정보를 찾는 검색어(조건·방법·계산 등)는 위로 올린다
INFO = ('조건', '자격', '대상', '기준', '서류', '방법', '계산', '금액', '기간', '신청', '청구', '신고', '환급', '세금', '기한', '차이', '뜻',
        '수령', '나이', '한도', '공제', '감면', '불이익', '거절', '중복', '해지', '갱신', '지급일', '인상', '조회')


def _norm(s):
    return re.sub(r'\s+', '', s).lower()


def used_keywords():
    d = json.loads((ROOT / 'stock_beginner_series.json').read_text(encoding='utf-8'))
    out = set()
    for i in d.get('items', []):
        if i.get('keyword'):
            out.add(_norm(i['keyword']))
    return out


def collect(seeds):
    rows = {}
    for i in range(0, len(seeds), 5):
        for r in nk.related(seeds[i:i + 5]):
            rows.setdefault(_norm(r['keyword']), r)
        time.sleep(0.5)
    used = used_keywords()
    cands = []
    for k, r in rows.items():
        low = r['keyword'].lower()
        if k in used or any(y in low for y in YOUNG) or any(c in low for c in COMMERCIAL):
            continue
        th, _ = _threshold_for(r['keyword'])
        b = band(r['total'], th)
        if b in ('★적정', '큰편'):
            cands.append(dict(r, band=b))
    def score(r):
        info = 2.0 if any(w in r['keyword'] for w in INFO) else 1.0
        return (r['clicks'] + 5 * COMP.get(r['comp'], 0)) * info * (r.get('age') or 1)
    cands.sort(key=lambda r: (r['band'] != '★적정', -score(r), -r['total']))
    cands = cands[:60]
    measured = naver_datalab.has_credentials()
    if measured:
        idx = naver_datalab.age_index([r['keyword'] for r in cands])
        for r in cands:
            r['age'] = idx.get(r['keyword'])
        cands = [r for r in cands if r['age'] is None or r['age'] >= AGE_MIN]
        cands.sort(key=lambda r: (r['band'] != '★적정', -score(r), -r['total']))
    return cands, len(rows), measured


def main():
    seeds = [s.strip() for s in ' '.join(sys.argv[1:]).replace(',', ' ').split() if s.strip()] if len(sys.argv) > 1 else []
    if not seeds:
        f = ROOT / 'keyword_requests' / 'seeds.txt'
        seeds = [s.strip() for s in f.read_text(encoding='utf-8').replace('\n', ',').split(',') if s.strip()]
    if not nk.has_credentials():
        print('네이버 검색광고 시크릿 미설정 - 수집할 수 없습니다.')
        return
    cands, n, measured = collect(seeds)
    lines = [f"씨앗: {', '.join(seeds)}  |  연관 키워드 {n}개 중 후보 {len(cands)}개",
             '40~70대 쏠림: ' + ('데이터랩으로 측정(지수 0.9 미만 제외, 1보다 크면 40~70대가 더 많이 찾음)' if measured
                              else '미측정 — NAVER_CLIENT_ID/NAVER_CLIENT_SECRET 시크릿을 넣으면 잰다'),
             f"{'키워드':<26} {'월검색':>7} {'광고클릭':>7} {'광고경쟁':>5} {'40~70대':>6} {'추천':>5}", '-' * 72]
    for r in cands[:40]:
        age = '' if not measured else ('-' if r.get('age') is None else f"{r['age']:.2f}")
        lines.append(f"{r['keyword']:<26} {r['total']:>7,} {r['clicks']:>7} {r['comp']:>5} {age:>6} {r['band']:>5}")
    OUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
