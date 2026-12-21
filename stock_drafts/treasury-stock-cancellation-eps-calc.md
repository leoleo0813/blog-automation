---
keyword: 자사주 소각
title: 자사주 소각 EPS 계산, 내 몫은 언제 늘까
slug: treasury-stock-cancellation-eps-calc
track: chart
skin: card
theme: plum
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 4500 (PC 950 / 모바일 3550)
gate1_pass: true (2026-12-21 실측)
serp_check: |
  [2026-12-21] 상위는 증권사 교육 글·언론 해설·상법 개정 해설. "소각하면 주당 가치가 오른다"는 문장은 많지만,
  자사주가 이미 EPS 분모에서 빠져 있다는 점을 숫자로 나눠 보여 주고 소각 전·후 EPS와 지분율을 같은 가정으로 비교하는 글은 드묾.
unique_asset: |
  (a) 순이익 100억·발행 100만 주·자사주 10만 주 가정으로 EPS 10,000원 → 11,111원(+11.1%) → 소각 후 11,111원(그대로) 직접 계산,
  (b) 자사주 비율별(5%·10%) EPS 증가율 공식 1/(1-r)-1, (c) 내 지분율 1.00% → 1.11% 계산, (d) 소각 공시 확인 순서.
primary_source: |
  - 2026-02-25 국회 본회의 통과, 자기주식은 원칙적으로 소각하고 예외적으로 주주총회 승인을 얻어 보유·처분: 법무부 보도자료(moj.go.kr) + 법률신문 기사 일치.
  - 2026-03-06 공포·시행, 취득 후 원칙 1년 이내 소각(제341조의4): 법률신문 2건·PwC 안내 일치. 기존 보유분 6개월+1년 유예는 기존 발행 글(treasury-stock-cancellation-tax)과 동일.
  - 자사주는 EPS 계산에서 제외(분모는 자사주를 뺀 주식 수): KB 금융 용어 해설(kbthink)·투자 분석 기사 일치. 한국거래소 KIND 용어 정의는 직접 확인하지 못해 인용하지 않음.
  - 금액·주식 수는 모두 가정 수치로 직접 계산한 값이며 특정 회사의 실제 수치가 아님.
기준일: 2026-12-21
tags: 자사주 소각, 자사주 소각 뜻, 자사주 소각 EPS, 자사주 소각 효과, 자사주 매입, 주당순이익, 발행주식수, 상법 개정, 주식 용어
gate_pass: true
gate_pass_note: |
  게이트1 4,500 통과. 게이트2 개념 해설 위주 상위 대비 같은 가정으로 매입 시점과 소각 시점을 나눈 직접 계산으로 정보이득. 게이트4 법무부 보도자료와 법률신문 일치, 용어는 증권사 해설 일치.
self_check: |
  [2026-12-21] 카드뉴스형. 매수·매도 권유·주가 방향 예측 없음. 기존 treasury-stock-cancellation-tax(세금·법 일정)와 각도를 달리해 EPS 계산 중심, 내부 링크로 연결.
refresh_due: 2027-03-06
refresh_reason: "개정 상법 시행 1년, 소각 공시 사례와 유예 종료 시점(2027-09) 앞두고 갱신"
figure_plan: "3장(card): 1 비교(EPS 10,000/11,111/11,111) / 2 단계(소각까지) / 3 막대(지분율) + 요약 캐러셀 6장"
style: 카드뉴스형·실수형 도입·비교 중심·card 스킨·plum 테마·체크리스트 마무리·Q&A 3
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-21</p>

<p>"자사주를 소각하면 주당순이익(EPS)이 오른다"는 문장을 읽고, 소각하는 날 EPS가 뛴다고 이해하는 분이 많아요. 계산해 보면 순서가 달라요.</p>

<p><span style="background-color:#fff3a3;padding:0 2px;">자사주는 이미 EPS 계산에서 빠져 있어서, 소각하는 날에는 EPS가 그대로예요.</span> 오르는 시점은 회사가 자사주를 사들인 때예요. 아래 가정 수치로 직접 계산해 볼게요.</p>

<p style="display:inline-block;background:#eef5ff;color:#163d7a;font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;">기준일 2026-12-21 · 출처 법무부 보도자료·법률신문·KB 금융 용어 해설 · 숫자는 가정 계산</p>

<div class="ly-cards" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:18px 0;"><div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">01</div><p style="margin:4px 0;">자사주 소각은 회사가 산 자기 주식을 없애 발행주식 수를 줄이는 일이에요.</p></div><div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">02</div><p style="margin:4px 0;">EPS는 순이익을 자사주를 뺀 주식 수로 나눈 값이에요.</p></div><div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">03</div><p style="margin:4px 0;">가정 예시: EPS 10,000원 → 매입 후 11,111원 → 소각 후 11,111원.</p></div><div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">04</div><p style="margin:4px 0;">자사주가 10%면 EPS는 11.1%, 5%면 5.3% 높아져요.</p></div><div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">05</div><p style="margin:4px 0;">소각의 진짜 차이는 자사주를 다시 팔 수 없게 되는 점이에요.</p></div><div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">06</div><p style="margin:4px 0;">2026년 3월 6일 개정 상법은 취득 후 원칙적으로 1년 안에 소각하게 해요.</p></div><div style="border:1px solid #1f6feb;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#1f6feb;">07</div><p style="margin:4px 0;">소각 여부는 DART 공시에서 직접 확인해요.</p></div></div>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/treasury-stock-cancellation-eps-calc-1.png" alt="자사주 없음 EPS 10,000원, 자사주 보유 중 11,111원, 소각한 뒤 11,111원 비교"><figcaption>같은 가정으로 계산한 EPS. 매입 때 오르고 소각 때는 그대로예요.</figcaption></figure>

<h2 id="sec-def" style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">자사주 소각은 정확히 무엇을 없애는 건가요?</h2>

<p>회사가 시장에서 사 둔 자기 주식을 법적으로 없애서, 발행주식 총수를 줄이는 일이에요.</p>

<p>자사주 소각은 회사가 취득해 보유하던 자기주식을 소멸시켜 발행주식 수를 영구히 줄이는 것을 말해요. 회사가 자기 주식을 산 것만으로는 주식 수가 줄지 않고, 소각해야 줄어요.</p>

<p>회사가 가진 자기주식은 의결권과 배당권 등이 제한된다고 알려져 있어요. 그래서 "사 둔 상태"와 "없앤 상태"는 주주가 받는 몫에서 비슷해 보이는 부분이 많아요. 다른 점은 아래에서 하나씩 짚을게요.</p>

<p>용어도 짧게 정리해 둘게요. 자사주 매입은 회사가 주식을 사들이는 일, 자사주 소각은 사들인 주식을 없애는 일, 자사주 처분은 가진 주식을 다시 파는 일이에요. 뉴스 제목에 "자사주"만 보이면 이 셋 중 어느 쪽인지 본문에서 꼭 확인해요.</p>

<h2 id="sec-eps" style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">자사주를 사 두면 EPS가 오르는데, 소각하면 또 오르나요?</h2>

<p>아니에요. 자사주는 EPS 분모에서 이미 빠져 있어서 소각해도 EPS는 그대로예요.</p>

<p>EPS는 순이익을 주식 수로 나눈 값인데, 이때 주식 수에서 회사가 가진 자사주는 뺀다고 KB 금융 용어 해설 등이 설명해요. 순이익 100억 원, 발행주식 100만 주, 자사주 10만 주라는 가정으로 세 가지 경우를 비교해 볼게요.</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;">
  <thead>
    <tr style="background:#eef5ff;">
      <th style="border:1px solid #ccd9ee;padding:8px;text-align:left;">경우</th>
      <th style="border:1px solid #ccd9ee;padding:8px;text-align:left;">계산</th>
      <th style="border:1px solid #ccd9ee;padding:8px;text-align:right;">EPS</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #ccd9ee;padding:8px;">자사주를 사기 전</td><td style="border:1px solid #ccd9ee;padding:8px;">100억 ÷ 100만 주</td><td style="border:1px solid #ccd9ee;padding:8px;text-align:right;">10,000원</td></tr>
    <tr><td style="border:1px solid #ccd9ee;padding:8px;">10만 주 사서 보유 중</td><td style="border:1px solid #ccd9ee;padding:8px;">100억 ÷ 90만 주</td><td style="border:1px solid #ccd9ee;padding:8px;text-align:right;">11,111원</td></tr>
    <tr><td style="border:1px solid #ccd9ee;padding:8px;">10만 주 소각한 뒤</td><td style="border:1px solid #ccd9ee;padding:8px;">100억 ÷ 90만 주</td><td style="border:1px solid #ccd9ee;padding:8px;text-align:right;">11,111원</td></tr>
  </tbody>
</table>

<p>사기 전과 보유 중을 비교하면 EPS가 11.1% 올랐어요. 보유 중과 소각 후는 분모가 둘 다 90만 주라서 같아요.</p>

<p>자사주 비율이 다르면 얼마나 달라질지도 계산해 봤어요. 발행주식 중 자사주 비율을 r이라고 하면 EPS는 1 ÷ (1 − r) 배가 돼요.</p>

<ul>
  <li>자사주 5%: 1 ÷ 0.95 = 약 1.0526배, 즉 약 5.3% 상승</li>
  <li>자사주 10%: 1 ÷ 0.90 = 약 1.1111배, 즉 약 11.1% 상승</li>
  <li>자사주 20%: 1 ÷ 0.80 = 1.25배, 즉 25% 상승</li>
</ul>

<p>규모가 다른 회사로도 한 번 더 따라 해 볼게요. 순이익 300억 원, 발행주식 1,000만 주, 자사주 50만 주(5%)라고 가정해요.</p>

<ol>
  <li>자사주를 뺀 주식 수는 1,000만 − 50만 = 950만 주예요.</li>
  <li>EPS는 300억 ÷ 950만 주 = 약 3,158원이에요.</li>
  <li>자사주가 없다면 300억 ÷ 1,000만 주 = 3,000원이라서, 약 5.3% 차이가 나요.</li>
  <li>이 50만 주를 소각해도 분모는 950만 주 그대로라 EPS는 3,158원이에요.</li>
</ol>

<p>두 가정 모두 "소각하는 날"이 아니라 "사 두는 순간"에 분모가 줄어든다는 점이 같아요. 그래서 뉴스에서 소각 소식을 읽으면, 이미 몇 분기 전부터 EPS에 반영돼 있는지부터 확인해 보는 편이 좋아요.</p>

<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;"><b style="font-family:'Noto Sans KR', sans-serif;color:#163d7a;">많이들 하는 오해</b><p style="margin:6px 0 0 0;">"소각 발표가 났으니 다음 분기 EPS가 오른다"는 계산은 맞지 않을 수 있어요. 자사주를 이미 샀다면 EPS에는 그 효과가 먼저 들어가 있어요.</p></div>

<h2 id="sec-stake" style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">내 지분율은 소각으로 얼마나 바뀌나요?</h2>

<p>의결권이 있는 주식 기준 지분율은 소각 전후가 같고, 발행주식 기준 지분율만 올라가요.</p>

<p>내가 1만 주를 들고 있다고 가정할게요. 발행주식 100만 주 기준으로는 1.00%지만, 자사주 10만 주를 뺀 90만 주 기준으로는 1.11%예요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/treasury-stock-cancellation-eps-calc-3.png" alt="1만 주 보유 기준 지분율: 발행주식 기준 1.00%, 의결권 기준 1.11%, 소각 후 기준 1.11%"><figcaption>소각 후 기준 지분율은 1.11%예요. 의결권 기준 숫자와 같아요.</figcaption></figure>

<p>소각하면 발행주식이 90만 주가 되니, 발행주식 기준도 1.11%로 맞춰져요. 달라진 건 계산에 쓰는 분모일 뿐, 내 주식 수와 의결권 비중은 소각 전에도 이미 1.11%였어요.</p>

<p>실수하기 쉬운 부분은 "소각 전 지분율 1.00%"와 "소각 후 지분율 1.11%"를 비교하면서 내 몫이 늘었다고 느끼는 거예요. 내 주식 수는 1만 주 그대로이고, 회사 전체에서 내 비중이 커진 것도 아니에요. 비교 기준이 바뀌었을 뿐이에요.</p>

<p>내 경우에 맞게 읽는 방법은 이래요.</p>

<ul>
  <li>배당 총액을 주식 수로 나누는 배당금은 자사주에 배당이 나가지 않으니 소각 전후가 비슷해요.</li>
  <li>시가총액은 주가 × 발행주식 수라서, 주가가 같다면 소각 후 숫자가 작아져요.</li>
  <li>뉴스의 "발행주식 대비 몇 %"는 소각 전 기준인지 후 기준인지 확인해요.</li>
</ul>

<h2 id="sec-vs" style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">그럼 사서 보유만 하는 것과 소각은 뭐가 다른가요?</h2>

<p>보유 중인 자사주는 회사가 다시 팔거나 다른 곳에 넘길 수 있고, 소각한 주식은 그럴 수 없어요.</p>

<p>보유 상태의 자사주는 주주총회 승인 등을 거쳐 임직원 보상이나 우리사주 등으로 처분될 수 있어요. 처분되면 시장에 주식이 다시 나오고, 앞의 계산에서 90만 주였던 분모가 다시 100만 주 쪽으로 돌아가요.</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;">
  <thead>
    <tr style="background:#eef5ff;">
      <th style="border:1px solid #ccd9ee;padding:8px;text-align:left;">구분</th>
      <th style="border:1px solid #ccd9ee;padding:8px;text-align:left;">자사주 보유</th>
      <th style="border:1px solid #ccd9ee;padding:8px;text-align:left;">자사주 소각</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #ccd9ee;padding:8px;">발행주식 수</td><td style="border:1px solid #ccd9ee;padding:8px;">그대로</td><td style="border:1px solid #ccd9ee;padding:8px;">줄어듦</td></tr>
    <tr><td style="border:1px solid #ccd9ee;padding:8px;">EPS 계산에 쓰는 주식 수</td><td style="border:1px solid #ccd9ee;padding:8px;">자사주 제외</td><td style="border:1px solid #ccd9ee;padding:8px;">자사주 없음</td></tr>
    <tr><td style="border:1px solid #ccd9ee;padding:8px;">다시 시장에 나올 수 있나</td><td style="border:1px solid #ccd9ee;padding:8px;">나올 수 있음</td><td style="border:1px solid #ccd9ee;padding:8px;">나올 수 없음</td></tr>
  </tbody>
</table>

<p>그래서 <span style="background-color:#fff3a3;padding:0 2px;">소각의 핵심은 EPS 숫자가 아니라 "주식 수가 다시 늘 수 없다"는 확정이에요.</span> 이 점이 시장에서 소각을 단순 매입보다 무겁게 보는 이유로 설명돼요.</p>

<div style="background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);border-radius:10px;padding:14px 18px;margin:16px 0;"><b style="font-family:'Noto Sans KR', sans-serif;color:#163d7a;">이 글의 한계</b><p style="margin:6px 0 0 0;">위 숫자는 모두 가정이에요. 실제 회사는 순이익이 해마다 달라지고, 자사주를 산 가격도 다르니 EPS는 이 계산대로 움직이지 않아요.</p></div>

<h2 id="sec-law" style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">2026년 3월 개정 상법에서는 언제까지 소각해야 하나요?</h2>

<p>자기주식은 취득한 날부터 원칙적으로 1년 안에 소각해야 하고, 예외는 주주총회 승인을 받은 보유·처분이에요.</p>

<p>법무부 보도자료에 따르면 개정 상법은 2026년 2월 25일 국회 본회의를 통과했어요. 법률신문 등은 2026년 3월 6일 공포와 함께 시행됐다고 전해요.</p>

<ul>
  <li>원칙: 취득 후 1년 내 소각(상법 제341조의4)</li>
  <li>예외: 임직원 보상·우리사주 등 법이 정한 사유로 주주총회 승인을 받아 보유·처분</li>
  <li>이미 가진 자사주: 시행일 기준 유예가 있다고 보도돼요(자세한 일정은 아래 링크 글 참고)</li>
  <li>위반 시: 해당 이사에게 5,000만 원 이하 과태료가 부과될 수 있다고 법률신문이 설명해요</li>
</ul>

<p>세금 쪽 이야기(소각 때 누가 세금을 내는지)는 따로 정리한 글이 있어요. 이 글은 계산에 집중해요.</p>

<p>법 조문과 유예 일정은 보도마다 표현이 조금씩 달라서, 중요한 결정 전에는 법무부 보도자료와 법령 원문을 함께 확인해 주세요.</p>

<h2 id="sec-faq" style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">자사주 소각 발표가 나면 주가가 오르나요?</h2>

<p>소각이 주가 상승을 보장하지 않아요. 아래 세 질문으로 자주 묻는 부분을 정리했어요.</p>

<details style="margin:8px 0;"><summary style="font-weight:700;cursor:pointer;">소각 발표가 나면 주가가 오르나요?</summary><p style="margin:8px 0 0 0;">발표가 투자 심리에 영향을 준다는 분석은 있지만, 오른다는 보장은 없어요. 이미 반영됐거나 실적이 나쁘면 다른 방향으로 움직일 수 있어요.</p></details>

<details style="margin:8px 0;"><summary style="font-weight:700;cursor:pointer;">자사주 매입 공시와 소각 공시는 같은 건가요?</summary><p style="margin:8px 0 0 0;">달라요. 매입은 회사가 주식을 사는 일이고, 소각은 산 주식을 없애는 일이에요. 매입만 하고 소각 일정이 없으면 주식 수는 그대로예요.</p></details>

<details style="margin:8px 0;"><summary style="font-weight:700;cursor:pointer;">배당은 소각하면 늘어나나요?</summary><p style="margin:8px 0 0 0;">자사주는 원래 배당을 받지 않아서 소각 자체로 1주당 배당이 늘지는 않아요. 총 배당액이 그대로이고 배당받는 주식 수도 그대로라서예요.</p></details>

<h2 id="sec-check" style="color:#163d7a;font-family:'Noto Sans KR', sans-serif;">소각이 정말 이뤄졌는지는 어디서 확인하나요?</h2>

<p>금융감독원 전자공시시스템(DART)에서 회사 이름으로 검색하면 소각 결정 공시를 볼 수 있어요.</p>

<ol>
  <li>DART에서 회사 이름을 검색해요.</li>
  <li>공시 목록에서 자기주식 취득·소각 관련 공시를 찾아요(소각은 "주식소각결정" 등으로 올라와요).</li>
  <li>소각할 주식 수와 소각 예정일을 확인해요.</li>
  <li>소각 뒤 발행주식 총수가 줄었는지 확인해요.</li>
</ol>

<p><b>오늘 할 일 체크리스트</b></p>
<ul>
  <li>☐ 관심 있는 회사의 자기주식 취득·소각 공시가 있는지 DART에서 찾아봐요.</li>
  <li>☐ 뉴스의 "자사주"가 매입인지 소각인지 구분해서 읽어요.</li>
  <li>☐ EPS는 순이익 ÷ 자사주를 뺀 주식 수로 직접 계산해 봐요.</li>
  <li>☐ 지분율은 "의결권 있는 주식 기준"인지 확인해요.</li>
</ul>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/treasury-stock-cancellation-eps-calc-2.png" alt="자사주 취득, 취득 후 1년 안 소각 또는 주주총회 승인 보유, 소각 완료, 공시 확인의 4단계"><figcaption>자사주가 소각되기까지의 흐름이에요.</figcaption></figure>

<p><b>함께 보면 좋은 글</b></p>
<ul>
  <li><a href="https://sensitiveboss3.tistory.com/entry/treasury-stock-cancellation-tax" target="_blank" rel="noopener">자사주 소각 세금 누가 내나</a></li>
  <li><a href="https://sensitiveboss3.tistory.com/entry/samsung-treasury-stock-buyback-compensation" target="_blank" rel="noopener">삼성전자 자사주 15조 매입 완료, 소각 아닌 이유</a></li>
  <li><a href="https://sensitiveboss3.tistory.com/entry/eps-meaning-calculation" target="_blank" rel="noopener">EPS 뜻과 계산 방법</a></li>
</ul>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처 (2026-12-21 확인):
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://www.moj.go.kr/bbs/moj/182/603762/artclView.do" target="_blank" rel="noopener">법무부 - 자기주식 소각을 의무화하는 「상법」 개정안 국회 본회의 통과</a></li>
    <li><a href="https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=217118" target="_blank" rel="noopener">법률신문 - 2026년 개정 상법의 자기주식 의무 소각 제도와 기업 지배구조의 변화</a></li>
    <li><a href="https://kbthink.com/savings/moneyclass/treasury-stock-cancellation.html" target="_blank" rel="noopener">KB 금융 - 자사주 소각 뜻과 효과</a></li>
    <li><a href="https://dart.fss.or.kr" target="_blank" rel="noopener">금융감독원 전자공시시스템(DART) - 공시 확인</a></li>
  </ul>
</div>

<p style="font-size:13px;color:#666;margin-top:16px;">이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다. 세율·수수료·한도는 변경될 수 있으므로 반드시 원출처에서 최신 내용을 확인하시기 바랍니다.</p>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","headline":"자사주 소각 EPS 계산, 내 몫은 언제 늘까","description":"자사주는 이미 EPS 분모에서 빠져 있어 소각하는 날 EPS는 그대로입니다. 순이익 100억·자사주 10만 주 가정으로 직접 계산했습니다.","author":{"@type":"Person","name":"나도!지식 한입만"},"publisher":{"@type":"Organization","name":"나도!지식 한입만"},"datePublished":"2026-12-21","dateModified":"2026-12-21","mainEntityOfPage":"https://sensitiveboss3.tistory.com/entry/treasury-stock-cancellation-eps-calc"}
</script>
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"소각 발표가 나면 주가가 오르나요?","acceptedAnswer":{"@type":"Answer","text":"발표가 투자 심리에 영향을 준다는 분석은 있지만 오른다는 보장은 없습니다. 이미 반영됐거나 실적이 나쁘면 다른 방향으로 움직일 수 있습니다."}},{"@type":"Question","name":"자사주 매입 공시와 소각 공시는 같은 건가요?","acceptedAnswer":{"@type":"Answer","text":"다릅니다. 매입은 회사가 주식을 사는 일이고 소각은 산 주식을 없애는 일입니다. 매입만 하고 소각 일정이 없으면 주식 수는 그대로입니다."}},{"@type":"Question","name":"배당은 소각하면 늘어나나요?","acceptedAnswer":{"@type":"Answer","text":"자사주는 원래 배당을 받지 않아서 소각 자체로 1주당 배당이 늘지는 않습니다. 총 배당액과 배당받는 주식 수가 그대로이기 때문입니다."}}]}
</script>
