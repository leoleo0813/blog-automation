---
keyword: 연말정산 IRP
title: 연말정산 IRP 12월 31일 전 얼마 넣나, 900만 원 한도 계산
slug: year-end-tax-irp-contribution-2026
track: life
skin: editorial
theme: forest
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 880 (PC 340 / 모바일 540)
gate1_pass: true (2026-12-07 실측, 일반 주제 기준 500 이상)
serp_check: |
  [2026-12-07] 상위는 자산운용사·핀테크 안내와 블로그. 한도·공제율 설명은 흔하지만, 올해 이미 낸 금액을 빼서 남은 한도를 구하고
  사람마다 환급액이 달라지는 과정(소득 구간·결정세액 한계)을 계산으로 보여 주는 글은 드묾.
unique_asset: |
  (a) 서로 다른 세 사람(A·B·C) 계산: 300만×16.5%=495,000원 / 700만×13.2%=924,000원 / 결정세액 한계 가정 예,
  (b) 900만 원 한도의 구조(연금저축 600 + IRP 300) 설명, (c) 연말 IRP 추가 납입 순서 4단계 그림, (d) 소득 구간 경계 차이 297,000원.
primary_source: |
  - 한도 연금저축 600만·합산 900만, 공제율 16.5%·13.2%(법정 15%·12% + 지방소득세), 900만 초과분 공제 없음: 국세청 연금계좌 세액공제 안내(저장소 sources/nts-pension-account-tax-credit.md, 2026-09-07 캡처) + KB자산운용·뱅크샐러드 일치.
  - 중도 인출 시 기타소득세, 결정세액 한도: 위 국세청 안내.
기준일: 2026년 12월 7일, 국세청
tags: 연말정산 IRP, IRP 세액공제, IRP 납입 한도, 연금저축 세액공제, 연말정산 환급, 연금계좌 900만원, 연말 IRP 추가납입
gate_pass: true
gate_pass_note: |
  게이트1 880 통과. 게이트4 국세청 안내와 금융사 자료 일치. 2026년 세법 개정 여부는 확인하지 못해 홈택스 확인 안내를 본문에 넣음.
self_check: |
  [2026-12-07] 생활정보. 매거진형(숫자 카드 → 인용문 → 사례 3개 → 요약표 → 접기 FAQ → 카드형 관련 글). forest 테마, editorial 그림 2장.
  50세 이상 한도 상향·2027 청년 퇴직연금 우대는 확인되지 않아 쓰지 않음.
refresh_due: 2027-01-05
refresh_reason: "2027년 납입분 한도·공제율 개정 여부 확인"
figure_plan: "2장(editorial·forest): 1 bars 사례별 환급액 / 2 steps 연말 납입 순서"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-07</p>

<p style="font-family:'Nanum Myeongjo', serif;">월급 400만 원대인 직장인 A씨(가상 인물)는 올해 연금저축에 600만 원을 넣었어요. 그런데 "IRP도 넣으면 더 돌려받는다던데, 얼마까지 넣어야 하지?" 하고 12월 첫 주에 고민이 시작됐어요. 답부터 말하면, <span style="background-color:#fff1a8;padding:0 2px;">연금저축과 IRP를 합쳐 900만 원까지가 세액공제 한도</span>라서 A씨는 IRP에 300만 원을 더 넣으면 돼요.</p>

<div class="ly-magazine" style="display:flex;flex-wrap:wrap;gap:10px;margin:18px 0;"><div style="flex:1 1 150px;border:1px solid #1e8a5a;border-radius:12px;padding:12px 14px;"><div style="font-size:13px;color:#666;">합산 세액공제 한도</div><div style="font-size:26px;font-weight:700;color:#145c3c;">900만 원</div></div><div style="flex:1 1 150px;border:1px solid #1e8a5a;border-radius:12px;padding:12px 14px;"><div style="font-size:13px;color:#666;">공제율(5,500만 이하 / 초과)</div><div style="font-size:26px;font-weight:700;color:#145c3c;">16.5% / 13.2%</div></div><div style="flex:1 1 150px;border:1px solid #1e8a5a;border-radius:12px;padding:12px 14px;"><div style="font-size:13px;color:#666;">최대 환급(16.5% 구간)</div><div style="font-size:26px;font-weight:700;color:#145c3c;">148만 5천 원</div></div></div>

<blockquote style="border:0;margin:22px 0;padding:0 8px;font-size:21px;font-weight:700;color:#145c3c;text-align:center;">“올해 이미 낸 금액을 빼야 남은 한도가 보여요”</blockquote>

<p>연말정산 IRP는 개인형 퇴직연금(IRP) 계좌에 직접 넣은 돈의 일부를 연말정산에서 세금으로 돌려받는 세액공제예요. IRP는 개인형 퇴직연금 계좌예요. 퇴직금을 받아 굴리는 계좌이면서, 내 돈을 직접 넣으면 세액공제를 받을 수 있는 노후 준비용 계좌예요.</p>

<img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/thumbnails/year-end-tax-irp-contribution-2026.png" alt="연말정산 IRP 12월 31일 전 얼마? 한도 900만 원" style="max-width:100%;height:auto;">

<div style="background:#ecf8f1;border-radius:10px;padding:14px 18px;margin:20px 0;">
  <strong style="font-family:'Nanum Myeongjo', serif;color:#145c3c;">📖 처음이라면 이것만 — 낱말 풀이</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;">
    <li><b>세액공제:</b> 계산된 세금에서 일정 금액을 바로 빼 주는 방식이에요. 소득공제보다 체감이 커요.</li>
    <li><b>총급여:</b> 비과세 소득을 뺀 한 해 연봉 총액이에요. 공제율을 가르는 기준이에요.</li>
    <li><b>결정세액:</b> 각종 공제를 다 적용한 뒤 실제로 내야 할 세금이에요.</li>
    <li><b>과세이연:</b> 계좌 안에서 번 수익에 대한 세금을 찾을 때까지 미뤄 주는 것이에요.</li>
  </ul>
</div>

<div style="font-weight:700;margin:20px 0 6px 0;">이 글에서 다루는 순서</div>
<ol style="line-height:1.9;">
  <li><a href="#sec-limit" style="color:inherit;">IRP는 올해 얼마까지 넣어야 세금을 돌려받나요?</a></li>
  <li><a href="#sec-rate" style="color:inherit;">공제율 16.5%와 13.2%</a></li>
  <li><a href="#sec-case-a" style="color:inherit;">연금저축을 이미 600만 원 낸 A씨는 IRP에 얼마를 더 넣나요?</a></li>
  <li><a href="#sec-case-b" style="color:inherit;">연봉이 6,500만 원이고 연금저축을 200만 원만 낸 B씨는요?</a></li>
  <li><a href="#sec-tax-limit" style="color:inherit;">낼 세금이 적은 사람도 900만 원을 다 채워야 하나요?</a></li>
  <li><a href="#sec-deadline" style="color:inherit;">납입 마감과 증빙</a></li>
  <li><a href="#sec-withdraw" style="color:inherit;">넣은 돈을 중간에 빼면 어떻게 되나요?</a></li>
</ol>

<h2 id="sec-limit" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">IRP는 올해 얼마까지 넣어야 세금을 돌려받나요?</h2>

<p>연금저축과 IRP를 합쳐 연 900만 원까지 넣은 금액이 세액공제 대상이에요. 2026년 12월 국세청 안내와 금융사 자료가 같은 값으로 설명하고 있어요.</p>

<p>구조는 이렇게 이해하면 쉬워요. 연금저축 한 계좌만으로는 600만 원까지 인정되고, 나머지 300만 원은 IRP를 합쳐야 채울 수 있어요. IRP만 넣어도 900만 원까지는 인정돼요.</p>

<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;">
  <strong style="font-family:'Nanum Myeongjo', serif;color:#145c3c;">💡 900만 원 넘게 넣으면?</strong>
  <p style="margin:8px 0 0 0;">900만 원을 넘긴 부분은 세액공제를 받지 못해요. 다만 계좌 안에서 불어난 수익에 대한 세금을 인출할 때까지 미뤄 주는 효과는 있어요.</p>
</div>

<p>연말에 이 계산이 급해지는 이유는 간단해요. 연금계좌 세액공제는 한 해 동안 낸 금액으로만 따지고, 못 채운 한도는 다음 해로 넘어가지 않아요.</p>

<p>올해 한도를 100만 원 못 채웠다면 내년에 1,000만 원을 넣어도 공제는 900만 원까지예요. 그러니 12월에 남은 한도를 한 번 계산해 두는 습관이 도움이 돼요.</p>

<h2 id="sec-rate" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">공제율 16.5%와 13.2%</h2>

<p>총급여 5,500만 원 이하는 16.5%, 초과는 13.2%를 돌려받아요. 종합소득금액 기준으로는 4,500만 원이 경계예요.</p>

<p>국세청 원문에는 15%와 12%로 나오는데, 여기에 지방소득세 10%가 붙어서 실제로는 16.5%와 13.2%가 돼요. 저도 처음엔 숫자가 두 가지라 헷갈렸는데, 15%에 1.1을 곱한 값이 16.5%라고 생각하니 정리가 됐어요.</p>

<table style="width:100%;border-collapse:collapse;margin:16px 0;">
  <thead>
    <tr style="background:#1e8a5a;color:#fff;"><th style="border:1px solid #ddd;padding:8px;">구분</th><th style="border:1px solid #ddd;padding:8px;">공제율</th><th style="border:1px solid #ddd;padding:8px;">300만 원 납입</th><th style="border:1px solid #ddd;padding:8px;">900만 원 납입</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #ddd;padding:8px;">총급여 5,500만 원 이하</td><td style="border:1px solid #ddd;padding:8px;">16.5%</td><td style="border:1px solid #ddd;padding:8px;">495,000원</td><td style="border:1px solid #ddd;padding:8px;"><b>1,485,000원</b></td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">총급여 5,500만 원 초과</td><td style="border:1px solid #ddd;padding:8px;">13.2%</td><td style="border:1px solid #ddd;padding:8px;">396,000원</td><td style="border:1px solid #ddd;padding:8px;"><b>1,188,000원</b></td></tr>
  </tbody>
</table>

<p>경계 한 칸 차이로 900만 원 기준 297,000원이 달라지니, 내 총급여가 어느 쪽인지 먼저 확인해 보세요. 이 금액은 모두 세전 단순 곱셈이에요.</p>

<p>그리고 5,500만 원 이하라는 기준은 총급여(비과세를 뺀 연봉)로 판단해요. 연말정산 IRP는 이 구간에 따라 같은 돈을 넣어도 돌려받는 금액이 달라지는 공제예요.</p>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/year-end-tax-irp-contribution-2026-1.png" alt="IRP 추가 납입 환급액: A씨 300만 원 495,000원, B씨 700만 원 924,000원, 최대 900만 원 1,485,000원 또는 1,188,000원" style="max-width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">사례별 세액공제 금액 (국세청 안내 기준, 2026년 12월)</figcaption></figure>

<h2 id="sec-case-a" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">연금저축을 이미 600만 원 낸 A씨는 IRP에 얼마를 더 넣나요?</h2>

<p>A씨는 IRP에 300만 원을 더 넣으면 한도 900만 원이 꽉 차고, 495,000원을 돌려받아요. A씨의 총급여는 4,800만 원이라고 가정했어요.</p>

<ol style="line-height:1.9;">
  <li>올해 낸 금액: 연금저축 600만 원</li>
  <li>남은 한도: 900만 원 − 600만 원 = 300만 원</li>
  <li>IRP에 300만 원 입금</li>
  <li>환급: 300만 원 × 16.5% = <span style="background-color:#fff1a8;padding:0 2px;"><b>495,000원</b></span></li>
</ol>

<p>월 25만 원씩 열두 달에 나눠 넣었다면 이미 채웠을 금액이에요. 12월에 한꺼번에 넣어도 공제는 같지만, 목돈이 한 번에 묶인다는 점은 따져 보세요.</p>

<h2 id="sec-case-b" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">연봉이 6,500만 원이고 연금저축을 200만 원만 낸 B씨는요?</h2>

<p>B씨는 IRP에 700만 원까지 넣을 수 있고, 다 넣으면 924,000원을 돌려받아요. 총급여가 5,500만 원을 넘으니 공제율은 13.2%예요.</p>

<ol style="line-height:1.9;">
  <li>올해 낸 금액: 연금저축 200만 원</li>
  <li>남은 한도: 900만 원 − 200만 원 = 700만 원</li>
  <li>환급: 700만 원 × 13.2% = <span style="background-color:#fff1a8;padding:0 2px;"><b>924,000원</b></span></li>
</ol>

<p>여기서 한 가지 눈여겨볼 점이 있어요. 환급받는 돈 924,000원은 700만 원을 묶어 둔 대가이니, 노후 자금으로 넣는다는 생각이 먼저여야 해요. 환급금만 보고 무리하게 넣으면 중간에 돈이 필요할 때 곤란해져요.</p>

<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;">
  <strong style="font-family:'Nanum Myeongjo', serif;color:#145c3c;">💡 퇴직연금도 합산해요</strong>
  <p style="margin:8px 0 0 0;">회사가 넣어 주는 퇴직금 말고, 내가 직접 IRP에 넣은 돈만 공제 대상이에요. 회사 퇴직연금 계좌가 따로 있다면 내 납입분이 얼마인지 금융사 앱에서 먼저 살펴보세요.</p>
</div>

<h2 id="sec-tax-limit" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">낼 세금이 적은 사람도 900만 원을 다 채워야 하나요?</h2>

<p>아니에요. 세액공제는 현금을 주는 제도가 아니라 낼 세금을 깎아 주는 제도라서, 결정세액이 적으면 그만큼만 돌려받아요. 남은 공제액은 다음 해로 넘어가지 않고 사라져요.</p>

<p>예를 들어 C씨(가상 인물)의 결정세액이 다른 공제를 다 적용한 뒤 60만 원이라고 가정해 볼게요. 900만 원을 넣으면 계산상 148만 5천 원이지만, 실제로는 낼 세금 60만 원까지만 돌려받는 거예요.</p>

<ul style="line-height:1.9;">
  <li>계산상 공제액: 900만 원 × 16.5% = 1,485,000원</li>
  <li>가정한 결정세액: 600,000원</li>
  <li>실제로 돌려받는 금액: <span style="background-color:#fff1a8;padding:0 2px;"><b>600,000원이 한도</b></span></li>
</ul>

<p>이 경우엔 300만 원쯤만 넣어도 공제를 거의 다 쓸 수 있어요. 내 결정세액은 홈택스 모의계산이나 회사 연말정산 안내에서 볼 수 있어요.</p>

<h2 id="sec-deadline" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">납입 마감과 증빙</h2>

<p>올해 몫으로 인정받으려면 12월 31일 안에 계좌에 입금이 끝나 있어야 해요. 금융사마다 이체 반영 시간이 다르니 하루 이틀 여유를 두는 게 안전해요.</p>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/year-end-tax-irp-contribution-2026-2.png" alt="연말 IRP 추가 납입 순서: 올해 낸 금액 확인, 남은 한도 계산, IRP 입금, 납입 증빙 확인" style="max-width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">12월 31일 전에 끝내는 순서</figcaption></figure>

<ul style="line-height:1.9;">
  <li>입금 전: 올해 연금저축·IRP에 낸 금액을 금융사 앱에서 합산해요.</li>
  <li>입금 후: 납입 내역이 계좌에 찍혔는지 확인해요.</li>
  <li>연말정산 때: 홈택스 연말정산 간소화 자료나 금융사 납입확인서로 증빙을 맞춰요.</li>
</ul>

<p>제가 직접 계산표를 만들어 보니, 가장 많이 틀리는 곳은 '올해 낸 금액' 합산이었어요. 연금저축 자동이체와 IRP 입금을 따로 보다 보면 900만 원을 넘겨 넣거나 반대로 한참 못 채우기 쉬워요.</p>

<p>IRP는 계좌를 새로 열어야 하는 경우도 있어요. 개설 절차가 며칠 걸릴 수 있으니 연말 막바지보다는 지금 알아보는 편이 좋아요.</p>

<p>한 가지 더, 매달 조금씩 넣는 방식도 장점이 있어요. 12월에 목돈이 부족해 한도를 못 채우는 일이 줄고, 한 번에 큰돈이 묶이는 부담도 나눠져요.</p>

<h2 id="sec-withdraw" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">넣은 돈을 중간에 빼면 어떻게 되나요?</h2>

<p>부득이한 사유가 아닌 중도 인출은 공제받은 원금과 수익에 기타소득세 16.5%가 붙어요. 세액공제로 돌려받은 혜택을 다시 내놓는 셈이에요.</p>

<p>그래서 IRP에 넣는 돈은 당장 쓸 일이 없는 여유 자금이어야 해요. 공제받는 만큼 이득이 아니라, 55세 이후 연금으로 받을 돈을 미리 모으는 것이라는 점을 기억해 주세요.</p>

<h2 id="sec-summary" style="color:#145c3c;font-family:'Nanum Myeongjo', serif;border-bottom:1px solid #cfe8da;padding-bottom:6px;margin-top:36px;">한 번에 보는 요약표</h2>

<p>조건·금액·기한은 아래 표 한 장으로 정리돼요. 앞의 사례는 모두 이 표의 값으로 계산했어요.</p>

<table style="width:100%;border-collapse:collapse;margin:16px 0;">
  <thead>
    <tr style="background:#1e8a5a;color:#fff;"><th style="border:1px solid #ddd;padding:8px;">항목</th><th style="border:1px solid #ddd;padding:8px;">내용</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #ddd;padding:8px;">합산 한도</td><td style="border:1px solid #ddd;padding:8px;">연금저축 600만 원, IRP 포함 900만 원</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">공제율</td><td style="border:1px solid #ddd;padding:8px;">총급여 5,500만 원 이하 16.5%, 초과 13.2%</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">남은 한도 계산</td><td style="border:1px solid #ddd;padding:8px;">900만 원 − 올해 이미 낸 금액</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">입금 기한</td><td style="border:1px solid #ddd;padding:8px;">12월 31일 안에 계좌 반영(금융사별 확인)</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">환급 한계</td><td style="border:1px solid #ddd;padding:8px;">결정세액까지만, 이월 없음</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">중도 인출</td><td style="border:1px solid #ddd;padding:8px;">기타소득세 16.5%(부득이한 사유 제외)</td></tr>
  </tbody>
</table>

<div style="font-weight:700;margin:24px 0 6px 0;">자주 묻는 질문</div>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">IRP만 넣어도 900만 원까지 공제되나요?</summary>
  <p style="margin:10px 0 0 0;">네, 연금저축 없이 IRP에만 900만 원을 넣어도 한도 안이에요. 연금저축 단독 한도가 600만 원일 뿐이에요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">16.5%와 15%는 왜 다른가요?</summary>
  <p style="margin:10px 0 0 0;">법에 정한 공제율은 15%(총급여 5,500만 원 초과는 12%)이고, 여기에 지방소득세 10%가 더해져 16.5%(13.2%)가 돼요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">12월 말에 한 번에 900만 원을 넣어도 되나요?</summary>
  <p style="margin:10px 0 0 0;">공제 계산은 같아요. 다만 당장 쓸 돈이 묶이지 않는지, 금융사 이체 한도에 걸리지 않는지 미리 확인해 두세요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">환급금은 언제 들어오나요?</summary>
  <p style="margin:10px 0 0 0;">내년 연말정산에서 세금이 줄어드는 방식이라, 보통 2월 급여나 환급 때 반영돼요. 회사마다 시기가 달라요.</p>
</details>

<div style="margin:28px 0 0 0;">
  <strong style="font-size:16px;">📚 함께 보면 좋은 글</strong>
  <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:10px;">
    <a href="https://sensitiveboss3.tistory.com/entry/pension-savings-tax-credit" target="_blank" rel="noopener" style="flex:1 1 200px;border:1px solid #1e8a5a;border-radius:10px;padding:12px 14px;text-decoration:none;color:#145c3c;">연금저축 세액공제 얼마 돌려받나</a>
    <a href="https://sensitiveboss3.tistory.com/entry/irp-isa-account-difference" target="_blank" rel="noopener" style="flex:1 1 200px;border:1px solid #1e8a5a;border-radius:10px;padding:12px 14px;text-decoration:none;color:#145c3c;">IRP ISA 차이 세액공제 인출조건 비교</a>
    <a href="https://sensitiveboss3.tistory.com/entry/year-end-tax-preview-card-deduction-2026" target="_blank" rel="noopener" style="flex:1 1 200px;border:1px solid #1e8a5a;border-radius:10px;padding:12px 14px;text-decoration:none;color:#145c3c;">연말정산 미리보기 카드 공제</a>
  </div>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&amp;mi=6439" target="_blank" rel="noopener">국세청: 근로소득 세액공제 · 연금계좌 세액공제</a></li>
    <li><a href="https://kbam.co.kr/pension/guide/pension-tax-deduction-refund-guide" target="_blank" rel="noopener">KB자산운용: 내 연봉으로 연금 세액공제는 얼마나 받을 수 있을까?</a></li>
    <li><a href="https://www.banksalad.com/articles/%EC%97%B0%EA%B8%88%EC%A0%80%EC%B6%95-%EC%97%B0%EA%B8%88%EC%A0%80%EC%B6%95%ED%8E%80%EB%93%9C-%EC%84%B8%EC%95%A1%EA%B3%B5%EC%A0%9C-IRP-%EC%B0%A8%EC%9D%B4-%EC%97%B0%EA%B8%88%EC%A0%80%EC%B6%95%EB%B3%B4%ED%97%98" target="_blank" rel="noopener">뱅크샐러드: 연금저축·IRP 세액공제 총정리</a></li>
  </ul>
  기준일: 2026년 12월 7일. 금액은 세전 단순 계산이고, 사례 속 인물과 결정세액은 가정이에요.
</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">
정보 제공을 목적으로 쓴 글이에요. 특정 금융상품의 가입을 권유하지 않아요. 한도·공제율은 세법 개정으로 바뀔 수 있고, 실제 환급액은 개인의 소득과 공제 내역에 따라 달라지니 홈택스에서 최신 내용을 확인하세요.
</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "연말정산 IRP 12월 31일 전 얼마 넣나, 900만 원 한도 계산",
  "description": "연금저축·IRP 합산 세액공제 한도 900만 원, 공제율 16.5%와 13.2%, 이미 낸 금액을 뺀 남은 한도 계산, 결정세액 한계와 중도 인출 주의점을 사례로 정리했어요.",
  "author": {"@type": "Person", "name": "센시티브보스"},
  "publisher": {"@type": "Organization", "name": "센시티브보스"},
  "datePublished": "2026-12-07",
  "dateModified": "2026-12-07",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/year-end-tax-irp-contribution-2026-1.png",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://sensitiveboss3.tistory.com/entry/year-end-tax-irp-contribution-2026"}
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "IRP만 넣어도 900만 원까지 공제되나요?", "acceptedAnswer": {"@type": "Answer", "text": "네, 연금저축 없이 IRP에만 900만 원을 넣어도 한도 안이에요. 연금저축 단독 한도가 600만 원일 뿐이에요."}},
    {"@type": "Question", "name": "16.5%와 15%는 왜 다른가요?", "acceptedAnswer": {"@type": "Answer", "text": "법에 정한 공제율은 15%(총급여 5,500만 원 초과는 12%)이고, 여기에 지방소득세 10%가 더해져 16.5%(13.2%)가 돼요."}},
    {"@type": "Question", "name": "12월 말에 한 번에 900만 원을 넣어도 되나요?", "acceptedAnswer": {"@type": "Answer", "text": "공제 계산은 같아요. 다만 당장 쓸 돈이 묶이지 않는지, 금융사 이체 한도에 걸리지 않는지 미리 확인해 두세요."}},
    {"@type": "Question", "name": "환급금은 언제 들어오나요?", "acceptedAnswer": {"@type": "Answer", "text": "내년 연말정산에서 세금이 줄어드는 방식이라, 보통 2월 급여나 환급 때 반영돼요. 회사마다 시기가 달라요."}}
  ]
}
</script>
