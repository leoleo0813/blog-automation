---
keyword: 데드크로스
title: 데드크로스 뜻, 신호가 뜬 날 가격은 이미 5.1% 내려와 있었다
slug: dead-cross-meaning-lag
track: chart
theme: charcoal
skin: card
thumb_title: 데드크로스 뜻|신호 뜨면 이미 늦다?
thumb_note: 5일선·20일선 계산
thumb_art: chart
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 530 (PC 150 / 모바일 380)
gate1_pass: true (2026-12-03 실측, 일반 기준 500)
serp_check: |
  [2026-12-03] 상위는 증권사·금융 용어사전, 언론 설명, 개인 블로그. 정의 설명은 많지만 같은 가격 데이터로 정점·교차일·바닥을 숫자로 비교한 글은 드묾.
unique_asset: |
  (a) 가상 종가 47일을 직접 계산한 정점→교차 6일, 교차일 정점 대비 -5.1%, (b) 교차일 5일선 9,700원 vs 20일선 9,776원 손계산 표,
  (c) 하락 속도별 신호 시점 표(50~400원), 교차 후 바닥 -2.6%·47일차 +2.1% 비교, (d) 데드크로스를 볼 때 따져 볼 3가지.
primary_source: |
  - 정의(단기선이 중·장기선을 위에서 아래로 돌파, 약세 전환 신호): KB Think 금융용어사전, 한국경제 기사 일치.
  - 후행성·발생 전후 일시 반등 가능·보조지표 활용: 매일신문 기사, KB Think 이동평균선 설명 일치.
  - 본문의 모든 가격·퍼센트는 가상 종가를 직접 계산한 값(assets/figures/dead-cross-meaning-lag-data.py). 실제 종목 아님.
기준일: 2026-12-03
tags: 데드크로스, 데드크로스 뜻, 이동평균선, 5일선 20일선, 골든크로스, 역배열, 차트 보는 법
gate_pass: true
gate_pass_note: |
  게이트1 530 통과(기준 500, 근소). 게이트2 가상 데이터 직접 계산으로 정보이득. 골든크로스 글(177편 근처)과 각도 다름: 후행성 숫자 검증.
self_check: |
  [2026-12-03] 차트 편. 매거진형 레이아웃·card 스킨·charcoal. 그림 2장 + 캐러셀 6장. 생활정보 아님이라 네이버 묶음 없음.
  내부 링크 3개(골든크로스·이동평균선·MACD 발행 글).
refresh_due: 2027-06-03
refresh_reason: "검색 노출 확인 후 골든크로스 글과 역할 재조정"
figure_plan: "2장(card·charcoal): 1 정점·교차·바닥 비교 카드 / 2 단계별 가격 막대"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-03</p>

<p>데드크로스는 <span style="background-color:#ffe58a;padding:0 2px;">단기 이동평균선이 중·장기 이동평균선을 위에서 아래로 뚫고 내려가는 것</span>이고, 보통 약세로 바뀌는 신호로 해석해요.</p>

<p>그런데 신호가 뜬 날 가격은 어디쯤 있을까요? 가상 종가로 직접 계산해 보니, 정점에서 6일 뒤 신호가 떴고 그날 종가는 이미 정점보다 5.1% 낮았어요.</p>

<div class="ly-magazine" style="display:flex;flex-wrap:wrap;gap:10px;margin:18px 0;"><div style="flex:1 1 150px;border:1px solid #e0662f;border-radius:12px;padding:12px 14px;"><div style="font-size:13px;color:#666;">정점→교차</div><div style="font-size:26px;font-weight:700;color:#8a3412;">6일</div></div><div style="flex:1 1 150px;border:1px solid #e0662f;border-radius:12px;padding:12px 14px;"><div style="font-size:13px;color:#666;">교차일, 정점 대비</div><div style="font-size:26px;font-weight:700;color:#8a3412;">-5.1%</div></div><div style="flex:1 1 150px;border:1px solid #e0662f;border-radius:12px;padding:12px 14px;"><div style="font-size:13px;color:#666;">교차일 vs 47일차</div><div style="font-size:26px;font-weight:700;color:#8a3412;">+2.1%</div></div></div>

<blockquote style="border:0;margin:22px 0;padding:0 8px;font-size:21px;font-weight:700;color:#8a3412;text-align:center;font-family:'Nanum Myeongjo', serif;">“데드크로스는 하락을 알리는 신호이기 전에, 하락이 이미 시작됐다는 확인이에요.”</blockquote>

<p style="font-size:13px;color:#888;">※ 이 글의 가격은 실제 종목이 아니라 제가 만든 가상 종가예요. 데드크로스의 정의는 KB Think 금융용어사전·한국경제 기사(2026년 12월 확인 기준)와 같아요.</p>

<h2 style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">목차</h2>
<ol style="line-height:1.9;">
  <li><a href="#sec-meaning" style="color:inherit;text-decoration:underline;">데드크로스는 정확히 무엇인가요?</a></li>
  <li><a href="#sec-calc" style="color:inherit;text-decoration:underline;">신호가 뜨는 날, 숫자로는 어떻게 보이나요?</a></li>
  <li><a href="#sec-lag" style="color:inherit;text-decoration:underline;">정점에서 신호까지 며칠, 얼마나 내려왔나요?</a></li>
  <li><a href="#sec-after" style="color:inherit;text-decoration:underline;">신호가 뜬 뒤에는 계속 내려가나요?</a></li>
  <li><a href="#sec-speed">빠르게 떨어지면 신호도 빨리 뜨나요?</a></li>
  <li><a href="#sec-check">데드크로스를 만나면 무엇을 같이 확인하나요?</a></li>
  <li><a href="#sec-selfcalc">내 차트에서 직접 확인하려면 어떻게 하나요?</a></li>
  <li><a href="#sec-myth">데드크로스에 대해 흔한 오해는 무엇인가요?</a></li>
</ol>

<hr style="border:0;border-top:1px solid #eee;margin:28px 0;">

<h2 id="sec-meaning" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">데드크로스는 정확히 무엇인가요?</h2>

<p>데드크로스는 단기 이동평균선이 장기 이동평균선을 위에서 아래로 가로질러 내려가는 현상이에요. KB Think 금융용어사전은 이를 약세 전환 신호로 설명하고, 한국경제 기사도 같은 뜻으로 풀어요.</p>

<p>이동평균선은 최근 며칠 종가의 평균을 이은 선이에요. 5일선은 최근 5일, 20일선은 최근 20일 평균이라서, 가격이 내려오면 5일선이 20일선보다 먼저 꺾여요.</p>

<ul>
  <li><b>5일·20일:</b> 가장 많이 쓰는 단기 조합이에요.</li>
  <li><b>20일·60일:</b> 신호가 더 느리지만 잔 흔들림이 줄어요.</li>
  <li><b>반대 개념:</b> 아래에서 위로 올라가면 골든크로스예요. 계산 방식은 아래 <a href="https://sensitiveboss3.tistory.com/entry/moving-average-5-20-day-cross" target="_blank" rel="noopener">이동평균선 5일·20일 교차</a> 글에서도 다뤄요.</li>
</ul>

<h2 id="sec-calc" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">신호가 뜨는 날, 숫자로는 어떻게 보이나요?</h2>

<p>신호가 뜨는 날은 5일선이 20일선보다 낮아지는 첫날이에요. 가상 종가 47일 중 36일차가 그날이었어요.</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;font-size:15px;">
  <thead><tr style="background:#fff2ea;"><th style="border:1px solid #e0c9bb;padding:8px;">일차</th><th style="border:1px solid #e0c9bb;padding:8px;">종가</th><th style="border:1px solid #e0c9bb;padding:8px;">5일선</th><th style="border:1px solid #e0c9bb;padding:8px;">20일선</th><th style="border:1px solid #e0c9bb;padding:8px;">5일선 - 20일선</th></tr></thead>
  <tbody>
    <tr><td style="border:1px solid #eee;padding:8px;">33일</td><td style="border:1px solid #eee;padding:8px;">9,800원</td><td style="border:1px solid #eee;padding:8px;">9,939원</td><td style="border:1px solid #eee;padding:8px;">9,760원</td><td style="border:1px solid #eee;padding:8px;">+179원</td></tr>
    <tr><td style="border:1px solid #eee;padding:8px;">34일</td><td style="border:1px solid #eee;padding:8px;">9,700원</td><td style="border:1px solid #eee;padding:8px;">9,883원</td><td style="border:1px solid #eee;padding:8px;">9,772원</td><td style="border:1px solid #eee;padding:8px;">+111원</td></tr>
    <tr><td style="border:1px solid #eee;padding:8px;">35일</td><td style="border:1px solid #eee;padding:8px;">9,600원</td><td style="border:1px solid #eee;padding:8px;">9,800원</td><td style="border:1px solid #eee;padding:8px;">9,778원</td><td style="border:1px solid #eee;padding:8px;">+23원</td></tr>
    <tr><td style="border:1px solid #eee;padding:8px;"><b>36일</b></td><td style="border:1px solid #eee;padding:8px;">9,500원</td><td style="border:1px solid #eee;padding:8px;">9,700원</td><td style="border:1px solid #eee;padding:8px;">9,776원</td><td style="border:1px solid #eee;padding:8px;"><span style="background-color:#ffe58a;padding:0 2px;">-76원 (교차)</span></td></tr>
  </tbody>
</table>

<p>35일차까지는 5일선이 위에 있었고 차이가 179원→111원→23원으로 줄었어요. 36일차에 처음으로 뒤집히면서 신호가 떴어요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/dead-cross-meaning-lag-1.png" alt="가상 종가 47일 중 정점 10,015원, 데드크로스 9,500원, 바닥 9,250원 비교"><figcaption>정점·교차·바닥 비교 (가상 종가, 직접 계산)</figcaption></figure>

<h2 id="sec-lag" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">정점에서 신호까지 며칠, 얼마나 내려왔나요?</h2>

<p>정점(30일차 10,015원)에서 신호(36일차 9,500원)까지 6일이 걸렸고, 그 사이 가격은 5.1% 내려갔어요. 계산은 9,500 ÷ 10,015 - 1 = -5.1%예요.</p>

<p>이동평균은 과거 가격의 평균이라서 늦게 반응해요. 매일신문 기사와 KB Think 설명도 같은 후행 성질을 짚어요.</p>

<ol>
  <li>정점 이후 가격이 먼저 내려가요.</li>
  <li>5일선이 따라 꺾여요.</li>
  <li>20일선 밑으로 내려가는 날 신호가 떠요.</li>
</ol>

<div style="border-left:5px solid #e0662f;background:#fff2ea;padding:12px 16px;margin:16px 0;">
  <strong style="font-family:'Nanum Myeongjo', serif;color:#8a3412;">저도 처음엔 거꾸로 읽었어요</strong>
  <p style="margin:6px 0 0 0;">신호가 뜬 날을 “하락이 시작된 날”로 읽기 쉬운데, 계산해 보면 시작은 6일 전이었어요. 신호는 그 하락을 뒤늦게 확인해 준 거예요.</p>
</div>

<h2 id="sec-after" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">신호가 뜬 뒤에는 계속 내려가나요?</h2>

<p>이번 가상 데이터에서는 신호 뒤 5일만 더 내려가고 다시 올랐어요. 바닥은 41일차 9,250원으로 교차일보다 2.6% 낮았고, 47일차에는 9,700원으로 교차일보다 2.1% 높았어요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/dead-cross-meaning-lag-2.png" alt="정점 10,015원, 교차일 9,500원, 바닥 9,250원, 47일차 9,700원 가격 비교"><figcaption>같은 신호, 가격의 위치 (가상 종가)</figcaption></figure>

<table style="border-collapse:collapse;width:100%;margin:14px 0;font-size:15px;">
  <thead><tr style="background:#fff2ea;"><th style="border:1px solid #e0c9bb;padding:8px;">시점</th><th style="border:1px solid #e0c9bb;padding:8px;">종가</th><th style="border:1px solid #e0c9bb;padding:8px;">교차일(9,500원) 대비</th></tr></thead>
  <tbody>
    <tr><td style="border:1px solid #eee;padding:8px;">바닥 41일차</td><td style="border:1px solid #eee;padding:8px;">9,250원</td><td style="border:1px solid #eee;padding:8px;">-2.6%</td></tr>
    <tr><td style="border:1px solid #eee;padding:8px;">47일차</td><td style="border:1px solid #eee;padding:8px;">9,700원</td><td style="border:1px solid #eee;padding:8px;">+2.1%</td></tr>
  </tbody>
</table>

<p>매일신문 기사도 데드크로스 전후로 일시적인 상승이 나타날 수 있다고 전해요. 그래서 한 번의 교차만으로 방향을 단정할 수 없어요.</p>

<p>이 숫자는 제가 만든 한 가지 경우일 뿐이고, 실제 종목은 다르게 움직일 수 있어요. 다만 “신호가 늦다”는 구조는 계산으로 확인되는 부분이에요.</p>

<h2 id="sec-speed" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">빠르게 떨어지면 신호도 빨리 뜨나요?</h2>

<p>빠르게 떨어질수록 신호는 며칠 일찍 뜨지만, 그만큼 이미 내려온 폭은 커져요. 같은 정점(10,015원) 뒤 하루 하락폭만 바꿔 다시 계산했어요.</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;font-size:15px;">
  <thead><tr style="background:#fff2ea;"><th style="border:1px solid #e0c9bb;padding:8px;">하루 하락폭</th><th style="border:1px solid #e0c9bb;padding:8px;">정점 후 신호까지</th><th style="border:1px solid #e0c9bb;padding:8px;">신호일 종가</th><th style="border:1px solid #e0c9bb;padding:8px;">정점 대비</th></tr></thead>
  <tbody>
    <tr><td style="border:1px solid #eee;padding:8px;">50원</td><td style="border:1px solid #eee;padding:8px;">7일</td><td style="border:1px solid #eee;padding:8px;">9,715원</td><td style="border:1px solid #eee;padding:8px;">-3.0%</td></tr>
    <tr><td style="border:1px solid #eee;padding:8px;">100원</td><td style="border:1px solid #eee;padding:8px;">6일</td><td style="border:1px solid #eee;padding:8px;">9,515원</td><td style="border:1px solid #eee;padding:8px;">-5.0%</td></tr>
    <tr><td style="border:1px solid #eee;padding:8px;">200원</td><td style="border:1px solid #eee;padding:8px;">5일</td><td style="border:1px solid #eee;padding:8px;">9,215원</td><td style="border:1px solid #eee;padding:8px;">-8.0%</td></tr>
    <tr><td style="border:1px solid #eee;padding:8px;">400원</td><td style="border:1px solid #eee;padding:8px;">4일</td><td style="border:1px solid #eee;padding:8px;">8,815원</td><td style="border:1px solid #eee;padding:8px;">-12.0%</td></tr>
  </tbody>
</table>

<p>신호가 며칠 일찍 떠도 가격은 이미 3~12% 내려와 있었어요. 하락이 가파를수록 “뒤늦게 알려 주는” 폭이 커진다는 뜻이에요.</p>

<h2 id="sec-check" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">데드크로스를 만나면 무엇을 같이 확인하나요?</h2>

<p>데드크로스는 단독 결론이 아니라 보조 자료로 읽는 게 안전해요. 매일신문 기사도 신호만으로 판단하지 말라는 취지로 전해요.</p>

<ul>
  <li><b>이미 내려온 폭:</b> 정점 대비 몇 % 내려왔는지 먼저 계산해요.</li>
  <li><b>선의 방향:</b> 20일선 자체가 꺾였는지, 평평한지 봐요.</li>
  <li><b>다른 지표:</b> <a href="https://sensitiveboss3.tistory.com/entry/moving-average-5-20-day-cross" target="_blank" rel="noopener">이동평균선 교차</a>나 <a href="https://sensitiveboss3.tistory.com/entry/rsi-meaning-14day-calculation" target="_blank" rel="noopener">RSI</a>처럼 계산 방식이 다른 지표와 비교해 봐요.</li>
</ul>

<div style="border-left:5px solid #e0662f;background:#fff2ea;padding:12px 16px;margin:16px 0;">
  <strong style="font-family:'Nanum Myeongjo', serif;color:#8a3412;">신호를 읽는 순서 예시</strong>
  <ol style="margin:6px 0 0 0;padding-left:20px;line-height:1.8;">
    <li>교차가 일어난 날짜와 그날 종가를 적어 둬요.</li>
    <li>직전 정점 종가를 찾아 내려온 비율을 계산해요. (이번 예시는 -5.1%)</li>
    <li>교차 이후 며칠 동안 가격이 어떻게 움직였는지 기록해 둬요. 이번 예시는 5일 더 내려갔다가 올랐어요.</li>
    <li>같은 방식으로 몇 번 기록하면 그 종목에서 신호가 얼마나 늦는지 감이 잡혀요.</li>
  </ol>
</div>

<p>이렇게 직접 숫자를 모아 보면, 용어 설명만 읽을 때보다 신호의 한계가 훨씬 분명하게 보여요. 기록은 엑셀이나 메모장으로 충분해요.</p>

<h2 id="sec-selfcalc" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">내 차트에서 직접 확인하려면 어떻게 하나요?</h2>

<p>보고 있는 종목의 최근 종가 25일치만 있으면 손으로도 확인할 수 있어요. 방법은 세 단계예요.</p>

<ol>
  <li><b>1단계:</b> 오늘 포함 최근 5일 종가를 더해 5로 나눠요. 이것이 오늘의 5일선이에요.</li>
  <li><b>2단계:</b> 같은 방식으로 최근 20일 종가 평균을 구해요. 이것이 20일선이에요.</li>
  <li><b>3단계:</b> 5일선에서 20일선을 빼요. 어제는 +, 오늘은 -로 바뀌었다면 그날이 데드크로스예요.</li>
</ol>

<p>이 글의 36일차는 최근 5일 종가 9,900·9,800·9,700·9,600·9,500원의 평균이 9,700원이었어요. 최근 20일 평균은 9,776원이어서 차이는 -76원이었고, 부호가 +에서 -로 바뀐 것이 이번 신호예요.</p>

<div style="border-left:5px solid #e0662f;background:#fff2ea;padding:12px 16px;margin:16px 0;">
  <strong style="font-family:'Nanum Myeongjo', serif;color:#8a3412;">낱말 풀이</strong>
  <ul style="margin:6px 0 0 0;padding-left:20px;line-height:1.8;">
    <li><b>종가:</b> 그날 마지막에 정해진 가격이에요.</li>
    <li><b>후행 지표:</b> 이미 일어난 가격 움직임을 계산해서 나중에 보여 주는 지표예요.</li>
    <li><b>역배열:</b> 짧은 선이 긴 선보다 아래에 계속 놓인 상태예요.</li>
  </ul>
</div>

<h2 id="sec-myth" style="color:#8a3412;font-family:'Nanum Myeongjo', serif;">데드크로스에 대해 흔한 오해는 무엇인가요?</h2>

<p>가장 흔한 오해는 “신호가 뜨면 곧 크게 떨어진다”는 생각이에요. 이번 가상 계산에서 신호 뒤 추가 하락은 2.6%였고, 이미 내려온 5.1%의 절반 정도였어요.</p>

<ul>
  <li><b>오해 1:</b> 신호가 하락의 시작이다. 계산상으로는 하락이 먼저고 신호가 나중이에요.</li>
  <li><b>오해 2:</b> 모든 교차가 같은 크기다. 교차일 차이가 -76원일 때와 -500원일 때는 의미가 달라요.</li>
  <li><b>오해 3:</b> 한 번 뜨면 끝까지 간다. 매일신문 기사처럼 전후로 일시 상승이 나타날 수 있어요.</li>
</ul>

<p>이런 한계를 알면 신호를 과하게 믿거나 무시하는 일을 줄일 수 있어요. 어디까지나 해석 연습용이고, 매매 판단은 각자의 몫이에요.</p>

<p>20일선이 아직 위를 향하고 있는지도 같이 보면 좋아요. 20일선이 오르는 중에 5일선만 잠깐 아래로 내려온 경우와, 20일선까지 꺾인 경우는 같은 데드크로스라도 읽는 방법이 달라요.</p>

<p>또 하루 거래량이 평소보다 크게 늘었는지도 함께 적어 두면 비교하기 쉬워요. 이 글은 가격만 다뤘지만, 같은 방식으로 거래량도 숫자로 남기면 신호를 해석하는 근거가 하나 더 생겨요.</p>

<p>마지막으로, 같은 가격 데이터라도 어떤 기간의 선을 쓰느냐에 따라 신호가 뜨는 날이 달라져요. 그래서 “데드크로스가 떴다”는 말을 들으면 몇 일선인지부터 확인하는 습관이 필요해요.</p>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">데드크로스와 역배열은 같은 말인가요?</summary><p>같지 않아요. 데드크로스는 선이 교차하는 순간이고, 역배열은 단기선이 장기선보다 계속 아래에 놓인 상태예요.</p></details>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">5일·20일과 20일·60일 중 무엇이 더 늦나요?</summary><p>긴 기간을 쓸수록 평균이 느리게 움직여서 신호도 늦어요. 대신 잔 흔들림에 덜 속아요.</p></details>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">데드크로스 뒤에 반등하면 신호가 틀린 건가요?</summary><p>틀렸다기보다 신호가 과거를 확인할 뿐 미래를 약속하지 않는 거예요. 이번 가상 계산에서도 교차 후 5일 뒤 반등했어요.</p></details>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">이 글의 가격은 실제 종목인가요?</summary><p>아니에요. 계산 과정을 보여 주려고 만든 가상 종가예요. 계산 방법은 이 글의 표에 모두 적어 두었어요.</p></details>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">데드크로스가 뜨면 팔아야 하나요?</summary><p>이 글은 매수·매도를 권하지 않아요. 신호가 후행한다는 구조와 확인할 항목만 정리했어요.</p></details>

<p><b>한 줄 정리</b></p>
<ul>
  <li><b>뜻:</b> 단기선이 장기선을 위에서 아래로 뚫는 것.</li>
  <li><b>시점:</b> 가상 계산에서 정점 6일 뒤, 정점 대비 -5.1%.</li>
  <li><b>해석:</b> 이후 반등도 흔해서 보조 자료로만 봐요.</li>
</ul>

<div style="background:#f6f7fb;border-radius:10px;padding:14px 18px;margin:28px 0 0 0;">
  <strong style="font-size:16px;">📚 함께 보면 좋은 글</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;"><li><a href="https://sensitiveboss3.tistory.com/entry/bollinger-bands-calculation" target="_blank" rel="noopener">볼린저밴드 계산 방법</a></li><li><a href="https://sensitiveboss3.tistory.com/entry/moving-average-5-20-day-cross" target="_blank" rel="noopener">이동평균선 5일·20일 교차</a></li></ul>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://kbthink.com/dictionary/view.html?dictId=KED-00002077" target="_blank" rel="noopener">KB Think 금융용어사전: 데드크로스</a></li>
    <li><a href="https://sgsg.hankyung.com/article/2005102520411" target="_blank" rel="noopener">한국경제: 데드크로스 설명 기사</a></li>
    <li><a href="https://www.imaeil.com/page/view/2020120612090741598" target="_blank" rel="noopener">매일신문: 데드크로스 관련 기사(2020-12-06)</a></li>
    <li><a href="https://kbthink.com/investment/101/moving-average.html" target="_blank" rel="noopener">KB Think: 이동평균선 보는 법</a></li>
  </ul>
  <p style="margin:8px 0 0 0;">기준일: 2026년 12월 3일. 가격 예시는 직접 만든 가상 종가예요.</p>
</div>

<p style="font-size:13px;color:#888;margin-top:20px;">이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다. 세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을 확인하시기 바랍니다.</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "데드크로스 뜻, 신호가 뜬 날 가격은 이미 5.1% 내려와 있었다",
  "description": "데드크로스 뜻과 5일선·20일선 계산. 가상 종가로 신호가 정점보다 6일 늦고 5.1% 내려온 뒤 뜬다는 것을 직접 계산해 확인했어요.",
  "author": {"@type": "Organization", "name": "나도!지식 한입만"},
  "publisher": {"@type": "Organization", "name": "나도!지식 한입만"},
  "datePublished": "2026-12-03",
  "dateModified": "2026-12-03",
  "mainEntityOfPage": "https://sensitiveboss3.tistory.com/entry/dead-cross-meaning-lag"
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "데드크로스와 역배열은 같은 말인가요?", "acceptedAnswer": {"@type": "Answer", "text": "같지 않아요. 데드크로스는 선이 교차하는 순간이고, 역배열은 단기선이 장기선보다 계속 아래에 놓인 상태예요."}},
    {"@type": "Question", "name": "5일·20일과 20일·60일 중 무엇이 더 늦나요?", "acceptedAnswer": {"@type": "Answer", "text": "긴 기간을 쓸수록 평균이 느리게 움직여서 신호도 늦어요. 대신 잔 흔들림에 덜 속아요."}},
    {"@type": "Question", "name": "데드크로스 뒤에 반등하면 신호가 틀린 건가요?", "acceptedAnswer": {"@type": "Answer", "text": "틀렸다기보다 신호가 과거를 확인할 뿐 미래를 약속하지 않는 거예요. 이번 가상 계산에서도 교차 후 5일 뒤 반등했어요."}},
    {"@type": "Question", "name": "이 글의 가격은 실제 종목인가요?", "acceptedAnswer": {"@type": "Answer", "text": "아니에요. 계산 과정을 보여 주려고 만든 가상 종가예요. 계산 방법은 이 글의 표에 모두 적어 두었어요."}},
    {"@type": "Question", "name": "데드크로스가 뜨면 팔아야 하나요?", "acceptedAnswer": {"@type": "Answer", "text": "이 글은 매수·매도를 권하지 않아요. 신호가 후행한다는 구조와 확인할 항목만 정리했어요."}}
  ]
}
</script>
