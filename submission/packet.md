# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Canonical convex covers
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: the paper as published (state 994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c), 4715 lines, 88 pages
- resulting state: 81b4df24d428407ce7848e10bac8c87ab28cceb4f5ef71912f7bab3c2ef539d4 (depth 1), 4656 lines, 87 pages
- cut: 59 lines (an entry must cut at least 54, one page)
- obligations: 25

## Operations

### Operation 1: add `new:phase-mesh` (Lemma N1.1)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New lemma, label `centeredModels`, printed as Lemma N1.1.

[NEW a6405e23ca74ec46f]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

[NEW a1f154204295562cb]
To construct the models, choose a cap of aperture $1/1000$ by count, contract by $1/1000$ and extend the contracted units about their nearest axis points to length one. This keeps their contracted tubes inside the models. A separated color of fine slope--intercept cells retains a constant fraction, since essential distinctness bounds repetitions in each cell by longitudinal packing. The model center norms are at most $1/1000$. Tests containing models contain their contracted original tubes. This gives the absolute and relative convex estimates by scaling and the retained count. Carry the contracted input shades.

[NEW a223617159e08a98a]
For the mesh set $\delta_i=r_i$ and $N=M$. Use the fine family at level $N$ and a common radius-one root at level zero. In the narrow direction cap write the axis as $(z,v+zu)$ and use its true unit segment centered at the point nearest the origin. At intermediate level $i$ take dyadic phase cells of mesh comparable to $c\delta_i$, where $c>0$ is sufficiently small, with nested cell grids. A representative from each cell gives its centered radius-$\delta_i$ parent. Select separated residue colors at the finitely many levels by fine-label count. The retained cells at each level are separated by more than $100\delta_i$. Within a cell the true endpoints differ by $O(c\delta_i)$, so parents contain their finer children; the phase separation excludes any additional parent. Balance the tree from the bottom by child-count classes, keeping whole assigned subtrees. This gives the balanced partitioning mesh with subpower loss. In each round parent chart, the endpoint phase bounds give relative dimensions comparable to the radius ratios and preserve the branching counts.


### Operation 2: add `new:assigned-factors` (Proposition N1.2)

Submitter's reason (a hint, never evidence): Use maximal hull density and prune the owner graph.

New proposition, label `assignedFactoring`, printed as Proposition N1.2.

[NEW aace07ba07745f051]
\label{assignedFactoring}
Let $\mathcal U$ be a nonempty finite set of $N$ congruent convex bodies in the unit ball of $\mathbb R^3$, each containing a ball of radius $\delta>0$, and write $v$ for their common volume. Use $K=100^3e^{100\sqrt{\log(N/\delta)}}$. There are a subfamily $\mathcal U'$ and a congruent convex cover $\mathcal W$ with the following properties.
\begin{enumerate}[i)]
\item $\#\mathcal U'\ge N/K$.
\item The cover is $K$-balanced and $K$-almost partitioning, and
\[
\label{assignedLoads}
\#\mathcal U'[W]\ge K^{-1}\CKT(\mathcal U')|W|/v\qquad(W\in\mathcal W).
\]
\item The cover factors from above for the Katz--Tao convex test with error $K$.
\item The cover factors from below for the Frostman convex test with error $K$.
\end{enumerate}
 One can choose congruent rectangular factors in a fixed ball and an assignment of each retained whole label to a containing factor. The assigned counts are $K$-balanced and meet the minimum load in (ii); the assigned families have normalized Frostman error at most $K$.
If a convex body $R$ contains the entering labels, every rectangular factor lies in a fixed John dilation of $R$.
If $\CFC(\mathcal U)=1$ one may take the unit ball as the only factor, and if $\CKT(\mathcal U)=1$ one may take $\mathcal W=\mathcal U'=\mathcal U$.

[NEW aa6bba929bd9a8e07]
At $\CFC=1$ the single ball has the inherited tests and the required load since $\CKT(\mathcal U)=Nv$ by the defining relative test. At $\CKT=1$ the singleton factors contain only their own equal-volume label. Their upper test is the entering test and their local lower test follows from the John volume bound. For the rectangular construction with $N=1$ take the outer John rectangle; it costs at most $500$ in the volume and the tests. Assume $N\ge2$.

[NEW af364512a8b212e44]
Successively remove all labels in a convex hull maximizing count times $v$ divided by hull volume, among the remaining labels. Such hulls exist by finiteness, and the maximal densities decrease in $[1,N]$. Choose one joint class of factor-four density $[q,4q)$ and dyadic John semiaxes, by removed count. Put $m=4q$. At the first step of the class all selected labels are still present, so their convex upper error is at most $m$. The hulls own at least $m|H|/(4v)$ labels each. Enclose them in congruent rectangles with the common upper dyadic half-sides, merging identical rectangles with their whole disjoint assigned groups. John containment and the dyadic enlargements give $|W|\le500|H|$. When the hulls lie in $R$, each such rectangle lies in a fixed John dilate of $R$, since it lies in a fixed dilation of its own hull about a point of $R$. Thus with $B=2000$ each rectangle owns at least $m|W|/(Bv)$ labels.

[NEW a18e70567cab20e4b]
Let $N_1$ be the selected count before pruning. Each rectangle contains at most $m|W|/v$ labels, so total physical containment is at most $BN_1$. Remove labels in more than $4B$ rectangles. Apply Lemma \ref{graphRefinementLemma} to the remaining owned graph, retaining at least $3N_1/8$ labels with at least $3m|W|/(16Bv)$ per rectangle. The full loads lie between the owned counts and $m|W|/v$, which gives balance, almost partitioning and the required lower load.

[NEW a0a5534bbdbe15f83]
A convex test $V$ containing rectangles counts their disjoint owned loads, so the upper test of the labels gives $\sum_{W\subset V}|W|\le16B|V|$. Within one rectangle the ratio of the count in $V$ to either its full or its owned load is at most $16B|V|/|W|$. In the outer John chart this ratio of volumes changes by the fixed normalization $8\cdot3^{-3/2}$. These are the required two tests. For $u=\log(N/\delta)$ there are at most $1+u$ density and $3(1+u)$ choices per axis. Together with pruning they lose at most $81(1+u)^4\le81e^{8\sqrt u}\le K$, and all test and balance constants are at most $16B$.


### Operation 3: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Direct proof.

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


### Operation 4: add `new:translated-tree` (Proposition N1.3)

Submitter's reason (a hint, never evidence): Direct proof.

New proposition, label `factorizationProp`, printed as Proposition N1.3.

[NEW a420220fc6deb82af]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/1000$, supply a nonempty family of $\delta/1000$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW a9479331984f725a2]
Center the models by Lemma \ref{centeredModels} and take its balanced mesh $r_j\sim\delta^{j/J}$ with $2/J<\eps/2$. At any mesh level assign each representative through a fine descendant to an original covering tube of radius $r_j\lesssim q\lesssim r_j\delta^{-\eta_0}$. A cover owns $O((q/r_j)^4)$ representatives by phase packing. The assigned covers of a convex test fit its John box padded by $O(q)$ in the short directions and a fixed factor axially, by endpoint comparison after undoing the fixed contraction. The volume ratio is $O((q/r_j)^2)$, so the canonical absolute tests cost $O(\delta^{-5\eta_0})$, including at the fine radius. Put $\eta=6\eta_0$.

[NEW ad347e98ea4b39430]
Write $k_j$ for the common branching up to constants. A parent test gives $k_j\lesssim\delta^{-\eta}(r_{j-1}/r_j)^2$. Simultaneously translate sibling lists by Lemma \ref{findingGoodRotationManyFamilies} at loss $\eta$, using $A_j=\lceil r_{j-1}^2/(M_jr_j^2)\rceil$ shifts for maximum load $M_j\sim k_j$. Recenter axes after translation. This costs only constant factors in convex tests, by padding axially, so their absolute error is $\lessapprox_\delta\delta^{-2\eta}$. Select a separated phase color with separation greater than $100C_0r_j$ at each list. The convex test of an $O(r_j)$ phase cluster bounds conflicts by $\lessapprox_\delta\delta^{-2\eta}$. The surviving sibling counts are at least $\gtrapprox_\delta\delta^{2\eta}(r_{j-1}/r_j)^2$ and at most $\lessapprox_\delta\delta^{-\eta}(r_{j-1}/r_j)^2$.

[NEW a580f55af95f30367]
Use radius $C_0r_j$ at intermediate nodes and the fine model radius at leaves. Shifts along a path sum to less than $1/2$, so the centered output models lie in the unit ball and the fine models contain the contracted original translated segments with their radius neighborhoods. A child differs from its parent by $O(r_{j-1})$ in phase, so large fixed $C_0$ gives containment. The larger separation of distinct parents also separates their child lists. Transfer the absolute sibling tests by fixed padding to these larger models. Lemma \ref{KTWSubMultiplicativeTubes} bounds the local fine absolute tests by $\lessapprox_\delta\delta^{-2J\eta}$. The lower branching bounds give local populations at least $\gtrapprox_\delta\delta^{2J\eta}$ times normalized radius capacity, and balance costs $\lessapprox_\delta\delta^{-3J\eta}$. This gives the local Frostman tests at every mesh level, and the mesh misses any radius by at most $O(\delta^{-2/J})$. The copy count $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ follows by multiplying the upper population bounds and the original balanced branching. Take $\eta_0$ small relative to $\eps,J$.


### Operation 5: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Use the volume bound.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 6: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Direct proof.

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


### Operation 7: add `new:translate` (Lemma N1.4)

Submitter's reason (a hint, never evidence): Direct proof.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N1.4.

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

[NEW a05563bcd1d015e98]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The midpoint must project onto the $a\times b$ face, so projected density $O(\rho^{-2})$ gives $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-c_0L}$. Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C\log(2/\delta)$ proves \eqref{favorableCKTBd}. Endpoint comparison through the translated child gives $O(1)$ contributing parents by phase packing. Sum their bounds.


### Operation 8: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Use the volume bound.

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 9: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): Use the volume bound.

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


### Operation 10: add `new:prism-bound` (Lemma N1.5)

Submitter's reason (a hint, never evidence): Direct proof.

New lemma, label `prismBound`, printed as Lemma N1.5.

[NEW a75aa8e68eaf0472c]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$ suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}/F$ on nonempty $\delta^\eta$-dense tube families of arbitrary relative convex Frostman error $F$. Under $A(s)$, a nonempty $a^\eta$-dense essentially distinct family of affine images of round tubes or boxes of John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

[NEW aa9cd07202472c716]
The arbitrary-error bound is $\cE(0,s)$ because $1/F\sim m^{-1}N|T|$. By Lemma \ref{copyGain} the tube bracket is bounded below by a positive constant, so the same bound gives $\cE(\sigma,s+\sigma)$ for $0<\sigma\le2/3$. Apply Proposition \ref{EiffF}. For the John shapes of shortest dimension $a$, the $\cF$ bracket including $D$ is at most a fixed inverse power $a^{-C}$. Indeed $m\gtrsim1$, positive slab volumes are at least a constant times $a^3$, and $D\leq\sqrt N$. The population is polynomial in $1/a$: round the centers, generating segments and ellipsoid matrices of tubes, or the edge vectors of boxes, on a small $a$-mesh. These parameters are bounded. Bodies in one cell are Hausdorff-close relative to their shared inradius and therefore overlap by more than half. Since $b^\sigma\ge a^\sigma$, take $(C+1)\sigma<\eps/2$ and use the $\cF$ estimate at loss $\eps/2$. This proves the claimed prism bound.


### Operation 11: add `new:rectangular-product` (Lemma N1.6)

Submitter's reason (a hint, never evidence): Project marked hosts.

New lemma, label `prismProduct`, printed as Lemma N1.6.

[NEW a3bc3a9505c458781]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty essentially distinct rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a nonempty group of essentially distinct fine $\delta$-tubes of local relative error at most $F_{\rm in}$. Their total fine shade incidence is positive, with aggregate density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. A fine label may occur in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host. If each local restricted union has relative volume at least $B$ whenever its shade density is at least a fixed $\delta^w$, the bound is also $\gtrsim_\eps\delta^\eps b^s B/F_{\rm out}$ for $\eta$ sufficiently small compared to $w$.

[NEW ab49560734cc7da41]
Let $U$ be the fine union. Choose cubes of side $a$ of a common $U$-density $\Lambda$ by fine incidence. Polynomial bounds on cubes and tagged multiplicities follow from phase and box packing, so sufficiently low densities carry negligible incidence. Keep boxes above half the resulting mean density, so each kept box has density $\gtrapprox_\delta\delta^{O(\eta)}$ and the count fraction has the same lower bound. The restricted fine union occupies at most $C\Lambda|W|$ in any kept box and has density above $\delta^w$ for small $\eta$. Thus $\Lambda\gtrsim B$ in the optional case. Otherwise its John chart contains actual affine round tubes of widths $\delta/b,\delta/a,1$. Lemma \ref{prismBound} gives local relative volume $\gtrsim\delta^{\eps/4}(\delta/a)^s/F_{\rm in}$ at loss $\eps/16$, using an average shade when the shortest width exceeds $\delta^{\eps/100}$. For $a\ge\delta^{\eps/100}$ one box suffices in either case by $|W|\gtrsim a^2$ and $b^s/F_{\rm out}\lesssim1$.

[NEW a6b0f897a3587e72d]
Otherwise mark each host's length-$\rho$ axial cells that meet its selected fine shades. At most $O(\rho\delta^2)$ of one fine shade lies in a cell, so balance gives mean host density $\gtrapprox_\delta\delta^{O(\eta)}$ in each box. Project to its middle and long coordinates and divide the middle coordinate by $b$. Each projected axis has length comparable to one, by its long component when $b\ll1$ and its small short component otherwise. Enlarge the projected marks by the image of an $O(a)$ ball, of transverse width comparable to $w=a/b$ across each projected axis. The marked axial intervals project to length comparable to their total length, hence to the individual shade fraction. Thus the resulting shades in covering rectangles of width $w$ and length comparable to one have mean density $\gtrapprox_\delta\delta^{O(\eta)}$. A planar convex test containing these rectangles, pulled back and crossed with the short interval, counts their host tubes and gives absolute error $O(nw\delta^{-\eta})$ for $n$ hosts. Lemma \ref{cordobaLem} gives union area $\gtrapprox_\delta\delta^{O(\eta)}$. Reflect excess area across the projection rectangle sides. This decreases scaled distances to centers inside, with bounded multiplicity. Lift the clipped union by whole short fibers. This is a box shade within $O(a)$ of the marks.

[NEW a50401465e3e3cce0]
Every induced point sees the original $U$-density $\gtrsim\Lambda$ in an $O(a)$ ball, using the original cube of a fine witness for its mark. Reverse the incidence integral to obtain $|U|\gtrsim\Lambda$ times the induced box shade union. The outer error costs the reciprocal retained fraction. Lemma \ref{prismBound} at loss $\eps/16$ gives induced union volume $\gtrsim\delta^{\eps/4}b^s/F_{\rm out}$. Choose $\eta$ below the prism tolerances in both applications.


### Operation 12: add `new:shape-calibration` (Lemma N1.7)

Submitter's reason (a hint, never evidence): Calibrate the shape bracket.

New lemma, label `copyGain`, printed as Lemma N1.7.

[NEW a173f2ddaee638217]
\label{copyGain}
For a nonempty essentially distinct unit $\delta$-tube family in the unit ball, with $M=\CKT$, $\ell=\FS$ and $N$ labels, one has $M^{-3/2}\ell N\sqrt{|T|}\gtrsim1$.

[NEW a7eb327ec99f06d11]
Clip a test nearly attaining $M$ to the input ball. Its John widths are comparable to $a,b,1$, its volume is $v\sim ab$, and $a,b\gtrsim\delta$. For each choice of a dominant John component of the tube directions, the slopes and intercepts in the two transverse coordinates give two $\delta$ phase grids of area $O(ab)$. Longitudinal repetition is bounded by essential distinctness. Thus the test counts $O((ab/\delta^2)^2)$ tubes and $v\gtrsim M\delta^2$. Its thinnest slab gives $\ell N\sqrt v\gtrsim Mv/\delta^2$, proving the bound.


### Operation 13: add `new:profile` (Proposition N1.8)

Submitter's reason (a hint, never evidence): Direct proof.

New proposition, label `profile`, printed as Proposition N1.8.

[NEW adcc213bb7d3db275]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. Suppose for every $\theta>0$ some $h',\eta'>0$ give volume $\gtrsim\delta^{s-h'}/F$ for $\delta^{\eta'}$-dense unit tubes when $\max(F,M)\geq\delta^{-\theta}$. Here $F,M$ are the relative and absolute convex errors. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.

[NEW a4b0df2636db4eb58]
Let $\lambda_0=\delta^\eta$, $R=\delta^\nu$, and choose $\eps_0$ below the eventual gain. Use the fine balanced mesh of Lemma \ref{phaseMesh}, rebalanced after half-incidence restrictions. Keep a separated color of spatial $R$-cells by fine incidence. In each cell associate every incident fine label to a round tubelet about its axis with length comparable to $R$ and radius $O(\delta)$, containing the local shade. At relative phase scale $\delta/R$ in that cell, use centered padded representatives of common length and radius. Choose one dyadic original load $h$ across all phase classes by incidence. A heaviest shade in a class gives representative incidence at least the class incidence divided by its load. Delete representatives below density $\lambda_0^2$: even counting every original label per class this loses only $O(\lambda_0^2 N\delta^2)$, since each fine tube meets $O(1/R)$ cells. Keep a separated phase color by count. Each surviving representative has a shade floor and owns $\sim h$ original tube--cell pairs.

[NEW a613ff762578db9e7]
Factor the actual representatives inside each dilated cell by Proposition \ref{assignedFactoring}. Select a common dyadic width class by owned count, pad the factors to boxes of sides comparable to $a,b,R$, and color half-overlap by their convex upper test in fixed John dilates using Lemma \ref{ellipsoidLem}. Each cell uses its own balanced loads. Constant volume ratios preserve the tests. The representatives are their own round hosts. Lemma \ref{prismProduct} in each cell gives $|U\cap B|\gtrapprox_\delta\delta^{\eps_0}(\delta b/(Ra))^s\sum_{V\text{ in the cell}}|V|$, since the inverse outer relative error is at least a subpower multiple of the normalized total volume of boxes, and the inner and host errors are subpower with the indicated density floor. Take $\eta$ sufficiently small for this loss. Sum in $B$. Before the factorization the representatives carried $\gtrapprox_\delta\lambda_0 N/R$ original pairs, by the entering incidence and per-pair capacity $O(R\delta^2)$. The subsequent selections within this common load class keep a subpower fraction by count.

[NEW a653b7f2c19c38721]
Put $q=b/R$. Work at the nearest suitably larger mesh scales to $a$ and $q$; all constants and volume errors below can be absorbed by taking the logarithmic mesh sufficiently fine. Use the balanced ancestry of the profile input. Axes in $V$ meet a common $O(b)$ ball and have angular spread $O(q)$, so their global endpoint phases differ by $O(b+q)=O(q)$. Packing gives $O(1)$ $q$ parents per box. In each $q$ group shade the actual $a$ parents by their radius-$a$ sections of axial length comparable to $R$ near the assigned boxes. An original short piece inside $V$ has a comparable core on the common tubelet axis, and the $a$ parent differs by $O(a)$ there by true endpoint comparisons. Thus each such section lies in a fixed enlargement of $V$, with the fixed or mesh-width enlargement of its short side allowed. On any one $a$ parent the sections from separated $R$ cells have bounded overlap. Dividing the fine pair count by the balanced fine load gives $\gtrapprox_\delta\lambda_0 N_a/R$ distinct $a$-parent--cell pairs. Since each parent meets $O(1/R)$ cells, the sections give average shade density $\gtrapprox_\delta\lambda_0$. Keep $q$ parents above half that mean, a $\gtrapprox_\delta\lambda_0$ fraction by balance. Let $D_a=N_a a^2$ and $D_q=N_q q^2$ be the balanced population-volumes, $F_P$ the relative Frostman error of the $a$ parents in a $q$ parent $P$, and $M_P$ their normalized absolute upper error. Balanced upward inheritance gives the same global Frostman bound for the $a$ family. Dividing this global count by the common $a$-population per $q$ parent gives $F_P\lessapprox_\delta F_0D_q$. Also $M_P\gtrsim D_a/D_q$ by the ambient test in the normalized chart. The ratio $a/q\leq R$ is at most $\delta^{\nu/2}$ after fine mesh rounding. If one error exceeds $\delta^{-\xi/4}$, use the large-error gain at $\xi/8$ to obtain local relative volume $\gtrapprox_\delta\delta^{-h}(a/q)^s/(F_0D_q)$ using $\delta\lesssim a/q\le\delta^{\nu/2}$ to transfer the threshold and density. If neither does and $D_q\ge\delta^{-\xi/2}$, $A(s)$ gives the same bound at smaller $h$ by $F_P\le\delta^{-\xi/4}$. If $D_a\ge\delta^{-\xi}$ and $D_q<\delta^{-\xi/2}$ the lower bound on $M_P$ forces the first case. Sum with weights $q^2$ over the retained fraction of $q$ parents and absorb $\lambda_0/F_0$ into the gain. The assigned boxes, enlarged by the mesh-width factors, contain the coarse shades just counted, and a box is charged in only boundedly many $q$ parents. Therefore if either $a$ or $q$ is in the intermediate range, $\sum_V|V|\gtrapprox_\delta\delta^{-h}(a/q)^s$ for some $h>0$. If neither is in the range, then $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$, because always $a\lesssim R$ and $q\gtrsim\delta/R$. All original fine labels incident to a given box are contained in a test of dimensions $O(a/R),O(b/R),O(1)$ by prolonging their short axes. Its volume is $O(|V|/R^3)$. The global Frostman test bounds this box's label count by $O(F_0N|V|/R^3)$. The $\gtrapprox_\delta\lambda_0 N/R$ pairs then give $\sum_V|V|\gtrapprox_\delta\lambda_0R^2/F_0$. In the first case multiply by $\delta^{\eps_0}(\delta q/a)^s$; the loss $\eps_0$ is below the fixed gain. In the other case the resulting volume is at least $\gtrapprox_\delta\delta^{\nu(s+2)+\eps_0}\lambda_0/F_0$. Since $\nu=s/(20(1+s))$, this again gains over $\delta^s$. Take $h$ below both fixed gains and the entering tolerances sufficiently small.


### Operation 14: add `new:convex-gaps` (Lemma N1.9)

Submitter's reason (a hint, never evidence): Direct proof.

New lemma, label `convexGaps`, printed as Lemma N1.9.

[NEW a40646d0da9523e30]
\label{convexGaps}
Fix $0<e'<e<1/20$, $J_0=2+\lceil1/(ee')\rceil$, separated losses $\eta_0\ll\cdots\ll\eta_{J_0+1}$ and $u\ll\eta_0$. Use Lemma \ref{phaseMesh} at large fixed $M$ with either initial convex error $\le\delta^{-\eta_0}$. A subfamily retaining at least a $\delta^{O(J_0u)}$ fraction of fine labels has the corresponding every-scale tests at error $\delta^{-e-O(J_0\eta_{J_0})}$, or balanced nested covers at radii $1,\theta,\tau,\delta$ with $d=\tau/\theta\le\delta^e$. In each of these three gaps, each child family in its parent chart has $\CKT$ in the upper-test version, or $\CFC$ in the lower-test version, at most $\delta^{-O(J_0\eta_j)}$ for some step $j\le J_0$. In a retained $\theta$ parent choose any whole $\tau$ subtrees with at least $\delta^u$ of its retained leaves and any inherited mesh ratio $v\in[d^{1-e'},d^{e'}]$. Their occupied $v$ ancestors in the $\theta$ chart have $\CKT>\delta^{-\eta_{j+1}/4}$ in the upper-test version. In the lower-test version some ancestor's retained $\tau$ family has $\CFC>\delta^{-\eta_{j+1}/4}$ in its own chart.

[NEW afb5881d689ba76f6]
Use the mesh of Lemma \ref{phaseMesh}, trimming each branching class to its lower dyadic endpoint. Split a gap $d\le\delta^e$ at an inherited ratio in $[d^{1-e'},d^{e'}]$ if parents carrying $\delta^u$ of all leaves admit allowed subtree selections contradicting the stated strict failure test at that ratio. Every split makes gaps of logarithmic length at least $ee'$ in units of $|\log\delta|$, so there are at most $J_0$ splits.

[NEW aa3b56d90b420adf5]
The split keeps $\delta^{2u}$ of all leaves before balancing. At the inserted level keep one class of selected child loads, then balance bottom-up at subpower loss. At each old level the new node count is no larger than the old one, so comparable loads before and after imply that every surviving load keeps at least the global retained fraction up to constants. The inserted class gives the same comparison there. Thus restriction costs $\delta^{-O(u)}$ in every relative test. The upper family in a Frostman split inherits the previous relative test by balanced-cover inheritance, Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A). In a Katz--Tao split the lower families inherit by restriction. This fits the next tolerance and keeps $\delta^{O(J_0u)}$ of the leaves.

[NEW a5d035899e71cf343]
Compose absolute tests by Lemma \ref{KTWSubMultiplicativeTubes} in the round charts. Relative tests also compose: each absolute error is its relative error multiplied by child count times squared radius ratio. Those population-volumes multiply to the fine count times the squared full ratio by balance. If all installed gaps are short, the next larger radius costs at most $\delta^{-e-O(1/M)}$ in scale, giving the asserted every-scale errors.

[NEW ab9799fb91053f49a]
Otherwise choose a long unsplit gap. At each of its at most $M$ permitted test scales, qualifying parents carry less than $\delta^u$ of the leaves. Remove their whole $\theta$ fibers, losing at most $M\delta^u$. The local counts within the surviving fibers are precisely the ones tested at stopping, so every allowed subtree selection fails the test. Compose the tests outside the gap, with $1/M\ll\eta_0$. All selections carry the whole shades of the retained fine labels.


### Operation 15: add `new:cordoba-overlap` (Lemma N1.10)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New lemma, label `cordobaLem`, printed as Lemma N1.10.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ab91d8988b8ebd81a]
Fix $S\subset N_{C\delta}(H)$. The slabs $V$ meeting $S$ lie in a ball $B$ of bounded radius. Those with $|V\cap S|/|V|\geq t>0$ are in $B\cap N_{C_nC\delta/t}(H)$ by Lemma \ref{ellipsoidLem}. The convex test gives total volume $O(m\min(1,\delta/t))$. Integrate in $t\in(0,1]$ to obtain $\sum_V|V\cap S|\lesssim m|S|(1+|\log\delta|)$. Summing this controls the squared $L^2$ norm of $\sum_S1_{Y(S)}$. Cauchy--Schwarz on its support gives \eqref{cordobaEstimate}, since its integral is at least $\lambda\sum_S|S|$.


### Operation 16: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): The direct proofs supply its uses.

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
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

[NEW a1e9195e0b230833c]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$. The contracted shades have density $\gtrsim\delta^{2\eta}$, so the theorem gives union $\gtrsim\delta^{\eps/2}$ for small $\eta,\delta$. Undo contraction and divide by the translation count. At bounded-below $\delta$, one shade and packing suffice.


## Obligations

### O-proof:new:phase-mesh

Is the proof of the new unit `new:phase-mesh` (operation above) a complete and correct proof of its statement?

### O-proof:new:assigned-factors

Is the proof of the new unit `new:assigned-factors` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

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

### O-proof:new:shape-calibration

Is the proof of the new unit `new:shape-calibration` (operation above) a complete and correct proof of its statement?

### O-proof:new:profile

Is the proof of the new unit `new:profile` (operation above) a complete and correct proof of its statement?

### O-proof:new:convex-gaps

Is the proof of the new unit `new:convex-gaps` (operation above) a complete and correct proof of its statement?

### O-proof:new:cordoba-overlap

Is the proof of the new unit `new:cordoba-overlap` (operation above) a complete and correct proof of its statement?

### O-ref:cordobaLem@b0229

The kept passage below (block b0229 of `aLLbProp`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-overlap`. Does the passage still hold, read with the new text in place of the old?

Old text of `cordobaLem`:

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}

New text of `cordobaLem`:

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Kept passage:

[b0229]
Our next task is to show that $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $\delta^{O(\eta)}$ dense. The argument is shown in Figure \ref{thinTubesFatTubesBoxFig}. Fix $W\in\mathcal{W}$. Since $(\tubes_1^W,Y_1^W)$ is $\gtrapprox \delta^{O(\eta)}$ dense, we can select a refinement so that each $T\in\tubes_1[W]$ satisfies $|Y_1(T)|\gtrapprox\delta^{O(\eta)}|T|$. After pigeonholing, we can select a set $\tubes_a$ of essentially distinct $a$-tubes that form a $\approx_\delta 1$ balanced cover of $\tubes_1[W]$. Since $(\tubes_1^W,Y_1^W)$ satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$, we have that $\tubes_a$  satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. The shading $Y_a(T_a)=T_a\cap N_a\big(\bigcup_{T\in\tubes[W]}Y_1(T)\big)$ is $\approx_\delta \delta^{O(\eta)}$ dense. Applying Lemma \ref{cordobaLem} to $(\tubes_a^W, Y_a^W)_{a/b\times 1\times 1}$ and then undoing the scaling $\phi_W$, we conclude that
\[
\Big| W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big)\Big| \geq \Big|\bigcup_{T_a\in\tubes_a}Y_a(T_a)\Big|\gtrapprox_\delta\delta^{O(\eta)}|W|.
\]


### O-ref:cordobaEstimate@b0159

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaEstimate`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-overlap`. Does the passage still hold, read with the new text in place of the old?

Old text of `cordobaEstimate`:

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}

New text of `cordobaEstimate`:

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Kept passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-ref:cordobaLem@b0159

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

Kept passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-ref:cordobaLem@b0177

The kept passage below (block b0177 of `OnePrismWithTangentPlanes`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

Kept passage:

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


### O-ref:cordobaLem@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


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

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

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

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}
