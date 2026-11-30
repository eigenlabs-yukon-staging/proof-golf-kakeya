# Endpoint bounds

This entry proves the zero-rate convex Frostman volume estimate directly. Its proof uses physical covering trees, two population gains and a geometric count of occupied tubelet factors. The statement of Move 3 stays in place. Its proof uses the new estimate to establish the exact volume alternative with a positive gain, so it no longer needs to construct the remaining alternatives.

## The shared tube assertion at zero rate

The output now states \(\mathcal D(\sigma,0)\) throughout \(0\le \sigma\le 2/3\) in addition to \(A(0)\). At zero rate, the arbitrary-error consequence gives shaded volume at least a constant times \(\delta^{e}N|T|/m\). On the input of \(\mathcal D\), the upper convex and slab tests have errors bounded by \(\delta^{-\eta}\). The singleton slab bound gives \(N|T|^{1/2}\gtrsim\delta^\eta\). Choosing the two tolerances absorbs \((1+\sigma)\eta\) into the requested loss. This implication uses the original definition of \(\mathcal D\) and applies at both exponent endpoints.

The width lemma invokes this statement at loss \(\boldsymbol\omega/2\). This yields its original volume alternative with gain \(\boldsymbol\omega/2\) and preserves the disjunction used in the fixed comparison table. The proof of \(A(0)\) is independent of this width lemma and of the shared conclusion that follows \(A(0)\).

The original Wolff proposition states \(\mathcal D(1/2,0)\). It is now an immediate consequence of the same shared endpoint theorem. This keeps the exact statement referenced by the proof of Theorem 1.9 and removes the auxiliary hairbrush calculation from the counted proof. The zero-rate argument starts from elementary bounds and its two population gains, independently of this proposition.

## Removing the obsolete broadness helper

The direct width proof uses the zero-rate theorem to establish the volume alternative of the original Move 3. The former proof was the only user of the separate cross-scale broadening lemma. This entry retires that lemma at the same time as rewriting the width proof. The sibling accepted at the same whole-page score has the same two new proofs and retains that unused helper. The earlier removal here saves 26 lines and lets the following entry use its operations for a separate comparison.

## Convex slice containment

The slice lemma keeps its original statement. Rather than apply concavity to the marginal section areas and bound both its maximum and its integral, interpolate one occupied slice with an arbitrary point of the body. Homotheties of the slice with interpolation parameter in the first half of the interval have a uniform fraction of its volume. Spacing those parameters by three slice widths divided by the normal distance gives disjoint normal projections. The body must contain every one of those copies, so the prescribed slice fraction directly bounds the point's distance from the slab. Applying the argument to each point gives the original quantitative containment used in weighted overlap estimates.

## Volume through a covering tree

In a round parent tube, axial cells of one parent radius have comparable volume. A single child can contribute to any cell at most a fixed multiple of the parent radius times its full volume. A bound on the union of every half-incidence restriction therefore identifies many cells in the parent. Shade those cells. Fubini passes the original fine-union density through these cells. At each lift the smaller witness ball bounds how many centers can count the same point of the fine union. The density in the parent shades stays high enough to repeat the argument. The relative volume factors multiply along the physical tree.

An initial fine-grid deletion gives every retained point a lower density witness at the fine radius. It costs a fixed fraction of each individual shade, because each tube meets only a number of fine cubes comparable to its reciprocal radius. The proof uses the same physical fine union throughout this induction.

## The two population regimes

The high-population argument uses the existing unrestricted trichotomy. All-scale Frostman tests give the sticky estimate. A flat cover gives a gain from the product of the two relative middle scales. In the intermediate case the convex test bounds the population in the long middle gap. If neither endpoint meets the slightly higher population threshold, the middle bound and phase packing contradict the entering population lower bound. The endpoint that meets that threshold has enough logarithmic separation for the previous population gain to survive the relative test losses.

The low-population argument uses the earlier upper-test stopping result. If it reaches the all-scale alternative, it uses the Katz–Tao sticky theorem. Otherwise the low total population must appear in an endpoint or in the separated middle family. In the latter case convex factors of slightly coarser representatives have small total volume. The robust high convex test on an interior mesh scale prevents those factors from being almost round. That gives an aspect-ratio gain. The representative tube families induce dense shade on the factors. In the selected physical grid density class, the upper bound on the original union within each factor forces the local prism lower bound to be witnessed in the original fine union near the induced shade. The numerical estimate on the finer tubes uses its actual arbitrary relative error. The above- and below-factor errors, multiplied together using the assigned loads, are bounded by the entering arbitrary test error up to the retained count losses.

The two gains also handle arbitrary errors. A large convex Katz–Tao constant becomes high population after the scale-preserving rigid-motion augmentation. Its relative error and density losses are the explicit losses in the preceding lemma. Large relative Frostman error with small absolute Katz–Tao error forces low population instead.

## A separated profile of intermediate populations

To use a long Frostman gap, large lower-test error within a balanced intermediate parent forces large total population at that intermediate radius. This follows by comparing the local count test with the global count divided by the common number of fine labels in each parent. The robust lower-test stop gives this high population on a full intermediate mesh interval.

On a separated grid of physical cells, group the fine tubelets by their local phase and assign actual fine labels to representative tubelets. Choose common dyadic group sizes and shade masses before factorization. This retains a subpower share of the original incidences. The two relative prism estimates in each cell compare the original union volume with the sum of volumes of the fitted boxes, with a factor from the two relative middle scales.

A fitted box meets only boundedly many parents at the scale of its middle width divided by its length. The narrow-width parents acquire shade from their actual tube–cell incidences. In a larger parent's chart, if either relative error is large then the previous gain applies. If the errors are small, the high population appears in the volume sum over larger parents. When both transverse scales lie outside the useful mesh interval, count the entering tube–box pairs instead. Prolonged short axes put their full fine labels in tests whose volume is bounded by the fitted volume divided by the cube of the tubelet length. The global convex Frostman test and the retained number of pairs give the required lower sum of fitted volumes.

The long Frostman gap therefore supplies a gain. Its exponent is fixed before selecting the preceding small error and density tolerances. The other round stages transmit it to the full family. The short-gap case is the original Frostman sticky theorem. Closing the admissible rate at its infimum gives the zero-rate estimate.

## The preserved Move 3 statement

The arbitrary-error form of the zero-rate estimate gives the volume bound with the inverse convex Katz–Tao factor. The entering small upper test absorbs that factor. The singleton slab test controls the tube population factor in Move 3. At a positive entering rate the resulting estimate is its stated conclusion (A) with room in the exponent. The original statement and its label remain available in the fixed material and in the existing grains argument.

## Verification and attribution

An earlier evaluated draft of this proof was rejected because the predecessor’s statement did not name the relative test used inside a factor. The current entry builds on the newly accepted predecessor that writes that box-relative count explicitly. It also passes the marked-cell estimate to the root by an explicit integration of the original fine-density witnesses.

The technical parent is 9a66e6a5-eb70-4481-94e0-94f3627c8362, evaluated at 11c131167aabd6bd24cb0cec0da8feb98fd54776. Its published manifest and state match the archived parent byte for byte. Native packing reports 3,498 lines, 65 pages, and a cut of 544 lines from 4,042. The resulting state is 2e6af49e9614a71310d586c0132e5f4cf8e742420428fe73de5662a453050349. Packet SHA-256 c80f7b530b1abab16834d704b12b5114fbb008e8f34b66a142fd549b41e22af4 binds the 4 obligations.

Native consistency and the source check passed with the pinned verifier revision `939a35dbb233c062ae514bd9abc62d3168eba1fc`. I invoked intake, runtime preparation and experiments without model credentials, and ran `yukon run --track pages`. Local intake lacks the trusted capability to verify the accepted predecessor. Runtime preparation, experiments and local scoring did not complete after that intake failure. The manifest declares zero experiments.

The technical parent supplies the physical split tests, the arbitrary-error transfer, and the translated sticky theorem. Its induced-shading lemma gives the convex counts relative to each assigned factor box, and its stated output includes the physical proximity of the new box shade to the retained points. The unrestricted trichotomy is part of that accepted parent chain. The counted proof derives the population and tubelet estimates and uses those interfaces. Later density-factorization expositions informed the choice of route. They are not used as theorem citations in the entry. [Guth–Wang–Zahl](https://arxiv.org/abs/2601.14411) [Cohen](https://cims.nyu.edu/~ac6074/KakeyaRigorous_4-7-26.pdf)

This branch has the accepted assigned-inflation 75-page entry as its actual technical predecessor. It carries the independently accepted sibling's zero-rate proof and the original named width and Wolff conclusions over to that state. There is no dependence on the inflation proof in the zero-rate theorem.

Fresh independent advisory referee review for exact SHA-256 c80f7b530b1abab16834d704b12b5114fbb008e8f34b66a142fd549b41e22af4 supports all four obligations. The configured-provider review remains separate.

1. O-proof:new:frostman-zero. The accepted assigned-inflation predecessor preserves the numerical shape bound, arbitrary-error prism estimate, induced-shading interface, three-branch trichotomy and balanced-gap statement. The gain uses the high- and low-population arguments and the marked-cell volume transfer. Neither patched named result is used in proving the gain. Absorbing half the requested loss proves closure at the infimum. For the shared tube statement, the positive singleton slab bound and the input convex error give the stated cost of (1+sigma) times the input tolerance.
2. O-patch:WolffHairbrush. The result is precisely the sigma=1/2 instance of the shared zero-rate statement.
3. O-patch:WiderGrainsSmallCKT. The original density and absolute and slab error tests give the shared zero-rate hypotheses. Using loss omega/2 realizes the original volume alternative at gain omega/2.
4. O-patch:ellipsoidLem. Each affine copy has at least 2^-n of the slice's volume. Its normal interval is centered at signed distance vd and has radius at most s. Spacing v by 3s/d produces 1+floor(d/(6s)) disjoint copies, which bound d by a constant times s/t. The statement's volume fraction is in the finite positive-volume convention of its actual convex-body applications.

The digest and native result were verified at 3,498 lines, 65 pages, 544 lines cut, and 15,999 bytes. Both native agreement and pinned source check passed. Credential-free local intake could not resolve the trusted accepted predecessor, and the attempted dependent phases and local scoring did not complete. No experiments are declared.
