"""네이버 데이터랩 검색어 트렌드 API로 '40~70대 쏠림 지수'를 잰다 — 2027-01-01 사용자 요청(검색 연령대 40~70대).

검색광고 API에는 연령 필터가 없어서 데이터랩을 따로 쓴다. 필요한 시크릿(네이버 개발자센터 > 애플리케이션 등록 > 데이터랩(검색어트렌드)):
    NAVER_CLIENT_ID, NAVER_CLIENT_SECRET
데이터랩은 절대 검색량이 아니라 '요청 안에서 가장 큰 값을 100으로 한 비율'만 준다. 그래서 기준 키워드 하나를
같은 요청에 넣고, 40세 이상 필터와 전체 연령에서 (키워드 ÷ 기준) 값을 비교한다.
    지수 = (키워드/기준)_40세이상 ÷ (키워드/기준)_전체  →  1보다 크면 기준보다 40~70대가 더 많이 찾는 검색어.
데이터랩 연령 코드 7~11 = 40~44 … 60세 이상(70대 포함, 따로 나뉘지 않음).
"""
import datetime as dt
import os

import requests

URL = 'https://openapi.naver.com/v1/datalab/search'
AGES_40_70 = ['7', '8', '9', '10', '11']
REFERENCE = '날씨'   # 모든 연령이 고르게 찾는 기준 검색어


def has_credentials():
    return bool(os.environ.get('NAVER_CLIENT_ID') and os.environ.get('NAVER_CLIENT_SECRET'))


def _avg(keywords, ages=None):
    end = dt.date.today().replace(day=1) - dt.timedelta(days=1)
    start = (end.replace(day=1) - dt.timedelta(days=330)).replace(day=1)
    body = {'startDate': start.isoformat(), 'endDate': end.isoformat(), 'timeUnit': 'month',
            'keywordGroups': [{'groupName': k, 'keywords': [k]} for k in keywords]}
    if ages:
        body['ages'] = ages
    r = requests.post(URL, json=body, timeout=30, headers={
        'X-Naver-Client-Id': os.environ['NAVER_CLIENT_ID'].strip(),
        'X-Naver-Client-Secret': os.environ['NAVER_CLIENT_SECRET'].strip()})
    r.raise_for_status()
    return {g['title']: (sum(d['ratio'] for d in g['data']) / len(g['data']) if g['data'] else 0.0)
            for g in r.json()['results']}


def age_index(keywords):
    """{키워드: 40~70대 쏠림 지수(없으면 None)} — 한 요청에 기준 포함 5개까지라 4개씩 나눠 잰다."""
    out = {}
    for i in range(0, len(keywords), 4):
        chunk = keywords[i:i + 4]
        try:
            a, o = _avg([REFERENCE] + chunk), _avg([REFERENCE] + chunk, AGES_40_70)
        except Exception:
            out.update({k: None for k in chunk})
            continue
        for k in chunk:
            ra = a.get(k, 0) / a[REFERENCE] if a.get(REFERENCE) else 0
            ro = o.get(k, 0) / o[REFERENCE] if o.get(REFERENCE) else 0
            out[k] = round(ro / ra, 2) if ra else None
    return out
