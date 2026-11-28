# Verification, Erdos 500

Checked 28 Nov 2026.

## Lean

- PR 12914 in GuillaumeBAUD-coder/open-math-agents, merged 28 Nov 2026.
- Left to Solve lists the proof as accepted, statement being verified, 98 points, $500 Erdos prize.
- The $500 prize is offered by Paul Erdos, paid by them, not by Left to Solve.
- File in this folder matches the PR file at head commit bb3150e0b3c3c90beaaf7d525617caf6ef8e8944, 262 lines.
- Grep for sorry, admit, and axiom found no matches in the file.
- The axiom print was not reproduced in this folder, because the file needs FormalConjectures and the open-math-agents harness to run.
- The upstream checker is the evidence for Lean acceptance, not a run in this folder.

## Independent Python check

- File: `check_n4.py`, log: `check_n4.log`
- Command: `python3 check_n4.py`
- Result: PASS, exit 0.
- n=4, triples=4, blocks=1.
- q=1, ieCount=4, safeCount=4.
- q=2, ieCount=6, safeCount=6.
- q=3, ieCount=4, safeCount=4.
- q=4, ieCount=0, safeCount=0.
- Value=3. Largest safe size by brute force=3.

## Paper

- File: `paper.tex`, 305 lines in the source paper draft, md5 a3139b3bb0f2680ff534a490189ea5e2.
- Title: An Exact Inclusion-Exclusion Formula for the Tetrahedron Extremal Count.
- The paper states its limits on page 1: no 5/9 asymptotic, no closed form, no new upper bound, Turan conjecture open, statement verification pending.

## Sources

- https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/12914
- https://lefttosolve.com/p/Erdos500.erdos_500
- https://www.erdosproblems.com/500
