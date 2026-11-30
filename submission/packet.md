# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Retire the unused grains construction after the direct volume estimates
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state d46adae95d99d57211a200342efdf73184f3a3aa20724c05b8a2b69a42a7d753 (depth 3), 3116 lines, 58 pages
- resulting state: e4ebb4f8a866e1c02fc9fe7c6960d87c21dc4d5d99d2c81e6d9e5d523d9cd820 (depth 4), 1885 lines, 35 pages
- cut: 1231 lines (an entry must cut at least 54, one page)
- obligations: 45

## Operations

### Operation 1: remove `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 5 proof blocks (95 lines).

[REMOVED b0737]
\begin{lem}\label{EiContainedInPlane}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and broad with error $\leq \delta^{-\eta}$ (and exponent $\beta$). Suppose that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq \delta^{1-\eta}.
\]
Then there is a plane $\Pi$ so that if we define $\tubes'=\{T\in\tubes\colon T\subset N_{2\delta}(\Pi)\}$, then there is a shading $\{Y'(T)\colon T\in\tubes'\}$ and a number $\mu$ so that
\begin{itemize}
	\item[(a)] $\#\tubes'_{Y'}(x)\sim\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
\item[(b)]
	\begin{equation}\label{mostMassInPlane}
	\sum_{T\in\tubes'}|Y'(T)|  \geq \kappa \delta^{\eps}\sum_{T\in\tubes}|Y(T)|.
	\end{equation}
\item[(c)]
\begin{equation}\label{planeMostlyFull}
\Big|\bigcup_{T\in\tubes'}Y'(T)\Big| \geq \kappa\delta^{1+\eps},
\end{equation}
\end{itemize}
\end{lem}


### Operation 2: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Direct estimate.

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


### Operation 3: add `new:direct-volume-comparisons` (Proposition N4.1)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New proposition, label `refinedInductionOnScaleProp`, printed as Proposition N4.1.

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

[NEW a0acf39eee00a9ada]
For (i), the estimate is $\cD(\boldsymbol\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\boldsymbol\omega/2$.

[NEW ab22cf9c5deffb4b5]
For (ii), use $m,\ell,N,u$ as in (iii). Discard the lightly shaded labels as specified by the sticky assertion of Theorem \ref{stickyOutputVolume}. If their relative test permits its trichotomy and (A) occurs, that lemma gives volume $\gtrsim\delta^{\omega/2}$. This suffices for $\TcE$ since its tube factor is $O((\sqrt N u)^\sigma)=O(1)$ by $m\gtrsim Nu$, $3\sigma/2\le1$ and phase packing.

[NEW ab51ba3316d31d3b9]
In the remaining cases apply $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} to the entering family at loss $\omega/2$. Taking $\eta$ small, the slack absorbs $\ell^{-\sigma}$ and gives $\TcE(\sigma,\omega)$.

[NEW ad35c38caf5b6fc2d]
For (A), $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} suffices since $\delta b/a\le1$ and $\ell^\prime\gtrsim1$.

[NEW ae40ca8ae2921a9fa]
For (B), use Lemma \ref{flatZeroVolume} with the stated $A(0)$ of Theorem \ref{frostmanZero}. This is sufficient by phase packing and $\delta b/a\le1$.


### Operation 4: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 27 proof blocks (167 lines).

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


### Operation 5: remove `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 16 proof blocks (98 lines).

[REMOVED b0368]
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


### Operation 6: remove `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 1 proof blocks (9 lines).

[REMOVED b0437]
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


### Operation 7: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

Submitter's reason (a hint, never evidence): Superseded argument.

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


### Operation 8: remove `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 19 proof blocks (159 lines).

[REMOVED b0716]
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


### Operation 9: remove `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 3 proof blocks (33 lines).

[REMOVED b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}


### Operation 10: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Superseded argument.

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


### Operation 11: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Superseded argument.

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


### Operation 12: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Superseded argument.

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


### Operation 13: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 14: remove `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 1 proof blocks (16 lines).

[REMOVED b0502]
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


### Operation 15: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Superseded argument.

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


### Operation 16: remove `findingBroadScale` (Lemma 7.11)

Submitter's reason (a hint, never evidence): Superseded argument.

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


### Operation 17: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Superseded argument.

Removed: the statement below and its 21 proof blocks (164 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 18: remove `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): The direct volume proofs close the induction without constructing grains. No remaining proof invokes this result.

Removed: the statement below and its 11 proof blocks (91 lines).

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}


### Operation 19: remove `grainsDecompFromBroadCor` (Corollary 7.17)

Submitter's reason (a hint, never evidence): The direct volume proofs close the induction without constructing grains. No remaining proof invokes this result.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}


### Operation 20: remove `grainsDecompProp` (Proposition A.4)

Submitter's reason (a hint, never evidence): The direct volume proofs close the induction without constructing grains. No remaining proof invokes this result.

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


### Operation 21: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): The direct volume proofs close the induction without constructing grains. No remaining proof invokes this result.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a7c05df35e127cf11]
Theorem \ref{frostmanZero} gives $\cD(\sigma,0)$ and $\cE(0,0)$. For $\sigma>0$, Lemma \ref{weakerPropEquivDE} gives $\TcE(\sigma,\omega)$ at every positive rate. Proposition \ref{EiffF} transfers this to $\cE(\sigma,\omega)$. For loss $\eps$ take $\omega=\eps/2$ and spend the other half on the estimate to obtain $\cE(\sigma,0)$. This proves both assertions at all larger rates.


## Obligations

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:direct-volume-comparisons

Is the proof of the new unit `new:direct-volume-comparisons` (operation above) a complete and correct proof of its statement?

### O-ref:refinedInductionOnScaleProp@a8934417a482b01c7

The kept passage below (block a8934417a482b01c7 of `improvingProp`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

[a8934417a482b01c7]
For $\sigma>0$ choose $\alpha$ from Proposition \ref{refinedInductionOnScaleProp} at $\zeta=\omega/2000$ under the assumed $\cE(\sigma,\omega)$. Take $\eta<\omega/8$ below the input tolerances. If the all-scale Katz--Tao test of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} holds at its tolerance, use it at loss $\omega/2$. The singleton slab test gives $(\#\tubes)\sqrt{|T|}\gtrsim\delta^\eta$, and $\omega/2+\sigma\eta<7\omega/8$. Otherwise apply the refined proposition, giving gain $\alpha$ in its volume case. In the remaining case and for $\sigma=0$ apply $\cD(\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\omega/2$. Take $g=\min(\alpha,\omega/8,1/4)$, omitting $\alpha$ for $\sigma=0$.


### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:PropALLbPropGen@b0142

The kept passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:PropALLbPropGen@b0143

The kept passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:PropALLbPropGen@b0239

The kept passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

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


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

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


### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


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


### O-frame:existsTwoScaleGrainsLem@b0399

The fixed passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-frame:existsTwoScaleGrainsLem@b0400

The fixed passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-frame:existsTwoScaleGrainsLem@b0402

The fixed passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


### O-ref:WiderGrainsSmallCKT@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `WiderGrainsSmallCKT`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

Old text of `WiderGrainsSmallCKT`:

[REMOVED b0502]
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

New text of `WiderGrainsSmallCKT`:

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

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


### O-ref:replaceGrainsWLongerEnsureLargeC@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

Old text of `replaceGrainsWLongerEnsureLargeC`:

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

New text of `replaceGrainsWLongerEnsureLargeC`:

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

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


### O-ref:squareGrainsGetLonger@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `squareGrainsGetLonger`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

Old text of `squareGrainsGetLonger`:

[REMOVED b0437]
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

New text of `squareGrainsGetLonger`:

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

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


### O-ref:bigVolOrFactorFrostmanSlabLem@b0423

The kept passage below (block b0423 of `frame:7.5`) refers to `bigVolOrFactorFrostmanSlabLem`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

Old text of `bigVolOrFactorFrostmanSlabLem`:

[REMOVED b0368]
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

New text of `bigVolOrFactorFrostmanSlabLem`:

[NEW a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

Kept passage:

[b0423]
\begin{itemize}
	\item Conclusion (A) for Moves \#1, \#2, \#3 matches Conclusion (A) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Items (i) and (iii) for Moves \#1, \#2, \#3 matches Conclusion (B), Items (i) and (iii), respectively, of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (ii) for Moves \#1, \#2, \#3, plus Lemma \ref{bigVolOrFactorFrostmanSlabLem} either yields Conclusion (A), or Conclusion (B), Item (ii) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#1 matches Conclusion (B), Item (iv) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#2, plus the hypothesis $\rho\geq\delta^{1-\boldsymbol{\omega}/100}$, matches Conclusion (B), Item (v) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (v) for Move \#3 matches Conclusion (B), Item (vi) of  Proposition \ref{grainsDecomposition}.
\end{itemize}


### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a36f60bfa66e0e098 of `new:direct-volume-comparisons`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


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

[REMOVED b0716]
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

Fixed passage:

[b0736]
Lemma \ref{grainsDecompBroad} says nothing about the shape of the sets $\{E_i\}$. The next result will help us show that a substantial portion of each set $E_i$ must be contained in the $\delta$ neighbourhood of a plane.   The idea is that since the volume of $E_{i}$ is small, each point $x\in E_i$ is broad, and $E_i\cap T$ is dense for each tube $T\in \tubes_i$,  we can find many ``triangles'' formed by three tubes from $\tubes_i$ that pairwise intersect at distinct points. Since every triple of lines that pairwise intersect at distinct points must be coplanar, this in turn forces a significant subset of  $E_i$ to be planar.


### O-frame:EiContainedInPlane@b0743

The fixed passage below (block b0743 of `frame:A`) refers to `EiContainedInPlane`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0737]
\begin{lem}\label{EiContainedInPlane}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and broad with error $\leq \delta^{-\eta}$ (and exponent $\beta$). Suppose that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq \delta^{1-\eta}.
\]
Then there is a plane $\Pi$ so that if we define $\tubes'=\{T\in\tubes\colon T\subset N_{2\delta}(\Pi)\}$, then there is a shading $\{Y'(T)\colon T\in\tubes'\}$ and a number $\mu$ so that
\begin{itemize}
	\item[(a)] $\#\tubes'_{Y'}(x)\sim\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
\item[(b)]
	\begin{equation}\label{mostMassInPlane}
	\sum_{T\in\tubes'}|Y'(T)|  \geq \kappa \delta^{\eps}\sum_{T\in\tubes}|Y(T)|.
	\end{equation}
\item[(c)]
\begin{equation}\label{planeMostlyFull}
\Big|\bigcup_{T\in\tubes'}Y'(T)\Big| \geq \kappa\delta^{1+\eps},
\end{equation}
\end{itemize}
\end{lem}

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


### O-frame:grainsDecompBroad@b0745

The fixed passage below (block b0745 of `frame:A`) refers to `grainsDecompBroad`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0716]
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

Fixed passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`flatZeroVolume` is defined in block a30e38d48afd0f462 of `new:flat-zero-volume` (Lemma N2.6), statement:

[a30e38d48afd0f462]
\label{flatZeroVolume}
Assume $A(0)$ of Lemma \ref{frostmanPrismEstimates}. Given $\eps>0$, take $\eta>0$ small. A $\delta^\eta$-dense $\delta$-tube family with a $\delta^{-\eta}$-balanced and $\delta^{-\eta}$-almost partitioning cover by congruent, essentially distinct boxes of sides comparable to $a,b,1$, $\delta\le a\le b\le1$, factoring both ways for the convex Frostman test with error $\delta^{-\eta}$, has shaded union of volume $\gtrsim\delta^\eps$.

`frostmanZero` is defined in block a898660775b034c20 of `new:frostman-zero` (Theorem N3.1), statement:

[a898660775b034c20]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. \label{stickyOutputVolume} For every $\omega>0$ take $\zeta>0$ sufficiently small. From a $\delta^\eta$-dense tube family, discard labels of shade density below $\delta^\eta/2$, with $\eta$ sufficiently small. If the retained family has the centered output (A) of Proposition \ref{tubeTricotProp} at all-scale error at most $d^{-\zeta}$ for model radius $d$, then the entering union has volume $\gtrsim\delta^{\omega/2}$.

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`stickyOutputVolume` is defined in block a898660775b034c20 of `new:frostman-zero` (Theorem N3.1), statement:

(printed above)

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
