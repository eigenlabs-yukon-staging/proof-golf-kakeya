# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Shared prism density
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 5066ef6847d9617055fca225f3efee1e9832c52e52540d8b4525d8514ba99297 (depth 3), 3882 lines, 72 pages
- resulting state: c6c9772eae7cf3e2175d7d460805896075d73dd3bf17c2b7e11110d014c2a8ce (depth 4), 3726 lines, 69 pages
- cut: 156 lines (an entry must cut at least 54, one page)
- obligations: 39

## Operations

### Operation 1: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Share the volume estimate

Removed: the statement below and its 18 proof blocks (140 lines).

[REMOVED b0138]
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


### Operation 2: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Share the volume estimate

Removed: the statement below and its 5 proof blocks (48 lines).

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}


### Operation 3: add `new:prism-density-transfer` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Share the volume estimate

New lemma, label `prismDensityTransfer`, printed as Lemma N4.1.

[NEW ac7a41a43b15eaa97]
\label{prismDensityTransfer}
Assume $\cF(\sigma,\omega)$, with $0<\sigma\leq2/3$ and $\omega>0$. Given $\eps>0$ and fixed $C_0\geq1$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense. Suppose $\tubes_\rho$ covers $\tubes$ and $\mathcal W$ covers $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning, where $\delta\leq\rho\leq a\leq b\leq1$ and $\mathcal W$ consists of congruent $a\times b\times2$ prisms. Suppose $\CFC(\tubes_\rho^W)\leq K$ for each $W$. Put $\mathcal T_W=\bigcup_{R\in\tubes_\rho[W]}\tubes[R]$. Let $M_I,L_I$ be uniform upper bounds for $\CKT(\mathcal T_W^W),\FS(\mathcal T_W^W)$, and $M_O,L_O$ upper bounds for the corresponding constants of the coarse prisms contracted by $1/100$ about the origin. If $D(\mathcal W)\leq C_0 K^{C_0}$ and either $\mathcal W$ is essentially distinct or $M_O\leq C_0 K^{C_0}$, then, with $N=\#\tubes$ and $u=|T|$,
\[
\Big|\bigcup_TY(T)\Big|\gtrsim \delta^{\omega+\eps}(b/a)^\omega
(M_I M_O)^{3\sigma/2-1}(L_I L_O)^{-\sigma}Nu(N\sqrt{u})^{-\sigma}.
\]

[NEW a32160e827aa9ebf0]
Write $U=\bigcup_TY(T)$, $J=\#\mathcal W$ and $w=|W|$. For $\delta$ bounded below, a single original shading suffices, since the tube count is bounded and each axiomatic constant has an absolute lower bound. The two balance and multiplicity conditions give $\#\mathcal T_W$ comparable to $N/J$ within factors $K^{O(1)}$: the fine populations per intermediate tube and the intermediate populations per prism are each comparable, and duplications cost at most $K$ per level. Select a dyadic level $\lambda$ of $a$-ball densities in $U$ retaining a subpower fraction of shaded mass. Levels below $\delta^C$ are negligible for large fixed $C$, by tiling with cubes of diameter $a$ and using polynomial tube multiplicity. Denote the restricted shadings by $Y_1$. Discard prisms whose retained incidence mass is below $\delta^{4\eta}(\#\mathcal T_W)u$. Each fine tube contributes to at most $K^2$ prism families, so the discarded mass is $O(\delta^{2\eta}Nu)$. The remaining prisms have cardinality $\gtrapprox_\delta K^{-O(1)}J$.

[NEW ac30e27a066a25ae8]
In each remaining $W$, the local retained union has volume $O(\lambda w)$, by tiling $W$ with $a$-cubes and using an $a$-ball about a retained point in each occupied cube. Shade $W$ by its intersection with the $2a$-neighborhood of that union. Each shaded point sees density $\gtrsim\lambda$ of $U$ in a $3a$-ball. Integration bounds $|U|$ below by $\gtrsim\lambda$ times the coarse shaded union. If needed, color the coarse prisms by overlap greater than half their volume and keep a largest color. Each neighbor lies in a fixed dilation of the given prism, by the geometric containment in Lemma \ref{integratedSlabOverlap} applied to its three normalized coordinate strips. The degree is $O(M_O)$ by the convex test, so the retained size remains $\gtrapprox_\delta K^{-O(1)}J$.

[NEW a0930a49da58f1c90]
To verify coarse density, first shade each $R\in\tubes_\rho[W]$ by $R\cap N_\rho(\bigcup_{T\subset R}Y_1(T))$. A fine tube contributes at most $O(\rho u)$ in a $\rho$-cube. Thus the number of occupied cubes is at least a constant times the local incidence mass divided by $\rho u\#\tubes[R]$. Balls at occupied points give volume $\gtrsim\rho^3$ each inside $R$ with bounded overlap. Balance and the retained mass give average density $K^{-O(1)}$ on the intermediate family.

[NEW ab1cf17e022604d89]
Thicken to the multiset $S_R=W\cap N_{2a}(R)$, shaded by intersection with the $a$-neighborhood of the intermediate shading. These bodies have volume $\sim a^2$ by balls spaced along $R$ inside $W$. Each $a$-cube with intermediate shading contributes $\gtrsim a^3$ in the thickened shading, and its intermediate volume is $O(a|R|)$, so the multiset is $K^{-O(1)}$ dense. In normalized prism coordinates $S_R$ has volume $\sim a/b$ and lies in a bounded slab of width $O(a/b)$, using a normal in the two larger coordinate directions perpendicular to the normalized axis. Hence its John dimensions are comparable to $a/b\times1\times1$. A convex test on the multiset counts the corresponding intermediate tubes by containment, giving Katz--Tao constant $\lesssim K(\#\tubes_\rho[W])(a/b)$. Lemma \ref{cordobaLem} gives normalized shaded volume $\gtrapprox_\delta K^{-O(1)}$. Since $\rho+a\leq2a$, this supplies the coarse density.

[NEW af8d8221aa3cc04fb]
Put $e=\min(\eps,1)/4$ and $q=3\sigma/2-1\leq0$. With $n=\#\mathcal T_W$ and $v\sim u/w$, apply $\cF$ to the normalized fine family if $\delta/b\leq\delta^{e/10}$, with loss $e/2$ and $D\lesssim1$ by Situation 3 of Remark \ref{discussionOfDRemark}. Substitute $M_I,L_I$ by monotonicity to bound $\lambda$ below by $\gtrapprox_\delta\delta^e(\delta/a)^\omega M_I^qL_I^{-\sigma}n^{1-\sigma}v^{1-\sigma/2}$. For larger $\delta/b$, one shading suffices since $v\gtrsim\delta^{e/5}$ and the dimensionless factor is bounded by Remark \ref{rmk: RHSF} and monotonicity.

[NEW ab1fbadb34c222ef1]
All coarse prisms meet the original ball and are in a fixed enlargement, so their contracted copies lie in $B(0,1/2)$. A slab containing a contracted prism has volume comparable to its width capped at one; its inverse strip in the fine ball has at most a constant multiple of that volume. Restriction maintains the convex and $D$ upper bounds, and increases the slab bound by at most the ratio of the original and retained cardinalities. Apply $\cF$ to the contracted coarse family and its transported shadings with loss $e/2$ if $a\leq\delta^{e/10}$, including the bound on $D$. Otherwise one coarse shading suffices by the same remark and $w\gtrsim a^2$, with only $K^{O(1)}$ loss. Thus the coarse union is at least $\gtrapprox_\delta\delta^e b^\omega M_O^qL_O^{-\sigma}J^{1-\sigma}w^{1-\sigma/2}$. Multiply by the lower bound for $\lambda$ using the Fubini comparison, $nJ$ comparable to $N$ within $K^{O(1)}$, and $vw\sim u$. The losses fit $\delta^\eps$ for sufficiently small $\eta$.


### Operation 4: add `new:aspect-ratio-product` (Proposition N4.2)

Submitter's reason (a hint, never evidence): Share the volume estimate

New proposition, label `aLLbProp`, printed as Proposition N4.2.

[NEW a16b202ebd5fb1ee4]
\label{aLLbProp}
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
Suppose that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that $\mathcal W$ is essentially distinct, is a $\delta^{-\eta}$-almost partitioning cover, and satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

[NEW a7726862e09772dfa]
Put $K=\delta^{-\eta}$, $N=\#\tubes$, $J=\#\mathcal W$, $u=|T|$ and $w=|W|$. Use Lemma \ref{prismDensityTransfer} with $\rho=\delta$ and $\tubes_\rho=\tubes$, obtaining $\cF$ from Proposition \ref{EiffF}. Then $M_I\lesssim K^{O(1)}Nu/(Jw)$ and $L_I\leq K$ by local Frostman convex tests and balance. The outer $D$ requirement follows from Situation 2 of Remark \ref{discussionOfDRemark} in both cases. In (A), $M_O\leq K$, $L_O\lesssim K^{O(1)}\ell$: the balanced cover counts fine tubes inside the inverse strip of every coarse slab, whose intersection with the fine unit ball has volume $O(1)$ times that of the tested slab, and testing each prism gives $Nu/(Jw)\lesssim K^{O(1)}m$. In (B), $M_O\leq KJw$ and $L_O\leq K$ by the global Frostman convex test. Thus the products of the convex constants are bounded up to $K^{O(1)}$ by $m$ in (A) and by $Nu$ in (B). The lemma with loss $\eps/2$ gives both bounds, since $(Nu)^{3\sigma/2-1}Nu(N\sqrt u)^{-\sigma}=(\sqrt N\,u)^\sigma$ and the remaining losses are absorbed for small $\eta$.


### Operation 5: add `new:two-level-aspect-ratio` (Proposition N4.3)

Submitter's reason (a hint, never evidence): Share the volume estimate

New proposition, label `PropALLbPropGen`, printed as Proposition N4.3.

[NEW ab2ca4f12518d9c2a]
\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$-balanced and $\delta^{-\eta}$-almost partitioning cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$-balanced and $\delta^{-\eta}$-almost partitioning cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.
Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.

[NEW ae3cf7670f72564e9]
Put $K=\delta^{-\eta}$. For each $W$, the local intermediate cover has balanced fine populations relative to its fine union by the almost-partitioning conditions. Lemma \ref{frostmanSlabTransitiveUnderCovers} gives $L_I\lessapprox_\delta K^{O(1)}\ell'$, since $\FS(\tubes_\rho^W)\leq K$ and the normalized fine tubes have diameter bounded below. Affine invariance and restriction give $M_I\leq m$. The outer hypotheses give $M_O\leq K$ and $D\lesssim K$ by Situation 2 of Remark \ref{discussionOfDRemark}, and $L_O\lesssim K^{O(1)}\ell$ by counting the fine incidences in the inverse strips of coarse slab tests through both covers, using their balance and multiplicity bounds. Use Lemma \ref{prismDensityTransfer} with loss $\eps/2$ and the $\cF$ supplied by Proposition \ref{EiffF}.


### Operation 6: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Use transverse overlaps

Removed: the statement below and its 9 proof blocks (82 lines).

[REMOVED b0166]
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


### Operation 7: remove `prismsWithTangentPlanes` (Corollary 5.13)

Submitter's reason (a hint, never evidence): Use transverse overlaps

Removed: the statement below and its 0 proof blocks (8 lines).

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}


### Operation 8: add `new:weighted-transverse-prisms` (Lemma N4.4)

Submitter's reason (a hint, never evidence): Use transverse overlaps

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N4.4.

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

[NEW a99174d23a98ec81f]
Let $H=1+\max(0,\log(1/a))$, put $h=c_0\lambda b\theta/H$ for a small absolute $c_0$, and write $E_0=Y_0(P_0)$. The angle hypothesis gives $E_0\subset\bigcup_PY(P)$. If $h\leq Ca$ for a fixed large $C$, then $|E_0|\geq\lambda abc\gtrapprox_a\lambda^4 b\theta bc$, proving the result. Otherwise the angle supremum is at least $\theta/2$. Select a dyadic level $\theta_1$ of it retaining mass $\gtrsim |E_0|/H$ and set $r=h/\theta_1$. Then $a\leq r\leq \min(1,b/100)$ for small $c_0$. Discard the strips within $3r$ of the four tangential faces of the base prism. They have volume $O(ra(b+c))\lesssim c_0\lambda abc/H$, so the remaining base set has volume $\gtrsim\lambda abc/H$.

[NEW a1144e36e294f359f]
Tile the base set by cubes of side $r/100$. For each point $y$ in a cube choose an incident prism of angle comparable to $\theta_1$ and take its shading in $B(y,r)$. Regularity gives shaded volume $\gtrapprox_a\lambda ar^2$. These portions lie in $N_{b\theta}(P_0)$: the tangential coordinates stay inside the base faces, and the normal displacement is $O(a+r\theta_1)\leq b\theta$. For each occupied cube, normalize by scaling its normal coordinate by $h^{-1}$ and the two others by $r^{-1}$. In a bounded box the base anchors then have thickness $t=a/h$ and the incident pieces lie in slabs of thickness $O(t)$ with normal tangential projections bounded below. Indeed the scaled normal coefficients are $h$ times the original normal component and $r$ times the tangent components, of magnitude comparable to $\theta_1 r=h$. Each incident piece has normalized shading volume $\gtrapprox_a\lambda t$.

[NEW ad9acb7235af2a9a3]
For a cube with anchor mass $M$, keep one fixed small cap of the incident normals retaining a constant fraction of $M$. In the direction of the cap center's tangential projection, Fubini finds a line with normalized anchor length $\gtrsim M/(ar^2)$, because the transverse area of the base is $O(t)$. Pick $J\gtrsim M/(tr^2a)$ anchors spaced by $t$ on this line and index them in order. If slabs $i,j$ meet, a common point in the bounded box gives $t|i-j|\lesssim t+|v_i-v_j|$ by the two slab equations and the transverse projection bound, where $v_i,v_j$ are the normals. Thus for $|i-j|$ above a constant the overlap volume is $O(t/|i-j|)$ by projection onto the plane of the normals; for closer indices it is $O(t)$. The squared $L^2$ norm of the sum of shadings is $O(Jt\log(2J))$.

[NEW af6f2001abbbc72a7]
Cauchy--Schwarz gives normalized union size $\gtrapprox_a\lambda^2 Jt\gtrapprox_a\lambda^2 M/(ar^2)$, using $J=O(1/t)$ by taking a maximal separated set. Undo the scaling to get $\gtrapprox_a\lambda^2(h/a)M$. The physical neighborhoods for distinct cubes overlap only a bounded number of times. Summing over cubes gives $\gtrapprox_a\lambda^2(h/a)\lambda abc/H\gtrapprox_a\lambda^4 b\theta bc$, which is the claimed bound because $b\theta\geq a$ and $\theta\leq1$.


### Operation 9: add `new:transverse-prism-family` (Corollary N4.5)

Submitter's reason (a hint, never evidence): Use transverse overlaps

New corollary, label `prismsWithTangentPlanes`, printed as Corollary N4.5.

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

[NEW a59bf5e15ba28251f]
For each shaded point of $P_0$, one member of the pair attaining the angular diameter makes angle at least half that diameter with $P_0$. Thus Lemma \ref{OnePrismWithTangentPlanes} applies with $\theta=\max(a/b,\min(1,\theta_{\operatorname{min}}/3))$. Its neighborhood is contained in the one in the claim and has comparable volume.


### Operation 10: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Select angular caps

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


### Operation 11: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Select angular caps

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


### Operation 12: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): State cover hypotheses

Removed by this operation (1 blocks):

[REMOVED b0299]
Since $\mathcal{W}$ is a $\approx_\delta 1$ balanced cover of $\tubes$, and $\CFC(\tubes)\lessapprox_\delta\delta^{-\eta}$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), we have $\CFC(\mathcal{W})\lessapprox_\delta\delta^{-\eta}$; we will select $\eta>0$ sufficiently small so that $\CFC(\mathcal{W})\lesssim\delta^{-\zeta_3}$.


### Operation 13: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): State cover hypotheses

Removed by this operation (1 blocks):

[REMOVED b0606]
Our goal is to show that Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\alpha>0$ is chosen appropriately.


### Operation 14: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): Remove unused corollary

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


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a157879ccd70f4da1]
At each point keep one tube per repeated direction. This preserves constant mass: tubes in one direction through that point have transverse centers within $O(\delta)$ and longitudinal centers in an interval of length $O(1)$, and essential distinctness bounds their number by a constant after a fixed subdivision of those coordinates. Select a dyadic level of the resulting multiplicity, giving $(\tubes,Y_1)_\delta$ and multiplicity comparable to $\mu$ at every point, at logarithmic cost in mass. Fix a maximal $r/10$-separated angular net for each dyadic $r$ between $\delta$ and one, including the endpoints, and use the radius-$r$ caps about its centers. At each shaded point apply the following selection to the multiset of directions there. Among all net caps maximize its remaining count times $r^{-\boldsymbol\beta}$, retain the directions in that cap, and delete all remaining directions within $1000r$ of its center. Continue while at least half the directions remain. The deleted set is covered by a bounded number of radius-$r$ net caps, so the maximizing property retains a fixed fraction of its count. A fixed cover at radius one also shows each retained cap has count $\gtrsim r^{\boldsymbol\beta}\mu$.

[NEW ad9dd01967e4c6a4f]
For each selected cap, any test cap of radius $s\in[\delta,r]$ is covered by a bounded number of net caps at a radius comparable to $s$. Maximality at the selection step gives count $O((s/r)^{\boldsymbol\beta})$ times the retained count, proving broadness of its directions. All selections can use a fixed tie order on the finite net caps. Pigeonhole in incidence mass to a common radius $\rho$ and a common dyadic count level, then retain exactly $\nu$ directions per selected cap in that level, at constant cost. Within each point the selected caps of that radius were separated by the deletions. Color the global $\rho$-net by conflicts at distance $300\rho$ and retain the color of greatest incidence mass. The color has disjoint $100\rho$ neighborhoods and gives the required set $\mathcal B$.

[NEW adb4a281370196400]
At each surviving point at most $O(\rho^{-\boldsymbol\beta})$ caps remain, each with $\nu$ broad directions. Keep all these incidences as $Y_2$, a subpower refinement with the required cap-count upper bound.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### `tubeTricotProp` (Proposition 6.3) after this entry, in full

[b0259]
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

[b0290]
{\bf Step 1.}
We begin by regularizing the set $\tubes$. Let $\eta>0$ be a small quantity to be determined below, with $N=1/\eta$ an integer. Define $\delta_i = \delta^{i/N},\ i=1,\ldots, N$. By iterated pigeonholing and replacing $\tubes$ by a $|\log\delta|^{-N}$-refinement, we may suppose that for each $i=1,\ldots,N$ there exists a set $\tubes_{\delta_i}$ of $\delta_i$-tubes that is a balanced partitioning cover of $\tubes_{\delta_{i+1}}$. We will call numbers of the form $\delta_i$ ``admissible scales.'' In particular, for each admissible scale $\delta_i$, we have
\begin{equation}\label{cardTubesTDeltaI}
\#\tubes[T_{\delta_i}]\approx_\delta \frac{\#\tubes\phantom{_{\delta_i}}}{\#\tubes_{\delta_i}}\quad\textrm{for every}\ T_{\delta_i}\in\tubes_{\delta_i}.
\end{equation}

[b0291]
Next we apply  Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_{\delta_i}}$; the output of Proposition \ref{factoringConvexSetsProp} is a $\approx 1$ refinement of $\tubes^{T_{\delta_i}}$ (this induces a $\approx 1$ refinement of $\tubes$ and all sets $\tubes_{\delta_j}$ for $j>i$; observe that \eqref{cardTubesTDeltaI} remains true after this refinement; to simplify notation, we still use $\tubes_{\delta_i}$ and $\tubes$ to denote these refinement) and a set $\mathcal{W}$ of convex subsets of $\RR^3$.  If $|W|\geq\delta^{\zeta_1/2}$, then $\CFC(\tubes^{T_{\delta_i}})\leq\delta^{-\zeta_1/2}$. In this case, we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 1}. If $|W|<\delta^{\zeta_1/2}$, then we say we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 2}.

[b0292]
We now proceed as follows. For each $i=N-1,\ldots,1$, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 1, then we refine $\tubes_{\delta_i}$ to only consist of those $T_{\delta_i}$ for which $\tubes^{T_{\delta_i}}$ are of Type 1; observe that \eqref{cardTubesTDeltaI} remains true after this refinement. We say that $\tubes$ has passed stage $i$. On the other hand, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 2, then we say that $\tubes$ has failed stage $i$.

[b0293]
Suppose that $\tubes$ passes every stage $i = N-1,\ldots, 1$. Then by \eqref{cardTubesTDeltaI} we have that for each $i=1,\ldots,N$, the set $\tubes_{\delta_i}$ (this consists of those $\delta_i$-tubes that survived the refinements described above) is a $\approx_\delta 1$-balanced partitioning cover of $\tubes$. Furthermore, since $\tubes$ passed stage $i$, we have that for each $T_{\delta_i}\in\tubes_{\delta_i}$ we have that $\CFC(\tubes^{T_{\delta_i}})\lessapprox_\delta \delta^{-\zeta_1/2}.$ We conclude that $\tubes$ satisfies the Frostman Convex Wolff Axioms at every scale with error $O(\delta^{-\zeta_1})$, and hence Conclusion (A) of Proposition \ref{tubeTricotProp} holds.

[b0294]
\medskip

[b0295]
\noindent{\bf Step 2.}
Suppose that $\tubes$ fails some stage $i\geq 1$. After pigeonholing and replacing $\tubes_{\delta_i}$ and $\tubes$ by a $\approx_\delta 1$ refinement, we may suppose that there exists $\delta\leq a\leq b\leq 1$ so that for each $T_{\delta_i}\in\tubes_{\delta_i}$, the output of Proposition \ref{factoringConvexSetsProp} applied to $\tubes^{T_{\delta_i}}$ consists of a set $\mathcal{W}_{T_{\delta_i}}$ of $\frac{a}{\delta_i}\times \frac{b}{\delta_i}\times 1$ prisms that forms a $\approx_\delta 1$ balanced cover of $\tubes^{T_{\delta_i}}$, and factors $\tubes^{T_{\delta_i}}$ from above (resp.~below) with respect to the Katz-Tao Convex Wolff Axioms (resp.~Frostman Convex Wolff Axioms) with error $\lessapprox_\delta 1$.

[b0296]
Since the tubes in $\tubes_{\delta_i}$ are essentially distinct, we can further refine $\tubes_{\delta_i}$ by a $\sim 1$ factor so that every pair of distinct tubes  $T_{\delta_i},T_{\delta_i}'\in \tubes_{\delta_i}$ that intersect must satisfy $\angle\big(\dir(T_{\delta_i}),\ \dir(T_{\delta_i}')\big)\geq 100\delta_i$, so in particular we have
\begin{equation}\label{smallDiameterIntersectingRhoiTubes}
\operatorname{diam}(2T_{\delta_i}\cap 2T_{\delta_i}')\leq \frac{1}{2}.
\end{equation}

[b0297]
Define
\[
\mathcal{W}=\bigsqcup_{T_{\delta_i}\in\tubes_{\delta_i}}\phi_{T_{\delta_i}}^{-1}\big(\mathcal{W}_{T_{\delta_i}}\big).
\]
Then $\mathcal{W}$ is a collection of convex sets, each of which is comparable to a $a\times b\times 1$ prism. Recall that since $\tubes$ failed stage $i$, we have that the prisms in $\mathcal{W}$ are substantially smaller than the tubes in $\tubes_{\delta_i}$; specifically, we have
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim \delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

[b0298]
We claim that the convex sets in $\mathcal{W}$ are essentially distinct. To verify this claim, we argue as follows. Every pair of convex sets $W,W'$ from the same set $\mathcal{W}_{T_{\delta_i}}$ are essentially distinct. On the other hand, if $W\in \mathcal{W}_{T_{\delta_i}}$ and $W'\in \mathcal{W}_{T_{\delta_i}'}$ for distinct tubes $T_{\delta_i}$ and $T_{\delta_i}'$, then $\diam(W\cap W') \leq \diam(T_{\delta_i}\cap T_{\delta_i}')\leq \frac{1}{2}$ by \eqref{smallDiameterIntersectingRhoiTubes}, from which it follows that $W$ and $W'$ are essentially distinct.

[NEW a00fbc83640387330]
The local factors partition the retained fine tubes by Item (ii) of Proposition \ref{factoringConvexSetsProp}. Distinct coarse parents cannot share a fine tube by \eqref{smallDiameterIntersectingRhoiTubes}. Thus $\mathcal W$ is a balanced partitioning cover, and upward inheritance gives $\CFC(\mathcal W)\lessapprox_\delta\delta^{-\eta}$. The same argument with a subpower local covering multiplicity gives a subpower almost-partitioning cover whenever flat factors are selected inside the larger separated parents of Step 5.

[b0300]
\medskip

[b0301]
\noindent{\bf Step 3.} Suppose that the prisms in $\mathcal{W}$ are flat, in the sense that $a\leq\delta^{\zeta_2/100}b$. Our task is to show that $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.

[b0302]
Each $W\in\mathcal{W}$ came from some set $\mathcal{W}_{T_{\delta_i}}$. We claim that if $W'\in\mathcal{W}$ satisfies $W'\subset N_{b}(W)$, then we must have that $W'$ came from the same set $\mathcal{W}_{T_{\delta_i}}$, i.e.
\begin{equation}\label{allWPrimeComeFromSameTube}
\mathcal{W}[N_{b}(W)] = (\mathcal{W}[T_{\delta_i}] )[N_b(W)]=\phi_{T_{\delta_i}}^{-1}(\mathcal{W}_{T_{\delta_i}})[N_{b}(W)].
\end{equation}
To verify this claim, we argue by contradiction: suppose instead that $W'$ came from a distinct tube $T_{\delta_i}'$, then we would have  $W'\subset N_{b}(W) \cap T_{\delta_i}' \subset 2T_{\delta_i}\cap T_{\delta_i}',$ and in particular the latter set would have diameter $\geq 1$. But this is forbidden by \eqref{smallDiameterIntersectingRhoiTubes}.

[b0303]
\eqref{allWPrimeComeFromSameTube} implies that
\[
\CKT\big(\mathcal{W}[N_{b}(W)]\big) = \CKT\big( (\mathcal{W}[T_{\delta_i}])[N_{b}(W)] \big) \leq \CKT(\mathcal{W}_{T_{\rho_i}})\lessapprox_\delta 1.
\]
Thus $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.

[b0304]
\medskip

[b0305]
\noindent{\bf Step 4.}
Now we consider the case where the prisms in $\mathcal{W}$ are not flat, in the sense that $a> \delta^{\zeta_2/100}b$. Define $\tau$ to be the smallest admissible scale greater than or equal to $b$. Since at most $O( (b/a)^3)$ essentially distinct $a\times b\times 1$ prisms can fit inside a $b$-tube, and at most $O(\delta^{-4/N})=O(\delta^{-4\eta})$ essentially distinct $b$-tubes can fit inside a $\tau$-tube, we have that $\mathcal{W}[T_\tau]\lesssim \delta^{-4\eta}(b/a)^3\lesssim \delta^{-4\zeta_2/100}$ for every $\tau$-tube $T_{\tau}$ (for the last inequality we select $\eta\leq \zeta_2/400$). After pigeonholing $\tubes,\mathcal{W}$, and $\tubes_\tau$, we may suppose that $\tubes_\tau$ is a balanced partitioning cover of $\mathcal{W}$. We have
\begin{equation}\label{almostEqualCardBd}
1\leq \#\mathcal{W}[T_{\tau}]\lesssim\delta^{-4\zeta_2/100}\quad\textrm{for each}\ T_{\tau}\in\tubes_\tau.
\end{equation}
Since $\CFC(\tubes[W])\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, we conclude from \eqref{almostEqualCardBd} that $\CFC(\tubes[T_\tau])\lessapprox_\delta \delta^{-4\zeta_2/100}$ for each $T_\tau\in\tubes_\tau$; this gives us Conclusion (B.i).

[b0306]
At this point, we have correctly identified the scale $\tau$ from Conclusion (B) of Proposition \ref{tubeTricotProp}. What about the scale $\rho$? One candidate is $\delta_i$; by \eqref{WMuchSmallerThanTauDeltaI} we have $\tau\lesssim \delta^{\zeta_1/4-2\zeta_2/100}\delta_i\leq \delta^{\zeta_1/5}\delta_i$, as specified in Conclusion (B).

[b0307]
The scale $\delta_i$ satisfies some of the required properties of Conclusion (B). Recall that for each $T_{\delta_i}\in\tubes_{\delta_i}$, we have $\CKT(\mathcal{W}[T_{\delta_i}])\lessapprox_\delta 1$. Since $|T_\tau|=(b/a)|W|\leq \delta^{-\zeta_2/100}|W|$, by \eqref{almostEqualCardBd} we have
\begin{equation}\label{goodKatzTaoBoundTauInsideRhoI}
\CKT\big(\tubes_\tau[T_{\delta_i}]\big)\leq \delta^{-5\zeta_2/100}\quad\textrm{for each}\ T_{\delta_i}\in\tubes_{\delta_i}.
\end{equation}
This is half of Conclusion (B.ii). If $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{100\eta}(\delta_i/\tau)^2$ (in fact a weaker estimate $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{\zeta_2} (\delta_i/\tau)^2$ suffices), then after a refinement, $\tubes_{\delta_i}$ satisfies Conclusion (B.ii). Conclusion (B.iii) then follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), and we are done.

[b0308]
Suppose instead that $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}< \delta^{100\eta}(\delta_i/\tau)^2$. Let $\rho$ be the minimum of all admissible scales in $[\delta_i,1]$ for which
\begin{equation}\label{minimalCoverOfTubesByRho}
\frac{\#\tubes_\tau}{\#\tubes_\rho}\geq \delta^{100\eta}(\rho/\tau)^2.
\end{equation}
Such a choice of $\rho\in[\rho_i,1]$ must exist, since $\CFC(\tubes_{\tau})\lessapprox_\delta \delta^{-\eta},$ and hence $\#\tubes_{\tau}\gtrapprox_\delta\delta^\eta\tau^{-2},$ from which it follows that $\rho=1$ satisfies \eqref{minimalCoverOfTubesByRho} and hence $\rho=1$ is a valid candidate.

[b0309]
In particular, for this choice of $\rho$ we have
\begin{equation}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2 \leq \frac{\#\tubes_\tau}{\#\tubes_\rho} \leq \delta^{50\eta}(\rho/\tau)^2,
\end{equation}
since if the RHS of \eqref{minimalCoverOfTubesByRhoUpperLower} failed, then \eqref{minimalCoverOfTubesByRho} would hold for a smaller admissible scale, which would contradict the minimality of $\rho$.

[b0310]
Suppose for the moment that there exists a $\gtrapprox_{\delta} 1$-refinement of $\tubes_{\tau}$ (abusing notation, we will continue to call this set $\tubes_\tau$) such that
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC\big(\tubes_\tau^{T_{\rho}}\big)\leq \delta^{-\zeta_2/2}\quad\textrm{for at least half of the tubes}\ T_{\rho}\in\tubes_{\rho}.
\end{equation}
Then \eqref{minimalCoverOfTubesByRhoUpperLower} plus \eqref{goodFrostmanBoundTauInsideRho} implies that Conclusion (B.ii) holds, and Conclusion (B.iii) follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards). Thus if \eqref{goodFrostmanBoundTauInsideRho} is true, then Conclusion (B) of Proposition \ref{tubeTricotProp} holds, and we are done.

[b0311]
\medskip

[b0312]
\noindent{\bf Step 5.} We claim that either \eqref{goodFrostmanBoundTauInsideRho} holds (and we are done, as discussed in the previous step), or else Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[b0313]
We will verify this claim as follows. Suppose that \eqref{goodFrostmanBoundTauInsideRho} fails.
Applying Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_\rho}$ and then undoing the scaling $\phi_{T_\rho}$, we obtain a refinement of $\tubes[T_\rho]$ (abusing notation, we will continue to call this set $\tubes[T_\rho]$), and a set $\mathcal{U}_{T_\rho}$ of $s\times t\times 1$ prisms contained in $T_\rho$ (so in particular $t\leq\rho$) that factors $\tubes[T_\rho]$ from below with respect to the Frostman Convex Wolff axioms with error $\lessapprox_\delta 1$ and each $T\in \tubes[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$.

[b0314]
Pigeonhole and refine $\tubes_{\rho}$ to consist of those tubes $T_{\rho}$ for which  $\CFC\big(\tubes_\tau^{T_{\rho}}\big)>\delta^{-\zeta_2/2}$  (such a refinement exists because \eqref{goodFrostmanBoundTauInsideRho} fails) and the corresponding sets $\mathcal{U}_{T_{\rho}}$  are comparable to $s\times t\times 1$ prisms for a common pair of numbers $(s,t)$.  In particular, this implies
\begin{equation}\label{ULessapproxBd}
|U|\lessapprox_\delta \delta^{\zeta_2/2}|T_\rho|.
\end{equation}
(C.f.~\eqref{WMuchSmallerThanTauDeltaI} when $s\geq \tau$. When $s\leq \tau$, this is true because $\tau \lesssim \delta^{\zeta_1/5}\delta_i\leq \delta^{\zeta_1/5}\rho$).

[b0315]
Suppose for the moment that $s\geq \tau$.  Then $\CFC(\tubes_{\tau}^U)\lessapprox_{\delta} 1$ by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards).   By \eqref{minimalCoverOfTubesByRhoUpperLower} and our hypothesis that $\CFC(\tubes_{\tau}^{T_{\rho}}) > \delta^{-\zeta_2/2}$, we have
\begin{equation}\label{eq: CKTtubestauTrho}
	 \CKT(\tubes_{\tau}[T_{\rho}]) \geq \delta^{-\zeta_2/2+100\eta}.
\end{equation} We conclude that  by Item ii) of Proposition~\ref{factoringConvexSetsProp},
\[
\#(\tubes[T_\rho])[U]\gtrapprox_{\delta} \CKT(\tubes[T_\rho]) \Big(\frac{|U|}{|T|}\Big) \quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\]
Since $s\geq \tau$ and $\tau$ is an admissible scale, we have
\[
\CKT(\tubes[T_\rho]) \gtrapprox_{\delta} \frac{\#\tubes}{\#\tubes_\tau} \frac{|T|}{|T_\tau|} \CKT(\tubes_\tau[T_\rho]),
\]
and so
\begin{equation}\label{numberOfTTauInWPrime}
\#(\tubes_\tau[T_\rho])[U] \gtrapprox_\delta
\CKT\big(\tubes_\tau[T_{\rho}]\big)\Big(\frac{|U|}{|T_{\tau}|}\Big)
\geq \delta^{-\zeta_2/2+100\eta}\Big(\frac{|U|}{|T_{\tau}|}\Big)\quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\end{equation}

[b0316]
\noindent We will show that
\begin{equation}\label{sSmall}
s<\delta^{\zeta_2/100}t.
\end{equation}
To verify \eqref{sSmall}, suppose to the contrary that $s\geq\delta^{\zeta_2/100}t$; we will obtain a contradiction. If $s\geq\delta^{\zeta_2/100}t$ then  $t\leq \delta^{\zeta_2/4}\rho$.  By \eqref{numberOfTTauInWPrime} and the fact that each tube in $\tubes_{\tau}[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$, we have
\[
\# \mathcal{U}_{T_\rho}  \lessapprox_{\delta} \frac{ \#\tubes_{\tau}[T_{\rho}]}{\inf_{U\in \mathcal{U}_{T_\rho}}\#(\tubes_{\tau}[T_{\rho}])[U]}\lessapprox_\delta \delta^{\zeta_2/2-100\eta}  (\#\tubes_\tau[T_\rho])\frac{|T_{\tau}|}{|U|}\leq \delta^{\frac{48}{100}\zeta_2}(\#\tubes_\tau[T_\rho])\big(\frac{\tau}{t}\big)^2,
\]
and thus if $t'$ is the smallest admissible scale greater than or equal to $t$, then
\begin{equation}\label{lotsOfTauInsideTPrime}
\#\tubes_{t'} \leq \# \Big( \bigcup_{T_\rho\in\tubes_\rho}\mathcal{U}_{T_\rho}\Big) \lessapprox_\delta  \delta^{\frac{48}{100}\zeta_2}(\#\tubes_\tau)\big(\frac{\tau}{t}\big)^2\leq \delta^{\frac{47}{100}\zeta_2}(\#\tubes_\tau)\big(\frac{\tau}{t'}\big)^2.
\end{equation}
From \eqref{lotsOfTauInsideTPrime} we see that $t'\geq\delta_i$ --- if not, then there would exist a $t'$-tube $T_{t'}$ with $\#\tubes_\tau[T_{t'}]\gtrapprox_\delta \delta^{-\frac{47}{100}\zeta_2}\frac{|T_{t'}|}{|T_{\tau}|}$, and this $t'$-tube would be contained in some $\delta_i$-tube; but this violates \eqref{goodKatzTaoBoundTauInsideRhoI}.

[b0317]
Comparing \eqref{lotsOfTauInsideTPrime} and \eqref{minimalCoverOfTubesByRho}, we see that $t' \in [t, \delta^{\zeta_2/5}\rho] \subset [\delta_i, \delta^{\zeta_2/5}\rho]$ is an admissible scale that satisfies \eqref{minimalCoverOfTubesByRhoUpperLower}. But this contradicts the assumption that $\rho$ was the minimal such scale. We conclude that \eqref{sSmall} must hold.

[b0318]
When \eqref{sSmall} holds,  we are  in precisely the same situation as the beginning of Step 3:
The set of flat (recall \eqref{sSmall}) prisms $\mathcal{U} = \bigcup_{T_\rho\in\tubes_\rho}\mathcal{U}_{T_\rho}$ plays the role of $\mathcal{W}$, and the set of essentially distinct $\rho$-tubes $\tubes_\rho$ plays the role of $\tubes_{\delta_i}$. An identical argument with the same numerology (up to harmless $\delta^{\eta}$ factors) shows that Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[b0319]
Now suppose \eqref{sSmall} does not hold, so $\delta^{\zeta_2/100}t\leq s<\tau$.  If $s \geq \tau \delta^{\zeta_2/20}$, then together with $s\geq \delta^{\zeta_2/100}t$,
 \[
 \CKT(\tubes_\tau[T_\rho]) \leq \delta^{-\zeta_2/4} \CKT(\mathcal{U}_{T_\rho}) \lessapprox_{\delta} \delta^{-\zeta_2/4},
 \]
 which is a contradiction to \eqref{eq: CKTtubestauTrho}.  So we may assume $ s\leq \tau\delta^{\zeta_2/20}$ and $s\geq \delta^{\zeta_2/100}t$, and  we are in the same situation as the beginning of Step 4 with $(s,t)$ in place of $(a,b)$, $\mathcal{U}$ in place of $\mathcal{W}$, and $\tubes_\rho$ in place of $\tubes_{\delta_i}$. However, we have the additional condition that  $s/\rho \leq \delta^{\zeta_2/20} \tau/\delta_i$; this means that the prisms in $\mathcal{U}$ are substantially flatter than the prisms in $\mathcal{W}$. We return to the beginning of Step 4 and repeat the argument; we iterate this process until either Conclusion (B) or Conclusion (C) holds; this must occur after at most $20/\zeta_2$ iterations. Note that each iteration of this process induces a $\approx_\delta 1$ refinement of $\tubes$, etc.~but since this process repeats at most $20/\zeta_2$ times, this refinement is harmless.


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

[NEW a6fac76004631e51c]
The $\rho$ cover is partitioning by Proposition \ref{grainsDecomposition}; the $Z$ cover of its selected subfamily is partitioning by Item (ii) of Proposition \ref{factoringConvexSetsProp}. These properties persist under the preceding restrictions. We use both covers to prove Conclusion (A).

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

### O-proof:new:prism-density-transfer

Is the proof of the new unit `new:prism-density-transfer` (operation above) a complete and correct proof of its statement?

### O-proof:new:aspect-ratio-product

Is the proof of the new unit `new:aspect-ratio-product` (operation above) a complete and correct proof of its statement?

### O-proof:new:two-level-aspect-ratio

Is the proof of the new unit `new:two-level-aspect-ratio` (operation above) a complete and correct proof of its statement?

### O-proof:new:weighted-transverse-prisms

Is the proof of the new unit `new:weighted-transverse-prisms` (operation above) a complete and correct proof of its statement?

### O-proof:new:transverse-prism-family

Is the proof of the new unit `new:transverse-prism-family` (operation above) a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:tubeTricotProp

Is the proof of `tubeTricotProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

Old text of `PropALLbPropConclusionBEstimate`:

[REMOVED b0138]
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

New text of `PropALLbPropConclusionBEstimate`:

[NEW a16b202ebd5fb1ee4]
\label{aLLbProp}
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
Suppose that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that $\mathcal W$ is essentially distinct, is a $\delta^{-\eta}$-almost partitioning cover, and satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

Old text of `eq: 5.1`:

[REMOVED b0138]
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

New text of `eq: 5.1`:

[NEW a16b202ebd5fb1ee4]
\label{aLLbProp}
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
Suppose that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that $\mathcal W$ is essentially distinct, is a $\delta^{-\eta}$-almost partitioning cover, and satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

Old text of `aLLbProp`:

[REMOVED b0138]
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

New text of `aLLbProp`:

[NEW a16b202ebd5fb1ee4]
\label{aLLbProp}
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
Suppose that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that $\mathcal W$ is essentially distinct, is a $\delta^{-\eta}$-almost partitioning cover, and satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:PropALLbPropGen@b0142

The kept passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block ab2ca4f12518d9c2a of `new:two-level-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

Old text of `PropALLbPropGen`:

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

New text of `PropALLbPropGen`:

[NEW ab2ca4f12518d9c2a]
\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$-balanced and $\delta^{-\eta}$-almost partitioning cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$-balanced and $\delta^{-\eta}$-almost partitioning cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.
Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:PropALLbPropGen@b0143

The kept passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block ab2ca4f12518d9c2a of `new:two-level-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0150]
\noindent {\bf Situation 2.}
Suppose that for each $P\in\mathcal{P}$, we have $\CKT(\mathcal{P}[N_b(P)])\leq K,$ for some $K\geq 1$. This means that the Katz-Tao Convex Wolff constant of $\mathcal{P}$ might be large, but if we restrict attention to those prisms $\mathcal{P}'$ contained inside a tube of diameter $b$, then the Katz-Tao Convex Wolff constant of $\mathcal{P}'$ is small (this is the setup for Item (B) of Proposition \ref{aLLbProp}). Then for each $\rho\in[a,b]$ and $P\in\mathcal{P}$ we have
$
\#\mathcal{P}[N_\rho(P)]\lesssim K \frac{\rho\cdot b\cdot 1}{a\cdot b\cdot 1} =K\frac{\rho}{a},
$
and hence $D\lesssim K^{1/2}.$


### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

Old text of `OnePrismWithTangentPlanes`:

[REMOVED b0166]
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

New text of `OnePrismWithTangentPlanes`:

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismsWithTangentPlanes`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `prismsWithTangentPlanes`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0167]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.45]{prisms_fill_out_tube_good}
 \put (90,32) {$P_0$}
 \put (-5,27) {$N_{b\theta}(P_0)$}
\end{overpic}
\caption{The geometry of Lemma \ref{OnePrismWithTangentPlanes}.
For each $x\in Y_0(P_0)$, there is a prism (red) from $\mathcal{P}$ that intersects $P_0$ at $x$ at angle at least $\theta_{\operatorname{min}}$. For clarify, only two such prisms have been drawn. The union of these (red) prisms fills out a large fraction of every $b$-ball centered at a point of $P_0$.}
\label{prismsFillOutTubeFig}
\end{figure}


### O-ref:OnePrismWithTangentPlanes@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `nbhdMostlyFull`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `nbhdMostlyFull`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:aLLbProp@b0219

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:PropALLbPropGen@b0239

The kept passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block ab2ca4f12518d9c2a of `new:two-level-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0258]
When $\eps<\omega$, the conclusion of Theorem \ref{WZThm52} gives a volume estimate that is superior to the volume estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. However, the hypotheses of Assertion $\cE(\sigma,\omega)$ are weaker. The next result says that for every collection $\tubes$ of tubes that satisfies the Frostman Convex Wolff axioms, at least one of the following must occur:
\begin{itemize}
	\item[(A)] $\tubes$ satisfies the hypothesis of Theorem \ref{WZThm52}. This is good, provided we select $\eps<\omega$.
	\item[(B)] At a suitable scale, $\tubes$ satisfies the Katz-Tao Convex Wolff axioms with error roughly 1. This is good, if we know that $\cD(\sigma,\omega_1)$ is true for some $\omega_1<\omega.$
	\item[(C)] At a suitable scale, $\tubes$ is factored by flat rectangular prisms, and thus satisfies the hypotheses of Proposition \ref{aLLbProp}. This is good, since it gives a stronger volume estimate than $\cE(\sigma,\omega)$.
\end{itemize}
The precise statement is as follows.


### O-ref:aLLbProp@b0259

The kept passage below (block b0259 of `tubeTricotProp`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0259]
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


### O-ref:aLLbProp@a4ae6b73099a38e52

The kept passage below (block a4ae6b73099a38e52 of `weakerPropEquivDE`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[a4ae6b73099a38e52]
In case (C) apply Proposition \ref{aLLbProp}(B) with loss $\zeta_2\omega/200$, taking $\zeta_3$ and $\eta$ sufficiently small. The aspect condition gives an improvement in the scale exponent of at least $\zeta_2\omega/200$. Its population factor is $((\#\tubes)^{1/2}|T|)^\sigma$ for the retained family. The comparison with \eqref{desiredOmegaOmegaPrimeVolumeBd} in the preceding case applies here with the same $\delta^{O(\eta)}$ population loss.


### O-ref:aLLbProp@aadb3e7e28c604cc5

The kept passage below (block aadb3e7e28c604cc5 of `weakerPropEquivDE`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a16b202ebd5fb1ee4 of `new:aspect-ratio-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[aadb3e7e28c604cc5]
If the factors are flat, with dimensions comparable to $a\times b\times1$ and $a\leq\delta^{\zeta_5}b$, use the subpower-balanced partitioning cover, subpower axiom bounds and incidence inequality from Proposition \ref{factoringConvexSetsProp}. Apply Proposition \ref{aLLbProp}(A) with loss $\zeta_5\omega/2$. The aspect ratio gains a factor at least $\delta^{-\zeta_5\omega}$ since $\omega'\geq\omega$. For the retained family the population is $\gtrapprox_\delta\delta^{O(\eta)}N$, its slab constant is $\lessapprox_\delta\delta^{-O(\eta)}$, and its Katz--Tao constant is at most $m$. Substituting these in the estimate is permitted because $1-\sigma>0$ and $-1+3\sigma/2\leq0$. This proves \eqref{desiredOmegaOmegaPrimeVolumeBd} in this case for $\alpha<\zeta_5\omega/4$ and small $\eta$.


### O-frame:findingGoodBroadness@b0346

The fixed passage below (block b0346 of `frame:7.1`) refers to `findingGoodBroadness`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}

Fixed passage:

[b0346]
\begin{rem}
Lemma \ref{findingGoodBroadness} is similar to the standard ``two-ends'' broadness reduction. However, the standard two-ends broadness reduction typically replaces $\mathcal{V}$ by $\mathcal{V}\cap B$ for a \emph{single} $\rho$ ball $B$. The resulting set has cardinality $\gtrsim\rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.  For our applications, this would have introduced an unacceptably large reduction in the cardinality of $\mathcal{V}$.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0494

The kept passage below (block b0494 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### O-ref:OnePrismWithTangentPlanes@b0498

The kept passage below (block b0498 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0498]
From the above discussion, we see that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$, each $\tilde P_0\in\tilde{\mathcal{P}}''_{T_{\tilde \rho}}$ and each $x\in Y''( \tilde P_0)$, we have
\[
 \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi(\tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c),
\]
and thus
\[
\inf_{x\in Y''( \tilde P_0)} \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi( \tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c).
\]
But this is precisely the condition we need to apply Lemma \ref{OnePrismWithTangentPlanes} with $\lambda\approx_\delta \delta^{4\eta+4\eps_1}$. Let $\tilde{\mathcal{P}}'''$ be the set of those prisms $\tilde P_0\in\tilde{\mathcal{P}}''$ satisfying $|Y''(\tilde P_0)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}$. Undoing the scaling, we conclude that for each $\tilde P_0\in\mathcal{P}'''$ we have
\begin{equation}\label{nbhdMostlyFullOnePrismApplication}
\Big|N_{\nu^{1/2} \tilde a}(\tilde P_0) \cap \bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)\Big|
\gtrapprox_\delta \delta^{16\eta+16\eps_1}|N_{\nu^{1/2} \tilde a}(\tilde P_0)|.
\end{equation}


### O-ref:OnePrismWithTangentPlanes@a663f592cc37ca293

The kept passage below (block a663f592cc37ca293 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[a663f592cc37ca293]
If $\theta_0\geq\delta^{-\eps_1}a/b$, choose $P_0$ with $|Y_3(P_0)|\gtrapprox_\delta\delta^{2\eta}|P_0|$, which exists by the retained mass. At every point of $Y_3(P_0)$, one of the two prisms realizing the angular diameter has angle $\gtrsim\theta_0$ to $P_0$. Apply Lemma \ref{OnePrismWithTangentPlanes} with base shading $Y_3(P_0)$ and the regular shadings $Y_2$ to get density $\gtrapprox_\delta\delta^{8\eta}$ of $\bigcup_PY_2(P)$ in $N_R(P_0)$ at $R\sim b\theta_0$. Choose the mesh radius $\tau_i\leq R$ immediately below $R$. A grid of cubes of diameter $\tau_i$ covers this neighborhood with total volume $O(|N_R(P_0)|)$, since all principal dimensions are at least $\tau_i$. One cube therefore has the indicated density. A point of the retained union in that cube centers a ball of radius $\tau_i$ containing the cube. Since $\bigcup_PY_2(P)\subset\bigcup_TY_1(T)$, this gives $\lambda_i\gtrapprox_\delta\delta^{8\eta}$ by the mesh regularization. Now $\tau_i\gtrsim\delta^\gamma R\gtrsim\delta^{1-\eps_1+\gamma}$, so \eqref{tubesVolumeBdDensity} proves (A) for the chosen $\gamma$ and sufficiently small $\eta,\alpha$.


### O-ref:PropALLbPropGen@b0607

The kept passage below (block b0607 of `refinedInductionOnScaleProp`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block ab2ca4f12518d9c2a of `new:two-level-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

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


### O-frame:favorableCKTBdInsideRho@b0661

The fixed passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-slab-overlap` (Lemma N1.3), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

`discussionOfDRemark` is defined in block b0148 of `frame:5` (Section 5), fixed:

[b0148]
\begin{rem}\label{discussionOfDRemark}
If $\mathcal{P}$ is non-empty, then by selecting $\rho=a$ we see that the quantity $D = D(\mathcal{P})$ from \eqref{defnOfD} is always $\gtrsim 1$. In general, $D$ can be as large as $(b/a)^{1/2}$: when $\rho=b$, it is possible for about $(b/a)^3$ essentially distinct $a\times b\times 1$ prisms to fit inside the $b$ tube $N_b(P)$. If this happens, then the RHS of \eqref{defnOfD} becomes $\frac{ab}{b^2}(b/a)^{3/2}=(b/a)^{1/2}$. However, there are several important situations where we can guarantee that $D$ has size roughly 1. We describe three of these below.
\end{rem}

`factoringConvexSetsProp` is defined in block a2f91e824c32cd24d of `new:assigned-convex-factoring` (Proposition N1.1), statement:

[a2f91e824c32cd24d]
\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. Let $N=\#\mathcal U$ and $K=(1000n^3)^n(1+\lceil\log_2(n/\delta)\rceil)^n\exp(10\sqrt{\log(2N)})$ if $n\ne3$, and $K=100^3\exp(100\sqrt{\log(\delta^{-1}N)})$ if $n=3$. In particular, for any fixed $n$, $K\lessapprox_\delta 1$ if $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^n$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate}

`frostmanSlabTransitiveUnderCovers` is defined in block b0123 of `frostmanSlabTransitiveUnderCovers` (Lemma 4.11), statement:

[b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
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

`integratedSlabOverlap` is defined in block ac8ca9745bed76c52 of `new:integrated-slab-containment` (Lemma N1.2), statement:

[ac8ca9745bed76c52]
\label{integratedSlabOverlap}
Let $H$ be a hyperplane in $\RR^n$, let $s>0$, and let $\mathcal V$ be a finite family of bounded convex bodies of positive volume with nonnegative weights $w_V$. Either take $a_V=|V\cap N_s(H)|/|V|$, or take coefficients $a_V\in[0,1]$ such that $a_V\geq t>0$ implies $V\subset N_{Cs/t}(H)$ for some fixed $C\geq1$. \label{ellipsoidLem} The overlap coefficients satisfy this containment with $C=C_n$. Suppose that $\sum_{V\subset N_u(H)}w_V\leq D u$ for every $u\geq s$, and write $M=\sum_V w_V$. If $M>0$, then
\[
\sum_{V\in\mathcal V}w_Va_V\lesssim_{n,C} Ds\big(1+\log_+(M/(Ds))\big),
\]
where $\log_+(x)=\max(0,\log x)$ for $x>0$. In the overlap case the implicit constant depends only on $n$. The sum is zero when $M=0$.

`regularShading` is defined in block b0162 of `frame:5.1` (Section 5.1), fixed:

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

## Statements the kept paragraphs of the patched proofs cite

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
