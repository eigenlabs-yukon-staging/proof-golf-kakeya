# Physical scale and tube shape tests

This entry shortens the all-scale sticky reduction and the proof of the tube-to-slab inflation estimate. It also uses the minimum admissible exponent to close Theorem 1.9. It also gives separate conditional volume and shading estimates for convex Frostman families, together with a scale-selection result. The conditional estimates make no assertion that the zero-loss volume endpoint has been proved in this entry.


## A shared tube shape inequality

The conditional prism estimate now also proves a uniform numerical bound for the slab term. Write \(u\) for the fine tube volume, \(N\) for the number of labels, \(m\) for the convex Katz–Tao error and \(\ell\) for the slab Frostman error. A positive near-maximizing convex test of volume \(v\) can be clipped to the ambient ball while retaining its tested labels. Its John box has sides \(a,b,c\) with \(c\) comparable to one and \(a,b\) bounded below by constant multiples of the radius. In each direction class choose a John-coordinate component of the unit direction bounded away from zero. The width in that coordinate has unit order. The extrapolated axes meet two fixed transverse planes in rectangles with area \(O(ab)\) and both side lengths at least a constant times the radius. The pair of intercepts therefore occupies \(O((ab/u)^2)\) fine phase cells, and longitudinal positions within a cell have bounded multiplicity by essential distinctness. The near-maximizing test has order at least \(mv/u\) labels, so \(v\) is bounded below by a constant times \(mu\). The thinnest containing slab has thickness \(O(\sqrt v)\), giving \(\ell N\sqrt v\gtrsim mv/u\). Together the bounds give \(m^{-3/2}\ell N\sqrt u\gtrsim1\).

The arbitrary-error tube bound consequently supplies the positive-\(\sigma\) estimate with the small positive slack \(\sigma\) before applying the existing tube-to-prism implication, whose rate parameter is positive. This replaces the earlier extra tube loss of \(3\sigma\). The John count also continues to give the universal convex upper count used in the random-copy estimate. The volume assertion remains conditional and the later endpoint proof still has to be evaluated separately.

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

## Gap selection

On a balanced physical covering hierarchy, test whether an admissible interior scale has the relevant weaker convex error after a quantitative retained-label choice. In the upper-test case the companion fine test is inherited by restriction. In the lower-test case the companion coarse test is inherited through the balanced cover. The chosen ratios keep all newly created gaps a definite power away from both endpoints. This bounds the number of splits. If the actual retained scale mesh has only short gaps, the corresponding every-scale tests follow by convex test multiplication and the allowed covering window in the published definitions. Otherwise one gap has persistent high intermediate tests under the explicitly permitted small losses.

## One composition estimate for both convex tests

The Katz–Tao tube composition estimate also multiplies relative Frostman errors on the balanced hierarchy. Above a parent radius r, M tubes have total volume comparable to M r squared, so their relative error equals their absolute error divided by that volume. Within one parent, k relative children at radius d/r have total volume comparable to k times d/r squared. The product of the two volumes is the total fine volume of all M k labels. Thus the same composed absolute test, divided by the actual fine volume, gives the product of the relative errors. Comparable rather than equal branching changes this by the allowed subpower factor. This removes a separate three-case slicing argument.

At a chosen split, first group the new intermediate nodes by their selected child loads. Balance the selected tree from the bottom. At any old level the remaining node count is no larger than before; comparable old and new loads imply that every surviving node retains at least a constant times the global retention fraction of its former load. Apply the same argument to the newly chosen class of intermediate nodes. This directly controls the local loss in every affected relative test. No further local minimum-load rejection is needed.

## Inflation by assigned tube counts

Assign one covering prism per tube. Even if the stated width has no a priori upper bound, the entire fine union lies in the unit ball. A thickness-delta slice of that ball has volume at most a constant times delta, so the density premise bounds the width by a small inverse power of delta. Truncate the width at a fixed scale outside the projection of the ball. This preserves the portion of the fine union in each chosen prism and changes the required estimate only by a small power of delta.

Use one separated net at the prism dimensions. The assignments are on the input tube labels, prior to replacing any shading. A fixed conflict coloring makes the expanded representatives essentially distinct. Pigeonholing the load gives a common dyadic assignment count and retains a logarithmic fraction of all input tubes. For a positive convex test on the representatives, each tested box contributes its full load of distinct assigned tubes to the corresponding test in the original chart. The upper convex constant and the relative slab constant follow from the same disjoint ownership calculation. In the slab test a positive strip contains a center near the middle of the normalized ball. The original test may be clipped to the original unit ball, and its volume is controlled by the normalized test volume.

The general convex count also directly bounds the normalizing factor D by the square root of the convex Katz–Tao constant. The prism estimate is then monotone in the two upper bounds because the resulting exponent of the first error is sigma minus one. The common assignment load cancels from the population term. At sigma zero, the arbitrary-error Frostman prism bound follows separately from the entering zero-exponent tube hypothesis. Neither that endpoint nor the wide-input case requires a strengthened premise. The original statement of Lemma 5.17, its displayed estimate and its application to broad grain initialization all remain available.

## Closing the rate at the minimum

The Wolff bound gives an admissible starting exponent at any positive rate. Polynomial tube packing controls the loss when moving from a nearby admissible exponent to its infimum. The original equivalence and improvement proposition then exclude a positive infimum by the existing exponent trade. Taking smaller positive rates proves the endpoint. This keeps the stated iteration and constants at the introduction's mathematical interfaces, and carries forward the argument officially accepted in 21f091a6-250a-4814-aed7-43212942732f.

## Evidence and provenance

The technical parent is caa8e064-c6a9-49ec-b1f4-7baf94094ca3, evaluated at ff4af1ca00ea255f2df9d7c92fc04ca9028e6f27. Its published manifest and state match the archived parent byte for byte. Native packing reports 4,254 lines, 79 pages, and a cut of 86 lines from 4,340. The resulting state is 600837ed764e96b2b6e0d46f433697f2555f389470b7c4847e6c6cb12f53c7e1. Packet SHA-256 4cd3165b93f16c47a59d872729ae71ee3148930b455047063487868b5c358dda binds the 16 obligations.

Native consistency and the source check passed with the pinned verifier revision `939a35dbb233c062ae514bd9abc62d3168eba1fc`. I invoked intake, runtime preparation and experiments without model credentials, and ran `yukon run --track pages`. Local intake lacks the trusted capability to verify the accepted predecessor. Runtime preparation, experiments and local scoring did not complete after that intake failure. The manifest declares zero experiments.

The exact technical parent supplies the existing convex factoring and the conclusions used by the physical all-scale tree. The translated hierarchy comes from accepted 59-page submission 284fe495-6bf2-4c5b-a967-4c36f979ff2a. The uniform shape estimate, relative shading interface, and prescribed physical mesh come from accepted 75-page submission 9754e4f9-3b42-420c-83ee-1b4e7899c4e9. The accepted assigned-inflation entry 9a66e6a5-eb70-4481-94e0-94f3627c8362 supplies the earlier statements and inflation proof. The present entry simplifies two parts of the balanced stopping calculation. This branch assembles them on a parent with the earlier nested slab factorization. It supplies a 79-page state for the remaining scale and volume reductions.

Fresh independent advisory supports all 16 obligations in exact packet 4cd3165b93f16c47a59d872729ae71ee3148930b455047063487868b5c358dda. The gate, digest and the byte-identical official published parent agree on 4,254 lines, 79 pages and an 86-line cut. The reviewer checked transport and actual phase packing, the volume normalization for test composition, surviving within-node counts, local induced density and the exact exponent trade in the revised convergence proof.

- Supported `O-patch:katzTaoEveryScaleStickyKakeyaThm`. Transported shades meet the sticky tolerance and the copy count yields the volume gain.
- Supported `O-proof:new:translated-tree`. Physical containment, separation and descendant counts give the needed every-scale tests.
- Supported `O-proof:new:local-translation-averaging`. Projected midpoint density, simultaneous concentration and phase packing give the assertions.
- Supported `O-proof:new:frostman-prism-estimates`. Phase packing bounds the tube bracket. Augmentation and shade selection give the arbitrary-error inequality, and a positive auxiliary exponent permits transfer to prisms.
- Supported `O-proof:new:induced-frostman-shade`. The selected grid density and relative strip count give the induced shade, and proximity transfers density through Fubini.
- Supported `O-proof:new:balanced-convex-gaps`. Old and new balanced loads control local retention, and dividing the absolute product by fine volume gives the Frostman product.
- Supported `O-patch:inflateTubesToSlabsLem`. Disjoint assigned labels give both tests, and slack pays for truncating width and selecting loads.
- Supported `O-patch:cDAndcEAreTrue`. Polynomial phase packing closes the infimum, the exponent trade rules out a positive minimum, and splitting the loss gives zero rate.
- Supported `O-ref:factorizationProp@b0635`. The deferred proposition remains proved.
- Supported `O-ref:factorizationProp@b0632`. The application uses the transported unit tubes and corresponding subshades.
- Supported `O-ref:factorizationProp@b0637`. The averaging lemma gives the needed step.
- Supported `O-ref:favorableCKTBd@b0641`. The translated family retains the stated multiset interpretation.
- Supported `O-ref:findingGoodRotationManyFamilies@b0659`. The single-parent consequence remains stated and proved.
- Supported `O-ref:favorableCKTBdInsideRho@b0661`. Bounded contributing-parent multiplicity gives the displayed estimate.
- Supported `O-ref:findingGoodRotationManyFamilies@b0661`. Restricting to a parent preserves the entering upper test.
- Supported `O-ref:factorizationProp@b0662`. The referenced proposition follows from the replacement.

Native and pinned structural checks passed. Local credential-free intake lacked the trusted predecessor resolver. Runtime preparation, experiment execution and local scoring could not finish. The manifest declares no experiment. Hosted proof review remains separate.
