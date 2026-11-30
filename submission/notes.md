# The endpoint and planar overlap comparison

The authenticated technical parent proves the zero-rate convex Frostman estimate \(A(0)\). This entry uses that estimate and the parent's arbitrary-error consequence to prove the two statements of Theorem 1.9 directly. The theorem keeps its full statement, and the protected Kakeya theorem, maximal-function theorem and their terminal reduction remain in their original scope.

## Theorem 1.9

Write \(m\) for the convex Katz–Tao constant and \(F\) for the convex Frostman constant of the fine family. Its tube number and fine volume satisfy \(1/F\sim m^{-1}N|T|\) under the normalization in the convex definitions. The arbitrary-error estimate at zero rate therefore has exactly the right-hand side in \(\mathcal E(0,0)\) at any prescribed positive loss and its corresponding density tolerance. For \(\mathcal D(0,0)\), restrict to inputs with convex Katz–Tao error at most \(\delta^{-\eta}\). Applying \(\mathcal E(0,0)\) at half the requested loss costs at most the remaining half through \(m^{-1}\), provided \(\eta\) is chosen below both that half-loss and the density tolerance. This proves both assertions without the intermediary sequence of improvements in shape exponent and volume rate.

The fixed passage after Theorem 1.9 uses its original conclusion to state the maximal-function consequence. The proof supplies that same conclusion. The zero-rate theorem itself uses the independently retained convex population gains and covering-tree comparisons. Its proof has no dependency on the older self-improvement sequence, its refined scale proposition, or the old grains and slab construction.

## Equivalence from the uniform numerical inequality

The existing equivalence keeps its statement. To prove the positive-exponent estimate, choose a positive near-maximizing convex test of volume \(v\) after clipping to the ambient ball. The test's John box has one width of unit order. In any direction class, a unit component bounded away from zero identifies a coordinate with width of unit order. The intercepts of the axes at two fixed transverse planes then lie in rectangles of area \(O(v)\) with side lengths at least a constant times the fine radius. The pair of fine meshes records the phase up to bounded longitudinal repetition. This counts \(O((v/|T|)^2)\) labels, so \(v\gtrsim m|T|\). The narrowest slab containing the box gives \(\ell N\sqrt v\gtrsim mv/|T|\). It follows that \(m^{-3/2}\ell N\sqrt{|T|}\gtrsim1\). The already proved \(\mathcal E(0,0)\) implies all the \(\mathcal E(\sigma,\omega)\) bounds in the equivalence's domain. The comparison back to \(\mathcal D\) uses the two entering upper tests.

## The planar overlap comparison

The normalized local slab construction already provides a direction transverse to all selected slab planes. Intersect the reference shade with a line in that direction, and select separated attachment points. In coordinates along the line, each attached slab is a thickened affine graph over the two remaining coordinates. If two such slabs meet, their graph values agree up to the thickness at a point of the common bounded domain. Along the attachment line their graph values differ by the attachment distance up to that same thickness. The slope difference therefore has a lower bound proportional to the attachment distance. The transverse common region has area bounded by the thickness divided by this distance, and its common fiber has length of order at most the thickness. This gives the stated inverse-distance intersection estimate.

The intersection sum over the separated attachments is logarithmic. Cauchy–Schwarz applied to the slabs contained in any convex test gives the required test volume with a logarithmic loss. Attachment separation also bounds pair overlap below the half-overlap threshold. The retained Córdoba step uses the stated local shades and then transfers the result back to the physical neighborhood. Its logarithms are measured in the same normalized scale as the original application.

## Results retired with the earlier route

The weaker equivalence, the improving proposition, and the old refined scale proposition were used to convert a positive starting rate into the zero-rate conclusion. The independent zero-rate theorem now supplies that conclusion directly. The fixed opening paragraphs describe the former iteration. They remain protected and no proof of Theorem 1.9 uses a premise from them. The named Wolff statement remains in its original scope.

The old preparatory angular selection, initialization, slab and three-move route, and the old grains proposition are removed as a dependency group. The fixed table and accompanying discussion compare the alternatives of the former route. The retained endpoint proof uses none of those alternatives. The fixed slab exposition describes the former inflation estimate and no retained proof invokes it.

## The former appendix construction

The earlier initialization used a separate Guth grains construction. It introduced a normalized planar brush, physical exit and trapping prisms, and a grain-radius comparison. None occurs in the accepted zero-rate proof or in the new endpoint comparison. This entry removes that group of auxiliary results. It retains the original standalone grain partition result and the fixed discussion that attributes it to its source. The protected repetition of the old Guth statement and the former proof roadmap remain in the text and provide no input to the retained proof.

The new proof starts only from counted theorem and lemma statements. It does not call a detail from another proof. A reverse-dependency check confirms the retired names occur only in protected frame paragraphs. The local gate checks the full document's references, the protected theorem and its order, and the absence of new dependency cycles. The independent reader also checked the frame passages against the active proof, including the former front-of-paper iteration summaries and the transition to the Appendix.

## Checks and public provenance

The technical parent is 9459d068-7979-4b64-86bb-cd262740f5cc, evaluated at 6dfa282991d2aa0708e45838167b9399ab8f32ca. Its published manifest and state match the archived parent byte for byte. Native packing reports 1,995 lines, 37 pages, and a cut of 1532 lines from 3,527. The resulting state is 8cb8313387813e2a29cc53dc8f324d6067049aa007177e1eac7492c03334ebf2. Packet SHA-256 f1ecbda9bbbc1efb1cffc091468130acbe6d118c00b4b9af22217f80528db74b binds the 48 obligations.

Native consistency and the source check passed with the pinned verifier revision `939a35dbb233c062ae514bd9abc62d3168eba1fc`. I invoked intake, runtime preparation and experiments without model credentials, and ran `yukon run --track pages`. Local intake lacks the trusted capability to verify the accepted predecessor. Runtime preparation, experiments and local scoring did not complete after that intake failure. The manifest declares zero experiments.

The published technical parent is the accepted zero-rate proof with the unused cross-scale broadness helper already removed. The accepted 44-page sibling first removed the old initializer after replacing the grain proof. Earlier accepted siblings supplied the direct Wolff and grains comparisons. This version uses the same quantitative volume estimate and applies it one step later, directly to the terminal two-assertion theorem. The elapsed proof review and promotion status are distinct from native packing and independent advisory.

Fresh independent advisory supports all 48 obligations of packet SHA-256 f1ecbda9bbbc1efb1cffc091468130acbe6d118c00b4b9af22217f80528db74b. The four proof patches preserve the quantified Wolff and equivalence statements, establish Theorem 1.9 directly, and use the attachment graph intersection estimate for the normalized tangent slabs. Its logarithmic upper-test loss uses the same normalized-scale convention as the retained Córdoba comparison. The 44 frame obligations describe or index the former routes and none enters the retained proof of Theorem 1.1.

Native packing reports 1,995 lines and 37 pages, 1,532 lines fewer than the exact accepted parent. The published parent files, native consistency and pinned structural check agree. Credential-free intake disabled accepted references, preventing local runtime preparation, experiments and scoring from completing. Hosted acceptance is separate.
- Supported `O-patch:WolffHairbrush`.
- Supported `O-patch:equivDE`.
- Supported `O-patch:cDAndcEAreTrue`.
- Supported `O-patch:OnePrismWithTangentPlanes`.
- Supported `O-frame:improvingProp@b0033`.
- Supported `O-frame:improvingProp@b0034`.
- Supported `O-frame:improvingProp@b0036`.
- Supported `O-frame:betterBoundPlanks@b0248`.
- Supported `O-frame:inflateTubesToSlabsLem@b0248`.
- Supported `O-frame:inflateTubesToSlabsLem@b0251`.
- Supported `O-frame:weakerPropEquivDE@b0285`.
- Supported `O-frame:grainsDecomposition@b0322`.
- Supported `O-frame:improvingProp@b0322`.
- Supported `O-frame:grainsDecomposition@b0323`.
- Supported `O-frame:grainsDecomposition@b0333`.
- Supported `O-frame:grainsDecomposition@b0334`.
- Supported `O-frame:findingBroadScale@b0367`.
- Supported `O-frame:inflateTubesToSlabsLem@b0372`.
- Supported `O-frame:GuthGrainsProp@b0392`.
- Supported `O-frame:grainsDecompFromBroadCor@b0392`.
- Supported `O-frame:GuthGrainsProp@b0393`.
- Supported `O-frame:GuthGrainsProp@b0394`.
- Supported `O-frame:GuthGrainsProp@b0396`.
- Supported `O-frame:grainsDecompFromBroadCor@b0396`.
- Supported `O-frame:findingBroadScale@b0397`.
- Supported `O-frame:grainsDecompFromBroadCor@b0397`.
- Supported `O-frame:existsTwoScaleGrainsLem@b0399`.
- Supported `O-frame:existsTwoScaleGrainsLem@b0400`.
- Supported `O-frame:existsTwoScaleGrainsLem@b0402`.
- Supported `O-frame:grainsDecomposition@b0419`.
- Supported `O-frame:WiderGrainsSmallCKT@b0421`.
- Supported `O-frame:replaceGrainsWLongerEnsureLargeC@b0421`.
- Supported `O-frame:squareGrainsGetLonger@b0421`.
- Supported `O-frame:grainsDecomposition@b0422`.
- Supported `O-frame:bigVolOrFactorFrostmanSlabLem@b0423`.
- Supported `O-frame:grainsDecomposition@b0423`.
- Supported `O-frame:improvingProp@b0630`.
- Supported `O-frame:refinedInductionOnScaleProp@b0630`.
- Supported `O-frame:improvingProp@b0681`.
- Supported `O-frame:improvingProp@b0682`.
- Supported `O-frame:refinedInductionOnScaleProp@b0682`.
- Supported `O-frame:GuthGrainsProp@b0704`.
- Supported `O-frame:GuthGrainsProp@b0706`.
- Supported `O-frame:grainsDecompBroad@b0736`.
- Supported `O-frame:EiContainedInPlane@b0743`.
- Supported `O-frame:GuthGrainsProp@b0745`.
- Supported `O-frame:LemEiContainedInPlaneRescaled@b0745`.
- Supported `O-frame:grainsDecompBroad@b0745`.
