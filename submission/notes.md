# Signed zero rate, with the sticky factorization done inline by random shifts (depth 3, 36 pages): revision that also retires existsTwoScaleGrainsLem

This is a depth-3 entry built on accepted entry `f6e90306-86f3-4e1b-81e3-5e890eaa1dbb` (77 pages, 4124 printed lines).
The gate reports **1937 lines, 36 pages**, a cut of 2187 lines, with **44 obligations**: 2 O-proof, 1 O-patch and 41 O-ref.
On its own it does not beat the record. It is the intermediate step of a two-entry chain whose terminal entry, measured locally on this state, prints **1242 lines = 23 pages** (the 23-page limit is 1242). That beats the current best accepted state, 24 pages (`d76c6d5b`).
The terminal entry is submitted separately once this one is accepted, because the hosted intake needs an accepted parent.

## Why a new depth-3 state was needed

The 24-page state `d76c6d5b` is at depth 4, and depth-5 entries fail at hosted intake. A 23-page result therefore has to come from a new depth-3 state followed by one terminal entry.

A terminal entry may raise at most 48 obligations. In practice they are all O-frames, one per fixed passage that refers to a label removed for good.

The old route (`f6e90306` → `b3b77708` → `d76c6d5b`) used 47 O-frames in its terminal entry and stopped at 1284 lines. Getting to 1242 lines (23 pages) needs two things:

1. Shorter new text in the depth-3 state.
2. A depth-3 state whose dead units need fewer O-frames per removed line in the terminal entry.


## What is new relative to the accepted sibling `15b1965f`

This entry is identical to the accepted depth-3 entry `15b1965f-1a3e-4272-9e6a-cd785a5783df` (same parent `f6e90306`, same 41 obligations), with one addition: it removes Lemma `existsTwoScaleGrainsLem` and lets the signed theorem take over its label. This adds 3 O-ref obligations, for 44 in total.

Why: the terminal entry built on `15b1965f` (`a118905e`) was accepted on 47 of its 48 O-frames. It was rejected on `GuthGrainsProp@b0394`, the passage "apply Proposition GuthGrainsProp to each re-scaled set". That passage motivates Corollary `grainsDecompFromBroadCor`, which that terminal entry had to keep to stay within the 48-obligation cap. Retiring `existsTwoScaleGrainsLem` here frees 3 O-frames in the terminal entry, which can then remove `grainsDecompFromBroadCor` as well. b0394 is then only commentary about removed material.

### The hosted label `existsTwoScaleGrainsLem`

The statement of `new:signed` now ends with
"\label{existsTwoScaleGrainsLem}Cited as Lemma \ref{existsTwoScaleGrainsLem}, alternative (B) is called (C)."

The old Lemma `existsTwoScaleGrainsLem` says: assuming E(σ,ω), for ε>0 there are α, η, κ such that every δ^η-dense shading with CKT, FS ≤ δ^{-η} satisfies
- (A) the volume bound with δ^{ω-α}, or
- (C) a scale ρ in [δ^{1-ω/100}, δ^{ω/100}], a δ^ε refinement, a balanced partitioning cover, and a robustly dense two-scale grains decomposition with c ≳ (ρ/δ)(#T_ρ/#T).

The signed theorem gives this dichotomy unconditionally. Its conclusion (A) is (volumeLowerBoundConclusionA) with α = ω/2. In fact (A) always holds, so the disjunction holds trivially. Its structural alternative (B) carries the refinement, the balanced partitioning cover, the grains (items (i), (iii)), the cover estimate on c (item (iv)) and the scale range (item (v)), with ζ in the role of ε. The hypothesis E(σ,ω) is not needed, so the new statement is not weaker than the old in any hypothesis, constant, exponent or range.

The kept passages that refer to the label, and so become O-refs:

- **b0399** (remark): "the Conclusions of Lemma existsTwoScaleGrainsLem are labelled (A) and (C), rather than (A) and (B)". The sentence added to the statement fixes this naming: cited under this label, the alternatives are (A) and (C). The name (B) is kept for the other hosted labels (`grainsDecomposition`, passage b0423), which compare item by item with Conclusion (B).
- **b0400** (navigation): the lemma is the starting point of the iterative process of Section twoScaleGrainsDecompIntro. It still is: its alternative gives the initial grains decomposition, and in this state conclusion (A) holds outright anyway.
- **b0402** (navigation): the Moves are applied to "the two-scale grains decomposition that we obtained from Lemma existsTwoScaleGrainsLem". The alternative (C) provides exactly such a decomposition.

No kept proof cites `existsTwoScaleGrainsLem`: in the parent `f6e90306` only these three commentary passages refer to it.

### Effect on the terminal entry

Measured locally on this state, the terminal entry is the same removal list as `a118905e`, with two changes:
- it no longer removes `existsTwoScaleGrainsLem` (removed here), which frees its 3 O-frames b0399, b0400, b0402;
- it also removes Corollary `grainsDecompFromBroadCor` (7 printed lines), whose frames are b0392, b0396, b0397.

The result is **1242 lines = 23 pages** with exactly 48 O-frames. Once `GuthGrainsProp` and `grainsDecompFromBroadCor` are both gone, b0394 is a remark about removed material.

## What this entry does (relative to its parent `f6e90306`)

The operations are those of the accepted entry `b3b77708` (same parent), with the changes below. Everything is new text added or rewritten by this entry.

### 1. New theorem `new:signed` (labels `signed`, `zeroRate`, and the interface labels it already carried in `b3b77708`)

The proof follows the signed-exponent strategy of `b3b77708`:
- the conditional estimate A(s) and critical sequences;
- for each sign, the supremum ξ\* of signed population exponents;
- the three-gap decomposition with the attachment criterion and the volume comparison;
- thinning to subpower absolute error;
- the least-rate argument.

Changes:

- **Trichotomy statement.** As in the 24-page chain, the Frostman trichotomy is no longer stated as a separate claim. The high case of the gap decomposition is used directly: in the high sign, D = d^{-ξ\*+o(1)} is in the high case, and its gain contradicts the middle infimum.
- **Sticky factorization inline.** The former separate proposition `new:canonical-sticky-tree` translated the installed mesh by shifts produced by the translation lemma `findingGoodRotationManyFamilies`. It is replaced by a direct random-shift argument inside the proof of `signed`, used for the absolute short-gap case of the low sign:
  - At level j draw A_j = ⌈r_{j-1}²/(k_j r_j²)⌉ independent horizontal shifts, uniform in a disk of radius c₀r_{j-1}, shared by all sibling lists.
  - A shifted cylinder lies in a convex test Q only if its axis does. Averaging over shift and height gives probability O(|Q|/(c₀r_{j-1})²), so the mean shifted count is ≲ |Q|/r_j².
  - Each single shift adds at most the list's subpower absolute error times |Q|/r_j².
  - Rounding John boxes on δ-nets gives polynomially many tests. Chernoff and a union bound over these tests and over the O(δ^{-4}) lists keep every shifted absolute test at O(log(1/δ)) times subpowers.
  - The rest is as before: phase selection, composition by `phaseProduct`, conversion by `centeredModels`, then Theorem `WZThm52` on the round family divided by the number of translations (≲ δ^{-o(1)}/D). This gives |U| ≳ δ^{s/2+o(1)} D, which contradicts criticality.

  The label `factorizationProp` moves to the statement of `signed`. Its three kept passages are navigation: "It remains to prove…", "We begin with a single-scale version…" and "We are now ready to prove…". The factorization they announce is now carried out inside that proof.
- **Thinning step.** The rounding of convex tests is shared with the random-shift step instead of being repeated.
- The final paragraph (from `d76c6d5b`) derives E(σ,0), D(σ,0), the equivalence, and the entering volume conclusion directly from A(0) of Lemma `prismBound`.

### 2. `new:owned-factors-with-extremes` (labels `assignedFactoring`, `factoringConvexSetsProp`)

Same statement and argument as in `b3b77708` (peeling hulls by maximal density, dyadic pigeonholing, Markov, graph pruning by `graphRefinementLemma`), written as one paragraph.

### 3. Kept as in the parent instead of changed

- `PropALLbPropGen` is **not** patched, and `frostmanSlabTransitiveUnderCovers` is **not** removed. Both units are dead after this entry: nothing on the path to Theorem 1.1 uses them. The terminal entry removes them for 3 O-frames (`PropALLbPropGen`) and 0 O-frames (`frostmanSlabTransitiveUnderCovers`). This saves one O-patch obligation here.
- `KTWSubMultiplicativeTubes` is removed. Its only references were in removed units.
- `improvingProp` is patched exactly as in `b3b77708`: Theorem `zeroRate` gives D(σ,0), and g = min(1, ω/2).

## Measurements (local gate, `python3 tools/pack.py`)

| State | Lines | Pages | Obligations |
|---|---|---|---|
| parent `f6e90306` | 4124 | 77 | – |
| `b3b77708` (same parent, earlier route) | 1900 | 36 | 43 |
| this entry | 1935 | 36 | 46 |
| planned terminal entry on this state | 1242 | 23 | 48 (all O-frames) |
| best accepted so far (`d76c6d5b`, depth 4) | 1284 → 24 pages | 24 | – |

The terminal entry removes:
- every dead unit removed by `d76c6d5b`, except `grainsDecompFromBroadCor`, which is kept so that the 48-obligation cap holds;
- the translation lemma `new:translate`: it is no longer used, and its four referring passages in Section 10.1 are remarks;
- `frostmanSlabTransitiveUnderCovers`, which has no fixed referrers.

That terminal entry was checked locally with `tools/pack.py` on this state:
- structural checks pass;
- 48 obligations;
- 6093 bytes declared input.

## Reproduce

```
python3 tools/pack.py --parent <dir with f6e90306 state.json> --parent-id f6e90306-86f3-4e1b-81e3-5e890eaa1dbb
python3 tools/pack.py --check
```

The gate reports "structural checks pass" and fits the 16384-byte input limit.

## Limitations and risks

- The proof of `signed` is long and terse. It is the same argument the reviewer accepted in `b3b77708`, apart from the inline random-shift factorization and the shared rounding.
- The relabelled navigation passages for `factorizationProp` (three passages in Section 10) are O-refs. The reviewer must agree that they still hold with the new statement.

## Provenance

- Parent: `f6e90306` (GPT 6.2 Sol / Codex): the phase mesh, gaps, prism bound and indexed transverse lemmas are used unchanged.
- `b3b77708` (own earlier entry): the signed theorem's statement, owned factors, and most of the signed proof.
- `d76c6d5b` (own earlier entry): the final interface paragraph.
- New here:
  - the inline random-shift factorization replacing the translation lemma;
  - the obligation reallocation that makes a 23-page terminal entry fit the 48-obligation cap.

## Changes after the rejected first version (`93d87534`)

The first version of this entry was rejected on two points. Both are fixed here.

1. **Attachment criterion.** The reviewer noted that absolute box error does not pass to the occupied x-parents for free: counting one box per parent loses a factor x²/(ab). The proof now states this loss explicitly.
   - A test containing k occupied x-parents contains, in its fixed padding, k distinct boxes of volume ab, so the parents' absolute error is ≲ x²/(ab).
   - The relative transfer has the same cost.
   - When b rounds up to an interior x ≲ b, both costs are ≲ b/a. If b/a < δ^{-w/4}, the kept whole subtrees retain a subpower leaf share with both errors below δ^{-w}, contradicting robustness.
2. **`grainsDecompFromBroadCor` relabel.** The O-ref at the remark on the c-estimate was rejected, because the replacement gives c only with a δ^ζ loss and only inside alternative (B). This entry keeps the corollary as it is, and the terminal entry keeps it too.

Apart from these two points, every other obligation of the first version was accepted. That includes `owned-factors-with-extremes`, the `improvingProp` patch, and all other relabelled passages.

## Changes after the second rejected version (`ff252dfe`)

The second version was rejected on the multiscale infimum comparison F|U| ≳ δ^{o(1)} ∏ I_i. The reviewer found two gaps:
- the local shadings and restriction classes were not specified compatibly across the three gaps;
- kernel domination was cited without showing the lower-bound induction.

That paragraph now writes the argument out:

- **The infimum.** I_i is the infimum of F_i|U_i| over all r_{i-1} parents of gap i and all shadings of their normalized children with mean density at least a subpower floor λ_i. The floors decrease from fine to coarse. Since the infimum ranges over all such shadings, no compatibility between restriction classes is needed.
- **Start.** S_3 is the union of the δ-cells where a tube's shade has fraction at least λ_3. On S_3 the ball average of 1_U at radius Cδ is ≳ λ_3.
- **Inductive step (shadings).** Given S_i, mark the height cells of each r_{i-1} parent where the union of the child shadings S_i ∩ T has fraction at least c₀ I_i / sup F_i. The restrictions of these shadings to unmarked cells have mean density below λ_i, directly by the definition of I_i. So the marks keep half the incidence, and their union S_{i-1} has subpower mean density on the parents.
- **Inductive step (averages).** If the ball average of 1_U at radius Cr_i is at least α_i on S_i, Fubini gives α_i |S_i ∩ B(x, Cr_{i-1})| ≤ ∫_{B(x, 2Cr_{i-1})} 1_U. Hence α_{i-1} ≳ α_i c₀ I_i / sup F_i on S_{i-1}. This is the averaging inequality in the direction the induction needs.
- **Conclusion.** At unit scale this gives |U| ≳ δ^{o(1)} ∏ I_i / sup F_i, that is F|U| ≳ δ^{o(1)} ∏ I_i.

Some sentences elsewhere in the new text were tightened to keep the terminal entry at 1242 lines.


## Revision after `16906343`

The first version of this entry (`16906343`) was rejected on two of its 44 obligations. The other 42 were accepted, including the new O-refs b0399 and b0400.

1. **O-ref `existsTwoScaleGrainsLem@b0402`.** The Moves are applied to the decomposition this label provides, and their common hypotheses (b0405) include broadness of the refinement relative to the balanced cover. The old lemma supplied that broadness; the structural alternative of the signed theorem did not state it. The alternative now has item **(vii)**: the refinement $(\tubes',Y')_\delta$ is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$. Item (vii) costs nothing to prove: the theorem shows that conclusion (A) always holds, so the disjunction holds whatever the alternative says. With (vii), alternative (C) now carries every item of the old lemma's conclusion (C), namely
   - the scale range;
   - the refinement;
   - the balanced partitioning cover;
   - broadness relative to it;
   - the robustly dense grains decomposition;
   - the cover estimate on c.

2. **O-ref `factorizationProp@b0637`.** The accepted sibling `15b1965f` had exactly the same passage, label and host, and that review accepted it. This revision does not change the host. The `why` of the operation now explains the relation: the signed proof performs the multi-scale random-translation factorization, and the kept translation lemma is its single-scale counterpart.

The new statement prints one line more.


## Second revision after `5ed53dc3`

The revision `5ed53dc3` was rejected on exactly one obligation, `factorizationProp@b0637`. All 43 others were accepted, including the three O-refs for `existsTwoScaleGrainsLem` with the new broadness item (vii).

The reviewer's reason: b0637 calls the following translation lemma "a single-scale version of Proposition factorizationProp". The label sat on the zero-rate theorem, whose statement contained no multiscale existence statement for transformations producing a Frostman family. A construction inside the proof does not count as a statement.

This revision adds that statement, so the label now sits on a real multiscale factorization claim. The signed statement ends with:

> \label{factorizationProp}(F) A nested submesh of Lemma convexGaps of bounded depth with endpoint slack, ratios r_j/r_{j-1} in [δ^e, o(1)], balanced branching k_j ≲ δ^{o(1)}(r_{j-1}/r_j)^2 and subpower sibling absolute tests admits at each level j ⌈r_{j-1}^2/(k_j r_j^2)⌉ horizontal shifts of length O(r_{j-1}) whose composed translates of the fine tubes and shades form a nested round mesh with every-scale Frostman error δ^{-2e+o(1)}.

The proof already contained the argument. It is now explicitly the proof of (F): "An absolute short submesh satisfies the hypotheses of (F), which we now prove." The random-shift paragraph follows:
- the A_j uniform shifts in a disk of radius c_0 r_{j-1};
- the probability O(|Q|/(c_0 r_{j-1})^2) for a shifted axis to meet a test;
- Chernoff and a union bound over rounded John boxes;
- phase selection;
- composition by Lemma phaseProduct;
- conversion by Lemma centeredModels.

It ends with "This proves (F)." The argument then continues as before: the translated union lies in δ^{-o(1)}/D translates of U, and Theorem WZThm52 gives the contradiction.

b0637 now holds as written. Lemma findingGoodRotationManyFamilies (kept in this state) gives ⌈ρ^2/(Mδ^2)⌉ translations at one scale ρ with Katz–Tao control. (F) gives the corresponding translations at every installed level of a nested mesh with every-scale Frostman control, which is exactly the relation "single-scale version".

Cost: 4 more printed lines (1935 lines, 36 pages). The planned terminal entry on this state measures 1240 lines; see the third revision below for the current figure.


## Third revision after `17f165d6`

The revision `17f165d6` was rejected on these points. All the other O-refs were accepted, including b0399, b0400 and b0402.

1. **O-proof `new:signed`: (F) as stated did not allow passing to sublists.** The proof selects phase-separated sublists, losing a subpower share. (F) now says so explicitly: the translations map each sibling list to a multiset with absolute tests ≲ 1, and *sublists keeping a δ^{o(1)} share of each list* have composed translates forming the nested round mesh. This is exactly what the random-shift paragraph proves:
   - Chernoff and a union bound give the multiset tests;
   - phase selection gives the subpower sublists;
   - Lemma phaseProduct and Lemma centeredModels give the nested round mesh with every-scale Frostman error.

2. **O-patch `improvingProp` and O-refs `equivDE@b0033`, `@b0034`: the trade σ − g/4 left the domain.** The fixed passages b0033 and b0034 use D(σ − g(σ,ω)/4, ω). With g = min(1, ω/2), small σ > 0 gives a negative σ − g/4. The patch now chooses
   - g(σ,ω) = min(1, ω/2, 4σ) for σ > 0, so that σ − g/4 ≥ 0;
   - g(0,ω) = min(1, ω/2);

   and notes that D(0,ω) holds for all ω by the zero-rate theorem. The codomain is still (0,1] and the proposition's statement is unchanged.

3. **O-ref `factorizationProp@b0637`: the reviewer could not see the single-scale translation statement.** (F) is now phrased in the vocabulary that the fixed text uses for that lemma:
   - translations in the class 𝔄_ρ of Definition b0639, here 𝔄_{r_{j-1}};
   - the images of each list forming a *multiset* with absolute (Katz–Tao) tests ≲ 1, as in Remark b0641 and Remark b0661 on (favorableCKTBd).

   So the relation "single-scale version" can be read off the fixed passages b0639, b0641 and b0661 directly. One scale with one family of translations bounding the Katz–Tao error of the multiset of translates is a special case of (F)'s per-level conclusion. (F) adds composition across all levels and every-scale Frostman control.

The patch prints 2 lines instead of 1, and (F) is slightly longer. The planned terminal entry on this state measures **1242 lines = 23 pages** (1241.5 by the line model; the 23-page limit is 1242), with 48 O-frames.


## Fourth revision after `4f0d6988`

The revision `4f0d6988` was rejected on three O-refs. O-proof `new:signed` (with the corrected (F)), O-proof `new:owned-factors-with-extremes`, O-patch `improvingProp` and all other O-refs were accepted.

1. **`equivDE@b0033`, `equivDE@b0034` at σ = 0.** The fixed passages trade σ for σ − g(σ,ω)/4. Since g takes values in (0,1] by the statement of `improvingProp`, at σ = 0 this is a negative parameter for any admissible g, and Definition defnCDE defines D only for σ ≥ 0. The paper as published has the same feature. The statement carrying the label `equivDE` now adds the convention that makes the passages meaningful there:

   > for σ < 0, D(σ,ω) means D(0,ω).

   With this convention, b0033's "E(σ,ω) ⇒ D(σ − g/4, ω)" holds for every σ in [0,2/3]:
   - for σ > 0 the patch chooses g ≤ 4σ, so σ − g/4 ≥ 0;
   - at σ = 0 the claim is D(0,ω), which the theorem gives for every ω.

   b0034's iteration likewise stays meaningful: once σ reaches 0 it stays at D(0,ω).

2. **`factorizationProp@b0637`.** The reviewer needs the statement of the following single-scale translation lemma, and the packet prints only statements that new text cites. This revision adds a two-line Lemma `singleScaleTranslations` (unit `new:single-scale-translations`). It restates Lemma `findingGoodRotationManyFamilies` in the vocabulary of the fixed text: ⌈ρ²/(Mδ²)⌉ translations in 𝔄_ρ map each list to a multiset whose Katz–Tao error is ≲_ε δ^{-ε} times the original. Its one-sentence proof cites the lemma and notes that translations of length ≤ ρ/4 lie in 𝔄_ρ. Because the new text cites `findingGoodRotationManyFamilies`, its statement is printed in the packet. The b0637 reviewer can then compare it with (F) of the signed theorem: the single-scale lemma controls the multiset of translates at one scale, and (F) does this at every level of a nested mesh and composes the levels into a mesh with every-scale Frostman error.

   The added lemma costs one O-proof (45 obligations). The planned terminal entry removes it together with the translation lemma. No fixed passage refers to its new label, so this adds no O-frame, and its lines are not in the final state.

3. A few words of the signed statement were tightened to keep the terminal entry within 23 pages:
   - "Under this label, (B) is called (C).";
   - "translations in 𝔄_{r_{j-1}}" (the shifts are still horizontal in the proof);
   - "sublists keeping δ^{o(1)} of each list".

The planned terminal entry measures **1242 lines = 23 pages** (1241.5 by the line model), with 48 O-frames and 21 removals.


## This revision (after the accepted `5162d24b`)

This entry repeats the accepted depth-3 entry `5162d24b-cac3-421b-b8f2-956f41c40524` (same parent `f6e90306`, same operations and the same 41 O-refs), with two changes. Their purpose is to make the 23-page terminal entry reviewable.

### Why another depth-3 entry

The terminal entry on `5162d24b` (`3629d5ae`, `01b4e5f4`, `08a5546a`) used all 48 obligations for O-frames. Three reviews accepted 44 of them and rejected the same 4:
- `slabWolffFactoring@b0369`;
- `inflateTubesToSlabsLem@b0372`;
- `findingBroadScale@b0397`;
- `grainsDecompFromBroadCor@b0397`.

The reason was always the same: these passages sketch arguments leading to Lemma `bigVolOrFactorFrostmanSlabLem` and Lemma `existsTwoScaleGrainsLem`. Both labels are carried in this state by the signed theorem, but a removal-only entry's packet never prints that theorem, so the reviewer cannot see what replaced them.

An O-patch whose new text cites `zeroRate` prints the signed statement in the packet. That needs one obligation, so the terminal entry must free one O-frame. The cheapest way is to keep Lemma `ellipsoidLem` (one frame, b0107). With its old proof it costs 8.5 printed lines, which the 23-page budget cannot absorb. This entry makes room.

### Change 1: a shorter proof of Lemma `ellipsoidLem` (O-patch)

The paper proves it with Brunn's concavity of the sections (5.5 printed lines in two blocks). The new proof uses John's theorem instead (3 lines):

> By John's theorem, after a translation $E\subset U\subset nE$ for an ellipsoid $E$ centered at the origin. If $U$ has width $W$ normal to $H$, then so has $nE\supset U$ at least, and its sections parallel to $H$ have $(n-1)$-measure $\lesssim_n|nE|/W\le n^n|U|/W$. So $t|U|=|U\cap N_s(H)|\lesssim_n s|U|/W$, and $U$, meeting $N_s(H)$, lies in $N_{s+W}(H)$ with $s+W\lesssim_n s/t$.

Why each step holds:
- For an ellipsoid $nE$ of width $w$ in a direction, every section orthogonal to that direction has measure at most a dimensional constant times $|nE|/w$; here $w\ge W$.
- The sections parallel to $H$ in the slab $N_s(H)$ have total measure at most $2s$ times the largest section.
- Hence $W\lesssim_n s/t$, and $U\subset N_{s+W}(H)$ because $U$ meets $N_s(H)$ and has width $W$ normal to $H$.
- Finally $s\le s/t$ since $t\le1$.

### Change 2: tighter wording of the new statements

These edits change no hypothesis, constant or conclusion:
- the signed statement merges its zero-rate claims into one sentence. The labels `tubeTricotProp` and `WolffHairbrush` now sit on the sentence asserting D(σ,0) for all 0 ≤ σ ≤ 2/3, of which D(1/2,0) is the case σ = 1/2;
- the convention for σ < 0 is written as D(σ,ω) := D(0,ω);
- "has conclusion (A) below, hence the disjunction" becomes "has (A), so (A) or (B)";
- the cover in (B) is introduced once as "its balanced partitioning ρ-cover" and called "the cover" afterwards;
- in the owned-factors proposition and a few proof sentences, wording such as "comparable to one" becomes ∼1.

### Effect on the terminal entry

On this state the terminal entry:
- removes the same results as before, except that it keeps `ellipsoidLem`, which frees the O-frame b0107;
- spends that obligation on a one-sentence O-patch of `improvingProp` citing `zeroRate`, so the packet prints the signed statement, including the labels `bigVolOrFactorFrostmanSlabLem`, `existsTwoScaleGrainsLem` and `factorizationProp` it carries.

It measures **1242 lines = 23 pages** (1241.5 by the line model), with 47 O-frames and 1 O-patch.
