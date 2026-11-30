# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: A direct gain from occupied cells
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state d891ac57b841692ee4e62f9951c1de7ba53f5d2600ab9aac19c00d0bde384471 (depth 4), 2966 lines, 55 pages
- resulting state: fce6e2508b645d6ae98acea3848a89403e96c41e54eb3c5cdd18ced4fa94bb63 (depth 5), 2816 lines, 53 pages
- cut: 150 lines (an entry must cut at least 54, one page)
- obligations: 7

## Operations

### Operation 1: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Direct proof.

Removed by this operation (1 blocks):

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 2: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Direct proof.

Removed by this operation (1 blocks):

[REMOVED b0348]
\begin{proof}
Using dyadic pigeonholing, we can select a number $\mu\geq 1$ and a $(\log 1/\delta)^{-1}$ refinement $(\tubes,Y_1)_\delta$ of $(\tubes,Y)$ with the property that $\#\{T\in\tubes\colon x\in Y_1(T)\}\sim\mu$ for each $x\in\bigcup_{T\in\tubes}Y_1(T)$. Apply Lemma \ref{findingGoodBroadness} to each point $x\in \bigcup Y_1(T)$. We obtain a scale $\rho_x\in[\delta,1]$, and a set of disjoint $\rho_x$ balls $\mathcal{B}_x$ (each ball in $\mathcal{B}_x$ is a subset of $S^2$). After further dyadic pigeonholing we can select the following:
\begin{itemize}
	\item A common scale $\rho$;
	\item Multiplicities $\nu \geq 1$ and $N\lesssim\rho^{-\boldsymbol{\beta}}$;
	\item A set $\mathcal{B}$ of $\rho$ balls (each ball in $\mathcal{B}$ is a subset of $S^2$), whose $100\rho$ neighbourhoods are disjoint;
	\item A $\gtrsim (\log 1/\delta)^{-1}$ refinement $(\tubes,Y_2)_\delta$ of $(\tubes,Y_1)_\delta$.
\end{itemize}
We can select the above numbers and sets so that the following property holds: for each $x\in \bigcup_{\tubes} Y_2(T)$, the set of unit vectors $\{\dir(T)\colon x\in Y_2(T)\}\subset S^2$ can be covered by a union of $N$ balls from $\mathcal{B}$, and for each such ball, we have that the set $B\cap \{\dir(T)\colon x\in Y_2(T)\}$ has cardinality $\nu$ and is broad with error $O(1)$ inside $B$.


### Operation 3: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Direct proof.

Removed by this operation (2 blocks):

[REMOVED b0760]
\begin{proof}
The proof uses a standard ``bilinear'' or ``robust transversality'' argument to reduce to the case where a typical pair of intersecting tubes make large angle (i.e.~the unit vectors $\operatorname{dir}(T)$ and $\operatorname{dir}(T')$ are far from parallel), followed by Wolff's hairbrush argument. Since these arguments are covered in detail elsewhere (see e.g.~\cite[\S 2.4]{KaZa21}), we will just provide a brief sketch.

[REMOVED b0761]
Fix $\eps>0$ and let $\eta>0$ be a small quantity to be chosen below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Applying standard reductions, we may replace $(\tubes,Y)_\delta$ by a $\geq\delta^{\eta}$ dense refinement so that the following holds: There exists a number $\theta\in[\delta,1]$ so that for each $x\in \bigcup_{T\in\tubes}Y(T)$, there is a vector $v = v(x)$ so that $\angle(v, \operatorname{dir}(T))\leq\theta$ for each $T\in\tubes$ with $x\in Y(T)$, and for each unit vector $w\in\RR^3$ and each $r\in[\delta,\theta]$, we have
\[
\#\{T\in\tubes_Y(x),\ \angle(w, \operatorname{dir}(T))\leq r \} \leq (r/\theta)^\eta \#\tubes_Y(x).
\]
Furthermore, there exists a balanced partitioning cover $\tubes_\theta$ of $\tubes$, so that
\begin{equation}\label{broadAtScaleTheta}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| = \sum_{T_\theta\in\tubes_\theta}\Big|\bigcup_{T\in\tubes[T_\theta]}Y(T)\Big|.
\end{equation}
After a further refinement, we may suppose that each set $\tubes^{T_\theta}$ is $\delta^{3\eta}$-dense. Note that $\tubes^{T_\theta}$ is a set of $\delta/\theta$ tubes that satisfies the broadness condition
\[
\#\{T^{T_\theta}\in\tubes^{T_\theta}_{Y^{T_\theta}}(x),\ \angle(w, \operatorname{dir}(T^{T_\theta}))\leq r \} \leq r^\eta \big(\#\tubes^{T_\theta}_{Y^{T_\theta}}(x)\big),
\]
for all unit vectors $w$ and all $r\in[\delta/\theta,1]$. Thus a standard application of Wolff's hairbrush argument \cite{Wol95} for 2-broad tubes shows that
\[
\Big|\bigcup_{T^\theta\in\tubes^{T_\theta}}Y^{T_\theta}(T^{T_\theta})\Big| \gtrsim \delta^{(5/3)(3\eta)}(\delta/\theta)^{1/2}\Big((\delta/\theta)(\#\tubes^{T_\theta})\Big)^{1/2}.
\]
By \eqref{broadAtScaleTheta}, we conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{5\eta}\delta^{3/2}\theta^{1/2}\sum_{T_\theta\in\tubes_\theta}(\#\tubes^{T_\theta})^{1/2}\gtrsim \delta^{5\eta}\delta^{3/2}\theta^{1/2}(\#\tubes_\theta)^{1/2}(\#\tubes^{1/2}).
\]
\eqref{desiredTubesBd} now follows from the observation that $\#\tubes[T_\theta]\leq \theta \FS(\tubes)(\#\tubes)\lessapprox_\delta \delta^{-2\eta}\theta (\#\tubes)$, and thus $\#\tubes_\theta\gtrapprox_\delta \delta^{2\eta}\theta^{-1}$.
\end{proof}


### Operation 4: remove `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Unused.

Removed: the statement below and its 3 proof blocks (26 lines).

[REMOVED b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}


### Operation 5: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): Use the joint proof.

Removed: the statement below and its 14 proof blocks (115 lines).

[REMOVED b0683]
\begin{lem}\label{bigVolumeOrFineDivisions}
Let $\sigma\in(0,2/3]$; $\omega,\eps>0$ and $N\geq 1$. Suppose that $\cE(\sigma,\omega)$ is true. Then there exists $\eta,\alpha,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\[
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
		\]


	\item[(B)] There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a number $J\leq 2^N$; scales $\delta=\rho_J<\rho_{J-1}<\ldots<\rho_0 = 1$; and sets $\tubes_{\rho_j},\ j=0,\ldots,J$, so that the following holds
	\begin{itemize}
		\item[(i)] $\rho_{i+1}/\rho_i\geq \delta^{(1-\omega/100)^N}$ for each $i = 0,\ldots,J-1$.
		\item[(ii)] $\tubes' = \tubes_{\rho_J},$ and $\tubes_{\rho_0}$ consists of a single 1 tube.
		\item[(iii)] For each $i=1,\ldots,J-1$ and each $T_{\rho_{i-1}}\in\tubes_{\rho_{i-1}}$, we have that $\tubes_{\rho_i}^{T_{\rho_{i-1}}}$ factors $\tubes_{\rho_{i+1}}^{T_{\rho_{i-1}}}$ from above and below with regard to the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error $\delta^{-\eps}$.
	\end{itemize}
\end{itemize}
\end{lem}


### Operation 6: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Use the joint proof.

Removed: the statement below and its 3 proof blocks (29 lines).

[REMOVED b0698]
\begin{lem}\label{bigVolumeOrKatzTaoAllScales}
Let $\sigma\in(0,2/3]$ and $\omega,\eps>0$. Suppose that $\cE(\sigma,\omega)$ is true. Then there exists $\eta,\alpha,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\[
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
		\]


	\item[(B)] There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that satisfies the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eps}$ (recall Definition \ref{KatzTaoConvexWolffAtEveryScaleDefn}).
\end{itemize}
\end{lem}


### Operation 7: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Transmit a gain through occupied cells or split the physical gap.

Removed by this operation (1 blocks):

[REMOVED b0702]
\begin{proof}[Proof of Proposition \ref{improvingProp}]
Fix $\omega,\sigma>0$ and suppose that $\cE(\sigma,\omega)$ is true. Let $\eta_1$ be the output of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with $\omega/2$ in place of $\eps$. Let $\alpha_2,\eta_2,c_2$ be the output of Lemma \ref{bigVolumeOrKatzTaoAllScales} with $\eta_1$ in place of $\eps$. Then for every pair $(\tubes,Y)_\delta$ that is $\delta^{\eta_2}$ dense and satisfies $\CKT(\tubes)\leq\delta^{-\eta_2}$, $\FS(\tubes)\leq\delta^{-\eta_2}$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega - \min(\alpha_2,\omega/2)}(\#\tubes)|T|\Big((\#\tubes)|T|\Big)^{-\sigma}.
\end{equation}
In particular, we have that $\cD(\sigma,\omega-g(\sigma,\omega))$ is true, where $g(\sigma,\omega) = \min(\alpha_2,\omega/2)$.
\end{proof}


### Operation 8: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Unused.

Removed: the statement below and its 4 proof blocks (30 lines).

[REMOVED b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}


### Operation 9: add `new:angular-lists` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Use multiset direction lists at one point.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.1.

[NEW abb4835f4f31641da]
\label{findingGoodBroadness}
In a fixed small direction chart let $\mathcal V$ be a nonempty finite list of $n$ directions, allowing repetitions. For $\delta$ small, one can assign at least half its entries to disjoint lists of radii $s\in[\delta,1]$ taken from one dyadic mesh up to a fixed factor. Each list lies in an $s$-cap, has at least $cns^{\boldsymbol\beta}$ entries, and is broad inside the cap with constant error and exponent $\boldsymbol\beta$ at scales at least $\delta$. One radius class with disjoint containing caps retains $\gtrsim[1+\log(1/\delta)]^{-1}n$ entries.

[NEW a7ffdeaecaf48f2eb]
Write $n=\#\mathcal V$ and work in the direction chart. Repeatedly remove a smallest dyadic cube of side $s$ on the mesh stopped at $s\sim\delta$ containing at least $cns^{\boldsymbol\beta}$ of the surviving entries, until half the point list is removed. The chart root qualifies for small fixed $c$. Every strict descendant is below threshold, so a cap at radius $v\in[\delta,s]$ meets boundedly many comparable descendants and counts $O(nv^{\boldsymbol\beta})$ entries. This makes the removed list broad in its containing cap of radius $Cs\in[\delta,1]$, using its own total when $v\sim s$. 

[NEW ad0ae3e44492188c4]
A single dyadic radius class retains a share $\gtrsim[1+\log(1/\delta)]^{-1}$ of the original entries. A fixed residue color then gives disjoint containing caps at that radius with the same order of retention.


### Operation 10: add `new:positive-scale-gain` (Proposition N5.2)

Submitter's reason (a hint, never evidence): Establish a positive-rate gain on the split theorem’s domain.

New proposition, label `positiveScaleGain`, printed as Proposition N5.2.

[NEW a83ae7b79dd27527f]
\label{positiveScaleGain}
If $0<\sigma\le2/3$, $0<\omega\le1$ and $\cE(\sigma,omega)$ holds, then there is $0<g\le\omega/2$ for which $\cD(\sigma,\omega-g)$ holds.

[NEW a5df44b9900dcbca1]
Fix $0<\sigma\le2/3$ and $0<\omega\le1$, and assume $\cE(\sigma,\omega)$. One shade and phase packing handle bounded scales. If no uniform gain is possible, take a sequence $\delta\to0$ with density and errors $\delta^{o(1)}$ and $\delta^{-o(1)}$, and volume at most $\delta^{\omega-o(1)}N|T|(N\delta)^{-\sigma}$, $N=\#\tubes$. Restrict to a fixed narrow cap and a $C\delta$-separated slope--intercept class by incidence, losing only constant mass by phase packing and bounded longitudinal repetition. Contract by a fixed small factor and extend each axis to its centered unit segment. The old shades stay on these tubes. Convex tests pull back by containment and positive slab tests have volume comparable to capped width by the central midpoint. These fixed changes preserve the near-baseline sequence. Let $E$ be this fine union and $\lambda$ the entering mean fine shade density. A fine tube meets $O(\delta^{-1})$ grid cubes of side $\delta$. Delete incidences in cubes of $E$-density below $c_*\lambda$, for a small absolute $c_*$. This costs at most a quarter of the total incidence. Drop leaves retaining density below $\lambda/4$, costing at most another quarter. Every surviving fine leaf has density at least $\lambda/4=\delta^{o(1)}$, and each of its shade points sees this order of original $E$-density in a comparable fine ball. Use these same fine shades on all surviving leaves throughout.

[NEW ac429e8c7382cf7b1]
Use a tree of centered tubes from one root of radius $1$ to the retained leaves of radius $\delta$, initially with only these two levels. At the first gap the entering tests hold by the normalization just proved. At each level axes are $C\rho$-separated in phase at its radius $\rho$; children lie in a small phase ball of radius $c\rho$ about their parent. The phase coordinates control both true endpoints, giving actual containment and uniqueness for small ratios. Branching counts are in one dyadic class at each level, and the relative Katz--Tao and slab tests on siblings are subpower. When a selection retains $\delta^d$ of the descendants, rebalance bottom-up by descendant mass: discard parents with fewer than $\delta^{d'}$ of their former children, for $d'$ above the losses so far, then select a common dyadic count and keep whole balanced subtrees. Thin parents lose negligible retained mass since their original child capacities were comparable. The dyadic selections cost subpower factors and the reciprocals of the retained child proportions bound any deterioration of the slab tests. Convex tests are monotone. Split groups have descendant weights proportional to their old child counts.

[NEW a76db6bc0db1391be]
In parent coordinates $(z,(x_\perp-u_Pz-v_P)/\rho)$ followed by a small fixed contraction, use centered unit models of each child's axis at radius comparable to the ratio $r$ of child to parent radii. They contain the transported central shades and retain separated phase coordinates. Both bodies contain a common central axial segment and a transverse disk of radius comparable to $r$, and lie in fixed dilates of their convex hull about the central axis point. Thus a fixed John dilation of a convex test containing one contains the other. A width-$u$ strip containing either body has $u\gtrsim r$ and its normal component along the common child line is $O(u)$. Both segments lie on that line at bounded offset, so fixed width padding transfers the slab tests, whose positive volumes are comparable to capped widths by the central midpoint. The chart differs from orthogonal parent coordinates by bounded distortion.

[NEW a0249c0f267abb831]
Put $\Phi(r,k)=r^{\omega+2-\sigma}k^{1-\sigma}$ for a gap with branching $\sim k$. For any fixed $L>0$, every half-incidence restriction of the shaded children of each parent has relative union volume at least $\delta^L\Phi(r,k)$ by the subpower density and tests. For $r<\delta^{L/10}$ this is $\cE$ with loss $L/4$ and the two relative tests. Otherwise one average shade suffices since $kr^2\lesssim\delta^{-o(1)}$ and $r^2\geq\delta^{L/5}$. Absorb fixed constants in the loss.

[NEW a79a008732713fbd5]
Divide each parent tube into axial sections of length comparable to its radius $\rho$, including the caps in its end sections. These form cells of volume comparable to $\rho^3$ and diameter $O(\rho)$. Transfer the child shades back from their models and mark the cells where their union has density at least a small fixed multiple of $\delta^L\Phi(r,k)$. The low cells cannot carry half the incidence by the relative volume bound. A marked cell receives at most $O(\rho)$ of the full child volume summed over the children, so shading the parent by the marked cells gives at least a fixed multiple of the entering average density. If the child points see the original union at density $\Lambda$ in balls of the child radius, integrate their fine volume lower bound over the part of the child union in a marked cell. Fubini gives the parent points density $\gtrsim\Lambda\delta^L\Phi(r,k)$ in $O(\rho)$-balls: a fine point is counted for centers in at most the finer ball volume. Construct the shades from the leaves to the root. The individual floor therefore holds at each successive level, up to one constant per lift, so the next parentwise estimate is applicable. The products of ratios and branchings are $\delta$ and the retained leaf count, up to fixed factors. The same argument permits a higher marking threshold at a gap whenever those cells carry half the corresponding incidence.

[NEW a7e5a10ab1229ba03]
Choose $q>0$ below one quarter of the tolerance of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} at loss $\omega/2$. Split gaps with $r<\delta^q$. At such a gap construct the ordinary shades below it. For each parent test instead the higher cell threshold $c_0r^{-\alpha_j}\Phi(r,k)$, using the actual $k$ of that parent, with $\alpha_j$ from Proposition \ref{refinedInductionOnScaleProp} at split tolerance $\zeta_j$. If the high cells carry half, use them as marks. Otherwise apply that proposition to the low-cell restriction of the normalized child family. The low-cell restriction has at least half the entering density. Its model union is the contracted chart image of the low-cell child union, with relative volume at most a fixed multiple of $c_0r^{-\alpha_j}\Phi(r,k)$. Choose $c_0$ below the coefficient in the volume alternative, including this fixed distortion. The second output gives a balanced partitioning split retaining an $r^{\zeta_j}$ share of the child incidence. Carry forward the whole old subtrees of all returned child labels. The entering density and the upper bound of one on each child shade density give a $\delta^{O(\zeta_j)+o(1)}$ share of its child labels. Balance and the individual fine density floor give at least this share, up to subpower factors, of old descendant incidence. Begin the next lift from these fixed fine shades.

[NEW a2b524347bd7580e6]
Choose the case common to half the parents by descendant mass. In the high case keep these subtrees, build the high-cell shades for their parents, and rebalance above them before continuing the ordinary lifts. Each surviving high-cell shade retains the already proved density of the original fine union, and upper rebalancing discards only whole lower nodes. The product gains $r^{-\alpha_j}\ge\delta^{-q\alpha_j}$. In the split case choose a common dyadic scale $s$ and classes of the two split branching counts by retained descendant mass. Install an intermediate level of physical radius $C_1\rho s$, centering each new tube on an assigned old child's axis. A unit segment in an $s$-tube has both endpoints within $O(s)$ of the corresponding parent endpoints by its length. Thus all assigned child phases are within $O(\rho s)$ of the representative; choose $C_1$ to get the small phase margin. Each representative remains in the core of its old parent. Conflicting new phases within one old parent force the normalized split parents into a box of volume $O(s^2)$, since each contains a centered unit child. The upper convex test bounds the graph degree by $\delta^{-O(\zeta_j)}$. A phase neighborhood of a split center sees only boundedly many old parents by the old phase separation, and the same fixed-enlargement test applies within each. Keep a color of the global conflict graph by descendant mass. The new axis differs by $O(s)$ in the old chart, giving bounded shear and stretch in the narrowed chart. The convex and relative slab tests transfer by the comparison above. Balance again. Each resulting gap ratio lies in $[r^{1-\omega/200},r^{\omega/200}]$ by the split range and small $\delta$.

[NEW ad306316e5be4b525]
Each insertion shrinks the logarithmic gap by a factor at most $1-\omega/200$, so only boundedly many are needed. At a fixed split tolerance the high case contradicts the near-baseline volume, taking $JL\ll q\alpha_j$ for depth $J$. Thus the split case holds eventually at each fixed tolerance. Diagonalize along tolerances tending to zero, retaining subpower mass and local errors for the next insertion.

[NEW a34ac8cf89a9af2bb]
If no gap remains, each requested radius has an installed coarser radius within the sticky tolerance. In any descendant chain the phase jumps below radius $\rho$ sum to at most $2c\rho$, since all adjacent ratios are small. The endpoint comparison and separation give actual unique containment, and branching gives balance. Apply Lemma \ref{KTWSubMultiplicativeTubes} successively to the actual levels, using the local tests transferred by affine invariance. Their global Katz--Tao constants are thus bounded by $\delta^{-o(1)}$. The fine density floor meets the sticky density tolerance. The theorem gives volume $\gtrsim\delta^{\omega/2+o(1)}N|T|$. Since $N\sqrt{|T|}\gtrsim\delta^{o(1)}$ by the singleton slab test, this contradicts the near-baseline volume.


### Operation 11: patch `new:complete-scale-closure` (Theorem N2.5)

Submitter's reason (a hint, never evidence): Iterate only the positive-parameter implication before taking the endpoint.

Removed by this operation (1 blocks):

[REMOVED a30c16daa29b395bf]
Fix $0<\sigma\le2/3$. One average shade gives $\cE(\sigma,2)$ by the tube case of Remark \ref{rmk: RHSF}. For $s\ge\delta$ a stem has $O(\CKT s^2/\delta^2)$ intersecting tubes at angles $\lesssim s$ by containment in its $O(s)$ neighborhood. Dyadic pair overlaps $O(\delta^3/s)$, Cauchy--Schwarz and the singleton slab test give $\cD(\sigma,1)$. The infimum $w$ of joint rates is attained by spending half of each loss just above it. If $w>0$, obtain $\cD(\sigma,u)$ with $u=1$ when $w>1$ and with $0<u<w$ by Proposition \ref{improvingProp} otherwise. Lemma \ref{weakerPropEquivDE} at $t=w-u$ and Proposition \ref{EiffF} lower $\cE$ to a positive rate at least $u$, so $\cD$ persists. This contradiction gives $w=0$.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW ada32dbb867ca3572]
Use the empty cover for empty shades. Keep one small direction chart from a fixed finite atlas by total incidence. Apply Lemma \ref{findingGoodBroadness} at each occupied point to its retained direction list, of size $n$ at that point. For bounded-below $\delta$ use one cap from a fixed cover. Select a common cap radius $\rho$ and dyadic list count $[\nu,2\nu)$ by incidence, and retain a residue color of the cells by incidence so their caps at any point have centers $100\rho$ separated. Each list retains $\gtrsim\rho^{\boldsymbol\beta}n$ entries, so at most $O(\rho^{-\boldsymbol\beta})$ lists occur per point. Call the selected fine shades $Y_2$.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[NEW a25d322d8433117da]
Let $d$ be the incidence fraction retained in the parent selection. At a point each old cap contributes to only $O(1)$ parent lists by endpoint comparison and phase packing; each parent sees $O(1)$ old caps. Drop lists below $c d\nu$, costing $O(cd\nu)$ per old cap and less than half the retained incidence for small $c$. Dividing the cap estimates by list size and using the relative slope map gives broadness $O(d^{-1})$. Total point count is $O(\rho^{-\boldsymbol\beta}\nu)$, which bounds the number of surviving parent lists by $O(d^{-1}\rho^{-\boldsymbol\beta})$.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a28501f50eef3c376]
Use the $\cD(1/2,0)$ conclusion of Theorem \ref{cDAndcEAreTrue}.


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW ad9e9101dc9d410ec]
For $0<\sigma\le2/3$ and $0<\omega\le1$ use Proposition \ref{positiveScaleGain}, taking $g$ no larger than half the entering rate. For $\sigma=0$ or $\omega>1$, Theorem \ref{cDAndcEAreTrue} supplies the conclusion by monotonicity. Take $g(0,\omega)=\omega/2$ for $0<\omega\le1$ and extend $g$ by $1/2$ to $\omega>1$.


### `new:complete-scale-closure` (Theorem N2.5) after this entry, in full

[a35e3573561d2cfbb]
\label{cDAndcEAreTrue}
Assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold for $0\le\sigma\le2/3$.

[NEW adda37a1faf08e9ba]
Fix $0<\sigma\le2/3$. One average shade gives $\cE(\sigma,2)$ by the tube case of Remark \ref{rmk: RHSF}. For $s\ge\delta$ a stem has $O(\CKT s^2/\delta^2)$ intersecting tubes at angles $\lesssim s$ by containment in its $O(s)$ neighborhood. Dyadic pair overlaps $O(\delta^3/s)$, Cauchy--Schwarz and the singleton slab test give $\cD(\sigma,1)$. The infimum $w$ of joint rates is attained by spending half of each loss just above it. If $w>0$, obtain $\cD(\sigma,u)$ with $u=1$ when $w>1$ and with $0<u<w$ by Proposition \ref{positiveScaleGain} otherwise. Lemma \ref{weakerPropEquivDE} at $t=w-u$ and Proposition \ref{EiffF} lower $\cE$ to a positive rate at least $u$, so $\cD$ persists. This contradiction gives $w=0$.

[ab5c779e25ba01400]
For final loss $\eps$ choose $\sigma\le\eps/10$ and use $\cE(\sigma,0)$ at loss $\eps/2$. Every slab that counts a tube has volume $\gtrsim\delta^2$. This and tube packing give $m^{-3/2}\ell(\#\tubes)\sqrt{|T|}\lesssim\delta^{-5}$, so this implies $\cE(0,0)$. Its convex error is absorbed in the loss of $\cD(0,0)$. For Corollary \ref{maximalFnCor}, use $\cE(0,0)$ at half loss when $\lambda\ge\delta^\eta$. Otherwise one shade has volume $\gtrsim\lambda\delta^2$, which suffices for $K>1+2/\eta$ by $m^{-1}(\#\tubes)|T|\lesssim1$.


## Obligations

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:angular-lists

Is the proof of the new unit `new:angular-lists` (operation above) a complete and correct proof of its statement?

### O-proof:new:positive-scale-gain

Is the proof of the new unit `new:positive-scale-gain` (operation above) a complete and correct proof of its statement?

### O-patch:new:complete-scale-closure

Is the proof of `new:complete-scale-closure` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:findingGoodBroadness@b0346

The kept passage below (block b0346 of `frame:7.1`) refers to `findingGoodBroadness`. That label was defined by text this entry removes and is now defined by the new block abb4835f4f31641da of `new:angular-lists`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingGoodBroadness`:

[REMOVED b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}

New text of `findingGoodBroadness`:

[NEW abb4835f4f31641da]
\label{findingGoodBroadness}
In a fixed small direction chart let $\mathcal V$ be a nonempty finite list of $n$ directions, allowing repetitions. For $\delta$ small, one can assign at least half its entries to disjoint lists of radii $s\in[\delta,1]$ taken from one dyadic mesh up to a fixed factor. Each list lies in an $s$-cap, has at least $cns^{\boldsymbol\beta}$ entries, and is broad inside the cap with constant error and exponent $\boldsymbol\beta$ at scales at least $\delta$. One radius class with disjoint containing caps retains $\gtrsim[1+\log(1/\delta)]^{-1}n$ entries.

Kept passage:

[b0346]
\begin{rem}
Lemma \ref{findingGoodBroadness} is similar to the standard ``two-ends'' broadness reduction. However, the standard two-ends broadness reduction typically replaces $\mathcal{V}$ by $\mathcal{V}\cap B$ for a \emph{single} $\rho$ ball $B$. The resulting set has cardinality $\gtrsim\rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.  For our applications, this would have introduced an unacceptably large reduction in the cardinality of $\mathcal{V}$.
\end{rem}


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

`cDAndcEAreTrue` is defined in block a35e3573561d2cfbb of `new:complete-scale-closure` (Theorem N2.5), statement:

[a35e3573561d2cfbb]
\label{cDAndcEAreTrue}
Assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold for $0\le\sigma\le2/3$.

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`refinedInductionOnScaleProp` is defined in block ada712a61914a87bc of `new:quantitative-split` (Proposition N4.2), statement:

[ada712a61914a87bc]
\label{refinedInductionOnScaleProp}
Let $0<\sigma\le2/3$ and $\omega,\zeta>0$, and assume $\cE(\sigma,\omega)$. There exist $\alpha,\eta,\kappa>0$ such that every $\delta^\eta$-dense $(\tubes,Y)_\delta$ with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ has one of the following properties. (A) Its union satisfies \begin{equation}\label{conclusionArefinedInductionOnScaleProp}\Big|\bigcup_TY(T)\Big|\ge\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)|T|^{1/2})^{-\sigma}.\end{equation} (B) There is a $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of density $\delta^\zeta$, a radius $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$ and a balanced partitioning $\rho$ cover factoring $\tubes'$ above and below for both the Katz--Tao convex and Frostman slab axioms with error at most $\delta^{-\zeta}$.

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

`weakerPropEquivDE` is defined in block b0262 of `weakerPropEquivDE` (Lemma 6.4), statement:

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

## Statements the kept paragraphs of the patched proofs cite

`maximalFnCor`, block b0041 of `maximalFnCor` (Corollary 1.10):

[b0041]
\begin{cor}\label{maximalFnCor}
For all $\eps>0$, there exists $K$ so that the following holds for all $\delta>0$ sufficiently small. Let $(\tubes,Y)_\delta$ be $\lambda$-dense. Then
\begin{equation}
\Big| \bigcup_{T\in\tubes}Y(T)\Big| \geq \delta^{\eps}\lambda^K m^{-1}(\#\tubes)|T|,\qquad \textrm{where}\ m = \CKT(\tubes).
\end{equation}
\end{cor}
