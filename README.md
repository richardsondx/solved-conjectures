# Solved conjectures

Lean 4 checks of solved math problems, with GPT-6.2 Astra as the research partner.

Each problem lives in its own folder. Each folder holds the Lean proof, a paper that explains it, and an independent check in Python.

Lean checks a proof before we call it proved. A preprint is a preprint. A peer reviewed paper is a peer reviewed paper. An axiom is an axiom.

## Method

- Research model: GPT-6.2 Astra, via OpenRouter as `openai/gpt-6.2-astra`
- Proof checker: Lean 4, with Mathlib where it is needed
- Rule: no `sorry` in a file we call verified
- Rule: every folder says what it proves and what it leaves open
- Rule: every folder names its source, with a date and a link

## Results

- Erdos 500, tetrahedron extremal count: Lean accepted, statement check pending. See `erdos-500`.
- The answer is an exact formula for every finite n, by counting sizes q where an inclusion-exclusion sum stays positive.
- For n=4, the formula gives 3.
- The 5/9 limit stays open. No closed form is given. No new upper bound is given.

## What counts as done

- The exact statement is written in Lean.
- Lean accepts it with no `sorry`.
- The folder README says proved, with the date and the Lean version, only when the full claim meets that bar.
- Anything less is labelled with its exact status, for example Lean accepted, statement check pending.

## How to check a result

- Read its folder README first, it states the exact claim and the status.
- Run the independent check in that folder, expect exit 0.
- Follow the Lean link in that folder, it names the repo and the check command that accepted the proof.
- A Lean file that imports another library needs that library to run, and its folder says so.

## Author

Richardson Dackam is an independent researcher in Toronto, Canada.

- LinkedIn: https://linkedin.com/in/richardsondx
- X: https://x.com/RichardsonDx

## License

MIT, see `LICENSE`.
