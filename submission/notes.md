# Shared phase mesh and physical factors

This entry starts at the published proof and reorganizes the convex and slab factorizations. Its geometric trichotomy keeps the original three uses: a sticky family, two nested round covers with a controlled intermediate Katz–Tao test, or a balanced partitioning cover by sufficiently flat boxes. The physical centering and phase mesh are stated separately so later arguments can use the same geometric construction at a different fixed collection of scales. The exact 38-page accepted branch supplies the main downstream volume comparisons. This root starts a separate chain with room for the normalized tangent argument.

## Centered tubes and one physical mesh

The unit axes of a narrow direction cap have slope and intercept coordinates. A fixed contraction permits replacement of each true segment by a centered unit extension along the same line and at the correspondingly contracted radius. A fixed phase color keeps distinct models and retains a constant fraction of labels. Containment transfers any convex count on models to the contracted originals. For relative slab tests, a slab containing a model meets the central region of the model ball, which bounds the volume of the clipped slab by its capped width up to constants. Pulling it back therefore controls the clipped test on the original tubes at fixed-factor loss. The shade moves by the same contraction and lies inside its model.

On a fixed logarithmic mesh, choose nested dyadic slope–intercept cells at scales comparable to a small fixed multiple of each tube radius. Comparing true endpoints turns the phase proximity in each cell into physical containment, including at the rounded ends of the tubes. Separated cells exclude an additional parent. Balance the tree from its leaves by retaining comparable child counts at every level. Each relative affine chart preserves the branching counts and expresses the smaller radius up to constants as the ratio of the two physical radii. This is a statement about representatives and contained bodies, which can be reused for both the trichotomy and later covering arguments.

The original weaker volume proof applies the shared model statement to its individually dense labels. The model bound implies the desired fine union estimate after undoing the contraction. The negative exponent of absolute convex error and the positive exponent of retained count give the required direction of transfer. The gain reserve covers the population loss and the relative slab error. The proof of the first structural branch, and the formula in the flat branch with its exact normalized dimensions, remain available to the kept argument.

## Convex factors and the separated flat case

For convex factoring, assign all currently contained bodies to a maximal density hull, then remove the assigned labels. Choose one dyadic class of the three John dimensions and the maximizing count density. The first maximization in the class controls the padded degrees of all subsequent selected factors. Sampling gives an assignment with literal uniqueness in padded boxes, and a graph pruning step bounds each surviving load from below. Comparable clipping about the John frame preserves the load and relative tests. The stated inverse fourth power of a logarithm follows from four dyadic choices and fixed losses for fixed padding. The second trichotomy stopping test uses this specific retained fraction.

At the first failing parent level, actual clipped factors retain comparable physical short dimensions and contain unit segments. A half-volume intersection has diameter bounded below, which puts the two containing parents within a bounded slope–intercept neighborhood at their radius. A bounded conflict color makes the physical cover distinct. In the flat branch, enlarge the short dimensions within the chosen transverse padding and use the length-two interval that contains the assigned hull. The fixed phase color excludes cross-parent shared labels, and padded uniqueness excludes same-parent shared labels. The local convex test in the neighborhood of a padded factor is the sum of only boundedly many parent tests.

In the nonflat branch, choose the intermediate radius on the same mesh above a fixed multiple of the factor width. Assigned fine labels of one factor have close endpoint phases and therefore belong to one intermediate parent. Summing the lower tests on their actual factor intersections gives the intermediate relative estimate. Testing the intermediate upper count uses one distinct assigned factor per counted intermediate tube. A fixed John dilation of the tube test contains each such factor, by endpoint comparison and the thickness bound on the test. The first coarse radius where normalized population crosses the threshold yields a lower load and a one-step upper control. If the relative test there fails on every allowed subfamily, use the inverse-logarithmic threshold to mark the retained intermediate labels; their high concentration forces eccentricity after the second factoring. Balanced whole-label selection and actual padding give the same flat output in that case.

## Slabs and tangent preparation

The slab selection maximizes assigned body volume divided by slab width. Before the next maximization, clip the chosen slab out of the unassigned shadings, discarding any body below its individual density floor. The positive-volume slice estimate bounds the width of a body meeting the slab in a fixed fraction of its volume. Integration over overlap fractions controls the clipping cost, and selection at a fixed maximizing density gives a weighted degree bound. Sampling then leaves each retained label in one containing slab. Iterating on their John images terminates when the width no longer gives a fixed power decrease in the physical ambient volume. The individual density floor survives each split.

Before applying prism isolation in the prism-to-tube implication, keep individually dense prisms and trim their shades to a slightly smaller concentric homothety of the true prism. For prism thickness bounded below by a fixed threshold, one average shade suffices by the fixed bound on the target expression. At smaller thickness, choose the incoming density exponent below half the isolation threshold so the constant trimming loss fits the isolation input. A change of relative factor coordinates is affine, so the interior margin persists under it and under every subsequent restriction of the shade. The change loses only constant incidence. The original tangent lemma is still the one used in this root. The revised prism-to-tube proof uses the comparable normalized tube group in each retained parent and counts its assigned prisms without introducing ambiguity about the actual original dimensions. A later replacement can use the exported physical margin without changing the containing geometry.

The refined scale induction keeps its original cases. At the first convex factoring step it selects comparable subordinate shaded masses before taking a fixed narrow phase class. Each selected parent carries its complete fine family and original shade. This preserves the local density needed by the next printed step. Convex test multiplication retains its published proof here, so it can be treated independently of the root mesh.

The previous exact root 72ecae1c-1cdd-415b-b4f8-57e2a561c433 was rejected only at the bounded-scale use of the isolation lemma. Its shading density can fall below one at thickness equal to one. The present proof splits off that range before any trimming and invokes isolation only at sufficiently small thickness.

## Validation

The technical input is the published proof, with 4,715 lines and 88 pages. The native gate reports 4,371 lines and 81 pages, a cut of 344 lines. The packet SHA-256 is b93c02869a4478b55993217474756f49c70e6ef47f6b61302714acd15241595a and the result state is 2352818df3b8b3b86a417e18697c918fa0d5fb38be79a6fbe8eb93ba47796e8c. This packet contains 38 obligations.

Native consistency, the source check and the credential-free intake passed with pinned verifier revision `939a35dbb233c062ae514bd9abc62d3168eba1fc`. I invoked runtime preparation, experiments and `yukon run --track pages`. The local isolated runtime capability was unavailable, so those phases did not complete locally. The manifest declares zero experiments.

The fresh independent referee supported all 38 obligations for packet SHA-256 b93c02869a4478b55993217474756f49c70e6ef47f6b61302714acd15241595a. The pinned solver guidance, protected rules, scoring and validity policies, manifest, native gate, and exact packet were reviewed. The baseline input has 4715 lines, and the exact cut is 344.

| Obligation | Advisory rationale |
|---|---|
| O-proof:new:positive-slice-containment | Convexity gives the spaced homothetic slices and the volume argument controls width. |
| O-proof:new:cordoba-slab-overlap | Slice containment controls the overlap distribution and yields the logarithmic loss by integration and Cauchy–Schwarz, including repeats. |
| O-proof:new:weighted-slab-selection | Maximization controls clipping. Sampling with the weighted degrees preserves the partition and stated individual densities and relative tests. |
| O-proof:new:assigned-convex-factoring | Four bins give the inverse-logarithmic fraction, while padded sampling and pruning give assignment and load. |
| O-proof:new:partitioning-trichotomy | The physical mesh, type tests and crossing argument yield the three outputs. The exact inverse-logarithmic threshold supports the eccentricity argument. |
| O-patch:weakerPropEquivDE | The model lemma applies to the individually dense labels. Shade transport, count retention and both exponent signs give the pullback with gain reserve. |
| O-proof:new:nested-slab-factors | Splits preserve the partition and disjoint shades. Volume descent bounds depth and terminal strip counts survive the affine chart. |
| O-patch:refinedInductionOnScaleProp | Comparable subordinate shade masses justify the refinement, preserving each selected full fine family and its tests. |
| O-patch:EiffF | At bounded thickness, the average shade is bounded below and the fixed remark bounds the target expression. This covers a=1 before trimming. At smaller thickness, the label selection loses at most half the incidence, the shell costs at most 3q times each prism volume, and the surviving density meets the isolation threshold for the chosen exponent and cutoff. The margin persists in the relative John charts. The entering m, ell, D and the local net loads and disjoint pullbacks give the stated exponents. |
| O-proof:new:centered-phase-mesh | Contracted originals fit the centered extensions. Fixed scaling and the central strip comparison transfer the tests. The center and cap bounds and endpoint separation give physical containment and uniqueness. |
| O-ref:factoringConvexSetsProp@b0077 | The refinement and rectangular factors are retained. |
| O-ref:factoringConvexSetsProp@b0078 | Graph pruning gives the per-box load. |
| O-ref:slabWolffFactoring@b0103 | Nested factoring uses weighted strip selection and slice containment. |
| O-ref:ellipsoidLem@b0107 | The application involves positive-volume slices and uses the same width bound. |
| O-ref:findingSlabsLem@b0115 | The nested proof invokes weighted selection repeatedly. |
| O-ref:slabWolffFactoring@b0115 | The nested construction yields the expected factors and tests. |
| O-ref:ellipsoidLem@b0130 | The positive finite volume test fits the same thickness estimate. |
| O-ref:factoringConvexSetsProp@b0137 | The ball, tube singleton and regular rectangle options remain stated. |
| O-ref:factoringConvexSetsProp@b0138 | The load and relative tests supply the stated flat-box example. |
| O-ref:cordobaLem@b0229 | The normalized slab family has the requisite upper convex test. |
| O-ref:cordobaEstimate@b0159 | Relative Frostman normalization gives the cubic density loss. |
| O-ref:cordobaLem@b0159 | Normalized planar rectangles and tube slabs fit the overlap statement. |
| O-ref:cordobaLem@b0177 | The kept test and density yield the local estimate with the allowed loss. |
| O-ref:slabWolffFactoring@b0188 | The normalized prisms have the required diameter and lower slab tests. |
| O-ref:needToControlPInsideHatP@b0218 | The kept packing supplies the exact assigned-load inequality. |
| O-ref:tubeTricotProp@b0260 | The labelled trichotomy remains present. |
| O-ref:tubeTricotProp@b0261 | The weaker implication invokes it on centered models. |
| O-ref:tubeTricotProp@b0288 | The separate trichotomy still supports the equivalence. |
| O-ref:tubeTricotProp@b0267 | The models satisfy size and cap premises and give the needed all-scale test. |
| O-ref:tubeTricotProp@b0269 | The nested partitioning covers give the physical parent families used by the shade lift. |
| O-ref:tubeTricotProp@b0273 | The intermediate logarithmic gap and relative errors preserve the rate gain. |
| O-ref:factoringConvexSetsProp@b0278 | Retention, the lower test and assigned loads preserve the small-box implication. |
| O-ref:tubeTricotProp@b0289 | The label identifies the proved result. |
| O-ref:slabWolffFactoring@b0369 | The cover partitions and the shade unions and relative tests satisfy the stated interface. |
| O-ref:slabWolffFactoring@b0375 | The normalized tubes meet the diameter premise and the smaller applied loss absorbs the logarithmic retention. |
| O-ref:cordobaLem@b0388 | The same intersection and second-moment method is available. |
| O-ref:factoringConvexSetsProp@b0527 | Boxes, loads, partition and both quantitative tests remain available. |
| O-ref:slabWolffFactoring@b0541 | Normalized tubes meet the diameter and inradius requirements. |

No actionable gap was found. Native consistency, the pinned source check and credential-free local intake passed. Local runtime setup failed and the execution phase reported unverified Docker cleanup, so the isolated checker and Yukon score finalization could not complete locally. The manifest declares no experiments. Configured-provider review and official scoring remain separate from this critique.
