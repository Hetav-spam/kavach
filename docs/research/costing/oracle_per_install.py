"""Per-install costing on Oracle Cloud paid Arm servers (6 Dec 2026), for the commercial production plan.
Same worst-case method as per_install.py. Prices: A1 $0.01/OCPU-h, $0.0015/GB-h, block $0.0425/GB-month (storage + balanced VPU), ₹88 = $1.
Run: python3 oracle_per_install.py
"""
import math
FX=88; H=730
OCPU=0.01; GB=0.0015; BLK=0.0255+0.017  # block storage + balanced VPU per GB-month
def oci(ocpu,ram,disk): return (H*(ocpu*OCPU+ram*GB)+disk*BLK)*FX
PAY=0.0418; BAD=0.02; CONT=0.10; EXTRA=300
def margin(p,seats,fee,server,per):
    r=p*seats+fee; c=(server+EXTRA+per*seats)*(1+CONT)+r*(PAY+BAD); return (r-c)/r
def minfee(p,seats,server,per):
    f=0
    while margin(p,seats,f,server,per)<0.5: f+=100
    return max(f-1,0) if f else 0
#            price annual min typ  (ocpu,ram,disk)  per-emp lines (storage, AI, QA, support, overhead)
T={"Starter":(39,35,50,80,(1,4,50),0.77+1.85+0+1.88+4.87),
   "Business":(79,67,75,250,(2,8,100),1.54+3.70+7.26+2.25+4.87),
   "Enterprise":(129,110,300,700,(4,16,200),3.08+7.39+14.52+2.46+4.87),
   "Enterprise Plus":(149,127,1500,3000,(8,32,500),3.08*2+7.39+14.52+2.46+4.87)}
for n,(p,pa,lo,typ,spec,per) in T.items():
    s=oci(*spec)
    if n=="Enterprise Plus": s=s+oci(4,16,500)  # warm standby in Hyderabad
    f=minfee(pa,lo,s,per)
    print(f"{n:16} server ₹{s:,.0f}  minfee ₹{f}  m@min annual {margin(pa,lo,f,s,per):.1%}  m@typ monthly {margin(p,typ,f,s,per):.1%}  bill@min annual ₹{pa*lo+f:,}")
    for fee in (1999,2499,2999):
        print("   fee",fee, f"{margin(pa,lo,fee,s,per):.1%}")
print("hostinger compare S/B/E 999/1199/2399")
# cloudflare container standard-2 (1vCPU,6GiB,12GB) awake hours/day
for hrs in (24,10,4):
    sec=hrs*3600*30.4
    mem=6*sec*0.0000025; cpu=0.15*sec*0.00002; disk=12*sec*0.00000007
    print("CF awake",hrs,"h/day: $",round(mem+cpu+disk,1), "₹",round((mem+cpu+disk)*FX))
print("---- proposal")
P={"Starter":(49,44,2499),"Business":(89,79,3499),"Enterprise":(139,119,0),"Enterprise Plus":(149,129,0)}
for n,(p,pa,fee) in P.items():
    _,_,lo,typ,spec,per=T[n]; s=oci(*spec)
    if n=="Enterprise Plus": s+=oci(4,16,500)
    hi={"Starter":200,"Business":1000,"Enterprise":3000,"Enterprise Plus":10000}[n]
    print(f"{n:16} min{lo} annual {margin(pa,lo,fee,s,per):.1%} monthly {margin(p,lo,fee,s,per):.1%} | typ{typ} {margin(p,typ,fee,s,per):.1%} | max{hi} {margin(p,hi,fee,s,per):.1%}  smallest bill annual ₹{pa*lo+fee:,} monthly ₹{p*lo+fee:,}")
