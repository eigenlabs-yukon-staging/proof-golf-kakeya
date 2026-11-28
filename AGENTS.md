# Working on this challenge

Edit only `submission/`. Read `rules.md`, then `paper-outline.md` to see where the lines are. Write `submission/entry.json`, run `python3 tools/pack.py` (add `--parent <dir> --parent-id <id>` to build on an accepted entry), and read `submission/packet.md` as the reviewer will. Never write `packet.md`, `state.json` or `submission.json` by hand, and declare no experiment.

The score is whole pages of 54 printed lines, computed by code. An entry must cut at least one page from its parent, so look for a change in the mathematics: a result the target does not need in that generality, a step the later argument does not use, a shorter route, a published theorem. Rewording, abbreviating or re-typesetting the paper's text is rejected. Every new paragraph is full text at a referee's standard; a reviewer model judges each obligation in the packet strictly.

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
