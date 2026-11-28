# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Slab factoring and tube packing by convolution
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 2e956d6d3227d80c95d255767c8b38a15dd90acc09c8fd61e106af917e1a72c5 (depth 2), 4528 lines, 84 pages
- resulting state: 0290d795f9862a79a6a137e2e39e8fb6b936bd8c2639ac2da4ea89c798bfa211 (depth 3), 4428 lines, 82 pages
- cut: 100 lines (an entry must cut at least 54, one page)
- obligations: 20

## Operations

### Operation 1: add `new:integrated-slab-containment` (Lemma N3.1)

Submitter's reason (a hint, never evidence): Disjoint normal projections of homothetic images give the geometric input to integration for overlap coefficients. The other coefficient case preserves the width application.

New lemma, label `integratedSlabOverlap`, printed as Lemma N3.1.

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


### Operation 2: patch `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Direct overlap integration concentrates the transitivity proof on the one needed weighted average.

Removed by this operation (8 blocks):

[REMOVED b0124]
\begin{proof}
First, to simplify notation we may suppose wlog that $W = B(0,1)$; indeed, both the hypotheses and conclusion of Lemma \ref{frostmanSlabTransitiveUnderCovers} remain unchanged if we replace $W$ by $W^W$ (the latter is comparable to $B(0,1)$); replace $\mathcal{U}$ by $\mathcal{U}^W$; and replace $\mathcal{V}$ by $\mathcal{V}^W$. In particular, each set in $\mathcal{U}$ now has diameter $\geq 1/100$.

[REMOVED b0125]
Fix a truncated, thickened hyperplane $S=N_s(H)\cap B(0,1),$ with $\mathcal{U}[S]\neq\emptyset$ (so in particular $s\geq |U|/K_n$, where $K_n$ is a constant depending only on the dimension $n$). We may suppose that $s\leq 2,$ since otherwise we can replace $N_s(H)$ by a hyperplane of the form $N_2(H')$, which has the same intersection with $B(0,1)$.

[REMOVED b0126]
Since $\mathcal{U}\prec\mathcal{V}$, we have
\begin{equation}\label{boundCalUWS}
\mathcal{U}[S] = \bigcup_{V\in\mathcal{V}}\mathcal{U}[V \cap S]= \bigcup_{t\ \textrm{dyadic}}\bigcup_{\substack{V\in\mathcal{V} \\ |V\cap S|\sim t|V|}}\mathcal{U}[V \cap S],
\end{equation}
where the first union ranges over dyadic values of $t$ between $|U||B(0,1)|^{-1}$ and $1$ (this range is sufficient, since if $|V\cap S|< |U||B(0,1)|^{-1}|V| < |U|$, then $\mathcal{U}[V\cap S]=\emptyset$). Observe that there are $\lesssim \log(2+|U|^{-1})$ dyadic values of $t$ in this range.

[REMOVED b0127]
Since $\mathcal{U}[S]\neq\emptyset$ and each element of $\mathcal{U}$ has diameter $\geq 1/100$, we have $\diam(S\cap B(0,1))\geq 1/100$, and hence
\begin{equation}\label{linearGrowthInTheta}
|N_{s/t}(H)\cap B(0,1)|\sim s/t \sim t^{-1}|S|\quad\textrm{for all}\ t\in [s,1].
\end{equation}

[REMOVED b0128]
Next, let $V\in\mathcal{V}$ with $|V\cap S|\sim t|V|$. This means that $|(V\cap S)^V|\sim t$. We have

[REMOVED b0129]
\begin{equation}\label{numberOfUInsideVThetaIntersection}
\begin{split}
\#\mathcal{U}[V\cap S]
&=\#\{U\in\mathcal{U}\colon U\subset V\cap S\} \\
&=\#\{U\in\mathcal{U}[V]\colon U\subset V\cap S\} \\
&=\#\{U^V\in\mathcal{U}^V\colon U^V \subset (V\cap S)^V\} \\
& \leq \FS(\mathcal{U}^V)|(V\cap S)^V| (\#\mathcal{U}[V])\\
& \lesssim t  \Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(K \frac{\#\mathcal{U}}{\#\mathcal{V}}\Big).
\end{split}
\end{equation}

[REMOVED b0130]
On the other hand, by Lemma \ref{ellipsoidLem} we have
\begin{equation}\label{controlNumberVWithThetaIntersection}
\begin{split}
\#\{V\in\mathcal{V}\colon |V\cap S|\sim t|V|\} & \leq \#\{V\in\mathcal{V}\colon V\subset N_{K_n s/t}(H) \}\\
&\lesssim \FS(\mathcal{V})|B(0,1)\cap N_{K_n s/t}(H)|(\#\mathcal{V})\\
& \lesssim t^{-1}\FS(\mathcal{V})|S|(\#\mathcal{V}),
\end{split}
\end{equation}
where the final inequality used \eqref{linearGrowthInTheta}.

[REMOVED b0131]
Using \eqref{numberOfUInsideVThetaIntersection} and \eqref{controlNumberVWithThetaIntersection} to control the cardinality of the union \eqref{boundCalUWS}, we conclude that
\begin{equation*}
\begin{split}
\#\mathcal{U}[S] &\lesssim \sum_{t\ \textrm{dyadic}}\Big( t^{-1}\FS(\mathcal{V})|S|(\#\mathcal{V})\Big)\Big( t  \big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\big)\big(K \frac{\#\mathcal{U}}{\#\mathcal{V}}\big)\Big)\\
&\lesssim K_1 |S| (\#\mathcal{U}),\quad K_1 = \log(2+ |U|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V})\Big).
\qedhere
\end{split}
\end{equation*}
\end{proof}


### Operation 3: patch `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Multiply a bound on the total populations of eligible child groups by the maximal within-group proportion, avoiding the intermediate supremum and its separate small-scale count.

Removed by this operation (3 blocks):

[REMOVED b0363]
\begin{proof}
Let $\mathcal{V} = \bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$. By hypothesis, there is a number $M_1$ so that $M_1\leq \#\mathcal{V}_u\leq 2M_1$ for each set $\mathcal{V}_u$. Let $X=\sup_{u_0}\#\{ u\in\mathcal{U}\colon \angle(u,u_0)\leq\rho\}$, where the supremum is taken over all unit vectors $u_0\in S^{n-1}$. Since $\mathcal{U}$ is broad with error $K_1$ at scales $\geq \rho$, if we choose a unit vector $u_0$ achieving the above supremum, then
\[
X \leq \#\{u\in\mathcal{U}\colon \angle(u,u_0)\leq\rho\}\leq K_1 \rho^{\boldsymbol{\beta}}(\#\mathcal{U}),
\]
and thus $\#\mathcal{U}\geq K_1^{-1}\rho^{-\boldsymbol{\beta}}X$.

[REMOVED b0364]
First we consider the case where $r\in[\delta,\rho]$. For each unit vector $v_0$, there are at most $O(X)$ vectors $u\in\mathcal{U}$ for which $\{v\in\mathcal{V}_u\colon \angle(v,v_0)\leq r\}$ is non-empty. For each such $u$, we have
\begin{equation*}
\#\{v\in\mathcal{V}_u\colon \angle(v,v_0)\leq r\}
\lesssim K_2(r/\rho)^{\boldsymbol{\beta}}(2M_1)
\lesssim K_1K_2r^{\boldsymbol{\beta}}(\#\mathcal{U})X^{-1}M_1.
\end{equation*}
Thus the total contribution from all such $u$ is $\lesssim K_1K_2r^{\boldsymbol{\beta}}(\#\mathcal{V})$, as desired.

[REMOVED b0365]
Next we consider the case where $r\in[\rho,1]$. Then
\begin{equation*}
\#\{v\in\mathcal{V}\colon \angle(v,v_0)\leq r\}
\lesssim  2M_1(\#\{u\in\mathcal{U}\colon \angle(u,v_0)\leq 2r\})
\leq M_1 K_1 r^{\boldsymbol{\beta}}(\#\mathcal{U}) = K_1 r^{\boldsymbol{\beta}}(\#\mathcal{V}).\qedhere
\end{equation*}
\end{proof}


### Operation 4: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Use the integrated overlap lemma and a log loss valid through the unit endpoint.

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 5: add `new:cordoba-slab-overlap` (Lemma N3.2)

Submitter's reason (a hint, never evidence): Reuse the overlap integral and bound all slabs meeting one fixed slab by a single bounded Katz--Tao test, including arbitrarily small positive intersections.

New lemma, label `cordobaLem`, printed as Lemma N3.2.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ac51569274eb560ca]
Fix $S$ and enclose it in an infinite slab $I=N_{C\delta}(H)$ with $C$ fixed by comparability. Restrict to the slabs $V$ meeting $S$, all lying in a fixed ball of radius $O_n(1)$ centered at a point of $S$. Assign weights $w_V=|V|$. The Katz--Tao condition on that ball gives total weight $\lesssim_n m$, and on its intersection with $N_u(H)$ gives weight $\lesssim_n mu$ for the slabs contained in $N_u(H)$. Apply Lemma \ref{integratedSlabOverlap} with overlap coefficients to obtain $\sum_V |S\cap V|\lesssim m|S|(1+|\log\delta|)$. Sum this bound over $S$ to control the squared $L^2$ norm of $\sum_S\chi_{Y(S)}$. Its $L^1$ norm is at least $\lambda\sum_S|S|$, so Cauchy--Schwarz on the support gives \eqref{cordobaEstimate}.


### Operation 6: remove `ellipsoidLem` (Lemma 4.9)

Submitter's reason (a hint, never evidence): The geometric criterion for overlap coefficients is absorbed into the integrated estimate, and its remaining application uses that estimate directly.

Removed: the statement below and its 2 proof blocks (9 lines).

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}


### Operation 7: remove `findingSlabsLem` (Lemma 4.10)

Submitter's reason (a hint, never evidence): Introduce a local split with isolation against enlarged slabs and quantitative mass retention.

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


### Operation 8: add `new:isolated-slab-selection` (Lemma N3.3)

Submitter's reason (a hint, never evidence): Apply the integrated overlap bound once per split and use sampling on a common density class to obtain genuine isolation.

New lemma, label `findingSlabsLem`, printed as Lemma N3.3.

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

Submitter's reason (a hint, never evidence): Use affine ellipsoid descents and isolation to get the global partition; allow a dimensional normalization constant at bounded scales.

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


### Operation 10: add `new:isolated-slab-factoring` (Proposition N3.4)

Submitter's reason (a hint, never evidence): Compose the new local splits along a bounded-depth tree, using the enlarged-slab isolation to protect the partition across branches.

New proposition, label `slabWolffFactoring`, printed as Proposition N3.4.

[NEW a7bcf467c1a14c7bc]
\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a nonempty finite collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.
Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $C_n\delta^{-\eps}$, where $C_n$ depends only on $n$ and $C_3=1$.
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

Submitter's reason (a hint, never evidence): The convolution of two convex indicators gives an intersection-volume bound that cancels the entire global enlargement volume, eliminating the John box and the separate width regimes.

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


### `frostmanSlabTransitiveUnderCovers` (Lemma 4.11) after this entry, in full

[b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}

[NEW af807caf1e3a580df]
Apply $\phi_W$ and write the resulting families as $\mathcal U,\mathcal V$ within the unit ball. The local constants inside each $V$ change at most by an absolute dimensional factor: normalizing an affine image of a convex body by its outer ellipsoid agrees with the original normalization up to an orthogonal transformation. Set $F=\sup_V\FS(\mathcal U^V)$ and $G=\FS(\mathcal V)$.

[NEW a923f2c80c2afbf0c]
Let $I=N_s(H)$ and $S=I\cap B(0,1)$ contain a member of $\mathcal U$. We may take $s\leq 2$ by replacing the interval on the normal axis by its intersection with $[-1,1]$. Then $|S|\gtrsim_n s$. Indeed two points of $S$ at distance at least $1/200$ have a midpoint of norm at most $1-c$ for an absolute $c>0$. A ball of radius $c$ about that midpoint lies in $B(0,1)$, and at least a one-sided length $\min(s,c/2)$ of its normal coordinates lies in $I$, where its cross-sectional areas are bounded below by a dimensional constant. Also $s\gtrsim_n |U|$ since $S$ contains $U$.

[NEW a62d31bd3e92d3aa2]
For each $V$ that meets $I$, let $d_V$ be its width in the unit normal direction to $H$ and put $a_V=\min(1,s/d_V)$; set $a_V=0$ otherwise. In the normalization of $V$, the image strip has half-width $s/|L_V^{\mathsf T}e|$, where $e$ is the unit normal and $L_V$ is the linear part of $\phi_V^{-1}$. Since the normalized $V$ lies in the unit ball, $d_V\leq 2|L_V^{\mathsf T}e|$. The normalized strip intersected with the unit ball therefore has volume $\lesssim_n a_V$. The number of members of $\mathcal U$ contained in $V\cap I$ is thus $\lesssim_n F a_V K\#\mathcal U/\#\mathcal V$.

[NEW ab2b13784453ba61b]
If $a_V\geq t>0$, then $V$ meets $I$ and has width at most $s/t$, so $V\subset N_{2s/t}(H)$. The Frostman axiom for $\mathcal V$ bounds the number contained in $N_u(H)$ by $\lesssim_n Gu\#\mathcal V$. Apply Lemma \ref{integratedSlabOverlap} with all weights one to sum the coefficients. Since $G\geq |B(0,1)|^{-1}$ and $s\gtrsim_n|U|$, the resulting sum is $\lesssim_n Gs\#\mathcal V\log(2+|U|^{-1})$. Summing the local tube counts over $V$ covers every $U$ contained in $S$. Using $s\lesssim_n |S|$ proves \eqref{boundFSCalUW}.


### `broadnessAcrossScales` (Lemma 7.13) after this entry, in full

[b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}

[NEW a7c9e9cb8a78016ab]
Put $\mathcal V=\bigsqcup_u\mathcal V_u$. If a ball of angular radius $r\geq\delta$ centered at $v$ meets a child family, its center $u$ is within distance $r+\rho$ of $v$. By parent broadness and comparability of the child cardinalities, the total child population belonging to such centers is $\lesssim K_1\max(r,\rho)^{\boldsymbol\beta}\#\mathcal V$. Here the doubled radii are harmless by the triangle inequality and the broadness bound; if the radius exceeds one, the trivial cardinality bound suffices. Within each of those child families, the proportion in the ball is $\lesssim K_2\min(1,r/\rho)^{\boldsymbol\beta}$: use the child broadness for $r\leq\rho$, and the trivial bound otherwise. Multiplying gives the conclusion because $\max(r,\rho)\min(1,r/\rho)=r$.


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


## Obligations

### O-proof:new:integrated-slab-containment

Is the proof of the new unit `new:integrated-slab-containment` (operation above) a complete and correct proof of its statement?

### O-patch:frostmanSlabTransitiveUnderCovers

Is the proof of `frostmanSlabTransitiveUnderCovers` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:broadnessAcrossScales

Is the proof of `broadnessAcrossScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-proof:new:isolated-slab-selection

Is the proof of the new unit `new:isolated-slab-selection` (operation above) a complete and correct proof of its statement?

### O-proof:new:isolated-slab-factoring

Is the proof of the new unit `new:isolated-slab-factoring` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:slabWolffFactoring@b0103

The kept passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a7bcf467c1a14c7bc]
\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a nonempty finite collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.
Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $C_n\delta^{-\eps}$, where $C_n$ depends only on $n$ and $C_3=1$.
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

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:slabWolffFactoring@b0375

The kept passage below (block b0375 of `bigVolOrFactorFrostmanSlabLem`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.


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

The kept passage below (block b0541 of `WiderGrainsSmallCKT`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}


## Text the new blocks refer to

The new text refers to nothing outside its own unit.
