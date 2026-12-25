"""Predeclared 1,152-table pilot; never enumerate a new base beyond selection."""
import argparse,hashlib,itertools,json,time
from collections import Counter
from pathlib import Path
import audit_cyclic_independent as A
import fast_diagonal_exact as F
import independent_singletons_pilot as B
from audit_singleton_relaxation import singleton,ODD,HALF,defects
from full_singleton_relaxation import hash_key,read_batch

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence'/'four-hard-bases'
OLD=ROOT/'evidence'/'full-singleton-relaxation'
EXCLUDE={0,6109}
EXPECTED=1152
def require(c,m):
    if not c:raise ValueError(m)
def atomic(p,data):
    t=p.with_suffix(p.suffix+'.tmp');t.write_text(data);t.replace(p)
def dump(name,obj):atomic(OUT/name,json.dumps(obj,sort_keys=True,indent=2)+'\n')
def jsonl(name,rs):atomic(OUT/name,''.join(json.dumps(r,sort_keys=True)+'\n' for r in rs))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def select():
    # Read saved rejection metadata, not re-run any of the 152,064 tests.
    found=[];total=0
    for f in sorted((OLD/'batches').glob('*.jsonl.gz')):
        rr=read_batch(f);total+=len(rr)
        found.extend({k:r[k] for k in ('index','branch','base_index','slot','table_id','stage')} for r in rr if r['stage']=='diagonal')
    require(total==152064 and len(found)==256,'source coverage')
    bases=sorted({r['base_index'] for r in found}-EXCLUDE)
    anchors=bases[:4];require(len(anchors)==4,'four distinct bases')
    return anchors,found
def rows(anchors):
    result=[];seen=set()
    for index in anchors:
        for b in range(2):
            base=B.base_table(index,b)
            old={A.table_key(fr):s for s,fr in enumerate(defects(base))}
            require(len(old)==11,'old family count')
            for i,x in enumerate(ODD):
                for j,y in enumerate(ODD):
                    fr=dict(base);fr[singleton(0)]=x;fr[singleton(2)]=y
                    key=A.table_key(fr)
                    require(key not in seen and A.table_key(B.reconstruct(fr))==A.table_key(base),'duplicate or invalid base')
                    seen.add(key)
                    half=y==A.conjugate(HALF,x)
                    m='cyclic_control' if key==A.table_key(base) else 'strict_control' if key in old else 'new_off_halfturn'
                    require(half==(m!='new_off_halfturn'),'membership')
                    slot=old.get(key)
                    result.append({'base_index':index,'branch':['identity','halfturn'][b],
                        'choice_indices':[i,j],'table_id':hash_key(key),'membership':m,
                        'old_index':None if slot is None else (2*index+b)*11+slot,'frames':list(fr.items())})
    require(len(result)==EXPECTED and Counter(r['membership'] for r in result)=={'cyclic_control':8,'strict_control':88,'new_off_halfturn':1056},'pilot coverage')
    return result
def prepare():
    OUT.mkdir(exist_ok=True,parents=True)
    anchors,found=select();rr=rows(anchors)
    prev={r['table_id'] for r in A.read_jsonl(ROOT/'evidence'/'independent-singletons'/'tables.jsonl')}
    require(not prev.intersection(r['table_id'] for r in rr),'overlap prior pilot')
    jsonl('selection-source-diagonal.jsonl',found);jsonl('tables.jsonl',rr)
    deps=['four_hard_bases_pilot.py','independent_singletons_pilot.py','audit_cyclic_independent.py','audit_singleton_relaxation.py','fast_diagonal_exact.py','full_singleton_relaxation.py','replay_four_hard_bases.py','replay_independent_singletons_pilot.py']
    manifest={'selection_rule':'four smallest distinct indices among saved strict diagonal-stage records excluding 0,6109','source_records':152064,'source_diagonal_records':len(found),'distinct_source_bases':len({r['base_index'] for r in found}),
     'anchors':anchors,'excluded_anchors':sorted(EXCLUDE),'selected_source_records':[r for r in found if r['base_index'] in anchors],
     'selection_source_sha256':sha(OUT/'selection-source-diagonal.jsonl'),
     'raw_family_size':B.RAW,'pilot_size':len(rr),'membership_counts':dict(Counter(r['membership'] for r in rr)),
     'tables_sha256':sha(OUT/'tables.jsonl'),'code_sha256':{n:sha(ROOT/'experiments'/n) for n in deps},'wall_time_budget_seconds':300,'full_c1_trigger':'only first restricted-inconclusive table; separate 300 s budget'}
    dump('manifest.json',manifest);print('PREDECLARED',anchors,len(rr),manifest['tables_sha256'],flush=True)
def run():
    manifest=json.loads((OUT/'manifest.json').read_text())
    require(sha(OUT/'tables.jsonl')==manifest['tables_sha256'],'table digest')
    for n,h in manifest['code_sha256'].items():require(sha(ROOT/'experiments'/n)==h,'code digest '+n)
    rr=A.read_jsonl(OUT/'tables.jsonl');require(len(rr)==EXPECTED,'size')
    start=time.perf_counter();diag=F.direct_templates();cyclic=None;cache={};out=[]
    for r in rr:
        if time.perf_counter()-start>=300:break
        fr={A.freeze(v):A.freeze(p) for v,p in r['frames']};ch=A.children(fr,4)
        require(A.geometry(ch,4)==A.base_geometry(4),'actual partition')
        first=None
        for depth,P in A.language_levels(fr,4):
            if depth<2:continue
            w=A.inversion_chain(4,ch,P)
            if w:
                first='inversion-depth'+str(depth) if depth<=3 else 'inversion-fixedpoint'
                break
        if first is None:
            w,size=F.exact_diagonal(ch,P,diag)
            if w is not None:first='diagonal'
            else:
                if cyclic is None:cyclic=B.signed_cyclic_templates()
                w,size=F.exact_diagonal(ch,P,cyclic)
                first='signed-cyclic' if w is not None else 'inconclusive'
        record={k:v for k,v in r.items() if k!='frames'}
        record.update(stage=first,depth=depth,initial_language_size=len(P))
        if w is not None:
            require(A.verify_chain(4,ch,P,A.lift_chain(ch,4,w)),'direct compact proof')
            record.update(chain=w,terminal_parent=w[-1])
        else:record['restricted_language_size']=size
        if r['old_index'] is not None:
            old=B.old_record(r['old_index'],cache)
            require(old['table_id']==r['table_id'] and old['stage']==first,'strict control changed')
            record['old_stage']=old['stage']
        out.append(record)
        if len(out)%144==0:
            jsonl('results.jsonl',out)
            print('CHECKPOINT',len(out),dict(Counter(x['stage'] for x in out)),flush=True)
    jsonl('results.jsonl',out)
    jsonl('inconclusive.jsonl',[r for r in out if r['stage']=='inconclusive'])
    jsonl('untested-pilot.jsonl',rr[len(out):])
    counts=Counter((r['membership'],r['branch'],r['stage']) for r in out)
    summary={'tested':len(out),'pilot_size':EXPECTED,'untested_within_pilot':EXPECTED-len(out),'raw_family_size':B.RAW,
        'stage_counts':dict(Counter(r['stage'] for r in out)),
        'by_membership_and_branch':[{'membership':m,'branch':b,'stage':s,'count':n} for (m,b,s),n in sorted(counts.items())],
        'by_base_branch':[{'base_index':i,'branch':b,'counts':dict(Counter(r['stage'] for r in out if r['base_index']==i and r['branch']==b))} for i in manifest['anchors'] for b in ('identity','halfturn')],
        'strict_controls_matched':sum(r['membership']=='strict_control' for r in out),
        'new_exclusions':sum(r['membership']=='new_off_halfturn' and r['stage']!='inconclusive' for r in out),
        'restricted_survivors':sum(r['stage']=='inconclusive' for r in out),'C1_passes':0,'elapsed_seconds':round(time.perf_counter()-start,3)}
    dump('summary.json',summary);print('FINAL',json.dumps(summary,sort_keys=True),flush=True)
    # Full C1 branch is handled by the dedicated one-table follow-up only if needed.
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','run']);a=p.parse_args()
    (prepare if a.mode=='prepare' else run)()
