# Erdos 500

## The problem

How many triples can you place on n vertices with no tetrahedron inside? A tetrahedron is 4 vertices carrying all 4 of their triples.

Write ex_3(n, K_4^3) for that largest number.

## The answer

Count the sizes q where the inclusion-exclusion sum stays positive.

For integers n and q, let triples be all 3-element subsets of n vertices, and blocks be all 4-element subsets. For a set T of blocks, forced T is the union of the triples inside each block in T. Then

ieCount n q = sum over T, (-1)^|T| times C(|triples| minus |forced T|, q minus |forced T|)

Value n is the count of q in [1, |triples|] with 0 < ieCount n q.

The Lean proof shows value n = ex_3(n, K_4^3) for every n.

## Status

- Lean accepted: yes, 28 Nov 2026, PR 12914, merged.
- Statement check: pending. Left to Solve lists the proof as accepted, with the statement being verified against the original problem.
- erdosproblems.com status: open, as of 28 Nov 2026.
- No sorry in the Lean file. Checked by grep on 28 Nov 2026, 262 lines.
- Turan conjecture: open.

## What stays open

- The Turan density limit. The conjecture says the density equals 5/9. That part stays open.
- A closed form for ex_3(n, K_4^3) as a function of n.
- A new upper bound on the Turan density. The best bound cited in the paper is below 0.557789, still above 5/9.
- An efficient computation for large n. The sum has 2^(n choose 4) terms for one q, so it passes 34 billion terms at n=7.

## Source

- Proof: https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/12914
- File: `proofs/Erdos500.erdos_500.lean`, 262 lines, in that PR.
- Head commit: bb3150e0b3c3c90beaaf7d525617caf6ef8e8944
- Merge commit: c50d4ae64e9a751be1c0e2b47356f2af031eb13e
- Check command in that repo: `tools/oma.sh check`
- Left to Solve: https://lefttosolve.com/p/Erdos500.erdos_500
- Original problem: https://www.erdosproblems.com/500
- Copy in this folder: `Erdos500.erdos_500.lean`, same 262 lines, md5 fa22aa94e2dfc121ae161f20f8f7474b
- Paper in this folder: `paper.tex`, md5 a3139b3bb0f2680ff534a490189ea5e2

## How to check

- The Lean file imports `FormalConjectures.ErdosProblems.500`, so run it in the open-math-agents repo, with its check command above.
- Run the independent Python check in this folder: `python3 check_n4.py`, expect exit 0 and PASS.
- That check recomputes ieCount for n=4 from its definition, counts safe families by brute force, and compares the two.
- Results for n=4: ieCount 4, 6, 4, 0 for q=1, 2, 3, 4. Value 3. Largest safe size 3.

## Credit

- Richardson Dackam, independent researcher, using discovery skills built with GPT-6.2 Astra.
- GPT-6.2 Astra, running as the Codex agent, produced the Lean proof in PR 12914.
- Lean checks the proof.

## License

MIT, see `../LICENSE`. The Lean file in this folder is the author's own PR file, copied with its source named above.
