"""Finite, exact sanity checks for the half-cut argument, with integer labels and common time.
Run with python -B -X utf8 check-split.py. Nothing here proves any limit statement.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import runpy

base = runpy.run_path(str(Path(__file__).with_name("check-one-sample.py")))
tables, cells = base["TABLES"], base["cells"]

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

def polynomial(k, m, p):
    # Elementary symmetric sums of the list of m centred bits, with k true bits.
    return [sum(choose(k,b)*choose(m-k,j-b)*(1-p)**b*(-p)**(j-b)
                for b in range(j+1)) for j in range(m+1)]

def var(x):
    a=sum(x)/len(x)
    return sum((v-a)**2 for v in x)/len(x)

def run():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    total=tests=0
    groups=exchanges=0
    for n,ww in tables:
        w=frozenset(ww)
        beta=Q(2,n)
        data=cells(n,w)
        for r in (w,frozenset(ww[:len(w)//2+1]),frozenset(ww[1:])):
            a=w-r
            M=len(r)
            if M<2: continue
            # Compress the actual label cells for all future cuts inside this R.
            configs=Counter()
            for h,c,t in data:
                # Each centre carries its currently hitting row set, not only one chosen row.
                by_ctr={}
                for i in h: by_ctr.setdefault(c[i],set()).add(i)
                key=tuple(sorted(tuple(sorted(v)) for v in by_ctr.values()))
                configs[key]+=t
            states=[]
            p=Counter()
            g=0
            for key,t in configs.items():
                hit=frozenset(i for u in key for i in u)
                c=[frozenset(u) for u in key]
                z=len(hit&r)
                rc=sum(bool(u&r) for u in c)
                sc=sum(bool(u&a) for u in c)
                states.append((hit,c,t,sc))
                if not hit&a:
                    p[(z,rc)]+=t
                if not hit: g+=t
            assert sum(t for (k,j),t in p.items() if k==0)==g
            for m in range(1,M):
                lam=beta*m
                h=[Q(choose(M-k,m-k),comb(M,m)) for k in range(M+1)]
                pol=[polynomial(k,m,beta) for k in range(m+1)]
                mean_raw=sum((k-lam)*h[k]*t for (k,j),t in p.items())
                mean_centres=sum((j-lam)*h[k]*t for (k,j),t in p.items())
                raw=[]; folded=[]
                cutoff=3
                witnesses={}
                for selected in combinations(sorted(r),m):
                    y=frozenset(selected)
                    x=w-y
                    rest=r-y
                    D=[Q(0)]*(m+1)
                    J=K=Q(0)
                    Y=FY=F=MY=extra=Q(0)
                    FSY=FS=CA=CS=Q(0)
                    shared=dpair=Q(0)
                    EU=ED=EUD=EX=EUX=EUFS=witness=Q(0)
                    V1=EVA=EVB=EVF=Q(0)
                    for hit,cl,t,sc in states:
                        yc=sum(bool(u&y) for u in cl)
                        ac=sum(bool(u&x) for u in cl)
                        f=int(ac==0)
                        fs=int(sc==0)
                        cnt=len(hit&y)
                        for j,d in enumerate(pol[cnt]):
                            D[j]+=f*t*d
                        J+=t*f*(cnt-lam)
                        K+=t*f*(yc-lam)
                        F+=t*f; FY+=t*f*yc
                        Y+=t*yc
                        FSY+=t*fs*yc; FS+=t*fs
                        Z=max(0,ac-1)-max(0,sc-1)
                        assert Z==sum(sc<l<=ac for l in range(2,len(w)+1))
                        xc=sum(bool(u&rest) for u in cl)
                        rc=sum(bool(u&r) for u in cl)
                        probe=rc-xc
                        add=xc+f-fs
                        assert add==max(xc-1,0)+(1-fs)*int(xc>0)
                        assert 0<=probe<=yc and f*probe==f*yc
                        assert not probe*add or len(cl)>=2
                        EU+=t*probe; ED+=t*add; EUD+=t*probe*add
                        EX+=t*xc; EUX+=t*probe*xc; EUFS+=t*probe*fs
                        v=len(cl)-ac
                        assert f*v==f*yc and 0<=v<=probe
                        assert not v*Z or len(cl)>=3
                        V1+=t*v; EVA+=t*v*ac; EVB+=t*v*max(0,ac-1); EVF+=t*v*f
                        if f and 2<=len(hit&r)<=cutoff:
                            witness+=t*(rc-1)
                        MY+=t*yc*Z
                        extra+=t*Z
                        CA+=t*ac; CS+=t*sc
                        common=sum(bool(u&y) and bool(u&x) and not (u&a) for u in cl)
                        shared+=t*common
                        dpair+=t*(yc*(ac-sc)-common)
                    assert J==D[1]
                    assert J>=K and FY-Y*F>=K
                    assert EUD-EU*ED==K+(lam-EU)*F+(EUX-EU*EX)-(EUFS-EU*FS)
                    assert EVF-V1*F==(EVB-V1*(CA-1+F))-(EVA-V1*CA)
                    assert witness>=0 and K>=witness-g-max(0,lam-1)
                    for prev,val in witnesses.items():
                        if len(prev-y)==1:
                            assert abs(witness-val)<=beta*(cutoff-1)
                            exchanges+=1
                    witnesses[y]=witness
                    assert FY-Y*F == (MY-Y*extra)-shared-(dpair-Y*(CA-CS))+(FSY-Y*FS)
                    assert g==sum((-1)**j*(1-beta)**(m-j)*D[j] for j in range(m+1))
                    coeff=[sum((-beta)**j*choose(m-s,j) for j in range(4-s)) for s in range(min(m,3)+1)]
                    assert g>=sum((-1)**j*c*D[j] for j,c in enumerate(coeff))
                    raw.append(J);folded.append(K)
                    total+=1
                assert sum(raw)/len(raw)==mean_raw
                assert sum(folded)/len(folded)==mean_centres
                assert sum(witnesses.values())/len(witnesses)==sum(
                    (j-1)*h[k]*t for (k,j),t in p.items() if 2<=k<=cutoff)
                cap=max((j+2)**2*Q(m,len(r))**j for j in range(1,1+len(r)))
                assert var(raw)<=Q(16,n)*cap
                assert var(folded)<=Q(16,n)*cap
                tests+=1
            groups+=1
    print("Common-time exact checks only:",len(tables),"tables,",groups,"residuals,",
          tests,"sample-size tests,",total,"cuts,",exchanges,"exchange checks. No limit assertion.")

if __name__=="__main__": run()
