"""Independent direct materialized patches for 48 declared parameter points.
Only evaluate 3 frozen recipe contacts each; no new closure or address finder."""
import json,itertools,hashlib
from pathlib import Path
from collections import Counter,defaultdict
import verify_address_variation as D
import verify_four_contact_guard_fiber as V
import verify_three_key_recipes as S

ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'alternating-recipe-dependencies'
P_DOMAIN=tuple(p for p in itertools.permutations(range(4)) if V.parity(p)==1)
ALT=((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0))
def need(c,m):
    if not c:raise ValueError(m)
def frame(p,a):
    odd=[r for r in itertools.permutations(range(4)) if V.parity(r)==-1]
    fr={'0':(0,1,2,3)}
    for v,q in [((0,0,0,0),(0,1,2,3)),((0,0,0,1),(0,1,3,2)),((0,0,1,1),p),
                ((0,1,0,1),a),((0,1,1,1),(0,1,3,2))]:
        for k in range(4):
            w=tuple(v[(i-k)%4] for i in range(4));r=tuple((q[(i-k)%4]+k)%4 for i in range(4))
            need(w not in fr or fr[w]==r,'orbit stabilizer');fr[w]=r
    fr[(1,0,0,0)]=odd[5];fr[(0,0,1,0)]=odd[1];return fr
def pstate(s,m):
    a,b=s
    return tuple(-i-1 if i in s else i+1 for i in range(4)),tuple(m if i==a else 0 for i in range(4))
def mul(a,b):return V.compose((a,V.Z),(b,V.Z))[0]
def inv(a):return V.inverse((a,V.Z))[0]
def apply(g,v):return tuple((1 if x>0 else -1)*v[abs(x)-1] for x in g)
def ev(w,a):
    M=tuple(i+1 for i in a);H=V.I
    for x in w:H=mul(H,M if x==1 else tuple(x))
    return H
def ex(e,a):
    out=V.Z
    for w,v in e:out=V.add(out,apply(ev(w,a),v))
    return out
def main():
    recipes=json.loads((E/'three-key-address-recipes'/'recipes.json').read_text())
    m=json.loads((OUT/'manifest.json').read_text())
    need(hashlib.sha256((E/'three-key-address-recipes'/'recipes.json').read_bytes()).hexdigest()==m['recipe_sha256'],'recipe hash')
    rows={(r['key'],r['p_slot'],r['alt_slot']):r for r in json.loads((OUT/'cases.json').read_text())}
    fp={(r['key'],r['p_slot']):r for r in json.loads((OUT/'footprints.json').read_text())}
    counts=Counter();failed_avail=Counter();geo=[];seen=set();activation=0
    witness_sets=defaultdict(list);baseline_geometry={}
    for k,p in enumerate(P_DOMAIN):
        for l,a in enumerate(ALT):
            fr=frame(p,a);ch=V.children(fr);P={m:D.materialize(ch,m) for m in (1,2,3)}
            # Check actual panel dependencies for the fixed activation paths.
            req=V.requirements(ch,pstate((0,1),1))
            need(pstate((0,1),1) in req and pstate((0,2),1) in req,'R1 fixed states')
            need(pstate((0,3),1) in V.requirements(ch,pstate((0,2),1)),'R² fixed state')
            for spec in recipes:
                key=spec['key'];row=rows[key,k,l];f=fp[key,k];s,v=tuple(spec['state']),tuple(spec['outer_v'])
                need(s in ((0,2),(0,3)) and row['active'],'activation');activation+=1
                w=tuple(1-x if i==s[0] else x for i,x in enumerate(v))
                q=V.rel(ch[1+V.U.index(v)],V.compose(pstate(s,4),ch[1+V.U.index(w)]))
                need(V.freeze(row['required_pose'])==q,'required pose')
                br=next(z for z in spec['branches'] if z['value']==p[spec['axis']]);depth,j=br['depth'],br['omitted']
                digits=[S.digit(z,p) for z in br['digits']]
                z=list(digits);z.insert(j,None);L=z[:depth];R=z[depth:]
                infleft=j==depth-1;known=tuple(R if infleft else L);prefix=tuple((L if infleft else R)[:-1])
                known_anchor=P[depth][0][P[depth][1][known]][1]
                need(known_anchor==tuple(row['known_anchor'])==ex(f['known_anchor_expr'],a),'known anchor word')
                pair,tau=S.infer(ch,P,depth,j,digits)
                need(tau==tuple(row['inferred_translation'])==ex(f['inferred_translation_expr'],a),'tau expression')
                if pair is None:
                    status='invalid_inferred_translation';actual=None;panel=None
                    need(tau not in [t for _,t in ch],'invalid child false')
                else:
                    left,right=pair;pos,idx,panels,_=P[depth];Lpose,Rpose=pos[idx[left]],pos[idx[right]]
                    need(Lpose[1]==Rpose[1]==tuple(row['anchor']) and left==tuple(row['left']) and right==tuple(row['right']),'inferred address')
                    actual=V.rel(Lpose,Rpose);panel=panels.get((idx[left],idx[right]))
                    need(actual==V.freeze(row['actual_pose']),'relative')
                    res=mul(actual[0],inv(q[0]))
                    need(ev(row['rotation_residual'],a)==res,'residual word')
                    status='valid' if actual==q and panel is not None else 'wrong_relative_frame'
                    if status=='valid':need(panel is not None,'missing panel')
                need(status==row['status'],'status discrepancy')
                # Query only the required contact in the two materialized
                # patches. This is not a search for a replacement witness.
                occurs2=q in P[2][3];occurs3=q in P[3][3]
                # Intersect already-materialized target address pairs across
                # the four alternating values; no new table or target.
                for m in (2,3):
                    pos,idx,pan,contacts=P[m];rev={i:a for a,i in idx.items()}
                    ws={(rev[i],rev[j]) for i,j in contacts.get(q,[])}
                    witness_sets[key,k,m].append(ws)
                    if l==0:baseline_geometry[key,k,m]={pair:(pos[idx[pair[0]]],pos[idx[pair[1]]],pan[idx[pair[0]],idx[pair[1]]]) for pair in ws}
                if status!='valid':failed_avail[('L2' if occurs2 else 'L3-only' if occurs3 else 'missing-L3')]+=1
                counts[status]+=1;seen.add((key,k,l))
                geo.append({'key':key,'p_slot':k,'alt_slot':l,'status':status,'target_occurs_L2':occurs2,'target_occurs_L3':occurs3,
                            'actual_panel':panel,'inferred_translation':tau})
        print('PATCH GROUP PASS p slot',k,flush=True)
    need(len(seen)==144 and activation==144,'coverage')
    (OUT/'direct-patch-results.json').write_text(json.dumps(geo,sort_keys=True,indent=2)+'\n')
    replacement=[];depth_counts=Counter()
    for key in (6,10,11):
        for k in range(12):
            rec={'key':key,'p_slot':k,'intersection_counts':{},'support_free_counts':{}}
            for m in (2,3):
                sets=witness_sets[key,k,m];need(len(sets)==4,'four-value geometry coverage')
                common=set.intersection(*sets)
                free=sorted(pair for pair in common if not set(pair[0]+pair[1])&{6,11})
                rec['intersection_counts'][m]=len(common);rec['support_free_counts'][m]=len(free)
                if free and 'depth' not in rec:
                    pair=free[0];left,right,panel=baseline_geometry[key,k,m][pair]
                    rec.update(depth=m,left=pair[0],right=pair[1],left_pose=left,right_pose=right,required_pose=V.rel(left,right),baseline_panel=panel)
            need('depth' in rec,'no shared support-free L2/L3 address')
            depth_counts[rec['depth']]+=1;replacement.append(rec)
    (OUT/'common-support-free-witnesses.json').write_text(json.dumps(replacement,sort_keys=True,indent=2)+'\n')
    result={'table_points':48,'recipe_instances':144,'status_counts':dict(counts),'all_active':activation,
       'failed_recipe_target_availability':dict(failed_avail),'all_targets_occur_L2':sum(r['target_occurs_L2'] for r in geo),
       'common_support_free_depth_counts':dict(depth_counts),'scope':'direct level-1/2/3 patches; only three prescribed targets per point; target-address intersections from materialized patches, no closure or wider candidate search'}
    (OUT/'independent-check.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print('PASS independent direct patches',json.dumps(result,sort_keys=True),flush=True)
if __name__=='__main__':main()
