# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Occupied scales and convex tests
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: the paper as published (state 994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c), 4715 lines, 88 pages
- resulting state: e335f2175d839f5f03cd0cdf0403a5500debcb29cd3b64a99f4715f0b2c37f78 (depth 1), 4582 lines, 85 pages
- cut: 133 lines (an entry must cut at least 54, one page)
- obligations: 19

## Operations

### Operation 1: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): Occupied-tree split.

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


### Operation 2: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Centered cover.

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


### Operation 3: add `new:centered-positive-gain` (Lemma N1.1)

Submitter's reason (a hint, never evidence): Local gain.

New lemma, label `centeredPositiveGain`, printed as Lemma N1.1.

[NEW a606da9a88e1ae4d6]
\label{centeredPositiveGain}
For $0<\sigma\le2/3$ and $\omega>0$, if $\cE(\sigma,\omega)$ holds then $\cD(\sigma,\omega-\alpha)$ holds for some $0<\alpha<\omega$.

[NEW ad83bc210d3885001]
Choose $\eps<\omega/16$, small enough for the density and scale tests in Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} at volume exponent $\omega/2$. Put $e<\min(\eps/4,1/4)$. Discard labels of density below $\delta^\eta/2$. Contract into the central ball after keeping a cap and a separated direction and transverse intercept net by shade incidence. Extend each contracted axis to length one about its nearest point to the origin, keeping the contracted shade. Phase packing costs a fixed fraction of the retained incidence, so the count is $\gtrsim\delta^\eta$ times the original count; the geometric conversion in each test costs a fixed factor by pulling back tests. The scale is now a constant multiple of the original one. We work with this centered family and its original contracted shades. Thinning costs at most the inverse retained label fraction in the slab test.

[NEW ad6d00c7d3451da77]
We maintain a tree of labeled, assigned centered tube models with common radius at each depth, from one root to the fine labels, balanced child counts, and local convex and slab errors bounded by small powers of $\delta^{-1}$. A child of radius $s$ lies inside a fixed enlargement of its radius-$r$ parent. The affine parent chart divides transverse coordinates by $r$. After a fixed contraction, fitting round tubes of radius comparable to $s/r$ about the child axes, centered about the chart origin and extended to length one, gives admissible local models. The contracted shades lie near the chart origin and fit in the recentered child models. Pullback changes their volumes by the chart determinant. The tests pass between models at fixed cost: a convex body containing one model also contains its comparable longitudinal extension and transverse enlargement in a fixed dilation about its John center. For positive slab tests a containing slab has width at least the model radius, so the same enlargement works. The chart convex bound controls the degree of near phase coincidences by a small power, so a color selected by incidence gives distinct local models at a small power loss. The one-edge tree satisfies these conditions by the original hypotheses.

[NEW a7830497fbd4cd6a8]
Fix the tree for a pass from fine to coarse. At an edge of relative radius $d=s/r$ write $n$ for the balanced child count. For a parent, tile by cubes of diameter $r$. If the cubes where the union of its entering child shades has volume at least $vr^3$ carry half the local shade incidence, mark the parent by intersections with $Cr$-balls around one shaded point in each such cube. Each marked cube carries at most $O(r)$ of the full child volume, so the resulting shade has relative density comparable from below to the entering local mean density. Its balls overlap boundedly and each gives $\gtrsim r^3$ of shade even near an endpoint. Every point of the marked union sees at least $vr^3$ child union in a ball of radius $O(r)$; Fubini multiplies the union lower bound by $\gtrsim v$ going up the tree. The estimate also holds if only some hosts are marked.

[NEW a0a93addd06c2df6f]
At every baseline edge this marking is possible with $v=c\delta^a d^{\omega+2-\sigma}n^{1-\sigma}$ for each host whose mean density exceeds a prescribed small power of $\delta$. Otherwise the poor cubes carry half its incidence. Restrict to them and keep children with at least one quarter of the entering mean density, still retaining a comparable fraction of that incidence. The poor cubes meet the padded host in total volume $O(r^2)$. Their union volume violates $\cE(\sigma,\omega)$ in the chart if the local tolerances and entering density loss are sufficiently small for $a$. Indeed, $m,\ell$ cost only those losses, and the number of retained children is at least the entering density times a constant times $n$. For $d\geq\delta^{a/C}$ with large fixed $C$, use one shade and $n\lesssim\delta^{-b}d^{-4}$ instead, by phase packing with the local convex error $\delta^{-b}$ absorbed in $a$. A mean density $L$ over one level yields a proportion $\gtrsim L$ of hosts of local mean density $\gtrsim L$ by balance, so the mean density of the marked hosts is then $\gtrsim L^2$.

[NEW a46487bb490ab810b]
At the finest long edge $d<\delta^e$ use $v=c\delta^a d^{\omega+2-\sigma-\alpha_0}n^{1-\sigma}$, where $\alpha_0$ is the volume gain in Proposition \ref{refinedInductionOnScaleProp}. In each of the dense hosts just described, either mark as above or apply that proposition to the poor-cube restriction. Its density, convex and slab errors meet the input tolerance if the entering losses are sufficiently small. Its (A) is excluded by the volume of the poor cubes, with $\delta^a$ absorbing the population threshold. If at least half the dense hosts can be marked, use their shades and continue by baseline transmission above this edge, leaving the other hosts empty. The density iteration continues with a small power loss. The product of all baseline factors telescopes to $\delta^{\omega+2-\sigma}(\#\tubes)^{1-\sigma}$ times the accumulated power loss, including the root shade density. The extra factor $d^{-\alpha_0}$ beats this loss. This gives the volume exit for the entering fine family, provided its population has remained within a still smaller power of its original size.

[NEW a931363c45d19d53b]
Otherwise retain the splitting hosts. By the retained incidence in Proposition \ref{refinedInductionOnScaleProp}, its factor case keeps at least a $d^{O(\zeta)}$ fraction of the original labels after the poor-cube restriction. Pigeonhole their factor radii dyadically by retained child count. Pull back factor axes and recenter them physically. Comparing normalized endpoints puts each assigned child within $O(rq)$ in physical axis phase of its factor, where $q$ is the relative factor radius. Centering compares their true endpoints at the same cost. Use a common physical radius comparable to $rq$, with fixed padding to contain assigned fine descendants, since the successive phase errors sum to at most the depth times the top radius. Within each old parent join factor axes whose directions and transverse intercepts differ by at most $Cq$ in the chart. Shared children force these bounds by endpoints. Half-volume overlap of the padded models forces them by comparing axes at two separated points. The neighbors fit in one fixed dilation, so the upper convex test bounds the degree by $O(d^{-\zeta})$. Keep the color of greatest incidence. This produces disjoint child lists to which the lower tests apply. Retain all fine descendants and their fine shades for these selected old labels and restart on the split tree.

[NEW a522d7a1bb2af2699]
To rebalance, proceed from the bottom upwards, discarding hosts whose surviving child count is smaller than a chosen small power times its entering count, then selecting one dyadic surviving count class by fine mass and equalizing these counts within that class. Since already retained subtrees below each level are balanced, the threshold discards at most that small power times the fine population before restriction, up to fixed depth constants. This is done also at the new lower edge, where the initial disjoint child lists have total count at most the previous level population. At the split host, the threshold uses the number of surviving old children, by multiplying the new factor count by the now common lower branching. Higher cuts remove whole subtrees. This preserves the local tests with the reciprocal fraction losses; upper convex tests only improve. For the new upper slab test use the disjoint equal child loads and the old slab bound on the retained child labels, in a constant widening of the slab containing each new parent. Thus the population and test losses of a split are bounded by small powers, with exponents tending to zero with the chosen splitting tolerance and entering losses.

[NEW ac4718167ae0be9ef]
Each split of a long logarithmic gap replaces it by two gaps whose lengths are at most $(1-\min(\omega/200,1/4))$ of its length for sufficiently small $\delta$, by the two relative scale bounds of Proposition \ref{refinedInductionOnScaleProp}. This bounds the number of splits and the depth in terms of $e,\omega$. Choose parameters backwards from the last pass: take the splitting tolerance small for all later passes, get its gain $\alpha_0$ and input tolerance, take $a$ small compared to $e\alpha_0$ divided by the depth bound, and make the entering quality losses small enough for the density iteration and the baseline and gain tests. Start the input exponent small enough for the first pass. Factors constant in $\delta$ and logarithmic losses are absorbed by spare powers.

[NEW a3674e7b4f2fa9104]
If all gaps are short, successive convex multiplication bounds every level by $\delta^{-\eps/(10J)}$, where $J$ is the depth, using the small local errors. The multiplication proof remains valid with fixed padding: for a John test box of short widths $u,v$, participating parents lie in a box of widths $O(u+r),O(v+r)$ by endpoints; in each parent the test intersection has volume $O(\min(u,r)\min(v,r))$ by transverse slicing. Multiplying the parent count and child bound cancels the enlargement. Finally color the same phase graph at each displayed radius, using the global convex bound. Its edges include half-volume overlap and any pair containing one fine tube. At each level keep a color by descendant count in the currently surviving tree. Use the same balancing by pruning to equalize counts, with the prior local convex losses chosen small enough to pay for these finitely many colors. The covers are literal partitions of the remaining fine family, and the short gaps give a displayed scale in $[r_0,\delta^{-\eps}r_0)$, including the exact fine label and unit endpoints, and the population and convex tests meet the prescribed tolerance. For bounded-below $\delta$, packing and one average shade give the volume exit.

[NEW a7b5b870facf8c632]
In the terminal short-gap case, the sticky theorem gives volume $\gtrsim\delta^{\omega/2+2\eps}(\#\tubes)|T|$ after restoring the fixed contraction and comparing the retained count and density with the original family. The original slab test of one tube gives $(\#\tubes)|T|^{1/2}\gtrsim\delta^\eta$. Taking $\eta$ smaller absorbs this loss and proves the required $\cD$ estimate. The gain exits each give it with a positive improvement as well, so take a common positive lower bound for all these improvements.


### Operation 4: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Sticky closure.

Removed by this operation (1 blocks):

[REMOVED b0702]
\begin{proof}[Proof of Proposition \ref{improvingProp}]
Fix $\omega,\sigma>0$ and suppose that $\cE(\sigma,\omega)$ is true. Let $\eta_1$ be the output of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with $\omega/2$ in place of $\eps$. Let $\alpha_2,\eta_2,c_2$ be the output of Lemma \ref{bigVolumeOrKatzTaoAllScales} with $\eta_1$ in place of $\eps$. Then for every pair $(\tubes,Y)_\delta$ that is $\delta^{\eta_2}$ dense and satisfies $\CKT(\tubes)\leq\delta^{-\eta_2}$, $\FS(\tubes)\leq\delta^{-\eta_2}$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega - \min(\alpha_2,\omega/2)}(\#\tubes)|T|\Big((\#\tubes)|T|\Big)^{-\sigma}.
\end{equation}
In particular, we have that $\cD(\sigma,\omega-g(\sigma,\omega))$ is true, where $g(\sigma,\omega) = \min(\alpha_2,\omega/2)$.
\end{proof}


### Operation 5: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Joint closure.

Removed by this operation (2 blocks):

[REMOVED b0286]
\begin{proof}[Proof of Proposition \ref{equivDE}]
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0,$ and suppose that Assertion $\cD(\sigma,\omega)$ is true. Fix $t>0$ and let $\alpha=\alpha(\sigma, \omega,t)>0$ be the output of
 Lemma \ref{weakerPropEquivDE}. Since a $\delta$-tube has volume $\sim\delta^2$, we always have that $\cE(\sigma, 2)$ is true. Now suppose that $\cE(\sigma, \omega')$ is true for some $\omega'\in [\omega+t,2]$. Applying Lemma \ref{weakerPropEquivDE} followed by Proposition \ref{EiffF}, we have
 \[
\cE(\sigma, \omega')\implies \TcE(\sigma, \omega'-\alpha)\implies \cE(\sigma, \omega'-\alpha).
 \]
 Iterating the above argument, we conclude that $\cE(\sigma, \omega'')$ is true for some $\omega''\leq\omega+t$, so in particular $\cE(\sigma, \omega+t)$ is true.

[REMOVED b0287]
However, $t>0$ was arbitrary, and by the definition of  $\cE$, it is clear that the set
 \[
 \{\omega'\in [\omega,2]\colon \cE(\sigma, \omega')\ \textrm{is true}\}
 \]
 is a closed interval. We conclude that $\cE(\sigma,\omega)$ is true.
\end{proof}


### Operation 6: remove `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Joint closure.

Removed: the statement below and its 2 proof blocks (12 lines).

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}


### Operation 7: add `new:complete-scale-closure` (Theorem N1.2)

Submitter's reason (a hint, never evidence): Joint closure.

New theorem, label `cDAndcEAreTrue`, printed as Theorem N1.2.

[NEW a35e3573561d2cfbb]
\label{cDAndcEAreTrue}
Assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold for $0\le\sigma\le2/3$.

[NEW adfde804001455e16]
Fix $0<\sigma\le2/3$. One average shade gives $\cE(\sigma,2)$ by the tube case of Remark \ref{rmk: RHSF}. For $s\ge\delta$ a stem has $O(\CKT s^2/\delta^2)$ intersecting tubes at angles $\lesssim s$ by containment in its $O(s)$ neighborhood. Dyadic pair overlaps $O(\delta^3/s)$, Cauchy--Schwarz and the singleton slab test give $\cD(\sigma,1)$. The infimum $w$ of joint rates is attained by spending half of each loss just above it. If $w>0$, obtain $\cD(\sigma,u)$ with $u=1$ when $w>1$ and with $0<u<w$ by Proposition \ref{centeredPositiveGain} otherwise. Lemma \ref{weakerPropEquivDE} at $t=w-u$ and Proposition \ref{EiffF} lower $\cE$ to a positive rate at least $u$, so $\cD$ persists. This contradiction gives $w=0$.

[NEW ab5c779e25ba01400]
For final loss $\eps$ choose $\sigma\le\eps/10$ and use $\cE(\sigma,0)$ at loss $\eps/2$. Every slab that counts a tube has volume $\gtrsim\delta^2$. This and tube packing give $m^{-3/2}\ell(\#\tubes)\sqrt{|T|}\lesssim\delta^{-5}$, so this implies $\cE(0,0)$. Its convex error is absorbed in the loss of $\cD(0,0)$. For Corollary \ref{maximalFnCor}, use $\cE(0,0)$ at half loss when $\lambda\ge\delta^\eta$. Otherwise one shade has volume $\gtrsim\lambda\delta^2$, which suffices for $K>1+2/\eta$ by $m^{-1}(\#\tubes)|T|\lesssim1$.


### Operation 8: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Corollary.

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


### Operation 9: add `new:ambient-relative-volume` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Ambient volume.

New lemma, label `ambientRelativeVolume`, printed as Lemma N1.3.

[NEW aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

[NEW a3d72dbd581312e23]
For $a\leq\delta^{L/8}$ the density is at least $a^{8\eta/L}$. Apply $\cF$ with loss $L/2$, selecting $\eta$ for that assertion and using $a\geq c\delta$. Otherwise one shading has volume $\gtrsim\delta^\eta a b\geq\delta^{\eta+L/4}$. Since $b\leq1$ and the dimensionless factor is bounded in Remark \ref{rmk: RHSF}, this proves the bound for $\eta<L/4$.


### Operation 10: add `new:assigned-convex-factoring` (Proposition N1.4)

Submitter's reason (a hint, never evidence): Padded boxes.

New proposition, label `paddedAssignedConvexFactors`, printed as Proposition N1.4.

[NEW ac67e005874623d7d]
\label{paddedAssignedConvexFactors}
For a fixed $D\geq1$, a nonempty polynomial-size family $\mathcal U$ of congruent convex bodies of inradius at least $\delta$ in the unit ball in $\RR^3$ has a subpower refinement $\mathcal U'$ and congruent rectangular factors $\mathcal W$. They form a subpower-balanced partitioning cover with uniqueness among the $D$-dilated boxes. Each box has load at least $\gtrapprox_\delta\CKT(\mathcal U')|W|/|U|$. They factor from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with subpower error.

[NEW a795c4b4ed10070ab]
Apply Proposition \ref{factoringConvexSetsProp} with error $K$ to get the family $\mathcal U_1$ of size $N$, with $\CKT(\mathcal U_1)=M$. Put $v=|U|$. Replace each original factor by its concentric circumscribed John box of volume $w$. Congruence makes $w$ independent of the factor. Assign each member of $\mathcal U_1$ to a box from one original factor containing it and merge coincident boxes. The original cover multiplicity bounds the sum of the original loads by $KN$, while each load is at least $cK^{-1}Mw/v$. Hence the number of boxes is at most $C K^2Nv/(Mw)$.

[NEW aa41d8ba81535b904]
The total incidence of members with $D$-dilates is at most $CD^3K^2 N$ by testing each dilate in $\mathcal U_1$. At least half the members have degree at most twice that bound divided by $N$. Sample boxes independently with probability $p=c_DK^{-2}$ for sufficiently small $c_D$. Every member of this bounded degree has probability at least $p/2$ of its assigned box being the only sampled dilate containing it. Fix a sample retaining at least $pN/4$ members. Discard sampled boxes with load below $pK^{-2}Mw/(8Cv)$, losing at most $pN/8$ members.

[NEW a8ad68dc62e9b8922]
The remaining member count is at least $pN/8$. The loads are bounded above by $Mw/v$ and below by a subpower multiple of $Mw/v$, which proves balance and the stated incidence bound. Counting disjoint assigned populations inside any convex test gives the upper box test. In each box, the global bound $M|Q|/v$ for a convex subset $Q$ divided by its surviving load gives the normalized Frostman convex test. The uniqueness survives discarding boxes.


### Operation 11: add `new:occupied-ball-cutoff` (Lemma N1.5)

Submitter's reason (a hint, never evidence): Occupied cutoff.

New lemma, label `unsaturatedGrainMask`, printed as Lemma N1.5.

[NEW aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.

[NEW a845a628756f2d8fe]
At a dyadic $r\in[\delta,1]$ mark $x$ where $|B(x,r)\cap U|>\lambda r^3$ for $\lambda=\delta^{-t}(\delta/r)^{\omega+\sigma}$. Suppose the marks carry $\delta^{2z}$ of incidence. Discard labels with marked mass below $\delta^{5(z+\eta)}u$ for $u=|T|$, retaining $\gtrsim\delta^{2z+\eta}n$ labels.

[NEW a54b87e5ac3528507]
In one fixed direction cap selected by count, use an $r$ mesh of slopes and transverse intercepts to assign each retained label to a round host of radius $Cr$ and fixed length four. Center its axis nearest the origin; fixed padding contains every $r$-ball about an assigned point. Half-overlap forces nearby directions and transverse offsets at scale $r$, so a residue coloring gives essentially distinct hosts. Choose a color and a common dyadic assigned count $k$ by labels, obtaining $J$ hosts. Shade each host by the $r$-balls about the marks on one assigned tube. Axial interval capacity $O(ru)$ gives density $\gtrsim\delta^{5(z+\eta)}$.

[NEW ab77b0f8837786261]
Contract the hosts into the half-ball. Write $m=\CKT(\tubes)$. The disjoint balanced fine loads give $M=\CKT\lesssim mr^2/(ku)$ and $\FS\lessapprox_\delta\delta^{-O(z+\eta)}$ by pulling back slab strips, whose positive tests have volume comparable to width. The neighborhood convex test gives $D\lesssim\sqrt M$. Apply Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $t/8$, giving $\gtrapprox_\delta\delta^{t/8+O(z+\eta)}r^\omega J^{1-\sigma}(r^2)^{1-\sigma/2}M^{\sigma-1}$. Using $M\lesssim mr^2/(ku)$, $m\leq\delta^{-\eta}$ and $Jk\gtrapprox_\delta\delta^{O(z+\eta)}n$ replaces the last factors by $r^\sigma(nu)^{1-\sigma}$. Each uncontracted shaded point is near a mark, so Fubini inserts $\lambda$, giving the first alternative for small $z,\eta$.

[NEW ae2c03bf2b1210cc5]
At bounded-below $\delta$ take $E=U$. Otherwise delete the marks at all tested radii, including both end radii, costing $O(\delta^z)$ of input incidence. Tile a test body by cubes of diameter $r$, the largest test radius at most $\min(R,1)$. Cubes meeting the body lie in its fixed dilation about an inball. Each cube meeting $E$ is in the $r$-ball of an unmarked point, so summing gives the asserted bound.


### Operation 12: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Incidence retention.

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


### Operation 13: add `new:retained-refined-split` (Proposition N1.6)

Submitter's reason (a hint, never evidence): Retained split.

New proposition, label `refinedInductionOnScaleProp`, printed as Proposition N1.6.

[NEW aa34afa5b6be789ce]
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
\item[(B)] There exists a refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$, retaining at least a $\kappa\delta^\zeta$ fraction of its shade incidence, that is $\delta^{\zeta}$ dense, a number $\rho\in [\delta^{1-\omega/100},\delta^{\omega/100}]$, and a set $\tubes_\rho$ that factors $\tubes'$ above and below with respect to both the Katz-Tao Convex Wolff Axioms and the Frostman Slab Wolff Axioms, both with error $\leq\delta^{-\zeta}$.
\end{itemize}

[NEW a98c81f4321723e43]
For bounded-below $\delta$ one average shade and packing give (A). Choose $L\ll\sigma\zeta$, $\eps_3$ small for the coarse volume tolerance at loss $L$, and $\eps_2\ll\min(1,\omega)\eps_3$, then $\eps_1$ small for the ensuing volume estimates, and $\alpha,\eta$ small for these choices. Apply Proposition \ref{grainsDecomposition} with tolerance $\eps_1$. Its volume output gives (A); otherwise write $\rho,c,(\tubes_1,Y_1),\tubes_\rho,(\mathcal G,Y)$ for its cover and robust decomposition data.

[NEW ab74183082fc46ad9]
Discard parents of local fine density below $\delta^{3\eps_1}$ and apply Proposition \ref{paddedAssignedConvexFactors} to the remaining $\rho$-tubes with fixed padding. Keeping their whole fine families retains $\delta^{O(\eps_1)}$ of the incidence by balance. The congruent factors $\mathcal Z$ give the upper Katz--Tao and lower Frostman convex tests. If the retained $m=\CKT(\tubes_\rho)$ is at most $\delta^{-\zeta}$, the upper slab test passes by balance, the lower slab test comes from the grains output, and the lower convex test follows from the global convex test by affine invariance. In this branch the grains refinement followed by the balanced parent restriction retains $\gtrapprox_\delta\delta^{O(\eps_1)}$ of the entering incidence, which gives (B) with its stated retention since $\eps_1\ll\zeta$. Otherwise the factor load bound gives \begin{equation}\label{lotsOfRhoTubesInsideEachZ}\#\tubes_\rho[Z]\gtrapprox_\delta\delta^{-\zeta}|Z|/|T_\rho|.\end{equation}

[NEW a2bbd8c7b42f0ca35]
In the high-$m$ branch choose padded uniqueness with an absolute padding large enough for the following changes. Give each factor an axial interval of length two containing the axial projections of its assigned tubes in the unit ball. If a short width exceeds one, retain one of finitely many fixed-mesh slope and intercept classes in the wide coordinates, rotate the axis there to its chosen slope, and use width one there. The narrow coordinates are left fixed. Each modified box keeps a constant fraction of its assigned children and is comparable by fixed dilations to the former box. Padded uniqueness, the relative lower tests and the upper convex test therefore persist, as does the load bound. Denote the modified family again by $\mathcal Z$.

[NEW afc5d4338d0cdfdbc]
Write $t\times\theta\times2$ for the host dimensions, with $\rho\leq t\leq\theta\leq1$. Proposition \ref{PropALLbPropGen} at loss $\eps_2$ applies to the balanced covers. The fine convex, fine slab and local slab errors, and the retained population, cost $\delta^{O(\eps_1)}$ in its estimate. The gain $(\theta/t)^\omega$ yields (A) unless $t\geq\delta^{\eps_3}\theta$, since $\eps_2+O(\eps_1)<\omega\eps_3/2$. Keep the actual factors $Z$ as hosts, with their original assigned $\rho$ families, and dyadically equalize loads by incidence. The fixed-mesh selections kept a constant fraction by count in each kept parent, so the earlier fine density floor and the two balances give $\gtrapprox_\delta\delta^{O(\eps_1)}$ retention of the original fine incidence. The padded uniqueness and Lemma \ref{ellipsoidLem} exclude half-volume overlap of distinct hosts, taking the fixed padding sufficiently large.

[NEW a6367791a5f0871ae]
\eqref{lotsOfRhoTubesInsideEachZ} implies that for each $Z\in\mathcal Z$ we have $\#\tubes_\rho[Z]\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2$, and hence
\begin{equation}\label{manyTubesRho}
\#\tubes_\rho\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2(\#\mathcal Z).
\end{equation}

[NEW ae2863fa0ce3f5bdc]
Apply Lemma \ref{unsaturatedGrainMask} to the retained fine arrangement with loss $h\ll\eps_2(\omega+\sigma)$, taking $\eps_1$ small for its input tolerance. A volume exit absorbs the fraction $\delta^{O(\eps_1)}$ lost from the original population and gives (A). Otherwise use its set $E$. Intersect each grain shade with $E$ and with the original fine union in its assigned parent. The common fine multiplicity and disjoint grain shades there transfer the incidence retention to grain mass. The bound on $E$ in each grain and the initial density imply $a\leq\delta^{1-\eps_2}$ if $h$ and $\eps_1$ are small enough. Set $\mathcal G_{Z}=\bigcup_{T_\rho\in\tubes_\rho[Z]}\mathcal G_{T_\rho}$. Divide both transverse coordinates by $\theta$ in each $Z$. Since grain axes make angle $O(\theta)$ with the parent and their short normals have longitudinal component $O(\theta)$, their images have John sides comparable to $a/\theta,\rho c/\theta,c$. Enclose them in comparable prisms with the corresponding tangent planes. By packing and a fixed coloring these enclosures may be taken essentially distinct at constant incidence cost. Apply Lemma \ref{everySetHasARegularShadingLem} to the image shade in each enclosing prism. The retained relative measure is at least one half, and the common fine multiplicity transfers this to incidence. Discard those with density below a fixed small power $\delta^{C\eps_1}$.

[NEW ad75703b95d5f3f53]
The unit-parent chart scales only the transverse coordinates. Its enclosing models have sides comparable to $a/\theta,\rho c/\theta,c$, all absolutely bounded since a grain lies in a unit parent and $\rho\lesssim\theta$. Put $A=\delta^{1-\eps_2}/\rho$. If points where two incident normalized planes have angle greater than $C_0 A/c$ carry half the grain incidence, some retained model has a subset of its shade of relative mass $\gtrapprox_\delta\delta^{O(\eps_1)}$ with a partner at angle at least $A/c$. This test is vacuous when $A\gtrsim c$. Lemma \ref{OnePrismWithTangentPlanes} gives density $\gtrapprox_\delta\delta^{O(\eps_1)}$ of the shaded union in the thickening of that model by $(\rho c/\theta)(A/c)$. The inverse body has inradius $\gtrsim\rho A=\delta^{1-\eps_2}$, contradicting the upper density for $E$ when $\eps_1$ and $h$ are sufficiently small. Thus we can keep points of small plane diameter and retain a constant fraction of this grain incidence. If two such grain shades meet, their normalized centers are within $O(c)$ tangentially and $O(A)$ normally by comparing with their meeting point. The inverse parent map gives a physical containing prism with sides comparable to $\theta A,\theta c,c$ for all the grains meeting a given grain shade. In the case $A\gtrsim c$ the whole range of meeting grains already fits such a prism. The refinements used only point masks on whole fine lists within each old $\rho$ parent, so their common fine multiplicity persists on every retained grain shade.

[NEW a1507fccf30c82c4b]
Restrict grain masks by whole fine lists, preserving the common $\mu_{\operatorname{fine}}$. Choose a retained $\rho$ parent of relative fine incidence density $\gtrapprox_\delta\delta^{O(\eps_1)}$, by balance and mass retention. In its actual coordinates the short lengths are comparable to $\delta/\rho$, the local tests hold, and $D\lesssim\sqrt{\CKT}$. Apply Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $\eps_2$. Divide incidence by the lower union bound, using balanced populations and \eqref{manyTubesRho}: \begin{equation}\label{upperBdMuFine}\mu_{\operatorname{fine}}\lessapprox_\delta\delta^{-O(\eps_2)+\sigma\zeta-\sigma\eps_3}(\delta/\rho)^{-\omega}\big((\#\tubes_1/\#\mathcal Z)\delta\rho/\theta^2\big)^\sigma.\end{equation}

[NEW a46b665ec8bb2abf0]
After refining the pair $(\mathcal{G},Y)_{a\times\rho c \times c}$ by a $\approx_\delta 1$ factor (this in turn refines $(\tubes_1,Y_1)_\delta$ by a similar quantity), we can find a number $\mu_{\operatorname{medium}}$ so that for each $Z\in\mathcal Z$ and each $x\in\bigcup_{G\in\mathcal{G}_{Z}}Y(G)$, we have
\[
\#\{G \in \mathcal{G}_{Z} \colon x\in Y(G)\} \sim \mu_{\operatorname{medium}}.
\]

[NEW a4a933cb93e6fa01f]
In each normalized $Z$, assign the grain models to a net of normal cells at spacing $\min(A/c,1)$ and center grids of widths $\min(A,c),c,c$ in those frames. At each retained point only $O(1)$ cells contribute, by the angular bound and containment of the incident centers in comparable boxes through that point. Keep the points at which an assigned cell contributes at least a small fixed multiple of $\mu_{\rm medium}$ of the incident grains, retaining a fixed fraction by summing the discarded counts over the bounded number of cells. Some cell has average density $\gtrapprox_\delta\delta^{O(\eps_1)}$ in its assigned family. In its physical preimage the grain squares vary by $O(c)$ tangentially, $O(A)$ normally and $O(A/c)$ in their normals. The map $n'\mapsto B^Tn'/|B^Tn'|$ with $B=\operatorname{diag}(\theta^{-1},\theta^{-1},1)$ passes normalized to physical normals. It has bounded derivative on these normals because their transverse components are bounded below, by the longitudinal speed of each grain axis. Cut these ranges at the square scales $c,a/\rho,a/(\rho c)$; the ratio $A/(a/\rho)\leq\delta^{-\eps_2}$ gives at most $\delta^{-O(\eps_2)}$ classes. Within a class the squares lie in twice a representative's square after choosing the net spacings with small constants. The local convex tests sum to $\CKT\lesssim\delta^{-O(\eps_2)}$ for the combined family.

[NEW afe81c6438475af77]
Normalize this cell by its widths $A_*=\min(A,c),c,c$. The resulting grains have short sides comparable to $a/(\theta A_*)$ and $r=\rho/\theta$, with both in $[\delta^{O(\eps_2)}r,O(r)]$. Use congruent enclosing prisms and a fixed contraction into the half-ball. Drop labels of density below half the cell mean, retaining half the incidence and at least $\delta^{O(\eps_1)}$ of its labels. The convex bound transfers by containment and fixed John comparison. It also bounds the degree of half-volume overlap; a color selected by mass gives essentially distinct prisms, costing at most $\delta^{-O(\eps_2)}$. With $n$ of them of volume $v$, their convex constant $m$ satisfies $\FS\lesssim m/(nv)$ and the neighborhood count gives $D\lesssim\sqrt m$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume}, at loss $\eps_3/2$, give union volume $\gtrapprox_\delta\delta^{\eps_3/2+O(\eps_2)}r^{\omega+\sigma}nv$. It lies where the original cell count was $\gtrsim\mu_{\rm medium}$. The original cell population costs at most $\delta^{-O(\eps_2)}$ relative to $n$ by the individual and average density floors, and its incidence is at most its original population times $O(v)$. Thus
\begin{equation}\label{upperBdMuMedium}
\mu_{\rm medium}\lessapprox_\delta\delta^{-2\eps_3}r^{-\omega-\sigma}.
\end{equation}

[NEW a81fe7ef18469aaa3]
Write $N=\#\tubes$, $J=\#\mathcal Z$, $u=|T|$ and $M=\mu_{\rm fine}\mu_{\rm medium}$. Of $O(J/\theta)$ host $\theta$-cubes mark those with incidence at least $s=c_0\delta^{C\eps_1}Nu\theta/J$, keeping half by the retained mass bound and small $c_0$. The capacity is $O(\theta)$ times the full volume of the assigned fine loads, hence $\lessapprox_\delta Nu\theta/J$ by balance. Shade each box by intersections with $C'\theta$-balls about fine points in its marked cubes. The balls overlap boundedly per box and have intersection volume $\gtrsim t\theta^2$, giving relative coarse density $\gtrapprox_\delta\delta^{O(\eps_1)}$ on average. Every marked point sees fine volume $\gtrsim s/M$ within $O(\theta)$ in its host. Fubini supplies the comparison factor $s/(\theta^3M)$.

[NEW ab527a5ac4d7081b3]
The factor upper convex test, and the slab test counting the balanced disjoint assigned fine loads, give power losses $\delta^{-O(\eps_1)}$ on the actual boxes. Contract into the half-ball; their aspect ratio gives $D\lesssim(\theta/t)^{1/2}$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} give coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiply by the Fubini factor and insert \eqref{upperBdMuFine} and \eqref{upperBdMuMedium}. This yields $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+L+O(\eps_3)}Nu(N\delta)^{-\sigma}$, which gives (A) for $L\ll\sigma\zeta$ and sufficiently small $\eps_3$.


### Operation 14: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Convolution.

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


### Operation 15: add `new:cordoba-slab-overlap` (Lemma N1.7)

Submitter's reason (a hint, never evidence): Slab overlap.

New lemma, label `cordobaLem`, printed as Lemma N1.7.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ab91d8988b8ebd81a]
Fix $S\subset N_{C\delta}(H)$. The slabs $V$ meeting $S$ lie in a ball $B$ of bounded radius. Those with $|V\cap S|/|V|\geq t>0$ are in $B\cap N_{C_nC\delta/t}(H)$ by Lemma \ref{ellipsoidLem}. The convex test gives total volume $O(m\min(1,\delta/t))$. Integrate in $t\in(0,1]$ to obtain $\sum_V|V\cap S|\lesssim m|S|(1+|\log\delta|)$. Summing this controls the squared $L^2$ norm of $\sum_S1_{Y(S)}$. Cauchy--Schwarz on its support gives \eqref{cordobaEstimate}, since its integral is at least $\lambda\sum_S|S|$.


### Operation 16: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Slab overlap.

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW af11ea52481056bc8]
For $\sigma>0$ use Lemma \ref{centeredPositiveGain}. For $\sigma=0$ the closure result \ref{cDAndcEAreTrue} gives $\cD(0,0)$, hence any gain at most $\omega/2$.


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a84f2602a7ac7c9a6]
Theorem \ref{cDAndcEAreTrue} gives both assertions at rate zero, so both hold for every $\omega\ge0$ by monotonicity.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a28501f50eef3c376]
Use the $\cD(1/2,0)$ conclusion of Theorem \ref{cDAndcEAreTrue}.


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


## Obligations

### O-proof:new:centered-positive-gain

Is the proof of the new unit `new:centered-positive-gain` (operation above) a complete and correct proof of its statement?

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:complete-scale-closure

Is the proof of the new unit `new:complete-scale-closure` (operation above) a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:ambient-relative-volume

Is the proof of the new unit `new:ambient-relative-volume` (operation above) a complete and correct proof of its statement?

### O-proof:new:assigned-convex-factoring

Is the proof of the new unit `new:assigned-convex-factoring` (operation above) a complete and correct proof of its statement?

### O-proof:new:occupied-ball-cutoff

Is the proof of the new unit `new:occupied-ball-cutoff` (operation above) a complete and correct proof of its statement?

### O-proof:new:retained-refined-split

Is the proof of the new unit `new:retained-refined-split` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-ref:cDAndcEAreTrue@b0040

The kept passage below (block b0040 of `frame:1.3`) refers to `cDAndcEAreTrue`. That label was defined by text this entry removes and is now defined by the new block a35e3573561d2cfbb of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

Old text of `cDAndcEAreTrue`:

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

New text of `cDAndcEAreTrue`:

[NEW a35e3573561d2cfbb]
\label{cDAndcEAreTrue}
Assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold for $0\le\sigma\le2/3$.

Kept passage:

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows


### O-ref:cordobaLem@b0229

The kept passage below (block b0229 of `aLLbProp`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaEstimate`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0177 of `OnePrismWithTangentPlanes`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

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


### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block aa34afa5b6be789ce of `new:retained-refined-split`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aa34afa5b6be789ce]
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
\item[(B)] There exists a refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$, retaining at least a $\kappa\delta^\zeta$ fraction of its shade incidence, that is $\delta^{\zeta}$ dense, a number $\rho\in [\delta^{1-\omega/100},\delta^{\omega/100}]$, and a set $\tubes_\rho$ that factors $\tubes'$ above and below with respect to both the Katz-Tao Convex Wolff Axioms and the Frostman Slab Wolff Axioms, both with error $\leq\delta^{-\zeta}$.
\end{itemize}

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block aa34afa5b6be789ce of `new:retained-refined-split`. Does the passage still hold, read with the new text in place of the old?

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

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`factoringConvexSetsProp` is defined in block b0076 of `factoringConvexSetsProp` (Proposition 4.6), statement:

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

`weakerPropEquivDE` is defined in block b0262 of `weakerPropEquivDE` (Lemma 6.4), statement:

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}
