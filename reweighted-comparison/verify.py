from flint import arb as R,ctx
from itertools import product
ctx.prec=190
a,A,t,k,l,M,U,G,V0,L,T = map(R,'1.372 1.0001 .875 .405 1.6605 .24 1.065 2.1610 .8752 .1217 4.64246'.split())
P=R.pi()
p=P.sqrt()
m=k*k
print("pi",P)
assert P>R("3.1415926535") and p<R("1.773")
def positive(s,x):
    assert x>0,(s,x)
    print(s,x.str(17))
Dlt=t*t-t*p+l/2
assert 0<Dlt<(t*k)**2 and 2*t<p
b=Dlt*(1-k*k)*(1+4*k+k*k)/6/(t*k)**2
C=k*G/(A*t)
assert 1<C<V0/t<2
positive('log gap',(C-1)*(1/k).log()-A.log())
positive('forcing',t*T-l*(1+(a-1)*k)-2*t*t*(1+A*k))
positive('clip gap',L-C*t*b)
phi=((a*a+A*A-1)/(2*a*A)).acos()
chi=((a*a-A*A-1)/(2*A)).acos()
def profile(x):
    u=P-phi-x
    y=chi+x
    def seg(z): return (z-z.sin()*z.cos())/z.sin()**2
    def arc(z): return 2*z/z.sin()
    H=seg(u)+seg(y)
    return (seg(u)+seg(x))/H,(a*arc(u)+A*arc(x)+arc(y))/H.sqrt(),y.sin()*H.sqrt()
def bubble(q):
    i,j=R(1)/256,R(3)/2
    assert -phi<i<j<P-chi and profile(i)[0]>q>profile(j)[0]
    for z in range(100):
        mid=(i+j)/2
        if profile(mid)[0]>q: i=mid
        else:
            assert profile(mid)[0]<q
            j=mid
    return profile(i.union(j))
D=bubble(m)[1]
E=bubble(M)[1]
print('D',D)
positive('chord',(E-D)/(M-m)-R('2.43875'))
cap=T+L
positive('M',E-cap)
positive('disk',2*a*p-cap)
positive('vertical',D+2*p*(U.sqrt()-1)-T-V0*(U-1))
assert L/V0<R('.14') and p/R('1.14').sqrt()>R('1.6')>V0
S=(3+m)/4
positive('pressure',R('2.2')-bubble(M/S)[2]/S.sqrt())
f0=R('.002')
for f in (f0,R(1)/4):
    positive('B1',D+(1-a+A)*(2*P*(1-M)*f).sqrt()-R('2.2')*(U-m)*f-T)
for x,y,f in product([m,M],[R(1),U],[R(1)/4,R(1)/2]):
    r=(y-x)*f
    n=y-x-r
    positive('B4',p*((2*A-1)*x.sqrt()+n.sqrt()+(x+n).sqrt()+(2*r).sqrt())-T-G*(x-m)-V0*(y-1))
assert U-m<1
positive('detached',2*p*(a*k+((1-M)*(1-f0)).sqrt())-cap)
positive('enclosing',2*p*(A*k+(1-f0).sqrt())-cap)
assert (2*P*(1-M)*(1-f0)).sqrt()>R('2.1')>4*P/6
positive('credit',(1-a+A)*(2*P).sqrt()-3*f0.sqrt())
assert 2*R('.76')*(a+A+1)>cap and 6*A>cap
print("SCALARS PASS")
