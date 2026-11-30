# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Axial-cell volume induction with an individual fine density floor
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 05e50fb561c5bb06ddfb19a7f581a7f6fa489100849182dea4efc1547a50b60a (depth 2), 3575 lines, 67 pages
- resulting state: 24b717df2f81b916049a2199bc9da2d0fb81c951b3147744e1e801ba2db8abe2 (depth 3), 3408 lines, 64 pages
- cut: 167 lines (an entry must cut at least 54, one page)
- obligations: 22

## Operations

### Operation 1: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use the quantitative split.

Removed: the statement below and its 16 proof blocks (109 lines).

[REMOVED b0598]
\begin{prop}\label{refinedInductionOnScaleProp}
Let $\omega,\zeta>0$ and $\sigma\in(0,2/3]$, and suppose that $\cE(\sigma,\omega)$ is true. Then there exists
$\alpha,\eta,\kappa>0$
so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, and suppose that $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.

\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}\label{conclusionArefinedInductionOnScaleProp}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{equation}
\item[(B)] There exists a refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^{\zeta}$ dense, a number $\rho\in [\delta^{1-\omega/100},\delta^{\omega/100}]$, and a set $\tubes_\rho$ that factors $\tubes'$ above and below with respect to both the Katz-Tao Convex Wolff Axioms and the Frostman Slab Wolff Axioms, both with error $\leq\delta^{-\zeta}$.
\end{itemize}
\end{prop}


### Operation 2: add `new:quantitative-split` (Proposition N3.1)

Submitter's reason (a hint, never evidence): Track retained incidence.

New proposition, label `refinedInductionOnScaleProp`, printed as Proposition N3.1.

[NEW ada712a61914a87bc]
\label{refinedInductionOnScaleProp}
Let $0<\sigma\le2/3$ and $\omega,\zeta>0$, and assume $\cE(\sigma,\omega)$. There exist $\alpha,\eta,\kappa>0$ such that every $\delta^\eta$-dense $(\tubes,Y)_\delta$ with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ has one of the following properties. (A) Its union satisfies \begin{equation}\label{conclusionArefinedInductionOnScaleProp}\Big|\bigcup_TY(T)\Big|\ge\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)|T|^{1/2})^{-\sigma}.\end{equation} (B) There is a $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of density $\delta^\zeta$, a radius $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$ and a balanced partitioning $\rho$ cover factoring $\tubes'$ above and below for both the Katz--Tao convex and Frostman slab axioms with error at most $\delta^{-\zeta}$.

[NEW affb6bf2a5ece2b8b]
Fix $L\ll\sigma\zeta$, then $e_3$ small for the coarse volume tolerance at loss $L$, $e_2\ll\min(1,\omega)e_3$, and finally $e_1$ and the input tolerance sufficiently small for the ensuing estimates. Apply Proposition \ref{grainsDecomposition} at loss $e_1$. Its volume conclusion suffices; otherwise take the robust grains $\mathcal G$ of length $c$ and parents $\tubes_\rho$. Discard parents of relative fine density below $\delta^{3e_1}$, costing at most $\delta^{2e_1}$ of the refined incidence. Apply Proposition \ref{factoringConvexSetsProp} with fixed large padding to $\tubes_\rho$. Its subpower selection of balanced whole parents retains $\gtrapprox_\delta\delta^{4e_1}$ of the input incidence. If $\CKT(\tubes_\rho)\le\delta^{-\zeta}$, keep the remaining fine family: the upper slab test passes by balance, the local tests are inherited, and the density and incidence meet (B).

[NEW acb2ac410c0bac80c]
Otherwise let $Z$ be the actual congruent factors of sides $t,\theta,2$. Proposition \ref{PropALLbPropGen}(A) at loss $e_2$ applied to the two assigned covers gives (A) unless $t\ge\delta^{e_3}\theta$. The factor load bound gives at least $\gtrapprox_\delta\delta^{e_3-\zeta}(\theta/\rho)^2$ assigned $\rho$ tubes per factor. Write $J=\#\mathcal Z$. Keep these factors, with their original assignments, as the coarse bodies. Half-overlap would put both factors in fixed mutual dilates by the three face-strip tests, excluded by padded uniqueness. Their convex bound is inherited, and their slab bound passes from the fine inputs by balance and count retention.

[NEW a6f223fb8e37117ff]
Use Lemma \ref{unsaturatedGrainMask} on the retained fine family at mask loss $h\ll e_2(\omega+\sigma)$ with $e_1$ sufficiently small. Its gain suffices for (A); else restrict complete fine lists to the mask $E$. This preserves the common fine count $\mu_f$ in each $\rho$ parent. The grain shades partition those lists, and some grain retains relative density $\gtrapprox_\delta\delta^{O(e_1)}$. Its inradius test yields $a\le\delta^{1-e_2/10}$. In one sufficiently dense $\rho$ parent, the relative round fine bodies have both inherited tests and $D\lesssim\sqrt{\CKT}$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $e_2$ bound the fine multiplicity by
\[
\mu_f\lessapprox_\delta\delta^{-O(e_2)+\sigma\zeta-\sigma e_3}(\delta/\rho)^{-\omega}\big((N/J)\delta\rho/\theta^2\big)^\sigma .
\]
Here $N=\#\tubes$ and the population in this parent is comparable to the retained population divided by $\#\tubes_\rho\gtrapprox_\delta\delta^{e_3-\zeta}(\theta/\rho)^2J$.

[NEW a0bf020bcc9df2d30]
In each factor chart divide the two transverse axes by $\theta$. A grain's exiting child bounds its angle to the axis by $O(\theta)$. Its length remains comparable to $c$, its tangential area grows by $\sim\theta^{-1}$, and the determinant gives its thickness. Use congruent padded rectangular enclosures of sides comparable to $a/\theta,\rho c/\theta,c$, contracted by a fixed factor. Half-overlap conflicts cost a bounded phase color by packing the original distinct grains in the common chart. Remove low-density grain shades by the inherited average density, and regularize the survivors with density $\lambda=\delta^{O(e_1)}$ using Lemma \ref{everySetHasARegularShadingLem}. Apply Lemma \ref{linkedNormalCells} with $g\sim a/(\rho c)$ and $A=\min(1,C\delta^{1-e_2}/(\rho c))$, taking $e\ll e_2(\omega+\sigma)$. When $A<1$, the witness pulls back to physical inradius $\gtrsim\delta^{1-e_2}$, so the mask verifies its density premise. The loss $(g/A)^3$ is a small power $\delta^{O(e_2)}$.

[NEW a2c8dda4edafde55f]
In a cell of sides $gc,c,c$ the normalized second side is $r\sim\rho/\theta$. Containment bounds a grain's long-axis normal component by $O(g)$, so the stretched long vector has tangential size comparable to one. The stretched middle vector, of tangential size $O(r)$, is within $O(r)$ of that line by the second-side bound. Its original thin component is therefore $O(grc)$. Thus grain normals lie in an $O(g)$ cap. Since physical normals have axial component $O(\theta)$, the inverse normal map is uniformly Lipschitz there. Physical centers vary by $O(gc)$ normally and $O(c)$ tangentially. After a bounded finer subdivision the physical squares lie in twice one representative's square, giving cell convex bound $M\lesssim\delta^{-e_1}$.

[NEW a87aa1d22300b62e9]
Keep a common medium count $\mu_m$ by actual incidence on the disjoint cell unions, taking entire surviving lists in each factor. One cell has relative density at least $\delta^{O(e_2)}$ relative to its grain volumes. With volume $v$ and $n$ normalized grains, $\FS\lesssim M/(nv)$ and $D\lesssim\sqrt M$. Apply Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $e_3/2$ to obtain normalized union $\gtrapprox_\delta\delta^{e_3/2+O(e_2)}r^{\omega+\sigma}nv$. Dividing its incidence by this bound yields $\mu_m\lessapprox_\delta\delta^{-2e_3}(\rho/\theta)^{-\omega-\sigma}$.

[NEW a89fe6e9c01288515]
Coarsely shade each actual factor on its full sections at axial mesh $\theta$ where fine incidence is at least a small constant times $\delta^{C(e_1+e_2)}N|T|\theta/J$. There are $O(J/\theta)$ sections and the cutoff keeps a fixed share. Balance and axial capacity bound the incidence per factor section by $\lesssim N|T|\theta/J$, so the coarse shade is $\delta^{O(e_1+e_2)}$ dense. Any coarse point sees original fine-union volume at least the incidence threshold divided by $\mu_f\mu_m$ in a comparable $\theta$-ball. Integrating gives the factor $\delta^{O(e_1+e_2)}N|T|/(J\theta^2\mu_f\mu_m)$. Use Lemma \ref{ambientRelativeVolume} on the contracted factors at loss $L$; their tests, $D\lesssim\sqrt{\CKT}$ and $t\ge\delta^{e_3}\theta$ give coarse union $\gtrapprox_\delta\delta^{L+O(e_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiplication and the two multiplicity estimates give $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+L+O(e_3)}N|T|(N\delta)^{-\sigma}$. Take $L,e_3$ small compared with $\sigma\zeta$. For bounded-below $\delta$ a single average shade suffices.


### Operation 3: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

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


### Operation 4: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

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


### Operation 5: remove `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Use the joint rate theorem.

Removed: the statement below and its 1 proof blocks (13 lines).

[REMOVED b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}


### Operation 6: remove `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 2 proof blocks (12 lines).

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}


### Operation 7: add `new:complete-scale-closure` (Theorem N3.2)

Submitter's reason (a hint, never evidence): Lift volume through axial cells.

New theorem, label `cDAndcEAreTrue`, printed as Theorem N3.2.

[NEW aba5f3a12dd1e6fad]
\label{cDAndcEAreTrue}
Both $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega)$ hold for $0\le\sigma\le2/3$ and $\omega\ge0$.\label{equivDE} In particular $\cD(1/2,0)$ holds.\label{WolffHairbrush} In particular, with $g(\sigma,\omega)=\min(\omega/2,\sigma,1/2)$ for $\sigma>0$, and $g(0,\omega)=\min(\omega/2,1/2)$, $\cE(\sigma,\omega)$ implies $\cD(\sigma,\omega-g(\sigma,\omega))$ for $\omega>0$.\label{improvingProp}

[NEW a856e292b39348585]
Fix $0<\sigma\le2/3$, $0<\omega\le2$ and assume $\cE(\sigma,\omega)$. One shade and phase packing handle bounded scales. If no uniform gain is possible, take a sequence $\delta\to0$ with density and errors $\delta^{o(1)}$ and $\delta^{-o(1)}$, and volume at most $\delta^{\omega-o(1)}N|T|(N\delta)^{-\sigma}$, $N=\#\tubes$. Restrict to a fixed narrow cap and a $C\delta$-separated slope--intercept class by incidence, losing only constant mass by phase packing and bounded longitudinal repetition. Contract by a fixed small factor and extend each axis to its centered unit segment. The old shades stay on these tubes. Convex tests pull back by containment and positive slab tests have volume comparable to capped width by the central midpoint. These fixed changes preserve the near-baseline sequence. Let $E$ be this fine union and $\lambda$ the entering mean fine shade density. A fine tube meets $O(\delta^{-1})$ grid cubes of side $\delta$. Delete incidences in cubes of $E$-density below $c_*\lambda$, for a small absolute $c_*$. This costs at most a quarter of the total incidence. Drop leaves retaining density below $\lambda/4$, costing at most another quarter. Every surviving fine leaf has density at least $\lambda/4=\delta^{o(1)}$, and each of its shade points sees this order of original $E$-density in a comparable fine ball. Use these same fine shades on all surviving leaves throughout.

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

[NEW af4b43b9903c76729]
Fix $0<\sigma\le2/3$. One average shade gives $\cE(\sigma,2)$ by the tube case of Remark \ref{rmk: RHSF}. It gives $\cD(\sigma,2)$ as well, since the ball and singleton slab tests bound the factor $N|T|(N\delta)^{-\sigma}$ by $O(\delta^{-(1+\sigma)\eta})$. Take $(2+\sigma)\eta<\eps$. The infimum $w\le2$ of joint rates is attained by spending half of each loss just above it. If $w>0$, the volume improvement gives $\cD(\sigma,u)$ for some $0<u<w$. Lemma \ref{weakerPropEquivDE} at $t=w-u$ and Proposition \ref{EiffF} lower $\cE$ to a rate below $w$. If this rate is below $u$, raise it to $u$ by monotonicity. Thus both assertions hold at a positive rate below $w$. This contradiction gives $w=0$.

[NEW a1a5a664daaa6faa3]
For $\sigma=0$ use $0<s<\min(2/3,\eps/2)$. Slabs are convex tests, so $m^{-3/2}\ell(\#\tubes)\sqrt{|T|}\lesssim\delta^{-1}$ using $m\ge1$. Thus $\cE(s,0)$ at half loss gives $\cE(0,0)$ and the convex error is absorbed for $\cD(0,0)$. Monotonicity gives all nonnegative rates. For Corollary \ref{maximalFnCor}, use $\cE(0,0)$ at half loss when $\lambda\ge\delta^\eta$. Otherwise one shade has volume $\gtrsim\lambda\delta^2$, which suffices for $K>1+2/\eta$ by $m^{-1}(\#\tubes)|T|\lesssim1$. The asserted improvement implication follows, since its target rate is positive.


### Operation 8: remove `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 2 proof blocks (18 lines).

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}


### Operation 9: remove `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 2 proof blocks (39 lines).

[REMOVED b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}


## Obligations

### O-proof:new:quantitative-split

Is the proof of the new unit `new:quantitative-split` (operation above) a complete and correct proof of its statement?

### O-proof:new:complete-scale-closure

Is the proof of the new unit `new:complete-scale-closure` (operation above) a complete and correct proof of its statement?

### O-ref:equivDE@b0033

The kept passage below (block b0033 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

Old text of `equivDE`:

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

New text of `equivDE`:

[NEW aba5f3a12dd1e6fad]
\label{cDAndcEAreTrue}
Both $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega)$ hold for $0\le\sigma\le2/3$ and $\omega\ge0$.\label{equivDE} In particular $\cD(1/2,0)$ holds.\label{WolffHairbrush} In particular, with $g(\sigma,\omega)=\min(\omega/2,\sigma,1/2)$ for $\sigma>0$, and $g(0,\omega)=\min(\omega/2,1/2)$, $\cE(\sigma,\omega)$ implies $\cD(\sigma,\omega-g(\sigma,\omega))$ for $\omega>0$.\label{improvingProp}

Kept passage:

[b0033]
Propositions \ref{equivDE} and \ref{improvingProp} lead to a self-improving property for $\cE(\sigma,\omega)$ (or equivalently, for $\cD(\sigma,\omega)$). Since the collections of tubes in the definitions of $\cE$ and $\cD$ are essentially distinct and are contained in the unit ball, we always have $\#\tubes\lesssim\delta^{-4}$, and thus we can ``trade'' an improvement in $\omega$ for an improvement in $\sigma$. In particular, Proposition \ref{improvingProp} tells us that $\cE(\sigma,\omega)\implies\cD(\sigma-g(\sigma,\omega)/4,\omega)$.


### O-ref:improvingProp@b0033

The kept passage below (block b0033 of `frame:1.3`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

Old text of `improvingProp`:

[REMOVED b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

New text of `improvingProp`:

[NEW aba5f3a12dd1e6fad]
\label{cDAndcEAreTrue}
Both $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega)$ hold for $0\le\sigma\le2/3$ and $\omega\ge0$.\label{equivDE} In particular $\cD(1/2,0)$ holds.\label{WolffHairbrush} In particular, with $g(\sigma,\omega)=\min(\omega/2,\sigma,1/2)$ for $\sigma>0$, and $g(0,\omega)=\min(\omega/2,1/2)$, $\cE(\sigma,\omega)$ implies $\cD(\sigma,\omega-g(\sigma,\omega))$ for $\omega>0$.\label{improvingProp}

Kept passage:

[b0033]
Propositions \ref{equivDE} and \ref{improvingProp} lead to a self-improving property for $\cE(\sigma,\omega)$ (or equivalently, for $\cD(\sigma,\omega)$). Since the collections of tubes in the definitions of $\cE$ and $\cD$ are essentially distinct and are contained in the unit ball, we always have $\#\tubes\lesssim\delta^{-4}$, and thus we can ``trade'' an improvement in $\omega$ for an improvement in $\sigma$. In particular, Proposition \ref{improvingProp} tells us that $\cE(\sigma,\omega)\implies\cD(\sigma-g(\sigma,\omega)/4,\omega)$.


### O-ref:equivDE@b0034

The kept passage below (block b0034 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0034]
By applying Propositions \ref{equivDE} and \ref{improvingProp}, we can upgrade an initial estimate $\cD(\sigma,\omega)$ to the improved estimate $\cD(\sigma-g(\sigma,\omega)/4,\omega)$. We can then iterate this process. In order to begin the iteration, we must prove that $\cD(\sigma,\omega)$ is true for some $\omega>0$ and $0\leq\sigma\leq 2/3$. In \cite{Wol95}, Wolff proved that every Kakeya set in $\RR^n$ has Hausdorff dimension at least $\frac{n+2}{2}$. In Appendix \ref{WolffHairbrushSec}, we will use a similar argument to show that $\cD(1/2,0)$ is true:


### O-ref:improvingProp@b0034

The kept passage below (block b0034 of `frame:1.3`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0034]
By applying Propositions \ref{equivDE} and \ref{improvingProp}, we can upgrade an initial estimate $\cD(\sigma,\omega)$ to the improved estimate $\cD(\sigma-g(\sigma,\omega)/4,\omega)$. We can then iterate this process. In order to begin the iteration, we must prove that $\cD(\sigma,\omega)$ is true for some $\omega>0$ and $0\leq\sigma\leq 2/3$. In \cite{Wol95}, Wolff proved that every Kakeya set in $\RR^n$ has Hausdorff dimension at least $\frac{n+2}{2}$. In Appendix \ref{WolffHairbrushSec}, we will use a similar argument to show that $\cD(1/2,0)$ is true:


### O-ref:WolffHairbrush@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

Old text of `WolffHairbrush`:

[REMOVED b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

New text of `WolffHairbrush`:

[NEW aba5f3a12dd1e6fad]
\label{cDAndcEAreTrue}
Both $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega)$ hold for $0\le\sigma\le2/3$ and $\omega\ge0$.\label{equivDE} In particular $\cD(1/2,0)$ holds.\label{WolffHairbrush} In particular, with $g(\sigma,\omega)=\min(\omega/2,\sigma,1/2)$ for $\sigma>0$, and $g(0,\omega)=\min(\omega/2,1/2)$, $\cE(\sigma,\omega)$ implies $\cD(\sigma,\omega-g(\sigma,\omega))$ for $\omega>0$.\label{improvingProp}

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:equivDE@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:improvingProp@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:cDAndcEAreTrue@b0040

The kept passage below (block b0040 of `frame:1.3`) refers to `cDAndcEAreTrue`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

Old text of `cDAndcEAreTrue`:

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

New text of `cDAndcEAreTrue`:

[NEW aba5f3a12dd1e6fad]
\label{cDAndcEAreTrue}
Both $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega)$ hold for $0\le\sigma\le2/3$ and $\omega\ge0$.\label{equivDE} In particular $\cD(1/2,0)$ holds.\label{WolffHairbrush} In particular, with $g(\sigma,\omega)=\min(\omega/2,\sigma,1/2)$ for $\sigma>0$, and $g(0,\omega)=\min(\omega/2,1/2)$, $\cE(\sigma,\omega)$ implies $\cD(\sigma,\omega-g(\sigma,\omega))$ for $\omega>0$.\label{improvingProp}

Kept passage:

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows


### O-ref:equivDE@b0254

The kept passage below (block b0254 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0254]
Our goal in this section is to prove Proposition \ref{equivDE}. To do so, we will need a result from \cite{WZ23}, which (informally) says that if a set of $\delta$-tubes satisfies the Frostman Convex Wolff Axioms at many different scales, then the union of these tubes must have large volume. To state the result precisely, we recall Definition 2.12 from \cite{WZ23}.


### O-ref:equivDE@b0261

The kept passage below (block b0261 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:equivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:equivDE@b0288

The kept passage below (block b0288 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:improvingProp@b0322

The kept passage below (block b0322 of `frame:7`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0322]
The purpose of this section is to prove a structural statement for unions of $\delta$ tubes in $\RR^3$, in the spirit of the Katz-\L{}aba-Tao and Guth results described above. This is Proposition \ref{grainsDecomposition} below. As discussed in the introduction, Proposition \ref{grainsDecomposition} is a key step in the proof of Proposition \ref{improvingProp}---Proposition \ref{grainsDecomposition} helps us find the correct scales and arrangements of convex sets to which we can apply Assertion $\cE(\sigma,\omega)$.


### O-ref:improvingProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

Old text of `refinedInductionOnScaleProp`:

[REMOVED b0598]
\begin{prop}\label{refinedInductionOnScaleProp}
Let $\omega,\zeta>0$ and $\sigma\in(0,2/3]$, and suppose that $\cE(\sigma,\omega)$ is true. Then there exists
$\alpha,\eta,\kappa>0$
so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, and suppose that $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.

\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}\label{conclusionArefinedInductionOnScaleProp}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{equation}
\item[(B)] There exists a refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^{\zeta}$ dense, a number $\rho\in [\delta^{1-\omega/100},\delta^{\omega/100}]$, and a set $\tubes_\rho$ that factors $\tubes'$ above and below with respect to both the Katz-Tao Convex Wolff Axioms and the Frostman Slab Wolff Axioms, both with error $\leq\delta^{-\zeta}$.
\end{itemize}
\end{prop}

New text of `refinedInductionOnScaleProp`:

[NEW ada712a61914a87bc]
\label{refinedInductionOnScaleProp}
Let $0<\sigma\le2/3$ and $\omega,\zeta>0$, and assume $\cE(\sigma,\omega)$. There exist $\alpha,\eta,\kappa>0$ such that every $\delta^\eta$-dense $(\tubes,Y)_\delta$ with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ has one of the following properties. (A) Its union satisfies \begin{equation}\label{conclusionArefinedInductionOnScaleProp}\Big|\bigcup_TY(T)\Big|\ge\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)|T|^{1/2})^{-\sigma}.\end{equation} (B) There is a $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of density $\delta^\zeta$, a radius $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$ and a balanced partitioning $\rho$ cover factoring $\tubes'$ above and below for both the Katz--Tao convex and Frostman slab axioms with error at most $\delta^{-\zeta}$.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:improvingProp@b0681

The kept passage below (block b0681 of `frame:11`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0681]
\section{Multi-scale analysis and the proof of Proposition \ref{improvingProp}}


### O-ref:improvingProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:WolffHairbrush@b0757

The kept passage below (block b0757 of `frame:B`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `WolffHairbrush`: printed under the first obligation for this label.)

Kept passage:

[b0757]
\section{Wolff's hairbrush argument and the proof of Proposition \ref{WolffHairbrush}}\label{WolffHairbrushSec}


### O-ref:WolffHairbrush@b0758

The kept passage below (block b0758 of `frame:B`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block aba5f3a12dd1e6fad of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `WolffHairbrush`: printed under the first obligation for this label.)

Kept passage:

[b0758]
The goal of this section is to prove Proposition \ref{WolffHairbrush}. We will restate it here in an expanded form.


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

`PropALLbPropGen` is defined in block a9085fba0e68a8180 of `new:aspect-ratio-propositions` (Proposition N1.3), statement:

[a9085fba0e68a8180]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular prisms of dimensions comparable to $a\times b\times2$.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat output of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B). In Section \ref{refinedInductionOnScaleSec}, $\tubes_\rho$ and $\mathcal Z$ are the partitioning covers from the grain decomposition and Proposition \ref{factoringConvexSetsProp}, respectively.

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.4), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`factoringConvexSetsProp` is defined in block ad90cdf22739abc41 of `new:assigned-convex-factoring` (Proposition N1.1), statement:

[ad90cdf22739abc41]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a subpower refinement $\mathcal U'$ and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. It satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors. The output factors can be made essentially distinct. For the regular John-box choice and a prescribed convex container holding the input bodies, the factors may be intersected with it, remaining comparable to the stated boxes and preserving the associated estimates and assigned loads.

`grainsDecomposition` is defined in block b0332 of `grainsDecomposition` (Proposition 7.5), statement:

[b0332]
\begin{prop}\label{grainsDecomposition}
Let $\omega>0,\ \sigma\in(0,2/3]$, and $\zeta\in(0,\omega/1000)$. Suppose that $\cE(\sigma,\omega)$ is true. Then there exists $\alpha,\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\[
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
		\]


	\item[(B)]
There exist the following:
\begin{itemize}
	\item Numbers $\rho$ and $\delta\leq a\leq b\leq c\leq 1$, with $\rho=b / c$.
	\item A $\delta^{\zeta}$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A set $\tubes_{\rho}$ of $\rho$ tubes.
	\item A pair $(\mathcal{G}, Y)_{a \times b\times c}$.
	\end{itemize}
These objects have the following properties:
	\begin{itemize}
	\item[(i)] $(\tubes',Y')_\delta$  is $\delta^{\zeta}$ dense, $\CKT(\tubes')\leq\delta^{-\zeta}$, and $\FS(\tubes')\leq\delta^{-\zeta}$.
	\item[(ii)] $\tubes_{\rho}$ is a balanced partitioning cover of $\tubes'$ that factors $\tubes'$ above and below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$.
	\item[(iii)] $(\mathcal{G}, Y)_{ a \times  b\times  c}$ is a robustly $\delta^\zeta$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho$.
	\item[(iv)] \itemizeEqnVSpacing
		\begin{equation}\label{cSuffBig}
				 c \geq \delta^{\zeta} \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes_\delta}.
		\end{equation}
	\item[(v)] $\delta^{1-\omega/100}\leq\rho\leq \delta^{\omega/100}$.
	\item[(vi)] $\CKT^{\operatorname{loc}}(\mathcal{G})\leq \delta^{-\zeta}$.
	\end{itemize}
\end{itemize}
\end{prop}

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`linkedNormalCells` is defined in block ab7ad810dc048cf87 of `new:linked-normal-cells` (Lemma N2.1), statement:

[ab7ad810dc048cf87]
\label{linkedNormalCells}
Let $0<a\leq b\leq c\leq 1000$ and $a\leq1$, $0<\lambda\leq1$. Let $(\mathcal P,Y)_{a\times b\times c}$ consist of rectangles with regular $\lambda$-dense individual shades in $E$, and put $g=a/b$. Let $A\in[g,1]$. Fix $e>0$. When $A<1$, assume $|E\cap N_{bA}(P)|<c_e a^e\lambda^8|N_{bA}(P)|$ for all $P$, with $c_e$ sufficiently small. There is a $\gtrsim(g/A)^3$ refinement grouped in $gc,c,c$ boxes with disjoint shaded unions. Each $\square(P')\subset 2\square(P)$ among surviving rectangles pairs grains assigned to the same box. Normalizing one assigned box gives actual grains with John sides comparable to $b/c,b/c,1$.

`maximalFnCor` is defined in block b0041 of `maximalFnCor` (Corollary 1.10), statement:

[b0041]
\begin{cor}\label{maximalFnCor}
For all $\eps>0$, there exists $K$ so that the following holds for all $\delta>0$ sufficiently small. Let $(\tubes,Y)_\delta$ be $\lambda$-dense. Then
\begin{equation}
\Big| \bigcup_{T\in\tubes}Y(T)\Big| \geq \delta^{\eps}\lambda^K m^{-1}(\#\tubes)|T|,\qquad \textrm{where}\ m = \CKT(\tubes).
\end{equation}
\end{cor}

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

`unsaturatedGrainMask` is defined in block aa415c029c42194c5 of `new:occupied-ball-cutoff` (Lemma N2.2), statement:

[aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.

`weakerPropEquivDE` is defined in block b0262 of `weakerPropEquivDE` (Lemma 6.4), statement:

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}
