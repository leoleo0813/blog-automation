---
keyword: 미수거래
title: 미수거래 뜻과 위험, 반대매매 시점
slug: unsettled-trading-risk-2026
track: chart
skin: clean
theme: navy
thumb_title: 미수거래 뜻|위험과 반대매매
thumb_note: 1,000만원 → 2,500만원
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 500 (PC 100 / 모바일 400)
gate1_pass: true (월 500, 일반 주제 기준)
serp_check: |
  [2026-12-22] 기존 글은 용어 뜻이나 증권사 안내 위주. 증거금률 40% 사례를 손실률(원금 대비)로 계산해 현금 매수와 나란히 보여 주고, 미납 뒤 반대매매·동결계좌 순서까지 이어서 풀어 주는 글은 드묾.
unique_asset: |
  (a) 예치금 1,000만원·증거금률 40% 직접 계산(2,500만원 매수, 미수 1,500만원), (b) 주가 -5·-10·-20·-30% 때 원금 대비 손실률(12.5·25·50·75%)과 현금 매수 비교, (c) 결제일부터 동결계좌까지 타임라인 표.
primary_source: |
  - 결제일 T+2, 미납 시 동결계좌(위탁증거금 현금 100%, 30일 달력일), 10만원 이하 제외, 고객 단위 적용: 한국투자증권 미수동결제도 안내 + 금융투자협회 회원사 공지(2007년 시행분).
  - 증거금률 40%·2.5배, 미납 시 익영업일 반대매매: 키움증권 도움말. 금액은 위 기준의 산수 계산(수수료·세금 제외).
기준일: 2026-12 (확인일 2026-12-22)
tags: 미수거래, 미수거래 뜻, 미수금, 반대매매, 미수동결계좌, 증거금률, 증거금률 40%, 결제일, 주식 초보
gate_pass: false
user_todo:
  why: 증권사 약관·최신 증거금률은 자동 수집이 안 되고, 금융투자협회 공지는 2007년 시행분이라 현재 약관과 대조가 필요합니다.
  steps:
  - https://securities.koreainvestment.com/main/customer/tradetransfer/_static/TF04da060000.jsp 에서 결제일 T+2, 동결 30일(달력일), 10만원 이하 제외 문구 대조
  - https://download.kiwoom.com/flash_help_new/0369.htm 에서 증거금률 40%·익영업일 아침 동시호가 반대매매 문구 대조
  must_show:
  - 동결 30일이 달력일이라는 문구
  - 반대매매 시점 문구
  minutes: 5
  device: PC 권장
  if_skipped: 현재 문구(증권사 약관 확인으로 처리)로 발행 가능하나 게이트 판단은 보류입니다.
gate_pass_note: 증권사 안내 2곳과 협회 공지(2007년분)로 대조했으나 최신 약관은 사람이 원문 확인 필요.
self_check: |
  [2026-12-22] 차트 편. 카드뉴스형 + clean 그림 2장(compare, bars). 종목 추천·매매 권유·단정 표현 없음. 반대매매 가격 방식은 증권사 약관 확인으로 처리.
refresh_due: 2027-01-20
refresh_reason: "증권사별 미수 약관·증거금률 변경 여부 확인"
figure_plan: "2장(clean·navy): 1 현금 매수 vs 미수 매수 비교 / 2 하락률별 원금 대비 손실률 막대"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-22</p>

<p>"1,000만원밖에 없는데 2,500만원어치를 살 수 있대요. 진짜예요?"<br>"가능은 한데, 모자란 1,500만원은 이틀 안에 채워야 하는 돈이에요."</p>

<p>미수거래란 <span style="background-color:#fff3a3;padding:0 2px;">주식을 살 때 대금 전부가 아니라 증거금만 내고, 부족한 대금(미수금)은 결제일에 갚기로 하고 사는 거래</span>예요. 2026년 12월 기준 한국투자증권·키움증권 안내를 바탕으로 사례 세 개를 직접 계산하며 풀어 볼게요.</p>

<div class="ly-cards" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:18px 0;">
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">01</div><p style="margin:4px 0;">미수거래는 증거금만 내고 사고, 나머지는 결제일에 갚는 거래예요.</p></div>
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">02</div><p style="margin:4px 0;">증거금률 40%면 내 돈의 2.5배까지 살 수 있어요.</p></div>
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">03</div><p style="margin:4px 0;">결제일은 거래 후 2영업일(T+2)이에요.</p></div>
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">04</div><p style="margin:4px 0;">주가가 10% 내리면 원금은 25% 줄어요(40% 기준).</p></div>
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">05</div><p style="margin:4px 0;">못 갚으면 다음 영업일 아침에 반대매매가 나가요.</p></div>
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">06</div><p style="margin:4px 0;">미납하면 30일간 동결계좌, 전 증권사에 적용돼요.</p></div>
</div>

<p><strong style="color:#163d7a;">목차</strong></p>
<ul>
  <li><a href="#sec-meaning">미수거래란 무엇이고 어떻게 쓰나요?</a></li>
  <li><a href="#sec-margin-rate">증거금률 40%면 얼마까지 살 수 있나요?</a></li>
  <li><a href="#sec-loss">주가가 10% 내리면 내 돈은 얼마나 줄어요?</a></li>
  <li><a href="#sec-settlement">결제일</a></li>
  <li><a href="#sec-forced-sale">결제일까지 입금을 못 했는데 다음 날 아침에 자동으로 팔린다는 말이 정말인가요?</a></li>
  <li><a href="#sec-frozen">동결계좌 30일</a></li>
  <li><a href="#sec-credit-diff">신용거래와는 무엇이 다른가요?</a></li>
  <li><a href="#sec-next-step">미수를 쓰기 전에 무엇부터 확인하나요?</a></li>
  <li><a href="#sec-faq">증거금률을 20%로 쓰면 어떻게 달라지나요?</a></li>
</ul>

<h2 id="sec-meaning" style="color:#163d7a;">미수거래란 무엇이고 어떻게 쓰나요?</h2>

<p>미수거래는 주문 대금 전체가 아니라 증거금만 내고 매수한 뒤, 모자란 대금(미수금)을 결제일까지 채우는 방식의 거래예요.</p>

<p>처음 들으면 빌린 돈으로 사는 것과 헷갈리기 쉬워요. 둘을 같은 말로 알기 쉬운데, 미수는 결제일이 정해진 단기 거래라는 점이 핵심이에요.</p>

<p>증거금은 주문을 낼 때 계좌에 있어야 하는 최소한의 담보금이에요. 증거금률이 40%라면 주문 금액의 40%만 내 돈으로 있으면 매수 주문이 들어가요.</p>

<ul>
  <li>내 돈: 증거금(주문 금액의 일부)</li>
  <li>모자란 돈: 미수금, 결제일에 갚아야 해요</li>
  <li>결제일: 주식을 산 날로부터 2영업일(T+2)</li>
  <li>못 갚았을 때: 반대매매와 30일 동결계좌가 뒤따라요(아래에서 차례로 설명해요).</li>
</ul>

<p>이 글의 기준일은 <span style="background-color:#fff3a3;padding:0 2px;">2026년 12월</span>이고, 한국투자증권 미수동결제도 안내와 키움증권 도움말을 봤어요. 동결계좌 규정은 금융투자협회 회원사 공지(2007년 시행분)와도 맞춰 봤는데, 증권사마다 세부가 다를 수 있어서 실제 계좌의 약관이 우선이에요.</p>

<h2 id="sec-margin-rate" style="color:#163d7a;">증거금률 40%면 얼마까지 살 수 있나요?</h2>

<p>증거금률이 40%면 가진 돈의 2.5배까지 주문할 수 있어요. 계산식은 1 ÷ 증거금률이고, 1 ÷ 0.4 = 2.5예요.</p>

<p><strong style="color:#163d7a;">사례 1. 예치금 1,000만원인 직장인 A씨</strong>(가상의 인물이에요)</p>

<ul>
  <li>최대 매수 가능 금액: 1,000만원 ÷ 0.4 = 2,500만원</li>
  <li>미수금: 2,500만원 − 1,000만원 = 1,500만원</li>
  <li>결제일(T+2) 전에 전부 팔아 대금이 들어오면 미수금을 갚고 끝나요.</li>
</ul>

<p>수수료와 세금은 계산에서 뺐다고 가정했어요. 같은 1,000만원으로 현금 매수하면 1,000만원어치만 살 수 있으니, 미수는 같은 돈으로 2.5배를 주문하는 셈이에요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/unsettled-trading-risk-2026-1.png" alt="같은 1,000만원으로 현금 매수 1,000만원과 미수 매수 2,500만원(미수금 1,500만원) 비교"><figcaption>예치금 1,000만원 기준 현금 매수와 미수 매수의 매수 금액 비교(증거금률 40%)</figcaption></figure>

<h2 id="sec-loss" style="color:#163d7a;">주가가 10% 내리면 내 돈은 얼마나 줄어요?</h2>

<p>미수로 2,500만원어치를 샀다면 주가가 10% 내릴 때 평가손이 250만원이고, 이건 원금 1,000만원의 25%예요.</p>

<p><strong style="color:#163d7a;">사례 2. 같은 하락, 다른 손실</strong></p>

<p>같은 -10%도 계산해 보면 이렇게 달라져요. 숫자만 보면 잘 안 와닿으니 아래처럼 나란히 놓으면 차이가 보여요.</p>

<ul>
  <li>현금 1,000만원 매수, -10%: 평가손 100만원 = 원금의 10%</li>
  <li>미수 2,500만원 매수, -10%: 평가손 250만원 = 원금의 25%</li>
</ul>

<p>다른 하락률도 같은 식(2,500만원 × 하락률 ÷ 1,000만원)으로 계산해 봤어요.</p>

<ul>
  <li>-5%: 평가손 125만원 = 원금의 12.5%</li>
  <li>-10%: 평가손 250만원 = 원금의 25%</li>
  <li>-20%: 평가손 500만원 = 원금의 50%</li>
  <li>-30%: 평가손 750만원 = 원금의 75%</li>
</ul>

<p><span style="background-color:#fff3a3;padding:0 2px;">증거금률 40%에서는 주가 하락률에 2.5를 곱한 만큼 원금이 줄어요.</span> 올라갈 때도 같은 비율로 커지지만, 이 글은 방향을 예측하지 않고 구조만 보여 드려요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/unsettled-trading-risk-2026-2.png" alt="미수 40% 기준 주가 하락률 5·10·20·30%일 때 원금 대비 손실률 12.5·25·50·75%"><figcaption>주가 하락률별 원금 대비 손실률(미수 40% 기준, 수수료·세금 제외)</figcaption></figure>

<p>배수가 커질수록 같은 하락에도 손실이 크게 불어나는 구조는 레버리지 상품과 닮았어요. 이 부분은 <a href="https://sensitiveboss3.tistory.com/entry/leverage-etf-sideways-loss-table">레버리지 ETF 횡보장 손실 계산표</a> 글에서 배수별 손실 계산을 함께 볼 수 있어요.</p>

<h2 id="sec-settlement" style="color:#163d7a;">결제일</h2>

<p>결제일은 주식을 산 날 포함 3일째가 아니라, 거래일로부터 2영업일 뒤(T+2)예요. 영업일이니 주말·공휴일은 세지 않아요.</p>

<p>흐름을 표로 정리하면 이래요. 반대매매와 동결 부분은 다음 두 섹션에서 자세히 설명할게요.</p>

<table style="border-collapse:collapse;width:100%;">
  <thead>
    <tr style="background:#eef5ff;"><th style="border:1px solid #cdd9ee;padding:6px;">시점</th><th style="border:1px solid #cdd9ee;padding:6px;">일어나는 일</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #cdd9ee;padding:6px;">매수 당일(D)</td><td style="border:1px solid #cdd9ee;padding:6px;">증거금만 내고 주문, 미수금 발생</td></tr>
    <tr><td style="border:1px solid #cdd9ee;padding:6px;">D+2(결제일)</td><td style="border:1px solid #cdd9ee;padding:6px;">미수금을 입금하거나 매도 대금으로 정리</td></tr>
    <tr><td style="border:1px solid #cdd9ee;padding:6px;">결제일 다음 영업일</td><td style="border:1px solid #cdd9ee;padding:6px;">못 갚으면 아침 동시호가에 반대매매</td></tr>
    <tr><td style="border:1px solid #cdd9ee;padding:6px;">D+3부터 30일</td><td style="border:1px solid #cdd9ee;padding:6px;">미납이 남으면 동결계좌(달력일 기준)</td></tr>
  </tbody>
</table>

<h2 id="sec-forced-sale" style="color:#163d7a;">결제일까지 입금을 못 했는데 다음 날 아침에 자동으로 팔린다는 말이 정말인가요?</h2>

<p>네, 결제일까지 미수금을 못 갚으면 증권사가 다음 영업일 아침 동시호가에 내 주식을 대신 파는 반대매매를 낼 수 있어요.</p>

<p><strong style="color:#163d7a;">사례 3. 입금을 놓친 B씨</strong>(가상의 인물이에요)</p>

<ul>
  <li>월요일에 미수로 매수했다면 결제일은 수요일(T+2)이에요.</li>
  <li>수요일까지 미수금을 못 채우면 다음 영업일인 목요일 아침에 반대매매가 나가요.</li>
  <li>내가 원하는 가격이 아니라 시장에서 체결되는 가격으로 팔릴 수 있어요.</li>
</ul>

<p>어떤 가격 방식으로 주문이 나가는지, 정확히 몇 시에 나가는지는 증권사마다 달라요. 키움증권 도움말은 익영업일 아침 동시호가로 안내하고, 한국투자증권 Q&A에는 변제일이 T+5로 언급되는 등 차이가 있으니 쓰는 증권사의 약관에서 해당 조항을 찾아보면 돼요.</p>

<h2 id="sec-frozen" style="color:#163d7a;">동결계좌 30일</h2>

<p>미수금을 못 갚으면 반대매매로 끝나지 않고, 30일 동안 모든 주문에 위탁증거금 100%를 현금으로 내야 하는 동결계좌가 돼요.</p>

<p>사례 3의 B씨가 갚지 못한 경우를 이어서 볼게요. 규정을 정리하면 이래요.</p>

<ul>
  <li>기간: 30일이고 영업일이 아니라 달력일이에요.</li>
  <li>제한: 주식을 사려면 주문 금액 전체를 현금으로 먼저 넣어야 해요.</li>
  <li>예외: 미납금이 10만원 이하면 제외돼요. 이자·배당세 등이나 천재지변 같은 불가피한 사유도 예외가 있어요.</li>
  <li>범위: 증권사 하나가 아니라 고객 단위라서, 다른 증권사 계좌에도 적용돼요.</li>
</ul>

<p>이 내용은 한국투자증권 안내와 금융투자협회 회원사 공지(2007년 시행분)가 일치하는 부분이에요. 세부 예외는 증권사 약관에서 한 번 더 대조해 보면 좋아요.</p>

<h2 id="sec-credit-diff" style="color:#163d7a;">신용거래와는 무엇이 다른가요?</h2>

<p>미수거래는 결제일까지 대금을 채우는 단기 외상 같은 방식이고, 신용거래는 증권사에서 돈을 빌려 쓰는 별도 제도예요.</p>

<p>둘 다 내 돈보다 큰 금액을 사게 해 준다는 점이 같아서 자주 섞여요. 신용거래의 담보비율과 반대매매 기준은 따로 정리하는 주제라 이 글에서는 미수 쪽만 설명해요. 두 제도를 섞어 기억하면 결제일과 반대매매 시점을 잘못 떠올리기 쉬워서, 어느 쪽 주문인지부터 구분해 두는 게 좋아요.</p>

<h2 id="sec-next-step" style="color:#163d7a;">미수를 쓰기 전에 무엇부터 확인하나요?</h2>

<p>먼저 내 증권사의 증거금률과 결제일, 반대매매 시점이 약관에 어떻게 적혀 있는지 확인하는 게 첫 단계예요.</p>

<p>이 글 다음에 할 일을 세 단계로 정리했어요.</p>

<ol>
  <li>증권사 앱에서 종목별 증거금률과 미수 안내문을 읽어요.</li>
  <li>계산기로 하락률별 손실(2,500만원 × 하락률)을 내 금액에 맞춰 직접 계산해요.</li>
  <li>미수 주문을 낼지 말지는 내 상황에 맞춰 스스로 판단해요.</li>
</ol>

<p>숫자를 더 눈여겨보고 싶다면 아래 글들이 도움이 될 거예요. 증거금, 상환 기간, 배수별 손실을 각각 다뤘어요.</p>

<p><strong style="color:#163d7a;">함께 보면 좋은 글</strong></p>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:18px 0;">
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><strong>증거금률 계산</strong><p style="margin:4px 0;"><a href="https://sensitiveboss3.tistory.com/entry/stock-deposit-margin-rate">주식 증거금률 확인과 계산</a></p></div>
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><strong>상환 기간</strong><p style="margin:4px 0;"><a href="https://sensitiveboss3.tistory.com/entry/short-selling-repayment-period">공매도 뜻과 상환기간 90일</a></p></div>
<div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><strong>배수별 손실</strong><p style="margin:4px 0;"><a href="https://sensitiveboss3.tistory.com/entry/leverage-etf-sideways-loss-table">레버리지 ETF 횡보장 손실 계산표</a></p></div>
</div>

<h2 id="sec-faq" style="color:#163d7a;">증거금률을 20%로 쓰면 어떻게 달라지나요?</h2>

<p>증거금률이 20%면 가진 돈의 5배까지 주문할 수 있어요(1 ÷ 0.2 = 5). 같은 하락률에도 원금이 줄어드는 폭이 더 커져요. 아래 질문들을 함께 확인해 보세요.</p>

<details>
<summary><h3 style="display:inline;font-size:16px;">Q. 미수 결제일은 정확히 언제인가요?</h3></summary>
<p>A. 거래일로부터 2영업일 뒤(T+2)예요. 주말·공휴일은 세지 않아요.</p>
</details>

<details>
<summary><h3 style="display:inline;font-size:16px;">Q. 결제일 전에 팔면 미수금은 어떻게 되나요?</h3></summary>
<p>A. 매도 대금이 들어오면 그 돈으로 미수금을 정리할 수 있어요. 수수료·세금은 별도로 계산해야 해요.</p>
</details>

<details>
<summary><h3 style="display:inline;font-size:16px;">Q. 미납 금액이 10만원 이하면 동결계좌가 되나요?</h3></summary>
<p>A. 10만원 이하는 동결 대상에서 제외돼요. 다만 증권사 약관과 이자 부분은 따로 찾아봐야 해요.</p>
</details>

<details>
<summary><h3 style="display:inline;font-size:16px;">Q. 다른 증권사 계좌도 같이 막히나요?</h3></summary>
<p>A. 네, 동결은 고객 단위로 적용돼서 다른 증권사에도 영향을 줘요.</p>
</details>

<details>
<summary><h3 style="display:inline;font-size:16px;">Q. 반대매매는 어떤 가격으로 나가나요?</h3></summary>
<p>A. 증권사마다 가격 방식과 시점이 달라요. 키움증권은 익영업일 아침 동시호가로 안내하니, 쓰는 증권사 약관에서 같은 항목을 찾아보세요.</p>
</details>

<details>
<summary><h3 style="display:inline;font-size:16px;">Q. 천재지변 같은 사정이 있으면 동결을 피할 수 있나요?</h3></summary>
<p>A. 불가피한 사유에 대한 예외가 있다고 안내돼 있어요. 적용 여부는 증권사에 직접 문의하세요.</p>
</details>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처(2026년 12월 기준, 금융투자협회 공지는 2007년 시행분):
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://securities.koreainvestment.com/main/customer/tradetransfer/_static/TF04da060000.jsp" target="_blank" rel="noopener">한국투자증권 - 미수동결제도 안내</a></li>
    <li><a href="https://download.kiwoom.com/flash_help_new/0369.htm" target="_blank" rel="noopener">키움증권 - 도움말(미수·반대매매)</a></li>
    <li><a href="https://www.kofia.or.kr/brd/m_95/view.do?seq=546" target="_blank" rel="noopener">금융투자협회 - 회원사 공지(미수동결계좌)</a></li>
  </ul>
</div>

<p style="font-size:13px;color:#666;">이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다. 세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을 확인하시기 바랍니다.</p>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"미수 결제일은 정확히 언제인가요","acceptedAnswer":{"@type":"Answer","text":"거래일로부터 2영업일 뒤(T+2)예요. 주말·공휴일은 세지 않아요."}},
{"@type":"Question","name":"결제일 전에 팔면 미수금은 어떻게 되나요","acceptedAnswer":{"@type":"Answer","text":"매도 대금이 들어오면 그 돈으로 미수금을 정리할 수 있어요. 수수료·세금은 별도로 계산해야 해요."}},
{"@type":"Question","name":"미납 금액이 10만원 이하면 동결계좌가 되나요","acceptedAnswer":{"@type":"Answer","text":"10만원 이하는 동결 대상에서 제외돼요. 다만 증권사 약관과 이자 부분은 따로 찾아봐야 해요."}},
{"@type":"Question","name":"다른 증권사 계좌도 같이 막히나요","acceptedAnswer":{"@type":"Answer","text":"네, 동결은 고객 단위로 적용돼서 다른 증권사에도 영향을 줘요."}},
{"@type":"Question","name":"반대매매는 어떤 가격으로 나가나요","acceptedAnswer":{"@type":"Answer","text":"증권사마다 가격 방식과 시점이 달라요. 키움증권은 익영업일 아침 동시호가로 안내하니, 쓰는 증권사 약관에서 같은 항목을 찾아보세요."}},
{"@type":"Question","name":"천재지변 같은 사정이 있으면 동결을 피할 수 있나요","acceptedAnswer":{"@type":"Answer","text":"불가피한 사유에 대한 예외가 있다고 안내돼 있어요. 적용 여부는 증권사에 직접 문의하세요."}}
]}
</script>
