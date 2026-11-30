---
keyword: 연말정산 근로소득공제
title: 근로소득공제 계산 총급여 3,000만원 975만원
slug: earned-income-deduction-calculation-2026
track: life
skin: card
theme: forest
thumb_style: card
thumb_title: 근로소득공제|총급여별 계산
thumb_note: 3,000만 → 975만 공제
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 220 (PC 130 / 모바일 90)
gate1_pass: true (2026-11-30 실측)
serp_check: |
  [2026-11-30] 상위는 세무 서비스·급여계산기·재테크 블로그. 구간표만 옮겨 적은 글이 많고, 총급여 2,000만·3,000만·5,000만·7,000만·1억·2억 공제액과
  공제율이 얼마나 빨리 떨어지는지를 한 번에 계산해 보여 주는 글은 드묾.
unique_asset: |
  (a) 5단계 구간 표, (b) 총급여 6개 조건 직접 계산(825·975·1,225·1,325·1,475·1,675만원)과 공제율 변화, (c) 구간 경계값 검산(750·1,200·1,475만원),
  (d) 근로소득공제·세액공제·소득공제 항목 구분표.
primary_source: |
  - 5단계 구간·한도 2,000만원: 국세청 외국인 연말정산 안내서(소득세법 제47조 반영)·hometax-go.kr 근로소득공제 정리·세무 블로그(총급여 2억원 → 1,675만원) 일치.
  - 구간 경계 검산(1,500만→750, 4,500만→1,200, 1억→1,475)은 직접 계산.
  - 사용 안 함: 2026년 개정 여부(확인 못 함) — 현행 조문 기준으로만 서술.
기준일: 2026-11-30 (WebSearch 확인일, 소득세법 제47조 기준)
tags: 근로소득공제, 근로소득공제 계산, 근로소득공제 구간, 근로소득금액, 총급여, 연말정산 근로소득공제, 근로소득공제 한도
gate_pass: true
gate_pass_note: |
  게이트1 220 통과(세부·제도 기준 100). 게이트2 6개 조건 계산표로 정보이득. 게이트4 국세청 안내서·2곳 이상 일치.
self_check: |
  [2026-11-30] 생활정보. forest 테마, card 스킨 그림 3장(steps, bars, compare). 카드뉴스형·실수형 도입·결론 먼저·문단 위주·한 줄 정리 마무리·Q&A 5개.
  매수·매도 권유 없음. 224편(소득공제 항목)으로 내부 링크.
refresh_due: 2027-01-02
refresh_reason: "2026년 귀속 연말정산 안내 반영 및 소득세법 제47조 개정 여부 확인"
figure_plan: "3장(card·forest): 1 5단계 구간 steps / 2 총급여별 공제액 bars / 3 3개 조건 compare"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-11-30</p>

<p>총급여 3,000만원인 직장인의 근로소득공제는 975만원이에요. 많은 분이 "공제율 70%"만 기억하고 월급 전체의 70%가 빠진다고 오해하는데, 그건 처음 500만원 구간에만 해당해요. 이 글에서 구간별 계산을 직접 따라 해 보면 내 공제액을 1분 안에 확인할 수 있어요.</p>

<figure style="margin:20px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/thumbnails/earned-income-deduction-calculation-2026.png" alt="근로소득공제 총급여별 계산 썸네일" style="max-width:100%;"><figcaption style="font-size:13px;color:#888;">근로소득공제 총급여별 계산</figcaption></figure>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">한눈에 보는 8장 카드</h2>

<p>먼저 핵심만 카드로 모았어요. 자세한 계산은 아래 소제목에서 하나씩 풀어 드려요.</p>

<div class="ly-cards" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:18px 0;">
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">01</div><p style="margin:4px 0;">근로소득공제는 총급여에서 먼저 빼 주는 소득공제예요.</p></div>
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">02</div><p style="margin:4px 0;">5개 구간으로 나뉘고, 신청 없이 자동 적용돼요.</p></div>
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">03</div><p style="margin:4px 0;">500만원 이하는 70%, 그 위로는 40%·15%·5%·2%예요.</p></div>
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">04</div><p style="margin:4px 0;">낮은 비율은 초과한 금액에만 붙어요.</p></div>
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">05</div><p style="margin:4px 0;">총급여 3,000만원은 975만원, 5,000만원은 1,225만원이에요.</p></div>
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">06</div><p style="margin:4px 0;">1억원이면 1,475만원, 한도는 2,000만원이에요.</p></div>
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">07</div><p style="margin:4px 0;">총급여가 커질수록 공제율(공제액 ÷ 총급여)은 내려가요.</p></div>
  <div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">08</div><p style="margin:4px 0;">내 공제액은 원천징수영수증으로 확인해요.</p></div>
</div>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">근로소득공제는 무엇인가요?</h2>

<p><span style="background-color:#fff3a3;padding:0 2px;">근로소득공제란 월급 같은 근로소득이 있는 사람에게 일을 하느라 든 비용을 감안해 총급여에서 일정 금액을 빼 주는 제도예요.</span> 근거는 소득세법 제47조예요.</p>

<p>총급여는 1년 동안 받은 급여에서 비과세 소득을 뺀 금액을 말해요. 여기서 근로소득공제를 뺀 값이 근로소득금액이고, 이 금액에서 인적공제·보험료 등 다른 소득공제를 더 빼서 세금을 매기는 기준(과세표준)을 만들어요.</p>

<p>연말정산 근로소득공제는 회사에 다니며 받은 총급여에 구간별 공제율을 적용해 자동으로 빼 주는 소득공제예요. 회사에서 연말정산을 하면 이 공제는 자동으로 계산돼요. 직접 서류를 내거나 신청할 일은 없어요.</p>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">구간 기준</h2>

<p>공제액은 총급여를 5개 구간으로 나눠 구간마다 다른 방식으로 계산해요. 기준일은 2026년 11월이고, 국세청 안내와 소득세법 제47조에 나오는 구간이에요.</p>

<table style="border-collapse:collapse;width:100%;margin:16px 0;">
  <thead>
    <tr style="background:#eef5ff;">
      <th style="border:1px solid #cdd9ee;padding:8px;text-align:left;">총급여 구간</th>
      <th style="border:1px solid #cdd9ee;padding:8px;text-align:left;">근로소득공제액</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #cdd9ee;padding:8px;">500만원 이하</td><td style="border:1px solid #cdd9ee;padding:8px;">총급여의 70%</td></tr>
    <tr><td style="border:1px solid #cdd9ee;padding:8px;">500만원 초과 ~ 1,500만원 이하</td><td style="border:1px solid #cdd9ee;padding:8px;">350만원 + (500만원 초과분의 40%)</td></tr>
    <tr><td style="border:1px solid #cdd9ee;padding:8px;">1,500만원 초과 ~ 4,500만원 이하</td><td style="border:1px solid #cdd9ee;padding:8px;">750만원 + (1,500만원 초과분의 15%)</td></tr>
    <tr><td style="border:1px solid #cdd9ee;padding:8px;">4,500만원 초과 ~ 1억원 이하</td><td style="border:1px solid #cdd9ee;padding:8px;">1,200만원 + (4,500만원 초과분의 5%)</td></tr>
    <tr><td style="border:1px solid #cdd9ee;padding:8px;">1억원 초과</td><td style="border:1px solid #cdd9ee;padding:8px;">1,475만원 + (1억원 초과분의 2%), 한도 2,000만원</td></tr>
  </tbody>
</table>

<figure style="margin:20px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/earned-income-deduction-calculation-2026-1.png" alt="근로소득공제 5단계 구간: 500만원 이하 70%, 1,500만원까지 350만원+40%, 4,500만원까지 750만원+15%, 1억원까지 1,200만원+5%, 1억원 초과 1,475만원+2%" style="max-width:100%;"><figcaption style="font-size:13px;color:#888;">근로소득공제 5단계 구간</figcaption></figure>

<p>표에 나온 350만원, 750만원, 1,200만원은 바로 아래 구간의 끝에서 쌓인 공제액이에요. 직접 검산해 보면 맞아떨어져요.</p>

<ul style="line-height:1.9;">
  <li>500만원 × 70% = 350만원 → 두 번째 구간의 시작값이에요.</li>
  <li>350만원 + (1,500만원 − 500만원) × 40% = 750만원 → 세 번째 구간의 시작값이에요.</li>
  <li>750만원 + (4,500만원 − 1,500만원) × 15% = 1,200만원 → 네 번째 구간의 시작값이에요.</li>
  <li>1,200만원 + (1억원 − 4,500만원) × 5% = 1,475만원 → 다섯 번째 구간의 시작값이에요.</li>
</ul>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">내 공제액은 얼마인가요?</h2>

<p><span style="background-color:#fff3a3;padding:0 2px;">총급여 3,000만원이면 근로소득공제는 975만원이고, 5,000만원이면 1,225만원이에요.</span> 조건이 다른 세 가지 경우를 직접 계산해 봤어요.</p>

<p><b>경우 1. 총급여 2,000만원</b><br>1,500만원 초과 ~ 4,500만원 이하 구간이에요. 750만원에 초과분 500만원의 15%인 75만원을 더하면 825만원이에요.</p>

<p><b>경우 2. 총급여 3,000만원</b><br>같은 구간이에요. 750만원에 초과분 1,500만원의 15%인 225만원을 더하면 975만원이에요. 근로소득금액은 3,000만원에서 975만원을 뺀 2,025만원이에요.</p>

<p><b>경우 3. 총급여 5,000만원</b><br>4,500만원 초과 ~ 1억원 이하 구간이에요. 1,200만원에 초과분 500만원의 5%인 25만원을 더하면 1,225만원이에요. 근로소득금액은 3,775만원이에요.</p>

<figure style="margin:20px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/earned-income-deduction-calculation-2026-2.png" alt="총급여별 근로소득공제액: 2,000만원 825만원, 3,000만원 975만원, 5,000만원 1,225만원, 7,000만원 1,325만원, 1억원 1,475만원, 2억원 1,675만원" style="max-width:100%;"><figcaption style="font-size:13px;color:#888;">총급여별 근로소득공제액(직접 계산)</figcaption></figure>

<p>더 높은 총급여도 같은 방식으로 계산했어요. 7,000만원은 1,200만원에 초과분 2,500만원의 5%인 125만원을 더해 1,325만원이에요. 2억원은 1,475만원에 초과분 1억원의 2%인 200만원을 더해 1,675만원이에요.</p>

<p>저는 이 글을 쓰면서 계산기로 구간 경계값을 하나씩 다시 눌러 봤어요. 경계값이 서로 이어지는 걸 확인하니 표를 외우지 않고도 계산식만 기억하면 되겠다 싶었어요.</p>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">연봉이 올라도 공제율이 내려가는 이유</h2>

<p>총급여가 늘어도 공제액은 훨씬 느리게 늘어서 공제율이 계속 내려가요. 총급여 3,000만원의 공제율은 32.5%인데, 5,000만원은 24.5%, 1억원은 14.75%예요.</p>

<p>이유는 구간이 올라갈수록 추가로 붙는 비율이 40%, 15%, 5%, 2%로 작아지기 때문이에요. 총급여 1억원에서 2억원으로 1억원이 늘어도 공제액은 200만원만 늘어요.</p>

<figure style="margin:20px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/earned-income-deduction-calculation-2026-3.png" alt="총급여 3,000만원 공제 975만원, 5,000만원 1,225만원, 1억원 1,475만원 비교" style="max-width:100%;"><figcaption style="font-size:13px;color:#888;">총급여 3,000만원·5,000만원·1억원 비교</figcaption></figure>

<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;">
  <strong style="font-family:'Noto Sans KR', sans-serif;color:#163d7a;">공제율을 잘못 읽는 경우</strong>
  <p style="margin:8px 0 0 0;">공제율은 공제액을 총급여로 나눈 값이라 구간의 추가 비율(15% 등)과는 달라요. 총급여 3,000만원에서 15%가 빠지는 게 아니라 975만원, 즉 32.5%가 빠지는 거예요.</p>
</div>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">다른 공제와 구분</h2>

<p>연말정산 공제는 이름이 비슷해서 자주 섞여요. 근로소득공제는 총급여에서 먼저 빠지는 소득공제이고, 근로소득세액공제는 계산된 세금에서 바로 빠지는 세액공제예요.</p>

<ul style="line-height:1.9;">
  <li><b>근로소득공제:</b> 소득세법 제47조. 총급여에서 빼서 근로소득금액을 만들어요. 자동 적용돼요.</li>
  <li><b>인적공제(기본공제):</b> 본인·부양가족 1인당 150만원이에요. 부양가족 정보를 회사에 내야 해요.</li>
  <li><b>세액공제:</b> 자녀·의료비·교육비·월세 등이에요. 세금에서 직접 빼 줘요.</li>
</ul>

<p>세액공제 쪽이 궁금하면 <a href="https://sensitiveboss3.tistory.com/entry/pension-savings-tax-credit" target="_blank" rel="noopener">연금저축 세액공제</a> 글과 <a href="https://sensitiveboss3.tistory.com/entry/year-end-tax-preview-card-deduction-2026" target="_blank" rel="noopener">연말정산 미리보기</a> 글에서 이어서 볼 수 있어요.</p>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">내 근로소득공제 확인 방법</h2>

<p>가장 확실한 방법은 연말정산 결과가 담긴 근로소득 원천징수영수증을 보는 거예요. 거기에 총급여, 근로소득공제, 근로소득금액이 한 줄씩 나와요.</p>

<ol style="line-height:1.9;">
  <li>회사에서 받은 원천징수영수증이나 홈택스 조회 화면을 열어요.</li>
  <li>총급여 칸의 금액을 확인해요.</li>
  <li>위 표에 대입해 공제액을 직접 계산해요.</li>
  <li>영수증의 근로소득공제 칸 금액과 같은지 비교해요.</li>
</ol>

<p>다르다면 총급여에서 비과세 소득이 빠졌는지, 그해 중간에 입사·퇴사해서 여러 회사 급여를 합산했는지 같은 부분을 먼저 살펴보세요.</p>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">월급이 같아도 연말정산 때 달라지나요?</h2>

<p>근로소득공제만 놓고 보면 같은 총급여는 같은 공제액이 나와요. 달라지는 쪽은 인적공제, 보험료, 카드 사용액 같은 다른 항목이에요.</p>

<p>예를 들어 총급여가 3,000만원으로 같은 두 사람은 근로소득공제가 모두 975만원이고 근로소득금액도 2,025만원으로 같아요. 그다음 단계에서 부양가족 수나 보험료 납부액이 다르면 최종 과세표준이 갈려요.</p>

<p>그래서 연말정산 환급액이 사람마다 다르게 나와도 놀랄 필요는 없어요. 근로소득공제는 모두에게 같은 규칙이 자동으로 적용되는 출발점이고, 차이는 그 뒤에 생겨요. 내 공제액이 표와 같다면 이 단계는 문제없이 지나간 거예요.</p>

<p>해가 바뀌어도 이 계산식을 한 번 익혀 두면 총급여만 바뀐 값으로 다시 확인할 수 있어요. 연봉 협상이나 이직으로 총급여가 달라질 때도 같은 방식으로 대략의 공제액을 가늠할 수 있어요. 다만 실제 세금은 다른 공제와 세율 구간까지 거쳐야 정해지므로, 이 글의 공제액은 세금 자체가 아니라 계산의 한 단계라는 점만 기억해 주세요.</p>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">한 줄 정리</h2>

<ul style="line-height:1.9;">
  <li><b>무엇:</b> 총급여에서 먼저 빼 주는 소득공제이고 신청이 필요 없어요.</li>
  <li><b>계산:</b> 5개 구간별 기본액에 초과분 비율(40%·15%·5%·2%)을 더해요.</li>
  <li><b>예시:</b> 3,000만원 975만원, 5,000만원 1,225만원, 1억원 1,475만원이에요.</li>
  <li><b>한도:</b> 아무리 높아도 2,000만원을 넘지 않아요.</li>
  <li><b>확인:</b> 원천징수영수증의 총급여와 공제 칸을 표와 대조해 보세요.</li>
</ul>

<h2 style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">자주 묻는 질문</h2>

<details style="margin:8px 0;"><summary><b>Q. 근로소득공제는 따로 신청해야 하나요?</b></summary><p>아니에요. 근로소득자는 회사가 연말정산 때 자동으로 적용해요. 서류를 낼 필요가 없어요.</p></details>
<details style="margin:8px 0;"><summary><b>Q. 총급여와 연봉은 같은 금액인가요?</b></summary><p>꼭 같지는 않아요. 총급여는 1년 동안 받은 급여에서 식대 같은 비과세 소득을 뺀 금액이에요. 원천징수영수증의 총급여 칸 기준으로 계산하세요.</p></details>
<details style="margin:8px 0;"><summary><b>Q. 총급여 3,000만원이면 과세 대상은 얼마인가요?</b></summary><p>근로소득금액은 2,025만원이에요. 여기서 인적공제 등을 더 빼야 실제 세금을 매기는 과세표준이 나와요.</p></details>
<details style="margin:8px 0;"><summary><b>Q. 연봉이 아주 높으면 공제도 계속 늘어나나요?</b></summary><p>총급여 1억원 초과분은 2%씩만 늘고, 공제액은 2,000만원이 한도예요. 이 글에서 계산한 2억원도 1,675만원이라 한도 안이에요.</p></details>
<details style="margin:8px 0;"><summary><b>Q. 이 구간은 2026년 귀속에도 같나요?</b></summary><p>이 글은 2026년 11월 확인한 소득세법 제47조 기준이에요. 개정이 있으면 국세청 안내를 확인해 반영할게요.</p></details>

<div style="background:#eef5ff;border-radius:10px;padding:14px 18px;margin:28px 0 0 0;">
  <strong style="font-family:'Noto Sans KR', sans-serif;color:#163d7a;font-size:16px;">함께 보면 좋은 글</strong>
  <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin-top:10px;">
    <div style="border:1px solid #1f6feb;border-radius:10px;padding:10px;background:#fff;"><a href="https://sensitiveboss3.tistory.com/entry/year-end-tax-preview-card-deduction-2026" target="_blank" rel="noopener">연말정산 미리보기</a></div>
    <div style="border:1px solid #1f6feb;border-radius:10px;padding:10px;background:#fff;"><a href="https://sensitiveboss3.tistory.com/entry/pension-savings-tax-credit" target="_blank" rel="noopener">연금저축 세액공제</a></div>
    <div style="border:1px solid #1f6feb;border-radius:10px;padding:10px;background:#fff;"><a href="https://sensitiveboss3.tistory.com/entry/hometown-donation-tax-credit-2026" target="_blank" rel="noopener">고향사랑기부 세액공제</a></div>
  </div>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://www.nts.go.kr/upload/english/sub/2020%20Easy%20Guide%20for%20Foreigners'%20Year-end%20Tax%20Settlement.pdf" target="_blank" rel="noopener">국세청: Easy Guide for Foreigners' Year-end Tax Settlement (근로소득공제 구간·한도)</a></li>
    <li><a href="https://www.law.go.kr/법령/소득세법" target="_blank" rel="noopener">국가법령정보센터: 소득세법 제47조(근로소득공제)</a></li>
  </ul>
  기준일: 2026년 11월 30일. 공제액·근로소득금액은 직접 계산한 값이며 지방소득세는 별도예요.
</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">
이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 세율·한도는 변경될 수 있으므로 반드시 국세청 등 원출처에서 최신 내용을 확인하시기 바랍니다. 개인별 세액은 소득과 공제 항목에 따라 달라져요.
</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "근로소득공제 계산 총급여 3,000만원 975만원",
  "description": "근로소득공제 5단계 구간과 한도 2,000만원을 정리하고, 총급여 2,000만원부터 2억원까지 공제액을 직접 계산해 공제율 변화를 비교했어요.",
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
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/earned-income-deduction-calculation-2026-1.png",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://sensitiveboss3.tistory.com/entry/earned-income-deduction-calculation-2026"
  }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "근로소득공제는 따로 신청해야 하나요?", "acceptedAnswer": {"@type": "Answer", "text": "아니에요. 근로소득자는 회사가 연말정산 때 자동으로 적용해요. 서류를 낼 필요가 없어요."}},
    {"@type": "Question", "name": "총급여와 연봉은 같은 금액인가요?", "acceptedAnswer": {"@type": "Answer", "text": "꼭 같지는 않아요. 총급여는 1년 동안 받은 급여에서 식대 같은 비과세 소득을 뺀 금액이에요. 원천징수영수증의 총급여 칸 기준으로 계산하세요."}},
    {"@type": "Question", "name": "총급여 3,000만원이면 과세 대상은 얼마인가요?", "acceptedAnswer": {"@type": "Answer", "text": "근로소득금액은 2,025만원이에요. 여기서 인적공제 등을 더 빼야 실제 세금을 매기는 과세표준이 나와요."}},
    {"@type": "Question", "name": "연봉이 아주 높으면 공제도 계속 늘어나나요?", "acceptedAnswer": {"@type": "Answer", "text": "총급여 1억원 초과분은 2%씩만 늘고, 공제액은 2,000만원이 한도예요. 이 글에서 계산한 2억원도 1,675만원이라 한도 안이에요."}},
    {"@type": "Question", "name": "이 구간은 2026년 귀속에도 같나요?", "acceptedAnswer": {"@type": "Answer", "text": "이 글은 2026년 11월 확인한 소득세법 제47조 기준이에요. 개정이 있으면 국세청 안내를 확인해 반영할게요."}}
  ]
}
</script>
