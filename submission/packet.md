# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Strip witnesses
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 913caf932a585551db273312a124dd8a2e87a21f10eee3256bf0e820aa00459b (depth 4), 2592 lines, 48 pages
- resulting state: 47e7510db8a33b1fedab9b18aeedf98d9ef82ed72c2a0d6779701fa9dd862404 (depth 5), 2538 lines, 47 pages
- cut: 54 lines (an entry must cut at least 54, one page)
- obligations: 16

## Operations

### Operation 1: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Separated parent phases.

Removed by this operation (7 blocks):

[REMOVED b0373]
\begin{proof}[Proof of Lemma \ref{bigVolOrFactorFrostmanSlabLem}]
$\phantom{1}$\\
\noindent{\bf Step 1.}
We may suppose that $\rho\leq\delta^{\eps/10}$, or else Conclusion (B) follows by selecting a single $\rho$-tube that contains at least $\rho^4(\#\tubes)$ tubes from $\tubes$. We may also suppose that $\rho \geq \delta^{\eps/10}$, or else Conclusion (B) holds trivially by taking $\tubes'=\tubes$ and $\tubes_\rho'=\tubes_\rho$.

[REMOVED b0374]
By pigeonholing and replacing $\tubes_\rho$ by a subset $\tubes_{\rho,1}$, we can find a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ so that $\tubes_{\rho,1}$ is a balanced cover of $\tubes_1$, and furthermore each set $(\tubes_1^{T_\rho},Y^\rho)_{\delta/\rho}$ is $\gtrapprox_\delta\delta^{\eta}\gtrapprox_\rho\rho^{10\eta/\eps}$ dense.

[REMOVED b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.

[REMOVED b0376]
After further pigeonholing (which induces a further $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)$ and replaces $\tubes_{\rho,1}$ by a subset $\tubes_{\rho,2}$), we may suppose that the convex sets in $\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$ all have common dimensions (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$; call these dimensions $s\times t\times 1$. We may also suppose that the value of $\FS(\tubes_2^{T_\rho})$ is the same (up to a factor of 2) for all $T_\rho\in\tubes_{\rho,2}$, and that the mass $\sum_{T\in\tubes[T_\rho]}|Y_2(T)| $ is the same (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$.

[REMOVED b0377]
Let $\mathcal{W} = \bigcup_{T_\rho\in\tubes_\rho}\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$. To summarize, the situation is as follows:
\begin{itemize}
\item[(i)] We have $\sum_{T\in\tubes_2[T_\rho]}|Y_2(T)|\gtrapprox_\delta \delta^{\eps_1}\sum_{T\in\tubes[T_\rho]}|Y(T)|$ for each $T_\rho\in\tubes_{\rho,2}$.
\item[(ii)] We have a collection $\mathcal{W}$ of convex sets of dimensions $s\times t\times 1$, with $\tubes_2 \prec \mathcal{W} \prec \tubes_\rho$.
\item[(iii)] For each $T_\rho\in\tubes_{\rho,2}$, the sets $\bigcup_{\tubes_2[W]}Y_2(T),\ W\in\mathcal{W}[T_\rho]$ are disjoint.
\item[(iv)] For each $W\in\mathcal{W}$, we have $\FS(\tubes_2^W)\leq\delta^{-\eps_1}.$
\end{itemize}

[REMOVED ac491c79e2cdbb35c]
A positive parent slab of width $u$ has volume comparable to $u$ by the inner midpoint of its contained unit segment. In factor coordinates its width is $O(u\rho/s)$: the long axes differ by $O(\rho)$ and the transverse columns of the inverse parent normalization are $O(\rho)$. Averaging the factor tests by assigned count bounds the parent error by $O(\delta^{-\eps_1}\rho/s)$. Thus $s\ge\delta^{\eps/2}\rho$ gives (B) by balance and upward inheritance.

[REMOVED a70c1fc2310f2d7f3]
Otherwise (i) gives a point retaining $\gtrapprox_\delta\delta^{\eps_1}$ of its entering list. By (iii) it occurs in one factor, so the $O(t)$ direction cap and original broadness give $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Comparing with $s<\delta^{\eps/2}\rho$ gives
\begin{equation}\label{boundSvsT} s\le\delta^{\eps/400}t. \end{equation}


### Operation 2: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Separate stems from witnesses.

Removed by this operation (2 blocks):

[REMOVED b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[REMOVED b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.


### Operation 3: patch `ellipsoidLem` (Lemma 4.9)

Submitter's reason (a hint, never evidence): Use the cone of a section.

Removed by this operation (2 blocks):

[REMOVED b0105]
\begin{proof}
Without loss of generality we may suppose that the hyperplane $H$ is given by $\{x_1=0\}$. Let $f(t) = |U\cap \{x_1=t\}|^{\frac{1}{n-1}}$ (here $|\cdot|$ denotes $(n-1)$-dimensional Lebesgue measure), and let $I =\supp(f)$. Our task is to show that $|I|\leq K_n s/t$.

[REMOVED b0106]
By Brunn's theorem, $f$ is concave on $I$. The result now follows by comparing the estimates $t|U| = |U\cap N_s(H)|\leq (2s)(\sup f)^{n-1}$ and $|U|\geq K_n|I|(\sup f)^{n-1}$ (the latter is a consequence of the concavity of $f$).
\end{proof}


### Operation 4: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): One convolution bound.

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


### Operation 5: remove `new:positive-slab-inflation` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Separate stems from witnesses.

Removed: the statement below and its 4 proof blocks (25 lines).

[REMOVED a73155f66e019e254]
\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in(0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.


### Operation 6: add `new:strip-occupation` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Separate stems from witnesses.

New lemma, label `inflateTubesToSlabsLem`, printed as Lemma N5.1.

[NEW a09efc4c22ad39a77]
\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in(0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $U$ be a measurable subset of the unit ball and let $\tubes$ be a family of $\delta$ tubes. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap U\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|U\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$. The shaded case is $U=\bigcup_TY(T)$.

[NEW af036e02af4e81087]
Clip each middle interval to width four about its fine tube midpoint. This retains the tube and the shade $S\cap U$ since both lie in the unit ball. The clipped width is comparable to $\min(b,1)$, and $|S\cap U|\lesssim\delta$ together with density gives $b\lesssim\delta^{-\eta}$. Clipping thus costs only $\delta^{O(\eta)(\omega+\sigma/2)}$.

[NEW a3f10ea8c248ee240]
Choose a maximal essentially distinct subfamily of the clipped boxes. Half-volume overlap puts a box inside a fixed dilate of its representative by applying Lemma \ref{ellipsoidLem} to the three face slabs. Assign each tube accordingly. The dilated boxes have bounded conflict degree: all half-overlap neighbors lie in a fixed dilation in the original representative's John chart, with comparable volume and positive inradii there. Packing the original essentially distinct boxes gives bounded degree. Keep a color and a dyadic class of assigned loads $k$ by label count. For the $J$ chosen boxes $Q$, use its intersection with one assigned clipped witness set inside $U$.

[NEW a3804e93297595aca]
For the fixed contraction transport the witness subsets of $U$ as shades. The disjoint balanced fine loads give $M=\CKT\lesssim mw/(k|T|)$ and $\FS\lessapprox_\delta\ell$ for box volume $w\sim\delta\min(b,1)$, since positive capped strip volumes are comparable to their widths. The neighborhood convex test gives $D\lesssim\sqrt M$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $\eps/2$ give $\gtrsim\delta^{\eps/2}\min(b,1)^\omega J^{1-\sigma}w^{1-\sigma/2}M^{\sigma-1}\ell^{-\sigma}$ up to subpower factors. Substituting $M$ and $Jk\gtrapprox_\delta\#\tubes$ gives \eqref{betterBoundPlanks} after the clipping loss.


### Operation 7: add `new:dyadic-heavy-direction-cubes` (Lemma N5.2)

Submitter's reason (a hint, never evidence): One direction mesh.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.2.

[NEW abae6f5e99d98af89]
\label{findingGoodBroadness}
A finite nonempty direction multiset has selected lists broad inside their caps at scales $\geq\delta$ with constant error. The cap radius $\rho$ comes from a fixed $O(1+|\log\delta|)$-point mesh in $[\delta,1]$, and their centers are $100\rho$ separated. Each list contains $\gtrsim\rho^{\boldsymbol\beta}$ of the input, and together they retain a logarithmic fraction.

[NEW a64f3aec70e1ea01b]
In a small chart retaining fixed mass, remove a smallest dyadic cube of side $s\gtrsim\delta$ containing at least $cns^{\boldsymbol\beta}$ surviving entries, repeatedly until half the chart mass is removed, where $n$ is the input count and $c$ is fixed small. The root qualifies. Every strict descendant is below threshold, and a smaller cap meets $O(1)$ descendants of comparable side. For radii comparable to $s$ use the full list. Select a side by removed mass and a residue color. Use caps of radius $Cs$ with fixed $C$ for all charts, choosing the charts small enough and the residue spacing large enough for the stated radius and separation. For bounded-below $\delta$, use one unit cap from a fixed cover.


### Operation 8: add `new:translation-neighbor-test` (Lemma N5.3)

Submitter's reason (a hint, never evidence): Bounded phase neighbors.

New lemma, label `favorableCKTBdInsideRho`, printed as Lemma N5.3.

[NEW a25338061663d296e]
\label{favorableCKTBdInsideRho}
For $\eps>0$, let $0<\delta\le\rho\le1$ and let essentially distinct $\rho$ tubes $\mathcal R$ form a partitioning cover of $\tubes$ with $|\mathcal R|\le\delta^{-10}$. Use the shifts $\mathcal A$ from Lemma \ref{findingGoodRotationManyFamilies} for these assigned child lists. For each $R\in\mathcal R$, $\CKT((\bigsqcup_{A\in\mathcal A} A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes)$.

[NEW a9d457405406e1626]
An original parent contributing a translated child inside $N_{3\rho}(R)$ has corresponding unit endpoints within $O(\rho)$ of those of $R$, including the shift. Phase packing leaves $O(1)$ such parents. Sum their familywise convex estimates and use monotonicity on restriction.


### Operation 9: add `new:unit-plane` (Lemma N5.4)

Submitter's reason (a hint, never evidence): The unit case.

New lemma, label `EiContainedInPlane`, printed as Lemma N5.4.

[NEW a670694a3429193c0]
\label{EiContainedInPlane}
At $r=1$ under the hypotheses of Corollary \ref{LemEiContainedInPlaneRescaled}, one $O(\delta)$ slab contains $\gtrsim\delta^\eps$ of the incident mass.

[NEW ac822b2f20cdf09f6]
Use the slab about the middle plane of the output prism.


### Operation 10: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Terminal length test.

Removed by this operation (4 blocks):

[REMOVED b0424]
\begin{proof}[Proof of Proposition~\ref{grainsDecomposition}]
We proceed as follows. Let $\eta_0<\eta_1<\ldots<\eta_N$ be a sequence of numbers that we will determine below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta_0}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta_0}$ and $\FS(\tubes)\leq\delta^{-\eta_0}$. If $\eta_0$ is sufficiently small depending on $\eta_1$, then we can apply the iteration base case, Lemma \ref{existsTwoScaleGrainsLem}, with $\eta_1$ in place of $\eps$. If Conclusion (A) of Lemma \ref{existsTwoScaleGrainsLem} holds, then Conclusion (A) of Proposition \ref{grainsDecomposition} holds, and we are done.

[REMOVED a9e2d290b6964e316]
In (C) use the $\delta^{\eta_1}$ refinement at common tolerance $\eta_1$.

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


### Operation 11: remove `corOfInflateTubesToSlabsLem` (Corollary 5.19)

Submitter's reason (a hint, never evidence): Unused round corollary.

Removed: the statement below and its 0 proof blocks (10 lines).

[REMOVED b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}


### Operation 12: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Terminal length test.

Removed by this operation (1 blocks):

[REMOVED b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### Operation 13: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): One direction mesh.

Removed by this operation (1 blocks):

[REMOVED a2ea1d0bbb6f77c92]
Use the empty cover for empty shades. At an occupied point let $n$ be its entering direction count with repetitions. In a fixed small chart capturing a constant fraction, repeatedly remove a smallest dyadic cube of side $s$ on the mesh stopped at $s\sim\delta$ containing at least $cns^{\boldsymbol\beta}$ of the surviving entries, until half that chart mass is removed. The chart root qualifies for small fixed $c$. Every strict descendant is below threshold, so a cap at radius $v\in[\delta,s]$ meets boundedly many comparable descendants and counts $O(nv^{\boldsymbol\beta})$ entries. This makes the removed list broad in its containing cap of radius $Cs\in[\delta,1]$, using its own total when $v\sim s$. For bounded-below $\delta$ use one cap from a fixed cover. Select a common cap radius $\rho$ and dyadic list count $[\nu,2\nu)$ by incidence, and retain a residue color of the cells by incidence so their caps at any point have centers $100\rho$ separated. Each list retains $\gtrsim\rho^{\boldsymbol\beta}n$ entries, so at most $O(\rho^{-\boldsymbol\beta})$ lists occur per point. Call the selected fine shades $Y_2$.


### Operation 14: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Terminal length test.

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

[NEW a85c3dfcd3b7dc645]
For bounded-below $\delta$ one average shade gives (A) by packing. Take $\eps\le1$. If $\rho>\delta^{\eps/10}$, select one parent by incidence, retaining $\gtrsim\rho^4$ by packing. Its original fine population is $\gtrsim\delta^\eta\rho^4\#\tubes$, so its relative slab error is $O(\delta^{-2\eta}\rho^{-4})$ by pulling back capped strip widths. If $\rho<\delta^{1-\eps/10}$, every positive relative slab has volume $\gtrsim(\delta/\rho)^2$. Both give (B), using upper slab inheritance by balance.

[NEW acab205ac11995c37]
Otherwise put $d=\delta/\rho\le\delta^{\eps/10}$ and choose $\eps_1\le\eps\min(1,\boldsymbol\beta)/1600$ small for inflation. Color parents whose slopes and transverse intercepts are within a large fixed multiple of $\rho$, retaining one color by incidence. The degree is bounded by phase packing. Drop parents below density $\delta^{2\eta}$ and apply Proposition \ref{slabWolffFactoring} at scale comparable to $d$ and loss $\eps_1/3$ in each parent chart, where tube diameters are comparable to one and inradii $\gtrsim d$. Pull the factors back without clipping. A fine tube contained in a pulled-back factor has phases within $O(\rho)$ of its parent, since the normalized factor is in the unit ball. Thus no child belongs to a factor from another surviving parent. The relative tests are preserved by affine covariance of the John chart. Choose common pulled-back John dimensions $s,t,1$ by incidence, retaining groups whole, and call the resulting partition factors $\mathcal W$. Their shade unions are disjoint inside each parent and each relative slab error is at most $\delta^{-\eps_1}$. The selection retains $\gtrapprox_\delta\delta^{\eps_1/3+2\eta}$ of the entering incidence. Balance fine loads per parent by incidence. Write $(\tubes_2,Y_2)$ for this selection.

[NEW af39c9faaca1113fe]
In each retained parent, a positive slab of width $u$ has volume comparable to its capped width. Its image in factor coordinates has width $O(u\rho/s)$, since the long axes differ by $O(\rho)$ and the transverse scaling of the parent is $\rho^{-1}$. Averaging the factor bounds by assigned count gives relative slab error $O(\delta^{-\eps_1}\rho/s)$. If $s\ge\delta^{\eps/2}\rho$ this proves (B), the upper test following by balance. Otherwise some retained point keeps $\gtrapprox_\delta\delta^{\eps_1}$ of its parent list. All its retained labels are from one factor by disjointness, in a cap of width $O(t)$. Entering relative broadness forces $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$, hence
\begin{equation}\label{boundSvsT}s\le\delta^{\eps/400}t.\end{equation}

[b0385]
\medskip

[NEW a79d0e8f363cfefc6]
Regularize each shade $Y_2(T)$ to $Y_3(T)$ by Lemma \ref{everySetHasARegularShadingLem}. In each parent keep points retaining at least $c\delta^{3\eps_1/2}$ of the entering list, charging the discard to entering incidence. Use those points as $Y_4$, and let $\tubes_4$ consist of stems with $|Y_4(T)|\ge\delta^{3\eps_1/2+2\eta}|T|$. Both discarded masses are negligible relative to the entering retained mass. Use every label of $\tubes_3=\tubes_2$ as a partner: disjoint group shades and entering broadness give a partner from the stem factor at angle $\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Its full $Y_3$ is still available. The stem count and slab losses are powers $\delta^{O(\eps_1+\eta)}$, and the convex error decreases. Test the stems against $U=\bigcup_{T\in\tubes_3}Y_3(T)$.

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### `ellipsoidLem` (Lemma 4.9) after this entry, in full

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

[NEW a78b8f3b764c5cf4c]
Fubini gives a section in the band with area at least $t|U|/(2s)$. Its cone to any point of $U$ lies in $U$, so the cone height is at most $2ns/t$. Add the section distance at most $s$.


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

[NEW a8791a20f45ec0d02]
Apply Lemma \ref{existsTwoScaleGrainsLem} at the first tolerance. Its (A) gives the volume conclusion. In (C), take its quantitative refinement with the common move hypotheses. Apply Lemmas \ref{squareGrainsGetLonger} and \ref{WiderGrainsSmallCKT} in order with successive tolerances. Any (A) ends the proof by absorbing earlier population losses in its gain, and (C) restarts it. Two (B) outputs preserve dimensions and supply the common robust grain data, the radius bound and the local convex test.

[NEW a456d3e81aaa7abf9]
On these data test the length inequality with $\zeta/2$. If it fails, let $N_j$ and $U_j$ be the current fine count and shaded union, and $N_0$ the original count. The singleton slab test gives $N_0\delta\gtrsim\delta^\eta$. The refinement and original density give $N_j\ge\delta^L N_0$ with $L$ the initial density exponent plus the preceding losses. Unless the proposition already gives (A), $|U_j|/(N_j|T|)\lesssim\delta^{\omega-\alpha-\sigma\eta-L}\le\delta^{\omega/2}$. Use Corollary \ref{grainsDecompFromBroadCor} at the next tolerance below $\omega/4$. It preserves $\rho$, returns thickness $\delta$ and gives length $\gtrsim(\rho/\delta)(\#\tubes_\rho/N_j)\ge\delta^{-\zeta/3}c$. The convex error decreases and the slab error costs only the inverse retained count fraction. Restart.

[NEW a535557d3a3bdebd7]
Otherwise stop. Each restart increases $c\rho^{\omega/200}$ by a fixed power of $\delta^{-1}$: a Square step can lose at most $\delta^{\omega/200}$ from the radius, and the other steps increase this quantity directly. Its bounded exponent range gives a fixed iteration count. Choose tolerances backwards below each later gain, reserving the final slab tolerance. Their total with $\eta$ is below $\zeta/4$.

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a8af2218ffc1fe400]
Use Lemma \ref{findingGoodBroadness} on each occupied point’s incident labels. Keep a common mesh radius $\rho$ and dyadic list size $[\nu,2\nu)$ by incidence, defining $Y_2$. There are $O(\rho^{-\boldsymbol\beta})$ lists per point by their lower counts. Use the empty cover for empty shades.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[a25d322d8433117da]
Let $d$ be the incidence fraction retained in the parent selection. At a point each old cap contributes to only $O(1)$ parent lists by endpoint comparison and phase packing; each parent sees $O(1)$ old caps. Drop lists below $c d\nu$, costing $O(cd\nu)$ per old cap and less than half the retained incidence for small $c$. Dividing the cap estimates by list size and using the relative slope map gives broadness $O(d^{-1})$. Total point count is $O(\rho^{-\boldsymbol\beta}\nu)$, which bounds the number of surviving parent lists by $O(d^{-1}\rho^{-\boldsymbol\beta})$.


## Obligations

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:ellipsoidLem

Is the proof of `ellipsoidLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:strip-occupation

Is the proof of the new unit `new:strip-occupation` (operation above) a complete and correct proof of its statement?

### O-proof:new:dyadic-heavy-direction-cubes

Is the proof of the new unit `new:dyadic-heavy-direction-cubes` (operation above) a complete and correct proof of its statement?

### O-proof:new:translation-neighbor-test

Is the proof of the new unit `new:translation-neighbor-test` (operation above) a complete and correct proof of its statement?

### O-proof:new:unit-plane

Is the proof of the new unit `new:unit-plane` (operation above) a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:betterBoundPlanks@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`. That label was defined by text this entry removes and is now defined by the new block a09efc4c22ad39a77 of `new:strip-occupation`. Does the passage still hold, read with the new text in place of the old?

Old text of `betterBoundPlanks`:

[REMOVED a73155f66e019e254]
\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in(0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.

New text of `betterBoundPlanks`:

[NEW a09efc4c22ad39a77]
\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in(0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $U$ be a measurable subset of the unit ball and let $\tubes$ be a family of $\delta$ tubes. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap U\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|U\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$. The shaded case is $U=\bigcup_TY(T)$.

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a09efc4c22ad39a77 of `new:strip-occupation`. Does the passage still hold, read with the new text in place of the old?

Old text of `inflateTubesToSlabsLem`:

[REMOVED a73155f66e019e254]
\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in(0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.

New text of `inflateTubesToSlabsLem`:

[NEW a09efc4c22ad39a77]
\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in(0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $U$ be a measurable subset of the unit ball and let $\tubes$ be a family of $\delta$ tubes. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap U\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|U\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$. The shaded case is $U=\bigcup_TY(T)$.

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0251

The kept passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a09efc4c22ad39a77 of `new:strip-occupation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.


### O-ref:inflateTubesToSlabsLem@b0372

The kept passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a09efc4c22ad39a77 of `new:strip-occupation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block af39c9faaca1113fe of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED a70c1fc2310f2d7f3]
Otherwise (i) gives a point retaining $\gtrapprox_\delta\delta^{\eps_1}$ of its entering list. By (iii) it occurs in one factor, so the $O(t)$ direction cap and original broadness give $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Comparing with $s<\delta^{\eps/2}\rho$ gives
\begin{equation}\label{boundSvsT} s\le\delta^{\eps/400}t. \end{equation}

New text of `boundSvsT`:

[NEW af39c9faaca1113fe]
In each retained parent, a positive slab of width $u$ has volume comparable to its capped width. Its image in factor coordinates has width $O(u\rho/s)$, since the long axes differ by $O(\rho)$ and the transverse scaling of the parent is $\rho^{-1}$. Averaging the factor bounds by assigned count gives relative slab error $O(\delta^{-\eps_1}\rho/s)$. If $s\ge\delta^{\eps/2}\rho$ this proves (B), the upper test following by balance. Otherwise some retained point keeps $\gtrapprox_\delta\delta^{\eps_1}$ of its parent list. All its retained labels are from one factor by disjointness, in a cap of width $O(t)$. Entering relative broadness forces $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$, hence
\begin{equation}\label{boundSvsT}s\le\delta^{\eps/400}t.\end{equation}

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### O-ref:inflateTubesToSlabsLem@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a09efc4c22ad39a77 of `new:strip-occupation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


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


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`LemEiContainedInPlaneRescaled` is defined in block aaa6804d062a9210b of `new:local-planar-exits` (Corollary N4.1), statement:

[aaa6804d062a9210b]
\label{LemEiContainedInPlaneRescaled}
Given $\eps,\beta>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. There are nested prisms of dimensions comparable to $\delta,c,c$ and $\delta,r,r$. The inner prism lies in the $h/2$-ball about a retained point and contains subshades retaining $\gtrsim\delta^\eps$ of the incidence and mass $\gtrsim\nu\delta^{1+\eps}c^2$. Each retained tube exits the inner prism through its long ends, with the projected axial choice of Remark \ref{remarkLongEndsExitSquareGrain} when the contributing directions have axial speed bounded below.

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

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.5), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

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

`existsTwoScaleGrainsLem` is defined in block a2678323c0aadbdb7 of `new:initial-grain-data` (Lemma N3.2), statement:

[a2678323c0aadbdb7]
\label{existsTwoScaleGrainsLem}
A shaded tube family has a subpower refinement with a balanced partitioning $\rho$ cover, subpower relative broadness error, and $\lessapprox_\delta\rho^{-\boldsymbol\beta}$ active parents per point.\label{findingBroadScale} Assume also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For every tolerance $\eps$ and sufficiently small $\eta$, an input of density at least $\delta^\eta$ and $\CKT,\FS\leq\delta^{-\eta}$ either satisfies (A) of \eqref{volumeLowerBoundConclusionA}, for suitable gain and constant, or (C) has a $\delta^\eps$ refinement giving the common move input at tolerance $\eps$ with $a=\delta$.

`findingGoodRotationManyFamilies` is defined in block a94c551ebfbc6744e of `new:local-translation-averaging` (Lemma N4.4), statement:

[a94c551ebfbc6744e]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation}

`grainsDecompFromBroadCor` is defined in block b0395 of `grainsDecompFromBroadCor` (Corollary 7.17), statement:

[b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

`slabWolffFactoring` is defined in block adcf5c6e9a6cefa5f of `new:nested-slab-factors` (Proposition N3.3), statement:

[adcf5c6e9a6cefa5f]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ be essentially distinct convex bodies in the unit ball of $\RR^3$, of diameter at least $d_0$ and inradius at least $\delta$, shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U^\prime,Y^\prime)$ retaining $\gtrsim\delta^\eps\sum_U|U|$ shaded volume and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$.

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
