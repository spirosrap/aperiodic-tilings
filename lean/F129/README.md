# ARIADNE (F129) — complete marked registered Lean theorem

See [FINAL-THEOREM.md](FINAL-THEOREM.md) for the exact statement, model, proof structure, archive, checksums, and reproducibility instructions. The original proof and a fully source-only 735-module replay have both passed the Lean kernel. No unmarked 4D geometric monotile or priority claim is made.

```sh
python3 replay_final_proof.py evidence/f129-final-source.tar.gz /tmp/f129-clean-replay --lean /path/to/lean --workers 2
```

Requires Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Python 3, and a new empty (not yet existing) output directory. The source archive contains the complete dependency closure, including generated module sources; only Lean's Std library is external. The proof replay uses no solver, downloaded research libraries, cached project objects or native_decide trust extension. The scripts and finite input artifacts are provided to make the earlier generation and audit steps inspectable, separately from this source-only replay.
