---
keyword: 손절
title: 손절 뜻과 손실 회복 수익률 계산, -30%면 +42.9% 필요한 이유
slug: stock-stop-loss-recovery-rate
track: chart
theme: charcoal
skin: editorial
thumb_style: editorial
thumb_title: 손절 뜻과|회복 수익률
thumb_note: -30%면 +42.9% 필요
thumb_art: chart
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 3610 (PC 650 / 모바일 2960)
gate1_pass: true (2026-12-04 실측)
serp_check: |
  [2026-12-04] 상위는 용어 사전, 증권 뉴스, 개인 블로그의 '손절 기준' 글. 뜻 설명은 많지만 손실률별 회복 수익률을 계산식과 함께 표로 보여 주고,
  같은 -10%에서 세 사람의 선택을 가상 숫자로 비교하는 글은 드묾.
unique_asset: |
  (a) 손실률 10~70% 회복 수익률 표(계산식 손실률÷(1−손실률)), (b) 매수가 50,000원 가상 숫자로 -10/-20/-30% 가격과 본전 조건,
  (c) -10%를 3번 이어 갈 때 1,000 → 729만원, (d) -30% 뒤 +30%는 910만원인 함정 계산, (e) 손절 기준 가격 계산 4단계.
primary_source: |
  - 손절매 뜻: 이코노미스트 2021-11-26, 파이낸셜뉴스 2026-06-11 (정의 일치)
  - 회복 수익률 = 손실률÷(1−손실률): 직접 산수 계산, 위키독스·이코노미스트 표와 값 일치
  - 스탑로스 주문 방식·급변 시 누락·지연 경고: 미래에셋증권 도움말(0600), 키움증권 영웅문 도움말(0621·0622·0624)
기준일: 2026-12-04
tags: 손절, 손절 뜻, 손절매, 손절 기준, 손실 회복 수익률, 물타기, 스탑로스, 원금 회복
gate_pass: true
gate_pass_note: |
  게이트1 3,610 통과. 게이트2 표와 가상 계산으로 정보이득. 게이트4 증권사 도움말 + 직접 계산. 특정 종목·매도 시점 제시 없음.
self_check: |
  [2026-12-04] 차트 편(생활정보 2편 뒤). 카드뉴스형, 실수형 도입, 사례 3개, 목차 없음, FAQ 끝. 매수·매도 권유·방향 예측 없음. 예시 가격은 모두 가상.
refresh_due: 2027-06-04
refresh_reason: "서치 콘솔 검색어 반영, 물타기·스탑로스 글과 상호 링크"
figure_plan: "3장(editorial): 1 손실률별 회복 수익률 / 2 같은 -10% 세 가지 선택 / 3 손절 기준 4단계 + 캐러셀 6장"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-04</p>

<p>많이들 "조금만 더 오르면 본전인데"라고 생각하다가 손실을 키워요. -30%가 된 주식은 +30%가 아니라 <span style="background-color:#fff3a3;padding:0 2px;">+42.9%가 올라야 원금을 되찾아요.</span></p>

<p>손절은 손실이 난 주식을 정리하는 일이에요. 이 글에서는 뜻부터, 손실률별로 필요한 회복 수익률, 기준 가격을 계산하는 순서까지 가상 숫자로 따라가 볼게요.</p>

<div class="ly-cards" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:18px 0;">
<div style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#7b4bc4;">01</div><p style="margin:4px 0;">손절은 손실을 감수하고 파는 일이에요</p></div>
<div style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#7b4bc4;">02</div><p style="margin:4px 0;">회복 수익률 = 손실률 ÷ (1 − 손실률)</p></div>
<div style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#7b4bc4;">03</div><p style="margin:4px 0;">-10%는 +11.1%, -50%는 +100%</p></div>
<div style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#7b4bc4;">04</div><p style="margin:4px 0;">-30% 뒤 +30%는 본전이 아니에요</p></div>
<div style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#7b4bc4;">05</div><p style="margin:4px 0;">기준 가격은 사기 전에 계산해 둬요</p></div>
<div style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;"><div style="font-size:28px;font-weight:800;color:#7b4bc4;">06</div><p style="margin:4px 0;">급락하면 자동주문도 밀릴 수 있어요</p></div>
</div>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/stock-stop-loss-recovery-rate-1.png" alt="손실률 10·20·30·50·70%일 때 원금 회복에 필요한 수익률 11.1·25·42.9·100·233.3%"><figcaption>손실률별 회복 수익률 (손실률÷(1−손실률) 직접 계산)</figcaption></figure>

<h2 id="sec-meaning" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">손절은 정확히 무엇을 하는 건가요?</h2>

<p>손절은 손실이 난 상태에서 더 떨어질 것 같을 때, 손실을 감수하고 파는 일이에요. 한자로는 손절매(損切賣)라고 쓰고, 이익이 난 상태에서 파는 익절과 짝을 이뤄요.</p>

<p>이코노미스트(2021-11-26)와 파이낸셜뉴스(2026-06-11)의 설명도 같아요. 핵심은 팔고 나면 <span style="background-color:#fff3a3;padding:0 2px;">손실이 장부 속 숫자에서 실제 금액으로 바뀐다</span>는 점이에요.</p>

<ul>
<li>평가손실: 아직 팔지 않아서 계좌에 -10%로 보이는 상태</li>
<li>실현손실: 팔아서 -10%가 실제 손실로 굳은 상태</li>
</ul>

<p>이 글은 어느 종목을 언제 팔라는 이야기가 아니에요. 팔기로 마음먹었든 아니든 알아 두면 좋은 계산을 다룰 뿐이에요.</p>

<h2 id="sec-recovery" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">손실을 만회하려면 얼마나 올라야 하나요?</h2>

<p>원금을 되찾는 데 필요한 수익률은 손실률 ÷ (1 − 손실률)로 계산해요. 손실률이 30%(0.3)면 0.3 ÷ 0.7 = 0.4286, 약 42.9%예요.</p>

<p>아래 표는 같은 식으로 직접 계산한 값이에요. 위키독스와 이코노미스트에 실린 표와도 값이 같아요(2026년 12월 4일 확인).</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;">
<thead><tr style="background:#f4eefc;"><th style="border:1px solid #ccc;padding:8px;">손실률</th><th style="border:1px solid #ccc;padding:8px;">남은 돈(1,000만원 기준)</th><th style="border:1px solid #ccc;padding:8px;">회복에 필요한 수익률</th></tr></thead>
<tbody>
<tr><td style="border:1px solid #ccc;padding:8px;">-10%</td><td style="border:1px solid #ccc;padding:8px;">900만원</td><td style="border:1px solid #ccc;padding:8px;">+11.1%</td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">-20%</td><td style="border:1px solid #ccc;padding:8px;">800만원</td><td style="border:1px solid #ccc;padding:8px;">+25%</td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">-30%</td><td style="border:1px solid #ccc;padding:8px;">700만원</td><td style="border:1px solid #ccc;padding:8px;"><span style="background-color:#fff3a3;padding:0 2px;">+42.9%</span></td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">-50%</td><td style="border:1px solid #ccc;padding:8px;">500만원</td><td style="border:1px solid #ccc;padding:8px;"><span style="background-color:#fff3a3;padding:0 2px;">+100%</span></td></tr>
<tr><td style="border:1px solid #ccc;padding:8px;">-70%</td><td style="border:1px solid #ccc;padding:8px;">300만원</td><td style="border:1px solid #ccc;padding:8px;">+233.3%</td></tr>
</tbody>
</table>

<p>표를 보면 손실이 두 배가 되면 필요한 수익률은 두 배보다 훨씬 커져요. -10%에서 -20%로 갈 때 +11.1%가 +25%가 되고, -50%가 되면 돈이 두 배가 되어야 해요.</p>

<h2 id="sec-trap" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">30% 떨어졌다가 30% 오르면 본전 아닌가요?</h2>

<p>아니에요. 700만원에서 30%를 올려도 910만원이라 원금 1,000만원에 90만원이 모자라요.</p>

<p>떨어진 뒤에는 기준이 되는 돈이 줄어든 상태라서, 같은 퍼센트를 올려도 금액이 작아요. 직접 계산해 보면 이래요.</p>

<ol>
<li>1,000만원이 -30%: 1,000 × 0.7 = 700만원</li>
<li>700만원이 +30%: 700 × 1.3 = 910만원</li>
<li>남은 차이: 1,000 − 910 = 90만원</li>
<li>본전까지 필요한 수익률: 300 ÷ 700 = 42.9%</li>
</ol>

<p>같은 원리로 -10%를 세 번 이어서 겪으면 1,000 → 900 → 810 → 729만원이 돼요. 합쳐서 -27.1%이고, 10%씩 세 번 더한 -30%보다 조금 작은 이유도 기준 금액이 매번 줄기 때문이에요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/stock-stop-loss-recovery-rate-2.png" alt="같은 -10%일 때 전부 정리 900만원, 절반만 정리 450만원 현금과 450만원 보유, 그대로 보유 평가액 900만원 비교"><figcaption>가상 투자금 1,000만원, -10%일 때 세 가지 선택</figcaption></figure>

<h2 id="sec-cases" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">같은 손실인데 사람마다 결과가 왜 달라지나요?</h2>

<p>매수가가 같아도 "어디까지 참을지"를 정한 시점이 다르면 남는 돈이 달라져요. 아래는 매수가 50,000원, 투자금 1,000만원이라는 가상 숫자로 계산한 세 사람이에요(실제 종목이 아니에요).</p>

<ul>
<li><strong>하나 씨(-10% 기준):</strong> 45,000원이 되면 정리해요. 남는 돈은 900만원이고, 같은 종목으로 본전을 되찾으려면 +11.1%가 필요했어요.</li>
<li><strong>둘 씨(-20% 기준):</strong> 40,000원이 되면 정리해요. 남는 돈은 800만원이고, 회복에는 +25%가 필요했어요.</li>
<li><strong>셋 씨(기준 없음):</strong> 25,000원까지 그대로 가졌어요. 남은 평가액은 500만원이고, 회복에는 +100%가 필요해요.</li>
</ul>

<p>세 사람 모두 같은 종목에서 시작했지만, 정리하는 선을 어디에 뒀느냐에 따라 "다시 일어서려면 올라야 하는 폭"이 11.1% → 25% → 100%로 달라졌어요. 정리한 돈은 다른 곳에 쓸 수 있지만, 계속 들고 있는 돈은 그 종목이 회복해야만 돌아와요.</p>

<div style="border:1px solid #7b4bc4;margin:16px 0;"><div style="background:#7b4bc4;color:#fff;font-weight:700;padding:6px 14px;font-family:'Nanum Gothic', sans-serif;">정리하면 항상 이득이라는 뜻은 아니에요</div><div style="padding:12px 16px;">손절한 뒤 주가가 되돌아오는 일도 있어요. 정리하는 쪽이 낫다는 말이 아니라, <span style="background-color:#fff3a3;padding:0 2px;">기준 없이 버티는 쪽의 부담이 계산상 훨씬 크다</span>는 점을 보여 주는 예시예요.</div></div>

<h2 id="sec-line" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">손절 기준 가격은 어떻게 계산하나요?</h2>

<p>기준 가격은 매수가 × (1 − 감당할 손실률)로 계산해요. 매수가 50,000원이고 감당할 손실이 10%면 50,000 × 0.9 = 45,000원이에요.</p>

<p>기준을 정하는 순서는 네 단계예요. 중요한 건 주가가 떨어진 뒤가 아니라 사기 전에 적어 두는 거예요.</p>

<ol>
<li>내 돈의 몇 %까지 잃어도 생활에 문제가 없는지 정해요.</li>
<li>매수가 × (1 − 손실률)로 기준 가격을 계산해요.</li>
<li>직접 매도할지, 증권사 주문 기능을 쓸지 정해요.</li>
<li>결과를 보고 기준을 바꾸지 않았는지 주기적으로 점검해요.</li>
</ol>

<p>손실률을 정하는 방식은 크게 두 가지로 소개돼요. 하나는 매수가 대비 정해 둔 비율(예: 10%)이고, 다른 하나는 차트에서 주요 가격대를 이탈했는지를 보는 방식이에요. 어느 쪽이 맞다는 정답은 없고, 중요한 건 한 번 정한 방식을 일관되게 쓰는 거예요.</p>

<p>기준을 정할 때 자주 생기는 실수도 같이 짚어 볼게요. 대부분은 숫자를 계산하지 않고 기분으로 정해서 생겨요.</p>

<ul>
<li>떨어진 뒤에 기준을 정해요. 이미 -25%인 상태에서 "-30%까지만 보자"고 하면 처음에 정한 기준이 아니라 그때그때 바뀌는 기준이 돼요.</li>
<li>기준을 자꾸 내려요. 45,000원이 기준이었는데 닿자마자 40,000원으로 바꾸면 위 표의 회복 수익률이 11.1%에서 25%로 두 배 넘게 커져요.</li>
<li>손실률만 보고 금액은 안 봐요. 같은 -10%라도 투자금이 1,000만원이면 100만원, 3,000만원이면 300만원이라 내 생활에 주는 무게가 달라요.</li>
<li>수수료와 세금을 빼먹어요. 팔 때는 수수료와 세금이 붙어서 실제로 남는 돈은 계산보다 조금 적어요. 정확한 금액은 사용하는 증권사 화면에서 확인하세요.</li>
</ul>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/stock-stop-loss-recovery-rate-3.png" alt="손절 기준 정하기 4단계: 감당 손실 정하기, 기준 가격 계산, 주문 방식 고르기, 지킬지 점검"><figcaption>손절 기준 정하는 4단계</figcaption></figure>

<h2 id="sec-order" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">증권사 스탑로스 주문을 걸어 두면 안전한가요?</h2>

<p>완전히 안전하지는 않아요. 시세가 급변하면 주문이 누락·지연되거나 원치 않는 가격에 체결될 수 있다고 증권사 도움말이 직접 경고해요.</p>

<p>미래에셋증권 도움말(0600)에 따르면 스탑로스는 보유 종목에 손실제한 조건을 설정해 두면 현재가가 그 가격에 닿을 때 자동 또는 반자동으로 주문이 나가는 방식이에요(2026년 12월 4일 확인). 키움증권 영웅문 도움말에도 같은 구조와 함께 아래 주의가 나와요.</p>

<ul>
<li>시세가 급변하거나 주문이 몰리면 주문이 누락·지연되거나 원치 않는 호가에 체결될 수 있어요(키움 0622).</li>
<li>주문 가격이 상한가·하한가 등 가격제한폭 범위를 벗어나면 주문이 거부되고 감시 조건과 내역이 삭제될 수 있어요(키움 0624).</li>
<li>감시 시작·중지, 조건 삭제는 감시 내역 화면에서 확인해요(키움 1298).</li>
</ul>

<p>그래서 기능을 걸어 둔 뒤에도 감시 내역이 살아 있는지 확인하는 습관이 필요해요. 화면 이름과 설정 방법은 증권사마다 다르니 사용하는 증권사의 공식 도움말을 보세요.</p>

<h2 id="sec-next" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">이 글 다음에 무엇을 해 보면 되나요?</h2>

<p>오늘은 계좌를 정리하라는 게 아니라, 계산과 기록만 해 보시면 돼요. 아래 세 단계면 충분해요.</p>

<ol>
<li>보유 중인 종목이 있다면 평가손익률을 확인하고, 위 표에서 본전에 필요한 수익률을 찾아 봐요.</li>
<li>새로 살 때는 감당할 손실률을 먼저 적고 기준 가격을 계산해 둬요.</li>
<li>사용하는 증권사의 스탑로스·감시주문 도움말을 한 번 읽어 봐요.</li>
</ol>

<p><span style="background-color:#fff3a3;padding:0 2px;">함께 보면 좋은 글</span>이에요. 가격이 움직이는 폭을 숫자로 보고 싶다면 아래 글을 열어 보세요.</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:14px 0;">
<a href="https://sensitiveboss3.tistory.com/entry/bollinger-bands-calculation" style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;text-decoration:none;color:#4b2a80;">볼린저밴드 계산 방법<br><span style="font-size:13px;color:#666;">변동폭을 숫자로 보는 법</span></a>
<a href="https://sensitiveboss3.tistory.com/entry/circuit-breaker-trigger-levels" style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;text-decoration:none;color:#4b2a80;">서킷브레이커 발동 기준<br><span style="font-size:13px;color:#666;">급락할 때 시장 장치</span></a>
<a href="https://sensitiveboss3.tistory.com/entry/rsi-meaning-14day-calculation" style="border:1px solid #7b4bc4;border-radius:10px;padding:12px;text-decoration:none;color:#4b2a80;">RSI 뜻과 14일 계산<br><span style="font-size:13px;color:#666;">지표 계산 직접 해 보기</span></a>
</div>

<h2 id="qa" style="color:#4b2a80;font-family:'Nanum Gothic', sans-serif;">Q&amp;A</h2>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">손절과 손절매는 같은 말인가요</summary>
  <p style="margin:10px 0 0 0;">같은 말이에요. 손절매를 줄여서 손절이라고 불러요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">손절하면 손실이 확정되는 건가요</summary>
  <p style="margin:10px 0 0 0;">네. 팔기 전의 손실은 평가손실이고, 팔고 나면 실현손실이 돼요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">-50%가 되면 정말 +100%가 필요한가요</summary>
  <p style="margin:10px 0 0 0;">네. 1,000만원이 500만원이 됐다면 500만원이 다시 1,000만원이 되어야 하니 두 배(+100%)가 필요해요. 수수료와 세금은 계산에 넣지 않았어요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">몇 %에서 손절하는 게 정답인가요</summary>
  <p style="margin:10px 0 0 0;">정답인 퍼센트는 없어요. 투자 기간, 종목의 변동폭, 내가 감당할 수 있는 금액에 따라 달라서 스스로 기준을 정해야 해요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">스탑로스를 걸면 그 가격에 꼭 팔리나요</summary>
  <p style="margin:10px 0 0 0;">꼭 그렇지는 않아요. 급변하는 시장에서는 주문이 지연되거나 다른 호가에 체결될 수 있다고 증권사가 안내해요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">손절한 돈을 같은 종목에 다시 넣어도 되나요</summary>
  <p style="margin:10px 0 0 0;">이 글은 개별 종목에 대한 판단을 드리지 않아요. 다만 다시 들어갈 때도 기준 가격과 감당 손실률을 새로 계산해 두는 것이 이 글의 핵심이에요.</p>
</details>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://economist.co.kr/article/view/ecn202111260018" target="_blank" rel="noopener">이코노미스트 - 손절매와 손실 회복 수익률 설명 (2021-11-26)</a></li>
    <li><a href="https://www.fnnews.com/news/202606111100468681" target="_blank" rel="noopener">파이낸셜뉴스 - 손절 관련 기사 (2026-06-11)</a></li>
    <li><a href="https://securities.miraeasset.com/kairos/0600.htm" target="_blank" rel="noopener">미래에셋증권 - 주식 스탑로스 도움말</a></li>
    <li><a href="https://download.kiwoom.com/hero4_help_new/0624.htm" target="_blank" rel="noopener">키움증권 영웅문 - 주식 자동감시주문 도움말</a></li>
    <li>예시 가격과 금액은 계산을 보여 주기 위해 직접 만든 가상 숫자예요(실제 종목 아님). 회복 수익률은 손실률÷(1−손실률)로 직접 계산했어요.</li>
  </ul>
  기준일: 2026년 12월 4일.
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
  "headline": "손절 뜻과 손실 회복 수익률 계산, -30%면 +42.9% 필요한 이유",
  "description": "손절 뜻과 손실률별 원금 회복 수익률(-10% +11.1%, -30% +42.9%, -50% +100%), 기준 가격 계산 4단계와 증권사 스탑로스 주문의 주의점을 가상 숫자로 정리했어요.",
  "author": {
    "@type": "Person",
    "name": "센시티브보스"
  },
  "publisher": {
    "@type": "Organization",
    "name": "센시티브보스"
  },
  "datePublished": "2026-12-04",
  "dateModified": "2026-12-04",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/stock-stop-loss-recovery-rate-1.png",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://sensitiveboss3.tistory.com/entry/stock-stop-loss-recovery-rate"
  }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "손절과 손절매는 같은 말인가요", "acceptedAnswer": {"@type": "Answer", "text": "같은 말이에요. 손절매를 줄여서 손절이라고 불러요."}},
    {"@type": "Question", "name": "손절하면 손실이 확정되는 건가요", "acceptedAnswer": {"@type": "Answer", "text": "네. 팔기 전의 손실은 평가손실이고, 팔고 나면 실현손실이 돼요."}},
    {"@type": "Question", "name": "-50%가 되면 정말 +100%가 필요한가요", "acceptedAnswer": {"@type": "Answer", "text": "네. 1,000만원이 500만원이 됐다면 500만원이 다시 1,000만원이 되어야 하니 두 배(+100%)가 필요해요. 수수료와 세금은 계산에 넣지 않았어요."}},
    {"@type": "Question", "name": "몇 %에서 손절하는 게 정답인가요", "acceptedAnswer": {"@type": "Answer", "text": "정답인 퍼센트는 없어요. 투자 기간, 종목의 변동폭, 내가 감당할 수 있는 금액에 따라 달라서 스스로 기준을 정해야 해요."}},
    {"@type": "Question", "name": "스탑로스를 걸면 그 가격에 꼭 팔리나요", "acceptedAnswer": {"@type": "Answer", "text": "꼭 그렇지는 않아요. 급변하는 시장에서는 주문이 지연되거나 다른 호가에 체결될 수 있다고 증권사가 안내해요."}},
    {"@type": "Question", "name": "손절한 돈을 같은 종목에 다시 넣어도 되나요", "acceptedAnswer": {"@type": "Answer", "text": "이 글은 개별 종목에 대한 판단을 드리지 않아요. 다만 다시 들어갈 때도 기준 가격과 감당 손실률을 새로 계산해 두는 것이 이 글의 핵심이에요."}}
  ]
}
</script>
