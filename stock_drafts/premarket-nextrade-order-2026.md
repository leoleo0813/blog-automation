---
keyword: 프리마켓
title: 프리마켓 주문 방법 2026, 시장가는 안 되고 지정가만
slug: premarket-nextrade-order-2026
track: chart
skin: blueprint
theme: forest
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 5740 (PC 980 / 모바일 4760)
gate1_pass: true (2026-12-21 실측)
serp_check: |
  [2026-12-21] 상위는 증권사 NXT 안내·언론 해설·넥스트레이드 소개. 거래시간(08:00~08:50) 안내는 많지만,
  프리마켓에서 쓸 수 있는 주문 유형, 호가가 얇을 때 체결이 어떻게 갈리는지를 숫자로 보여 주고 미체결 처리(GTP)까지 묶은 글은 드묾.
unique_asset: |
  (a) 전일 종가 10,000·30,000·50,000원별 ±30% 가격 범위 직접 계산, (b) 100주 지정가 주문이 호가 3단계에서 체결되는 과정 계산(평균 10,500원 vs 11,110원, +5.8%),
  (c) 프리·메인·애프터 구간 길이 비교(50·380·260분), (d) 주문 전 확인 순서.
primary_source: |
  - 프리마켓 08:00~08:50, 메인 09:00:30~15:20, 애프터 15:40~20:00, 프리마켓 주문 유형 3종·시장가 불가, 가격제한폭 ±30%: 신한투자증권 NXT 가이드 + 출범 보도 일치.
  - GTP(프리마켓 종료 시 미체결 자동 취소, 선택 옵션) 2026-09-14 도입: SBS Biz 2026-09-02 기사 + 검색 보도 일치.
  - 미국 프리마켓 04:00~09:30(뉴욕), 한국 18:00~23:30(서머타임 아닐 때)·17:00~22:30(서머타임): 증권사 안내 일치.
  - 넥스트레이드 공식 사이트는 접근 차단(403)으로 직접 확인하지 못함. 동적 VI 등 출처가 엇갈린 항목은 본문에 쓰지 않음.
  - 호가·주문 금액은 모두 가정 수치로 직접 계산한 값이며 실제 종목의 값이 아님.
기준일: 2026-12-21
tags: 프리마켓, 프리마켓 시간, 넥스트레이드 프리마켓, 프리마켓 주문 방법, 프리마켓 시장가, 프리마켓 지정가, GTP 주문, 미국 프리마켓, 애프터마켓, 주식 거래시간
gate_pass: true
gate_pass_note: |
  게이트1 5,740 통과. 게이트2 시간 안내 위주 상위 대비 주문 유형·체결 계산으로 정보이득. 게이트4 증권사 안내와 언론 보도 일치, 공식 사이트 미확인은 본문에 명시.
self_check: |
  [2026-12-21] chart 트랙. 한눈요약형·blueprint 그림 3장·forest 테마. 기존 nextrade-trading-hours-tax(뜻·세금)와는 주문 방법·체결 위험으로 각도를 달리하고 내부 링크로 연결.
refresh_due: 2027-01-20
refresh_reason: "넥스트레이드 프리마켓 주문·가격 안정장치 제도 변경 여부 확인"
figure_plan: "3장(blueprint·forest): 1 하루 세 구간 길이 막대 / 2 프리·메인 주문 유형 비교 / 3 프리마켓 이후 미체결 처리 단계"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-21</p>

<p>프리마켓에서 시장가 주문을 넣을 수 있을까요? 그리고 아침 8시에 낸 주문이 안 팔리면 9시 정규장으로 넘어갈까요?</p>

<p>넥스트레이드 프리마켓은 08:00~08:50에 열리고, <span style="background-color:#ffe58a;padding:0 2px;">프리마켓에서는 지정가·최유리·최우선 지정가만 쓸 수 있고 시장가는 안 돼요.</span> 안 팔린 주문의 처리는 선택한 옵션에 따라 달라서 아래에서 나눠 설명해요.</p>

<table class="ly-oneview" style="width:100%;border-collapse:collapse;margin:16px 0;">
<caption style="text-align:left;font-weight:700;color:#8a3412;padding:6px 0;">한눈에 보기 (2026년 12월 기준)</caption>
<tbody>
<tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">프리마켓 시간</th><td style="border:1px solid #ddd;padding:8px;">08:00~08:50 (50분)</td></tr>
<tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">쓸 수 있는 주문</th><td style="border:1px solid #ddd;padding:8px;">일반 지정가, 최유리 지정가, 최우선 지정가</td></tr>
<tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">가격 범위</th><td style="border:1px solid #ddd;padding:8px;">전일 종가 대비 ±30%</td></tr>
<tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">미체결 주문</th><td style="border:1px solid #ddd;padding:8px;">기존 방식은 정규장으로 이월, GTP를 고르면 08:50에 자동 취소</td></tr>
<tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">미국 프리마켓</th><td style="border:1px solid #ddd;padding:8px;">한국 시간 18:00~23:30 (서머타임 아닐 때, 증권사마다 다를 수 있음)</td></tr>
</tbody>
</table>

<div style="border:2px dashed #e0662f;background:#fff2ea;padding:12px 16px;margin:16px 0;">
<p style="margin:0 0 6px 0;font-family:'Noto Serif KR', serif;font-weight:700;color:#8a3412;">먼저 알아 둘 점</p>
<p style="margin:0;">넥스트레이드 공식 사이트는 이번 확인 때 접속이 막혀 읽지 못했어요. 시간·주문 유형은 증권사 안내와 언론 보도가 같은 값일 때만 적었고, 출처가 엇갈린 가격 안정장치 내용은 뺐어요.</p>
</div>

<p style="margin:20px 0 6px 0;font-weight:700;">차례</p>
<ul>
  <li>프리마켓은 무엇이고 정규장과 뭐가 다른가요?</li>
  <li>프리마켓에서 쓸 수 있는 주문은 무엇인가요?</li>
  <li>호가가 얇으면 100주 주문은 어떻게 체결되나요?</li>
  <li>가격은 어디까지 움직일 수 있나요?</li>
  <li>안 팔린 주문은 정규장으로 넘어가나요?</li>
  <li>미국 주식의 프리마켓은 한국에서 몇 시인가요?</li>
  <li>주문 전에 무엇을 확인해야 하나요?</li>
  <li>프리마켓에서 시장가를 쓰려 하면 어떻게 되나요?</li>
</ul>

<h2 id="sec-what" style="color:#8a3412;font-family:'Noto Serif KR', serif;">1. 프리마켓은 무엇이고 정규장과 뭐가 다른가요?</h2>

<p>프리마켓은 정규장이 열리기 전에 먼저 주식을 사고팔 수 있는 거래 시간이에요. 넥스트레이드에서는 08:00~08:50이 프리마켓이고, 신한투자증권 안내 기준으로 메인마켓은 09:00:30~15:20, 애프터마켓은 15:40~20:00이에요.</p>

<p>15:30~15:40에는 애프터마켓의 시가를 정하는 단일가 구간이 따로 있어요. 하루 전체로는 08:00부터 20:00까지 12시간이 열려 있는 셈이에요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/premarket-nextrade-order-2026-1.png" alt="넥스트레이드 프리마켓 50분, 메인마켓 약 380분, 애프터마켓 260분을 비교한 막대 그림"><figcaption>세 구간 중 프리마켓이 가장 짧아요(메인·애프터는 반올림한 값).</figcaption></figure>

<p>길이가 짧다는 건 참여하는 주문도 적을 수 있다는 뜻이에요. 그래서 같은 종목이라도 정규장보다 사려는 값과 팔려는 값 사이가 벌어질 수 있어요.</p>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">프리마켓이 한국거래소 시간외거래와 같은가요?</summary>
<p>같지 않아요. 한국거래소의 시간외거래와 넥스트레이드의 프리·애프터마켓은 서로 다른 시장이고, 주문 유형도 달라요. 이 글의 내용은 넥스트레이드 기준이에요.</p>
<p>넥스트레이드 자체의 뜻과 세금 차이는 아래 관련 글에서 따로 다뤘어요.</p>
</details>

<h2 id="sec-order" style="color:#8a3412;font-family:'Noto Serif KR', serif;">2. 프리마켓에서 쓸 수 있는 주문은 무엇인가요?</h2>

<p>프리마켓에서는 일반 지정가, 최유리 지정가, 최우선 지정가 세 가지만 쓸 수 있고 시장가는 안 돼요. 신한투자증권 안내에는 넥스트레이드에서 일반 시장가 주문이 불가능하다고 적혀 있어요.</p>

<ul>
  <li><b>일반 지정가</b>: 내가 정한 가격으로만 사고팔아요.</li>
  <li><b>최유리 지정가</b>: 상대편에서 가장 유리한 가격에 맞춰 주문해요.</li>
  <li><b>최우선 지정가</b>: 내 쪽에서 가장 앞선 호가에 줄을 서요.</li>
</ul>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/premarket-nextrade-order-2026-2.png" alt="프리마켓은 지정가 3종만 가능하고 메인마켓은 시장가 IOC·FOK와 중간가, 스톱지정가까지 가능하다는 비교 그림"><figcaption>메인마켓에서만 시장가 IOC·FOK, 중간가, 스톱지정가를 쓸 수 있어요.</figcaption></figure>

<p>메인마켓에서는 시장가 IOC·FOK(즉시 체결되지 않으면 취소되는 방식), 중간가, 스톱지정가까지 쓸 수 있어요. 프리마켓의 선택지가 좁은 이유는 호가가 얇아 값이 크게 튈 수 있기 때문이에요.</p>

<h2 id="sec-fill" style="color:#8a3412;font-family:'Noto Serif KR', serif;">3. 호가가 얇으면 100주 주문은 어떻게 체결되나요?</h2>

<p>호가가 얇으면 내가 건 가격에서는 일부만 체결되고, 나머지를 채우려면 더 비싼 값을 받아들여야 해요. 아래는 실제 종목이 아니라 제가 가정한 호가로 직접 계산한 예시예요.</p>

<table style="width:100%;border-collapse:collapse;margin:16px 0;">
<caption style="text-align:left;font-weight:700;color:#8a3412;padding:6px 0;">가정: 100주를 사려는데 팔려는 호가가 이렇게 쌓여 있어요</caption>
<thead><tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">팔려는 가격</th><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">수량</th><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">누적 금액</th></tr></thead>
<tbody>
<tr><td style="border:1px solid #ddd;padding:8px;">10,500원</td><td style="border:1px solid #ddd;padding:8px;">30주</td><td style="border:1px solid #ddd;padding:8px;">315,000원</td></tr>
<tr><td style="border:1px solid #ddd;padding:8px;">11,200원</td><td style="border:1px solid #ddd;padding:8px;">50주</td><td style="border:1px solid #ddd;padding:8px;">875,000원</td></tr>
<tr><td style="border:1px solid #ddd;padding:8px;">11,800원</td><td style="border:1px solid #ddd;padding:8px;">200주</td><td style="border:1px solid #ddd;padding:8px;">1,111,000원 (100주 완성 시)</td></tr>
</tbody>
</table>

<ol>
  <li>10,500원에 100주 지정가를 걸면 30주만 체결돼요(315,000원). 나머지 70주는 미체결로 남아요.</li>
  <li>100주를 전부 채우려고 11,800원까지 올려 걸면 30주(10,500원) + 50주(11,200원) + 20주(11,800원)가 체결돼요.</li>
  <li>이때 총액은 315,000 + 560,000 + 236,000 = 1,111,000원, 평균은 1주에 11,110원이에요.</li>
</ol>

<p><span style="background-color:#ffe58a;padding:0 2px;">첫 호가 10,500원보다 평균 610원(약 5.8%) 더 비싸게 산 셈이에요.</span> 지정가는 "여기까지만 낸다"는 상한선을 정해 주기 때문에, 시장가처럼 끝없이 올라가는 일은 막아 줘요.</p>

<p>다만 지정가를 높게 걸수록 위 예시처럼 평균 가격이 올라가요. 상한선은 내가 감당할 수 있는 가격으로 정해야 해요.</p>

<h2 id="sec-limit" style="color:#8a3412;font-family:'Noto Serif KR', serif;">4. 가격은 어디까지 움직일 수 있나요?</h2>

<p>개별 종목의 가격 범위는 전일 종가 대비 ±30%예요. 신한투자증권 안내에는 이 범위가 한국거래소와 넥스트레이드에서 같게 적혀 있어요.</p>

<table style="width:100%;border-collapse:collapse;margin:16px 0;">
<caption style="text-align:left;font-weight:700;color:#8a3412;padding:6px 0;">전일 종가별 하루 가격 범위 (직접 계산)</caption>
<thead><tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">전일 종가</th><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">하한(-30%)</th><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">상한(+30%)</th></tr></thead>
<tbody>
<tr><td style="border:1px solid #ddd;padding:8px;">10,000원</td><td style="border:1px solid #ddd;padding:8px;">7,000원</td><td style="border:1px solid #ddd;padding:8px;">13,000원</td></tr>
<tr><td style="border:1px solid #ddd;padding:8px;">30,000원</td><td style="border:1px solid #ddd;padding:8px;">21,000원</td><td style="border:1px solid #ddd;padding:8px;">39,000원</td></tr>
<tr><td style="border:1px solid #ddd;padding:8px;">50,000원</td><td style="border:1px solid #ddd;padding:8px;">35,000원</td><td style="border:1px solid #ddd;padding:8px;">65,000원</td></tr>
</tbody>
</table>

<p>종가 50,000원짜리 종목은 하루에 35,000~65,000원 사이에서 움직일 수 있어요. 프리마켓 50분 안에 이 범위 끝까지 갈 수도 있다는 뜻이라, 호가가 얇은 시간에는 숫자를 꼭 확인하고 주문해야 해요.</p>

<p>호가 단위로 올림·내림이 되는 실제 상·하한가는 이 계산값과 조금 다를 수 있어요. 정확한 값은 증권사 앱의 종목 화면에서 확인해요.</p>

<h2 id="sec-carry" style="color:#8a3412;font-family:'Noto Serif KR', serif;">5. 안 팔린 주문은 정규장으로 넘어가나요?</h2>

<p>기존 방식에서는 프리마켓의 미체결 주문이 정규장으로 이어지고, 2026년 9월 14일부터 추가된 GTP를 고르면 프리마켓이 끝날 때 자동으로 취소돼요. SBS Biz 2026년 9월 2일 보도에 따르면 이 옵션은 강제가 아니고 투자자가 선택해요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/premarket-nextrade-order-2026-3.png" alt="08:00 프리마켓 주문 시작, 08:50 종료, GTP를 고르면 자동 취소, 기존 방식은 정규장으로 이월되는 4단계"><figcaption>GTP는 프리마켓 전용 주문(Good Till Pre-market)이에요.</figcaption></figure>

<ul>
  <li><b>기존 방식</b>: 프리마켓에서 못 산 주문이 정규장(그리고 애프터마켓)으로 이어져요.</li>
  <li><b>GTP</b>: 08:50에 남은 주문을 한꺼번에 취소해서, 정규장에서 원치 않는 가격에 체결되는 일을 막아요.</li>
</ul>

<p>내가 어떤 방식으로 주문했는지 모르면, 9시 이후에 의도하지 않은 체결이 생길 수 있어요. 증권사 앱에서 주문 유형 이름(GTP 표시)이 보이는지 한 번 확인해 두세요.</p>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">증권사마다 GTP를 지원하는 시점이 같은가요?</summary>
<p>이번 확인에서는 증권사별 지원 시점을 찾지 못했어요. 앱에서 GTP 주문 유형이 보이는지, 증권사 공지에 안내가 있는지 직접 확인해야 해요.</p>
</details>

<h2 id="sec-us" style="color:#8a3412;font-family:'Noto Serif KR', serif;">6. 미국 주식의 프리마켓은 한국에서 몇 시인가요?</h2>

<p>미국 프리마켓은 뉴욕 시간 04:00~09:30이고, 한국 시간으로는 서머타임이 아닐 때 18:00~23:30이에요. 서머타임 기간에는 한 시간 당겨져 17:00~22:30이에요.</p>

<ul>
  <li>2026년 11월 1일에 서머타임이 끝났으니, 2026년 12월 현재는 18:00~23:30 기준이에요.</li>
  <li>증권사마다 주문을 받는 시작 시각이 다를 수 있어요.</li>
  <li>국내 넥스트레이드 프리마켓과 규정이 달라서, 시장가 가능 여부도 증권사 안내를 따로 봐야 해요.</li>
</ul>

<p>미국 장 시간 전체는 <a href="https://sensitiveboss3.tistory.com/entry/us-stock-trading-hours-korea-time" target="_blank" rel="noopener">미국주식 거래시간 한국시간 정리</a>에 따로 적어 두었어요.</p>

<h2 id="sec-check" style="color:#8a3412;font-family:'Noto Serif KR', serif;">7. 주문 전에 무엇을 확인해야 하나요?</h2>

<p>처음이라면 "시간 → 주문 유형 → 가격 상한 → 미체결 처리" 순서로 네 가지만 확인하면 돼요.</p>

<ol>
  <li>지금이 08:00~08:50 안인지 확인해요.</li>
  <li>주문 유형을 지정가로 고르고, 시장가 칸이 없는 것을 확인해요.</li>
  <li>현재 호가 수량을 보고, 내 주문 수량이 첫 호가보다 많은지 봐요.</li>
  <li>미체결 주문이 정규장으로 이어지는지(기존 방식), 자동 취소되는지(GTP) 정해요.</li>
</ol>

<table style="width:100%;border-collapse:collapse;margin:16px 0;">
<caption style="text-align:left;font-weight:700;color:#8a3412;padding:6px 0;">한 번 더 요약 (2026년 12월 기준)</caption>
<thead><tr><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">확인할 것</th><th style="background:#fff2ea;border:1px solid #ddd;padding:8px;">내용</th></tr></thead>
<tbody>
<tr><td style="border:1px solid #ddd;padding:8px;">시간</td><td style="border:1px solid #ddd;padding:8px;">08:00~08:50</td></tr>
<tr><td style="border:1px solid #ddd;padding:8px;">주문</td><td style="border:1px solid #ddd;padding:8px;">지정가 3종, 시장가 불가</td></tr>
<tr><td style="border:1px solid #ddd;padding:8px;">가격</td><td style="border:1px solid #ddd;padding:8px;">전일 종가 ±30%</td></tr>
<tr><td style="border:1px solid #ddd;padding:8px;">미체결</td><td style="border:1px solid #ddd;padding:8px;">이월 또는 GTP 취소 중 선택</td></tr>
</tbody>
</table>

<p>제도는 바뀔 수 있어요. 넥스트레이드 안내와 이용 중인 증권사 공지에서 최신 내용을 한 번 더 보세요. 거래소 구분과 세금은 <a href="https://sensitiveboss3.tistory.com/entry/nextrade-trading-hours-tax" target="_blank" rel="noopener">넥스트레이드 뜻과 거래시간 세금 차이</a>에서에서 이어서 볼 수 있어요.</p>

<p><b>함께 보면 좋은 글</b></p>
<ul>
  <li><a href="https://sensitiveboss3.tistory.com/entry/nextrade-trading-hours-tax" target="_blank" rel="noopener">넥스트레이드 뜻과 거래시간 세금 차이</a></li>
  <li><a href="https://sensitiveboss3.tistory.com/entry/us-stock-trading-hours-korea-time" target="_blank" rel="noopener">미국주식 거래시간 한국시간, 11월 1일부터 바뀌는 시간</a></li>
  <li><a href="https://sensitiveboss3.tistory.com/entry/call-auction-order-priority" target="_blank" rel="noopener">동시호가 뜻과 매매체결 우선순위</a></li>
</ul>

<h2 id="sec-faq" style="color:#8a3412;font-family:'Noto Serif KR', serif;">8. 프리마켓에서 시장가를 쓰려 하면 어떻게 되나요?</h2>

<p>시장가는 선택지에 나오지 않아요. 아래는 그 밖에 자주 묻는 것들이에요.</p>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">프리마켓은 몇 시부터 몇 시까지인가요?</summary>
<p>넥스트레이드는 08:00~08:50이에요. 신한투자증권 안내와 2026년 9월 보도가 같은 시간을 적고 있어요.</p>
</details>
<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">프리마켓에서 낸 주문이 정규장에서 체결될 수도 있나요?</summary>
<p>기존 방식으로 냈다면 그럴 수 있어요. 프리마켓에서 끝내고 싶다면 GTP처럼 프리마켓 종료 때 취소되는 옵션을 골라야 해요.</p>
</details>
<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">프리마켓 가격이 정규장 가격이 되나요?</summary>
<p>그렇게 정해져 있다고 확인한 자료는 없어요. 다만 가격 범위의 기준이 되는 것은 전일 종가라는 점은 확인했어요.</p>
</details>
<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">미국 프리마켓도 시장가가 안 되나요?</summary>
<p>이번 확인에서는 미국 프리마켓의 주문 제한을 증권사별로 확인하지 못했어요. 이용하는 증권사 안내를 직접 보세요.</p>
</details>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처 (2026-12-21 확인):
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://open.shinhansec.com/mobilealpha/html/CS/NXTPolicyGuide_v2.html" target="_blank" rel="noopener">신한투자증권 - 대체거래소(NXT) 가이드 ① 제도</a></li>
    <li><a href="https://biz.sbs.co.kr/amp/article/20000332328" target="_blank" rel="noopener">SBS Biz - 프리마켓 끝나면 자동 취소…NXT 새 주문 나온다 (2026-09-02)</a></li>
    <li><a href="https://www.daolsecurities.com/customer/usage/guideTradetime05.jsp" target="_blank" rel="noopener">다올투자증권 - 해외주식 거래시간 안내</a></li>
  </ul>
</div>

<p style="font-size:13px;color:#666;margin-top:16px;">이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다. 세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을 확인하시기 바랍니다.</p>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","headline":"프리마켓 주문 방법 2026, 시장가는 안 되고 지정가만","description":"넥스트레이드 프리마켓은 08:00~08:50, 지정가 3종만 가능하고 시장가는 안 됩니다. 호가가 얇을 때 체결 계산과 미체결 처리(GTP)를 정리했습니다.","author":{"@type":"Person","name":"나도!지식 한입만"},"publisher":{"@type":"Organization","name":"나도!지식 한입만"},"datePublished":"2026-12-21","dateModified":"2026-12-21","mainEntityOfPage":"https://sensitiveboss3.tistory.com/entry/premarket-nextrade-order-2026"}
</script>
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"프리마켓은 몇 시부터 몇 시까지인가요?","acceptedAnswer":{"@type":"Answer","text":"넥스트레이드는 08:00~08:50입니다."}},{"@type":"Question","name":"프리마켓에서 낸 주문이 정규장에서 체결될 수도 있나요?","acceptedAnswer":{"@type":"Answer","text":"기존 방식으로 냈다면 그럴 수 있습니다. 프리마켓 종료 때 취소되는 GTP를 고르면 이월되지 않습니다."}},{"@type":"Question","name":"프리마켓 가격이 정규장 가격이 되나요?","acceptedAnswer":{"@type":"Answer","text":"그렇게 정해져 있다고 확인한 자료는 없습니다. 가격 범위의 기준은 전일 종가입니다."}},{"@type":"Question","name":"미국 프리마켓도 시장가가 안 되나요?","acceptedAnswer":{"@type":"Answer","text":"증권사별 안내를 확인하지 못했습니다. 이용하는 증권사 안내를 직접 확인해야 합니다."}}]}
</script>
