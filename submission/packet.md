# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Short-gap phase hierarchies and direct shared shifts
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state b3587f31041089466cf75aacf04d0bff3b4e681e97038d152946d840a1ff7c53 (depth 1), 4222 lines, 79 pages
- resulting state: 118e3f1bc3f22c3f494aaf73973b54d25d3e849bdf1233ee057437f6553f3f8d (depth 2), 4161 lines, 78 pages
- cut: 61 lines (an entry must cut at least 54, one page)
- obligations: 26

## Operations

### Operation 1: add `new:translate` (Lemma N2.1)

Submitter's reason (a hint, never evidence): Supply the stated result.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N2.1.

[NEW ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

[NEW a16722a57994eb5da]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The projected midpoint density on the short face is $O(\rho^{-2})$, giving $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. For horizontal shifts use the section at midpoint height. If $b$ is small, the counted cylinder forces the long axis to have vertical component bounded below and the projected short normals are transverse. If $b\gtrsim1$ only the thin strip matters, with horizontal normal component bounded below when $a$ is small. The section inside the bounded ball thus has area $O(ab)$, and the horizontal density is $O_{c_0}(\rho^{-2})$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-cL}$. Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C_{c_0}\log(2/\delta)$ proves \eqref{favorableCKTBd}. Endpoint comparison through the translated child gives $O(1)$ contributing parents by phase packing. Sum their bounds.


### Operation 2: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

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


### Operation 3: add `new:prism-bound` (Lemma N2.2)

Submitter's reason (a hint, never evidence): Use exact rectangular enclosures for the local transverse filling test and rescale only the normal when the incident lists are flat. Use one global resolution for the volume losses.

New lemma, label `prismBound`, printed as Lemma N2.2.

[NEW a24d650cb4cc62806]
\label{prismBound}
Let $U$ be the shaded union and $F$ the relative convex error. For $s\ge0$ let $A(s)$ mean that each $\eps>0$ admits $\eta,\kappa>0$ giving $|U|\ge\kappa\delta^{s+\eps}/F$ on all $\delta^\eta$-dense round tube shadings. Under $A(s)$, along sequences $\Delta\to0$, an indexed family of bounded-ball convex bodies of John dimensions $a,b,1$, $\Delta\lesssim a\le b\lesssim1$, with polynomially many labels and mean shade density $\Delta^{o(1)}$ has $F|U|\gtrsim\Delta^{o(1)}b^s$.

[NEW a5bc663de6f687494]
Fix any desired loss $\eps>0$, then $t>0$ below the tolerances specified below. Put $\theta=\Delta^t$. At depth $j$ the chart enclosures have widths comparable to $a_j=a\theta^{-j},b,1$. Before regularizing by Lemma \ref{everySetHasARegularShadingLem} and after selecting reference shades, discard individual shade densities below $\Delta^{t}$. The total discarded incidence in original units over the bounded depth is $O_t(\Delta^t)$ of the entering label volume.

[NEW ae403eb38de8f5f85]
Pad to congruent enclosures before regularizing. Flag the points on each reference shade where the angular diameter plus $a_j/b$ is at least $\theta/100$, including the reference in its incident list. If half the incidence is flagged, keep those points as reference shades. Lemma \ref{OnePrismWithTangentPlanes} at angle $\max(a_j/b,\theta/100)$ and density floor $\Delta^{2t}$ fills a fraction $\gtrapprox_\Delta\Delta^{9t}$ of each retained $b$-neighborhood.

[NEW ae7765f450fd8dd94]
At unflagged anchors the angular lists have diameter $O(\theta)$. Use finitely many shifted grids for the normal matrices, with cells of diameter $O(\theta)$. In one such bin all incident bodies project along its normal into an interval about the anchor of length $O_t(\theta)$. Finitely many shifted strip grids of that width give, at every anchor, a joint choice containing the normal list in one bin and the bodies in one strip. Fix a joint choice by incidence. The retained unions are disjoint across its bins and strips. In the strip rescale that normal by $\theta^{-1}$ and translate its offset to zero. This chart remains bounded. On every plane whose normal is in the bin the map and its inverse restricted to the image have bounded norm, since the component along the representative normal is $O(\theta)$ on that plane. The transformed thickness is $O_t(a_j/\theta)=O_t(b)$, so the two long widths stay comparable to $b,1$. The determinant scales volume by $\theta^{-1}$, giving shortest width comparable to $a_{j+1}$. The constants accumulated at at most $O(1/t)$ steps are harmless, and retained incidence in original units is at least a logarithmic fraction of the input, less the discarded $O_t(\Delta^t)$ share of original label volume per step.

[NEW a37f7cc3a9e9463b3]
In a terminal chart of determinant $J$, contract and assign padded unit $b$-models of the reference neighborhoods to an essentially distinct maximal subfamily. Half-overlap gives angle $O(b)$ by the intersection bound $O(b^3/\sin\gamma)$ and hence containment in fixed dilates. Keep a dyadic load class representing $n$ original labels. Tests on the representatives count those originals after padding and pulling back, giving relative error $\lesssim_t FN/(Jn)$, where $N$ is the original label count. If $b\le\Delta^{\eps/10}$, choose $t$ below the $A(s)$ density tolerance at loss $\eps/4$ so the carried neighborhood shades qualify. Otherwise one representative shade suffices, by $b^2\ge\Delta^{\eps/5}$ and the relative error bounded below. Dividing by $J$ and summing the disjoint terminal contributions now gives $F|U|\gtrsim_\eps\Delta^\eps b^s$, for every $\eps>0$.


### Operation 4: add `new:rectangular-product` (Lemma N2.3)

Submitter's reason (a hint, never evidence): Test indexed widened hosts in the same prism theorem, and use padded outer boxes directly for the volume comparison.

New lemma, label `prismProduct`, printed as Lemma N2.3.

[NEW a1cebd0278e0b78a1]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound}. In a fixed ball let indexed boxes of comparable widths $a,b,1$, $\delta\lesssim a\le b\lesssim1$, have relative error $F_{\rm out}$. Their assigned fine round tube or common-height $Q_\delta$ groups have relative error at most $F_{\rm in}$. Along $\delta\to0$ suppose polynomially many label--box incidences carry mean shade density $\delta^{o(1)}$. In each box the fine groups partition into hosts of the same class of a common radius $\rho\lesssim a$ and subpower relative error. Assume subpower balance of host counts per box and fine loads per host. For the fine union $U$, $|U|\gtrsim\delta^{o(1)}(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. For subpower $F_{\rm in}$ the fine labels may serve as their own hosts.

[NEW ac64922343814bab2]
Discard boxes below half the mean density, retaining a subpower count fraction by balance. In each other box $W$ any half-incidence subshading has relative volume at least $\Lambda=\delta^{o(1)}(\delta/a)^s/F_{\rm in}$ by Lemma \ref{prismBound} on the affine fine tubes of widths comparable to $\delta/b,\delta/a,1$. A uniform subpower factor follows by diagonalizing any failing box and subshading. Keep the cells of side comparable to $a$ where the fine union density is at least $\Lambda/2$, retaining half the incidence.

[NEW a87c6c6557f3acb76]
Mark each host's axial $\rho$-cells meeting retained shades. The bound $O(\rho\delta^2)$ for one fine shade per cell and load balance give subpower marked mean length. Widen the round or horizontal sections to radius $Ca$ with full sections on marked intervals. A widened host has two order-one chart widths. For cylinders the thin normal has horizontal component bounded below whenever $a$ is small, since the original axis span is comparable to one and its slope bounded. The disk supplies the chart thin direction. For small $b$ the axis has order-one long component while the disk has long width $O(a)$. For large $b$ the axis has order-one off-thin component and the disk has off-thin width $O(a)$. The two chart widths follow, and the round case uses its midpoint ball in place of the disk. The chart does not shrink its $\gtrsim\delta$ inradius. Convex tests count original hosts, so Lemma \ref{prismBound} gives a subpower mean induced shade within a fixed dilate of each box.

[NEW a2482ce64da152282]
Each induced point sees fine-union density $\gtrsim\Lambda$ in an $O(a)$ ball by its mark's witness. Integrating in reverse gives $|U|\gtrsim\Lambda$ times the induced box union. These dilated boxes inherit the outer test up to a subpower factor. Lemma \ref{prismBound} gives the induced union $\gtrsim\delta^{o(1)}b^s/F_{\rm out}$.


### Operation 5: remove `new:phase-mesh` (Lemma N1.2)

Submitter's reason (a hint, never evidence): No active proof invokes this historical auxiliary result.

Removed: the statement below and its 2 proof blocks (23 lines).

[REMOVED a6405e23ca74ec46f]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.


### Operation 6: add `new:phase-mesh-and-gaps` (Lemma N2.4)

Submitter's reason (a hint, never evidence): Construct the prescribed separated physical mesh once and use it to perform the robust gap splits.

New lemma, label `centeredModels`, printed as Lemma N2.4.

[NEW a2e57300f7838e37f]
\label{centeredModels}
Fix large $C$ and small $c$. Take bounded phases with $|p|,|u|\le c$ and separation $Cr$ at radius $r$. Write $Q_r(p,u)=\{(z,y):|z|\le1,\ |y-p-zu|\le r\}$. Any round tube family with an individual density floor supplies separated $Q_\delta$ models of a constant fraction of its labels after fixed contraction and a constant radius change. Both convex tests increase by at most constants. Conversely the separated models carry their contracted shadings into distinct centered round tubes at comparable radius, with constant test losses. This conversion also preserves containment of a nested mesh whose child phases differ by a sufficiently small multiple of the parent radius and whose consecutive radius ratios tend to zero.
\label{convexGaps}
For such sequences with subpower absolute or relative convex error take a balanced mesh $r_i=\delta^{i/L}$, with $L\to\infty$ sufficiently slowly. The phases at each radius $r_i$ are $Cr_i$-separated. Descendant phases differ from their ancestor's by a sufficiently small fixed multiple of its radius. Fix $0<e'<e<1/20$. Along a subsequence after a subpower refinement there are either a nested submesh from $1$ to $\delta$ of a bounded number (depending only on $e,e'$) of balanced installed levels, with consecutive ratios tending to zero but at least $\delta^e$ and corresponding subpower sibling tests, giving the every-scale error $\delta^{-e+o(1)}$, or three balanced gaps at $1,\theta,\tau,\delta$ with subpower local errors and $d=\tau/\theta\le\delta^e$. In the latter case some fixed $w>0$ works in each middle parent. At each inherited relative radius in $[d^{1-e'},d^{e'}]$ any selection of whole $\tau$ subtrees retaining $\delta^w$ of the leaves has occupied ancestor absolute error above $\delta^{-w}$, or child relative error above $\delta^{-w}$ in some ancestor, for the respective tests. The parent shear sends $(p,u,r)$ exactly to $((p-P)/\theta,(u-U)/\theta,r/\theta)$ and preserves these tests and charges. \label{phaseProduct} For two installed cylinder levels, the absolute error of the fine union is bounded, up to constants, by the parent error times the largest child-group error.

[NEW aefb9acb4be7eccf6]
Keep a narrow cap by count and contract the original tubes by a fixed small factor. Their contracted shades lie in the common height models, with all phases in a small fixed ball. Essential distinctness and the bounded axial range bound original labels per fine phase cell: intervals on one line of comparable fixed length can have pairwise overlap below half only boundedly often, and the cells can be chosen sufficiently small for the same bound by comparison. Choose one slot and a separated residue class. Tests on the models count the contracted originals, and the retained individual densities lose only a fixed factor.

[NEW afb613cb30f24efbc]
For the converse contract the cylinders into short central axis sections and enclose them in centered unit capsules of proportional radii. A test counts their contracted cylinders. Phase comparison at two fixed separated heights prevents half-overlap for sufficiently separated phases. In the mesh the parent radius absorbs the endpoint displacement and the negligible child radius. The separated parent phases exclude extra parents.

[NEW a806d31ffbfa75cdb]
Take nested dyadic phase cubes of mesh comparable to $c r_i$ and choose a representative axis in each. Linearity in $z$ gives endpoint displacement $O(c r_i)$ for descendants in a cell. With one root and the original fine models at the ends, the next radius is $o(r_i)$, so the cylinders literally nest. Separate levels via a bounded number of residue colors and balance dyadic child loads, at cost $(C'\log(1/\delta))^{O(L)}$.

[NEW a24f137ddd67b42e1]
Split a long gap at an interior radius if a subpower share of its parents admit subpower choices of whole subtrees passing their test at subpower error. Rebalance with the same losses. The complementary half inherits by restriction in the absolute case and by Remark \ref{FrostmanWolffInheritedUpwardsDownwards} in the relative case. Old tests persist by balanced loads. For a convex test $K$ clipped to the common heights, each parent $R=Q_\rho$ of a counted child lies in the horizontal padding $K+B_{2\rho}$. Put $f(x)=|K\cap(R+(0,x))|$. Brunn--Minkowski gives concavity of $f^{1/3}$ on its planar support of area at least $|K+B_\rho|/2$, using the largest horizontal section. A half-dilate about a maximum gives $\sup f\lesssim \int f/|K+B_\rho|$. Fubini gives $\int f=\pi\rho^2|K|$. The absolute parent test and child tests on $K\cap R$ therefore multiply, since the two fixed horizontal paddings have comparable volume. For relative tests also divide by intermediate population-volumes.

[NEW ae7954c15eb9842fd]
There are at most $1/(ee')+1$ splits and we choose depth slowly enough for all mesh losses to remain subpower. In the short case use the next installed level at each radius. Otherwise take a long gap after maximizing the number of splits along subsequences. If for every $w>0$ infinitely many indices have an interior radius with a $\delta^{2w}$ parent share admitting $\delta^{2w}$ selections at error $\delta^{-2w}$, take successively increasing such indices for $w=1/j$. This would give one more subpower split. Hence some fixed $w$ excludes these successes eventually. Remove the exceptional parents over the subpower number of radii; the stronger thresholds absorb balancing losses. Compose outside this gap. Finally the stated shear carries every test, label and shade, with the same determinant. The phases within a parent cell differ by a small multiple of its radius, so the normalized phases stay in the fixed small cap.


### Operation 7: remove `new:tangent` (Lemma N1.3)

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


### Operation 8: add `new:indexed-transverse` (Lemma N2.5)

Submitter's reason (a hint, never evidence): The line overlap estimate counts actual companion shades even with repeated prisms.

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N2.5.

[NEW a5a9fcae555eb4c63]
\label{OnePrismWithTangentPlanes}
Let $0<a\le b\le c$ with $b\le100$ and $\lambda>0$. An $a\times b\times c$ reference prism $P_0$ has shade $X$ of density at least $\lambda$. The regular companion shades on indexed prisms of the same size have density at least $\lambda$. At each $x\in X$ require a nonempty incident shade list. If $\theta\ge a/b$ is at most $a/b$ plus the diameter of the incident tangent planes together with $\Pi(P_0)$ at every $x\in X$, then
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b\theta}(P_0)\cap\bigcup_PY(P)\Big|\gtrapprox_a\lambda^4|N_{b\theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For a reference in the shaded family the hypothesis holds at its $\theta_{\min}$ from Definition \ref{thetaMinDefn}.

[NEW a2f2fc43e9b62d03a]
The angular diameter gives a companion normal at angle $\gtrsim\theta$ when $\theta>2a/b$, by the triangle inequality. Write $H=1+|\log a|$ and $h=c_0\lambda b\theta/H$ for a small absolute $c_0$. If $h\lesssim a$, the reference shade suffices. Otherwise use these companions and keep one dyadic angular class $\varphi$ with anchor mass $\gtrsim\lambda abc/H$. Set $r=h/\varphi$. The $3r$ collars of the tangential reference faces cost $O(ra(b+c))$, less than half this mass by the choice of $c_0$. Partition the remainder into cubes of side $r/100$. Each anchor's companion shade in its $r$-ball stays within the reference tangential faces and has normal displacement $O(h)$. By the inward rectangular intervals and regularity it has volume $\gtrapprox_a\lambda ar^2$.

[NEW a5a973d328893dd0e]
Divide the normal coordinate by $h$ and the two tangential coordinates by $r$ in a cube. The anchors now lie in thickness $t=a/h$. The confined companion portions lie in $O(t)$-thick slabs of bounded extent; each slab's unit normal has an order-one component along one of the two reference tangent axes, by $\varphi r=h$. Keep one such axis by anchor measure. An anchor mass $L$ gives $\gtrsim L/t^2$ anchors spaced by $t$ along a parallel line, by Fubini. For anchors $i,j$ along that line, two overlapping slabs have acute normal angle $\gtrsim |i-j|t$ when $|i-j|$ exceeds a fixed constant. Subtract their signed normal distances at an overlapping point and use the transverse component and bounded diameter. The intersection volume is $O(t/|i-j|)$ by the two normal coordinates, and $O(t)$ for nearby indices. Thus the sum of pair intersections per slab is $O(t(1+|\log t|))$. Cauchy--Schwarz on the companion portions gives chart union $\gtrapprox_a\lambda^2L/t$. Summing the physical cubes with bounded overlap gives volume $\gtrapprox_a\lambda^2(h/a)(\lambda abc/H)\gtrapprox_a\lambda^4 b\theta bc$.


### Operation 9: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): No active proof invokes this historical auxiliary result.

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


### Operation 10: patch `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Use the direct shared shifts and literal containment.

Removed by this operation (2 blocks):

[REMOVED b0670]
For each index $j = 1,\ldots,J$, apply Corollary \ref{corFactoringSingleScale} with $\eps_1$ in place of $\eps$, $\tilde \tubes_{\rho_j}$ in place of $\tubes$, $\tubes_{\rho_{j-1}}$ in place of $\tubes_\rho$, $3\rho_j$ in place of $\delta$, and $3\rho_j/\rho_{j-1}$ in place of $\rho$. Let $\mathcal{A}_j$ be the output of Corollary \ref{corFactoringSingleScale}.

[REMOVED b0671]
By \eqref{ATRhoSubset3TRho} plus Item (ii) above, for each $T_{\rho_{j-1}}\in\tubes_{\rho_{j-1}}$, we have
\begin{equation}
\bigsqcup_{A\in\mathcal{A}_j} A(\tilde{\tubes}_{\rho_{j}}[\tilde T_{\rho_{j-1}}]) = \bigsqcup_{A\in\mathcal{A}_j} A(\tilde{\tubes}_{\rho_{j}}[T_{\rho_{j-1}}]) \subset \tilde T_{\rho_{j-1}},
\end{equation}
and hence by Item (iii),
\begin{equation}\label{tildeTubesCovers}
\tilde\tubes_{\rho_{j-1}}\ \textrm{covers}\ \bigsqcup_{A\in\mathcal{A}_j} A(\tilde{\tubes}_{\rho_{j}}).
\end{equation}
Here the disjoint union is in the sense of multi-sets.


### `factorizationProp` (Proposition 10.3) after this entry, in full

[b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

[b0663]
\begin{proof}[Proof of Proposition \ref{factorizationProp}]
{\bf Step 1.}
Fix $\eps>0$. Let $\eps_1>0$ be a small quantity to be chosen below. We will choose $\eps_1$ small compared to $\eps$, and $\eta$ small compared to $\eps_1$. Let $\tubes$ be a set of $\delta$ tubes that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$.

[b0664]
Provided we select $\eta\leq\eps$, there exists a number $J\sim \eps^{-1}$ and scales $1=\rho_0>\rho_1>\ldots>\rho_J = \delta$ with $\delta^\eps \leq \rho_{j+1}/\rho_{j} < 1/8$ for each index $j$, so that the following holds: for each index $j=0,\ldots,J-1$, there is a $\delta^{-\eta}$-balanced partitioning cover $\tubes_{\rho_j}$ of $\tubes$, with $\CKT(\tubes_{\rho_j})\leq\delta^{-\eta}$. Define $\tubes_{\rho_J} = \tubes$.

[b0665]
Currently, $\tubes_{\rho_j}$ covers $\tubes$, but unfortunately, it might not be the case that $\tubes_{\rho_{j}}$ covers $\tubes_{\rho_{j+1}}$. We can fix this as follows. We know that for each index $j>0$, we have $\tubes[T_{\rho_{j+1}}]\neq\emptyset$ for each $T_{\rho_{j+1}}\in\tubes_{\rho_{j+1}}$. Since $\tubes_{\rho_j}$ covers $\tubes$, we have that for each $T_{\rho_{j+1}}\in\tubes_{\rho_{j+1}}$, there exists $T_{\rho_j}\in\tubes_{\rho_j}$ so that $\tubes[T_{\rho_{j+1}}]\cap \tubes[T_{\rho_j}]\neq\emptyset$, and hence $T_{\rho_{j+1}}\cap T_{\rho_j}$ contains a unit line segment. But this implies that $T_{\rho_{j+1}}\subset N_{2\rho_{j+1}}(T_{\rho_j})$. Thus, if we replace each set $\tubes_{\rho_j}$ with $\{N_{2\rho_{j+1}}(T_{\rho_j})\colon T_{\rho_j}\in\tubes_{\rho_j}\}$ for $j = 0,\ldots,J-1$ (leaving $\tubes_{\rho_J}$ unchanged), then for each index $j$ we have that $\tubes_{\rho_j}$ covers $\tubes_{\rho_{j+1}}$.   It is still the case that $\tubes_{\rho_j}$ is a $\lesssim\delta^{-\eta}$-balanced cover of $\tubes$, and hence $\tubes_{\rho_j}$ is a $\lesssim\delta^{-2\eta}$-balanced cover of $\tubes_{\rho_{j+1}}$. Abusing notation, we will continue to refer to these sets as $\tubes_{\rho_j}$ (even though this set is technically a collection of $(\rho_j + 2\rho_{j+1})$ tubes; since $\rho_{j+1}\leq \rho_j/4$, this distinction will not be important). Note that it might no longer be the case that the tubes in $\tubes_{\rho_j}$ are essentially distinct, nor that $\tubes_{\rho_j}$ is a partitioning cover of $\tubes$.

[b0666]
\medskip

[b0667]
\noindent {\bf Step 2.}

[b0668]
After dyadic pigeonholing, we can replace each set $\tubes_{\rho_j}$ by a subset (abusing notation, we will continue to refer to this subset as $\tubes_{\rho_j}$) so that $\#\tubes_{\rho_J}\gtrapprox \#\tubes$, and the following holds for each $j=0,\ldots,J$. (To simplify notation, we define $\tilde T_{\rho_j} = N_{3\rho_j}(T_{\rho_j})$ and $\tilde{\tubes}_{\rho_{j}}=\{\tilde T_{\rho_j}\colon T_{\rho_j}\in\tubes_{\rho_j}\}$ ).

[b0669]
\begin{itemize}
\item[(i)] The tubes in $\tilde \tubes_{\rho_{j}}$ are essentially distinct.
\item[(ii)] For each $T_{\rho_{j}}\in\tubes_{\rho_{j}}$, we have $\tilde\tubes_{\rho_{j+1}}[\tilde T_{\rho_{j}}]=\tilde\tubes_{\rho_{j+1}}[T_{\rho_{j}}].$
\item[(iii)] $\tubes_{\rho_{j}}$ is a balanced partitioning cover of $\tilde \tubes_{\rho_{j+1}}$.
\item[(iv)] for each $T_{\rho_{j}}\in\tubes_{\rho_{j}}$, we have that $({\tilde \tubes}_{\rho_{j+1}})^{T_{\rho_{j}}}$ is regular with granularity $(3\rho_{j}/\rho_{j+1})^{\eta_1}$.
\end{itemize}

[NEW a7069629ed9f024d4]
At level $j>1$ apply Lemma \ref{findingGoodRotationManyFamilies} at loss $\eps_1$ to the lists in the essentially distinct padded parents $\tilde T_{\rho_{j-1}}$ of radius at most $5\rho_{j-1}<1$. These are the original lists by (ii). There are polynomially many by phase packing, and the common child radius is comparable to $\rho_j$. At the root use the single list at radius $1$. With balanced maximum load $M_j\sim\#\tilde\tubes_{\rho_j}/\#\tubes_{\rho_{j-1}}$, the common shifts $\mathcal A_j$ have size comparable to $1+\rho_{j-1}^2/(M_j\rho_j^2)$ and lengths at most $2\rho_{j-1}$. The enlarged-parent test restricts to the padded parent, and at the root the global test suffices. The children of each original parent stay in its padded version after every shift, so (iii) yields
\begin{equation}\label{tildeTubesCovers}
\tilde\tubes_{\rho_{j-1}}\text{ covers }\bigsqcup_{A\in\mathcal A_j}A(\tilde\tubes_{\rho_j}).
\end{equation}

[b0672]
We have
\begin{equation}\label{cardEstimateOverCalAj}
\#\Big( \Big(\bigsqcup_{A\in\mathcal{A}_j} A(\tilde{\tubes}_{\rho_{j}})\Big)[\tilde T_{\rho_{j-1}}]\Big) \geq  (\#\mathcal{A}_j)\Big(\frac{\#\tilde \tubes_{\rho_j}}{2\#\tubes_{\rho_{j-1}}}\Big) \gtrsim \frac{|T_{\rho_{j-1}}|}{|T_{\rho_j}|}\quad \textrm{for each}\ T_{\rho_{j-1}}\in\tubes_{\rho_{j-1}}.
\end{equation}

[b0673]
By \eqref{favorableCKTBdInsideRho}, there exists $C_{\eps_1}\geq 1$ so that
\begin{equation}\label{goodCKTBoundEachUnion}
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}_j} A(\tilde\tubes_{\rho_j})\Big)[\tilde T_{\rho_{j-1}}]\Big)  \leq C_{\eps_1}\delta^{-\eps_1-2\eta}\quad\textrm{for each}\ \tilde T_{\rho_{j-1}}\in\tilde\tubes_{\rho_{j-1}}.
\end{equation}

[b0674]
\medskip

[b0675]
\noindent {\bf Step 3.} Define $\mathcal{A}^{(0)}=\{I\}$ and for $j=1,\ldots,J$, define
\[
\mathcal{A}^{(j)} = \{A_1\circ A_2 \circ \ldots \circ A_j\colon A_i\in\mathcal{A}_i\ \textrm{for each}\ i=1,\ldots j\}.
\]
Define $\mathcal{A} = \mathcal{A}^{(J)}$; this set of transformations will be the output of Proposition \ref{factorizationProp}.

[b0676]
For each index $j=0,\ldots,J$, define
\[
\hat\tubes_{\rho_j} = \bigsqcup_{A\in\mathcal{A}^{(j)}}A(\tilde\tubes_{\rho_j}).
\]
By \eqref{tildeTubesCovers}, $\hat\tubes_{\rho_{j-1}}$ covers $\hat\tubes_{\rho_{j}}$ for each $j=1,\ldots, J$.

[b0677]
By \eqref{cardEstimateOverCalAj}, for each $1\leq j\leq J$ and each $T_{\rho_{j-1}}\in\tubes_{\rho_{j-1}}$ we have
\[
\#\hat\tubes_{\rho_{j}}[\tilde T_{\rho_{j-1}}] \gtrsim  \frac{|T_{\rho_{j-1}}|}{|T_{\rho_{j}}|}.
\]

[b0678]
Thus after dyadic pigeonholing, we can replace each set $\hat\tubes_{\rho_j}$ by a refinement $\hat\tubes_{\rho_j}'$ (in the sense of multi-sets), so that $\hat\tubes_{\rho_{j-1}}'$ is a balanced partitioning cover of $\hat\tubes_{\rho_{j}}'$ for each $j=1,\ldots, J$, and for each $j=1,\ldots,J$ and each $T_{\rho_{j-1}}\in\tubes_{\rho_{j-1}}$ we have
\[
\#\hat\tubes_{\rho_{j}}'[\tilde T_{\rho_{j-1}}] \gtrsim \delta^\eta \frac{|T_{\rho_{j-1}}|}{|T_{\rho_{j}}|},
\]
and hence
\begin{equation}\label{tubesJBig}
\# \hat\tubes_{\rho_{J}}'[\tilde T_{\rho_j}] \gtrsim \delta^{\eta/\eps} \frac{|T_{\rho_{j}}|}{|T|}\quad\textrm{for each}\ \tilde T_{\rho_j}\in \hat\tubes_{\rho_{j}}'.
\end{equation}
\medskip

[b0679]
\noindent {\bf Step 4.} Using Lemma \ref{KTWSubMultiplicativeTubes} and \eqref{goodCKTBoundEachUnion}, we have
\[
\CKT(\hat\tubes_{\rho_J}')\leq \CKT(\hat\tubes_{\rho_J})\lesssim \prod_{j=1}^J \big(C_{\eps_1}\delta^{-\eps_1-2\eta}\big) \lesssim \delta^{-2\eps_1 J}.
\]
In particular, for each $T\in \hat\tubes_{\rho_J}'$, there are $\lesssim \delta^{-2\eps_1 J}$ tubes $T'\in\hat\tubes_{\rho_J}'$ comparable to $T$. Recall that $J\sim\eps^{-1}$. We will choose $\eps_1$ sufficiently small so that $2\eps_1 J<\eps/4$. Thus we can select a set  $\tubes^\dag \subset\hat\tubes_{\rho_J}'\subset\bigcup_{A\in\mathcal{A}} A(\tilde \tubes_{\rho_J})$  with
$
\#\tubes^\dag \gtrsim \delta^{\eps/4}(\#\hat\tubes_{\rho_J}') \geq \delta^{\eps}|T|^{-1}
$
that consists of of essentially distinct tubes. The set $\tubes^\dag$ will be the output of Proposition \ref{factorizationProp}.

[b0680]
It remains to verify that $\tubes^\dag$ satisfies the Frostman Convex Wolff Axioms at every scale, with error $\delta^{-\eps}$. To do so, it suffices to note that for each index $j = 0,\ldots,J-1$, we have that $\hat\tubes_{\rho_j}'$ is a $ \delta^{-\eps/4} 2^{J-j}$-balanced partitioning cover of $\tubes^\dag$, and thus if we choose $\eta<\eps^2/2$, then for each $\tilde T_{\rho_j}\in  \hat\tubes_{\rho_j}'$ we can use \eqref{tubesJBig} to conclude that
\[
\CFC\big( (\tubes^\dag)^{\tilde T_{\rho_j}}\big)\leq \frac{\CKT(\tubes^\dag)}{\#\tubes^\dag[\tilde T_{\rho_j}]} \frac{|\tilde T_{\rho_j}|}{|T|}
\lesssim \delta^{-\eta/\eps}\CKT(\tubes^\dag) \leq \delta^{-\eta/\eps  -\eps/4} \CKT(\hat\tubes_{\rho_J}')\leq  \delta^{-\eps}.\qedhere
\]
\end{proof}


## Obligations

### O-proof:new:translate

Is the proof of the new unit `new:translate` (operation above) a complete and correct proof of its statement?

### O-proof:new:prism-bound

Is the proof of the new unit `new:prism-bound` (operation above) a complete and correct proof of its statement?

### O-proof:new:rectangular-product

Is the proof of the new unit `new:rectangular-product` (operation above) a complete and correct proof of its statement?

### O-proof:new:phase-mesh-and-gaps

Is the proof of the new unit `new:phase-mesh-and-gaps` (operation above) a complete and correct proof of its statement?

### O-proof:new:indexed-transverse

Is the proof of the new unit `new:indexed-transverse` (operation above) a complete and correct proof of its statement?

### O-patch:factorizationProp

Is the proof of `factorizationProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a5a9fcae555eb4c63]
\label{OnePrismWithTangentPlanes}
Let $0<a\le b\le c$ with $b\le100$ and $\lambda>0$. An $a\times b\times c$ reference prism $P_0$ has shade $X$ of density at least $\lambda$. The regular companion shades on indexed prisms of the same size have density at least $\lambda$. At each $x\in X$ require a nonempty incident shade list. If $\theta\ge a/b$ is at most $a/b$ plus the diameter of the incident tangent planes together with $\Pi(P_0)$ at every $x\in X$, then
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b\theta}(P_0)\cap\bigcup_PY(P)\Big|\gtrapprox_a\lambda^4|N_{b\theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For a reference in the shaded family the hypothesis holds at its $\theta_{\min}$ from Definition \ref{thetaMinDefn}.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a5a9fcae555eb4c63]
\label{OnePrismWithTangentPlanes}
Let $0<a\le b\le c$ with $b\le100$ and $\lambda>0$. An $a\times b\times c$ reference prism $P_0$ has shade $X$ of density at least $\lambda$. The regular companion shades on indexed prisms of the same size have density at least $\lambda$. At each $x\in X$ require a nonempty incident shade list. If $\theta\ge a/b$ is at most $a/b$ plus the diameter of the incident tangent planes together with $\Pi(P_0)$ at every $x\in X$, then
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b\theta}(P_0)\cap\bigcup_PY(P)\Big|\gtrapprox_a\lambda^4|N_{b\theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For a reference in the shaded family the hypothesis holds at its $\theta_{\min}$ from Definition \ref{thetaMinDefn}.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a5a9fcae555eb4c63]
\label{OnePrismWithTangentPlanes}
Let $0<a\le b\le c$ with $b\le100$ and $\lambda>0$. An $a\times b\times c$ reference prism $P_0$ has shade $X$ of density at least $\lambda$. The regular companion shades on indexed prisms of the same size have density at least $\lambda$. At each $x\in X$ require a nonempty incident shade list. If $\theta\ge a/b$ is at most $a/b$ plus the diameter of the incident tangent planes together with $\Pi(P_0)$ at every $x\in X$, then
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b\theta}(P_0)\cap\bigcup_PY(P)\Big|\gtrapprox_a\lambda^4|N_{b\theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For a reference in the shaded family the hypothesis holds at its $\theta_{\min}$ from Definition \ref{thetaMinDefn}.

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:OnePrismWithTangentPlanes@b0494

The kept passage below (block b0494 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### O-ref:OnePrismWithTangentPlanes@b0498

The kept passage below (block b0498 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0513 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a5a9fcae555eb4c63 of `new:indexed-transverse`. Does the passage still hold, read with the new text in place of the old?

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


### O-ref:favorableCKTBdInsideRho@b0673

The kept passage below (block b0673 of `factorizationProp`) refers to `favorableCKTBdInsideRho`. That label was defined by text this entry removes and is now defined by the new block ace6690eecafcb6d8 of `new:translate`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

Kept passage:

[b0673]
By \eqref{favorableCKTBdInsideRho}, there exists $C_{\eps_1}\geq 1$ so that
\begin{equation}\label{goodCKTBoundEachUnion}
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}_j} A(\tilde\tubes_{\rho_j})\Big)[\tilde T_{\rho_{j-1}}]\Big)  \leq C_{\eps_1}\delta^{-\eps_1-2\eta}\quad\textrm{for each}\ \tilde T_{\rho_{j-1}}\in\tilde\tubes_{\rho_{j-1}}.
\end{equation}


### O-ref:tildeTubesCovers@b0676

The kept passage below (block b0676 of `factorizationProp`) refers to `tildeTubesCovers`. That label was defined by text this entry removes and is now defined by the new block a7069629ed9f024d4 of `factorizationProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `tildeTubesCovers`:

[REMOVED b0671]
By \eqref{ATRhoSubset3TRho} plus Item (ii) above, for each $T_{\rho_{j-1}}\in\tubes_{\rho_{j-1}}$, we have
\begin{equation}
\bigsqcup_{A\in\mathcal{A}_j} A(\tilde{\tubes}_{\rho_{j}}[\tilde T_{\rho_{j-1}}]) = \bigsqcup_{A\in\mathcal{A}_j} A(\tilde{\tubes}_{\rho_{j}}[T_{\rho_{j-1}}]) \subset \tilde T_{\rho_{j-1}},
\end{equation}
and hence by Item (iii),
\begin{equation}\label{tildeTubesCovers}
\tilde\tubes_{\rho_{j-1}}\ \textrm{covers}\ \bigsqcup_{A\in\mathcal{A}_j} A(\tilde{\tubes}_{\rho_{j}}).
\end{equation}
Here the disjoint union is in the sense of multi-sets.

New text of `tildeTubesCovers`:

[NEW a7069629ed9f024d4]
At level $j>1$ apply Lemma \ref{findingGoodRotationManyFamilies} at loss $\eps_1$ to the lists in the essentially distinct padded parents $\tilde T_{\rho_{j-1}}$ of radius at most $5\rho_{j-1}<1$. These are the original lists by (ii). There are polynomially many by phase packing, and the common child radius is comparable to $\rho_j$. At the root use the single list at radius $1$. With balanced maximum load $M_j\sim\#\tilde\tubes_{\rho_j}/\#\tubes_{\rho_{j-1}}$, the common shifts $\mathcal A_j$ have size comparable to $1+\rho_{j-1}^2/(M_j\rho_j^2)$ and lengths at most $2\rho_{j-1}$. The enlarged-parent test restricts to the padded parent, and at the root the global test suffices. The children of each original parent stay in its padded version after every shift, so (iii) yields
\begin{equation}\label{tildeTubesCovers}
\tilde\tubes_{\rho_{j-1}}\text{ covers }\bigsqcup_{A\in\mathcal A_j}A(\tilde\tubes_{\rho_j}).
\end{equation}

Kept passage:

[b0676]
For each index $j=0,\ldots,J$, define
\[
\hat\tubes_{\rho_j} = \bigsqcup_{A\in\mathcal{A}^{(j)}}A(\tilde\tubes_{\rho_j}).
\]
By \eqref{tildeTubesCovers}, $\hat\tubes_{\rho_{j-1}}$ covers $\hat\tubes_{\rho_{j}}$ for each $j=1,\ldots, J$.


### O-ref:favorableCKTBd@b0641

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block ace6690eecafcb6d8 of `new:translate`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

Kept passage:

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0659

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block ace6690eecafcb6d8 of `new:translate`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

Kept passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-ref:favorableCKTBdInsideRho@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`. That label was defined by text this entry removes and is now defined by the new block ace6690eecafcb6d8 of `new:translate`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `favorableCKTBdInsideRho`: printed under the first obligation for this label.)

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

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block ace6690eecafcb6d8 of `new:translate`. Does the passage still hold, read with the new text in place of the old?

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

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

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

`KTWSubMultiplicativeTubes`, block b0133 of `KTWSubMultiplicativeTubes` (Lemma 4.12):

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}
