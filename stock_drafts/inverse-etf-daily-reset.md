---
keyword: 인버스 ETF
title: 인버스 ETF 뜻, 지수 제자리인데 왜 손해일까
slug: inverse-etf-daily-reset
track: chart
skin: card
theme: plum
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 590 (PC 210 / 모바일 380)
gate1_pass: true (2026-12-16 실측)
serp_check: |
  [2026-12-16] 상위는 운용사 가이드·언론 해설 위주. "지수가 제자리인데 인버스는 손해"를 가상 숫자 두 번 왕복 계산으로 보여 주고,
  추세장에서는 반대로 유리하게 작동하는 경우까지 같이 계산한 개인 글은 드묾.
unique_asset: |
  (a) 지수 100→110→100 이틀 계산(인버스 98.2), (b) 같은 왕복 1·2·3·5번 반복 계산(98.2/96.4/94.6/91.2),
  (c) 지수가 이틀 연속 -10%일 때 인버스 +21% 계산, (d) 매수 전 확인 4단계.
primary_source: |
  - 일간 수익률 추종·누적수익률 불일치·음의 복리 예시(지수 -20% 후 +20%: 일반 -4%, 2배 -16%): 금융위원회 레버리지·인버스 안내(fsc.go.kr po010105/86910).
  - 기간수익률이 배수와 다를 수 있다는 설명: 금융투자협회 법규정보시스템.
  - 괴리율 확인처: 한국거래소 data.krx.co.kr(금융위 안내 일치).
  - 본문 가상 계산은 직접 계산이며 공식 수치가 아님(수수료·선물 비용 제외).
기준일: 2026-12-16
tags: 인버스 ETF, 인버스 ETF 뜻, 인버스 ETF 장기보유, 음의 복리, 일간 수익률, ETF 괴리율, 곱버스, 주식 용어
gate_pass: true
gate_pass_note: |
  게이트1 590 통과. 게이트2 해설 위주 상위 결과 대비 직접 계산 정보이득. 게이트4 금융위·금융투자협회·거래소 자료와 일치. 요건(예탁금·교육) 숫자는 2차 자료뿐이라 쓰지 않음.
self_check: |
  [2026-12-16] 가이드북형. 계산 예시 전부 가상 표시. 매수·매도 권유·방향 예측 없음. 단일종목 상품 요건 수치는 제외.
refresh_due: 2027-03-16
refresh_reason: "인버스·레버리지 ETF 투자자 보호 요건과 금융위 안내 변경 여부 재확인"
figure_plan: "3장(card): 1 비교(지수 vs 인버스) / 2 단계(매수 전 확인 4단계) / 3 막대(왕복 횟수별 인버스 값)"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-16</p>

<p>"지수가 오늘 오르고 내일 내려서 제자리예요. 인버스도 제자리겠죠?" "아니요, 가상 숫자로 계산해 보면 1.8% 줄어 있어요."</p>

<p><span style="background-color:#fff3a3;padding:0 2px;">인버스 ETF는 기초지수의 하루 수익률을 반대 방향으로(-1배) 따라가도록 만든 상품</span>이에요. 하루 단위로 따라가기 때문에 며칠을 들고 있으면 지수의 움직임을 단순히 뒤집은 값과 달라져요.</p>

<p style="display:inline-block;background:#f4eefc;color:#4b2a80;font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;">기준일 2026-12-16 · 출처 금융위원회·금융투자협회·한국거래소</p>

<h2 id="sec-what" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">인버스 ETF는 정확히 무엇인가요?</h2>

<p>인버스 ETF는 코스피200 같은 기초지수가 하루에 내리면 그만큼 오르고, 오르면 그만큼 내리도록 설계된 ETF예요. 금융위원회 안내는 이런 상품이 기초자산의 일일 수익률에 배수를 곱한 값을 따라간다고 설명해요.</p>

<p>배수에 따라 이름이 나뉘어요. 아래 표에서 구분을 먼저 잡아 두세요.</p>

<table style="border-collapse:collapse;width:100%;font-size:15px;margin:14px 0;">
  <thead>
    <tr style="background:#f4eefc;color:#4b2a80;">
      <th style="border:1px solid #d9c9f0;padding:8px;text-align:left;">상품 종류</th>
      <th style="border:1px solid #d9c9f0;padding:8px;text-align:left;">하루 수익률 목표</th>
      <th style="border:1px solid #d9c9f0;padding:8px;text-align:left;">지수가 하루 -1%일 때</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">일반 지수 ETF</td><td style="border:1px solid #d9c9f0;padding:8px;">지수와 같게(+1배)</td><td style="border:1px solid #d9c9f0;padding:8px;">-1%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">인버스 ETF</td><td style="border:1px solid #d9c9f0;padding:8px;">지수 반대로(-1배)</td><td style="border:1px solid #d9c9f0;padding:8px;">+1%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">레버리지 ETF</td><td style="border:1px solid #d9c9f0;padding:8px;">지수의 2배(+2배)</td><td style="border:1px solid #d9c9f0;padding:8px;">-2%</td></tr>
    <tr><td style="border:1px solid #d9c9f0;padding:8px;">인버스 2배(곱버스)</td><td style="border:1px solid #d9c9f0;padding:8px;">지수 반대로 2배(-2배)</td><td style="border:1px solid #d9c9f0;padding:8px;">+2%</td></tr>
  </tbody>
</table>

<p style="font-size:13px;color:#888;">상품마다 추종 지수와 배수가 다르니 매수 전 상품 설명서의 배수부터 읽어 보세요. 표는 하루 기준의 목표 값이에요.</p>

<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;">
  <p><b style="font-family:'Noto Sans KR', sans-serif;color:#4b2a80;">자주 생기는 오해 세 가지</b></p>
  <ul>
    <li>"지수와 반대로 움직이니 지수가 100 아래로 내려간 만큼 그대로 번다": 하루 단위 목표라서 며칠 뒤 값은 달라질 수 있어요.</li>
    <li>"지수가 제자리면 내 인버스도 제자리": 위 계산처럼 오르내림이 있었다면 줄어 있을 수 있어요.</li>
    <li>"곱버스는 인버스를 두 배로 늘린 것뿐": 배수가 커지면 하루 변동뿐 아니라 쌓이는 차이도 커져요.</li>
  </ul>
</div>

<p>이름의 뜻도 짚어 둘게요. 인버스는 영어 inverse(반대)에서 왔고, 곱버스는 '곱하기 2배 인버스'를 줄인 말이에요. 국내에는 코스피200처럼 국내 지수를 따라가는 상품과 해외 지수를 따라가는 상품이 모두 있어서, 같은 인버스라도 추종 지수가 무엇인지가 가장 먼저 갈리는 지점이에요.</p>

<h2 id="sec-flat" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">지수가 제자리로 돌아오면 인버스도 제자리인가요?</h2>

<p>아니에요. 하루 수익률을 매일 새로 계산하기 때문에 제자리여도 인버스는 조금 줄어요.</p>

<p>가상으로 지수가 100에서 시작한다고 해 볼게요. 첫날 +10%로 110이 되고, 다음 날 -9.09%로 다시 100이 돼요. 지수는 이틀 뒤에 0%예요.</p>

<ul>
  <li>첫날 인버스: 지수 +10%의 반대라서 -10%예요. 100이 90이 돼요.</li>
  <li>둘째 날 인버스: 지수 -9.09%의 반대라서 +9.09%예요. 90에 1.0909를 곱하면 98.2예요.</li>
  <li>결과: 지수는 0%인데 인버스는 -1.8%예요.</li>
</ul>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/inverse-etf-daily-reset-1.png" alt="지수 100에서 110, 100으로 제자리일 때 인버스는 98.2가 되는 가상 계산 비교"><figcaption>가상 계산: 지수는 제자리, 인버스는 98.2 (수수료 제외)</figcaption></figure>

<p>이유는 기준이 매일 바뀌기 때문이에요. 둘째 날의 +9.09%는 100이 아니라 이미 줄어든 90에 적용돼요. 그래서 원래 자리로 돌아오지 못해요.</p>

<p>금융위원회 안내에도 같은 원리가 나와요. 지수가 20% 떨어진 뒤 20% 오르면 일반 상품은 4% 손실이고, 2배 레버리지는 16% 손실이에요(0.8×1.2=0.96, 0.6×1.4=0.84로 직접 계산해도 같아요). 금융투자협회 자료도 기간 수익률이 배수만큼 나오지 않을 수 있다고 설명해요.</p>

<p>하나 더 떠올려 볼 게 있어요. 하루 안에서 지수가 크게 흔들렸다가 제자리로 돌아와도 하루 수익률은 0%에 가까우니, 인버스에는 영향이 거의 없어요. 문제가 되는 건 장이 끝날 때마다 기준이 새로 정해진다는 점이고, 그래서 "며칠째 들고 있는가"가 계산의 핵심 변수가 돼요.</p>

<h2 id="sec-repeat" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">왕복이 여러 번 쌓이면 얼마나 벌어지나요?</h2>

<p>차이는 왕복 횟수만큼 곱해져서 쌓여요. 아래는 같은 이틀 왕복(+10%, -9.09%)을 반복하는 가상 계산이에요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/inverse-etf-daily-reset-3.png" alt="지수가 매번 100으로 돌아올 때 왕복 0번 100, 1번 98.2, 2번 96.4, 3번 94.6, 5번 91.2로 줄어드는 인버스 값"><figcaption>가상 계산: 지수는 계속 100, 인버스는 5번 왕복 뒤 91.2</figcaption></figure>

<ul>
  <li>1번 왕복: 98.2</li>
  <li>2번 왕복: 96.4</li>
  <li>3번 왕복: 94.6</li>
  <li>5번 왕복: 91.2</li>
</ul>

<p>지수는 계속 100인데 인버스는 8.8%가 줄었어요. 오르내림이 큰 횡보장일수록 이 차이가 빨리 커져요.</p>

<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;">
  <p><b style="font-family:'Noto Sans KR', sans-serif;color:#4b2a80;">직접 계산해 본 방법</b></p>
  <p>계산기에서 100에 0.9를 곱하고, 그 값에 1.0909를 곱해 보세요. 98.18이 나와요. 이 값에 같은 두 곱셈을 반복하면 위 숫자가 그대로 나와요.</p>
  <p>실제 상품에는 운용보수와 선물 거래 비용이 더 붙으므로 실제 값은 이보다 작을 수 있어요.</p>
</div>

<h2 id="sec-trend" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">지수가 한 방향으로 계속 움직이면 어떻게 되나요?</h2>

<p>이번에는 반대로 작동해요. 한 방향으로 이어질 때는 복리가 같은 편에서 쌓여요.</p>

<p>가상으로 지수가 이틀 연속 -10%라고 해 볼게요. 지수는 100에서 90, 81이 돼서 합계 -19%예요. 인버스는 하루 +10%씩 두 번이라 1.1×1.1=1.21이에요. 단순히 -1배를 하면 +19%일 것 같지만 +21%가 나와요.</p>

<p>같은 원리가 오르는 장에서는 거꾸로 작동해요. 지수가 이틀 연속 +10%면 지수는 +21%지만 인버스는 0.9×0.9=0.81이라 -19%예요. 그래서 "방향을 맞히면 된다"고 단정할 수 없어요. 방향이 맞아도 중간에 흔들리면 기대와 다른 값이 나와요.</p>

<p>이 글은 어느 쪽이 유리하다고 알려 주려는 글이 아니에요. 계산 구조를 이해하면 숫자를 읽는 눈이 달라진다는 이야기예요.</p>

<h2 id="sec-cost" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">보수와 괴리율은 수익률에 어떻게 얹히나요?</h2>

<p>보수와 괴리율은 일간 리셋 효과와 별개로 한 겹 더 쌓여요. 그래서 실제 상품은 가상 계산보다 조금 더 불리하게 나올 수 있어요.</p>

<p>가상으로 연 총보수를 0.6%라고 해 볼게요. 지수가 1년 내내 제자리라고 가정해도 보수만으로 100은 약 99.4가 돼요. 여기에 위에서 본 5번 왕복 효과(91.2)가 겹치면 이 가상 상황의 합계는 약 90.7이에요(91.2×0.994).</p>

<ul>
  <li>일간 리셋 효과: 오르내림 폭과 횟수가 클수록 커져요.</li>
  <li>총보수: 보유 기간에 비례해서 매일 조금씩 빠져요.</li>
  <li>괴리율: 사고파는 시점의 시장 가격이 순자산가치와 얼마나 벌어졌는지에 따라 달라져요.</li>
</ul>

<p>괴리율은 사는 날과 파는 날 모두에 영향을 줘요. 순자산가치보다 비싸게 사서 싸게 팔면, 지수와 상관없이 그만큼 손해가 생겨요.</p>

<h2 id="sec-steps" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">사기 전에 어떤 순서로 확인하나요?</h2>

<p>화면의 등락률보다 서류와 통계를 먼저 보는 순서가 좋아요. 아래 네 단계를 차례로 따라가 보세요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/inverse-etf-daily-reset-2.png" alt="인버스 ETF 매수 전 확인 순서: 상품 설명서, 보유 기간, 괴리율, 총보수"><figcaption>매수 전 확인 순서 4단계</figcaption></figure>

<div class="ly-guide" style="border:2px solid #7b4bc4;border-radius:14px;margin:18px 0;overflow:hidden;"><div style="background:#7b4bc4;color:#fff;font-weight:700;padding:8px 14px;">STEP 1/4 · 상품 설명서 보기</div><div style="padding:12px 16px;"><p>운용사가 공시한 설명서에서 추종 지수와 배수를 확인해요. -1배인지 -2배인지에 따라 같은 지수에서도 결과가 크게 달라져요.</p><p>☑ 추종 지수 이름을 적었어요</p><p>☑ 배수(-1배, -2배)를 확인했어요</p></div></div>

<div class="ly-guide" style="border:2px solid #7b4bc4;border-radius:14px;margin:18px 0;overflow:hidden;"><div style="background:#7b4bc4;color:#fff;font-weight:700;padding:8px 14px;">STEP 2/4 · 보유 기간 정하기</div><div style="padding:12px 16px;"><p>하루만 들 건지 며칠 들 건지 먼저 정해요. 기간이 길어질수록 위에서 본 누적 차이가 커져요.</p><p>☑ 들고 있을 기간을 숫자로 적었어요</p><p>☑ 그 기간 동안 지수가 오르내릴 폭을 떠올려 봤어요</p></div></div>

<div class="ly-guide" style="border:2px solid #7b4bc4;border-radius:14px;margin:18px 0;overflow:hidden;"><div style="background:#7b4bc4;color:#fff;font-weight:700;padding:8px 14px;">STEP 3/4 · 괴리율 확인하기</div><div style="padding:12px 16px;"><p>괴리율은 ETF의 실제 순자산가치(NAV)와 시장 가격의 차이예요. 금융위원회는 괴리율 정보를 한국거래소 통계 사이트(data.krx.co.kr)에서 확인할 수 있다고 안내해요.</p><p>☑ NAV와 현재가를 나란히 봤어요</p><p>☑ 괴리율이 평소보다 벌어졌는지 확인했어요</p></div></div>

<div class="ly-guide" style="border:2px solid #7b4bc4;border-radius:14px;margin:18px 0;overflow:hidden;"><div style="background:#7b4bc4;color:#fff;font-weight:700;padding:8px 14px;">STEP 4/4 · 총보수 확인하기</div><div style="padding:12px 16px;"><p>인버스 상품은 선물을 활용하는 경우가 많아서 운용보수 외에 거래 비용이 생길 수 있어요. 상품 설명서의 총보수와 비용 항목을 읽어요.</p><p>☑ 총보수 수치를 확인했어요</p><p>☑ 비용이 위 가상 계산에 더해진다는 점을 알았어요</p></div></div>

<p><span style="background-color:#fff3a3;padding:0 2px;">괴리율은 ETF 가격이 순자산가치와 벌어진 정도를 나타내므로 거래 전에 한 번 보는 습관이 도움이 돼요.</span> 괴리율 계산법은 <a href="https://sensitiveboss3.tistory.com/entry/etf-divergence-rate-2026" target="_blank" rel="noopener">ETF 괴리율 글</a>에 따로 정리했어요.</p>

<h2 id="sec-before-after" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">이 글 다음에는 무엇을 하면 되나요?</h2>

<p>다음 세 가지만 해 보세요. 숫자로 확인하면 상품이 훨씬 또렷하게 보여요.</p>

<ol>
  <li>관심 있는 인버스 ETF의 상품 설명서에서 추종 지수와 배수를 적어 보세요.</li>
  <li>위 계산(0.9 곱하기, 1.0909 곱하기)을 내가 정한 기간의 가상 등락에 맞춰 직접 해 보세요.</li>
  <li>data.krx.co.kr에서 그 상품의 괴리율 추이를 확인해 보세요.</li>
</ol>

<p><b>함께 보면 좋은 글</b></p>
<ul>
  <li><a href="https://sensitiveboss3.tistory.com/entry/etf-divergence-rate-2026" target="_blank" rel="noopener">ETF 괴리율 계산법 관리기준</a></li>
  <li><a href="https://sensitiveboss3.tistory.com/entry/single-stock-leverage-etf-rules-timeline" target="_blank" rel="noopener">단일종목 레버리지 규제 일정과 20좌 단위</a></li>
  <li><a href="https://sensitiveboss3.tistory.com/entry/etf-basics-holdings" target="_blank" rel="noopener">ETF 뜻과 구성종목 확인하는 법</a></li>
  <li><a href="https://sensitiveboss3.tistory.com/entry/stock-forced-liquidation-repayment" target="_blank" rel="noopener">반대매매 뜻 미수 신용 상환기한</a></li>
</ul>

<h2 id="sec-faq" style="color:#4b2a80;font-family:'Noto Sans KR', sans-serif;">인버스 ETF를 오래 들고 있으면 정말 위험한가요?</h2>

<p>금융당국은 인버스·레버리지 상품을 단기 거래용으로 보고, 오래 보유할수록 구조에서 오는 차이가 커진다고 안내해요. 많이 묻는 세 가지를 짧게 답할게요.</p>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">Q. 인버스 ETF는 장기 투자에 맞지 않나요?</summary><p>금융위원회는 음의 복리 효과 때문에 장기 투자 목적에는 맞지 않는다고 안내해요. 오르내림이 반복되면 투자금이 줄어들 수 있다는 설명이에요.</p></details>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">Q. 지수가 내려가면 인버스는 항상 같은 비율로 오르나요?</summary><p>하루 기준으로는 -1배를 목표로 하지만, 며칠이 지나면 지수 누적 수익률의 -1배와 달라질 수 있어요. 위의 이틀 연속 -10% 계산에서 지수 -19%일 때 인버스는 +21%였어요.</p></details>

<details style="margin:10px 0;"><summary style="font-weight:700;cursor:pointer;">Q. 본문의 계산은 실제 수익률인가요?</summary><p>아니에요. 구조를 보여 주려고 만든 가상 숫자이고, 운용보수와 선물 비용은 뺐어요. 실제 값은 상품 설명서와 거래소 통계에서 찾을 수 있어요.</p></details>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처 (2026-12-16 확인):
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://fsc.go.kr/po010105/86910" target="_blank" rel="noopener">금융위원회 - 레버리지·인버스 ETF 투자 안내</a></li>
    <li><a href="https://law.kofia.or.kr" target="_blank" rel="noopener">금융투자협회 법규정보시스템</a></li>
    <li><a href="https://data.krx.co.kr" target="_blank" rel="noopener">한국거래소 KRX 정보데이터시스템 - 괴리율</a></li>
  </ul>
</div>

<p style="font-size:13px;color:#666;margin-top:16px;">이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다. 세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을 확인하시기 바랍니다.</p>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","headline":"인버스 ETF 뜻, 지수 제자리인데 왜 손해일까","description":"인버스 ETF가 하루 -1배를 따라가는 구조와, 지수가 제자리여도 값이 줄어드는 이유를 가상 숫자 계산으로 정리했습니다.","author":{"@type":"Person","name":"주식 블로그"},"publisher":{"@type":"Organization","name":"주식 블로그"},"datePublished":"2026-12-16","dateModified":"2026-12-16","mainEntityOfPage":"https://sensitiveboss3.tistory.com/entry/inverse-etf-daily-reset"}
</script>
