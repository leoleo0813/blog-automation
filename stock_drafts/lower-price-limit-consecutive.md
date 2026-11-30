---
keyword: 하한가
title: 하한가 연속 시 하락률, 회복 상승률 계산
slug: lower-price-limit-consecutive
track: chart
theme: plum
thumb_style: blueprint
thumb_title: 하한가 연속|누적 -65.7%
thumb_note: 3일 연속이면 10만 원이 34,300원
thumb_art: calc
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 780 (PC 180 / 모바일 600)
gate1_pass: true (2026-11-30 실측)
serp_check: |
  [2026-11-30] 상위는 증권사·사전·나무위키의 '하한가 뜻' 사전형. 기존 상한가 계산 글이 하한가를 한 줄로만 다뤄
  연속 하한가 시 누적 하락률과 회복 필요 상승률을 가격 3개로 직접 계산해 보여 주는 각도로 진입.
unique_asset: |
  (a) 100,000원·10,000원·3,000원 가정 가격의 연속 하한가 5일 가격 경로표, (b) 누적 하락률 30.0→83.2%와 회복 필요 상승률 42.9→493% 표,
  (c) 상한가 하루로 회복 불가 확인(70,000원 × 1.3 = 91,000원 상한 계산).
primary_source: |
  - 가격제한폭 ±30%, 기준가 = 전일 종가, 제한폭 = 기준가 × 0.3 후 호가단위 미만 절사, 2배 레버리지 ETF 60%, 정리매매 등 비적용: 한국거래소(KRX) 영문 사이트 Daily Price Limits·Base Price 페이지.
  - 호가단위 7구간(2023-01-25 시행): 2022-11 개편 보도(아시아경제·한국경제·MTN) 일치.
  - 코스피·코스닥·넥스트레이드 ±30%, 정리매매 제외: 하나증권 복수시장 안내와 일치.
기준일: 2026-11-30
tags: 하한가, 연속 하한가, 하한가 계산, 하락률 계산, 회복 상승률, 가격제한폭, 호가단위, 주식 용어, 손실 회복
gate_pass: true
gate_pass_note: |
  게이트1 780 통과. 게이트2 사전형 SERP 대비 연속 하한가 계산 경로로 정보이득. 게이트4 KRX 공식 규칙 기반 계산, 호가단위는 보도 2곳 일치.
self_check: |
  [2026-11-30] 차트·기초 개념 계산 편. 리포트형·보라 테마, 블루프린트 그림 3장(compare·steps·bars). 가정값 명시, 매수·매도 권유·방향 예측 없음.
  내부 링크 4개(상한가 계산 글 + 발행 글 3개).
refresh_due: 2027-05-30
refresh_reason: "가격제한폭·호가단위 규정 변경 여부 확인, 서치콘솔 검색어 반영"
skin: blueprint
figure_plan: "3장(블루프린트·보라): 1 compare 누적 하락 대비 / 2 steps 연속 하한가 단계 / 3 bars 회복 필요 상승률"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-11-30</p>

<p>하한가가 이틀 연속 나오면 30%씩 두 번이니 60%가 빠진 걸까요? 그렇다면 떨어진 만큼 다시 올라야 본전일까요?</p>

<p>계산해 보면 이틀 연속은 51.0% 하락이고, 본전으로 돌아오려면 약 104.1% 올라야 해요. <span style="background-color:#fff3a3;padding:0 2px;">연속 하한가는 하락률이 더해지는 게 아니라 곱해지고, 회복에 필요한 상승률은 하락률보다 훨씬 커져요.</span></p>

<p class="ly-report" style="display:inline-block;background:#f4eefc;color:#4b2a80;font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;">기준일 2026-11-30 · 한국거래소(KRX) 가격제한폭 안내</p>

<h2 style="color:#4b2a80;font-family:'Noto Serif KR', serif;">하한가 연속 일수별 누적 하락률 비교표</h2>

<p>매일 하한가로 마감한다고 가정한 계산이에요. 가정값이고 실제 종목의 이야기가 아니에요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#f4eefc;color:#4b2a80;"><th style="border:1px solid #d9c9f0;padding:8px;">연속 하한가</th><th style="border:1px solid #d9c9f0;padding:8px;">100,000원 시작 가격</th><th style="border:1px solid #d9c9f0;padding:8px;">누적 하락률</th><th style="border:1px solid #d9c9f0;padding:8px;">본전까지 필요한 상승률</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">1일</td><td style="border:1px solid #d9c9f0;padding:8px;">70,000원</td><td style="border:1px solid #d9c9f0;padding:8px;">30.0%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 42.9%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">2일</td><td style="border:1px solid #d9c9f0;padding:8px;">49,000원</td><td style="border:1px solid #d9c9f0;padding:8px;">51.0%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 104.1%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">3일</td><td style="border:1px solid #d9c9f0;padding:8px;">34,300원</td><td style="border:1px solid #d9c9f0;padding:8px;">65.7%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 191.5%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">4일</td><td style="border:1px solid #d9c9f0;padding:8px;">24,050원</td><td style="border:1px solid #d9c9f0;padding:8px;">76.0%</td><td style="border:1px solid #d9c9f0;padding:8px;">—</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">5일</td><td style="border:1px solid #d9c9f0;padding:8px;">16,850원</td><td style="border:1px solid #d9c9f0;padding:8px;">83.2%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 493%</td></tr>
  </tbody>
</table>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/lower-price-limit-consecutive-1.png" alt="연속 하한가 1일 30.0%에서 5일 83.2%까지 누적 하락률 대비" style="width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">1~5일 연속 하한가 가정 시 누적 하락률(100,000원 기준 가정 계산)</figcaption></figure>

<div style="display:flex;flex-wrap:wrap;gap:12px;margin:16px 0;"><div style="flex:1 1 220px;border-top:4px solid #2b8a3e;padding:10px 12px;background:#f4faf5;"><b>알아 두면 좋은 점</b><ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.8;"><li>하루 하락 한도는 기준가의 30%로 정해져 있어요.</li><li>한도가 있어도 며칠 쌓이면 하락은 크게 누적돼요.</li><li>회복에 필요한 상승률은 공식 하나로 구해요.</li></ul></div><div style="flex:1 1 220px;border-top:4px solid #e8590c;padding:10px 12px;background:#fff6ef;"><b>주의할 점</b><ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.8;"><li>하루 한도는 하락을 막아 주는 장치가 아니에요.</li><li>상한가 하루로는 하한가 하루를 메우지 못해요.</li><li>표의 숫자는 가정 계산이라 실제와 달라요.</li></ul></div></div>

<div style="border:2px solid #4b2a80;padding:12px 16px;margin:18px 0;"><b style="font-family:'Noto Serif KR', serif;">결론</b> 연속 하한가 5일의 누적 하락률은 약 83.2%이고, 본전까지는 약 493% 올라야 해요. 하루 제한폭 30%만 보고 판단하면 누적 효과를 크게 과소평가하게 돼요.</div>

<h2 style="color:#4b2a80;font-family:'Noto Serif KR', serif;">목차</h2>
<ol style="line-height:1.9;">
  <li><a href="#sec-1" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">하한가가 이틀 연속 나오면 얼마나 빠지나요?</a></li>
  <li><a href="#sec-2" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">1. 하한가 연속 5일, 단계별로 따라가기</a></li>
  <li><a href="#sec-3" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">2. 가격이 달라도 하락률은 같을까요?</a></li>
  <li><a href="#sec-4" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">3. 떨어진 만큼 올라서는 회복되나요?</a></li>
  <li><a href="#sec-5" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">4. 상한가 하루로 만회할 수 있나요?</a></li>
  <li><a href="#sec-6" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">5. 계산할 때 놓치기 쉬운 점</a></li>
  <li><a href="#sec-7" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">결론과 자주 묻는 질문</a></li>
</ol>

<h2 id="sec-1" style="color:#4b2a80;font-family:'Noto Serif KR', serif;">하한가가 이틀 연속 나오면 얼마나 빠지나요?</h2>

<p>이틀 연속 하한가의 누적 하락률은 60%가 아니라 51.0%예요. 하한가는 매일 새 기준가의 30%를 기준으로 계산하기 때문이에요.</p>

<p>한국거래소(KRX) 안내(2026년 11월 확인)에 따르면 코스피·코스닥의 가격제한폭은 기준가격 대비 ±30%이고, 기준가격은 전일 종가예요. 다음 날 기준가가 어제 하한가 가격으로 바뀌니, 둘째 날의 30%는 첫날보다 작은 금액이에요.</p>

<ul>
  <li>첫날: 100,000원 × 0.7 = 70,000원 (30.0% 하락)</li>
  <li>둘째 날: 70,000원 × 0.7 = 49,000원 (51.0% 하락)</li>
  <li>셋째 날: 49,000원에서 제한폭 14,700원을 빼 34,300원 (65.7% 하락)</li>
</ul>

<p>하한가 자체를 어떻게 구하는지는 <a href="https://sensitiveboss3.tistory.com/entry/upper-price-limit-calculation" target="_blank" rel="noopener">상한가 계산 방법</a> 글에 단계별로 적어 두었어요. 이 글은 그 계산을 며칠 이어 붙이면 어떤 숫자가 나오는지에 집중해요.</p>

<h2 id="sec-2" style="color:#4b2a80;font-family:'Noto Serif KR', serif;">1. 하한가 연속 5일, 단계별로 따라가기</h2>

<p>연속 하한가의 가격 경로는 매일 &quot;기준가 × 0.3을 호가단위로 버린 값&quot;을 빼서 이어 가요. 100,000원에서 시작한 5일 경로를 단계별로 보여 드릴게요.</p>

<ol>
  <li><b>1일차:</b> 제한폭 30,000원, 하한가 70,000원</li>
  <li><b>2일차:</b> 70,000원의 제한폭은 21,000원, 하한가 49,000원</li>
  <li><b>3일차:</b> 49,000원의 제한폭은 14,700원이고 호가단위 50원에 이미 맞아 그대로, 하한가 34,300원</li>
  <li><b>4일차:</b> 34,300원의 제한폭은 10,290원이고 50원 미만을 버려 10,250원, 하한가 24,050원</li>
  <li><b>5일차:</b> 24,050원의 제한폭은 7,215원이고 7,200원으로 버려, 하한가 16,850원</li>
</ol>

<p>절사 규칙은 KRX 공식 예시(기준가 9,940원, 제한폭 2,982원을 2,980원으로)와 같은 방식이고, 호가단위는 2023년 1월 25일 개편된 7구간(보도 기준)을 썼어요.</p>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/lower-price-limit-consecutive-2.png" alt="100,000원에서 시작해 연속 하한가 5일 동안 70,000원, 49,000원, 34,300원, 24,050원, 16,850원으로 내려가는 단계" style="width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">연속 하한가 5일 가격 경로(가정 계산, 호가단위 절사 반영)</figcaption></figure>

<div style="border-left:5px solid #7b4bc4;background:#f4eefc;padding:12px 16px;margin:16px 0;">
  <strong style="color:#4b2a80;font-family:'Noto Serif KR', serif;font-size:18px;">직접 계산해 보니</strong>
  <ul style="margin:10px 0 0 0;padding-left:20px;line-height:1.9;">
    <li>하락 금액은 30,000 → 21,000 → 14,700 → 10,250 → 7,200원으로 매일 줄어요.</li>
    <li>금액은 줄어도 비율은 늘 약 30%라서 누적 하락률은 계속 커져요.</li>
    <li>호가단위로 버리는 값이 있어 정확히 30.0%씩은 아니에요.</li>
  </ul>
</div>

<h2 id="sec-3" style="color:#4b2a80;font-family:'Noto Serif KR', serif;">2. 가격이 달라도 하락률은 같을까요?</h2>

<p>시작 가격이 달라도 누적 하락률은 거의 같아요. 하한가 규칙이 가격이 아니라 비율(30%)에 맞춰져 있기 때문이에요.</p>

<p>서로 다른 세 가정 가격으로 5일 경로를 계산했어요. 실제 종목이 아니라 계산용 숫자예요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#f4eefc;color:#4b2a80;"><th style="border:1px solid #d9c9f0;padding:8px;">연속 일수</th><th style="border:1px solid #d9c9f0;padding:8px;">100,000원 시작</th><th style="border:1px solid #d9c9f0;padding:8px;">10,000원 시작</th><th style="border:1px solid #d9c9f0;padding:8px;">3,000원 시작</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">1일</td><td style="border:1px solid #d9c9f0;padding:8px;">70,000원</td><td style="border:1px solid #d9c9f0;padding:8px;">7,000원</td><td style="border:1px solid #d9c9f0;padding:8px;">2,100원</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">2일</td><td style="border:1px solid #d9c9f0;padding:8px;">49,000원</td><td style="border:1px solid #d9c9f0;padding:8px;">4,900원</td><td style="border:1px solid #d9c9f0;padding:8px;">1,470원</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">3일</td><td style="border:1px solid #d9c9f0;padding:8px;">34,300원</td><td style="border:1px solid #d9c9f0;padding:8px;">3,430원</td><td style="border:1px solid #d9c9f0;padding:8px;">1,029원</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">4일</td><td style="border:1px solid #d9c9f0;padding:8px;">24,050원</td><td style="border:1px solid #d9c9f0;padding:8px;">2,405원</td><td style="border:1px solid #d9c9f0;padding:8px;">721원</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">5일</td><td style="border:1px solid #d9c9f0;padding:8px;">16,850원</td><td style="border:1px solid #d9c9f0;padding:8px;">1,685원</td><td style="border:1px solid #d9c9f0;padding:8px;">505원</td></tr>
  </tbody>
</table>

<p>5일 뒤 가격은 시작 가격의 16.8% 안팎이에요. 호가단위가 달라서 소수 첫째 자리까지 똑같지는 않지만, 세 경우 모두 약 83% 하락이에요.</p>

<ul>
  <li><b>사례 1, 100,000원:</b> 5일 뒤 16,850원, 하락률 83.2%</li>
  <li><b>사례 2, 10,000원:</b> 5일 뒤 1,685원, 같은 비율</li>
  <li><b>사례 3, 3,000원:</b> 5일 뒤 505원, 약 83% 하락</li>
</ul>

<h2 id="sec-4" style="color:#4b2a80;font-family:'Noto Serif KR', serif;">3. 떨어진 만큼 올라서는 회복되나요?</h2>

<p>아니요. 떨어진 비율과 같은 비율로 올라서는 본전에 닿지 않아요. 기준이 되는 금액이 줄어들었기 때문이에요.</p>

<p>회복에 필요한 상승률은 1 ÷ (1 − 하락률) − 1로 구해요. 하락률이 클수록 필요한 상승률이 급격히 커져요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#f4eefc;color:#4b2a80;"><th style="border:1px solid #d9c9f0;padding:8px;">누적 하락률</th><th style="border:1px solid #d9c9f0;padding:8px;">남은 가격 비율</th><th style="border:1px solid #d9c9f0;padding:8px;">본전까지 필요한 상승률</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">30.0%</td><td style="border:1px solid #d9c9f0;padding:8px;">70.0%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 42.9%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">51.0%</td><td style="border:1px solid #d9c9f0;padding:8px;">49.0%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 104.1%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">65.7%</td><td style="border:1px solid #d9c9f0;padding:8px;">34.3%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 191.5%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">83.2%</td><td style="border:1px solid #d9c9f0;padding:8px;">16.8%</td><td style="border:1px solid #d9c9f0;padding:8px;">약 493%</td></tr>
  </tbody>
</table>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/lower-price-limit-consecutive-3.png" alt="누적 하락률 30.0%, 51.0%, 65.7%, 83.2%별 회복에 필요한 상승률 42.9%, 104.1%, 191.5%, 약 493%" style="width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">누적 하락률별 회복 필요 상승률(가정 계산)</figcaption></figure>

<p>51.0% 하락은 가격이 절반이 된 상태라 본전까지 두 배 넘게 올라야 해요. 이 비대칭이 손실 관리에서 &quot;작게 잃는 게 중요하다&quot;는 말의 수학적 근거예요.</p>

<h2 id="sec-5" style="color:#4b2a80;font-family:'Noto Serif KR', serif;">4. 상한가 하루로 만회할 수 있나요?</h2>

<p>상한가 하루로는 하한가 하루도 만회하지 못해요. 하한가 70,000원에서 상한가를 계산하면 70,000 × 1.3 = 91,000원이라 시작 가격 100,000원에 닿지 못해요.</p>

<ul>
  <li>하한가 1일 뒤 상한가 1일: 70,000원 → 91,000원 (시작보다 9.0% 낮음)</li>
  <li>필요한 상승률 42.9%는 하루 제한폭 30%를 넘어요</li>
  <li>둘째 날 하한가까지 가면 필요 상승률이 104.1%로 늘어요</li>
</ul>

<p>이 계산은 제한폭의 산수만 보여 줄 뿐, 앞으로 주가가 어떻게 움직일지에 대한 예측이 아니에요. 가격이 크게 내린 뒤의 반등 신호 판단은 <a href="https://sensitiveboss3.tistory.com/entry/dead-cat-bounce-meaning" target="_blank" rel="noopener">데드캣바운스 뜻과 진짜 반등 구별법</a>에서 다뤘어요.</p>

<h2 id="sec-6" style="color:#4b2a80;font-family:'Noto Serif KR', serif;">5. 계산할 때 놓치기 쉬운 점</h2>

<p>연속 하한가 계산에서 헷갈리는 부분은 세 군데예요.</p>

<ol>
  <li><b>하락률을 더하는 경우:</b> 30% + 30% = 60%가 아니라 51.0%예요. 둘째 날 기준가가 줄었기 때문이에요.</li>
  <li><b>하한가가 거래정지라고 생각하는 경우:</b> 하한가는 그날 가격의 최저 한도일 뿐이고, 거래정지와는 별개 제도예요.</li>
  <li><b>모든 종목에 30%를 적용하는 경우:</b> KRX 안내 기준으로 정리매매 종목은 가격제한폭이 없고, 2배 레버리지 ETF는 60%예요.</li>
</ol>

<div style="border-left:5px solid #7b4bc4;background:#f4eefc;padding:12px 16px;margin:16px 0;">
  <strong style="color:#4b2a80;font-family:'Noto Serif KR', serif;font-size:18px;">확인하는 방법</strong>
  <p style="margin:8px 0 0 0;">실제 종목의 하한가는 증권사 앱 호가창과 현재가 화면에 표시돼요. 직접 계산한 값과 맞춰 보면 가장 정확해요. 권리락 등으로 기준가가 조정되는 날은 계산이 어긋날 수 있어요.</p>
</div>

<p>폭락 때 시장 전체의 거래를 멈추는 장치는 개별 종목의 하한가와 별개예요. 그 기준은 <a href="https://sensitiveboss3.tistory.com/entry/circuit-breaker-trigger-levels" target="_blank" rel="noopener">서킷브레이커 발동 기준</a> 글에, 가격이 이동평균에서 얼마나 벌어졌는지 보는 방법은 <a href="https://sensitiveboss3.tistory.com/entry/disparity-index-calculation" target="_blank" rel="noopener">이격도 계산 방법</a> 글에 정리해 두었어요.</p>

<h2 id="sec-7" style="color:#4b2a80;font-family:'Noto Serif KR', serif;">결론과 자주 묻는 질문</h2>

<p>연속 하한가는 하락률이 곱해져 쌓이고, 회복에는 하락보다 훨씬 큰 상승률이 필요해요.</p>

<div style="border:2px solid #4b2a80;padding:12px 16px;margin:18px 0;"><b style="font-family:'Noto Serif KR', serif;">결론</b> 연속 하한가의 누적 하락률은 곱셈으로 쌓여 5일에 약 83.2%예요. 회복에 필요한 상승률은 1 ÷ (1 − 하락률) − 1이라서 하락이 커질수록 급격히 커져요.</div>

<p>아래 표로 핵심 숫자를 한 번에 정리했어요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#f4eefc;color:#4b2a80;"><th style="border:1px solid #d9c9f0;padding:8px;">항목</th><th style="border:1px solid #d9c9f0;padding:8px;">내용(2026년 11월 기준)</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">가격제한폭</td><td style="border:1px solid #d9c9f0;padding:8px;">기준가격(전일 종가) 대비 ±30%, KRX 안내</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">연속 2일 하한가</td><td style="border:1px solid #d9c9f0;padding:8px;">누적 51.0% 하락, 본전까지 약 104.1% 상승 필요</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">연속 5일 하한가</td><td style="border:1px solid #d9c9f0;padding:8px;">누적 83.2% 하락, 본전까지 약 493% 상승 필요</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">회복 필요 상승률 공식</td><td style="border:1px solid #d9c9f0;padding:8px;">1 ÷ (1 − 하락률) − 1</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">예외</td><td style="border:1px solid #d9c9f0;padding:8px;">정리매매 제외, 2배 레버리지 ETF 60%</td></tr>
  </tbody>
</table>

<h3 style="color:#4b2a80;font-family:'Noto Serif KR', serif;">자주 묻는 질문</h3>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">하한가는 거래가 멈추는 건가요</summary>
  <p style="margin:10px 0 0 0;">아니요. 하한가는 그날 내려갈 수 있는 가장 낮은 가격 한도이고, 그 가격에서도 주문과 체결은 이뤄져요. 거래정지는 별도의 제도예요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">하한가 연속 5일이면 정말 83%나 빠지나요</summary>
  <p style="margin:10px 0 0 0;">매일 하한가로 마감한다고 가정하면 계산상 약 83.2% 하락이에요. 실제 종목의 흐름이 아니라 규칙을 보여 주는 가정값이에요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">연속 하한가 뒤 회복에 필요한 상승률은 어떻게 구하나요</summary>
  <p style="margin:10px 0 0 0;">1 ÷ (1 − 하락률) − 1로 구해요. 51% 하락이면 1 ÷ 0.49 − 1 = 약 104.1%예요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">하루에 내려가는 한도가 30%면 4일 만에 100%가 되나요</summary>
  <p style="margin:10px 0 0 0;">아니요. 매일 기준가가 바뀌어서 30%씩 같은 금액이 빠지는 게 아니에요. 4일 연속이면 약 76.0% 하락이에요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">가격이 낮은 종목은 하락률이 다르게 나오나요</summary>
  <p style="margin:10px 0 0 0;">호가단위 절사 때문에 소수점 아래 차이는 있지만 큰 흐름은 같아요. 3,000원에서 시작해도 5일 뒤 505원으로 약 83% 하락이에요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">모든 종목이 하한가 30%를 적용받나요</summary>
  <p style="margin:10px 0 0 0;">아니요. KRX 안내 기준으로 정리매매 종목은 제외되고, 2배 레버리지 ETF는 60%처럼 배수를 적용해요.</p>
</details>

<div style="border:1px solid #d9c9f0;border-radius:10px;padding:14px 18px;margin:28px 0;background:#faf6fe;">
  <strong style="color:#4b2a80;">함께 보면 좋은 글</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;">
    <li><a href="https://sensitiveboss3.tistory.com/entry/dead-cat-bounce-meaning" target="_blank" rel="noopener">데드캣바운스 뜻과 진짜 반등 구별법</a></li>
    <li><a href="https://sensitiveboss3.tistory.com/entry/circuit-breaker-trigger-levels" target="_blank" rel="noopener">서킷브레이커 발동 기준</a></li>
    <li><a href="https://sensitiveboss3.tistory.com/entry/disparity-index-calculation" target="_blank" rel="noopener">이격도 계산 방법</a></li>
  </ul>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://global.krx.co.kr/contents/GLB/06/0602/0602010201/GLB0602010201T5.jsp" target="_blank" rel="noopener">한국거래소(KRX) - Daily Price Limits</a></li>
    <li><a href="https://global.krx.co.kr/contents/GLB/06/0602/0602020202/GLB0602020202T2.jsp" target="_blank" rel="noopener">한국거래소(KRX) - Base Price</a></li>
    <li>호가단위 7구간은 2022년 11월 호가가격단위 개편 보도(아시아경제·한국경제)를 기준으로 했으며 최종 확인은 KRX 공지를 이용해 주세요.</li>
    <li>예시 가격은 계산을 보여 주기 위한 가정값이에요(실제 종목 아님).</li>
  </ul>
  기준일: 2026년 11월 30일.
</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">
이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다. 세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을 확인하시기 바랍니다.
</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "하한가 연속 시 하락률, 회복 상승률 계산",
  "description": "하한가가 연속으로 나올 때 누적 하락률(2일 51.0%, 5일 83.2%)과 본전까지 필요한 상승률(약 104.1%, 약 493%)을 가정 가격으로 계산했어요.",
  "author": {"@type": "Person", "name": "센시티브보스"},
  "publisher": {"@type": "Organization", "name": "센시티브보스"},
  "datePublished": "2026-11-30",
  "dateModified": "2026-11-30",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/lower-price-limit-consecutive-1.png",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://sensitiveboss3.tistory.com/entry/lower-price-limit-consecutive"}
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "하한가는 거래가 멈추는 건가요", "acceptedAnswer": {"@type": "Answer", "text": "아니요. 하한가는 그날 내려갈 수 있는 가장 낮은 가격 한도이고, 그 가격에서도 주문과 체결은 이뤄져요. 거래정지는 별도의 제도예요."}},
    {"@type": "Question", "name": "하한가 연속 5일이면 정말 83%나 빠지나요", "acceptedAnswer": {"@type": "Answer", "text": "매일 하한가로 마감한다고 가정하면 계산상 약 83.2% 하락이에요. 실제 종목의 흐름이 아니라 규칙을 보여 주는 가정값이에요."}},
    {"@type": "Question", "name": "연속 하한가 뒤 회복에 필요한 상승률은 어떻게 구하나요", "acceptedAnswer": {"@type": "Answer", "text": "1 ÷ (1 − 하락률) − 1로 구해요. 51% 하락이면 1 ÷ 0.49 − 1 = 약 104.1%예요."}},
    {"@type": "Question", "name": "하루에 내려가는 한도가 30%면 4일 만에 100%가 되나요", "acceptedAnswer": {"@type": "Answer", "text": "아니요. 매일 기준가가 바뀌어서 30%씩 같은 금액이 빠지는 게 아니에요. 4일 연속이면 약 76.0% 하락이에요."}},
    {"@type": "Question", "name": "가격이 낮은 종목은 하락률이 다르게 나오나요", "acceptedAnswer": {"@type": "Answer", "text": "호가단위 절사 때문에 소수점 아래 차이는 있지만 큰 흐름은 같아요. 3,000원에서 시작해도 5일 뒤 505원으로 약 83% 하락이에요."}},
    {"@type": "Question", "name": "모든 종목이 하한가 30%를 적용받나요", "acceptedAnswer": {"@type": "Answer", "text": "아니요. KRX 안내 기준으로 정리매매 종목은 제외되고, 2배 레버리지 ETF는 60%처럼 배수를 적용해요."}}
  ]
}
</script>
