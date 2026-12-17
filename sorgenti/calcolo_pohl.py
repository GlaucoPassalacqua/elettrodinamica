"""Due bobine in aria. Unità SI salvo dove indicate."""
from pathlib import Path
import sys,math,zipfile,re
from itertools import product
import numpy as np
sys.path.insert(0,str(Path(__file__).parent/'techlib'))
from scipy.special import ellipk,ellipe
from scipy.integrate import quad
root=Path(__file__).resolve().parent
kit=root.parent/'build/Pohl'
kit.mkdir(parents=True,exist_ok=True)
mu=4e-7*math.pi
alpha=.00393
pi=np.pi
def mutual(a,b,z):
    p=4*a*b/((a+b)**2+z**2)
    return mu*np.sqrt(a*b/p)*((2-p)*ellipk(p)-2*ellipe(p))
def coil(n,r,pitch):
    return np.repeat(r,n),np.tile((np.arange(n)-(n-1)/2)*pitch,len(r))
def inductance(n,rs,pitch,cu):
    # Somma ordinata di tutte le coppie. Per la singola spira si usa il
    # limite di filo tondo sottile con densita di corrente uniforme.
    h=np.arange(n)*pitch
    mult=2*(n-np.arange(n))
    mult[0]=n
    L=0.
    for a,b in product(rs,repeat=2):
        if a==b:L+=n*mu*a*(np.log(8*a/(cu/2))-1.75)+np.dot(mult[1:],mutual(a,b,h[1:]))
        else:L+=np.dot(mult,mutual(a,b,h))
    return L
def solve(df=.87,ds=.235,ns=2):
    field=(np.arange(40,101,10)+df)*.0005
    sense=(10+ds*(.5+np.arange(ns)))*.001
    n,p=100,df*.001
    a,z=coil(n,field,p)
    b,t=coil(30,sense,ds*.001)
    hturn=a*a/(2*(a*a+z*z)**1.5)
    H=hturn.sum()
    hk=hturn.reshape((7,n)).sum(axis=1)
    continuous=n/np.sqrt((n*p)**2+4*field**2)
    end=n*p/2
    correction=p*field**2*end/(8*(field**2+end**2)**2.5)
    assert np.allclose(hk,continuous+correction,rtol=1e-8,atol=0)
    A=pi*np.dot(b,b)
    M=mutual(a[:,None],b[None,:],z[:,None]-t[None,:]).sum()
    L=inductance(n,field,p,.0008)
    Ls=inductance(30,sense,ds*.001,.0002)
    assert M*M<L*Ls
    # Controllo indipendente con l'integrale di Neumann per 3 coppie.
    for k,j in [(0,0),(53,44),(699,len(b)-1)]:
        r,R,d=a[k],b[j],t[j]-z[k]
        m=mu*r*R*quad(lambda angle:math.cos(angle)/math.sqrt(r*r+R*R+d*d-2*r*R*math.cos(angle)),0,pi)[0]
        assert abs(m/mutual(r,R,d)-1)<1e-8
    lens=n*np.hypot(2*pi*field,p)
    wire=lens.sum()+7*.60
    copper=8940*pi*(.0004)**2*wire
    pickup=30*np.hypot(2*pi*sense,.001*ds).sum()+1.
    return dict(H=H, sections=hk, field=field,A=A,M=M,L=L,Ls=Ls,B=mu*H,
        corr=M/(mu*H*A),lens=lens,wire=wire,mass=copper,pickup=pickup,
        R=.017241/(pi*.4**2)*wire,Rs=.5441*pickup,wind=n*df,windS=30*ds)
D=solve()
def adiabatic(I,seconds,T=25):
    return (1/alpha+T-20)*math.expm1(alpha*I*I*D['R']*seconds/(385*D['mass']))
if __name__=='__main__':
    print(D)
    for i in (.05,.1,.25,.5,.75,1.):
        print('I',i,'H',D['H']*i,'B',D['B']*i,'integrale',D['M']*i,'V',i*D['R'],'W',i*i*D['R'],'deltaT',*[adiabatic(i,t) for t in (10,60,600,1800)])
    for i in (2,4,6,8):
        x=solve(ns=i)
        print('sonda',30*i,*[(n,round(x[n],9)) for n in ('A','M','Rs','pickup','corr')])
    for df,ds in product((.856,.884),(.227,.239)):
        d=solve(df,ds)
        print(df,ds,'B/A',d['B'],'M',d['M'],'K',d['corr'])
