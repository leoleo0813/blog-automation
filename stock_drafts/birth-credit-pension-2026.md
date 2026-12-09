---
keyword: 출산크레딧
title: 출산크레딧 2026 첫째도 12개월, 자녀 수별 국민연금 가입기간 계산
slug: birth-credit-pension-2026
track: life
theme: charcoal
skin: clean
thumb_style: clean
thumb_title: 출산크레딧|첫째도 12개월
thumb_note: 자녀 3명이면 42개월
thumb_art: calc
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 1040 (PC 220 / 모바일 820)
gate1_pass: true (2026-12-09 실측)
serp_check: |
  [2026-12-09] 상위는 뉴스 기사와 개인 블로그의 제도 소개. 자녀 순서별 개월 수는 흔하지만, 출생 연도에 따라 첫째가 해당 없는 경우까지
  나눠 세 가정 사례로 합산하고, 확정되지 않은 둘째 15개월을 따로 떼어 설명하는 글은 드묾.
unique_asset: |
  (a) 서로 다른 세 가정(2026년 첫째 1명 / 2025년 첫째+2026년 둘째 / 2026년 이후 3명)의 인정 개월 직접 합산(12 / 12 / 42),
  (b) 자녀 수별 누계 막대(12·24·42·60·78개월), (c) 12개월당 월 3만 원 기준 단순 환산 표, (d) 확정된 내용과 시기가 엇갈리는 내용 분리.
primary_source: |
  - 2026-01-01 이후 첫째 12개월, 셋째 이후 1명당 18개월, 50개월 상한 폐지: 비건뉴스(2026-11-29), 제주교통복지신문(2026-11-29), SBS Biz(2026-07-21) 일치.
  - 12개월당 월 평균 약 3만 원: SBS Biz가 국민연금공단을 인용. 개인별 차이가 커서 단순 환산으로만 표기.
  - 둘째 15개월: 제주교통복지신문(2027-01-01 시행)과 SBS Biz(2026-07 "이달부터")의 시기가 달라 확정으로 쓰지 않음.
  - 공식 보도자료·법 조문 원문은 이번 세션에서 열지 못함(사람 대조 필요).
기준일: 2026-12-09
tags: 출산크레딧, 국민연금 출산크레딧, 출산크레딧 첫째, 국민연금 가입기간, 노령연금, 출산크레딧 신청, 둘째 15개월
gate_pass: true
gate_pass_note: |
  게이트1 1,040 통과. 게이트2 사례별 합산으로 정보이득. 게이트4는 언론 3건 일치(공식 원문 미확인 → 발행 전 국민연금공단 1355 또는 nps.or.kr 대조 필요).
self_check: |
  [2026-12-09] 생활정보 편. 대화형 레이아웃, 숫자형 도입, 단계 따라가기, 목차 없음, FAQ는 대화 안에, 담백한 해요체. 둘째 15개월은 미확정으로 분리.
  검산: 12+12=24, 12+12+18=42, +18=60, +18=78.
refresh_due: 2027-01-05
refresh_reason: "둘째 15개월 상향 시행 시점 확정 여부와 2027년 적용 기준 확인"
figure_plan: "3장(clean): 1 compare 자녀 순서별 개월 / 2 steps 연금 반영 순서 / 3 bars 자녀 수별 누계"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-09</p>

<p>12개월. 2026년 1월 1일 이후에 첫째를 낳거나 입양하면 국민연금 가입기간이 이만큼 더해져요. 돈을 따로 내지 않아도 연금을 계산할 때 가입기간으로 쳐 주는 제도가 <span style="background-color:#ffe9a6;padding:0 2px;">출산크레딧</span>이에요.</p>

<p>셋째부터는 자녀 1명당 18개월이 붙고, 예전에 있던 50개월 상한은 없어졌다고 보도됐어요. 자녀가 2026년 이후에 태어난 세 명이면 12 + 12 + 18 = 42개월이 돼요.</p>

<div style="border:1px solid #3b4250;margin:16px 0;"><div style="background:#3b4250;color:#fff;font-weight:700;padding:6px 14px;font-family:'Nanum Gothic', sans-serif;">먼저 알아 둘 점</div><div style="padding:12px 16px;">
<ul style="line-height:1.9;margin:0;padding-left:20px;">
<li>첫째 12개월은 2026년 1월 1일 이후 출생·입양 자녀부터예요.</li>
<li>2025년 이전에 태어난 첫째는 해당하지 않고, 둘째부터 종전 규정이 적용돼요.</li>
<li>둘째 15개월로 늘리는 내용은 기사마다 시행 시점이 달라서 확정으로 보지 않았어요.</li>
</ul></div></div>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/birth-credit-pension-2026-1.png" alt="자녀 순서별 출산크레딧 인정 가입기간, 첫째 12개월, 둘째 12개월, 셋째 이후 1명당 18개월" style="max-width:100%;"><figcaption>자녀 순서별 인정 개월(2026년 1월 1일 이후 출생·입양 기준)</figcaption></figure>

<h2 id="sec-definition" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">출산크레딧은 정확히 무엇이고 현금을 주는 제도인가요</h2>

<p>출산크레딧은 자녀를 낳거나 입양한 부모의 국민연금 가입기간을 정해진 개월 수만큼 늘려 주는 제도예요. 현금이 통장에 들어오는 지원금이 아니라, 나중에 노령연금을 계산할 때 가입기간에 더해지는 방식이에요.</p>

<div class="ly-chat" style="margin:14px 0;">
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">보험료를 안 냈는데 가입기간이 늘어난다는 말이 이해가 안 돼요.</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">출산·육아로 일을 쉬는 동안 보험료를 못 내서 생기는 가입기간 공백을 나라가 메워 주는 거예요. 낸 것으로 쳐 주는 기간이 늘어나니, 같은 소득이라도 연금 계산에 들어가는 기간이 길어져요.</p>
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">그럼 아이를 낳자마자 얼마가 들어오나요?</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">들어오는 돈은 없어요. 연금을 받을 나이가 되어 노령연금을 청구할 때, 국민연금공단이 대상인지 확인해서 가입기간에 반영해요.</p>
</div>

<h2 id="sec-start" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">우리 아이는 언제 태어난 아이부터 해당하나요</h2>

<p>2026년 1월 1일 이후에 태어나거나 입양한 자녀부터 새 기준이 적용돼요. 2025년 12월 31일까지 태어난 첫째는 첫째 12개월 인정을 받지 못해요.</p>

<p>보도에 따르면 2026년 1월 1일 이전에 연금 수급권을 얻은 사람은 종전 규정을 따라요. 같은 부모라도 자녀마다 출생 연도에 따라 적용 기준이 갈릴 수 있어요.</p>

<ul style="line-height:1.9;">
<li>2026년 1월 1일 이후 출생·입양: 새 기준(첫째 12개월부터)</li>
<li>2025년 12월 31일까지 출생: 종전 규정(둘째부터)</li>
<li>같은 가정에서 자녀가 두 시기에 걸쳐 있으면 자녀별로 따로 따져요</li>
</ul>

<div class="ly-chat" style="margin:14px 0;">
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">첫째가 2025년 11월생이에요. 올해 태어난 둘째만 받는 건가요?</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">네, 이 경우 첫째는 새로 생긴 12개월 인정 대상이 아니에요. 2026년에 태어난 둘째는 12개월로 보도돼서, 가정 전체로는 12개월이 돼요.</p>
</div>

<h2 id="sec-count" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">자녀가 몇 명이면 가입기간이 몇 개월 늘어나나요</h2>

<p>2026년 이후 태어난 자녀만 있다면 1명 12개월, 2명 24개월, 3명 42개월이에요. 셋째부터는 한 명당 18개월씩 붙어서 4명은 60개월, 5명은 78개월이에요.</p>

<p>예전에는 자녀가 많아도 최대 50개월까지만 인정했어요. 지금은 이 상한이 폐지됐다고 여러 보도가 일치해요.</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;text-align:center;">
<thead><tr style="background:#f2f3f5;"><th style="border:1px solid #ccc;padding:8px;">자녀 수</th><th style="border:1px solid #ccc;padding:8px;">계산</th><th style="border:1px solid #ccc;padding:8px;">인정 개월 합계</th></tr></thead>
<tbody>
<tr><td style="border:1px solid #ccc;padding:8px;">1명</td><td style="border:1px solid #ccc;padding:8px;">12</td><td style="border:1px solid #ccc;padding:8px;">12개월</td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">2명</td><td style="border:1px solid #ccc;padding:8px;">12 + 12</td><td style="border:1px solid #ccc;padding:8px;">24개월</td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">3명</td><td style="border:1px solid #ccc;padding:8px;">12 + 12 + 18</td><td style="border:1px solid #ccc;padding:8px;">42개월</td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">4명</td><td style="border:1px solid #ccc;padding:8px;">42 + 18</td><td style="border:1px solid #ccc;padding:8px;">60개월</td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">5명</td><td style="border:1px solid #ccc;padding:8px;">60 + 18</td><td style="border:1px solid #ccc;padding:8px;">78개월</td></tr>
</tbody>
</table>

<p style="font-size:13px;color:#777;">2026년 1월 1일 이후 태어난 자녀만 있을 때 기준이에요. 직접 더해서 검산한 값이고 비건뉴스 보도(3명 42개월, 4명 60개월, 5명 78개월)와 같아요.</p>

<div style="border:1px solid #3b4250;margin:16px 0;"><div style="background:#3b4250;color:#fff;font-weight:700;padding:6px 14px;font-family:'Nanum Gothic', sans-serif;">직접 계산할 때 자주 틀리는 부분</div><div style="padding:12px 16px;">
<ul style="line-height:1.9;margin:0;padding-left:20px;">
<li>2025년 이전에 태어난 첫째를 12개월로 넣으면 실제보다 12개월이 많아져요.</li>
<li>18개월은 셋째부터예요. 첫째와 둘째에 18개월을 붙이면 안 돼요.</li>
<li>자녀 수가 아니라 자녀 한 명 한 명의 출생 연도와 순서로 계산해야 해요.</li>
<li>아직 확정되지 않은 둘째 15개월을 계산에 넣으면 3개월씩 어긋날 수 있어요.</li>
</ul></div></div>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/birth-credit-pension-2026-3.png" alt="자녀 수별 출산크레딧 인정 개월 합계, 1명 12개월, 2명 24개월, 3명 42개월, 4명 60개월, 5명 78개월" style="max-width:100%;"><figcaption>자녀 수별 인정 개월 누계</figcaption></figure>

<h2 id="sec-cases" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">우리 집 상황이면 실제로 몇 개월이 되나요</h2>

<p>가정마다 출생 연도가 달라서 결과도 달라져요. 세 가지 조건으로 직접 합산해 봤어요.</p>

<ul style="line-height:1.9;">
<li><b>가정 A</b>: 2026년에 첫째 1명 → 12개월</li>
<li><b>가정 B</b>: 2025년에 첫째, 2026년에 둘째 → 첫째는 해당 없음, 둘째 12개월 → 12개월</li>
<li><b>가정 C</b>: 2026년 이후 연달아 세 명 → 12 + 12 + 18 = 42개월</li>
</ul>

<p>같은 자녀 두 명이어도 가정 B는 12개월, 2026년 이후 두 명이면 24개월이에요. 출생 연도가 한 해 차이로 12개월 격차를 만들어요.</p>

<div class="ly-chat" style="margin:14px 0;">
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">입양도 똑같이 쳐 주나요?</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">보도들은 출산과 입양을 함께 적용 대상으로 설명해요. 입양일이 2026년 1월 1일 이후인지가 기준이에요.</p>
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">엄마와 아빠 중 누가 받나요?</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">부모 중 한 명에게 붙는 방식이고, 배분 방법은 국민연금공단에서 안내해요. 이 글의 근거 기사들에는 세부 배분 규칙이 자세히 나오지 않아서 1355에서 확인해 보세요.</p>
</div>

<h2 id="sec-why" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">가입기간이 길면 연금에 왜 유리한가요</h2>

<p>국민연금은 가입기간이 길수록, 낸 보험료가 많을수록 받는 금액이 커지는 구조예요. 출산크레딧은 이 가운데 가입기간 쪽을 채워 주는 제도예요.</p>

<p>일하는 중에 아이를 낳으면 경력이 끊기거나 소득이 줄어서 보험료 납부가 멈추는 일이 흔해요. 그 공백이 길수록 노후에 받는 연금이 작아지기 쉬운데, 크레딧이 그 간격을 일부 메워 줘요.</p>

<ul style="line-height:1.9;">
<li>보험료를 낸 기간 + 크레딧으로 인정된 기간이 합쳐져서 가입기간이 돼요</li>
<li>가입기간이 늘면 노령연금 계산에 쓰이는 기간도 함께 늘어요</li>
<li>크레딧은 내가 낸 보험료를 대신하는 것이라 이미 낸 보험료가 줄어들지는 않아요</li>
</ul>

<div class="ly-chat" style="margin:14px 0;">
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">가입기간이 짧아서 연금을 못 받을 수도 있다던데, 크레딧이 도움이 되나요?</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">가입기간이 늘어나는 제도라서 연금을 받는 데 필요한 기간을 채우는 데도 쓰일 수 있어요. 구체적인 최소 가입기간과 내 기간 합산 여부는 국민연금공단에서 본인 기록으로 확인해야 정확해요.</p>
</div>

<h2 id="sec-pension" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">가입기간이 늘면 연금은 월 얼마나 더 받나요</h2>

<p>국민연금공단은 출산크레딧 12개월이 월 연금액을 평균 3만 원가량 늘리는 효과가 있다고 밝혔다고 SBS Biz가 전했어요. 어디까지나 평균이라서 소득과 전체 가입기간에 따라 사람마다 달라요.</p>

<p>이 평균을 그대로 비례로 늘려서 단순 환산하면 아래와 같아요. 실제 금액이 아니라 규모를 가늠하는 용도예요.</p>

<ul style="line-height:1.9;">
<li>12개월: 월 약 3만 원</li>
<li>24개월: 월 약 6만 원</li>
<li>42개월: 월 약 10만 5천 원</li>
</ul>

<p>단순 계산이라 42개월이 실제로 10만 5천 원이라는 뜻은 아니에요. 한 키자드 요약은 첫째 12개월을 월 3만 3천 원으로 소개해서, 매체마다 숫자가 조금 달랐어요. 내 금액은 국민연금공단 예상연금 조회로 확인하는 게 맞아요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/birth-credit-pension-2026-2.png" alt="출산크레딧이 연금에 반영되는 순서, 출산·입양, 별도 신청 없음, 노령연금 청구, 가입기간 합산, 연금액 반영" style="max-width:100%;"><figcaption>출산크레딧이 연금에 반영되는 5단계</figcaption></figure>

<h2 id="sec-apply" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">따로 신청해야 하나요, 언제 반영되나요</h2>

<p>보도에 따르면 출산 때 따로 신청하는 제도가 아니에요. 노령연금을 청구할 때 국민연금공단이 대상 여부를 확인해서 가입기간에 반영해요.</p>

<ol style="line-height:1.9;">
<li>자녀의 출생·입양 사실은 가족관계 자료로 확인돼요</li>
<li>노령연금을 받을 나이가 되면 연금을 청구해요</li>
<li>공단이 자녀별 출생 연도와 순서를 따져 인정 개월을 더해요</li>
<li>합산된 가입기간으로 연금액이 계산돼요</li>
</ol>

<p>청구 시점은 한참 뒤라서 지금 할 일은 거의 없어요. 다만 내 자녀가 어느 기준에 해당하는지 미리 알아 두면 예상 연금을 읽을 때 도움이 돼요.</p>

<div class="ly-chat" style="margin:14px 0;">
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">그럼 지금 서류를 챙겨 둘 게 있나요?</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">특별히 낼 서류는 없다고 보도돼요. 그래도 청구 때 확인 절차가 있으니, 자녀의 출생·입양 연도를 정리해 두면 안심이에요.</p>
</div>

<h2 id="sec-second" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">둘째가 15개월로 늘어난다는 글이 보이는데 사실인가요</h2>

<p>둘째 15개월 상향은 시행 시점이 기사마다 달라서 이 글에서는 확정으로 쓰지 않아요. 제주교통복지신문은 2027년 1월 1일부터라고 하고, SBS Biz는 2026년 7월 기사에서 "이달부터"라고 썼어요.</p>

<p>두 기사 모두 국회 통과나 공포 날짜를 분명히 밝히지 않았어요. 그래서 2026년 출생 둘째는 12개월로 보도한 기준(비건뉴스)을 따르고, 15개월은 확정되면 이 글을 고치기로 했어요.</p>

<div style="border:1px solid #3b4250;margin:16px 0;"><div style="background:#3b4250;color:#fff;font-weight:700;padding:6px 14px;font-family:'Nanum Gothic', sans-serif;">시기가 엇갈리는 내용</div><div style="padding:12px 16px;">
<ul style="line-height:1.9;margin:0;padding-left:20px;">
<li>제주교통복지신문(2026-11-29): 2027년 1월 1일 이후 둘째 15개월</li>
<li>SBS Biz(2026-07-21): 둘째 15개월로 확대, "이달부터"</li>
<li>비건뉴스(2026-11-29): 둘째 12개월, 15개월 언급 없음</li>
</ul></div></div>

<div class="ly-chat" style="margin:14px 0;">
<p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">그럼 둘째는 12개월과 15개월 중 뭘 믿어야 해요?</p>
<p style="background:#f2f3f5;border:1px solid #3b4250;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">둘 다 확정이라고 말할 수 없어요. 국민연금공단 1355나 nps.or.kr에서 현재 기준과 시행일을 직접 확인하는 게 가장 정확해요.</p>
</div>

<h2 id="sec-next" style="color:#20242c;font-family:'Nanum Gothic', sans-serif;">이 글 다음에 할 일은 무엇인가요</h2>

<p>아이가 태어난 해와 순서를 적어 놓고, 연금 예상액을 한 번 조회해 보는 정도로 충분해요.</p>

<ol style="line-height:1.9;">
<li>자녀별 출생·입양 연도를 확인해 2026년 1월 1일 기준으로 나눠 보세요.</li>
<li>위 표에서 내 가정에 맞는 인정 개월을 찾아요.</li>
<li>둘째 15개월처럼 엇갈린 내용은 국민연금공단에서 현재 기준을 확인해요.</li>
</ol>

<p>출산크레딧으로 늘어난 가입기간은 노령연금을 받을 때 쓰이니, 정부가 주는 다른 노후 지원과 같이 보면 그림이 잡혀요. 육아휴직 중 받는 돈이 궁금하면 <a href="https://sensitiveboss3.tistory.com/entry/parental-leave-pay-2026-calculation">육아휴직급여 계산</a> 글을, 노후에 받는 다른 지원이 궁금하면 <a href="https://sensitiveboss3.tistory.com/entry/basic-pension-2026-amount">기초연금 금액</a> 글을 보세요.</p>

<p style="font-weight:bold;color:#20242c;margin:24px 0 6px 0;">함께 보면 좋은 글</p>
<ul style="line-height:1.9;">
<li><a href="https://sensitiveboss3.tistory.com/entry/parental-leave-pay-2026-calculation">육아휴직급여 2026 계산, 월 얼마까지 받나</a></li>
<li><a href="https://sensitiveboss3.tistory.com/entry/basic-pension-2026-amount">기초연금 2026 금액과 받는 조건</a></li>
</ul>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
참고 출처(2026-12-09 확인):
<ul style="margin:6px 0 0 0;padding-left:20px;">
<li><a href="https://www.vegannews.co.kr/news/article.html?no=413380" target="_blank" rel="noopener">비건뉴스 - 출산크레딧 첫째도 12개월… 자녀별 계산·신청법 (2026-11-29)</a></li>
<li><a href="https://www.jejutwn.com/news/article.html?no=465030" target="_blank" rel="noopener">제주교통복지신문 - 국민연금 출산크레딧 2027년 둘째 15개월 (2026-11-29)</a></li>
<li><a href="https://biz.sbs.co.kr/amp/article/20000323603" target="_blank" rel="noopener">SBS Biz - 둘째는 15개월…국민연금 얼마나 더 받을까? (2026-07-21)</a></li>
<li><a href="https://www.nps.or.kr" target="_blank" rel="noopener">국민연금공단</a>: 본인 적용 여부와 현재 기준은 여기나 1355에서 확인하세요.</li>
</ul>
기준일: 2026년 12월 9일. 법 조문·공단 원문은 직접 열어 보지 못해 보도 기준으로 정리했어요.
</div>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "출산크레딧 2026 첫째도 12개월, 자녀 수별 국민연금 가입기간 계산",
  "description": "2026년 1월 1일 이후 출생·입양 자녀 기준 출산크레딧 인정 기간(첫째 12개월, 셋째 이후 18개월, 3명 42개월)을 세 가정 사례로 직접 합산했어요.",
  "author": {
    "@type": "Person",
    "name": "센시티브보스"
  },
  "publisher": {
    "@type": "Organization",
    "name": "센시티브보스"
  },
  "datePublished": "2026-12-09",
  "dateModified": "2026-12-09",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/birth-credit-pension-2026-1.png",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://sensitiveboss3.tistory.com/entry/birth-credit-pension-2026"
  }
}
</script>
