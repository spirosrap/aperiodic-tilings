"""Targeted, direct-cell source and dependency replay for table 134419.
No family enumeration or full scan. Only the one saved frame table.
"""
import json,hashlib
from pathlib import Path
from collections import defaultdict
import audit_cyclic_independent as A
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/'evidence'/'full-singleton-relaxation'/'representative-witness.json'
OUT=ROOT/'evidence'/'formal-c1'
def need(c,m):
    if not c:raise ValueError(m)
def fmt(x):return '('+','.join(map(str,x))+')'
def pstr(p):return f'[{",".join(map(str,p[0]))}]; {fmt(p[1])}'
def patch_paths(ch,k):
    nodes=[((),(A.eye(4),(0,)*4))]
    for level in range(k,0,-1):
        nxt=[]
        for path,(g,t) in nodes:
            for j,(h,u) in enumerate(ch):
                nxt.append((path+(j,),(A.mul(g,h),A.add(t,A.act(g,A.times(2**(level-1),u))))))
        nodes=nxt
    return nodes
def find_sources(ch,base):
    sources={}
    for k in range(1,5):
        nodes=patch_paths(ch,k);owner=A.geometry([pose for _,pose in nodes],4)
        for x,i in owner.items():
            for d in A.directions(4):
                y=A.add(x,d);j=owner.get(y)
                if j is None or j==i:continue
                pa,aa=nodes[i];pb,bb=nodes[j]
                rel=A.relative(aa,bb)
                if rel in base and rel not in sources:
                    sources[rel]={'level':k,'path_A':pa,'path_B':pb,'pose_A':aa,'pose_B':bb,'cell_A':x,'cell_B':y}
        if set(sources)==base:break
    need(set(sources)==base,'could not locate every actual base contact in finite patches')
    return sources
def main():
    OUT.mkdir(exist_ok=True,parents=True)
    w=json.loads(W.read_text())
    need(w['record']['index']==134419,'wrong target table')
    fr={A.freeze(k):A.freeze(v) for k,v in w['full_frames']};key=A.table_key(fr)
    h=hashlib.sha256(json.dumps(key,separators=(',',':')).encode()).hexdigest()
    need(h==w['record']['table_id'],'frame ID discrepancy')
    ch=A.children(fr,4);P0=A.full_language(fr,4)
    need(P0==set(A.freeze(w['P0'])) and len(P0)==110,'P0 mismatch')
    chain=tuple((A.freeze(s['parent_signed_axes']),tuple(s['translation']),tuple(map(tuple,s['touching_child_pairs']))) for s in w['steps'])
    need(A.verify_chain(4,ch,P0,chain),'proof replay failed')
    base=set()
    for g,t,pairs in chain:base.update(A.requirements(4,ch,g,t)&P0)
    ids={p:f'b{i+1:02d}' for i,p in enumerate(sorted(base))}
    sources=find_sources(ch,base)
    P=set(P0);derived={};steps=[]
    for i,(g,t,pairs) in enumerate(chain,1):
        required=A.requirements(4,ch,g,t)
        need(required<=P,'unavailable dependency')
        needed_ids={p:(ids[p] if p in P0 else derived[p]) for p in sorted(required)}
        details=[]
        B=A.transformed(ch,g,t)
        for a,b in pairs:
            aa,bb=ch[a],B[b]
            ca,cb=A.cells(*aa,4),A.cells(*bb,4)
            panel=min((x,A.add(x,d)) for x in ca for d in A.directions(4) if A.add(x,d) in cb)
            p=A.relative(aa,bb)
            details.append({'child_A':a,'child_B':b,'pose_A':aa,'pose_B':bb,'cell_A':panel[0],'cell_B':panel[1],
                            'relative_pose':p,'dependency':needed_ids[p],'reverse_dependency':needed_ids[A.revert(p)]})
        forced=None
        if i<len(chain):
            need(not any(x%2 for x in t),'premature odd offset')
            q=(g,tuple(x//2 for x in t));forced=q
            for p,label in [(q,f'q{i}'),(A.revert(q),f'q{i}^-1')]:
                if p not in P:derived[p]=label
                P.add(p)
        else:need(any(x%2 for x in t),'final parent translation aligned')
        steps.append({'step':i,'parent_pose':(g,t),'required':[{'pose':p,'source':label} for p,label in needed_ids.items()],
                      'forced_pose':forced,'touching_child_pairs':details})
    report={'table_id':h,'P0_count':len(P0),'base_count':len(base),'base_contacts':[{'id':ids[p],'relative_pose':p,**sources[p]} for p in sorted(base)],'steps':steps,'claim':'C1 contradiction in fixed marked lattice model'}
    (OUT/'trace-134419.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS table 134419, P0=110, base contacts',len(base),'finite patch levels',dict(__import__('collections').Counter(s['level'] for s in sources.values())))
    for s in steps:print('STEP',s['step'],'parent',pstr(s['parent_pose']),'requires',', '.join(r['source'] for r in s['required']),'forced',pstr(s['forced_pose']) if s['forced_pose'] else 'ODD OFFSET')
    print('BASE CONTACTS')
    for p in sorted(base):
        s=sources[p];print(ids[p],pstr(p),'level',s['level'],'paths',s['path_A'],s['path_B'],'poses',pstr(s['pose_A']),pstr(s['pose_B']),'panel cells',s['cell_A'],s['cell_B'])
if __name__=='__main__':main()
