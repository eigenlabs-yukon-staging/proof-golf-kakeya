# Signed volume gains from a failed convex gap

This entry uses the balanced physical mesh and arbitrary-error tube and prism bounds of the accepted parent. It replaces the original high-population first crossing by a direct argument inside a robustly failing relative gap. The resulting three alternatives supply the all-scale Frostman case, small intermediate absolute-error case, and flat-factor case described in the protected introduction. The zero-rate proof uses the same signed population calculation in the high and low cases.

## The flat alternative in a relative gap

The relative version of the balanced-gaps lemma either gives the all-scale hypothesis or gives three round gaps with a long middle gap. A small normalized middle population bounds the absolute error by multiplying the relative test by that population. This is the intermediate absolute-test alternative. The remaining case has large normalized population while every interior mesh radius has a robustly failing relative test.

Fix a normalized middle parent and a shading of its actual middle children. Keep children above half the mean shade density and carry their whole fine subtrees. Factor the actual children inside each ancestor at the last mesh radius just below the coarse edge of the failing region. Retain common dyadic side lengths. The number of these round ancestors is bounded by phase packing. Discard ancestors with child load below a fixed power fraction of the original child count divided by that packing bound. This only loses a small share of the retained children, even when the ancestor populations are uneven. In each surviving ancestor, the ambient convex test is now large because the middle population was large. The factorization theorem gives each physical rectangle a lower owned load proportional to its volume times that ambient absolute error.

For a rectangle of short sides a and b, two true endpoint grids bound its owned population by a constant times the square of the area ratio to a fine tube. Comparison with the lower owned load forces b to be larger than the fine boundary of the failing region. The robust relative test at the starting ancestor forces ab to be small relative to the square of that ancestor's radius. This follows by summing the local convex tests on the intersections of a test with the owned rectangles. If the sides are still nearly equal, the radius just above b is also below the coarse boundary of the failing region. Each factor's owned labels have only boundedly many actual ancestors at that radius. Keeping the largest such group in one actual ancestor costs a constant. The same convex intersection tests would now give a small relative error in every retained ancestor. The whole-subtree retention exceeds the floor of the robust failure hypothesis. This is a contradiction, so the rectangles have a power-size aspect separation.

The relative outer test follows from the global fine relative error and disjoint assignments, after balancing loads. The affine round-parent chart and padded round models retain the original shades and their relative tests. Choose the conflict color on the actual enlarged boxes. Inside each starting ancestor the original upper factor test bounds those conflicts. Phase separation of starting ancestors controls the remaining conflicts. In particular, the aggregate prism estimate applies to the assigned families in their actual comparable charts. These are the families used in the signed gain.

## Joining the three gaps

The two signs use the same population ratios, branching products and choice of endpoint. If an endpoint has logarithmic length above the fixed cutoff and meets the already admitted threshold, its gain survives the other two arbitrary-error bounds through the marked-cell product. If both endpoints fail, the sign of the middle logarithmic population contribution agrees with the entering sign and has a fixed margin.

In the high case that middle contribution is incompatible with the intermediate small-population alternative. The flat alternative gives a middle gain through the aggregate prism product. In the low case the small middle population bounds total factor area. The robust upper tests then force eccentric factors if necessary by examining an actual larger round ancestor. The two-layer transfer of fine shades through those intermediate round hosts preserves their original fine-union density. Multiplying the inner and outer prism bounds gives the corresponding aspect gain. The loss hierarchy leaves a common strict gain below the proposed admissibility boundary.

## From signed gains to the endpoint

The large-error comparison invokes the high signed gain on the additional occupied phases of the copy construction, or the low gain when a large relative error corresponds to small population. The occupied-profile theorem then applies inside a long normalized gap where the relative tests fail. The marked-cell product transfers its fixed gain to the fine union across the remaining scales. The admissible rates have their infimum because the loss in the definition is arbitrary. Rate two is available by an average shade on a nonempty tube family. A strict improvement at every positive admissible rate forces rate zero.

The theorem states the two zero-rate assertions for the full exponent range and thus includes both original endpoint labels, at zero and at the Wolff exponent one half. The zero-rate weak assertion follows by taking half the loss and absorbing the small entering slab error. Monotonicity then proves the retained equivalence at any nonnegative rate. The generalized aspect comparison still includes the exact rho-equals-delta specialization and the actual aggregate incidence bound.

The direct volume alternatives for the four original comparisons use the established zero-rate D assertion. They keep the original labels and the quantitative cases consumed by the fixed table. The proof of their common volume output uses loss half the entering positive rate. The published slab inflation proposition and its round corollary remain available at this stage.

The formal mathematical parent is the accepted 86-page proof with a nonempty tube-rate domain and the finite-parameter shape estimate. The declared dependencies also attribute the established signed-gain pieces and physical geometry reused in the new proof. The proof text, its cited statements, and all protected passages are in the generated packet. The entry declares zero experiments.

Exact packet SHA-256 de11160a72499ae0c1818318c0a2914e1411ae9fc1b655637a7834031feeceed.

builds on: accepted state 82ae696e1a67608e4c369ca9a2455505f59b18c8e0f7e0b12bf0d3f5d2ab935c (depth 2), 4595 lines, 86 pages
resulting state: d7077944d1a10c3ad37c270e994df91948a1a098278409533c874873d1cf8c75 (depth 3), 2731 lines, 51 pages
cut: 1864 lines (an entry must cut at least 54, one page)
obligations: 38

The native and pinned source checks passed. Credential-free local intake cannot resolve the prior-result source, so the dependent runtime and isolated experiment phases did not complete locally. The hosted review resolves the authenticated prior result. No experiments are declared.
