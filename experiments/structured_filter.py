"""Run exact filter against published symmetry families. Optional argument D4, G22 or Z4."""
import sys,time,itertools
from collections import Counter
from central_inversion_filter import *
import symsearch4 as S
# Fast exact conjugation, checked against upstream's original formula.
orig=S.conj
def conj(g,p):return S.pcompose(S.pcompose(g,p),S.pinv(g))
for g in PERMS:
 for p in PERMS:
  assert conj(g,p)==orig(g,p)
S.conj=conj
for label,gens in [('D4',[(1,2,3,0),(2,1,0,3)]),('G22',[(3,1,2,0),(0,2,1,3)]),('Z4',[(1,2,3,0)])]:
 if len(sys.argv)>1 and label!=sys.argv[1]:continue
 start=time.perf_counter()
 G,orbs,opts,total=S.enumerate_assignments(gens)
 c=Counter()
 for ix,choice in enumerate(itertools.product(*opts)):
  if ix and ix%500==0: print(label,ix,'/',total,dict(c),flush=True)
  fr=S.build(orbs,opts,choice,G);ch=Chair(4,fr);P=zero_contacts(ch,2)
  if check(ch,P) is not None:c['level2']+=1;continue
  P=zero_contacts(ch,3)
  if check(ch,P) is not None:c['level3']+=1;continue
  P,_=language(ch,verbose=False)
  if check(ch,P) is not None:c['fixedpoint']+=1;continue
  c['survived']+=1
 print(label,total,dict(c),round(time.perf_counter()-start,3),flush=True)
