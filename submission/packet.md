# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Convex scale estimates
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 085526f8eb130b65723d7f2f161d6495e447861bccc7629fa1faba0b54803b16 (depth 1), 4306 lines, 80 pages
- resulting state: 9794e7dfe35df044c598cf58ed5c5d12bd4d86ab830d049b98cc870805ab7974 (depth 2), 4156 lines, 77 pages
- cut: 150 lines (an entry must cut at least 54, one page)
- obligations: 22

## Operations

### Operation 1: add `new:frostman-prism-estimates` (Lemma N2.1)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New lemma, label `frostmanPrismEstimates`, printed as Lemma N2.1.

[NEW aff381d7b56517708]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense family of bodies with John dimensions $a,b,1$ has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

[NEW a44d627ed59d2ac3d]
Choose a narrow cap and separated slope--intercept residue class by shade mass, keeping the heaviest shade in each cell since longitudinal repetition is bounded. Contract and extend each axis about its nearest point to the origin, carrying the contracted shade inside its centered model. Tests on the models count their contracted originals. Use the entering $N,F,\lambda$ from before the normalization. Use $J=\lceil C F\rceil$ independent small translations and rotations about the center, with translation distribution uniform on a fixed ball and rotation distribution of bounded density on the rotation group. Translation gives expected count $O(N|K|)$ per copy in a convex test $K$ by following one representative point from each tube. Each copy contributes at most $O(FN|K|)$. A convex test with a positive count fits inside a John box with volume comparable to its own and shortest side at least $c\delta$. These boxes have a polynomial net obtained by rounding the center, orientation and three side lengths with mesh $c'\delta^2$ and enlarging by a fixed factor. Bernstein's inequality and a union bound give total count $O(\log(2/\delta) JN|K|)$ in every positive test. A fixed phase cell of transverse slope and intercept mesh $\delta$ sees a given moved tube with probability $O(\delta^4)$, since rotation controls the two directional components and translation the two intercept components. Within each copy it sees $O(1)$ tubes including longitudinal repetitions. The universal convex Katz--Tao constant of an essentially distinct family is $O(\delta^{-2})$: a test containing a tube has John sides $a,b,c\sim a,b,1$ with $a,b\gtrsim\delta$; group directions $d$ by a John component $|d_j|\ge1/\sqrt3$ and extrapolate to $x_j=0,1$. Components are bounded by box widths up to constants, so width $j$ is $\gtrsim1$ and both intercept rectangles have area $O(ab)$. Two $\delta$-meshes give $O((ab/\delta^2)^2)$ tubes including bounded axial repetitions. Thus tested volume is $O(\delta^{-2}|K|)$. A near-maximizer clipped to the ball has volume $v\gtrsim m|T|$ by the same count. Its thinnest slab gives $\ell N\sqrt v\gtrsim mv/|T|$. Thus $JN\delta^4=O(1)$ and a second Bernstein bound gives $O(\log(2/\delta))$ labels in each fine phase cell simultaneously. In each cell keep its highest-mass shade and choose a separated residue color by shade mass. The resulting labels are essentially distinct. Counting transported incidence with repetitions before selecting gives $\gtrsim J\lambda N\delta^2$ by the initial cap and color. At most $O(L)$ copies or labels compete per cell, so the selected mass is $\gtrsim J\lambda N\delta^2/L$. Since each label has volume $O(\delta^2)$ and there are at most $JN$ labels, this proves both the population and density bounds. Dividing the simultaneous convex count by the actual selected population gives $O(L^2/\lambda)$. The union of the copies has volume at most $J$ times the transported original union. Apply $A(s)$ to the final family, choosing the original density exponent small enough to absorb $L^2/\lambda$ and $\lambda/L$ into its input tolerances.

[NEW a38fdee1849a75a8e]
The arbitrary-error bound is $\cE(0,s)$ because $1/F\sim m^{-1}N|T|$. The shape bound gives $\cE(\sigma,s+\sigma)$ for $0<\sigma\le2/3$. Apply Proposition \ref{EiffF}. For the John shapes of shortest dimension $a$, the $\cF$ bracket including $D$ is at most a fixed inverse power $a^{-C}$. Indeed $m\gtrsim1$, positive slab volumes are at least a constant times $a^3$, and $D\leq\sqrt N$. The population is polynomial in $1/a$: round John centers, axes and side lengths on a polynomial mesh, then use fixed-scale convex-body packing in each common John chart. In that chart all bodies lie in a fixed ball and have volume bounded below, so a fixed support-function net bounds the number of essentially distinct bodies. Since $b^\sigma\ge a^\sigma$, take $(C+1)\sigma<\eps/2$ and use the $\cF$ estimate at loss $\eps/2$. This proves the claimed prism bound.


### Operation 2: add `new:induced-shades` (Lemma N2.2)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New lemma, label `inducedFrostmanShade`, printed as Lemma N2.2.

[NEW adf64b8ba4af120d5]
\label{inducedFrostmanShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundDensityProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.

[NEW a0edd3359bd57ea46]
Partition by the dyadic density of the original $U$ in a fixed grid of cubes of side $a$ and choose a class of density $\Lambda$ by incidence. Cubes of density below a sufficiently small fixed power of $d$ may be discarded if all dimensions, entering density and population obey fixed power bounds in $d$: the number of cubes times their volume and maximal fine multiplicity then bound their total incidence. Delete groups whose shade density is below half the retained global average; this costs at most half the surviving incidence. In every other group the retained fine union lies in cubes of density $O(\Lambda)$ meeting its box. The total volume of those cubes is $O(|W|)$ by the shortest side. Hence any lower bound $q|W|$ for the refined local union gives $\Lambda\gtrsim q$. When $a$ is comparable to $L$, a single nonempty fine shade produces an induced shade of comparable volume in the box. Otherwise project the box onto its middle and long coordinates and scale them to a unit square. Every child axis projects with normalized length comparable to one. If $b$ is comparable to $L$, this follows from its small normal component; if $b$ is small compared with $L$, its long component in the normalized chart is bounded below. The normalized thickened tubelet projects into a strip of width $O(d/b)$ about its projected axis. Along the axis a shade of density $s$ occupies at least $cs$ of its normalized length by Fubini. Enlarging the planar projection by the image of a physical $a/10$ disk and clipping to the square gives area at least $csw$, where $w=a/b$: in the first case the scaled disk has both radii comparable to $w$, and in the second its middle-coordinate radius $w/10$ crosses the projected axis transversely. These enlarged shades have density $\gtrapprox_d\lambda$ on comparable $w\times1$ rectangles containing the projections. A planar convex test $K$ counting such rectangles, multiplied by the thin interval, counts their tubelets. Thus their absolute error is $O(Cn_Ww)$ by the relative test, with repetitions. Lemma \ref{cordobaLem} gives projected union area $\gtrapprox_d\lambda^2/C$. Above these points the physical $a$-neighborhood of the retained shade within $W$ has a thin-coordinate fiber of length $\gtrsim a$. Thus the induced shade $Y(W)=W\cap N_a(U_W')$ has the claimed density, with the dyadic and logarithmic losses absorbed by the subpower notation.

[NEW ac441b68987476bd4]
Every induced shade point lies within distance $a$ of a fine shade point in a selected grid cube, so its $O(a)$ ball contains that cube and sees original $U$-density $\gtrsim\Lambda$. Integrating over the union of induced shades and exchanging the order gives $|U|\gtrsim\Lambda|\bigcup_WY(W)|$, since each point of $U$ lies in at most the $O(a^3)$ volume of counting centers.

[NEW ad90b09871757429a]
Write $E$ for the fine union and $\delta$ for its tube radius. A fine tube meets $O(\delta^{-1})$ cubes of side $\delta$, so deleting fine points in cubes of $E$-density below $c\lambda$ costs each tube at most $O(c\lambda\delta^2)$. With $c$ small this preserves the individual floor up to a constant. Every surviving fine point sees $E$ at density $\gtrsim\lambda$ in a comparable fine ball. At a parent of radius $R$, partition into axial length-$R$ cells, including caps in the end cells. They have volume comparable to $R^3$. Suppose any half-incidence restriction of the child shades has union volume at least $b$ times the parent volume. Mark cells at density at least $b/2$. The unmarked cells cannot carry half the incidence by the bound. The marked union is a parent shade of density at least a fixed fraction of the entering average density, since each child contributes at most $O(R)$ of its full volume to any cell by its longitudinal speed. If every child shade point sees $E$ at density $L$ in a ball of child radius, integrating over the marked-cell child union gives $E$-density $\gtrsim Lb$ in comparable parent-radius balls at all marked points. In the exchanged integral each point is counted over at most the smaller ball volume. Ascending preserves the shade floor up to constants. Integration over the last shade gives $|E|\gtrsim\lambda^2\prod b_i$ for the successive relative bounds $b_i$.


### Operation 3: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Use the stated bounds.

Removed by this operation (2 blocks):

[REMOVED b0134]
\begin{proof}
Let $W\subset\RR^3$ be a convex set with $\tubes[W]\neq\emptyset$. Replacing $W$ by $W\cap B(0,1)$ and then enlarging $W$ by a constant factor, we may assume that $W$ is a prism of dimensions $a\times b\times 2$. Since $\tubes_\rho$ covers $\tubes$, we have
\begin{equation}\label{decomposeTubesW}
\tubes[W]=\bigcup_{T_\rho\in\tubes_\rho}(\tubes[T_\rho])[W]=\bigcup_{T_\rho\in\tubes_\rho}\tubes[T_\rho\cap W].
\end{equation}
Observe that if $\tubes[T_\rho\cap W]\neq\emptyset$, then $T_\rho\cap W$ must contain a unit line segment, and thus $T_\rho\subset N_{3\rho}(W)$.

[REMOVED b0135]
Let $\tilde a =\min(a,\rho)$ and $\tilde b = \min(b,\rho)$. Observe that
\[
|N_{3\rho}(W)|\sim \big(\frac{\rho}{\tilde a}\big)\big(\frac{\rho}{\tilde b}\big) |W|,
\]
and thus
\begin{equation}\label{numberTubesN3rhoW}
\#\tubes_\rho[N_{3\rho}(W)]  \leq  \CKT(\tubes_\rho) \frac{|N_{3\rho}W|}{|T_\rho|} \lesssim \CKT(\tubes_\rho) \frac{|W|}{\tilde a \tilde b}.
\end{equation}
On the other hand, if $\tubes[T_\rho\cap W]$ is non-empty, then $T_\rho\cap W$ is a convex set of dimensions bounded by  $2\tilde a \times2 \tilde b \times 1$, and thus
\begin{equation}\label{numerRescaledTubesInRhoW}
\#\tubes[T_\rho\cap W] \lesssim \CKT(\tubes[T_\rho])\frac{|T_\rho\cap W|}{|T|}\lesssim \CKT(\tubes^{T_\rho})\frac{\tilde a\tilde b}{|T|}.
\end{equation}
\eqref{CKTTubesBd} now follows by combining \eqref{decomposeTubesW}, \eqref{numberTubesN3rhoW}, and \eqref{numerRescaledTubesInRhoW}.
\end{proof}


### Operation 4: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 5: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Use the stated bounds.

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


### Operation 6: add `new:translation-average` (Lemma N2.3)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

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


### Operation 7: patch `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Choose one class of the actual greedy maxima.

Removed by this operation (6 blocks):

[REMOVED b0081]
\begin{proof}[Proof of Proposition \ref{factoringConvexSetsProp}]
$\phantom{1}$\\
{\bf Step 1.}
Let $\mathcal{U}_0\subset\mathcal{U}$ be a set minimizing the quantity
\begin{equation}\label{eq: minUPrime}
\min_{\substack{\mathcal{U}'\subset \mathcal{U} \\ \mathcal{U}'\neq\emptyset}} \exp\Big[\Big(\log\frac{\# \mathcal{U}}{\# \mathcal{U}'}\Big)^2\Big]\ \CKT(\mathcal{U}').
\end{equation}

[REMOVED b0082]
Since $\CKT(\mathcal{U}_0)\geq 1$, we have
\[
\exp\Big[\Big(\log\frac{\# \mathcal{U}}{\# \mathcal{U}_0}\Big)^2\Big] \leq \exp\Big[\Big(\log\frac{\# \mathcal{U}}{\# \mathcal{U}_0}\Big)^2\Big]\ \CKT(\mathcal{U}_0)\leq \CKT(\mathcal{U})\leq \#\mathcal{U}.
\]
Re-arranging,
\begin{equation}\label{eq: lowerbdU0}
\# \mathcal{U}_0 \geq e^{-\sqrt{\log(\# \mathcal{U})}}(\# \mathcal{U}).
\end{equation}

[REMOVED b0083]
Observe that if $\mathcal{U}'\subset \mathcal{U}_0$ with $\# \mathcal{U}'\geq \frac{1}{2}(\#\mathcal{U}_0)$, then
\[
\exp\Big[\Big(\log\frac{2(\# \mathcal{U})}{\# \mathcal{U}_0}\Big)^2\Big]\ \CKT(\mathcal{U}') \geq \exp\Big[\Big(\log\frac{\# \mathcal{U}}{\# \mathcal{U}'}\Big)^2\Big]\ \CKT(\mathcal{U}') \geq \exp\Big[\Big(\log\frac{\# \mathcal{U}}{\# \mathcal{U}_0}\Big)^2\Big]\ \CKT(\mathcal{U}_0).
\]
Re-arranging and using \eqref{eq: lowerbdU0},
\begin{equation}\label{lowerBdOnCKTUPrime}
\CKT(\mathcal{U}') \geq \kappa_0 \CKT(\mathcal{U}_0),\quad \textrm{where}\ \kappa_0=  e^{-2\log 2 \sqrt{\log(\# \mathcal{U})}}.
\end{equation}

[REMOVED b0084]
\medskip

[REMOVED b0085]
\noindent{\bf Step 2.}
Select closed convex sets $W_1,W_2,\ldots$ in $\RR^n$ and sets $\mathcal{U}_1\supset\mathcal{U}_2\supset\ldots$ according to the following procedure. Beginning with $j=1$, we select $W_j$ to maximize\footnote{Since $\mathcal{U}$ is a finite set of compact sets, such a maximizer exists; however the proof would work equally well if we merely approximate the maximum within a constant factor.} the quantity $\#\mathcal{U}_{j-1}[W_j]/ |W_j|$. By the definition of $\CKT(\mathcal{U}_{j-1})$, we can select such a $W_j$ so that
\begin{equation}\label{sizeOfWmCalU}
\#\mathcal{U}_{j-1}[W_j] = \CKT(\mathcal{U}_{j-1})\frac{|W_j|}{|U|}.
\end{equation}
(Recall that $|U|$ is the volume of a set from $\mathcal{U}$; all such sets have identical volume). Define $\mathcal{U}_j = \mathcal{U}_{j-1}\backslash \mathcal{U}_{j-1}[W_j]$. Continue this process until $\# \mathcal{U}_j<\frac{1}{2}(\# \mathcal{U}_0)$.

[REMOVED b0086]
Let $\mathcal{W}_0 = \{W_1,\ldots,W_{j-1}\}$. Then
\begin{equation}\label{mostOfU0Kept}
\#\Big(\bigcup_{W\in\mathcal{W}_0}\mathcal{U}_0[W]\Big) = \# (\mathcal{U}_0 \backslash \mathcal{U}_j) >\frac{1}{2}(\# \mathcal{U}_0).
\end{equation}
Furthermore, for each $i=1,\ldots, j$, we have $\#\mathcal{U}_{i-1}\geq\frac{1}{2}(\#\mathcal{U}_{0})$, and hence by \eqref{sizeOfWmCalU} and \eqref{lowerBdOnCKTUPrime},
\begin{equation}\label{lowerBdWiCalUi}
\# \mathcal{U}_{i-1}[W_i] = \CKT(\mathcal{U}_{i-1})\frac{|W_i|}{|U|} \geq \kappa_0 \CKT(\mathcal{U}_0)\frac{|W_i|}{|U|}.
\end{equation}
Hence if $\mathcal{W}'\subset\mathcal{W}_0$, to compare $ \# \Big(\bigcup_{W_i\in\mathcal{W}'} \mathcal{U}_0[W_i] \Big) $ and $\sum_{W_i\in\mathcal{W}'} \# \mathcal{U}_0[W_i] $,
\begin{equation}\label{numberOfSetsComparable}
\begin{split}
\kappa_0\frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W_i\in\mathcal{W}'}|W_i|
&\leq \sum_{W_i\in\mathcal{W}'}\# \mathcal{U}_{i-1}[W_i]
= \# \Big(\bigsqcup_{W_i\in\mathcal{W}'} \mathcal{U}_{i-1}[W_i] \Big)\\
&\leq \# \Big(\bigcup_{W_i\in\mathcal{W}'} \mathcal{U}_0[W_i] \Big)
\leq \sum_{W_i\in\mathcal{W}'} \# \mathcal{U}_0[W_i]
\leq \frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W_i\in\mathcal{W}'}|W_i|.
\end{split}
\end{equation}
The  equality in \eqref{numberOfSetsComparable} uses the critical fact that if $i\neq i',$ then $\mathcal{U}_{i-1}[W_i]$ and $\mathcal{U}_{i'-1}[W_{i'}]$ are disjoint.
\medskip


### Operation 8: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Use the stated estimate.

Removed by this operation (1 blocks):

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 9: add `new:translated-tree` (Proposition N2.4)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New proposition, label `factorizationProp`, printed as Proposition N2.4.

[NEW aa37ba2ced03140e2]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/10$, supply a nonempty family of $\delta/10$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW ad24f604da81446b4]
Choose $2/J<\eps/2$ and $\eta=6\eta_0$ for input exponent $\eta_0$. The requested $\delta$ cover has radius at most $\delta^{1-\eta_0}$ and at most $O(\delta^{-4\eta_0})$ children per parent by direction and intercept packing with bounded longitudinal repetition. Lemma \ref{KTWSubMultiplicativeTubes} gives $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\le\delta^{-\eta}$. Take the covers requested at $\delta^{j/J}$ with actual radii $\rho_j$, and add the sole root at $\rho_0=1$ and leaves at $\rho_J=\delta$. Consecutive ratios tend to zero and their reciprocals are at most $\delta^{-2/J}$.

[NEW a566ec7bfb6866fec]
Link each active node to a parent sharing one contained leaf; discard nodes with no descendants. A child lies in the parent enlarged by $O(\rho_j)$ because its unit endpoints differ from those of the shared leaf by $O(\rho_j)$. Select dyadic branching classes bottom-up by descendant mass. Branching at level $j$ is comparable to $k_j$ with $\prod_j k_j\gtrapprox_\delta\#\tubes$ and $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ by the convex test on the enlarged parent. Apply Lemma \ref{findingGoodRotationManyFamilies} at each level with radius parameter $\rho_{j-1}$ and maximum branching $M_j$. It gives $A_j=\lceil\rho_{j-1}^2/(M_j\rho_j^2)\rceil$ translations of length at most $\rho_{j-1}/4$. Each translated sibling multiset has $\sim A_jk_j$ members and $\CKT\lessapprox_\delta\delta^{-2\eta}$. Keep directions and unit lengths, contract midpoints by $1/10$ and use radii $C_0\rho_j$ (or $\delta/10$ at leaves). Images whose intersection diameter exceeds $1/2$ have original axes separated by at most $O(\rho_j)$ in angle and transverse position. A test box of volume $O(\rho_j^2)$ bounds conflict degree by $\lessapprox_\delta\delta^{-2\eta}$. Greedy thinning leaves between $\gtrapprox_\delta\delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ siblings. At each retained image use the original descendants with its accumulated shifts. Parent and child unit endpoints differ by $O(\rho_{j-1})$ after the added shift, including their longitudinal positions. Contracting midpoints preserves scale bounds on offsets; the child fits in the enlarged parent for large $C_0$ using $\rho_j/\rho_{j-1}=o(1)$. The shifts sum to less than one, so midpoint contraction and the unit length put the images in the unit ball for small $\delta$. Sibling separation and containment in separated ancestors make the levels partition the leaves. A test containing an image dilates tenfold to contain the original translated tube. The local convex bounds therefore multiply to $\CKT\lessapprox_\delta\delta^{-2J\eta}$ at the leaves. Each radius-$\rho_j$ parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ descendants, and counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global convex bound by normalized descendant capacity gives local Frostman convex error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. The radius mesh costs at most a fixed factor times $\delta^{-2/J}$. Leaves contain the contracted original translated tubes. The number of shifts is at most $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ by the bounds on $k_j$. Choose $\eta_0$ small relative to $\eps,J$.


### Operation 10: patch `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Average a translated lattice and bound the tested line length by the short John dimension.

Removed by this operation (2 blocks):

[REMOVED b0175]
By Fubini, we can find a line segment $L\subset [0,\frac{a}{b\theta}]\times[0,1]\times[0,1]$ pointing in direction $v'$, with $|L\cap\phi_Q(E')|\geq|\phi_Q(E')|$; here the left $|\cdot|$ denotes one-dimensional Lebesgue measure, while the right $|\cdot|$ denotes three-dimensional Lebesgue measure. Let $y_1,\ldots,y_N$, $N\gtrsim \frac{b\theta}{a}|L\cap\phi_Q(E')| \gtrapprox_a \lambda \frac{b\theta}{a}$ be a $\frac{a}{b\theta}$-separated subset of $L\cap\phi_Q(E')$, and let
\[
\mathcal{S} = \big\{\phi_Q\big(P_{y_i}\cap B(x,b')\big)\colon i=1,\ldots,N\big\}.
\]
$\mathcal{S}$ is a set of convex subsets of $\RR^3$, each of which is comparable to a $\frac{a}{b\theta}\times 1\times 1$ slab. Each $S\in\mathcal{S}$ has a $\gtrapprox_a \lambda$-dense shading (the shading is the set $\phi_Q\big(Y(P_{y_i})\cap B(x,b')\big)$), so in particular the pair $(\mathcal{S},Y)_{\frac{a}{b\theta}\times 1\times 1}$ is $\gtrapprox_a\lambda$ dense.

[REMOVED b0176]
We claim that $\CKT(\mathcal{S})\lesssim 1$. To verify this, let $W\subset\RR^3$ be a convex set, and suppose $\#\{S\in\mathcal{S}\colon S\subset W\}=M$. We need to show that
\begin{equation}\label{boundOnM}
M\lesssim |W||S|^{-1}.
\end{equation}
 If $M=0$ there is nothing to prove. If $M=1$, then clearly $|W|\geq|S|$. Suppose instead that $M\geq 2$. Then $|W\cap L|\geq (M-1)\frac{a}{b\theta}\geq\frac{M}{2b\theta}\gtrsim M|S|$, since $W\cap L$ contains at least $M$ points on $L$ that are $\frac{a}{b\theta}$-separated. On the other hand, since $\mathcal{S}[W]$ is non-empty, we know that $W$ contains a $\frac{a}{b\theta}\times 1\times 1$ prism $S\in \mathcal{S}[W]$ whose normal direction makes angle $\leq\frac{1}{50}$ with the direction of $v$ (whose projection to the $(z_2, z_3)$-plane is $v'$, i.e.~the direction of $L$). Since $W$ is convex, $W$ contains the convex hull of $S\cup (W\cap L)$, which has three-dimensional volume $\gtrsim |W\cap L|\gtrsim M|S|$. Thus $|W|\gtrsim M|S|,$ which gives \eqref{boundOnM}.


### Operation 11: add `new:convex-gaps` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New lemma, label `balancedConvexGaps`, printed as Lemma N2.5.

[NEW aaf707ec2a10b7dd9]
\label{balancedConvexGaps}
Fix $0<e'<e<1/20$, $J_0=2+\lceil1/(ee')\rceil$, separated losses $\eta_0\ll\cdots\ll\eta_{J_0+1}$ and $u\ll\eta_0$. Use Lemma \ref{balancedPhaseMesh} at large fixed $M$ with either initial convex error $\le\delta^{-\eta_0}$. A $\delta^{O(J_0u)}$ refinement has the corresponding every-scale tests at error $\delta^{-e-O(J_0\eta_{J_0})}$, or balanced nested covers at radii $1,\theta,\tau,\delta$ with $d=\tau/\theta\le\delta^e$. In each of these three gaps, each child family in its parent chart has $\CKT$ in the upper-test version, or $\CFC$ in the lower-test version, at most $\delta^{-O(J_0\eta_j)}$ for some step $j\le J_0$. In a retained $\theta$ parent choose any whole $\tau$ subtrees with at least $\delta^u$ of its step-$j$ leaves and any inherited mesh ratio $v\in[d^{1-e'},d^{e'}]$. Their occupied $v$ ancestors in the $\theta$ chart have $\CKT>\delta^{-\eta_{j+1}/4}$ in the upper-test version. In the lower-test version some ancestor's retained $\tau$ family has $\CFC>\delta^{-\eta_{j+1}/4}$ in its own chart.

[NEW a43337e5932470d14]
Apply the physical phase mesh of Lemma \ref{balancedPhaseMesh} to the centered input with the prescribed $M$. Balance means the branching counts at each level can be made equal by trimming to the lower end of its dyadic range. A requested radius between mesh levels can use the adjacent larger level at cost $\delta^{-O(1/M)}$.

[NEW a7002c312f94737ff]
A long adjacent ratio $d\leq\delta^e$ may be split at mesh ratios in $[d^{1-e'},d^{e'}]$. Every created logarithmic gap has length at least $ee'$ in units of $|\log\delta|$, bounding the number of splits by $J_0$. At step $j$ a coarse node qualifies if a choice of whole finer subtrees carrying $\delta^u$ of its leaves has inherited-mesh Katz--Tao error at most $\delta^{-\eta_{j+1}/4}$, or, in the Frostman variant, has lower Frostman errors at most this threshold in all retained intermediate groups. Split when qualifying nodes at a common interior radius carry $\delta^u$ of all leaves. This keeps at least $\delta^{2u}$ of them before balancing. For the new intermediate nodes, first keep a dyadic class of their selected fine-child loads by mass. Balance the selected tree bottom-up within dyadic branching classes, at subpower loss. At every previously installed level, the old nodes and the surviving nodes each have comparable leaf loads. The surviving node count is no larger than the old count, so the smallest surviving load is at least a constant times the global retained fraction of the largest old load. The same observation applies to the new middle level measured from the chosen dyadic class. Thus every affected relative test loses at most $\delta^{-O(u)}$ per split. In the Frostman variant the upper family inherits the relative test for the fine labels in its parent by assigning the comparable final loads to tested intermediate tubes; in the Katz--Tao variant the lower absolute test follows by restriction in the new parent chart. The errors fit the next tolerance and retention is $\delta^{O(J_0u)}$. Keeping whole fine shades after deleting initially lightly shaded labels preserves their density floor.

[NEW a9058d549da5e46be]
If all final gaps have ratio at least $\delta^e$, apply Lemma \ref{KTWSubMultiplicativeTubes} in the actual parent charts. It also multiplies the relative Frostman errors: for $n$ intermediate tubes of radius $r$ and $k$ fine children each, if $F_1,F_2$ are their relative errors then their absolute errors are $\sim F_1nr^2$ and $\sim F_2k(d/r)^2$ at fine radius $d$. Their product is $\sim F_1F_2nkd^2$, the Frostman normalization of the entire fine family. Balanced loads give the same bound up to the allowed subpower error. The next larger installed scale is within a factor $\delta^{-e}$ of every requested radius, so take $e$ small relative to the tolerance of Theorem \ref{WZThm52} or Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[NEW a06dace0d8297b9a7]
At a remaining long gap, discard the $\theta$ parents qualifying at any of its at most $M$ interior radii, costing at most $M\delta^u$ of the leaves. Choose one such gap by leaf count. Each retained $\tau$ node belongs to its unique intermediate mesh ancestor. Keeping whole $\tau$ subtrees forms exactly an allowed split, with the same charts and leaf count as in the qualification test. Thus the stated error failure holds for every such choice meeting the threshold. Outside this gap compose the installed tests from the root to $\theta$ and from $\tau$ to the fine scale. Balance and the per-split errors give $\delta^{-O(J_0\eta_j)}$ throughout. Choose the stopping losses backwards to reserve the gains at the next threshold and take $u$ smaller than the final tolerance.


### Operation 12: remove `corFactoringSingleScale` (Corollary 10.8)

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


### Operation 13: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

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


### `KTWSubMultiplicativeTubes` (Lemma 4.12) after this entry, in full

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

[NEW a4b5fd045950bba64]
For bounded convex $W$ put $B=B(0,C\rho)$. By Brunn--Minkowski, $(1_W*1_B)^{1/3}$ is concave on $W+B$. Integrate on a half homothety about a maximum to get $\sup(1_W*1_B)\lesssim |W||B|/|W+B|$. A parent $R$ of any fine tube in $W$ lies in $W+B$ by endpoint comparison. Cover $R$ by $O(\rho^{-1})$ translates of $B$, giving $|R\cap W||W+B|\lesssim\rho^2|W|$. Sum the local convex tests on $R\cap W$ over parents counted in $W+B$.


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


### `factoringConvexSetsProp` (Proposition 4.6) after this entry, in full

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

[NEW a4451820cb305133b]
Let $N=\#\mathcal U$ and $v=|U|$ for an input body. If $N\le K$, a single body as both label and factor suffices. Otherwise repeatedly choose the closed convex hull $W$ of a nonempty remaining subfamily maximizing $v\#\mathcal U_{\rm rem}[W]/|W|$, assigning and removing every remaining body contained in it. Such a maximizer exists by finiteness, and these maximizing hulls lie in the unit ball. The successive maxima are nonincreasing and belong to $[1,N]$. Keep one class $[q,4q)$ by assigned count and write $\mathcal U_0$ for the disjoint union of its assigned groups $A_W$, $\mathcal W_0$ for its hulls, and $W_i$ for these hulls in their selected order. Put $\mathcal U_i=\mathcal U_0\setminus\bigcup_{j\le i} A_{W_j}$. The number of classes is at most $1+\log_4N\le e^{\sqrt{\log N}}$, by $e^x\ge1+x^2$ for $x\ge0$.
\begin{equation}\label{eq: lowerbdU0}
\#\mathcal U_0\ge e^{-\sqrt{\log N}}N.
\end{equation}
The first selected suffix gives $m=\CKT(\mathcal U_0)<4q$, while each selected load is at least $q|W|/v$. Put $\kappa_0=e^{-2\log 2\sqrt{\log N}}\le1/4$. Thus each selected load is at least $\kappa_0m|W|/v$. All labels are covered, so
\begin{equation}\label{mostOfU0Kept}
\#\bigcup_{W\in\mathcal W_0}\mathcal U_0[W]=\#\mathcal U_0.
\end{equation}
For every $\mathcal W'\subset\mathcal W_0$, the assigned groups are mutually disjoint and lie in their own hulls. The upper bound is the test for $\mathcal U_0$:
\begin{equation}\label{numberOfSetsComparable}
\kappa_0 m v^{-1}\sum_{W\in\mathcal W'}|W|
\le\sum_{W\in\mathcal W'}\# A_W
\le\#\bigcup_{W\in\mathcal W'}\mathcal U_0[W]
\le\sum_{W\in\mathcal W'}\#\mathcal U_0[W]
\le m v^{-1}\sum_{W\in\mathcal W'}|W|.
\end{equation}

[b0087]
\noindent {\bf Step 3}.
Each $W\in\mathcal{W}_0$ has a John ellipsoid whose axes have lengths $\ell_1,\ldots,\ell_n$. Since each  set $\mathcal{U}_0[W]$ is non-empty and each $U\in \mathcal{U}_0$ contains a ball of radius $\delta$, we have that $\ell_i\geq\delta$ for each $i$. Since the sets in $\mathcal{U}$ are contained in the unit ball, we may suppose that $\ell_i\leq 2$ for each $i$. Thus by dyadic pigeonholing and \eqref{mostOfU0Kept}, there exist $a_1,\ldots, a_n$ and a set $\mathcal{W}_1\subset\mathcal{W}_0$, so that the following two items hold:
\begin{enumerate}
	\item[(i)] Each $W\in\mathcal{W}_1$ has a John ellipsoid whose axes have lengths $\ell_1\leq \ell_2\ldots\leq \ell_n$ with $\ell_i\in [a_i/2, a_i).$
	\item[(ii)] \itemizeEqnVSpacing
\begin{equation}\label{mostOfUPreserved}
\#\Big(\bigcup_{W\in\mathcal{W}_1}\mathcal{U}_0[W]\Big)\geq (100|\log\delta|)^{-n}(\#\mathcal{U}_0).
\end{equation}
\end{enumerate}
Replace each $W$ by a congruent copy of $W_0$---an ellipsoid whose axes have lengths $a_1,\ldots,a_n$, and denote the corresponding set $\mathcal{W}_2$. Observe that \eqref{mostOfUPreserved} remains true with $\mathcal{W}_2$ in place of $\mathcal{W}_1$, and \eqref{numberOfSetsComparable} remains true for all sets $\mathcal{W}'\subset\mathcal{W}_2$, though the first inequality has been weakened by a factor of $2^{n}$ on the RHS. Define $\mathcal{U}_2 = \bigcup_{W\in\mathcal{W}_2}\mathcal{U}_0[W]$ (recall that a sequence sequence $\mathcal{U}_1,\mathcal{U}_2,\ldots$ was defined earlier, and hence $\mathcal{U}_2$ was previously defined, but this is a harmless abuse of notation); we have that the cardinality of $\mathcal{U}_2$ is bounded below by the RHS of \eqref{mostOfUPreserved}.

[b0088]
Since $\mathcal{U}_0[W]=\mathcal{U}_2[W]$ for all $W\in\mathcal{W}_2$, by applying  \eqref{numberOfSetsComparable}  (beginning with the final inequality, and then using the first few inequalities) with $\mathcal{W}'=\mathcal{W}_2$ we conclude that
\begin{equation}\label{pairCount}
\begin{split}
\#\{(U, W)\in \mathcal{U}_2&\times\mathcal{W}_2  \colon U\subset W\}
=\sum_{W\in\mathcal{W}_2}\# \mathcal{U}_0[W]\leq \frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W\in\mathcal{W}_2}|W|\\
& \leq 2^n \kappa_0^{-1}\#\Big(\bigcup_{W\in\mathcal{W}_2} \mathcal{U}_0[W] \Big) =  2^n\kappa_0^{-1}(\#\mathcal{U}_2).
\end{split}
\end{equation}
In the above estimate, \eqref{numberOfSetsComparable} was used to obtain the first and second inequalities, while the final equality follows from the definition of $\mathcal{U}_2$.

[b0089]
\medskip

[b0090]
\noindent{\bf Step 4}.
Construct the bipartite incidence graph $(\mathcal{I}, \mathcal{U}_2\times\mathcal{W}_2)$ whose edges consist of those pairs $(U,W)$ with $U\subset W$. This graph has the following properties:
\begin{itemize}
	\item[(i)] $\mathcal{I}$ has at most $2^n \kappa_0^{-1}(\#\mathcal{U}_2)$ edges.
	\item[(ii)] Each $U\in\mathcal{U}_2$ has at least one neighbour.
	\item[(iii)] Each $W\in\mathcal{W}_2$ has between $2^{-n}\kappa_0 \CKT(\mathcal{U}_0)|W_0| |U|^{-1}$ and $\CKT(\mathcal{U}_0)|W_0||U|^{-1}$ neighbours.
\end{itemize}

[b0091]
Note that Items (i) and (iii) imply that
\begin{equation}\label{upperBdOnCalW2}
\#\mathcal{W}_2 \leq 2^{2n} \kappa_0^{-2} \frac{(\#\mathcal{U}_2)|U|}{\CKT(\mathcal{U}_0)|W_0|}.
\end{equation}

[b0092]
We will construct an induced subgraph of $(\mathcal{I}, \mathcal{U}_2\times\mathcal{W}_2)$ as follows. First, remove all $U\in\mathcal{U}_2$ with more than $2^{n+1}\kappa_0^{-1}$ neighbours, and denote the resulting induced subgraph by $(\mathcal{I}_3, \mathcal{U}_3\times\mathcal{W}_2)$; by Items (i) and (ii),  we have $\#\mathcal{U}_3\geq\frac{1}{2}\#\mathcal{U}_2$, and $\#\mathcal{I}_3\geq \#\mathcal{U}_3$. Next, apply Lemma \ref{graphRefinementLemma} (iterated graph pruning) to $(\mathcal{I}_3, \mathcal{U}_3\times\mathcal{W}_2)$. Denote the resulting induced subgraph by  $(\mathcal{I}', \mathcal{U}' \times\mathcal{W})$.

[b0093]
\medskip

[b0094]
\noindent{\bf Step 5}.
We will verify that $\mathcal{U}'$ and $\mathcal{W}$ satisfy Conclusions (i)--(iv) of Proposition \ref{factoringConvexSetsProp}. For Conclusion (i), we have
\begin{align*}
\#\mathcal{U}'& \geq \frac{\kappa_0}{2^{n+1}}(\# \mathcal{I}') \geq \frac{\kappa_0}{2^{n+3}}(\# \mathcal{I}_3) \geq \frac{\kappa_0}{2^{n+3}}(\# \mathcal{U}_3) \geq   \frac{\kappa_0}{2^{n+4}}(\# \mathcal{U}_2) \geq  K^{-1}(\# \mathcal{U}),
\end{align*}
since $\#\mathcal{U}_2$ is bounded below by the RHS of \eqref{mostOfUPreserved};  $\#\mathcal{U}_0$ is bounded below by \eqref{eq: lowerbdU0};   and $K$ was defined in the statement of Proposition~\ref{factoringConvexSetsProp}.
\medskip

[b0095]
For Conclusion (ii), Since each $U\in\mathcal{U}'$ has at most $K$ neighbours in $(\mathcal{I}', \mathcal{U}'\times\mathcal{W})$, we have that $\mathcal{W}$ is a $K$-almost partitioning cover of $\mathcal{U}'$. It remains to verify \eqref{lotsOfUinW}. Since $\#\mathcal{U}'[W]\leq \CKT(\mathcal{U}') |W| |U|^{-1}$, it will then follow that $\mathcal{W}$ is a $K$-balanced cover of $\mathcal{U}'$. By Lemma \ref{graphRefinementLemma} followed by \eqref{upperBdOnCalW2}, for each $W\in\mathcal{W}$, we have
\begin{equation}\label{goodBdOnCalUPrimeW}
\begin{split}
\#\mathcal{U}'[W] &\geq \frac{1}{4}\Big(\# I_3\Big)\Big(\#\mathcal{W}_2\Big)^{-1} \geq \frac{1}{4}\Big(\frac{1}{2}\#\mathcal{U}_2 \Big)\Big(2^{-2n} \kappa_0^{2}\frac{\CKT(\mathcal{U}_0)|W_0|}{(\#\mathcal{U}_2)|U|}\Big)\\
& \geq \big(2^{-2n-4}\kappa_0^2\big) \CKT(\mathcal{U}_0)|W_0||U|^{-1}.
\end{split}
\end{equation}
Since $\mathcal{U}'\subset\mathcal{U}_0$, we have $\CKT(\mathcal{U}')\leq \CKT(\mathcal{U}_0)$.

[b0096]
\medskip

[b0097]
For Conclusion (iii), let $V\subset\RR^n$ be a convex set. Since each $U\in \mathcal{U}_3$ has at most $2^{n+1} \kappa_0^{-1}$ neighbours and $(\mathcal{I}', \mathcal{U}'\times \mathcal{W})$ is an induced subgraph of $(\mathcal{I}_3, \mathcal{U}_3\times \mathcal{W}_2)$,  each $U\in\mathcal{U}'$ is contained in at most $2^{n+1}\kappa_0^{-1}$ sets $\mathcal{U}'[W]$, we have
\begin{equation}\label{lowerBdUInV}
\begin{split}
\#\mathcal{U}'[V] & \geq 2^{-n-1}\kappa_0\sum_{W\in\mathcal{W}[V]}\#\mathcal{U}'[W] \geq \big(2^{-3n-5}\kappa_0^3\big) \CKT(\mathcal{U}_0)|W_0||U|^{-1}(\#\mathcal{W}[V]),
\end{split}
\end{equation}
where the final inequality used \eqref{goodBdOnCalUPrimeW}. On the other hand,
\begin{equation}\label{upperBdUInV}
\#\mathcal{U}'[V] \leq \CKT(\mathcal{U}')|V||W_0|^{-1}.
\end{equation}
Comparing \eqref{lowerBdUInV} and \eqref{upperBdUInV}, we see that $\#\mathcal{W}[V] \leq K|V||W_0|^{-1}$, as desired.

[b0098]
\medskip

[b0099]
Finally, for Conclusion (iv), let $W\in\mathcal{W}$ and let $V\subset W$ be a convex set. Then
\begin{equation}\label{UinsideSmallV}
\#(\mathcal{U}'[W])[V] \leq \#\mathcal{U}'[V] \leq \CKT(\mathcal{U}')|V| |U|^{-1}.
\end{equation}
Comparing \eqref{UinsideSmallV} and \eqref{lotsOfUinW} (which we verified  using  \eqref{goodBdOnCalUPrimeW}), we conclude that
\[
\#(\mathcal{U}'[W])[V] \leq K |V||W|^{-1} (\#\mathcal{U}'[W]).
\]
This is precisely the statement that $\CFC\big((\mathcal{U}')^W\big)\leq K.$
\end{proof}


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[b0348]
\begin{proof}
Using dyadic pigeonholing, we can select a number $\mu\geq 1$ and a $(\log 1/\delta)^{-1}$ refinement $(\tubes,Y_1)_\delta$ of $(\tubes,Y)$ with the property that $\#\{T\in\tubes\colon x\in Y_1(T)\}\sim\mu$ for each $x\in\bigcup_{T\in\tubes}Y_1(T)$. Apply Lemma \ref{findingGoodBroadness} to each point $x\in \bigcup Y_1(T)$. We obtain a scale $\rho_x\in[\delta,1]$, and a set of disjoint $\rho_x$ balls $\mathcal{B}_x$ (each ball in $\mathcal{B}_x$ is a subset of $S^2$). After further dyadic pigeonholing we can select the following:
\begin{itemize}
	\item A common scale $\rho$;
	\item Multiplicities $\nu \geq 1$ and $N\lesssim\rho^{-\boldsymbol{\beta}}$;
	\item A set $\mathcal{B}$ of $\rho$ balls (each ball in $\mathcal{B}$ is a subset of $S^2$), whose $100\rho$ neighbourhoods are disjoint;
	\item A $\gtrsim (\log 1/\delta)^{-1}$ refinement $(\tubes,Y_2)_\delta$ of $(\tubes,Y_1)_\delta$.
\end{itemize}
We can select the above numbers and sets so that the following property holds: for each $x\in \bigcup_{\tubes} Y_2(T)$, the set of unit vectors $\{\dir(T)\colon x\in Y_2(T)\}\subset S^2$ can be covered by a union of $N$ balls from $\mathcal{B}$, and for each such ball, we have that the set $B\cap \{\dir(T)\colon x\in Y_2(T)\}$ has cardinality $\nu$ and is broad with error $O(1)$ inside $B$.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[NEW a25d322d8433117da]
Let $d$ be the incidence fraction retained in the parent selection. At a point each old cap contributes to only $O(1)$ parent lists by endpoint comparison and phase packing; each parent sees $O(1)$ old caps. Drop lists below $c d\nu$, costing $O(cd\nu)$ per old cap and less than half the retained incidence for small $c$. Dividing the cap estimates by list size and using the relative slope map gives broadness $O(d^{-1})$. Total point count is $O(\rho^{-\boldsymbol\beta}\nu)$, which bounds the number of surviving parent lists by $O(d^{-1}\rho^{-\boldsymbol\beta})$.


### `OnePrismWithTangentPlanes` (Lemma 5.10) after this entry, in full

[b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}

[b0169]
\begin{proof}
The argument is similar in spirit to Wolff's hairbrush argument from \cite{Wol95}. After dyadic pigeonholing, we can select a number $\theta_1\in[\theta, 1]$ and a set $Y'_0(P_0)\subset Y_0(P_0)$ with $|Y'_0(P_0)|\gtrapprox_a |Y_0(P_0)|$ so that
\[
\sup_{P\in \mathcal{P}_Y(y)} \angle\big(\Pi(P_0),\Pi(P)\big)\sim\theta_1\quad\textrm{for each}\ y\in Y_0'(P_0).
\]
Applying Lemma \ref{everySetHasARegularShadingLem} (and further refining $Y_0'(P_0)$ by a factor of 2), we may suppose that $Y_0'(P_0)$ is regular.

[b0170]
Let $b'=b\frac{\theta}{\theta_1}$; note that $a\leq b'\leq b$. Divide $P_0$ into sub-prisms of dimensions $a\times b'\times b'$; we have that $\gtrapprox \lambda \frac{|P|}{a (b')^2}$ of these sub-prisms intersect $Y(P)$. Thus to obtain \eqref{nbhdMostlyFull}, it suffices to show that for each $x\in Y'(P_0)$, we have
\begin{equation}\label{localizedNBThetaNbhdBd}
\Big|N_{b \theta}\big(P_0 \cap B(x,b')\big) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^3 (b \theta)(b')^2.
\end{equation}

[b0171]
Fix a choice of $x\in Y'(P_0)$. Our goal is to show that \eqref{localizedNBThetaNbhdBd} holds for this choice of $x$. Let $E = Y'(P_0)\cap B(x,b')$. Since the shading $Y'(P_0)$ is regular, we have $|E|\gtrapprox_a \lambda a(b')^2$. For each $y\in E$, let $P_y\in\mathcal{P}_Y(y)$ be a prism with $\angle(\Pi(P_0),\Pi(P))\sim\theta_1$.

[b0172]
$B(x,b')\cap \bigcup_{y\in E}P_y$ is contained in a prism of dimensions comparable to $b\theta \times b'\times b'$ that is concentric with the $a\times b'\times b'$ prism $B(x,b')\cap P$; denote this $b\theta\times b'\times b'$ prism by $Q$. Then $\phi_Q(B(x,b')\cap P)$ is comparable to a prism of dimensions $\frac{a}{b\theta}\times 1\times 1$. For notational convenience, we will select coordinates so that this prism is given by $\tilde P = [0, \frac{a}{b\theta}]\times[0,1]\times[0,1]$.

[b0173]
For each $y\in E$, we have that $\phi_Q(B(x,b')\cap P_y)$ is comparable to a $\frac{a}{b\theta}\times 1\times 1$ prism, and each such prism intersects the $(z_2,z_3)$-plane with angle $\sim 1$, i.e.~the projection of the normal vector $v_y$ of this prism to the $(z_2,z_3)$ plane has magnitude $\gtrsim 1$.
Since the shading of each $P_y\in\mathcal{P}$ is regular, we have that $\phi_Q \big(Y(P_y)\cap B(x,b')\big)$ is a subset of the prism $\phi_Q \big(P_y\cap B(x,b')\big)$ that has density $\gtrapprox_a\lambda$.

[b0174]
After pigeonholing, we can select a set $E'\subset E$ with $|E'|\gtrsim|E|$, so that for each $y\in E'$, $\phi_Q\big(P_y\cap B(x,b')\big)$ is comparable to a $\frac{a}{b\theta}\times 1\times 1$ prism whose normal vector $v_y$ makes angle $\leq 1/100$ with some fixed unit vector $v$, and the projection of $v$ to the $(z_2,z_3)$ plane has magnitude $\gtrsim 1$. Let $v'$ be the projection of $v$ to the $(z_2,z_3)$ plane.

[NEW a04f2b9989b347d18]
Put $t=a/(b\theta)$. Since $\phi_Q(E')$ has volume $\gtrapprox_a\lambda t$ and transverse projection of area $O(t)$, Fubini gives a fiber $L$ in direction $v'$ whose retained intersection has length $\gtrapprox_a\lambda$. Identify $L$ with its length coordinate. Averaging the number of points of the shifted lattice $t\mathbb Z+s$ in the intersection over $0\le s<t$ gives a translate with $N\gtrapprox_a\lambda/t$ sample points $z_i$. Set $y_i=\phi_Q^{-1}(z_i)$, $S_i=\phi_Q(P_{y_i}\cap B(x,b'))$, and $Y(S_i)=\phi_Q(Y(P_{y_i})\cap B(x,b'))$. Use the multiset $\mathcal S$ of these slabs and shades, with volume comparable to $t$ and density $\gtrapprox_a\lambda$ by the preceding estimates.

[NEW ab7d5efd03c13d061]
Let $e$ be the unit direction of $L$. To count the slabs in a convex test $K$, first clip $K$ to the fixed normalized ball containing all the slabs. A positive test contains a slab with two John dimensions comparable to one, so the largest two John dimensions of $K$ are comparable to one. Write $w$ for its short John dimension; then $|K|\sim w$. If $w$ is below a sufficiently small absolute constant, its short normal makes angle $O(w)$ with the normal of that contained slab, because the slab contains a disk of radius comparable to one in its wide plane. Thus the short normal of $K$ has component $\gtrsim1$ along $e$, by the chosen normal sector. The $O(w)$ strip in that direction gives $|K\cap L|\lesssim w$. The same length bound holds at larger $w$ because $L$ is in a bounded ball. The separated attachments give $O(1+w/t)=O(w/t)$ contained slabs, using $w\gtrsim t$ from the contained slab. This proves $\CKT(\mathcal S)\lesssim1$.

[b0177]
Applying Lemma \ref{cordobaLem} (a Cordoba-type $L^2$ argument for slabs), we conclude that
\[
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big|\gtrapprox_a\lambda^2(\#\mathcal{S})|S| \gtrapprox_a \lambda^2\big(\lambda \frac{b\theta}{a}\big)\big(\frac{a}{b\theta}\big) = \lambda^3.
\]
To conclude the proof, we verify that
\begin{equation}
\begin{split}
\Big|N_{b \theta}\big(P_0 \cap B(x,b')\big) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big|
&\geq \Big|N_{b \theta}\big(P_0 \cap B(x,b')\big)\cap\bigcup_{y\in E'}Y(P_y)\Big|\\
&\geq (b\theta)(b')^2 \Big|\phi_Q\Big(B(x,b')\cap\bigcup_{y\in E'}Y(P_y)\Big)\Big|\\
&\geq (b\theta)(b')^2 \Big|\phi_Q\Big(B(x,b')\cap\bigcup_{i=1}^N Y(P_{y_i})\Big)\Big|\\
&\geq (b\theta)(b')^2 \Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrapprox_a \lambda^3 (b\theta)(b')^2.\qedhere
\end{split}
\end{equation}
This establishes \eqref{localizedNBThetaNbhdBd}, as desired.
\end{proof}


## Obligations

### O-proof:new:frostman-prism-estimates

Is the proof of the new unit `new:frostman-prism-estimates` (operation above) a complete and correct proof of its statement?

### O-proof:new:induced-shades

Is the proof of the new unit `new:induced-shades` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:translation-average

Is the proof of the new unit `new:translation-average` (operation above) a complete and correct proof of its statement?

### O-patch:factoringConvexSetsProp

Is the proof of `factoringConvexSetsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:translated-tree

Is the proof of the new unit `new:translated-tree` (operation above) a complete and correct proof of its statement?

### O-patch:OnePrismWithTangentPlanes

Is the proof of `OnePrismWithTangentPlanes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:convex-gaps

Is the proof of the new unit `new:convex-gaps` (operation above) a complete and correct proof of its statement?

### O-ref:mostOfU0Kept@b0087

The kept passage below (block b0087 of `factoringConvexSetsProp`) refers to `mostOfU0Kept`. That label was defined by text this entry removes and is now defined by the new block a4451820cb305133b of `factoringConvexSetsProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `mostOfU0Kept`:

[REMOVED b0086]
Let $\mathcal{W}_0 = \{W_1,\ldots,W_{j-1}\}$. Then
\begin{equation}\label{mostOfU0Kept}
\#\Big(\bigcup_{W\in\mathcal{W}_0}\mathcal{U}_0[W]\Big) = \# (\mathcal{U}_0 \backslash \mathcal{U}_j) >\frac{1}{2}(\# \mathcal{U}_0).
\end{equation}
Furthermore, for each $i=1,\ldots, j$, we have $\#\mathcal{U}_{i-1}\geq\frac{1}{2}(\#\mathcal{U}_{0})$, and hence by \eqref{sizeOfWmCalU} and \eqref{lowerBdOnCKTUPrime},
\begin{equation}\label{lowerBdWiCalUi}
\# \mathcal{U}_{i-1}[W_i] = \CKT(\mathcal{U}_{i-1})\frac{|W_i|}{|U|} \geq \kappa_0 \CKT(\mathcal{U}_0)\frac{|W_i|}{|U|}.
\end{equation}
Hence if $\mathcal{W}'\subset\mathcal{W}_0$, to compare $ \# \Big(\bigcup_{W_i\in\mathcal{W}'} \mathcal{U}_0[W_i] \Big) $ and $\sum_{W_i\in\mathcal{W}'} \# \mathcal{U}_0[W_i] $,
\begin{equation}\label{numberOfSetsComparable}
\begin{split}
\kappa_0\frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W_i\in\mathcal{W}'}|W_i|
&\leq \sum_{W_i\in\mathcal{W}'}\# \mathcal{U}_{i-1}[W_i]
= \# \Big(\bigsqcup_{W_i\in\mathcal{W}'} \mathcal{U}_{i-1}[W_i] \Big)\\
&\leq \# \Big(\bigcup_{W_i\in\mathcal{W}'} \mathcal{U}_0[W_i] \Big)
\leq \sum_{W_i\in\mathcal{W}'} \# \mathcal{U}_0[W_i]
\leq \frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W_i\in\mathcal{W}'}|W_i|.
\end{split}
\end{equation}
The  equality in \eqref{numberOfSetsComparable} uses the critical fact that if $i\neq i',$ then $\mathcal{U}_{i-1}[W_i]$ and $\mathcal{U}_{i'-1}[W_{i'}]$ are disjoint.
\medskip

New text of `mostOfU0Kept`:

[NEW a4451820cb305133b]
Let $N=\#\mathcal U$ and $v=|U|$ for an input body. If $N\le K$, a single body as both label and factor suffices. Otherwise repeatedly choose the closed convex hull $W$ of a nonempty remaining subfamily maximizing $v\#\mathcal U_{\rm rem}[W]/|W|$, assigning and removing every remaining body contained in it. Such a maximizer exists by finiteness, and these maximizing hulls lie in the unit ball. The successive maxima are nonincreasing and belong to $[1,N]$. Keep one class $[q,4q)$ by assigned count and write $\mathcal U_0$ for the disjoint union of its assigned groups $A_W$, $\mathcal W_0$ for its hulls, and $W_i$ for these hulls in their selected order. Put $\mathcal U_i=\mathcal U_0\setminus\bigcup_{j\le i} A_{W_j}$. The number of classes is at most $1+\log_4N\le e^{\sqrt{\log N}}$, by $e^x\ge1+x^2$ for $x\ge0$.
\begin{equation}\label{eq: lowerbdU0}
\#\mathcal U_0\ge e^{-\sqrt{\log N}}N.
\end{equation}
The first selected suffix gives $m=\CKT(\mathcal U_0)<4q$, while each selected load is at least $q|W|/v$. Put $\kappa_0=e^{-2\log 2\sqrt{\log N}}\le1/4$. Thus each selected load is at least $\kappa_0m|W|/v$. All labels are covered, so
\begin{equation}\label{mostOfU0Kept}
\#\bigcup_{W\in\mathcal W_0}\mathcal U_0[W]=\#\mathcal U_0.
\end{equation}
For every $\mathcal W'\subset\mathcal W_0$, the assigned groups are mutually disjoint and lie in their own hulls. The upper bound is the test for $\mathcal U_0$:
\begin{equation}\label{numberOfSetsComparable}
\kappa_0 m v^{-1}\sum_{W\in\mathcal W'}|W|
\le\sum_{W\in\mathcal W'}\# A_W
\le\#\bigcup_{W\in\mathcal W'}\mathcal U_0[W]
\le\sum_{W\in\mathcal W'}\#\mathcal U_0[W]
\le m v^{-1}\sum_{W\in\mathcal W'}|W|.
\end{equation}

Kept passage:

[b0087]
\noindent {\bf Step 3}.
Each $W\in\mathcal{W}_0$ has a John ellipsoid whose axes have lengths $\ell_1,\ldots,\ell_n$. Since each  set $\mathcal{U}_0[W]$ is non-empty and each $U\in \mathcal{U}_0$ contains a ball of radius $\delta$, we have that $\ell_i\geq\delta$ for each $i$. Since the sets in $\mathcal{U}$ are contained in the unit ball, we may suppose that $\ell_i\leq 2$ for each $i$. Thus by dyadic pigeonholing and \eqref{mostOfU0Kept}, there exist $a_1,\ldots, a_n$ and a set $\mathcal{W}_1\subset\mathcal{W}_0$, so that the following two items hold:
\begin{enumerate}
	\item[(i)] Each $W\in\mathcal{W}_1$ has a John ellipsoid whose axes have lengths $\ell_1\leq \ell_2\ldots\leq \ell_n$ with $\ell_i\in [a_i/2, a_i).$
	\item[(ii)] \itemizeEqnVSpacing
\begin{equation}\label{mostOfUPreserved}
\#\Big(\bigcup_{W\in\mathcal{W}_1}\mathcal{U}_0[W]\Big)\geq (100|\log\delta|)^{-n}(\#\mathcal{U}_0).
\end{equation}
\end{enumerate}
Replace each $W$ by a congruent copy of $W_0$---an ellipsoid whose axes have lengths $a_1,\ldots,a_n$, and denote the corresponding set $\mathcal{W}_2$. Observe that \eqref{mostOfUPreserved} remains true with $\mathcal{W}_2$ in place of $\mathcal{W}_1$, and \eqref{numberOfSetsComparable} remains true for all sets $\mathcal{W}'\subset\mathcal{W}_2$, though the first inequality has been weakened by a factor of $2^{n}$ on the RHS. Define $\mathcal{U}_2 = \bigcup_{W\in\mathcal{W}_2}\mathcal{U}_0[W]$ (recall that a sequence sequence $\mathcal{U}_1,\mathcal{U}_2,\ldots$ was defined earlier, and hence $\mathcal{U}_2$ was previously defined, but this is a harmless abuse of notation); we have that the cardinality of $\mathcal{U}_2$ is bounded below by the RHS of \eqref{mostOfUPreserved}.


### O-ref:numberOfSetsComparable@b0087

The kept passage below (block b0087 of `factoringConvexSetsProp`) refers to `numberOfSetsComparable`. That label was defined by text this entry removes and is now defined by the new block a4451820cb305133b of `factoringConvexSetsProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `numberOfSetsComparable`:

[REMOVED b0086]
Let $\mathcal{W}_0 = \{W_1,\ldots,W_{j-1}\}$. Then
\begin{equation}\label{mostOfU0Kept}
\#\Big(\bigcup_{W\in\mathcal{W}_0}\mathcal{U}_0[W]\Big) = \# (\mathcal{U}_0 \backslash \mathcal{U}_j) >\frac{1}{2}(\# \mathcal{U}_0).
\end{equation}
Furthermore, for each $i=1,\ldots, j$, we have $\#\mathcal{U}_{i-1}\geq\frac{1}{2}(\#\mathcal{U}_{0})$, and hence by \eqref{sizeOfWmCalU} and \eqref{lowerBdOnCKTUPrime},
\begin{equation}\label{lowerBdWiCalUi}
\# \mathcal{U}_{i-1}[W_i] = \CKT(\mathcal{U}_{i-1})\frac{|W_i|}{|U|} \geq \kappa_0 \CKT(\mathcal{U}_0)\frac{|W_i|}{|U|}.
\end{equation}
Hence if $\mathcal{W}'\subset\mathcal{W}_0$, to compare $ \# \Big(\bigcup_{W_i\in\mathcal{W}'} \mathcal{U}_0[W_i] \Big) $ and $\sum_{W_i\in\mathcal{W}'} \# \mathcal{U}_0[W_i] $,
\begin{equation}\label{numberOfSetsComparable}
\begin{split}
\kappa_0\frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W_i\in\mathcal{W}'}|W_i|
&\leq \sum_{W_i\in\mathcal{W}'}\# \mathcal{U}_{i-1}[W_i]
= \# \Big(\bigsqcup_{W_i\in\mathcal{W}'} \mathcal{U}_{i-1}[W_i] \Big)\\
&\leq \# \Big(\bigcup_{W_i\in\mathcal{W}'} \mathcal{U}_0[W_i] \Big)
\leq \sum_{W_i\in\mathcal{W}'} \# \mathcal{U}_0[W_i]
\leq \frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W_i\in\mathcal{W}'}|W_i|.
\end{split}
\end{equation}
The  equality in \eqref{numberOfSetsComparable} uses the critical fact that if $i\neq i',$ then $\mathcal{U}_{i-1}[W_i]$ and $\mathcal{U}_{i'-1}[W_{i'}]$ are disjoint.
\medskip

New text of `numberOfSetsComparable`:

[NEW a4451820cb305133b]
Let $N=\#\mathcal U$ and $v=|U|$ for an input body. If $N\le K$, a single body as both label and factor suffices. Otherwise repeatedly choose the closed convex hull $W$ of a nonempty remaining subfamily maximizing $v\#\mathcal U_{\rm rem}[W]/|W|$, assigning and removing every remaining body contained in it. Such a maximizer exists by finiteness, and these maximizing hulls lie in the unit ball. The successive maxima are nonincreasing and belong to $[1,N]$. Keep one class $[q,4q)$ by assigned count and write $\mathcal U_0$ for the disjoint union of its assigned groups $A_W$, $\mathcal W_0$ for its hulls, and $W_i$ for these hulls in their selected order. Put $\mathcal U_i=\mathcal U_0\setminus\bigcup_{j\le i} A_{W_j}$. The number of classes is at most $1+\log_4N\le e^{\sqrt{\log N}}$, by $e^x\ge1+x^2$ for $x\ge0$.
\begin{equation}\label{eq: lowerbdU0}
\#\mathcal U_0\ge e^{-\sqrt{\log N}}N.
\end{equation}
The first selected suffix gives $m=\CKT(\mathcal U_0)<4q$, while each selected load is at least $q|W|/v$. Put $\kappa_0=e^{-2\log 2\sqrt{\log N}}\le1/4$. Thus each selected load is at least $\kappa_0m|W|/v$. All labels are covered, so
\begin{equation}\label{mostOfU0Kept}
\#\bigcup_{W\in\mathcal W_0}\mathcal U_0[W]=\#\mathcal U_0.
\end{equation}
For every $\mathcal W'\subset\mathcal W_0$, the assigned groups are mutually disjoint and lie in their own hulls. The upper bound is the test for $\mathcal U_0$:
\begin{equation}\label{numberOfSetsComparable}
\kappa_0 m v^{-1}\sum_{W\in\mathcal W'}|W|
\le\sum_{W\in\mathcal W'}\# A_W
\le\#\bigcup_{W\in\mathcal W'}\mathcal U_0[W]
\le\sum_{W\in\mathcal W'}\#\mathcal U_0[W]
\le m v^{-1}\sum_{W\in\mathcal W'}|W|.
\end{equation}

Kept passage:

[b0087]
\noindent {\bf Step 3}.
Each $W\in\mathcal{W}_0$ has a John ellipsoid whose axes have lengths $\ell_1,\ldots,\ell_n$. Since each  set $\mathcal{U}_0[W]$ is non-empty and each $U\in \mathcal{U}_0$ contains a ball of radius $\delta$, we have that $\ell_i\geq\delta$ for each $i$. Since the sets in $\mathcal{U}$ are contained in the unit ball, we may suppose that $\ell_i\leq 2$ for each $i$. Thus by dyadic pigeonholing and \eqref{mostOfU0Kept}, there exist $a_1,\ldots, a_n$ and a set $\mathcal{W}_1\subset\mathcal{W}_0$, so that the following two items hold:
\begin{enumerate}
	\item[(i)] Each $W\in\mathcal{W}_1$ has a John ellipsoid whose axes have lengths $\ell_1\leq \ell_2\ldots\leq \ell_n$ with $\ell_i\in [a_i/2, a_i).$
	\item[(ii)] \itemizeEqnVSpacing
\begin{equation}\label{mostOfUPreserved}
\#\Big(\bigcup_{W\in\mathcal{W}_1}\mathcal{U}_0[W]\Big)\geq (100|\log\delta|)^{-n}(\#\mathcal{U}_0).
\end{equation}
\end{enumerate}
Replace each $W$ by a congruent copy of $W_0$---an ellipsoid whose axes have lengths $a_1,\ldots,a_n$, and denote the corresponding set $\mathcal{W}_2$. Observe that \eqref{mostOfUPreserved} remains true with $\mathcal{W}_2$ in place of $\mathcal{W}_1$, and \eqref{numberOfSetsComparable} remains true for all sets $\mathcal{W}'\subset\mathcal{W}_2$, though the first inequality has been weakened by a factor of $2^{n}$ on the RHS. Define $\mathcal{U}_2 = \bigcup_{W\in\mathcal{W}_2}\mathcal{U}_0[W]$ (recall that a sequence sequence $\mathcal{U}_1,\mathcal{U}_2,\ldots$ was defined earlier, and hence $\mathcal{U}_2$ was previously defined, but this is a harmless abuse of notation); we have that the cardinality of $\mathcal{U}_2$ is bounded below by the RHS of \eqref{mostOfUPreserved}.


### O-ref:numberOfSetsComparable@b0088

The kept passage below (block b0088 of `factoringConvexSetsProp`) refers to `numberOfSetsComparable`. That label was defined by text this entry removes and is now defined by the new block a4451820cb305133b of `factoringConvexSetsProp`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `numberOfSetsComparable`: printed under the first obligation for this label.)

Kept passage:

[b0088]
Since $\mathcal{U}_0[W]=\mathcal{U}_2[W]$ for all $W\in\mathcal{W}_2$, by applying  \eqref{numberOfSetsComparable}  (beginning with the final inequality, and then using the first few inequalities) with $\mathcal{W}'=\mathcal{W}_2$ we conclude that
\begin{equation}\label{pairCount}
\begin{split}
\#\{(U, W)\in \mathcal{U}_2&\times\mathcal{W}_2  \colon U\subset W\}
=\sum_{W\in\mathcal{W}_2}\# \mathcal{U}_0[W]\leq \frac{\CKT(\mathcal{U}_0)}{|U|}\sum_{W\in\mathcal{W}_2}|W|\\
& \leq 2^n \kappa_0^{-1}\#\Big(\bigcup_{W\in\mathcal{W}_2} \mathcal{U}_0[W] \Big) =  2^n\kappa_0^{-1}(\#\mathcal{U}_2).
\end{split}
\end{equation}
In the above estimate, \eqref{numberOfSetsComparable} was used to obtain the first and second inequalities, while the final equality follows from the definition of $\mathcal{U}_2$.


### O-ref:eq: lowerbdU0@b0094

The kept passage below (block b0094 of `factoringConvexSetsProp`) refers to `eq: lowerbdU0`. That label was defined by text this entry removes and is now defined by the new block a4451820cb305133b of `factoringConvexSetsProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `eq: lowerbdU0`:

[REMOVED b0082]
Since $\CKT(\mathcal{U}_0)\geq 1$, we have
\[
\exp\Big[\Big(\log\frac{\# \mathcal{U}}{\# \mathcal{U}_0}\Big)^2\Big] \leq \exp\Big[\Big(\log\frac{\# \mathcal{U}}{\# \mathcal{U}_0}\Big)^2\Big]\ \CKT(\mathcal{U}_0)\leq \CKT(\mathcal{U})\leq \#\mathcal{U}.
\]
Re-arranging,
\begin{equation}\label{eq: lowerbdU0}
\# \mathcal{U}_0 \geq e^{-\sqrt{\log(\# \mathcal{U})}}(\# \mathcal{U}).
\end{equation}

New text of `eq: lowerbdU0`:

[NEW a4451820cb305133b]
Let $N=\#\mathcal U$ and $v=|U|$ for an input body. If $N\le K$, a single body as both label and factor suffices. Otherwise repeatedly choose the closed convex hull $W$ of a nonempty remaining subfamily maximizing $v\#\mathcal U_{\rm rem}[W]/|W|$, assigning and removing every remaining body contained in it. Such a maximizer exists by finiteness, and these maximizing hulls lie in the unit ball. The successive maxima are nonincreasing and belong to $[1,N]$. Keep one class $[q,4q)$ by assigned count and write $\mathcal U_0$ for the disjoint union of its assigned groups $A_W$, $\mathcal W_0$ for its hulls, and $W_i$ for these hulls in their selected order. Put $\mathcal U_i=\mathcal U_0\setminus\bigcup_{j\le i} A_{W_j}$. The number of classes is at most $1+\log_4N\le e^{\sqrt{\log N}}$, by $e^x\ge1+x^2$ for $x\ge0$.
\begin{equation}\label{eq: lowerbdU0}
\#\mathcal U_0\ge e^{-\sqrt{\log N}}N.
\end{equation}
The first selected suffix gives $m=\CKT(\mathcal U_0)<4q$, while each selected load is at least $q|W|/v$. Put $\kappa_0=e^{-2\log 2\sqrt{\log N}}\le1/4$. Thus each selected load is at least $\kappa_0m|W|/v$. All labels are covered, so
\begin{equation}\label{mostOfU0Kept}
\#\bigcup_{W\in\mathcal W_0}\mathcal U_0[W]=\#\mathcal U_0.
\end{equation}
For every $\mathcal W'\subset\mathcal W_0$, the assigned groups are mutually disjoint and lie in their own hulls. The upper bound is the test for $\mathcal U_0$:
\begin{equation}\label{numberOfSetsComparable}
\kappa_0 m v^{-1}\sum_{W\in\mathcal W'}|W|
\le\sum_{W\in\mathcal W'}\# A_W
\le\#\bigcup_{W\in\mathcal W'}\mathcal U_0[W]
\le\sum_{W\in\mathcal W'}\#\mathcal U_0[W]
\le m v^{-1}\sum_{W\in\mathcal W'}|W|.
\end{equation}

Kept passage:

[b0094]
\noindent{\bf Step 5}.
We will verify that $\mathcal{U}'$ and $\mathcal{W}$ satisfy Conclusions (i)--(iv) of Proposition \ref{factoringConvexSetsProp}. For Conclusion (i), we have
\begin{align*}
\#\mathcal{U}'& \geq \frac{\kappa_0}{2^{n+1}}(\# \mathcal{I}') \geq \frac{\kappa_0}{2^{n+3}}(\# \mathcal{I}_3) \geq \frac{\kappa_0}{2^{n+3}}(\# \mathcal{U}_3) \geq   \frac{\kappa_0}{2^{n+4}}(\# \mathcal{U}_2) \geq  K^{-1}(\# \mathcal{U}),
\end{align*}
since $\#\mathcal{U}_2$ is bounded below by the RHS of \eqref{mostOfUPreserved};  $\#\mathcal{U}_0$ is bounded below by \eqref{eq: lowerbdU0};   and $K$ was defined in the statement of Proposition~\ref{factoringConvexSetsProp}.
\medskip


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

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

`balancedPhaseMesh` is defined in block a2ef5f51072016310 of `new:centered-phase-mesh` (Lemma N1.3), statement:

[a2ef5f51072016310]
\label{centeredTubeModels}
\label{balancedPhaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors and the Frostman slab error increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-overlap` (Lemma N1.4), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

## Statements the kept paragraphs of the patched proofs cite

`graphRefinementLemma`, block b0079 of `graphRefinementLemma` (Lemma 4.7):

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}

`findingGoodBroadness`, block b0341 of `findingGoodBroadness` (Lemma 7.8):

[b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`nbhdMostlyFull`, block b0181 of `prismsWithTangentPlanes` (Corollary 5.13):

[b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}
