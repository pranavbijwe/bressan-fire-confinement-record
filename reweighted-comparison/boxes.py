from referee import *
from math import sin,cos,atan2,pi
def angle(area,q):
    lo,hi=0,pi
    for _ in range(23):
        z=(lo+hi)/2
        if area*sin(z)**2 > q*q*(z-sin(z)*cos(z)): lo=z
        else: hi=z
    return (lo+hi)/2
def flat(S,q,H):
    lo=2*atan2(H,q)
    hi=pi
    for _ in range(24):
        z=(lo+hi)/2
        r=H/(1-cos(z))
        F=2*q-2*r*sin(z)
        if r*r*(z-sin(z)*cos(z))+F*H<S: lo=z
        else: hi=z
    if F/r+2*z>2*pi:
        lo,hi=.0001,pi-.0001
        def score(b):
            f=2*pi-2*b-1e-10
            R0=2*q/(2*sin(b)+f)
            return R0**2*(sin(b)*cos(b)+f/2)-f*R0*H
        for _ in range(34):
            x,y=(2*lo+hi)/3,(lo+2*hi)/3
            if score(x)<score(y): lo=x
            else: hi=y
        return lo,2*pi-2*lo-1e-10
    return z,max(0,min(F/r,2*pi-2*z-1e-10))
def dual(z,f=0):
    z,f=R(z),R(f)
    j=2*z+f
    assert z>0 and z<p and f>=0 and j<2*p
    s,c=z.sin(),z.cos()
    b=2/(2*s+f)
    return 2*j,2*j*b*b*(s*c+f/2),2*j*f*b
def check(box,aff):
    # variables m,V,q,s,h
    (ml,mr),(vl,vr),(ql,qr),(sl,sr),(hl,hr)=box
    if sl>mr or ql*hl>sr: return None
    mid=[(x+y)/2 for x,y in box]
    m,v,q,s,h=map(float,mid)
    w=dual(angle(m-s,q))
    x=dual(angle(s,q))
    b=dual(angle(2*(s-q*h),math.hypot(q,h)))
    y=dual(angle(v-m+s,q))
    e=dual(*flat(v-m+s,q,h+float(d)))
    def formulas(P):
        m,v,q,s,h=P
        return [
          (w[0]*(m-s)+w[1]*q*q,[w[0],0,2*w[1]*q,-w[0],0]),
          (x[0]*s+x[1]*q*q,[0,0,2*x[1]*q,x[0],0]),
          (2*b[0]*(s-q*h)+b[1]*(q*q+h*h),[0,0,2*b[1]*q-2*b[0]*h,2*b[0],2*b[1]*h-2*b[0]*q]),
          (y[0]*(v-m+s)+y[1]*q*q,[-y[0],y[0],2*y[1]*q,y[0],0]),
          (e[0]*(v-m+s)+e[1]*q*q-e[2]*q*(h+d),[-e[0],e[0],2*e[1]*q-e[2]*(h+d),e[0],-e[2]*q]),
          (4*q*q,[0,0,8*q,0,0]),
          (4*(q*q+h*h),[0,0,8*q,0,8*h])]
    P=[x.union(y) for x,y in box]
    Z=formulas(P)
    def target(m,v): return C0+G*(m-m0)+J*(v-1) if aff else cap
    def pick(F,i,j,l):
        return a*F[i][0].sqrt()+A*F[j][0].sqrt()+F[l][0].sqrt()
    indices=[[0,5],[1,2,6],[3,4,5]]
    inds=[max(I,key=lambda i:float(Z[i][0].lower())) for I in indices]
    lw,lx,ly=[Z[i][0].lower().max(R(0)).sqrt() for i in inds]
    basic=a*lw+A*lx+ly-target(mr,vr)
    if basic>0: return basic.lower()
    T=formulas(mid)
    inds=[max(I,key=lambda i:float(T[i][0])) for I in indices]
    if all(Z[i][0]>0 for i in inds):
        gap=pick(T,*inds)-target(*mid[:2])
        for k in range(5):
            deriv=sum(r*Z[i][1][k]/(2*Z[i][0].sqrt()) for r,i in zip([a,A,1],inds))
            if aff and k<2: deriv-=[G,J][k]
            gap+=deriv*(P[k]-mid[k])
        if gap>0: return gap.lower()
    return False
def run(aff):
    l,r=('.164025','.2204') if aff else ('.2204','.24')
    initial=[tuple(map(rational,pair)) for pair in [(l,r),('1','1.065'),('0','.76'),('0',r),('0','3')]]
    todo=[(initial,0)]
    passed=empty=depth=0
    margin=R(10)
    while todo:
        B,n=todo.pop()
        depth=max(n,depth)
        assert n<100,(B,n)
        result=check([(R(x),R(y)) for x,y in B],aff)
        if result is None: empty+=1
        elif result is False:
            i=max(range(5),key=lambda i:float(B[i][1]-B[i][0])*[3,1,2,4,1][i])
            x,y=B[i]
            z=(x+y)/2
            for interval in [(x,z),(z,y)]:
                todo.append((B[:i]+[interval]+B[i+1:],n+1))
        else:
            passed+=1
            margin=margin.min(result)
    print(aff,passed,empty,depth,margin.str(18))
if __name__=='__main__':
    run(True)
    run(False)
