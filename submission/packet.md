# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Retire the routes and the translation lemma the signed proof no longer uses
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 37abf5b1e662e8be3d64b9c5f6d14b93efc74e1dc34e26db71ba92d18c2896de (depth 3), 1936 lines, 36 pages
- resulting state: a68c7e32ade311baa3e1c08fa73f452d2d2d4dca382a099bc59e9fc294165137 (depth 4), 1242 lines, 23 pages
- cut: 694 lines (an entry must cut at least 54, one page)
- obligations: 48

## Operations

### Operation 1: remove `corOfInflateTubesToSlabsLem` (Corollary 5.19)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 0 proof blocks (10 lines).

[REMOVED b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}


### Operation 2: remove `broadnessUnion` (Lemma 7.12)

Submitter's reason (a hint, never evidence): Replaced by the signed proof.

Removed: the statement below and its 0 proof blocks (4 lines).

[REMOVED b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}


### Operation 3: remove `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 3 proof blocks (33 lines).

[REMOVED b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}


### Operation 4: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 5: remove `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 11 proof blocks (69 lines).

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}


### Operation 6: remove `findingBroadScale` (Lemma 7.11)

Submitter's reason (a hint, never evidence): Not cited by any kept statement or proof. b0397 only introduces the old statement of Lemma 7.18 ("The precise statement is as follows"); the parent state already removed that statement and its proof, so the sentence introduces nothing that is used. b0367 is navigation.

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


### Operation 7: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Not cited by any kept statement or proof. Its only remaining mention in a proof-like position is the informal sketch b0369-b0372 ("In brief, the proof is as follows") of Lemma 7.14; the parent state already removed Lemma 7.14's statement and all 16 of its proof blocks, so that sketch now precedes no proof. b0248 and b0251 are remarks on its exponent.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### Operation 8: remove `new:cordoba-overlap` (Lemma N1.1)

Submitter's reason (a hint, never evidence): No retained derivation needs the general slab overlap estimate once the transverse lemma counts line-anchored overlaps directly.

Removed: the statement below and its 1 proof blocks (11 lines).

[REMOVED a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}


### Operation 9: remove `new:clipped-slab-stopping` (Proposition N1.4)

Submitter's reason (a hint, never evidence): Not cited by any kept statement or proof. Its only remaining mention in a proof-like position is the informal sketch b0369-b0372 ("In brief, the proof is as follows") of Lemma 7.14; the parent state already removed Lemma 7.14's statement and all 16 of its proof blocks, so that sketch now precedes no proof. b0103, b0115 and b0188 are overview remarks.

Removed: the statement below and its 3 proof blocks (29 lines).

[REMOVED acda82626cf873046]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $\lambda H\ge4$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover by subsets of any specified convex container $R\subset B(0,1)$ factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.


### Operation 10: remove `isolatePrismsBroad` (Lemma 5.15)

Submitter's reason (a hint, never evidence): No active proof invokes this historical auxiliary result.

Removed: the statement below and its 1 proof blocks (22 lines).

[REMOVED b0191]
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


### Operation 11: remove `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): No step of the proof of Theorem 1.1 uses this proposition. Its only use in the paper is Corollary grainsDecompFromBroadCor, removed in this same entry, which no kept statement or proof cites. The passages that still mention it (b0392-b0394, b0396, b0704, b0706, b0745) are remarks and overview of the removed grains route.

Removed: the statement below and its 7 proof blocks (43 lines).

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}


### Operation 12: remove `grainsDecompFromBroadCor` (Corollary 7.17)

Submitter's reason (a hint, never evidence): Not cited by any kept statement or proof. b0397 only introduces the old statement of Lemma 7.18 ("The precise statement is as follows"); the parent state already removed that statement and its proof, so the sentence introduces nothing that is used. b0392 and b0396 are remarks about this corollary.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}


### Operation 13: remove `new:planes` (Lemma N1.5)

Submitter's reason (a hint, never evidence): No active proof invokes this historical auxiliary result.

Removed: the statement below and its 7 proof blocks (58 lines).

[REMOVED a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}


### Operation 14: remove `grainsDecompProp` (Proposition A.4)

Submitter's reason (a hint, never evidence): No active proof invokes this historical auxiliary result.

Removed: the statement below and its 0 proof blocks (22 lines).

[REMOVED b0713]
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


### Operation 15: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 16: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 17: remove `new:translate` (Lemma N2.1)

Submitter's reason (a hint, never evidence): No active proof invokes this translation lemma: the sticky step in the signed proof draws its random shifts directly.

Removed: the statement below and its 1 proof blocks (24 lines).

[REMOVED ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).


### Operation 18: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): No active proof invokes it; its only user PropALLbPropGen is removed in this entry.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 19: remove `new:single-scale-translations` (Lemma N3.3)

Submitter's reason (a hint, never evidence): No kept statement or proof cites this two-line restatement of the translation lemma (removed here too); no fixed passage refers to its label.

Removed: the statement below and its 1 proof blocks (6 lines).

[REMOVED a868f84a5a1e794fb]
\label{singleScaleTranslations}
Let $\eps>0$, $0<\delta\le\rho\le1$, and let $\tubes_1,\dots,\tubes_K$, $K\le\delta^{-10}$, be lists of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. Some $\lceil\rho^2/(M\delta^2)\rceil$ translations $A\in\mathfrak A_\rho$ map each $\tubes_j$ to a multiset $\bigsqcup_AA(\tubes_j)$ with $\CKT\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j)$.


### Operation 20: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): A simpler choice of g: g=min(1,omega/2) with no cap by 4 sigma. Where sigma-g/4<0 in the fixed passages b0033, b0034, the convention of Theorem zeroRate (D(sigma,omega)=D(0,omega) for sigma<0) applies, and D(0,omega) holds for all omega.

Removed by this operation (1 blocks):

[REMOVED aa943da66991ee3c6]
Theorem \ref{zeroRate} gives $\cD(\sigma,0)$. Use monotonicity in the rate with $g=\min(1,\omega/2,4\sigma)$ for $\sigma>0$ and $g(0,\omega)=\min(1,\omega/2)$. Then $\sigma-g/4\ge0$ for $\sigma>0$, and $\cD(0,\omega)$ holds for all $\omega$.


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW a4d8cca66082b261b]
Theorem \ref{zeroRate} gives $\cD(\sigma,0)$. Choose $g(\sigma,\omega)=\min(1,\omega/2)$ and use monotonicity in the rate.


## Obligations

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-frame:slabWolffFactoring@b0103

The fixed passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED acda82626cf873046]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $\lambda H\ge4$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover by subsets of any specified convex container $R\subset B(0,1)$ factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

Fixed passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-frame:findingSlabsLem@b0115

The fixed passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED acda82626cf873046]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $\lambda H\ge4$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover by subsets of any specified convex container $R\subset B(0,1)$ factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

Fixed passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-frame:slabWolffFactoring@b0115

The fixed passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED acda82626cf873046]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $\lambda H\ge4$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover by subsets of any specified convex container $R\subset B(0,1)$ factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

Fixed passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-frame:PropALLbPropConclusionBEstimate@b0139

The fixed passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-frame:eq: 5.1@b0139

The fixed passage below (block b0139 of `frame:5`) refers to `eq: 5.1`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-frame:aLLbProp@b0140

The fixed passage below (block b0140 of `frame:5`) refers to `aLLbProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-frame:PropALLbPropGen@b0142

The fixed passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

Fixed passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-frame:aLLbProp@b0142

The fixed passage below (block b0142 of `frame:5`) refers to `aLLbProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-frame:PropALLbPropGen@b0143

The fixed passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

Fixed passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-frame:aLLbProp@b0143

The fixed passage below (block b0143 of `frame:5`) refers to `aLLbProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-frame:aLLbProp@b0150

The fixed passage below (block b0150 of `frame:5`) refers to `aLLbProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0150]
\noindent {\bf Situation 2.}
Suppose that for each $P\in\mathcal{P}$, we have $\CKT(\mathcal{P}[N_b(P)])\leq K,$ for some $K\geq 1$. This means that the Katz-Tao Convex Wolff constant of $\mathcal{P}$ might be large, but if we restrict attention to those prisms $\mathcal{P}'$ contained inside a tube of diameter $b$, then the Katz-Tao Convex Wolff constant of $\mathcal{P}'$ is small (this is the setup for Item (B) of Proposition \ref{aLLbProp}). Then for each $\rho\in[a,b]$ and $P\in\mathcal{P}$ we have
$
\#\mathcal{P}[N_\rho(P)]\lesssim K \frac{\rho\cdot b\cdot 1}{a\cdot b\cdot 1} =K\frac{\rho}{a},
$
and hence $D\lesssim K^{1/2}.$


### O-frame:cordobaEstimate@b0159

The fixed passage below (block b0159 of `frame:5.1`) refers to `cordobaEstimate`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Fixed passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-frame:cordobaLem@b0159

The fixed passage below (block b0159 of `frame:5.1`) refers to `cordobaLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Fixed passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-frame:EiffF@b0185

The fixed passage below (block b0185 of `frame:5.2`) refers to `EiffF`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

Fixed passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-frame:slabWolffFactoring@b0188

The fixed passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED acda82626cf873046]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $\lambda H\ge4$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover by subsets of any specified convex container $R\subset B(0,1)$ factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

Fixed passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-frame:EiffF@b0195

The fixed passage below (block b0195 of `frame:5.2`) refers to `EiffF`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

Fixed passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-frame:isolatePrismsBroad@b0195

The fixed passage below (block b0195 of `frame:5.2`) refers to `isolatePrismsBroad`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0191]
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

Fixed passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-frame:aLLbProp@b0219

The fixed passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-frame:PropALLbPropGen@b0239

The fixed passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

Fixed passage:

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}


### O-frame:betterBoundPlanks@b0248

The fixed passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

Fixed passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-frame:inflateTubesToSlabsLem@b0248

The fixed passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

Fixed passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-frame:inflateTubesToSlabsLem@b0251

The fixed passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

Fixed passage:

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.


### O-frame:aLLbProp@b0258

The fixed passage below (block b0258 of `frame:6`) refers to `aLLbProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0258]
When $\eps<\omega$, the conclusion of Theorem \ref{WZThm52} gives a volume estimate that is superior to the volume estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. However, the hypotheses of Assertion $\cE(\sigma,\omega)$ are weaker. The next result says that for every collection $\tubes$ of tubes that satisfies the Frostman Convex Wolff axioms, at least one of the following must occur:
\begin{itemize}
	\item[(A)] $\tubes$ satisfies the hypothesis of Theorem \ref{WZThm52}. This is good, provided we select $\eps<\omega$.
	\item[(B)] At a suitable scale, $\tubes$ satisfies the Katz-Tao Convex Wolff axioms with error roughly 1. This is good, if we know that $\cD(\sigma,\omega_1)$ is true for some $\omega_1<\omega.$
	\item[(C)] At a suitable scale, $\tubes$ is factored by flat rectangular prisms, and thus satisfies the hypotheses of Proposition \ref{aLLbProp}. This is good, since it gives a stronger volume estimate than $\cE(\sigma,\omega)$.
\end{itemize}
The precise statement is as follows.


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


### O-frame:findingBroadScale@b0367

The fixed passage below (block b0367 of `frame:7.2`) refers to `findingBroadScale`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0367]
Given a pair $(\tubes,Y)_\delta$, Lemma \ref{findingBroadScale} allows us to find a set $\tubes_\rho$ for which the pairs $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ are broad. The next result says that under suitable hypotheses, $\tubes_\rho$ will factor $\tubes$ with respect to the Frostman Slab Wolff axioms. The precise statement is as follows.


### O-frame:slabWolffFactoring@b0369

The fixed passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED acda82626cf873046]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $\lambda H\ge4$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover by subsets of any specified convex container $R\subset B(0,1)$ factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

Fixed passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-frame:inflateTubesToSlabsLem@b0372

The fixed passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

Fixed passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


### O-frame:GuthGrainsProp@b0392

The fixed passage below (block b0392 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}


### O-frame:grainsDecompFromBroadCor@b0392

The fixed passage below (block b0392 of `frame:7.3`) refers to `grainsDecompFromBroadCor`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

Fixed passage:

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}


### O-frame:GuthGrainsProp@b0393

The fixed passage below (block b0393 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0393]
Proposition \ref{GuthGrainsProp} is a variant of Guth's grains decomposition from \cite{Gut14}. Since this precise statement does not appear in \cite{Gut14} (the hypotheses in \cite{Gut14} are stated slightly differently), we will provide a proof in Appendix \ref{guthGrainsDecompAppendix}.


### O-frame:GuthGrainsProp@b0394

The fixed passage below (block b0394 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0394]
If $(\tubes,Y)_\delta$ is broad relative to a set of $\rho$ tubes $\tubes_\rho$, then we can apply Proposition \ref{GuthGrainsProp} to each re-scaled set $(\tubes^{T_\rho},Y^{T_\rho})_\delta$.


### O-frame:GuthGrainsProp@b0396

The fixed passage below (block b0396 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0396]
Note that the estimate on the size of $c$ in Corollary \ref{grainsDecompFromBroadCor} omits the term $\mu$ (though this term is used to compensate for the $\delta^{\eps}$ loss in Proposition \ref{GuthGrainsProp}); this is because the weaker estimate  $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$ will be sufficient in the arguments that follow.


### O-frame:grainsDecompFromBroadCor@b0396

The fixed passage below (block b0396 of `frame:7.3`) refers to `grainsDecompFromBroadCor`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

Fixed passage:

[b0396]
Note that the estimate on the size of $c$ in Corollary \ref{grainsDecompFromBroadCor} omits the term $\mu$ (though this term is used to compensate for the $\delta^{\eps}$ loss in Proposition \ref{GuthGrainsProp}); this is because the weaker estimate  $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$ will be sufficient in the arguments that follow.


### O-frame:findingBroadScale@b0397

The fixed passage below (block b0397 of `frame:7.3`) refers to `findingBroadScale`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-frame:grainsDecompFromBroadCor@b0397

The fixed passage below (block b0397 of `frame:7.3`) refers to `grainsDecompFromBroadCor`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

Fixed passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-frame:favorableCKTBd@b0641

The fixed passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

Fixed passage:

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}


### O-frame:findingGoodRotationManyFamilies@b0659

The fixed passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

Fixed passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-frame:favorableCKTBdInsideRho@b0661

The fixed passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

Fixed passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-frame:findingGoodRotationManyFamilies@b0661

The fixed passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

Fixed passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-frame:GuthGrainsProp@b0704

The fixed passage below (block b0704 of `frame:A`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0704]
Our goal in this section is to prove Proposition \ref{GuthGrainsProp}. For the reader's convenience, we reproduce it here. In what follows, recall that broadness is defined in Definition \ref{broadnessDefnShading}. This definition assumes a small parameter $\beta>0,$ which was defined in Section \ref{broadnessSection}. In Section \ref{broadnessSection}, an explicit value of $\beta$ was chosen, which depends on $\omega$ and $\zeta$. In the results below, however, we will allow $\beta$ to be any positive number (though in $\mathbb{R}^n$, we will always have $\beta\in (0, n-1]$), and subsequent quantities (such as $\eta$ and $K_1$) may depend on $\beta$. In particular, the results proved in this section are applicable in Section \ref{twoScaleGrainsSec}.


### O-frame:GuthGrainsProp@b0706

The fixed passage below (block b0706 of `frame:A`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0706]
To prove Proposition \ref{GuthGrainsProp}, we shall repeatedly apply the Guth-Katz polynomial partitioning theorem \cite{GuKa15} to decompose a (large portion of) $\bigcup_{\tubes} Y(T)$ into a union of thin neighbourhoods of semi-algebraic sets. This idea was first used by Guth \cite{Gut16b, Gut18} in the context of the Fourier restriction problem, and later by Guth and the second author \cite{GuZa18} in the context of the Kakeya problem.


### O-frame:grainsDecompProp@b0715

The fixed passage below (block b0715 of `frame:A`) refers to `grainsDecompProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0713]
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

Fixed passage:

[b0715]
Using Proposition \ref{grainsDecompProp}, we have the following structure theorem about arrangements of tubes.


### O-frame:grainsDecompBroad@b0736

The fixed passage below (block b0736 of `frame:A`) refers to `grainsDecompBroad`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Fixed passage:

[b0736]
Lemma \ref{grainsDecompBroad} says nothing about the shape of the sets $\{E_i\}$. The next result will help us show that a substantial portion of each set $E_i$ must be contained in the $\delta$ neighbourhood of a plane.   The idea is that since the volume of $E_{i}$ is small, each point $x\in E_i$ is broad, and $E_i\cap T$ is dense for each tube $T\in \tubes_i$,  we can find many ``triangles'' formed by three tubes from $\tubes_i$ that pairwise intersect at distinct points. Since every triple of lines that pairwise intersect at distinct points must be coplanar, this in turn forces a significant subset of  $E_i$ to be planar.


### O-frame:EiContainedInPlane@b0743

The fixed passage below (block b0743 of `frame:A`) refers to `EiContainedInPlane`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Fixed passage:

[b0743]
Next, we record the following re-scaled variant of Lemma \ref{EiContainedInPlane}


### O-frame:GuthGrainsProp@b0745

The fixed passage below (block b0745 of `frame:A`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-frame:LemEiContainedInPlaneRescaled@b0745

The fixed passage below (block b0745 of `frame:A`) refers to `LemEiContainedInPlaneRescaled`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Fixed passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-frame:grainsDecompBroad@b0745

The fixed passage below (block b0745 of `frame:A`) refers to `grainsDecompBroad`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Fixed passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


## Text the new blocks refer to

`zeroRate` is defined in block a4425aae617d47b72 of `new:signed` (Theorem N3.1), statement:

[a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.
