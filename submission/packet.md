# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Sequential prism estimates at two angular scales
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state b3587f31041089466cf75aacf04d0bff3b4e681e97038d152946d840a1ff7c53 (depth 1), 4222 lines, 79 pages
- resulting state: 87a63933957d76b0dbcfbeafea38a6491924763f9626065aec4a4c9202f672ef (depth 2), 4106 lines, 77 pages
- cut: 116 lines (an entry must cut at least 54, one page)
- obligations: 31

## Operations

### Operation 1: add `new:owned-round-factors` (Proposition N2.1)

Submitter's reason (a hint, never evidence): Disjoint ownership gives both convex tests.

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

Submitter's reason (a hint, never evidence): Carry the contracted input shades.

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

Submitter's reason (a hint, never evidence): Only subpower sequence losses are used.

New lemma, label `prismBound`, printed as Lemma N2.4.

[NEW a6ca02c0d77ce6725]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that each $\eps>0$ admits $\eta,\kappa>0$ giving $|U|\ge\kappa\delta^{s+\eps}/F$ on all $\delta^\eta$-dense round tube shadings of relative convex error $F$. Assume $A(s)$. Along sequences $\Delta\to0$, an indexed family of bounded-ball affine round tubes or boxes of John dimensions $a,b,1$, $\Delta\lesssim a\le b\lesssim1$, with polynomially many labels and mean shade density $\Delta^{o(1)}$ has $F|U|\gtrsim\Delta^{o(1)}b^s$.

[NEW a5bc663de6f687494]
Fix any desired loss $\eps>0$, then $t>0$ below the tolerances specified below. Put $\theta=\Delta^t$. At depth $j$ the chart enclosures have widths comparable to $a_j=a\theta^{-j},b,1$. Before regularizing by Lemma \ref{everySetHasARegularShadingLem} and after selecting reference shades, discard individual shade densities below $\Delta^{t}$. The total discarded incidence in original units over the bounded depth is $O_t(\Delta^t)$ of the entering label volume.

[NEW ab8b6d4d0812ef944]
Pad to congruent enclosures before regularizing. Stop when the width ratio is at least $\theta/100$ or at least half the incidence sees a companion with angle at least $\theta$. In the former case one reference shade fills a fraction $\gtrsim_t\Delta^{2t}$ of its $b$-neighborhood. In the latter preserve the flagged anchors and use Lemma \ref{OnePrismWithTangentPlanes} on the indexed companions at density floor $\Delta^{2t}$. This fills a fraction $\gtrapprox_\Delta\Delta^{9t}$ of the same neighborhood.

[NEW a794bfec5451a64f1]
Otherwise the unflagged anchors have pointwise normal diameter at most $2\theta$ by the triangle inequality. Finite shifted grids for the normal projection matrices put each such list in one cell of diameter $O(\theta)$ in at least one grid. Keep one grid by incidence and retain lists in single cells; their shaded unions are disjoint across cells. Each body has normal extent $O_t(\theta)$ in its bin, so one shifted strip residue of width $O_t(\theta)$ retains a constant incidence share in disjoint strips containing their whole labels. In the strip rescale that normal by $\theta^{-1}$ and translate its offset to zero. This chart remains bounded. On every plane whose normal is in the bin the map and its inverse restricted to the image have bounded norm, since the component along the representative normal is $O(\theta)$ on that plane. The transformed thickness is $O_t(a_j/\theta)=O_t(b)$, so the two long widths stay comparable to $b,1$. The determinant scales volume by $\theta^{-1}$, giving shortest width comparable to $a_{j+1}$. The constants accumulated at at most $O(1/t)$ steps are harmless, and retained incidence in original units is at least a logarithmic fraction of the input, less the discarded $O_t(\Delta^t)$ share of original label volume per step.

[NEW a37f7cc3a9e9463b3]
In a terminal chart of determinant $J$, contract and assign padded unit $b$-models of the reference neighborhoods to an essentially distinct maximal subfamily. Half-overlap gives angle $O(b)$ by the intersection bound $O(b^3/\sin\gamma)$ and hence containment in fixed dilates. Keep a dyadic load class representing $n$ original labels. Tests on the representatives count those originals after padding and pulling back, giving relative error $\lesssim_t FN/(Jn)$, where $N$ is the original label count. If $b\le\Delta^{\eps/10}$, choose $t$ below the $A(s)$ density tolerance at loss $\eps/4$ so the carried neighborhood shades qualify. Otherwise one representative shade suffices, by $b^2\ge\Delta^{\eps/5}$ and the relative error bounded below. Dividing by $J$ and summing the disjoint terminal contributions now gives $F|U|\gtrsim_\eps\Delta^\eps b^s$, for every $\eps>0$.


### Operation 9: add `new:rectangular-product` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Use the sequence estimate on the marked hosts.

New lemma, label `prismProduct`, printed as Lemma N2.5.

[NEW a79b4c6cddf327b1f]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound}. In a fixed ball let indexed boxes of comparable widths $a,b,1$, $\delta\lesssim a\le b\lesssim1$, have relative error $F_{\rm out}$. Their assigned fine $\delta$-tube groups have relative error at most $F_{\rm in}$. Along $\delta\to0$ suppose polynomially many label--box incidences carry mean shade density $\delta^{o(1)}$. In each box the fine groups partition into round hosts of a common radius $\rho\lesssim a$ and subpower relative error. Assume subpower balance of host counts per box and fine loads per host. Then $|U|\gtrsim\delta^{o(1)}(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. For subpower $F_{\rm in}$ the fine labels may serve as their own hosts.

[NEW ac64922343814bab2]
Discard boxes below half the mean density, retaining a subpower count fraction by balance. In each other box $W$ any half-incidence subshading has relative volume at least $\Lambda=\delta^{o(1)}(\delta/a)^s/F_{\rm in}$ by Lemma \ref{prismBound} on the affine fine tubes of widths comparable to $\delta/b,\delta/a,1$. A uniform subpower factor follows by diagonalizing any failing box and subshading. Keep the cells of side comparable to $a$ where the fine union density is at least $\Lambda/2$, retaining half the incidence.

[NEW aaaba36bee9bc4704]
Mark each host's axial $\rho$-cells meeting retained shades. The bound $O(\rho\delta^2)$ for one fine shade per cell and load balance give subpower marked mean length. Widen to radius $Ca$ with full sections on marked intervals. The widened hosts have chart widths $a/b,1,1$: their directions have order-one component off the thin axis, their cross sections span that axis, and their normalized volumes are comparable to $a/b$. Convex tests count original hosts, so Lemma \ref{prismBound} gives a subpower mean induced shade within a fixed dilate of each box.

[NEW a2482ce64da152282]
Each induced point sees fine-union density $\gtrsim\Lambda$ in an $O(a)$ ball by its mark's witness. Integrating in reverse gives $|U|\gtrsim\Lambda$ times the induced box union. These dilated boxes inherit the outer test up to a subpower factor. Lemma \ref{prismBound} gives the induced union $\gtrsim\delta^{o(1)}b^s/F_{\rm out}$.


### Operation 10: remove `new:phase-mesh` (Lemma N1.2)

Submitter's reason (a hint, never evidence): No active proof invokes this historical auxiliary result.

Removed: the statement below and its 2 proof blocks (23 lines).

[REMOVED a6405e23ca74ec46f]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.


### Operation 11: add `new:phase-mesh-and-gaps` (Lemma N2.6)

Submitter's reason (a hint, never evidence): Use a single separated phase mesh.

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


### Operation 12: remove `new:tangent` (Lemma N1.3)

Submitter's reason (a hint, never evidence): The two uses need different angular scales.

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


### Operation 13: add `new:transverse-b-neighborhood` (Lemma N2.7)

Submitter's reason (a hint, never evidence): Use the larger neighborhood.

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N2.7.

[NEW a4f1e7f751b3291b5]
\label{OnePrismWithTangentPlanes}
For $a\times b\times c$ prisms with $0<a\le b\le c$ and $b\le100$, let $X\subset P_0$ have density at least $\lambda$, and let the indexed companions have regular shades of density at least $\lambda$. Suppose their incident normal planes, together with the plane of $P_0$, have diameter at least $\theta-a/b$ on $X$, with at least one incident shade at each point and $\theta\in[a/b,1]$. Then for $b\theta\le r\le b$,
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_r(P_0)\cap\bigcup_PY(P)|\gtrapprox_a\lambda^4\theta|N_r(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For family references this applies at $\theta\sim\theta_{\min}$ by Definition \ref{thetaMinDefn}.

[NEW a40e7db1008e8c244]
For $\theta\le2a/b$ or $a/r\ge1/200$ the reference shade or its covered copy suffices. Otherwise the triangle inequality gives a companion angle $\gtrsim\theta$. Tile the reference by tangential squares of side comparable to $r$, and scale each piece by $r^{-1}$; put $d=a/r$. Each anchor has a companion shade portion in its ball of radius $1/200$ of volume $\gtrapprox_a\lambda d$, by regularity and the inward intervals of the rectangular prism. Keep one reference tangent axis with normal component $\gtrsim\theta$, giving a fixed share of the local anchor mass $L$. Fubini gives $\gtrsim L/d^2$ anchors spaced by $d$ on a parallel line. At a common point of portions from indices $i,j$, subtract their signed normal distances after acutely orienting the normals. For $|i-j|\gg1/\theta$ their angle is $\gtrsim\theta|i-j|d$. Their intersection has volume $O(d/(\theta|i-j|))$ by two normal coordinates; nearby pairs cost $O(d)$. Cauchy--Schwarz and the harmonic sum give union $\gtrapprox_a\lambda^2\theta L/d$. The balls lie in $N_r(P_0)$, and summing the pieces with bounded overlap gives the asserted volume.


### Operation 14: add `new:sharp-grain-neighborhood` (Lemma N2.8)

Submitter's reason (a hint, never evidence): Keep the thinner neighborhood for the grain moves.

New lemma, label `sharpGrainNeighborhood`, printed as Lemma N2.8.

[NEW aed1ede0088432b84]
\label{sharpGrainNeighborhood}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $\mathcal P$ index finitely many $a\times b\times c$ prisms and their shades, with repetitions allowed. Write $\mathcal P_Y(x)$ for the indices whose shade contains $x$, taking the supremum over an empty list to be $-\infty$. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrismForGrains}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

[NEW a7d3aa7e3efa9f96a]
The angular condition uses a nonempty companion set at each reference shade point, and gives a partner normal at angle at least $\theta/2$ when $\theta>2a/b$. Write $H=1+|\log a|$ and $h=c_0\lambda b\theta/H$ for a small absolute $c_0$. If $h\lesssim a$, the reference shade suffices. Otherwise choose companions at angles at least $\theta/2$, then keep one dyadic angular class $\varphi$ with anchor mass $\gtrsim\lambda abc/H$. Set $r=h/\varphi$. The $3r$ collars of the tangential reference faces cost $O(ra(b+c))$, less than half this mass by the choice of $c_0$. Partition the remainder into cubes of side $r/100$. Each anchor's companion shade in its $r$-ball stays within the reference tangential faces and has normal displacement $O(h)$. By the inward rectangular intervals and regularity it has volume $\gtrapprox_a\lambda ar^2$.

[NEW a5a973d328893dd0e]
Divide the normal coordinate by $h$ and the two tangential coordinates by $r$ in a cube. The anchors now lie in thickness $t=a/h$. The confined companion portions lie in $O(t)$-thick slabs of bounded extent; each slab's unit normal has an order-one component along one of the two reference tangent axes, by $\varphi r=h$. Keep one such axis by anchor measure. An anchor mass $L$ gives $\gtrsim L/t^2$ anchors spaced by $t$ along a parallel line, by Fubini. For anchors $i,j$ along that line, two overlapping slabs have acute normal angle $\gtrsim |i-j|t$ when $|i-j|$ exceeds a fixed constant. Subtract their signed normal distances at an overlapping point and use the transverse component and bounded diameter. The intersection volume is $O(t/|i-j|)$ by the two normal coordinates, and $O(t)$ for nearby indices. Thus the sum of pair intersections per slab is $O(t(1+|\log t|))$. Cauchy--Schwarz on the companion portions gives chart union $\gtrapprox_a\lambda^2L/t$. Summing the physical cubes with bounded overlap gives volume $\gtrapprox_a\lambda^2(h/a)(\lambda abc/H)\gtrapprox_a\lambda^4 b\theta bc$.


### Operation 15: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Retain the notation and use the sharp estimate in the transverse case below.

Removed by this operation (1 blocks):

[REMOVED b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### Operation 16: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Use the sharp local angular estimate at the original scale.

Removed by this operation (1 blocks):

[REMOVED b0498]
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


### Operation 17: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Use the pointwise incident list and the resulting sharp thickness.

Removed by this operation (1 blocks):

[REMOVED b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
\end{equation}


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


### `squareGrainsGetLonger` (Lemma 8.2) after this entry, in full

[b0437]
\begin{lem}\label{squareGrainsGetLonger}
We assume the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} from Section \ref{movesParallelStructureSec}. Then at least one of the following must hold.




\begin{itemize}
\item[(A)] Conclusion (A) of the common setup for Moves \#1, \#2, \#3.
\item[(B)] Conclusion (B) of the common setup for Moves \#1, \#2, \#3. In addition,
		\begin{itemize}
			\item[(iv)] $\rho\leq \delta^{\boldsymbol{\omega}/100}$.
		\end{itemize}

\item[(C)] Conclusion (C) of the common setup for Moves \#1, \#2, \#3. In addition,
	\begin{itemize}
		\item[(v)] $\tilde c\geq \delta^{-\boldsymbol{\omega}/100}c$.
	\end{itemize}


\end{itemize}
\end{lem}

[b0438]
\begin{proof}
$\phantom{1}$\\
\noindent{\bf Step 1.}
Let $0<\eps_1<\eps_2$ be small quantities to be chosen below. We will choose $\eps_1$ very small compared to $\eps_{2}$; we will choose $\eps_2$ very small compared to $\eps$; we will choose $\alpha,\eta$ very small compared to $\eps_1$.

[b0439]
First, we claim that either
\begin{equation}\label{aAlmostDelta}
a\leq \delta^{1-\eps_1},
\end{equation}
or else Conclusion (A) immediately holds, provided we choose $\alpha$ and $\eta$ sufficiently small depending on $\eps_1$.

[b0440]
We verify this claim as follows. Suppose that \eqref{aAlmostDelta} fails. Then after replacing $(\tubes,Y)_\delta$ by an $\approx_\delta 1$ refinement, we have that for each $x\in\bigcup_{T\in\tubes}Y(T)$,
\[
\Big|B(x,\delta^{1-\eps_1})\cap\bigcup_{T\in\tubes}Y(T)\Big|\gtrsim \delta^{\eta}|B(x,\delta^{1-\eps_1})|.
\]
But from this it follows (see Corollary \ref{corOfInflateTubesToSlabsLem}) that Conclusion (A) holds, provided we select $\alpha\leq \boldsymbol{\omega}\eps_1/2$ and $\eta>0$ sufficiently small. Henceforth we shall suppose that \eqref{aAlmostDelta} holds.

[b0441]
\medskip

[b0442]
\noindent{\bf Step 2.}
We will regularize the set $\tubes$. By dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\gtrsim(\log 1/\delta)^{-1/\eps_1}$ refinement $(\tubes_1,Y_1)_\delta$, we can suppose that
\begin{itemize}
	\item[(i)] For each scale of the form $\tau_i=\delta^{\eps_1 i}$, $i=1,\ldots,\eps_1^{-1}$, there exists a balanced partitioning cover $\tubes_{\tau_i}$ of $\tubes$, and a number $\mu_i$ so that $\#(\tubes_1[T_{\tau_i}])_{Y_1}(x)\sim\mu_i$ for each $T_{\tau_i}\in\tubes_{\tau_i}$ and each $x\in\bigcup_{T\in\tubes_1[T_{\tau_i}]}Y_1(T)$.
	\item[(ii)] There exists a number $\mu_{\operatorname{fine}}$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have $\#(\tubes_1[T_\rho]_{Y_1})(x)\sim\mu_{\operatorname{fine}}$.
	\item[(iii)] For each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have
	\[
		(\#\tubes_1[T_\rho])_{Y_1}(x)\gtrsim (\log 1/\delta)^{-1/\eps_1}\big(\#\tubes[T_\rho]_Y(x)\big).
	\]
\end{itemize}
\noindent Item (iii) implies that $(\tubes_1,Y_1)_\delta$ is broad with error $\lessapprox_\delta \delta^{-\eta}$ relative to $\tubes_\rho$.

[b0443]
Since the tubes in $\tubes_\rho$ are essentially distinct, at most $O(\rho^{-2})$ tubes from $\tubes_\rho$ can pass through a common point. We conclude that either Conclusion (B) holds, or
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \mu_{\operatorname{fine}}^{-1}\rho^2 \sum_{T\in\tubes}|Y_1(T)| \geq \delta^{\frac{\boldsymbol{\omega}}{50}+\eta}\mu_{\operatorname{fine}}^{-1}(\#\tubes)|T|.
\]
If $\mu_{\operatorname{fine}}$ is small, then Conclusion (A) holds. More precisely, if Conclusion (A) fails then
\begin{equation}\label{muFineIsBig}
\mu_{\operatorname{fine}} \geq \delta^{-\boldsymbol{\omega}+\frac{\boldsymbol{\omega}}{50}+2\eta+\alpha}\Big((\#\tubes)|T|^{1/2}\Big)^{\boldsymbol{\sigma}}
\geq \delta^{-\frac{24}{25} \boldsymbol{\omega}},
\end{equation}
where for the final inequality we used the fact that $\FS(\tubes)\leq\delta^{-\eta}$ to conclude that $(\#\tubes)|T|^{1/2}\geq\delta^{\eta}$. Henceforth we shall suppose that \eqref{muFineIsBig} is true.

[b0444]
\medskip

[b0445]
\noindent{\bf Step 3.}
Let $\tilde c= \delta^{-\boldsymbol{\omega}/100}c$; a bit later in the argument we will abuse notation and replace $\tilde c$ by a number of the form $K\delta^{-\boldsymbol{\omega}/100}c$ for $1\leq K\lesssim 1$. We will describe a procedure that finds a prism $\tilde P$ of dimensions $a\times \tilde \rho \tilde c\times\tilde c$, for some $\tilde \rho = \tilde \rho(\tilde P) \in [\delta^{1-\boldsymbol{\omega}/100},  \delta^{\boldsymbol{\omega}/100}]$, that satisfies some of the properties from Conclusion (C). This procedure is illustrated in Figure \ref{longThinSlabFig}. In Step 4, we will iterate this procedure multiple times.

[b0446]
\begin{figure}[h!]
\begin{overpic}[width=.42\linewidth]{long_thin_slab_fig_L.pdf}
	\put (11, 50) {$c$}
	\put (41, 11) {$b$}
	\put (71, 15) {$a$}
	\put (76, 34) {$P$}
	\put (77, 52) {$T\cap P$}
\end{overpic}
\hfill
\begin{overpic}[width=.42\linewidth]{long_thin_slab_fig_R.pdf}
    \put (-8,52) {$\delta^{-\frac{\omega}{100}}c$}
    \put (31,1) {$\delta^{-\frac{\omega}{100}}b$}
    \put (76,7) {$a$}
    \put (21,46) {$P$}
    \put (35,32) {$T\cap P$}
    \put (11, 75) {$\tilde P$}
    \put (57, 80) {$P^\dag$}
\end{overpic}
\caption{Finding a prism $\tilde P$}
\label{longThinSlabFig}
\end{figure}

[b0447]
Recall that $(\tubes_1,Y_1)_\delta$ is $\gtrapprox_\delta\delta^{\eta}$ dense. This means that for a typical tube and a typical point $x\in Y_1(T)$, we expect $|B(x,\tilde c)\cap Y_1(T)|$ to have size $\gtrapprox_\delta \delta^{\eta} \tilde c \delta^2$. This should also hold for any (reasonably dense) sub-shading $Y'(T)\subset Y_1(T)$. The next definition makes this heuristic precise: Given a shading  $Y'(T)\subset T$, we define $Y'_{\operatorname{reg}}(T)\subset Y'(T)$ to consist of those points $x\in Y(T)$ for which
\begin{equation}\label{bigOnTildeCBalls}
|B(x, \tilde c)\cap Y'(T)|\geq\frac{1}{100} \delta^{2\eta} \tilde c\delta^2,
\end{equation}
i.e. $Y'_{\operatorname{reg}}$ consists of those points where $Y'(T)$ has at density at least $\delta^{2\eta}/100$ at scale $\tilde c$. Observe that if $(\tubes_1,Y')_\delta$ is $\delta^{2\eta}$ dense, then $(\tubes,Y'_{\operatorname{reg}})$ is a $\sim 1$ refinement of $(\tubes_1,Y')$.

[b0448]
With the above definition, we proceed as follows. Let $(\tubes_1,Y')_\delta$ be any refinement of $(\tubes_1,Y_1)_\delta$ that satisfies $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$ (so in particular, $(\tubes_1,Y')_\delta$ is $\gtrapprox_\delta \delta^\eta$ dense).

[b0449]
We claim that we can select a $\rho$ tube $T_\rho$; a $\delta$ tube $T_{\operatorname{stem}}\in\tubes_1[T_\rho]$; a prism $P\in\mathcal{P}_{T_\rho}$ (recall Definition \ref{twoScaleGrainsDecomp}, Item (i)) and a number $\kappa\sim 1$ so that the set
\begin{equation}\label{defnE}
E = \{x \in Y'(T_{\operatorname{stem}})\cap Y(P)\colon \#\tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)\geq \kappa \mu_{\operatorname{fine}}\}
\end{equation}
satisfies
\begin{equation}\label{EIsLarge}
|E|\gtrsim \delta^{2\eta}c\delta^2.
\end{equation}

[b0450]
To verify this claim, let us temporarily define the refinement $(\tubes_1,Y'')_\delta$ given by
\[
Y''(T) = Y'(T)\cap\{x\colon \#\tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)\geq \kappa \mu_{\operatorname{fine}}\},
\]
where $T_\rho$ is the unique $\rho$ tube from $\tubes_\rho$ containing $T_{\operatorname{stem}}$. If $\kappa\sim 1$ is chosen sufficiently small, then $(\tubes_1,Y'')_\delta$ is a $1/2$ refinement of $(\tubes_1,Y')_\delta$. By pigeonholing we can select a tube $T_{\operatorname{stem}}$ and a point $x\in T_{\operatorname{stem}}$ so that the two adjacent tube segments $T_{\operatorname{seg}}^{(1)},T_{\operatorname{seg}}^{(2)}$ of length $c/10$ whose intersection contains $x$ (see Figure \ref{tubeSegmentsAndPrism}, Left) satisfy $|Y''(T_{\operatorname{stem}})\cap T_{\operatorname{seg}}^{(i)}|\gtrsim \delta^{2\eta}c\delta^2$, $i=1,2$. Next, select a prism $P\in\mathcal{P}_{T_\rho}$ with $x\in Y(P)$  (by Definition~\ref{twoScaleGrainsDecomp}, Item (ii), such $P$ is unique); by Definition \ref{twoScaleGrainsDecomp}, Item (iv), at least one of the segments $T_{\operatorname{seg}}^{(i)}$  must be almost contained in $P$, in the sense that $T_{\operatorname{seg}}^{(i)}\backslash N_\delta(x)\subset P$  (see Figure \ref{tubeSegmentsAndPrism}, Right), and thus the set $E$ from \eqref{defnE} contains at least one of the sets $\big(Y''(T_{\operatorname{stem}})\cap T_{\operatorname{seg}}^{(i)}\big)\backslash N_\delta(x)$. This yields the volume bound \eqref{EIsLarge}.

[b0451]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.35]{tube_segments_clean}
 \put (11,10) {$T_{\operatorname{stem}}$}
 \put (16,38) {$T_{\operatorname{seg}}^{(1)}$}
 \put (25,47) {$T_{\operatorname{seg}}^{(2)}$}
 \put (39,35) {$x$}
 \put (71,46) {$P$}
 \put (83,36) {$T_{\operatorname{stem}}$}
 \put (75,5) {$T_{\operatorname{seg}}^{(1)}$}
 \put (78,17) {$T_{\operatorname{seg}}^{(2)}$}
\end{overpic}
\caption{Left: The two tube segments on either side of the point $x$. Both tube segments have rich shadings.\\ Right: Since $x\in P$ and $T_{\operatorname{stem}}$ exits $P$ through its ``long ends,'' at least one of the tube segments must be almost contained in $P$, in the sense that $T_{\operatorname{seg}}^{(i)}\backslash N_\delta(x)\subset P$.}
\label{tubeSegmentsAndPrism}
\end{figure}

[b0452]
Since $(\tubes_1,Y_1)_\delta$ is broad with error $\lessapprox_\delta \delta^{-\eta}$ relative to $\tubes_\rho$, we have that for each $x\in E$, there are $\gtrapprox_\delta \mu_{\operatorname{fine}}$ tubes $T\in \tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)$ with $\angle(T,T_{\operatorname{stem}})\gtrapprox_\delta \delta^{\eta/\boldsymbol{\beta}}\rho$. Since each such tube intersects $T_{\operatorname{stem}}$ in a set of dimensions at most $\delta\times\delta\times \frac{\delta}{\delta^{\eta/\boldsymbol{\beta}}\rho}$, we conclude that there is a set $\mathcal{H} = \mathcal{H}(T_{\operatorname{stem}})\subset \tubes_1[T_\rho]$ with the following properties:
\begin{itemize}
\item $\#\mathcal{H}\gtrapprox_{\delta} (\mu_{\operatorname{fine}} \delta^{-1} c)(\delta^{\eta/\boldsymbol{\beta}}\rho) \delta^{2\eta}$.
\item Each $T\in \mathcal{H}$ intersects $P$, and exits $P$ through the ``long ends.''
\item Each $T\in \mathcal{H}$ satisfies $|B\cap Y'(T)| \gtrsim \delta^{2\eta}|B\cap T| \sim \delta^{2\eta}\tilde c \delta^2$, where $B$ is the ball of radius $\tilde c$ with the same center as $P$.
\end{itemize}
The second item follows from Definition \ref{twoScaleGrainsDecomp} Item (iv), plus the fact that $T\in \mathcal{H}$ implies that $T$ and $P$ are both associated to the same $\rho$ tube, and $Y(T)\cap  Y(P)\neq\emptyset$. The third item follows from the fact that the set $E$ from \eqref{defnE} was defined with respect to the shading $Y_{\operatorname{reg}}'$ (recall \eqref{bigOnTildeCBalls} for the definition of $Y_{\operatorname{reg}}'$).

[b0453]
As a consequence, using $a\in [\delta, \delta^{1-\eps_1}]$, $\tilde{c}=c\delta^{-\boldsymbol{\omega}/100}$, and \eqref{muFineIsBig},  we have
\[
\sum_{T\in \mathcal{H}}|B \cap Y'(T)| \gtrsim \Big(\mu_{\operatorname{fine}}\delta^{-1+2\eta +\eta/\boldsymbol{\beta}} c\rho \Big)\Big(\delta^{2\eta}\tilde c \delta^2\Big)\gtrsim \mu_{\operatorname{fine}}\delta^{\eta/\boldsymbol{\beta}+4\eta+\boldsymbol{\omega}/100 +\eps_1}(a\cdot \rho\tilde c\cdot \tilde c)\gtrsim \delta^{-\frac{1}{2}\boldsymbol{\omega}}(a\cdot \rho\tilde c\cdot\tilde c),
\]
where $B$ is the ball of radius $\tilde c$ with the same center as $P$. To ensure that the final inequality holds, we select $\eta\leq \boldsymbol{\beta}\boldsymbol{\omega}/100$ and $\eps_1\leq \boldsymbol{\omega}/100$.

[b0454]
We claim that by pigeonholing, we can select a prism $P^\dag\supset P$ (the larger prism on the right side of Figure \ref{longThinSlabFig}) of dimensions $2a\times 2\rho\tilde c\times\tilde c$ so that
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}}|P^\dag  \cap Y'(T)| \gtrsim \delta^{2\eta} \sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}} |P^{\dag}\cap T|  \gtrsim \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|,
\end{equation}
where ``$T\ \textrm{long end}\ P^\dag$'' means that $T$ exits $P^\dag$ through its long ends.

[b0455]
To verify this claim, note that for each tube $T\in \mathcal{H},$ there exists at least one $a\times \rho\tilde c\times\tilde c$ prism $P^\dag$ so that $T$ exits $P^\dag$ through its long end. On the other hand, there are only $\lesssim (\tilde c/c)^2 = \delta^{-\frac{1}{50}\boldsymbol{\omega}}$ essentially distinct prisms of dimensions $a\times \rho\tilde c\times\tilde c$ that contain $P$. The result now follows from pigeonholing. (Note that if $T$ exits a prism $P_1^\dag$ through its long ends, and if $P_2^\dag$ is comparable to $P_1^\dag$, then $T'$ exits the 2-fold thickening of $P_2^\dag$ through its long ends, where the 2-fold thickening is the prism obtained by increasing the two smaller dimensions of $P_2^\dag$ by a factor of 2. This is why the dimension of our prisms have increased to  $2a\times 2\rho\tilde c\times\tilde c$ at this step).

[b0456]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to the set $\mathcal{H}$ with the shading $P^\dag\cap Y'(T)$, $T\in\mathcal{H}$. We obtain a scale $\tilde\rho\in[\delta,1]$; a set $\mathcal{H}'\subset\mathcal{H}$ (each $T\in\mathcal{H}'$ exists $P^\dag$ through its long ends); a sub-shading of the shadings $\{P^\dag\cap Y'(T), T\in\mathcal{H}'\}$, which we will denote by $Y_{P^{\dag}}(T)$; and a balanced partitioning cover $\tubes^{\mathcal{H}}_{\tilde\rho}$ of $\mathcal{H}'$.

[b0457]
Note that $Y_{P^{\dag}}(T)\subset P^\dag\cap Y'(T),$
and the latter set is contained in a tube segment of dimensions comparable to $\delta\times\delta\times \tilde c$. In particular, $Y_{P^{\dag}}(T)$ is \emph{not} a $\delta^{O(\eta)}$ dense shading of $T$. However, Corollary \ref{coveringTubesBroadCor} guarantees that the shadings are ``relatively'' dense inside $T\cap P^\dag$, thus
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)|\gtrapprox_\delta \delta^{2\eta}\tilde c\delta^2(\#\mathcal{H}').
\end{equation}

[b0458]
Note that \eqref{lotsOfMassInsidePDag} remains true if the shading $P^\dag\cap Y'(T)$ on the LHS of \eqref{lotsOfMassInsidePDag}  is replaced by $Y_{P^{\dag}}(T)$, provided the RHS is weakened by an additional $\approx_\delta 1$ factor, i.e. we have
\begin{equation}\label{YPDagHasEnoughMass}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)| \gtrapprox_\delta \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|.
\end{equation}

[b0459]
We claim that
\begin{equation}\label{rhoDagBig}
\tilde\rho\geq\delta^{1-\boldsymbol{\omega}/100}.
\end{equation}
We verify this claim as follows. Each point $x\in P^\dag$ is contained in at most $(\tilde\rho/\delta)^2 (\tilde\rho)^{-2\boldsymbol{\beta}}$ of the shadings $\{Y_{P^\dag}(T),\ T\in\mathcal{H}\}$. Thus if \eqref{rhoDagBig} failed, then by \eqref{YPDagHasEnoughMass} we would have
\[
|P^\dag|\geq \Big|\bigcup_{T\in\mathcal{H}}P^\dag\cap Y_{P^\dag}(T)\Big|\gtrapprox_\delta \Big(\big(\frac{\tilde\rho}{\delta}\big)^2 (\tilde\rho)^{-2\boldsymbol{\beta}}\Big)^{-1}\Big(\delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|\Big)\gtrsim \delta^{-\frac{1}{8}\boldsymbol{\omega}}|P^\dag|,
\]
which is impossible. For the final inequality, we used the assumption that $\boldsymbol{\beta}\leq\boldsymbol{\omega}/100$.

[b0460]
By \eqref{mostMassPreservedInTildeHPrime} and pigeonholing, we can select $T_1\in\mathcal{H}'$ with $|Y_{P^\dag}(T_1)|\gtrapprox_\delta  \delta^{2\eta}\tilde c\delta^2$. Let $ T_{\tilde\rho}\in\tubes_{\tilde\rho}^{\mathcal{H}}$ be the (unique) $\tilde\rho$ tube with $T_1\in\mathcal{H}'[T_{\tilde\rho}]$. For each $x\in Y_{P^\dag}(T_1)$, the directions of the tubes in $\mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap centered at $\dir(T_{\tilde\rho})$. In particular, the intersection of each of these tubes with $P^\dag$ is contained in $P^\dag\cap N_{\tilde\rho\tilde c}(T_1)$; the latter set is contained in a $2a\times \tilde\rho\tilde c\times\tilde c$ prism; call this prism $\tilde P$---this is the green prism in Figure \ref{longThinSlabFig}. Note that since each $T\in\mathcal{H}'$ exits $P^\dag$ through its long ends, each of the tubes $T\in \mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ described above exit $\tilde P$ through its long ends.

[b0461]
Applying a standard Cordoba-type $L^2$ argument\footnote{In brief, we select a set of tubes $T'\in \mathcal{H}'$ that make angle $\sim \tilde\rho$ with $T_1$ and intersect $T_1$ at $\delta/\tilde\rho$ separated points; this latter collection of tubes, restricted to the $2a\times\tilde\rho\tilde c\times \tilde c$ prism described above, satisfies the Katz-Tao Convex Wolff Axioms with error $\lesssim 1$. Each of these tubes has a shading $Y'(T)\cap\tilde P$ that satisfies $|Y'(T)\cap\tilde P|\gtrsim \delta^{2\eta}\tilde c\delta^2$, and hence the union of these shadings is almost disjoint.}, we conclude that if we define
\begin{equation*}
\tubes_{\tilde P} = \{T\in \mathcal{H}'[T_{\tilde \rho}]\colon T\cap\tilde P\neq\emptyset,\ T\ \textrm{exits}\ \tilde P\ \textrm{through its long ends}\},
\end{equation*}
and define the shading $Y_{\tilde P}(T)=Y_{P^\dag}(T)\cap\tilde P$ (note if $T\in \tubes_{\tilde{P}}$, $T$ exists $\tilde{P}$ through its long ends, so $Y_{\tilde{P}}(T)= Y_{P^{\dag}}(T)$, we rename it to be $Y_{\tilde{P}}(T)$ just for notational convenience),
then the set
\[
Y(\tilde P) = \bigcup_{T\in \tubes_{\tilde P}} Y_{\tilde P}(T)
\]
satisfies $|Y(\tilde P)|\gtrsim \delta^{4\eta+4\eps_1}|\tilde P|$ (here the $\delta^{4\eps_1}$ loss comes from the fact that the prism $\tilde P$ is not a $\delta\times \tilde\rho\tilde c\times\tilde c$ prism, but rather a $2a\times \tilde\rho\tilde c\times\tilde c$ prism with $a\in [\delta, \delta^{1-\eps_1}]$). Furthermore, for each $x\in Y(\tilde P)$, the set of unit vectors $\{\dir(T)\colon T\in (\tubes_{\tilde P})_{Y_{\tilde P}}(x)\}$ is broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$-cap $B(\dir(\tilde P),\tilde\rho)$.

[b0462]
\medskip

[b0463]
\noindent {\bf Step 4.}
We summarize the conclusion from Step 3. Given a refinement $(\tubes_1,Y')_\delta$ of $(\tubes_1,Y_1)_\delta$ that satisfies $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$, we have located the following objects:
\begin{itemize}
	\item A scale $\tilde\rho$.
	\item A $2a\times\tilde\rho\tilde c\times\tilde c$ prism $\tilde P$ and a shading $Y(\tilde P)$ on this prism.
	\item A set of tubes $\tubes_{\tilde P}$ and a shading $Y_{\tilde P}(T)\subset Y'(T)\cap\tilde P$ on these tubes.
\end{itemize}
 These objects have the following properties:
\begin{itemize}
	\item Each $T\in\tubes_{\tilde P}$ exits $\tilde P$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}, Left.
	\item $Y(\tilde P) = \bigcup_{T\in\tubes_{\tilde P}}Y_{\tilde P}(T)$, and $|Y(\tilde P)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}|\tilde P|$.
	\item For each $x\in Y(P)$, the tubes in $(\tubes_{\tilde P})_{Y_{\tilde P}}(x)$ point in directions that are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap $B(\dir(\tilde P),\tilde\rho)$.
\end{itemize}

[b0464]
We will now iteratively apply the argument from Step 3. We begin by setting $(\tubes,Y')=(\tubes,Y_1)$ and $\tilde{\mathcal{P}}_0=\emptyset$. As long as $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$, we proceed as follows:
\begin{itemize}
\item  Apply the argument from Step 3.
\item Place the prism $\tilde P$ located in Step 3 into the multiset $\tilde{\mathcal{P}}_0$ (i.e. if the prism is already present, then we add another copy).
\item For each $T\in\tubes_{\tilde P}$, replace the shading $Y'(T)$ with $Y'(T)\backslash Y_{\tilde P}(T)$.
\end{itemize}
We repeat the above steps until $\sum |Y'(T)|<\frac{1}{2}\sum |Y_1(T)|$, at which point we halt.

[b0465]
Let us examine the output from the above procedure. First, we have
\begin{equation}\label{massBdTildeP}
\sum_{\tilde P\in\tilde{\mathcal{P}}_0}\sum_{T\in\tubes_{\tilde P}} |Y_{\tilde P}(T)| \geq\frac{1}{2}\sum_{T\in\tubes}|Y_1(T)|\gtrapprox_\delta \sum_{T\in\tubes}|Y(T)|.
\end{equation}

[b0466]
After dyadic pigeonholing, we can select a multiset $\tilde{\mathcal{P}}_1\subset \tilde{\mathcal{P}}_0$ so that each $\tilde P\in \tilde{\mathcal{P}}_1$ has a common value of $\tilde\rho$ (up to a factor of 2). Abusing notation slightly, we will denote this value by $\tilde\rho$. We will choose $\tilde{\mathcal{P}}_1$ so that the bound \eqref{massBdTildeP} (the first and final terms) remains true with $\tilde{\mathcal{P}}_1$ in place of $\tilde{\mathcal{P}}_0$.

[b0467]
For each $T\in\tubes_1$, define $Y_2(T) = \bigcup_{\tilde P} Y_{\tilde P}(T)$, where the union is taken over those $\tilde P\in\tilde{\mathcal P}_1$ with $T\in\tubes_{\tilde P}$. For notational consistency, define $\tubes_2=\tubes_1$. Then $(\tubes_2,Y_2)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$.

[b0468]
\medskip

[b0469]
\noindent {\bf Step 5.}
We will summarize the conclusion from Step 4. We have located the following objects:
\begin{itemize}
	\item A $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)_\delta$, which in turn is an $\approx_\delta 1$ refinement of $(\tubes,Y)_\delta$.
	\item A scale $\tilde\rho \geq\delta^{1-\boldsymbol{\omega}/100}$.
	\item A multiset $\tilde{\mathcal P}_1$ of $2a\times\tilde\rho\tilde c\times\tilde c$ prisms, and a shading $Y_1(\tilde P)$ on these prisms (In Step 4 this shading was called $Y(\tilde P)$). Note that the prisms in $\tilde{\mathcal P}_1$ might not be essentially distinct.
	\item For each prism $\tilde P\in\tilde{\mathcal{P}}_1$, a set of tubes $\tubes_{\tilde P}\subset \tubes_2$.
\end{itemize}
 These objects have the following properties:
\begin{itemize}
	\item[(a)] For each $\tilde P\in\tilde{\mathcal{P}}_1$, each $T\in\tubes_{\tilde P}$ exits $\tilde P$ through the long ends.
	\item[(b)] For each $\tilde P\in\tilde{\mathcal{P}}_1$, we have $Y_1(\tilde P) = \tilde P\cap \bigcup_{T\in\tubes_{\tilde P}}Y_2(T)$, and $|Y_1(\tilde P)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}|\tilde P|$.
	\item[(c)] For each $\tilde P\in\tilde{\mathcal{P}}_1$ and for each $x\in Y_1(\tilde P)$, the tubes in $(\tubes_{\tilde P})_{Y_2}(x)$ point in directions that are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap $B(\dir(\tilde P),\tilde \rho)$.
\end{itemize}
Let us compare the above items to Conclusion (C) of Lemma \ref{squareGrainsGetLonger}. We have that Items (i) and (iv) of Conclusion (C) are currently satisfied.  We will work towards satisfying the other Items.

[b0470]
First, the prisms in $\tilde{\mathcal P}_1$ might not be essentially distinct. This is not a minor failure fixable by a $\sim 1$ refinement, but instead a dramatic failure --- it is possible that a very large number of prisms from $\tilde{\mathcal P}_1$ are all pairwise comparable, or even identical. We can fix this problem by merging comparable $2 a \times\tilde\rho\tilde c\times\tilde c$ prisms in $\tilde{\mathcal P}_1$ into a single $4 a\times \tilde\rho(2\tilde c)\times(2\tilde c)$ prism. We will refer to this new, post-merger set of prisms as $\tilde{\mathcal{P}}_2$. Our shading $Y_2(\tilde P)$ on our newly constructed prisms is given by the union of the shadings of the corresponding prisms from $\tilde{\mathcal P}_1$, and the set $\tubes_{\tilde P}\subset\tubes_2$ is the union of the sets $\{\tubes_{\tilde P_1}\}$ from the corresponding prisms from $\tilde{\mathcal P}_1$.

[b0471]
Item (a) from the start of Step 5 might no longer hold for our newly constructed prisms $\tilde{\mathcal{P}}_2$, but this is a minor failure --- we can restore it by replacing each $4 a \times2\tilde\rho(2\tilde c)\times(2\tilde c)$ prism by the prism of dimensions $100  a\times 100\tilde\rho\tilde c\times 2\tilde c$ with the same center and axes (see Figure \ref{comparablePrismsBadExitFig}). Annoyingly, this might destroy the property that the prisms are essentially distinct, but this time, this is only a minor failure --- essential distinctness can be restored by a $\sim 1$ refinement of the prisms (this refinement induces a $\sim 1$ refinement of the shading $Y_2$ on $\tubes_2$). Denote the new set of prisms created through this process by $\tilde{\mathcal{P}}_3$. Abusing notation slightly, we will redefine the quantities $\tilde c,$ and $\tilde\rho$ and let $\tilde a=100a$ (increasing each by a $\sim 1$ multiplicative factor) so that the prisms in $\tilde{\mathcal{P}}_3$ still have dimensions $\tilde a\times\tilde \rho\tilde c\times\tilde c$.

[b0472]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.25]{comparable_prisms_bad_exit_clean}
 \put (17,60) {$\tilde P$}
 \put (29,62) {$\tilde P'$}
 \put (12,81) {$2\tilde P$}
\end{overpic}
\caption{The prisms $\tilde P$ and $\tilde P'$ are comparable, and thus both are replaced by a common $4 a\times \tilde\rho(2\tilde c)\times(2\tilde c)$ prism (which happens to be $2\tilde P$, i.e.~the 2-fold dilate of $\tilde P$). This creates a problem (circled in red): A tube (green) that exits the prism $\tilde P'$ through its long ends might fail to exit $2\tilde P$ through its long ends. However, this problem can be fixed by replacing the $4 a\times \tilde\rho(2\tilde c)\times(2\tilde c)$ prism by a slightly wider and thicker (but not taller) prism.
}
\label{comparablePrismsBadExitFig}
\end{figure}

[b0473]
Note that Item (b) above continues to hold for our newly constructed prisms and their associated shading. Crucially, Item (c) also continues to hold; this follows from Lemma \ref{broadnessUnion} (a union of sets of broad vectors is broad).  More specifically, the sets of broad vectors through each point are disjoint because in Step 4, for each $T\in \tubes_{\tilde{P}}$, we have replaced the shading $Y'(T)$ with $Y'(T)\setminus Y_{\tilde{P}}(T)$, so through each point $x$, there is  at most one  $\tilde{P}$ such that $x\in Y_{\tilde{P}}(T)$.  Since the sets are disjoint, their union is a set instead of multi-set, so Lemma~\ref{broadnessUnion} implies that the union (as a set)  of sets of broad vectors is broad.

[b0474]
\medskip

[b0475]
\noindent {\bf Step 6.}
In Step 5 we constructed a set $\tilde{\mathcal P}_3$ of essentially distinct $\tilde a\times\tilde\rho\tilde c\times\tilde c$ prisms, and a shading $Y_3$ on these prisms. We shall refer to this pair as $(\tilde{\mathcal P}_3,Y_3)_{\tilde a\times \tilde\rho \tilde c\times \tilde c}$. For each $\tilde P\in\tilde{\mathcal P}_3$, we have a set $\tubes_{\tilde P}\subset\tubes_2$; each of these tubes exits $\tilde P$ through its long ends.

[b0476]
Our current task is to further refine the pair $(\tilde{\mathcal P}_3,Y_3)_{\tilde a\times \tilde\rho \tilde c\times \tilde c}$ and $(\tubes_2,Y_2)_\delta$ to more closely match Conclusion (C) of Lemma \ref{squareGrainsGetLonger}.
Item (ii) of Conclusion (C) refers to a partitioning cover $\tubes_{\tilde \rho}$ of $\tubes'$. We will construct this as follows.  To begin, let $\{T_{\tilde\rho}\}$ be a set of $\tilde\rho$ tubes with the following properties:
\begin{itemize}
\item Every $\delta$ tube is contained in at least one tube from $\{T_{\tilde\rho}\}$.
\item For every $\tilde a\times\tilde\rho\tilde c\times\tilde c$ prism $\tilde P$, there is at least one $\tilde\rho$ tube $T_{\tilde\rho}\in  \{T_{\tilde\rho}\}$ with $\tilde P\subset T_{\tilde\rho}$ and $\angle(\dir(\tilde P),\dir(T_{\tilde \rho}))\leq 2\tilde\rho$.
\item The tubes in $\{ T_{\tilde\rho}\}$ are \emph{weakly} essentially distinct, in the following sense: for each fixed $T_{\tilde\rho}\in\{T_{\tilde\rho}\}$, there are $O(1)$ other tubes from $\{T_{\tilde\rho}\}$ that are comparable to $T_{\tilde\rho}$.
\end{itemize}

[b0477]
Next, by pigeonholing the set $\{T_{\tilde\rho}\}$ by a $O(1)$ factor, we can select a set $\tubes_{\tilde\rho}\subset\{T_{\tilde\rho}\}$ that is \emph{strongly} essentially distinct, in the following sense: for each pair of distinct tubes $T_{\tilde\rho},T_{\tilde\rho}'$ from $\tubes_{\tilde\rho}$, we have that $N_{100\tilde\rho}(T_{\tilde\rho})\cap N_{100\tilde\rho}(T_{\tilde\rho}')$ has diameter at most $1/2$, and in particular no $\delta$ tube can be contained in both $N_{100\tilde\rho}(T_{\tilde\rho})$ and  $N_{100\tilde\rho}(T_{\tilde\rho}')$. We will select the set $\tubes_{\tilde\rho}$ so that the following properties hold:

[b0478]
\begin{itemize}
	\item[(i)] If we define $\tubes_4$ to be the set of tubes $T\in\tubes_2$ contained in some $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, i.e. $\tubes_4=\bigcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\tubes_2[T_{\tilde\rho}]$, and define $Y_4$ to be the restriction of $Y_2$ to $\tubes_4$, then $(\tubes_4,Y_4)_\delta$ is a $\sim 1$ refinement of $(\tubes_2,Y_2)_\delta$.
	\item[(ii)] Similarly to the previous item, if we define $\tilde{\mathcal{P}}_4$ to be the set of prisms $\tilde P\in \tilde{\mathcal{P}}_3$ with the property that there exists $T_{\tilde\rho}\in\tubes_{\tilde\rho}$ with $\tilde P\subset T_{\tilde\rho}$ and $\angle(\dir(\tilde P),\dir(T_{\tilde \rho}))\leq 2\tilde\rho$, and define
		\begin{equation}\label{defnY4Shading}
		Y_4(\tilde P) = Y_3(\tilde P)\cap \bigcup_{T\in\tubes_{\tilde P}\cap\tubes_4}Y_4(T),
		\end{equation}
		then $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is a $\gtrsim 1$ refinement  of $(\tilde{\mathcal{P}}_3,Y_3)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.
\end{itemize}

[b0479]
\begin{itemize}
	\item[(a)] A consequence of Item (i) is that $\tubes_{\tilde\rho}$ is a partitioning cover of $\tubes_4$, and in fact more is true:  the sets $\{N_{100\tilde\rho}(T_{\tilde \rho})\colon T_{\tilde \rho}\in\tubes_{\tilde\rho}\}$ form a partitioning cover of of $\tubes_4$.
	\item[(b)] A consequence of Item (ii) is that for each $\tilde P\in \tilde{\mathcal{P}}_4$, there is a unique $T_{\tilde\rho}\in\tubes_{\tilde\rho}$ that satisfies the two properties $\tilde P\subset T_{\tilde \rho}$ and $\angle(\dir(\tilde P),\dir(T_{\tilde \rho}))\leq 2\tilde\rho$. This induces a partition
	\begin{equation}\label{mathcalP4Partition}
		\tilde{\mathcal{P}}_4=\bigsqcup_{\tubes_{\tilde \rho}} (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}.
	\end{equation}
	(C.f. Definition \ref{twoScaleGrainsDecomp}, Item (i).)
	\item[(c)] A consequence of Items (i) and (ii) is that if $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, $\tilde P\in (\tilde{\mathcal{P}}_4)_{T_{\tilde \rho}},$ and $T\in\tubes_{\tilde P}\cap\tubes_4,$ then $T\in\tubes_4[T_{\tilde\rho}]$. This is because $T$ exits $\tilde P$ through its long ends, and hence  $\angle(\dir(T),\dir(\tilde P))\leq 10\tilde\rho$.
\end{itemize}

[b0480]
Our next task is to estimate the quantity $\sum_{\tilde P\in\tilde{\mathcal{P}}_4}|\tilde P|$. Let $\tau_i$ be the scale from Step 2 satisfying $\delta^{\eps_1}\rho\leq\tau_i<\rho$. Since $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is $\gtrapprox_\delta \delta^{4\eta+4\eps_1}$ dense, we have
\begin{equation}\label{volumeLowerBoundSumOfGrains}
\begin{split}
\sum_{\tilde P\in\tilde{\mathcal{P}}_4}|\tilde P| & \lessapprox_\delta \delta^{-4\eta-4\eps_1} \sum_{\tilde P\in\tilde{\mathcal{P}}_4}|Y_4(\tilde P)|\\
&=\delta^{-4\eta-4\eps_1} \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\Big|\bigsqcup_{\tilde P\in(\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}}Y_4(\tilde P) \Big|\\
&\leq \delta^{-4\eta-4\eps_1} \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}} \Big|\bigcup_{T\in\tubes_4[T_{\tilde\rho}]}Y_4(T)\Big|\\
&\lesssim \delta^{-4\eta-4\eps_1} \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\Big( \mu_i^{-1} \sum_{T\in\tubes_1[T_{\tilde\rho}]}|Y_1(T)|\Big)\\
&= \delta^{-4\eta-4\eps_1}\mu_i^{-1}\sum_{T\in\tubes_1}|Y_1(T)|\\
& \lesssim   \delta^{-4\eta-4\eps_1}\mu_i^{-1}\sum_{T\in\tubes_2}|Y_2(T)|.
\end{split}
\end{equation}
For the third line we used \eqref{defnY4Shading}.  For the fourth line, we used the fact that each $\tilde\rho$ tube  contains some $\tau_i$-tube and Item (i) in Step 2. For the last line, we used \eqref{massBdTildeP} and the definition of $Y_2(T) = \bigcup_{\tilde P} Y_{\tilde P}(T)$.

[b0481]
\medskip

[b0482]
\noindent {\bf Step 7.}

[b0483]
We would like to show that after a suitable refinement, $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is a robustly $\delta^{\eps}$-dense  two-scale grains decomposition of $(\tubes_4,Y_4)_\delta$ wrt $\tubes_{\tilde \rho}$, in the sense of Definition \ref{twoScaleGrainsDecomp}. Currently, the biggest obstacle is Item (ii) from Definition \ref{twoScaleGrainsDecomp}. In particular, it need not be the case that the sets $\{Y_4(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}\}$ are pairwise disjoint.

[b0484]
We will fix this problem as follows. We claim that either Conclusion (A) of Lemma \ref{squareGrainsGetLonger} is true (and thus we are done), or there exists a refinement $(\tubes_5,Y_5)_\delta$ of $(\tubes_4,Y_4)$, and a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ with the following properties:
\begin{itemize}
	\item For each $T_\rho\in\tubes_\rho$, the sets $\{Y_5(\tilde P)\colon \tilde P\in(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}\}$ are pairwise disjoint (here $(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}} = \tilde{\mathcal{P}}_5 \cap (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}$; recall \eqref{mathcalP4Partition}).
	\item $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.
	\item The pair $(\tubes_5,Y_5)_\delta$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tubes_4,Y_4)_\delta$, where $\tubes_5 = \tubes_4$, and the shading $Y_5$ is given by
	\begin{equation}\label{defnOfY5Shading}
	Y_5(T)=Y_4(T)\cap\bigcup_{\substack{\tilde P\in (\tilde{\mathcal P}_5)_{T_{\tilde \rho}} \\ T\in\tubes_{\tilde P} \cap \tubes_4  }}Y_5(\tilde P),
	\end{equation}
	where $T_{\tilde\rho}$ is the unique $\tilde  \rho$ tube containing $T$.
	\item For each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, we have
	\begin{equation}\label{unionShadingY4EqualsY5}
		\bigcup_{T\in\tubes_5[T_{\tilde\rho}]}Y_5(T) = \bigsqcup_{\tilde P\in(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}}Y_5(\tilde P).
	\end{equation}
\end{itemize}

[b0485]
\noindent We will prove this claim in Step 8 below. Let us accept this claim for the moment.

[b0486]
The pair $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ and $(\tubes_5,Y_5)_\delta$ now satisfy Items (i), (ii), and (iv) from Definition \ref{twoScaleGrainsDecomp}. Items (i) and (ii) are immediate. We can verify Item (iv) as follows: If $T$ and $\tilde P$ are associated to a common $\rho$ tube, and if $Y_5(T)\cap Y_5(\tilde P)\neq\emptyset$, then we must have $T\in\tubes_4\cap\tubes_{\tilde P}$, and hence we have that $T$ exits $\tilde P$ through its long end, and also $Y_5(T)\cap\tilde P\subset Y_5(\tilde P)$ (this follows from the definition of the shading $Y_5$ from \eqref{defnOfY5Shading}), as desired.

[b0487]
It remains to obtain Item (iii) from Definition \ref{twoScaleGrainsDecomp}. By dyadic pigeonholing, there is a number $\mu$; a set $\tubes_{\tilde\rho}'$; and an $\approx_\delta1$ refinement $(\tubes_6,Y_6)_\delta$ of $(\tubes_5,Y_5)_\delta$ so that the following holds:
\begin{itemize}
	\item $\tubes_{\tilde\rho}'$ is a balanced partitioning cover of $\tubes_6$.
	\item For each $T_{\tilde\rho}\in\tubes_{\tilde\rho}'$ and each $x\in\bigcup_{T\in\tubes_6[T_{\tilde\rho}]}Y_6(T)$, we have $\#\big((\tubes_6[T_{\tilde\rho}])_{Y_6}(x)\big)\sim\mu$.
\end{itemize}

[b0488]
Let $\tilde{\mathcal{P}}_6 = \bigcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}$ and let $Y_6(\tilde P)\subset Y_5(\tilde P)$ be the shading so that \eqref{unionShadingY4EqualsY5} continues to hold with $(\tubes_6,Y_6)_\delta$ in place of  $(\tubes_5,Y_5)_\delta$, and $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ in place of $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.

[b0489]
The triple $(\tubes_6,Y_6)_\delta$, $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$, and $\tubes_{\tilde\rho}$ continue to satisfy Items (i), (ii), and (iv) from Definition \ref{twoScaleGrainsDecomp}. To verify Item (iii), we need to estimate the density of the shading on $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$. From \eqref{volumeLowerBoundSumOfGrains}, we have
\begin{equation}\label{upperBdSumVolumePrisms}
\sum_{\tilde P \in\tilde{\mathcal{P}}_6}|\tilde P|\lessapprox_\delta \delta^{-4\eta-4\eps_1}\mu_i^{-1}\sum_{T\in\tubes_2}|Y_2(T)|.
\end{equation}

[b0490]
Note that $\mu\lesssim\mu_i \delta^{-2\eps_1}$ (recall that $\mu_i$ is the multiplicity associated to scale $\tau_i$, which was chosen in Step 6). Thus we can compute
\begin{equation}\label{lowerBdOnMassOfShading}
\begin{split}
\sum_{\tilde P \in\tilde{\mathcal{P}}_6}|Y_6(\tilde P)| & = \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}\Big| \bigsqcup_{\tilde P \in(\tilde{\mathcal{P}}_6)_{T_{\tilde\rho}}}Y_6(\tilde P)\Big|\\
& = \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}\Big| \bigcup_{T\in\tubes_6[T_{\tilde\rho}]}Y_6(T)\Big|\\
& \gtrsim \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}\Big(\mu^{-1}\sum_{T\in\tubes_6[T_{\tilde\rho}]}|Y_6(T)|\Big)\\
& \gtrsim \mu_i^{-1} \delta^{2\eps_1} \sum_{T\in\tubes_6}|Y_6(T)|\\
& \gtrapprox_\delta \mu_i^{-1}\delta^{\eps_2+2\eps_1} \sum_{T\in\tubes_6}|Y_2(T)|.
\end{split}
\end{equation}

[b0491]
Comparing \eqref{upperBdSumVolumePrisms} and \eqref{lowerBdOnMassOfShading}, we conclude that $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$  is $\gtrapprox_\delta\delta^{4\eta+6\eps_1+\eps_2}\geq\delta^{2\eps_2}$ dense. We now select $\eps_2$ sufficiently small (depending on $\eps$) so that this quantity is $\geq\delta^{\eps}$. We conclude that Conclusion (C) of Lemma \ref{squareGrainsGetLonger} holds.

[b0492]
This concludes the proof of Lemma \ref{squareGrainsGetLonger}, except that we must still prove the Claim stated at the beginning of Step 7. We will do this below.

[b0493]
\medskip

[NEW a638cb19b5579574b]
For the final claim of Step 7 write $(\tilde{\mathcal P},Y)$ for the pair $(\tilde{\mathcal P}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.

[b0495]
Using Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading), we may select a $\gtrsim 1$ refinement $(\tilde{\mathcal P}',Y')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ with the property that each shading $Y'( \tilde P),\ \tilde P\in \tilde{\mathcal{P}}'$ is regular (recall Definition \ref{regularShading}) and satisfies $|Y'(\tilde P)|\gtrapprox_\delta  \delta^{4\eta+4\eps_1}|\tilde P|$.

[b0496]
After dyadic pigeonholing, we may suppose there exists a number $\nu$ and a $\gtrapprox_\delta$ refinement $(\tilde{\mathcal P}'',Y'')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal P}',Y')_{\tilde a \times \tilde\rho\tilde c\times\tilde c}$ so that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$ and each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}}Y''(\tilde P)$, we have
$\#((\tilde{\mathcal{P}}''_{T_{\tilde \rho}})_{Y''}(x))\sim\nu$.

[b0497]
First, we will consider the case where
\begin{equation}\label{nuGeqDeltaEps2}
\nu \geq \delta^{-\eps_2}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{squareGrainsGetLonger} is true for a suitably chosen value of $\alpha$.  Observe that the prisms in $((\tilde{\mathcal{P}}')_{T_{\tilde \rho}})_{Y'}(x)$ are essentially distinct, and they all satisfy $\angle(\dir(T_{\tilde \rho}),\dir(\tilde P))\leq 2\tilde \rho$. Furthermore, they all (by definition) pass through the common point $x$. Thus for each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_ {\tilde \rho}}}Y''(\tilde P)$, there must exist a pair of prisms $\tilde P,\tilde P'$ from this set with
\[
\angle\big(\Pi(\tilde P^{T_{\tilde \rho}}),\ \Pi\big((\tilde P')^{T_{\tilde \rho}}\big)\big)\gtrsim \nu^{1/2}   (\tilde a/(\tilde \rho \tilde c)).
\]
(For comparison, $\Pi(\tilde P^{T_{\tilde \rho}})$ and $\Pi\big((\tilde P')^{T_{\tilde \rho}}\big)$ are defined up to uncertainty $\tilde a/ ( \tilde \rho \tilde c )$ ).

[NEW a3c2c31f65f2e9a23]
From the above discussion, we see that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$, each $\tilde P_0\in\tilde{\mathcal{P}}''_{T_{\tilde \rho}}$ and each $x\in Y''( \tilde P_0)$, we have
\[
 \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi(\tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c),
\]
and thus
\[
\inf_{x\in Y''( \tilde P_0)} \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi( \tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c).
\]
But this is precisely the condition we need to apply Lemma \ref{sharpGrainNeighborhood} with $\lambda\approx_\delta \delta^{4\eta+4\eps_1}$. Let $\tilde{\mathcal{P}}'''$ be the set of those prisms $\tilde P_0\in\tilde{\mathcal{P}}''$ satisfying $|Y''(\tilde P_0)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}$. Undoing the scaling, we conclude that for each $\tilde P_0\in\mathcal{P}'''$ we have
\begin{equation}\label{nbhdMostlyFullOnePrismApplication}
\Big|N_{\nu^{1/2} \tilde a}(\tilde P_0) \cap \bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)\Big|
\gtrapprox_\delta \delta^{16\eta+16\eps_1}|N_{\nu^{1/2} \tilde a}(\tilde P_0)|.
\end{equation}

[b0499]
But this means that after refining $(\tubes_4,Y_4)_\delta$ by an $\approx_\delta 1$ factor, there is a pair $(\tubes_4',Y_4')_\delta$ so that for each $x\in\bigcup_{T\in\tubes_4'}Y_4'(T)$, we have
\begin{equation}\label{tubesIntersectWithBallLowerBd}
\Big|B(x, \nu^{1/2}\tilde a)\cap\bigcup_{T\in\tubes}Y(T)\Big|\gtrapprox_\delta \delta^{O(\eta+\eps_1)}|B(x, \nu^{1/2}\tilde a )|.
\end{equation}
By Corollary \ref{corOfInflateTubesToSlabsLem} (and using \eqref{nuGeqDeltaEps2}), we conclude that Conclusion (A) holds, provided $\alpha\leq \boldsymbol{\omega}\eps_2/2$, and provided $\eps_1$ and $\eta$ are selected sufficiently small (depending on $\boldsymbol{\omega},\eps_2,$ and the implicit constant on the RHS of \eqref{tubesIntersectWithBallLowerBd}).

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


### `WiderGrainsSmallCKT` (Lemma 8.3) after this entry, in full

[b0502]
\begin{lem}\label{WiderGrainsSmallCKT}
We assume the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} from Section \ref{movesParallelStructureSec}. Then at least one of the following must hold.


Suppose that $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is true and let $\eps>0$. Then there exists $\alpha,\eta,c>0$ so that the following holds for all $0<\delta\leq \rho\leq 1$, and all $\delta\leq a\leq b\leq c$ with $b/c=\rho$.

Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$, and suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to $\tubes_\rho$. Let $(\mathcal{P},Y)_{a \times b\times c}$ be a robustly $\delta^\eta$-dense two-scale grains decomposition of $(\tubes,Y)_\delta$ wrt $\tubes_\rho$.

Then at least one of the following must hold.

\begin{itemize}

\item[(A)] Conclusion (A) of the common setup for Moves \#1, \#2, \#3.


\item[(B)] Conclusion (B) of the common setup for Moves \#1, \#2, \#3. In addition,
		\begin{itemize}
			\item[(iv)] $\CKT^{\operatorname{loc}}(\mathcal{P}')\leq \delta^{-\boldsymbol{\zeta}}$.
		\end{itemize}


\item[(C)] Conclusion (C) of the common setup for Moves \#1, \#2, \#3. In addition,
	\begin{itemize}
		\item[(v)] $\tilde c\geq c$, $\delta^{-\boldsymbol{\zeta}/400}\rho\leq \tilde\rho\leq 1$.
	\end{itemize}

\end{itemize}
\end{lem}

[b0503]
\begin{proof}
\noindent{\bf Step 1.}
Let $0<\eps_1<\cdots <\eps_4$ be small quantities to be chosen below. We will choose $\eps_i$ very small compared to $\eps_{i+1}$ for each $i=1,\ldots, 3$; we will choose $\eps_4$ very small compared to $\eps$; we will choose $\alpha,\eta$ very small compared to $\eps_1$.

[b0504]
First, we may suppose that
\begin{equation}\label{aAlmostDeltaStep3}
a\leq \delta^{1-\eps_1},
\end{equation}
or else Conclusion (A) immediately holds, provided we choose $\alpha$ and $\eta$ sufficiently small depending on $\eps_1$. The argument is identical to the argument in Step 1 of the proof of Lemma \ref{squareGrainsGetLonger}.

[b0505]
Next we will regularize the set $\tubes$. By dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\gtrsim(\log 1/\delta)^{-1/\eps_1}$ refinement $(\tubes_1,Y_1)_\delta$, we can suppose that

[b0506]
\begin{itemize}
	\item[(a)]
		For each scale of the form $\tau_i=\delta^{\eps_1 i}$, $i=1,\ldots,\eps_1^{-1}$, there exists a ``density'' $\lambda_i$ so that
		\begin{equation}
		\Big| B(x,\tau_i)\cap\bigcup_{T\in\tubes}Y(T)\Big| \sim \lambda_i |B(x,\tau_i)|\quad\textrm{for every}\ x\in\bigcup_{T\in\tubes_1}Y_1(T).
		\end{equation}
	\item[(b)] For each $i=1,\ldots,\eps_1^{-1}$, there is a pair $(\tubes_{\tau_i},Y_{\tau_i})_{\tau_i}$ that is $\gtrapprox_\delta \delta^{\eta}$ dense. Furthermore, $\tubes_{\tau_i}$ is a balanced partitioning cover of $\tubes_1$; and for each $T_{\tau_i}$ we have
	\[
		Y_{\tau_i}(T_{\tau_i})\subset T_{\tau_i}\cap \bigcup_{T\in\tubes_1}N_{\tau_i}(Y_1(T)).
	\]
\end{itemize}

[b0507]
From the above items, we have that $\FS(\tubes_{\tau_i})\lesssim\FS(\tubes_1)\lesssim (\log 1/\delta)^{-1/\eps_1}\delta^{-\eta}$, and
\[
\CKT(\tubes_{\tau_i})\lesssim \CKT(\tubes_1)\frac{\#\tubes_{\tau_i}}{\#\tubes_1}\frac{|T_{\tau_i}|}{|T|}.
\]
If $\eta>0$ is selected sufficiently small depending on $\eps_1$, then we can apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ (with $\eps_1$ in place of $\eps$) to conclude that
\begin{equation}\label{tubesVolumeBdDensity}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{2\eps_1} \lambda_i \tau_i^{\boldsymbol{\omega}} \CKT(\tubes_{\tau_i})^{-1}(\#\tubes_{\tau_i})|T_{\tau_i}|\Big(\CKT(\tubes_{\tau_i})^{-3/2}\FS(\tubes_{\tau_i}) (\#\tubes_{\tau_i})|T_{\tau_i}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
& \gtrapprox_{\delta} \delta^{2\eps_1+ O(\eta)}   \Big[\lambda_i\Big(\frac{\tau_i}{\delta}\Big)^{\boldsymbol{\omega}}  \Big(\frac{|T_{\tau_i}|  (\#\tubes_{\tau_i})^{1/2}}{|T| (\#\tubes)^{1/2}} \Big)^{\boldsymbol{\sigma}} \Big]
\delta^{\boldsymbol{\omega}}(\#\tubes)|T| \Big((\#\tubes)|T|^{1/2}\Big)^{-\boldsymbol{\sigma}}\\
& \gtrapprox \delta^{3\eps_1}  \Big[\lambda_i\Big(\frac{\tau_i}{\delta}\Big)^{\boldsymbol{\omega}} \frac{|T_{\tau_i}|^{\boldsymbol{\sigma}/2}}{|T|^{\boldsymbol{\sigma}/2}}\Big]
\delta^{\boldsymbol{\omega}}(\#\tubes)|T| \Big((\#\tubes)|T|^{1/2}\Big)^{-\boldsymbol{\sigma}}.
\end{split}
\end{equation}
For the last inequality, we used the fact that $\CKT(\tubes_1)\lessapprox_{\delta} \delta^{-\eta}$, and so $(\#\tubes)/(\#\tubes_{\tau_i}) \lessapprox_{\delta} \delta^{-\eta} |T_{\tau_i}|/|T|$.
In particular, if there is an index $i$ for which  $\lambda_i\Big(\frac{\tau_i}{\delta}\Big)^{\boldsymbol{\omega}} \frac{|T_{\tau_i}|^{\boldsymbol{\sigma}/2}}{|T|^{\boldsymbol{\sigma}/2}}$
is substantially larger than 1, then we will obtain Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT}.

[b0508]
\medskip

[b0509]
\noindent \noindent{\bf Step 2.}
Let $\mathcal{P}_1=\mathcal{P}$. For each $P\in\mathcal{P}_1$, define $Y_1(P) = Y(P)\cap\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, where $T_\rho\in\tubes_\rho$ is the unique $\rho$ tube with $P\in T_\rho$ and $\angle(\dir(P),\dir(T_\rho))\leq 2\rho$. Since $(\tubes_1,Y_1)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes,Y)_\delta$, by Definition \ref{twoScaleGrainsDecomp} Items  (ii) and (iii) we have that $(\mathcal{P}_1,Y_1)_{a\times b\times c}$ is a $\approx_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$.

[b0510]
Apply Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading) to each shading $Y_1(P),\ P\in\mathcal{P}_1$. This gives us a regular sub-shading $Y_2(P)\subset Y_1(P)$. Let $\mathcal{P}_2\subset\mathcal{P}_1$ be those prisms for which $|Y_2(P)|\geq\delta^{2\eta}|P|$; we have that $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ is a $\gtrsim 1$ refinement of $(\mathcal{P}_1,Y_1)_{a\times b\times c}$.

[b0511]
Let $\mathcal{P}_3=\mathcal{P}_2$. By dyadic pigeonholing, we can select a number $\theta_0\in [\frac{a}{b},1]$ and a $(\log 1/\delta)^{-1}$ refinement $(\mathcal{P}_3,Y_3)_{a\times b\times c}$ of $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ so that for each $x\in\bigcup_{P\in\mathcal{P}_3}Y_3(P)$, we have $\theta(x)\sim\theta_0$, where $\theta(x)$ is as defined in Definition \ref{thetaMinDefn}.

[b0512]
We first consider the case where $\theta_0\geq \delta^{-\eps_1}(a/b)$. Our goal is to show that Conclusion (A) holds. Let $\mathcal{P}_3'\subset\mathcal{P}_3$ be the set of those prisms for which $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$. Then for each $x\in Y_3(P_0)$, we have

[NEW a69fcf18ac387c85e]
\[
\frac ab+\sup_{P\in(\mathcal P_2)_{Y_2}(x)}\angle(\Pi(P_0),\Pi(P))\gtrsim\theta_0.
\]
Indeed, $P_0$ is incident in the $Y_2$ list, and its maximal angle is at least half the angular diameter defining $\theta(x)$ in Definition \ref{thetaMinDefn}. Here $\theta(x)\sim\theta_0$ on $Y_3(P_0)$. The reference and regular companion densities are at least $\delta^{2\eta}/100$. Apply Lemma \ref{sharpGrainNeighborhood} with $\theta=\max(a/b,c_0\theta_0)$ for a sufficiently small fixed $c_0>0$. Since $\theta\sim\theta_0$ and $N_{b\theta}(P_0)\subset N_{b\theta_0}(P_0)$, we obtain
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b\theta_0}(P_0)\cap\bigcup_{P\in\mathcal P}Y(P)\Big|\gtrapprox_\delta\delta^{8\eta}|N_{b\theta_0}(P_0)|.
\end{equation}

[b0514]
Recall that \eqref{thickenedNeighbourhoodDense} holds for each $P_0\in\mathcal{P}_3'$, and $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ is a $\gtrapprox_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$. After replacing $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ by a further $\sim 1$ refinement $(\mathcal{P}_3', Y_3')_{a\times b\times c}$, we can suppose that for each $x\in \bigcup_{P\in\mathcal{P}_3'}Y'_3$, we have
\[
\Big|N_{b \theta_0}(x) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta_0}(x)|.
\]

[b0515]
Finally, if $(\tubes_1,Y_1')_\delta$ is the refinement of $(\tubes_1,Y_1)_\delta$ induced by $(\mathcal{P}_3',Y_3')_{a\times b\times c}$, then by Definition~\ref{twoScaleGrainsDecomp}, Item (ii), $(\tubes_1,Y_1')_\delta$ is a  $\approx_\delta 1$-refinement of $(\tubes_1,Y_1)_\delta$, and  for each $x\in\bigcup_{T\in\tubes_1'}Y_1'(T)$ we have
\begin{equation}\label{thickenedNeighbourhoodDenseBall}
\Big|N_{b \theta_0}(x) \cap \bigcup_{T\in\tubes_1'}Y(T)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta_0}(x)|.
\end{equation}

[b0516]
Since $b\theta_0\geq \delta^{-\eps_1}a$, by Corollary \ref{corOfInflateTubesToSlabsLem} we see that Conclusion (A) holds, provided we select $\eta>0$ sufficiently small depending on $\eps_1$, and select  $\alpha\leq \eps_1 \boldsymbol{\omega}/2$.

[b0517]
Henceforth we shall suppose that $\theta_0\leq \delta^{-\eps_1}(a/b)$, i.e.
\begin{equation}
\sup_x \sup_{P,P'\in (\mathcal{P}_3)_{Y_3}(x)}\angle\big(\Pi(P),\ \Pi(P')\big) \leq \delta^{-\eps_1}(a/b).
\end{equation}

[b0518]
\medskip

[b0519]
\noindent{\bf Step 3.}
Recall the discussion following Definition \ref{defnPSquare} (the quantity ``$K$'' in that discussion is $\delta^{-\eps_1}$ in this context); after replacing $(\mathcal{P}_3,Y_3)_{a\times b\times c}$ by a $\sim 1$ refinement, which we will denote by $(\mathcal{P}_4,Y_4)_{a\times b\times c}$ (which in turn induces a $\sim 1$ refinement $(\tubes_4,Y_4)_\delta$ of $(\tubes_1,Y_1)_\delta)$, we can find a set $\mathcal{U}$ of pairwise distinct prisms of dimensions $\delta^{-\eps_1}\frac{ac}{b} \times c\times c$ so that the following holds.
\begin{itemize}
	\item[(a)] The sets $\{\mathcal{P}_4\langle U\rangle\colon U\in \mathcal{U}\}$ are a partition  of $\mathcal{P}_4$.
	\item[(b)] The sets $\big\{\bigcup_{P\in\mathcal{P}_4\langle U\rangle }Y_4(P)\colon  U\in\mathcal{U}\big\}$ are disjoint.
\end{itemize}

[b0520]
Each $U\in\mathcal{U}$ is a prism of dimensions $\delta^{-\eps_1}\frac{ac}{b} \times c\times c=\delta^{-\eps_1}\frac{a}{\rho} \times c\times c$. Thus for each $U\in\mathcal{U}$, there is a set $\{Z\}$ of $\lesssim\delta^{-3\eps_1}$ prisms of dimensions comparable to $\frac{a}{\rho}\times c\times c$ with the property that for each $P\in\mathcal{P}_4\langle U\rangle$, there is a prism $Z$ from this collection with $\square(P)\subset Z$ (recall that $\rho = b/c$, and thus $\square(P)$ is a prism of dimensions comparable to $\frac{a}{\rho}\times c\times c$).

[b0521]
Let $Z_U$ be a prism of dimensions comparable to $\frac{a}{\rho}\times c\times c$ that maximizes
\[
\#\{ P\in \mathcal{P}_4\colon \square(P)\subset Z\},
\]
so in particular $\#\mathcal{P}_4\langle Z_U\rangle \gtrsim\delta^{3\eps_1}(\#\mathcal{P}_4\langle U\rangle )$. Let $\mathcal{Z} = \{Z_U\colon U\in\mathcal{U}\}$; let $\mathcal{P}_5=\bigcup_{U\in\mathcal{U}}\mathcal{P}_4\langle Z_U\rangle $; and let $Y_5$ be the restriction of $Y_4$ to $\mathcal{P}_5$. Then $(\mathcal{P}_5,Y_5)_{a\times b\times c}$ is a $\gtrsim\delta^{3\eps_1}$ refinement of $(\mathcal{P}_4,Y_4)_{a\times b\times c}$, and we have the following analogue of Items (a) and (b).

[b0522]
\begin{itemize}
	\item[(a$'$)] The sets $\{\mathcal{P}_4\langle Z\rangle\colon Z\in \mathcal{Z}\}$ become a partition  of $\mathcal{P}_5$.
	\item[(b$'$)] The sets $\big\{\bigcup_{P\in\mathcal{P}_5\langle Z\rangle }Y_5(P)\colon Z\in\mathcal{Z}\big\}$ are disjoint.
\end{itemize}

[b0523]
For each $Z\in\mathcal{Z}$, the sets in $(\mathcal{P}_5\langle Z\rangle)^Z$ are convex sets of dimensions comparable to $\rho\times\rho\times 1$, i.e. the sets are comparable to $\rho$ tubes. To record this useful fact, we will define $(\tilde\tubes_Z, \tilde Y_5)_{\rho} = ((\mathcal{P}_5\langle Z\rangle)^Z,Y_5^Z)_{\rho\times\rho\times 1}$.

[b0524]
After replacing $(\mathcal{P}_5,Y_5)_{a\times b\times c}$ and $\mathcal{Z}$ with $\approx_\delta 1$ refinements, we may suppose that each set $\tilde\tubes_Z$ has approximately the same size (up to a factor of 2) for each $Z\in\mathcal{Z}$, and similarly each set $|\tilde Y_5(\tilde T)|$ has approximately the same size for each $\tilde T\in\tilde\tubes_Z$. Furthermore, we can suppose that each pair  $(\tilde\tubes_Z, \tilde Y_5)_{\rho}$ is $\gtrapprox_\delta \delta^{\eta}$ dense (indeed, recall that $(\mathcal{P},Y)_{a\times b\times c}$ is $\delta^\eta$ dense;  $(\mathcal{P}_4,Y_4)_{a\times b\times c}$  is a $\gtrapprox_{\delta}1$-refinement of $(\mathcal{P},Y)_{a\times b\times c}$; and $(\mathcal{P}_5\langle Z\rangle,Y_5)_{a\times b\times c}$ is a $\approx_\delta 1$ refinement of $(\mathcal{P}_4  \langle Z\rangle,Y_4)_{a\times b\times c}$).

[b0525]
\medskip

[b0526]
\noindent{\bf Step 4.}
For notational convenience, we will fix a prism $Z\in\mathcal{Z}$. In what follows, we will find certain quantities (for example certain scales, multiplicities, etc.), and navigate between different cases depending on the specifics of the arrangement $\tilde\tubes_Z$. However, by pigeonholing the set $\mathcal{Z}$, we may suppose that all quantities described below are the same (up to a factor of 2) for each $Z\in\mathcal{Z}$, and thus the same cases occur for each $Z\in\mathcal{Z}$.

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,

[b0528]
\begin{equation}\label{tubesInW}
\CKT(\tilde\tubes'_Z)\leq m,\quad\textrm{and}\quad \#\tilde\tubes_Z'[W]\approx_\delta m \frac{|W|}{|\tilde T|}\quad\ \textrm{for each}\ W\in\mathcal{W}_Z.
\end{equation}

[b0529]
We first consider the case where
\begin{equation}\label{mSmall}
m\leq\delta^{-\boldsymbol{\zeta}}.
\end{equation}
Our goal is to show that Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} holds.

[b0530]
As described at the beginning of Step 4, we can suppose that \eqref{mSmall} is true for at least half the prisms $Z\in\mathcal{Z}$. Let $\mathcal{P}_6\subset\mathcal{P}_5$ be given by $\mathcal{P}_6=\bigcup_Z \phi_Z^{-1}(\tilde\tubes_Z')$, where the union is taken over those prisms in $\mathcal{Z}$ for which \eqref{mSmall} holds (note that $\mathcal{P}_6\subset\mathcal{P}_5$, since each tube in $\tilde \tubes_Z'\subset \tilde \tubes_Z$ is the image of a prism from $\mathcal{P}_5$ under the map $\phi_Z$). Let $Y_6$ be the restriction of $Y_5$ to $\mathcal{P}_6$.

[b0531]
We have that $(\mathcal{P}_6,Y_6)_{a\times b\times c}$ is a $\gtrapprox_\delta 1$ refinement of $(\mathcal{P}_5,Y_5)$. Undoing the scaling $\phi_Z$,
 we have that for each $P\in\mathcal{P}_6$,
\[
\CKT\big(\mathcal{P}_6\langle 2\square(P)\rangle \big) \lesssim \sup_{Z\in\mathcal{Z}}\CKT(\mathcal{P}_6\langle Z\rangle)\leq m.
\]
We conclude that
\[
\CKT^{\operatorname{loc}}(\mathcal{P}_6)\lesssim m.
\]

[b0532]
Applying a final dyadic pigeonholing, we can select a $\approx_\delta 1$ refinement $(\mathcal{P}',Y')_{a\times b\times c}$ of $(\mathcal{P}_6,Y_6)_{a\times b\times c}$ (this in turn induces a   $\gtrapprox_{\delta} \delta^{3\eps_1}$ refinement $(\tubes',Y')_\delta$ of $(\tubes_4,Y_4)_\delta$) and a set $\tubes_\rho'\subset\tubes_\rho$ so that the following holds: $\tubes_\rho'$ is a balanced partitioning cover of $(\tubes',Y')_\delta$, and $(\mathcal{P}',Y')_{a\times b\times c}$ is a robustly $\approx_\delta \delta^{3\eps_1}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes'_\rho$.

[b0533]
Since $\CKT^{\operatorname{loc}}(\mathcal{P}')\lesssim m$, Conclusion (B), Item (iv) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. $(\mathcal{P}',Y')_{a\times b\times c}$ satisfies Conclusion (B), Item (iii) by construction. $(\tubes',Y')_\delta$ satisfies Conclusion (B), Item (i), provided $\eps_1$ is chosen sufficiently small depending on $\eps$.  Finally, since
\[
\#\big(\tubes'[T_\rho]_{Y'}(x)\big)\gtrapprox_\delta\delta^{3\eps_1} \#(\tubes[T_\rho])_Y(x)\quad\textrm{for every}\ T_\rho\in\tubes_\rho'\ \textrm{and every}\ x\in\bigcup_{T\in\tubes'[T_\rho]}Y'(T),
\]
and since (by hypothesis) $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to $\tubes_\rho$, we conclude that $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta\delta^{-\eta-3 \eps_1}$ relative to $\tubes_\rho'$. We will select $\eta$ and $\eps_1$ sufficiently small so that this quantity is $\leq\delta^{-\eps}$. This verifies Conclusion (B), Item (ii) \footnote{To be precise, we can only ensure that the error is $\leq\delta^{-\eps}$ provided $\delta>0$ is sufficiently small, depending on the implicit constant in the above $\gtrapprox$ notation. However if this fails then Conclusion (A) holds, provided we select $\kappa>0$ sufficiently small.}.

[b0534]
In summary, if \eqref{mSmall} holds, then Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. Henceforth we will suppose that \eqref{mSmall} fails, i.e.
\begin{equation}\label{mLarge}
m > \delta^{-\boldsymbol{\zeta}}.
\end{equation}

[b0535]
\medskip

[b0536]
\noindent{\bf Step 5.}
In Step 4, we fixed a choice of prism $Z\in\mathcal{Z}$. We will continue to fix this choice of $Z$, and in additional we will fix a choice of $W\in\mathcal{W}_Z$. As in Step 4, we can assume (by dyadic pigeonholing) that all relevant scales, multiplicities, etc.~are approximately the same (up to a factor of 2) for each $Z\in\mathcal{Z}$ and each $W\in\mathcal{W}_Z$).

[b0537]
In the arguments that follow, we will analyze the pairs $(\tilde\tubes'_Z[W],\tilde Y_5)_\rho$ constructed in Step 4. For notational convenience, we will refer to such a pair as $(\tilde\tubes,\tilde Y)_\rho$. Recall that this pair is $\gtrapprox_\delta \delta^{\eta}$ dense; the cardinality of $\tilde\tubes$ is given by \eqref{tubesInW}; and $m$ satisfies \eqref{mLarge}. In particular, we have
\begin{equation}\label{CFCTildeTubes}
\CFC(\tilde\tubes^W)\lessapprox_\delta 1.
\end{equation}

[b0538]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to the set $\tilde\tubes$. Denote the ``output'' scale of this Corollary by $\tau$ (in Corollary \ref{coveringTubesBroadCor}, this output scale is called $\rho$, but that variable is already in use). Abusing notation, we will continue to use $(\tilde\tubes,\tilde Y)_\rho$ to refer to the output of Corollary \ref{coveringTubesBroadCor}. Thus there is a set $\tubes_\tau$ that forms a balanced partitioning cover of $\tilde\tubes$, and $(\tilde\tubes,\tilde Y)_\rho$ is broad with error $\lessapprox_\delta 1$ relative to $\tubes_{\tau}$. Furthermore,
\begin{equation}\label{boundedOverlapSets}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes[T_\tau]}\tilde Y(\tilde T), \quad T_\tau\in\tubes_{\tau}\quad \textrm{are}\ \lesssim\tau^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
\end{equation}

[b0539]
We claim that
\begin{equation}\label{tauNotTooSmall}
\tau\geq \rho^{1-\boldsymbol{\omega}/8},
\end{equation}
or else Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds, and we are done. To verify this claim, note that if \eqref{tauNotTooSmall} failed, then the sets $\{\tilde Y(\tilde T)\colon \tilde T\in\tilde\tubes\}$ are $\lesssim \rho^{-\boldsymbol{\omega}/4}\tau^{-\boldsymbol{\beta}}\leq\delta^{-\boldsymbol{\omega}/2}$ overlapping; but this fact, combined with Item (b$'$) from Step 3, gives Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT}.

[b0540]
\medskip

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}

[b0542]
After pigeonholing, we may suppose that the sets in $\mathcal{V}_{T_\tau}$ have the same dimensions, and furthermore these dimensions are common across all $T_\tau\in\tubes_\tau$. Denote these dimensions $\theta\times\tau'\times 1$. Since $V\subset T_\tau$, we must have $\tau'\leq\tau$. We claim that this inequality is almost tight, in the sense that
\begin{equation}\label{tauPrimeSize}
\delta^{\eps_2/\boldsymbol{\beta}}\tau\lessapprox_\delta \tau' \leq\tau.
\end{equation}
To verify this claim, note that $(\tilde \tubes,\tilde Y)_\rho$ is broad with error $\lessapprox_\delta 1$ relative to the cover $\tubes_\tau$. Since  $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tilde\tubes[T_\tau], \tilde Y)_\rho$, by pigeonholing there is at least one point $x$ for which the tubes in $\tilde\tubes'_{Y'}(x)$ point in directions that are broad with error $\lessapprox_\delta \delta^{-\eps_2}$ inside a cap of radius $\tau$. This means that there are at least two tubes from this set that make an angle $\gtrapprox_\delta \delta^{\eps_2/\boldsymbol{\beta}}\tau$. On the other hand, by \eqref{disjointSetsV} we have that the pair of tubes described above must be contained in a common $\theta\times\tau'\times 1$ prism. This establishes \eqref{tauPrimeSize}.

[b0543]
Let $\tilde\tubes'$ be the union of the sets $\tilde\tubes'[T_\tau]$, as $T_\tau$ ranges over the elements of $\tubes_\tau$. Let $\tilde Y'$ be the associated shading on $\tilde\tubes'$ coming from the pairs $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$. Abusing notation, we will rename this pair $(\tilde\tubes,\tilde Y)_\rho$. At this point in the argument, this pair is $\gtrapprox_\delta \delta^{\eta+ \eps_2}\geq \delta^{2\eps_2}$ dense.

[b0544]
\medskip

[b0545]
\noindent{\bf Step 7.}
We first consider the case where the prisms $\mathcal{V}_{T_\tau}$ from Step 6 are almost tubes, in the sense that
\begin{equation}\label{thetaBig}
\theta\geq \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
If \eqref{thetaBig} is true, then each set $\tilde\tubes^V$ consists of prisms of dimensions $\frac{\rho}{\tau'}\times\frac{\rho}{\theta}\times 1$. The pair $(\tilde\tubes^V,\tilde Y^V)_{\rho/\tau'\times  \rho/\theta \times 1}$ is $\gtrapprox_\delta\delta^{2\eps_2}$ dense. Let us suppose for the moment that
\begin{equation}\label{rhoSmallDeltaSqrtEps2}
\rho\leq\delta^{\sqrt \eps_2}.
\end{equation}
If we select $\eps_2$ sufficiently small so that $\eps_2 \leq \frac{1}{2}\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}$, and hence $\frac{8\eps_2\boldsymbol{\beta}}{\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}-8\eps_2}\leq \frac{16\sqrt\eps_2}{\boldsymbol{\omega}}$, then by \eqref{tauNotTooSmall} and \eqref{tauPrimeSize}, we have $\delta^{2\eps_2}\geq \big(\frac{\rho}{\tau'}\big)^{\frac{32\sqrt{\eps_2}}{\boldsymbol{\omega}}}$.

[b0546]
Thus if $\eps_2$ is chosen sufficiently small compared to $\eps_3$ and $\boldsymbol{\omega}$, and if \eqref{rhoSmallDeltaSqrtEps2} is true, then we can apply the estimate $\cF(\boldsymbol{\sigma},\boldsymbol{\omega})$ (recall Definition \ref{defnF} and Remark \ref{discussionOfDRemark}, Situation 3) to estimate the volume of each (rescaled) set $(\tilde\tubes^V,\tilde Y^V)_{\rho/\tau'\times \rho/\theta \times 1}$, with $\eps_3$ in place of $\eps$ and $32\sqrt{\eps_2}/\boldsymbol{\omega}$ in place of $\eta$. This gives the estimate
\begin{equation}\label{volumeBoundTV}
\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y^V(\tilde T^V)\Big| \gtrsim \delta^{\eps_3}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} \tilde m^{-1} (\#\tilde\tubes[V])|\tilde T^V|\Big(\tilde m^{-3/2} \tilde \ell (\#\tilde\tubes[V])|\tilde T^V|^{1/2}\Big)^{-\boldsymbol{\sigma}},
\end{equation}
where we define
\begin{equation}\label{tildeMTildeLDefn}
\tilde m = \CKT(\tilde\tubes[V])\leq \CKT(\tilde\tubes) \leq  m\quad\textrm{and}\quad \tilde\ell = \FS(\tilde\tubes[V])\lesssim \delta^{-\eps_2}.
\end{equation}
(for the first inequality, we used \eqref{tubesInW}). On the other hand, if \eqref{rhoSmallDeltaSqrtEps2} is false, then \eqref{volumeBoundTV} follows from the fact that the LHS of \eqref{volumeBoundTV} is bounded below by the volume of a single shading $|\tilde Y^V(T^V)|$, and we can select a tube with volume
\begin{equation}\label{volumeOfASingleShading}
|\tilde Y^V(T^V)| \gtrapprox \delta^{2\eps_2}|T^V| = \delta^{2\eps_2}\frac{\rho^2}{\tau'\theta} \geq \delta^{2\eps_2}\rho^2\geq \delta^{3\eps_2}\geq\delta^{\eps_3} .
\end{equation}
Since $\sigma \in (0, 2/3]$, by Remark~\ref{rmk: RHSF} and Remark \ref{discussionOfDRemark}, Situation 3,
\begin{equation}\label{complicatedBdBy1}
\tilde m^{-1}(\#\tilde\tubes[V])|\tilde T^V|\Big(\tilde m^{-3/2} \tilde \ell (\#\tilde\tubes[V])|\tilde T^V|^{1/2}\Big)^{-\boldsymbol{\sigma}}
 \lesssim 1.
\end{equation}

[b0547]
Combining \eqref{volumeOfASingleShading} and \eqref{complicatedBdBy1} establishes \eqref{volumeBoundTV} in the case where \eqref{rhoSmallDeltaSqrtEps2} is false. We conclude that \eqref{volumeBoundTV} holds, independently of whether \eqref{rhoSmallDeltaSqrtEps2} is true or false.

[b0548]
Undoing the scaling $\phi_V$ and substituting the values of $\tilde m$ and $\tilde \ell$ from \eqref{tildeMTildeLDefn}, we have
\begin{equation}\label{boundForTildeTInsideV}
\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y(\tilde T)\Big|
\gtrsim \delta^{2\eps_3} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m^{-1}(\#\tilde\tubes[V])|\tilde T|\Big( m^{-3/2} (\#\tilde\tubes[V])\frac{|\tilde T|^{1/2}}{|V|^{1/2}}\Big)^{-\boldsymbol{\sigma}}.
\end{equation}

[b0549]
By \eqref{boundedOverlapSets}, \eqref{disjointSetsV} (recall that we have renamed $\tilde Y'$ as $\tilde Y$), and \eqref{boundForTildeTInsideV}, we have
\begin{equation}\label{volumeBdTildeTubes}
\begin{split}
\Big| \bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big|
&\gtrsim \tau^{\boldsymbol{\beta}}\sum_{T_\tau\in\tubes_\tau}\sum_{V\in\mathcal{V}_{T_\tau}}\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y(\tilde T)\Big|\\
& \gtrsim \delta^{2\eps_3+\boldsymbol{\beta}} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m^{-1}(\#\tilde\tubes)|\tilde T|\Big( m^{-3/2} (\#\tilde\tubes[V])\frac{|\tilde T|^{1/2}}{|V|^{1/2}}\Big)^{-\boldsymbol{\sigma}}.
\end{split}
\end{equation}
Next,  by \eqref{CFCTildeTubes} and using the fact that $(\tilde \tubes' [T_\tau], Y')_\rho$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tubes [T_\tau], \tilde Y)_\rho$,  we have that $\CFC(\tilde\tubes^W) \lessapprox_\delta \delta^{-2\eps_2}$.     By \eqref{tubesInW}, $ \#\tilde \tubes \gtrapprox_\delta \delta^{2\eps_2} \Big ( m \frac{|W|}{|\tilde T|} \Big)$.  Since
\[
\#\tilde\tubes[V]\leq \CFC (\tilde\tubes^W)\frac{|V|}{| W|}(\#\tilde\tubes)\lessapprox_\delta \delta^{-2\eps_2} \frac{|V|}{|W|}\Big( m \frac{| W|}{|\tilde T|}\Big),
\]
using
\eqref{mLarge}, \eqref{tauPrimeSize}, \eqref{thetaBig}, and \eqref{volumeBdTildeTubes} we conclude that
\begin{equation}\label{volumeBdTildeTubesMore}
\begin{split}
\Big| \bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big| & \gtrapprox_\delta \delta^{2\eps_3+\boldsymbol{\beta}-\boldsymbol{\zeta}\boldsymbol{\sigma}/2} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m^{-1}(m \frac{| W|}{|\tilde T|})|\tilde T|\Big( m^{-1} \big(m \frac{|V|}{|\tilde T|}\big)\frac{|\tilde T|^{1/2}}{|V|^{1/2}}\Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta \delta^{2\eps_3+\boldsymbol{\beta}-\boldsymbol{\zeta}\boldsymbol{\sigma}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |W|.
\end{split}
\end{equation}

[b0550]
\medskip

[b0551]
\noindent{\bf Step 8.}
Let us analyze \eqref{volumeBdTildeTubesMore}. First, the set on the LHS of \eqref{volumeBdTildeTubesMore} is contained in $W$, which is a prism of dimensions $s\times t\times 1$. Second, the quantities $\eps_3$ and $\boldsymbol{\beta}$ are chosen after $\boldsymbol{\zeta}$ and $\boldsymbol{\sigma}$, so we can select the former quantities to ensure that $\delta^{-2\eps_3+\boldsymbol{\beta}-\boldsymbol{\zeta}\boldsymbol{\sigma}/4}\geq \delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}$.

[b0552]
Thus by pigeonholing, we can select a ball $B$ of radius $\theta$ (recall that $\rho\leq \theta\leq s$) with the property that
\begin{equation}\label{bigBallIntersection}
\Big| B \cap \bigcup_{\tilde T\in\tilde\tubes}\tilde Y(T)\Big| \gtrapprox \delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B|.
\end{equation}

[b0553]
Recall that at the beginning of Step 4 we fixed a prism $Z\in\mathcal{Z}$. The set of $\rho$ tubes $\tilde \tubes$ are the images of prisms from $\mathcal{P}_3\langle Z\rangle$ under the linear map $\phi_Z$. Let $B^\dag = \phi_Z^{-1}(B)$, where $B$ is the ball described above. Then $B^\dag$ is an ellipsoid of dimensions $\theta \frac{a}{\rho}\times \theta  c\times \theta  c$. By \eqref{bigBallIntersection}, we have
\begin{equation}\label{bigBDagBallEstimate}
\Big| B^\dag \cap \bigcup_{P \in \mathcal{P}_1}Y_1(P)\Big| \gtrapprox \delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}\Big(\frac{\rho}{\theta }\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B^\dag|.
\end{equation}
Let $1\leq i\leq \eps_1^{-1}$ be the index so that $\delta^{i\eps_1}\leq \theta  \frac{a}{\rho}<\delta^{(i-1)\eps_1}$. Such an index exists since $\theta \in [\rho,1]$ and $\delta\leq \frac{a}{\rho}  = \frac{ac}{b}\leq c \leq 1$.   Recall that we defined $\tau_i = \delta^{i\eps_1}$,  so $ \theta  a /\rho \leq \tau_i \delta^{-\eps_1}$ implies  $\rho/\theta \geq  \delta^{\eps_1}  a /\tau_i\geq \delta^{1+\eps_1}/\tau_i $.   Then there exists a ball $B_{\tau_i}$ of radius $\tau_i$,  so that
\begin{equation}\label{lambdaILowerBd}
\lambda_i  \geq \Big|B_{\tau_i}\cap\bigcup_{T\in\tubes_1} Y_1(T)\Big| |B_{\tau_i}|^{-1}
\geq \delta^{3\eps_1-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}}
\geq\delta^{4\eps_1-\boldsymbol{\zeta}\boldsymbol{\sigma}/5} \Big(\frac{\delta}{\tau_i}\Big)^{\boldsymbol{\omega}}\frac{|T|^{\boldsymbol{\sigma}/2}}{|T_{\tau_i}|^{\boldsymbol{\sigma}/2}}.
\end{equation}
Combining \eqref{tubesVolumeBdDensity} and \eqref{lambdaILowerBd}, we conclude that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds, provided we select $\eps_1 \leq  \frac{1}{100}\boldsymbol{\zeta}\boldsymbol{\sigma}$ and select $\alpha$ sufficiently small.

[b0554]
This concludes our analysis of the case where \eqref{thetaBig} holds (the analysis of this case began at the start of Step 7). Henceforth we shall suppose that \eqref{thetaBig} fails.

[b0555]
\medskip

[b0556]
\noindent{\bf Step 9.}
We shall now return to the start of Step 7, except, instead of assuming \eqref{thetaBig}, we will instead suppose that
\begin{equation}\label{thetaSmall}
\theta< \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
Informally, \eqref{thetaSmall} says that the prisms $V\in\mathcal{V}_{T_\tau}$ are flat.

[b0557]
Recall that in Steps 4 and 5, we fixed a prism $Z\in\mathcal{Z}$ and a prism $W\in\mathcal{W}_Z$.  In this step, we will fix a $\tau$ tube $T_{\tau}\in \tubes_{\tau}$ and a $\theta\times\tau'\times 1$ prism $V\in\mathcal{V}_{T_{\tau}}$. Define $\tubes^\dag = \tilde\tubes[V]$ and let $Y^\dag$ be the restriction of $\tilde Y$ to $\tubes^\dag$. Thus $(\tubes^\dag,Y^\dag)_{\rho}$ is a set of $\rho$ tubes contained in $V$, and
\begin{equation}\label{goodFSConstant}
\FS( (\tubes^\dag)^V)\lessapprox_\delta \delta^{-\eps_2}.
\end{equation}
After pigeonholing, we may suppose that $(\tubes^\dag,Y^\dag)_{\rho}$ is $\gtrapprox_\delta\delta^{2\eps_2}$ dense.
For each ``stem'' $T^\dag_0 \in \tubes^\dag$, define the ``hairbrush''
\[
\mathcal{H}(T^\dag_0)=\{T^\dag\in\tubes^\dag\colon Y^\dag(T_0^{\dag} )\cap Y^\dag(T^{\dag})\neq\emptyset\}.
\]
We claim that for each tube $T^\dag_0\in\tubes^\dag$, the set
\begin{equation}\label{shadingOfX}
N_{(\tau'/\theta)\rho }(T^\dag_0) \cap \bigcup_{T^{\dag} \in\mathcal{H}(T^\dag_0)}Y^\dag(T^\dag)
\end{equation}
is contained in a rectangular prism of dimensions comparable to $\rho\times (\tau' /\theta)\rho \times 1$; we will call this rectangular prism $X=X(T^{\dag}_0)$. This claim follows from straightforward geometric considerations --- See Figure \ref{boxControllsHairbrushFigure}. Define $Y(X)$ to be the set \eqref{shadingOfX}, so $Y(X)\subset X$.

[b0558]
\begin{figure}[h!]
\centering
\begin{overpic}[scale=0.5]{box_controlls_hairbrush}
 \put (3,72) {$X(T^{\dag}_0)$}
 \put (12,54) {$T^{\dag}_0$}
 \put (73,53) {$V$}
\end{overpic}
\caption{All tubes (red) in this figure intersect the stem tube $T^\dag_0$ (black). Since each tube is contained in the $\theta\times\tau'\times 1$ prism $V$, each tube makes angle $\lesssim \theta/\tau'$ with the plane $\Pi(V)$. Since each red tube intersect $T^\dag_0$, the union of these tubes, intersected with the $(\tau'/\theta)\rho$ neighbourhood of $T^\dag_0$, are contained in the prism $X=X(T^{\dag}_0)$ (green) of dimensions $\frac{\theta}{\tau'}\cdot (\frac{\tau'}{\theta})\rho \times   (\frac{\tau'}{\theta})\rho \times 1=\rho\times  (\frac{\tau'}{\theta})\rho \times 1$.
}
\label{boxControllsHairbrushFigure}
\end{figure}

[b0559]
Next, we claim that if $\eps_2$ is chosen sufficiently small compared to $\eps_3$, then for a $\gtrapprox_\delta 1$ fraction of the tubes $T^\dag_0\in \tubes^{\dag}$ we have
\begin{equation}\label{YXBigShading}
| Y(X)| \gtrapprox_\delta \delta^{\eps_3}|X|,\quad \textrm{where}\ X = X(T^\dag_0).
\end{equation}
The estimate \eqref{YXBigShading} says that the shading $Y(X)$ is $\gtrapprox_\delta \delta^{\eps_3}$ dense. This is a standard Cordoba-type $L^2$ argument. In brief, let $Y^\ddag(T^\dag)\subset Y^\dag(T^\dag),\  T^\dag\in\tubes^\dag$ be a regular shading, in the sense of Definition \ref{regularShading}, with $|Y^\ddag(T^\dag)|\geq \frac{1}{2}|Y^\dag(T^\dag)|$. By pigeonholing, a $\gtrapprox_\delta 1$ fraction of the tubes $T^\dag_0\in \tubes^{\dag}$ satisfy
\begin{equation}\label{stillHighMult}
|\{x\in Y^\dag(T^\dag_0)\colon \# \tubes^\dag_{Y^\ddag}(x) \geq \frac{1}{4} \#\tubes^\dag_{Y^\dag}(x)\}| \gtrapprox_\delta\delta^{2\eps_1}|T^\dag_0|.
\end{equation}
For each point $x$ in the set on the LHS of \eqref{stillHighMult}, we can select a tube $T^\dag\in\tubes^\dag$ with $x\in Y^{\ddag}(T)$ and $\angle(\dir(T^\dag_0),\dir(T^\dag))\gtrapprox_\delta \tau$ (recall that in Step 5, we refined our pair $(\tilde\tubes,\tilde Y)_\rho$ to be broad with error $\lessapprox_\delta 1$ relative to $\tubes_\tau$). We now choose a $\delta/\tau$-separated set of points from the LHS of \eqref{stillHighMult}, and consider the corresponding tubes $\{T^\dag\}$. Since each shading $Y^{\ddag}(T^\dag)$ is regular, we have  that the sum of the volumes of these shadings, restricted to $X$, has volume $\gtrapprox_\delta \delta^{2\eps_1}|X|$:
\[
\sum_{\{T^{\dag}\} } |Y^{\ddag}(T^{\dag})\cap X| \gtrapprox_\delta \delta^{2\eps_1}|X|.
\]
Finally, we use a Cordoba-style $L^2$ argument to show that the corresponding shadings $\{Y^{\ddag}(T)\}$ are almost disjoint inside $X$; this gives \eqref{YXBigShading}.

[b0560]
Abusing notation, we will refine $\tubes^{\dag}$ so that each $T^\dag\in\tubes^\dag$ satisfies \eqref{YXBigShading}. By dyadic pigeonholing and replacing $\tubes^\dag$ by a $\approx_\delta 1$ refinement (abusing notation, we will continue to refer to this set as $\tubes^\dag$), we can select a number $M$ and a set $\mathcal{X}$ of essentially distinct $\rho\times\frac{\tau' \rho}{\theta}\times 1$ prisms of cardinality $\#\mathcal{X}=M^{-1}(\#\tubes^\dag)$, so that
\begin{itemize}
	\item[(a)] For each $X\in\mathcal{X}$, there are $\sim M$ tubes $T^\dag\in\tubes^\dag$ with $T^\dag\subset X$ and $X(T^\dag)$ comparable to $X$. Denote this latter set by $\tubes^\dag_X$.
	\item[(b)] Each set $\tubes^\dag[X],\ X\in\mathcal{X}$ has the same cardinality (up to a factor of 2).
\end{itemize}
Note that $\tubes^\dag_X\subset\tubes^\dag[X]$, but the two sets need not be equal; it could be the case that $\#\tubes^\dag[X]$ is much larger than $\#\mathcal{X}$. In particular, $\tubes^\dag = \bigsqcup_{X\in\mathcal{X}}\tubes^\dag_X$, but $\mathcal{X}$ might not be a partitioning cover of $\tubes^\dag$. For example, there could exist a tube in $\mathbb{T}^{\dag}[X]$ that is contained in a different prism $V'$; such a tube will be also be contained in the set $\mathbb{T}^{\dag}_{X'},$ where $X'$ a prism with orientation compatible with $V'$ (recall Figure \ref{boxControllsHairbrushFigure}). In particular, it is possible that $X$ and $X'$ intersect transversely.

[b0561]
\medskip

[b0562]
\noindent{\bf Step 10.}
In Step 9 we fixed a choice of $\tau$ tube $T_{\tau}\in \tubes_{\tau}$ and a $\theta\times\tau'\times 1$ prism $V\in\mathcal{V}_{T_{\tau}}$. We then constructed a pair $(\mathcal{X},Y)_{\rho\times\frac{\tau'}{\theta}\rho\times 1}$. The set $\mathcal{X}$ depended on the choice of prism $V\in\mathcal{V}_{T_{\tau}}$; we will highlight this dependence by writing $\mathcal{X}_V$. In this step we will analyze the interaction between different collections $\mathcal{X}_V$.

[b0563]
Define $\mathcal{V} = \bigcup_{T_\tau\in\tubes_\tau}\mathcal{V}_{T_\tau}$. Note that $\mathcal{V}$ is a set of $\theta\times\tau'\times 1$ prisms contained in $W$ (the set $W$ was fixed at Step 5). The quantity $M$ from Step 9 depends on the choice of $V$, but after pigeonholing and refining $\mathcal{V}$ we may suppose that this number is the same (up to a factor of 2) for every $V\in\mathcal{V}$.

[b0564]
We will first  consider the case where
\begin{equation}\label{notTooMuchOverlap}
\# \mathbb{T}^{\dag}_X \sim M \leq \delta^{-\boldsymbol{\zeta}/100}\frac{|X|}{|T^\dag|}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds.

[b0565]
Recall from Figure \ref{boxControllsHairbrushFigure} that the prisms $X\in\mathcal{X}_V$ and $V$ have compatible orientations, in the sense that $X^V$ is a prism of dimensions comparable to $\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1$. Thus we will refer to the set $(\mathcal{X}_V^V,Y^V)_{\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1})$ as $(\tubes_{\frac{\rho}{\theta},V},Y_V)_{\frac{\rho}{\theta}}$.

[b0566]
We claim that
\begin{equation}\label{minOverlappingVs}
		\textrm{the sets}\ \Big\{\ \bigcup_{ X\in \mathcal{X}_V} Y(  X),\ V\in\mathcal{V}\Big\}\quad\textrm{are}\ \leq\delta^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
	\end{equation}
This claim follows from combining \eqref{boundedOverlapSets} and \eqref{disjointSetsV} (and noting that $\tau^{-\boldsymbol{\beta}}\leq \delta^{-\boldsymbol{\beta}}$).

[b0567]
Observe that for each $V\in\mathcal{V}$, we have
\begin{equation}\label{computeEllRhoTHeta}
\FS(\tubes_{\frac{\rho}{\theta},V})\lessapprox_\delta \delta^{-2\eps_2}.
\end{equation}
This is because $\FS(\tilde\tubes^V)\lessapprox_\delta \delta^{-2\eps_2}$ (recall that $\mathcal{V}$ factors $\tilde\tubes$ from below with small error with respect to the Frostman Slab Wolff Axioms), and by Item (b) from Step 9, each $X\in\mathcal{X}_V$ contains the same number (up to a factor of 2) of  tubes from $\tilde\tubes[V]$. This means that $\FS(\mathcal{X}_V^V)\lessapprox_\delta \delta^{-2\eps_2}$, which is precisely \eqref{computeEllRhoTHeta}.

[b0568]
Define
\begin{equation}\label{defnMRhoTheta}
m_{\frac{\rho}{\theta}}=m M^{-1}\frac{|X|}{|\tilde T|},
\end{equation}
where $m$ is as defined in \eqref{tubesInW}, and $|X| = \rho\times\frac{\tau'}{\theta}\rho\times 1 = \frac{\tau'}{\theta}\rho^2$ is the volume of a prism from $\mathcal{X}_V$. We have
\begin{equation}\label{computeMRhoTHeta}
\CKT(\tubes_{\frac{\rho}{\theta},V})\lessapprox_\delta m M^{-1}\frac{|X|}{|\tilde T|}\leq m_{\frac{\rho}{\theta}}.
\end{equation}

[b0569]
Finally, we compute
\begin{equation}\label{boundSumTubesInV}
\sum_{V\in\mathcal{V}} (\#\tubes_{\frac{\rho}{\theta},V})\gtrapprox_\delta M^{-1} \#\tilde\tubes[W] \gtrapprox mM^{-1}\frac{|W|}{|\tilde T|},
\end{equation}
where $W$ is the prism fixed at Step 5, and the final inequality used \eqref{tubesInW}.

[b0570]
Fix a choice of $V\in\mathcal{V}$. Applying the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ to $(\tubes_{\frac{\rho}{\theta},V},Y_V)_{\rho/\theta}$ with $\eps_4$ in place of $\eps$ and using \eqref{computeEllRhoTHeta}, we have
\begin{equation}
\begin{split}
\Big| \bigcup_{T_{\frac{\rho}{\theta}}\in\tubes_{\frac{\rho}{\theta},V}}Y_V(T_{\frac{\rho}{\theta}})\Big|
&\gtrapprox_\delta \delta^{\eps_4+2\eps_2}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m_{\frac{\rho}{\theta}}^{-1}(\#\tubes_{\frac{\rho}{\theta},V})|T_{\frac{\rho}{\theta}}|
\Big(m_{\frac{\rho}{\theta}}^{-3/2} (\#\tubes_{\frac{\rho}{\theta},V})|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}.
\end{split}
\end{equation}
In the above inequality, we used \eqref{computeMRhoTHeta} plus the fact that $\boldsymbol{\sigma}\leq 2/3$ (the latter inequality allows us to replace  $\CKT(\tubes_{\frac{\rho}{\theta},V})$ with the potentially larger quantity $m_{\frac{\rho}{\theta}}$). Undoing the scaling $\phi_V$ and using \eqref{minOverlappingVs}, we conclude that
\begin{equation}\label{boundInsideWZ}
\begin{split}
\Big|\bigcup_{\tilde T\in\tilde\tubes}Y(\tilde T)\Big| &\geq \Big|\bigcup_{V\in\mathcal{V}}\bigcup_{X\in\mathcal{X}_V}Y(X)\Big|\\
&\geq\delta^{\boldsymbol{\beta}}\sum_{V\in\mathcal{V}}\Big|\bigcup_{X\in\mathcal{X}_V}Y(X)\Big|\\
&\geq  \delta^{\boldsymbol{\beta}} \frac{|X|}{|T_{\frac{\rho}{\theta}}|}\sum_{V\in\mathcal{V}}\Big| \bigcup_{T_{\frac{\rho}{\theta}}\in\tubes_{\frac{\rho}{\theta},V}}Y_V(T_{\frac{\rho}{\theta}})\Big|\\
&\gtrapprox_\delta  \delta^{\boldsymbol{\beta}} \frac{|X|}{|T_{\frac{\rho}{\theta}}|} \cdot
\delta^{\eps_4+2\eps_2}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m_{\frac{\rho}{\theta}}^{-1}\Big(\sum_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\Big)|T_{\frac{\rho}{\theta}}|
\Big(m_{\frac{\rho}{\theta}}^{-3/2} \big(\sup_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta  \delta^{\boldsymbol{\beta}+2\eps_4} \frac{|X|}{|T_{\frac{\rho}{\theta}}|} \cdot
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m_{\frac{\rho}{\theta}}^{-1}\Big(mM^{-1}\frac{|W|}{|\tilde T|}\Big)|T_{\frac{\rho}{\theta}}|
\Big(m_{\frac{\rho}{\theta}}^{-3/2} \big(\sup_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}},
\end{split}
\end{equation}
where the final inequality used \eqref{boundSumTubesInV}. Substituting \eqref{defnMRhoTheta} and simplifying, we obtain
\begin{equation}\label{reduceLHSboundInsideWZ}
\begin{split}
\textrm{LHS}\ \eqref{boundInsideWZ} &\gtrapprox_\delta \delta^{\boldsymbol{\beta}+2\eps_4} \frac{|X|}{|T_{\frac{\rho}{\theta}}|} \cdot
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} \Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{-1}\Big(mM^{-1}\frac{|W|}{|\tilde T|}\Big)|T_{\frac{\rho}{\theta}}|\\
&\qquad\qquad\qquad\qquad\cdot \Big(\Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{-3/2} \big(\sup_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta \delta^{\boldsymbol{\beta}+2\eps_4}
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} |W|  \Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{\boldsymbol{\sigma}/2}     \Big(\Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{-1} \big(M^{-1}(\sup_{V\in \mathcal{V}} \#\tilde\tubes[V])\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4 }
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} |W|\Big(m^{-1} \frac{|\tilde T|}{|X|} \big(\#\tilde\tubes[V]\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}},
\end{split}
\end{equation}
where the second inequality used the fact that $\#\tubes_{\frac{\rho}{\theta},V}\sim M^{-1}(\#\tilde\tubes[V])$  for each $V\in\mathcal{V}=\mathcal{V}$, and the third inequality used \eqref{mLarge}, \eqref{notTooMuchOverlap}, $|T^{\dag}|=|\tilde{T}|$, and the fact that $\boldsymbol{\beta}$ and $\eps_4$ are small compared to $\boldsymbol{\sigma}\boldsymbol{\zeta}$.

[b0571]
Observe that the set on the LHS of \eqref{reduceLHSboundInsideWZ} is contained in $|W|$, while the RHS involves the term $|W|$. Thus \eqref{reduceLHSboundInsideWZ} gives a lower bound for the density of $\bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)$ inside $W$. This bound contains the term $\delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4 }$ --- this quantity is much larger than 1, and this will eventually allow us to conclude that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds.

[b0572]
Let us analyze the final term in brackets $(\cdots)^{-\boldsymbol{\sigma}}$. We have
\begin{equation}\label{reduceInsideBrackets}
\begin{split}
m^{-1} \frac{|\tilde T|}{|X|} \big(\#\tilde\tubes[V]\big)|T_{\frac{\rho}{\theta}}|^{1/2}
&\leq m^{-1} \frac{|\tilde T|}{|X|} \Big(\CFC(\tilde\tubes^W)\frac{|V|}{|W|}(\#\tilde \tubes[W])\Big)|T_{\frac{\rho}{\theta}}|^{1/2}\\
&\lessapprox_\delta  m^{-1} \frac{|\tilde T|}{|X|} \Big(\frac{|V|}{|W|}(m\frac{|W|}{|\tilde T|})\Big)|T_{\frac{\rho}{\theta}}|^{1/2}\\
&= \frac{|V|}{|X|}|T_{\frac{\rho}{\theta}}|^{1/2}\\
& = \frac{\theta}{\rho},
\end{split}
\end{equation}
where the second inequality used \eqref{CFCTildeTubes} and \eqref{tubesInW}.

[b0573]
Combining \eqref{reduceLHSboundInsideWZ} and \eqref{reduceInsideBrackets}, we conclude that
\begin{equation}\label{tildeTubesLargeVolume}
\Big|\bigcup_{\tilde T\in\tilde\tubes}Y(\tilde T)\Big| \gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |W|.
\end{equation}

[b0574]
\medskip

[b0575]
\noindent{\bf Step 11.}
We can now argue similarly to our reasoning in Step 8. The set on the LHS of \eqref{tildeTubesLargeVolume} is contained in $W$, which is a prism of dimensions $s\times t\times 1$, with $\delta\leq \rho\leq\theta\leq s\leq 1$. Thus there exists a ball $B_\theta$ of radius $\theta$ so that
\begin{equation*}
\Big|B_\theta  \cap \bigcup_{\tilde T\in\tilde\tubes}Y(\tilde T)\Big|\gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B_\theta|.
\end{equation*}
Recall that at the beginning of Step 4 we fixed a prism $Z\in\mathcal{Z}$. The set of $\rho$ tubes $\tilde \tubes$ are the images of prisms from $\mathcal{P}_3\langle Z\rangle$ under the linear map $\phi_Z$. Let $B^\dag = \phi_Z^{-1}(B_\theta)$; $B^\dag$ is an ellipsoid of dimensions $\theta \frac{a}{\rho}\times \theta c\times\theta c$, which satisfies
\[
\Big|B^\dag \cap \bigcup_{T_1\in\tubes_1}Y_1(T)\Big| \gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B^\dag|.
\]
This is the analogue of \eqref{bigBDagBallEstimate}. An identical argument (in particular, note that
$a\in [\delta, 1]$) shows that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds, provided we select $\alpha<\boldsymbol{\sigma}\boldsymbol{\zeta}/10$. This concludes our analysis of the case where \eqref{notTooMuchOverlap} holds.

[b0576]
\medskip

[b0577]
\noindent{\bf Step 12}.
We shall now return to the start of Step 10, except, instead of assuming \eqref{notTooMuchOverlap}, we will instead suppose that
\begin{equation}\label{TooMuchOverlap}
M > \delta^{-\boldsymbol{\zeta}/100}\frac{|X|}{|\tilde T|}.
\end{equation}
We summarize the situation thus far:
\begin{itemize}
	\item We have fixed a choice of $Z\in\mathcal{Z}$ (these are prisms of dimensions $\frac{a}{\rho}\times c\times c$) and $W\in\mathcal{W}_Z$.
	\item We have a set $\tilde\tubes$ of $\rho$ tubes contained in $W$.
	\item We have a set $\mathcal{V}$ of $\theta\times\tau'\times 1$ prisms contained in $W$.
	\item For each $V\in\mathcal{V}$, we have a set $\mathcal{X}_V$ of $\rho\times\frac{\tau'}{\theta}\rho\times 1$ prisms, and a partition $\tilde\tubes[V]=\bigsqcup_{X\in\mathcal{X}_V}(\tilde\tubes[V])_X$.
	\item Each set $(\tilde\tubes[V])_X$ has cardinality roughly $M$, where $M$ satisfies \eqref{TooMuchOverlap}.
	\item We have a shading $\tilde Y$ on $\tilde \tubes$ so that $(\tilde \tubes, \tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense.
\end{itemize}

[b0578]
Let $\mathcal{X} = \bigcup_{V\in\mathcal{V}}\mathcal{X}_V$ (this is a slight abuse of notation, since in Step 9 we defined $\mathcal{X}$ to be a set of the form $\mathcal{X}_V$, where the prism $V$ was fixed in advance). To simplify notation, define $\tilde\tubes_X = (\tilde\tubes[V])_X$, where $V$ is the (unique) prism for which $X\in\mathcal{X}_V$. Since $(\tilde\tubes, \tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense, after a harmless refinement of $\mathcal{X}$ we may suppose that each pair $(\tilde\tubes_X,\tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense, where $\tilde Y$ is the restriction of the shading on $\tilde\tubes$ to the set $\tilde\tubes_X$.

[b0579]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to each pair $(\tilde\tubes_X,\tilde Y)_\rho$, for each $X\in\mathcal{X}$. This yields a scale $\tilde\rho$ and a $\gtrapprox_\delta 1$ refinement $(\tilde\tubes_X',\tilde Y')_\rho$ that is broad with error $\lessapprox_\delta 1$ with regard to a balanced partitioning cover of $\tilde\rho$ tubes.

[b0580]
After dyadic pigeonholing and refining the set $\mathcal{X}$, we can suppose that the scale $\tilde\rho$ from Corollary \ref{coveringTubesBroadCor} is the same for each prism $X$. We claim that
\begin{equation}\label{tildeRhoBig}
\tilde\rho\gtrapprox_\delta \delta^{-\boldsymbol{\zeta}/200}\rho.
\end{equation}
To verify this claim, observe that for each $X\in\mathcal{X}$, the sets $\{\tilde Y'(\tilde T)\colon \tilde T\in\tilde\tubes_X'\}$ are $\lessapprox_\delta (\tau'/\tilde\rho)^{\boldsymbol{\beta}}(\tilde\rho/\rho)$ overlapping. This is because the tubes from $\tilde\tubes'_X$ whose shadings pass through a common point $x$ must point in directions confined to a $\rho\times \tau'$ region in the unit sphere $S^2\subset \RR^3$ (we identify $S^2$ with the set of directions of tubes in $\RR^3$). Since these tubes are essentially distinct and pass through a common point, they must point in $\rho$ separated directions. Thus at most $\rho/\tilde\rho$ tubes can point in directions confined to a $\rho\times \tilde\rho$ region in $S^2$ (this corresponds to those $\rho$ tubes contained in a single $\tilde\rho$ tube), and at most $(\tau'/\tilde\rho)^{\boldsymbol{\beta}}$ distinct $\tilde\rho$ tubes can contribute to the count. This implies that
\[
\Big|\bigcup_{\tilde T\in\tilde\tubes'_X}\tilde Y'(\tilde T)\Big|
\gtrapprox_\delta
\Big(\frac{\tilde\rho}{\tau'}\Big)^{\boldsymbol{\beta}}\Big(\frac{\rho}{\tilde\rho}\Big)\sum_{\tilde T\in\tilde\tubes'_X}|\tilde Y'(\tilde T)|
\geq \delta^{-\boldsymbol{\zeta}/200}\Big(\frac{\rho}{\tilde\rho}\Big)|X|,
\]
where the second inequality used \eqref{TooMuchOverlap} and $\boldsymbol{\beta}< \boldsymbol{\zeta}/200$. Since the set on the LHS is contained in $X$, we obtain \eqref{tildeRhoBig}, as claimed.

[b0581]
Next, for each prism $X\in\mathcal{X}$ there exists a set $\{U\}$ of essentially distinct $\rho\times\tilde\rho\times 1$ prisms, each of which are contained in $X$, so that these sets form a partitioning cover of $\tilde\tubes_X'$, and for each such $U$, the pair $(\tilde\tubes_X'[U],\tilde Y')_{\rho}$ is broad with error $\lessapprox_\delta 1$ relative to the cap of diameter $\tilde\rho$ centered at the point $\dir(U)$. See Figure \ref{breakXIntoUFig}.

[b0582]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.5]{breakXIntroU}
 \put (35,3) {$\delta^{-\frac{\zeta}{20}}\rho$}
 \put (55,10) {$\tilde\rho$}
 \put (73,12) {$\rho$}
 \put (47,96) {$\rho$}
 \put (81,53) {$1$}
\end{overpic}
\caption{We find a set of $\rho\times\tilde\rho\times 1$ prisms (blue) inside $X$ (black prism), which forms a partitioning cover of  $\tilde\tubes_X'$
 (red lines). A typical pair of tubes from  $\tilde\tubes_X'$ inside a common (blue) $\rho\times\tilde\rho\times 1$ prism intersect at angle roughly $\tilde\rho$.}
\label{breakXIntoUFig}
\end{figure}

[b0583]
For each such prism $U$, define
\[
Y(U) = \bigcup_{\tilde T\in\tilde\tubes_X'[U]}\tilde Y'(\tilde T).
\]
Then a Cordoba-style $L^2$ argument shows that for each prism $U$ for which $(\tilde\tubes_X'[U],\tilde Y')_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense (here $\tilde Y'$ denotes the restriction of the shading on $\tilde\tubes_X'$ to $\tilde\tubes_X'[U]$), we have $|Y(U)|\gtrapprox_\delta \delta^{8\eps_2}|U|$. Let $\mathcal{U}$ denote the set of all prisms $U$ for which this holds, as $X$ ranges over the elements of $\mathcal{X}$. Note, however, that the prisms in $\mathcal{U}$ need not be essentially distinct.

[b0584]
\medskip

[b0585]
\noindent{\bf Step 13}.
Our task in this step is to unwind the various transformations and rescalings from the previous step, and to understand what the prisms $U$ (and their associated shadings $Y(U)$) correspond to in the original space in which the tubes $\tubes$ and prisms $\mathcal{P}$ reside.

[b0586]
In Step 12, we fixed a choice of $Z\in\mathcal{Z}$ and $W\in\mathcal{W}_Z$.  Recall that $\tilde \tubes$ comes from $(\mathcal{P}_5\langle Z \rangle )^Z$, and is a set of $\rho \times \rho \times 1$-tubes. We obtained a set $\mathcal{U}=\mathcal{U}_{W,Z}$ of $\rho\times\tilde{\rho}\times 1$ prisms (this $\mathcal{U}$ is different from the set $\mathcal{U}$ in Step 3, the latter $\mathcal{U}$ was defined to introduce $\mathcal{Z}$ and only appeared within Step 3),  and a shading $Y(U)$ on these prisms. These prisms are contained inside $W$. Undoing the linear transformation $\phi_Z$, we have a set $\phi_Z^{-1}(\mathcal{U}_{W,Z})$ of prisms.  After pigeonholing, we may assume that these prisms are of dimensions $\tilde a\times \tilde b\times c$, for some $\tilde a\geq a$ and $\tilde b\geq b$. Since the linear transformation $\phi_Z$ distorts volume by a factor of  $(a/\rho) c^2$, we have that  $(\tilde a \tilde b) = a c \tilde{\rho}$. The dimensions $\tilde a, \tilde b$ depend on the choice of $W$ and $Z$, but after pigeonholing, we may suppose that these values are the same (up to a factor of 2) for all $Z\in\mathcal{Z}$ and all $W\in\mathcal{W}_Z$. We claim (provided $\eps_2$ is chosen sufficiently small compared to $\eps_3$)  that either
\begin{equation}\label{aPrimeSmall}
\tilde a\leq \delta^{-\eps_3}a,
\end{equation}
or else Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds (provided $\alpha$ is chosen sufficiently small, depending on $\eps_3$). The argument is identical to the argument in Step 1 of Lemma \ref{squareGrainsGetLonger}; we refer the reader there for details.

[b0587]
Henceforth we shall assume that \eqref{aPrimeSmall} holds. Abusing notation, we will re-define $\tilde\rho = \tilde b/c$; this re-definition might decrease the value of $\tilde\rho$ by as much as $\delta^{\eps_3}$, and \eqref{tildeRhoBig} might be weakened to $\tilde\rho\geq \delta^{-\boldsymbol{\zeta}/400}\rho$. With this re-definition of $\tilde\rho$, we clearly have $\tilde b=\tilde\rho c$.

[b0588]
Let
\[
\mathcal{Q} = \bigcup_{Z\in\mathcal{Z}}\bigcup_{W\in\mathcal{W}_Z}\phi_Z^{-1}(\mathcal{U}_{Z,W}).
\]
For each $Q\in\mathcal{Q}$ of the form $Q =\phi_Z^{-1}(U)$, define the shading $Y(Q)=\phi_Z^{-1}(Y(U))$  and define the set $\mathcal{P}_Q\subset \mathcal{P}[Q]$ as $\phi_Z^{-1} (\tilde\tubes_X'[U])$, where $X$ is the $\rho \times \frac{\tau'}{\theta}\rho \times 1$-prism associated to $U$ (see Step 12). Summarizing our conclusions thus far, we have the following.
\begin{itemize}
	\item Each $Q\in\mathcal{Q}$ is a prism of dimensions $\tilde a\times \tilde b\times c$, with $\tilde b =\tilde\rho c$.
	\item For each $Q\in\mathcal{Q}$, there is a set $\mathcal{P}_Q\subset\mathcal{P}[Q]$. Define $\mathcal{P}'=\bigcup_{Q\in\mathcal{Q}}\mathcal{P}_Q$. There is a shading $Y'(P)\subset Y(P)$, so that $(\mathcal{P}',Y')_{a\times b\times c}$ is a $\gtrapprox_\delta \delta^{2\eps_2}$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$.
	\item Each $Q\in\mathcal{Q}$ has a shading $Y(Q)$ given by
	\[
		Y(Q) = \bigcup_{P\in\mathcal{P}_Q}Y'(P).
	\]
	We have $|Y(Q)|\gtrapprox_\delta\delta^{8\eps_2}|Q|$ for each $Q\in\mathcal{Q}$.
	\item For each $Q\in\mathcal{Q}$ and each $x\in Y(Q)$, the prisms $P\in \mathcal{P}_Q$ with $x\in Y'(P)$ point in directions that are broad with error $\lessapprox_\delta 1$ inside a cap of radius $\tilde b/c$ centered at $\operatorname{dir}(Q)$ (these correspond to the tubes $\tilde\tubes'_X[U]$ and their associated shading, which are broad with error $\lessapprox_\delta 1$ inside the $\rho\times\tilde\rho\times 1$ prism $U$).
	\item The refinement of $(\tubes,Y)_\delta$ induced by the refinement $(\mathcal{P}',Y')_{a\times b\times c}$ of $(\mathcal{P},Y)_{a\times b\times c}$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense. If we denote this refinement by $(\tubes',Y')_\delta$, then (by the definition of being an induced refinement) we have
	\[
		\bigcup_{T\in\tubes'}Y'(T)= \bigcup_{Q\in\mathcal{Q}}Y(Q).
	\]
\end{itemize}

[b0589]
The pair $(\mathcal{Q},Y)_{\tilde a\times \tilde b\times c}$ has some of the desired properties from Conclusion (C) of Lemma \ref{WiderGrainsSmallCKT}. Observe that for each $Q\in\mathcal{Q},$ $\dir(Q)$ is defined up to uncertainty $\tilde\rho$. Thus after a refinement of $\mathcal{Q}$ and $\tubes'$, we can find a set of $\tilde\rho$ tubes $\tubes_{\tilde\rho}$ and a partition $\mathcal{Q}=\bigsqcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\mathcal{Q}_{T_{\tilde\rho}}$, so that each $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ is contained in $T_{\tilde\rho}$ and satisfies $\angle(\dir(Q),\dir(T_{\tilde\rho}))\leq\tilde\rho$.

[b0590]
Fix a prism $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ and a point $x\in Y(Q)$. The set of prisms $P\in\mathcal{P}_Q$ with $x\in Y'(P)$ point in directions that satisfy $\angle(\dir(P),\dir(Q))\leq\tilde\rho$, and this set of directions is $\rho$-separated and broad with error $\lessapprox_\delta 1$ at scales $\geq\rho$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$. For each such $P$ (contained in a $\rho$ tube $T_{\rho}$), the set of tubes $T\in\tubes[T_\rho]$ with $x\in Y'(T)$ are broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ at scales $\geq\delta$, inside a cap of diameter $\rho$ centered at $\dir(P)$. Thus by Lemma \ref{broadnessAcrossScales} (broadness combines across scales) and Items (ii) and (iii) of Definition~\ref{twoScaleGrainsDecomp}, we have that the set of tubes $T\in\tubes'$ associated to the point $x\in Y(Q)$ point in directions that are broad with error $\lessapprox_{\delta}\delta^{-2\eps_2}$ at scales $\geq\delta$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$.

[b0591]
Note that even though the conclusion of Lemma~\ref{broadnessAcrossScales} is a statement about multi-sets, here it is also true in the sense of sets.  Indeed,  Item (ii) of Definition~\ref{twoScaleGrainsDecomp} says that for each point $x\in \bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}}}Y(Q)$, we have that the sets
$\{ \dir (T):  T\in \tubes[T_\rho] \text{ and } x\in Y'(T)\cap Y'(P)\}$ are disjoint, as $P$ ranges over the elements of $\bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}} } \mathcal{P}_Q$ that are contained in $T_\rho$.
 In particular, we can construct a set $\tubes_{\tilde\rho}$ of $\tilde\rho$ tubes that covers $\tubes'$, so that $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ relative to  $\tubes_{\tilde{\rho}}$.

[b0592]
\medskip

[b0593]
\noindent{\bf Step 14}.

[b0594]
We would like to show that $(\tubes',Y')_\delta$, $\mathcal{Q}$ and its associated shading $Y$, and $\tilde\tubes$ satisfy Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT}. First, the prisms in $\mathcal{Q}$ might not be essentially distinct. This can be fixed, however, using the same argument as was employed in Step 5 from the proof of Lemma \ref{squareGrainsGetLonger}. In brief, we merge comparable prisms from $\mathcal{Q}$ into a single prism. Denote the resulting set of prisms by $\tilde{\mathcal P}$; these are essentially distinct prisms of dimensions comparable to $\tilde a\times\tilde b\times c$. Let $\tilde Y$ be the shading on the prisms of $\tilde{\mathcal{P}}$ obtained by taking the union of the shadings $Y(Q),\ Q\subset \tilde P$. We define
\[
\mathcal{P}_{\tilde P}=\bigcup_{\substack{Q\in\mathcal{Q}\\ Q\subset\tilde P}}\mathcal{P}_Q.
\]
 Note that if $P\in\mathcal{P}_{\tilde P}$, then $\angle(\dir(P),\dir(\tilde P))\lesssim \tilde b/c =\tilde\rho$. Thus after enlarging $\tilde a$ and $\tilde b$ by a constant factor if needed, we can ensure that if (i): $T\cap P\neq\emptyset$, (ii): $T$ exists $P$ through its long ends, and (iii): $P\in\mathcal{P}_{\tilde P}$, then $T\cap\tilde P\neq\emptyset$ and $T$ exists $\tilde P$ through its long ends.
At this point, the pair $(\tubes',Y')_\delta$ and $(\tilde{\mathcal{P}},\tilde Y)_{\tilde a\times\tilde b\times c}$ satisfy some of the requirements of Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT}. The situation matches the setup at the end of Step 5 in the proof of Lemma \ref{squareGrainsGetLonger}.

[b0595]
We now proceed with the same argument that was used in Steps 6 -- 8 from the proof of Lemma \ref{squareGrainsGetLonger}. We conclude that either Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds (this is the same as Conclusion (A) of Lemma \ref{squareGrainsGetLonger}), or else there is a set $\tubes_{\tilde\rho}$ and a further refinement of $(\tubes',Y')_\delta$ and $(\tilde P,\tilde Y)_{\tilde a\times\tilde b\times c}$ that satisfies Items (i), (ii), and (iii) of Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT} (Items (i), (ii), and (iii) of Conclusion (C) from Lemma \ref{squareGrainsGetLonger}). Note that Item (iv) Conclusion (C) is also satisfied, since $\tilde\rho\geq\delta^{-\boldsymbol{\zeta}/400}\rho$. We conclude that Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT} holds.
\end{proof}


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

### O-proof:new:transverse-b-neighborhood

Is the proof of the new unit `new:transverse-b-neighborhood` (operation above) a complete and correct proof of its statement?

### O-proof:new:sharp-grain-neighborhood

Is the proof of the new unit `new:sharp-grain-neighborhood` (operation above) a complete and correct proof of its statement?

### O-patch:squareGrainsGetLonger

Is the proof of `squareGrainsGetLonger` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WiderGrainsSmallCKT

Is the proof of `WiderGrainsSmallCKT` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4f1e7f751b3291b5]
\label{OnePrismWithTangentPlanes}
For $a\times b\times c$ prisms with $0<a\le b\le c$ and $b\le100$, let $X\subset P_0$ have density at least $\lambda$, and let the indexed companions have regular shades of density at least $\lambda$. Suppose their incident normal planes, together with the plane of $P_0$, have diameter at least $\theta-a/b$ on $X$, with at least one incident shade at each point and $\theta\in[a/b,1]$. Then for $b\theta\le r\le b$,
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_r(P_0)\cap\bigcup_PY(P)|\gtrapprox_a\lambda^4\theta|N_r(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For family references this applies at $\theta\sim\theta_{\min}$ by Definition \ref{thetaMinDefn}.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4f1e7f751b3291b5]
\label{OnePrismWithTangentPlanes}
For $a\times b\times c$ prisms with $0<a\le b\le c$ and $b\le100$, let $X\subset P_0$ have density at least $\lambda$, and let the indexed companions have regular shades of density at least $\lambda$. Suppose their incident normal planes, together with the plane of $P_0$, have diameter at least $\theta-a/b$ on $X$, with at least one incident shade at each point and $\theta\in[a/b,1]$. Then for $b\theta\le r\le b$,
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_r(P_0)\cap\bigcup_PY(P)|\gtrapprox_a\lambda^4\theta|N_r(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For family references this applies at $\theta\sim\theta_{\min}$ by Definition \ref{thetaMinDefn}.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4f1e7f751b3291b5]
\label{OnePrismWithTangentPlanes}
For $a\times b\times c$ prisms with $0<a\le b\le c$ and $b\le100$, let $X\subset P_0$ have density at least $\lambda$, and let the indexed companions have regular shades of density at least $\lambda$. Suppose their incident normal planes, together with the plane of $P_0$, have diameter at least $\theta-a/b$ on $X$, with at least one incident shade at each point and $\theta\in[a/b,1]$. Then for $b\theta\le r\le b$,
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_r(P_0)\cap\bigcup_PY(P)|\gtrapprox_a\lambda^4\theta|N_r(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For family references this applies at $\theta\sim\theta_{\min}$ by Definition \ref{thetaMinDefn}.

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a4f1e7f751b3291b5 of `new:transverse-b-neighborhood`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:thickenedNeighbourhoodDense@b0514

The kept passage below (block b0514 of `WiderGrainsSmallCKT`) refers to `thickenedNeighbourhoodDense`. That label was defined by text this entry removes and is now defined by the new block a69fcf18ac387c85e of `WiderGrainsSmallCKT`. Does the passage still hold, read with the new text in place of the old?

Old text of `thickenedNeighbourhoodDense`:

[REMOVED b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
\end{equation}

New text of `thickenedNeighbourhoodDense`:

[NEW a69fcf18ac387c85e]
\[
\frac ab+\sup_{P\in(\mathcal P_2)_{Y_2}(x)}\angle(\Pi(P_0),\Pi(P))\gtrsim\theta_0.
\]
Indeed, $P_0$ is incident in the $Y_2$ list, and its maximal angle is at least half the angular diameter defining $\theta(x)$ in Definition \ref{thetaMinDefn}. Here $\theta(x)\sim\theta_0$ on $Y_3(P_0)$. The reference and regular companion densities are at least $\delta^{2\eta}/100$. Apply Lemma \ref{sharpGrainNeighborhood} with $\theta=\max(a/b,c_0\theta_0)$ for a sufficiently small fixed $c_0>0$. Since $\theta\sim\theta_0$ and $N_{b\theta}(P_0)\subset N_{b\theta_0}(P_0)$, we obtain
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b\theta_0}(P_0)\cap\bigcup_{P\in\mathcal P}Y(P)\Big|\gtrapprox_\delta\delta^{8\eta}|N_{b\theta_0}(P_0)|.
\end{equation}

Kept passage:

[b0514]
Recall that \eqref{thickenedNeighbourhoodDense} holds for each $P_0\in\mathcal{P}_3'$, and $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ is a $\gtrapprox_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$. After replacing $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ by a further $\sim 1$ refinement $(\mathcal{P}_3', Y_3')_{a\times b\times c}$, we can suppose that for each $x\in \bigcup_{P\in\mathcal{P}_3'}Y'_3$, we have
\[
\Big|N_{b \theta_0}(x) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta_0}(x)|.
\]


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

## Statements the kept paragraphs of the patched proofs cite

`corOfInflateTubesToSlabsLem`, block b0252 of `corOfInflateTubesToSlabsLem` (Corollary 5.19):

[b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}

`coveringTubesBroadCor`, block b0347 of `coveringTubesBroadCor` (Corollary 7.10):

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

`broadnessUnion`, block b0360 of `broadnessUnion` (Lemma 7.12):

[b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}

`squareGrainsGetLonger`, block b0437 of `squareGrainsGetLonger` (Lemma 8.2):

[b0437]
\begin{lem}\label{squareGrainsGetLonger}
We assume the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} from Section \ref{movesParallelStructureSec}. Then at least one of the following must hold.




\begin{itemize}
\item[(A)] Conclusion (A) of the common setup for Moves \#1, \#2, \#3.
\item[(B)] Conclusion (B) of the common setup for Moves \#1, \#2, \#3. In addition,
		\begin{itemize}
			\item[(iv)] $\rho\leq \delta^{\boldsymbol{\omega}/100}$.
		\end{itemize}

\item[(C)] Conclusion (C) of the common setup for Moves \#1, \#2, \#3. In addition,
	\begin{itemize}
		\item[(v)] $\tilde c\geq \delta^{-\boldsymbol{\omega}/100}c$.
	\end{itemize}


\end{itemize}
\end{lem}

`factoringConvexSetsProp`, block b0076 of `factoringConvexSetsProp` (Proposition 4.6):

[b0076]
\begin{prop}\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a finite set of congruent convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. Let $K = 100^n e^{100 \sqrt{\log(\delta^{-1} \# \mathcal{U})}}$ (the exact shape of $K$ is not important; what matters is that if $\#\mathcal{U}\leq\delta^{-100}$, then $K\lessapprox_\delta 1$).

Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^n$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced, $K$-almost partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate}
\end{prop}

`broadnessAcrossScales`, block b0362 of `broadnessAcrossScales` (Lemma 7.13):

[b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}
