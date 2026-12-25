# Exact closure of the 256 bounded-relaxation inversion survivors

26 December 2026. This is an exhaustive test of the **256 saved** inversion survivors from the 4,356-table strict singleton-defect pilot, not of the entire 152,064-table relaxation. The pilot is documented in [the independent audit](independent-cyclic-audit.md).

## Result

| Branch of cyclic base | Pilot inversion survivors | Rejected at diagonal stage | Additional signed-cyclic rejections | Inconclusive |
|---|---:|---:|---:|---:|
| Outer-zero identity | 128 | 128 | 0 | 0 |
| Outer-zero half-turn | 128 | 128 | 0 | 0 |
| **Total** | **256** | **256** | **0** | **0** |

The 8 proper diagonal parent orientations are a subset of the 32 proper signed-cyclic orientations, so the same checked odd-offset certificate rules out each table in the broader test. No survivor reached a separate signed-cyclic saturation search. All 256 proofs were replayed under both group membership restrictions. Together with the 4,100 earlier inversion rejections, all 4,356 in the targeted pilot fail C1, **not** all 152,064 tables.

## Model and proof

The actual saved relaxed tables are used without restoring cyclic equivariance. Every table was matched against its original hard cyclic base and the specified strict two-child singleton-frame change; every parity condition and half-turn equivariance condition was checked, together with failure of full cyclic equivariance. A SHA-256 identifier of the canonical full frame table uniquely identifies each case. P0 was recomputed by independent direct cell geometry and cross-checked against the pinned upstream fixed point; all were verified again to survive inversion.

The C1 rule is unchanged for relaxed tables: for disjoint touching parents, each cross-child relative pose must be in the current language. Every even parent translation then forces its halved contact, and an odd parent translation contradicts C1. This argument uses neither cyclic equivariance of the table nor a restriction on the model's legal tile motions. Restricting the parent orientations considered only removes possible witnesses; it cannot introduce an invalid rejection.

Independent enumeration used differences of occupied unit cells to identify overlaps and differences between halo cells and occupied cells to enumerate every contact translation. It reproduced every geometric touching-child list of the bitset generator for **all 32 proper signed-cyclic rotations**, including 21,646 diagonal and 86,652 signed-cyclic templates. All 256 extracted chains were independently checked, with complete contacting-child lists and proof lengths 8–16, every intermediate parent even, and every final offset odd. All are explicit finite contradictions to C1, not evidence that tilings cannot exist under a different certificate mechanism.

## Reproduction

```bash
PYTHONPATH=.work/upstream python3 experiments/run_relaxed_pilot_closure.py --workers 6
PYTHONPATH=.work/upstream python3 experiments/audit_restricted_templates.py
python3 experiments/replay_relaxed_pilot_closure.py
```

- [Input tables and canonical identifiers](../evidence/relaxed-pilot-closure/input-tables.jsonl)
- [256 replayable diagonal certificates](../evidence/relaxed-pilot-closure/diagonal.jsonl)
- [Exact stage log](../evidence/relaxed-pilot-closure/run.log)
- [Independent geometric template check](../evidence/relaxed-pilot-closure/template-audit.log)
- [Standalone independent replay](../evidence/relaxed-pilot-closure/replay.log)
- [Remaining inconclusive cases (empty)](../evidence/relaxed-pilot-closure/remaining-inconclusive.jsonl)

The full 152,064-table family remains the next separate experiment. No C1-passing candidate or tiling is claimed.
