---
keyword: 무상증자
title: 무상증자 뜻과 권리락 기준가 계산
slug: bonus-issue-free-shares-ex-rights
track: chart
theme: forest
skin: editorial
thumb_style: editorial
thumb_title: 무상증자|권리락 계산
thumb_note: 100주가 150주 되면 평가액은?
thumb_art: chart
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 3170 (PC 900 / 모바일 2270)
gate1_pass: true (2026-12-10 실측)
serp_check: |
  [2026-12-10] 상위는 증권 용어 사전, 언론 기사, 개인 블로그의 '무상증자 호재' 글. 뜻과 일정은 많지만,
  같은 가상 숫자로 증자 비율별 권리락 기준가·평단 변화를 한 번에 계산해 보여 주는 글은 드묾.
unique_asset: |
  (a) 가상 기준가 20,000원·100주로 +20%·+50%·+100% 증자 시 권리락 기준가(16,667/13,333/10,000원)·주식 수(120/150/200주) 직접 계산,
  (b) 평단 20,000원 → 13,333원 변화, (c) 가상 날짜 기준 매수 마감·권리락일·기준일 순서, (d) 단주 계산 예(55주 × 0.5).
primary_source: |
  - 무상증자 = 준비금을 자본금에 전입해 납입 없이 신주 발행, 이사회 결의 원칙: 상법 제461조(korea.legal 법령 해설·BKL 뉴스레터 일치).
  - 권리락 기준가 = 기준주가 ÷ (1+증자비율), 신주배정기준일 2영업일 전 매수 마감(결제 T+2): 언론·해설 일치. 한국거래소 KIND 원문은 자동 접근 불가 → 개별 일정은 KIND 공시 확인으로 안내.
  - 금융위 주식권리일정정보 오픈API(한국예탁결제원 자료, data.go.kr)로 권리 일정 조회 가능.
  - 금액·주식 수는 모두 직접 산수 계산(가상 숫자, 실제 종목 아님).
기준일: 2026-12-10
tags: 무상증자, 무상증자 뜻, 권리락, 권리락 기준가, 신주배정기준일, 무상증자 계산, 신주 상장, 주식 용어, 의제배당
gate_pass: true
gate_pass_note: |
  게이트1 3,170 통과. 게이트2 증자 비율별 계산표로 정보이득. 게이트4: 상법 조문 해설 2곳 일치 + 직접 계산, KIND 원문은 확인처로만 안내. 특정 종목·방향 예측 없음.
self_check: |
  [2026-12-10] 차트 편. 리포트형, 사례형 도입, 비교 중심, 해요체, 바다색(주색 #1f6feb) + forest 그림 테마. 종목 추천·목표가·방향 예측 없음.
  계산 검산: 20,000÷1.2=16,666.7 / ÷1.5=13,333.3 / ÷2=10,000, 150×13,333.3=2,000,000.
refresh_due: 2027-06-10
refresh_reason: "상법·거래소 규정 변경 여부 확인, 권리락·유상증자 글과 상호 링크"
figure_plan: "3장(editorial): 1 steps 일정 / 2 bars 주식 수 변화 / 3 compare 증자 비율별"
style: "리포트형 · 사례형 도입 · 비교 중심 · editorial · 바다색 · 나눔명조 · 목차 없음 · FAQ 4개(결론 뒤) · 카드형 관련 글"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-10</p>

<p class="ly-report" style="display:inline-block;background:#eef5ff;color:#163d7a;font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;">기준일 2026-12-10 · 상법 제461조·거래소 결제 기준</p>

<p>가상의 직장인 A씨는 보유 종목이 "1주당 0.5주 무상증자"를 공시했다는 알림을 받았어요. 주식이 공짜로 늘어난다니 이득 같은데, 다음 날 주가가 뚝 내려가 있어서 당황했어요. 이 글의 A씨와 숫자는 모두 이해를 돕기 위해 지어낸 가상 사례예요.</p>

<p>먼저 답부터 드릴게요. <span style="background-color:#fff3a3;padding:0 2px;">무상증자는 주식 수만 늘어나고 내 평가액은 그대로인 제도</span>예요. 주식 수가 늘어난 만큼 기준가가 내려가는 것이 권리락이에요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/bonus-issue-free-shares-ex-rights-3.png" alt="증자 비율 20%, 50%, 100%일 때 권리락 기준가와 주식 수 비교"><figcaption>가상 기준가 20,000원, 100주 보유 기준 증자 비율별 비교</figcaption></figure>

<h2 id="sec-meaning" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">무상증자는 무슨 뜻인가요</h2>
<p>무상증자는 회사가 쌓아 둔 준비금을 자본금으로 옮기고, 그 금액만큼 새 주식을 주주에게 공짜로 나눠 주는 일이에요. 정의 문장으로 줄이면 <span style="background-color:#fff3a3;padding:0 2px;">무상증자란 준비금을 자본금에 전입해 주금 납입 없이 신주를 발행하는 것</span>이에요. 근거는 상법 제461조예요.</p>
<p>회사 돈이 밖에서 들어오는 게 아니라, 회사 안에서 장부 항목만 옮기는 거예요. 그래서 회사 전체 가치는 그대로이고 주식 수만 늘어요.</p>
<ul>
  <li>재원은 자본준비금이나 이익준비금 같은 준비금이에요.</li>
  <li>결정은 원칙적으로 이사회가 하고, 정관에 따라 주주총회가 할 수도 있어요.</li>
  <li>주주는 돈을 내지 않아요. 유상증자와 가장 큰 차이예요.</li>
</ul>

<div style="display:flex;flex-wrap:wrap;gap:12px;margin:16px 0;">
  <div style="flex:1 1 220px;border-top:4px solid #2b8a3e;padding:10px 12px;background:#f4faf5;"><b>좋은 점</b>
    <ul style="margin:6px 0 0 0;padding-left:18px;"><li>내 돈을 더 내지 않고 주식 수가 늘어요.</li><li>주식 수가 늘면 거래가 더 활발해질 수 있어요.</li></ul></div>
  <div style="flex:1 1 220px;border-top:4px solid #e8590c;padding:10px 12px;background:#fff6ef;"><b>주의할 점</b>
    <ul style="margin:6px 0 0 0;padding-left:18px;"><li>평가액은 그대로라서 그 자체로 이익은 아니에요.</li><li>권리락 뒤 주가가 어떻게 움직일지는 알 수 없어요.</li></ul></div>
</div>

<h2 id="sec-dates" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">신주를 받으려면 언제까지 사야 하나요</h2>
<p>신주배정기준일에 주주명부에 이름이 올라 있어야 하고, 주식 결제가 이틀 걸려서 기준일의 2영업일 전까지 사야 해요. 기준일 전 영업일이 권리락일이에요.</p>
<p>기준일이 12월 17일(수)이라고 가정하고 순서를 보면 이렇게 돼요(날짜는 가상이에요).</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/bonus-issue-free-shares-ex-rights-1.png" alt="무상증자 일정: 매수 마감, 권리락일, 신주배정기준일, 신주 상장 순서"><figcaption>기준일 12월 17일을 가정한 일정 순서(가상)</figcaption></figure>

<ul>
  <li>12월 15일(월): 이날 사야 결제가 17일에 끝나서 신주를 받을 수 있어요.</li>
  <li>12월 16일(화): 권리락일이에요. 이날 사면 신주를 받을 수 없어요.</li>
  <li>12월 17일(수): 신주배정기준일이에요.</li>
</ul>
<p>회사는 이사회 결의로 정했다면 기준일 2주 전에 이를 공고해야 해요. 실제 일정은 종목마다 달라서 <a href="https://kind.krx.co.kr" target="_blank" rel="noopener">한국거래소 KIND</a>의 공시 원문에서 확인해야 해요.</p>

<h2 id="sec-calc" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">권리락 기준가는 어떻게 계산하나요</h2>
<p>무상증자의 권리락 기준가는 기준주가를 (1 + 증자비율)로 나눈 값이에요. 기준주가는 권리락 전날의 종가를 쓴다고 이해하면 돼요.</p>
<div style="border:2px solid #163d7a;padding:12px 16px;margin:18px 0;"><b>계산 따라 하기(가상)</b><br>기준주가 20,000원, 1주당 0.5주 배정이면 증자비율은 50%예요.<br>20,000 ÷ (1 + 0.5) = 약 13,333원이에요.<br>실제 기준가는 거래소 호가 단위에 맞춰 조금 달라질 수 있어요.</div>
<p>A씨가 본 "주가 하락"이 바로 이거예요. 가격이 내려간 게 아니라 주식 수가 늘어서 기준가가 조정된 거예요.</p>

<h2 id="sec-ratio" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">증자 비율이 다르면 얼마나 달라지나요</h2>
<p>비율이 클수록 기준가는 더 많이 낮아지고 주식 수는 더 많이 늘지만, 평가액은 어느 경우에도 같아요. 기준가 20,000원에 100주(2,000,000원)를 든 가상 사례로 비교했어요.</p>
<table style="border-collapse:collapse;width:100%;margin:12px 0;">
  <thead><tr style="background:#eef5ff;color:#163d7a;"><th style="border:1px solid #ccd;padding:6px;">배정 비율</th><th style="border:1px solid #ccd;padding:6px;">권리락 기준가</th><th style="border:1px solid #ccd;padding:6px;">주식 수</th><th style="border:1px solid #ccd;padding:6px;">평가액</th></tr></thead>
  <tbody>
    <tr><td style="border:1px solid #ccd;padding:6px;">1주당 0.2주</td><td style="border:1px solid #ccd;padding:6px;">약 16,667원</td><td style="border:1px solid #ccd;padding:6px;">120주</td><td style="border:1px solid #ccd;padding:6px;">2,000,000원</td></tr>
    <tr><td style="border:1px solid #ccd;padding:6px;">1주당 0.5주</td><td style="border:1px solid #ccd;padding:6px;">약 13,333원</td><td style="border:1px solid #ccd;padding:6px;">150주</td><td style="border:1px solid #ccd;padding:6px;">2,000,000원</td></tr>
    <tr><td style="border:1px solid #ccd;padding:6px;">1주당 1주</td><td style="border:1px solid #ccd;padding:6px;">10,000원</td><td style="border:1px solid #ccd;padding:6px;">200주</td><td style="border:1px solid #ccd;padding:6px;">2,000,000원</td></tr>
  </tbody>
</table>
<p>표의 평가액은 기준가 × 주식 수로 계산했고, 소수점 아래 오차는 무시했어요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/bonus-issue-free-shares-ex-rights-2.png" alt="1주당 0.5주 배정 시 100주가 150주로 늘어나는 그림"><figcaption>주식 수는 늘고 평가액은 그대로예요(가상)</figcaption></figure>

<h2 id="sec-avg" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">내 평단과 주식 수는 어떻게 바뀌나요</h2>
<p>평균 매수 단가도 같은 비율로 내려가요. 평단 20,000원에 100주를 샀다면 증자 뒤에는 약 13,333원에 150주가 되는 셈이에요.</p>
<ul>
  <li>증자 전 총 매수금액은 20,000원 × 100주 = 2,000,000원이에요.</li>
  <li>증자 후에도 총 매수금액은 2,000,000원이고, 이걸 150주로 나누면 약 13,333원이에요.</li>
  <li>증권사 앱은 신주 상장 뒤에 평단을 조정해서 보여 주는 경우가 많아요. 반영 시점은 증권사마다 달라요.</li>
</ul>
<p>저도 처음엔 평단이 갑자기 낮아진 걸 보고 이득을 본 줄 알았어요. 총 매수금액이 그대로라는 걸 알고 나서야 이해됐어요.</p>

<h2 id="sec-extra" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">단주와 세금은 무엇을 확인해야 하나요</h2>
<p>주식 수가 딱 떨어지지 않으면 1주 미만의 단주가 생기고, 세금은 재원에 따라 달라질 수 있어서 공시 원문 확인이 필요해요.</p>
<ul>
  <li><b>단주 예:</b> 55주를 들고 1주당 0.5주가 배정되면 55 × 0.5 = 27.5주예요. 신주는 27주를 받고 나머지 0.5주는 보통 대금으로 정산받아요. 정산 방식은 회사 공시에 적혀 있어요.</li>
  <li><b>세금:</b> 무상주가 어떤 준비금에서 나왔는지에 따라 과세 여부(의제배당)가 달라질 수 있어요. 공시의 재원 항목과 세무 안내를 꼭 읽어 보세요.</li>
  <li><b>매도:</b> 신주를 팔 때는 일반 주식과 같이 팔 때 거래세가 붙어요.</li>
</ul>

<h2 id="sec-case" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">A씨의 계좌는 실제로 어떻게 바뀌었나요</h2>
<p>A씨의 가상 계좌는 증자 전후로 주식 수와 단가만 바뀌고 총액은 그대로였어요. 숫자로 한 줄씩 따라가 볼게요.</p>
<ul>
  <li><b>증자 전:</b> 평단 20,000원 × 100주 = 2,000,000원이에요.</li>
  <li><b>권리락일:</b> 기준가가 약 13,333원으로 조정돼 있고, 신주는 아직 상장 전이라 계좌에는 100주만 보여요.</li>
  <li><b>신주 상장 뒤:</b> 150주가 되고 평단은 약 13,333원으로 표시돼요. 150 × 13,333 = 약 2,000,000원이에요.</li>
</ul>
<p>A씨가 놀란 이유는 권리락일에 주식 수는 그대로인데 가격만 내려간 화면을 봤기 때문이에요. 이 시차는 신주 상장일까지 이어지는 정상적인 과정이에요. 신주가 들어오기 전에는 "주식 수는 그대로인데 가격만 내려갔다"고 보이는 것이 당연해요. 그래서 공시의 신주 상장 예정일을 미리 적어 두면 놀라지 않아요.</p>
<p>이후 주가가 올랐는지 내렸는지는 이 계산과 별개예요. 이 글은 어떤 방향도 예상하지 않아요.</p>

<h2 id="sec-read" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">공시에서는 무엇을 읽어야 하나요</h2>
<p>무상증자 공시에서는 배정 비율, 신주배정기준일, 신주 상장 예정일, 재원 네 가지를 먼저 보면 돼요. 이 네 칸만 읽어도 이 글의 계산을 그대로 내 종목에 적용할 수 있어요.</p>
<ol>
  <li><b>1주당 신주배정 주식 수:</b> 0.5라면 증자비율 50%이고, 기준가 계산식의 분모는 1.5예요.</li>
  <li><b>신주배정기준일:</b> 여기서 2영업일을 거꾸로 세면 매수 마감일이에요.</li>
  <li><b>신주 상장 예정일:</b> 이날부터 새 주식을 팔 수 있어요. 그 전에는 계좌에 숫자만 보일 수 있어요.</li>
  <li><b>재원:</b> 어떤 준비금을 쓰는지가 적혀 있어요. 세금 문제와 연결돼요.</li>
</ol>
<p>가상의 B씨가 기준일 12월 17일 공시를 읽고 거꾸로 세어 보면, 17일 → 16일 → 15일 순이라 15일이 마감이에요. 주말이 끼면 영업일만 세야 해서 하루 이틀 더 당겨져요.</p>

<h2 id="sec-mistake" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">무상증자를 오해하기 쉬운 부분은 어디인가요</h2>
<p>가장 흔한 오해는 "공짜 주식이 생겼으니 무조건 이득"이라는 생각이에요. 평가액이 그대로라는 점을 계산으로 확인하면 오해가 풀려요.</p>
<ul>
  <li><b>오해 1:</b> 권리락으로 내려간 가격을 손실로 본다. 주식 수가 늘어난 만큼 기준가가 내려간 것이라 손실이 아니에요.</li>
  <li><b>오해 2:</b> 기준일 당일에 사도 된다. 결제 기간 때문에 2영업일 전에 사야 해요.</li>
  <li><b>오해 3:</b> 주식 분할과 같다. 액면분할은 주식 한 장을 쪼개는 것이고, 무상증자는 준비금을 자본금에 옮겨 새 주식을 발행하는 것이에요. 자본금이 늘어나는지가 달라요.</li>
</ul>
<p>정리하면 무상증자는 "내 몫이 늘어나는" 제도가 아니라 "같은 몫을 더 많은 조각으로 나누는" 제도에 가까워요.</p>

<div style="border:2px solid #163d7a;padding:12px 16px;margin:18px 0;"><b>결론</b> 무상증자는 주식 수만 늘리고 평가액은 그대로예요. 권리락 기준가는 기준주가 ÷ (1 + 증자비율)이고, 신주를 받으려면 기준일 2영업일 전까지 사야 해요. 이 글은 어떤 종목이나 시점도 권하지 않아요.</div>

<h2 id="sec-faq" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">자주 나오는 질문은 무엇인가요</h2>
<p>가장 많이 헷갈리는 네 가지를 짧게 답했어요.</p>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">무상증자하면 주가가 오르나요</summary>
  <p style="margin:10px 0 0 0;">알 수 없어요. 제도 자체는 평가액을 바꾸지 않고, 권리락 뒤 주가는 시장 상황에 따라 달라져요. 이 글은 방향을 예측하지 않아요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">권리락 날 주가가 내려가면 손해인가요</summary>
  <p style="margin:10px 0 0 0;">기준가 조정이라서 평가액은 그대로예요. 가상 예시로 20,000원이 약 13,333원이 되어도 150주를 가지므로 2,000,000원이에요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">권리락일에 사도 신주를 받나요</summary>
  <p style="margin:10px 0 0 0;">받지 못해요. 결제가 2영업일 걸려서 기준일의 2영업일 전까지 사야 주주명부에 올라요.</p>
</details>
<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">유상증자와 무엇이 다른가요</summary>
  <p style="margin:10px 0 0 0;">무상증자는 돈을 내지 않고, 유상증자는 신주 대금을 내요. 유상증자는 <a href="https://sensitiveboss3.tistory.com/entry/rights-offering-meaning-choices">유상증자 뜻과 방식 차이</a> 글에서 정리했어요.</p>
</details>

<h2 id="sec-related" style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">함께 보면 좋은 글은 무엇인가요</h2>
<p>증자와 권리락을 더 깊이 보고 싶다면 아래 세 글을 이어서 보세요.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:14px 0;">
  <div style="border:1px solid #1f6feb;border-radius:8px;padding:10px 12px;"><a href="https://sensitiveboss3.tistory.com/entry/ex-rights-price-calculation"><b>권리락 기준가 계산 방법</b></a><p style="margin:4px 0 0 0;font-size:14px;">유상증자까지 포함한 권리락 계산</p></div>
  <div style="border:1px solid #1f6feb;border-radius:8px;padding:10px 12px;"><a href="https://sensitiveboss3.tistory.com/entry/rights-offering-meaning-choices"><b>유상증자 뜻과 방식 차이</b></a><p style="margin:4px 0 0 0;font-size:14px;">돈을 내고 받는 증자와 비교</p></div>
  <div style="border:1px solid #1f6feb;border-radius:8px;padding:10px 12px;"><a href="https://sensitiveboss3.tistory.com/entry/stock-split-trading-halt"><b>액면분할과 거래정지</b></a><p style="margin:4px 0 0 0;font-size:14px;">주식 수가 늘어나는 또 다른 경우</p></div>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://korea.legal/wiki/%ec%83%81%eb%b2%95-%ec%a0%9c461%ec%a1%b0/" target="_blank" rel="noopener">상법 제461조(준비금의 자본금 전입) 해설</a></li>
    <li><a href="https://www.data.go.kr/data/15059609/openapi.do" target="_blank" rel="noopener">공공데이터포털 - 금융위원회 주식권리일정정보(한국예탁결제원 자료)</a></li>
    <li><a href="https://kind.krx.co.kr" target="_blank" rel="noopener">한국거래소 KIND</a>: 개별 종목의 무상증자 공시와 권리락 일정 확인처</li>
    <li>예시 가격·수량·날짜는 계산을 보여 주기 위해 직접 만든 가상 숫자예요(실제 종목 아님).</li>
  </ul>
  기준일: 2026년 12월 10일.
</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">
이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를<br>
권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다.<br>
세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을<br>
확인하시기 바랍니다.
</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "무상증자 뜻과 권리락 기준가 계산",
  "description": "무상증자의 뜻, 기준일과 권리락일 순서, 기준주가 20,000원·100주 가상 사례로 계산한 권리락 기준가(약 13,333원)와 주식 수(150주) 변화를 정리했어요.",
  "author": {"@type": "Person", "name": "센시티브보스"},
  "publisher": {"@type": "Organization", "name": "센시티브보스"},
  "datePublished": "2026-12-10",
  "dateModified": "2026-12-10",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/bonus-issue-free-shares-ex-rights-1.png",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://sensitiveboss3.tistory.com/entry/bonus-issue-free-shares-ex-rights"}
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "무상증자하면 주가가 오르나요", "acceptedAnswer": {"@type": "Answer", "text": "알 수 없어요. 제도 자체는 평가액을 바꾸지 않고, 권리락 뒤 주가는 시장 상황에 따라 달라져요. 이 글은 방향을 예측하지 않아요."}},
    {"@type": "Question", "name": "권리락 날 주가가 내려가면 손해인가요", "acceptedAnswer": {"@type": "Answer", "text": "기준가 조정이라서 평가액은 그대로예요. 가상 예시로 20,000원이 약 13,333원이 되어도 150주를 가지므로 2,000,000원이에요."}},
    {"@type": "Question", "name": "권리락일에 사도 신주를 받나요", "acceptedAnswer": {"@type": "Answer", "text": "받지 못해요. 결제가 2영업일 걸려서 기준일의 2영업일 전까지 사야 주주명부에 올라요."}},
    {"@type": "Question", "name": "유상증자와 무엇이 다른가요", "acceptedAnswer": {"@type": "Answer", "text": "무상증자는 돈을 내지 않고, 유상증자는 신주 대금을 내요."}}
  ]
}
</script>
