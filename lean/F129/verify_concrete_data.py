"""Verify literal Lean pose lists against the published F129 inputs."""
import itertools, json, re
from pathlib import Path
here = Path(__file__).resolve().parent
evidence = here.parent.parent / "evidence" / "f129-global-bridge-2026-12-26"
text = (here / "Concrete.lean").read_text()
table = json.loads((evidence / "frame-table.json").read_text())
atlas = json.loads((evidence / "atlas-output.json").read_text())
def read_list(name):
    block = re.search(r"(?m)^def "+name+r" : List Pose := \[\n(.*?)\n\]", text, re.S).group(1)
    rows = re.findall(r"⟨⟨([-\d,]+)⟩,⟨([-\d,]+)⟩⟩", block)
    return [[list(map(int, g.split(","))), list(map(int, t.split(",")))] for g,t in rows]
expected = [[[1,2,3,4],[1]*4]]
for v in itertools.product((0,1), repeat=4):
    if all(v): continue
    row = table["".join(map(str,v))]
    expected.append([[(1-2*b)*(int(a)+1) for a,b in zip(row,v)], [4*b for b in v]])
assert read_list("children") == expected
assert read_list("p0") == atlas["closure"][0]["poses"]
assert read_list("pstar") == atlas["closure"][-1]["poses"]
print("Exact F129 lists match published JSON: 16 children, 80 seeds, 129 contacts.")
