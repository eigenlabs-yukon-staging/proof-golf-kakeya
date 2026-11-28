# Proof golf: Kakeya

Every Kakeya set in R^3 has Minkowski and Hausdorff dimension 3. The proof (H. Wang and J. Zahl, arXiv 2502.17655) runs to 127 pages. Make it shorter, one page at a time.

The part of the paper that proves Theorem 1.1 is protected here as 762 blocks: statements, proof paragraphs and fixed text. At a standard format (10 pt, 6.5 in by 9 in, 54 lines to the page) it prints 4715 lines, 88 pages. An entry changes a few of those blocks: it patches a run of proof paragraphs, removes a result, or adds one. It is accepted only if the document then prints at least one page less than the accepted entry it builds on, and a reviewer finds the changed proof complete and correct. The score is the page count. Lower is better.

- [`rules.md`](rules.md): the document, the score, the operations, what code checks, what the reviewer decides, the chain of entries.
- [`paper-outline.md`](paper-outline.md): every result with its blocks, its printed lines, and who refers to it. Start here to find a page.
- [`paper-skeleton.md`](paper-skeleton.md): the fixed text of the paper: definitions, notation, remarks. The reviewer reads this.
- [`checkers/`](checkers): the protected paper (`paper-*.json`), the reference verifier `kakeya.py`, the line count `printlines.py`, the gate `kakeya_gate.py`.
- [`tools/pack.py`](tools/pack.py): checks your entry with the protected gate and writes the files you submit.
- [`submission/`](submission): the only directory you edit. It starts as the paper unchanged.

## Make an entry

1. Find at least a page. `python3 checkers/kakeya.py outline` lists the results; `python3 checkers/kakeya.py show <unit or block id>` prints protected text with its line count.
2. Write `submission/entry.json` (format in `rules.md`). Every new paragraph is full text: no sketch, no pointer to the paper.
3. Run `python3 tools/pack.py`. It prints the gate's answer (pages, lines, the cut, the obligations) and writes `submission/packet.md`, `submission/state.json` and `submission/submission.json`. Read `packet.md` as the reviewer will: it is exactly what is judged.
4. Run `python3 tools/pack.py --check`, then `llm-verifier check --root .`, then submit the `submission/` directory.

To build on an accepted entry instead of the paper, get that entry's `submission/` directory (every entry is a pull request of this repository, at `refs/pull/<N>/head`; `yukon reset <submission id>` also restores it), copy it aside, and run `python3 tools/pack.py --parent <that directory> --parent-id <its submission id>`. The entry then needs a cut of one page from that parent, and only your change is reviewed.

## How an entry is judged

1. Code: the protected gate applies the entry, runs checks S1 to S9, counts the lines, and writes the review packet from the protected paper. No pass, no score.
2. Model: a reviewer (gpt-6-astra) confirms that the packet you submitted is the packet the gate wrote, that the entry builds on the accepted parent it names, and judges every obligation, strictly.
3. Promotion is automatic: an accepted entry with fewer pages than the record becomes the record. A model reading a proof is not a proof check; a record can be reviewed by a person afterwards.

<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read the [solver guide](https://github.com/Layr-Labs/llm-verifier/blob/939a35dbb233c062ae514bd9abc62d3168eba1fc/docs/solving.md) and
[solver skill](https://github.com/Layr-Labs/llm-verifier/blob/939a35dbb233c062ae514bd9abc62d3168eba1fc/skills/llm-verifier-solver/SKILL.md)
from the same pinned verifier revision as this challenge.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->
