---
keyword: VI 발동
title: VI 발동 뜻과 기준, 동적 3%·6% 정적 10%
slug: vi-trigger-volatility-interruption
track: chart
theme: charcoal
skin: clean
thumb_style: clean
thumb_title: VI 발동|2분 단일가
thumb_note: 동적 3%·6% / 정적 10%
thumb_art: chart
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 1800 (PC 390 / 모바일 1410)
gate1_pass: true (2026-12-07 실측)
serp_check: |
  [2026-12-07] 상위는 증권사·거래소 용어 설명, 증권 정보 사이트, 개인 블로그의 'VI 발동 조건' 글. 기준 숫자는 많이 나오지만
  기준가 10,000원 같은 가상 숫자로 동적·정적 발동 가격을 직접 계산해 보여 주고, 2분 동안 주문이 어떻게 되는지 시간 순서로 푼 글은 드묾.
unique_asset: |
  (a) 직전 체결가·기준가 10,000원 가정의 발동 가격 계산(동적 3%·6%, 정적 10%), (b) 동적·정적 VI 비교표,
  (c) VI 발동 후 2분 단계 타임라인, (d) 서킷브레이커·사이드카와 범위 비교.
primary_source: |
  - 동적 VI 코스피200 ±3%, 일반·코스닥 ±6%, 정적 VI 모든 종목 ±10%, 발동 시 2분 단일가매매: 키움증권 도움말(변동성완화장치 발동종목현황), KB Think 일치
  - 장 마감 전 동적 기준 코스피200 ±2%, 일반 ±4%: KB Think·정보 사이트 일치(증권사 공식 확인은 못 해 본문에 '거래소 공지 확인' 표기)
  - 정적 VI 기준가(전일 종가 vs 직전 단일가), 애프터마켓·넥스트레이드 적용 방식은 자료마다 달라 본문에서 단정하지 않음
기준일: 2026-12-07
tags: VI 발동, 변동성완화장치, 동적 VI, 정적 VI, 2분 단일가, 단일가매매, 서킷브레이커, 사이드카
gate_pass: true
gate_pass_note: |
  게이트1 1,800 통과. 게이트2 가상 숫자 계산과 타임라인으로 정보이득. 게이트4 증권사 도움말 2곳 일치, 불일치 항목은 단정 안 함. 특정 종목·매매 시점 제시 없음.
self_check: |
  [2026-12-07] 차트 편(생활정보 2편 뒤). 스토리형(가상 A씨), 숫자형 도입, 질문 사다리 소제목 7개, 표 1개, FAQ 끝 4개, 번호 소제목 없음.
  매수·매도 권유·방향 예측 없음. 예시 가격·인물은 모두 가상.
refresh_due: 2027-06-07
refresh_reason: "한국거래소 VI 기준·애프터마켓 적용 규정 변경 여부 확인"
figure_plan: "3장(clean): 1 발동 기준 비교 카드 / 2 발동 후 4단계 / 3 기준 폭 막대 + 캐러셀 6장"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-07</p>

<p>VI가 걸리면 그 종목은 <span style="background-color:#fff3a3;padding:0 2px;">2분 동안 단일가매매로 바뀌어요.</span> 거래가 멈추는 게 아니라, 주문을 모았다가 한 번에 체결하는 방식으로 잠깐 바뀌는 거예요.</p>

<p>이 글에서는 동적 VI 3%·6%, 정적 VI 10%가 각각 무슨 뜻인지, 기준가가 10,000원이라면 몇 원에서 걸리는지 가상 숫자로 계산해 볼게요.</p>

<div class="ly-story" style="display:flex;gap:12px;align-items:center;background:#eef5ff;border-radius:12px;padding:12px 14px;margin:16px 0;"><div style="font-size:34px;">🧑‍💼</div><div><b>가상 인물 A씨(35세, 직장인)</b><br>점심시간에 호가창을 열었더니 보던 종목에 "VI 발동"이 떠 있어요. 가격도 안 움직이고, 뭘 해야 하는지도 몰라 당황했어요.</div></div>

<p style="font-size:14px;color:#555;">A씨는 이 글을 위해 만든 가상 인물이고, 아래 가격도 모두 설명용 숫자예요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/vi-trigger-volatility-interruption-1.png" alt="VI 발동 기준: 동적 VI 코스피200 ±3%, 동적 VI 일반·코스닥 ±6%, 정적 VI 모든 종목 ±10%"><figcaption>VI 발동 기준 한눈에 (자료: 키움증권 도움말·KB Think, 2026년 12월 확인)</figcaption></figure>

<p style="font-size:14px;color:#555;margin-bottom:4px;">이 글의 순서</p>
<ul style="margin-top:0;">
<li><a href="#sec-meaning">VI 발동이 뭔가요?</a></li>
<li><a href="#sec-types">동적 VI와 정적 VI는 뭐가 다른가요?</a></li>
<li><a href="#sec-price">내 종목은 몇 원에서 걸리나요?</a></li>
<li><a href="#sec-two-min">2분 동안 주문은 어떻게 되나요?</a></li>
<li><a href="#sec-fixprice">2분 뒤 가격은 어떻게 정해지나요?</a></li>
<li><a href="#sec-case">같은 3.5% 상승인데 왜 다르게 걸리나요?</a></li>
<li><a href="#sec-close">마감 직전에도 VI가 걸리나요?</a></li>
<li><a href="#sec-compare">서킷브레이커·사이드카와는 뭐가 다른가요?</a></li>
<li><a href="#sec-check">어디서 확인하나요?</a></li>
</ul>

<h2 id="sec-meaning" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">VI 발동이 뭔가요?</h2>

<p>VI 발동은 주가가 갑자기 크게 움직일 때 그 종목을 2분 동안 단일가매매로 바꿔서 가격을 진정시키는 장치가 작동하는 일이에요.</p>

<p>VI는 변동성완화장치(Volatility Interruption)의 줄임말이에요. 개별 종목 하나가 기준 폭 이상으로 튀면 자동으로 걸려요.</p>

<ul>
<li>걸리는 단위는 시장 전체가 아니라 <b>종목 하나</b>예요.</li>
<li>거래정지가 아니에요. 주문은 계속 넣을 수 있어요.</li>
<li>체결 방식만 2분 동안 "모아서 한 번에"로 바뀌어요.</li>
</ul>

<p>A씨가 본 "VI 발동" 표시는 그 종목에만 걸린 임시 조치였어요.</p>

<h2 id="sec-types" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">동적 VI와 정적 VI는 뭐가 다른가요?</h2>

<p>동적 VI는 바로 직전 체결가에서 얼마나 튀었는지를, 정적 VI는 기준가격에서 얼마나 벌어졌는지를 봐요.</p>

<p>동적 VI는 짧은 순간의 급한 움직임을 잡고, 정적 VI는 조금씩 쌓여서 크게 벌어진 움직임을 잡아요. 그래서 둘은 서로 보완하는 관계예요.</p>

<table style="border-collapse:collapse;width:100%;max-width:560px;margin:16px 0;font-size:15px;">
<thead><tr style="background:#eef5ff;color:#163d7a;"><th style="border:1px solid #ccd;padding:8px;">구분</th><th style="border:1px solid #ccd;padding:8px;">비교 대상</th><th style="border:1px solid #ccd;padding:8px;">발동 폭</th></tr></thead>
<tbody>
<tr><td style="border:1px solid #ccd;padding:8px;">동적 VI</td><td style="border:1px solid #ccd;padding:8px;">직전 체결가</td><td style="border:1px solid #ccd;padding:8px;">코스피200 ±3%<br>그 밖의 종목·코스닥 ±6%</td></tr>
<tr><td style="border:1px solid #ccd;padding:8px;">정적 VI</td><td style="border:1px solid #ccd;padding:8px;">기준가격</td><td style="border:1px solid #ccd;padding:8px;">모든 종목 ±10%</td></tr>
</tbody>
</table>

<p style="font-size:13px;color:#777;">2026년 12월 확인, 키움증권 도움말·KB Think 기준이에요. 정적 VI의 기준가격은 전일 종가라고 설명하는 곳도, 직전 단일가라고 설명하는 곳도 있어요. 정확한 정의는 한국거래소 공지를 보세요.</p>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;">
<b style="font-family:'Nanum Gothic', sans-serif;color:#163d7a;">💡 헷갈리면 이렇게 기억해요</b>
<ul style="margin:8px 0 0 0;">
<li>동적은 "방금 전보다" 얼마나 튀었나</li>
<li>정적은 "기준이 된 가격보다" 얼마나 벌어졌나</li>
</ul>
</div>

<h2 id="sec-price" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">내 종목은 몇 원에서 걸리나요?</h2>

<p>기준 가격이 10,000원이라고 가정하면 동적 6%는 10,600원과 9,400원, 정적 10%는 11,000원과 9,000원이에요.</p>

<p>직접 계산해 보면 어렵지 않아요. 기준 가격에 발동 폭을 곱해서 더하고 빼면 돼요. 아래는 계산 과정을 영수증처럼 적어 본 거예요.</p>

<div style="border:1px dashed #999;font-family:monospace;padding:12px 16px;max-width:420px;margin:16px auto;">
기준 가격 ………… 10,000원<br>
동적 3% ………… 10,300 / 9,700원<br>
동적 6% ………… 10,600 / 9,400원<br>
정적 10% ………… 11,000 / 9,000원<br>
(모두 설명용 가정)
</div>

<p>실제 호가는 종목마다 가격 단위가 달라서, 발동 가격이 딱 떨어지지 않을 수 있어요.</p>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/vi-trigger-volatility-interruption-3.png" alt="VI 발동 기준 폭 비교: 마감 전 코스피200 2%, 동적 코스피200 3%, 마감 전 일반 4%, 동적 일반·코스닥 6%, 정적 10%"><figcaption>기준 폭이 작을수록 더 쉽게 걸려요 (자료: 키움증권 도움말·KB Think)</figcaption></figure>

<h2 id="sec-two-min" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">VI가 걸린 2분 동안 주문은 어떻게 되나요?</h2>

<p>2분 동안은 주문을 받기만 하고, 2분이 끝나면 모인 주문을 하나의 가격으로 한꺼번에 체결해요.</p>

<p>A씨의 화면에서 일어난 일을 시간 순서로 적어 볼게요.</p>

<div style="border-left:3px solid #1f6feb;padding-left:14px;margin:16px 0;">
<p><b>0분</b> 가격이 기준 폭을 넘어서 VI가 발동해요.</p>
<p><b>0~2분</b> 매수·매도 주문은 계속 접수되지만 바로 체결되지 않아요.</p>
<p><b>2분</b> 모인 주문이 한 번에 체결되고 가격이 정해져요.</p>
<p><b>이후</b> 다시 평소처럼 연속해서 거래돼요.</p>
</div>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/vi-trigger-volatility-interruption-2.png" alt="VI가 걸리면: 기준 폭 초과, 2분 단일가매매 시작, 주문을 모아 한 번에 체결, 정상 거래 재개의 4단계"><figcaption>VI 발동 후 4단계 (자료: 키움증권 도움말·KB Think)</figcaption></figure>

<p>2분 뒤에 체결되는 가격은 그때 모인 주문으로 정해져요. 발동 순간의 가격과 같다는 보장은 없어요.</p>

<h2 id="sec-fixprice" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">2분 뒤에 체결되는 가격은 어떻게 정해지나요?</h2>

<p>모인 주문 중에서 가장 많은 수량이 체결되는 가격 하나로 정해지는 게 기본 원리예요.</p>

<p>A씨가 본 종목에 아래 주문이 모였다고 가정해 볼게요. 숫자는 이해를 돕기 위해 단순하게 만든 가상 예시예요.</p>

<div style="border:1px dashed #999;font-family:monospace;padding:12px 16px;max-width:420px;margin:16px auto;">
매수 10,500원 ……… 100주<br>
매수 10,400원 ……… 200주<br>
매도 10,400원 ……… 150주<br>
매도 10,500원 ……… 100주<br>
――――――――――――――<br>
10,400원 → 체결 150주<br>
10,500원 → 체결 100주<br>
⇒ 10,400원에 150주
</div>

<ul>
<li>10,400원이면 사려는 300주 중 팔려는 150주가 만나요.</li>
<li>10,500원이면 사려는 100주만 남아서 100주가 만나요.</li>
<li>더 많이 만나는 10,400원이 단일가가 돼요.</li>
</ul>

<p>실제 규칙에는 우선순위와 호가 단위 같은 세부 조건이 더 있어요. 주문 순서가 궁금하다면 아래 관련 글에서 자세히 다뤘어요.</p>

<h2 id="sec-case" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">같은 3.5% 상승인데 어떤 종목은 걸리고 어떤 종목은 안 걸리나요?</h2>

<p>동적 VI는 종목 종류에 따라 기준이 달라서, 같은 3.5%여도 코스피200 종목만 걸릴 수 있어요.</p>

<p>직전 체결가가 10,000원이던 두 종목이 모두 10,350원이 됐다고 가정해 볼게요. 10,350 ÷ 10,000 = 1.035라서 3.5% 오른 거예요.</p>

<ul>
<li>코스피200 종목: 3%(10,300원)를 넘었으니 동적 VI 조건에 해당해요.</li>
<li>그 밖의 종목·코스닥: 6%(10,600원)에 못 미쳐서 걸리지 않아요.</li>
<li>두 종목 모두 정적 10%(11,000원)에는 한참 못 미쳐요.</li>
</ul>

<p>그래서 옆 종목은 멈췄는데 내 종목은 안 멈추는 일이 생겨요. 이상한 게 아니라 기준이 달라서예요.</p>

<h2 id="sec-close" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">마감 10분 전에 갑자기 거래가 묶였는데, 그것도 VI인가요?</h2>

<p>장 마감 직전 단일가 구간(15:20~15:30)에는 발동 폭이 더 좁아진다고 안내하는 자료가 있어요.</p>

<p>이 자료들은 동적 VI가 코스피200은 ±2%, 일반 종목은 ±4%로 낮아진다고 설명해요. 다만 시간대별 적용 방식은 자료마다 표현이 달라요.</p>

<ul>
<li>정규 거래 시간: 코스피200 3%, 일반·코스닥 6%</li>
<li>마감 전 구간: 코스피200 2%, 일반 4% (자료 기준)</li>
<li>애프터마켓·넥스트레이드 적용 방식: 자료마다 달라서 거래소 공지 확인이 필요해요</li>
</ul>

<p>묶인 이유가 VI인지 확실하지 않다면 증권사 앱의 종목 상태 표시를 먼저 보세요.</p>

<h2 id="sec-compare" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">서킷브레이커·사이드카와는 뭐가 다른가요?</h2>

<p>VI는 종목 하나에 걸리고, 서킷브레이커와 사이드카는 시장 전체에 걸려요.</p>

<ul>
<li><b>VI</b>: 개별 종목의 급한 가격 변동을 2분 동안 식혀요.</li>
<li><b>사이드카</b>: 선물 가격이 크게 움직일 때 프로그램 매매를 잠시 멈추게 해요. 자세한 조건은 <a href="https://sensitiveboss3.tistory.com/entry/stock-sidecar-trigger-condition">사이드카 발동 조건</a> 글에서 정리했어요.</li>
<li><b>서킷브레이커</b>: 시장 지수가 크게 떨어질 때 거래를 일시 중단해요. 단계별 기준은 <a href="https://sensitiveboss3.tistory.com/entry/circuit-breaker-trigger-levels">서킷브레이커 발동 기준</a> 글에 있어요.</li>
</ul>

<p>한 종목에 VI가 걸렸다고 시장 전체가 이상하다는 뜻은 아니에요.</p>

<h2 id="sec-check" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">VI가 걸린 종목은 어디서 확인하나요?</h2>

<p>증권사 앱·HTS의 종목 화면과 "VI 발동종목현황" 같은 메뉴, 그리고 한국거래소 공지에서 확인해요.</p>

<ul>
<li>증권사 HTS에는 발동 종목을 모아 보여 주는 화면이 있어요(키움증권은 "변동성완화장치 발동종목현황").</li>
<li>앱은 종목 상세 화면에 상태가 표시돼요. 메뉴 이름은 증권사마다 달라요.</li>
<li>기준 숫자가 바뀌었는지는 한국거래소 공지로 확인해요.</li>
</ul>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;">
<b style="font-family:'Nanum Gothic', sans-serif;color:#163d7a;">📝 A씨가 배운 점</b>
<ul style="margin:8px 0 0 0;">
<li>VI는 거래정지가 아니라 2분짜리 단일가매매예요.</li>
<li>VI 표시는 앞으로 오를지 내릴지를 알려 주는 신호가 아니에요.</li>
<li>기준 숫자는 바뀔 수 있어서 거래소 공지로 다시 확인해요.</li>
</ul>
</div>

<h2 id="sec-next" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">이 글 다음에는 뭘 하면 되나요?</h2>

<p>아래 세 가지만 해 보면 VI 표시가 떠도 당황하지 않아요.</p>

<ol>
<li>쓰는 증권사 앱에서 VI 발동 표시가 어디에 나오는지 찾아 두기</li>
<li>관심 종목의 직전 체결가에 3%·6%를 곱해 발동 가격 계산해 보기</li>
<li>2분 단일가가 어떻게 체결되는지 알고 싶다면 <a href="https://sensitiveboss3.tistory.com/entry/call-auction-order-priority">동시호가 주문 순서</a> 글 읽어 보기</li>
</ol>

<h2 id="sec-faq" style="color:#163d7a;font-family:'Nanum Gothic', sans-serif;">자주 묻는 질문</h2>

<p>VI를 처음 접하는 분이 가장 많이 묻는 네 가지를 골랐어요.</p>

<details style="margin:8px 0;"><summary><b>VI가 걸리면 주문이 취소되나요?</b></summary><p>아니에요. 주문은 계속 접수되고, 2분 뒤 단일가매매에서 체결돼요.</p></details>
<details style="margin:8px 0;"><summary><b>VI는 하루에 한 번만 걸리나요?</b></summary><p>한 번으로 정해져 있지 않아요. 같은 종목이 기준 폭을 다시 넘으면 다시 걸릴 수 있다고 안내하는 자료가 많아요. 정확한 횟수 규정은 한국거래소 공지를 보세요.</p></details>
<details style="margin:8px 0;"><summary><b>VI가 걸리면 주가가 오르나요, 내리나요?</b></summary><p>알 수 없어요. VI는 가격이 빠르게 움직였다는 사실만 알려 주고, 방향을 알려 주지 않아요.</p></details>
<details style="margin:8px 0;"><summary><b>모든 종목에 같은 기준이 적용되나요?</b></summary><p>동적 VI는 코스피200과 그 밖의 종목·코스닥의 기준이 달라요. 정적 VI는 모든 종목에 ±10%로 같아요.</p></details>

<p><span style="background-color:#fff3a3;padding:0 2px;">함께 보면 좋은 글</span>이에요. 시장 전체에 걸리는 장치와 주문이 체결되는 순서가 궁금하다면 아래 글을 열어 보세요.</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:14px 0;">
<a href="https://sensitiveboss3.tistory.com/entry/stock-sidecar-trigger-condition" style="border:1px solid #1f6feb;border-radius:10px;padding:12px;text-decoration:none;color:#163d7a;">사이드카 발동 조건<br><span style="font-size:13px;color:#666;">선물 급변 때 프로그램 매매 정지</span></a>
<a href="https://sensitiveboss3.tistory.com/entry/circuit-breaker-trigger-levels" style="border:1px solid #1f6feb;border-radius:10px;padding:12px;text-decoration:none;color:#163d7a;">서킷브레이커 발동 기준<br><span style="font-size:13px;color:#666;">급락할 때 시장 장치</span></a>
<a href="https://sensitiveboss3.tistory.com/entry/call-auction-order-priority" style="border:1px solid #1f6feb;border-radius:10px;padding:12px;text-decoration:none;color:#163d7a;">동시호가 주문 순서<br><span style="font-size:13px;color:#666;">단일가가 정해지는 방식</span></a>
</div>

<p style="font-size:13px;color:#888;margin-top:24px;">출처: 키움증권 도움말 「변동성완화장치 발동종목현황」(download.kiwoom.com/flash_help_new/0193.htm), KB Think 「주식 VI 발동 뜻」(kbthink.com/stock/vi.html), 한국거래소 공지(2026년 12월 기준).</p>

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
  "headline": "VI 발동 뜻과 기준, 동적 3%·6% 정적 10%",
  "description": "VI 발동 뜻, 동적 VI 3%·6%와 정적 VI 10% 기준, 기준가 10,000원 가정의 발동 가격 계산, 2분 단일가매매 흐름을 가상 숫자로 정리했어요.",
  "author": {
    "@type": "Person",
    "name": "센시티브보스"
  },
  "publisher": {
    "@type": "Organization",
    "name": "센시티브보스"
  },
  "datePublished": "2026-12-07",
  "dateModified": "2026-12-07",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/vi-trigger-volatility-interruption-1.png",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://sensitiveboss3.tistory.com/entry/vi-trigger-volatility-interruption"
  }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "VI가 걸리면 주문이 취소되나요", "acceptedAnswer": {"@type": "Answer", "text": "아니에요. 주문은 계속 접수되고, 2분 뒤 단일가매매에서 체결돼요."}},
    {"@type": "Question", "name": "VI는 하루에 한 번만 걸리나요", "acceptedAnswer": {"@type": "Answer", "text": "한 번으로 정해져 있지 않아요. 같은 종목이 기준 폭을 다시 넘으면 다시 걸릴 수 있다고 안내하는 자료가 많아요. 정확한 횟수 규정은 한국거래소 공지를 보세요."}},
    {"@type": "Question", "name": "VI가 걸리면 주가가 오르나요, 내리나요", "acceptedAnswer": {"@type": "Answer", "text": "알 수 없어요. VI는 가격이 빠르게 움직였다는 사실만 알려 주고, 방향을 알려 주지 않아요."}},
    {"@type": "Question", "name": "모든 종목에 같은 기준이 적용되나요", "acceptedAnswer": {"@type": "Answer", "text": "동적 VI는 코스피200과 그 밖의 종목·코스닥의 기준이 달라요. 정적 VI는 모든 종목에 ±10%로 같아요."}}
  ]
}
</script>
