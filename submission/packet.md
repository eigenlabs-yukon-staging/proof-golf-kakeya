# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Prism products
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 0ca68857a61614e73e46fbc0de28e47ea5787494745ce471de9bbeef23db5639 (depth 3), 3690 lines, 69 pages
- resulting state: 4ae8d134f104cdd8057cc202ccff1e19481980fec1063826c13dbeb1edf685a4 (depth 4), 3451 lines, 64 pages
- cut: 239 lines (an entry must cut at least 54, one page)
- obligations: 32

## Operations

### Operation 1: add `new:aspect-ratio-propositions` (Proposition N4.1)

Submitter's reason (a hint, never evidence): Share the estimate

New proposition, label `PropALLbPropGen`, printed as Proposition N4.1.

[NEW a10a1f8234968585a]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of parallelepipeds of John dimensions comparable to $a,b,1$, congruent $a\times b\times2$ prisms if $\rho>\delta$.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, we have
\begin{equation}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell\ell^\prime(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
At $\rho=\delta$ the identity cover has $\ell^\prime\lesssim1$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

[NEW a716c280c9b3a713c]
Equal-radius containment and balance force the identity at $\rho=\delta$, giving $L_I\leq K$. Otherwise $\diam W\leq\sqrt6$, and the local intermediate cover has balanced fine populations relative to their union. Lemma \ref{frostmanSlabTransitiveUnderCovers} gives $L_I\lessapprox_\delta K^{O(1)}\ell'$, since $\FS(\tubes_\rho^W)\leq K$. Affine invariance and restriction give $M_I\leq m$. The outer hypotheses give $M_O\leq K$ and $D\lesssim K$ by Situation 2 of Remark \ref{discussionOfDRemark}, and $L_O\lesssim K^{O(1)}\ell$ by counting the fine incidences in the inverse strips of coarse slab tests through both covers, using their balance and multiplicity bounds. Use Lemma \ref{prismDensityTransfer} with loss $\eps/2$ and the $\cF$ supplied by Proposition \ref{EiffF}.

[NEW a2b28c1c7ee5f652e]
For (B), use Lemma \ref{prismDensityTransfer} at the same identity cover. Put $K=\delta^{-\eta}$, $N=\#\tubes$, $J=\#\mathcal W$, $u=|T|$ and $w\sim|W|$. Then $M_I\lesssim K^{O(1)}Nu/(Jw)$ and $L_I\le K$ by the local convex Frostman tests and balance. The outer Frostman convex test gives $M_O\lesssim KJw$ and $L_O\lesssim K$. Situation 2 of Remark \ref{discussionOfDRemark} bounds $D$, and Proposition \ref{EiffF} supplies $\cF$. Use loss $\eps/2$ in the lemma. The product $M_I M_O$ is at most $K^{O(1)}Nu$, and $(Nu)^{3\sigma/2-1}Nu(N\sqrt u)^{-\sigma}=(\sqrt N\,u)^\sigma$. All remaining powers of $K$ fit $\delta^{\eps/2}$ for small $\eta$.


### Operation 2: add `new:identity-aspect-ratio` (Corollary N4.2)

Submitter's reason (a hint, never evidence): Record the identity-cover specialization.

New corollary, label `aLLbProp`, printed as Corollary N4.2.

[NEW aace6a1417e001ad7]
\label{aLLbProp}
In Proposition \ref{PropALLbPropGen} at $\rho=\delta$, $\tubes_\rho=\tubes$, (B) holds as stated and (A) gives
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}

[NEW acd188f9ca7abfe39]
Apply Proposition \ref{PropALLbPropGen} with $\ell^\prime\lesssim1$ for (A).


### Operation 3: add `new:prism-density-transfer` (Lemma N4.3)

Submitter's reason (a hint, never evidence): Share the estimate

New lemma, label `prismDensityTransfer`, printed as Lemma N4.3.

[NEW a718ebacbda475abb]
\label{prismDensityTransfer}
Assume $\cF(\sigma,\omega)$, with $0<\sigma\leq2/3$ and $\omega>0$. Given $\eps>0$ and fixed $C_0\geq1$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense. Suppose $\tubes_\rho$ covers $\tubes$ and $\mathcal W$ covers $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning, where $\delta\leq\rho\leq a\leq b\leq1$ and $\mathcal W$ consists of parallelepipeds of John dimensions $a,b,1$ within factors $C_0$, rectangular if $\rho>\delta$. Suppose $\CFC(\tubes_\rho^W)\leq K$ for each $W$. Put $\mathcal T_W=\bigcup_{R\in\tubes_\rho[W]}\tubes[R]$. Let $M_I,L_I$ be uniform upper bounds for $\CKT(\mathcal T_W^W),\FS(\mathcal T_W^W)$, and $M_O,L_O$ upper bounds for the corresponding constants of the coarse prisms contracted by $1/(100C_0)$ about the origin. If $D(\mathcal W)\leq C_0 K^{C_0}$ and either $\mathcal W$ is essentially distinct or $M_O\leq C_0 K^{C_0}$, then, with $N=\#\tubes$ and $u=|T|$,
\[
\Big|\bigcup_TY(T)\Big|\gtrsim \delta^{\omega+\eps}(b/a)^\omega
(M_I M_O)^{3\sigma/2-1}(L_I L_O)^{-\sigma}Nu(N\sqrt{u})^{-\sigma}.
\]

[NEW a5024b3f6c4ff3d90]
Write $U=\bigcup_TY(T)$, $J=\#\mathcal W$, $w=ab\sim |W|$, and $n_W=\#\mathcal T_W$. If $\delta$ is bounded below, all populations are bounded and one shading suffices. The two balance bounds and multiplicity at most $K$ per level give $n_W\sim_{K^{O(1)}}N/J$. Select a dyadic level $\lambda$ of $a$-ball densities of $U$ by shaded mass, writing $Y_1$ for the restriction. The number of levels is logarithmic after discarding densities below $\delta^C$: cubes of diameter $a$ meeting those points carry $O(\delta^C)$ union mass and the tube multiplicity is polynomial. Discard prisms with retained incidence mass below $\delta^{4\eta}n_Wu$. Each tube occurs at most $K^2$ times, so the discarded mass is $O(\delta^{2\eta}Nu)$; $\gtrapprox_\delta K^{-O(1)}J$ prisms remain.

[NEW a8f1762c92f622309]
The local retained union in $W$ has volume $O(\lambda w)$, counting $a$-cubes and testing each occupied cube by a ball centered at a retained point. Shade $W$ within $2a$ of that union. At each coarse shaded point, $U$ has density $\gtrsim\lambda$ in a $3a$-ball; Fubini gives $|U|\gtrsim\lambda|\bigcup_W Y(W)|$ for these shadings. If the prisms are not essentially distinct, join pairs overlapping in more than half the larger volume. The coordinate strips of the John box of $W$ force each neighbor into $CW$, since a convex slice of relative width $t$ contains at most $O(t)$ of its volume. The convex test bounds the degree by $O(M_O)$, so one color retains $\gtrapprox_\delta K^{-O(1)}J$ prisms.

[NEW a6aebc1644233cfcc]
For $\rho=\delta$, in affine cube coordinates an $s^2$-strip at a face carries at most $O(Ks\,n_Wu)$ incidence volume. Tubes of width at most $s$ meeting it lie in the $2s$-strip and are counted by the local Frostman test. Wider tubes spend at most an $O(s)$ fraction of their volume there by convex slicing. Take $s=K^{-10}$ and discard the face strips, preserving the mass threshold up to constants. Remaining points admit internal balls of radius $h\sim as^2$. For $\rho>\delta$ use $h\sim a$ and clip to the rectangular prism.

[NEW a1e92f8d305258d36]
For $R\in\tubes_\rho[W]$ let $U_R$ be its retained child union, with fine incidence mass $I_R$ and count $n_R$. Use $S_R=N_{2a}(R)$ shaded by $W\cap N_a(U_R)$. Each cube of diameter $h$ contains $O(hu)$ shading per tube, so balls at occupied points give at least $\gtrsim h^2 I_R/(n_Ru)$ shaded volume, with bounded overlap. Since $|S_R|\sim a^2$, balance and the mass threshold give multiset density $K^{-O(1)}$.

[NEW a9407c4c46ec08443]
In John coordinates of $W$, the sets $S_R$ have volume $\sim a/b$ and lie in bounded slabs of width $O(a/b)$: take a normal in the two wider coordinate directions perpendicular to the normalized axis. Their John dimensions are therefore comparable to $a/b\times1\times1$. A convex test on the multiset counts its intermediate tubes by containment, so $\CFC(\tubes_\rho^W)\leq K$ gives Katz--Tao constant $\lesssim K(\#\tubes_\rho[W])(a/b)$. Lemma \ref{cordobaLem} supplies normalized shaded volume $\gtrapprox_\delta K^{-O(1)}$, all within the coarse shading.

[NEW af066e79b9725c94d]
Put $e=\min(\eps,1)/4$ and $q=3\sigma/2-1\leq0$. With $n=\#\mathcal T_W$ and $v\sim u/w$, use Lemma \ref{ambientRelativeVolume} with loss $e$ on the normalized fine family, with $D\lesssim1$ by Situation 3 of Remark \ref{discussionOfDRemark}. Substitute $M_I,L_I$ by monotonicity to bound $\lambda$ below by $\gtrapprox_\delta\delta^e(\delta/a)^\omega M_I^qL_I^{-\sigma}n^{1-\sigma}v^{1-\sigma/2}$.

[NEW ada83e0969ced102d]
All coarse prisms meet the original ball and are in a fixed enlargement, so the fixed contraction puts them in $B(0,1/2)$. Restriction maintains the convex and $D$ upper bounds, and increases the slab bound by at most the ratio of the original and retained cardinalities. Apply Lemma \ref{ambientRelativeVolume} with loss $e$ to the contracted coarse family. Thus the coarse union is at least $\gtrapprox_\delta\delta^e b^\omega M_O^qL_O^{-\sigma}J^{1-\sigma}w^{1-\sigma/2}$. Multiply by the lower bound for $\lambda$ using the Fubini comparison, $nJ$ comparable to $N$ within $K^{O(1)}$, and $vw\sim u$. The losses fit $\delta^\eps$ for sufficiently small $\eta$.


### Operation 4: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Share the estimate

Removed: the statement below and its 5 proof blocks (46 lines).

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}


### Operation 5: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Share the estimate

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


### Operation 6: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Threshold the density.

Removed by this operation (4 blocks):

[REMOVED b0622]
\noindent{\bf Step 6.}
At this point, we have estimated the quantities $\mu_{\operatorname{fine}}$ and $\mu_{\operatorname{medium}}$. The former allows us to control the number of $\delta$ tubes that contribute to (a specific point in) a grain, while the latter allows us to control the number of grains that contribute to (a specific point in) a $\theta$ tube.

[REMOVED b0623]
It remains to place a dense shading on $\tubes_\theta$ and obtain a corresponding multiplicity estimate for the number of $\theta$ tubes that contribute to (a specific point in) $\RR^3$.  After dyadic pigeonholing, we can refine $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\theta\in\tubes_\theta$ and each $x\in\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)$, we have that $|B(x,\theta)\cap\bigcup_{T\in\tubes_1[T_\theta]}Y(T)|$ has roughly the same volume. Let $Y(T_\theta)=T_\theta\cap N_\theta\big(\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)\big);$ then $(\tubes_\theta,Y)_\theta$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense. After further pigeonholing we can find a number $\mu_{\operatorname{coarse}}$ so that
\[
\# (\tubes_\theta)_Y(x) \sim\mu_{\operatorname{coarse}}\quad\textrm{for each}\ x\in\bigcup_{T_\theta\in\tubes_\theta}Y(T_\theta).
\]

[REMOVED b0624]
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

[REMOVED b0625]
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


### Operation 7: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use the grain refinement.

Removed by this operation (1 blocks):

[REMOVED b0611]
We shall suppose henceforth that for each $T_\theta\in\tubes_\theta$ and each $G\in\mathcal{G}_{T_\theta}$, the set of grains $G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ is contained in a prism of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho}\times \theta c \times c$.


### Operation 8: add `new:initial-broad-scale` (Lemma N4.4)

Submitter's reason (a hint, never evidence): Use one broad cover

New lemma, label `findingBroadScale`, printed as Lemma N4.4.

[NEW ae56d8489e8658d8e]
\label{findingBroadScale}
A shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement with a balanced partitioning $\rho$-cover relative to which it is broad with subpower error, for $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.

[NEW a5a27dacb942d20cf]
If $\boldsymbol\omega\geq8$, unit-ball packing gives $\#\tubes\lesssim\delta^{-4}$, enough for the volume alternative. Otherwise apply Corollary \ref{coveringTubesBroadCor} directly. A point meets at most $\lessapprox_\delta\rho^{-\boldsymbol\beta}$ active parents. Inside one parent, tubes through the point pack in a direction cap of radius $O(\rho)$ at spacing $\delta$ with bounded repetitions. Thus there are $O((\rho/\delta)^2)$ of them. If $\rho<\delta^{1-\boldsymbol\omega/100}$, integration gives the volume alternative, since $\boldsymbol\beta\leq\boldsymbol\omega/100$ and the refinement retained subpower mass.


### Operation 9: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Partition the cover

Removed by this operation (1 blocks):

[REMOVED b0299]
Since $\mathcal{W}$ is a $\approx_\delta 1$ balanced cover of $\tubes$, and $\CFC(\tubes)\lessapprox_\delta\delta^{-\eta}$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), we have $\CFC(\mathcal{W})\lessapprox_\delta\delta^{-\eta}$; we will select $\eta>0$ sufficiently small so that $\CFC(\mathcal{W})\lesssim\delta^{-\zeta_3}$.


### Operation 10: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use the ambient bound.

Removed by this operation (3 blocks):

[REMOVED b0614]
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

[REMOVED b0615]
\medskip

[REMOVED b0616]
\noindent{\bf Step 5.}
In previous applications of induction on scale, the estimate \eqref{upperBdMuFine} would be paired with a multiplicity estimate on the tubes in $\tubes_\rho$. Our innovation, however, is to pair the estimate \eqref{upperBdMuFine} with a multiplicity estimate on $\mathcal{G}$.


### Operation 11: add `new:initial-grain-data` (Lemma N4.5)

Submitter's reason (a hint, never evidence): Use one broad cover

New lemma, label `existsTwoScaleGrainsLem`, printed as Lemma N4.5.

[NEW a0acd62f7195b5295]
\label{existsTwoScaleGrainsLem}
Assume $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For every $\eps>0$ there are $\alpha,\eta,\kappa>0$ so that, for a $\delta^\eta$-dense input $(\tubes,Y)_\delta$ with $\CKT,\FS\leq\delta^{-\eta}$, either (A) the volume bound \eqref{volumeLowerBoundConclusionA} holds, or (C) a $\delta^\eps$ refinement, a cover and grains meet the input conditions of the three moves in Section \ref{movesParallelStructureSec}, with tolerance $\eps$ and $a=\delta$.

[NEW ab0f4c7ef670dca7c]
A single-tube slab test gives $(\#\tubes)\delta\gtrsim\delta^\eta$, so the volume case of Lemma \ref{findingBroadScale} gives (A) for small $\alpha,\eta$. If (A) fails then $|\bigcup_TY(T)|\lesssim\kappa\delta^{\boldsymbol\omega-\alpha-\boldsymbol\sigma\eta}(\#\tubes)|T|$. Broad extraction retains $\gtrapprox_\delta\delta^\eta$ of the population by shaded mass, so the small-volume hypothesis of Corollary \ref{grainsDecompFromBroadCor} holds with loss $\eps'<\min(\eps/3,\boldsymbol\omega/4)$ for small $\delta$. Its density and broadness hypotheses hold by taking $\eta$ small relative to its tolerance. Use the corollary's output as (C). The convex constant decreases, and the slab constant grows at most inversely with the retained population fraction, so both meet the input bounds at tolerance $\eps$. At bounded-below scales one average shading and packing give (A).


### Operation 12: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Partition the cover

Removed by this operation (1 blocks):

[REMOVED b0298]
We claim that the convex sets in $\mathcal{W}$ are essentially distinct. To verify this claim, we argue as follows. Every pair of convex sets $W,W'$ from the same set $\mathcal{W}_{T_{\delta_i}}$ are essentially distinct. On the other hand, if $W\in \mathcal{W}_{T_{\delta_i}}$ and $W'\in \mathcal{W}_{T_{\delta_i}'}$ for distinct tubes $T_{\delta_i}$ and $T_{\delta_i}'$, then $\diam(W\cap W') \leq \diam(T_{\delta_i}\cap T_{\delta_i}')\leq \frac{1}{2}$ by \eqref{smallDiameterIntersectingRhoiTubes}, from which it follows that $W$ and $W'$ are essentially distinct.


### Operation 13: remove `findingBroadScale` (Lemma 7.11)

Submitter's reason (a hint, never evidence): Use one broad cover

Removed: the statement below and its 6 proof blocks (37 lines).

[REMOVED b0352]
\begin{lem}\label{findingBroadScale}
Let $\delta>0$ and let $(\tubes,Y)_\delta$ be a pair of $\delta$ tubes and their associated shading. Then at least one of the following must occur:
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\begin{equation}\label{goodConclusionR1R2Scale}
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrapprox_\delta \delta^{\boldsymbol{\omega}/2} \sum_{T\in\tubes}|Y(T)|.
		\end{equation}

	\item[(B)] There is a scale $\rho\in[\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}],$ a $\approx_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)$, and a balanced partitioning cover $\tubes_\rho$ of $\tubes$, so that  $(\tubes',Y')_\delta$ is broad with error $O(1)$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{lem}


### Operation 14: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): The length reset is already proved in the iteration.

Removed by this operation (1 blocks):

[REMOVED b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### Operation 15: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): The active proof uses its quantitative replacement directly.

Removed: the statement below and its 1 proof blocks (18 lines).

[REMOVED b0433]
\begin{lem}\label{replaceGrainsWLongerEnsureLargeC}
We assume the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} from Section \ref{movesParallelStructureSec}. Then at least one of the following must hold.


\begin{itemize}
	\item[(A)] Conclusion (A) of the common setup for Moves \#1, \#2, \#3.
	\item[(B)] Conclusion (B) of the common setup for Moves \#1, \#2, \#3. In addition,
		\begin{itemize}
			\item[(iv)]
				\itemizeEqnVSpacing
				\begin{equation}
				 c \geq \delta^{\boldsymbol{\zeta}} \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes_\delta}.
				\end{equation}
		\end{itemize}

	\item[(C)] Conclusion (C) of the common setup for Moves \#1, \#2, \#3. In addition,
	\begin{itemize}
		\item[(v)] $\tilde a=\delta,$ $\tilde\rho=\rho$, and $\tilde c\geq \delta^{-\boldsymbol{\zeta}}c$.
	\end{itemize}
\end{itemize}
\end{lem}


### Operation 16: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): The active proof uses its quantitative replacement directly.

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


### Operation 17: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

Submitter's reason (a hint, never evidence): Use one broad cover

Removed: the statement below and its 0 proof blocks (18 lines).

[REMOVED b0398]
\begin{lem}\label{existsTwoScaleGrainsLem}
Suppose that $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is true and let $\eps>0$. Then there exists $\alpha,\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.

\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
\end{equation}

\item[(C)] There exist the following:
\begin{itemize}
	\item A scale $\rho\in [\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}]$.
	\item A $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A balanced partitioning cover $\tubes_\rho$ of $\tubes'$.
	\item Numbers $\delta\leq b\leq c$ with $b/c=\rho$ and $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$.
	\item A pair $(\mathcal{P},Y)_{\delta \times b\times c}$.
\end{itemize}
So that the following holds:
\begin{itemize}
	\item[(i)] $(\tubes',Y')_\delta$ is broad with error $\leq\delta^{-\eps}$ relative to the cover $\tubes_\rho$.
	\item[(ii)]$(\mathcal{P},Y)_{\delta \times b\times c}$ is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho$.
\end{itemize}
\end{itemize}
\end{lem}


### Operation 18: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Restart directly from the grain corollary when the length fails.

Removed by this operation (4 blocks):

[REMOVED b0424]
\begin{proof}[Proof of Proposition~\ref{grainsDecomposition}]
We proceed as follows. Let $\eta_0<\eta_1<\ldots<\eta_N$ be a sequence of numbers that we will determine below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta_0}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta_0}$ and $\FS(\tubes)\leq\delta^{-\eta_0}$. If $\eta_0$ is sufficiently small depending on $\eta_1$, then we can apply the iteration base case, Lemma \ref{existsTwoScaleGrainsLem}, with $\eta_1$ in place of $\eps$. If Conclusion (A) of Lemma \ref{existsTwoScaleGrainsLem} holds, then Conclusion (A) of Proposition \ref{grainsDecomposition} holds, and we are done.

[REMOVED b0425]
Suppose instead that Conclusion (B) of Lemma \ref{existsTwoScaleGrainsLem} holds. The output of Conclusion (B) is precisely the set of objects required for the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses}, with $\eta_1$ in place of $\eta$.

[REMOVED b0426]
We now repeatedly apply Moves \#1, \#2, \#3, with $\eta_{j+1}$ in place of $\eps$ at stage $j$. We may do so, provided $\eta_j$ is sufficiently small compared to $\eta_{j+1}$.

[REMOVED b0427]
\begin{itemize}
	\item If Conclusion (A) occurs at any point, then Conclusion (A) of Proposition \ref{grainsDecomposition} holds, and we halt.
	\item If Conclusion (B) occurs for Move \# i, for some $i=1,2,3$,  then we switch to a different move.
	\item If Conclusion (B) occurs for all three moves in succession, then Items (i), (iii), and (iv) of Conclusion (B) of Proposition \ref{grainsDecomposition} hold. We halt and apply Lemma~\ref{bigVolOrFactorFrostmanSlabLem} to show either Conclusion (B), Item (ii) holds, or else Conclusion (A) holds. We conclude that at least one of Conclusion (A) or Conclusion (B) of Proposition \ref{grainsDecomposition} holds.
	\item If Conclusion (C) occurs for Move \# i, then at least one of the following must occur:
		\begin{itemize}
			\item $c$ does not decrease, and $\rho$ becomes larger by $\delta^{-\boldsymbol{\zeta}/1000}$; this can occur at most $1000/\boldsymbol{\zeta}$ times in a row.
			\item $c$ becomes larger by $\min\{\delta^{-\boldsymbol{\zeta}}, \delta^{-\boldsymbol{\omega}/100}\}$. This can occur at most $1/\boldsymbol{\zeta}+100/ \boldsymbol{\omega}$ times total.
		\end{itemize}
\end{itemize}
In particular, the iterative process described above must halt after at most $N = \frac{1000}{\boldsymbol{\zeta}}\big(\frac{2}{\boldsymbol{\zeta}}+\frac{100}{\boldsymbol{\omega}}\big)$ steps. We will choose  $\eta_{N+1}$ below, and then select each of $\eta_N,\eta_{N-1},\ldots,\eta_0$ in turn. Finally, we define $\eta$ (the quantity from Proposition \ref{grainsDecomposition} ) by $\eta  = \eta_0$.


### Operation 19: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use both partitions.

Removed by this operation (1 blocks):

[REMOVED b0606]
Our goal is to show that Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\alpha>0$ is chosen appropriately.


### Operation 20: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Select caps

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


### Operation 21: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Sum cap counts over assigned incidences.

Removed by this operation (1 blocks):

[REMOVED b0473]
Note that Item (b) above continues to hold for our newly constructed prisms and their associated shading. Crucially, Item (c) also continues to hold; this follows from Lemma \ref{broadnessUnion} (a union of sets of broad vectors is broad).  More specifically, the sets of broad vectors through each point are disjoint because in Step 4, for each $T\in \tubes_{\tilde{P}}$, we have replaced the shading $Y'(T)$ with $Y'(T)\setminus Y_{\tilde{P}}(T)$, so through each point $x$, there is  at most one  $\tilde{P}$ such that $x\in Y_{\tilde{P}}(T)$.  Since the sets are disjoint, their union is a set instead of multi-set, so Lemma~\ref{broadnessUnion} implies that the union (as a set)  of sets of broad vectors is broad.


### Operation 22: remove `broadnessUnion` (Lemma 7.12)

Submitter's reason (a hint, never evidence): The sole application now sums the bounds directly.

Removed: the statement below and its 0 proof blocks (4 lines).

[REMOVED b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}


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

[NEW aaef4d10108e3e73f]
Both covers are partitioning by Proposition \ref{grainsDecomposition}(B)(ii) and Proposition \ref{factoringConvexSetsProp}(ii). Restricting to the retained parents and their children preserves uniqueness.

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

[b0612]
\medskip

[b0613]
\noindent{\bf Step 4.}
By dyadic pigeonholing we can find a number $\mu_{\operatorname{fine}}$ and a $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have
\[
\#\big((\tubes_1[T_\rho])_{Y_1}(x)\big) \sim \mu_{\operatorname{fine}}.
\]
We can choose these refinements so it continues to be the case that $(\tubes_1^{T_\rho}, Y_1^{T_\rho})_{\delta/\rho}$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense and $\FS(\tubes_1^{T_\rho})\lessapprox_\delta\delta^{-\eps_1}$ for each $T_\rho\in\tubes_\rho$ (recall that we still have $\CKT(\tubes_1^{T_\rho})\leq\delta^{-\eta}$).

[NEW a4f8327ac77612aff]
Apply Lemma \ref{ambientRelativeVolume} with $\cF$ from Proposition \ref{EiffF} and loss $\eps_2$ in the normalized fine tubes. Here $D\lesssim1$ by packing and the axiom losses are $\delta^{-O(\eps_1)}$. Divide the local incidence mass by this union bound to bound $\mu_{\operatorname{fine}}$. Balance gives a fine population $\lessapprox_\delta\#\tubes_1/\#\tubes_\rho$. Substituting \eqref{manyTubesRho} gives

[NEW aa78555a08499fd4a]
\begin{equation}\label{upperBdMuFine}
\mu_{\operatorname{fine}}\lessapprox_\delta\delta^{-2\eps_3+\sigma\zeta}(\delta/\rho)^{-\omega}\left(\frac{\#\tubes_1}{\#\tubes_\theta}\frac{\delta\rho}{\theta^2}\right)^\sigma.
\end{equation}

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

[NEW af8699fdd6d178baa]
Assign each retained $\rho$ tube to a containing $\theta$ tube, with its fine descendants. Each $\rho$ tube lies in $O(1)$ coarse tubes by direction and position packing along its definite length. The two cover balances give at most $\lessapprox_\delta N/J$ fine descendants per coarse group, where $N=\#\tubes$, $J=\#\tubes_\theta$ and $u=|T|$. Fine mass is $\gtrapprox_\delta\delta^{O(\eps_1)}Nu$, and the pointwise count per group is at most $M=\mu_{\operatorname{fine}}\mu_{\operatorname{medium}}$ by the grain partition.

[NEW a5da64664b3294c8a]
Tile by $\theta$-cubes and keep densities at least $\lambda=c_0\delta^{C\eps_1}Nu/(J\theta^2M)$ for small absolute $c_0$. Since there are $O(\theta^{-1})$ cells per tube, at most $O(MJ\theta^2\lambda)$ fine mass is lost. Parents above half the new average carry constant mass. Their number and each assigned count are at least $\gtrapprox_\delta\delta^{O(\eps_1)}$ times $J$ and $N/J$, respectively. A surviving cell carries at most $O(\theta u)$ per assigned fine tube, so dilating the occupied cells by radius $O(\theta)$ inside the parent gives coarse shading density $\gtrapprox_\delta\delta^{O(\eps_1)}$. Every coarse shaded point sees original union density $\gtrsim\lambda$ in an $O(\theta)$ ball. Fubini now bounds the fine union below by $\lambda$ times the coarse union.

[NEW a72eaf7a61df60c30]
Contract the coarse bodies into the central half-ball. A convex test counts their associated $Z$ in a fixed dilation because each $Z$ lies in a fixed dilation of its tube. The factor test and $|Z|\gtrsim\delta^{\eps_3}\theta^2$ give $\CKT\lessapprox_\delta\delta^{-\eps_3}$. Charge fine groups in the inverse strips of width $O(|S|)$ for positive slab tests $S$, giving $\FS\lessapprox_\delta\delta^{-O(\eps_1)}$. The comparable short sides imply $D\lesssim1$ by packing. Apply Lemma \ref{ambientRelativeVolume} via Proposition \ref{EiffF} with loss $L\ll\sigma\zeta$. The coarse union is $\gtrapprox_\delta\delta^{L+O(\eps_1+\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Undo the fixed contraction. Multiplying by $\lambda$ and inserting \eqref{upperBdMuFine} and \eqref{upperBdMuMedium} yields (A) since the exponent is $\omega-\sigma\zeta+L+O(\eps_1+\eps_3)$.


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

[NEW a8a085b455479f0ab]
At each factoring scale, including Step 5 use the parent coloring of \eqref{smallDiameterIntersectingRhoiTubes} with intersection diameter below a small fixed constant. A factor overlap exceeding half its volume has diameter $\gtrsim1$, so such conflicts are local. In normalized parent coordinates, Fubini in coordinate strips puts conflicting factors in a fixed dilate. The local Katz--Tao test bounds the degree, so a color per parent retains a subpower share by fine mass.

[NEW ab7cf8f2eadf0a8ce]
Proposition \ref{factoringConvexSetsProp}(ii) and \eqref{smallDiameterIntersectingRhoiTubes} give partitioning. Select parents in a dyadic class of their largest factor populations by fine mass. Rebalance coarser levels from bottom to top by dyadic child counts, retaining whole $\delta_i$-parents. Local balance now gives global subpower balance, so $\CFC(\mathcal W)\lessapprox_\delta\delta^{-\eta}$ by upward inheritance. The partitioning $\rho$-cover makes Step 5's local multiplicity bounds global.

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


### `grainsDecomposition` (Proposition 7.5) after this entry, in full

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

[NEW ae125021e38e1fe64]
Set $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\zeta/2)$. Packing gives (A) at bounded-below $\delta$. Otherwise assume (A) fails and initialize by Lemma \ref{existsTwoScaleGrainsLem}. The single-tube slab test and the cumulative population loss bound the original union by $\delta^{\omega/2}$ times the current tube volume. When $c<\delta^{\zeta/2}(\rho/\delta)\#\tubes_\rho/\#\tubes_{\rm current}$, use Corollary \ref{grainsDecompFromBroadCor} with a small fraction of the next tolerance. Its length is at least $\delta^{-\zeta/3}c$ at the same $\rho$. Balance the inherited partition by whole-parent dyadic selection and restart. Density and broadness come from the corollary, and the slab error grows at most inversely with the retained population.

[NEW ad941b7770e5a6bd1]
Apply Lemma \ref{squareGrainsGetLonger}, then Lemma \ref{WiderGrainsSmallCKT}. Restart on a (C). An (A) contradicts the assumed volume bound after the earlier losses. Two (B) outputs preserve the dimensions, give the scale and local count bounds, and cost at most the $\zeta/2$ length slack.

[NEW a9696a0b868d8e5dc]
For $s=\min(\zeta/3,\omega/100)$ the potential $\rho c^{2/s}\in[\delta^{1+2/s},1]$ gains at least $\delta^{-1}$ on a length reset or Move 2 restart, and $\delta^{-\boldsymbol\zeta/1000}$ on a Move 3 restart. Choose more tolerances than this bounds the applications, and choose them backwards for the next hypotheses and volume gains with sum below $\zeta/2$, reserving the last for slab factoring. Take the input exponent smaller than the initial tolerance requires, and use $(\tubes',Y')_\delta$, $\tubes_\rho$, $(\mathcal G,Y)_{a\times b\times c}$ for the final triple.

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.


### `squareGrainsGetLonger` (Lemma 8.2) after this entry, in full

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

[b0438]
\begin{proof}
$\phantom{1}$\\
\noindent{\bf Step 1.}
Let $0<\eps_1<\eps_2$ be small quantities to be chosen below. We will choose $\eps_1$ very small compared to $\eps_{2}$; we will choose $\eps_2$ very small compared to $\eps$; we will choose $\alpha,\eta$ very small compared to $\eps_1$.

[b0439]
First, we claim that either
\begin{equation}\label{aAlmostDelta}
a\leq \delta^{1-\eps_1},
\end{equation}
or else Conclusion (A) immediately holds, provided we choose $\alpha$ and $\eta$ sufficiently small depending on $\eps_1$.

[b0440]
We verify this claim as follows. Suppose that \eqref{aAlmostDelta} fails. Then after replacing $(\tubes,Y)_\delta$ by an $\approx_\delta 1$ refinement, we have that for each $x\in\bigcup_{T\in\tubes}Y(T)$,
\[
\Big|B(x,\delta^{1-\eps_1})\cap\bigcup_{T\in\tubes}Y(T)\Big|\gtrsim \delta^{\eta}|B(x,\delta^{1-\eps_1})|.
\]
But from this it follows (see Corollary \ref{corOfInflateTubesToSlabsLem}) that Conclusion (A) holds, provided we select $\alpha\leq \boldsymbol{\omega}\eps_1/2$ and $\eta>0$ sufficiently small. Henceforth we shall suppose that \eqref{aAlmostDelta} holds.

[b0441]
\medskip

[b0442]
\noindent{\bf Step 2.}
We will regularize the set $\tubes$. By dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\gtrsim(\log 1/\delta)^{-1/\eps_1}$ refinement $(\tubes_1,Y_1)_\delta$, we can suppose that
\begin{itemize}
	\item[(i)] For each scale of the form $\tau_i=\delta^{\eps_1 i}$, $i=1,\ldots,\eps_1^{-1}$, there exists a balanced partitioning cover $\tubes_{\tau_i}$ of $\tubes$, and a number $\mu_i$ so that $\#(\tubes_1[T_{\tau_i}])_{Y_1}(x)\sim\mu_i$ for each $T_{\tau_i}\in\tubes_{\tau_i}$ and each $x\in\bigcup_{T\in\tubes_1[T_{\tau_i}]}Y_1(T)$.
	\item[(ii)] There exists a number $\mu_{\operatorname{fine}}$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have $\#(\tubes_1[T_\rho]_{Y_1})(x)\sim\mu_{\operatorname{fine}}$.
	\item[(iii)] For each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have
	\[
		(\#\tubes_1[T_\rho])_{Y_1}(x)\gtrsim (\log 1/\delta)^{-1/\eps_1}\big(\#\tubes[T_\rho]_Y(x)\big).
	\]
\end{itemize}
\noindent Item (iii) implies that $(\tubes_1,Y_1)_\delta$ is broad with error $\lessapprox_\delta \delta^{-\eta}$ relative to $\tubes_\rho$.

[b0443]
Since the tubes in $\tubes_\rho$ are essentially distinct, at most $O(\rho^{-2})$ tubes from $\tubes_\rho$ can pass through a common point. We conclude that either Conclusion (B) holds, or
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \mu_{\operatorname{fine}}^{-1}\rho^2 \sum_{T\in\tubes}|Y_1(T)| \geq \delta^{\frac{\boldsymbol{\omega}}{50}+\eta}\mu_{\operatorname{fine}}^{-1}(\#\tubes)|T|.
\]
If $\mu_{\operatorname{fine}}$ is small, then Conclusion (A) holds. More precisely, if Conclusion (A) fails then
\begin{equation}\label{muFineIsBig}
\mu_{\operatorname{fine}} \geq \delta^{-\boldsymbol{\omega}+\frac{\boldsymbol{\omega}}{50}+2\eta+\alpha}\Big((\#\tubes)|T|^{1/2}\Big)^{\boldsymbol{\sigma}}
\geq \delta^{-\frac{24}{25} \boldsymbol{\omega}},
\end{equation}
where for the final inequality we used the fact that $\FS(\tubes)\leq\delta^{-\eta}$ to conclude that $(\#\tubes)|T|^{1/2}\geq\delta^{\eta}$. Henceforth we shall suppose that \eqref{muFineIsBig} is true.

[b0444]
\medskip

[b0445]
\noindent{\bf Step 3.}
Let $\tilde c= \delta^{-\boldsymbol{\omega}/100}c$; a bit later in the argument we will abuse notation and replace $\tilde c$ by a number of the form $K\delta^{-\boldsymbol{\omega}/100}c$ for $1\leq K\lesssim 1$. We will describe a procedure that finds a prism $\tilde P$ of dimensions $a\times \tilde \rho \tilde c\times\tilde c$, for some $\tilde \rho = \tilde \rho(\tilde P) \in [\delta^{1-\boldsymbol{\omega}/100},  \delta^{\boldsymbol{\omega}/100}]$, that satisfies some of the properties from Conclusion (C). This procedure is illustrated in Figure \ref{longThinSlabFig}. In Step 4, we will iterate this procedure multiple times.

[b0446]
\begin{figure}[h!]
\begin{overpic}[width=.42\linewidth]{long_thin_slab_fig_L.pdf}
	\put (11, 50) {$c$}
	\put (41, 11) {$b$}
	\put (71, 15) {$a$}
	\put (76, 34) {$P$}
	\put (77, 52) {$T\cap P$}
\end{overpic}
\hfill
\begin{overpic}[width=.42\linewidth]{long_thin_slab_fig_R.pdf}
    \put (-8,52) {$\delta^{-\frac{\omega}{100}}c$}
    \put (31,1) {$\delta^{-\frac{\omega}{100}}b$}
    \put (76,7) {$a$}
    \put (21,46) {$P$}
    \put (35,32) {$T\cap P$}
    \put (11, 75) {$\tilde P$}
    \put (57, 80) {$P^\dag$}
\end{overpic}
\caption{Finding a prism $\tilde P$}
\label{longThinSlabFig}
\end{figure}

[b0447]
Recall that $(\tubes_1,Y_1)_\delta$ is $\gtrapprox_\delta\delta^{\eta}$ dense. This means that for a typical tube and a typical point $x\in Y_1(T)$, we expect $|B(x,\tilde c)\cap Y_1(T)|$ to have size $\gtrapprox_\delta \delta^{\eta} \tilde c \delta^2$. This should also hold for any (reasonably dense) sub-shading $Y'(T)\subset Y_1(T)$. The next definition makes this heuristic precise: Given a shading  $Y'(T)\subset T$, we define $Y'_{\operatorname{reg}}(T)\subset Y'(T)$ to consist of those points $x\in Y(T)$ for which
\begin{equation}\label{bigOnTildeCBalls}
|B(x, \tilde c)\cap Y'(T)|\geq\frac{1}{100} \delta^{2\eta} \tilde c\delta^2,
\end{equation}
i.e. $Y'_{\operatorname{reg}}$ consists of those points where $Y'(T)$ has at density at least $\delta^{2\eta}/100$ at scale $\tilde c$. Observe that if $(\tubes_1,Y')_\delta$ is $\delta^{2\eta}$ dense, then $(\tubes,Y'_{\operatorname{reg}})$ is a $\sim 1$ refinement of $(\tubes_1,Y')$.

[b0448]
With the above definition, we proceed as follows. Let $(\tubes_1,Y')_\delta$ be any refinement of $(\tubes_1,Y_1)_\delta$ that satisfies $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$ (so in particular, $(\tubes_1,Y')_\delta$ is $\gtrapprox_\delta \delta^\eta$ dense).

[b0449]
We claim that we can select a $\rho$ tube $T_\rho$; a $\delta$ tube $T_{\operatorname{stem}}\in\tubes_1[T_\rho]$; a prism $P\in\mathcal{P}_{T_\rho}$ (recall Definition \ref{twoScaleGrainsDecomp}, Item (i)) and a number $\kappa\sim 1$ so that the set
\begin{equation}\label{defnE}
E = \{x \in Y'(T_{\operatorname{stem}})\cap Y(P)\colon \#\tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)\geq \kappa \mu_{\operatorname{fine}}\}
\end{equation}
satisfies
\begin{equation}\label{EIsLarge}
|E|\gtrsim \delta^{2\eta}c\delta^2.
\end{equation}

[b0450]
To verify this claim, let us temporarily define the refinement $(\tubes_1,Y'')_\delta$ given by
\[
Y''(T) = Y'(T)\cap\{x\colon \#\tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)\geq \kappa \mu_{\operatorname{fine}}\},
\]
where $T_\rho$ is the unique $\rho$ tube from $\tubes_\rho$ containing $T_{\operatorname{stem}}$. If $\kappa\sim 1$ is chosen sufficiently small, then $(\tubes_1,Y'')_\delta$ is a $1/2$ refinement of $(\tubes_1,Y')_\delta$. By pigeonholing we can select a tube $T_{\operatorname{stem}}$ and a point $x\in T_{\operatorname{stem}}$ so that the two adjacent tube segments $T_{\operatorname{seg}}^{(1)},T_{\operatorname{seg}}^{(2)}$ of length $c/10$ whose intersection contains $x$ (see Figure \ref{tubeSegmentsAndPrism}, Left) satisfy $|Y''(T_{\operatorname{stem}})\cap T_{\operatorname{seg}}^{(i)}|\gtrsim \delta^{2\eta}c\delta^2$, $i=1,2$. Next, select a prism $P\in\mathcal{P}_{T_\rho}$ with $x\in Y(P)$  (by Definition~\ref{twoScaleGrainsDecomp}, Item (ii), such $P$ is unique); by Definition \ref{twoScaleGrainsDecomp}, Item (iv), at least one of the segments $T_{\operatorname{seg}}^{(i)}$  must be almost contained in $P$, in the sense that $T_{\operatorname{seg}}^{(i)}\backslash N_\delta(x)\subset P$  (see Figure \ref{tubeSegmentsAndPrism}, Right), and thus the set $E$ from \eqref{defnE} contains at least one of the sets $\big(Y''(T_{\operatorname{stem}})\cap T_{\operatorname{seg}}^{(i)}\big)\backslash N_\delta(x)$. This yields the volume bound \eqref{EIsLarge}.

[b0451]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.35]{tube_segments_clean}
 \put (11,10) {$T_{\operatorname{stem}}$}
 \put (16,38) {$T_{\operatorname{seg}}^{(1)}$}
 \put (25,47) {$T_{\operatorname{seg}}^{(2)}$}
 \put (39,35) {$x$}
 \put (71,46) {$P$}
 \put (83,36) {$T_{\operatorname{stem}}$}
 \put (75,5) {$T_{\operatorname{seg}}^{(1)}$}
 \put (78,17) {$T_{\operatorname{seg}}^{(2)}$}
\end{overpic}
\caption{Left: The two tube segments on either side of the point $x$. Both tube segments have rich shadings.\\ Right: Since $x\in P$ and $T_{\operatorname{stem}}$ exits $P$ through its ``long ends,'' at least one of the tube segments must be almost contained in $P$, in the sense that $T_{\operatorname{seg}}^{(i)}\backslash N_\delta(x)\subset P$.}
\label{tubeSegmentsAndPrism}
\end{figure}

[b0452]
Since $(\tubes_1,Y_1)_\delta$ is broad with error $\lessapprox_\delta \delta^{-\eta}$ relative to $\tubes_\rho$, we have that for each $x\in E$, there are $\gtrapprox_\delta \mu_{\operatorname{fine}}$ tubes $T\in \tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)$ with $\angle(T,T_{\operatorname{stem}})\gtrapprox_\delta \delta^{\eta/\boldsymbol{\beta}}\rho$. Since each such tube intersects $T_{\operatorname{stem}}$ in a set of dimensions at most $\delta\times\delta\times \frac{\delta}{\delta^{\eta/\boldsymbol{\beta}}\rho}$, we conclude that there is a set $\mathcal{H} = \mathcal{H}(T_{\operatorname{stem}})\subset \tubes_1[T_\rho]$ with the following properties:
\begin{itemize}
\item $\#\mathcal{H}\gtrapprox_{\delta} (\mu_{\operatorname{fine}} \delta^{-1} c)(\delta^{\eta/\boldsymbol{\beta}}\rho) \delta^{2\eta}$.
\item Each $T\in \mathcal{H}$ intersects $P$, and exits $P$ through the ``long ends.''
\item Each $T\in \mathcal{H}$ satisfies $|B\cap Y'(T)| \gtrsim \delta^{2\eta}|B\cap T| \sim \delta^{2\eta}\tilde c \delta^2$, where $B$ is the ball of radius $\tilde c$ with the same center as $P$.
\end{itemize}
The second item follows from Definition \ref{twoScaleGrainsDecomp} Item (iv), plus the fact that $T\in \mathcal{H}$ implies that $T$ and $P$ are both associated to the same $\rho$ tube, and $Y(T)\cap  Y(P)\neq\emptyset$. The third item follows from the fact that the set $E$ from \eqref{defnE} was defined with respect to the shading $Y_{\operatorname{reg}}'$ (recall \eqref{bigOnTildeCBalls} for the definition of $Y_{\operatorname{reg}}'$).

[b0453]
As a consequence, using $a\in [\delta, \delta^{1-\eps_1}]$, $\tilde{c}=c\delta^{-\boldsymbol{\omega}/100}$, and \eqref{muFineIsBig},  we have
\[
\sum_{T\in \mathcal{H}}|B \cap Y'(T)| \gtrsim \Big(\mu_{\operatorname{fine}}\delta^{-1+2\eta +\eta/\boldsymbol{\beta}} c\rho \Big)\Big(\delta^{2\eta}\tilde c \delta^2\Big)\gtrsim \mu_{\operatorname{fine}}\delta^{\eta/\boldsymbol{\beta}+4\eta+\boldsymbol{\omega}/100 +\eps_1}(a\cdot \rho\tilde c\cdot \tilde c)\gtrsim \delta^{-\frac{1}{2}\boldsymbol{\omega}}(a\cdot \rho\tilde c\cdot\tilde c),
\]
where $B$ is the ball of radius $\tilde c$ with the same center as $P$. To ensure that the final inequality holds, we select $\eta\leq \boldsymbol{\beta}\boldsymbol{\omega}/100$ and $\eps_1\leq \boldsymbol{\omega}/100$.

[b0454]
We claim that by pigeonholing, we can select a prism $P^\dag\supset P$ (the larger prism on the right side of Figure \ref{longThinSlabFig}) of dimensions $2a\times 2\rho\tilde c\times\tilde c$ so that
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}}|P^\dag  \cap Y'(T)| \gtrsim \delta^{2\eta} \sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}} |P^{\dag}\cap T|  \gtrsim \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|,
\end{equation}
where ``$T\ \textrm{long end}\ P^\dag$'' means that $T$ exits $P^\dag$ through its long ends.

[b0455]
To verify this claim, note that for each tube $T\in \mathcal{H},$ there exists at least one $a\times \rho\tilde c\times\tilde c$ prism $P^\dag$ so that $T$ exits $P^\dag$ through its long end. On the other hand, there are only $\lesssim (\tilde c/c)^2 = \delta^{-\frac{1}{50}\boldsymbol{\omega}}$ essentially distinct prisms of dimensions $a\times \rho\tilde c\times\tilde c$ that contain $P$. The result now follows from pigeonholing. (Note that if $T$ exits a prism $P_1^\dag$ through its long ends, and if $P_2^\dag$ is comparable to $P_1^\dag$, then $T'$ exits the 2-fold thickening of $P_2^\dag$ through its long ends, where the 2-fold thickening is the prism obtained by increasing the two smaller dimensions of $P_2^\dag$ by a factor of 2. This is why the dimension of our prisms have increased to  $2a\times 2\rho\tilde c\times\tilde c$ at this step).

[b0456]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to the set $\mathcal{H}$ with the shading $P^\dag\cap Y'(T)$, $T\in\mathcal{H}$. We obtain a scale $\tilde\rho\in[\delta,1]$; a set $\mathcal{H}'\subset\mathcal{H}$ (each $T\in\mathcal{H}'$ exists $P^\dag$ through its long ends); a sub-shading of the shadings $\{P^\dag\cap Y'(T), T\in\mathcal{H}'\}$, which we will denote by $Y_{P^{\dag}}(T)$; and a balanced partitioning cover $\tubes^{\mathcal{H}}_{\tilde\rho}$ of $\mathcal{H}'$.

[b0457]
Note that $Y_{P^{\dag}}(T)\subset P^\dag\cap Y'(T),$
and the latter set is contained in a tube segment of dimensions comparable to $\delta\times\delta\times \tilde c$. In particular, $Y_{P^{\dag}}(T)$ is \emph{not} a $\delta^{O(\eta)}$ dense shading of $T$. However, Corollary \ref{coveringTubesBroadCor} guarantees that the shadings are ``relatively'' dense inside $T\cap P^\dag$, thus
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)|\gtrapprox_\delta \delta^{2\eta}\tilde c\delta^2(\#\mathcal{H}').
\end{equation}

[b0458]
Note that \eqref{lotsOfMassInsidePDag} remains true if the shading $P^\dag\cap Y'(T)$ on the LHS of \eqref{lotsOfMassInsidePDag}  is replaced by $Y_{P^{\dag}}(T)$, provided the RHS is weakened by an additional $\approx_\delta 1$ factor, i.e. we have
\begin{equation}\label{YPDagHasEnoughMass}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)| \gtrapprox_\delta \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|.
\end{equation}

[b0459]
We claim that
\begin{equation}\label{rhoDagBig}
\tilde\rho\geq\delta^{1-\boldsymbol{\omega}/100}.
\end{equation}
We verify this claim as follows. Each point $x\in P^\dag$ is contained in at most $(\tilde\rho/\delta)^2 (\tilde\rho)^{-2\boldsymbol{\beta}}$ of the shadings $\{Y_{P^\dag}(T),\ T\in\mathcal{H}\}$. Thus if \eqref{rhoDagBig} failed, then by \eqref{YPDagHasEnoughMass} we would have
\[
|P^\dag|\geq \Big|\bigcup_{T\in\mathcal{H}}P^\dag\cap Y_{P^\dag}(T)\Big|\gtrapprox_\delta \Big(\big(\frac{\tilde\rho}{\delta}\big)^2 (\tilde\rho)^{-2\boldsymbol{\beta}}\Big)^{-1}\Big(\delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|\Big)\gtrsim \delta^{-\frac{1}{8}\boldsymbol{\omega}}|P^\dag|,
\]
which is impossible. For the final inequality, we used the assumption that $\boldsymbol{\beta}\leq\boldsymbol{\omega}/100$.

[b0460]
By \eqref{mostMassPreservedInTildeHPrime} and pigeonholing, we can select $T_1\in\mathcal{H}'$ with $|Y_{P^\dag}(T_1)|\gtrapprox_\delta  \delta^{2\eta}\tilde c\delta^2$. Let $ T_{\tilde\rho}\in\tubes_{\tilde\rho}^{\mathcal{H}}$ be the (unique) $\tilde\rho$ tube with $T_1\in\mathcal{H}'[T_{\tilde\rho}]$. For each $x\in Y_{P^\dag}(T_1)$, the directions of the tubes in $\mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap centered at $\dir(T_{\tilde\rho})$. In particular, the intersection of each of these tubes with $P^\dag$ is contained in $P^\dag\cap N_{\tilde\rho\tilde c}(T_1)$; the latter set is contained in a $2a\times \tilde\rho\tilde c\times\tilde c$ prism; call this prism $\tilde P$---this is the green prism in Figure \ref{longThinSlabFig}. Note that since each $T\in\mathcal{H}'$ exits $P^\dag$ through its long ends, each of the tubes $T\in \mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ described above exit $\tilde P$ through its long ends.

[b0461]
Applying a standard Cordoba-type $L^2$ argument\footnote{In brief, we select a set of tubes $T'\in \mathcal{H}'$ that make angle $\sim \tilde\rho$ with $T_1$ and intersect $T_1$ at $\delta/\tilde\rho$ separated points; this latter collection of tubes, restricted to the $2a\times\tilde\rho\tilde c\times \tilde c$ prism described above, satisfies the Katz-Tao Convex Wolff Axioms with error $\lesssim 1$. Each of these tubes has a shading $Y'(T)\cap\tilde P$ that satisfies $|Y'(T)\cap\tilde P|\gtrsim \delta^{2\eta}\tilde c\delta^2$, and hence the union of these shadings is almost disjoint.}, we conclude that if we define
\begin{equation*}
\tubes_{\tilde P} = \{T\in \mathcal{H}'[T_{\tilde \rho}]\colon T\cap\tilde P\neq\emptyset,\ T\ \textrm{exits}\ \tilde P\ \textrm{through its long ends}\},
\end{equation*}
and define the shading $Y_{\tilde P}(T)=Y_{P^\dag}(T)\cap\tilde P$ (note if $T\in \tubes_{\tilde{P}}$, $T$ exists $\tilde{P}$ through its long ends, so $Y_{\tilde{P}}(T)= Y_{P^{\dag}}(T)$, we rename it to be $Y_{\tilde{P}}(T)$ just for notational convenience),
then the set
\[
Y(\tilde P) = \bigcup_{T\in \tubes_{\tilde P}} Y_{\tilde P}(T)
\]
satisfies $|Y(\tilde P)|\gtrsim \delta^{4\eta+4\eps_1}|\tilde P|$ (here the $\delta^{4\eps_1}$ loss comes from the fact that the prism $\tilde P$ is not a $\delta\times \tilde\rho\tilde c\times\tilde c$ prism, but rather a $2a\times \tilde\rho\tilde c\times\tilde c$ prism with $a\in [\delta, \delta^{1-\eps_1}]$). Furthermore, for each $x\in Y(\tilde P)$, the set of unit vectors $\{\dir(T)\colon T\in (\tubes_{\tilde P})_{Y_{\tilde P}}(x)\}$ is broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$-cap $B(\dir(\tilde P),\tilde\rho)$.

[b0462]
\medskip

[b0463]
\noindent {\bf Step 4.}
We summarize the conclusion from Step 3. Given a refinement $(\tubes_1,Y')_\delta$ of $(\tubes_1,Y_1)_\delta$ that satisfies $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$, we have located the following objects:
\begin{itemize}
	\item A scale $\tilde\rho$.
	\item A $2a\times\tilde\rho\tilde c\times\tilde c$ prism $\tilde P$ and a shading $Y(\tilde P)$ on this prism.
	\item A set of tubes $\tubes_{\tilde P}$ and a shading $Y_{\tilde P}(T)\subset Y'(T)\cap\tilde P$ on these tubes.
\end{itemize}
 These objects have the following properties:
\begin{itemize}
	\item Each $T\in\tubes_{\tilde P}$ exits $\tilde P$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}, Left.
	\item $Y(\tilde P) = \bigcup_{T\in\tubes_{\tilde P}}Y_{\tilde P}(T)$, and $|Y(\tilde P)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}|\tilde P|$.
	\item For each $x\in Y(P)$, the tubes in $(\tubes_{\tilde P})_{Y_{\tilde P}}(x)$ point in directions that are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap $B(\dir(\tilde P),\tilde\rho)$.
\end{itemize}

[b0464]
We will now iteratively apply the argument from Step 3. We begin by setting $(\tubes,Y')=(\tubes,Y_1)$ and $\tilde{\mathcal{P}}_0=\emptyset$. As long as $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$, we proceed as follows:
\begin{itemize}
\item  Apply the argument from Step 3.
\item Place the prism $\tilde P$ located in Step 3 into the multiset $\tilde{\mathcal{P}}_0$ (i.e. if the prism is already present, then we add another copy).
\item For each $T\in\tubes_{\tilde P}$, replace the shading $Y'(T)$ with $Y'(T)\backslash Y_{\tilde P}(T)$.
\end{itemize}
We repeat the above steps until $\sum |Y'(T)|<\frac{1}{2}\sum |Y_1(T)|$, at which point we halt.

[b0465]
Let us examine the output from the above procedure. First, we have
\begin{equation}\label{massBdTildeP}
\sum_{\tilde P\in\tilde{\mathcal{P}}_0}\sum_{T\in\tubes_{\tilde P}} |Y_{\tilde P}(T)| \geq\frac{1}{2}\sum_{T\in\tubes}|Y_1(T)|\gtrapprox_\delta \sum_{T\in\tubes}|Y(T)|.
\end{equation}

[b0466]
After dyadic pigeonholing, we can select a multiset $\tilde{\mathcal{P}}_1\subset \tilde{\mathcal{P}}_0$ so that each $\tilde P\in \tilde{\mathcal{P}}_1$ has a common value of $\tilde\rho$ (up to a factor of 2). Abusing notation slightly, we will denote this value by $\tilde\rho$. We will choose $\tilde{\mathcal{P}}_1$ so that the bound \eqref{massBdTildeP} (the first and final terms) remains true with $\tilde{\mathcal{P}}_1$ in place of $\tilde{\mathcal{P}}_0$.

[b0467]
For each $T\in\tubes_1$, define $Y_2(T) = \bigcup_{\tilde P} Y_{\tilde P}(T)$, where the union is taken over those $\tilde P\in\tilde{\mathcal P}_1$ with $T\in\tubes_{\tilde P}$. For notational consistency, define $\tubes_2=\tubes_1$. Then $(\tubes_2,Y_2)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$.

[b0468]
\medskip

[b0469]
\noindent {\bf Step 5.}
We will summarize the conclusion from Step 4. We have located the following objects:
\begin{itemize}
	\item A $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)_\delta$, which in turn is an $\approx_\delta 1$ refinement of $(\tubes,Y)_\delta$.
	\item A scale $\tilde\rho \geq\delta^{1-\boldsymbol{\omega}/100}$.
	\item A multiset $\tilde{\mathcal P}_1$ of $2a\times\tilde\rho\tilde c\times\tilde c$ prisms, and a shading $Y_1(\tilde P)$ on these prisms (In Step 4 this shading was called $Y(\tilde P)$). Note that the prisms in $\tilde{\mathcal P}_1$ might not be essentially distinct.
	\item For each prism $\tilde P\in\tilde{\mathcal{P}}_1$, a set of tubes $\tubes_{\tilde P}\subset \tubes_2$.
\end{itemize}
 These objects have the following properties:
\begin{itemize}
	\item[(a)] For each $\tilde P\in\tilde{\mathcal{P}}_1$, each $T\in\tubes_{\tilde P}$ exits $\tilde P$ through the long ends.
	\item[(b)] For each $\tilde P\in\tilde{\mathcal{P}}_1$, we have $Y_1(\tilde P) = \tilde P\cap \bigcup_{T\in\tubes_{\tilde P}}Y_2(T)$, and $|Y_1(\tilde P)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}|\tilde P|$.
	\item[(c)] For each $\tilde P\in\tilde{\mathcal{P}}_1$ and for each $x\in Y_1(\tilde P)$, the tubes in $(\tubes_{\tilde P})_{Y_2}(x)$ point in directions that are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap $B(\dir(\tilde P),\tilde \rho)$.
\end{itemize}
Let us compare the above items to Conclusion (C) of Lemma \ref{squareGrainsGetLonger}. We have that Items (i) and (iv) of Conclusion (C) are currently satisfied.  We will work towards satisfying the other Items.

[b0470]
First, the prisms in $\tilde{\mathcal P}_1$ might not be essentially distinct. This is not a minor failure fixable by a $\sim 1$ refinement, but instead a dramatic failure --- it is possible that a very large number of prisms from $\tilde{\mathcal P}_1$ are all pairwise comparable, or even identical. We can fix this problem by merging comparable $2 a \times\tilde\rho\tilde c\times\tilde c$ prisms in $\tilde{\mathcal P}_1$ into a single $4 a\times \tilde\rho(2\tilde c)\times(2\tilde c)$ prism. We will refer to this new, post-merger set of prisms as $\tilde{\mathcal{P}}_2$. Our shading $Y_2(\tilde P)$ on our newly constructed prisms is given by the union of the shadings of the corresponding prisms from $\tilde{\mathcal P}_1$, and the set $\tubes_{\tilde P}\subset\tubes_2$ is the union of the sets $\{\tubes_{\tilde P_1}\}$ from the corresponding prisms from $\tilde{\mathcal P}_1$.

[b0471]
Item (a) from the start of Step 5 might no longer hold for our newly constructed prisms $\tilde{\mathcal{P}}_2$, but this is a minor failure --- we can restore it by replacing each $4 a \times2\tilde\rho(2\tilde c)\times(2\tilde c)$ prism by the prism of dimensions $100  a\times 100\tilde\rho\tilde c\times 2\tilde c$ with the same center and axes (see Figure \ref{comparablePrismsBadExitFig}). Annoyingly, this might destroy the property that the prisms are essentially distinct, but this time, this is only a minor failure --- essential distinctness can be restored by a $\sim 1$ refinement of the prisms (this refinement induces a $\sim 1$ refinement of the shading $Y_2$ on $\tubes_2$). Denote the new set of prisms created through this process by $\tilde{\mathcal{P}}_3$. Abusing notation slightly, we will redefine the quantities $\tilde c,$ and $\tilde\rho$ and let $\tilde a=100a$ (increasing each by a $\sim 1$ multiplicative factor) so that the prisms in $\tilde{\mathcal{P}}_3$ still have dimensions $\tilde a\times\tilde \rho\tilde c\times\tilde c$.

[b0472]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.25]{comparable_prisms_bad_exit_clean}
 \put (17,60) {$\tilde P$}
 \put (29,62) {$\tilde P'$}
 \put (12,81) {$2\tilde P$}
\end{overpic}
\caption{The prisms $\tilde P$ and $\tilde P'$ are comparable, and thus both are replaced by a common $4 a\times \tilde\rho(2\tilde c)\times(2\tilde c)$ prism (which happens to be $2\tilde P$, i.e.~the 2-fold dilate of $\tilde P$). This creates a problem (circled in red): A tube (green) that exits the prism $\tilde P'$ through its long ends might fail to exit $2\tilde P$ through its long ends. However, this problem can be fixed by replacing the $4 a\times \tilde\rho(2\tilde c)\times(2\tilde c)$ prism by a slightly wider and thicker (but not taller) prism.
}
\label{comparablePrismsBadExitFig}
\end{figure}

[NEW a483706d3a30455c3]
The density in (b) survives the fixed enlargement. At $x$, the merged grain's fine incidences are the disjoint union of the original records by Step 4's shade deletion. Summing their cap bounds gives (c) because the radii agree up to constants. Boundedly many parallel tubes pass through $x$ by essential distinctness, so tube and direction counts are comparable.

[b0474]
\medskip

[b0475]
\noindent {\bf Step 6.}
In Step 5 we constructed a set $\tilde{\mathcal P}_3$ of essentially distinct $\tilde a\times\tilde\rho\tilde c\times\tilde c$ prisms, and a shading $Y_3$ on these prisms. We shall refer to this pair as $(\tilde{\mathcal P}_3,Y_3)_{\tilde a\times \tilde\rho \tilde c\times \tilde c}$. For each $\tilde P\in\tilde{\mathcal P}_3$, we have a set $\tubes_{\tilde P}\subset\tubes_2$; each of these tubes exits $\tilde P$ through its long ends.

[b0476]
Our current task is to further refine the pair $(\tilde{\mathcal P}_3,Y_3)_{\tilde a\times \tilde\rho \tilde c\times \tilde c}$ and $(\tubes_2,Y_2)_\delta$ to more closely match Conclusion (C) of Lemma \ref{squareGrainsGetLonger}.
Item (ii) of Conclusion (C) refers to a partitioning cover $\tubes_{\tilde \rho}$ of $\tubes'$. We will construct this as follows.  To begin, let $\{T_{\tilde\rho}\}$ be a set of $\tilde\rho$ tubes with the following properties:
\begin{itemize}
\item Every $\delta$ tube is contained in at least one tube from $\{T_{\tilde\rho}\}$.
\item For every $\tilde a\times\tilde\rho\tilde c\times\tilde c$ prism $\tilde P$, there is at least one $\tilde\rho$ tube $T_{\tilde\rho}\in  \{T_{\tilde\rho}\}$ with $\tilde P\subset T_{\tilde\rho}$ and $\angle(\dir(\tilde P),\dir(T_{\tilde \rho}))\leq 2\tilde\rho$.
\item The tubes in $\{ T_{\tilde\rho}\}$ are \emph{weakly} essentially distinct, in the following sense: for each fixed $T_{\tilde\rho}\in\{T_{\tilde\rho}\}$, there are $O(1)$ other tubes from $\{T_{\tilde\rho}\}$ that are comparable to $T_{\tilde\rho}$.
\end{itemize}

[b0477]
Next, by pigeonholing the set $\{T_{\tilde\rho}\}$ by a $O(1)$ factor, we can select a set $\tubes_{\tilde\rho}\subset\{T_{\tilde\rho}\}$ that is \emph{strongly} essentially distinct, in the following sense: for each pair of distinct tubes $T_{\tilde\rho},T_{\tilde\rho}'$ from $\tubes_{\tilde\rho}$, we have that $N_{100\tilde\rho}(T_{\tilde\rho})\cap N_{100\tilde\rho}(T_{\tilde\rho}')$ has diameter at most $1/2$, and in particular no $\delta$ tube can be contained in both $N_{100\tilde\rho}(T_{\tilde\rho})$ and  $N_{100\tilde\rho}(T_{\tilde\rho}')$. We will select the set $\tubes_{\tilde\rho}$ so that the following properties hold:

[b0478]
\begin{itemize}
	\item[(i)] If we define $\tubes_4$ to be the set of tubes $T\in\tubes_2$ contained in some $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, i.e. $\tubes_4=\bigcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\tubes_2[T_{\tilde\rho}]$, and define $Y_4$ to be the restriction of $Y_2$ to $\tubes_4$, then $(\tubes_4,Y_4)_\delta$ is a $\sim 1$ refinement of $(\tubes_2,Y_2)_\delta$.
	\item[(ii)] Similarly to the previous item, if we define $\tilde{\mathcal{P}}_4$ to be the set of prisms $\tilde P\in \tilde{\mathcal{P}}_3$ with the property that there exists $T_{\tilde\rho}\in\tubes_{\tilde\rho}$ with $\tilde P\subset T_{\tilde\rho}$ and $\angle(\dir(\tilde P),\dir(T_{\tilde \rho}))\leq 2\tilde\rho$, and define
		\begin{equation}\label{defnY4Shading}
		Y_4(\tilde P) = Y_3(\tilde P)\cap \bigcup_{T\in\tubes_{\tilde P}\cap\tubes_4}Y_4(T),
		\end{equation}
		then $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is a $\gtrsim 1$ refinement  of $(\tilde{\mathcal{P}}_3,Y_3)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.
\end{itemize}

[b0479]
\begin{itemize}
	\item[(a)] A consequence of Item (i) is that $\tubes_{\tilde\rho}$ is a partitioning cover of $\tubes_4$, and in fact more is true:  the sets $\{N_{100\tilde\rho}(T_{\tilde \rho})\colon T_{\tilde \rho}\in\tubes_{\tilde\rho}\}$ form a partitioning cover of of $\tubes_4$.
	\item[(b)] A consequence of Item (ii) is that for each $\tilde P\in \tilde{\mathcal{P}}_4$, there is a unique $T_{\tilde\rho}\in\tubes_{\tilde\rho}$ that satisfies the two properties $\tilde P\subset T_{\tilde \rho}$ and $\angle(\dir(\tilde P),\dir(T_{\tilde \rho}))\leq 2\tilde\rho$. This induces a partition
	\begin{equation}\label{mathcalP4Partition}
		\tilde{\mathcal{P}}_4=\bigsqcup_{\tubes_{\tilde \rho}} (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}.
	\end{equation}
	(C.f. Definition \ref{twoScaleGrainsDecomp}, Item (i).)
	\item[(c)] A consequence of Items (i) and (ii) is that if $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, $\tilde P\in (\tilde{\mathcal{P}}_4)_{T_{\tilde \rho}},$ and $T\in\tubes_{\tilde P}\cap\tubes_4,$ then $T\in\tubes_4[T_{\tilde\rho}]$. This is because $T$ exits $\tilde P$ through its long ends, and hence  $\angle(\dir(T),\dir(\tilde P))\leq 10\tilde\rho$.
\end{itemize}

[b0480]
Our next task is to estimate the quantity $\sum_{\tilde P\in\tilde{\mathcal{P}}_4}|\tilde P|$. Let $\tau_i$ be the scale from Step 2 satisfying $\delta^{\eps_1}\rho\leq\tau_i<\rho$. Since $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is $\gtrapprox_\delta \delta^{4\eta+4\eps_1}$ dense, we have
\begin{equation}\label{volumeLowerBoundSumOfGrains}
\begin{split}
\sum_{\tilde P\in\tilde{\mathcal{P}}_4}|\tilde P| & \lessapprox_\delta \delta^{-4\eta-4\eps_1} \sum_{\tilde P\in\tilde{\mathcal{P}}_4}|Y_4(\tilde P)|\\
&=\delta^{-4\eta-4\eps_1} \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\Big|\bigsqcup_{\tilde P\in(\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}}Y_4(\tilde P) \Big|\\
&\leq \delta^{-4\eta-4\eps_1} \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}} \Big|\bigcup_{T\in\tubes_4[T_{\tilde\rho}]}Y_4(T)\Big|\\
&\lesssim \delta^{-4\eta-4\eps_1} \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\Big( \mu_i^{-1} \sum_{T\in\tubes_1[T_{\tilde\rho}]}|Y_1(T)|\Big)\\
&= \delta^{-4\eta-4\eps_1}\mu_i^{-1}\sum_{T\in\tubes_1}|Y_1(T)|\\
& \lesssim   \delta^{-4\eta-4\eps_1}\mu_i^{-1}\sum_{T\in\tubes_2}|Y_2(T)|.
\end{split}
\end{equation}
For the third line we used \eqref{defnY4Shading}.  For the fourth line, we used the fact that each $\tilde\rho$ tube  contains some $\tau_i$-tube and Item (i) in Step 2. For the last line, we used \eqref{massBdTildeP} and the definition of $Y_2(T) = \bigcup_{\tilde P} Y_{\tilde P}(T)$.

[b0481]
\medskip

[b0482]
\noindent {\bf Step 7.}

[b0483]
We would like to show that after a suitable refinement, $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is a robustly $\delta^{\eps}$-dense  two-scale grains decomposition of $(\tubes_4,Y_4)_\delta$ wrt $\tubes_{\tilde \rho}$, in the sense of Definition \ref{twoScaleGrainsDecomp}. Currently, the biggest obstacle is Item (ii) from Definition \ref{twoScaleGrainsDecomp}. In particular, it need not be the case that the sets $\{Y_4(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}\}$ are pairwise disjoint.

[b0484]
We will fix this problem as follows. We claim that either Conclusion (A) of Lemma \ref{squareGrainsGetLonger} is true (and thus we are done), or there exists a refinement $(\tubes_5,Y_5)_\delta$ of $(\tubes_4,Y_4)$, and a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ with the following properties:
\begin{itemize}
	\item For each $T_\rho\in\tubes_\rho$, the sets $\{Y_5(\tilde P)\colon \tilde P\in(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}\}$ are pairwise disjoint (here $(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}} = \tilde{\mathcal{P}}_5 \cap (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}$; recall \eqref{mathcalP4Partition}).
	\item $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.
	\item The pair $(\tubes_5,Y_5)_\delta$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tubes_4,Y_4)_\delta$, where $\tubes_5 = \tubes_4$, and the shading $Y_5$ is given by
	\begin{equation}\label{defnOfY5Shading}
	Y_5(T)=Y_4(T)\cap\bigcup_{\substack{\tilde P\in (\tilde{\mathcal P}_5)_{T_{\tilde \rho}} \\ T\in\tubes_{\tilde P} \cap \tubes_4  }}Y_5(\tilde P),
	\end{equation}
	where $T_{\tilde\rho}$ is the unique $\tilde  \rho$ tube containing $T$.
	\item For each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, we have
	\begin{equation}\label{unionShadingY4EqualsY5}
		\bigcup_{T\in\tubes_5[T_{\tilde\rho}]}Y_5(T) = \bigsqcup_{\tilde P\in(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}}Y_5(\tilde P).
	\end{equation}
\end{itemize}

[b0485]
\noindent We will prove this claim in Step 8 below. Let us accept this claim for the moment.

[b0486]
The pair $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ and $(\tubes_5,Y_5)_\delta$ now satisfy Items (i), (ii), and (iv) from Definition \ref{twoScaleGrainsDecomp}. Items (i) and (ii) are immediate. We can verify Item (iv) as follows: If $T$ and $\tilde P$ are associated to a common $\rho$ tube, and if $Y_5(T)\cap Y_5(\tilde P)\neq\emptyset$, then we must have $T\in\tubes_4\cap\tubes_{\tilde P}$, and hence we have that $T$ exits $\tilde P$ through its long end, and also $Y_5(T)\cap\tilde P\subset Y_5(\tilde P)$ (this follows from the definition of the shading $Y_5$ from \eqref{defnOfY5Shading}), as desired.

[b0487]
It remains to obtain Item (iii) from Definition \ref{twoScaleGrainsDecomp}. By dyadic pigeonholing, there is a number $\mu$; a set $\tubes_{\tilde\rho}'$; and an $\approx_\delta1$ refinement $(\tubes_6,Y_6)_\delta$ of $(\tubes_5,Y_5)_\delta$ so that the following holds:
\begin{itemize}
	\item $\tubes_{\tilde\rho}'$ is a balanced partitioning cover of $\tubes_6$.
	\item For each $T_{\tilde\rho}\in\tubes_{\tilde\rho}'$ and each $x\in\bigcup_{T\in\tubes_6[T_{\tilde\rho}]}Y_6(T)$, we have $\#\big((\tubes_6[T_{\tilde\rho}])_{Y_6}(x)\big)\sim\mu$.
\end{itemize}

[b0488]
Let $\tilde{\mathcal{P}}_6 = \bigcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}$ and let $Y_6(\tilde P)\subset Y_5(\tilde P)$ be the shading so that \eqref{unionShadingY4EqualsY5} continues to hold with $(\tubes_6,Y_6)_\delta$ in place of  $(\tubes_5,Y_5)_\delta$, and $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ in place of $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.

[b0489]
The triple $(\tubes_6,Y_6)_\delta$, $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$, and $\tubes_{\tilde\rho}$ continue to satisfy Items (i), (ii), and (iv) from Definition \ref{twoScaleGrainsDecomp}. To verify Item (iii), we need to estimate the density of the shading on $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$. From \eqref{volumeLowerBoundSumOfGrains}, we have
\begin{equation}\label{upperBdSumVolumePrisms}
\sum_{\tilde P \in\tilde{\mathcal{P}}_6}|\tilde P|\lessapprox_\delta \delta^{-4\eta-4\eps_1}\mu_i^{-1}\sum_{T\in\tubes_2}|Y_2(T)|.
\end{equation}

[b0490]
Note that $\mu\lesssim\mu_i \delta^{-2\eps_1}$ (recall that $\mu_i$ is the multiplicity associated to scale $\tau_i$, which was chosen in Step 6). Thus we can compute
\begin{equation}\label{lowerBdOnMassOfShading}
\begin{split}
\sum_{\tilde P \in\tilde{\mathcal{P}}_6}|Y_6(\tilde P)| & = \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}\Big| \bigsqcup_{\tilde P \in(\tilde{\mathcal{P}}_6)_{T_{\tilde\rho}}}Y_6(\tilde P)\Big|\\
& = \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}\Big| \bigcup_{T\in\tubes_6[T_{\tilde\rho}]}Y_6(T)\Big|\\
& \gtrsim \sum_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}\Big(\mu^{-1}\sum_{T\in\tubes_6[T_{\tilde\rho}]}|Y_6(T)|\Big)\\
& \gtrsim \mu_i^{-1} \delta^{2\eps_1} \sum_{T\in\tubes_6}|Y_6(T)|\\
& \gtrapprox_\delta \mu_i^{-1}\delta^{\eps_2+2\eps_1} \sum_{T\in\tubes_6}|Y_2(T)|.
\end{split}
\end{equation}

[b0491]
Comparing \eqref{upperBdSumVolumePrisms} and \eqref{lowerBdOnMassOfShading}, we conclude that $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$  is $\gtrapprox_\delta\delta^{4\eta+6\eps_1+\eps_2}\geq\delta^{2\eps_2}$ dense. We now select $\eps_2$ sufficiently small (depending on $\eps$) so that this quantity is $\geq\delta^{\eps}$. We conclude that Conclusion (C) of Lemma \ref{squareGrainsGetLonger} holds.

[b0492]
This concludes the proof of Lemma \ref{squareGrainsGetLonger}, except that we must still prove the Claim stated at the beginning of Step 7. We will do this below.

[b0493]
\medskip

[b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.

[b0495]
Using Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading), we may select a $\gtrsim 1$ refinement $(\tilde{\mathcal P}',Y')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ with the property that each shading $Y'( \tilde P),\ \tilde P\in \tilde{\mathcal{P}}'$ is regular (recall Definition \ref{regularShading}) and satisfies $|Y'(\tilde P)|\gtrapprox_\delta  \delta^{4\eta+4\eps_1}|\tilde P|$.

[b0496]
After dyadic pigeonholing, we may suppose there exists a number $\nu$ and a $\gtrapprox_\delta$ refinement $(\tilde{\mathcal P}'',Y'')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal P}',Y')_{\tilde a \times \tilde\rho\tilde c\times\tilde c}$ so that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$ and each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}}Y''(\tilde P)$, we have
$\#((\tilde{\mathcal{P}}''_{T_{\tilde \rho}})_{Y''}(x))\sim\nu$.

[b0497]
First, we will consider the case where
\begin{equation}\label{nuGeqDeltaEps2}
\nu \geq \delta^{-\eps_2}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{squareGrainsGetLonger} is true for a suitably chosen value of $\alpha$.  Observe that the prisms in $((\tilde{\mathcal{P}}')_{T_{\tilde \rho}})_{Y'}(x)$ are essentially distinct, and they all satisfy $\angle(\dir(T_{\tilde \rho}),\dir(\tilde P))\leq 2\tilde \rho$. Furthermore, they all (by definition) pass through the common point $x$. Thus for each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_ {\tilde \rho}}}Y''(\tilde P)$, there must exist a pair of prisms $\tilde P,\tilde P'$ from this set with
\[
\angle\big(\Pi(\tilde P^{T_{\tilde \rho}}),\ \Pi\big((\tilde P')^{T_{\tilde \rho}}\big)\big)\gtrsim \nu^{1/2}   (\tilde a/(\tilde \rho \tilde c)).
\]
(For comparison, $\Pi(\tilde P^{T_{\tilde \rho}})$ and $\Pi\big((\tilde P')^{T_{\tilde \rho}}\big)$ are defined up to uncertainty $\tilde a/ ( \tilde \rho \tilde c )$ ).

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

[b0499]
But this means that after refining $(\tubes_4,Y_4)_\delta$ by an $\approx_\delta 1$ factor, there is a pair $(\tubes_4',Y_4')_\delta$ so that for each $x\in\bigcup_{T\in\tubes_4'}Y_4'(T)$, we have
\begin{equation}\label{tubesIntersectWithBallLowerBd}
\Big|B(x, \nu^{1/2}\tilde a)\cap\bigcup_{T\in\tubes}Y(T)\Big|\gtrapprox_\delta \delta^{O(\eta+\eps_1)}|B(x, \nu^{1/2}\tilde a )|.
\end{equation}
By Corollary \ref{corOfInflateTubesToSlabsLem} (and using \eqref{nuGeqDeltaEps2}), we conclude that Conclusion (A) holds, provided $\alpha\leq \boldsymbol{\omega}\eps_2/2$, and provided $\eps_1$ and $\eta$ are selected sufficiently small (depending on $\boldsymbol{\omega},\eps_2,$ and the implicit constant on the RHS of \eqref{tubesIntersectWithBallLowerBd}).

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


## Obligations

### O-proof:new:aspect-ratio-propositions

Is the proof of the new unit `new:aspect-ratio-propositions` (operation above) a complete and correct proof of its statement?

### O-proof:new:identity-aspect-ratio

Is the proof of the new unit `new:identity-aspect-ratio` (operation above) a complete and correct proof of its statement?

### O-proof:new:prism-density-transfer

Is the proof of the new unit `new:prism-density-transfer` (operation above) a complete and correct proof of its statement?

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:initial-broad-scale

Is the proof of the new unit `new:initial-broad-scale` (operation above) a complete and correct proof of its statement?

### O-patch:tubeTricotProp

Is the proof of `tubeTricotProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:initial-grain-data

Is the proof of the new unit `new:initial-grain-data` (operation above) a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:squareGrainsGetLonger

Is the proof of `squareGrainsGetLonger` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block a10a1f8234968585a of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a10a1f8234968585a]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of parallelepipeds of John dimensions comparable to $a,b,1$, congruent $a\times b\times2$ prisms if $\rho>\delta$.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, we have
\begin{equation}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell\ell^\prime(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
At $\rho=\delta$ the identity cover has $\ell^\prime\lesssim1$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aace6a1417e001ad7]
\label{aLLbProp}
In Proposition \ref{PropALLbPropGen} at $\rho=\delta$, $\tubes_\rho=\tubes$, (B) holds as stated and (A) gives
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aace6a1417e001ad7]
\label{aLLbProp}
In Proposition \ref{PropALLbPropGen} at $\rho=\delta$, $\tubes_\rho=\tubes$, (B) holds as stated and (A) gives
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:PropALLbPropGen@b0142

The kept passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a10a1f8234968585a of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a10a1f8234968585a]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of parallelepipeds of John dimensions comparable to $a,b,1$, congruent $a\times b\times2$ prisms if $\rho>\delta$.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, we have
\begin{equation}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell\ell^\prime(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
At $\rho=\delta$ the identity cover has $\ell^\prime\lesssim1$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:PropALLbPropGen@b0143

The kept passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a10a1f8234968585a of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0150]
\noindent {\bf Situation 2.}
Suppose that for each $P\in\mathcal{P}$, we have $\CKT(\mathcal{P}[N_b(P)])\leq K,$ for some $K\geq 1$. This means that the Katz-Tao Convex Wolff constant of $\mathcal{P}$ might be large, but if we restrict attention to those prisms $\mathcal{P}'$ contained inside a tube of diameter $b$, then the Katz-Tao Convex Wolff constant of $\mathcal{P}'$ is small (this is the setup for Item (B) of Proposition \ref{aLLbProp}). Then for each $\rho\in[a,b]$ and $P\in\mathcal{P}$ we have
$
\#\mathcal{P}[N_\rho(P)]\lesssim K \frac{\rho\cdot b\cdot 1}{a\cdot b\cdot 1} =K\frac{\rho}{a},
$
and hence $D\lesssim K^{1/2}.$


### O-ref:aLLbProp@b0219

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:PropALLbPropGen@b0239

The kept passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a10a1f8234968585a of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0259 of `tubeTricotProp`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block a4ae6b73099a38e52 of `weakerPropEquivDE`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[a4ae6b73099a38e52]
In case (C) apply Proposition \ref{aLLbProp}(B) with loss $\zeta_2\omega/200$, taking $\zeta_3$ and $\eta$ sufficiently small. The aspect condition gives an improvement in the scale exponent of at least $\zeta_2\omega/200$. Its population factor is $((\#\tubes)^{1/2}|T|)^\sigma$ for the retained family. The comparison with \eqref{desiredOmegaOmegaPrimeVolumeBd} in the preceding case applies here with the same $\delta^{O(\eta)}$ population loss.


### O-ref:aLLbProp@b0279

The kept passage below (block b0279 of `weakerPropEquivDE`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aace6a1417e001ad7 of `new:identity-aspect-ratio`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0279]
If the prisms in $\mathcal{W}$ are flat, in the sense that they are comparable to $a\times b\times 1$ prisms with $a\leq\delta^{\zeta_5}b$, then we can apply Proposition \ref{aLLbProp}(A) with $\eps_3 = \zeta_5\omega'/2$ to conclude that
\begin{equation}\label{conclusionStep4Flat}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{\omega'+\eps_3}\Big(\frac{b}{a}\Big)^{\omega'} (m')^{-1}(\#\tubes')|T|\big((m')^{-3/2}(\ell') (\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
&\gtrapprox \delta^{\omega'-\frac{\zeta_5\omega'}{2}+2\eta}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{split}
\end{equation}
In the second inequality, we used the fact that $\#\tubes'\geq \delta^{\eta}\#\tubes$; $\ell':=\FS(\tubes')\lessapprox \delta^{-\eta}$; $m':=\CKT(\tubes')\leq m$; and $\sigma\leq 2/3$. We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_5\omega}{4} \leq\frac{\zeta_5\omega'}{4}  $ and $\eta>0$ is chosen sufficiently small.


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


### O-ref:findingBroadScale@b0367

The kept passage below (block b0367 of `frame:7.2`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block ae56d8489e8658d8e of `new:initial-broad-scale`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingBroadScale`:

[REMOVED b0352]
\begin{lem}\label{findingBroadScale}
Let $\delta>0$ and let $(\tubes,Y)_\delta$ be a pair of $\delta$ tubes and their associated shading. Then at least one of the following must occur:
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\begin{equation}\label{goodConclusionR1R2Scale}
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrapprox_\delta \delta^{\boldsymbol{\omega}/2} \sum_{T\in\tubes}|Y(T)|.
		\end{equation}

	\item[(B)] There is a scale $\rho\in[\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}],$ a $\approx_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)$, and a balanced partitioning cover $\tubes_\rho$ of $\tubes$, so that  $(\tubes',Y')_\delta$ is broad with error $O(1)$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{lem}

New text of `findingBroadScale`:

[NEW ae56d8489e8658d8e]
\label{findingBroadScale}
A shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement with a balanced partitioning $\rho$-cover relative to which it is broad with subpower error, for $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.

Kept passage:

[b0367]
Given a pair $(\tubes,Y)_\delta$, Lemma \ref{findingBroadScale} allows us to find a set $\tubes_\rho$ for which the pairs $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ are broad. The next result says that under suitable hypotheses, $\tubes_\rho$ will factor $\tubes$ with respect to the Frostman Slab Wolff axioms. The precise statement is as follows.


### O-ref:findingBroadScale@b0397

The kept passage below (block b0397 of `frame:7.3`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block ae56d8489e8658d8e of `new:initial-broad-scale`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingBroadScale`: printed under the first obligation for this label.)

Kept passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-ref:existsTwoScaleGrainsLem@b0399

The kept passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a0acd62f7195b5295 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

Old text of `existsTwoScaleGrainsLem`:

[REMOVED b0398]
\begin{lem}\label{existsTwoScaleGrainsLem}
Suppose that $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is true and let $\eps>0$. Then there exists $\alpha,\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.

\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
\end{equation}

\item[(C)] There exist the following:
\begin{itemize}
	\item A scale $\rho\in [\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}]$.
	\item A $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A balanced partitioning cover $\tubes_\rho$ of $\tubes'$.
	\item Numbers $\delta\leq b\leq c$ with $b/c=\rho$ and $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$.
	\item A pair $(\mathcal{P},Y)_{\delta \times b\times c}$.
\end{itemize}
So that the following holds:
\begin{itemize}
	\item[(i)] $(\tubes',Y')_\delta$ is broad with error $\leq\delta^{-\eps}$ relative to the cover $\tubes_\rho$.
	\item[(ii)]$(\mathcal{P},Y)_{\delta \times b\times c}$ is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho$.
\end{itemize}
\end{itemize}
\end{lem}

New text of `existsTwoScaleGrainsLem`:

[NEW a0acd62f7195b5295]
\label{existsTwoScaleGrainsLem}
Assume $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For every $\eps>0$ there are $\alpha,\eta,\kappa>0$ so that, for a $\delta^\eta$-dense input $(\tubes,Y)_\delta$ with $\CKT,\FS\leq\delta^{-\eta}$, either (A) the volume bound \eqref{volumeLowerBoundConclusionA} holds, or (C) a $\delta^\eps$ refinement, a cover and grains meet the input conditions of the three moves in Section \ref{movesParallelStructureSec}, with tolerance $\eps$ and $a=\delta$.

Kept passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-ref:existsTwoScaleGrainsLem@b0400

The kept passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a0acd62f7195b5295 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-ref:existsTwoScaleGrainsLem@b0402

The kept passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a0acd62f7195b5295 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


### O-frame:replaceGrainsWLongerEnsureLargeC@b0421

The fixed passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0433]
\begin{lem}\label{replaceGrainsWLongerEnsureLargeC}
We assume the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} from Section \ref{movesParallelStructureSec}. Then at least one of the following must hold.


\begin{itemize}
	\item[(A)] Conclusion (A) of the common setup for Moves \#1, \#2, \#3.
	\item[(B)] Conclusion (B) of the common setup for Moves \#1, \#2, \#3. In addition,
		\begin{itemize}
			\item[(iv)]
				\itemizeEqnVSpacing
				\begin{equation}
				 c \geq \delta^{\boldsymbol{\zeta}} \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes_\delta}.
				\end{equation}
		\end{itemize}

	\item[(C)] Conclusion (C) of the common setup for Moves \#1, \#2, \#3. In addition,
	\begin{itemize}
		\item[(v)] $\tilde a=\delta,$ $\tilde\rho=\rho$, and $\tilde c\geq \delta^{-\boldsymbol{\zeta}}c$.
	\end{itemize}
\end{itemize}
\end{lem}

Fixed passage:

[b0421]
\begin{center}
\begin{tabular}{ | m{0.9cm} | m{1.9cm} | m{6cm}| m{6cm}| }
 \hline
{\bf Move} & {\bf Lemma} & {\bf Conclusion (B), Item (iv)} & {\bf Conclusion (C), Item (v)} \\
\hline
\#1 & \ref{replaceGrainsWLongerEnsureLargeC} & $c \geq \delta^{\boldsymbol{\zeta}} (\rho/\delta)\ (\#\tubes_\rho / \#\tubes_\delta)$ & $\tilde c\geq \delta^{-\boldsymbol{\zeta}}c$, $\tilde a=\delta,$ and $\tilde\rho=\rho$ \\
\hline
\#2 & \ref{squareGrainsGetLonger}  & $\rho\leq \delta^{\boldsymbol{\omega}/100}$ & $\tilde c\geq \delta^{-\boldsymbol{\omega}/100}c $ \\
\hline
\#3 & \ref{WiderGrainsSmallCKT}  & $\CKT^{\operatorname{loc}}(\mathcal{P}')\leq \delta^{-\boldsymbol{\zeta}}$ & $\tilde\rho\geq \delta^{-\boldsymbol{\zeta}/1000}\rho $ and $\tilde c\geq c$ \\
\hline
\end{tabular}
\end{center}


### O-ref:PropALLbPropGen@b0607

The kept passage below (block b0607 of `refinedInductionOnScaleProp`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a10a1f8234968585a of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

`WiderGrainsSmallCKT` is defined in block b0502 of `WiderGrainsSmallCKT` (Lemma 8.3), statement:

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

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N2.2), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-slab-overlap` (Lemma N1.2), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

`coveringTubesBroadCor` is defined in block b0347 of `coveringTubesBroadCor` (Corollary 7.10), statement:

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

`discussionOfDRemark` is defined in block b0148 of `frame:5` (Section 5), fixed:

[b0148]
\begin{rem}\label{discussionOfDRemark}
If $\mathcal{P}$ is non-empty, then by selecting $\rho=a$ we see that the quantity $D = D(\mathcal{P})$ from \eqref{defnOfD} is always $\gtrsim 1$. In general, $D$ can be as large as $(b/a)^{1/2}$: when $\rho=b$, it is possible for about $(b/a)^3$ essentially distinct $a\times b\times 1$ prisms to fit inside the $b$ tube $N_b(P)$. If this happens, then the RHS of \eqref{defnOfD} becomes $\frac{ab}{b^2}(b/a)^{3/2}=(b/a)^{1/2}$. However, there are several important situations where we can guarantee that $D$ has size roughly 1. We describe three of these below.
\end{rem}

`factoringConvexSetsProp` is defined in block a2f91e824c32cd24d of `new:assigned-convex-factoring` (Proposition N1.6), statement:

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

`frostmanSlabTransitiveUnderCovers` is defined in block ab34de0b6c743b4ad of `new:tube-slab-transitivity` (Lemma N1.7), statement:

[ab34de0b6c743b4ad]
\label{frostmanSlabTransitiveUnderCovers}
Let $W$ be a convex body in $\RR^3$ of diameter at most $10$. Let $\mathcal U,\mathcal V$ be families of $\delta$-tubes and $\rho$-tubes in $W$, respectively, with $\mathcal U\prec\mathcal V$ and $\#\mathcal U[V]\leq K(\#\mathcal U)/(\#\mathcal V)$ for all $V$. Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal U^W)\lessapprox_\delta K\,\FS(\mathcal V^W)\sup_{V}\FS(\mathcal U^V).
\end{equation}

`grainsDecompFromBroadCor` is defined in block b0395 of `grainsDecompFromBroadCor` (Corollary 7.17), statement:

[b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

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

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`squareGrainsGetLonger` is defined in block b0437 of `squareGrainsGetLonger` (Lemma 8.2), statement:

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

`volumeLowerBoundConclusionA` is defined in block b0407 of `frame:7.4` (Section 7.4), fixed:

[b0407]
\medskip
\noindent\fbox{
    \parbox{\textwidth}{
    \noindent {\bf Common setup for Moves \#1, \#2, \#3: Conclusion (A).}
		\begin{equation}\label{volumeLowerBoundConclusionA}
		\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
		\end{equation}
    }
}
In Inequality \eqref{volumeLowerBoundConclusionA}, $\kappa,\alpha>0$ are the quantities from the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} described above.

## Statements the kept paragraphs of the patched proofs cite

`bigVolOrFactorFrostmanSlabLem`, block b0368 of `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14):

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

`corOfInflateTubesToSlabsLem`, block b0252 of `corOfInflateTubesToSlabsLem` (Corollary 5.19):

[b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}
