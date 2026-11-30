---
keyword: 상한가
title: 상한가 계산 방법, 호가단위 절사까지
slug: upper-price-limit-calculation
track: chart
theme: forest
thumb_style: pop
thumb_title: 상한가 계산|기준가 × 0.3
thumb_note: 호가단위 절사까지
thumb_art: calc
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 2540 (PC 740 / 모바일 1800)
gate1_pass: true (2026-11-30 실측)
serp_check: |
  [2026-11-30] 상위는 증권사·사전·나무위키 등 '상한가 뜻' 사전형. 기존 '상한가 뜻' 보류 사유(정보이득 부족)를 피해,
  기준가×0.3 → 호가단위 절사 → 더한 뒤 재절사 계산을 서로 다른 가격대 4개로 직접 풀어 보여 주는 각도로 진입.
unique_asset: |
  (a) 기준가 9,940·71,300·1,555·185,500원 4개의 상한·하한 직접 계산표(KRX 공식 예시 9,940원 포함), (b) 호가단위 7구간표,
  (c) '정확히 30%가 아닌' 실제 비율 29.87~29.98%, (d) 제한폭이 달라지는 경우(2배 레버리지 60%, 정리매매 등) 정리.
primary_source: |
  - 가격제한폭 ±30%, 제한폭 = 기준가 × 0.3 후 기준가 호가단위 미만 절사, 더한 뒤 재절사, 9,940원 예시(2,982→2,980, 상한 12,920, 하한 6,960), 2배 레버리지 ETF 60%, 정리매매·ELW 등 비적용: 한국거래소(KRX) 영문 사이트 Daily Price Limits·Base Price 페이지.
  - 호가단위 7구간(1/5/10/50/100/500/1,000원, 2023-01-25 시행): 아시아경제·MTN·한국경제 2022-11 개편 보도 일치.
  - KOSPI·KOSDAQ·넥스트레이드 ±30%, 정리매매 제외: 하나증권 복수시장 안내와 일치.
기준일: 2026-11-30
tags: 상한가, 상한가 계산, 하한가 계산, 가격제한폭, 호가단위, 상한가 하한가, 기준가격, 주식 용어
gate_pass: true
gate_pass_note: |
  게이트1 2,540 통과. 게이트2 사전형 SERP 대비 계산 예시 4종으로 정보이득. 게이트4 KRX 공식 계산 규칙+공식 예시 일치, 호가단위는 보도 2곳 일치.
self_check: |
  [2026-11-30] 차트·기초 개념 계산 편. 숲 테마, 팝 그림 3장(compare·steps·bars) + 캐러셀 6장. 매수·매도 권유 없음, 예시 가격은 계산용 가정값.
  내부 링크 3개(발행 글).
refresh_due: 2027-05-30
refresh_reason: "호가단위·가격제한폭 규정 변경 여부 확인, 서치콘솔 검색어 반영"
figure_plan: "3장(팝·forest): 1 계산 3단계 카드 / 2 호가단위 7구간 / 3 실제 상한가 비율 막대 + 요약 캐러셀 6장"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-11-30</p>

<p>상한가는 전날 종가의 30%라고 하는데, 직접 계산해 보면 왜 딱 떨어지지 않을까요? 오늘 상한가는 도대체 얼마로 정해지는 걸까요?</p>

<p>답부터 말하면, <span style="background-color:#fff1a8;padding:0 2px;">상한가는 기준가격 × 1.3이 아니라, 호가단위 미만을 버린 값</span>이에요. 기준가 9,940원이면 12,922원이 아니라 12,920원이 상한가예요.</p>

<div style="border-left:5px solid #1e8a5a;background:#ecf8f1;padding:12px 16px;margin:16px 0;">
  <strong style="color:#145c3c;font-family:'Noto Serif KR', serif;font-size:18px;">📐 한눈에 보는 계산 순서</strong>
  <ol style="margin:10px 0 0 0;padding-left:20px;line-height:1.9;">
    <li>기준가격 × 0.3 = 제한폭</li>
    <li>제한폭에서 기준가격 호가단위 미만을 버립니다</li>
    <li>기준가격 + 제한폭 = 상한가, 이 값도 호가단위 미만을 버립니다</li>
  </ol>
</div>

<div style="margin:24px 0;"><div style="display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding-bottom:8px;"><div style="flex:0 0 82%;max-width:420px;scroll-snap-align:center;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/carousel/upper-price-limit-calculation-01.png" alt="상한가 계산법 표지" style="width:100%;border-radius:14px;display:block;"></div><div style="flex:0 0 82%;max-width:420px;scroll-snap-align:center;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/carousel/upper-price-limit-calculation-02.png" alt="1단계 기준가에 0.3 곱하기" style="width:100%;border-radius:14px;display:block;"></div><div style="flex:0 0 82%;max-width:420px;scroll-snap-align:center;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/carousel/upper-price-limit-calculation-03.png" alt="2단계 호가단위 미만 절사" style="width:100%;border-radius:14px;display:block;"></div><div style="flex:0 0 82%;max-width:420px;scroll-snap-align:center;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/carousel/upper-price-limit-calculation-04.png" alt="3단계 더해서 상한가 구하기" style="width:100%;border-radius:14px;display:block;"></div><div style="flex:0 0 82%;max-width:420px;scroll-snap-align:center;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/carousel/upper-price-limit-calculation-05.png" alt="185,500원 상한가 이중 절사 예시" style="width:100%;border-radius:14px;display:block;"></div><div style="flex:0 0 82%;max-width:420px;scroll-snap-align:center;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/carousel/upper-price-limit-calculation-06.png" alt="마무리 계산 순서 요약" style="width:100%;border-radius:14px;display:block;"></div></div><p style="font-size:13px;color:#888;margin:6px 0 0 0;">옆으로 넘겨 보세요 → (카드 6장 요약)</p></div>

<h2 style="color:#145c3c;font-family:'Noto Serif KR', serif;">목차</h2>
<ol style="line-height:1.9;">
  <li><a href="#sec-1" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">상한가는 무엇이고 계산에 뭐가 필요한가요?</a></li>
  <li><a href="#sec-2" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">1단계. 제한폭은 어떻게 구하나요?</a></li>
  <li><a href="#sec-3" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">2단계. 호가단위로 절사하는 방법</a></li>
  <li><a href="#sec-4" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">3단계. 상한가와 하한가 확인</a></li>
  <li><a href="#sec-5" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">가격대별 4가지 계산 결과</a></li>
  <li><a href="#sec-6" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">30%가 아닌 경우는 언제인가요?</a></li>
  <li><a href="#sec-7" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">자주 틀리는 부분</a></li>
  <li><a href="#sec-8" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">요약표와 자주 묻는 질문</a></li>
</ol>

<h2 id="sec-1" style="color:#145c3c;font-family:'Noto Serif KR', serif;">상한가는 무엇이고 계산에 뭐가 필요한가요?</h2>

<p>상한가는 하루 동안 오를 수 있는 가장 높은 가격이에요. 한국거래소(KRX)는 2026년 11월 기준으로 기준가격 대비 ±30%까지만 하루 가격이 움직이도록 제한하고 있어요.</p>

<p>계산에 필요한 건 딱 두 가지예요.</p>

<ul>
  <li><b>기준가격:</b> 제한폭을 재는 출발점이에요. 보통은 전날 종가이고, 증권사 앱 현재가 화면에서 확인해요.</li>
  <li><b>호가단위표:</b> 가격대마다 주문할 수 있는 최소 간격이 달라요. 이 간격보다 작은 금액은 버려요.</li>
</ul>

<p>호가단위는 2023년 1월 25일 시행된 개편안 기준으로 7구간이에요(보도 기준, 아래 표). 표는 둘로 나눠 적었어요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#ecf8f1;color:#145c3c;"><th style="border:1px solid #cfe3da;padding:8px;">가격대(낮은 쪽)</th><th style="border:1px solid #cfe3da;padding:8px;">호가단위</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">2,000원 미만</td><td style="border:1px solid #cfe3da;padding:8px;">1원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">2,000원 이상 5,000원 미만</td><td style="border:1px solid #cfe3da;padding:8px;">5원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">5,000원 이상 20,000원 미만</td><td style="border:1px solid #cfe3da;padding:8px;">10원</td></tr>
  </tbody>
</table>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#ecf8f1;color:#145c3c;"><th style="border:1px solid #cfe3da;padding:8px;">가격대(높은 쪽)</th><th style="border:1px solid #cfe3da;padding:8px;">호가단위</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">20,000원 이상 50,000원 미만</td><td style="border:1px solid #cfe3da;padding:8px;">50원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">50,000원 이상 200,000원 미만</td><td style="border:1px solid #cfe3da;padding:8px;">100원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">200,000원 이상 500,000원 미만</td><td style="border:1px solid #cfe3da;padding:8px;">500원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">500,000원 이상</td><td style="border:1px solid #cfe3da;padding:8px;">1,000원</td></tr>
  </tbody>
</table>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/upper-price-limit-calculation-2.png" alt="호가단위 7구간: 2천원 미만 1원부터 50만원 이상 1,000원까지" style="width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">가격이 높을수록 호가 한 칸이 커져요. 호가단위는 개편 보도 기준이라 변경 여부는 KRX 공지로 확인해 주세요.</figcaption></figure>

<h2 id="sec-2" style="color:#145c3c;font-family:'Noto Serif KR', serif;">1단계. 제한폭은 어떻게 구하나요?</h2>

<p>제한폭은 기준가격에 0.3을 곱한 금액이에요. KRX 영문 안내의 공식 예시로 기준가 9,940원을 따라가 볼게요.</p>

<ul>
  <li>9,940 × 0.3 = <b>2,982원</b></li>
  <li>아직 이 값을 그대로 쓰지 않아요. 다음 단계에서 호가단위에 맞춰요.</li>
</ul>

<p>이 단계에서 소수점이 나오는 경우도 있어요. 기준가 1,555원이면 1,555 × 0.3 = 466.5원이에요.</p>

<h2 id="sec-3" style="color:#145c3c;font-family:'Noto Serif KR', serif;">2단계. 호가단위로 절사하는 방법</h2>

<p>제한폭은 기준가격이 속한 구간의 호가단위 미만을 버려서 정해요. 9,940원은 5,000원 이상 20,000원 미만 구간이라 호가단위가 10원이에요.</p>

<ol>
  <li>제한폭 2,982원에서 10원 미만인 2원을 버려요.</li>
  <li>제한폭은 <b>2,980원</b>이 돼요.</li>
</ol>

<p>1,555원은 2,000원 미만이라 호가단위가 1원이에요. 466.5원에서 0.5원을 버려 제한폭은 466원이에요.</p>

<h2 id="sec-4" style="color:#145c3c;font-family:'Noto Serif KR', serif;">3단계. 상한가와 하한가 확인</h2>

<p>기준가격에 제한폭을 더하면 상한가, 빼면 하한가예요. 더한 결과가 다른 가격대로 넘어가면 그 구간의 호가단위로 한 번 더 버려요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#ecf8f1;color:#145c3c;"><th style="border:1px solid #cfe3da;padding:8px;">구분</th><th style="border:1px solid #cfe3da;padding:8px;">계산</th><th style="border:1px solid #cfe3da;padding:8px;">결과</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">상한가</td><td style="border:1px solid #cfe3da;padding:8px;">9,940 + 2,980</td><td style="border:1px solid #cfe3da;padding:8px;"><span style="background-color:#fff1a8;padding:0 2px;">12,920원</span></td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">하한가</td><td style="border:1px solid #cfe3da;padding:8px;">9,940 − 2,980</td><td style="border:1px solid #cfe3da;padding:8px;">6,960원</td></tr>
  </tbody>
</table>

<p>이 결과는 KRX 영문 안내의 공식 예시와 같아요(2026년 11월 확인). 상한가 12,920원은 기준가보다 2,980원, 비율로 29.98% 높은 가격이에요.</p>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/upper-price-limit-calculation-1.png" alt="상한가 계산 3단계: 기준가 9,940원에 0.3을 곱해 2,982원, 절사해 2,980원, 더해서 12,920원" style="width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">9,940원 기준 계산 3단계(KRX 공식 예시와 같은 값)</figcaption></figure>

<h2 id="sec-5" style="color:#145c3c;font-family:'Noto Serif KR', serif;">가격대별 4가지 계산 결과</h2>

<p>가격대가 다르면 절사 결과도 달라져요. 아래 값 중 9,940원을 뺀 3개는 계산을 보여 주기 위한 가정 가격이고, 실제 종목이 아니에요. 손으로 한 번, 간단한 코드로 한 번 더 계산해 같은 값이 나온 것만 적었어요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#ecf8f1;color:#145c3c;"><th style="border:1px solid #cfe3da;padding:8px;">기준가</th><th style="border:1px solid #cfe3da;padding:8px;">제한폭(절사 후)</th><th style="border:1px solid #cfe3da;padding:8px;">상한가</th><th style="border:1px solid #cfe3da;padding:8px;">하한가</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">1,555원</td><td style="border:1px solid #cfe3da;padding:8px;">466.5 → 466원</td><td style="border:1px solid #cfe3da;padding:8px;">2,021 → 2,020원</td><td style="border:1px solid #cfe3da;padding:8px;">1,089원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">9,940원</td><td style="border:1px solid #cfe3da;padding:8px;">2,982 → 2,980원</td><td style="border:1px solid #cfe3da;padding:8px;">12,920원</td><td style="border:1px solid #cfe3da;padding:8px;">6,960원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">71,300원</td><td style="border:1px solid #cfe3da;padding:8px;">21,390 → 21,300원</td><td style="border:1px solid #cfe3da;padding:8px;">92,600원</td><td style="border:1px solid #cfe3da;padding:8px;">50,000원</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">185,500원</td><td style="border:1px solid #cfe3da;padding:8px;">55,650 → 55,600원</td><td style="border:1px solid #cfe3da;padding:8px;">241,100 → 241,000원</td><td style="border:1px solid #cfe3da;padding:8px;">129,900원</td></tr>
  </tbody>
</table>

<p>1,555원과 185,500원의 상한가에는 절사가 두 번 들어가요. 제한폭을 버린 뒤, 더한 값이 호가단위가 큰 구간(5원, 500원)으로 넘어가서 한 번 더 버리기 때문이에요.</p>

<div style="border-left:5px solid #1e8a5a;background:#ecf8f1;padding:12px 16px;margin:16px 0;">
  <strong style="color:#145c3c;font-family:'Noto Serif KR', serif;font-size:18px;">🔎 계산하다 알게 된 점</strong>
  <ul style="margin:10px 0 0 0;padding-left:20px;line-height:1.9;">
    <li>4개 모두 실제 상한가는 기준가의 <b>30%에 조금 못 미쳐요</b>(29.87~29.98%).</li>
    <li>기준가 71,300원은 상한가 92,600원이 29.87%로 4개 중 가장 낮았어요.</li>
    <li>호가단위가 클수록 버려지는 금액이 커질 수 있어요.</li>
  </ul>
</div>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/upper-price-limit-calculation-3.png" alt="기준가 대비 실제 상한가 비율: 9,940원 29.98%, 71,300원 29.87%, 1,555원 29.9%, 185,500원 29.92%" style="width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">4가지 가격의 실제 상한가 비율(2026년 11월 기준 계산)</figcaption></figure>

<h2 id="sec-6" style="color:#145c3c;font-family:'Noto Serif KR', serif;">30%가 아닌 경우는 언제인가요?</h2>

<p>모든 종목이 같은 30%는 아니에요. KRX 영문 안내(2026년 11월 확인) 기준으로 몇 가지 예외가 있어요.</p>

<ul>
  <li><b>레버리지 ETF:</b> 기초자산 변동에 배수를 곱하는 상품은 제한폭도 그 배수를 적용해요. 2배 레버리지 ETF는 60%예요.</li>
  <li><b>정리매매 종목:</b> 상장폐지 예정으로 정리매매 중인 종목은 가격제한폭을 적용하지 않아요.</li>
  <li><b>ELW·신주인수권:</b> 이런 증권도 일일 가격제한폭 적용 대상에서 빠져요.</li>
  <li><b>신규상장 종목:</b> 상장 첫날은 기준가격 정하는 방식이 따로 있어요. 해당 종목의 상장 공시를 확인해 주세요.</li>
</ul>

<p>2배 레버리지 ETF를 계산에 넣어 볼게요. 기준가 10,000원이면 제한폭 60%는 6,000원이고, 10,000원 구간 호가단위가 10원이라 그대로 6,000원이에요. 상한가는 16,000원, 하한가는 4,000원이에요(규정에 따른 가정 계산, 실제 상품 아님).</p>

<p>같은 방식으로 기준가 1,000원의 일반 주식도 풀어 볼 수 있어요. 1,000 × 0.3 = 300원이고 호가단위 1원이라 상한가 1,300원, 하한가 700원이에요. 이 경우에는 절사가 일어나지 않아 정확히 30%가 돼요.</p>

<p>하나증권 안내에서도 코스피·코스닥·넥스트레이드는 KRX 기준가격 대비 ±30%이고, 정리매매는 제외라고 설명해요. 넥스트레이드 거래시간은 <a href="https://sensitiveboss3.tistory.com/entry/nextrade-trading-hours-tax" target="_blank" rel="noopener">넥스트레이드 뜻과 거래시간</a> 글에, 시초가를 정하는 동시호가는 <a href="https://sensitiveboss3.tistory.com/entry/call-auction-order-priority" target="_blank" rel="noopener">동시호가 뜻과 체결 우선순위</a> 글에 정리해 두었어요.</p>

<h2 id="sec-7" style="color:#145c3c;font-family:'Noto Serif KR', serif;">자주 틀리는 부분</h2>

<p>직접 계산할 때 틀리기 쉬운 곳은 세 군데예요.</p>

<ol>
  <li><b>기준가격을 잘못 잡는 경우:</b> 어제 종가가 아니라 오늘 시가나 현재가로 계산하면 값이 어긋나요.</li>
  <li><b>호가단위를 한 번만 적용하는 경우:</b> 상한가를 더한 뒤 구간이 바뀌면 그 구간의 호가단위로 한 번 더 버려야 해요.</li>
  <li><b>1.3을 곱하고 끝내는 경우:</b> 9,940 × 1.3 = 12,922원이지만 실제 상한가는 12,920원이에요.</li>
</ol>

<div style="border-left:5px solid #1e8a5a;background:#ecf8f1;padding:12px 16px;margin:16px 0;">
  <strong style="color:#145c3c;font-family:'Noto Serif KR', serif;font-size:18px;">✅ 확인하는 가장 빠른 방법</strong>
  <p style="margin:8px 0 0 0;">기준가격이 권리락 등으로 조정되는 날도 있어요. 손으로 구한 값은 증권사 앱 호가창에 표시되는 상한가·하한가와 맞춰 보는 게 정확해요.</p>
</div>

<h2 id="sec-8" style="color:#145c3c;font-family:'Noto Serif KR', serif;">요약표와 자주 묻는 질문</h2>

<p>상한가는 기준가 × 1.3이 아니라 &quot;제한폭을 버리고, 더한 값도 한 번 더 버린&quot; 값이에요. 아래 표로 순서를 정리하고, 많이 묻는 질문 6개를 이어서 답해요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#ecf8f1;color:#145c3c;"><th style="border:1px solid #cfe3da;padding:8px;">항목</th><th style="border:1px solid #cfe3da;padding:8px;">내용(2026년 11월 KRX 안내 기준)</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">가격제한폭</td><td style="border:1px solid #cfe3da;padding:8px;">기준가격 대비 ±30%</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">제한폭 계산</td><td style="border:1px solid #cfe3da;padding:8px;">기준가 × 0.3, 기준가 호가단위 미만 버림</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">상한·하한가</td><td style="border:1px solid #cfe3da;padding:8px;">기준가 ± 제한폭, 결과의 호가단위 미만 버림</td></tr>
    <tr><td style="border:1px solid #cfe3da;padding:8px;">예외</td><td style="border:1px solid #cfe3da;padding:8px;">2배 레버리지 ETF 60%, 정리매매 등은 제한 없음</td></tr>
  </tbody>
</table>

<h3 style="color:#145c3c;font-family:'Noto Serif KR', serif;">자주 묻는 질문</h3>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">상한가는 전날 종가에 1.3을 곱하면 되나요</summary>
  <p style="margin:10px 0 0 0;">거의 맞지만 호가단위 미만을 버려야 해요. 기준가 9,940원은 1.3을 곱하면 12,922원이지만 실제 상한가는 12,920원이에요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">하한가는 어떻게 계산하나요</summary>
  <p style="margin:10px 0 0 0;">기준가격에서 같은 제한폭을 빼고, 결과의 호가단위 미만을 버려요. 기준가 9,940원이면 9,940 − 2,980 = 6,960원이에요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">상한가와 하한가는 코스피와 코스닥이 다른가요</summary>
  <p style="margin:10px 0 0 0;">KRX 안내 기준으로 코스피·코스닥 모두 기준가격 대비 ±30%예요. 호가단위도 2023년 개편으로 시장이 통일됐다고 보도됐어요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">레버리지 ETF도 30%가 상한인가요</summary>
  <p style="margin:10px 0 0 0;">아니요. 기초자산 변동의 배수를 제한폭에도 적용해요. KRX 예시로 2배 레버리지 ETF는 60%예요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">정리매매 종목에도 상한가가 있나요</summary>
  <p style="margin:10px 0 0 0;">없어요. 상장폐지 예정으로 정리매매 중인 종목은 일일 가격제한폭이 적용되지 않아요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">내 종목 상한가는 어디서 가장 정확히 보나요</summary>
  <p style="margin:10px 0 0 0;">증권사 앱의 호가창이나 현재가 화면에 상한가·하한가가 표시돼요. 직접 계산한 값과 맞는지 비교용으로 쓰면 좋아요.</p>
</details>

<div style="border:1px solid #cfe3da;border-radius:10px;padding:14px 18px;margin:28px 0;background:#f8fcfa;">
  <strong style="color:#145c3c;">함께 보면 좋은 글</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;">
    <li><a href="https://sensitiveboss3.tistory.com/entry/call-auction-order-priority" target="_blank" rel="noopener">동시호가 뜻과 매매체결 우선순위</a></li>
    <li><a href="https://sensitiveboss3.tistory.com/entry/nextrade-trading-hours-tax" target="_blank" rel="noopener">넥스트레이드 뜻과 거래시간 세금 차이</a></li>
    <li><a href="https://sensitiveboss3.tistory.com/entry/single-stock-leverage-etf-rules-timeline" target="_blank" rel="noopener">단일종목 레버리지 ETF 규정 정리</a></li>
  </ul>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://global.krx.co.kr/contents/GLB/06/0602/0602010201/GLB0602010201T5.jsp" target="_blank" rel="noopener">한국거래소(KRX) - Daily Price Limits</a></li>
    <li><a href="https://global.krx.co.kr/contents/GLB/06/0602/0602020202/GLB0602020202T2.jsp" target="_blank" rel="noopener">한국거래소(KRX) - Base Price</a></li>
    <li>호가단위 7구간은 2022년 11월 호가가격단위 개편 보도(아시아경제·한국경제)를 기준으로 했으며 최종 확인은 KRX 공지를 이용해 주세요.</li>
    <li>예시 가격은 계산을 보여 주기 위한 가정값이에요(KRX 공식 예시 9,940원 제외, 실제 종목 아님).</li>
  </ul>
  기준일: 2026년 11월 30일.
</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">
정보 제공을 목적으로 쓴 글이며 특정 종목의 매수·매도를 권유하지 않아요. 예시는 계산을 보여 주기 위한 가정값이고, 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있어요. 상·하한가와 호가단위는 변경될 수 있으니 반드시 한국거래소와 증권사 안내에서 최신 내용을 확인해 주세요.
</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "상한가 계산 방법, 호가단위 절사까지",
  "description": "상한가 계산 방법을 기준가 × 0.3, 호가단위 절사, 더한 뒤 재절사의 3단계로 풀고, 가격대별 4가지 계산 결과와 30%가 아닌 예외를 정리했어요.",
  "author": {
    "@type": "Person",
    "name": "센시티브보스"
  },
  "publisher": {
    "@type": "Organization",
    "name": "센시티브보스"
  },
  "datePublished": "2026-11-30",
  "dateModified": "2026-11-30",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/upper-price-limit-calculation-1.png",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://sensitiveboss3.tistory.com/entry/upper-price-limit-calculation"
  }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "상한가는 전날 종가에 1.3을 곱하면 되나요", "acceptedAnswer": {"@type": "Answer", "text": "거의 맞지만 호가단위 미만을 버려야 해요. 기준가 9,940원은 1.3을 곱하면 12,922원이지만 실제 상한가는 12,920원이에요."}},
    {"@type": "Question", "name": "하한가는 어떻게 계산하나요", "acceptedAnswer": {"@type": "Answer", "text": "기준가격에서 같은 제한폭을 빼고, 결과의 호가단위 미만을 버려요. 기준가 9,940원이면 9,940 − 2,980 = 6,960원이에요."}},
    {"@type": "Question", "name": "상한가와 하한가는 코스피와 코스닥이 다른가요", "acceptedAnswer": {"@type": "Answer", "text": "KRX 안내 기준으로 코스피·코스닥 모두 기준가격 대비 ±30%예요. 호가단위도 2023년 개편으로 시장이 통일됐다고 보도됐어요."}},
    {"@type": "Question", "name": "레버리지 ETF도 30%가 상한인가요", "acceptedAnswer": {"@type": "Answer", "text": "아니요. 기초자산 변동의 배수를 제한폭에도 적용해요. KRX 예시로 2배 레버리지 ETF는 60%예요."}},
    {"@type": "Question", "name": "정리매매 종목에도 상한가가 있나요", "acceptedAnswer": {"@type": "Answer", "text": "없어요. 상장폐지 예정으로 정리매매 중인 종목은 일일 가격제한폭이 적용되지 않아요."}},
    {"@type": "Question", "name": "내 종목 상한가는 어디서 가장 정확히 보나요", "acceptedAnswer": {"@type": "Answer", "text": "증권사 앱의 호가창이나 현재가 화면에 상한가·하한가가 표시돼요. 직접 계산한 값과 맞는지 비교용으로 쓰면 좋아요."}}
  ]
}
</script>
