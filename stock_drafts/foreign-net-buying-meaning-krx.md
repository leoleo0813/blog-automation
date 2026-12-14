---
keyword: 외국인 순매수
title: 외국인 순매수 뜻과 보는 법, 매수에서 매도를 뺀 값과 장중 잠정치가 18시에 바뀌는 이유
slug: foreign-net-buying-meaning-krx
track: chart
theme: plum
skin: editorial
thumb_style: pop
thumb_title: 외국인 순매수|뜻과 보는 법
thumb_note: 매수−매도, 잠정치 주의
thumb_date: 26일
thumb_art: chart
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 620 (PC 210 / 모바일 410)
gate1_pass: true (2026-12-14 실측)
serp_check: |
  [2026-12-14] 상위는 증권사 용어 설명·언론 수급 기사·네이버 금융 화면. 정의는 흔하지만, 가정 3일치 영수증 계산과 장중 잠정치·확정치 차이, 장내 vs 장내+장외 집계 범위를 한 번에 풀어 주는 글은 드묾.
unique_asset: |
  (a) 3일 매수·매도 영수증 계산(+30 −20 +40 = +50억), (b) 장중→15:30→18시 갱신 흐름, (c) 장내 vs 장내+장외 집계 비교, (d) 같은 순매수여도 해석이 갈리는 3가지 조건 표.
primary_source: |
  - 순매수대금 = 매수대금 − 매도대금: 키움증권 투자자별매매 도움말, 한국거래소 정보데이터시스템(매도·매수·순매수 구분) 일치.
  - 장중 수치는 잠정(추정)치, 장 마감 뒤 18시경 거래소 정식 데이터로 갱신: 미래에셋증권·삼성증권 도움말 일치.
  - 거래소 기준 외국인은 장내거래만, 외국인 매매한도 시스템 기준은 장내+장외: 키움증권 도움말 2건.
  - 예시 수치는 가정값. 현재 수급 수치와 방향 예측은 쓰지 않음.
기준일: 2026-12-14 (WebSearch 확인일)
tags: 외국인 순매수, 외국인 순매도, 투자자별 매매동향, 순매수 뜻, 외국인 수급, 기관 순매수, 잠정치
gate_pass: true
gate_pass_note: |
  게이트1 620 통과. 게이트2 영수증 계산·집계 범위 비교로 정보이득. 게이트4 거래소·증권사 도움말 일치(1차는 KRX 정보데이터시스템 안내).
self_check: |
  [2026-12-14] 차트 편(생활정보 2편 뒤). plum 테마, editorial 스킨 그림 3장. 방향 예측·종목 언급 없음. 강조는 span.
refresh_due: 2027-06-14
refresh_reason: "거래소 투자자 분류·집계 시각 변경 여부 확인"
figure_plan: "3장(editorial·plum): 1 가정 매수·매도·순매수 막대 / 2 하루 세 번 갱신 흐름 / 3 장내 vs 장내+장외 비교"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-14</p>

<p>외국인 순매수는 <span style="background-color:#fff1a8;padding:0 2px;">외국인이 하루 동안 산 금액에서 판 금액을 뺀 값</span>이에요. 뉴스에서 "외국인 3일 연속 순매수"라고 하는 말이 이 숫자예요.</p>

<p>궁금한 건 보통 두 가지일 거예요. 이 숫자가 어떻게 나오는지, 그리고 장중에 본 숫자가 저녁에 달라지는 이유가 뭔지요. 아래에서 가상의 3일치 계산으로 직접 풀어 볼게요.</p>

<img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/thumbnails/foreign-net-buying-meaning-krx.png" alt="외국인 순매수 뜻과 보는 법 썸네일" style="max-width:100%;height:auto;">

<div class="ly-story" style="display:flex;gap:12px;align-items:center;background:#ecf8f1;border-radius:12px;padding:12px 14px;margin:16px 0;"><div style="font-size:34px;">🧑‍💼</div><div><b>가상 인물 A씨(35세, 직장인)</b><br>퇴근길 뉴스에서 "외국인 순매수"를 들었는데, 낮에 본 숫자와 저녁 숫자가 달라 헷갈려요. (실제 인물이 아니라 설명을 위한 가상 인물이에요)</div></div>

<div style="border:2px dashed #1e8a5a;background:#ecf8f1;padding:12px 16px;margin:16px 0;">
  <strong style="color:#145c3c;font-family:'Nanum Gothic', sans-serif;">📌 먼저 용어 정리</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;">
    <li><b>순매수:</b> 매수 금액 − 매도 금액이 플러스일 때.</li>
    <li><b>순매도:</b> 같은 계산이 마이너스일 때.</li>
    <li><b>잠정치:</b> 장중에 임시로 집계한 추정 숫자.</li>
    <li><b>투자자별 매매동향:</b> 개인·외국인·기관이 각각 사고판 금액을 모은 통계.</li>
  </ul>
</div>

<p>목차</p>
<ol style="line-height:1.9;">
  <li><a href="#sec-def" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">외국인 순매수는 정확히 무슨 뜻인가요?</a></li>
  <li><a href="#sec-story" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">3일치 계산</a></li>
  <li><a href="#sec-time" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">낮에 본 숫자가 저녁에 바뀌는 이유가 뭔가요?</a></li>
  <li><a href="#sec-scope" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">같은 외국인인데 화면마다 숫자가 다른 이유는요?</a></li>
  <li><a href="#sec-who" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">외국인·기관·개인은 어떻게 나뉘나요?</a></li>
  <li><a href="#sec-read" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">순매수가 크면 어떻게 읽어야 하나요?</a></li>
  <li><a href="#sec-end" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">그래서 오늘 이 숫자를 어떻게 확인하면 되나요?</a></li>
</ol>

<h2 id="sec-def" style="scroll-margin-top:72px;color:#145c3c;font-family:'Nanum Gothic', sans-serif;border-left:6px solid #1e8a5a;padding-left:12px;margin-top:36px;">외국인 순매수는 정확히 무슨 뜻인가요?</h2>

<p><span style="background-color:#fff1a8;padding:0 2px;">순매수대금은 매수대금에서 매도대금을 뺀 값이에요.</span> 증권사 도움말과 한국거래소 정보데이터시스템 모두 투자자별로 매도·매수·순매수를 나누어 보여 줘요.</p>

<p>여기서 외국인은 외국 국적 개인뿐 아니라 해외 기관투자자까지 묶은 분류예요. 기관은 금융투자·보험·투신·사모·은행·기타금융·연기금·국가/지자체의 합계로 따로 집계돼요.</p>

<p>매수와 매도를 따로 봐야 하는 이유도 있어요. 순매수 +30억은 "30억을 더 샀다"는 뜻이지, 30억만 거래했다는 뜻이 아니에요. 매수 1,200억·매도 900억이어도 순매수는 똑같이 +300억이에요.</p>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/foreign-net-buying-meaning-krx-1.png" alt="가정 예시: 매수대금 1,200억에서 매도대금 900억을 빼면 순매수 300억" style="max-width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">가정 예시이며 실제 거래 금액이 아니에요.</figcaption></figure>

<h2 id="sec-story" style="scroll-margin-top:72px;color:#145c3c;font-family:'Nanum Gothic', sans-serif;border-left:6px solid #1e8a5a;padding-left:12px;margin-top:36px;">3일치 계산</h2>

<p>A씨가 어떤 가상의 종목에서 외국인 3일치 수급을 계산해 본다고 해 볼게요. <span style="background-color:#fff1a8;padding:0 2px;">매수에서 매도를 뺀 값을 날마다 더하면 3일 누적 순매수가 나와요.</span></p>

<div style="border-left:3px solid #1e8a5a;padding-left:14px;margin:16px 0;">
  <p><b>월요일</b> 매수 120억, 매도 90억이라 순매수 +30억이에요.</p>
  <p><b>화요일</b> 매수 80억, 매도 100억이라 순매도 −20억이에요.</p>
  <p><b>수요일</b> 매수 150억, 매도 110억이라 순매수 +40억이에요.</p>
</div>

<div style="border:1px dashed #999;font-family:monospace;padding:12px 16px;max-width:420px;margin:16px auto;">월 +120 −90 ……… +30억<br>화 +80 −100 ……… −20억<br>수 +150 −110 ……… +40억<br>----------------------<br>3일 누적 ……… +50억</div>

<p>3일 중 하루는 순매도였는데도 누적은 +50억이에요. 그래서 "3일 연속 순매수"라는 말은 날마다 플러스였을 때만 쓰는 표현이에요.</p>

<p>이 표는 계산을 보여 주려는 가정값이에요. 실제 종목의 수급과는 아무 관계가 없어요.</p>

<p>같은 3일이라도 기준이 달라지면 결과가 달라져요. 이번에는 매수·매도 금액은 그대로 두고 화요일 매도만 100억에서 60억으로 바꿔 볼게요.</p>

<ul style="line-height:1.9;">
  <li><b>바꾸기 전:</b> +30억, −20억, +40억이라 3일 누적은 +50억이에요.</li>
  <li><b>바꾼 뒤:</b> 화요일이 80 − 60 = +20억이 되어 +30억, +20억, +40억이라 누적은 +90억이에요.</li>
  <li><b>달라진 것:</b> 하루 매도 40억 차이가 누적에는 그대로 40억 차이로 나타나요.</li>
</ul>

<p>이렇게 직접 더하고 빼 보면 뉴스 속 "누적 순매수"가 어떤 날의 합인지 따져 보게 돼요. 기간이 3일인지 일주일인지에 따라 같은 숫자가 다른 이야기가 되기 때문이에요.</p>

<h2 id="sec-time" style="scroll-margin-top:72px;color:#145c3c;font-family:'Nanum Gothic', sans-serif;border-left:6px solid #1e8a5a;padding-left:12px;margin-top:36px;">낮에 본 숫자가 저녁에 바뀌는 이유가 뭔가요?</h2>

<p><span style="background-color:#fff1a8;padding:0 2px;">장중 수치는 거래소 상주회원사를 기준으로 한 잠정(추정)치라서 장이 끝난 뒤 바뀔 수 있어요.</span> 미래에셋증권 도움말은 당일 장중 데이터를 추정치로 설명하고, 오후 6시경 거래소 정식 데이터로 갱신된다고 안내해요.</p>

<p>삼성증권 도움말도 당일 정보를 장 종료 뒤 15시와 18시경에 제공한다고 적고 있어요. 증권사마다 갱신 시각이 조금 다를 수 있으니 이용하는 앱의 안내에서 갱신 시각을 찾아보면 돼요.</p>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/foreign-net-buying-meaning-krx-2.png" alt="외국인 수치 갱신 흐름: 장중 잠정치, 15시 30분 마감, 18시경 정식 데이터" style="max-width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">증권사 도움말 기준 흐름이에요. 갱신 시각은 서비스마다 달라요.</figcaption></figure>

<div style="border:2px dashed #1e8a5a;background:#ecf8f1;padding:12px 16px;margin:16px 0;">
  <strong style="color:#145c3c;font-family:'Nanum Gothic', sans-serif;">💡 A씨가 배운 점</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;">
    <li>낮에 본 숫자는 임시값이라 저녁에 달라져도 이상한 일이 아니에요.</li>
    <li>기록하거나 인용할 때는 저녁 확정 뒤 숫자를 쓰는 편이 맞아요.</li>
    <li>화면에 "잠정"이나 "추정"이라는 표시가 있는지 먼저 찾아봐요.</li>
  </ul>
</div>

<h2 id="sec-scope" style="scroll-margin-top:72px;color:#145c3c;font-family:'Nanum Gothic', sans-serif;border-left:6px solid #1e8a5a;padding-left:12px;margin-top:36px;">같은 외국인인데 화면마다 숫자가 다른 이유는요?</h2>

<p><span style="background-color:#fff1a8;padding:0 2px;">집계 범위가 달라서 그래요.</span> 키움증권 도움말은 거래소 기준 자료와 외국인 매매한도 시스템 기준 자료를 나누어 설명해요.</p>

<table style="width:100%;border-collapse:collapse;margin:16px 0;">
  <thead>
    <tr style="background:#1e8a5a;color:#fff;"><th style="border:1px solid #ddd;padding:8px;">구분</th><th style="border:1px solid #ddd;padding:8px;">거래소 기준</th><th style="border:1px solid #ddd;padding:8px;">외국인 매매한도 시스템 기준</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #ddd;padding:8px;">집계 대상</td><td style="border:1px solid #ddd;padding:8px;">장내거래</td><td style="border:1px solid #ddd;padding:8px;">장내 + 장외거래</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">방식</td><td style="border:1px solid #ddd;padding:8px;">외국인 계좌의 장내 거래만 집계</td><td style="border:1px solid #ddd;padding:8px;">장외까지 포함</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">쓰임</td><td style="border:1px solid #ddd;padding:8px;">시장 수급 통계</td><td style="border:1px solid #ddd;padding:8px;">보유 한도 확인</td></tr>
  </tbody>
</table>

<figure style="margin:24px 0;"><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/foreign-net-buying-meaning-krx-3.png" alt="외국인 집계 범위 비교: 거래소 기준은 장내만, 한도시스템 기준은 장내와 장외 포함" style="max-width:100%;height:auto;"><figcaption style="font-size:13px;color:#888;">자료: 키움증권 도움말</figcaption></figure>

<p>한국거래소 정보데이터시스템 같은 거래소 통계와 증권사 화면의 숫자가 조금 다르면, 먼저 금액 기준인지 수량 기준인지, 장내만인지부터 확인하세요.</p>


<h2 id="sec-who" style="scroll-margin-top:72px;color:#145c3c;font-family:'Nanum Gothic', sans-serif;border-left:6px solid #1e8a5a;padding-left:12px;margin-top:36px;">외국인·기관·개인은 어떻게 나뉘나요?</h2>

<p><span style="background-color:#fff1a8;padding:0 2px;">투자자별 매매동향은 개인·외국인·기관계로 나누어 매수·매도·순매수를 보여 줘요.</span> 기관계 안에는 금융투자, 보험, 투신, 사모, 은행, 기타금융, 연기금, 국가/지자체가 들어 있어요.</p>

<p>한 번의 거래에는 사는 쪽과 파는 쪽이 항상 있어요. 그래서 개인·외국인·기관의 순매수를 모두 더하면 이론상 0에 가까워져요.</p>

<ul style="line-height:1.9;">
  <li><b>외국인이 순매수면:</b> 나머지 투자자 합계는 순매도 쪽이에요.</li>
  <li><b>개인이 순매도면:</b> 외국인이나 기관 중 누군가가 순매수한 거예요.</li>
  <li><b>현물과 파생:</b> 시장에 따라 투자자 분류 요건이 달라서 같은 이름이어도 숫자를 섞어 보면 안 돼요.</li>
</ul>

<p>A씨는 이 부분에서 "외국인이 샀다는 게 곧 좋은 소식인가?" 하고 물었어요. 답은 그렇지 않다는 거예요. 수급은 누가 얼마나 거래했는지 보여 줄 뿐, 그 거래가 옳았는지는 말해 주지 않아요.</p>

<h2 id="sec-read" style="scroll-margin-top:72px;color:#145c3c;font-family:'Nanum Gothic', sans-serif;border-left:6px solid #1e8a5a;padding-left:12px;margin-top:36px;">순매수가 크면 어떻게 읽어야 하나요?</h2>

<p><span style="background-color:#fff1a8;padding:0 2px;">순매수는 이미 끝난 거래의 합계라서 내일의 방향을 알려 주지 않아요.</span> 같은 +50억이라도 조건에 따라 의미가 달라져요.</p>

<ul style="line-height:1.9;">
  <li><b>거래대금이 큰 날:</b> 순매수 50억은 전체 거래에서 차지하는 비중이 작을 수 있어요.</li>
  <li><b>거래대금이 작은 날:</b> 같은 50억이 그날 거래의 큰 부분일 수 있어요.</li>
  <li><b>기관·개인과 같이 볼 때:</b> 외국인이 산 만큼 다른 투자자가 판 것이라 셋을 함께 봐야 균형이 보여요.</li>
</ul>

<p>A씨처럼 저녁 숫자를 기준으로 삼으면 다음 날 아침 뉴스와 비교하기도 쉬워요. 뉴스는 보통 마감 뒤 집계를 인용하기 때문이에요.</p>

<p>그래서 숫자 하나만 보지 말고 거래량이나 <a href="https://sensitiveboss3.tistory.com/entry/vwap-calculation" target="_blank" rel="noopener">VWAP 계산법</a>처럼 하루 거래가 어느 가격에 몰렸는지 보는 글과 함께 읽으면 좋아요.</p>

<p>공매도와 같이 수급 용어로 묶이는 개념은 <a href="https://sensitiveboss3.tistory.com/entry/short-selling-overheated-stock" target="_blank" rel="noopener">공매도 과열종목 지정 기준</a>에서 따로 정리해 두었어요. 이 글은 어떤 종목이나 방향도 권하지 않아요.</p>

<h2 id="sec-end" style="scroll-margin-top:72px;color:#145c3c;font-family:'Nanum Gothic', sans-serif;border-left:6px solid #1e8a5a;padding-left:12px;margin-top:36px;">그래서 오늘 이 숫자를 어떻게 확인하면 되나요?</h2>

<p><span style="background-color:#fff1a8;padding:0 2px;">투자자별 매매동향 화면에서 외국인 행의 순매수 칸을 보고, 장중이면 잠정치임을 기억하면 돼요.</span> 순서는 아래와 같아요.</p>

<ol style="line-height:1.9;">
  <li>한국거래소 정보데이터시스템이나 증권사 앱의 투자자별 매매 화면을 열어요.</li>
  <li>금액 기준인지 수량 기준인지, 장내만인지 화면 안내를 읽어요.</li>
  <li>장 마감 직후 숫자는 18시 이후에 한 번 더 봐요.</li>
</ol>

<table style="width:100%;border-collapse:collapse;margin:16px 0;">
  <thead>
    <tr style="background:#1e8a5a;color:#fff;"><th style="border:1px solid #ddd;padding:8px;">항목</th><th style="border:1px solid #ddd;padding:8px;">정리</th></tr>
  </thead>
  <tbody>
    <tr><td style="border:1px solid #ddd;padding:8px;">계산</td><td style="border:1px solid #ddd;padding:8px;">매수대금 − 매도대금</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">장중 수치</td><td style="border:1px solid #ddd;padding:8px;">잠정(추정)치</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">정식 데이터</td><td style="border:1px solid #ddd;padding:8px;">장 마감 뒤 18시경 갱신(증권사 안내)</td></tr>
    <tr><td style="border:1px solid #ddd;padding:8px;">집계 범위</td><td style="border:1px solid #ddd;padding:8px;">거래소 기준은 장내, 한도시스템은 장내+장외</td></tr>
  </tbody>
</table>


<div style="border:2px dashed #1e8a5a;background:#ecf8f1;padding:12px 16px;margin:16px 0;">
  <strong style="color:#145c3c;font-family:'Nanum Gothic', sans-serif;">⚠️ 이런 오해가 많아요</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;">
    <li><b>"순매수 = 거래한 금액"이라고 생각하기:</b> 순매수는 산 금액과 판 금액의 차이일 뿐이에요.</li>
    <li><b>장중 숫자를 그대로 인용하기:</b> 잠정치는 저녁에 바뀔 수 있어요.</li>
    <li><b>금액과 수량 섞어 비교하기:</b> 화면 단위가 억 원인지 천 주인지 먼저 읽어요.</li>
    <li><b>한 날의 숫자로 흐름 단정하기:</b> 3일 누적이나 한 달 누적처럼 기간을 정해 놓고 봐야 해요.</li>
  </ul>
</div>

<p>A씨는 마지막으로 "내가 보는 앱의 숫자가 틀린 건 아니었네요"라고 정리했어요. 이어서 자주 나오는 질문 4개를 정리해 둘게요.</p>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">외국인 순매수가 뭔가요</summary>
  <p style="margin:10px 0 0 0;">외국인 순매수는 외국인이 하루 동안 산 금액에서 판 금액을 뺀 값이에요. 플러스면 순매수, 마이너스면 순매도라고 불러요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">외국인 순매수가 많으면 주가가 오르나요</summary>
  <p style="margin:10px 0 0 0;">그렇게 단정할 수 없어요. 순매수는 이미 일어난 거래를 합한 결과라서 내일의 방향을 알려 주지 않아요. 가격·거래량과 함께 하루의 수급 요약으로만 참고하세요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">장중에 본 숫자와 저녁 숫자가 왜 다른가요</summary>
  <p style="margin:10px 0 0 0;">장중 수치는 거래소 상주회원사를 기준으로 한 잠정(추정)치예요. 증권사 도움말에 따르면 장 마감 뒤 18시경 거래소 정식 데이터로 갱신돼요.</p>
</details>

<details style="border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:10px 0;">
  <summary style="font-weight:bold;cursor:pointer;">외국인 순매수는 어디서 확인하나요</summary>
  <p style="margin:10px 0 0 0;">한국거래소 정보데이터시스템의 투자자별 매매동향 메뉴나 이용하는 증권사 앱의 투자자별 매매 화면에서 볼 수 있어요. 화면마다 금액 기준인지 수량 기준인지 먼저 살펴보는 게 좋아요.</p>
</details>

<div style="background:#f6f7fb;border-radius:10px;padding:14px 18px;margin:28px 0 0 0;">
  <strong style="font-size:16px;">📚 함께 보면 좋은 글</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;"><li><a href="https://sensitiveboss3.tistory.com/entry/moving-average-5-20-day-cross" target="_blank" rel="noopener">이동평균선 5일·20일 교차 계산법</a></li><li><a href="https://sensitiveboss3.tistory.com/entry/vwap-calculation" target="_blank" rel="noopener">VWAP 뜻과 계산법, 거래량가중평균가격 직접 구하기</a></li><li><a href="https://sensitiveboss3.tistory.com/entry/short-selling-overheated-stock" target="_blank" rel="noopener">공매도 과열종목 지정 기준</a></li></ul>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처 (순매수 집계는 거래소 통계와 증권사 도움말을 함께 확인했어요):
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://data.krx.co.kr/contents/MDC/MAIN/main.jspx" target="_blank" rel="noopener">한국거래소 정보데이터시스템</a></li>
    <li><a href="https://download.kiwoom.com/flash_help_new/0795.htm" target="_blank" rel="noopener">키움증권 도움말: 투자자별매매</a></li>
    <li><a href="https://securities.miraeasset.com/kairos/0266.htm" target="_blank" rel="noopener">미래에셋증권 도움말: 외국인/기관 장중매매현황 추정</a></li>
    <li><a href="https://www.samsungpop.com/contents/poptrading/help/0350.html" target="_blank" rel="noopener">삼성증권 도움말: 주식투자자일자</a></li>
  </ul>
  기준일: 2026년 12월 14일. 예시는 계산을 보여 주기 위한 가정 데이터예요.
</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">
이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않습니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다.
예시는 계산을 보여 주기 위한 가정값이며, 집계 기준과 갱신 시각은 서비스마다 다를 수 있으므로 반드시 이용하는 서비스의 도움말에서 확인하시기 바랍니다.
</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "외국인 순매수 뜻과 보는 법, 매수에서 매도를 뺀 값과 장중 잠정치가 18시에 바뀌는 이유",
  "description": "외국인 순매수의 뜻과 매수 금액에서 매도 금액을 빼는 계산을 가정 3일치로 해 보고, 장중 잠정치가 18시경 정식 데이터로 바뀌는 이유와 집계 범위 차이를 정리했어요.",
  "author": {"@type": "Person", "name": "센시티브보스"},
  "publisher": {"@type": "Organization", "name": "센시티브보스"},
  "datePublished": "2026-12-14",
  "dateModified": "2026-12-14",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/foreign-net-buying-meaning-krx-1.png",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://sensitiveboss3.tistory.com/entry/foreign-net-buying-meaning-krx"}
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "외국인 순매수가 뭔가요",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "외국인 순매수는 외국인이 하루 동안 산 금액에서 판 금액을 뺀 값이에요. 플러스면 순매수, 마이너스면 순매도라고 불러요."
      }
    },
    {
      "@type": "Question",
      "name": "외국인 순매수가 많으면 주가가 오르나요",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "그렇게 단정할 수 없어요. 순매수는 이미 일어난 거래를 합한 결과라서 내일의 방향을 알려 주지 않아요. 가격·거래량과 함께 하루의 수급 요약으로만 참고하세요."
      }
    },
    {
      "@type": "Question",
      "name": "장중에 본 숫자와 저녁 숫자가 왜 다른가요",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "장중 수치는 거래소 상주회원사를 기준으로 한 잠정(추정)치예요. 증권사 도움말에 따르면 장 마감 뒤 18시경 거래소 정식 데이터로 갱신돼요."
      }
    },
    {
      "@type": "Question",
      "name": "외국인 순매수는 어디서 확인하나요",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "한국거래소 정보데이터시스템의 투자자별 매매동향 메뉴나 이용하는 증권사 앱의 투자자별 매매 화면에서 볼 수 있어요. 화면마다 금액 기준인지 수량 기준인지 먼저 살펴보는 게 좋아요."
      }
    }
  ]
}
</script>
