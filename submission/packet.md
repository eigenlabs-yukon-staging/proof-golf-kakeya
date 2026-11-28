# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Prism factors
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: the paper as published (state 994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c), 4715 lines, 88 pages
- resulting state: bc073ef9b8ee0343d4be04d9dedd063da70d81de1b18e16b49d5a29e24a765be (depth 1), 4313 lines, 80 pages
- cut: 402 lines (an entry must cut at least 54, one page)
- obligations: 27

## Operations

### Operation 1: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Convex

Removed: the statement below and its 19 proof blocks (157 lines).

[REMOVED b0076]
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


### Operation 2: add `new:assigned-convex-factoring` (Proposition N1.1)

Submitter's reason (a hint, never evidence): Convex

New proposition, label `factoringConvexSetsProp`, printed as Proposition N1.1.

[NEW a69f527c06a29bff0]
\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^3$, each of which contains a ball of radius $\delta$. For a fixed $D\geq1$ and $N=\#\mathcal U$, take $K=CD^3(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ for a sufficiently large constant. Thus $K\lessapprox_\delta1$ when $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^3$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate} There is always a choice of rectangular boxes for which each retained member belongs only to its assigned box among the concentric $D$-dilates. If the input consists of unit-length tubes in a fixed $1/100$-tube centered at the origin, each output box has length two and dyadic short dimensions at most one. It lies in a fixed concentric dilation of any tube containing the input family.

[NEW a6274e6f8b7117817]
Write $v=|U|$ for $U\in\mathcal U$. If $\CFC(\mathcal U)=1$, take $\mathcal U'=\mathcal U$ and $\mathcal W=\{B(0,1)\}$. This has Katz--Tao constant one, preserves the Frostman constant under normalization, and the incidence lower bound follows from $\CKT(\mathcal U)\le Nv$. If $\CKT(\mathcal U)=1$, take $\mathcal U'=\mathcal W=\mathcal U$: each $U$ contains exactly one member, and the normalized Frostman constant is $|U^U|^{-1}=O(1)$ by John's theorem.

[NEW acd98a25a056a0887]
For the padded rectangular choice run the following construction, also in the two exceptional cases. While any members remain, maximize their Katz--Tao ratio over convex test sets and delete all members in a maximizing set, assigning them to that set. A maximizer exists among the finite collection of closed convex hulls of subfamilies. The ratios decrease along this process and lie in $[1,N]$. Enclose each maximizing set in the box of its dilated John ellipsoid, rounding the sorted semiaxes up to the dyadic grid starting at $\delta$. For unit tubes in the fixed narrow tube, the hull lies in $B(0,3/5)$ and contains a unit segment. Center its long interval at the midpoint of the extreme projections and set the length to two. The second John semiaxis is at most $1/100$, since the two longest ellipsoid axes span a plane with a line perpendicular to the narrow tube. Thus the enlarged and rounded shorter sides are at most one. The boxes lie in a fixed John dilation of the hull, hence in a fixed concentric dilation of any tube containing the input. This enlarges volume by at most an absolute factor $C_1$, and there are at most $P=O((1+\log(1/\delta))^3)$ box dimensions. Jointly pigeonhole the box dimensions and the dyadic ratio level $[m,2m)$, retaining at least $N/(LP)$ assigned members, where $L=1+\lfloor\log_2 N\rfloor$. The suffix starting with the first selected step has Katz--Tao constant at most $2m$. Every selected box of common volume $w$ contains at least $mw/(C_1v)$ of its originally assigned members and at most $2mw/v$ members of that suffix.

[NEW a65ad24223192c0a4]
Merge coincident boxes and denote the retained assigned family by $\mathcal V_0$. With $A=2C_1D^3$, the incidence sum for the $D$-dilates is at most $A\#\mathcal V_0$, so at least half the members belong to at most $2A$ dilated boxes. Sample each box independently with probability $p=1/(4A)$. Retain a member of degree at most $2A$ only if its assigned box is sampled and no other sampled dilated box contains it, giving probability at least $p/2$. With $R$ retained members, $S$ sampled boxes, and $H=mw/(8C_1v)$, we have $\mathbb E(R-HS)\geq p\#\mathcal V_0/8$. Fix a realization attaining this bound. Apply Lemma \ref{graphRefinementLemma} to the graph with one assigned edge per retained member. It keeps at least $R/2$ members, each surviving box having at least $h=H/4$ of them.

[NEW a47ad7477f526ce71]
Each surviving box contains between $h$ and $2mw/v$ of the remaining members $\mathcal U^{\prime}$, and no member belongs to a second surviving $D$-dilate. This gives balance and \eqref{lotsOfUinW} since $\CKT(\mathcal U^{\prime})\leq 2m$. A convex test set containing some boxes contains their disjoint assigned populations, so $\#\mathcal W[Q]\leq64C_1|Q|/w$. Likewise $\#\mathcal U^{\prime}[Q]\leq2m|Q|/v$ for any convex $Q\subset W$, giving the normalized Frostman bound $O(1)$ by John comparability. We have $\#\mathcal U^{\prime}\geq N/(128C_1D^3LP)$. The bound $LP\lesssim(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ proves the claimed retention and error.


### Operation 3: remove `slabWolffFactoring` (Proposition 4.8)

Submitter's reason (a hint, never evidence): Selector

Removed: the statement below and its 5 proof blocks (50 lines).

[REMOVED b0102]
\begin{prop}\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $\delta^{-\eps}$.

	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.

	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log \#\mathcal{U})^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{prop}


### Operation 4: add `new:nested-slab-factors` (Proposition N1.2)

Submitter's reason (a hint, never evidence): Selector

New proposition, label `slabWolffFactoring`, printed as Proposition N1.2.

[NEW afd721322f087ca57]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

[NEW a8b44d310c14cb4ad]
Start at the unit ball. In each node $W$ apply Lemma \ref{findingSlabsLem} in its John coordinates at density $2^{-j}\delta^\eta$ at depth $j$, with volume floor $c\delta^3$. Use children $W\cap\phi_W^{-1}S$ for its partitioning slabs of widths $s$. First differing splits give literal partition and disjoint shading. Stop a child when $s\ge c_1\delta^{\eps/2}$. Otherwise $|W\cap\phi_W^{-1}S|\lesssim s|W|\le\delta^{\eps/2}|W|$ for small $c_1$. Every node contains an input body, so depth is $O(1+1/\eps)$. The lemma's retention and successive density halves give the required mass for small $\eta$ and $\delta$.

[NEW a903ef76a879eb7ab]
For a terminal child, the inverse John map into the parent has bounded norm. A positive slab test in child coordinates contains a segment of length $\gtrsim d_0$, with midpoint a fixed distance inside the unit ball. Its capped strip width is comparable to its volume, and the inverse test is contained in a strip of comparable width. The relative strip estimate gives $\FS\lesssim_{d_0}1/s\le\delta^{-\eps}$ for small $\delta$.

[NEW a525f1348f0ed0739]
At bounded-below $\delta$ there are only boundedly many bodies: compactness in Hausdorff distance at uniform inradius implies nearby bodies overlap more than half. Use one body of largest shade as its own factor. Its John image contains the central radius-$1/3$ ball, and every slab containing that ball in the unit ball has volume greater than one. Bounded inverse John maps give $d_0\gtrsim1$ for tubes and preserve essential distinctness.


### Operation 5: remove `findingSlabsLem` (Lemma 4.10)

Submitter's reason (a hint, never evidence): Selector

Removed: the statement below and its 6 proof blocks (75 lines).

[REMOVED b0108]
\begin{lem}\label{findingSlabsLem}
Let $\lambda\in(0,1]$, let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\lambda|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U)\subset Y(U),\ U\in\mathcal{U}'$; and a set $\mathcal{S}$ of infinite slabs (i.e.~the $s$-neighbourhood of a hyperplane in $\RR^n$) with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{S}$ is a partitioning cover of $\mathcal{U'}$.

	\item If $S\in\mathcal{S}$ has thickness $s$, then the (rescaled) sets $\mathcal{U}'[S]$ have Frostman Slab Wolff constant $O(s^{-1})$. More concretely, if $\tilde S \subset S$ is a $s\times 2\times\ldots\times 2$ slab that contains the convex sets from $\mathcal{U}'[S]$, then $\FS(\mathcal{U}^{'\tilde S})\lesssim s^{-1}$.

	\item The sets $\bigcup_{U\in\mathcal{U}'[S]}Y'(U)$, $S\in\mathcal{S}$ are pairwise disjoint.

	\item $|Y'(U)|\geq \frac{\lambda}{2}|U|$ for each $U\in\mathcal{U'}$, and
	\begin{equation}\label{enoughMassPreserved}
		\sum_{U\in\mathcal{U}'}|U| \gtrsim \log(\lambda^{-1}\delta^{-1}\#\mathcal{U})^{-1}\lambda \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{lem}


### Operation 6: add `new:weighted-slab-selection` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Selector

New lemma, label `findingSlabsLem`, printed as Lemma N1.3.

[NEW a789b8d5511e53756]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body keeps density at least $\lambda/2$. Group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of each group's body volume contributed by bodies contained in any width-$u$ strip is $O_n(u/s_i)$.

[NEW a57892aeda0f66277]
At each step choose $S_i$ with $q_i=s_i^{-1}\sum_{U\subset S_i}|U|$ at least half the current maximum. Assign the contained bodies, clip the remaining shadings outside $S_i$, and discard any below half the original density threshold. For a body with overlap fraction at least $t$ with $S_i$, Lemma \ref{ellipsoidLem} puts it in $N_{C_ns_i/t}(H_i)$. The total volume of such bodies is $O_n(q_i s_i/t)$ by maximality, also for widths exceeding one by the centered unit-width test. Integrate its minimum with the total volume over $0<t\leq1$. Since $q_i s_i\geq v$, the clipped shading volume at this step is $O_n(Lq_i s_i)$. Charging removed bodies yields total assigned volume $\gtrsim_n\lambda L^{-1}\sum_U|U|$. The assigned shading unions are already disjoint.

[NEW ac3151c6ff62587cd]
Keep one dyadic range of $q_i$ by assigned volume, retaining volume $M\gtrsim_n\lambda L^{-2}\sum_U|U|$. There are $O_n(L)$ ranges, since $q_i\geq v$ and $s_i\gtrsim_n v$. All these assignments were present at the first selected step. Its maximal strip test bounds the total selected volume contained in any $S_i$ by $4q_i s_i$. Thus $\sum_U d_U|U|\leq4M$, where $d_U$ counts selected slabs containing $U$. Sample slabs independently with probability $p=1/8$. Retain a body when only its assigned slab is sampled among those containing it. The union bound gives expected retained volume at least $pM/2$. Subtract one quarter of the expected assigned volume in sampled slabs and fix a realization achieving that difference. Discard sampled groups below one quarter retention. At least $pM/4$ survives, with an actual partition and the prescribed density.

[NEW ae85db7a5fa3c2c46]
The first selected maximality test counts $O_n(q_i u)$ in every width-$u$ strip, while each surviving group has volume $\gtrsim q_i s_i$.


### Operation 7: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Canonical

Removed by this operation (4 blocks):

[REMOVED b0281]
Mirroring the argument in Step 2, refine the shadings $Y(T)$ on each set of tubes $\tubes[T_b]$ to have average density on balls of radius $b$. We define the shading $Y_b(T_b)$ to be the union of those $b$-balls that intersect $\bigcup_{\tubes[T_b]}Y(T)$. Then $(\tubes_b, Y_b)_b$ is $\delta^{\eta}\geq b^{3\eta/\zeta_4}$ dense. We thus have the following analogue of \eqref{boundYTByProduct}:
\begin{equation}\label{boundYTByProductTwoTerms}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq
\bigg(\Big|\bigcup_{T_b\in\tubes_b}Y_\rho(T_b)\Big|\bigg)
\bigg( \inf_{T_b\in\tubes_b}\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|\bigg).
\end{equation}

[REMOVED b0282]
Let $\eps_4 = \frac{\zeta_4(\omega-\omega')}{12}$. If $\zeta_5$ and $\eta$ are selected sufficiently small depending on $\zeta_4$ and $\eps_4$ (which in turn depend on $\omega$ and $t$), then we can use the estimate \eqref{defnCDEqn} from Assertion $\cD(\sigma,\omega)$ to conclude that
\begin{equation}\label{volumeBdOnTb}
\Big|\bigcup_{T_b\in\tubes_b}Y_\rho(T_b)\Big| \gtrsim b^{\omega+\eps_4}(\#\tubes_b)|T_b|\big((\#\tubes_b)|T_b|^{1/2}\big)^{-\sigma}.
\end{equation}

[REMOVED b0283]
Finally, we would like to obtain the estimate
\begin{equation}\label{volumeBdOnTInsideTb}
\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|\gtrsim \delta^{\eps_4}\big(\frac{\delta}{b}\big)^{\omega'}\Big((\#\tubes^{T_b})^{1/2}\frac{|T|}{|T_b|}\Big)^{\sigma}.
\end{equation}
When $\delta/b>\delta^{\eps_4/2}$, we have that \eqref{volumeBdOnTInsideTb} follows from the elementary fact that the shading on each $Y(T)$ is $\gtrapprox \delta^{\eta}$ dense, and the union on the LHS of \eqref{volumeBdOnTInsideTb} is bounded by the volume of a single tube. On the other hand, when $\delta/b\leq\delta^{\eps_4/2}$, we have that \eqref{volumeBdOnTInsideTb} follows from the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega')$, provided $\zeta_5$ is chosen sufficiently small depending on $\zeta_4$ and $\eps_4$, since $\CFC(\tubes^{T_b})\lessapprox \delta^{-\zeta_5}$.

[REMOVED b0284]
Since $\#\tubes^{T_b}\lessapprox m \delta^{-2\zeta_5}\frac{|T|}{|T_b|}$ for each $T_b\in\tubes_b$ (where $m= \CKT(\tubes)$), \eqref{volumeBdOnTInsideTb} becomes
\begin{equation}\label{volumeBdOnTInsideTbUseful}
\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|
\gtrsim \delta^{\eps_4+2\zeta_5}\big(\frac{\delta}{b}\big)^{\omega'} m^{-1}(\#\tubes^{T_b})\frac{|T|}{|T_b|}\Big(m^{-3/2}(\#\tubes^{T_b})\Big(\frac{|T|}{|T_b|}\Big)^{1/2}\Big)^{-\sigma}.
\end{equation}
Combining \eqref{boundYTByProductTwoTerms}, \eqref{volumeBdOnTb}, \eqref{volumeBdOnTInsideTbUseful}, and \eqref{lowerBdOnB}, we conclude that if we select $\zeta_5\leq\zeta_4(\omega-\omega')/12$, then
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
& \geq  \delta^{\omega'+\eps_4+2\zeta_5}b^{\omega-\omega' + \eps_4} m^{-1}(\#\tubes)|T|\Big(m^{-3/2}(\#\tubes)|T|^{1/2}\Big)^{-\sigma}\\
& \geq  \delta^{\omega' - \frac{\zeta_4(\omega-\omega')}{12}} m^{-1}(\#\tubes)|T|\Big(m^{-3/2}(\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\end{split}
\end{equation}
We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_4t}{12},$ and $\eta>0$ is chosen sufficiently small.
\end{proof}


### Operation 8: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Canonical

Removed by this operation (2 blocks):

[REMOVED b0279]
If the prisms in $\mathcal{W}$ are flat, in the sense that they are comparable to $a\times b\times 1$ prisms with $a\leq\delta^{\zeta_5}b$, then we can apply Proposition \ref{aLLbProp}(A) with $\eps_3 = \zeta_5\omega'/2$ to conclude that
\begin{equation}\label{conclusionStep4Flat}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{\omega'+\eps_3}\Big(\frac{b}{a}\Big)^{\omega'} (m')^{-1}(\#\tubes')|T|\big((m')^{-3/2}(\ell') (\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
&\gtrapprox \delta^{\omega'-\frac{\zeta_5\omega'}{2}+2\eta}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{split}
\end{equation}
In the second inequality, we used the fact that $\#\tubes'\geq \delta^{\eta}\#\tubes$; $\ell':=\FS(\tubes')\lessapprox \delta^{-\eta}$; $m':=\CKT(\tubes')\leq m$; and $\sigma\leq 2/3$. We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_5\omega}{4} \leq\frac{\zeta_5\omega'}{4}  $ and $\eta>0$ is chosen sufficiently small.

[REMOVED b0280]
Finally, we consider the case where the prisms in $\mathcal{W}$ are not flat, in the sense that $a\geq\delta^{\zeta_5}b$. In this case we can replace each prism $W\in\mathcal{W}$ by its $b$-neighbourhood, and then refine the corresponding set of $b$-tubes $\tubes_b$ by a factor of $(b/a)^3 \leq \delta^{-3\zeta_5}$ (this is the number of essentially distinct $a\times b\times 1$ prisms that can fit inside a $b$ tube) so that the tubes in $\tubes_b$ are essentially distinct. Since $|W|\lessapprox_\delta \delta^{\zeta_4}$ and $a\geq\delta^{\zeta_5}b$, we have
\begin{equation}\label{lowerBdOnB}
b\lessapprox_\delta \delta^{\zeta_4/2 - \zeta_5}\leq \delta^{\zeta_4/3}.
\end{equation}
To recap, the set $\tubes_b$ has the following properties.
\begin{itemize}
	\item $\CKT(\tubes_b)\lesssim \frac{b}{a}\CKT(\mathcal{W})\lessapprox_\delta \delta^{-\zeta_5}\leq b^{-3\zeta_5/\zeta_4}.$
	\item $\FS(\tubes_b)\lesssim\delta^{-3\zeta_5}\FS(\mathcal{W})\lessapprox_\delta \delta^{-3\zeta_5}\FS(\tubes) \lessapprox_\delta \delta^{-3\zeta_5-\eta}$.
	\item For each $T_b\in\tubes_b$, we have $\CFC(\tubes^{T_b})\lesssim \frac{b}{a}\CFC(\tubes^{W})\lessapprox_\delta \delta^{-\zeta_5}$, where $\mathcal{W}\ni W\subset T_b$ is the prism containing all of the tubes in $\tubes[T_b]$.
	\item For each $T_b\in\tubes_b$, we have $\#\tubes^{T_b} \lessapprox_{\delta}  \CKT(\mathcal{W}) \frac{b}{a}  \#\tubes^W \lessapprox_{\delta}  \frac{b}{a} m \frac{|W|}{|T|} \lessapprox_{\delta} \delta^{-2\zeta_5} m \frac{|T_b|}{|T|}.$
\end{itemize}
(For the second item above, we make crucial use of the fact that $\FS(\tubes)\leq\delta^{-\eta}$, which is why the conclusion of Lemma \ref{weakerPropEquivDE} only says that $\TcE(\sigma,\omega'-\alpha)$ is true, rather than the superficially stronger statement $\cE(\sigma,\omega'-\alpha)$).


### Operation 9: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Canonical

Removed by this operation (2 blocks):

[REMOVED b0275]
\noindent{\bf Step 3.} Suppose that Conclusion (C) of Proposition \ref{tubeTricotProp} holds, i.e. there is a set $\mathcal{W}$ of $a\times b\times 1$ prisms, with $a\leq\delta^{\zeta_2/100}b$, so that $\mathcal{W}$ satisfies the hypotheses of Proposition \ref{aLLbProp}(B): $\mathcal{W}$ factors $\tubes$ above and below with respect to the Frostman Convex Wolff Axioms with error $O(\delta^{-\zeta_3})$. And for each $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\lesssim\delta^{-\zeta_3}$.

[REMOVED b0276]
Let $\eps_2 = \zeta_2\omega/200$. If $\zeta_3$ is selected sufficiently small depending on $\zeta_2$ and $\eps_2$ (both of these numbers in turn ultimately only depend on $\omega$ and $t$) and if $\eta>0$ is selected sufficiently small, then by Proposition \ref{aLLbProp}(B) (with $\eps_2$ in place of $\eps$) we have
\begin{equation}\label{case3Estimate}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| &\gtrsim \delta^{\omega'+\eps_2}\Big(\frac{b}{a}\Big)^{\omega'}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}\\
& \geq \delta^{\omega'+\eps_2}\delta^{-\frac{\zeta_2\omega}{100}}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}\\
& \geq \delta^{\omega'-\frac{\zeta_2\omega}{200}}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{split}
\end{equation}
Combining \eqref{lotsOfTubes} and \eqref{case3Estimate},  we verify that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_2\omega}{400}$; $\zeta_4<\frac{\zeta_2\omega}{500}$; and $\eta>0$ is chosen sufficiently small.


### Operation 10: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Canonical

Removed by this operation (5 blocks):

[REMOVED b0269]
\noindent{\bf Step 2.} Suppose that Conclusion (B) of Proposition \ref{tubeTricotProp} holds. We will define shadings $Y_\tau$ and $Y_\rho$ on the sets of tubes $\tubes_\tau$ and $\tubes_\rho$ as follows. For each $T_\tau\in\tubes_\tau$, we refine the shading on $\tubes[T_{\tau}]$ to have average density on balls of radius $\tau$ (see \eqref{densityRho} and the surrounding discussion). We define the shading $Y_\tau(T_\tau)$ to be the union of those $\tau$-balls that intersect $\bigcup_{\tubes[T_\tau]}Y(T)$. We perform the analogous procedure to define $Y_{\rho}$ (this induces a refinement on the shadings $Y_\tau$ and $Y$).

[REMOVED b0270]
After these steps have been performed, $(\tubes_\rho, Y_\rho)_\rho$ is $\delta^{O(\eta)}$ dense; each pair $(\tubes_\tau^{T_\rho},Y_\tau^{T_\rho})_{\tau/\rho}$ is $\delta^{O(\eta)}$ dense; and each pair $(\tubes^{T_\tau}, Y^{T_{\tau}})_{\delta/\tau}$ is $\delta^{O(\eta)}$ dense. Furthermore, we have
\begin{equation}\label{boundYTByProduct}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq
\bigg(\Big|\bigcup_{T_\rho\in\tubes_\rho}Y_\rho(T_\rho)\Big|\bigg)
\bigg( \inf_{T_\rho\in\tubes_\rho}\Big|\bigcup_{T_\tau^{T_\rho} \in\tubes_\tau^{T_\rho}}Y_{\tau}^{T_\rho}(T_\tau^{T_\rho})\Big|\bigg)
\bigg( \inf_{T_\tau\in\tubes_\tau}\Big|\bigcup_{T^{T_\tau} \in\tubes^{T_\tau}}Y^{T_\tau}(T^{T_\tau})\Big|\bigg).
\end{equation}
Our next task is to estimate the three terms on the RHS of \eqref{boundYTByProduct} as follows.
\begin{align}
\label{estimateScaleRho}
\Big|\bigcup_{T_\rho\in\tubes_\rho}Y_\rho(T_\rho)\Big| & \geq \delta^{\eps_1}\rho^{\omega'}\big((\#\tubes_\rho)^{1/2}|T_\rho|\big)^\sigma,\\
\label{estimateScaleRhoTau}
\inf_{T_\rho\in\tubes_\rho}\Big|\bigcup_{T_\tau^{T_\rho} \in\tubes^{T_\rho}}Y_{\tau}^{T_\rho}(T_\tau^{T_\rho})\Big|
& \geq \delta^{\eps_1} \Big(\frac{\tau}{\rho}\Big)^{\omega}\Big(\Big(\frac{\#\tubes_\tau}{\#\tubes_\rho}\Big)^{1/2} \frac{|T_\tau|}{|T_\rho|}\Big)^\sigma,\\
\label{estimateScaleTauDelta}
\inf_{T_\tau\in\tubes_\tau}\Big|\bigcup_{T^{T_\tau} \in\tubes^{T_\tau}}Y^{T_\tau}(T^{T_\tau})\Big|
& \geq \delta^{\eps_1} \Big(\frac{\delta}{\tau}\Big)^{\omega'}\Big(\Big(\frac{\#\tubes}{\#\tubes_\tau}\Big)^{1/2} \frac{|T|}{|T_\tau|}\Big)^\sigma,
\end{align}
where $\eps_1 = \frac{\zeta_1}{24}(\omega-\omega')$.

[REMOVED b0271]
First, observe that if we choose $\eta$ sufficiently small, then \eqref{estimateScaleRho} (resp.~\eqref{estimateScaleRhoTau} or \eqref{estimateScaleTauDelta}) immediately holds if $\rho >\delta^{\eps_1/2}$ (resp.~$\delta/\tau > \delta^{\eps_1}/2$). This is because the volume of the union \eqref{estimateScaleRho} is bounded by the volume of a single tube. In particular, we have the following
\begin{itemize}
\item Either \eqref{estimateScaleRho} automatically holds, or $(\tubes_\rho,Y_\rho)_\rho$ is $\rho^{O(\eta/\eps_1)}$ dense and satisfies $\CFC(\tubes_\rho)\lesssim \rho^{-2\zeta_2/\eps_1}$.
\item Since $\eps_1\leq \zeta_1/24$ and $\tau \leq \delta^{\zeta_1/5}\rho$, each pair $(\tubes_\tau^{T_\rho},Y_\rho^{T_\rho})_{\tau/\rho}$ is $(\tau/\rho)^{O(\eta/\eps_1)}$ dense and satisfies $\CKT(\tubes_\tau^{T_\rho})\lesssim (\tau/\rho)^{-2\zeta_2/\eps_1}$ and $\#\tubes_\tau^{T_\rho} \geq (\tau/\rho)^{2\zeta_2/\eps_1}(\rho/\tau)^2$.
\item Either \eqref{estimateScaleTauDelta} automatically holds, or each pair $(\tubes^{T_\tau}, Y^{T_{\tau}})_{\delta/\tau}$ is $(\delta/\tau)^{O(\eta/\eps_1)}$ dense and satisfies $\CKT(\tubes^{T_\tau})\lesssim (\delta/\tau)^{-2\zeta_2/\eps_1}$.
\end{itemize}

[REMOVED b0272]
If we select $\eta$ and $\zeta_2$ sufficiently small, depending on $\omega$ and $t$ (recall that $t\leq \omega-\omega'$) ($\eta$ and $\zeta_2$ also depend on $\eps_1$, but $\eps_1$ only depends on $\zeta_1=\zeta_1(\omega)$, $\omega$ and $t$), then in light of the three bullet points above, the estimates \eqref{estimateScaleRho}, \eqref{estimateScaleRhoTau}, and \eqref{estimateScaleTauDelta} follow from $\cE(\sigma,\omega')$, $\cD(\sigma,\omega)$, and $\cE(\sigma,\omega')$, respectively.

[REMOVED b0273]
Combining \eqref{boundYTByProduct}, \eqref{estimateScaleRho}, \eqref{estimateScaleRhoTau}, and \eqref{estimateScaleTauDelta}, we conclude that
\begin{equation}\label{improvedFrostmanBd}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|  \geq \delta^{3\eps_1}\Big(\frac{\rho}{\tau}\Big)^{\omega-\omega'}\delta^{\omega'}\Big((\#\tubes)^{1/2}|T|\Big)^\sigma
\geq \delta^{\frac{\zeta_1(\omega-\omega')}{8}}\delta^{\omega'}\Big((\#\tubes)^{1/2}|T|\Big)^\sigma.
\end{equation}
Combining \eqref{lotsOfTubes} and \eqref{improvedFrostmanBd}, we verify that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_1 t}{16}$; $\zeta_4<\frac{\zeta_1 t}{17}$; and $\eta>0$ is chosen sufficiently small. Henceforth we shall assume that Conclusion (B) of Proposition \ref{tubeTricotProp} does \emph{not} hold.


### Operation 11: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Canonical

Removed by this operation (2 blocks):

[REMOVED b0266]
We first consider the case where there exists a subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$, and $\CFC(\tubes')\leq\delta^{-\zeta_4}$ (this assumption will remain until Step 4, where we will consider the case where no such subset exists). Abusing notation slightly, we will continue to use $\tubes$ to refer to this subset. In particular, we have that
\begin{equation}\label{lotsOfTubes}
\#\tubes \gtrapprox_\delta \delta^{\eta+\zeta_4}m|T|^{-1},\quad\textrm{and}\quad \CFC(\tubes)\leq\delta^{-\zeta_4}.
\end{equation}

[REMOVED b0267]
If $\zeta_4$ and $\eta$ are chosen sufficiently small compared to $\zeta_1,\zeta_2,\zeta_3$, then we can apply Proposition \ref{tubeTricotProp} to $(\tubes,Y)_{\delta}$, with $\zeta_1,\zeta_2,\zeta_3$ as specified above. We will select $\zeta_1=\zeta_1(\omega)$ and $\eta$ sufficiently small so that if Conclusion (A) of Proposition \ref{tubeTricotProp} holds, then we can use Theorem \ref{WZThm52} to conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega},
\]
and hence \eqref{desiredOmegaOmegaPrimeVolumeBd} holds provided we choose $\alpha(\omega,t)\leq t$. Henceforth we shall assume that Conclusion (A) of Proposition \ref{tubeTricotProp} does \emph{not} hold.


### Operation 12: remove `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Canonical

Removed: the statement below and its 30 proof blocks (210 lines).

[REMOVED b0259]
\begin{prop}\label{tubeTricotProp}
Let $\zeta_1\geq\zeta_2\geq\zeta_3>0$. Then there exists $\eta>0$ such that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes satisfying the Frostman Convex Wolff Axioms with error $\leq\delta^{-\eta}$. Then after replacing $\tubes$ by a $\approx_\delta 1$ refinement, at least one of the following is true.

\begin{enumerate}
	\item[(A)] $\tubes$ satisfies the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\zeta_1},$ in the sense of Definition \ref{convexAtEveryScaleFromAssouadPaper}.

	\item[(B)] There exists $\delta\leq\tau<\rho\leq 1$, with $\tau\leq\delta^{\zeta_1/5}\rho;$ a balanced partitioning cover $\tubes_{\tau}$ of $\tubes$; and a balanced partitioning cover $\tubes_{\rho}$ of $\tubes_{\tau}$ such that the following is true:
	\begin{enumerate}
		\item[(i)] $\CFC(\tubes^{T_\tau})\lesssim \delta^{-\zeta_2}$ for each $T_\tau\in\tubes_\tau$.
		\item[(ii)] $\CKT(\tubes_\tau^{T_\rho})\lesssim \delta^{-\zeta_2}$ and $\#\tubes_\tau^{T_\rho}\geq\delta^{\zeta_2}(\rho/\tau)^2$ for each $T_\rho\in\tubes_\rho$.
		\item[(iii)] $\CFC(\tubes_\rho) \lessapprox_{\delta} \delta^{-\eta}. $
	\end{enumerate}

	\item[(C)] There exists $\delta\leq a<b\leq 1$ with $a\leq\delta^{\zeta_2/100}b$, and a set $\mathcal{W}$ of $a\times b\times 1$ prisms that satisfies the hypotheses of Proposition \ref{aLLbProp}(B): $\mathcal{W}$ factors $\tubes$ above and below with respect to the Frostman Convex Wolff Axioms, with error $O(\delta^{-\zeta_3})$. And for each $W\in\mathcal{W}$, we have $\CKT(\mathcal{W}[N_b(W)])\lesssim\delta^{-\zeta_3}$.
\end{enumerate}
\end{prop}


### Operation 13: add `new:canonical-two-tolerance-trichotomy` (Proposition N1.4)

Submitter's reason (a hint, never evidence): Canonical

New proposition, label `tubeTricotProp`, printed as Proposition N1.4.

[NEW af2a75ac816a43f56]
\label{tubeTricotProp}
Fix $0<\gamma<\zeta_2/100$ and $\xi>0$ with $\zeta_1\geq\zeta_2>0$. There is a sufficiently small $\eta>0$ for which the following holds for all sufficiently small $\delta$. Let $\tubes$ be $\delta$-tubes contained in a fixed $1/1000$-tube through the origin. Each center segment is centered at the point of its axis nearest the origin. Suppose $\CFC(\tubes)\leq\delta^{-\eta}$. A subpower refinement has one of these properties:
\begin{enumerate}
\item[(A)] It satisfies Definition \ref{convexAtEveryScaleFromAssouadPaper} with error $\delta^{-\zeta_1}$.
\item[(B)] There are $\delta\leq\tau<\rho\leq1$, a balanced partitioning $\tau$-cover and a balanced partitioning $\rho$-cover of that cover, with $\tau\leq\delta^{\zeta_1/5}\rho$. Below each $\tau$ parent the normalized fine Frostman convex error is at most $\delta^{-\zeta_2}$. Inside each $\rho$ parent the $\tau$ population is at least $\delta^{\zeta_2}(\rho/\tau)^2$ and has Katz--Tao convex error at most $\delta^{-\zeta_2}$. The $\rho$-family has Frostman convex error $\lessapprox_\delta\delta^{-\eta}$.
\item[(C)] An essentially distinct family $\mathcal W$ of congruent $a\times b\times2$ prisms is a $\delta^{-e}$-balanced partitioning cover and factors the fine tubes above and below with respect to the Frostman convex axioms with error $O(\delta^{-e})$. Here either $a\leq\delta^\gamma b$ and $e=\xi$, or $a\leq\delta^{\zeta_2/100}b$ and $e=4\gamma$. In both cases $\delta\leq a\leq b\leq1$ and $\CKT(\mathcal W[N_b(W)])\lesssim\delta^{-e}$ for each factor $W$.
\end{enumerate}

[NEW aabec0327d5bd98ed]
Testing in the narrow input tube forces $\delta^\eta$ small. On the mesh $r=\delta^{j/N}$ with $1/N=\eta$, use nested dyadic cells of spacing comparable to $r/1000$ in slope and transverse intercept coordinates. Center the unit-length $r$ parents at the corresponding axes, centered longitudinally at the nearest point to the origin. Moving phase coordinates by $h$ changes the segments by $O(h)$, so containment has transverse margin since adjacent radii differ by $\delta^{-\eta}$. At scale one use one axial parent. At each other scale color the cell indices by residues modulo a sufficiently large fixed integer. Same-color enlarged parents cannot intersect in diameter one: this would put the indices within a fixed distance by endpoint comparison. Choose a color by fine population at each scale. This gives nested partitioning covers, including any fixed prescribed enlargement.

[NEW aadc95ebde11cdab3]
For clarity, after any subpower refinement of such a finite tree we can enforce balance and preserve every previous local Frostman bound up to subpower factors. Process the lower levels first. Discard nodes that retained less than a sufficiently small subpower fraction of their previous population, losing a negligible share of the current population at that level since the nodes are disjoint on the leaves. Keep a dyadic class of the remaining node populations by total retained count. At a later level only whole earlier nodes are removed. This gives comparable populations within every level and a subpower relative retention in each surviving node. All the costs remain subpower since the number of levels is fixed.

[NEW af576383e754a9d22]
Process the levels from fine to coarse. In each parent $R$ factor its fine family by Proposition \ref{factoringConvexSetsProp}, in physical coordinates. Keep the locally refined families. If at least half the retained population is in parents with $\CFC(\tubes^R)\leq\delta^{-\zeta_1/2}$, retain those parents and proceed, balancing as just described. If every level passes, we obtain (A). Otherwise at the first failure, at radius $r_i$, retain the bad parents. If $m_R$ is the local Katz--Tao constant and $n_R$ the retained fine count, then $\CFC(\tubes^R)\sim m_R |R|/(n_R|T|)$. The incidence lower bound in Proposition \ref{factoringConvexSetsProp} implies $|W|\lessapprox_\delta\delta^{\zeta_1/2}|R|$ for each factor there. Retain common factor dimensions $a,b$ by dyadic selection of the assigned populations. The ordinary boxes have length two and lie in fixed enlargements of their parents; the exceptional singleton-shaped factors from Katz--Tao constant one are fine tubes and can be selected as a separate round class. Frostman constant one is impossible since the narrow input lies in a unit-ball subregion of volume less than one.

[NEW a1cf42f5a86244c0a]
If $a\leq\delta^\gamma b$, the boxes already give (C) with $e=\xi$. Local tests come from the factoring proposition. An overlap of more than half a box projects to length greater than one along its long axis, so such conflicts are confined to one parent. There, any box has only subpower many boxes meeting it in over half its volume: their congruent edge lengths and substantial overlap put them all in a fixed dilate, so the local Katz--Tao test bounds their count. A conflict coloring retains a subpower share of assigned populations and gives essential distinctness. By selecting a dyadic population class we keep the balance and local tests. The refinements give subpower balance, and the global Frostman bound passes upwards by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A). A box inside the $b$-neighborhood of another must have the same parent, since both $b$ and the transverse spread of the boxes are $O(r_i)$, the boxes contain unit tubes, and the enlarged-parent intersections have diameter less than one. This gives the required local Katz--Tao tests. Overall retention and all subpower losses are absorbed by choosing $\eta$ small relative to $\xi$.

[NEW afb83732d241d2050]
In the other case choose the first mesh radius $\tau\geq Cb$ for a sufficiently large constant $C$. The volume bound gives $\tau\leq\delta^{\zeta_1/5}r_i$ for small $\eta$. Each factor has child axes within $O(b)$ in phase coordinates, so assign all its children to a $\tau$-tube centered at a nearest point of the phase grid of spacing comparable to $\tau/1000$ to one child axis. It is inside the factor's original $r_i$ parent by the margin of that mesh. Since $\tau$ is small, the new family lies in the concentric $1/100$-tube needed for the factor theorem. Color these $\tau$ centers to enforce unique containment of the fine tubes as above and balance the new tree by whole-node selections. The local Frostman tests below each $\tau$ tube follow by summing the original fine tests in $Q\cap W$ over its assigned factors for any convex $Q$: the error is $\lessapprox_\delta |T_\tau|/|W|\leq\delta^{-2\gamma}$. The same error bounds the $\tau$ Katz--Tao tests in each $r_i$ parent. Indeed, a convex test containing some $\tau$ tubes has a fixed dilation containing a distinct assigned factor for each of them, since the factor is in a fixed dilation of its $\tau$ tube. Use the original local test on the factors. These conclusions persist under keeping entire $\tau$ parents.

[NEW ac8520a4c6511d691]
In the balanced tree take the smallest mesh radius $\rho\geq r_i$ with $(\#\tubes_\tau)/(\#\tubes_\rho)\geq\delta^{100\eta}(\rho/\tau)^2$. Scale one qualifies by the upwards Frostman inheritance. If $\rho=r_i$, dyadically equalize its $\tau$ counts by fine mass. The preceding local tests and the population lower bound then give (B). Otherwise the preceding mesh fails. Each $\rho$ parent has $O(\delta^{-4\eta})$ children at that mesh by counting phase cells, so the population ratio at $\rho$ is between $\delta^{100\eta}(\rho/\tau)^2$ and $\delta^{50\eta}(\rho/\tau)^2$. Factor the $\tau$ families in each $\rho$ parent by Proposition \ref{factoringConvexSetsProp}, using a fixed large padding constant $D$, keeping the balanced fine descendants. If at least half the population is in parents whose resulting normalized Frostman constant is at most $\delta^{-\zeta_2/2}$, keep a dyadic class of their retained $\tau$ counts by fine mass. Factoring retained a subpower share in each parent, so the population bounds give the local Katz--Tao bound, and upward inheritance gives (B).

[NEW a1d145e65644771ba]
Otherwise keep the bad $\rho$ parents and take common short dimensions $s,t$ for their factors $V$, at subpower cost. In these parents $m_R\gtrapprox_\delta\delta^{-\zeta_2/2+100\eta}$ for the retained $\tau$ family. Each $V$ contains at least $\gtrapprox_\delta m_R|V|/|T_\tau|$ retained $\tau$ tubes, whence $st\lessapprox_\delta\delta^{\zeta_2/2-50\eta}\rho^2$ and $s\gtrsim\tau$. Suppose $s\geq\delta^{\zeta_2/100}t$. The first mesh radius $t'\geq t$ is below $\rho$ for small $\eta$. If $t'<r_i$, each round factor receives $\tau$ tubes from just one $r_i$ parent: its child phases lie within $O(t)$, so two different parents would conflict under the enlarged-parent coloring. Testing $V$ within that $r_i$ population contradicts its small $\tau$ Katz--Tao bound. If $t'\geq r_i$, a round factor accounts for $O(1)$ of the original $t'$ parents by direction and transverse packing. Summing its population lower bound gives at most $\lessapprox_\delta\delta^{\zeta_2/2-100\eta}(\#\tubes_\tau)\tau^2/(st)$ such factors. A subpower share of the original $t'$ parents survives by balance, so the ratio at $t'$ is $\gtrapprox_\delta\delta^{-2\zeta_2/5}(t'/\tau)^2$, contradicting the minimality of $\rho$.

[NEW ab2d38437eb8aebcf]
We are left with flat factors $V$. Use the factor conflict coloring and select one global dyadic $\tau$-population level of factors by fine mass; the $\tau$-parents have comparable fine populations. The fine tubes really partition among them: if a fine tube in $V$ has $\tau$ parent $T_\tau$, then $T_\tau\subset V+B(C\tau)$ by matching the equal-length axis segments. Since $s\gtrsim\tau$ this lies in the fixed padded dilation of $V$, and the fixed enlarged-parent separation puts this $\tau$ tube in the same parent as $V$. Padded isolation within that parent gives the claimed assignment. In $V$ let $J$ be the $\tau$ population, $n$ the comparable fine count per parent, and $u,v$ the fine and parent volumes. The Frostman convex bounds give Katz--Tao constants $\lessapprox_\delta\delta^{-2\gamma}nu/v$ for the fine groups and $\lessapprox_\delta Jv/|V|$ for their parents. Multiply by Lemma \ref{KTWSubMultiplicativeTubes} to get fine Katz--Tao constant $\lessapprox_\delta\delta^{-2\gamma}Jnu/|V|$. This gives the claimed local Frostman bound. Global Frostman follows upwards from the fine balance. As in the first flat case, enlarged-parent separation makes the tests in the $t$-neighborhood of a factor local to its $\rho$ parent. They satisfy the original factor Katz--Tao bound. This gives (C) with the strong aspect threshold and $e=4\gamma$.


### Operation 14: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Eiff

Removed by this operation (5 blocks):

[REMOVED b0209]
Let $\hat{\mathcal{P}}_W=\{ \phi_W^{-1}(T)\colon T\in\tubes_W\}$, i.e.~$\hat{\mathcal{P}}_W$ is a set of $s\tilde b\times t\tilde b\times 1$ prisms contained in $W$; $|T|\sim|\hat P|/|W|$; and $\#\hat{\mathcal{P}}_W=\#\tubes_W$. For each $W\in\mathcal{W}$ and each $\hat P =  \phi_W^{-1}(T) \in \hat{\mathcal{P}}_W$, define the natural shading $\hat Y(\hat P) = \phi_W^{-1}(Y(T))$.

[REMOVED b0210]
\eqref{disjointnessOfP1} allows us to combine the (rescaled) volume estimates \eqref{relationVolumePWT} and \eqref{volumeBdUnionTildeP} from each $W\in\mathcal{W}$. Defining $\hat{\mathcal{P}}=\bigsqcup \hat{\mathcal{P}}_W$, we have
\begin{equation}\label{volumeEstimateY2T}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a |W| \sum_{W\in\mathcal{W}}\Big[a^{\eps/2+\eta_1\sigma}b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}}_W)\frac{|\hat P|}{|W|}\Big(\tilde m^{-3/2} (\#\hat{\mathcal{P}}_W)\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\Big].\\
& \approx_a a^{\eps/2+\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}})|\hat P|\Big(\tilde m^{-3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}

[REMOVED b0211]
\medskip

[REMOVED b0212]
\noindent{\bf Step 5.} To understand the RHS of \eqref{volumeEstimateY2T} we must estimate $\tilde m$. Recall that in Step 2, we have pigeonholed to ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same for each $T\in\tubes_W,\ W\in\mathcal{W}$. Thus each $\hat P\in\hat{\mathcal{P}}$ satisfies $\#\mathcal{P}_1[\hat P]\approx_a \frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}$. Thus we have
\begin{equation}\label{estimateForTildeM}
\tilde m \lessapprox_a m \frac{|\hat P|}{|P|}\frac{\#\hat{\mathcal{P}}}{\#\mathcal{P}_1}.
\end{equation}
Thus we can estimate the RHS of \eqref{volumeEstimateY2T} as follows.
\begin{equation}\label{secondEstimateBigcupCalP}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a a^{\eps/2+\eta_1\sigma} b^{\omega}m^{-1}(\#\mathcal{P}_1)|P|
\Big( m^{-3/2}\Big(\frac{|P|}{|\hat P|}\frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}\Big)^{3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\\
&
\gtrapprox_a a^{\eps/2+3\eta_1} b^{\omega}m^{-1}(\#\mathcal{P})|P|
\Big( m^{-3/2} (\#\mathcal{P})|P|^{1/2}\Big)^{-\sigma}\\
&\qquad\qquad\qquad\qquad\qquad\cdot \Big[(\#\mathcal{W})|W|^{1/2}\Big]^{\sigma}\Big[\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2}\Big]^{-\sigma}.
\end{split}
\end{equation}
In the above computation, we used the fact that $\#\mathcal{P}_1\gtrapprox_a\delta^{-\eta_1}(\#\mathcal{P}).$

[REMOVED b0213]
\medskip


### Operation 15: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Eiff

Removed by this operation (2 blocks):

[REMOVED b0215]
\medskip

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip


### Operation 16: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Eiff

Removed by this operation (6 blocks):

[REMOVED b0202]
\medskip
\noindent{\bf Step 2.} As noted above, each set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$ tube. Let $\tubes_W$ be a maximal, essentially distinct subset of $\{N_{\tilde b}(P^W)\colon P^W\in\mathcal{P}_1^W\}$. For each $T\in\tubes_W$, define the shading
\[
Y(T) = T\cap \bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W).
\]
Then \eqref{densityOfTildeBNbhd} says that $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim  a^{\eta_1}$ dense. After pigeonholing and refining  $\mathcal{W}$ and $\tubes_W$ (which induces a refinement on $\mathcal{P}_1^W$), we can ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same (up to a factor of 2) for each $T\in\tubes_W, W\in \mathcal{W}$. Abusing notation, we continue to refer to these refined sets as $\mathcal{W}, \tubes_W$ and $\mathcal{P}_1^W$.

[REMOVED b0203]
At this point, $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, and we still have $\FS(\mathcal{P}_1^W)\lessapprox_a a^{-2\eta_1}.$ Since $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, by Remark  \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (i.e.~Frostman Wolff constants are inherited upwards), we have that $\tilde\ell := \max_{W\in\mathcal{W}}\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Finally, define $\tilde m := \max_{W\in\mathcal{W}} \CKT(\tubes_W)$.

[REMOVED b0204]
\medskip
\noindent{\bf Step 3.} At this point, we have covered our set of prisms $\mathcal{P}_1$ by a collection of convex sets $\mathcal{W}$. For each rescaled set $\mathcal{P}_1^W$, we have located a collection of tubes $\tubes_W$, whose shadings are almost full. The relation between the volumes of these objects is as follows:
\begin{equation}\label{relationVolumePWT}
\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big| \sim |W|\Big|\bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W)\Big| \geq |W|\Big|\bigcup_{T\in\tubes_W}Y(T)\Big|.
\end{equation}

[REMOVED b0205]
Our next task is to estimate the volume of $\bigcup_{\tubes_W}Y(T)$. First we consider the case where $\tilde b \leq a^{\eps/5}$. In this case, $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim {\tilde b}^{5\eta_1/\eps}$ dense, and $\FS(\tubes_W)\lessapprox_a {\tilde b}^{-10\eta_1/\eps}$. If $\eta_1$ is selected sufficiently small depending on $\eta_0$ and $\eps$ (for example, $\eta_1 = \eps\eta_0/20$ will suffice), then we can apply the estimate $\TcE(\sigma,\omega)$ with $\eps/2$ in place of $\eps$ to conclude that
\begin{equation}\label{volumeBdUnionTildeP}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \gtrsim  \tilde b^{\omega+\eps/2}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2}\tilde \ell (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}\\
& \gtrapprox_a a^{\eps/2+2\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2} (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}
On the other hand, if $\tilde b  \geq a^{\eps/5}$, then the estimate \eqref{volumeBdUnionTildeP} follows from the fact that for every $T\in\tubes_W$ we have
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \geq |Y(T)| \gtrsim a^{\eta_1}{\tilde b}^2\geq a^{\eps/2},
\end{split}
\end{equation}
which is stronger than \eqref{volumeBdUnionTildeP}.

[REMOVED b0206]
\medskip

[REMOVED b0207]
\noindent{\bf Step 4.}
We have estimated the volume of $\bigcup_{\tubes_W}Y(T)$ for each $W\in\mathcal{W}$. Our next task is to combine these estimates in order to estimate the volume of $\bigcup_{P\in\mathcal{P}}Y(P)$.


### Operation 17: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Aspect

Removed by this operation (1 blocks):

[REMOVED b0606]
Our goal is to show that Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\alpha>0$ is chosen appropriately.


### `weakerPropEquivDE` (Lemma 6.4) after this entry, in full

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

[b0263]
\begin{proof}
Let $\alpha = \alpha(\sigma, \omega,t)>0$ be a small number to be specified below. Let $\eta,\kappa>0$ be small numbers that depend on $\omega,\omega',$ and $\sigma$. Our goal is to prove that if $(\tubes,Y)_{\delta}$ is $\delta^{\eta}$ dense with $\FS(\tubes)\leq\delta^{-\eta}$, then
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_{T\in\tubes}\Big|\geq \kappa\delta^{\omega'-\alpha}m^{-1}(\#\tubes)|T|\Big( m^{-3/2} (\#\tubes)|T|^{1/2} \Big)^{-\sigma},
\end{equation}
with $m = \CKT(\tubes)$. Note that the estimate \eqref{desiredOmegaOmegaPrimeVolumeBd} is slightly stronger than the desired estimate $\TcE(\sigma, \omega'-\alpha)$, since there is no additional $\delta^{\eps}$ loss; this stronger estimate is possible since $\omega'-\omega>0$, which gives us a bit of ``wiggle room.''

[b0264]
\medskip

[b0265]
\noindent{\bf Step 1.}
Without loss of generality we may suppose that $|Y(T)|\geq \delta^{\eta}|T|$ for each $T\in\tubes$. Let $\zeta_i=\zeta_i(\sigma, \omega,t)$, $i=1,\ldots,5$ be small quantities to be chosen below; we will have $\zeta_{i+1}$ very small compared to $\zeta_i$, and $\eta$ very small compared to $\zeta_5$.

[NEW aadf356f88db4beb4]
It suffices to consider the least admissible $\omega'\geq\omega+t$ by monotonicity and loss closure. Put $N=\#\tubes$ before the normalization below. The dimensionless factor in \eqref{desiredOmegaOmegaPrimeVolumeBd} is $(N|T|/m)^{1-3\sigma/2}(\sqrt N|T|)^\sigma$. Its first factor is $O(1)$ by the unit-ball test and the second by tube packing.

[NEW a1aa6f5e9a1532109]
Keep a fixed fraction in a direction cap of radius $10^{-4}$, and retain a $C\delta$-separated axis net in slope and transverse intercept coordinates for large fixed $C$. Each discarded phase cell holds $O(1)$ tubes by longitudinal packing. Contract the family and shading by a fixed factor $c<10^{-4}$ and extend each axis about its nearest point to the origin to length one. The new radius is $c\delta$ and the family lies in the axial $1/1000$-tube. Phase separation is at least $Cc\delta$, ruling out half-volume overlap. Convex tests pull back on the contracted original bodies. A positive slab test has volume comparable to its capped width by the unit segment and its interior midpoint, so the inverse strip costs only a fixed factor. Densities also change by a fixed factor. Continue with the new radius as $\delta$, keeping the original $m,N$.

[NEW a25bab986b82c241c]
Choose $\zeta_1$ small enough for Theorem \ref{WZThm52} with volume exponent less than $\omega$. Choose $\gamma,\xi$ by the flat-case requirements below. If a subset of relative size at least $\delta^\eta$ has $\CFC\leq\delta^{-\zeta_4}$, choose $\zeta_4,\eta$ small enough to apply Proposition \ref{tubeTricotProp} to it. In (A), Theorem \ref{WZThm52} yields volume $\gtrsim\delta^\omega$, giving \eqref{desiredOmegaOmegaPrimeVolumeBd} if $\alpha\leq t$. In (B) and (C), the retained family has dense shadings and population $\gtrapprox_\delta\delta^{O(\eta)}N$.

[b0268]
\medskip

[NEW af24c7f8d9c190588]
We use the following volume comparison in the two cases involving tube covers. Take equal-radius parent tubes $P$, each with a local shaded family of thinner tubes contained in it and of density at least $\delta^{O(\eta)}$ on average. Tile space by cubes of side the parent radius $r$. For each parent take a dyadic level of the density of its child union on these cubes that preserves a reciprocal logarithmic fraction of its incidence mass, and restrict its child shadings to that level. There are polynomially many cubes and child tubes, so levels below $\delta^C$ contribute negligible mass for large fixed $C$. If the selected density is $\lambda_P$, the local retained union has volume $\lesssim\lambda_P|P|$ because $O(r^{-1})$ cubes meet $P$. Shade $P$ by its intersections with radius-$r$ balls centered at one retained point of each selected cube. This is $\gtrapprox_\delta\delta^{O(\eta)}$ dense: each selected cube contains at most $O(r|T|)$ shading per child, so the retained mass requires $\gtrapprox_\delta\delta^{O(\eta)}r^{-1}$ cubes, whose balls have bounded overlap and intersect $P$ in volume $\gtrsim r^3$ each. At each point in the parent shading the full child union has density $\gtrsim\lambda_P$ in a ball of radius $O(r)$. Integrating and using Fubini gives a lower bound for the child union by the parent shading union volume times $\inf_P\lambda_P$. Thus at each transition we may multiply by the least local retained child union volume in parent coordinates. Applying this from fine to coarse allows later restrictions of parent shadings without changing the previous comparison.

[NEW a301d35b4e4f65845]
In relative tube coordinates the transverse scaling is comparable to $r^{-1}$ for parent radius $r$. After fixed contraction, extend each normalized child axis about its nearest point to the origin, covering the contracted body by a unit tube of radius comparable to $d$. Conflicting replacements have original axes within $O(rd)$ in angle and transverse position, so packing bounds the degree. Retain a color by shaded mass. Tests pull back to the contained children, and for slabs the central locations give comparable capped widths and volumes. This costs only fixed factors in the counts and axioms, apart from $\delta^{O(\eta)}$ losses for the density and population selection. For a normalized family of $d$ tubes of $\gtrapprox_\delta\delta^{O(\eta)}$ dense shading and $\CFC\lessapprox_\delta\delta^{-a}$, write $n$ for its population and $v$ for its tube volume. Both $\CKT\lessapprox_\delta\delta^{-a}nv$ and $\FS\lessapprox_\delta\delta^{-a}$. The former may be substituted into $\cE$ since $-1+3\sigma/2\leq0$. For any fixed loss $L>0$, this gives a normalized union lower bound $\gtrapprox_\delta\delta^{L+a}d^{\omega'}(\sqrt n\,v)^\sigma$. Apply $\cE$ with loss $L/2$ for $d\leq\delta^{L/4}$ and $a,\eta$ below the required tolerance. For larger $d$ the same estimate follows from one shading, since $d^2>\delta^{L/2}$ and $\sqrt n\,v\lesssim1$ by tube packing.

[NEW a7c4986e695a59b46]
In trichotomy case (B) perform the volume comparison at the scales $\tau$ and $\rho$. At the outer and inner transitions use the preceding estimate with $\omega'$ and $a=\zeta_2$ at both transitions. Use the same unit-tube normalization in the middle. At the ratio $d=\tau/\rho\leq\delta^{\zeta_1/5}$ the population satisfies $nv\gtrapprox_\delta\delta^{\zeta_2+O(\eta)}$ and the convex Katz--Tao constant is $\lesssim\delta^{-\zeta_2}$, giving a Frostman slab constant $\lesssim\delta^{-2\zeta_2-O(\eta)}$. Apply $\cD(\sigma,\omega)$ with loss $L/2$, taking $\zeta_2,\eta$ small enough for its tolerance. Its resulting factor $nv(n\sqrt v)^{-\sigma}$ is $(\sqrt n\,v)^\sigma(nv)^{1-3\sigma/2}$, so this middle baseline costs at most a further $\delta^{\zeta_2+O(\eta)}$.

[NEW a2c53455a5e5ec7a4]
Balance makes the product of the three populations comparable up to subpower factors to $\#\tubes$ after refinement; the three normalized tube volumes multiply to $|T|$ up to constants. The scale factors multiply to $\delta^{\omega'}(\rho/\tau)^{\omega'-\omega}\geq\delta^{\omega'-\zeta_1 t/5}$. Thus the union is $\gtrapprox_\delta\delta^{\omega'-\zeta_1t/5+3L+3\zeta_2}((\#\tubes)^{1/2}|T|)^\sigma$. Population refinements here cost at most $\delta^{O(\eta)}$ beyond subpower factors. The strict gain persists when $L,\zeta_2$ are small compared to $\zeta_1t$.

[b0274]
\medskip

[NEW a3acdef0c9cc75ddd]
For (C) write $k=\gamma$ or $k=\zeta_2/100$ according to its alternative. In Proposition \ref{aLLbProp}(B) use loss $k\omega/2$ in each alternative. Choose $\gamma$ small compared to the required tolerance for $k=\zeta_2/100$, then $\xi$ small compared to the tolerance for $k=\gamma$. Its aspect factor is at least $\delta^{-k\omega}$, giving a net gain $k\omega/2$ in the scale exponent relative to $\omega'$. The retained population and \eqref{desiredOmegaOmegaPrimeVolumeBd} compare as in the preceding case. Choose $\alpha<\gamma\omega/4$ and $\eta$ sufficiently small to absorb the population loss.

[b0277]
\medskip

[b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).

[NEW ada07a7455618f0bf]
Use the length-two rectangular choice of Proposition \ref{factoringConvexSetsProp}. If the factors are flat, with dimensions comparable to $a\times b\times1$ and $a\leq\delta^{\zeta_5}b$, use the subpower-balanced partitioning cover, subpower axiom bounds and incidence inequality from Proposition \ref{factoringConvexSetsProp}. Apply Proposition \ref{aLLbProp}(A) with loss $\zeta_5\omega/2$. The aspect ratio gains a factor at least $\delta^{-\zeta_5\omega}$ since $\omega'\geq\omega$. For the retained family the population is $\gtrapprox_\delta\delta^{O(\eta)}N$, its slab constant is $\lessapprox_\delta\delta^{-O(\eta)}$, and its Katz--Tao constant is $O(m)$. Substituting these in the estimate is permitted because $1-\sigma>0$ and $-1+3\sigma/2\leq0$. This proves \eqref{desiredOmegaOmegaPrimeVolumeBd} in this case for $\alpha<\zeta_5\omega/4$ and small $\eta$.

[NEW a9f27424378e1f8f5]
For the remaining factors $a\geq\delta^{\zeta_5}b$. Their child axes have phase diameter $O(b)$, so a canonical tube of radius comparable to $b$ contains each assigned family, with its factor inside a fixed dilate of the tube. Join such tubes if their phases are within a sufficiently large constant times $b$. This includes any pair sharing a child or overlapping in more than half the volume. All their factors then lie in a fixed dilate of one tube, and the factor Katz--Tao test bounds the degree by $\lessapprox_\delta b/a$. Keep a color by fine mass, yielding an essentially distinct partitioning cover $\tubes_b$ with balanced assigned populations. The volume bound on the factors gives
\begin{equation}\label{lowerBdOnB}
b\lessapprox_\delta\delta^{\zeta_4/2-\zeta_5}\leq\delta^{\zeta_4/3}.
\end{equation}

[NEW aab1ca8b06d78f3ed]
A convex test counts one factor per contained parent after a fixed dilation about its John center, so $\CKT(\tubes_b)\lessapprox_\delta b/a$. In each parent test the assigned fine tubes by intersecting the test set with their factor; the normalized Frostman loss is the volume ratio $O(b/a)$. Global slab Frostman follows by upward inheritance and the retained fine population fraction $\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}$.

[NEW affe51df53c7eb594]
For the almost-round factors choose a fresh loss $L>0$ small compared to $\zeta_4t$, then perform the volume comparison above at radius $b$, using the fine families of the retained factors assigned to the parents. Select a dyadic population level of parents by the mass of their assigned families. The shadings on retained fine tubes are still individually dense, so the comparison gives dense shadings on the parents. The bounds of Step 4, together with $b\leq\delta^{\zeta_4/3}$, allow $\cD(\sigma,\omega)$ on the parent family with loss $L$ when $\zeta_5,\eta$ are sufficiently small. Apply the local estimate from the preceding comparison to the fine families at $d=\delta/b$ and $a=O(\zeta_5)$.

[NEW a0c41e2559d9805c1]
Write $n_P$ for the fine population in one parent and $v=|T|/|T_b|$ for the normalized volume. The original convex Katz--Tao test gives $n_Pv\lesssim m$. Therefore $(\sqrt{n_P}\,v)^\sigma$ dominates $m^{-1}n_Pv(m^{-3/2}n_P\sqrt v)^{-\sigma}$, since their ratio in the reverse order is $(n_Pv/m)^{1-3\sigma/2}$. Multiply by the parent estimate. The retained assigned populations give $n_P\#\tubes_b\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}N$, and the volume ratios cancel. The scale factor is $\delta^{\omega'}b^{\omega-\omega'}\geq\delta^{\omega'-\zeta_4t/3}$. Losses in this case are at most $\delta^{2L+O(\zeta_5+\eta)}$ up to subpower factors, including the population discarded at Step 4. Taking $L,\zeta_5,\eta$ sufficiently small relative to $\zeta_4t$ gives \eqref{desiredOmegaOmegaPrimeVolumeBd} with positive $\alpha$. For $\delta$ bounded below one average shading suffices on decreasing the constant, since the dimensionless right-hand factor is bounded by the tube count estimate and the unit-ball test.


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[b0196]
\begin{proof}[Proof of Proposition \ref{EiffF}]
It suffices to prove that $\TcE(\sigma,\omega)\implies \cF(\sigma,\omega)$. Fix $0 <\sigma\leq 2/3,\ \omega> 0$, and suppose $\TcE(\sigma,\omega)$ is true. Fix $\eps>0$. Then there exists $\eta_0>0$ so that the volume estimate \eqref{TCEEstimate} holds for all pairs $(\tubes,Y)_{\delta}$ that are $\delta^{\eta_0}$ dense and satisfy $\FS(\tubes)\leq\delta^{-\eta_0}$.

[b0197]
Let $\kappa,\eta>0$ be quantities to be determined below. Let $0<a\leq b\leq 1$ and let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Our goal is to prove that
\begin{equation}\label{desiredIneqForPropEiffF}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
with $m,\ell$, and $D$ as defined in \eqref{defnOfD}.

[b0198]
\medskip

[b0199]
\noindent {\bf Step 1.}
Let $\eta_1$ be a small quantity to be determined later (we will select $\eta_1$ very small compared to $\eta_0$, and $\eta$ very small compared to $\eta_1$). We will choose $\eta>0$ sufficiently small so that we can apply Lemma \ref{isolatePrismsBroad} with $\eta_1/4$ in place of $\eps$ to $(\mathcal{P},Y)_{a\times b \times 1}$. Denote the output of that lemma by $(\mathcal{P}_1,Y_1)_{a\times b\times 1}$ and $\mathcal{W}$. By Conclusion (B) of Lemma \ref{isolatePrismsBroad} we have $\FS(\mathcal{P}_1^{W})\leq a^{-\eta_1/4}$ for each $W\in\mathcal{W}_1$. By Conclusion (E) of Lemma \ref{isolatePrismsBroad}, we have
\begin{equation}\label{disjointnessOfP1}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \sum_{W\in\mathcal{W}}\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big|.
\end{equation}

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[NEW ac3ece86302d59e89]
In each normalized $W$, take a maximal separated tube net from \eqref{densityOfTildeBNbhd}, enlarge it by a fixed factor, and assign each prism to a containing tube. Contract by a fixed factor and extend each contracted axis about its nearest point to the origin to a unit segment, giving tubes of radius $c\tilde b\leq1/8$ in the unit ball. Each tube still contains its contracted assigned prisms and shading. Color conflicting extended tubes by packing the original net at angular and transverse spacing $\tilde b$ and longitudinal spacing one. One color retains a constant share by population. Keep a dyadic level of assigned populations in this parent, at subpower cost. Write $\tubes_W$ for these tubes, $h_W$ for the population of each up to a factor of two, and $n_W\sim h_W\#\tubes_W$ for their total assigned population. Shade the tubes by intersection with the contracted local shaded union. Equation \eqref{densityOfTildeBNbhd} gives density $\gtrsim a^{\eta_1}$.

[NEW a9c3b5077aee6519d]
Pulling back slab tests, whose capped widths are $O(|S|)$ when a unit tube is counted, and using assigned balance gives $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Similarly every convex test, pulled back from the normalization of $W$, counts disjoint assigned prisms, giving $\CKT(\tubes_W)\lesssim m |W||T|/(h_W|P|)$ for a coarse tube $T\in\tubes_W$. If $\tilde b\leq a^{\eps/5}$, the density and slab bounds meet the hypotheses of $\TcE(\sigma,\omega)$ with loss $\eps/2$ by taking $\eta_1$ sufficiently small. Its dimensionless factor $\CKT(\tubes_W)^{3\sigma/2-1}(\#\tubes_W)^{1-\sigma}|T|^{1-\sigma/2}$ is bounded above by a constant: use $\CKT(\tubes_W)\gtrsim\max(1,(\#\tubes_W)|T|)$ and $\#\tubes_W\lesssim |T|^{-2}$. Hence for $\tilde b>a^{\eps/5}$ one tube's shading gives the same lower bound with loss $a^{\eps/2+O(\eta_1)}$ and scale factor $b^\omega$.

[b0208]
We know that each prism $W\in\mathcal{W}$ has the same dimensions up to a factor of 2; call these dimensions $s\times t\times 1$. Then for each $W\in\mathcal{W}$ and each $T\in \tubes_W$, we have that $\phi_W^{-1}(T)$ is comparable to a rectangular prism of dimensions $s\tilde b\times t\tilde b\times 1$.

[NEW a1e85c11a3271c253]
Undo both normalizations and take John boxes $\hat{\mathcal P}$ of longest side $\sim1$ by the preceding dimensions. Each box contains its assigned prisms, so its shorter dimensions $a',b'$ satisfy $a'\gtrsim a$ and $b'\gtrsim b$. Also $|\hat P|\sim |W||T|$. Put $N=\#\mathcal P$, $J=\#\mathcal W$ and $L=\min_{W,\hat P}|\hat P|/(|P|\sqrt{h_W})$, with the minimum over boxes in their assigned parent.

[NEW a88e416535692516d]
Substituting the convex bound with $3\sigma/2-1\leq0$ and undoing both normalizations, the contribution of $W$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-\sigma/2}n_W(|W|^{1/2}L/n_W)^\sigma$. Here $n_W\leq\#\mathcal P_1[W]\lessapprox_a N/J$ by the original balance. Summing the disjoint contributions, with $\sum_W n_W\gtrapprox_a a^{\eta_1}N$, gives
\begin{equation}\label{secondEstimateBigcupCalP}
\Big|\bigcup_PY(P)\Big|\gtrapprox_a
a^{\eps/2+O(\eta_1)} b^\omega m^{-1}N|P|(m^{-3/2}N|P|^{1/2})^{-\sigma}
[J|W|^{1/2}]^\sigma L^\sigma .
\end{equation}

[b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.

[NEW af85b0ccabd57bf31]
The contained population calculation below proves
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2
\end{equation}
for every box in $W$. Thus $L\gtrsim D^{-1}$, and the preceding slab estimate gives \eqref{desiredIneqForPropEiffF} for sufficiently small $\eta_1$.

[b0217]
Fix $\hat P\in\hat{\mathcal P}$. Let $\mathcal{P}^\dag$ be a maximal set of essentially distinct $\min(a',b)\times b\times 1$ prisms contained in $\hat P$, so that each $P\in\mathcal{P}[\hat P]$ is contained in at least one $P^\dag\in\mathcal{P}^\dag$. We claim that
\begin{equation}\label{cardPDag}
\#\mathcal{P}^\dag \sim (|\hat P|/|P^\dag|)^2.
\end{equation}
Indeed, when $a'\leq b$, the RHS of \eqref{cardPDag} is $(b'/b)^2$ and the numerology comes from the fact that a $b'\times 1$ rectangle can be filled with about $(b'/b)^2$ essentially distinct $b\times 1$ rectangles. When $a'\geq b$ the RHS of \eqref{cardPDag} is $(a'b'/b^2)^2$, and the numerology comes from the fact that a $a'\times b'\times 1$ prism can be filled with about $(b'/a')^2$ essentially distinct $a'\times a'\times 1$ tubes, and each of these tubes can be filled with about $(a'/b)^4$ essentially distinct $b\times b\times 1$ tubes.

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


### `refinedInductionOnScaleProp` (Proposition 9.1) after this entry, in full

[b0598]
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

[b0599]
\begin{proof}
\noindent{\bf Step 1.}
Let $\eps_1,\eps_2,\eps_3$ be small numbers to be chosen below. We will select $\eps_1$ very small compared to $\eps_{2}$ and $\eps_2$ very small compared to $\eps_3$. These numbers depend on $\omega,\sigma,$ and $\zeta$. We will select $\eta$ and $\alpha$ very small compared to $\eps_1$.

[b0600]
Apply Proposition \ref{grainsDecomposition} (two scale grains decomposition) to $(\tubes,Y)$ with $\eps_1$ in place of $\zeta$, and let $\alpha_1 = \alpha_1(\omega,\sigma,\eps_1)$ be the output of that proposition. If Conclusion (A) of Proposition \ref{grainsDecomposition} holds, then \eqref{conclusionArefinedInductionOnScaleProp} is true (provided we select $\alpha\leq\alpha_1$), and we are done.

[b0601]
Next, suppose Conclusion (B) of Proposition \ref{grainsDecomposition} holds. Let $\rho, c$, $(\tubes_1,Y_1)_\delta,$ $\tubes_\rho,$ and $(\mathcal{G},Y)_{  a \times \rho c \times c}$ be the output from Proposition \ref{grainsDecomposition}, Conclusion (B).

[b0602]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tubes_\rho$. We obtain a $\approx_\rho 1$ refinement of $\tubes_\rho$, which in turn induces a $\approx_\rho 1$ refinement of $(\tubes_1,Y_1)_\delta$ (abusing notation, we will continue to refer to these objects as $\tubes_\rho$ and $(\tubes_1,Y_1)_\delta$) and a collection $\mathcal{Z}$ of congruent convex sets that factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff Axioms and from below with respect to the Frostman Convex Wolff Axioms, both with error $\lessapprox_\rho 1$. Furthermore,
	\begin{equation}\label{lotsOfUinWAppliedToTRho}
		\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1}\quad\textrm{for each}\ Z\in\mathcal{Z}.
	\end{equation}

[b0603]
If $\CKT(\tubes_\rho)\leq\delta^{-\zeta},$ then provided we select $\eps_1\leq\zeta/2$, we have that $(\tubes_1,Y_1)$ and $\tubes_\rho$ satisfy Conclusion (B) of Proposition \ref{refinedInductionOnScaleProp}, and we are done. Indeed; by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) we have $\FS(\tubes_\rho)\lesssim\FS(\tubes_1)\lessapprox_\delta \delta^{-\eta_1-\eps_1}\leq\delta^{-\zeta}$, while by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(B) we have $\CKT(\tubes_1^{T_\rho})\lesssim \CKT(\tubes)\leq\delta^{-\eta}$ for each $T_\rho\in\tubes_\rho$.

[b0604]
\medskip

[b0605]
\noindent{\bf Step 2.}
We now consider the case where $\CKT(\tubes_\rho) > \delta^{-\zeta}$, and hence
\begin{equation}\label{lotsOfRhoTubesInsideEachZ}
\#\tubes_\rho[Z]\gtrsim \delta^{-\zeta}\frac{|Z|}{|T_\rho|}\quad\textrm{for each}\ Z\in\mathcal{Z}.
\end{equation}

[NEW a1b9d6650ed66124b]
The factors $\mathcal Z$ form a partitioning cover of $\tubes_\rho$ by Proposition \ref{factoringConvexSetsProp}(ii).

[b0607]
First, we claim that either Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, or else the prisms in $\mathcal{Z}$ are almost tubes. Indeed, let $t\times\theta\times 2$ be the dimensions of the prisms in $\mathcal{Z}$. If $\eps_1$ is chosen sufficiently small depending on $\eps_2, \omega,$ and $\sigma$, then by applying Proposition \ref{PropALLbPropGen} with $\eps_2$ in place of $\eps$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes_1}Y_1(T)\Big| \gtrsim   \delta^{\omega+\eps_2}\Big(\frac{\theta}{t}\Big)^{\omega} (\#\tubes)|T|\big( (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where the implicit constant depends on $\eps_2$. In particular, we may suppose that
\begin{equation}\label{tAlmostTheta}
t \geq \delta^{\eps_3}\theta,
\end{equation}
or else Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\eps_2\leq \eps_3\omega/2$ and $\alpha\leq\eps_3\omega/2$. Replace each $t\times\theta\times 2$ prism $Z\in\mathcal{Z}$ with its coaxial $\theta$-tube. After dyadic pigeonholing and replacing $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ with a $\approx_\delta 1$ refinement, we can find a balanced cover $\tubes_\theta$ of $\tubes_\rho$ that factors $\tubes_\theta$ from below with respect to the Frostman Convex Wolff Axioms and from above with respect to the Katz-Tao Wolff Axioms, both with error $\lessapprox_\delta \delta^{-\eps_3}$.

[b0608]
\eqref{lotsOfRhoTubesInsideEachZ} implies that for each $T_\theta\in\tubes_\theta$ we have $\#\tubes_\rho[T_\theta]\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2$, and hence
\begin{equation}\label{manyTubesRho}
\#\tubes_\rho\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2(\#\tubes_\theta).
\end{equation}

[b0609]
\medskip

[b0610]
\noindent{\bf Step 3.}
For each $T_\theta\in\tubes_\theta$, define
\[
\mathcal{G}_{T_\theta}=\bigcup_{T_\rho\in\tubes_\rho[T_\theta]}\mathcal{G}_{T_\rho}.
\]
We claim that either Conclusion (A) holds (for a suitably chosen value of $\alpha$), or else there is a $\approx_\delta 1$ refinement of $(\mathcal{G},Y)_{a\times\rho c\times c}$ so that the following holds: $a\in [\delta, \delta^{1-\eps_1}]$ and for each $T_\theta\in\tubes_\theta$ and each $G\in\mathcal{G}_{T_\theta}$, the set of grains $G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ is contained in a prism of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho}\times \theta c \times c$ (compare this with the dimensions of $G$, which are $a\times \rho c \times c$). The argument is identical to the argument in Steps 1 and 2 from Lemma \ref{WiderGrainsSmallCKT}; we refer the reader to those Steps for details.

[b0611]
We shall suppose henceforth that for each $T_\theta\in\tubes_\theta$ and each $G\in\mathcal{G}_{T_\theta}$, the set of grains $G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ is contained in a prism of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho}\times \theta c \times c$.

[b0612]
\medskip

[b0613]
\noindent{\bf Step 4.}
By dyadic pigeonholing we can find a number $\mu_{\operatorname{fine}}$ and a $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have
\[
\#\big((\tubes_1[T_\rho])_{Y_1}(x)\big) \sim \mu_{\operatorname{fine}}.
\]
We can choose these refinements so it continues to be the case that $(\tubes_1^{T_\rho}, Y_1^{T_\rho})_{\delta/\rho}$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense and $\FS(\tubes_1^{T_\rho})\lessapprox_\delta\delta^{-\eps_1}$ for each $T_\rho\in\tubes_\rho$ (recall that we still have $\CKT(\tubes_1^{T_\rho})\leq\delta^{-\eta}$).

[b0614]
If $\eps_1$ is chosen sufficiently small depending on $\eps_2$, then we can apply the estimate $\cE(\sigma,\omega)$ to conclude that for each $T_\rho\in\tubes_\rho$, we have
\[
\Big|\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)\Big| \gtrsim   \big(\frac{\delta}{\rho}\big)^{\omega+\eps_2}(\#\tubes_1[T_\rho])  |T| \Big((\#\tubes_1[T_\rho])\big(\frac{|T|}{|T_\rho|}\big)^{1/2}\Big)^{-\sigma},
\]
where the implicit constant depends on $\eps_2$, and hence by \eqref{manyTubesRho},
\begin{equation}\label{upperBdMuFine}
\mu_{\operatorname{fine}}
\lesssim   \Big(\frac{\delta}{\rho}\Big)^{-\omega-\eps_2}\Big(\frac{\#\tubes_1}{\#\tubes_\rho} \frac{\delta}{\rho}\Big)^{\sigma}
\lessapprox_\delta \delta^{-2\eps_3+\sigma\zeta}\Big(\frac{\delta}{\rho}\Big)^{-\omega}\Big(\frac{\#\tubes_1}{\#\tubes_\theta} \frac{\delta\rho}{\theta^2}\Big)^{\sigma}.
\end{equation}

[b0615]
\medskip

[b0616]
\noindent{\bf Step 5.}
In previous applications of induction on scale, the estimate \eqref{upperBdMuFine} would be paired with a multiplicity estimate on the tubes in $\tubes_\rho$. Our innovation, however, is to pair the estimate \eqref{upperBdMuFine} with a multiplicity estimate on $\mathcal{G}$.

[b0617]
After refining the pair $(\mathcal{G},Y)_{a\times\rho c \times c}$ by a $\approx_\delta 1$ factor (this in turn refines $(\tubes_1,Y_1)_\delta$ by a similar quantity), we can find a number $\mu_{\operatorname{medium}}$ so that for each $T_\theta\in\tubes_\theta$ and each $x\in\bigcup_{G\in\mathcal{G}_{T_\theta}}Y(G)$, we have
\[
\#\{G \in \mathcal{G}_{T_\theta} \colon x\in Y(G)\} \sim \mu_{\operatorname{medium}}.
\]

[b0618]
Our task is to estimate $\mu_{\operatorname{medium}}$. Recalling the conclusion of Step 3, we can cover $T_\theta$ by rectangular prisms $P$ of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho} \times \theta c \times c$, so that every pair of grains $G,G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ are contained in a common prism. Let $\mathcal{P}$ denote this set of prisms; then for each $P\in\mathcal{P}$, $\mathcal{G}_{T_\theta}^P$ is a set of prisms, each of which has dimensions roughly $\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1$ (more precisely, each prism in $\mathcal{G}_{T_\theta}^P$ has dimensions comparable to $s\times t\times 1$, where $s,t\in [\delta^{\eps_2}\frac{\rho}{\theta},\frac{\rho}{\theta}]$; this additional $\delta^{\eps_2}$ factor will be harmless).  After pigeonholing, we may assume that the lengths $s$ and $t$ are the same for every $T_{\theta}\in \mathbb{T}_{\theta}$ and every $P\in \mathcal{P}$.

[b0619]
We have $\CKT(\mathcal{G}_{T_\theta}^P)\lesssim\delta^{-\eps_2} \CKT^{\operatorname{loc}}(\mathcal{G}) \leq\delta^{-\eps_1-\eps_2}$, while
\[
\FS(\mathcal{G}_{T_\theta}^P)\leq \CFC(\mathcal{G}_{T_\theta}^P)\leq \CKT(\mathcal{G}_{T_\theta}^P)(\rho/\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}\leq \delta^{-\eps_1 -2\eps_2}(\rho/\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}.
\]

[b0620]
If $\eps_2$ is selected sufficiently small depending on $\eps_3$, $\omega$, and $\sigma$, then we can apply Assertion $\cE(\sigma,\omega)$ to conclude that
\begin{equation*}
\begin{split}
\Big|\bigcup_{G^P \in \mathcal{G}_{T_\theta}^P}Y^P(G^P)\Big| & \geq \big(\frac{\rho}{\theta}\big)^{\omega+\eps_3} \delta^{5\eps_2} (\#\mathcal{G}_{T_\theta}^P)|G^P|\Big( \big[(\rho\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}\big]\big[\#\mathcal{G}_{T_\theta}^P\big]\big[|G^P|^{1/2}] \Big)^{-\sigma}\\
&\gtrapprox_\delta \big(\frac{\rho}{\theta}\big)^{\omega+\eps_3}  \delta^{5\eps_2} (\#\mathcal{G}_{T_\theta}^P)|G^P|\big(\frac{\rho}{\theta}\big)^{\sigma},
\end{split}
\end{equation*}
and thus
\begin{equation}\label{upperBdMuMedium}
\mu_{\operatorname{medium}} \lessapprox_\delta \delta^{-2\eps_3} \big(\frac{\rho}{\theta}\big)^{-\omega-\sigma}.
\end{equation}

[b0621]
\medskip

[b0622]
\noindent{\bf Step 6.}
At this point, we have estimated the quantities $\mu_{\operatorname{fine}}$ and $\mu_{\operatorname{medium}}$. The former allows us to control the number of $\delta$ tubes that contribute to (a specific point in) a grain, while the latter allows us to control the number of grains that contribute to (a specific point in) a $\theta$ tube.

[b0623]
It remains to place a dense shading on $\tubes_\theta$ and obtain a corresponding multiplicity estimate for the number of $\theta$ tubes that contribute to (a specific point in) $\RR^3$.  After dyadic pigeonholing, we can refine $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\theta\in\tubes_\theta$ and each $x\in\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)$, we have that $|B(x,\theta)\cap\bigcup_{T\in\tubes_1[T_\theta]}Y(T)|$ has roughly the same volume. Let $Y(T_\theta)=T_\theta\cap N_\theta\big(\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)\big);$ then $(\tubes_\theta,Y)_\theta$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense. After further pigeonholing we can find a number $\mu_{\operatorname{coarse}}$ so that
\[
\# (\tubes_\theta)_Y(x) \sim\mu_{\operatorname{coarse}}\quad\textrm{for each}\ x\in\bigcup_{T_\theta\in\tubes_\theta}Y(T_\theta).
\]

[b0624]
By Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A), we have $\FS(\tubes_\theta)\lesssim\FS(\tubes)\lessapprox_\delta\delta^{-\eps_1}$, and $\CKT(\tubes_\theta)\lesssim \delta^{-\eps_3}\CKT(\mathcal{Z})\lessapprox_\delta \delta^{-\eps_3}$. Thus if $\eps_1$ is chosen sufficiently small compared to $\eps_2$, then we can apply $\cE(\sigma,\omega)$ to conclude that
\begin{equation*}
\begin{split}
\Big|\bigcup_{T_\theta\in\tubes_\theta}Y(T_\theta)\Big|& \gtrsim \theta^{\omega+\eps_2 +\eps_3}(\#\tubes_\theta)|T_\theta|\Big((\#\tubes_\theta)|T_\theta|^{1/2}\Big)^{-\sigma},
\end{split}
\end{equation*}
and hence
\begin{equation}\label{upperBdMuCoarse}
\mu_{\operatorname{coarse}}\lesssim \theta^{-\omega-\eps_2-\eps_3}\Big((\#\tubes_\theta)\theta\Big)^{\sigma}.
\end{equation}

[b0625]
Combining \eqref{upperBdMuFine}, \eqref{upperBdMuMedium}, and \eqref{upperBdMuCoarse}, we conclude that for each $x\in\RR^3$ we have
\begin{equation}
\begin{split}
\#\{T\in\tubes_1\colon x\in Y_1(T)\} & \leq \mu_{\operatorname{fine}}\ \mu_{\operatorname{medium}}\ \mu_{\operatorname{coarse}}\\
& \lessapprox
\delta^{-4\eps_3+\sigma\zeta} \delta^{-\omega}\Big((\#\tubes)\delta\Big)^{\sigma}.
\end{split}
\end{equation}
We conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrapprox_\delta \delta^{\omega + 4\eps_3 - \sigma\zeta}(\#\tubes_1)|T|\Big((\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\]
Since $\#\tubes_1\gtrapprox_\delta \delta^{\eps_1}(\#\tubes)$, we have that Conclusion (A) holds, provided we select $\eps_3 < \sigma\zeta/10$ and $\alpha<\sigma\zeta/10$.
\end{proof}


## Obligations

### O-proof:new:assigned-convex-factoring

Is the proof of the new unit `new:assigned-convex-factoring` (operation above) a complete and correct proof of its statement?

### O-proof:new:nested-slab-factors

Is the proof of the new unit `new:nested-slab-factors` (operation above) a complete and correct proof of its statement?

### O-proof:new:weighted-slab-selection

Is the proof of the new unit `new:weighted-slab-selection` (operation above) a complete and correct proof of its statement?

### O-patch:weakerPropEquivDE

Is the proof of `weakerPropEquivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:canonical-two-tolerance-trichotomy

Is the proof of the new unit `new:canonical-two-tolerance-trichotomy` (operation above) a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a69f527c06a29bff0 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

Old text of `factoringConvexSetsProp`:

[REMOVED b0076]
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

New text of `factoringConvexSetsProp`:

[NEW a69f527c06a29bff0]
\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^3$, each of which contains a ball of radius $\delta$. For a fixed $D\geq1$ and $N=\#\mathcal U$, take $K=CD^3(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ for a sufficiently large constant. Thus $K\lessapprox_\delta1$ when $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^3$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate} There is always a choice of rectangular boxes for which each retained member belongs only to its assigned box among the concentric $D$-dilates. If the input consists of unit-length tubes in a fixed $1/100$-tube centered at the origin, each output box has length two and dyadic short dimensions at most one. It lies in a fixed concentric dilation of any tube containing the input family.

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a69f527c06a29bff0 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


### O-ref:slabWolffFactoring@b0103

The kept passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

Old text of `slabWolffFactoring`:

[REMOVED b0102]
\begin{prop}\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $\delta^{-\eps}$.

	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.

	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log \#\mathcal{U})^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{prop}

New text of `slabWolffFactoring`:

[NEW afd721322f087ca57]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

Kept passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-ref:findingSlabsLem@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a789b8d5511e53756 of `new:weighted-slab-selection`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingSlabsLem`:

[REMOVED b0108]
\begin{lem}\label{findingSlabsLem}
Let $\lambda\in(0,1]$, let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\lambda|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U)\subset Y(U),\ U\in\mathcal{U}'$; and a set $\mathcal{S}$ of infinite slabs (i.e.~the $s$-neighbourhood of a hyperplane in $\RR^n$) with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{S}$ is a partitioning cover of $\mathcal{U'}$.

	\item If $S\in\mathcal{S}$ has thickness $s$, then the (rescaled) sets $\mathcal{U}'[S]$ have Frostman Slab Wolff constant $O(s^{-1})$. More concretely, if $\tilde S \subset S$ is a $s\times 2\times\ldots\times 2$ slab that contains the convex sets from $\mathcal{U}'[S]$, then $\FS(\mathcal{U}^{'\tilde S})\lesssim s^{-1}$.

	\item The sets $\bigcup_{U\in\mathcal{U}'[S]}Y'(U)$, $S\in\mathcal{S}$ are pairwise disjoint.

	\item $|Y'(U)|\geq \frac{\lambda}{2}|U|$ for each $U\in\mathcal{U'}$, and
	\begin{equation}\label{enoughMassPreserved}
		\sum_{U\in\mathcal{U}'}|U| \gtrsim \log(\lambda^{-1}\delta^{-1}\#\mathcal{U})^{-1}\lambda \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{lem}

New text of `findingSlabsLem`:

[NEW a789b8d5511e53756]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body keeps density at least $\lambda/2$. Group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of each group's body volume contributed by bodies contained in any width-$u$ strip is $O_n(u/s_i)$.

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a69f527c06a29bff0 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:factoringConvexSetsProp@b0138

The kept passage below (block b0138 of `aLLbProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a69f527c06a29bff0 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0138]
\begin{prop}\label{aLLbProp}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense. Let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes$ consisting of congruent copies of an $a\times b\times 2$ prism.

\medskip

\noindent (A)
Suppose that $\mathcal{W}$ factors $\tubes$ from below with respect to the Frostman Convex Wolff axioms and from above with respect to the Katz-Tao Convex Wolff axioms, both with with error $\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning  cover of $\tubes$, and that
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$ (this condition is satisfied, for example, if $\mathcal{W}$ is the output when Proposition \ref{factoringConvexSetsProp} is applied to $\tubes$). Then
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\medskip

\noindent (B)
Suppose that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}
 \end{prop}


### O-ref:slabWolffFactoring@b0188

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:secondEstimateBigcupCalP@b0214

The kept passage below (block b0214 of `EiffF`) refers to `secondEstimateBigcupCalP`. That label was defined by text this entry removes and is now defined by the new block a88e416535692516d of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `secondEstimateBigcupCalP`:

[REMOVED b0212]
\noindent{\bf Step 5.} To understand the RHS of \eqref{volumeEstimateY2T} we must estimate $\tilde m$. Recall that in Step 2, we have pigeonholed to ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same for each $T\in\tubes_W,\ W\in\mathcal{W}$. Thus each $\hat P\in\hat{\mathcal{P}}$ satisfies $\#\mathcal{P}_1[\hat P]\approx_a \frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}$. Thus we have
\begin{equation}\label{estimateForTildeM}
\tilde m \lessapprox_a m \frac{|\hat P|}{|P|}\frac{\#\hat{\mathcal{P}}}{\#\mathcal{P}_1}.
\end{equation}
Thus we can estimate the RHS of \eqref{volumeEstimateY2T} as follows.
\begin{equation}\label{secondEstimateBigcupCalP}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a a^{\eps/2+\eta_1\sigma} b^{\omega}m^{-1}(\#\mathcal{P}_1)|P|
\Big( m^{-3/2}\Big(\frac{|P|}{|\hat P|}\frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}\Big)^{3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\\
&
\gtrapprox_a a^{\eps/2+3\eta_1} b^{\omega}m^{-1}(\#\mathcal{P})|P|
\Big( m^{-3/2} (\#\mathcal{P})|P|^{1/2}\Big)^{-\sigma}\\
&\qquad\qquad\qquad\qquad\qquad\cdot \Big[(\#\mathcal{W})|W|^{1/2}\Big]^{\sigma}\Big[\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2}\Big]^{-\sigma}.
\end{split}
\end{equation}
In the above computation, we used the fact that $\#\mathcal{P}_1\gtrapprox_a\delta^{-\eta_1}(\#\mathcal{P}).$

New text of `secondEstimateBigcupCalP`:

[NEW a88e416535692516d]
Substituting the convex bound with $3\sigma/2-1\leq0$ and undoing both normalizations, the contribution of $W$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-\sigma/2}n_W(|W|^{1/2}L/n_W)^\sigma$. Here $n_W\leq\#\mathcal P_1[W]\lessapprox_a N/J$ by the original balance. Summing the disjoint contributions, with $\sum_W n_W\gtrapprox_a a^{\eta_1}N$, gives
\begin{equation}\label{secondEstimateBigcupCalP}
\Big|\bigcup_PY(P)\Big|\gtrapprox_a
a^{\eps/2+O(\eta_1)} b^\omega m^{-1}N|P|(m^{-3/2}N|P|^{1/2})^{-\sigma}
[J|W|^{1/2}]^\sigma L^\sigma .
\end{equation}

Kept passage:

[b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block af85b0ccabd57bf31 of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW af85b0ccabd57bf31]
The contained population calculation below proves
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2
\end{equation}
for every box in $W$. Thus $L\gtrsim D^{-1}$, and the preceding slab estimate gives \eqref{desiredIneqForPropEiffF} for sufficiently small $\eta_1$.

Kept passage:

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


### O-ref:tubeTricotProp@b0260

The kept passage below (block b0260 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

Old text of `tubeTricotProp`:

[REMOVED b0259]
\begin{prop}\label{tubeTricotProp}
Let $\zeta_1\geq\zeta_2\geq\zeta_3>0$. Then there exists $\eta>0$ such that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes satisfying the Frostman Convex Wolff Axioms with error $\leq\delta^{-\eta}$. Then after replacing $\tubes$ by a $\approx_\delta 1$ refinement, at least one of the following is true.

\begin{enumerate}
	\item[(A)] $\tubes$ satisfies the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\zeta_1},$ in the sense of Definition \ref{convexAtEveryScaleFromAssouadPaper}.

	\item[(B)] There exists $\delta\leq\tau<\rho\leq 1$, with $\tau\leq\delta^{\zeta_1/5}\rho;$ a balanced partitioning cover $\tubes_{\tau}$ of $\tubes$; and a balanced partitioning cover $\tubes_{\rho}$ of $\tubes_{\tau}$ such that the following is true:
	\begin{enumerate}
		\item[(i)] $\CFC(\tubes^{T_\tau})\lesssim \delta^{-\zeta_2}$ for each $T_\tau\in\tubes_\tau$.
		\item[(ii)] $\CKT(\tubes_\tau^{T_\rho})\lesssim \delta^{-\zeta_2}$ and $\#\tubes_\tau^{T_\rho}\geq\delta^{\zeta_2}(\rho/\tau)^2$ for each $T_\rho\in\tubes_\rho$.
		\item[(iii)] $\CFC(\tubes_\rho) \lessapprox_{\delta} \delta^{-\eta}. $
	\end{enumerate}

	\item[(C)] There exists $\delta\leq a<b\leq 1$ with $a\leq\delta^{\zeta_2/100}b$, and a set $\mathcal{W}$ of $a\times b\times 1$ prisms that satisfies the hypotheses of Proposition \ref{aLLbProp}(B): $\mathcal{W}$ factors $\tubes$ above and below with respect to the Frostman Convex Wolff Axioms, with error $O(\delta^{-\zeta_3})$. And for each $W\in\mathcal{W}$, we have $\CKT(\mathcal{W}[N_b(W)])\lesssim\delta^{-\zeta_3}$.
\end{enumerate}
\end{prop}

New text of `tubeTricotProp`:

[NEW af2a75ac816a43f56]
\label{tubeTricotProp}
Fix $0<\gamma<\zeta_2/100$ and $\xi>0$ with $\zeta_1\geq\zeta_2>0$. There is a sufficiently small $\eta>0$ for which the following holds for all sufficiently small $\delta$. Let $\tubes$ be $\delta$-tubes contained in a fixed $1/1000$-tube through the origin. Each center segment is centered at the point of its axis nearest the origin. Suppose $\CFC(\tubes)\leq\delta^{-\eta}$. A subpower refinement has one of these properties:
\begin{enumerate}
\item[(A)] It satisfies Definition \ref{convexAtEveryScaleFromAssouadPaper} with error $\delta^{-\zeta_1}$.
\item[(B)] There are $\delta\leq\tau<\rho\leq1$, a balanced partitioning $\tau$-cover and a balanced partitioning $\rho$-cover of that cover, with $\tau\leq\delta^{\zeta_1/5}\rho$. Below each $\tau$ parent the normalized fine Frostman convex error is at most $\delta^{-\zeta_2}$. Inside each $\rho$ parent the $\tau$ population is at least $\delta^{\zeta_2}(\rho/\tau)^2$ and has Katz--Tao convex error at most $\delta^{-\zeta_2}$. The $\rho$-family has Frostman convex error $\lessapprox_\delta\delta^{-\eta}$.
\item[(C)] An essentially distinct family $\mathcal W$ of congruent $a\times b\times2$ prisms is a $\delta^{-e}$-balanced partitioning cover and factors the fine tubes above and below with respect to the Frostman convex axioms with error $O(\delta^{-e})$. Here either $a\leq\delta^\gamma b$ and $e=\xi$, or $a\leq\delta^{\zeta_2/100}b$ and $e=4\gamma$. In both cases $\delta\leq a\leq b\leq1$ and $\CKT(\mathcal W[N_b(W)])\lesssim\delta^{-e}$ for each factor $W$.
\end{enumerate}

Kept passage:

[b0260]
\noindent We will defer the proof of Proposition \ref{tubeTricotProp} to Section \ref{tubeTricotProp}.


### O-ref:tubeTricotProp@b0261

The kept passage below (block b0261 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:tubeTricotProp@b0288

The kept passage below (block b0288 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:factoringConvexSetsProp@b0278

The kept passage below (block b0278 of `weakerPropEquivDE`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a69f527c06a29bff0 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).


### O-ref:tubeTricotProp@b0289

The kept passage below (block b0289 of `frame:6.1`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0289]
\subsection{Proof of Proposition \ref{tubeTricotProp}: A factoring trichotomy}$\phantom{1}$\\


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:slabWolffFactoring@b0375

The kept passage below (block b0375 of `bigVolOrFactorFrostmanSlabLem`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.


### O-ref:factoringConvexSetsProp@b0527

The kept passage below (block b0527 of `WiderGrainsSmallCKT`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a69f527c06a29bff0 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,


### O-ref:slabWolffFactoring@b0541

The kept passage below (block b0541 of `WiderGrainsSmallCKT`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}


### O-ref:factoringConvexSetsProp@b0602

The kept passage below (block b0602 of `refinedInductionOnScaleProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a69f527c06a29bff0 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0602]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tubes_\rho$. We obtain a $\approx_\rho 1$ refinement of $\tubes_\rho$, which in turn induces a $\approx_\rho 1$ refinement of $(\tubes_1,Y_1)_\delta$ (abusing notation, we will continue to refer to these objects as $\tubes_\rho$ and $(\tubes_1,Y_1)_\delta$) and a collection $\mathcal{Z}$ of congruent convex sets that factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff Axioms and from below with respect to the Frostman Convex Wolff Axioms, both with error $\lessapprox_\rho 1$. Furthermore,
	\begin{equation}\label{lotsOfUinWAppliedToTRho}
		\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1}\quad\textrm{for each}\ Z\in\mathcal{Z}.
	\end{equation}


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

`aLLbProp` is defined in block b0138 of `aLLbProp` (Proposition 5.1), statement:

[b0138]
\begin{prop}\label{aLLbProp}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense. Let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes$ consisting of congruent copies of an $a\times b\times 2$ prism.

\medskip

\noindent (A)
Suppose that $\mathcal{W}$ factors $\tubes$ from below with respect to the Frostman Convex Wolff axioms and from above with respect to the Katz-Tao Convex Wolff axioms, both with with error $\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning  cover of $\tubes$, and that
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$ (this condition is satisfied, for example, if $\mathcal{W}$ is the output when Proposition \ref{factoringConvexSetsProp} is applied to $\tubes$). Then
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\medskip

\noindent (B)
Suppose that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}
 \end{prop}

`convexAtEveryScaleFromAssouadPaper` is defined in block b0255 of `frame:6` (Section 6), fixed:

[b0255]
\begin{defn}\label{convexAtEveryScaleFromAssouadPaper}
Let $K\geq 1,\delta>0$. We say a set $\tubes$ of $\delta$-tubes in $\RR^3$ satisfies the \emph{Frostman Convex Wolff Axioms at every scale with error $K$} if the tubes in $\tubes$ are essentially distinct, and for every $\rho_0\in [\delta,1]$, there exists $\rho\in [\rho_0, K\rho_0)$ and a set of $\rho$-tubes $\tubes_\rho$ that satisfies the following properties.
\begin{itemize}
	\item[(i)] $\tubes_\rho$ is a $K$-balanced partitioning cover of $\tubes$.
	\item[(ii)] For each $T_\rho\in\tubes_\rho$, $\tubes^{T_{\rho}}$ satisfies the Frostman Convex Wolff Axioms with error $K$.
\end{itemize}
\end{defn}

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

## Statements the kept paragraphs of the patched proofs cite

`isolatePrismsBroad`, block b0191 of `isolatePrismsBroad` (Lemma 5.15):

[b0191]
\begin{lem}\label{isolatePrismsBroad}
For all $\eps>0$, there exists $\eta,c>0$ so that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^\eta$ dense. Then there exists a refinement $(\mathcal{P}',Y')_{a\times b\times 1}$ with $\sum_{P'\in\mathcal{P}'}|Y'(P')|\gtrapprox_a a^\eps\sum_{P\in\mathcal{P}}|P|$ and cover $\mathcal{W}$ of $\mathcal{P}'$ by congruent convex sets, such that the following holds.
\begin{itemize}
	\item[(A)] The shading $Y'$ is regular, in the sense of Definition \ref{regularShading}.
	\item[(B)] $\mathcal{W}$ is a $\approx_a 1$ balanced cover of $\mathcal{P}'$, and factors $\mathcal{P}'$ from below with respect to the Frostman Slab Wolff axioms, with error $a^{-\eps}$.
	\item[(C)] All of the convex sets in $\bigcup_{W\in\mathcal{W}}\mathcal{P}^{\prime W}$ have the same dimensions up to a multiplicative factor of 2, i.e.~each one is comparable (after a suitable rigid transformation) to a common convex set $\tilde P$ (see Remark \ref{failureToBeCongrudentAfterRescaling} below).
	\item[(D)] For each $W\in\mathcal{W}$, the sets $\mathcal{P}^{\prime W}$ and their associated shading satisfy $\theta_{\operatorname{min}}\geq a^\eps$, in the sense of Definition \ref{thetaMinDefn}.
	\item[(E)] The sets $\bigcup_{P'\in\mathcal{P}'[W]}Y'(P)$, $W\in\mathcal{W}$ are pairwise disjoint.
\end{itemize}
\end{lem}

`prismsWithTangentPlanes`, block b0181 of `prismsWithTangentPlanes` (Corollary 5.13):

[b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

`grainsDecomposition`, block b0332 of `grainsDecomposition` (Proposition 7.5):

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

`PropALLbPropGen`, block b0141 of `PropALLbPropGen` (Proposition 5.2):

[b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

`WiderGrainsSmallCKT`, block b0502 of `WiderGrainsSmallCKT` (Lemma 8.3):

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
