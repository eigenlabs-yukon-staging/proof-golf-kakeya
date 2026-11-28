# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Integrated slab overlap and direct projection estimates
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 2e956d6d3227d80c95d255767c8b38a15dd90acc09c8fd61e106af917e1a72c5 (depth 2), 4528 lines, 84 pages
- resulting state: b15661869e4277d8149519878d43cfd11d2b5a2782e24dfa654253e0cff0ab7a (depth 3), 4471 lines, 83 pages
- cut: 57 lines (an entry must cut at least 54, one page)
- obligations: 10

## Operations

### Operation 1: add `new:integrated-slab-overlap` (Lemma N3.1)

Submitter's reason (a hint, never evidence): Integrate one weighted overlap tail; the same estimate serves both slab transitivity and the Córdoba bound.

New lemma, label `integratedSlabOverlap`, printed as Lemma N3.1.

[NEW a231975c914a57d76]
\label{integratedSlabOverlap}
Let $H$ be a hyperplane in $\RR^n$, let $s>0$, and let $\mathcal V$ be a finite family of bounded convex bodies of positive volume with nonnegative weights $w_V$ and coefficients $a_V\in[0,1]$. Assume $a_V\geq t>0$ implies $V\subset N_{C s/t}(H)$ for some fixed $C\geq1$. Suppose that $\sum_{V\subset N_u(H)}w_V\leq D u$ for every $u\geq s$, for some $D\geq0$, and write $M=\sum_V w_V$. Then
\[
\sum_{V\in\mathcal V}w_Va_V\lesssim_C Ds\big(1+\log_+(M/(Ds))\big),
\]
where $\log_+(x)=\max(0,\log x)$ for $x>0$. The sum is zero when $M=0$.

[NEW abf9af93e9916c016]
For $0<t\leq1$ the total weight of the members with $a_V\geq t$ is at most $\min(M,CDs/t)$. The weighted sum in the claim is the integral of this weight over $0<t<1$. Split the integral at $\min(1,Ds/M)$ when $M>0$ and $D>0$. This proves the bound, and $D=0$ forces $M=0$ since the family is finite and bounded.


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


### Operation 3: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Use direct section and projection bounds on the true tube-box intersection for all three width regimes and obtain cancellation with the volume of the enlarged test box.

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


### Operation 4: patch `broadnessAcrossScales` (Lemma 7.13)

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


### Operation 5: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Use the integrated overlap lemma and a log loss valid through the unit endpoint.

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 6: add `new:cordoba-slab-overlap` (Lemma N3.2)

Submitter's reason (a hint, never evidence): Reuse the overlap integral and bound all slabs meeting one fixed slab by a single bounded Katz--Tao test, including arbitrarily small positive intersections.

New lemma, label `cordobaLem`, printed as Lemma N3.2.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW a956e106b0ffaf5ed]
Fix $S$ and enclose it in an infinite slab $I=N_{C\delta}(H)$ with $C$ fixed by comparability. Restrict to the slabs $V$ meeting $S$, all lying in a fixed ball of radius $O_n(1)$ centered at a point of $S$. Assign weights $w_V=|V|$. The Katz--Tao condition on that ball gives total weight $\lesssim_n m$, and on its intersection with $N_u(H)$ gives weight $\lesssim_n mu$ for the slabs contained in $N_u(H)$. By Lemma \ref{ellipsoidLem}, the coefficients $a_V=|V\cap I|/|V|$ meet the containment hypothesis of Lemma \ref{integratedSlabOverlap}. It gives $\sum_V |S\cap V|\lesssim m|S|(1+|\log\delta|)$. Sum this bound over $S$ to control the squared $L^2$ norm of $\sum_S\chi_{Y(S)}$. Its $L^1$ norm is at least $\lambda\sum_S|S|$, so Cauchy--Schwarz on the support gives \eqref{cordobaEstimate}.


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


### `KTWSubMultiplicativeTubes` (Lemma 4.12) after this entry, in full

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

[NEW a6d7116e95bf5d199]
Write $m=\CKT(\tubes_\rho)$ and $k=\sup_{T_\rho}\CKT(\tubes^{T_\rho})$. Test on a bounded convex set containing a $\delta$-tube. By the enclosing John ellipsoid and its bounding box we can enlarge it to a box $Q$ of comparable volume and side lengths $a\leq b\leq c$, where $c\geq 1/\sqrt3$. Bounded tests suffice by intersecting an arbitrary set with balls of increasing radius.

[NEW ae6a258071a09b4a2]
If $T_\rho$ contains a $\delta$-tube with unit axis $I\subset Q$, its own unit axis $J$ lies in $N_{3\rho}(I)$. Indeed the endpoints of $I$ are within $\rho$ of points of $J$ whose mutual distance is at least $1-2\rho$. The segment between those points lies within $\rho$ of $I$ by convexity, and the two unused ends of $J$ have total length at most $2\rho$. Thus $T_\rho$ lies in $N_{4\rho}(Q)$, and the Katz--Tao bound on the covering family counts at most $\lesssim m(a+\rho)(b+\rho)c/\rho^2$ such parents.

[NEW a4b91af3aecf08941]
Every parent has $|T_\rho\cap Q|\lesssim \min(a,\rho)\min(b,\rho)$. When $b\leq\rho$ this follows by integration over the two shorter coordinates of $Q$, since $T_\rho$ has bounded diameter. When $a\leq\rho<b$, slice along the shortest coordinate: the projection of $T_\rho$ onto the other two coordinates has area $O(\rho)$ because it is the $\rho$-neighborhood of a segment of length at most one. When $a>\rho$ use $|T_\rho|\lesssim\rho^2$. The Katz--Tao axiom inside a parent is affine invariant, so its contribution to the tube count is at most $k|T_\rho\cap Q|/|T|$. Multiplying by the parent count gives $\lesssim kmabc/|T|$, since $(u+\rho)\min(u,\rho)\leq 2u\rho$. Every tube in $Q$ is counted at least once, proving \eqref{CKTTubesBd}.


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


## Obligations

### O-proof:new:integrated-slab-overlap

Is the proof of the new unit `new:integrated-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-patch:frostmanSlabTransitiveUnderCovers

Is the proof of `frostmanSlabTransitiveUnderCovers` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:broadnessAcrossScales

Is the proof of `broadnessAcrossScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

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


## Text the new blocks refer to

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}
