---
keyword: 시가총액 뜻
title: 시가총액 뜻과 계산, 주가 × 주식 수로 보는 회사 크기
slug: market-cap-meaning-calculation
track: chart
theme: navy
skin: card
thumb_title: 시가총액 뜻|주가 × 주식 수
thumb_note: 가상 예시 5만원 × 1,000만주 = 5,000억원
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 1080 (PC 210 / 모바일 870)
gate1_pass: true (2026-12-02 측정, 일반 주제 기준 월 500 이상)
serp_check: |
  [2026-12-02] 상위는 증권사 용어사전·언론 키워드 해설·위키류로 추정(WebSearch 요약만 확인, 순위 직접 열람은 못 함). 주가가 높은 회사와 시총이 큰 회사가 다르다는 점을 가상의 두 회사 숫자로 나란히 계산하고, 액면분할·유상증자 전후와 우선주 합산 여부까지 한 글에서 보여 주는 글은 드문 것으로 판단.
unique_asset: |
  (a) 가상 A사·B사 시총 직접 계산(5만원×1,000만주=5,000억, 20만원×100만주=2,000억), (b) 액면분할 5대 1 전후 계산, (c) 유상증자·자사주 소각 전후 시총 변화 계산, (d) 시총 확인 경로와 보통주·우선주 구분 체크리스트.
primary_source: |
  - 시가총액 정의(상장된 모든 주식의 시가를 더한 금액, 출처 한국거래소): 국가지표체계 index.go.kr idxCd=1079.
  - 정규시장 09:00~15:30 가격 기준 산출: 한국거래소 정보데이터시스템 data.krx.co.kr 안내.
  - 현재 시장 전체 시총·종목 순위 수치는 검색 결과끼리 모순되어 본문에 쓰지 않았고, 확인 경로만 안내. 본문 숫자는 모두 가상 예시로 표기.
기준일: 2026년 12월 2일 확인 (예시는 가상)
tags: 시가총액, 시가총액 뜻, 시가총액 계산, 시총, 시가총액 순위, 액면분할, 보통주 우선주, 주식 용어
gate_pass: true
gate_pass_note: 게이트1 1,080 통과. 게이트3 가상 계산 예시 3종. 게이트4 한국거래소 출처 정의 2곳 일치, 시장 수치는 인용하지 않음.
self_check: |
  [2026-12-02] 차트 편(시가총액). 대화형 + card 그림 2장 + 캐러셀 6장. 종목 추천·방향 예측 없음. 실제 종목·현재 시총 수치 미사용(검색 결과 모순).
refresh_due: 2027-03-02
refresh_reason: "정의 글이라 변동 적음, 분기 점검"
figure_plan: "2장(card·navy): 1 가상 A사·B사 시총 compare / 2 액면분할 전후 주가·주식 수 bars"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-02</p>

<p>5,000억원. 주가 5만원인 회사가 주식을 1,000만 주 가졌을 때 나오는 숫자이고, 이게 바로 <span style="background-color:#fff3a3;padding:0 2px;">시가총액은 주가에 상장주식 수를 곱한, 시장이 매긴 회사의 몸값이에요</span>.</p>

<p>저도 처음엔 "주가가 비싸면 큰 회사겠지" 하고 생각했는데, 곱셈 하나만 해 보면 그렇지 않다는 게 바로 보였어요. 아래 예시는 전부 설명용으로 지어낸 가상의 숫자예요.</p>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;"><strong style="font-family:'Nanum Myeongjo', serif;color:#163d7a;">📌 핵심만 먼저</strong><ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;"><li>시가총액 = 주가 × 상장주식 수예요.</li><li>주가가 높아도 주식 수가 적으면 시가총액은 작을 수 있어요.</li><li>시가총액은 매일 바뀌는 값이라 날짜를 같이 봐야 해요.</li></ul></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">목차</h2>

<ol style="line-height:1.9;">
  <li><a href="#sec-meaning" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">시가총액은 정확히 무엇인가요?</a></li>
  <li><a href="#sec-calc" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">계산 직접 해 보기</a></li>
  <li><a href="#sec-price" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">주가가 높으면 큰 회사인가요?</a></li>
  <li><a href="#sec-split" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">액면분할을 하면 시가총액이 달라지나요?</a></li>
  <li><a href="#sec-shares" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">주식 수가 바뀌는 다른 경우</a></li>
  <li><a href="#sec-pref" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">보통주와 우선주</a></li>
  <li><a href="#sec-check" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">시가총액은 어디서 확인하나요?</a></li>
  <li><a href="#sec-practice" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">내 계산으로 연습하기</a></li>
  <li><a href="#sec-summary" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">한 줄 정리</a></li>
</ol>

<h2 id="sec-meaning" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">시가총액은 정확히 무엇인가요?</h2>

<p>시가총액은 증권시장에 상장된 주식의 시가를 전부 더한 금액이에요. 한 회사로 좁히면 <span style="background-color:#fff3a3;padding:0 2px;">그 회사의 주가 × 상장주식 수</span>가 돼요.</p>

<p>2026년 12월 기준으로 국가지표체계는 한국거래소를 출처로 이 정의를 그대로 싣고 있고, 한국거래소 정보데이터시스템은 시가총액을 정규시장(09:00~15:30) 가격 기준으로 산출한다고 안내해요.</p>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 시가총액이 왜 필요한가요? 주가만 보면 안 돼요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">주가는 주식 한 주의 값이라 회사 전체가 얼마로 평가받는지는 알려 주지 않아요. 시가총액은 그 값에 주식 수를 곱해서 회사끼리 크기를 비교하게 해 줘요.</p></div>

<ul><li>주가: 한 주를 사려면 필요한 돈이에요.</li><li>상장주식 수: 시장에서 거래되도록 발행된 주식의 개수예요.</li><li>시가총액: 두 값을 곱한, 시장이 지금 매긴 회사 전체의 값이에요.</li></ul>

<h2 id="sec-calc" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">계산 직접 해 보기</h2>

<p>계산은 곱셈 한 번이에요. 가상의 A사로 따라 해 볼게요.</p>

<ol><li>주가를 확인해요: 50,000원</li><li>상장주식 수를 확인해요: 1,000만 주</li><li>곱해요: 50,000 × 10,000,000 = 5,000억원</li></ol>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;"><strong style="font-family:'Nanum Myeongjo', serif;color:#163d7a;">💡 단위 읽는 법</strong><br>1억은 10,000만이에요. 5만원 × 1,000만 주는 5 × 1,000 = 5,000(만 × 만)이니까 5,000억으로 바로 읽으면 돼요. 가격 단위 "만"과 주식 수 단위 "만"이 곱해지면 "억"이 된다고 기억해 두세요.</div>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 주가가 장중에 계속 바뀌는데, 그럼 시가총액도 계속 바뀌나요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">네, 주가가 바뀌는 만큼 같이 바뀌어요. 그래서 시가총액을 말할 때는 어느 날짜 종가인지를 같이 써야 비교가 맞아요.</p></div>

<h2 id="sec-price" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">주가가 높으면 큰 회사인가요?</h2>

<p>아니에요. <span style="background-color:#fff3a3;padding:0 2px;">주가가 높아도 주식 수가 적으면 시가총액은 작을 수 있어요</span>. 가상의 B사로 비교해 볼게요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/market-cap-meaning-calculation-1.png" alt="가상의 A사와 B사 시가총액 비교 카드: A사 5,000억원, B사 2,000억원"><figcaption>가상 예시: B사는 주가가 4배지만 시가총액은 A사보다 작아요</figcaption></figure>

<table style="border-collapse:collapse;width:100%;margin:14px 0;"><thead><tr style="background:#eef5ff;"><th style="border:1px solid #cfd8e6;padding:8px;">회사(가상)</th><th style="border:1px solid #cfd8e6;padding:8px;">주가</th><th style="border:1px solid #cfd8e6;padding:8px;">상장주식 수</th><th style="border:1px solid #cfd8e6;padding:8px;">시가총액</th></tr></thead><tbody><tr><td style="border:1px solid #cfd8e6;padding:8px;">A사</td><td style="border:1px solid #cfd8e6;padding:8px;">50,000원</td><td style="border:1px solid #cfd8e6;padding:8px;">1,000만 주</td><td style="border:1px solid #cfd8e6;padding:8px;">5,000억원</td></tr><tr><td style="border:1px solid #cfd8e6;padding:8px;">B사</td><td style="border:1px solid #cfd8e6;padding:8px;">200,000원</td><td style="border:1px solid #cfd8e6;padding:8px;">100만 주</td><td style="border:1px solid #cfd8e6;padding:8px;">2,000억원</td></tr></tbody></table>

<p>B사는 한 주 값이 A사의 4배인데도 시가총액은 A사의 40%예요. 주가 순위와 시가총액 순위가 다른 이유가 바로 이거예요.</p>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 그럼 주가가 싸다는 건 어떻게 알아요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">주가 숫자만으로는 싸고 비싸다를 말할 수 없어요. 회사 크기를 볼 땐 시가총액을, 이익 대비 가격은 PER·PBR 같은 다른 지표로 따로 봐야 해요.</p></div>

<h2 id="sec-split" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">액면분할을 하면 시가총액이 달라지나요?</h2>

<p>달라지지 않아요. 액면분할은 주식을 쪼개 주가는 낮아지고 주식 수는 늘어나는 것이라, <span style="background-color:#fff3a3;padding:0 2px;">곱한 값인 시가총액은 이론상 그대로예요</span>.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/market-cap-meaning-calculation-2.png" alt="가상의 C사 5대 1 액면분할: 주가 10만원에서 2만원, 주식 수 100만 주에서 500만 주"><figcaption>가상 예시: 주가 1/5, 주식 수 5배, 곱하면 둘 다 1,000억원</figcaption></figure>

<ul><li>분할 전: 100,000원 × 100만 주 = 1,000억원</li><li>5대 1 분할 후: 20,000원 × 500만 주 = 1,000억원</li></ul>

<p>분할 직후 주가가 싸 보여도 회사의 값이 줄어든 건 아니에요. 분할 뒤 주가가 어떻게 움직일지는 이 계산으로 알 수 없어요.</p>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 액면분할하면 주가가 싸졌으니까 이득 아닌가요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">한 주 가격이 낮아진 만큼 주식 수가 늘어서 내가 가진 전체 값은 그대로예요. 분할 절차와 거래정지 일정은 아래 글에 따로 정리했어요.</p></div>

<h2 id="sec-shares" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">주식 수가 바뀌는 다른 경우</h2>

<p>상장주식 수가 바뀌면 같은 주가여도 시가총액이 달라져요. 대표적인 경우를 가상 숫자로 볼게요(주가는 그대로라고 가정).</p>

<ul><li>유상증자: 새 주식이 발행돼 주식 수가 늘어요. 100만 주 → 120만 주, 주가 1만원이면 100억 → 120억원이에요.</li><li>자사주 소각: 회사가 산 자기 주식을 없애 주식 수가 줄어요. 100만 주 → 95만 주면 100억 → 95억원이에요.</li><li>액면병합: 액면분할의 반대로 주식 수가 줄고 주가가 올라요. 시가총액은 이론상 그대로예요.</li></ul>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;"><strong style="font-family:'Nanum Myeongjo', serif;color:#163d7a;">💡 주의할 점</strong><br>실제로는 증자나 소각 소식이 주가에 영향을 줘서 주가도 같이 움직여요. 위 계산은 주가를 고정해 놓은 설명용이라, 실제 시가총액이 어떻게 변할지 맞히는 계산이 아니에요.</div>

<h2 id="sec-pref" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">보통주와 우선주</h2>

<p>한 회사가 보통주와 우선주를 모두 상장했다면 시가총액을 어떻게 세는지 확인해야 해요. 자료마다 보통주만 계산하기도 하고 우선주까지 합치기도 해서 숫자가 달라질 수 있어요.</p>

<ul><li>보통주만: 종목명에 "우"가 붙지 않은 주식만 곱해요.</li><li>우선주 합산: 우선주 주식 수 × 우선주 주가를 더해요.</li><li>비교할 때는 두 회사 모두 같은 기준인지 먼저 맞춰요.</li></ul>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 기사마다 시가총액 숫자가 달라서 헷갈려요. 틀린 건가요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">날짜(종가인지 장중인지), 우선주 포함 여부가 다르면 숫자가 달라요. 하나가 틀렸다기보다 기준이 다른 경우가 많아요. 기준을 먼저 맞춰 보는 습관이 좋아요.</p></div>

<p>우선주가 무엇인지는 따로 정리한 글이 있어요.</p>

<p>정리하면 시가총액으로 할 수 있는 일과 할 수 없는 일이 나뉘어요.</p>

<ul><li>할 수 있는 일: 두 회사의 몸집을 같은 날짜 기준으로 나란히 비교해요.</li><li>할 수 있는 일: 한 회사의 시가총액이 시간이 지나며 얼마나 커지고 작아졌는지 기록으로 봐요.</li><li>할 수 없는 일: 회사가 얼마나 돈을 잘 버는지 알아요. 이익은 PER, 자산 대비 가격은 PBR처럼 다른 지표가 따로 있어요.</li><li>할 수 없는 일: 앞으로 주가가 오를지 내릴지 맞혀요.</li></ul>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 그럼 시가총액과 주가 중에 뭘 먼저 보면 좋을까요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">회사의 크기를 알고 싶으면 시가총액, 내가 한 주를 사는 데 드는 돈을 알고 싶으면 주가를 봐요. 질문이 다르니까 보는 숫자도 달라요. 처음에는 둘 다 같은 날짜 기준으로 적어 두는 습관만 들여도 충분해요.</p></div>

<p>시가총액이 크다는 말은 시장이 그 회사에 매긴 값이 크다는 뜻이지, 회사가 안전하다는 뜻은 아니에요. 크기와 질은 따로 확인해야 해요.</p>

<p>반대로 시가총액이 작다고 나쁜 회사도 아니에요. 몸집이 작은 회사도 사업 내용과 재무 상태는 제각각이라서, 크기는 출발점일 뿐이에요.</p>

<h2 id="sec-check" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">시가총액은 어디서 확인하나요?</h2>

<p>한국거래소 정보데이터시스템과 증권사 앱의 종목 화면에서 확인할 수 있어요. 확인할 때는 <span style="background-color:#fff3a3;padding:0 2px;">날짜·보통주 기준·단위(억·조)</span> 세 가지를 같이 봐요.</p>

<ol><li>한국거래소 정보데이터시스템(data.krx.co.kr)에 들어가요.</li><li>주식 메뉴에서 종목별 시세 또는 시가총액 화면을 열어요.</li><li>조회 날짜를 정하고 시가총액·상장주식 수 열을 확인해요.</li></ol>

<p>직접 확인한 값과 가상 예시를 비교해 보면 곱셈이 어떻게 쓰이는지 감이 와요. 현재 시장 전체의 금액이나 종목 순위는 날마다 바뀌어서 이 글에는 적지 않았어요.</p>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 시가총액이 큰 회사가 더 좋은 회사인가요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">아니에요. 시가총액은 크기일 뿐 좋고 나쁨이나 앞으로의 방향을 알려 주지 않아요. 큰 회사가 주가가 내려가기도, 작은 회사가 오르기도 해요.</p></div>

<h2 id="sec-practice" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">내 계산으로 연습하기</h2>

<p>직접 한 번 곱해 보면 개념이 훨씬 오래 가요. 서로 다른 조건의 가상 회사 세 곳을 계산해 볼게요.</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;"><thead><tr style="background:#eef5ff;"><th style="border:1px solid #cfd8e6;padding:8px;">회사(가상)</th><th style="border:1px solid #cfd8e6;padding:8px;">주가</th><th style="border:1px solid #cfd8e6;padding:8px;">상장주식 수</th><th style="border:1px solid #cfd8e6;padding:8px;">계산</th><th style="border:1px solid #cfd8e6;padding:8px;">시가총액</th></tr></thead><tbody><tr><td style="border:1px solid #cfd8e6;padding:8px;">D사</td><td style="border:1px solid #cfd8e6;padding:8px;">3,000원</td><td style="border:1px solid #cfd8e6;padding:8px;">2억 주</td><td style="border:1px solid #cfd8e6;padding:8px;">3,000 × 2억</td><td style="border:1px solid #cfd8e6;padding:8px;">6,000억원</td></tr><tr><td style="border:1px solid #cfd8e6;padding:8px;">E사</td><td style="border:1px solid #cfd8e6;padding:8px;">80,000원</td><td style="border:1px solid #cfd8e6;padding:8px;">500만 주</td><td style="border:1px solid #cfd8e6;padding:8px;">8만 × 500만</td><td style="border:1px solid #cfd8e6;padding:8px;">4,000억원</td></tr><tr><td style="border:1px solid #cfd8e6;padding:8px;">F사</td><td style="border:1px solid #cfd8e6;padding:8px;">1,200원</td><td style="border:1px solid #cfd8e6;padding:8px;">50억 주</td><td style="border:1px solid #cfd8e6;padding:8px;">1,200 × 50억</td><td style="border:1px solid #cfd8e6;padding:8px;">6조원</td></tr></tbody></table>

<p>주가가 가장 낮은 F사가 시가총액은 가장 커요. 주가 순서(E &gt; D &gt; F)와 시가총액 순서(F &gt; D &gt; E)가 완전히 거꾸로예요.</p>

<p>이 순서를 직접 뒤집어 보는 경험이 시가총액을 이해하는 가장 빠른 길이었어요. 종이에 가상의 회사 두세 곳을 적고 곱해 보세요.</p>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;"><strong style="font-family:&#39;Nanum Myeongjo&#39;, serif;color:#163d7a;">⚠️ 자주 나는 계산 실수</strong><ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;"><li>주식 수 단위를 "주"가 아니라 "천 주"로 읽어서 1,000배 틀리는 경우가 있어요.</li><li>조회한 날짜가 서로 달라서 두 회사 비교가 안 맞는 경우가 있어요.</li><li>우선주 포함 여부를 확인하지 않고 두 자료를 섞어 쓰는 경우가 있어요.</li></ul></div>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 시가총액 순위가 바뀌면 투자할 때 알아야 하나요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">순위는 회사 크기 비교의 참고 자료일 뿐이에요. 순위만으로 앞으로의 주가나 매매 시점을 판단할 수는 없어요.</p></div>

<h2 id="sec-summary" style="scroll-margin-top:72px;color:#163d7a;font-family:'Nanum Myeongjo', serif;">한 줄 정리</h2>

<p>시가총액은 크기를 재는 자예요. 아래 다섯 줄이면 충분해요.</p>

<ul><li><strong>뜻</strong>: 상장된 주식의 시가를 더한 금액, 한 회사는 주가 × 상장주식 수예요.</li><li><strong>계산</strong>: 5만원 × 1,000만 주 = 5,000억원(가상).</li><li><strong>비교</strong>: 주가가 높다고 큰 회사가 아니에요.</li><li><strong>주식 수 변화</strong>: 액면분할은 시총 그대로, 증자·소각은 주식 수가 바뀌어요.</li><li><strong>확인</strong>: 날짜·보통주 기준·단위를 같이 봐요.</li></ul>

<div style="background:#f6f7fb;border-radius:10px;padding:14px 18px;margin:28px 0 0 0;"><strong style="font-size:16px;">📚 함께 보면 좋은 글</strong><ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;"><li><a href="https://sensitiveboss3.tistory.com/entry/stock-split-trading-halt" target="_blank" rel="noopener">액면분할 때 거래정지는 언제까지인가</a></li><li><a href="https://sensitiveboss3.tistory.com/entry/pbr-meaning-calculation" target="_blank" rel="noopener">PBR 뜻과 계산 방법</a></li><li><a href="https://sensitiveboss3.tistory.com/entry/per-meaning-calculation" target="_blank" rel="noopener">PER 뜻과 계산 방법</a></li></ul></div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">참고 출처:<ul style="margin:6px 0 0 0;padding-left:20px;"><li><a href="https://www.index.go.kr/unify/idx-info.do?idxCd=1079" target="_blank" rel="noopener">국가지표체계 - 시가총액(출처: 한국거래소)</a></li><li><a href="https://data.krx.co.kr/contents/MDC/EASY/main/MDCEASY002.jsp" target="_blank" rel="noopener">한국거래소 정보데이터시스템</a></li></ul>기준일: 2026년 12월 2일 확인. 본문 주가·주식 수·시가총액은 설명을 위한 가상 숫자예요.</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않아요. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있어요. 세율·수수료·한도는 변경될 수 있으므로 원출처에서 최신 내용을 확인하세요.</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "시가총액 뜻과 계산, 주가 × 주식 수로 보는 회사 크기",
  "description": "시가총액의 뜻과 계산, 주가가 높아도 시가총액이 작을 수 있는 이유, 액면분할·증자·우선주 기준을 가상 숫자로 정리했어요.",
  "author": {"@type": "Person", "name": "센시티브보스"},
  "publisher": {"@type": "Organization", "name": "센시티브보스"},
  "datePublished": "2026-12-02",
  "dateModified": "2026-12-02",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/market-cap-meaning-calculation-1.png",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://sensitiveboss3.tistory.com/entry/market-cap-meaning-calculation"}
}
</script>
