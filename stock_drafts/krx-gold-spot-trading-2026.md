---
keyword: 금현물
title: 금현물 수수료와 세금 계산 방법
slug: krx-gold-spot-trading-2026
track: chart
skin: blueprint
theme: navy
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 18660 (PC 6960 / 모바일 11700)
gate1_pass: true (2026-12-22 실측)
serp_check: |
  [2026-12-22] 상위는 증권사 금현물 안내·블로그 개설 방법·세금 0원 소개 글. 비과세 소개는 많지만,
  가정 가격으로 사고팔 때 수수료·부가세를 영수증처럼 계산하고 금 ETF·골드뱅킹과 순수익을 나란히 비교한 글은 드묾.
unique_asset: |
  (a) 금현물·골드뱅킹·금펀드 비교표(거래단위·수수료·세금·인출), (b) 1g 20만 원 가정으로 10g·50g 매매 수수료·부가세 영수증 계산(오를 때 186,140원, 그대로일 때 -13,200원),
  (c) 같은 수익 20만 원을 금현물과 골드뱅킹(단순화)으로 받았을 때 순수익 비교(186,140원 vs 127,200원), (d) 100g 인출 시 부가세 계산.
primary_source: |
  - KRX 금시장 안내 리플릿(한국거래소, 2023년 12월 기준): 순도 99.99%·1kg/100g 골드바, 개인 매매차익 양도세·배당세 비과세·금융소득종합과세 제외, 매매 부가세 면제·인출 시 10%, 인출 수수료 개당 2만원 내외, 온라인 수수료 0.3%.
  - 금 현물시장 매매거래 설명서(한국거래소 개설 시장 설명서, 2024-03-22 소비자보호 심의, 키움증권 배포본): 1g 단위·호가 10원·±10%·09:00~15:30·당일 결제·위탁증거금 100.6%·매도거래세 없음·수수료의 10% 부가세·재입고 불가.
  - 위 두 문서에서 같은 값인 항목만 사용. 증권사별 수수료율과 비과세 적용 시한은 두 문서에 없어 쓰지 않음. 계산에 쓴 금 가격은 가정 값.
기준일: 2026-12-22 (문서 기준일은 2023년 12월·2024년 3월이므로 제도 변경은 gold.krx.co.kr에서 확인 필요)
tags: 금현물, KRX 금시장, 금현물 수수료, 금현물 세금, 금현물 계좌, 금 ETF 차이, 골드뱅킹 차이, 금 실물 인출, 금현물 부가세, 금 투자
gate_pass: true
gate_pass_note: |
  게이트1 18,660 통과. 게이트2 개설 안내 위주 상위 대비 영수증식 계산과 상품 비교로 정보이득. 게이트4 한국거래소 문서 2건 일치, 날짜가 지난 문서임을 본문에 명시.
self_check: |
  [2026-12-22] chart 트랙. 스토리형·blueprint 그림 3장·plum 테마. 증권사별 수수료·비과세 시한은 쓰지 않음. 내부 링크 3개(달러 ETF·ETN 조기상환·레버리지 ETF).
refresh_due: 2027-01-21
refresh_reason: "KRX 금시장 수수료·세제 안내 변경 여부, 비과세 적용 시한 확인"
figure_plan: "3장(blueprint·plum): 1 금현물 거래 흐름 단계 / 2 같은 수익 20만 원의 순수익 막대 / 3 금현물·골드뱅킹·금펀드 비교"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-22</p>

<p>금현물을 사면 세금이 정말 0원일까요? 그리고 수수료와 부가세는 얼마나 나갈까요?</p>

<p>KRX 금시장에서 개인이 낸 <span style="background-color:#ffe9a6;padding:0 2px;">매매차익은 양도소득세·배당소득세가 비과세</span>이고, 온라인 수수료는 0.3%예요. 다만 수수료에는 부가세 10%가 따로 붙고, 실물로 찾을 때는 매수가의 10%를 부가세로 내요.</p>

<div style="background:#f2f3f5;border:2px solid #3b4250;border-radius:10px;padding:16px 20px;margin:24px 0;">
  <strong style="color:#3b4250;font-size:18px;">📌 핵심만 먼저</strong>
  <ul style="margin:10px 0 0 0;padding-left:20px;line-height:1.9;">
    <li><b>세금:</b> 개인 매매차익 양도세·배당세 비과세, 금융소득종합과세에도 안 들어가요.</li>
    <li><b>비용:</b> 온라인 수수료 0.3% + 그 수수료의 10% 부가세. 매도 거래세는 없어요.</li>
    <li><b>인출:</b> 100g·1kg 단위로만, 부가세 10%와 개당 2만원 내외 수수료.</li>
    <li><b>단위:</b> 1g부터 사고 호가는 10원 단위, 하루 ±10%까지 움직여요.</li>
  </ul>
</div>

<figure style="margin:20px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/krx-gold-spot-trading-2026-1.png" alt="금현물 거래 흐름: 금현물 계좌 개설, 주문, 당일 결제, 보관, 인출" style="width:100%;border-radius:8px;"><figcaption style="font-size:13px;color:#666;">금현물 거래 흐름 (자료: 한국거래소 금 현물시장 매매거래 설명서)</figcaption></figure>

<p>아래 수치는 한국거래소 문서 두 건에서 값이 같은 항목만 골라 썼어요. 하나는 2023년 12월 기준 KRX 금시장 안내 리플릿이고, 다른 하나는 2024년 3월 소비자보호 심의를 거친 금 현물시장 매매거래 설명서예요. 문서가 몇 해 지났으니 실제 거래 전에는 KRX 금시장 홈페이지에서 최신 안내를 한 번 더 확인해 주세요.</p>

<h2 id="sec-what" style="color:#20242c;font-family:'Noto Serif KR', serif;">금현물은 무엇이고 비용과 세금은 어떻게 되나요?</h2>

<p>금현물은 한국거래소가 운영하는 KRX 금시장에서 주식처럼 사고파는 금이에요. <span style="background-color:#ffe9a6;padding:0 2px;">거래 대상은 순도 99.99%, 1kg 또는 100g 골드바</span>이고, 내 몫은 한국예탁결제원에 혼합보관돼요.</p>

<p>상황을 하나 가정해 볼게요. 아래 인물은 설명을 위해 만든 가상의 사람이에요.</p>

<div class="ly-story" style="display:flex;gap:12px;align-items:center;background:#f2f3f5;border-radius:12px;padding:12px 14px;margin:16px 0;"><div style="font-size:34px;">🧑‍💼</div><div><b>가상 인물 A씨(35세, 직장인)</b><br>금 ETF만 알다가 "금현물은 세금이 없다더라"는 말을 듣고, 실제로 얼마가 남는지 계산해 보려고 해요.</div></div>

<p>A씨가 가장 먼저 알아야 할 것은 세 가지예요.</p>

<ul style="line-height:1.9;">
  <li>개인의 장내 매매차익은 양도소득세와 배당소득세가 비과세예요(2023년 12월 KRX 리플릿).</li>
  <li>매매차익은 금융소득종합과세 대상에도 포함되지 않아요.</li>
  <li>사업자는 거래차익에 법인소득세가 부과돼요. 이 글은 개인 기준이에요.</li>
</ul>

<h2 id="sec-flow" style="color:#20242c;font-family:'Noto Serif KR', serif;">주식 계좌가 있는데 금현물 계좌를 따로 만들어야 하나요?</h2>

<p>네, 금현물은 증권·파생상품 계좌와 별도로 금현물 계좌를 만들어야 해요. KRX 금시장 회원인 증권사나 선물사에서 열 수 있고, 2023년 12월 리플릿에는 13개 사가 올라 있었어요.</p>

<p>A씨가 거래하는 과정을 시간 순서로 따라가 볼게요.</p>

<div style="border-left:3px solid #3b4250;padding-left:14px;margin:16px 0;">
  <p><b>1단계</b> 증권사에서 금현물 계좌를 열어요. HTS·모바일·전화·방문으로 주문할 수 있어요.</p>
  <p><b>2단계</b> 장중에 지정가로 주문해요. 호가는 지정가만 가능하고, 거래시간은 09:00~15:30이에요.</p>
  <p><b>3단계</b> 체결되면 같은 날 결제돼요. 하루 두 번(10:40, 16:10) 나눠 결제해요.</p>
  <p><b>4단계</b> 결제가 끝나면 한국예탁결제원에 보관 중인 골드바에 대한 내 지분이 생겨요.</p>
  <p><b>5단계</b> 원하면 실물로 인출해요. 이 단계에서만 부가세가 붙어요.</p>
</div>

<p>호가 접수는 08:30부터 시작해요. 장 시작 전 30분은 시가를 정하는 단일가 접수 시간이에요.</p>

<p>장 마감 전 10분은 종가를 정하는 단일가 접수라서, 그 사이에 낸 주문은 마감 때 한꺼번에 가격이 정해져요. 호가 수량 단위는 1g이고, 한 번에 최대 5,000g(5kg)까지 호가할 수 있어요.</p>

<h2 id="sec-fee" style="color:#20242c;font-family:'Noto Serif KR', serif;">금현물 수수료는 얼마고 부가세는 어디에 붙나요?</h2>

<p>온라인 기준 수수료는 거래금액의 0.3%이고, 그 수수료에 10% 부가세가 따로 붙어요. <span style="background-color:#ffe9a6;padding:0 2px;">매매 자체에는 부가세가 없고 수수료에만 부가세가 붙는다</span>는 점이 주식과 달라요.</p>

<ul style="line-height:1.9;">
  <li>매수·매도 모두 수수료 0.3%(온라인 기준)가 나가요.</li>
  <li>수수료의 10%가 부가세로 따로 붙어요.</li>
  <li>주식과 달리 매도 거래세는 없어요.</li>
  <li>위탁증거금은 현금 100%이고, 수수료를 감안해 실제로는 100.6%가 필요해요(미수 방지).</li>
</ul>

<div style="border:1px solid #3b4250;margin:16px 0;"><div style="background:#3b4250;color:#fff;font-weight:700;padding:6px 14px;">수수료율은 증권사마다 다를 수 있어요</div><div style="padding:12px 16px;">0.3%는 한국거래소 문서가 안내한 온라인 기준이에요. 증권사별 실제 수수료율과 이벤트는 이 글에서 확인하지 못했으니, 계좌를 열 증권사의 수수료 안내를 직접 보세요.</div></div>

<h2 id="sec-receipt" style="color:#20242c;font-family:'Noto Serif KR', serif;">1g에 20만 원이라면 10g을 사고팔 때 실제로 얼마가 남나요?</h2>

<p>가격이 10% 올랐을 때 10g 기준 순수익은 186,140원이에요. 가격이 그대로면 수수료와 부가세만큼 13,200원이 줄어요.</p>

<p>아래 가격은 계산을 쉽게 하려고 정한 <span style="background-color:#ffe9a6;padding:0 2px;">가정 값이고 실제 금 시세가 아니에요.</span> 가격이 오르거나 내릴 것이라고 예측하는 내용도 아니에요.</p>

<p><b>경우 1. 10g을 사서 10% 오른 뒤 파는 경우</b></p>

<div style="border:1px dashed #999;font-family:monospace;padding:12px 16px;max-width:420px;margin:16px auto;">
매수 200,000원 × 10g ……… 2,000,000원<br>
매수 수수료 0.3% ……… 6,000원<br>
수수료 부가세 10% ……… 600원<br>
매도 220,000원 × 10g ……… 2,200,000원<br>
매도 수수료 0.3% ……… 6,600원<br>
수수료 부가세 10% ……… 660원<br>
----------------------------<br>
매매차익 ……… 200,000원<br>
비용 합계 ……… 13,860원<br>
세금(양도·배당) ……… 0원<br>
<b>순수익 ……… 186,140원</b>
</div>

<p><b>경우 2. 50g을 사서 10% 오른 뒤 파는 경우</b></p>

<ul style="line-height:1.9;">
  <li>매수 10,000,000원, 수수료 30,000원, 부가세 3,000원.</li>
  <li>매도 11,000,000원, 수수료 33,000원, 부가세 3,300원.</li>
  <li>매매차익 1,000,000원에서 비용 69,300원을 빼면 순수익은 930,700원이에요.</li>
</ul>

<p><b>경우 3. 10g을 사서 가격이 그대로일 때 파는 경우</b></p>

<ul style="line-height:1.9;">
  <li>매수 수수료 6,000원 + 부가세 600원, 매도 수수료 6,000원 + 부가세 600원.</li>
  <li>차익은 0원인데 비용이 13,200원이라 -13,200원이에요.</li>
</ul>

<p>세 경우를 보면 금값이 안 올라도 비용은 꼭 나간다는 것을 알 수 있어요. 한국거래소 설명서도 가격 변동에 따른 손실이 날 수 있다고 안내해요.</p>

<h2 id="sec-compare" style="color:#20242c;font-family:'Noto Serif KR', serif;">골드뱅킹이나 금 펀드와는 무엇이 다른가요?</h2>

<p>가장 큰 차이는 세금이에요. <span style="background-color:#ffe9a6;padding:0 2px;">골드뱅킹과 금펀드는 매매차익에 배당소득세 15.4%가 붙지만, 금현물 장내 거래는 비과세</span>예요(한국거래소 문서 기준).</p>

<table style="border-collapse:collapse;width:100%;font-size:14px;">
  <thead><tr style="background:#3b4250;color:#fff;"><th style="padding:6px;border:1px solid #3b4250;">구분</th><th style="padding:6px;border:1px solid #3b4250;">금현물(KRX)</th><th style="padding:6px;border:1px solid #3b4250;">골드뱅킹</th><th style="padding:6px;border:1px solid #3b4250;">금펀드</th></tr></thead>
  <tbody>
    <tr><td style="padding:6px;border:1px solid #ccc;">거래단위</td><td style="padding:6px;border:1px solid #ccc;">1g</td><td style="padding:6px;border:1px solid #ccc;">0.01g</td><td style="padding:6px;border:1px solid #ccc;">상품별로 다름</td></tr>
    <tr><td style="padding:6px;border:1px solid #ccc;">수수료</td><td style="padding:6px;border:1px solid #ccc;">0.3%(온라인)</td><td style="padding:6px;border:1px solid #ccc;">통장 1%, 실물 5%</td><td style="padding:6px;border:1px solid #ccc;">선취 1~1.5%</td></tr>
    <tr><td style="padding:6px;border:1px solid #ccc;">매매차익 세금</td><td style="padding:6px;border:1px solid #ccc;">비과세</td><td style="padding:6px;border:1px solid #ccc;">배당소득세 15.4%</td><td style="padding:6px;border:1px solid #ccc;">배당소득세 15.4%</td></tr>
    <tr><td style="padding:6px;border:1px solid #ccc;">실물 인출</td><td style="padding:6px;border:1px solid #ccc;">가능(100g·1kg)</td><td style="padding:6px;border:1px solid #ccc;">실물거래만 가능</td><td style="padding:6px;border:1px solid #ccc;">불가</td></tr>
  </tbody>
</table>
<p style="font-size:13px;color:#666;">자료: 한국거래소 금 현물시장 매매거래 설명서(2024년 3월 심의), KRX 금시장 리플릿(2023년 12월 기준)</p>

<figure style="margin:20px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/krx-gold-spot-trading-2026-2.png" alt="같은 수익 20만 원일 때 순수익 비교: 금현물 186,140원, 골드뱅킹 127,200원(단순화)" style="width:100%;border-radius:8px;"><figcaption style="font-size:13px;color:#666;">같은 20만 원 수익의 순수익 비교(가정 값, 단순화 계산)</figcaption></figure>

<p>위 막대는 A씨의 경우 1(수익 20만 원)을 골드뱅킹에 그대로 옮겨 단순 계산한 값이에요.</p>

<ul style="line-height:1.9;">
  <li>골드뱅킹 통장거래 수수료를 매수·매도에 1%씩 적용하면 20,000원 + 22,000원 = 42,000원이에요.</li>
  <li>매매차익 20만 원에 배당소득세 15.4%를 곱하면 30,800원이에요.</li>
  <li>200,000 − 42,000 − 30,800 = 127,200원이에요. 금현물은 186,140원이었어요.</li>
</ul>

<p>실제 세금은 과세 방식에 따라 달라질 수 있어서 이 비교는 방향을 보는 용도로만 쓰세요. 금과 관련된 다른 상품 구조가 궁금하다면 <a href="https://sensitiveboss3.tistory.com/entry/etn-early-redemption-tax" style="color:inherit;text-decoration:underline;">ETN 조기상환 세금</a> 글에서 상품 형태에 따라 과세가 달라지는 사례를 볼 수 있어요.</p>

<h2 id="sec-out" style="color:#20242c;font-family:'Noto Serif KR', serif;">금을 실물로 찾으면 왜 부가세를 내나요?</h2>

<p>거래소 안에서는 부가세가 없지만, 골드바를 인출하는 순간 매수가격의 10%를 부가세로 내요. 한국거래소 문서에는 "금 인출 시 매수가격(평균매입금액)의 10%"라고 안내돼 있어요.</p>

<p>같은 가정 가격으로 100g 한 개를 찾는 경우를 계산해 볼게요.</p>

<ul style="line-height:1.9;">
  <li>평균 매수가: 1g 20만 원 × 100g = 2,000만 원</li>
  <li>부가세 10%: 200만 원</li>
  <li>인출 수수료: 개당 2만원 내외(설명서에는 건당 1만원 + 개당 2만원으로 안내)</li>
  <li>합계: 약 203만 원 안팎. 인출은 1~2일 걸려요.</li>
</ul>

<div style="border:1px solid #3b4250;margin:16px 0;"><div style="background:#3b4250;color:#fff;font-weight:700;padding:6px 14px;">한 번 찾은 금은 되돌릴 수 없어요</div><div style="padding:12px 16px;">품질 관리 때문에 한 번 인출한 골드바는 다시 입고해 KRX 시장에서 거래할 수 없어요. 금현물 잔고는 같은 명의 계좌로만 옮길 수 있어요.</div></div>

<p>시중 금은방에서 산 금은 이 시장에 팔 수 없어요. 한국거래소 리플릿은 장외 실물 거래가 디자인·세공·부가세가 포함된 가격으로 이뤄지고, 팔 때는 마모와 순도에 따른 할인이 붙는다고 설명해요.</p>

<h2 id="sec-risk" style="color:#20242c;font-family:'Noto Serif KR', serif;">시작하기 전에 어떤 위험을 알아 두어야 하나요?</h2>

<p>가격이 내려서 손실이 날 수 있다는 점이 가장 기본적인 위험이에요. 한국거래소 설명서는 유가·환율 같은 경제 요인과 전쟁·정변 같은 정치 요인에 따라 금 가치가 내려 손실을 입을 수 있다고 적었어요.</p>

<ul style="line-height:1.9;">
  <li>하루 호가 제한폭은 전일 종가 대비 상하 10%예요.</li>
  <li>호가는 지정가만 가능하고, 주문은 당일 장 종료까지만 유효해요.</li>
  <li>국내 금 가격은 국제 금시세와 환율, 국내 수급의 영향을 받아요(KRX 리플릿).</li>
  <li>"ㅇㅇ금거래소" 같은 이름은 한국거래소와 무관한 민간업체일 수 있어요. 한국거래소가 리플릿에서 직접 주의하라고 한 부분이에요.</li>
</ul>

<p>환율과 해외 자산에 투자하는 상품이 궁금하다면 <a href="https://sensitiveboss3.tistory.com/entry/dollar-etf-exchange-rate-comparison" style="color:inherit;text-decoration:underline;">달러 ETF 환율 비교</a> 글을, 비용이 장기 수익률에 미치는 영향은 <a href="https://sensitiveboss3.tistory.com/entry/leverage-etf-sideways-loss-table" style="color:inherit;text-decoration:underline;">레버리지 ETF 횡보 손실표</a> 글을 같이 읽어 보세요.</p>

<figure style="margin:20px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/krx-gold-spot-trading-2026-3.png" alt="금현물·골드뱅킹·금펀드 비교: 거래단위, 수수료, 세금, 인출" style="width:100%;border-radius:8px;"><figcaption style="font-size:13px;color:#666;">금현물·골드뱅킹·금펀드 한눈 비교 (자료: 한국거래소 문서)</figcaption></figure>

<h2 id="sec-learn" style="color:#20242c;font-family:'Noto Serif KR', serif;">A씨는 이 계산에서 무엇을 알게 되었나요?</h2>

<p>A씨는 "세금 0원"이 곧 "비용 0원"은 아니라는 점을 확인했어요. 비용은 수수료와 그 부가세, 그리고 인출할 때의 부가세로 나뉘어 있었어요.</p>

<div style="border:1px solid #3b4250;margin:16px 0;"><div style="background:#3b4250;color:#fff;font-weight:700;padding:6px 14px;">A씨가 정리한 금현물 비용표</div><div style="padding:12px 16px;">
<table style="border-collapse:collapse;width:100%;font-size:14px;">
  <thead><tr><th style="padding:6px;border-bottom:1px solid #3b4250;text-align:left;">항목</th><th style="padding:6px;border-bottom:1px solid #3b4250;text-align:left;">내용</th></tr></thead>
  <tbody>
    <tr><td style="padding:6px;">매매차익 세금</td><td style="padding:6px;">개인 비과세, 금융소득종합과세 제외</td></tr>
    <tr><td style="padding:6px;">거래 수수료</td><td style="padding:6px;">온라인 0.3% + 수수료의 10% 부가세</td></tr>
    <tr><td style="padding:6px;">매도 거래세</td><td style="padding:6px;">없음</td></tr>
    <tr><td style="padding:6px;">실물 인출</td><td style="padding:6px;">매수가 10% 부가세 + 개당 2만원 내외</td></tr>
    <tr><td style="padding:6px;">거래 단위·시간</td><td style="padding:6px;">1g, 09:00~15:30, 당일 결제</td></tr>
  </tbody>
</table></div></div>

<p>비용을 직접 계산해 본 뒤에야 A씨는 자신이 금을 실물로 찾을 생각인지, 계좌에서 시세만 따라갈 생각인지부터 정하기로 했어요. 어느 쪽이든 투자 여부는 본인이 판단하는 일이고, 이 글은 어느 쪽도 권하지 않아요.</p>

<h2 id="sec-faq" style="color:#20242c;font-family:'Noto Serif KR', serif;">금현물 수수료는 증권사마다 같은가요?</h2>

<p>자주 나오는 질문 네 가지를 한국거래소 문서 기준으로 답했어요.</p>

<details style="margin:8px 0;"><summary><b>금현물 수수료는 증권사마다 같은가요?</b></summary><p>한국거래소 문서는 온라인 기준 0.3%로 안내해요. 증권사별 실제 수수료율은 확인하지 못했으니 이용할 증권사의 안내를 확인하세요.</p></details>

<details style="margin:8px 0;"><summary><b>금현물 수익은 연말정산이나 금융소득종합과세에 들어가나요?</b></summary><p>한국거래소 리플릿은 개인의 장내 매매차익이 양도소득세·배당소득세 비과세이고 금융소득종합과세 대상에도 포함되지 않는다고 안내해요.</p></details>

<details style="margin:8px 0;"><summary><b>1g만 사도 되나요?</b></summary><p>네, 매매거래단위가 1g이에요. 다만 실물 인출은 100g이나 1kg 단위로만 가능해요.</p></details>

<details style="margin:8px 0;"><summary><b>찾은 골드바를 다시 계좌에 넣을 수 있나요?</b></summary><p>없어요. 품질 관리를 위해 한 번 인출한 골드바는 다시 입고해 한국거래소 시장에서 거래할 수 없어요.</p></details>

<div style="border:1px solid #3b4250;margin:16px 0;"><div style="background:#3b4250;color:#fff;font-weight:700;padding:6px 14px;">함께 보면 좋은 글</div><div style="padding:12px 16px;"><ul style="margin:0;padding-left:20px;line-height:1.8;">
<li><a href="https://sensitiveboss3.tistory.com/entry/dollar-etf-exchange-rate-comparison">달러 ETF 환율 비교</a></li>
<li><a href="https://sensitiveboss3.tistory.com/entry/etn-early-redemption-tax">ETN 조기상환 세금</a></li>
<li><a href="https://sensitiveboss3.tistory.com/entry/leverage-etf-sideways-loss-table">레버리지 ETF 횡보장 손실표</a></li>
</ul></div></div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://regulation.krx.co.kr/contents/RGL/04/04010108/KRX_GOLD_Leaflet_20231226.pdf" target="_blank" rel="noopener">한국거래소 - KRX 금시장 안내 리플릿(2023년 12월 기준)</a></li>
    <li><a href="https://download.kiwoom.com/web/gold_tr_mnl.pdf" target="_blank" rel="noopener">한국거래소 개설 금 현물시장 매매거래 설명서(2024년 3월 소비자보호 심의, 키움증권 배포본)</a></li>
    <li><a href="https://gold.krx.co.kr/" target="_blank" rel="noopener">한국거래소 - KRX 금시장 홈페이지(최신 안내 확인용)</a></li>
  </ul>
  <p style="margin-top:6px;">기준일: 2026년 12월 22일 확인. 수치는 위 문서가 작성된 시점의 값이며 이후 바뀌었을 수 있습니다.</p>
</div>

<p style="font-size:13px;color:#666;margin-top:16px;">이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다. 세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을 확인하시기 바랍니다.</p>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","headline":"금현물 수수료와 세금 계산 방법","description":"KRX 금시장 금현물의 온라인 수수료 0.3%, 매매차익 비과세, 인출 시 부가세 10%를 가정 가격으로 계산하고 골드뱅킹·금펀드와 비교했습니다.","author":{"@type":"Person","name":"나도!지식 한입만"},"publisher":{"@type":"Organization","name":"나도!지식 한입만"},"datePublished":"2026-12-22","dateModified":"2026-12-22","mainEntityOfPage":"https://sensitiveboss3.tistory.com/entry/krx-gold-spot-trading-2026"}
</script>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"금현물 수수료는 증권사마다 같은가요?","acceptedAnswer":{"@type":"Answer","text":"한국거래소 문서는 온라인 기준 0.3%로 안내합니다. 증권사별 실제 수수료율은 확인하지 못했으니 이용할 증권사의 안내를 확인해야 합니다."}},{"@type":"Question","name":"금현물 수익은 연말정산이나 금융소득종합과세에 들어가나요?","acceptedAnswer":{"@type":"Answer","text":"한국거래소 리플릿은 개인의 장내 매매차익이 양도소득세·배당소득세 비과세이고 금융소득종합과세 대상에도 포함되지 않는다고 안내합니다."}},{"@type":"Question","name":"1g만 사도 되나요?","acceptedAnswer":{"@type":"Answer","text":"매매거래단위가 1g이라 가능합니다. 다만 실물 인출은 100g이나 1kg 단위로만 할 수 있습니다."}},{"@type":"Question","name":"찾은 골드바를 다시 계좌에 넣을 수 있나요?","acceptedAnswer":{"@type":"Answer","text":"없습니다. 품질 관리를 위해 한 번 인출한 골드바는 다시 입고해 한국거래소 시장에서 거래할 수 없습니다."}}]}
</script>
