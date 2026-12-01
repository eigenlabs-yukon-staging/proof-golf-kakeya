# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Relative middle-gap factors and indexed angular stopping
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state b3587f31041089466cf75aacf04d0bff3b4e681e97038d152946d840a1ff7c53 (depth 1), 4222 lines, 79 pages
- resulting state: 6e3282526adc408115914044369e35c46bea0c58130865068452b4ee57e2d515 (depth 2), 4166 lines, 78 pages
- cut: 56 lines (an entry must cut at least 54, one page)
- obligations: 16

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

[NEW a81ed5360526823b8]
If $a_j/b\ge\theta/100$, one shade fills a fraction $\gtrsim_t\Delta^{2\eta}\theta$ of its $b$-neighborhood. Also stop if at least half the incidence sees a partner at angle at least $\theta$, using only those anchor points and references above the density floor. Cut each reference by an aligned grid of side $b$ and scale by $b^{-1}$. Its anchors lie in thickness $d=a_j/b$. At each anchor take a regular companion portion of volume $\gtrapprox_\Delta\Delta^{2\eta}d$ inside its unit ball by the inward rectangular intervals. Keep one reference tangent axis along which the companion normals have component $\gtrsim\theta$, retaining a fixed share of anchor mass $L$. Fubini gives $\gtrsim L/d^2$ anchors on a parallel line spaced by $d$. At a common point of slabs from indices $i,j$, subtract the signed normal distances, orienting the normals acutely. Thus their angle is $\gtrsim\theta |i-j|d$ when $|i-j|\gg1/\theta$. Their intersection has volume $O(d/(\theta|i-j|))$ by two normal coordinates, and nearby pairs cost $O(d)$. The harmonic sum and Cauchy--Schwarz give union $\gtrapprox_\Delta\Delta^{4\eta}\theta L/d$. Undo scaling and sum over the boundedly overlapping cubes to fill a fraction $\gtrapprox_\Delta\Delta^{6\eta}\theta$ of the reference $N_{Cb}$.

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

[NEW a21b841b86ec07695]
\label{centeredModels}
For a fixed $C>100$, every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant share of its labels, with cap aperture and center norms at most $1/1000$. They contain the corresponding tubes contracted by $1/1000$, with both convex errors increased by at most constants. Write the axes as $(z,p+zu)$ in this cap. \label{phaseMesh}For each fixed positive integer $L$, a centered family with these cap and center bounds and fine radius $\delta$ has, for small enough $\delta$, a subpower refinement in a balanced partitioning round mesh of radii $r_i=\delta^{i/L}$, $0\le i\le L$, with $Cr_i$-separated phases $(p,u)$ at each level.
\label{convexGaps} On sequences of these centered families with subpower absolute or relative convex error take $1\ll L\ll\log(1/\delta)$, where subpower means $\delta^{o(1)}$. Fix $0<e'<e<1/20$. Along a subsequence retain a subpower share of leaves with either the corresponding every-scale tests at $\delta^{-e+o(1)}$ error, or three balanced round gaps at radii $1,\theta,\tau,\delta$ with subpower local errors of that kind and $d=\tau/\theta\le\delta^e$. In the latter case some $w>0$ works in each middle parent for every selection of whole $\tau$ subtrees retaining $\delta^w$ of its leaves. At each inherited relative radius in $[d^{1-e'},d^{e'}]$, the occupied ancestors have absolute error above $\delta^{-w}$ for the absolute test, or some ancestor has retained child relative error above $\delta^{-w}$ for the relative test. \label{inheritedRoundChart} In a selected middle parent its axis shear produces a comparable separated round hierarchy with the same ownership, loads and convex tests up to fixed factors.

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


### Operation 12: add `new:conditional-flat-trichotomy` (Theorem N2.7)

Submitter's reason (a hint, never evidence): Prove the positive-population geometry before the final rate argument.

New theorem, label `flatTrichotomy`, printed as Theorem N2.7.

[NEW a112c7eece792a13a]
\label{flatTrichotomy}
Under $A(s)$ with $0<s\le2$, fix small $c,e>0$ and $e'\ll\min(c,e)$. For a sequence with subpower entering Frostman error, along a subsequence there are the subpower refinements of Lemma \ref{convexGaps}, yielding (A) its every-scale tests or its three gaps. In the latter case either (B) with common middle load $n$ up to subpowers and radius ratio $d$, the normalized population $D=nd^2$ is at most $d^{-c+o(1)}$, or (C) in every middle parent, every shading above a prescribed subpower density floor has a further flat rectangular factorization giving relative volume $\gtrsim d^s\delta^{-h}$ for some $h>0$. The gain $h$ is uniform on that floor along the retained sequence. The trichotomy also holds at finite scales in the following sense. For any $\gamma>0$ there are $\eta,h_0>0$ such that an entering relative error at most $\delta^{-\eta}$ admits a $\delta^\gamma$ refinement for all sufficiently small $\delta$. In (A) use error $\delta^{-2e}$. Otherwise the local relative errors on the three gaps are at most $\delta^{-\gamma}$, with $d\le\delta^e$. In (B) the middle absolute error is at most $\delta^{-2c}$ and its normalized population is at least $\delta^\gamma$. In (C) the fine population of each middle chart has balanced owned rectangular factors with $b/a\ge\delta^{-h_0}$, inner and outer relative errors at most $\delta^{-\gamma}$, and local absolute error at most $\delta^{-\gamma}$ on the boxes in each $b$-neighborhood. Use the centered middle round models supplied by \ref{inheritedRoundChart}. \label{hostAttachment} Within an entering round parent, for owned factors of short widths $a,b$, this attachment at a mesh radius $x\ge Cb$ transfers the owned relative tests at cost $\lessapprox_\delta x^2/(ab)$. If the boxes have subpower absolute error, then this also bounds the occupied $x$ parents' absolute error.

[NEW a45a5f516fcd7dab8]
For the Frostman trichotomy use Lemma \ref{convexGaps}. Its every-scale alternative is (A). Otherwise use the round comparison in \ref{inheritedRoundChart} and put $d=\tau/\theta$ and $D=nd^2$ for the common middle load $n$ up to subpowers. If $D\le d^{-c+o(1)}$, this is (B). In the other case choose the largest interior mesh radius $x_0\le d^{e'}$. Write $w$ for the obstruction exponent and take a subpower $\lambda$ below one hundredth of the entering density floor. In each middle parent discard shades below half the mean, then $x_0$ groups below load $\lambda^2 n x_0^4$. This second deletion costs $O(\lambda^2 n)$ over $O(x_0^{-4})$ groups. Factor each remaining group by Proposition \ref{assignedFactoring} and keep a common width class by population. Their local absolute errors satisfy $m\gtrapprox_\delta\lambda^2D x_0^2$ and the retained leaf share is subpower.

[NEW aa25e5b18e431aecc]
For physical short widths $\theta a,\theta b$, each factor owns $\gtrapprox_\delta mab/d^2$ labels. They lie in one $O(b\theta)$ phase cluster, with at most $O((b/d)^4)$ labels. Since $a\gtrsim d$, this yields $b\gtrapprox_\delta dm^{1/3}>d^{1-e'}$ for $e'\ll c$. In each $x_0$ parent, summing owned relative tests on intersections with the boxes gives error $\lessapprox_\delta x_0^2/(ab)$. Robustness at $x_0$ therefore implies $ab\lessapprox_\delta \delta^w x_0^2$.

[NEW a9caa9a6c22d36961]
At a radius $x$ a sufficiently large multiple of $b$, each factor meets the occupied phase cells of only boundedly many $x$ parents through its owned labels; keep its largest group. Its box lies in a fixed enlargement of the chosen parent since it is within $O(b\theta)$ of each owned label throughout the unit length. Summing owned relative tests bounds the fine error in each $x$ parent by $\lessapprox_\delta x^2/(ab)$. When the boxes have subpower absolute error, a test counting occupied $x$ parents counts distinct attached boxes after fixed dilation, giving absolute parent error $\lessapprox_\delta x^2/(ab)$. These comparisons also hold for factors of round models by the fixed centered dilations. If $b/a<\delta^{-w/4}$ in the high case, the next suitably larger mesh radius is interior since $b^2\lessapprox_\delta\delta^{3w/4}x_0^2$. The resulting relative error is below $\delta^{-w}$, contradicting robustness.

[NEW ad7af6197cfb3e986]
Thus in (C) the factors have $b/a\ge\delta^{-w/4}$. After the common middle chart they fit boxes of widths comparable to $a,b,1$. Balance the owned loads. Their outer relative test follows by counting owned labels in a padded test, and the inner tests from intersecting with the original boxes. The errors and density losses are subpower. Lemma \ref{prismProduct} with identity hosts and loss below $sw/16$ gives (C), since $(b/a)^s\ge\delta^{-sw/4}$. The absolute tests on the boxes in each $x_0$ parent are subpower by assigned factoring. A $b$-neighborhood of a box meets the factors through at most boundedly many $x_0$ parents, by $b\lesssim x_0$ and phase packing of the owned axes. Summing their absolute tests gives the local box bound.

[NEW a2646c0e86468d705]
For the finite statement, if the tolerances do not exist, choose failures with $\eta,h_0\to0$ and sufficiently small $\delta\to0$. Apply the sequence argument with full shadings. Its subpower selections and errors meet the prescribed tolerances eventually, and the flat ratio has fixed positive exponent. In (B), $M\sim FD$ gives the absolute upper test, while $M\gtrsim1$ gives the lower population. This contradicts the failures.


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

### O-proof:new:conditional-flat-trichotomy

Is the proof of the new unit `new:conditional-flat-trichotomy` (operation above) a complete and correct proof of its statement?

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
