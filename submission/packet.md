# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Direct volumes and physical grains from the earlier local lemmas
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 9dd15f11b18f446078293d3c671247d7beb0a0861952e9108ed9d94d64a9d42b (depth 3), 3238 lines, 60 pages
- resulting state: 4ef13312c18fa6566e7d9b531950ad935f68368d585167c033b7a1ed5136daee (depth 4), 2097 lines, 39 pages
- cut: 1141 lines (an entry must cut at least 54, one page)
- obligations: 35

## Operations

### Operation 1: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 2: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

Removed: the statement below and its 21 proof blocks (164 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 3: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Use the established endpoint and the weak bound under its tests.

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


### Operation 4: add `new:direct-volume-comparisons` (Proposition N4.1)

Submitter's reason (a hint, never evidence): One volume bound supplies each comparison.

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

[NEW a01792a7a083e0f1f]
For (ii), apply $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\omega/2$. In its volume bound the extra slab factor is $\ell^{-\sigma}\ge\delta^{\sigma\eta}$ under the entering test. Take $\eta$ below the density tolerance and $\sigma\eta<\omega/2$. This gives $\TcE(\sigma,\omega)$ at every requested loss.

[NEW ad35c38caf5b6fc2d]
For (A), $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} suffices since $\delta b/a\le1$ and $\ell^\prime\gtrsim1$.

[NEW ae14b6e483b0a6739]
For (B), the at most $KN$ containment pairs have mean shade density at least $\delta^{2\eta}$. Drop boxes below half that mean. Balance preserves a $\gtrsim\delta^{O(\eta)}$ fraction of boxes, costing its reciprocal in the outer Frostman error. Each retained inner family still has relative error at most $K$. Its John sides are $\delta/b,\delta/a,1$ up to constants by the axis, transverse disk and determinant. Under $A(0)$ of Theorem \ref{frostmanZero}, the prism bound of Lemma \ref{frostmanPrismEstimates} gives density $\gtrsim\delta^\gamma$ of the original union in each box for any $\gamma>0$ and small enough $\eta$. Indeed for $\delta/b\ge\delta^l$ one shade costs only $2l+O(\eta)$ in the exponent. Otherwise use the prism bound at loss $\gamma/2$, taking $l\ll\gamma$ and $\eta$ below $l$ times its tolerance.

[NEW a682020b07b85658b]
Use those intersections with the original union as the outer shades. If $a\ge\delta^L$ one box gives volume $\gtrsim\delta^{2L+\gamma}$. Otherwise take $\gamma$ below $L$ times the outer prism tolerance at loss $\eps/2$, and $\eta$ small for the outer error factor. For $L\ll\eps$ this proves $|U|\gtrsim\delta^\eps$, sufficient by phase packing and $\delta b/a\le1$. In particular output (C) of Proposition \ref{tubeTricotProp} gives congruent boxes of length $2\asymp1$, a literal balanced partition, both relative convex Frostman tests and the local upper error. It meets the hypotheses in (B) by taking $\zeta_3$ below the tolerance in that assertion and absorbing the fixed constants for small radius.


### Operation 5: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 6: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Use the physical exit and radius estimates.

Removed by this operation (10 blocks):

[REMOVED b0747]
After dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\sim(\log 1/\delta)^{-1}$ refinement, we may suppose there exists a number $\mu\geq 1$ so that $\#\tubes_Y(x)\in[\mu,2\mu)$ for every $x\in\bigcup_{T\in\tubes}Y(T)$; we still have that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$.

[REMOVED b0748]
Apply Lemma \ref{grainsDecompBroad} to $(\tubes,Y)_\delta$ with $\eps_1$ in place of $\eps$ and $\beta$ as above; we can do this, provided we select $\eta>0$ sufficiently small depending on $\eps_1$ and $\beta$. Let $K_1, N$, $(\tubes_1,Y_1)_\delta$, and $E_1,\ldots,E_N$ be the output of that lemma. In particular, $(\tubes_1,Y_1)$ is broad with error $K_1 \delta^{-\eps_1}$. Note that by Item (a), we have
\begin{equation}\label{lowerBdOnR}
r \geq K_1^{-2}\delta^{2\eps_1}(\delta \#\tubes)^{-1}  \mu.
\end{equation}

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

[REMOVED b0751]
\medskip

[REMOVED b0752]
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

[REMOVED b0754]
Note that for each $G_i\in\mathcal{G}$, we have $Y(G_i)\subset G_i\cap E_i$, and thus the sets $\{Y(G)\colon G\in\mathcal{G}\}$ are disjoint. Furthermore, $|Y_1(G)|\geq\kappa_2\delta^{\eps_2}|G_i|$, and thus $(\mathcal{G},Y)_{\delta\times r\times r}$ is $\kappa_2\delta^{\eps_2}$ dense.

[REMOVED b0755]
We have the following:
\begin{itemize}
\item[(i)] $\bigcup_{\tubes}Y_2(T) = \bigsqcup_{G\in\mathcal{G}}Y(G)$.
\item[(ii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
\item[(iii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $Y_2(T)\cap G \subset Y(G)$.
\end{itemize}
Item (iii) follows from the fact that if  $Y_2(T)\cap Y(G_i)\neq\emptyset$  for some $G_i\in\mathcal{G}$ (recall that $G_i$ is a prism associated to a set $E_i$), then there is a length-$r$ sub-tube $T^{(j)}\subset T$ so that $Y_2(T)\cap T^{(j)}\subset E_i\subset Y(G_i)$. Since the sub-tubes $\{T^{(j)}\}$ associated to $T$ are $100r$ separated, and $\operatorname{diam}(G)\leq 10r$, we conclude that $T^{(j)}$ is the only sub-tube from the above collection that intersects $G$.

[REMOVED b0756]
We conclude that $(\mathcal{G}, Y)_{\delta\times r\times r}$ is a robustly $\kappa_2\delta^{\eps_2}$-dense two-scale grains decomposition of $(\tubes_1,Y_2)_\delta$ wrt the single 1-tube $\{T_1\}$. Finally, the desired bound on $r$ is given by \eqref{lowerBdOnR}.
\end{proof}


### Operation 7: add `new:planar-brush-and-exits` (Lemma N4.2)

Submitter's reason (a hint, never evidence): Track true preimage incidence and exits.

New lemma, label `EiContainedInPlane`, printed as Lemma N4.2.

[NEW aeb829263aafc3fd7]
\label{EiContainedInPlane}
\begin{enumerate}
\item[(i)] For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.
\item[(ii)] \label{LemEiContainedInPlaneRescaled}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces. The input subshades also lie in a preimage prism of John dimensions comparable to $\delta,r,r$.
\item[(iii)] \label{grainsDecompBroad}For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

[NEW a4e8d30eab8266a15]
Part (i) is Lemma \ref{unitPlanarBrush}.

[NEW aa70b8b24d87cc704]
For (ii), scale the ball to radius one and put $\tau=\delta/r$, $p=\delta^{2\eta}$ and $n=\#\tubes$. The incidence is at least $pn\tau^2$, broadness error is at most $p^{-1}$, and the union $V$ has measure at most $p^{-1}\tau$. Part (i) yields a subfamily in a thin slab with incidence $\gtrsim p^{C_\beta}\nu\tau$ in the unit ball, hence $\gtrsim p^{C_\beta}\nu\delta r^2$ in the original ball.

[NEW a7d38ad3c29cfd22f]
Retain a sufficiently small fixed direction cap by incidence and rotate the selected thin plane by $O(\delta/r)$ to contain one selected direction $v$. Let $R$ be the rotation whose first axis is along $A_\rho v$ and whose first two axes span the image plane. The linear map $B=\operatorname{diag}(1,\rho^{-1},\rho^{-1})R^{-1}A_\rho$ has determinant of absolute value one and bounded norm: the transverse part of $A_\rho$ is $O(\rho)$, and its original axial direction makes sine at most $\rho/c_*$ with the first axis of $R$. Hence $B^{-1}$ is bounded. In the $B$ chart the shades still lie in a thin plane-parallel slab of thickness $O(\delta)$, and their small directional cap is about the first axis. Tile the two planar coordinates by $c$-cells and keep one by incidence, retaining a constant multiple of $(c/r)^2$ of the planar mass. Enlarge that cell's sides by fixed constants. Using the bounded slopes, place its axial faces with space for full cross-sections, at axial distance $O(c)$ from the retained points. The true endpoint clearance survives $B$ and suffices for these crossings on choosing $C_0$ large. The preimage is within $h/2$ of a retained point. Restoring the two transverse physical factors $\rho$ gives the asserted rectangular shapes and preserves full-section exits. The ball estimate and cell fraction give the stated preimage incidence since $|\det B|=1$. Physical incidence is $\rho^2$ times this by $|\det A_\rho|=\rho^2$. The retained subset of the $r$-ball lies in this same slab, giving the larger enclosure by the bounded chart.

[NEW a9372faacdfade02e]
For (iii), let $U$ be the shaded union, $n=\#\tubes$ and $M$ the incidence volume, so $M\sim\mu|U|\gtrsim\delta^{2+\eta}n$. Set $\eta=p>0$ with $(6+2/\beta)p<\eps$ and $p<\min(1/10,\beta/2)$. Apply Proposition \ref{grainsDecompProp} at loss $p$ to an open enlargement of $U$ in the ball with excess $<(4K_p)^{-1}\delta^p|U|$. For $H$ pieces put $r=\max(2\delta,H^{-1/3})\sim H^{-1/3}$ by thickness. At least half the pieces meet $U$ in volume $\gtrsim\delta^p|U|/H$. The total tube-piece count is $O(\delta^{-p}nH^{1/3})$, so one such piece meets $O(\delta^{-p}nH^{-2/3})$ tubes. Each occupied point supplies $\gtrsim\mu^2$ broad pairs at angle at least $\delta^{2p/\beta}$, each with overlap $O(\delta^{3-2p/\beta})$. Comparing the pair count times this overlap with $\mu^2\delta^p|U|/H$ gives $H^{1/3}\lesssim\delta^{1-(4+2/\beta)p}n/\mu$ using $M\sim\mu|U|\gtrsim\delta^{2+p}n$.

[NEW ad91801a3afc3e8ca]
Cut each piece on the same $r/100$ grid, giving $O(1)$ labels per piece. In a tube--cube pair let $m,j$ be its captured mass and label count. Its largest label has mass $\ge m/j$. The partition captures $\sum m\gtrsim\delta^p M$, with $m\lesssim\delta^2r$ and $\sum j\lesssim\delta^{-p}n/r$. By Cauchy--Schwarz the chosen labels retain $\gtrsim\delta^{4p}M$, since $(\sum m)^2\le(\sum m/j)(\sum mj)$ and $\sum mj\lesssim\delta^{-2p}M$. Keep one separated cube color by mass for $Ar$ separation of the segments.

[NEW aa000bd30198e9978]
Peel points below $c_1\delta^{4p}\mu$ and tube-part incidences below $\delta^{6p}\delta^2r$ until stable. Point losses total at most $c_1\delta^{4p}\mu|U|$. There are $O(n/r)$ labels since each tube meets $O(1/r)$ cubes and keeps one part per cube. Their deletions cost $O(\delta^{6p}\delta^2n)=O(\delta^{5p}M)$, so small $c_1$ preserves $\gtrsim\delta^{4p}M$. The two thresholds give broadness and (d).

[NEW a2e686a4037f83203]
The grid cubes and Theorem \ref{WonkewThm} give (b) using the bounded-degree zero sets at thickness $\delta\le r$.


### Operation 8: add `new:small-kt-slab-inflation` (Lemma N4.3)

Submitter's reason (a hint, never evidence): Use dyadic slab incidence and the zero-rate prism bound.

New lemma, label `inflateTubesToSlabsLem`, printed as Lemma N4.3.

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

[NEW abe1c626337889151]
Choose a maximal essentially distinct subfamily of the original plates. An unchosen plate overlaps a chosen representative in at least half its volume up to constants. Map an inner John ellipsoid of the overlap to the unit ball. Both plates contain that ball and have bounded volume, so a cone from any point to its central unit disk puts both in a fixed ball. Thus the assigned tubes lie in fixed John dilates of their representatives. Keep the representatives themselves and choose a dyadic load $h$ by count, giving $k$ plates with $kh\gtrapprox_\delta N$. Their original shades have density $\gtrsim\delta^\eta$. If a convex test $K$ contains a plate, its fixed John dilation contains all those assigned tubes: the widths of the plate in any axis of the test box are bounded by the corresponding widths of $K$. Hence the relative convex error is $O(m/(kh\delta^2))$. A fixed normalization puts the plates in a unit chart. By $A(0)$ of Theorem \ref{frostmanZero} and the prism bound of Lemma \ref{frostmanPrismEstimates}, $|U|\gtrapprox_\delta\delta^{\eps/2}N\delta^2/m$.

[NEW a40ccce22140f53c8]
Fix one plate with normal $n$ and group the tubes meeting it by dyadic $q\asymp\max(\delta,|\dir(T)\cdot n|)$. Such a tube lies in a slab of width $O(q)$ about the plate and has intersection volume $O(\delta^3/q)$ by integration along its axis. The slab test bounds its group's count by $O(\ell Nq)$. Summing the dyadic classes gives $\delta^\eta\delta b\lessapprox_\delta\ell N\delta^3$. Thus $m^{-1}\ell N\sqrt{|T|}\gtrapprox_\delta\delta^{2\eta}(b/\delta)^{1/2}$ since $m\le\delta^{-\eta}$. Spend the remaining loss to obtain \eqref{betterBoundPlanks}, using $b^\omega\le1$. The small-error application in Lemma \ref{bigVolOrFactorFrostmanSlabLem} takes its fine tolerance at most $\eta$.


### Operation 9: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 10: remove `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 11: remove `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 12: remove `LemEiContainedInPlaneRescaled` (Corollary A.7)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

Removed: the statement below and its 0 proof blocks (23 lines).

[REMOVED b0744]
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


### Operation 13: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 14: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 15: remove `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 16: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 17: remove `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 18: remove `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Supplied by the new comparison or geometric proof.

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


### Operation 19: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): The retained application uses a small Katz--Tao error.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### Operation 20: remove `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): The earlier conditional volume bound handles the actual prism estimates without the positive-exponent equivalence.

Removed: the statement below and its 23 proof blocks (134 lines).

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}


### Operation 21: remove `isolatePrismsBroad` (Lemma 5.15)

Submitter's reason (a hint, never evidence): The earlier angular stopping with rectangular enclosures replaces this retired isolation.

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


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a230348834e659566]
Theorem \ref{frostmanZero} gives both zero-rate assertions. For $\eps>0$ and $\sigma>0$, whenever the input meets the density and slab tests of Lemma \ref{weakerPropEquivDE} at rate and loss $\eps/2$, that lemma yields the $\cE$ estimate at loss $\eps$ since $\ell\gtrsim1$. Otherwise use the zero-rate theorem. Both assertions hold at all larger rates.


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

[NEW a6fb7200cef716f36]
Use input tolerance $\eta/2$. Set $s=\delta^{2\eta}$. Discard shade points whose axis projections are within $s$ of their true endpoints, costing $O(s\delta^2\#\tubes)$. Discard points where less than half the original list remains, charging their remaining incidences to that loss. Broadness persists. Let $I$ be the axis segment of $T_1$ and $h=\delta^{C_\beta\eta}$ for large $C_\beta$. If $x$ is within $h$ of the boundary of $T_1$, its axis projection $a$ on any tube's segment satisfies $\operatorname{dist}(a,I)\geq1-h-\delta$. Both $a\pm sv$ lie in $T_1$ for its direction $v$. Convexity of the squared axial distance to $I$ and the transverse square identity give $s^2|v_\perp|^2\lesssim h+\delta$. Thus at such a point all directions lie in the two caps of radius $O(\sqrt{h+\delta}/s)$ around the parent axis, contradicting broadness for large $C_\beta$. Every shade point therefore has distance at least $h$ from the boundary and projects at least $h$ inside its true endpoints. Keep one dyadic level $[\mu,2\mu)$ of the surviving lists by incidence. Call the remaining shades $Y$ on the same tube set. Density is at least $\delta^\eta$ and broadness error at most $\delta^{-\eta}$, since the losses were logarithmic or constant.

[NEW a122241fbe5fbcad5]
Apply Lemma \ref{grainsDecompBroad} at loss $\eps_1$ and large $A$, obtaining parts $E_i$ with radius $r$. On each part restrict to its positive labels and apply Corollary \ref{LemEiContainedInPlaneRescaled} at loss $\eps_2/2$ with $\nu=2\mu$. The individual incidence floor and the complete retained lists give its density, multiplicity and broadness inputs. Choose $\eps_1,C_\beta\eta$ below its tolerance. Use the identity for arbitrary families in the unit parent. In the rescaled use of Remark \ref{remarkLongEndsExitSquareGrain}, use the actual contraction $A_\rho$. Each physical unit direction $u$ has transverse part at most $2\rho$ by its endpoints. Hence $|A_\rho^{-1}u|^2\le5$, and the normalized unit direction $v$ satisfies $|A_\rho v|\ge1/\sqrt5$. This gives the required true physical exits.

[NEW a45eca0a09090aa5f]
In each output $G_i$ the retained mass is $\gtrsim\nu\delta^{1+\eps_2/2}c^2$, with $c=\min(r,h/C_0)$. The output is contained in $T_1$ by the interior margin and all retained tubes exit its long ends. Select one common dyadic fine multiplicity $\mu'$ on the union by incidence. Discard grains with less than a small reciprocal logarithmic fraction of their own plane mass remaining, losing at most half the selected incidence. For each surviving grain let $Y(G_i)$ be its retained local union and $Y_2(T)$ the union of selected fine subshades. Since each grain's multiplicity was $O(\nu)$ before the last restrictions, $|Y(G_i)|\gtrsim\delta^{\eps_2}|G_i|$. The entering mass per part is $O(\nu\delta^{1-\eps_1}r^2)$ and $c/r\gtrsim h$, so the total retained incidence is $\gtrapprox_\delta\delta^{O(\eps_1+\eps_2)}$ of the input. The surviving grains $\mathcal G$ have disjoint shades in the respective $E_i$.

[NEW abf03f30da7fdedb1]
Meeting $Y(G_i)$ certifies a chosen exiting label. Its other segments miss $G_i$ by $Ar$ separation, so $Y_2(T)\cap G_i\subset Y(G_i)$. Half-volume overlap bounds the normal angle by $O(\delta/c)$ using the two thickness strips. Conflicting grains lie in a fixed dilate, and their disjoint dense shades bound the degree by $O(\delta^{-\eps_2})$. Retain one color by mass.

[NEW a80dd6ef8d28794d7]
The retained mass and shrinking union give $\mu'\gtrapprox_\delta\delta^{O(\eps_1+\eps_2)}\mu$ and $\mu'\lesssim\mu$, so the broadness bound transfers. Finally $c\gtrsim hr\gtrapprox_\delta\delta^{\eps_1+C_\beta\eta}\mu'/(\delta\#\tubes)$, using Lemma \ref{grainsDecompBroad}. Choose $\eps_2,\eps_1,\eta$ sufficiently small for the claimed tolerances and radius bound.


## Obligations

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:direct-volume-comparisons

Is the proof of the new unit `new:direct-volume-comparisons` (operation above) a complete and correct proof of its statement?

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:planar-brush-and-exits

Is the proof of the new unit `new:planar-brush-and-exits` (operation above) a complete and correct proof of its statement?

### O-proof:new:small-kt-slab-inflation

Is the proof of the new unit `new:small-kt-slab-inflation` (operation above) a complete and correct proof of its statement?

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


### O-ref:betterBoundPlanks@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `betterBoundPlanks`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `betterBoundPlanks`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `inflateTubesToSlabsLem`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `inflateTubesToSlabsLem`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0251

The kept passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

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


### O-ref:inflateTubesToSlabsLem@b0372

The kept passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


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


### O-ref:grainsDecompBroad@b0736

The kept passage below (block b0736 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block aeb829263aafc3fd7 of `new:planar-brush-and-exits`. Does the passage still hold, read with the new text in place of the old?

Old text of `grainsDecompBroad`:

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

New text of `grainsDecompBroad`:

[NEW aeb829263aafc3fd7]
\label{EiContainedInPlane}
\begin{enumerate}
\item[(i)] For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.
\item[(ii)] \label{LemEiContainedInPlaneRescaled}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces. The input subshades also lie in a preimage prism of John dimensions comparable to $\delta,r,r$.
\item[(iii)] \label{grainsDecompBroad}For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Kept passage:

[b0736]
Lemma \ref{grainsDecompBroad} says nothing about the shape of the sets $\{E_i\}$. The next result will help us show that a substantial portion of each set $E_i$ must be contained in the $\delta$ neighbourhood of a plane.   The idea is that since the volume of $E_{i}$ is small, each point $x\in E_i$ is broad, and $E_i\cap T$ is dense for each tube $T\in \tubes_i$,  we can find many ``triangles'' formed by three tubes from $\tubes_i$ that pairwise intersect at distinct points. Since every triple of lines that pairwise intersect at distinct points must be coplanar, this in turn forces a significant subset of  $E_i$ to be planar.


### O-ref:EiContainedInPlane@b0743

The kept passage below (block b0743 of `frame:A`) refers to `EiContainedInPlane`. That label was defined by text this entry removes and is now defined by the new block aeb829263aafc3fd7 of `new:planar-brush-and-exits`. Does the passage still hold, read with the new text in place of the old?

Old text of `EiContainedInPlane`:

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

New text of `EiContainedInPlane`:

[NEW aeb829263aafc3fd7]
\label{EiContainedInPlane}
\begin{enumerate}
\item[(i)] For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.
\item[(ii)] \label{LemEiContainedInPlaneRescaled}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces. The input subshades also lie in a preimage prism of John dimensions comparable to $\delta,r,r$.
\item[(iii)] \label{grainsDecompBroad}For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Kept passage:

[b0743]
Next, we record the following re-scaled variant of Lemma \ref{EiContainedInPlane}


### O-ref:LemEiContainedInPlaneRescaled@b0745

The kept passage below (block b0745 of `frame:A`) refers to `LemEiContainedInPlaneRescaled`. That label was defined by text this entry removes and is now defined by the new block aeb829263aafc3fd7 of `new:planar-brush-and-exits`. Does the passage still hold, read with the new text in place of the old?

Old text of `LemEiContainedInPlaneRescaled`:

[REMOVED b0744]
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

New text of `LemEiContainedInPlaneRescaled`:

[NEW aeb829263aafc3fd7]
\label{EiContainedInPlane}
\begin{enumerate}
\item[(i)] For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.
\item[(ii)] \label{LemEiContainedInPlaneRescaled}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces. The input subshades also lie in a preimage prism of John dimensions comparable to $\delta,r,r$.
\item[(iii)] \label{grainsDecompBroad}For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Kept passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-ref:grainsDecompBroad@b0745

The kept passage below (block b0745 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block aeb829263aafc3fd7 of `new:planar-brush-and-exits`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecompBroad`: printed under the first obligation for this label.)

Kept passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


## Text the new blocks refer to

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

`frostmanPrismEstimates` is defined in block aff381d7b56517708 of `new:frostman-prism-estimates` (Lemma N2.3), statement:

[aff381d7b56517708]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense family of bodies with John dimensions $a,b,1$ has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

`frostmanZero` is defined in block a898660775b034c20 of `new:frostman-zero` (Theorem N3.1), statement:

[a898660775b034c20]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. \label{stickyOutputVolume} For every $\omega>0$ take $\zeta>0$ sufficiently small. From a $\delta^\eta$-dense tube family, discard labels of shade density below $\delta^\eta/2$, with $\eta$ sufficiently small. If the retained family has the centered output (A) of Proposition \ref{tubeTricotProp} at all-scale error at most $d^{-\zeta}$ for model radius $d$, then the entering union has volume $\gtrsim\delta^{\omega/2}$.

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

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`remarkLongEndsExitSquareGrain` is defined in block b0392 of `frame:7.3` (Section 7.3), fixed:

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}

`tubeTricotProp` is defined in block ab80d19ff81d4140f of `new:partitioning-trichotomy` (Proposition N1.5), statement:

[ab80d19ff81d4140f]
\label{tubeTricotProp}
Fix $1\ge\zeta_1\ge\zeta_2\ge\zeta_3>0$. For $\eta>0$ sufficiently small, a nonempty family $\tubes$ of $\delta$-tubes with $\CFC(\tubes)\le\delta^{-\eta}$ admits centered tube models of a constant fraction of its labels in one narrow cap, containing the corresponding contracted tubes after a fixed similarity. A subpower refinement of these models satisfies one of the following, with $\delta$ now the model radius. For sufficiently small input radius use the input directly if it is already centered in a cap of aperture $1/1000$ with centers in $B(0,1/1000)$.
\begin{enumerate}
\item[(A)] The refined family satisfies the every-scale Frostman convex tests at error $\delta^{-\zeta_1}$ in Definition \ref{convexAtEveryScaleFromAssouadPaper}.
\item[(B)] There are $\delta\le\tau\le\delta^{\zeta_1/5}\rho<\rho\le1$ and balanced partitioning covers $\tubes_\tau$ of the refinement and $\tubes_\rho$ of $\tubes_\tau$. Every $\tau$ parent has relative fine error $\CFC(\tubes^{T_\tau})\lesssim\delta^{-\zeta_2}$. Every $\rho$ parent has at least $\delta^{\zeta_2}(\rho/\tau)^2$ intermediate tubes and $\CKT(\tubes_\tau^{T_\rho})\lesssim\delta^{-\zeta_2}$. The coarse family has $\CFC(\tubes_\rho)\lessapprox_\delta\delta^{-\eta}$.
\item[(C)] For $\delta\le a<b\le1$ and $a\le\delta^{\zeta_2/100}b$, the refinement has an essentially distinct, $\delta^{-\zeta_3}$-balanced partitioning cover $\mathcal W$ by congruent $a\times b\times2$ prisms. The cover factors it above and below for convex Frostman tests at error $O(\delta^{-\zeta_3})$, and $\CKT(\mathcal W[N_b(W)])\lesssim\delta^{-\zeta_3}$ for each $W$.
\end{enumerate}

`unitPlanarBrush` is defined in block a731dd1792a56d5b6 of `new:unit-planar-brush` (Lemma N1.8), statement:

[a731dd1792a56d5b6]
\label{unitPlanarBrush}
For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.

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
