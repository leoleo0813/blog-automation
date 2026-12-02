---
keyword: 다이버전스
title: 다이버전스 뜻과 RSI 보는 법
slug: rsi-divergence-meaning
track: chart
theme: navy
skin: card
thumb_title: 다이버전스 뜻|RSI 보는 법
thumb_note: 가격은 고점↑ RSI는 72→61
keyword_class: 자동화 가능
publish_effort: oneclick
monthly_search_volume: 1150 (PC 400 / 모바일 750)
gate1_pass: true (2026-12-02 측정, 일반 주제 기준 월 500 이상)
serp_check: |
  [2026-12-02] 상위는 거래소·FX 브로커 교육 페이지와 암호화폐 블로그 중심. 주식 초보 눈높이로 가상 3개 고점의 가격·RSI를 숫자로 나란히 놓고 '언제 신호가 아닌지'까지 보여 주는 글은 드묾.
unique_asset: |
  (a) 가상 종가 3개 고점의 가격 상승폭과 RSI 하락폭을 직접 비교한 예시(10,000→10,800→11,500원, RSI 72→68→61),
  (b) 강세·약세·숨은 다이버전스 3종 비교, (c) 확인 순서 5단계, (d) 신호가 어긋나는 경우 목록.
primary_source: |
  공식 기관이 공표하는 수치가 없는 기술적 분석 개념이라 1차 출처가 따로 없다. 정의는 독립 출처 교차 확인:
  - RSI 기본 14기간, 70 이상 과매수·30 이하 과매도: 트레이딩뷰 지원 문서, 해외 브로커 교육자료 일치.
  - 강세(가격 저점↓·지표 저점↑)·약세(가격 고점↑·지표 고점↓) 정의, 숨은 다이버전스는 추세 지속용: IG, FOREX.com, Investing.com, Kraken 일치.
  - 다이버전스 뒤 단기 조정에 그치는 경우, 단독 신호 아님: Kraken, Investing.com 일치.
  본문 가격·RSI 값은 전부 가상이며 그렇게 표기했다.
기준일: 2026년 12월 기준 (예시는 가상)
tags: 다이버전스, RSI 다이버전스, 강세 다이버전스, 약세 다이버전스, 숨은 다이버전스, RSI 보는 법, 보조지표, 기술적 분석, 주식 차트
gate_pass: true
gate_pass_note: 게이트1 1,150 통과. 게이트3 가상 고점 비교·3종 비교표. 예시 숫자는 가상 표기.
self_check: |
  [2026-12-02] 차트 편(다이버전스). 대화형 + card 그림 3장. 종목 추천·방향 예측·매매 시점 없음. 앞선 RSI 글·이동평균선 글과 내부 링크.
refresh_due: 2027-03-02
refresh_reason: "정의 글이라 변동 적음, 분기 점검"
figure_plan: "3장(card·navy): 1 가상 고점 3개의 RSI 막대 / 2 3종 다이버전스 비교 / 3 확인 5단계"
---

<p style="font-size:13px;color:#888;">최종 검토일: 2026-12-02</p>

<p>가격은 고점을 3번 높였는데 RSI는 72, 68, 61로 3번 낮아졌다면, 이걸 다이버전스라고 불러요. 가격과 보조지표가 서로 다른 방향으로 가는 현상이에요.</p>

<p>저도 처음엔 "가격이 오르는데 지표가 내려간다고?" 하고 한참 헷갈렸어요. 아래에서 가상의 숫자로 하나씩 같이 확인해 볼게요. 예시는 전부 지어낸 값이고, 실제 종목이 아니에요. 계산도 초등학교 수준의 사칙연산이라 전혀 어렵지 않아요.</p>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;">
<strong style="font-family:'Nanum Myeongjo', serif;color:#163d7a;">📌 핵심만 먼저</strong>
<ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;">
<li>약세 다이버전스는 가격 고점은 오르고 RSI 고점은 내려가는 모양이에요.</li>
<li>강세 다이버전스는 가격 저점은 내려가고 RSI 저점은 올라가는 모양이에요.</li>
<li>다이버전스는 힘이 약해졌다는 힌트일 뿐, 방향을 알려 주는 신호는 아니에요.</li>
</ul>
</div>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/rsi-divergence-meaning-1.png" alt="가상 예시: 가격 고점이 오르는 동안 RSI 고점은 72, 68, 61로 내려간 막대 그림"><figcaption>가상 예시: 고점마다 RSI가 낮아진 모양 (실제 종목 아님)</figcaption></figure>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">다이버전스는 정확히 무엇인가요?</h2>

<p>다이버전스는 주가가 움직이는 방향과 RSI 같은 보조지표가 움직이는 방향이 서로 엇갈리는 현상이에요. 한국어로는 "괴리"라고도 하는데, 가격과 지표 사이가 벌어진다는 뜻이에요.</p>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 RSI가 뭔데요? 다이버전스랑 무슨 관계예요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">RSI는 최근 14일 동안 오른 폭과 내린 폭을 비교해 0~100 숫자로 바꾼 지표예요. 보통 70 이상이면 많이 올랐다, 30 이하면 많이 내렸다고 읽어요. 다이버전스는 이 RSI 선과 가격 선을 겹쳐 놓고 모양이 다른지 보는 방법이에요.</p></div>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 가격이 오르면 RSI도 오르는 거 아닌가요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">대체로는 그래요. 그런데 RSI는 가격 자체가 아니라 "오르는 속도"를 보는 지표라서, 천천히 오르면 가격이 새 고점을 찍어도 RSI는 못 따라가요. 그 어긋남이 다이버전스예요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">세 가지 종류</h2>

<p>다이버전스는 강세, 약세, 숨은 다이버전스 세 가지로 나눠요. 아래 표 하나로 먼저 비교해 볼게요.</p>

<table style="border-collapse:collapse;width:100%;margin:14px 0;">
<thead><tr style="background:#eef5ff;"><th style="border:1px solid #cfd8e6;padding:8px;">종류</th><th style="border:1px solid #cfd8e6;padding:8px;">가격</th><th style="border:1px solid #cfd8e6;padding:8px;">RSI</th><th style="border:1px solid #cfd8e6;padding:8px;">보통 이렇게 읽어요</th></tr></thead>
<tbody>
<tr><td style="border:1px solid #cfd8e6;padding:8px;">약세</td><td style="border:1px solid #cfd8e6;padding:8px;">고점 ↑</td><td style="border:1px solid #cfd8e6;padding:8px;">고점 ↓</td><td style="border:1px solid #cfd8e6;padding:8px;">오르는 힘이 약해졌다</td></tr>
<tr><td style="border:1px solid #cfd8e6;padding:8px;">강세</td><td style="border:1px solid #cfd8e6;padding:8px;">저점 ↓</td><td style="border:1px solid #cfd8e6;padding:8px;">저점 ↑</td><td style="border:1px solid #cfd8e6;padding:8px;">내리는 힘이 약해졌다</td></tr>
<tr><td style="border:1px solid #cfd8e6;padding:8px;">숨은</td><td style="border:1px solid #cfd8e6;padding:8px;">눌림이 직전 저점보다 높음</td><td style="border:1px solid #cfd8e6;padding:8px;">저점 ↓</td><td style="border:1px solid #cfd8e6;padding:8px;">기존 추세가 이어질 수 있다</td></tr>
</tbody>
</table>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/rsi-divergence-meaning-2.png" alt="강세, 약세, 숨은 다이버전스 세 가지를 가격과 RSI 방향으로 비교한 카드"><figcaption>세 가지 다이버전스 한눈에 비교</figcaption></figure>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 숨은 다이버전스는 이름이 왜 그래요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">앞의 두 가지와 달리 추세가 꺾이는 게 아니라 이어질 때 나오는 모양이라서, 눈에 덜 띈다는 뜻으로 그렇게 불러요. 해외 교육자료들은 보통 일반 다이버전스를 전환 힌트로, 숨은 다이버전스를 지속 힌트로 구분해요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">가상 숫자로 직접 확인해 볼까요?</h2>

<p>아래 가상 예시에서는 가격 고점이 3번 올라가는 동안 RSI 고점은 3번 내려가요. 이게 약세 다이버전스의 전형적인 모양이에요.</p>

<ul>
<li>첫 번째 고점: 가격 10,000원, RSI 72</li>
<li>두 번째 고점: 가격 10,800원(+8.0%), RSI 68(−4)</li>
<li>세 번째 고점: 가격 11,500원(+6.5%), RSI 61(−7)</li>
</ul>

<p><span style="background-color:#fff3a3;padding:0 2px;">가격은 두 번 더 올랐는데 RSI는 11포인트 내려갔어요.</span> 두 번째는 (10,800−10,000)÷10,000으로 8.0%, 세 번째는 (11,500−10,800)÷10,800으로 약 6.5% 올랐어요. 오르긴 하지만 오르는 폭이 줄어든 거예요.</p>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 그럼 이 모양이 보이면 팔아야 하나요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">그렇게 읽으면 안 돼요. 이 글은 사고팔 시점을 알려 드리지 않아요. 다이버전스는 "오르는 힘이 예전만 못하다"는 관찰일 뿐이고, 그 뒤에 가격이 어떻게 될지는 알려 주지 않아요.</p></div>

<div style="border:2px dashed #1f6feb;background:#eef5ff;padding:12px 16px;margin:16px 0;">
<strong style="font-family:'Nanum Myeongjo', serif;color:#163d7a;">🔍 알아 두면 좋은 점</strong>
<p style="margin:6px 0 0 0;">해외 교육자료들은 다이버전스 뒤에 큰 반전이 아니라 짧은 조정만 오는 경우도 많다고 설명해요. 그래서 단독 신호로 쓰지 말고 다른 정보와 같이 보라고 해요.</p>
</div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">차트에서 확인하는 순서</h2>

<p>차트 앱에서 RSI를 켜고 아래 순서대로 보면 돼요. 14기간 기본값 그대로 쓰면 돼요.</p>

<ol>
<li>가격 차트에서 최근 고점(또는 저점) 2~3개를 찾아요.</li>
<li>같은 날짜의 RSI 값을 읽어요.</li>
<li>가격 고점은 올라가는데 RSI 고점이 내려갔는지 비교해요.</li>
<li>두 고점 사이가 너무 짧거나 너무 길지 않은지 봐요.</li>
<li>다른 정보(거래량, 이동평균선 등)와 같이 보고 판단은 마지막에 해요.</li>
</ol>

<figure><img src="https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/rsi-divergence-meaning-3.png" alt="다이버전스를 차트에서 확인하는 5단계 순서"><figcaption>차트에서 확인하는 순서</figcaption></figure>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 RSI 말고 다른 지표로도 볼 수 있나요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">네, MACD 같은 다른 지표에도 같은 방식으로 써요. 가격과 지표의 고점·저점 방향을 비교한다는 원리는 같아요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">신호가 어긋나는 경우는 언제인가요?</h2>

<p>다이버전스는 자주 어긋나요. 특히 아래 경우에는 더 조심해서 봐야 해요.</p>

<ul>
<li>강한 상승·하락 구간에서는 RSI가 70 이상이나 30 이하에 오래 머물 수 있어요.</li>
<li>다이버전스가 나온 뒤에도 가격이 계속 같은 방향으로 가는 경우가 있어요.</li>
<li>고점·저점을 어디로 잡느냐에 따라 사람마다 다르게 그릴 수 있어요.</li>
<li>기간을 7이나 9로 줄이면 지표가 민감해져 신호가 더 자주 생겨요.</li>
</ul>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 그럼 쓸모가 없는 거 아닌가요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">쓸모가 없는 건 아니에요. 가격만 볼 때는 안 보이는 "속도의 변화"를 보여 주는 참고 자료예요. 다만 맞을 확률을 알려 주는 도구는 아니라서 다른 정보와 함께 쓰는 게 보통이에요.</p></div>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 RSI 계산 자체는 어디서 배우죠?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">아래 "함께 보면 좋은 글"의 RSI 글에서 14일 값을 직접 구하는 과정을 다뤘어요. 이동평균선 글과 같이 보면 가격 흐름과 속도를 함께 이해하기 좋아요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">반대 모양인 강세 다이버전스는 어떻게 생겼나요?</h2>

<p>강세 다이버전스는 약세의 거울상이에요. 가격은 저점을 더 낮추는데 RSI 저점은 오히려 올라가요.</p>

<ul>
<li>첫 번째 저점: 가격 8,000원, RSI 24</li>
<li>두 번째 저점: 가격 7,600원(−5.0%), RSI 29(+5)</li>
<li>세 번째 저점: 가격 7,300원(−3.9%), RSI 33(+4)</li>
</ul>

<p><span style="background-color:#fff3a3;padding:0 2px;">가격은 두 번 더 내려갔는데 RSI는 9포인트 올라갔어요.</span> (7,600−8,000)÷8,000은 −5.0%, (7,300−7,600)÷7,600은 약 −3.9%예요. 내리긴 하지만 내리는 폭이 줄고 있다는 뜻이에요. 이 값도 전부 가상이에요.</p>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 저점이 올라가는 RSI를 보면 곧 오른다는 뜻인가요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">그렇게 단정할 수 없어요. 내리는 속도가 느려졌다는 사실만 말해 줘요. 속도가 느려진 뒤에도 가격이 계속 내려가는 경우는 얼마든지 있어요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">초보가 자주 하는 실수</h2>

<p>다이버전스를 처음 보면 "찾았다!" 하는 마음에 몇 가지 실수를 하기 쉬워요. 저도 그랬어요.</p>

<ul>
<li>고점 2개만 보고 바로 결론 내기: 최소 2~3개 고점을 같은 기준으로 비교해요.</li>
<li>가격 고점과 RSI 고점의 날짜를 다르게 잡기: 같은 날짜 값끼리 비교해요.</li>
<li>다이버전스가 보이는 순간 반대 방향 매매를 떠올리기: 이 글은 매매 시점을 다루지 않아요.</li>
<li>차트를 길게 늘려 놓고 억지로 모양 찾기: 보고 싶은 모양이 보이는 착시가 생겨요.</li>
<li>RSI 설정을 계속 바꿔 가며 맞는 값 찾기: 기본 14기간으로 먼저 익혀요.</li>
</ul>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 가장 먼저 연습할 방법이 있을까요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">이미 지나간 차트를 열어 놓고, 고점마다 RSI 값을 종이에 적어 보세요. 모양을 숫자로 옮겨 적으면 눈으로만 볼 때보다 착시가 훨씬 줄어요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">일봉과 주봉에서 모양이 다르게 보이나요?</h2>

<p>네, 같은 종목이어도 일봉에서는 다이버전스처럼 보이는데 주봉에서는 전혀 아닐 수 있어요. 봉의 단위가 바뀌면 고점과 저점으로 잡히는 지점도 달라지기 때문이에요.</p>

<ul>
<li>일봉: 하루 단위라 신호가 자주 생기고 그만큼 자주 어긋나요.</li>
<li>주봉: 한 주 단위라 신호가 드문 대신 모양이 더 뚜렷해 보여요.</li>
<li>분봉: 잡음이 많아서 초보자는 일봉 이상으로 먼저 익히는 편이 좋아요.</li>
</ul>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 그럼 어느 봉으로 봐야 맞는 건가요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">정해진 정답은 없어요. 내가 보려는 기간이 하루인지 몇 주인지에 맞춰 같은 봉으로 계속 비교하는 게 중요해요. 봉을 바꿔 가며 마음에 드는 모양만 고르면 착시에 빠지기 쉬워요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">거래량과 같이 보면 뭐가 달라지나요?</h2>

<p>거래량을 같이 보면 가격이 오르는 힘이 실제로 약해졌는지 한 번 더 확인할 수 있어요. 거래량은 그 가격에 얼마나 많은 사람이 참여했는지를 보여 주는 숫자예요.</p>

<ul>
<li>가격은 새 고점인데 거래량도 줄고 RSI도 내려가면, 오르는 힘이 약해졌다는 단서가 두 개 겹쳐요.</li>
<li>가격은 새 고점인데 거래량이 크게 늘었다면 RSI만으로 단정하기 어려워요.</li>
<li>어느 쪽이든 겹치는 단서가 많다고 해서 결과가 정해지는 건 아니에요.</li>
</ul>

<div class="ly-chat" style="margin:14px 0;"><p style="background:#f1f3f5;border-radius:16px 16px 16px 4px;padding:10px 14px;max-width:80%;margin:6px 0;">🙋 단서가 많을수록 더 믿어도 되나요?</p><p style="background:#eef5ff;border:1px solid #1f6feb;border-radius:16px 16px 4px 16px;padding:10px 14px;max-width:85%;margin:6px 0 6px auto;">단서가 겹치면 관찰이 더 탄탄해지는 건 맞아요. 그래도 미래를 알려 주는 건 아니라서, 판단은 항상 내 몫이고 손실 가능성도 내가 감수해야 해요.</p></div>

<h2 style="color:#163d7a;font-family:'Nanum Myeongjo', serif;">한 줄 정리</h2>

<ul>
<li><strong>뜻</strong>: 가격과 지표가 서로 다른 방향으로 움직이는 현상이에요.</li>
<li><strong>종류</strong>: 강세, 약세, 숨은 다이버전스 세 가지예요.</li>
<li><strong>예시</strong>: 가격 고점이 10,000→10,800→11,500원으로 오를 때 RSI가 72→68→61로 내려가면 약세 모양이에요.</li>
<li><strong>확인</strong>: 고점·저점 2~3개를 같은 날짜의 RSI와 비교하고, 같은 봉 단위로 계속 봐요.</li>
<li><strong>주의</strong>: 단독 신호가 아니고, 강한 추세에서는 자주 어긋나요.</li>
</ul>

<div style="background:#f6f7fb;border-radius:10px;padding:14px 18px;margin:28px 0 0 0;">
  <strong style="font-size:16px;">📚 함께 보면 좋은 글</strong>
  <ul style="margin:8px 0 0 0;padding-left:20px;line-height:1.9;"><li><a href="https://sensitiveboss3.tistory.com/entry/rsi-meaning-14day-calculation" target="_blank" rel="noopener">RSI 뜻과 14일 값 직접 구하기</a></li><li><a href="https://sensitiveboss3.tistory.com/entry/moving-average-5-20-day-cross" target="_blank" rel="noopener">이동평균선 5일·20일 교차</a></li><li><a href="https://sensitiveboss3.tistory.com/entry/bollinger-bands-calculation" target="_blank" rel="noopener">볼린저밴드 계산</a></li></ul>
</div>

<div style="border-top:1px solid #ddd;margin-top:32px;padding-top:12px;font-size:13px;color:#888;">
  참고 출처:
  <ul style="margin:6px 0 0 0;padding-left:20px;">
    <li><a href="https://in.tradingview.com/support/solutions/43000502338" target="_blank" rel="noopener">TradingView 지원: Relative Strength Index (RSI)</a></li>
    <li><a href="https://www.kraken.com/learn/rsi-divergences-what-they-how-they-work" target="_blank" rel="noopener">Kraken Learn: RSI divergences</a></li>
    <li><a href="https://www.investing.com/academy/analysis/how-to-use-rsi-and-macd-together" target="_blank" rel="noopener">Investing.com Academy: RSI와 MACD 함께 쓰기</a></li>
  </ul>
  기준일: 2026년 12월 2일 확인. 본문 가격·RSI 값은 설명을 위한 가상 숫자예요.
</div>

<p style="font-size:13px;color:#777;margin-top:16px;line-height:1.8;">
이 글은 정보 제공을 목적으로 하며 특정 종목이나 상품의 매수·매도를 권유하지 않아요. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있어요. 지표의 설정과 해석은 시기와 증권사 차트에 따라 달라질 수 있으니 원출처에서 최신 내용을 확인하세요.
</p>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "다이버전스 뜻과 RSI 보는 법",
  "description": "다이버전스의 뜻, 강세·약세·숨은 다이버전스 비교, 가상 숫자로 확인하는 RSI 72→68→61 예시와 확인 순서를 정리했어요.",
  "author": {"@type": "Person", "name": "센시티브보스"},
  "publisher": {"@type": "Organization", "name": "센시티브보스"},
  "datePublished": "2026-12-02",
  "dateModified": "2026-12-02",
  "image": "https://raw.githubusercontent.com/leoleo0813/blog-automation/main/assets/figures/rsi-divergence-meaning-1.png",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://sensitiveboss3.tistory.com/entry/rsi-divergence-meaning"}
}
</script>
