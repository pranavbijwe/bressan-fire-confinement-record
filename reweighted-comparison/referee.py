from flint import arb as R, fmpq as Q, ctx
import math
import itertools
ctx.prec=150
from fractions import Fraction
def rational(x):
    a=Fraction(x)
    return Q(a.numerator,a.denominator)
def vals(s): return [R(rational(x)) for x in s.split()]
a,A,k,t,lam,C0,G,J,L,M,U=vals('1.372 1.0001 .405 .875 1.6605 4.64246 2.1610 .8752 .1217 .24 1.065')
m0=k*k
cap=C0+L
p=R.pi()
root=p.sqrt()
d=(1-k)/t
def show(name,x):
    print(name,x.str(18))
    assert x>0
def profile(x):
    phi=((a*a+A*A-1)/(2*a*A)).acos()
    chi=((a*a-A*A-1)/(2*A)).acos()
    def S(z): return (z-z.sin()*z.cos())/z.sin()**2
    def evaluate(z):
        u=p-phi-z
        y=z+chi
        H=S(u)+S(y)
        return S(u)+S(z)-x*H,2*H.sqrt()*(A*x*z.sin()+y.sin()),y.sin()*H.sqrt()
    lo,hi=vals('.001 1.5')
    assert hi<p-chi and evaluate(lo)[0]>0 and evaluate(hi)[0]<0
    for _ in range(90):
        z=(lo+hi)/2
        test=evaluate(z)[0]
        if test>0: lo=z
        elif test<0: hi=z
        else: raise ArithmeticError
    return evaluate(lo.union(hi))[1:]
def scalar():
    assert 1<A and A<a and a<A+1 and 2*t<root and a-A<1
    delta=t*t-root*t+lam/2
    assert 0<delta and delta<(k*t)**2
    C4=delta*(1-k*k)*(1+4*k+k*k)/6
    b=C4/(t*k)**2
    C=(k*G/(A*t)).min(J/t)
    assert 0<C and C<2
    eta=t*C0-lam*(1+(a-1)*k)-2*t*t*(1+A*k)
    log=C*(1/k).log()-(A/k).log()
    clip=L-C*t*b
    for x,y in zip([eta,log,clip],vals('.00001330 .00002136 .0001221')): assert x>y
    D=profile(m0)[0]
    g=profile(M)[0]
    gain=C0-D
    for key in ['delta','C4','b','C','eta','log','clip','D','g','gain']: show(key,locals()[key])
    slope=(g-D)/(M-m0)
    show('slope',slope)
    assert slope>R('2.43875') and slope>G
    show('large m',g-cap)
    show('disk',2*a*root-cap)
    show('large V',2*root*(U.sqrt()-1)-gain-J*(U-1))
    assert U<1+L/J and 1+L/J<R('1.14') and root/R('1.14').sqrt()>R('1.6') and R('1.6')>J
    low=1-M
    high=U-m0
    small=R('.002')
    v=(3+m0)/4
    show('pressure slack',R('2.2')-profile(M/v)[1]/v.sqrt())
    c=a-A
    for f in [small,R(1)/4]:
        show('B1',(1-c)*(2*p*low*f).sqrt()-R('2.2')*high*f-gain)
    for m,V,f in itertools.product([m0,M],[R(1),U],[R(1)/4,R(1)/2]):
        N=V-m
        n=(1-f)*N
        show('B4',root*((2*A-1)*m.sqrt()+n.sqrt()+(m+n).sqrt()+(2*f*N).sqrt())-C0-G*(m-m0)-J*(V-1))
    nmin=low*(1-small)
    show('detached',2*root*(a*k+nmin.sqrt())-cap)
    show('enclosing',2*root*(A*k+(1-small*high).sqrt())-cap)
    assert (2*p*nmin).sqrt()>R('2.1') and R('12.6')>4*p and 9*small*high<(1-c)**2*2*p
    show('q',2*R('.76')*(a+A+1)-cap)
    show('h',6*A-cap)
if __name__=='__main__': scalar()
