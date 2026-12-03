# 가상 종가(실제 종목 아님)로 5일·20일 이동평균 데드크로스가 며칠 늦는지 계산
import json
# 30일 완만한 상승 후 정점(31일차 10,000) -> 하락 -> 반등
base=[9000+ (i*35) for i in range(30)]          # 1~30일
down=[10000,9900,9800,9700,9600,9500,9450,9400,9350,9300,9250,9300,9400,9500,9600,9650,9700]  # 31~47일
p=base+down
def ma(n,i): return sum(p[i-n+1:i+1])/n
cross=None
for i in range(20,len(p)):
    a,b=ma(5,i-1)-ma(20,i-1),ma(5,i)-ma(20,i)
    if a>=0 and b<0: cross=i;break
peak=p.index(max(p)); low=min(p[peak:]); lowi=p.index(low)
out=dict(peak_day=peak+1,peak=p[peak],cross_day=cross+1,cross_price=p[cross],ma5=round(ma(5,cross)),ma20=round(ma(20,cross)),
 low_day=lowi+1,low=low,last=p[-1],days_after_peak=cross-peak,drop_pct=round((p[cross]/p[peak]-1)*100,1),
 rebound_from_low_pct=round((p[-1]/low-1)*100,1),after_cross_to_low_pct=round((low/p[cross]-1)*100,1),last_vs_cross_pct=round((p[-1]/p[cross]-1)*100,1))
print(json.dumps(out,ensure_ascii=False)); print(p)

# 하락 속도 비교: 정점(10,015) 뒤 하루 하락폭만 달리 한 경우
def scen(step):
    q=base+[10015]
    while len(q)<60: q.append(q[-1]-step)
    m=lambda n,i:sum(q[i-n+1:i+1])/n
    for i in range(20,len(q)):
        if m(5,i-1)>=m(20,i-1) and m(5,i)<m(20,i): return i+1-30, round((q[i]/10015-1)*100,1), q[i]
for st in (50,100,200,400): print('step',st,scen(st))
