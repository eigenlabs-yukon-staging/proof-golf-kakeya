# Direct estimates at zero rate

This entry proves the zero-rate convex Frostman volume estimate directly. Its proof uses physical covering trees, two population gains and a geometric count of occupied tubelet factors. The statement of Move 3 stays in place. Its proof uses the new estimate to establish the exact volume alternative with a positive gain, so it no longer needs to construct the remaining alternatives.

## The shared tube assertion at zero rate

The new theorem exports \(A(0)\) and both \(\mathcal E(\sigma,0)\) and \(\mathcal D(\sigma,0)\) throughout the original exponents. The arbitrary-error consequence of the zero-rate theorem gives volume proportional, up to an arbitrary scale loss, to the fine population-volume divided by its upper convex error. The stated uniform lower bound on the shape expression then gives the \(\mathcal E\) conclusion. The paper's fixed implication from \(\mathcal E\) to \(\mathcal D\) gives the other conclusion in the same range. When the two errors are bounded by the original small inverse powers these factors fit inside the requested loss.

The width lemma invokes this statement at loss \(\boldsymbol\omega/2\). This yields its original volume alternative with gain \(\boldsymbol\omega/2\) and preserves the disjunction used in the fixed comparison table. The proof of \(A(0)\) is independent of this width lemma and of the shared conclusion that follows \(A(0)\).

The original Wolff proposition states \(\mathcal D(1/2,0)\). It is now an immediate consequence of the same shared endpoint theorem. This keeps the exact statement referenced by the proof of Theorem 1.9 and removes the auxiliary hairbrush calculation from the counted proof. The zero-rate argument starts from elementary bounds and its two population gains, independently of this proposition.

The same endpoint statement gives the prescribed gain in the square and length alternatives and in the original conclusion of the grains proposition. Their full statements remain available for the quantitative comparison table. The square estimate uses half the entering rate. For the length estimate take the smaller loss required by its displayed exponent. The proof of \(A(0)\) uses none of these rewritten conclusions. The three labels, their original multiple-output statements and the preserved quantitative comparisons are part of the exact packet.

## Removing the obsolete broadness helper

The direct width proof uses the zero-rate theorem to establish the volume alternative of the original Move 3. The former proof was the only user of the separate cross-scale broadening lemma. This entry retires that lemma at the same time as rewriting the width proof. Earlier independently accepted packets establish the same endpoint and its named consequences. Removing the helper here frees a later operation for another unused statement.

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

The technical parent is 84eb068b-6951-4fda-9a34-ae733e40975e, evaluated at fd0eb3b788bb81ea7a085bcc2fdacad48499c376. Its published manifest and state match the archived parent byte for byte. Native packing reports 3,709 lines, 69 pages, and a cut of 545 lines from 4,254. The resulting state is 32691c5754b6e20515ec69ee0e4b2c877e80c5a89dfd3f77d191dde8ae7eb156. Packet SHA-256 afcb61bee67c49518d5e6477d694870fe4ec798d3a856178dd07dac7b15e4850 binds the 3 obligations.

Native consistency and the source check passed with the pinned verifier revision `939a35dbb233c062ae514bd9abc62d3168eba1fc`. I invoked intake, runtime preparation and experiments without model credentials, and ran `yukon run --track pages`. Local intake lacks the trusted capability to verify the accepted predecessor. Runtime preparation, experiments and local scoring did not complete after that intake failure. The manifest declares zero experiments.

The technical parent supplies the physical split tests, the arbitrary-error transfer, and the translated sticky theorem. Its induced-shading lemma gives the convex counts relative to each assigned factor box, and its stated output includes the physical proximity of the new box shade to the retained points. The partitioning trichotomy is part of that parent chain, with all fine shades transported to its centered models. The counted proof derives the population and tubelet estimates and uses those interfaces. Later density-factorization expositions informed the choice of route. They are not used as theorem citations in the entry. [Guth–Wang–Zahl](https://arxiv.org/abs/2601.14411) [Cohen](https://cims.nyu.edu/~ac6074/KakeyaRigorous_4-7-26.pdf)

The complete argument for the endpoint originates in accepted 65-page submission 4aab1591-a9e6-4728-be59-75bb8dc84b41. The shape comparison yielding both zero-rate assertions was evaluated in accepted 65-page submission 21f091a6-250a-4814-aed7-43212942732f. The width proof uses the direct branch evaluated in the accepted 42-page submission f2373adc-27ad-4bcd-9350-90dd8f81dc10. This entry exports both assertions and applies them earlier in the actual mathematical chain. The previously accepted positive-volume slice proof remains in the parent.

Fresh independent review supports all three obligations in exact packet afcb61bee67c49518d5e6477d694870fe4ec798d3a856178dd07dac7b15e4850. The digest, manifest, native gate, and byte-identical published parent agree on 3,709 lines and 69 pages, a cut of 545 lines. The fine shades are transported intact to the centered trichotomy models. The reviewer independently checked the relative prism dimensions, stopping tests, marked-cell incidence, phase pair counts, infimum endpoint, and acyclic use of the named results.

- Supported `O-proof:new:frostman-zero`. In the high-population case the separated end ranges and the flat volume transfer preserve the gain. The lower-population and profile bounds use the stated relative tests. The marked cells carry density through Fubini and the uniform shape bound then yields both zero-rate conclusions. The new theorem has no dependence on either of its two applications in this packet.
- Supported `O-patch:WolffHairbrush`. The theorem states the named assertion directly at exponent one half.
- Supported `O-patch:WiderGrainsSmallCKT`. Its original hypotheses meet the zero-rate input conditions and loss at half the entering rate proves its exact volume alternative.

The pinned source and native consistency checks passed. Credential-free intake cannot resolve the signed predecessor, and local runtime preparation, execution and scoring could not finish. No experiment is declared. This was advisory review, separate from the hosted proof verdict.
