# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Compatible round charts and the marked volume product
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state b3587f31041089466cf75aacf04d0bff3b4e681e97038d152946d840a1ff7c53 (depth 1), 4222 lines, 79 pages
- resulting state: 36d73e60e4efa73889aeb1e17feb7ff5f1f5a898d10aa2edb1cb51fdb0220861 (depth 2), 4130 lines, 77 pages
- cut: 92 lines (an entry must cut at least 54, one page)
- obligations: 31

## Operations

### Operation 1: add `new:owned-round-factors` (Proposition N2.1)

Submitter's reason (a hint, never evidence): Only the round-tube applications need this auxiliary factorization. A unit segment fixes the long John width, and ownership directly supplies the upper and local relative convex tests.

New proposition, label `assignedFactoring`, printed as Proposition N2.1.

[NEW a00671d15d5393407]
\label{assignedFactoring}
For a nonempty indexed family of $N$ round $\delta$-tubes of common volume $v$ in the unit ball, put $K=C(1+\log(N/\delta))^3$ for a dimensional $C$. A refinement $\tubes'$ of at least $N/K$ labels has a cover by congruent rectangles $\mathcal W$ of long width comparable to one, with each whole label assigned to a containing rectangle. The owned loads are $K$-balanced and at least $K^{-1}\CKT(\tubes')|W|/v$. The cover has absolute convex error at most $K$ and the owned groups have relative convex error at most $K$ in their factor charts. The rectangles stay in a fixed John dilate of any convex body $R$ containing the input.

[NEW aa42a0a9778d2f420]
For rectangles successively peel hulls maximizing remaining tube volume divided by hull volume. Since each has length comparable to one, pigeonhole just the two short John widths and decreasing maximizing density, all dyadically. The density lies in $[1,N]$, so the selected class owns at least a fraction $1/O((1+\log(N/\delta))^3)$ of the labels. At its first removal the remaining labels have absolute error at most $m$, twice the bottom of the density class. Enclose the hulls in equal-size John rectangles of common volume $w$, each a fixed dilation enlargement of its hull and hence lying in a fixed John dilate of $R$. Each owns $\gtrsim mw/v$ labels. Merge coincident rectangles. All loads are also at most $mw/v$ by the entering upper test, and $\CKT(\tubes')\le m$. A test containing rectangles counts their disjoint loads and gives their absolute bound. Inside one rectangle the same test divided by its owned load in John coordinates gives the relative bound.


### Operation 2: add `new:translated-tree` (Proposition N2.2)

Submitter's reason (a hint, never evidence): Supply the stated result.

New proposition, label `factorizationProp`, printed as Proposition N2.2.

[NEW a420220fc6deb82af]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/1000$, supply a nonempty family of $\delta/1000$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW a96914d704f696079]
Let $\eta_0$ be the input error exponent. Center the models by Lemma \ref{centeredModels} and take its balanced mesh $r_j\sim\delta^{j/J}$ with $2/J<\eps/2$. At any mesh level assign each representative through a fine descendant to an original covering tube of radius $r_j\lesssim q\lesssim r_j\delta^{-\eta_0}$. A cover owns $O((q/r_j)^4)$ representatives by phase packing. The assigned covers of a convex test fit its John box padded by $O(q)$ in the short directions and a fixed factor axially, by endpoint comparison after undoing the fixed contraction. The volume ratio is $O((q/r_j)^2)$, so the canonical absolute tests cost $O(\delta^{-5\eta_0})$, including at the fine radius. Put $\eta=6\eta_0$.

[NEW a5189f72f8bc15a9f]
Write $k_j$ for the common branching up to constants. A parent test gives $k_j\lesssim\delta^{-\eta}(r_{j-1}/r_j)^2$. Simultaneously translate sibling lists by Lemma \ref{findingGoodRotationManyFamilies} at loss $\eta$, using $A_j=\lceil r_{j-1}^2/(M_jr_j^2)\rceil$ shifts for maximum load $M_j\sim k_j$. Recenter axes after translation. This costs only constant factors in convex tests, by padding axially, so their absolute error is $\lessapprox_\delta\delta^{-2\eta}$. For large fixed $C_0$, select a phase color with separation greater than $100C_0r_j$ at each list. The convex test of an $O(r_j)$ phase cluster bounds conflicts by $\lessapprox_\delta\delta^{-2\eta}$. The surviving sibling counts are at least $\gtrapprox_\delta\delta^{2\eta}(r_{j-1}/r_j)^2$ and at most $\lessapprox_\delta\delta^{-\eta}(r_{j-1}/r_j)^2$.

[NEW a580f55af95f30367]
Use radius $C_0r_j$ at intermediate nodes and the fine model radius at leaves. Shifts along a path sum to less than $1/2$, so the centered output models lie in the unit ball and the fine models contain the contracted original translated segments with their radius neighborhoods. A child differs from its parent by $O(r_{j-1})$ in phase, so large fixed $C_0$ gives containment. The larger separation of distinct parents also separates their child lists. Transfer the absolute sibling tests by fixed padding to these larger models. Lemma \ref{KTWSubMultiplicativeTubes} bounds the local fine absolute tests by $\lessapprox_\delta\delta^{-2J\eta}$. The lower branching bounds give local populations at least $\gtrapprox_\delta\delta^{2J\eta}$ times normalized radius capacity, and balance costs $\lessapprox_\delta\delta^{-3J\eta}$. This gives the local Frostman tests at every mesh level, and the mesh misses any radius by at most $O(\delta^{-2/J})$. The copy count $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ follows by multiplying the upper population bounds and the original balanced branching. Take $\eta_0$ small relative to $\eps,J$.


### Operation 3: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 4: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): The new factorization supplies containing models for contracted shades rather than exact isometric copies. Carry out the full shading, tolerance, and volume comparisons for that different output.

Removed by this operation (2 blocks):

[REMOVED b0633]
Apply Proposition \ref{factorizationProp} with a small value $\eps_1$ in place of $\eps$. We may do this, provided $\eta$ is selected sufficiently small depending on $\eps_1$. Let $\tilde\tubes \subset \bigcup_{i=1}^N A_i(\tubes)$ be the output from Proposition \ref{factorizationProp}. Note that each $\tilde T\in\tilde\tubes$ is of the form $\tilde T = A_i(T)$ for some index $i$ and some $T\in\tubes$, and hence we can define the shading $\tilde Y(\tilde T) = A_i(Y(T))$; we have $|\tilde Y(\tilde T)| = |Y(T)|\geq\delta^{2\eta}|T|$, and hence $(\tilde T, \tilde Y)_\delta$ is $\delta^{2\eta}$ dense.

[REMOVED b0634]
If $\eps_1$ and $\eta$ are chosen sufficiently small depending on $\eps$, then we can apply Theorem \ref{WZThm52} to conclude that
\[
N\Big|\bigcup_{T\in\tubes}Y(T)\Big| =  \sum_{i=1}^N\Big|\bigcup_{T\in\tubes}A_i(Y(T))\Big|\geq \Big| \bigcup_{i=1}^N \bigcup_{T\in\tubes}A_i(Y(T))\Big| \geq \Big|\bigcup_{\tilde T\in\tilde \tubes}\tilde Y(\tilde T)\Big| \geq \kappa_\eps \delta^{\eps}.
\]
Re-arranging and noting that $N\leq K_{\eps}(\#\tubes)^{-1}|T|^{-1}$, we obtain \eqref{katzTaoEveryScaleStickyKakeyaIneq}, with $\kappa=\kappa_{\eps} K_{\eps}^{-1}$.
\end{proof}


### Operation 5: add `new:translate` (Lemma N2.3)

Submitter's reason (a hint, never evidence): Supply the stated result.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N2.3.

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

[NEW a05563bcd1d015e98]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The midpoint must project onto the $a\times b$ face, so projected density $O(\rho^{-2})$ gives $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-c_0L}$. Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C\log(2/\delta)$ proves \eqref{favorableCKTBd}. Endpoint comparison through the translated child gives $O(1)$ contributing parents by phase packing. Sum their bounds.


### Operation 6: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 7: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 0 proof blocks (14 lines).

[REMOVED b0660]
\begin{cor}\label{corFactoringSingleScale}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $\tubes$ be a set of $\delta$-tubes, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that for each $T_\rho\in\tubes_\rho$, we have that $\tubes^{T_\rho}$ is regular with granularity $(\delta/\rho)^{\eta}$.

Then there exists a set of rigid transformations $\mathcal{A}$ with $\#\mathcal{A} =   2\big \lceil \frac{\#\tubes_\rho}{\#\tubes\phantom{_\rho}} \frac{|T_\rho|}{|T|}\big\rceil$ and
\begin{equation}\label{ATRhoSubset3TRho}
A(T_\rho)\subset N_{3\rho}(T_\rho)\quad\textrm{for each}\ A\in\mathcal{A},\ T_\rho\in\tubes_\rho,
\end{equation}
so that

\begin{equation}\label{favorableCKTBdInsideRho}
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes)\Big)[N_{3\rho}(T_\rho)]\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho.
\end{equation}
\end{cor}


### Operation 8: add `new:prism-bound` (Lemma N2.4)

Submitter's reason (a hint, never evidence): Use exact rectangular enclosures for the local transverse filling test and rescale only the normal when the incident lists are flat. Use one global resolution for the volume losses.

New lemma, label `prismBound`, printed as Lemma N2.4.

[NEW a3065a87dcbca48ae]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$ suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}/F$ on nonempty $\delta^\eta$-dense tube families of arbitrary relative convex Frostman error $F$. Under $A(s)$, fix $C>0$. For each $\eps>0$ and suitably small $\eta>0$, an indexed nonempty $\Delta^\eta$-dense family of at most $\Delta^{-C}$ affine round tubes or boxes of John dimensions $a,b,1$ in a fixed ball, $0<\Delta\lesssim a\le b\lesssim1$, has shaded volume $\gtrsim\Delta^\eps b^s/F$ at arbitrary relative convex error $F$.

[NEW ab394dc39601b8072]
Let $N$ be the entering indexed label count and $F$ its relative convex Frostman error. For bounded-below $\Delta$ one average shade suffices. Set $\theta=\Delta^t$ with $t$ small. In bounded depth-$j$ charts enclose the actual bodies in common rectangles of widths comparable to $a_j=a\theta^{-j},b,1$. Carry each label shade and regularize it on its rectangular enclosure by Lemma \ref{everySetHasARegularShadingLem}. Before regularizing and after taking reference shades, discard densities below $\Delta^{2\eta}$. Each such discard costs $O_t(\Delta^{2\eta})$ of the entering total label volume.

[NEW a067db0f3672575f2]
Pad the rectangular enclosures to congruent ones and regularize their shades there before the stopping test. Stop if the width ratio is at least $\theta/100$, since one shade fills a fraction $\gtrsim_t\Delta^{2\eta}\theta$ of its $b$-neighborhood. Otherwise stop when half the incidence sees a partner at angle at least $\theta$. Keep these points as reference shades above the density floor. Lemma \ref{OnePrismWithTangentPlanes} applies in the common enclosures with the regular indexed companion list. It fills a fraction $\gtrapprox_\Delta \Delta^{12\eta}\theta$ of the $b$-neighborhood.

[NEW a058a1845a1ae52e8]
Otherwise the unflagged anchors have pointwise normal diameter at most $2\theta$ by the triangle inequality. Finite shifted grids for the normal projection matrices put each such list in one cell of diameter $O(\theta)$ in at least one grid. Keep one grid by incidence and retain lists in single cells; their shaded unions are disjoint across cells. Each body has normal extent $O_t(\theta)$ in its bin, so one shifted strip residue of width $O_t(\theta)$ retains a constant incidence share in disjoint strips containing their whole labels. In the strip rescale that normal by $\theta^{-1}$ and translate its offset to zero. This chart remains bounded. On every plane whose normal is in the bin the map and its inverse restricted to the image have bounded norm, since the component along the representative normal is $O(\theta)$ on that plane. The transformed thickness is $O_t(a_j/\theta)=O_t(b)$, so the two long widths stay comparable to $b,1$. The determinant scales volume by $\theta^{-1}$, giving shortest width comparable to $a_{j+1}$. The constants accumulated at at most $O(1/t)$ steps are harmless, and retained incidence in original units is at least a logarithmic fraction of the input, less the discarded $O_t(\Delta^{2\eta})$ share of original label volume per step.

[NEW aa2a0bf14ed047774]
In each terminal chart with Jacobian $J$, contract by a fixed factor and enclose the reference neighborhoods in padded unit round models at radius comparable to $b$. Assign each model to a representative from a maximal essentially distinct subfamily. Half-overlap forces angle $O(b)$ by the pair intersection bound $O(b^3/\sin\gamma)$ at angle $\gamma$. Intersection and the common unit length put each assigned model in a fixed dilate of its representative. Keep a dyadic class representing $n$ original labels with common load. Each representative carries its own actual neighborhood shade. A convex test counts the assigned originals inside a fixed dilation pulled back to the original chart, giving relative error $\lesssim_t FN/(Jn)$. If $b\le \Delta^{\eps/16}$, use $A(s)$ at loss $\eps/4$ with $t,\eta$ below its density tolerance on this range. For larger $b$ a single representative shade suffices by $b^2\ge \Delta^{\eps/8}$ and the relative error bounded below. Divide the volume by $J$ to obtain $\gtrapprox_\Delta \Delta^{\eps/2}b^s n/(FN)$. The disjoint terminal unions and the surviving reference count give the result.


### Operation 9: add `new:rectangular-product` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Test indexed widened hosts in the same prism theorem, and use padded outer boxes directly for the volume comparison.

New lemma, label `prismProduct`, printed as Lemma N2.5.

[NEW aef0f74be02abe1bc]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty indexed rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a nonempty group of indexed fine $\delta$-tubes of local relative error at most $F_{\rm in}$. Their total fine shade incidence is positive, with aggregate density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. The total number of indexed fine label--box incidences is polynomial in $1/\delta$, allowing a label in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host.

[NEW abd314733a0928825]
Let $U$ be the fine shaded union. Discard boxes below half the aggregate density. Balance gives a $\gtrsim\delta^{O(\eta)}$ fraction above the cutoff. In any such box $W$, every half-incidence restriction has relative volume at least $\Lambda\gtrsim\delta^{\eps/4}(\delta/a)^s/F_{\rm in}$: use Lemma \ref{prismBound} at precision $\delta$ and loss $\eps/16$ on the affine tubes in the $W$ chart, of John widths comparable to $\delta/b,\delta/a,1$. Partition each $W$ into cells with sides comparable to $a$. Keep fine shades in cells where their union density is at least $\Lambda/2$. They retain at least half the incidence, since the other cells would otherwise contradict the local lower bound.

[NEW a88d8cc899e27f2d6]
Mark each host's axial $\rho$-cells meeting retained fine shade. A fine tube contributes at most $O(\rho\delta^2)$ in one cell, so the balance assumptions give mean marked length fraction $\gtrapprox_\delta\delta^{O(\eta)}$. Widen the hosts to radius $Ca$ and shade the corresponding axial intervals with full widened sections. They stay within $O(a)$ of their marks. In the $W$ chart their John widths are $a/b,1,1$: the scaled direction has an order-one component off the short axis, the $a$-ball spans the short axis, and the volume is comparable to $a/b$. Every test counting widened indexed hosts counts their original hosts, so their relative error remains small. Lemma \ref{prismBound} at precision $\delta$ gives union density $\gtrsim\delta^w$ for any fixed $w>0$ at sufficiently small $\eta$. The widened shades lie in a fixed dilate of the box.

[NEW a3f342890bbb21771]
Every induced point sees the original $U$-density $\gtrsim\Lambda$ in an $O(a)$ ball, using the retained cell of a fine witness for its mark. Reverse the incidence integral to obtain $|U|\gtrsim\Lambda$ times the induced box shade union. The dilated boxes have outer relative error bounded by the same test divided by the retained fraction, since each contains its entering box. Lemma \ref{prismBound} at precision $\delta$ and loss $\eps/16$ gives induced union volume $\gtrsim\delta^{\eps/4}b^s/F_{\rm out}$. Use $w$ sufficiently small for this last prism application, then take $\eta$ below the earlier input tolerances.


### Operation 10: remove `new:phase-mesh` (Lemma N1.2)

Submitter's reason (a hint, never evidence): No active proof invokes this historical auxiliary result.

Removed: the statement below and its 2 proof blocks (23 lines).

[REMOVED a6405e23ca74ec46f]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.


### Operation 11: add `new:phase-mesh-and-gaps` (Lemma N2.6)

Submitter's reason (a hint, never evidence): Construct the prescribed separated physical mesh once and use it to perform the robust gap splits.

New lemma, label `centeredModels`, printed as Lemma N2.6.

[NEW a3e64dd1e75a88805]
\label{centeredModels}
For a fixed $C>100$, every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant share of its labels, with cap aperture and center norms at most $1/1000$. They contain the corresponding tubes contracted by $1/1000$, with both convex errors increased by at most constants. Write the axes as $(z,p+zu)$ in this cap. \label{phaseMesh}For each fixed positive integer $L$, a centered family with these cap and center bounds and fine radius $\delta$ has, for small enough $\delta$, a subpower refinement in a balanced partitioning round mesh of radii $r_i=\delta^{i/L}$, $0\le i\le L$, with $Cr_i$-separated phases $(p,u)$ at each level.
\label{convexGaps} On sequences of these centered families with subpower absolute or relative convex error take $1\ll L\ll\log(1/\delta)$, where subpower means $\delta^{o(1)}$. Fix $0<e'<e<1/20$. Along a subsequence retain a subpower share of leaves with either the corresponding every-scale tests at $\delta^{-e+o(1)}$ error, or three balanced round gaps at radii $1,\theta,\tau,\delta$ with subpower local errors of that kind and $d=\tau/\theta\le\delta^e$. In the latter case some $w>0$ works in each middle parent for every selection of whole $\tau$ subtrees retaining $\delta^w$ of its leaves. At each inherited relative radius in $[d^{1-e'},d^{e'}]$, the occupied ancestors have absolute error above $\delta^{-w}$ for the absolute test, or some ancestor has retained child relative error above $\delta^{-w}$ for the relative test. \label{inheritedRoundChart} In a selected middle parent its axis shear gives a comparable separated round hierarchy with the same ownership, loads and convex tests up to fixed factors.

[NEW af9826b7a1d17b2f3]
Keep one narrow cap by count. Contract and use unit axes centered at their points nearest the origin. Fixed intervals on the original axes and essential distinctness bound the number of original labels per fine phase cell. Retain a separated residue class and one label slot per cell. Each new model contains its original contracted tube, so its tests inherit by scaling and the constant retained count; carry the contracted shades.

[NEW aaec8470e3fc2ca56]
Take nested dyadic phase cells of mesh comparable to $c r_i$ for small fixed $c$ and center radius-$r_i$ parents on representative axes in their cells. At level zero use one common root and at the last level the fine models. In a cell the centered unit endpoints differ by $O(c r_i)$, while the next radius is $o(r_i)$. This gives literal containment. Separate the cells by $Cr_i$ using finitely many residue colors per level and select by descendant count. The same endpoint bound excludes other parents. Dyadic balancing by the numbers of children costs $(C'\log(1/\delta))^{O(L)}$ over the mesh.

[NEW ad2e7fb7d5bf2edb0]
For sequences choose $L$ growing sufficiently slowly by diagonalizing those fixed-depth estimates, keeping $L=o(\log(1/\delta)/\log\log(2/\delta))$. Split a long gap at an interior radius if a subpower share of qualifying parents admits subpower choices of whole subtrees passing the proposed local test with subpower error. Rebalance using the same mesh estimate. The other half inherits by restriction for the absolute test and by Remark \ref{FrostmanWolffInheritedUpwardsDownwards} in the relative case. Old tests survive because the loads before and after selection are balanced.

[NEW a7bdca0c164ab8beb]
At most $1/(ee')+1$ splits occur. Compose absolute tests by Lemma \ref{KTWSubMultiplicativeTubes}, and relative tests by also dividing by the product of intermediate population-volumes. If every gap is short, the next installed scale gives the every-scale bound. Otherwise choose a long unsplit gap. For some fixed $w>0$, at no interior radius can a $\delta^{2w}$ leaf share of middle parents choose $\delta^{2w}$ of their leaves passing at error $\delta^{-2w}$. Otherwise diagonalize such tests with $w\to0$ to split the gap. The subpower number of radii makes the combined exceptional share $\delta^{2w-o(1)}$. Remove these middle parents and compose outside the gap; the stronger thresholds absorb subpower balancing losses in the stated obstruction.

[NEW af17004154d395243]
In a physical $\theta$ parent use $(z,y)\mapsto(z,(y-p-zu)/\theta)$ for its axis $(z,p+zu)$, with determinant $\theta^{-2}$. In the chart, old containment bounds each child axis's distance from its relative radius-$v$ ancestor axis at two separated heights by $O(v)$; their centered unit endpoints then differ by $O(v)$. After a common small contraction use radius-$Kv$ round models on the centered unit segments of the transformed axes. Fixed dilations compare them in both directions with the carried bodies of short widths comparable to $v$. Choose fixed $K$ above twice the endpoint bound. Since adjacent ratios tend to zero, the child radius plus displacement fits inside $Kv$. The initially prescribed phase separation excludes extra parents and half-overlapping models after both charts, with $C$ large relative to their fixed constants. Fixed padding transfers the convex tests and the assigned hosts with the same loads.


### Operation 12: add `new:marked-round-product` (Lemma N2.7)

Submitter's reason (a hint, never evidence): Isolate the marked-cell product for actual nested round models before the rate argument.

New lemma, label `markedRoundProduct`, printed as Lemma N2.7.

[NEW a94e1b6879d362263]
\label{markedRoundProduct}
Consider three nested levels of round tubes in a common unit parent, with a common radius at each level. Let $U$ be the union of the finest shades, each having density at least $\lambda$. Suppose at level $i$ every assigned group of children of one parent has relative union volume at least $b_i$ for any child shading of mean density at least $c\lambda$, with a sufficiently small fixed $c>0$. Then $|U|\gtrsim\prod_{i=1}^3 b_i$.

[NEW ab6703a8eaf1f82d2]
In a radius-$R$ parent put the caps into the end cells, and mark axial length-$R$ cells with child union density at least $c_1b_i$. The unmarked cells cannot carry half the child incidence, by the local hypothesis for small $c_1$. A child contributes at most $O(R)$ of its volume to each cell. Hence the marked cells form a parent shade of density at least a fixed fraction of the current mean. At the first level each marked point already sees the fine union at density $\gtrsim b_i$ in an $O(R)$ ball. At later levels integrate the child ball witnesses over the child union in a marked cell. The common child-ball volume bounds the reverse multiplicity, giving parent-ball density at least the old witness density times $\gtrsim b_i$. Take $c$ below the accumulated fixed density loss. A root witness gives $|U|\gtrsim\prod_i b_i$ for the fine union $U$.


### Operation 13: remove `new:tangent` (Lemma N1.3)

Submitter's reason (a hint, never evidence): The shared transverse estimate must apply to indexed rectangular labels.

Removed: the statement below and its 4 proof blocks (40 lines).

[REMOVED a143499a50475d5cd]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}


### Operation 14: add `new:indexed-transverse` (Lemma N2.8)

Submitter's reason (a hint, never evidence): The line overlap estimate counts actual companion shades even with repeated prisms.

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N2.8.

[NEW afce6acef32e5e78b]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $\mathcal P$ index finitely many $a\times b\times c$ prisms and their shades, with repetitions allowed. Write $\mathcal P_Y(x)$ for the indices whose shade contains $x$, taking the supremum over an empty list to be $-\infty$. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each reference in the indexed family, and with the family-wide $\theta_{\min}$ from Definition \ref{thetaMinDefn} computed over its indexed lists, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

[NEW a7d3aa7e3efa9f96a]
The angular condition uses a nonempty companion set at each reference shade point, and gives a partner normal at angle at least $\theta/2$ when $\theta>2a/b$. Write $H=1+|\log a|$ and $h=c_0\lambda b\theta/H$ for a small absolute $c_0$. If $h\lesssim a$, the reference shade suffices. Otherwise choose companions at angles at least $\theta/2$, then keep one dyadic angular class $\varphi$ with anchor mass $\gtrsim\lambda abc/H$. Set $r=h/\varphi$. The $3r$ collars of the tangential reference faces cost $O(ra(b+c))$, less than half this mass by the choice of $c_0$. Partition the remainder into cubes of side $r/100$. Each anchor's companion shade in its $r$-ball stays within the reference tangential faces and has normal displacement $O(h)$. By the inward rectangular intervals and regularity it has volume $\gtrapprox_a\lambda ar^2$.

[NEW a5a973d328893dd0e]
Divide the normal coordinate by $h$ and the two tangential coordinates by $r$ in a cube. The anchors now lie in thickness $t=a/h$. The confined companion portions lie in $O(t)$-thick slabs of bounded extent; each slab's unit normal has an order-one component along one of the two reference tangent axes, by $\varphi r=h$. Keep one such axis by anchor measure. An anchor mass $L$ gives $\gtrsim L/t^2$ anchors spaced by $t$ along a parallel line, by Fubini. For anchors $i,j$ along that line, two overlapping slabs have acute normal angle $\gtrsim |i-j|t$ when $|i-j|$ exceeds a fixed constant. Subtract their signed normal distances at an overlapping point and use the transverse component and bounded diameter. The intersection volume is $O(t/|i-j|)$ by the two normal coordinates, and $O(t)$ for nearby indices. Thus the sum of pair intersections per slab is $O(t(1+|\log t|))$. Cauchy--Schwarz on the companion portions gives chart union $\gtrapprox_a\lambda^2L/t$. Summing the physical cubes with bounded overlap gives volume $\gtrapprox_a\lambda^2(h/a)(\lambda abc/H)\gtrapprox_a\lambda^4 b\theta bc$.

[NEW a6aa859b364b832a2]
For the family conclusion at each reference anchor, the triangle inequality supplies a companion normal at angle at least $(\theta_{\min}-a/b)/2$ from the reference. Apply the estimate with $\theta$ comparable to $\theta_{\min}$, specifically $\max(a/b,\min(1,\theta_{\min}/2))$. The neighborhoods have comparable volumes, and the thicker neighborhood includes the one estimated.


### `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2) after this entry, in full

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

[b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.

[NEW a9e46ba523a7d211b]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$ and call its shifts $\mathcal A$. Each output tube $R$ contains $A(T)/1000$ for some $A\in\mathcal A$. Use $A(Y(T))/1000$ as its shade $\tilde Y(R)$. Its volume is $10^{-9}|Y(T)|\gtrsim \delta^{2\eta}|R|$. For the theorem tolerance $\eta_W$, take $2\eta<\eta_W$. Then at radius $d=\delta/1000$ the shades have density at least $d^{\eta_W}$ and the error $O_e(\delta^{-e})$ is at most $d^{-\eta_W}$ for small $\delta$.

[NEW ab93020305f7e9b3d]
Since these shades lie in the contracted shifted unions,
\begin{equation*}
 \kappa\delta^{\eps/2}\le\Big|\bigcup_R\tilde Y(R)\Big|\le10^{-9}\#\mathcal A\Big|\bigcup_TY(T)\Big|.
\end{equation*}
Now $\#\mathcal A(\#\tubes)|T|\lesssim_e\delta^{-e}$. Hence \eqref{katzTaoEveryScaleStickyKakeyaIneq} holds since $\eps/2+e<\eps$. At bounded-below $\delta$ use one shade and packing.


## Obligations

### O-proof:new:owned-round-factors

Is the proof of the new unit `new:owned-round-factors` (operation above) a complete and correct proof of its statement?

### O-proof:new:translated-tree

Is the proof of the new unit `new:translated-tree` (operation above) a complete and correct proof of its statement?

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:translate

Is the proof of the new unit `new:translate` (operation above) a complete and correct proof of its statement?

### O-proof:new:prism-bound

Is the proof of the new unit `new:prism-bound` (operation above) a complete and correct proof of its statement?

### O-proof:new:rectangular-product

Is the proof of the new unit `new:rectangular-product` (operation above) a complete and correct proof of its statement?

### O-proof:new:phase-mesh-and-gaps

Is the proof of the new unit `new:phase-mesh-and-gaps` (operation above) a complete and correct proof of its statement?

### O-proof:new:marked-round-product

Is the proof of the new unit `new:marked-round-product` (operation above) a complete and correct proof of its statement?

### O-proof:new:indexed-transverse

Is the proof of the new unit `new:indexed-transverse` (operation above) a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

Old text of `OnePrismWithTangentPlanes`:

[REMOVED a143499a50475d5cd]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

New text of `OnePrismWithTangentPlanes`:

[NEW afce6acef32e5e78b]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $\mathcal P$ index finitely many $a\times b\times c$ prisms and their shades, with repetitions allowed. Write $\mathcal P_Y(x)$ for the indices whose shade contains $x$, taking the supremum over an empty list to be $-\infty$. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each reference in the indexed family, and with the family-wide $\theta_{\min}$ from Definition \ref{thetaMinDefn} computed over its indexed lists, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismsWithTangentPlanes`:

[REMOVED a143499a50475d5cd]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

New text of `prismsWithTangentPlanes`:

[NEW afce6acef32e5e78b]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $\mathcal P$ index finitely many $a\times b\times c$ prisms and their shades, with repetitions allowed. Write $\mathcal P_Y(x)$ for the indices whose shade contains $x$, taking the supremum over an empty list to be $-\infty$. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each reference in the indexed family, and with the family-wide $\theta_{\min}$ from Definition \ref{thetaMinDefn} computed over its indexed lists, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0167]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.45]{prisms_fill_out_tube_good}
 \put (90,32) {$P_0$}
 \put (-5,27) {$N_{b\theta}(P_0)$}
\end{overpic}
\caption{The geometry of Lemma \ref{OnePrismWithTangentPlanes}.
For each $x\in Y_0(P_0)$, there is a prism (red) from $\mathcal{P}$ that intersects $P_0$ at $x$ at angle at least $\theta_{\operatorname{min}}$. For clarify, only two such prisms have been drawn. The union of these (red) prisms fills out a large fraction of every $b$-ball centered at a point of $P_0$.}
\label{prismsFillOutTubeFig}
\end{figure}


### O-ref:OnePrismWithTangentPlanes@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

Old text of `nbhdMostlyFull`:

[REMOVED a143499a50475d5cd]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

New text of `nbhdMostlyFull`:

[NEW afce6acef32e5e78b]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $\mathcal P$ index finitely many $a\times b\times c$ prisms and their shades, with repetitions allowed. Write $\mathcal P_Y(x)$ for the indices whose shade contains $x$, taking the supremum over an empty list to be $-\infty$. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each reference in the indexed family, and with the family-wide $\theta_{\min}$ from Definition \ref{thetaMinDefn} computed over its indexed lists, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:OnePrismWithTangentPlanes@b0494

The kept passage below (block b0494 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### O-ref:OnePrismWithTangentPlanes@b0498

The kept passage below (block b0498 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0498]
From the above discussion, we see that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$, each $\tilde P_0\in\tilde{\mathcal{P}}''_{T_{\tilde \rho}}$ and each $x\in Y''( \tilde P_0)$, we have
\[
 \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi(\tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c),
\]
and thus
\[
\inf_{x\in Y''( \tilde P_0)} \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi( \tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c).
\]
But this is precisely the condition we need to apply Lemma \ref{OnePrismWithTangentPlanes} with $\lambda\approx_\delta \delta^{4\eta+4\eps_1}$. Let $\tilde{\mathcal{P}}'''$ be the set of those prisms $\tilde P_0\in\tilde{\mathcal{P}}''$ satisfying $|Y''(\tilde P_0)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}$. Undoing the scaling, we conclude that for each $\tilde P_0\in\mathcal{P}'''$ we have
\begin{equation}\label{nbhdMostlyFullOnePrismApplication}
\Big|N_{\nu^{1/2} \tilde a}(\tilde P_0) \cap \bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)\Big|
\gtrapprox_\delta \delta^{16\eta+16\eps_1}|N_{\nu^{1/2} \tilde a}(\tilde P_0)|.
\end{equation}


### O-ref:OnePrismWithTangentPlanes@b0513

The kept passage below (block b0513 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afce6acef32e5e78b of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
\end{equation}


### O-ref:factorizationProp@b0635

The kept passage below (block b0635 of `frame:10`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

Old text of `factorizationProp`:

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

New text of `factorizationProp`:

[NEW a420220fc6deb82af]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/1000$, supply a nonempty family of $\delta/1000$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

Kept passage:

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.


### O-ref:factorizationProp@b0632

The kept passage below (block b0632 of `katzTaoEveryScaleStickyKakeyaThm`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.


### O-ref:factorizationProp@b0637

The kept passage below (block b0637 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0637]
We begin with a single-scale version of Proposition \ref{factorizationProp}. We first need the following definition.


### O-ref:favorableCKTBd@b0641

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

Old text of `favorableCKTBd`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `favorableCKTBd`:

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

Kept passage:

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0659

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingGoodRotationManyFamilies`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `findingGoodRotationManyFamilies`:

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

Kept passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-ref:favorableCKTBdInsideRho@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

Old text of `favorableCKTBdInsideRho`:

[REMOVED b0660]
\begin{cor}\label{corFactoringSingleScale}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $\tubes$ be a set of $\delta$-tubes, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that for each $T_\rho\in\tubes_\rho$, we have that $\tubes^{T_\rho}$ is regular with granularity $(\delta/\rho)^{\eta}$.

Then there exists a set of rigid transformations $\mathcal{A}$ with $\#\mathcal{A} =   2\big \lceil \frac{\#\tubes_\rho}{\#\tubes\phantom{_\rho}} \frac{|T_\rho|}{|T|}\big\rceil$ and
\begin{equation}\label{ATRhoSubset3TRho}
A(T_\rho)\subset N_{3\rho}(T_\rho)\quad\textrm{for each}\ A\in\mathcal{A},\ T_\rho\in\tubes_\rho,
\end{equation}
so that

\begin{equation}\label{favorableCKTBdInsideRho}
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes)\Big)[N_{3\rho}(T_\rho)]\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho.
\end{equation}
\end{cor}

New text of `favorableCKTBdInsideRho`:

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

Kept passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingGoodRotationManyFamilies`: printed under the first obligation for this label.)

Kept passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-ref:factorizationProp@b0662

The kept passage below (block b0662 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.


## Text the new blocks refer to

`FrostmanWolffInheritedUpwardsDownwards` is defined in block b0070 of `frame:4.1` (Section 4.1), fixed:

[b0070]
\begin{rem}\label{FrostmanWolffInheritedUpwardsDownwards}$\phantom{1}$\\
(A) The Frostman Wolff constant is ``inherited upwards'' by covers. More precisely, if $\mathcal{U}$ and $\mathcal{W}$ are collections of convex subsets of $\RR^n$, and if $\mathcal{W}$ is a $K$-balanced cover of $\mathcal{U}$, then
\begin{equation}\label{FrostmanWolffInheritedUpwardsEqn}
\CFC(\mathcal{W})\lesssim K \CFC(\mathcal{U})\quad\textrm{and}\quad \FS(\mathcal{W})\lesssim K \FS(\mathcal{U}).
\end{equation}

\medskip
\noindent (B)
The Katz-Tao Wolff constant is ``inherited downwards'' by covers. More precisely, if $\mathcal{U}$ is a collection of convex subsets of $\RR^n$, and if $W$ is a convex subset of $\RR^n$, then
\begin{equation}
\CKT(\mathcal{U}^W) = \CKT(\mathcal{U}[W]) \leq \CKT(\mathcal{U}).
\end{equation}

\medskip
\noindent (C) The Frostman Slab Wolff Constant is ``sub-multiplicative'' with respect to covers. More precisely, if $\mathcal{U}\prec\mathcal{V}$ are collections of convex subsets of a convex set $W\subset \RR^n$, then in some situations we have that $\FS(\mathcal{U}^W)$ is controlled by $\max_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\FS(\mathcal{V}^W)$. In certain special cases, the same is true for the Katz-Tao Convex Wolff Constant.  See Section \ref{frostmanSlabTransitiveUnderCoversSec} for a precise statement.
\end{rem}

`KTWSubMultiplicativeTubes` is defined in block b0133 of `KTWSubMultiplicativeTubes` (Lemma 4.12), statement:

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`regularShading` is defined in block b0162 of `frame:5.1` (Section 5.1), fixed:

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}

`thetaMinDefn` is defined in block b0179 of `frame:5.1` (Section 5.1), fixed:

[b0179]
\begin{defn}\label{thetaMinDefn}
Let $(\mathcal{P},Y)_{a\times b\times c}$ be a collection of prisms and their associated shading, and let $x\in\bigcup_{P\in\mathcal{P}}Y(P)$. We define
\[
\theta(x) = \frac{a}{b}+ \sup_{P,P'\in\mathcal{P}_Y(x)}\angle(\Pi(P),\Pi(P')),
\]
where $\mathcal{P}_Y(x) = \{P\in\mathcal{P}\colon x\in Y(P)\}$. We define
\[
\theta_{\operatorname{min}}=\inf \theta(x),
\]
where the infimum is taken over all $x\in\bigcup_{P\in\mathcal{P}}Y(P)$. Note that $\theta_{\operatorname{min}}$ depends on the pair $(\mathcal{P},Y)_{a\times b\times c}$. The choice of $\mathcal{P}$ and $Y$ will be apparent from context.
\end{defn}
