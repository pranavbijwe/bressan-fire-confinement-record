# Requires python-flint==0.9.0
from flint import arb, ctx
import sys
if not __debug__: raise RuntimeError('enable assertions')
ctx.prec=180
n=int(sys.argv[1]) if len(sys.argv)>1 else 8
lam,a,A,k,t=map(arb,'1.6398402111 1.54867 1.336053 .321195 .82147717'.split())
p=arb.pi()
b=p.sqrt()
d=t*t-b*t+lam/2
assert 1<A<a<2 and a<A+1 and 0<k<1 and 0<2*t<b and 0<d<t*t*k*k
f=((a*a+A*A-1)/(2*A*a)).acos()
h=((a*a-A*A-1)/(2*A)).acos()
assert 0<f<h<p
def S(x): return x/x.sin()**2-x.cot()
def L(x): return x/x.sin()
def profile(r):
    def residual(x):
        return (1-r)*S(p-f-x)+S(x)-r*S(x+h)
    lo,hi=arb(1)/1024,arb(5)/4
    assert hi<p-h and residual(lo)>0>residual(hi)
    for _ in range(80):
        x=(lo+hi)/2
        y=residual(x)
        if y>0:lo=x
        elif y<0:hi=x
        else:raise ArithmeticError
    x=lo.union(hi)
    u,v=p-f-x,x+h
    return 2*(a*L(u)+L(v)+A*L(x))/(S(u)+S(v)).sqrt()
D=profile(k*k)
eta=t*D-lam*(1+(a-1)*k)-2*t*t*(1+A*k)
print('delta,D,eta',d,D,eta,flush=True)
assert eta>0
cap=2*b/((1+arb(2).sqrt())*t)
s=arb(0)
for i in range(n):
    x=k+(1-k)*i/n
    y=k+(1-k)*(i+1)/n
    z=k*x
    w=d*(1-z*z)*(z*z+4*z+1)/(6*(t*x)**2)
    assert w>0 and k*k+w<1 and y>x
    c=min(cap.lower(),(k*(profile(k*k+w)-D)/(A*t*w)).lower())
    assert c>0
    s+=c*(y/x).log()
goal=(A/k).log()
print(n,s,goal,s-goal,flush=True)
assert s>goal
