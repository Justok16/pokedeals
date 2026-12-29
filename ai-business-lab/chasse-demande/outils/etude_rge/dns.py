import json,sys,time,threading,concurrent.futures as F,requests,os,collections
S=sys.argv[1];C=json.load(open(S+'/cat.json'));H=sorted({v[2] for v in C.values() if v[1]=='propre'})
P=S+'/dns.json';D=json.load(open(P)) if os.path.exists(P) else {}
t0=time.time();loc=threading.local()
def q(h):
    if not hasattr(loc,'s'): loc.s=requests.Session()
    out=[]
    for n in (h,'www.'+h):
        st=-1
        for k in range(4):
            try:
                r=loc.s.get('https://dns.google/resolve',params={'name':n,'type':'A'},timeout=10)
                if r.status_code==200: st=r.json()['Status'];break
            except Exception: loc.s=requests.Session()
            time.sleep(.5*(k+1))
        out.append(st)
        if st==0: break
    return h,out
T=[h for h in H if h not in D or -1 in D[h]]
with F.ThreadPoolExecutor(32) as ex:
    fs=[]
    for i,(h,o) in enumerate(ex.map(q,T)):
        D[h]=o
        if i%2000==0: print(i,len(T),round(time.time()-t0),flush=True);json.dump(D,open(P,'w'))
json.dump(D,open(P,'w'));print(len(D),collections.Counter(str(o) for o in D.values()),round(time.time()-t0))
