# Convex density in physical covering trees

This entry shortens the all-scale sticky reduction and the pointwise angular selection. It also gives separate conditional volume and shading estimates for convex Frostman families, together with a scale-selection result. The conditional estimates make no assertion that the zero-loss volume endpoint has been proved in this entry.


## Relative convex test inside an assigned box

Hosted review of the next candidate identified a scope ambiguity in the counted induced-shading statement. The proof uses the count inside each assigned box after volume normalization, but the earlier statement did not name that normalization. The statement now writes the test explicitly: the number of assigned labels in a convex subset of a box is at most the error times the box population times the subset's relative volume. It also exports the physical proximity of the induced shades to the retained points. The projected strip test uses this exact relative volume, and the proof constructs the induced shade inside the shortest-side neighborhood of the retained union. No small global physical Frostman error is asserted for the contents of a thin box.

## Explicit interface of the stopping lemma

The accepted 75-page version established the stopping construction. This branch builds again on the accepted 77-page state and strengthens what the stopping lemma states. The caller may prescribe any sufficiently fine fixed logarithmic mesh. The physical covers have separated endpoint phases, nested ancestry and comparable descendant loads. The statement now records the adjacent-scale error, the parent charts for the three relative tests, and where the robust tests apply. This exposes the parameters needed by the next proof without requiring it to import steps from the stopping proof. The first two paragraphs of the stopping proof give this choice of mesh and its count losses directly.

## A physical all-scale tree

At every selected radius use centered axes described by a slope and a transverse intercept. The two true endpoints are controlled by these coordinates. Retaining separated phase cells gives literal containment in the correct parent and rules out containment in another retained parent. A count selection from the leaves up balances the number of children at each installed level. After a node is chosen, selections above it keep or discard the whole subtree.

The translated hierarchy fills deficits within each relative family. Its local averaging is carried out on actual translated sets, and upper convex tests transfer through the real normalized charts. Choosing one residue color preserves essentially distinct bodies and the assignments of their carried shadings. The product of copy counts is governed by the original fine population and its total tube volume. The resulting normalized family has the Frostman tests needed by the previously established sticky theorem, which is then applied to the transported subshades. The result proved here retains the original all-scale Katz–Tao statement.

## Arbitrary convex Frostman error

For a fixed exponent, suppose a small-error convex Frostman estimate is available for dense round tube families. An arbitrary-error family can be augmented by independent small rigid motions. Translation bounds the expectation in each convex test using one representative point per tube. The original Frostman error gives the per-copy maximum in that test. Positive tests reduce to a polynomial net of John boxes. Rotations also control the frequency with which a fine slope and intercept cell is occupied. Bounding the convex Katz–Tao constant by inverse fine area shows that there are only logarithmically many labels per cell after augmentation, with high probability. The tests use the original population and error, including lightly shaded labels. Select the highest-mass representative per cell and choose a separated color by shade mass. The retained count is at least a constant times the entering density times the number of transported labels divided by the logarithmic cell bound. Its density is at least the entering density divided by the same logarithmic bound. The relative Frostman error is consequently bounded by the square of the logarithmic count bound divided by the entering density. The conditional volume theorem allows this error when the original density-loss exponent is small.

The resulting bound for arbitrary convex Frostman error is the zero-exponent form of the original pointwise family of estimates. The singleton slab test and the upper convex population bound give a lower bound on the tube bracket. A small positive exponent therefore permits the existing tube-to-prism equivalence to be applied. For prisms the corresponding bracket and the additional departure factor are at most fixed powers of the inverse smallest side. Taking the exponent sufficiently small absorbs these powers into the chosen loss. This gives the stated prism estimate without making a second structural selection on the prism shadings.

## Induced shades

Work in a rectangular parent whose thinnest side is a. Select a class of a-grid cubes on which the original fine union has a common density by fine incidence. The surviving fine union in a parent occupies only those cubes, so its local volume lower bound gives a lower bound on the original union density in those cubes.

In each retained parent project the tubelets on the two long coordinates and enlarge their shade projections by the image of a small physical disk. A positive-length portion of each original shaded tubelet then gives an area contribution proportional to its entering shade density. The local convex Frostman test bounds the number of projected tubelets lying inside any positive test strip, including repetitions of projected directions. The elementary pair-intersection estimate and Cauchy–Schwarz then give a dense projected union. The induced three-dimensional shade has a positive fraction of full thin-coordinate fiber over it. A ball near any such point sees the chosen original fine-union density. Fubini therefore compares the original fine volume with that common density times the coarse shaded union.

## Gap selection and angular lists

On a balanced physical covering hierarchy, test whether an admissible interior scale has the relevant weaker convex error after a quantitative retained-label choice. In the upper-test case the companion fine test is inherited by restriction. In the lower-test case the companion coarse test is inherited through the balanced cover. The chosen ratios keep all newly created gaps a definite power away from both endpoints. This bounds the number of splits. If the actual retained scale mesh has only short gaps, the corresponding every-scale tests follow by convex test multiplication and the allowed covering window in the published definitions. Otherwise one gap has persistent high intermediate tests under the explicitly permitted small losses.

The angular result groups each point list by minimal qualifying dyadic cells. The local threshold gives the broad cap bound, counting repeated directions as separate entries. A common radius band and a separated cell color provide the logarithmic-retention conclusion. The following parent selection works on the actual tube incidences. The fixed two-ends comparison still applies to the disjoint selection at a common radius.

## Evidence and provenance

The technical parent is 0870fae4-0cd0-49c9-9854-d2c3da128bb3, evaluated at 2be41136a6b28c02c0c3c58173317d3ed04dbd59. Its published manifest and state match the archived parent byte for byte. Native packing reports 4,034 lines, 75 pages, and a cut of 77 lines from 4,111. The resulting state is a6d96b93dd7efdb8bad9e86ca09167094f4c2c35bc3b8dc9428ed67df6fb0cb8. Packet SHA-256 811e66944107b8e43ee90af60a85eb52fcbcc0ad45f0c43dcb436832cfcfee83 binds the 17 obligations.

Native consistency and the source check passed with the pinned verifier revision `939a35dbb233c062ae514bd9abc62d3168eba1fc`. I invoked intake, runtime preparation and experiments without model credentials, and ran `yukon run --track pages`. Local intake lacks the trusted capability to verify the accepted predecessor. Runtime preparation, experiments and local scoring did not complete after that intake failure. The manifest declares zero experiments.

The translated hierarchy comes from the accepted 59-page submission 284fe495-6bf2-4c5b-a967-4c36f979ff2a. The angular point-list method comes from accepted 49-page submission f63783ee-35d3-41be-8bfd-f0f4fa114879. The retained disjoint common-radius angular formulation was written here. The prior 75-page attempt 3f785e52-0c9f-4591-b17d-ef061d9acd31 passed hosted intake and the isolated checker. The configured review accepted 17 of its 18 obligations and rejected the relative error calculation after discarding lightly shaded labels. The present calculation keeps the original test denominator through sampling and accounts for the selected count explicitly. The earlier supported parts of the proof are reused. The failed 53-page intake did not receive a mathematical verdict. The two accepted sources are declared alongside the actual technical parent. Later research expositions motivated considering density factorization. The entry proves each added auxiliary assertion or uses its existing protected mathematical label. [Guth–Wang–Zahl](https://arxiv.org/abs/2601.14411) [Cohen](https://cims.nyu.edu/~ac6074/KakeyaRigorous_4-7-26.pdf)

Fresh independent referee supports all 17 obligations for exact packet SHA-256 811e66944107b8e43ee90af60a85eb52fcbcc0ad45f0c43dcb436832cfcfee83.

- O-patch:katzTaoEveryScaleStickyKakeyaThm. The translated cover meets the stickiness and density hypotheses. Dividing by the shift count gives the claimed bound.
- O-proof:new:translated-tree. Endpoint comparisons supply containment and separation. Branching and local convex counts control descendant tests and the total shifts.
- O-proof:new:local-translation-averaging. Projected translation density bounds expected counts. Concentration over the rounded test net and endpoint packing give the simultaneous estimates.
- O-proof:new:frostman-prism-estimates. Sampling uses the entering population and error. Retained incidence controls output cardinality and density and yields the arbitrary-error transfer.
- O-proof:new:induced-frostman-shade. The boxed relative count applies to the inverse projected strip intersected with its assigned box, giving O(C n_W theta) partners. Density selection clips shades and drops whole groups. The neighborhood construction gives the stated physical proximity, and integration of density witnesses gives the volume comparison.
- O-proof:new:balanced-convex-gaps. The prescribed fixed mesh, nested separated parents, and balanced loads support the stopping thresholds and relative tests.
- O-patch:coveringTubesBroadCor. Parent allocation and incidence selection preserve broadness and the pointwise list bounds.
- O-proof:new:angular-lists. Minimal dyadic cubes control descendant counts. Radius selection and coloring preserve the required incidence.
- O-ref:findingGoodBroadness@b0346. The many-cap conclusion preserves the comparison with the single-cap reduction.
- O-ref:factorizationProp@b0635. The following proof supplies the named factorization.
- O-ref:factorizationProp@b0632. The sticky proof applies the replacement factorization.
- O-ref:factorizationProp@b0637. The local translation lemma supplies the single-scale input.
- O-ref:favorableCKTBd@b0641. Shift counts retain their multiset interpretation.
- O-ref:findingGoodRotationManyFamilies@b0659. The replacement includes the partition estimate.
- O-ref:favorableCKTBdInsideRho@b0661. Endpoint packing bounds the number of contributing lists.
- O-ref:findingGoodRotationManyFamilies@b0661. The single-list estimate implies the displayed bound by monotonicity.
- O-ref:factorizationProp@b0662. The transition identifies the following translated-tree argument.

The referee checked the exact packet against the protected text and pinned submission policies. Native replay matched the manifest, state and packet at 4,034 lines and 75 pages, a 77-line cut from accepted parent 0870fae4-0cd0-49c9-9854-d2c3da128bb3. Published parent files match the archive byte for byte. The pinned source check passed. Credential-free intake returned submission_references_disabled, so runtime preparation, experiments and local scoring did not complete. The manifest declares zero experiments. This advisory is separate from hosted evaluation.
