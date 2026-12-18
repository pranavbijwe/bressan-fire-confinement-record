from flint import arb,ctx
import sys
if not __debug__: raise RuntimeError('enable assertions')
ctx.prec=160
a,A,k,t,l=map(arb,['1.54867','1.336053','.321195','.82147717','1.6398402111'])
p=arb.pi()
d=t*t-p.sqrt()*t+l/2
phi=((a*a+A*A-1)/(2*A*a)).acos()
chi=((a*a-A*A-1)/(2*A)).acos()
assert 1<A<a<A+1 and 0<phi<chi<p and 2*t<p.sqrt() and 0<d<t*t*k*k
def arc(x):
    h=x.sin()
    return (x-h*x.cos())/(h*h), x/h
def geom(z,x):
    u,U=arc(p-phi-z)
    y,Y=arc(z+chi)
    s,S=arc(z)
    return u+s-x*(u+y),2*(a*U+Y+A*S)/(u+y).sqrt()
def g(x):
    lo,hi=arb('0.01'),arb('1.3')
    assert hi<p-chi and geom(lo,x)[0]>0>geom(hi,x)[0]
    for i in range(78):
        z=(lo+hi)/2
        h=geom(z,x)[0]
        if h>0: lo=z
        else:
            assert h<0
            hi=z
    return geom(lo.union(hi),x)[1]
D=g(k*k)
e=t*D-l*(1+(a-1)*k)-2*t*t*(1+A*k)
print(d,D,e,(A/k).log(),flush=True)
assert e>0
n=int(sys.argv[1]) if len(sys.argv)>1 else 8
total=arb(0)
for j in range(n):
    r=k+(1-k)*j/n
    z=k*r
    w=d*(1-z*z)*(1+4*z+z*z)/(6*t*t*r*r)
    assert 0<w<1-k*k
    c=min((2*p.sqrt()/((1+arb(2).sqrt())*t)).lower(),(k*(g(k*k+w)-D)/(A*t*w)).lower())
    assert c>0
    if j in (0,n-1):print(w,c)
    total+=c*((r+(1-k)/n)/r).log()
print(n,total,total-(A/k).log())
assert total>(A/k).log()
assert arb('1.772453850905') < p.sqrt() < arb('1.772453850906')
assert D > arb('4.6960023209747112')
assert total > arb('1.452247') and (A/k).log()<arb('1.425427')
