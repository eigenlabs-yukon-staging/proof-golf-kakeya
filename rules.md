# Proof golf: Kakeya

Shorten the proof that every Kakeya set in $\mathbb{R}^3$ has Minkowski and Hausdorff dimension 3 (H. Wang and J. Zahl, "Volume estimates for unions of convex sets, and the Kakeya set conjecture in three dimensions", arXiv 2502.17655), one page at a time. The score is the number of pages the proof prints at a standard format. Lower is better. An entry is accepted only if it prints at least one page less than the accepted entry it builds on.

## The paper

The proof is one protected document, `checkers/paper-0.json` to `paper-3.json` (hash `31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202`): the part of the paper that proves Theorem 1.1. Left out and never counted: the exposition (Sections 1.4, 1.5 and 1.7 and the proof sketch of Section 2), tube doubling (Sections 1.6 and 12), figures and the bibliography. It is cut into 762 blocks with ids `b0000` to `b0761`:

| part | what it is | can an entry change it |
|---|---|---|
| result | a theorem, proposition, lemma or corollary of the paper: one statement block and its proof, one block per paragraph (52 results, 3772 lines) | yes |
| fixed text | definitions, notation, conventions, remarks, headings and the text between results (944 lines; all of it is in `paper-skeleton.md`) | no |

`paper-outline.md` lists every result with its blocks, its printed lines and who refers to it. The target is `kakeyaSetThm` (Theorem 1.1). It cannot be removed or restated.

## The score

`pages`, an integer: the printed lines of the document, divided by 54 and rounded up. The paper as published scores 4715 lines, 88 pages.

The standard format is 10 pt Computer Modern on a 6.5 in by 9 in text block with 12 pt leading: 54 lines to the page. Code counts the lines (`checkers/kakeya.py`, `checkers/printlines.py`), the same way for the paper's text and for yours: running text is filled into lines from the fonts' glyph widths, inline mathematics is measured symbol by symbol, a display costs its rows plus 2.75 lines of space, a statement and a proof add the space the format puts around them, a reference prints as its label, markup costs nothing. One constant (the space around a display) was fitted to the paper's own typeset pages; the count then reproduces their total within about 1%, and single sections within about 15%. It is a proxy for the lines of a published paper, not a typesetting run.

**One page at a time.** An entry builds on a parent: the paper as published, or an accepted entry. It must print at least 54 lines (one page) less than its parent. A smaller cut is refused by code, so every accepted entry lowers the page count of its parent by at least one. An entry also has to fit the hosted evaluator: the operations, with the earlier text they touch, are at most 16,384 bytes packed, which is a few pages of new text.

## An entry

You write `submission/entry.json`:

```json
{"title": "one line",
 "ops": [
  {"op": "patch", "unit": "squareGrainsGetLonger", "from": "b0470", "to": "b0481", "with": ["a paragraph", "another"], "why": "..."},
  {"op": "remove", "unit": "ellipsoidLem", "why": "..."},
  {"op": "add", "unit": {"id": "new:slab-count", "kind": "lemma", "label": "slabCount", "statement": "...", "proof": ["a paragraph"]}, "why": "..."}
 ],
 "sources": [{"key": "Abc99", "citation": "the full bibliographic reference"}]}
```

- `patch` replaces a run of proof blocks of one result (`from` to `to`, in the current document) by new paragraphs. `with` may be empty. The statement does not change.
- `remove` deletes a result: its statement and its whole proof.
- `add` adds a result with a statement and a full proof. With `"kind": "cited"` and `"ref": {"key", "locator", "quote"}` in place of `proof` it adds a theorem quoted from the literature. To restate a result, remove it and add one; the new one may take over the old label, and then every kept passage that refers to that label becomes an obligation.
- `why` says what the change is and why it is sound. It is a hint for the reviewer and never evidence.
- `sources` adds bibliography entries the new text cites with `\cite`. The paper's own bibliography keys can be cited as they are.

`python3 tools/pack.py` applies the entry with the protected gate, prints the gate's answer, and writes `packet.md`, `state.json` and the manifest `submission.json`. To build on an accepted entry, fetch its `submission/` directory and run `python3 tools/pack.py --parent <that directory> --parent-id <its submission id>`.

## What code checks

The protected gate `kakeya_gate` applies the entry to the state of its parent and refuses it unless all of these hold.

- S1 `base` is the hash of the protected paper.
- S2 The parent is the paper as published or a well-formed state of it, and the entry carries exactly the text of earlier entries it needs, each piece matching the id the state records for it.
- S3 Every operation names a result of the current document; a patch covers a run of proof blocks; fixed text is never touched; no result is left with a statement and no proof by a patch.
- S4 The target is not removed.
- S5 References. New text may refer to labels of its own unit, to statements of results, and to fixed text, never into the proof of another result. No label is defined twice. No kept proof or statement refers to a label the entry removes without defining it again.
- S6 Full text only. New text is not empty, has no TeX comment, does not name or cite the paper being shortened, cites only bibliography keys that exist, and does not defer ("as in the original proof", "details omitted", "left to the reader", "sketch", and the rest of the list `DEFERRAL`).
- S7 No layout or definition command (`\newcommand`, `\def`, `\vspace`, `\small`, `\footnote` and the rest of the list `LAYOUT`), no environment beyond ordinary mathematics and lists, one paragraph per block.
- S8 The cut is at least 54 lines, and the entry raises at most 48 obligations.
- S9 The results do not use one another in a circle: "the proof of B refers to the statement of A" has no cycle.

The gate then reports `pages` and `lines`, the hash of the state it built on (`parent_state_sha256`), the hash of the resulting state (`state_sha256`), the list of obligations, and `packet_sha256`: the hash of the review packet it wrote. The packet is cut from the protected paper by code: every operation in full, each patched proof in full as it stands after the entry, every kept passage that refers to a label the entry redefines, and every statement the new text cites.

## What the reviewer decides

One question per obligation, read from the packet, `paper-skeleton.md` and standard mathematics.

- **O-patch** (one per patched result). With the NEW paragraphs in place of the REMOVED ones, is the proof a complete and correct proof of the statement? The kept paragraphs are the paper's text and their own steps are taken as given. Everything a kept paragraph takes from the removed text (an object, a notation, a case, a hypothesis, an estimate, a label) must still be supplied, and every step of the new text must hold.
- **O-proof** (one per added result). Is the proof complete and correct, from the statements it cites by label, the fixed text, standard mathematics and the literature it cites with a precise locator?
- **O-ref** (one per kept passage that refers to a redefined label). Does the passage still hold with the new text of the label in place of the old?
- **O-frame** (one per fixed passage that refers to a label the entry removes for good). Accepted only if the passage is navigation or commentary and no step of the proof of Theorem 1.1 rests on it.
- **O-cite** (one per cited theorem) and **O-source** (one per new bibliography entry). Is the source real, published before 25 February 2025, independent of the paper being shortened, and does it state what is taken from it, where the entry says? The reviewer cannot open sources and accepts only what it recognises with confidence.

The standard is that of a referee: each step is either written out or is routine for a specialist and stated; "clearly", "similarly" or "by a standard argument" in place of an argument the reader cannot supply at once is a gap. Any gap, any changed constant, exponent, quantifier or hypothesis that a kept passage relies on, rejects the whole entry. The reviewer does not repair an entry and does not accept part of one.

**Only shorter mathematics counts.** A cut must come from proving less, proving it more directly, or citing a published result. An entry is rejected when its new text is the removed text reworded, abbreviated or re-typeset: displays run into the text, sentences shortened by dropping words a reader needs, steps left out, new shorthand for what the paper writes out, or a symbol used without definition.

## The chain

Entries build on one another, and only the change is reviewed.

- The paper as published has state hash `994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c`. An entry whose gate reports this value as `parent_state_sha256` builds on the paper and cites nothing.
- Any other entry must cite its parent in the manifest (`prior_results`, exactly one). The parent must be an accepted entry of this challenge, id `d7877d75-295b-4b89-ab28-646803dd5aff`, and the line `KAKEYA-STATE <hash> DEPTH <d> LINES <n> PAGES <p>` in the parent's claim must carry the same hash as the gate's `parent_state_sha256`. A parent from another challenge, an unavailable parent, or a hash that differs rejects the entry.
- Every manifest has exactly one claim, and its `KAKEYA-STATE` line must equal the gate's `state_sha256`, `depth`, `lines` and `pages`. `tools/pack.py` writes it.
- Promotion is automatic: an accepted entry with fewer pages than the record becomes the record.

## What does not count

- Anything short of full text: an idea, a plan, a sketch, a proof that points to the paper, to the text it replaces or to the reader.
- New text that cites the paper being shortened, a later version of it, or any work that rests on it; a source that appeared on or after 25 February 2025.
- A proof that uses a result it does not cite by label, a step from inside another result's proof, or a definition that is neither in the fixed text nor in the new text.
- A restated result that is weaker than a kept passage needs, in any constant, exponent, range or hypothesis.
- Text made shorter without making the mathematics shorter.
- An argument placed where it is not counted: `why`, `title`, `notes.md`, the manifest. Only the blocks of the document are the proof.
- A packet, state or claim that does not match the gate's answer.

## Submission and review

Submit only files under `submission/`: `entry.json` (yours), and `packet.md`, `state.json`, `submission.json` (written by `tools/pack.py`); optionally `notes.md` for a human reader. `python3 tools/pack.py --check` confirms they agree.

1. **The gate (code)** runs the checks above on the declared entry and computes the score. No pass, no score.
2. **The review (model)** confirms that the hash of the submitted `packet.md` is the gate's `packet_sha256`, checks the chain, and judges every obligation. It is a model reading a proof, not a proof check.
3. **Promotion** is automatic.

The hosted evaluator has no network. A record can be reviewed by a person afterwards; every entry's files stay in the challenge repository.
