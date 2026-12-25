"""Summarize *saved* four-hard-base witness dependencies only; no search."""
import json
from collections import Counter,defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidence'/'four-hard-bases'
def read(n):return [json.loads(l) for l in (E/n).read_text().splitlines() if l]
def freeze(x):return tuple(freeze(y) for y in x) if isinstance(x,list) else x
def need(x,m):
    if not x:raise ValueError(m)
def main():
    result=read('results.jsonl');struct=read('witness-structure.jsonl');hard=read('expanded-hard-witnesses.jsonl')
    need(len(result)==len(struct)==1152 and len(hard)==32,'complete saved batch required')
    inv=[r for r in struct if r['stage']=='inversion-depth2'];diag=[r for r in struct if r['stage']=='diagonal']
    need(len(inv)==1120 and len(diag)==32,'stage coverage')
    rr=defaultdict(list)
    for r in result:
        if r['stage']=='diagonal':rr[r['base_index'],r['branch']].append(r['choice_indices'])
    rectangle=[[5,1],[5,6],[10,1],[10,6]]
    need(len(rr)==8 and all(sorted(v)==rectangle for v in rr.values()),'hard rectangle changed')
    g=(-1,-2,3,4);pairs=((1,1),(2,2),(3,3),(4,4))
    need(all(freeze(r['terminal_parent'][0])==g and freeze(r['terminal_child_pairs'])==pairs for r in diag),'terminal geometry')
    need(all(freeze(r['terminal_child_pairs'])==((1,1),) and r['chain_length']==3 for r in inv),'inversion geometry')
    common=set.intersection(*[set(freeze(r['chain_parent_poses'][:-1])) for r in diag])
    signatures=defaultdict(set);counts=Counter()
    for r in hard:
        row=r['table'];step=r['steps'][-1]
        j=row['choice_indices'][1];key=(row['branch'],j)
        need(freeze(step['T'])==((1,0,0,0) if j==1 else (0,1,0,0)),'terminal axis')
        signatures[key].add(freeze(step['requirements']));counts[key]+=1
    need(len(signatures)==4 and all(len(v)==1 for v in signatures.values()) and set(counts.values())=={8},'terminal requirement signature')
    out={'saved_witnesses':len(struct),'inversion':{'count':len(inv),'first_face_translations':[{'T':t,'count':n} for t,n in sorted(Counter(freeze(r['chain_parent_poses'][0][1]) for r in inv).items())],
            'all_chain_length':3,'all_terminal_child_pairs':[[1,1]]},
       'diagonal':{'count':len(diag),'hard_rectangle':rectangle,'blocks':len(rr),'terminal_G':g,'terminal_pairs':pairs,
        'chain_lengths':dict(Counter(r['chain_length'] for r in diag)), 'common_nonterminal_parent_poses':sorted(common),
        'terminal_signatures':[{'branch':b,'e2_choice':j,'count':counts[b,j],'requirements':next(iter(v))} for (b,j),v in sorted(signatures.items())]},
       'scope':'Exact summary of saved certificates only; no inference about untested tables or necessary uniqueness of the selected witnesses.'}
    (E/'structure-summary.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print('PASS structural summary; no search',json.dumps(out,sort_keys=True))
if __name__=='__main__':main()
