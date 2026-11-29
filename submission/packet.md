# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Quantitative scale division
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: the paper as published (state 994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c), 4715 lines, 88 pages
- resulting state: 07b67ab7212f6cdf84ff8d80cce41a7cad7ab635747e723d9f563568432592a8 (depth 1), 4627 lines, 86 pages
- cut: 88 lines (an entry must cut at least 54, one page)
- obligations: 9

## Operations

### Operation 1: add `new:shaded-anchor-volume` (Lemma N1.1)

Submitter's reason (a hint, never evidence): Anchors.

New lemma, label `shadedAnchorVolume`, printed as Lemma N1.1.

[NEW a3144e6b930abf59f]
\label{shadedAnchorVolume}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\le2/3$ and $\omega>0$. For every $e>0$ there is $\eta>0$ such that the following holds. For each tube in a nonempty $\delta$-family $\tubes$, let $P_T$ be a containing convex body, comparable to an $a\times b\times1$ prism, and $Z_T\subset P_T$ with $|Z_T|\ge\delta^\eta|P_T|$. Here $\delta\le a\le b\le4$ and all comparison constants are fixed. For $n=\#\tubes$, $u=|T|$, $w=ab$, $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$,
\[
\left|\bigcup_T Z_T\right|\gtrsim \delta^e b^\omega m^{\sigma-1}\ell^{-\sigma}(nu)^{1-\sigma}w^{\sigma/2}.
\]

[NEW a8a86da8dd6021129]
Choose a maximal essentially distinct subfamily of the anchors and assign each tube to the representative whose fixed dilation contains its anchor. Such containment follows by testing three coordinate strips and applying Lemma \ref{ellipsoidLem} to a half-volume-overlapping pair. The dilated representatives have bounded conflict degree: half-volume overlap puts each such neighbor in a fixed dilation in the representative's John coordinates, and gives volume comparable to the unit box there. The original representatives thus contain balls of fixed radius in these coordinates and lie in a bounded region. Packing essentially distinct convex bodies gives bounded degree. A color and a dyadic class of assigned counts $k$ produce $J$ essentially distinct dilates with $Jk\gtrapprox_\delta n$. Shade each by the coarse shade of one of its assigned tubes. The shadings all have density $\gtrsim \delta^\eta$ and their union is contained in $\bigcup_T Z_T$.

[NEW aabb500576e3cb863]
After contraction into the half-ball, a convex test counts disjoint assigned fine tubes, giving $M=\CKT\lesssim mw/(ku)$. Positive slab tests have capped width comparable to volume, so pulling back their strips and using balance gives slab constant $L\lessapprox_\delta\ell$. Also $D\lesssim\sqrt M$ by the neighborhood test and $|N_r(P)|\ge|P|$. Use Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $e/2$. The lower bound is $\gtrsim\delta^{e/2}b^\omega J^{1-\sigma}w^{1-\sigma/2}M^{\sigma-1}L^{-\sigma}$. Substituting and undoing the contraction gives the result, since the negative power of $M$ permits the upper bound and $Jk\gtrapprox_\delta n$.


### Operation 2: add `new:occupied-ball-cutoff` (Lemma N1.2)

Submitter's reason (a hint, never evidence): Marks.

New lemma, label `unsaturatedGrainMask`, printed as Lemma N1.2.

[NEW aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.

[NEW a14228d40e19e6ffe]
At a dyadic radius $r\in[\delta,1]$ mark $x$ where $|B(x,r)\cap U|>\lambda r^3$, with $U=\bigcup_TY(T)$ and $\lambda=\delta^{-t}(\delta/r)^{\omega+\sigma}$. If marks carry $\delta^{2z}$ of input incidence, discard labels with marked mass below $\delta^{5(z+\eta)}u$ for $u=|T|$. The remaining fraction is $\gtrsim\delta^{2z+\eta}$. On coaxial anchors of radius comparable to $r$ take the union of $r$-balls about marks on each tube. These shades have density $\gtrsim\delta^{5(z+\eta)}$ by axial capacity $O(ru)$ per interval of length $r$. The convex constant is monotone and the slab loss is at most the inverse label fraction. Lemma \ref{shadedAnchorVolume} with loss $t/8$ gives anchor union volume at least $\gtrapprox_\delta\delta^{t/8+O(z+\eta)}r^{\omega+\sigma}(nu)^{1-\sigma}$ for $n=\#\tubes$. Every point there sees $\gtrsim\lambda r^3$ of $U$ within $O(r)$. Fubini inserts $\lambda$, which gives the first conclusion for small $z,\eta$.

[NEW a648ec066df02c7ed]
At bounded-below $\delta$ take $E=U$. Otherwise delete the marks at those radii and the endpoints, costing $O(\delta^z)$ of input incidence. Tile a test body by cubes of diameter $r$, the largest test radius at most $\min(R,1)$. Cubes meeting the body lie in its fixed dilation about an inball. Each cube meeting $E$ is in the $r$-ball of an unmarked point, so summing gives the asserted bound.


### Operation 3: add `new:ambient-relative-volume` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Ambient

New lemma, label `ambientRelativeVolume`, printed as Lemma N1.3.

[NEW aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

[NEW a3d72dbd581312e23]
For $a\leq\delta^{L/8}$ the density is at least $a^{8\eta/L}$. Apply $\cF$ with loss $L/2$, selecting $\eta$ for that assertion and using $a\geq c\delta$. Otherwise one shading has volume $\gtrsim\delta^\eta a b\geq\delta^{\eta+L/4}$. Since $b\leq1$ and the dimensionless factor is bounded in Remark \ref{rmk: RHSF}, this proves the bound for $\eta<L/4$.


### Operation 4: add `new:assigned-convex-factoring` (Proposition N1.4)

Submitter's reason (a hint, never evidence): Padded assignments.

New proposition, label `paddedAssignedConvexFactors`, printed as Proposition N1.4.

[NEW a7bc0f32d4f40c4e9]
\label{paddedAssignedConvexFactors}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^3$, each of which contains a ball of radius $\delta$. For a fixed $D\geq1$ and $N=\#\mathcal U$, take $K=CD^3(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ for a sufficiently large constant. Thus $K\lessapprox_\delta1$ when $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^3$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{paddedAssignedLoad}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate} There is always a choice of rectangular boxes for which each retained member belongs only to its assigned box among the concentric $D$-dilates.

[NEW afc14ca2ad8db0843]
Write $v=|U|$ for $U\in\mathcal U$. While any members remain, maximize their Katz--Tao ratio over convex test sets and delete all members in a maximizing set, assigning them to that set. A maximizer exists among the finite collection of closed convex hulls of subfamilies. The ratios decrease along this process and lie in $[1,N]$. Enclose each maximizing set in the box of its dilated John ellipsoid, rounding the sorted semiaxes up to the dyadic grid starting at $\delta$. This enlarges volume by at most an absolute factor $C_1$, and there are at most $P=O((1+\log(1/\delta))^3)$ box dimensions. Jointly pigeonhole the box dimensions and the dyadic ratio level $[m,2m)$, retaining at least $N/(LP)$ assigned members, where $L=1+\lfloor\log_2 N\rfloor$. The suffix starting with the first selected step has Katz--Tao constant at most $2m$. Every selected box of common volume $w$ contains at least $mw/(C_1v)$ of its originally assigned members and at most $2mw/v$ members of that suffix.

[NEW a49712ac63c670866]
Merge coincident boxes and denote the retained assigned family by $\mathcal V_0$. With $A=2C_1D^3$, the incidence sum for the $D$-dilates is at most $A\#\mathcal V_0$, so at least half the members belong to at most $2A$ dilated boxes. Sample each box independently with probability $p=1/(4A)$. Retain a member of degree at most $2A$ only if its assigned box is sampled and no other sampled dilated box contains it, giving probability at least $p/2$. With $R$ retained members, $S$ sampled boxes, and $H=mw/(8C_1v)$, we have $\mathbb E(R-HS)\geq p\#\mathcal V_0/8$. Fix a realization attaining this bound. Apply Lemma \ref{graphRefinementLemma} to the assignment graph with one edge per member. Since $R\ge HS$, it keeps at least $R/2$ members in boxes of load at least $h=H/4$.

[NEW ac278f1b8f2735761]
Each surviving box contains between $h$ and $2mw/v$ of the remaining members $\mathcal U^{\prime}$, and no member belongs to a second surviving $D$-dilate. This gives balance and \eqref{paddedAssignedLoad} since $\CKT(\mathcal U^{\prime})\leq 2m$. A convex test set containing some boxes contains their disjoint assigned populations, so $\#\mathcal W[Q]\leq64C_1|Q|/w$. Likewise $\#\mathcal U^{\prime}[Q]\leq2m|Q|/v$ for any convex $Q\subset W$, giving the normalized Frostman bound $O(1)$ by John comparability. We have $\#\mathcal U^{\prime}\geq N/(128C_1D^3LP)$. The bound $LP\lesssim(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ proves the claimed retention and error.


### Operation 5: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Retained incidence.

Removed: the statement below and its 27 proof blocks (163 lines).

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


### Operation 6: add `new:quantitative-refined-split` (Proposition N1.5)

Submitter's reason (a hint, never evidence): Retained incidence.

New proposition, label `refinedInductionOnScaleProp`, printed as Proposition N1.5.

[NEW acdb901b87a2cb591]
\label{refinedInductionOnScaleProp}
Let $\omega,\zeta>0$ and $\sigma\in(0,2/3]$, and suppose that $\cE(\sigma,\omega)$ is true. Then there exists
$\alpha,\eta,\kappa>0$
so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, and suppose that $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}\label{conclusionArefinedInductionOnScaleProp}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{equation}
\item[(B)] There exists a $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^{\zeta}$ dense, a number $\rho\in [\delta^{1-\omega/100},\delta^{\omega/100}]$, and a balanced partitioning cover $\tubes_\rho$ of $\tubes'$ that factors $\tubes'$ above and below with respect to both the Katz-Tao Convex Wolff Axioms and the Frostman Slab Wolff Axioms, both with error $\leq\delta^{-\zeta}$.
\end{itemize}

[NEW ac3233cf673b69dbd]
If $\delta$ is bounded below or $\omega\ge4$, an average shade gives (A) by tube packing. Fix a small $L$ compared with $\sigma\zeta$, and choose $\eps_3\ll L$, $\eps_2\ll\min(\eps_3,\omega\eps_3)$ and $h\ll\eps_2(\omega+\sigma)$. Take $\eps_1$ sufficiently small for the mask tests at $h$, and then take $\alpha,\eta$ sufficiently small. Apply Proposition \ref{grainsDecomposition} with $\zeta=\eps_1$. Its volume output gives (A). Otherwise retain its $\delta^{\eps_1}$ refinement, balanced parent cover $\tubes_\rho$, and actual $a\times\rho c\times c$ grain decomposition.

[NEW a07494f5c6427f42f]
Peel $\rho$ parents below fine density $\delta^{3\eps_1}$. Apply Proposition \ref{paddedAssignedConvexFactors} with padded rectangles, retaining $\delta^{O(\eps_1)}$ fine incidence by balance and the density floor. Let $m$ be the retained $\rho$ family's convex constant. If $m\leq\delta^{-\zeta}$, return (B): keeping whole parents preserves their lower tests, and balance and the fine population give the upper slab bound $\lessapprox_\delta\delta^{-O(\eps_1+\eta)}$. The retained fine incidence fraction is $\gtrapprox_\delta\delta^{O(\eps_1)}\geq\delta^\zeta$, and the density floor is at least $\delta^\zeta$.

[NEW a01751dbaf8fba05c]
Take axial intervals $[-1,1]$ through the origin. For transverse sides above one, select a fixed-mesh direction and intercept class in the wide coordinates and align the long axis with that class there. This leaves any thin direction fixed and retains a constant child fraction with both short widths at most one. The new boxes lie in fixed dilates of the old, so padding gives uniqueness. Volumes only decrease up to constants, so testing by intersection with the old box gives the lower relative convex bound. Each new box $Z$ retains $\gtrapprox_\delta m|Z|/|T_\rho|$ children. In any convex test the disjoint child loads sum to at most $m$ times its volume divided by $|T_\rho|$, supplying the upper test. Half-volume conflicts lie in fixed dilates by Lemma \ref{ellipsoidLem}; the upper test bounds their degree. Keep one color by incidence. The resulting $\mathcal Z$ has common dimensions $t\times\theta\times2$.

[NEW ac8c72d3d0e67309b]
Apply Proposition \ref{PropALLbPropGen} with loss $\eps_2$ using the two actual partitioning covers. For the common dimensions $t\times\theta\times2$ of $Z$, this gives (A) unless $t\geq\delta^{\eps_3}\theta$. Write $J=\#\mathcal Z$, $N=\#\tubes$ and $u=|T|$. By the high load bound, $\#\tubes_\rho\gtrapprox_\delta\delta^{\eps_3-\zeta}J(\theta/\rho)^2$. The surviving $\rho$ parents keep all their fine shades, so Definition \ref{twoScaleGrainsDecomp} gives their common multiplicity $\mu_f$ and disjoint actual grain shades. In each parent the normalized actual fine bodies have short sides comparable to $\delta/\rho$, the local slab and convex bounds, and $D\lesssim\sqrt{\CKT}$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} with loss $\eps_2$ give
\[
\mu_f\lessapprox_\delta\delta^{-O(\eps_2)+\sigma\zeta-\sigma\eps_3}(\delta/\rho)^{-\omega}
       \big((N/J)\delta\rho/\theta^2\big)^\sigma.
\]
Divide the parent incidence by its union lower bound, then use balance and the bound on $\#\tubes_\rho$.

[NEW a8a5cd8ada18d2d12]
Apply Lemma \ref{unsaturatedGrainMask} to the actual retained fine family with tolerance $h\ll\eps_2(\omega+\sigma)$, taking $\eps_1$ small for its input tolerance. Its first output gives (A) upon allowing the $\delta^{O(\eps_1)}$ population loss. Otherwise restrict all grain shades to its set $E$. The common fine multiplicity transfers its incidence retention to grain mass. The bound on $E$ tested on every grain, and the initial average grain density, give $a\leq\delta^{1-\eps_2/10}$ for sufficiently small $h$. In each $Z$ scale both transverse coordinates by $1/\theta$. The grains are contained in comparable rectangular models with sides $a/\theta,(\rho/\theta)c,c$, whose short normals are the transformed grain normals. The long axis makes angle $O(\theta)$ with the $Z$ axis, and the grain normal has longitudinal component $O(\theta)$. Thus the transformed long length is comparable to $c$, the tangent-plane area grows by $\sim1/\theta$, and the normal thickness grows by $\sim1/\theta$. Use congruent enclosures with these side lengths up to fixed factors.

[NEW a50e3f26e250b55a4]
Color model conflicts at constant cost: all actual grains of half-overlapping models lie in a fixed dilate, with comparable volume and shape, so essential-distinctness packing bounds the degree. Regularize the transported shades by Lemma \ref{everySetHasARegularShadingLem} and discard densities below $\delta^{C\eps_1}$, for large $C$. Put $g=a/(\rho c)$ and $A=\min(1,\delta^{1-\eps_2}/(\rho c))$. When $A<1$, points with incident normal diameter $>2A$ have a partner at angle $\geq A$ from each incident reference model. If such points occupy $\delta^{2C\eps_1}$ of any model, Lemma \ref{OnePrismWithTangentPlanes} gives density $\gtrapprox_\delta\delta^{8C\eps_1}$ in its $(\rho c/\theta)A$-neighborhood. The inverse image has inradius $\gtrsim\rho c A=\delta^{1-\eps_2}$, contradicting the mask. Delete these points at negligible cost.

[NEW aa66648e5caf5afbb]
In each $Z$ assign models to normal cells of size $g$ and center grids $gc,c,c$ in those frames. At intersecting shades the corresponding cells differ by $O(A)$ in normal direction, $O(Ac)$ in normal position and $O(c)$ in tangential position. Thus each cell meets $O((A/g)^3)$ others. Keep one color by incidence in each $Z$, retaining $\gtrsim\delta^{3\eps_2}$ of the mass. Within a cell, the actual physical grain squares have normal diameter $O(g)$ and centers within $O(gc)$ normally and $O(c)$ tangentially: inverse transformation of unit normals is Lipschitz on the cone with transverse component bounded below, and normal displacements contract. A fixed subdivision of that cell fits each class of squares in twice one representative square. Hence the cell family has $\CKT\lesssim\delta^{-\eps_1}$ by the local tests.

[NEW af35bcfb87adffb4b]
The cells have disjoint shaded unions in each $Z$. Keep a common dyadic medium count $\mu_m$ over all cells, by shade incidence, and choose a cell with average resulting density $\gtrapprox_\delta\delta^{3\eps_2+O(\eps_1)}$. Normalize by $gc,c,c$ and center and contract to the half-ball. The normal error $O(g)$ only adds bounded shear, so actual grains have John sides comparable to $r,r,1$, $r=\rho/\theta$, and preserve essential distinctness. For their population $n$ and volume $v$, the local test gives $M=\CKT\lesssim\delta^{-\eps_1}$, so $\FS\lesssim M/(nv)$ and $D\lesssim\sqrt M$. For fixed $L>0$, Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} imply union $\gtrapprox_\delta\delta^{L+O(\eps_1)}r^{\omega+\sigma}nv$ for $\eps_2$ small relative to $L$. Since incidence is at most $nv$ and multiplicity is comparable to $\mu_m$, this bounds $\mu_m\lessapprox_\delta\delta^{-L-O(\eps_1)}r^{-\omega-\sigma}$. In every selected cell retain complete fine lists at the selected points.

[NEW a98b574c7c7960d46]
In each $Z$, mark the intervals of an axial partition at length $\sim\theta$ carrying fine incidence at least $s=c_0\delta^{C\eps_2}Nu\theta/J$ and shade $Z$ by the corresponding full transverse sections. The count of intervals is $O(J/\theta)$, so small $c_0$ and large $C$ retain half the mass. The $O(\theta u)$ capacity per fine tube and balanced assigned populations bound each interval's mass by $\lessapprox_\delta Nu\theta/J$. This gives a $\gtrapprox_\delta\delta^{O(\eps_2)}$ dense coarse shading. Each shaded point sees at least $\gtrsim s/(\mu_f\mu_m)$ fine volume within $O(\theta)$. Fubini gives the coarse-to-fine factor $\gtrsim s/(\theta^3\mu_f\mu_m)$.

[NEW af45eb697aa22fef5]
Factoring and balanced upward inheritance give $\CKT,\FS\lessapprox_\delta\delta^{-O(\eps_1)}$ on $\mathcal Z$. Apply a small fixed contraction to all boxes to apply $\cF$ from Proposition \ref{EiffF} with Lemma \ref{ambientRelativeVolume}; $D\lesssim\sqrt{\CKT}$ and $t\ge\delta^{\eps_3}\theta$ give coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiplying by the Fubini factor and inserting the two multiplicity bounds gives $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+2L+O(\eps_3)}Nu(N\delta)^{-\sigma}$. Choose $L$ small relative to $\sigma\zeta$ and then the $\eps_j$ in decreasing order to obtain (A).


### Operation 7: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Product.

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


### Operation 8: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): Use the scale tree.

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


### Operation 9: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Use the scale tree.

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


### Operation 10: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Transmitted cell volumes and a quantitative split.

Removed by this operation (1 blocks):

[REMOVED b0702]
\begin{proof}[Proof of Proposition \ref{improvingProp}]
Fix $\omega,\sigma>0$ and suppose that $\cE(\sigma,\omega)$ is true. Let $\eta_1$ be the output of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with $\omega/2$ in place of $\eps$. Let $\alpha_2,\eta_2,c_2$ be the output of Lemma \ref{bigVolumeOrKatzTaoAllScales} with $\eta_1$ in place of $\eps$. Then for every pair $(\tubes,Y)_\delta$ that is $\delta^{\eta_2}$ dense and satisfies $\CKT(\tubes)\leq\delta^{-\eta_2}$, $\FS(\tubes)\leq\delta^{-\eta_2}$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega - \min(\alpha_2,\omega/2)}(\#\tubes)|T|\Big((\#\tubes)|T|\Big)^{-\sigma}.
\end{equation}
In particular, we have that $\cD(\sigma,\omega-g(\sigma,\omega))$ is true, where $g(\sigma,\omega) = \min(\alpha_2,\omega/2)$.
\end{proof}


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


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW a59f64d872a1ac4b2]
First suppose $0<\sigma\leq2/3$ and $0<\omega\leq1$. Let $N$ be the input tube count. Restrict to a fixed narrow direction cap by incidence after discarding individual densities below $\delta^\eta/2$. In slope and transverse intercept coordinates $(u,v)$, keep a class separated by $C\delta$, for fixed large $C$. A phase cell holds only boundedly many of the original tubes by essential distinctness and bounded longitudinal shifts. Contract by a fixed small factor and extend each axis $(v+uz,z)$ to its unit segment centered at the point closest to the origin. The new tubes contain the contracted old ones, the shades lie in $|z|le1/20$, and the family fits a fixed narrow axial tube. A convex test pulls back on the contained original body. Positive slab tests have volume comparable to the capped width since they contain a unit segment with an interior midpoint. The population loss costs only $\delta^{-O(\eta)}$ in the tests. An average shade gives the assertion at bounded-below $\delta$.

[NEW a6c1e0fd60de59a38]
Use a tree of centered tubes from one root of radius $1$ to the retained leaves of radius $\delta$. At each level axes are $C\rho$-separated in phase at its radius $\rho$; children lie in a small phase ball of radius $c\rho$ about their parent. The phase coordinates control both true endpoints, giving actual containment and uniqueness for small ratios. Branching is comparable at each level, and the relative Katz--Tao and slab tests on siblings are at most $\delta^{-a}$ for a small tolerance $a$. When a selection retains $\delta^d$ of the descendants, rebalance bottom-up by descendant mass: discard parents with fewer than $\delta^{d'}$ of their former children, for $d'$ above the losses so far, then select a common dyadic count and keep whole balanced subtrees. Thin parents lose negligible retained mass since their original child capacities were comparable. The dyadic selections cost subpower factors and the reciprocals of the retained child proportions bound any deterioration of the slab tests. Convex tests are monotone. The same reasoning applies after a split with balanced new child populations, since the old descendants of each split group have capacity proportional to its old child count.

[NEW abec5009a9f001569]
In parent coordinates $(z,(x_\perp-u_Pz-v_P)/\rho)$ followed by a small fixed contraction, use centered unit models of each child's axis at radius comparable to the ratio $r$ of child to parent radii. They contain the transported central shades and retain separated phase coordinates. Both bodies contain a common central axial segment and a transverse disk of radius comparable to $r$, and lie in fixed dilates of their convex hull about the central axis point. Thus a fixed John dilation of a convex test containing one contains the other. The same comparison transfers slab tests, whose positive volumes are comparable to their capped widths. The orthogonal parent coordinates differ from this chart by a uniformly bounded linear map and its inverse.

[NEW ae689838e76b6b7cb]
Put $\Phi(r,k)=r^{\omega+2-\sigma}k^{1-\sigma}$ for a gap with branching $\sim k$. For any fixed $L>0$, every half-incidence restriction of the shaded children of each parent has relative union volume at least $\delta^L\Phi(r,k)$ when their average density is $\gtrsim\delta^a$ and $a$ is sufficiently small. For $r<\delta^{L/10}$ this is $\cE$ with loss $L/4$ and the two relative tests. Otherwise one average shade suffices since $kr^2\lesssim\delta^{-a}$ and $r^2\geq\delta^{L/5}$. Fixed geometric constants can be absorbed by reserving a fraction of $L$.

[NEW a36e2550f50eff3bd]
Divide the central part of each parent into axial cells of length comparable to its radius $\rho$. They have volume comparable to $\rho^3$ and diameter $O(\rho)$. Mark those where the child union has density at least a small fixed multiple of $\delta^L\Phi(r,k)$. The low cells cannot carry half the incidence by the relative volume bound. The marked cells occupy at least $\gtrsim\delta^a$ of the parent, because each receives at most $O(\rho)$ of the full child volume summed over its children. Shade the parent by these cells. If the child points see the original union at density $\Lambda$ in balls of the child radius, integrate their fine volume lower bound over the part of the child union in a marked cell. Fubini gives the parent points density $\gtrsim\Lambda\delta^L\Phi(r,k)$ in $O(\rho)$-balls: a fine point is counted for centers in at most the finer ball volume. Construct the shades from the leaves to the root. The products of ratios and branchings are $\delta$ and the retained leaf count, up to fixed factors. The same argument permits a higher marking threshold at a gap whenever those cells carry half the corresponding incidence.

[NEW a13490a6f5a48e3e9]
Choose $q>0$ below one quarter of the tolerance of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} at loss $\omega/2$. Split gaps with $r<\delta^q$. At such a gap construct the ordinary shades below it. For each parent test instead the higher cell threshold $c_0r^{-\alpha_j}\Phi(r,k)$, with $\alpha_j$ from Proposition \ref{refinedInductionOnScaleProp} at split tolerance $\zeta_j$. If the high cells carry half, use them as marks. Otherwise apply that proposition to the low-cell restriction of the normalized child family. Since the cells occupy $O(|P|)$ in the physical parent, small $c_0$ rules out its volume output. The second output gives a balanced partitioning split retaining an $r^{\zeta_j}$ share of the child incidence. Carry forward the whole old subtrees of all returned child labels. Their number, by the entering average density, gives a $\delta^{O(a+\zeta_j)}$ share of the old descendant capacity.

[NEW a199fe70a6789b7b3]
Choose the case common to half the parents by descendant mass. In the high case keep these subtrees, rebalance above, and continue the ordinary marks there. The product gains $r^{-\alpha_j}\ge\delta^{-q\alpha_j}$. In the split case choose a common dyadic scale $s$ and classes of the two split branching counts by retained descendant mass. Install an intermediate level of physical radius $C_1\rho s$, centering each new tube on an assigned old child's axis. A unit segment in an $s$-tube has both endpoints within $O(s)$ of the corresponding parent endpoints by its length. Thus all assigned child phases are within $O(\rho s)$ of the representative; choose $C_1$ to get the small phase margin. Each representative remains in the core of its old parent. Conflicting new phases within one old parent force the normalized split parents into a box of volume $O(s^2)$, since each contains a centered unit child. The upper convex test bounds the graph degree by $\delta^{-O(\zeta_j)}$. Keep a color by descendant mass. Across old parents the old phase separation prevents conflicts. The local tests transfer using the preceding bounded-dilation comparison: the two choices of centered axes differ by $O(s)$ in the old chart, so their narrower charts differ by bounded shear. Balance again. Each resulting gap ratio lies in $[r^{1-\omega/200},r^{\omega/200}]$ by the split range and small $\delta$.

[NEW ac2bd23d6bcff2e4b]
A bounded number $J$ of insertions suffices, since each logarithmic gap shrinks by $1-\omega/200$ along its split path. At step $j$ let $a_j$ bound both the local error exponent and the cumulative loss exponent in the leaf count. Choose these tolerances backwards, with the final one small compared with $\omega$ and the sticky tolerance divided by $J$. Given $a_{j+1}$, choose $\zeta_j$ so that the split and rebalancing costs fit within $a_{j+1}$, then $L_j$ small compared with $q\alpha_j/J$, and then $a_j$ for the relative estimates and for Proposition \ref{refinedInductionOnScaleProp}. Require also $a_j\ll q\alpha_j/J$. The high case gains $\delta^{-q\alpha_j}$ at cost $\delta^{O(a_j)+O(JL_j)}$, including the retained fraction. This yields $\gtrsim\delta^{\omega-g}N|T|(N\sqrt{|T|})^{-\sigma}$ for some fixed $g>0$.

[NEW a0a275c2c73cf96aa]
If no gap remains, every scale has a level in the required tolerance. In any descendant chain the phase jumps below radius $\rho$ sum to at most $2c\rho$, since all adjacent ratios are small. The endpoint comparison and separation give actual unique containment, and branching gives balance. Apply Lemma \ref{KTWSubMultiplicativeTubes} successively to the actual levels, using the local tests transferred by affine invariance. Their global Katz--Tao constants are thus bounded by $\delta^{-O(Ja_{J+1})}$. The sticky theorem gives volume $\gtrsim\delta^{\omega/2+d+O(\eta)}N|T|$ with cumulative loss exponent $d\le a_{J+1}$. Since $N\sqrt{|T|}\gtrsim\delta^\eta$ by the singleton slab test, this also supplies a positive gain.

[NEW a8654e4008a136985]
Finally $\cE(0,\omega)$ implies $\cD(s,\omega)$ for every positive $s\le2/3$ by the singleton slab test with arbitrarily small loss. For each such $s$, Proposition \ref{equivDE} and the positive-$\sigma$ argument exclude a positive infimum of admissible exponents, and the arbitrary-loss definition attains the infimum. Thus $\cD(s,0)$ holds. For loss $\eps>0$ apply it with loss $\eps/2$ and $s\le\eps/6$, using $N\sqrt{|T|}\lesssim\delta^{-3}$. This proves $\cD(0,0)$ and finishes the zero case.


## Obligations

### O-proof:new:shaded-anchor-volume

Is the proof of the new unit `new:shaded-anchor-volume` (operation above) a complete and correct proof of its statement?

### O-proof:new:occupied-ball-cutoff

Is the proof of the new unit `new:occupied-ball-cutoff` (operation above) a complete and correct proof of its statement?

### O-proof:new:ambient-relative-volume

Is the proof of the new unit `new:ambient-relative-volume` (operation above) a complete and correct proof of its statement?

### O-proof:new:assigned-convex-factoring

Is the proof of the new unit `new:assigned-convex-factoring` (operation above) a complete and correct proof of its statement?

### O-proof:new:quantitative-refined-split

Is the proof of the new unit `new:quantitative-refined-split` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acdb901b87a2cb591 of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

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

[NEW acdb901b87a2cb591]
\label{refinedInductionOnScaleProp}
Let $\omega,\zeta>0$ and $\sigma\in(0,2/3]$, and suppose that $\cE(\sigma,\omega)$ is true. Then there exists
$\alpha,\eta,\kappa>0$
so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, and suppose that $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}\label{conclusionArefinedInductionOnScaleProp}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{equation}
\item[(B)] There exists a $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^{\zeta}$ dense, a number $\rho\in [\delta^{1-\omega/100},\delta^{\omega/100}]$, and a balanced partitioning cover $\tubes_\rho$ of $\tubes'$ that factors $\tubes'$ above and below with respect to both the Katz-Tao Convex Wolff Axioms and the Frostman Slab Wolff Axioms, both with error $\leq\delta^{-\zeta}$.
\end{itemize}

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acdb901b87a2cb591 of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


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

`OnePrismWithTangentPlanes` is defined in block b0166 of `OnePrismWithTangentPlanes` (Lemma 5.10), statement:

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

`PropALLbPropGen` is defined in block b0141 of `PropALLbPropGen` (Proposition 5.2), statement:

[b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

`defnF` is defined in block b0146 of `frame:5` (Section 5), fixed:

[b0146]
\begin{defn}\label{defnF}
We say that \emph{Assertion $\cF(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa,\eta>0$ such that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Then
\begin{equation}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
where
\begin{equation}\label{defnOfD}
m = \CKT(\mathcal{P}),\quad \ell = \FS(\mathcal{P}),\quad\textrm{and}\quad  D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\end{defn}

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`equivDE` is defined in block b0030 of `equivDE` (Proposition 1.6), statement:

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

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

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

`twoScaleGrainsDecomp` is defined in block b0324 of `frame:7` (Section 7), fixed:

[b0324]
\begin{defn}\label{twoScaleGrainsDecomp}
Let $\lambda>0$, $0<\delta\leq\rho\leq 1$ and $\delta\leq a\leq b\leq c$ with $\rho = b/c$. Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their associated shading, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. We say $(\mathcal{P},Y)_{a\times b\times c}$ is a \emph{robustly $\lambda$-dense two-scale grains decomposition of $(\tubes,Y)_\delta$ with regard to (wrt) $\tubes_\rho$} if the following is true:
\begin{itemize}

\item[(i)] For each $P\in\mathcal{P}$, there is a unique $\tubes_\rho\in\tubes_{\rho}$ satisfying $P\subset T_\rho$ and $\angle(\dir(P),\dir(T_{\rho}))\leq 2\rho$. This induces a partition $\mathcal{P}=\bigsqcup_{\tubes_{\rho}} \mathcal{P}_{T_{\rho}}$.

\item[(ii)] For each $T_{\rho}\in\tubes_\rho$, the sets $\{Y(P)\colon P\in P\in\mathcal{P}_{T_\rho}\}$ are disjoint, and we have
\begin{equation}\label{equalityOfTubesGrains}
\bigcup_{T\in\tubes[T_\rho]}Y(T) = \bigsqcup_{P\in\mathcal{P}_{T_\rho}}Y(P).
\end{equation}

\item[(iii)] The pair $(\mathcal{P},Y)_{a\times b\times c}$ is $\lambda$-dense, and furthermore there exists a number $\mu$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in \eqref{equalityOfTubesGrains}$, we have $\#\tubes[T_\rho]_Y(x)\sim\mu$.


\item[(iv)] For each $T_{\rho}\in\tubes_\rho$ and each pair $T\in\tubes[T_\rho]$ and $P\in\mathcal{P}_{T_\rho}$ with $Y(T)\cap Y(P)\neq\emptyset$, we have that $T$ exits $P$ through the ``long end'' (See Figure \ref{exitLongEndsFig}), and $Y(T)\cap P \subset Y(P)$.
\end{itemize}
\end{defn}
