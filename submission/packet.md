# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Slab factoring and local volume
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state daf44878eb1b2d2233d2252a1fcbb1585e8d18b54d83d7a26ac922a7513ca9c6 (depth 1), 4410 lines, 82 pages
- resulting state: eb823a88d70616d22d7605f24f7f46614d496f8028cdcc5ea2b0e58032c5601e (depth 2), 4105 lines, 77 pages
- cut: 305 lines (an entry must cut at least 54, one page)
- obligations: 30

## Operations

### Operation 1: add `new:integrated-slab-containment` (Lemma N2.1)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

New lemma, label `integratedSlabOverlap`, printed as Lemma N2.1.

[NEW ac8ca9745bed76c52]
\label{integratedSlabOverlap}
Let $H$ be a hyperplane in $\RR^n$, let $s>0$, and let $\mathcal V$ be a finite family of bounded convex bodies of positive volume with nonnegative weights $w_V$. Either take $a_V=|V\cap N_s(H)|/|V|$, or take coefficients $a_V\in[0,1]$ such that $a_V\geq t>0$ implies $V\subset N_{Cs/t}(H)$ for some fixed $C\geq1$. \label{ellipsoidLem} The overlap coefficients satisfy this containment with $C=C_n$. Suppose that $\sum_{V\subset N_u(H)}w_V\leq D u$ for every $u\geq s$, and write $M=\sum_V w_V$. If $M>0$, then
\[
\sum_{V\in\mathcal V}w_Va_V\lesssim_{n,C} Ds\big(1+\log_+(M/(Ds))\big),
\]
where $\log_+(x)=\max(0,\log x)$ for $x>0$. In the overlap case the implicit constant depends only on $n$. The sum is zero when $M=0$.

[NEW a37aaa43c62eb3eec]
For overlap coefficients let $P=V\cap N_s(H)$ have positive volume and take $x\in V$ at distance $d>8s$ from $H$. The homothetic images $(1-4js/d)P+(4js/d)x$, for integers $0\leq j\leq d/(8s)$, lie in $V$, have disjoint normal intervals up to endpoints, and each has volume at least $2^{-n}|P|$. Thus $d/s\lesssim_n |V|/|P|$, which proves the containment with a dimensional $C$.

[NEW a16893281dcf2cd4b]
When $M>0$ we have $D>0$ since a sufficiently wide strip contains the bounded family. The total weight with $a_V\geq t$ is at most $CDs/t$ for $0<t\leq1$, by containment. The desired sum is the integral of this superlevel weight on $[0,1]$. Bound the integrand by $\min(M,CDs/t)$ and split the integral at $\min(1,Ds/M)$.


### Operation 2: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Use the tube-cover case

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 3: add `new:tube-slab-transitivity` (Lemma N2.2)

Submitter's reason (a hint, never evidence): Prove only the case of the two tube scales.

New lemma, label `frostmanSlabTransitiveUnderCovers`, printed as Lemma N2.2.

[NEW ab34de0b6c743b4ad]
\label{frostmanSlabTransitiveUnderCovers}
Let $W$ be a convex body in $\RR^3$ of diameter at most $10$. Let $\mathcal U,\mathcal V$ be families of $\delta$-tubes and $\rho$-tubes in $W$, respectively, with $\mathcal U\prec\mathcal V$ and $\#\mathcal U[V]\leq K(\#\mathcal U)/(\#\mathcal V)$ for all $V$. Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal U^W)\lessapprox_\delta K\,\FS(\mathcal V^W)\sup_{V}\FS(\mathcal U^V).
\end{equation}

[NEW a0cd2640b94e0482d]
Work in normalized $W$. A slab test $S=B(0,1)\cap N_s(H)$ of capped width $s$ counting a fine tube has $|S|\gtrsim s\gtrsim\delta$: the image contains a ball of radius $\gtrsim\delta$ and a segment of length $\gtrsim1$, whose midpoint is a fixed distance inside the unit ball. For an intermediate body $V$ whose group meets the test, put $f_V=\min(1,s/d_V)$, where $d_V$ is its width normal to $H$, and put $f_V=0$ otherwise. The strip pulls back in the normalization of $V$ to width $O(f_V)$, capped at one, by John comparability. The slab test there counts at most $O(f_V\FS(\mathcal U^V)K\#\mathcal U/\#\mathcal V)$ fine tubes.

[NEW a97b5ac4bc581e756]
If $f_V\geq z>0$, then $V\subset N_{2s/z}(H)$. The outer slab tests count at most $O(\FS(\mathcal V^W)u\,\#\mathcal V)$ intermediate tubes in $N_u(H)$ for $u\geq s$. Lemma \ref{integratedSlabOverlap} therefore bounds $\sum_V f_V$ by $O(\FS(\mathcal V^W)s(\#\mathcal V)\log(2+\delta^{-1}))$. Summing the local counts proves \eqref{boundFSCalUW}, since the intermediate tubes cover the fine ones.


### Operation 4: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 5: add `new:cordoba-slab-overlap` (Lemma N2.3)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

New lemma, label `cordobaLem`, printed as Lemma N2.3.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ac51569274eb560ca]
Fix $S$ and enclose it in an infinite slab $I=N_{C\delta}(H)$ with $C$ fixed by comparability. Restrict to the slabs $V$ meeting $S$, all lying in a fixed ball of radius $O_n(1)$ centered at a point of $S$. Assign weights $w_V=|V|$. The Katz--Tao condition on that ball gives total weight $\lesssim_n m$, and on its intersection with $N_u(H)$ gives weight $\lesssim_n mu$ for the slabs contained in $N_u(H)$. Apply Lemma \ref{integratedSlabOverlap} with overlap coefficients to obtain $\sum_V |S\cap V|\lesssim m|S|(1+|\log\delta|)$. Sum this bound over $S$ to control the squared $L^2$ norm of $\sum_S\chi_{Y(S)}$. Its $L^1$ norm is at least $\lambda\sum_S|S|$, so Cauchy--Schwarz on the support gives \eqref{cordobaEstimate}.


### Operation 6: remove `ellipsoidLem` (Lemma 4.9)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

Removed: the statement below and its 2 proof blocks (9 lines).

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}


### Operation 7: remove `findingSlabsLem` (Lemma 4.10)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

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


### Operation 8: add `new:isolated-slab-selection` (Lemma N2.4)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

New lemma, label `findingSlabsLem`, printed as Lemma N2.4.

[NEW ab43313bdd5dbda8c]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of closed convex bodies in $B(0,1)\subset\RR^n$, of volumes at least $v>0$, with shadings of density at least $\lambda>0$. Fix $A\geq10$ and write $L=1+\log(2+\#\mathcal U/v)$. There exist slabs $N_{s_i}(H_i)$, $0<s_i\leq1$, and disjoint nonempty groups $\mathcal U_i$ of members contained in their respective slabs, with refined shadings of density at least $\lambda/2$. The shadings from distinct groups have disjoint unions, and each retained body belongs to no other output slab enlarged to $N_{As_i}(H_i)$. The total retained volume is $\gtrsim_{n,A}\lambda L^{-2}\sum_U|U|$. Let $E_i$ have center the projection of $0$ onto $H_i$ and semiaxes $4s_i$ normal to $H_i$ and $4$ in the other directions. Then $E_i$ contains its group and $\FS(\mathcal U_i^{E_i})\lesssim_n s_i^{-1}$. In the normalization by $E_i$, the fraction of the group volume contributed by members contained in any infinite slab of half-width $u$ is $\lesssim_n u/s_i$.

[NEW a8de21c627568b402]
In the current family choose a slab $S_i=N_{s_i}(H_i)$, $0<s_i\leq1$, with ratio $q_i=s_i^{-1}\sum_{U\subset S_i}|U|$ at least half the supremum. Slabs thicker than one cannot improve the supremum because the centered slab of half-width one contains the whole family. Assign the contained members to $S_i$ with their current shadings. Delete $S_i$ from the other shadings and remove any body with remaining density less than $\lambda/2$. Continue until none remain.

[NEW aa3749afb04c03649]
Apply Lemma \ref{integratedSlabOverlap} to current bodies with weights $|U|$, overlap coefficients and strip bound $2q_i u$. Since $s_iq_i\geq v$, the volume clipped is $\lesssim_n Ls_iq_i$. Every original body contributes at least $(\lambda/2)|U|$ before removal, including its full volume if assigned. Thus the sum of assigned volumes is $\gtrsim_n\lambda L^{-1}\sum_U|U|$. Assigned shading unions from different steps are disjoint since every later shading avoids the earlier slabs.

[NEW a0674802a83f47a2d]
Pigeonhole a dyadic range for $q_i$ with assigned volume $M\gtrsim_n\lambda L^{-2}\sum_U|U|$. There are $O_n(L)$ ranges since $q_i\geq v$, $s_i\gtrsim_n v$ and the total volume is at most $|B(0,1)|\#\mathcal U$. All members assigned in the chosen range are present at the first step of that range, whose ratio is at most $2q_i$ at each chosen $i$. Therefore the assigned bodies contained in $N_{As_i}(H_i)$ have total volume at most $4Aq_i s_i$.

[NEW ad177bcbc34d08eeb]
Sample the slabs independently with probability $p=1/(8A)$. Keep a body if its assigned slab is sampled and no other sampled enlarged slab contains it. For a body in $d$ enlarged slabs the retention probability is at least $p(1-pd)$ by the union bound. The weighted incidence bound $\sum_U |U|d\leq 4AM$ gives expected retained volume at least $pM/2$. Subtract one quarter of the original assigned volume of sampled slabs. Choose a realization with difference at least $pM/4$, then discard sampled slabs retaining less than a quarter of their assigned volume. At least $pM/4$ remains, with each group retaining at least $q_i s_i/4$ and satisfying the stated disjointness and density.

[NEW a8d4515b8dd1fcfb3]
The inverse image under $\phi_{E_i}$ of a strip of half-width $u$ has half-width at most $4u$ and captures at most $8q_i u$ in physical volume. Divide by the group volume lower bound to obtain the relative strip estimate, since the affine Jacobian cancels. All assigned bodies lie in the central half of the normalized ball, since their normal and tangential distances from the center of $E_i$ are at most $s_i$ and one, respectively. Clip the normal interval of a Frostman test to $[-1,1]$ so $u\leq1$. If the test contains a member, it meets the central half of the ball and its volume is $\gtrsim_n u$ by slicing along the longer side of the interval from a point in that half. The relative strip estimate gives the asserted Frostman constant.


### Operation 9: remove `slabWolffFactoring` (Proposition 4.8)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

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


### Operation 10: add `new:isolated-slab-factoring` (Proposition N2.5)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

New proposition, label `slabWolffFactoring`, printed as Proposition N2.5.

[NEW a07e545d819694621]
\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a nonempty finite collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.
Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ is a partitioning cover and factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $C_n\delta^{-\eps}$, where $C_n$ depends only on $n$ and $C_3=1$.
	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.
	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log(2+\#\mathcal{U}))^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate} If every input body has diameter at least $1/100$, each cover body may be chosen as the closed convex hull of its assigned members.

[NEW a101b3ff5c7b3a6b8]
For $n=3$ and $\delta\geq\delta_0>0$, use compactness in the Hausdorff metric of the convex bodies in the closed unit ball containing a radius-$\delta_0$ ball. This family admits a finite cover by neighborhoods of representatives $U_0$ so small that, for any group in a neighborhood, each member normalized by the group's closed convex hull contains the central ball of radius $1/4$. Indeed the hull and members converge to $U_0$ as the neighborhood shrinks, and the outer John ellipsoid varies continuously for convex bodies with interior. In the limiting normalization $U_0^{U_0}$ contains the central ball of radius $1/3$ by John's theorem. Retain a class of maximal total volume with original shadings and its hull as sole cover. A unit-ball slab containing the central ball of radius $1/4$ has volume greater than one, giving the exact three-dimensional error bound on this fixed scale range.

[NEW af9c5f9346d99df95]
Start with ambient ellipsoid $B(0,1)$. At each node apply Lemma \ref{findingSlabsLem} to its assigned family in normalized coordinates with density $\lambda_j=2^{-j}\delta^\eta$ at depth $j$, taking the inverse images of the output ellipsoids as children. A child is terminal if $s_i\geq 2^{-1}4^{-n}\delta^{\eps/2}$, giving Frostman slab constant $\lesssim_n\delta^{-\eps/2}$. Each nonterminal child has physical volume at most $\tfrac12\delta^{\eps/2}$ times its parent's. Since every node contains an original body of volume at least $|B(0,1)|\delta^n$, there are at most $J=\lceil 2n/\eps\rceil+2$ levels.

[NEW a305e47b80acf21d8]
Each normalized child has center of norm at most two and semiaxes at most four. By composing these affine maps, in any child's normalized coordinates its descendants lie within radius $10^J$. Fix $A=4\cdot10^J$ throughout. Each descendant then lies in the enlarged slab of its ancestor at that ancestor's sibling split. The isolation in Lemma \ref{findingSlabsLem} gives a partitioning cover by the terminal ellipsoids: for two different paths, use their first split. At that same split the assigned shading unions are disjoint, so terminal shading unions are disjoint.

[NEW a1824e442fcb1c0fa]
For inputs of diameter at least $1/100$, replace each terminal ellipsoid by the closed hull of its assigned members, preserving the partition. In a hull normalization, a test slab of half-width $u\leq1$ containing a member has volume $\gtrsim_n u$. Indeed the hull lies in the original unit ball, so the member has normalized diameter $\gtrsim_n1$ and the midpoint of two separated points lies a fixed distance inside the ball. Slicing along the normal through this midpoint proves the volume bound. In terminal ellipsoid coordinates the hull has an outer John ellipsoid of bounded semiaxes, so the strip pulls back to half-width $O_n(u)$ there. The relative strip bound of Lemma \ref{findingSlabsLem} proves the same Frostman bound for the hulls. For $n=3$ choose $\delta_0$ small enough that the bound $\lesssim_n\delta^{-\eps/2}$ is at most $\delta^{-\eps}$ for $\delta<\delta_0$.

[NEW ac052cf0cb050026e]
Node volumes are at most $4^{nJ}|B(0,1)|$, hence member volumes in local coordinates are $\gtrsim_{n,J}\delta^n$. Each level retains a fraction $\gtrsim_{n,J}\delta^\eta(1+\log(\delta^{-1}\#\mathcal U))^{-2}$ of the assigned volume and the leaf shading density is at least $2^{-J}\delta^\eta$. Multiplication gives terminal shading mass $\gtrsim_{n,J}\delta^{(J+1)\eta}(1+\log(\delta^{-1}\#\mathcal U))^{-2J}\sum_U|U|$, since stopped branches have no further loss. Take $(J+1)\eta\leq\eps/2$ and absorb $(1+\log(\delta^{-1}))^{2J}$ by a constant times $\delta^{-\eps/2}$, leaving the cardinality logarithm with exponent $K=2J$.


### Operation 11: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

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


### Operation 12: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

Removed by this operation (1 blocks):

[REMOVED b0374]
By pigeonholing and replacing $\tubes_\rho$ by a subset $\tubes_{\rho,1}$, we can find a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ so that $\tubes_{\rho,1}$ is a balanced cover of $\tubes_1$, and furthermore each set $(\tubes_1^{T_\rho},Y^\rho)_{\delta/\rho}$ is $\gtrapprox_\delta\delta^{\eta}\gtrapprox_\rho\rho^{10\eta/\eps}$ dense.


### Operation 13: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

Removed by this operation (7 blocks):

[REMOVED b0378]
By Items (ii) and (iv), for each $T_\rho\in\tubes_\rho$ we have
\begin{equation}\label{crudeEstimateFSTubes2TRho}
\FS(\tubes_2^{T_\rho})\leq \Big(\sup_{W\in\mathcal{W}[T_\rho]}\FS(\tubes_2^W)\Big)\Big(\frac{|T_\rho|}{|W|}\Big)^{100} \leq \delta^{-\eps/2}\Big(\frac{|T_\rho|}{|W|}\Big)^{100}.
\end{equation}
The last term in the above inequality is an (intentionally) crude estimate for the number of essentially distinct $s\times t\times 1$ prisms that can fit inside a $\rho$-tube.

[REMOVED b0379]
If $\Big(\frac{|T_\rho|}{|W|}\Big)^{100}\leq \delta^{-\eps/2}$, then Conclusion (B) holds with $(\tubes',Y')_{\delta} = (\tubes_2,Y_2)$ and $\tubes_\rho = \tubes_{\rho,2}$ and we are done.

[REMOVED b0380]
\medskip

[REMOVED b0381]
\noindent{\bf Step 2.}
We shall suppose henceforth that
\begin{equation}\label{WSignificantlySmallerTRho}
|W|\leq \delta^{\eps/200}|T_\rho|.
\end{equation}
Our goal is to prove the \eqref{conclusionBigVolumeInFactorFrostmanSlab} holds for an appropriate choice of $\alpha$.

[REMOVED b0382]
Each prism in $\mathcal{W}$ has dimensions $s\times t\times 1$, with $t\leq\rho$. We claim the reverse inequality is almost true. Specifically, we have
\begin{equation}\label{tAlmostAsBigRho}
t\gtrapprox_\delta \delta^{\frac{2\eps_1}{{\boldsymbol{\beta}}}}\rho.
\end{equation}
Recall from Definition \ref{broadnessDefnShading} that for each $T_\rho\in\tubes_{\rho,2}$ and each $x\in\bigcup_{T\in\tubes[T_\rho]}Y(T)$, we have
\begin{equation}\label{angularNonConcentration}
\#\{ T\in\tubes[T_\rho] \colon x\in Y(T),\ \angle(v,\dir(T))\leq r\}\leq \delta^{-\eta} (\frac{r}{\rho})^{\boldsymbol{\beta}} \#\{ T\in\tubes[T_\rho] \colon x\in Y(T)\},\quad v\in S^2,\ r\geq\delta.
\end{equation}
By Item (i) above, there exists at least one point $x\in\RR^3$ for which
\begin{equation}
\label{pointNotMuchLost}
\#\{T\in\tubes_2[T_\rho]\colon x\in Y_2(T)\}\gtrapprox_\delta \delta^{\eps_1} \#\{T\in\tubes[T_\rho]\colon x\in Y(T)\}>0,
\end{equation}
and hence for this choice of $x$ we have
\begin{equation}\label{angularNonConcentrationInsideT2}
\#\{ T\in\tubes_2[T_\rho] \colon x\in Y_2(T),\ \angle(v,\dir(T))\leq r\}\leq \delta^{-\eta-\eps_1} (\frac{r}{\rho})^{\boldsymbol{\beta}} \#\{ T\in\tubes_2[T_\rho] \colon x\in Y_2(T)\},\quad v\in S^2,\ r\geq\delta.
\end{equation}

[REMOVED b0383]
On the other hand, by Item (iii) above, the tubes $\{T\in\tubes_2[T_\rho]\colon x\in Y_2(T)\}$ are all contained in a common prism $W\in \mathcal{W}$, and thus must all make angle $\leq 2t$ with the direction $v$ of this prism. Selecting $r=2t$ in \eqref{angularNonConcentrationInsideT2} and comparing with  (iii),
 we obtain \eqref{tAlmostAsBigRho} (provided we select $\eta\leq\eps_1$).

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}


### Operation 14: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

Removed by this operation (1 blocks):

[REMOVED b0542]
After pigeonholing, we may suppose that the sets in $\mathcal{V}_{T_\tau}$ have the same dimensions, and furthermore these dimensions are common across all $T_\tau\in\tubes_\tau$. Denote these dimensions $\theta\times\tau'\times 1$. Since $V\subset T_\tau$, we must have $\tau'\leq\tau$. We claim that this inequality is almost tight, in the sense that
\begin{equation}\label{tauPrimeSize}
\delta^{\eps_2/\boldsymbol{\beta}}\tau\lessapprox_\delta \tau' \leq\tau.
\end{equation}
To verify this claim, note that $(\tilde \tubes,\tilde Y)_\rho$ is broad with error $\lessapprox_\delta 1$ relative to the cover $\tubes_\tau$. Since  $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tilde\tubes[T_\tau], \tilde Y)_\rho$, by pigeonholing there is at least one point $x$ for which the tubes in $\tilde\tubes'_{Y'}(x)$ point in directions that are broad with error $\lessapprox_\delta \delta^{-\eps_2}$ inside a cap of radius $\tau$. This means that there are at least two tubes from this set that make an angle $\gtrapprox_\delta \delta^{\eps_2/\boldsymbol{\beta}}\tau$. On the other hand, by \eqref{disjointSetsV} we have that the pair of tubes described above must be contained in a common $\theta\times\tau'\times 1$ prism. This establishes \eqref{tauPrimeSize}.


### Operation 15: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Prune low density

Removed by this operation (2 blocks):

[REMOVED b0749]
Let $I_1$ denote the set of indices in $\{1,\ldots,N\}$ for which
\[
\#\{T\in\tubes_1 \colon Y_1(T)\cap E_i\neq\emptyset\} \leq 2  N^{-1}r^{-1}(\#\tubes),
\]
and let $I_2$ denote the remaining indices. For each $T\in\tubes_1$, there are at most $(100 r)^{-1}$ sets $E_i$ for which $Y_1(T)\cap E_i\neq\emptyset$. Thus

[REMOVED b0750]
\[
\#I_2 \leq \Big(  2N^{-1}r^{-1}(\#\tubes)\Big)^{-1}\sum_{T\in\tubes}\#\big(i\colon Y_1(T)\cap E_i\neq\emptyset \big)\leq N/2.
\]
We conclude that $\#I_1\geq N/2$. For each $i\in I_1$, define
\[
\tubes^{(i)} = \{T\in\tubes\colon Y_1(T)\cap E_i\neq\emptyset\}.
\]
We have
\begin{equation*}
\begin{split}
\sum_{T\in\tubes^{(i)}}|Y_1(T)\cap E_i|
& \geq K_1^{-1}\delta^{\eps_1} \mu|E_i|\\
&\geq \mu K_1^{-2}\delta^{2\eps_1} N^{-1} \Big| \bigcup_{T\in\tubes}Y(T)\Big|\\
&\geq K_1^{-1}N^{-1}\delta^{2\eps_1+\eta} (|T| \#\tubes)\\
&\geq K_1^{-2}\delta^{2\eps_1+\eta}N^{-1}(N  r/2)(|T| \# \tubes^{(i)})\\
& \geq K_1^{-3}\delta^{3\eps_1+\eta}(\delta^2 r)(\#\tubes^{(i)}).
\end{split}
\end{equation*}
In the above, the first inequality used  Conclusion (c) of Lemma \ref{grainsDecompBroad}; the second inequality used \eqref{upperLowerBdVolumeEi}; the third inequality used the fact that $(\tubes,Y)_\delta$ is $\delta^\eta$ dense, and $\#\tubes_Y(x)\sim\mu$ for each $x\in\bigcup Y(T)$; and the fourth inequality used the fact that $i\in I_1$.


### Operation 16: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Transfer broadness

Removed by this operation (1 blocks):

[REMOVED b0753]
After dyadic pigeonholing, we can select a number $\mu'$ and a set of indices $I_1'\subset I_1$ so that $\mu_i\sim\mu'$ for each $i\in I_1'$. We will choose $\mu'$ in such a way that if we define  $\mathcal{G} = \{G_i\colon i\in I_1'\}$, define the shading
\[
Y(G_i) = \bigcup_{T\in \tubes^{(i)\prime}} Y^{(i)\prime}(T),
\]
and define the shading
\[
Y_2(T)=Y_1(T) \cap \bigcup_G Y(G),
\]
where the union is taken over those $G\in\mathcal{G}$ for which $T\in \tubes^{(i)\prime}$, then $(\tubes_1,Y_2)_\delta$ is a $\gtrapprox_\delta\delta^{\eps_2}$ refinement of $(\tubes_1,Y_1)_\delta$, and thus a $\gtrapprox_{\delta}\delta^{\eps_1+\eps_2}$ refinement of $(\tubes,Y)_\delta$.


### Operation 17: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Use the exact segment

Removed by this operation (1 blocks):

[REMOVED b0755]
We have the following:
\begin{itemize}
\item[(i)] $\bigcup_{\tubes}Y_2(T) = \bigsqcup_{G\in\mathcal{G}}Y(G)$.
\item[(ii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
\item[(iii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $Y_2(T)\cap G \subset Y(G)$.
\end{itemize}
Item (iii) follows from the fact that if  $Y_2(T)\cap Y(G_i)\neq\emptyset$  for some $G_i\in\mathcal{G}$ (recall that $G_i$ is a prism associated to a set $E_i$), then there is a length-$r$ sub-tube $T^{(j)}\subset T$ so that $Y_2(T)\cap T^{(j)}\subset E_i\subset Y(G_i)$. Since the sub-tubes $\{T^{(j)}\}$ associated to $T$ are $100r$ separated, and $\operatorname{diam}(G)\leq 10r$, we conclude that $T^{(j)}$ is the only sub-tube from the above collection that intersects $G$.


### Operation 18: patch `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Give the bounded-body premise at the application site.

Removed by this operation (1 blocks):

[REMOVED b0240]
The proof of Proposition \ref{PropALLbPropGen} is almost identical to the proof of  Proposition \ref{aLLbProp}. Rather than present a more complicated unified proof of the two results, for clarity of exposition we have opted to instead briefly sketch the proof of Proposition \ref{PropALLbPropGen} and highlight where the two proofs differ.


### Operation 19: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Use the local count

Removed by this operation (15 blocks):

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

[REMOVED b0208]
We know that each prism $W\in\mathcal{W}$ has the same dimensions up to a factor of 2; call these dimensions $s\times t\times 1$. Then for each $W\in\mathcal{W}$ and each $T\in \tubes_W$, we have that $\phi_W^{-1}(T)$ is comparable to a rectangular prism of dimensions $s\tilde b\times t\tilde b\times 1$.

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

[REMOVED b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.

[REMOVED b0215]
\medskip

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip


### Operation 20: patch `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Use colored grids

Removed by this operation (19 blocks):

[REMOVED b0717]
\begin{proof}
$\phantom{1}$\\
\noindent {\bf Step 1.}
Let $\eps_1$ be a small quantity to be chosen below.  Let $\tubes_1 = \{T\in\tubes\colon |Y(T)|\geq \frac{1}{2}\delta^{\eta}|T|\}$, and let $Y_1$ be the restriction of $Y$ to $\tubes_1$. Then $(\tubes_1,Y_1)_\delta$ is a $(1/2)$-refinement of $(\tubes,Y)_\delta$. Apply Proposition \ref{grainsDecompProp} to $E = \bigcup_{T\in\tubes_1}Y_1(T)$ with $\eps_1$ in place of $\eps$, and let $\mathcal{G}$ and $\{E_G\colon G\in\mathcal{G}\}$ be the output of that Proposition.

[REMOVED b0718]
For each $T\in\tubes_1$, there are at most $K_{\eps_1}\delta^{-\eps_1}(\#\mathcal{G})^{1/3}$ grains $G\in\mathcal{G}$ for which $T\cap E_G\neq\emptyset$. Define the set of ``significant'' grains
\[
\mathcal{G}_{T, \operatorname{sig}}=\big\{G\in\mathcal{G}\colon |T\cap E_G| \geq (\frac{1}{2}|Y_1(T)|)\big(K_{\eps_1}\delta^{-\eps_1}(\#\mathcal{G})^{1/3}\big)^{-1}\big\}.
\]
Then
\[
\Big| Y_1(T) \cap \bigsqcup_{G\in \mathcal{G}_{T, \operatorname{sig}}} E_G\Big| \geq \frac{1}{2}|Y_1(T)|.
\]

[REMOVED b0719]
Each set $Y_1(T)\cap E_G$ is contained in a sub-tube of length $\diam(T\cap E_G)$, and we have
\[
\delta^{\eta+\eps_1}K_{\eps_1}^{-1}(\#\mathcal{G})^{-1/3} \lesssim \diam(T\cap E_G)\leq K_{\eps_1}(\#\mathcal{G})^{-1/3}.
\]
The first inequality follows from the volume bound $|T\cap E_G|\gtrsim \delta^{\eta+\eps_1}|T|K_{\eps_1}^{-1} (\#\mathcal{G})^{-1/3}$, while the second follows from the diameter bound on $G$ coming from Proposition \ref{grainsDecompProp}.

[REMOVED b0720]
Define \begin{equation} \label{eq: rA5}
	 r = \kappa \delta^{\eta+\eps_1}K_{\eps_1}^{-1}(\#\mathcal{G})^{-1/3},
	\end{equation}  where $\kappa\sim 1$ is chosen so that each set $T\cap E_G$ has diameter at least $r$. Then for each grain $G\in\mathcal{G}_{T, \operatorname{sig}}$, we can choose a sub-tube $T_G\subset T$ of length $r$, so that
\begin{equation}\label{bigVolumeBdInsideTG}
|T_G\cap E_G| \gtrsim \delta^{\eta+\eps_1}K_{\eps_1}^{-2}|T\cap E_G| \gtrsim
\delta^{2\eta+2\eps_1}K_{\eps_1}^{-3}|T|(\#\mathcal{G})^{-1/3} \gtrsim \delta^{\eta + \eps_1}K_{\eps_1}^{-2} r|T|.
\end{equation}
Furthermore, we can choose these sub-tubes so that every pair of sub-tubes in the set $\{T_G\colon G\in \mathcal{G}_{T, \operatorname{sig}}\}$ either coincide or are interior-disjoint.

[REMOVED b0721]
Since the sets $\{E_G\}$ are disjoint, the volume bound \eqref{bigVolumeBdInsideTG} says that for each tube $T$, at most $\delta^{-\eta - \eps_1}K_{\eps_1}^{2}$ tubes from the set $\{T_G  \colon G\in \mathcal{G}_{T, \operatorname{sig}}\}$ can pairwise coincide (the sets $T_G$ are sub-tubes of $T$, as described previously). Thus for each $T\in\tubes_1$, we can select a set $Y_2(T)\subset Y_1(T)$ with the following properties:
\begin{itemize}
	\item
	\[
	|Y_2(T)|\gtrsim \delta^{2\eta+2\eps_1}K_{\eps_1}^{-4}|Y_1(T)|.
	\]
	(This follows from the first inequality in \eqref{bigVolumeBdInsideTG}, plus the fact that at most $\delta^{\eta + \eps_1}K_{\eps_1}^{-2}$ can coincide).
	\item There is a set $\{T^{(j)}\}$ of sub-tubes of $T$, each of length $r$. These tubes are $100r$ separated. Each of these sub-tubes $T^{(j)}$ intersects $Y_2(T)$, and for each sub-tube $T^{(j)}$ there is exactly one $G\in\mathcal{G}$ for which $Y_2(T)\cap T^{(j)}\cap E_G\neq\emptyset$.
\end{itemize}

[REMOVED b0722]
\medskip

[REMOVED b0723]
\noindent {\bf Step 2.}
In Step 1 we processed the tubes. In this step, we will process the grains in $\mathcal{G}$. Fix a grain $G$. Cover $G$ by boundedly overlapping balls $\{B_i\}$ of radius $2r$ (recall that $r$ was defined in Step 1).
We will select a $100r$-separated subset of $\{B_i\}$ (after re-indexing, we will denote this set by $\{B_i\}_{i=1}^M$ for some $M=M(G)\geq 1$) so that
\begin{equation}\label{sufficientMassPreservedInsideSmallerBalls}
\sum_{i=1}^M \sum_{T\in\tubes_1}|Y_2(T)\cap E_G\cap  B_i| \gtrsim \sum_{T\in\tubes_1}|Y_2(T)\cap E_G|.
\end{equation}
Since the balls are $100r$-separated, each sub-tube $T^{(j)}$ of length $r$ intersects at most one ball. Thus for each $T\in\tubes_1$ and each sub-tube $T^{(j)}$, there is at most one ball $B_i$ from the above collection for which $Y_2(T)\cap T^{(j)}\cap E_G \cap B_i\neq\emptyset$.

[REMOVED b0724]
We perform the above operation for each $G\in\mathcal{G}$. Let $\mathcal{G}'$ be the union of sets $\{B_i\cap G\colon i = 1,\ldots, M(G)\}$, as $G$ ranges over the grains in $\mathcal{G}$. For each $G'\in\mathcal{G}'$, define $E_{G'} = G'\cap E_G$, where $G\in\mathcal{G}$ is the (unique) grain that gave rise to $G'$. We have that the sets $\{E_{G'}\colon G'\in\mathcal{G}\}$ are disjoint.

[REMOVED b0725]
Define $Y_3(T) = Y_2(T)\cap \bigcup_{G'\in\mathcal{G}'}E_{G'}$. By \eqref{sufficientMassPreservedInsideSmallerBalls} we have that $(\tubes_1,Y_3)_\delta$ is a $\gtrsim 1$ refinement of $(\tubes_1,Y_2)_{\delta}$, which in turn is a $\gtrsim  \delta^{2\eta+2\eps_1}K_{\eps_1}^{-4}$ refinement of $(\tubes,Y)_\delta$. Furthermore, for each $T\in\tubes_1$ it is still the case that there is a set of $100r$-separated sub-tubes $\{T^{(j)}\}$, each of which has length $r$ and intersects $Y_3(T)$  (indeed, any sub-tubes $T^{(j)}$ from the previous collection that fail to intersect $Y_3(T)$ can be discarded), so that for each sub-tube $T^{(j)}$, there is exactly one $G'\in\mathcal{G}'$ with $T^{(j)}\cap E_{G'}\neq\emptyset$.

[REMOVED b0726]
\medskip

[REMOVED b0727]
\noindent {\bf Step 3.}
Let $\mu'\leq\mu$ and let $(\tubes_1,Y_4)_\delta$ be a $\gtrapprox_\delta1$ refinement  (we use $\gtrapprox_\delta$ to absorb the $K_{\eps_1}^{-4}$ factor) of $(\tubes_1,Y_3)_\delta$ with the property that $\#(\tubes_1)_{Y_4}(x)\sim\mu'$ for each $x\in\bigcup_{T\in\tubes_1}Y_4(T)$. Since $(\tubes_1,Y_4)_\delta$ is a $\approx_\delta \delta^{2\eta+2\eps_1}$ refinement of $(\tubes,Y)_\delta$, we have \begin{equation} \label{eq: mu'A5}
	\mu'\gtrapprox_\delta \delta^{2\eta+2\eps_1} \mu,
	\end{equation}  and hence $(\tubes_1,Y_4)_\delta$ is broad with error $\lessapprox_\delta \delta^{-3\eta-2\eps_1}$ and exponent $\beta$. We will select $\eta$ and $\eps_1$  sufficiently small, and $K$ sufficiently large so that $(\tubes_1,Y_4)_\delta$ is broad with error $\leq K\delta^{-\eps}$, and $\mu' \geq K^{-1}\delta^{\eps}\mu$ (c.f.~Conclusion (c) from Proposition \ref{grainsDecompBroad}).

[REMOVED b0728]
For each $G'\in\mathcal{G}'$, define $E'_{G'}=E_{G'}\cap\bigcup_{T\in\tubes_1}Y_4(T)$. After dyadic pigeonholing, we can select a set $\mathcal{G}''\subset\mathcal{G}'$ so that $|E'_{G'}|$ is the same (up to a factor of 2) for each $G'\in\mathcal{G}''$. For each $T\in\tubes_1$, define $Y_5(T) = Y_4(T)\cap\bigcup_{G''\in\mathcal{G}''}E'_{G''}$.

[REMOVED b0729]
Define $N = \#\mathcal{G}''$. Abusing notation, we will enumerate the elements of $\{E'_{G''}\colon G''\in\mathcal{G}''\}$ as $E_1,\ldots,E_N$.  Since $\#\tubes_Y(x)\sim \mu$ and   $K_{\eps_1}^{-1} \delta^{\eps_1} \frac{|E|}{\#\mathcal{G}} \leq |E_G|\leq K_{\eps_1} \delta^{-\eps_1} \frac{|E|}{\#\mathcal{G}}$ for each $G\in \mathcal{G}$ (the latter is true since $\mathcal{G}$ was the output of Proposition~\ref{grainsDecompProp}), we have
\begin{equation}\label{eq: lowerbdN}
\#\mathcal{G}\geq 	N=\#\mathcal{G}''\gtrapprox_{\delta} \delta^{2\eps_1} \#\mathcal{G}.
	\end{equation}

[REMOVED b0730]
Define $\tubes'=\tubes_1$ and $Y'(T) = Y_5(T)$. This choice of $(\tubes',Y')_\delta$ satisfies Conclusion (c) from Proposition \ref{grainsDecompBroad}.

[REMOVED b0731]
We have
\[
\bigcup_{T\in\tubes'}Y'(T) = \bigsqcup_{i=1}^N E_i,
\]
and if the constant $K=K(\eps_1)$ (recall that $\eps_1$ depends on $\eps$) is chosen sufficiently large, then for for each index $i=1,\ldots,N$ we have
\[
N^{-1}\Big|\bigcup_{T\in\tubes}Y(T)\Big|\lessapprox_\delta N^{-1}\Big|\bigcup_{T\in\tubes'}Y'(T)\Big| \lesssim |E_i| \leq K \delta (\operatorname{diam}(E_i))^2,
\]
where the final inequality is Corollary \ref{wonkewCor}. Thus we have established Conclusion (b) from Proposition \ref{grainsDecompBroad}. Recall that for each $T\in\tubes'$, we have a set $\{T^{(j)}\}$ of tube-segments, each of which has length $r$. These segments are $100r$-separated. Discarding segments if necessary, we may suppose that each tube segment $T^{(j)}$ intersects $Y'(T)$. It is still the case that for each surviving tube segments, there is exactly one index $i$ so that $Y'(T)\cap T^{(j)}\cap E_i\neq\emptyset$. This establishes Conclusions (d.i) and (d.ii).

[REMOVED b0732]
\medskip

[REMOVED b0733]
\noindent {\bf Step 4.}
It remains to establish Conclusion (a) from Proposition \ref{grainsDecompBroad}. We begin with Conclusion (a.i), i.e.~we must show that $N$ satisfies Inequality \eqref{boundOnN}.  In Step 3 we established Conclusion (d.ii). Combining this with \eqref{eq: rA5} and  \eqref{eq: lowerbdN}, we conclude that for each $T\in\tubes$, there are  $\lessapprox_{\delta}  \delta^{-2\eps_1}N^{1/3}$ indices $i$ for which $Y'(T)\cap E_i\neq\emptyset$. Thus by pigeonholing, there is an index $i$ so that
\[
\{\#T\in\tubes\colon Y'(T)\cap E_i\neq\emptyset\} \lessapprox_{\delta}  \delta^{-2\eps_1}N^{-2/3}(\#\tubes).
\]
Fix this index $i$, and denote the above set by $\tubes_i$.  We have
\begin{equation}\label{estimateNuMeasure}
\nu\big( \{(x,T,T')\in E_i \times \tubes_i^2\colon x \in Y'(T)\cap Y'(T'),\ \angle(\operatorname{dir}(T),\operatorname{dir}(T))\gtrapprox_\delta \delta^{ ( 3\eta+2\eps_1)/\beta}\big\} \lessapprox_{\delta}  \delta^{3-(3\eta+2\eps_1)/\beta}(\#\tubes_i)^2,
\end{equation}
where $\nu$ denotes the product of Lebesgue measure on $E_i$ with counting measure on $\tubes_i^2$. The above inequality is justified by the observation that for each pair $T,T'\in\tubes_i$ with $\angle(\operatorname{dir}(T),\operatorname{dir}(T'))\geq \delta^{( 3\eta+2\eps_1)/\beta}$, we have $|T\cap T'|\lesssim \delta^{3-( 3\eta+2\eps_1)/\beta}$.

[REMOVED b0734]
On the other hand, we have $|E_i| \gtrapprox_\delta  \delta^{\eps_1}N^{-1}\big(\mu^{-1}\delta^2(\#\tubes)\big)$, and since $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta \delta^{-( 3\eta+2\eps_1)}$, we have that for each $x\in E_i$ there are $\gtrsim (\mu')^2$ pairs $T,T'\in\tubes_i$ so that $(x,T,T')$ is in the above set. We conclude that by \eqref{eq: mu'A5},
\begin{equation*}
\begin{split}
\mu\delta^{2+ 6\eta+4\eps_1}N^{-1}(\#\tubes) &\lessapprox_\delta  (\mu')^2 \cdot\Big( \delta^{4\eta+2\eps_1}N^{-1}\mu'^{-1}\delta^2(\#\tubes)\Big) \lesssim \textrm{LHS}\ \eqref{estimateNuMeasure}\\
& \lesssim \textrm{RHS}\ \eqref{estimateNuMeasure} = \delta^{-(3\eta+2\eps_1)/\beta+3} (\#\tubes_i)^2 \lesssim K_{\eps_1}^2 \delta^{-(3\eta+2\eps_1)/\beta -4\eps_1+3}N^{-4/3}(\#\tubes)^2.
\end{split}
\end{equation*}
Re-arranging, we have
\[
N^{1/3} \lessapprox_\delta K_{\eps_1}^2 \mu^{-1}\delta^{-(3\eta+2\eps_1)/\beta - 6\eta- 8\eps_1+1}(\#\tubes).
\]
The claimed bound on $N$ now follows by selecting $3\eta+2\eps_1<\eps \beta/20$, and choosing $K$ appropriately.

[REMOVED b0735]
Finally,  Conclusion (a.ii) follows from the definition of $r$ and \eqref{eq: lowerbdN}.
\end{proof}


### Operation 21: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Remove unused corollary

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### `KTWSubMultiplicativeTubes` (Lemma 4.12) after this entry, in full

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

[NEW a75f055722638f731]
Test on a bounded convex $W$ containing a $\delta$-tube and let $B$ be the radius-$4\rho$ ball about the origin. For any translate $z+B$, the convolution $1_W*1_B$ is at least $2^{-3}|W\cap(z+B)|$ on $(z+W+B)/2$. Indeed, for $x\in W$ and $y\in B$ the points $(x+q)/2$, $q\in W\cap(z+B)$, lie in $W$, and their differences from $(z+x+y)/2$ lie in $B$. Integration gives
\[
|W\cap(z+B)|\,|W+B|\leq 2^6 |W|\,|B|.
\]

[NEW abae3ec305eface4e]
Let $m=\CKT(\tubes_\rho)$ and $k=\sup_{T_\rho}\CKT(\tubes^{T_\rho})$. If a parent $T_\rho$ contains a tube in $W$, its unit axis is within $3\rho$ of that tube's axis: choose points within $\rho$ of the two small-tube endpoints on the parent axis and use convexity between these points. The two unused ends have total length at most $2\rho$. Thus $T_\rho\subset W+B$. Cover each parent by $O(\rho^{-1})$ translates of $B$. The convolution bound gives $|T_\rho\cap W|\lesssim \rho^2|W|/|W+B|$. The local Katz--Tao axiom, using affine invariance, bounds the number of small tubes in each such intersection by $k|T_\rho\cap W|/|T|$. The global axiom counts at most $m|W+B|/|T_\rho|$ parents in $W+B$. Multiplying and using $|T_\rho|\sim\rho^2$ proves \eqref{CKTTubesBd}. An unbounded convex test containing a tube has infinite volume.


### `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14) after this entry, in full

[b0368]
\begin{lem}\label{bigVolOrFactorFrostmanSlabLem}
Suppose that $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is true, and let $\eps>0$. Then there exists $\alpha,\eta,\kappa>0$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Let $\tubes_\rho$ be a balanced cover of $\tubes$, and suppose $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$. Then at least one of the following must hold.

\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}\label{conclusionBigVolumeInFactorFrostmanSlab}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
\end{equation}

\item[(B)] There exists a $\delta^{\eps}$ refinement $(\tubes',Y')_\delta$ and a set $\tubes_\rho'\subset\tubes_\rho$, so that $\tubes_\rho'$ factors $\tubes'$ above and below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps}$.
\end{itemize}
\end{lem}

[b0373]
\begin{proof}[Proof of Lemma \ref{bigVolOrFactorFrostmanSlabLem}]
$\phantom{1}$\\
\noindent{\bf Step 1.}
We may suppose that $\rho\leq\delta^{\eps/10}$, or else Conclusion (B) follows by selecting a single $\rho$-tube that contains at least $\rho^4(\#\tubes)$ tubes from $\tubes$. We may also suppose that $\rho \geq \delta^{\eps/10}$, or else Conclusion (B) holds trivially by taking $\tubes'=\tubes$ and $\tubes_\rho'=\tubes_\rho$.

[NEW aacb3e99164482dde]
Join two $\rho$ parents if they contain a common fine tube. Their directions and transverse positions then differ by $O(\rho)$, so essential distinctness bounds the degree by packing, also subdividing the bounded longitudinal coordinate. One color retains a constant share of the shaded mass and gives a partitioning cover. Discard parents of relative shading density less than $c\delta^\eta$, and in each remaining parent discard tubes of shading density below $c\delta^\eta/2$, for a sufficiently small fixed $c$. Pigeonhole the resulting populations to a balanced cover $\tubes_{\rho,1}$ of $(\tubes_1,Y_1)_\delta$, retaining subpower mass.

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.

[b0376]
After further pigeonholing (which induces a further $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)$ and replaces $\tubes_{\rho,1}$ by a subset $\tubes_{\rho,2}$), we may suppose that the convex sets in $\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$ all have common dimensions (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$; call these dimensions $s\times t\times 1$. We may also suppose that the value of $\FS(\tubes_2^{T_\rho})$ is the same (up to a factor of 2) for all $T_\rho\in\tubes_{\rho,2}$, and that the mass $\sum_{T\in\tubes[T_\rho]}|Y_2(T)| $ is the same (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$.

[b0377]
Let $\mathcal{W} = \bigcup_{T_\rho\in\tubes_\rho}\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$. To summarize, the situation is as follows:
\begin{itemize}
\item[(i)] We have $\sum_{T\in\tubes_2[T_\rho]}|Y_2(T)|\gtrapprox_\delta \delta^{\eps_1}\sum_{T\in\tubes[T_\rho]}|Y(T)|$ for each $T_\rho\in\tubes_{\rho,2}$.
\item[(ii)] We have a collection $\mathcal{W}$ of convex sets of dimensions $s\times t\times 1$, with $\tubes_2 \prec \mathcal{W} \prec \tubes_\rho$.
\item[(iii)] For each $T_\rho\in\tubes_{\rho,2}$, the sets $\bigcup_{\tubes_2[W]}Y_2(T),\ W\in\mathcal{W}[T_\rho]$ are disjoint.
\item[(iv)] For each $W\in\mathcal{W}$, we have $\FS(\tubes_2^W)\leq\delta^{-\eps_1}.$
\end{itemize}

[NEW a2452a8f040ba845f]
For a retained parent $R=T_\rho$, a slab test $S$ in its normalization with positive tube count contains a segment of length $\gtrsim1$. The midpoint of the segment is a fixed distance inside the unit ball, so the strip width, capped at one, is $O(|S|)$. For each assigned factor $W\subset R$, the map $\phi_R\phi_W^{-1}$ has bounded norm and determinant comparable to $|W|/|R|$. The inverse thus expands the test strip width to at most $O(|R||S|/|W|)$. By Proposition \ref{slabWolffFactoring} the factor cover partitions the fine tubes in $R$. Sum (iv) with the local populations as weights to get $\FS(\tubes_2^R)\lesssim\delta^{-\eps_1}|R|/|W|$.

[NEW a8843c3475b3e6548]
If $|W|\geq\delta^{\eps/2}|R|$, balance the retained parents by dyadic pigeonholing of their populations. By (i) and density the new family has at least $\gtrapprox_\delta\delta^{\eps_1+\eta}\#\tubes$ members, so its balanced cover inherits the slab bound by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A). This gives (B).

[NEW aa42dd36ee959e2a9]
Otherwise $st\lesssim\delta^{\eps/2}\rho^2$. By (iii), at every point of the refined shading in $R$ its tubes lie in one factor, hence in one direction cap of radius $O(t)$. The original broadness bound in the normalization of $R$ bounds their number by $O(\delta^{-\eta}(t/\rho)^{\boldsymbol{\beta}})$ times the original count at that point. A fixed directional multiplicity is harmless, since essentially distinct parallel tubes through one point have bounded count. Integration and (i) give $(t/\rho)^{\boldsymbol{\beta}}\gtrapprox_\delta \delta^{\eps_1+\eta}$, so for $\eta<\eps_1$ we have $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol{\beta}}\rho$. Thus \begin{equation}\label{boundSvsT} s/t\lessapprox_\delta\delta^{\eps/2-4\eps_1/\boldsymbol{\beta}}\leq\delta^{\eps/400}.\end{equation}

[b0385]
\medskip

[b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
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

[b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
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

[NEW a10fdb79971aeda14]
Dyadically select common dimensions $\theta\times\tau'\times1$ of the factors by shaded mass at subpower cost. We have $\tau'\leq\tau$ by containment. At each point in a $\tau$ parent the refined incidences belong to a single factor by \eqref{disjointSetsV}, so their directions lie in a radius-$O(\tau')$ cap. Relative broadness before the factoring bounds the refined count by $\lessapprox_\delta(\tau'/\tau)^{\boldsymbol\beta}$ times the original count, since essentially distinct parallel tubes have bounded multiplicity at a point. Integration over the parents and the retained mass give
\begin{equation}\label{tauPrimeSize}
\delta^{\eps_2/\boldsymbol\beta}\tau\lessapprox_\delta\tau'\leq\tau.
\end{equation}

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


### `GuthGrainsProp` (Proposition 7.15) after this entry, in full

[b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

[b0746]
\begin{proof}[Proof of Proposition \ref{GuthGrainsProp}]
$\phantom{1}$\\
{\bf Step 1}.
Let $\delta_0, \eps_1,\eps_2$ be small numbers to be chosen below. We will select $\delta_0$ very small compared to $\eps_1$, $\eps_1$ very small compared to $\eps_{2}$, and $\eta,\kappa$ very small compared to $\eps_1$. These numbers depend on $\eps$ and $\beta$. We may suppose that $\delta\leq\delta_0$, or else the result is immediate provided we choose $\kappa$ sufficiently small so that $\kappa\delta^\eps(\delta\tubes)^{-1}\leq\delta$. In this case the set $\mathcal{G}$ consists of $\delta\times\delta\times\delta$ balls, and there is nothing to prove. Henceforth we shall assume that $\delta\leq\delta_0$.

[b0747]
After dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\sim(\log 1/\delta)^{-1}$ refinement, we may suppose there exists a number $\mu\geq 1$ so that $\#\tubes_Y(x)\in[\mu,2\mu)$ for every $x\in\bigcup_{T\in\tubes}Y(T)$; we still have that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$.

[b0748]
Apply Lemma \ref{grainsDecompBroad} to $(\tubes,Y)_\delta$ with $\eps_1$ in place of $\eps$ and $\beta$ as above; we can do this, provided we select $\eta>0$ sufficiently small depending on $\eps_1$ and $\beta$. Let $K_1, N$, $(\tubes_1,Y_1)_\delta$, and $E_1,\ldots,E_N$ be the output of that lemma. In particular, $(\tubes_1,Y_1)$ is broad with error $K_1 \delta^{-\eps_1}$. Note that by Item (a), we have
\begin{equation}\label{lowerBdOnR}
r \geq K_1^{-2}\delta^{2\eps_1}(\delta \#\tubes)^{-1}  \mu.
\end{equation}

[NEW a79cad37a994db185]
For each $i$ put $\tubes^{(i)}=\{T\in\tubes_1:Y_1(T)\cap E_i\ne\emptyset\}$. Keep the indices $I_1$ for which the local incidence mass is at least $\delta^{2\eps_1}\delta^2 r\,\#\tubes^{(i)}$. By the separated segments in Item (d) of Lemma \ref{grainsDecompBroad}, $\sum_i\#\tubes^{(i)}\lesssim r^{-1}\#\tubes$. Hence the discarded mass is $\lesssim\delta^{2\eps_1}\delta^2\#\tubes$, which is less than half the $Y_1$ mass when $\eta<\eps_1/2$ and $\delta_0$ is small. The restriction to a retained $E_i$ preserves the broadness bound at each of its points, since it retains all incidences there.

[b0751]
\medskip

[b0752]
\noindent {\bf Step 2}.
By \eqref{upperLowerBdVolumeEi} we have $|E_i|\leq K \delta \big(\operatorname{diam}(E_i)\big)^2$, and by Conclusion (b) of Lemma \ref{grainsDecompBroad}, $\diam(E_i)\leq 2r$. Let $B_i$ be a ball of radius $r$ that contains $E_i$. For each $T\in\tubes^{(i)}$ define $Y^{(i)}(T) = Y_1(T) \cap E_i \subset B_i$. If $\delta_0$ and $\eps_1$ are chosen sufficiently small depending on $\eps_2$ and $\beta$, then   by Step 1,  $(\tubes^{(i)},Y^{(i)})_\delta$ satisfies the hypotheses of Corollary~\ref{LemEiContainedInPlaneRescaled}. Applying this Corollary, we obtain a set $G_i$ comparable to a $\delta\times r\times r$ prism; a number $\mu_i$; a set $\tubes^{(i)\prime}\subset\tubes^{(i)}$; and a sub-shading $Y^{(i)\prime}(T)\subset Y^{(i)}(T),\ T\in\tubes^{(i)\prime}$, so that the following holds:
\begin{itemize}
	\item Each $T\in\tubes^{(i)\prime}$ intersects $G_i$ and exits $G_i$ through its long ends, in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
	\item
\[
\sum_{T\in \tubes^{(i)\prime}}|Y^{(i)\prime}(T)| \geq \kappa_2 \delta^{\eps_2}\sum_{T\in\tubes^{(i)}}|Y^{(i)}(T)|.
\]
\item
\[
\Big| \bigcup_{T\in \tubes^{(i)\prime}}Y^{(i)\prime}(T)\Big| \geq \kappa_2 \delta^{1+\eps_2}r^2\gtrsim \kappa_2\delta^{\eps_2}|G_i|.
\]
\item For each $x\in \bigcup_{T\in \tubes^{(i)\prime}}Y^{(i)\prime}(T)$ we have $\#\tubes^{(i)\prime}_{Y^{(i)\prime}}(x)\sim\mu_i.$
\end{itemize}

[NEW ad7d867a80249804e]
The local refinements retain $\gtrsim\delta^{\eps_2}$ of the mass on the retained indices. Their point sets are disjoint. Discard indices with $\mu_i<\delta^{3\eps_2}\mu$, whose total incidence mass is $O(\delta^{3\eps_2}\mu|\bigcup_T Y(T)|)$ and hence negligible for $\eps_1\ll\eps_2$. Keep a dyadic class $I_1'$ of the remaining $\mu_i\sim\mu'$ by incidence mass. Set $\mathcal G=\{G_i:i\in I_1'\}$, $Y(G_i)=\bigcup_T Y^{(i)\prime}(T)$, and $Y_2(T)=\bigcup_{i\in I_1'}Y^{(i)\prime}(T)$, taking absent shadings to be empty. The final mass is $\gtrapprox_\delta\delta^{\eps_1+\eps_2}$ of the starting mass. The lower multiplicity bound $\mu'\gtrsim\delta^{3\eps_2}\mu$ transfers the input cap bound to the output with error $O(\delta^{-\eta-3\eps_2})$.

[b0754]
Note that for each $G_i\in\mathcal{G}$, we have $Y(G_i)\subset G_i\cap E_i$, and thus the sets $\{Y(G)\colon G\in\mathcal{G}\}$ are disjoint. Furthermore, $|Y_1(G)|\geq\kappa_2\delta^{\eps_2}|G_i|$, and thus $(\mathcal{G},Y)_{\delta\times r\times r}$ is $\kappa_2\delta^{\eps_2}$ dense.

[NEW a4e3c1ca64f4f82dc]
The union of the tube shadings is the disjoint union of the selected $Y(G_i)$. If $Y_2(T)$ meets $Y(G_i)$, disjointness of the sets $E_i$ places that incidence in $Y^{(i)\prime}(T)$, so $T$ exits $G_i$ through its long ends. The diameter bound on $G_i$ and the $100r$ separation imply that only the segment of $T$ containing this incidence can meet $G_i$. That segment has the unique label $E_i$, and its retained shading is contained in $Y^{(i)\prime}(T)$. Thus $Y_2(T)\cap G_i\subset Y(G_i)$.

[b0756]
We conclude that $(\mathcal{G}, Y)_{\delta\times r\times r}$ is a robustly $\kappa_2\delta^{\eps_2}$-dense two-scale grains decomposition of $(\tubes_1,Y_2)_\delta$ wrt the single 1-tube $\{T_1\}$. Finally, the desired bound on $r$ is given by \eqref{lowerBdOnR}.
\end{proof}


### `PropALLbPropGen` (Proposition 5.2) after this entry, in full

[b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

[NEW a1e45957ac4ae9ddf]
By Proposition \ref{PropALLbPropGen}'s hypotheses, $W$ is an $a\times b\times2$ prism with $a,b\leq1$, so $\diam W\leq\sqrt6<10$.

[b0241]
We begin by refining the shading $(\tubes,Y)_\delta$ to find a subset $(\tubes_1,Y_1)_\delta$ that has at least average density on balls of radius $a$; this is the analogue of \eqref{densityRho}. By Lemma \ref{frostmanSlabTransitiveUnderCovers}, we have that for each $W\in\mathcal{W}$, $\FS(\tubes^W)\lessapprox_\delta \lessapprox_{\delta} \FS(\tubes^{T_{\rho}})  \cdot \FS(\tubes_\rho^W) \lessapprox_{\delta} \delta^{-\eta}\ell'$. Thus the analogue of \eqref{firstEstimateRescaledTubes} is
\begin{equation}
\Big| \bigcup_{T^W \in \tubes_1^W}Y_1^W(T^W)\Big| \gtrsim \big(\frac{\delta}{b}\big)^{\eps/2} \big(\frac{\delta}{a}\big)^\omega m^{-1}(\#\tubes^W)|T^W|
\Big(m^{-3/2}(\delta^{-\eta}\ell')(\#\tubes^W)|T^W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$, and this gives us the following analogue of \eqref{secondEstimateRescaledTubes}:
\begin{equation}\label{secondEstimateRescaledTubesAnalogue}
\lambda \gtrapprox_\delta \big( \frac{\delta}{b}\big)^{\eps/2} \delta^{O(\eta)} \big(\frac{\delta}{a}\big)^\omega m^{-1}(\#\tubes[W])|T|
\Big(m^{-3/2}\ell'(\#\tubes^W)|T^W|^{1/2}\Big)^{-\sigma}.
\end{equation}

[b0242]
The next step is to define a dense shading on $\mathcal{W}$; it is here that we use the fact that $\mathcal{W}$ factors $\tubes_\rho$ from below with respect to the Frostman Convex Wolff axioms with error $\leq \delta^{-\eta}$ --- this allows us to use the same argument as in Step 3 from the proof of Proposition \ref{aLLbProp} to show that the shading $\tilde{Y}_1(W)$ is $\delta^{O(\eta)}$ dense.

[b0243]
Finally, we have the following analogue of \eqref{firstEstimatePrismsW}:
\begin{equation}\label{firstEstimatePrismsWAnalogue}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|  \gtrsim a^{\eps/2} b^\omega \tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W})|W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $\tilde m = \CKT(\mathcal{W}_1)\leq\delta^{-\eta}$ (by hypothesis) and $\tilde\ell = \FS(\mathcal{W}_1)\lessapprox\delta^{-\eta}\ell$ (by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) ).

[b0244]
Combining \eqref{secondEstimateRescaledTubesAnalogue} and \eqref{firstEstimatePrismsWAnalogue} (using the same argument that was used to obtain \eqref{volumeBdTrappedInPrisms}), we conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim  \delta^{\eps+\omega } \big(\frac{b}{a}\big)^\omega m^{-1}(\#\tubes)|T| \Big(m^{-3/2}\ell \ell'(\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\]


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

[NEW a75573f57c663b017]
In each normalized $W$, take a maximal separated tube net from \eqref{densityOfTildeBNbhd}, enlarge it by a fixed factor, and assign each prism to a containing tube. Contract by a fixed factor and extend each contracted axis about its nearest point to the origin to a unit segment, giving tubes of radius comparable to $\tilde b$ in the unit ball. Each tube still contains its contracted assigned prisms and shading. Color conflicting extended tubes by packing the original net at angular and transverse spacing $\tilde b$ and longitudinal spacing one. One color retains a constant share by population. Keep a dyadic level of assigned populations in this parent, at subpower cost. Write $\tubes_W$ for these tubes, $h_W$ for the population of each up to a factor of two, and $n_W\sim h_W\#\tubes_W$ for their total assigned population. Shade the tubes by intersection with the original local shaded union. Equation \eqref{densityOfTildeBNbhd} gives density $\gtrsim a^{\eta_1}$.

[NEW a9c3b5077aee6519d]
Pulling back slab tests, whose capped widths are $O(|S|)$ when a unit tube is counted, and using assigned balance gives $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Similarly every convex test, pulled back from the normalization of $W$, counts disjoint assigned prisms, giving $\CKT(\tubes_W)\lesssim m |W||T|/(h_W|P|)$ for a coarse tube $T\in\tubes_W$. If $\tilde b\leq a^{\eps/5}$, the density and slab bounds meet the hypotheses of $\TcE(\sigma,\omega)$ with loss $\eps/2$ by taking $\eta_1$ sufficiently small. Its dimensionless factor $\CKT(\tubes_W)^{3\sigma/2-1}(\#\tubes_W)^{1-\sigma}|T|^{1-\sigma/2}$ is bounded above by a constant: use $\CKT(\tubes_W)\gtrsim\max(1,(\#\tubes_W)|T|)$ and $\#\tubes_W\lesssim |T|^{-2}$. Hence for $\tilde b>a^{\eps/5}$ one tube's shading gives the same lower bound with loss $a^{\eps/2+O(\eta_1)}$ and scale factor $b^\omega$.

[NEW a43ead7718e97ca65]
Undo both normalizations to form $\hat{\mathcal P}$ from the $\tubes_W$, with dimensions comparable to $a'\times b'\times1$ where $a'\gtrsim a$, $b'\gtrsim b$. For small $\tilde b$ an assigned prism forces transported axis length $\gtrsim1$; transverse projection and the determinant give the short widths. For bounded-below $\tilde b$, a ball gives comparability to $W$. For any such $\hat P$ from $W$ the two geometric bounds used in this parent are
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2.
\end{equation}
This follows from the contained population bound below. Testing a slab of volume $O(|W|^{1/2})$ containing $W$ also gives $n_W\lesssim\ell(\#\mathcal P)|W|^{1/2}$.

[NEW aff18988e049ca837]
Undo the normalization in the tube volume bound and substitute the convex estimate, using $3\sigma/2-1\leq0$. Since $|W||T|\sim|\hat P|$ and $\#\tubes_W\sim n_W/h_W$, the physical volume in $W$ is at least the following, up to subpower losses,
\[
a^{\eps/2+O(\eta_1)} b^\omega m^{3\sigma/2-1}|P|^{1-3\sigma/2}\,n_W
\left(\frac{|W|^{1/2}}{n_W}\,\frac{|\hat P|}{h_W^{1/2}}\right)^\sigma .
\]
The geometric bounds give $|P|/(D\ell\#\mathcal P)$ inside the parenthesis. Sum over the disjoint shaded unions from \eqref{disjointnessOfP1}; $\sum_W n_W\gtrapprox_a a^{\eta_1}\#\mathcal P$. Taking $\eta_1$ sufficiently small proves \eqref{desiredIneqForPropEiffF}.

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


### `grainsDecompBroad` (Lemma A.5) after this entry, in full

[b0716]
\begin{lem}\label{grainsDecompBroad}
Let $\eps,\beta>0$. Then there exists $K,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ (and exponent $\beta$). Suppose there is a number $\mu$ so that $\#\tubes_Y(x)\in[\mu,2\mu)$ for all $x\in\bigcup_{T\in\tubes}Y(T)$. Then there exists the following:
\begin{itemize}
	\item A $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A partition $E = E_1\sqcup \ldots E_N$ of $\bigcup_{\tubes}Y'(T)$.
\end{itemize}
These objects have the following properties:
\begin{itemize}
	\item[(a)]
	\begin{itemize}
		\item[(i)]
	\begin{equation}\label{boundOnN}
		1\leq N\leq K\delta^{-\eps} \big(\delta \mu^{-1}\ \#\tubes\big)^3.
	\end{equation}
	\item [(ii)] $r\geq K^{-1}\delta^{\eps}N^{-1/3}$.
\end{itemize}

	\item[(b)] Each set $E_i$ has diameter at most $2r$, and volume
	\begin{equation}\label{upperLowerBdVolumeEi}
		K^{-1} N^{-1} \delta^{\eps} \Big| \bigcup_{T\in\tubes}Y(T)\Big| \leq |E_i| \leq K \delta \big(\operatorname{diam}(E_i)\big)^2.
	\end{equation}
	\item[(c)]  $(\tubes',Y')_\delta$ is broad with error $K\delta^{-\eps}$ (and exponent $\beta$), and $\#\tubes'_{Y'}(x)\geq K^{-1}\delta^\eps\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
	\item[(d)] For each $T\in\tubes'$,  there exists a set $\{T^{(j)}\}$ of pairwise $100r$-separated tube segments $T^{(j)}\subset T$, each of length $r$. This set has the following properties:
	\begin{itemize}

	\item[(i)] Each segment $T^{(j)}$ intersects $Y'(T)$, and $Y'(T)\subset \bigsqcup T^{(j)}$.

	\item[(ii)] If $T^{(j)}$ is a tube-segment, then $T^{(j)}\cap Y'(T)$ intersects exactly one set $E_i$.
\end{itemize}

\end{itemize}
\end{lem}

[NEW aa41bedeb8c026d6a]
Put $U=\bigcup_T Y(T)$, $n=\#\tubes$ and $M=\sum_T|Y(T)|$, so $\mu|U|\leq M\leq 2\mu|U|$ and $M\gtrsim\delta^{2+\eta}n$. Choose an auxiliary exponent $0<p<1/10$ with $3(25+8/\beta)p<\eps$ and $8p<\beta$, and take $\eta\leq p$. Constants below may depend on $p,\beta$. For $\delta$ bounded below take $N=r=1$, $E_1=U$, and keep all original shadings, discarding empty-shaded tubes: the unit tube itself is its one segment, and the diameter and volume conclusions follow from $U\subset B(0,1)$ and the isodiametric bound. We work at sufficiently small $\delta$.

[NEW a79aea98ca81822b1]
Apply Proposition \ref{grainsDecompProp} with exponent $p$ to an open superset of $U$ in the unit ball having excess volume less than $(4K_p)^{-1}\delta^p|U|$, ignoring the boundary of the ball in the shadings. The pieces $E_G$ then cover a subset of $U$ of volume $\gtrsim\delta^p|U|$, each has volume $\lesssim\delta^{-p}|U|/H$, and each tube meets at most $K_p\delta^{-p}H^{1/3}$ pieces, where $H=\#\mathcal G$. Put $R=H^{-1/3}$ and $r=\max(100\delta,\delta^pR)$. Since every nonempty grain contains a ball of radius $100\delta$ and has diameter at most $K_pR$, we have $r\lesssim R$. Discard tube-piece incidences with volume $|Y(T)\cap E_G|<c\delta^{2+\eta+2p}R$; the tube-piece count bounds the total loss by $cK_p\delta^{2+\eta+p}n$, less than half the captured mass for small $c$.

[NEW afc1ee1fb49b5a531]
Partition space into cubes of side $r/100$. For each surviving tube-piece incidence keep its portion in the cube where it has largest volume. The tube meets only $O(1+R/r)$ cubes on a piece of diameter $O(R)$: its axis there runs through an interval of length $O(R)$ and the axis neighborhood has radius $\delta\leq r/100$. Each chosen portion thus has volume at least $c'\delta^{2+\eta+2p}r$, and this step retains a fraction $\gtrsim r/R\geq\delta^p$ up to a constant. For each tube and cube retain only the largest of these portions. At most $O(\delta^{-\eta-2p})$ compete, by disjointness of the pieces and the bound $O(\delta^2r)$ on the tube volume in the cube. In total this retains mass $\gtrsim\delta^{5p}M$. Color the cubes by coordinate residue classes so that cubes in one class are at distance greater than $200r$, and keep the class with greatest shaded mass. For each tube the remaining occupied cubes meet disjoint length-$r$ sub-tubes of that tube, separated by $100r$: the axial projections of points in a cube have length at most $\sqrt{3}r/100$, and the covering axial interval of length $r$ may be taken inside the original axis segment, using the sub-tube end caps at the endpoints. Each such cube carries just one grain label on that tube.

[NEW afda692d09a8e56ac]
Discard points at which the new multiplicity is less than $c''\delta^{5p}\mu$. This costs at most half the mass for small $c''$, and the remaining union has volume $\gtrsim\delta^{5p}|U|$. Partition that union by cube and original piece $E_G$. There are $O(Hr^{-3})=O(\delta^{-6})$ parts. Discard parts of volume below $\delta^{12}|U|$ and restrict to one dyadic range of part volumes retaining at least a reciprocal logarithmic fraction of the remaining measure. Label the nonempty parts $E_1,\ldots,E_N$ and keep all surviving incidences there. Their total volume is $\gtrsim\delta^{6p}|U|$, each has volume $\gtrsim\delta^{6p}|U|/N$, and the final mass is $\gtrsim\delta^{11p}M$. The pointwise multiplicity lower bound implies broadness with error $O(\delta^{-6p})$ by comparison with the input multiplicity. The cube and label choices give (d), after discarding empty segments.

[NEW a12a76d58b66253ca]
For the upper bound in (b), each part has diameter $D\leq 2r$ and lies within $100\delta$ of the zero set of a polynomial of degree at most $K_p$. The relevant zero-set points lie in a ball of radius $D+101\delta$ centered at any point of the part. Theorem \ref{WonkewThm} gives volume $O(\delta D^2)$ if $D\geq\delta$, and the isodiametric bound suffices if $D<\delta$. Also every part has volume $\lesssim\delta^{-p}|U|/H$, so $N\gtrsim\delta^{7p}H$ and $r\gtrsim\delta^{4p}N^{-1/3}$.

[NEW a0d3059b959944d73]
Each tube meets at most $O(r^{-1})$ parts in its surviving shading. Hence some part $E_i$ receives incidences from at most $O(n/(rN))$ tubes. At every point in that part the angular cap estimate, applied to the two antipodal caps of radius $\delta^{8p/\beta}$, guarantees $\gtrsim\delta^{10p}\mu^2$ ordered pairs at acute axis angle at least $\delta^{8p/\beta}$. Each such pair overlaps in volume $O(\delta^{3-8p/\beta})$. Integrating over $E_i$ and using $|U|\gtrsim\delta^{2+p}n/\mu$ yields
\[
\delta^{17p+2}\mu n/N\lesssim \delta^{3-8p/\beta}(n/(rN))^2.
\]
With the lower bound on $r$, this implies $N^{1/3}\lesssim\delta^{1-(25+8/\beta)p}n/\mu$. The choice of $p$ gives all the desired exponents, after increasing $K$ and taking $\delta$ sufficiently small for the mass refinement.


## Obligations

### O-proof:new:integrated-slab-containment

Is the proof of the new unit `new:integrated-slab-containment` (operation above) a complete and correct proof of its statement?

### O-proof:new:tube-slab-transitivity

Is the proof of the new unit `new:tube-slab-transitivity` (operation above) a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-proof:new:isolated-slab-selection

Is the proof of the new unit `new:isolated-slab-selection` (operation above) a complete and correct proof of its statement?

### O-proof:new:isolated-slab-factoring

Is the proof of the new unit `new:isolated-slab-factoring` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WiderGrainsSmallCKT

Is the proof of `WiderGrainsSmallCKT` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:PropALLbPropGen

Is the proof of `PropALLbPropGen` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecompBroad

Is the proof of `grainsDecompBroad` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:slabWolffFactoring@b0103

The kept passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a07e545d819694621 of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a07e545d819694621]
\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a nonempty finite collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.
Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ is a partitioning cover and factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $C_n\delta^{-\eps}$, where $C_n$ depends only on $n$ and $C_3=1$.
	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.
	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log(2+\#\mathcal{U}))^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate} If every input body has diameter at least $1/100$, each cover body may be chosen as the closed convex hull of its assigned members.

Kept passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-ref:ellipsoidLem@b0107

The kept passage below (block b0107 of `frame:4.3`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block ac8ca9745bed76c52 of `new:integrated-slab-containment`. Does the passage still hold, read with the new text in place of the old?

Old text of `ellipsoidLem`:

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

New text of `ellipsoidLem`:

[NEW ac8ca9745bed76c52]
\label{integratedSlabOverlap}
Let $H$ be a hyperplane in $\RR^n$, let $s>0$, and let $\mathcal V$ be a finite family of bounded convex bodies of positive volume with nonnegative weights $w_V$. Either take $a_V=|V\cap N_s(H)|/|V|$, or take coefficients $a_V\in[0,1]$ such that $a_V\geq t>0$ implies $V\subset N_{Cs/t}(H)$ for some fixed $C\geq1$. \label{ellipsoidLem} The overlap coefficients satisfy this containment with $C=C_n$. Suppose that $\sum_{V\subset N_u(H)}w_V\leq D u$ for every $u\geq s$, and write $M=\sum_V w_V$. If $M>0$, then
\[
\sum_{V\in\mathcal V}w_Va_V\lesssim_{n,C} Ds\big(1+\log_+(M/(Ds))\big),
\]
where $\log_+(x)=\max(0,\log x)$ for $x>0$. In the overlap case the implicit constant depends only on $n$. The sum is zero when $M=0$.

Kept passage:

[b0107]
Combining Lemma \ref{ellipsoidLem} with a Cordoba-style $L^2$ argument, we obtain the following.


### O-ref:findingSlabsLem@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ab43313bdd5dbda8c of `new:isolated-slab-selection`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ab43313bdd5dbda8c]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of closed convex bodies in $B(0,1)\subset\RR^n$, of volumes at least $v>0$, with shadings of density at least $\lambda>0$. Fix $A\geq10$ and write $L=1+\log(2+\#\mathcal U/v)$. There exist slabs $N_{s_i}(H_i)$, $0<s_i\leq1$, and disjoint nonempty groups $\mathcal U_i$ of members contained in their respective slabs, with refined shadings of density at least $\lambda/2$. The shadings from distinct groups have disjoint unions, and each retained body belongs to no other output slab enlarged to $N_{As_i}(H_i)$. The total retained volume is $\gtrsim_{n,A}\lambda L^{-2}\sum_U|U|$. Let $E_i$ have center the projection of $0$ onto $H_i$ and semiaxes $4s_i$ normal to $H_i$ and $4$ in the other directions. Then $E_i$ contains its group and $\FS(\mathcal U_i^{E_i})\lesssim_n s_i^{-1}$. In the normalization by $E_i$, the fraction of the group volume contributed by members contained in any infinite slab of half-width $u$ is $\lesssim_n u/s_i$.

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a07e545d819694621 of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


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


### O-ref:frostmanSlabTransitiveUnderCovers@b0241

The kept passage below (block b0241 of `PropALLbPropGen`) refers to `frostmanSlabTransitiveUnderCovers`. That label was defined by text this entry removes and is now defined by the new block ab34de0b6c743b4ad of `new:tube-slab-transitivity`. Does the passage still hold, read with the new text in place of the old?

Old text of `frostmanSlabTransitiveUnderCovers`:

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}

New text of `frostmanSlabTransitiveUnderCovers`:

[NEW ab34de0b6c743b4ad]
\label{frostmanSlabTransitiveUnderCovers}
Let $W$ be a convex body in $\RR^3$ of diameter at most $10$. Let $\mathcal U,\mathcal V$ be families of $\delta$-tubes and $\rho$-tubes in $W$, respectively, with $\mathcal U\prec\mathcal V$ and $\#\mathcal U[V]\leq K(\#\mathcal U)/(\#\mathcal V)$ for all $V$. Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal U^W)\lessapprox_\delta K\,\FS(\mathcal V^W)\sup_{V}\FS(\mathcal U^V).
\end{equation}

Kept passage:

[b0241]
We begin by refining the shading $(\tubes,Y)_\delta$ to find a subset $(\tubes_1,Y_1)_\delta$ that has at least average density on balls of radius $a$; this is the analogue of \eqref{densityRho}. By Lemma \ref{frostmanSlabTransitiveUnderCovers}, we have that for each $W\in\mathcal{W}$, $\FS(\tubes^W)\lessapprox_\delta \lessapprox_{\delta} \FS(\tubes^{T_{\rho}})  \cdot \FS(\tubes_\rho^W) \lessapprox_{\delta} \delta^{-\eta}\ell'$. Thus the analogue of \eqref{firstEstimateRescaledTubes} is
\begin{equation}
\Big| \bigcup_{T^W \in \tubes_1^W}Y_1^W(T^W)\Big| \gtrsim \big(\frac{\delta}{b}\big)^{\eps/2} \big(\frac{\delta}{a}\big)^\omega m^{-1}(\#\tubes^W)|T^W|
\Big(m^{-3/2}(\delta^{-\eta}\ell')(\#\tubes^W)|T^W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$, and this gives us the following analogue of \eqref{secondEstimateRescaledTubes}:
\begin{equation}\label{secondEstimateRescaledTubesAnalogue}
\lambda \gtrapprox_\delta \big( \frac{\delta}{b}\big)^{\eps/2} \delta^{O(\eta)} \big(\frac{\delta}{a}\big)^\omega m^{-1}(\#\tubes[W])|T|
\Big(m^{-3/2}\ell'(\#\tubes^W)|T^W|^{1/2}\Big)^{-\sigma}.
\end{equation}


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


### O-ref:slabWolffFactoring@b0188

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a07e545d819694621 of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block a43ead7718e97ca65 of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW a43ead7718e97ca65]
Undo both normalizations to form $\hat{\mathcal P}$ from the $\tubes_W$, with dimensions comparable to $a'\times b'\times1$ where $a'\gtrsim a$, $b'\gtrsim b$. For small $\tilde b$ an assigned prism forces transported axis length $\gtrsim1$; transverse projection and the determinant give the short widths. For bounded-below $\tilde b$, a ball gives comparability to $W$. For any such $\hat P$ from $W$ the two geometric bounds used in this parent are
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2.
\end{equation}
This follows from the contained population bound below. Testing a slab of volume $O(|W|^{1/2})$ containing $W$ also gives $n_W\lesssim\ell(\#\mathcal P)|W|^{1/2}$.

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


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a07e545d819694621 of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:slabWolffFactoring@b0375

The kept passage below (block b0375 of `bigVolOrFactorFrostmanSlabLem`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a07e545d819694621 of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block aa42dd36ee959e2a9 of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}

New text of `boundSvsT`:

[NEW aa42dd36ee959e2a9]
Otherwise $st\lesssim\delta^{\eps/2}\rho^2$. By (iii), at every point of the refined shading in $R$ its tubes lie in one factor, hence in one direction cap of radius $O(t)$. The original broadness bound in the normalization of $R$ bounds their number by $O(\delta^{-\eta}(t/\rho)^{\boldsymbol{\beta}})$ times the original count at that point. A fixed directional multiplicity is harmless, since essentially distinct parallel tubes through one point have bounded count. Integration and (i) give $(t/\rho)^{\boldsymbol{\beta}}\gtrapprox_\delta \delta^{\eps_1+\eta}$, so for $\eta<\eps_1$ we have $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol{\beta}}\rho$. Thus \begin{equation}\label{boundSvsT} s/t\lessapprox_\delta\delta^{\eps/2-4\eps_1/\boldsymbol{\beta}}\leq\delta^{\eps/400}.\end{equation}

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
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


### O-ref:slabWolffFactoring@b0541

The kept passage below (block b0541 of `WiderGrainsSmallCKT`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a07e545d819694621 of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}


### O-ref:tauPrimeSize@b0545

The kept passage below (block b0545 of `WiderGrainsSmallCKT`) refers to `tauPrimeSize`. That label was defined by text this entry removes and is now defined by the new block a10fdb79971aeda14 of `WiderGrainsSmallCKT`. Does the passage still hold, read with the new text in place of the old?

Old text of `tauPrimeSize`:

[REMOVED b0542]
After pigeonholing, we may suppose that the sets in $\mathcal{V}_{T_\tau}$ have the same dimensions, and furthermore these dimensions are common across all $T_\tau\in\tubes_\tau$. Denote these dimensions $\theta\times\tau'\times 1$. Since $V\subset T_\tau$, we must have $\tau'\leq\tau$. We claim that this inequality is almost tight, in the sense that
\begin{equation}\label{tauPrimeSize}
\delta^{\eps_2/\boldsymbol{\beta}}\tau\lessapprox_\delta \tau' \leq\tau.
\end{equation}
To verify this claim, note that $(\tilde \tubes,\tilde Y)_\rho$ is broad with error $\lessapprox_\delta 1$ relative to the cover $\tubes_\tau$. Since  $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tilde\tubes[T_\tau], \tilde Y)_\rho$, by pigeonholing there is at least one point $x$ for which the tubes in $\tilde\tubes'_{Y'}(x)$ point in directions that are broad with error $\lessapprox_\delta \delta^{-\eps_2}$ inside a cap of radius $\tau$. This means that there are at least two tubes from this set that make an angle $\gtrapprox_\delta \delta^{\eps_2/\boldsymbol{\beta}}\tau$. On the other hand, by \eqref{disjointSetsV} we have that the pair of tubes described above must be contained in a common $\theta\times\tau'\times 1$ prism. This establishes \eqref{tauPrimeSize}.

New text of `tauPrimeSize`:

[NEW a10fdb79971aeda14]
Dyadically select common dimensions $\theta\times\tau'\times1$ of the factors by shaded mass at subpower cost. We have $\tau'\leq\tau$ by containment. At each point in a $\tau$ parent the refined incidences belong to a single factor by \eqref{disjointSetsV}, so their directions lie in a radius-$O(\tau')$ cap. Relative broadness before the factoring bounds the refined count by $\lessapprox_\delta(\tau'/\tau)^{\boldsymbol\beta}$ times the original count, since essentially distinct parallel tubes have bounded multiplicity at a point. Integration over the parents and the retained mass give
\begin{equation}\label{tauPrimeSize}
\delta^{\eps_2/\boldsymbol\beta}\tau\lessapprox_\delta\tau'\leq\tau.
\end{equation}

Kept passage:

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


### O-ref:tauPrimeSize@b0549

The kept passage below (block b0549 of `WiderGrainsSmallCKT`) refers to `tauPrimeSize`. That label was defined by text this entry removes and is now defined by the new block a10fdb79971aeda14 of `WiderGrainsSmallCKT`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tauPrimeSize`: printed under the first obligation for this label.)

Kept passage:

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

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

`grainsDecompBroad` is defined in block b0716 of `grainsDecompBroad` (Lemma A.5), statement:

[b0716]
\begin{lem}\label{grainsDecompBroad}
Let $\eps,\beta>0$. Then there exists $K,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ (and exponent $\beta$). Suppose there is a number $\mu$ so that $\#\tubes_Y(x)\in[\mu,2\mu)$ for all $x\in\bigcup_{T\in\tubes}Y(T)$. Then there exists the following:
\begin{itemize}
	\item A $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A partition $E = E_1\sqcup \ldots E_N$ of $\bigcup_{\tubes}Y'(T)$.
\end{itemize}
These objects have the following properties:
\begin{itemize}
	\item[(a)]
	\begin{itemize}
		\item[(i)]
	\begin{equation}\label{boundOnN}
		1\leq N\leq K\delta^{-\eps} \big(\delta \mu^{-1}\ \#\tubes\big)^3.
	\end{equation}
	\item [(ii)] $r\geq K^{-1}\delta^{\eps}N^{-1/3}$.
\end{itemize}

	\item[(b)] Each set $E_i$ has diameter at most $2r$, and volume
	\begin{equation}\label{upperLowerBdVolumeEi}
		K^{-1} N^{-1} \delta^{\eps} \Big| \bigcup_{T\in\tubes}Y(T)\Big| \leq |E_i| \leq K \delta \big(\operatorname{diam}(E_i)\big)^2.
	\end{equation}
	\item[(c)]  $(\tubes',Y')_\delta$ is broad with error $K\delta^{-\eps}$ (and exponent $\beta$), and $\#\tubes'_{Y'}(x)\geq K^{-1}\delta^\eps\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
	\item[(d)] For each $T\in\tubes'$,  there exists a set $\{T^{(j)}\}$ of pairwise $100r$-separated tube segments $T^{(j)}\subset T$, each of length $r$. This set has the following properties:
	\begin{itemize}

	\item[(i)] Each segment $T^{(j)}$ intersects $Y'(T)$, and $Y'(T)\subset \bigsqcup T^{(j)}$.

	\item[(ii)] If $T^{(j)}$ is a tube-segment, then $T^{(j)}\cap Y'(T)$ intersects exactly one set $E_i$.
\end{itemize}

\end{itemize}
\end{lem}

`grainsDecompProp` is defined in block b0713 of `grainsDecompProp` (Proposition A.4), statement:

[b0713]
\begin{prop}\label{grainsDecompProp}
Let $\eps>0$. Then there exists $K_\eps>0$ so that the following holds. Let $E\subset B(0,1)\subset\RR^3$ be open. Then there exists
\begin{itemize}
	\item A set $\mathcal{G}$ of semi-algebraic grains of thickness $100\delta$, each of which has diameter $\leq K_\eps (\#\mathcal{G})^{-1/3}$ and is defined by a polynomial of degree at most $K_\eps$.

	\item For each $G \in\mathcal{G}$, a set $E_G \subset E\cap G$. The sets $\{  E_G \colon G\in\mathcal{G}\}$ are disjoint.
\end{itemize}
Furthermore, we have
	\[
		\sum_{G\in\mathcal{G}}|E_G| \geq K_\eps^{-1} \delta^\eps |E|,
	\]
	and for each $G\in\mathcal{G}$ we have
	\[
		K_\eps^{-1} \delta^\eps\frac{|E|}{\#\mathcal{G}}\leq |E_G| \leq K_\eps \delta^{-\eps}\frac{|E|}{\#\mathcal{G}}.
	\]
Finally, for every $\delta$ tube $T$, we have
\begin{equation}\label{countNumberOfEGintersectT}
\#\{G\in\mathcal{G}\colon T\cap E_G\neq\emptyset\} \leq K_\eps \delta^{-\eps}(\#\mathcal{G})^{1/3}.
\end{equation}
\end{prop}

## Statements the kept paragraphs of the patched proofs cite

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`inflateTubesToSlabsLem`, block b0247 of `inflateTubesToSlabsLem` (Lemma 5.17):

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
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

`OnePrismWithTangentPlanes`, block b0166 of `OnePrismWithTangentPlanes` (Lemma 5.10):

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

`broadnessAcrossScales`, block b0362 of `broadnessAcrossScales` (Lemma 7.13):

[b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}

`LemEiContainedInPlaneRescaled`, block b0744 of `LemEiContainedInPlaneRescaled` (Corollary A.7):

[b0744]
\begin{cor}\label{LemEiContainedInPlaneRescaled}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds. Let $0<\delta<r\leq 1$ and let $B\subset \RR^3$ be a ball of radius $r$.  Let $(\tubes,Y)_\delta$ be broad with error $\delta^{-\eta}$  (and exponent $\beta$). Suppose that $Y(T)\subset B$ for each $T\in\tubes$, and $\sum_{T\in\tubes}|Y(T)|\geq\delta^\eta \delta^2 r(\#\tubes)$. Suppose furthermore that the tubes in $\tubes$ are contained in a 1 tube $T_1$, and that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq r^2 \delta^{1-\eta}.
\]
Then there is a set $\tubes'\subset\tubes$; a number $\mu$; a shading $Y'(T)\subset Y(T)$, $T\in\tubes'$; a prism $P$ of dimensions comparable to $\delta\times r\times r$ so that each $T\in\tubes'$ satisfies $T\cap P\neq\emptyset$, and $T$ exists $P$ through its long sides, in the sense of Remark \ref{remarkLongEndsExitSquareGrain}. Furthermore, we have
\begin{itemize}
	\item[(a)] $\#\tubes'_{Y'}(x)\sim\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
\item[(b)]
\begin{equation}\label{mostMassInPlaneInsideGrain}
\sum_{T\in\tubes'}|Y'(T)|\geq \kappa \delta^\eps\sum_{T\in\tubes}|Y(T)|.
\end{equation}
\item[(c)]
\begin{equation}\label{planeMostlyFullInsideGrain}
\Big|\bigcup_{T\in\tubes'}Y'(T)\Big|\geq \kappa \delta^{1+\eps}r^2.
\end{equation}
\end{itemize}
\end{cor}

`aLLbProp`, block b0138 of `aLLbProp` (Proposition 5.1):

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
