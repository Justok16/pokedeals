import json,sys,collections,csv
S=sys.argv[1];C=json.load(open(S+'/cat.json'));A=json.load(open(S+'/dns1.json'));B=json.load(open(S+'/dns.json'))
mort={h for h in B if B[h]==[3,3] and A.get(h)==[3,3]};print('morts 2 passes',len(mort),'exemples',sorted(mort)[:6],sorted(mort)[900:906])
def dep(cp):
    if cp.startswith(('97','98')): return cp[:3]
    if cp.startswith('20'): return '2A' if cp[:3] in('200','201') else '2B'
    return cp[:2]
T=collections.defaultdict(collections.Counter)
for s,(cp,c,h) in C.items():
    d=dep(cp) if len(cp)==5 else '??'
    k='mort' if (c=='propre' and h in mort) else c
    for x in (d,'FR'): T[x][k]+=1;T[x]['n']+=1
def line(d):
    t=T[d];sans=t['aucun']+t['annuaire']+t['reseau']+t['invalide'];return d,t['n'],t['aucun'],t['annuaire'],t['reseau']+t['invalide'],sans,round(100*sans/t['n'],1),t['mort'],round(100*(sans+t['mort'])/t['n'],1),t['gratuit'],t['propre']
print('dep n aucun annuaire reseau SANS % mort %total gratuit vivant');print(line('FR'));print(line('16'))
L=[line(d) for d in T if d!='FR'];print(len(L),[l for l in L if len(l[0])>2 or l[0]=='??'])
M=sorted([l for l in L if l[1]>=100],key=lambda l:-l[6]);print(len(M));[print(l) for l in M[:12]];print('...');[print(l) for l in M[-12:]]
json.dump({l[0]:l for l in L+[line('FR')]},open(S+'/dep.json','w'))
import statistics
