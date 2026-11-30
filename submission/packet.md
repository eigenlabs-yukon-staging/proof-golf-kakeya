# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Scale and shape tests
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state ccf90c33cecc58bd38581262910cca4347e58a37076e4b7deff6ef17a3a75835 (depth 1), 4340 lines, 81 pages
- resulting state: 91dff60714d159c1a85dd051c4d2972a56d0989adbecf36cb7553a6841540131 (depth 2), 4264 lines, 79 pages
- cut: 76 lines (an entry must cut at least 54, one page)
- obligations: 16

## Operations

### Operation 1: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): No remaining use.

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


### Operation 2: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Apply the transfer.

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


### Operation 3: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 4: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 5: add `new:translated-tree` (Proposition N2.1)

Submitter's reason (a hint, never evidence): Prove the stated bound.

New proposition, label `factorizationProp`, printed as Proposition N2.1.

[NEW aa37ba2ced03140e2]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/10$, supply a nonempty family of $\delta/10$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW ad24f604da81446b4]
Choose $2/J<\eps/2$ and $\eta=6\eta_0$ for input exponent $\eta_0$. The requested $\delta$ cover has radius at most $\delta^{1-\eta_0}$ and at most $O(\delta^{-4\eta_0})$ children per parent by direction and intercept packing with bounded longitudinal repetition. Lemma \ref{KTWSubMultiplicativeTubes} gives $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\le\delta^{-\eta}$. Take the covers requested at $\delta^{j/J}$ with actual radii $\rho_j$, and add the sole root at $\rho_0=1$ and leaves at $\rho_J=\delta$. Consecutive ratios tend to zero and their reciprocals are at most $\delta^{-2/J}$.

[NEW a566ec7bfb6866fec]
Link each active node to a parent sharing one contained leaf; discard nodes with no descendants. A child lies in the parent enlarged by $O(\rho_j)$ because its unit endpoints differ from those of the shared leaf by $O(\rho_j)$. Select dyadic branching classes bottom-up by descendant mass. Branching at level $j$ is comparable to $k_j$ with $\prod_j k_j\gtrapprox_\delta\#\tubes$ and $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ by the convex test on the enlarged parent. Apply Lemma \ref{findingGoodRotationManyFamilies} at each level with radius parameter $\rho_{j-1}$ and maximum branching $M_j$. It gives $A_j=\lceil\rho_{j-1}^2/(M_j\rho_j^2)\rceil$ translations of length at most $\rho_{j-1}/4$. Each translated sibling multiset has $\sim A_jk_j$ members and $\CKT\lessapprox_\delta\delta^{-2\eta}$. Keep directions and unit lengths, contract midpoints by $1/10$ and use radii $C_0\rho_j$ (or $\delta/10$ at leaves). Images whose intersection diameter exceeds $1/2$ have original axes separated by at most $O(\rho_j)$ in angle and transverse position. A test box of volume $O(\rho_j^2)$ bounds conflict degree by $\lessapprox_\delta\delta^{-2\eta}$. Greedy thinning leaves between $\gtrapprox_\delta\delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ siblings. At each retained image use the original descendants with its accumulated shifts. Parent and child unit endpoints differ by $O(\rho_{j-1})$ after the added shift, including their longitudinal positions. Contracting midpoints preserves scale bounds on offsets; the child fits in the enlarged parent for large $C_0$ using $\rho_j/\rho_{j-1}=o(1)$. The shifts sum to less than one, so midpoint contraction and the unit length put the images in the unit ball for small $\delta$. Sibling separation and containment in separated ancestors make the levels partition the leaves. A test containing an image dilates tenfold to contain the original translated tube. The local convex bounds therefore multiply to $\CKT\lessapprox_\delta\delta^{-2J\eta}$ at the leaves. Each radius-$\rho_j$ parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ descendants, and counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global convex bound by normalized descendant capacity gives local Frostman convex error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. The radius mesh costs at most a fixed factor times $\delta^{-2/J}$. Leaves contain the contracted original translated tubes. The number of shifts is at most $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ by the bounds on $k_j$. Choose $\eta_0$ small relative to $\eps,J$.


### Operation 6: add `new:local-translation-averaging` (Lemma N2.2)

Submitter's reason (a hint, never evidence): Prove the stated bound.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N2.2.

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

[NEW a05563bcd1d015e98]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The midpoint must project onto the $a\times b$ face, so projected density $O(\rho^{-2})$ gives $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-c_0L}$. Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C\log(2/\delta)$ proves \eqref{favorableCKTBd}. Endpoint comparison through the translated child gives $O(1)$ contributing parents by phase packing. Sum their bounds.


### Operation 7: add `new:frostman-prism-estimates` (Lemma N2.3)

Submitter's reason (a hint, never evidence): Prove the stated bound.

New lemma, label `frostmanPrismEstimates`, printed as Lemma N2.3.

[NEW a666ce5bfb663521c]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. If $A(s)$ holds, the lower bound at arbitrary convex Frostman error $F$ is $\gtrsim\delta^{s+\eps}/F$ at sufficiently small density loss. An $a^\eta$-dense family of bodies with John dimensions $a,b,1$ likewise has volume $\gtrsim a^\eps b^s/F$ for suitably small $\eta$.

[NEW a55ca684cad387b2b]
Constant changes of the ambient ball or radius are harmless after a fixed contraction and extension to centered unit segments. Indeed, keep a direction cap and one transverse slope--intercept color by incidence. A slope--intercept cell contains only boundedly many distinct longitudinal positions by the half-overlap condition. After contracting, extend each axis about its point closest to the center. For sufficiently small contraction, the original contracted tube is contained in this extension. Embedding the old tubes into the new transfers every convex count in the required direction, with a fixed-factor volume comparison. The cap and color retain a fixed fraction of entering shade incidence. The model directions and both true endpoints are controlled by the slope and intercept. A fixed coloring ensures essential distinctness. Use these centered models with the transported subshades. Use the entering $N,F,\lambda$ from before the normalization. Use $J=\lceil C F\rceil$ independent small translations and rotations about the center, with translation distribution uniform on a fixed ball and rotation distribution of bounded density on the rotation group. Translation gives expected count $O(N|K|)$ per copy in a convex test $K$ by following one representative point from each tube. Each copy contributes at most $O(FN|K|)$. A convex test with a positive count fits inside a John box with volume comparable to its own and shortest side at least $c\delta$. These boxes have a polynomial net obtained by rounding the center, orientation and three side lengths with mesh $c'\delta^2$ and enlarging by a fixed factor. Bernstein's inequality and a union bound give total count $O(\log(2/\delta) JN|K|)$ in every positive test. A fixed phase cell of transverse slope and intercept mesh $\delta$ sees a given moved tube with probability $O(\delta^4)$, since rotation controls the two directional components and translation the two intercept components. Within each copy it sees $O(1)$ tubes including longitudinal repetitions. The universal convex Katz--Tao constant of an essentially distinct family is $O(\delta^{-2})$: a test containing a tube has John sides $a,b,c\sim a,b,1$ with $a,b\gtrsim\delta$; group directions $d$ by a John component $|d_j|\ge1/\sqrt3$ and extrapolate to $x_j=0,1$. Components are bounded by box widths up to constants, so width $j$ is $\gtrsim1$ and both intercept rectangles have area $O(ab)$. Two $\delta$-meshes give $O((ab/\delta^2)^2)$ tubes including bounded axial repetitions. Thus tested volume is $O(\delta^{-2}|K|)$. A near-maximizer clipped to the ball has volume $v\gtrsim m|T|$ by the same count. Its thinnest slab gives $\ell N\sqrt v\gtrsim mv/|T|$. Thus $JN\delta^4=O(1)$ and a second Bernstein bound gives $O(\log(2/\delta))$ labels in each fine phase cell simultaneously. In each cell keep its highest-mass shade and choose a separated residue color by shade mass. The resulting labels are essentially distinct. Counting transported incidence with repetitions before selecting gives $\gtrsim J\lambda N\delta^2$ by the initial cap and color. At most $O(L)$ copies or labels compete per cell, so the selected mass is $\gtrsim J\lambda N\delta^2/L$. Since each label has volume $O(\delta^2)$ and there are at most $JN$ labels, this proves both the population and density bounds. Dividing the simultaneous convex count by the actual selected population gives $O(L^2/\lambda)$. The union of the copies has volume at most $J$ times the transported original union. Apply $A(s)$ to the final family, choosing the original density exponent small enough to absorb $L^2/\lambda$ and $\lambda/L$ into its input tolerances.

[NEW a38fdee1849a75a8e]
The arbitrary-error bound is $\cE(0,s)$ because $1/F\sim m^{-1}N|T|$. The shape bound gives $\cE(\sigma,s+\sigma)$ for $0<\sigma\le2/3$. Apply Proposition \ref{EiffF}. For the John shapes of shortest dimension $a$, the $\cF$ bracket including $D$ is at most a fixed inverse power $a^{-C}$. Indeed $m\gtrsim1$, positive slab volumes are at least a constant times $a^3$, and $D\leq\sqrt N$. The population is polynomial in $1/a$: round John centers, axes and side lengths on a polynomial mesh, then use fixed-scale convex-body packing in each common John chart. In that chart all bodies lie in a fixed ball and have volume bounded below, so a fixed support-function net bounds the number of essentially distinct bodies. Since $b^\sigma\ge a^\sigma$, take $(C+1)\sigma<\eps/2$ and use the $\cF$ estimate at loss $\eps/2$. This proves the claimed prism bound.


### Operation 8: add `new:induced-frostman-shade` (Lemma N2.4)

Submitter's reason (a hint, never evidence): Prove the stated bound.

New lemma, label `inducedFrostmanShade`, printed as Lemma N2.4.

[NEW a359663102c17164d]
\label{inducedFrostmanShade}
In a fixed ball consider at most $d^{-C_0}$ tubelets of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundDensityProduct}Let a fixed-depth nested partitioning hierarchy of physical round tube covers, rooted in a tube of unit radius, have fine individual shade density at least $\lambda$. At each step $i$, suppose the children of each parent have normalized shaded union at least $b_i$ for every shading of their family of density at least $c\lambda$, where $c>0$ is sufficiently small depending on the depth. Then the original shaded union has volume $\gtrsim\lambda^2\prod_i b_i$.

[NEW a0edd3359bd57ea46]
Partition by the dyadic density of the original $U$ in a fixed grid of cubes of side $a$ and choose a class of density $\Lambda$ by incidence. Cubes of density below a sufficiently small fixed power of $d$ may be discarded if all dimensions, entering density and population obey fixed power bounds in $d$: the number of cubes times their volume and maximal fine multiplicity then bound their total incidence. Delete groups whose shade density is below half the retained global average; this costs at most half the surviving incidence. In every other group the retained fine union lies in cubes of density $O(\Lambda)$ meeting its box. The total volume of those cubes is $O(|W|)$ by the shortest side. Hence any lower bound $q|W|$ for the refined local union gives $\Lambda\gtrsim q$. When $a$ is comparable to $L$, a single nonempty fine shade produces an induced shade of comparable volume in the box. Otherwise project the box onto its middle and long coordinates and scale them to a unit square. Every child axis projects with normalized length comparable to one. If $b$ is comparable to $L$, this follows from its small normal component; if $b$ is small compared with $L$, its long component in the normalized chart is bounded below. The normalized thickened tubelet projects into a strip of width $O(d/b)$ about its projected axis. Along the axis a shade of density $s$ occupies at least $cs$ of its normalized length by Fubini. Enlarging the planar projection by the image of a physical $a/10$ disk and clipping to the square gives area at least $csw$, where $w=a/b$: in the first case the scaled disk has both radii comparable to $w$, and in the second its middle-coordinate radius $w/10$ crosses the projected axis transversely. These enlarged shades have density $\gtrapprox_d\lambda$ on comparable $w\times1$ rectangles containing the projections. A planar convex test $K$ counting such rectangles, multiplied by the thin interval, counts their tubelets. Thus their absolute error is $O(Cn_Ww)$ by the relative test, with repetitions. Lemma \ref{cordobaLem} gives projected union area $\gtrapprox_d\lambda^2/C$. Above these points the physical $a$-neighborhood of the retained shade within $W$ has a thin-coordinate fiber of length $\gtrsim a$. Thus the induced shade $Y(W)=W\cap N_a(U_W')$ has the claimed density, with the dyadic and logarithmic losses absorbed by the subpower notation.

[NEW ac441b68987476bd4]
Every induced shade point lies within distance $a$ of a fine shade point in a selected grid cube, so its $O(a)$ ball contains that cube and sees original $U$-density $\gtrsim\Lambda$. Integrating over the union of induced shades and exchanging the order gives $|U|\gtrsim\Lambda|\bigcup_WY(W)|$, since each point of $U$ lies in at most the $O(a^3)$ volume of counting centers.

[NEW ad90b09871757429a]
Write $E$ for the fine union and $\delta$ for its tube radius. A fine tube meets $O(\delta^{-1})$ cubes of side $\delta$, so deleting fine points in cubes of $E$-density below $c\lambda$ costs each tube at most $O(c\lambda\delta^2)$. With $c$ small this preserves the individual floor up to a constant. Every surviving fine point sees $E$ at density $\gtrsim\lambda$ in a comparable fine ball. At a parent of radius $R$, partition into axial length-$R$ cells, including caps in the end cells. They have volume comparable to $R^3$. Suppose any half-incidence restriction of the child shades has union volume at least $b$ times the parent volume. Mark cells at density at least $b/2$. The unmarked cells cannot carry half the incidence by the bound. The marked union is a parent shade of density at least a fixed fraction of the entering average density, since each child contributes at most $O(R)$ of its full volume to any cell by its longitudinal speed. If every child shade point sees $E$ at density $L$ in a ball of child radius, integrating over the marked-cell child union gives $E$-density $\gtrsim Lb$ in comparable parent-radius balls at all marked points. In the exchanged integral each point is counted over at most the smaller ball volume. Ascending preserves the shade floor up to constants. Integration over the last shade gives $|E|\gtrsim\lambda^2\prod b_i$ for the successive relative bounds $b_i$.


### Operation 9: add `new:balanced-convex-gaps` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Prove the stated bound.

New lemma, label `balancedConvexGaps`, printed as Lemma N2.5.

[NEW a4e11c2dcd11796a8]
\label{balancedConvexGaps}
Fix $0<e'<e<1/20$ and $J_0=2+\lceil1/(ee')\rceil$. Given sufficiently separated increasing errors $\delta^{-\eta_j}$, $0\le j\le J_0+1$, and a seed loss $u$ much smaller than $\eta_0$, use either the convex Katz--Tao or Frostman test. A centered family with initial error $\delta^{-\eta_0}$ admits a balanced physical hierarchy on the mesh $r_i\asymp\delta^{i/M}$ for any sufficiently large fixed $M$, with nested separated endpoint-phase parents and balanced descendant loads. Using the adjacent larger radius for intermediate tests costs $\delta^{-O(1/M)}$. After refinement keeping $\delta^{O(J_0u)}$ of the labels, either it has the corresponding every-scale tests at error $\delta^{-e-O(J_0\eta_{J_0})}$, or there is a long middle gap of ratio $d\le\delta^e$. At step $j$ its coarse, middle and fine groups in their parent charts have errors $\delta^{-O(J_0\eta_j)}$. In the normalized middle chart, at every interior mesh radius in $[d^{1-e'},d^{e'}]$, any subpower restriction of the middle labels has upper error $>\delta^{-\eta_{j+1}/4}$ on the intermediate cover in the Katz--Tao case, or has that lower error in at least one intermediate parent in the Frostman case.

[NEW a865327ee7197cd71]
Use the centered normalization for a fixed narrow direction cap. Write an axis as $(z,v+zu)$ and choose the actual unit segment centered at its point nearest the origin. At radius $r$ use four-dimensional phase cubes of side $c r$ with $c$ a sufficiently small constant. At all radii of a fixed logarithmic mesh $r\sim\delta^{j/M}$ choose nested dyadic grids by rounding to dyadic sizes, and one separated residue color per level by fine-label count. The retained neighboring cells have center separation at least $100r$ after fixing the modulus. Use each cell's chosen axis and the centered radius-$r$ tube as parent. True endpoints differ by $O(cr)$ for assigned axes, so all assigned bodies at a finer mesh scale lie in that parent for small $\delta$. Endpoint comparison also excludes membership in a competing parent. The root is the unit-radius central tube. From the bottom up retain a common dyadic class of child counts at each level by retained descendant count, dropping whole subtrees and trimming to the lower endpoint of the selected class. This costs a subpower fraction at each of the finitely many levels. The resulting balanced branching relations hold under the affine parent charts up to fixed constants from the slope and intercept bounds. Testing a cover at a radius between mesh levels can use the adjacent larger level at cost $\delta^{-O(1/M)}$.

[NEW abfe4548a1aef9457]
A long adjacent ratio $d\leq\delta^e$ may be split at mesh ratios in $[d^{1-e'},d^{e'}]$. Every created logarithmic gap has length at least $ee'$ in units of $|\log\delta|$, bounding the number of splits by $J_0$. At step $j$ a coarse node qualifies if a restriction carrying $\delta^u$ of its leaves has intermediate Katz--Tao error at most $\delta^{-\eta_{j+1}/4}$, or, in the Frostman variant, has lower Frostman errors at most this threshold in all retained intermediate groups. Carry whole finer subtrees with the selected gap children. Split when qualifying nodes at a common interior radius carry $\delta^u$ of all leaves. This keeps at least $\delta^{2u}$ of them before balancing. For the new intermediate nodes, first keep a dyadic class of their selected fine-child loads by mass. Balance the selected tree bottom-up within dyadic branching classes, at subpower loss. At every previously installed level, the old nodes and the surviving nodes each have comparable leaf loads. The surviving node count is no larger than the old count, so the smallest surviving load is at least a constant times the global retained fraction of the largest old load. The same observation applies to the new middle level measured from the chosen dyadic class. Thus every affected relative test loses at most $\delta^{-O(u)}$ per split. In the Frostman variant the upper family inherits the relative test for the fine labels in its parent by assigning the comparable final loads to tested intermediate tubes; in the Katz--Tao variant the lower absolute test follows by restriction in the new parent chart. The errors fit the next tolerance and retention is $\delta^{O(J_0u)}$. Keeping whole fine shades after deleting initially lightly shaded labels preserves their density floor.

[NEW a9058d549da5e46be]
If all final gaps have ratio at least $\delta^e$, apply Lemma \ref{KTWSubMultiplicativeTubes} in the actual parent charts. It also multiplies the relative Frostman errors: for $n$ intermediate tubes of radius $r$ and $k$ fine children each, if $F_1,F_2$ are their relative errors then their absolute errors are $\sim F_1nr^2$ and $\sim F_2k(d/r)^2$ at fine radius $d$. Their product is $\sim F_1F_2nkd^2$, the Frostman normalization of the entire fine family. Balanced loads give the same bound up to the allowed subpower error. The next larger installed scale is within a factor $\delta^{-e}$ of every requested radius, so take $e$ small relative to the tolerance of Theorem \ref{WZThm52} or Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[NEW aa50efe6a168cca1f]
If a long gap remains at step $j$, the union of its qualifying coarse parents over interior mesh radii has at most $M\delta^u$ of all leaves. Discard that union; one selected remaining long gap retains a positive fraction. Subpower refinements made for shading at these two levels preserve the absence of qualifying subsets in each surviving coarse parent. Their retained middle count is compared to the count before final balancing and exceeds the qualification floor. For its normalized middle family the Katz--Tao version yields a high upper test on every interior coarse cover after any subpower multiscale refinement. In the Frostman version at least one intermediate group of any such cover has a high relative test, since a cover of subpower retained mass with all its local tests small would qualify for splitting. The remaining three adjacent tests (coarse, middle, fine) cost at most $\delta^{-O(J_0\eta_j)}$ by inheritance and composition. For guaranteed gains from the high-test threshold $\eta_{j+1}/4$, choose $\eta_j$ backwards below the tolerances and the gain supplied at the next threshold. The small global losses allow one fixed $u>0$ at the end.


### Operation 10: patch `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Disjoint assignments.

Removed by this operation (2 blocks):

[REMOVED b0249]
\begin{proof}
After pigeonholing, we can select a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ and a set $\mathcal{S}$ of essentially distinct $\delta\times b\times 1$ slabs with the following properties:
\begin{itemize}
	\item For each $T\in\tubes_1$ with corresponding slab $S(T)$, there is a slab $S\in\mathcal{S}$ comparable to $S(T)$. We denote this by $T\sim S$
	\item There is an integer $N$ so that each slab in $\mathcal{S}$, there are between $N$ and $2N$ tubes $T\in\tubes_1$ with $T\sim S$.
\end{itemize}
Abusing notation, we will replace each slab in $\mathcal{S}$ with its 10-fold dilate. Then
\begin{itemize}
\item[(i)] $\mathcal{S}$ covers $\tubes_1$,
\item[(ii)] $\#\tubes[S]\geq N$ for each $S\in\mathcal{S}$.
\item[(iii)] $\#\mathcal{S}\sim N^{-1}(\#\tubes_1)$.
\item[(iv)]The shading $Y(S)=S\cap\bigcup_{T\in\tubes}Y(T)$ is $\gtrsim \delta^{\eta}$ dense.
\end{itemize}
From Items (ii) and (iii) we conclude that
\[
\FS(\mathcal{S})\lesssim \FS(\tubes_1)\lessapprox_\delta\delta^{-\eta} \ell,
\]
and
\begin{equation}\label{boundCKTS}
\CKT(\mathcal{S}) \lesssim \CKT(\tubes_1)\frac{\#\mathcal{S}}{\#\tubes_1}\frac{|S|}{|T|}\lessapprox_\delta\delta^{-\eta}m\frac{\#\mathcal{S}}{\#\tubes}\frac{|S|}{|T|}.
\end{equation}
We would like to use Proposition \ref{EiffF} and apply the estimate $\cF(\sigma,\omega)$ to obtain a lower bound for the volume of $\bigcup Y(S)$. Before doing so, we should estimate the quantity $D$ from \eqref{defnOfD}. By  Remark~\ref{discussionOfDRemark}, Situation 2, and \eqref{boundCKTS}, we have

[REMOVED b0250]
\[
D\lesssim \Big( \sup_{S\in \mathcal{S}} \CKT(\mathcal{S}[N_b(S)])\Big)^{1/2}
\lessapprox_{\delta} \Big( \delta^{-\eta} m \frac{\#\mathcal{S}}{\#\tubes} \frac{|S|}{|T|} \Big)^{1/2}.
\]
If $\eta,\kappa>0$ are chosen sufficiently small depending on $\omega,\sigma,$ and $\eps$, then we can apply the estimate $\cF(\sigma,\omega)$ to conclude that
\begin{equation*}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| &\geq \Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big|\\
& \geq \kappa \delta^{\eps/2} b^{\omega}\CKT(\mathcal{S})^{-1}(\#\mathcal{S})|S|\Big(\CKT(\mathcal{S})^{-3/2}\FS(\mathcal{S})(\#\mathcal{S})|S|^{1/2}\Big)^{-\sigma} D^{-\sigma}\\
& \gtrapprox_\delta \kappa \delta^{\eps/2+2\eta} b^{\omega} m^{-1}(\#\tubes)|T|\Big(m^{-1}\ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma}\Big(m^{1/2} \frac{|S|}{|T|}\frac{(\#\mathcal{S})^{1/2}}{(\#\tubes)^{1/2}} D^{-1}\Big)^{\sigma}\\
& \gtrapprox_\delta \kappa \delta^{\eps/2+2\eta} b^{\omega} m^{-1}(\#\tubes)|T|\Big(m^{-1}\ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2}.\qedhere
\end{split}
\end{equation*}
\end{proof}


### Operation 11: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Close the infimum.

Removed by this operation (1 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.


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

[NEW a358285a88eb71fe1]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$ and call its shifts $\mathcal A$. Each output tube $R$ contains $A(T)/10$ for some $A\in\mathcal A$. Use $A(Y(T))/10$ as its shade $\tilde Y(R)$. Its volume is $10^{-3}|Y(T)|\gtrsim \delta^{2\eta}|R|$. For the theorem tolerance $\eta_W$, take $2\eta<\eta_W$. Then at radius $d=\delta/10$ the shades have density at least $d^{\eta_W}$ and the error $O_e(\delta^{-e})$ is at most $d^{-\eta_W}$ for small $\delta$.

[NEW a98d25abc6ab54e0b]
Since these shades lie in the contracted shifted unions,
\begin{equation*}
 \kappa\delta^{\eps/2}\le\Big|\bigcup_R\tilde Y(R)\Big|\le10^{-3}\#\mathcal A\Big|\bigcup_TY(T)\Big|.
\end{equation*}
Now $\#\mathcal A(\#\tubes)|T|\lesssim_e\delta^{-e}$. Hence \eqref{katzTaoEveryScaleStickyKakeyaIneq} holds since $\eps/2+e<\eps$. At bounded-below $\delta$ use one shade and packing.


### `inflateTubesToSlabsLem` (Lemma 5.17) after this entry, in full

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

[NEW a73b957e7ccf00d7b]
Put $U=\bigcup_TY(T)$, $N=\#\tubes$ and $u=|T|$. The unit ball meets a thickness-$\delta$ strip in volume $O(\delta)$, so $b\lesssim\delta^{-\eta}$. Shorten each width interval to length $\min(b,4)$ while keeping its intersection with the projection of the unit ball. This preserves $T$ and $S\cap U$, and costs at most $O(\delta^{-(\omega+\sigma/2)\eta})$ in the target.

[NEW a7fbd7ecb4552f750]
Assign one box per tube to a maximal separated net of boxes of these dimensions, using the distance given by translations and linear deviations in the box's rescaled coordinates. Enlarge the representatives by fixed factors to contain all assigned boxes and have fixed length large compared with their widths and center offsets. Their nonessential-overlap graph has bounded degree: half-volume overlap bounds each axial projection by a constant times the opposite side length by slicing, so all neighboring centers and orientations fit in a bounded region in rescaled coordinates. Separation bounds their number. Choose a color and a dyadic load class $[L,2L)$ carrying $N'\gtrapprox_\delta N$ tubes, using polynomial tube packing. For $J$ retained representatives of volume $v\sim\delta b$, $JL\sim N'$, where $b$ now denotes the shortened width. Shade them by $S\cap U$ and scale their common length to one by a similarity; the resulting family $\mathcal S$ lies in the unit ball, with density $\gtrsim\delta^\eta$.

[NEW a3ab8a8e7a5e1e415]
Each tested box contributes $L$ distinct assigned tubes, so $m_S:=\CKT(\mathcal S)\lesssim mv/(Lu)$ and $\ell_S:=\FS(\mathcal S)\lesssim\ell N/N'$. In the latter test, a nonempty normalized strip contains a box center in the central half-ball, so its volume is comparable to its width capped at one, controlling the strip clipped to the original ball under the fixed similarity. The convex test on $N_\rho(S)$ gives $D\lesssim\sqrt{m_S}$. If $\sigma=0$, $\cE(0,\omega)$ gives $A(\omega)$ and Lemma \ref{frostmanPrismEstimates} gives the prism bound. Otherwise use Proposition \ref{EiffF}. Both yield at loss $\eps/2$ the bound $\gtrsim\delta^{\eps/2}b^\omega J^{1-\sigma}v^{1-\sigma/2}m_S^{\sigma-1}\ell_S^{-\sigma}$. Substitute the test bounds and $JL\sim N'$, giving $\gtrsim\delta^{\eps/2}b^\omega m^{\sigma-1}(N')^{1-\sigma}u^{1-\sigma}v^{\sigma/2}(\ell N/N')^{-\sigma}$. Replace $N'$ by $N$ and absorb the logarithm and width truncation in the remaining loss by taking $\eta$ small.


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW a19dd16bacca05e2f]
Fix $\omega>0$. The admissible exponents of $\cD(\cdot,\omega)$ are nonempty by Proposition \ref{WolffHairbrush}. Their infimum is admissible since $\#\tubes\lesssim\delta^{-4}$ absorbs any small excess exponent in the arbitrary loss. If the infimum is positive, Propositions \ref{equivDE}, \ref{improvingProp} and the exponent trade lower it. Thus $\cD(0,\omega)$ holds.

[b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


## Obligations

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:translated-tree

Is the proof of the new unit `new:translated-tree` (operation above) a complete and correct proof of its statement?

### O-proof:new:local-translation-averaging

Is the proof of the new unit `new:local-translation-averaging` (operation above) a complete and correct proof of its statement?

### O-proof:new:frostman-prism-estimates

Is the proof of the new unit `new:frostman-prism-estimates` (operation above) a complete and correct proof of its statement?

### O-proof:new:induced-frostman-shade

Is the proof of the new unit `new:induced-frostman-shade` (operation above) a complete and correct proof of its statement?

### O-proof:new:balanced-convex-gaps

Is the proof of the new unit `new:balanced-convex-gaps` (operation above) a complete and correct proof of its statement?

### O-patch:inflateTubesToSlabsLem

Is the proof of `inflateTubesToSlabsLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:factorizationProp@b0635

The kept passage below (block b0635 of `frame:10`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

Old text of `factorizationProp`:

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

New text of `factorizationProp`:

[NEW aa37ba2ced03140e2]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/10$, supply a nonempty family of $\delta/10$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

Kept passage:

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.


### O-ref:factorizationProp@b0632

The kept passage below (block b0632 of `katzTaoEveryScaleStickyKakeyaThm`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.


### O-ref:factorizationProp@b0637

The kept passage below (block b0637 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0637]
We begin with a single-scale version of Proposition \ref{factorizationProp}. We first need the following definition.


### O-ref:favorableCKTBd@b0641

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0662 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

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

`WolffHairbrush` is defined in block b0035 of `WolffHairbrush` (Proposition 1.8), statement:

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-slab-overlap` (Lemma N1.2), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

`equivDE` is defined in block b0030 of `equivDE` (Proposition 1.6), statement:

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

`improvingProp` is defined in block b0032 of `improvingProp` (Proposition 1.7), statement:

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}
