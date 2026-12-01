# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Signed volume
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 67bdf5f0c627ee264486682afb217b7dbd539df9c5839ced581b95d60fe580d5 (depth 2), 4328 lines, 81 pages
- resulting state: 3f1eb2128f7ed20f5e76f7df999b51393d7e0505af30f63f5da06d96e3f16156 (depth 3), 2608 lines, 49 pages
- cut: 1720 lines (an entry must cut at least 54, one page)
- obligations: 19

## Operations

### Operation 1: patch `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the stated bounds.

Removed by this operation (1 blocks):

[REMOVED b0237]
\noindent {\bf Step 5.}
It remains to analyze the RHS of \eqref{volumeBdTrappedInPrisms}. Our analysis will differ for Parts (A) and (B) of Proposition \ref{aLLbProp}. We begin with Part (A). We have $\tilde m \lesssim \delta^{-\eta}$, and since $\mathcal{W}_1$ is a $\approx_\delta\delta^{-O(\eta)}$ balanced cover of $\tubes_1$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (i.e.~Frostman Wolff constants are inherited upwards) we have $ \delta^{\eta} \tilde \ell \lessapprox_\delta \FS(\tubes)=\ell$. Since  $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning cover of $\tubes$,
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$,  and $\mathcal{W}_1$ is a refinement of $\mathcal{W}$, we have
$(\#\mathcal{W}_1)|W|\gtrapprox_\delta \delta^{\eta}m^{-1}(\# \tubes)|T|$. The RHS of \eqref{volumeBdTrappedInPrisms} becomes
\[
\delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\Big( m^{-3/2} \ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma},
\]
as claimed.


### Operation 2: remove `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 63 proof blocks (420 lines).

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


### Operation 3: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

Removed by this operation (6 blocks):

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

[REMOVED b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.

[REMOVED b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### Operation 4: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 14 proof blocks (115 lines).

[REMOVED b0683]
\begin{lem}\label{bigVolumeOrFineDivisions}
Let $\sigma\in(0,2/3]$; $\omega,\eps>0$ and $N\geq 1$. Suppose that $\cE(\sigma,\omega)$ is true. Then there exists $\eta,\alpha,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\[
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
		\]


	\item[(B)] There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a number $J\leq 2^N$; scales $\delta=\rho_J<\rho_{J-1}<\ldots<\rho_0 = 1$; and sets $\tubes_{\rho_j},\ j=0,\ldots,J$, so that the following holds
	\begin{itemize}
		\item[(i)] $\rho_{i+1}/\rho_i\geq \delta^{(1-\omega/100)^N}$ for each $i = 0,\ldots,J-1$.
		\item[(ii)] $\tubes' = \tubes_{\rho_J},$ and $\tubes_{\rho_0}$ consists of a single 1 tube.
		\item[(iii)] For each $i=1,\ldots,J-1$ and each $T_{\rho_{i-1}}\in\tubes_{\rho_{i-1}}$, we have that $\tubes_{\rho_i}^{T_{\rho_{i-1}}}$ factors $\tubes_{\rho_{i+1}}^{T_{\rho_{i-1}}}$ from above and below with regard to the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error $\delta^{-\eps}$.
	\end{itemize}
\end{itemize}
\end{lem}


### Operation 5: remove `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 3 proof blocks (26 lines).

[REMOVED b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}


### Operation 6: add `new:direct-grain-volume` (Lemma N3.1)

Submitter's reason (a hint, never evidence): Use the common direct volume alternative.

New lemma, label `directGrainVolume`, printed as Lemma N3.1.

[NEW ac37a26b6aa182104]
\label{directGrainVolume}
\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$. 
Under the common setup of Section \ref{movesParallelStructureSec}, this is conclusion (A) for each move with its row of the table. For every $\eps>0$ the same estimate gives (A) of the slab alternative for any balanced $\rho$ cover with the entering broadness. In particular, each of the three move disjunctions and the slab factorization disjunction holds via its volume branch. For every $\zeta>0$ and $0<\sigma\le2/3$, this also gives the volume alternative of the refined induction estimate under the same entering two tests, with $\alpha=\omega/2$.

[NEW a00d4d610978c5633]
Apply $\cD(\boldsymbol\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\boldsymbol\omega/2$. The required density tolerance and the two entering convex and slab tests are exactly the ones in that assertion.


### Operation 7: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Direct estimate.

Removed by this operation (1 blocks):

[REMOVED b0702]
\begin{proof}[Proof of Proposition \ref{improvingProp}]
Fix $\omega,\sigma>0$ and suppose that $\cE(\sigma,\omega)$ is true. Let $\eta_1$ be the output of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with $\omega/2$ in place of $\eps$. Let $\alpha_2,\eta_2,c_2$ be the output of Lemma \ref{bigVolumeOrKatzTaoAllScales} with $\eta_1$ in place of $\eps$. Then for every pair $(\tubes,Y)_\delta$ that is $\delta^{\eta_2}$ dense and satisfies $\CKT(\tubes)\leq\delta^{-\eta_2}$, $\FS(\tubes)\leq\delta^{-\eta_2}$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega - \min(\alpha_2,\omega/2)}(\#\tubes)|T|\Big((\#\tubes)|T|\Big)^{-\sigma}.
\end{equation}
In particular, we have that $\cD(\sigma,\omega-g(\sigma,\omega))$ is true, where $g(\sigma,\omega) = \min(\alpha_2,\omega/2)$.
\end{proof}


### Operation 8: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Direct estimate.

Removed by this operation (2 blocks):

[REMOVED b0760]
\begin{proof}
The proof uses a standard ``bilinear'' or ``robust transversality'' argument to reduce to the case where a typical pair of intersecting tubes make large angle (i.e.~the unit vectors $\operatorname{dir}(T)$ and $\operatorname{dir}(T')$ are far from parallel), followed by Wolff's hairbrush argument. Since these arguments are covered in detail elsewhere (see e.g.~\cite[\S 2.4]{KaZa21}), we will just provide a brief sketch.

[REMOVED b0761]
Fix $\eps>0$ and let $\eta>0$ be a small quantity to be chosen below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Applying standard reductions, we may replace $(\tubes,Y)_\delta$ by a $\geq\delta^{\eta}$ dense refinement so that the following holds: There exists a number $\theta\in[\delta,1]$ so that for each $x\in \bigcup_{T\in\tubes}Y(T)$, there is a vector $v = v(x)$ so that $\angle(v, \operatorname{dir}(T))\leq\theta$ for each $T\in\tubes$ with $x\in Y(T)$, and for each unit vector $w\in\RR^3$ and each $r\in[\delta,\theta]$, we have
\[
\#\{T\in\tubes_Y(x),\ \angle(w, \operatorname{dir}(T))\leq r \} \leq (r/\theta)^\eta \#\tubes_Y(x).
\]
Furthermore, there exists a balanced partitioning cover $\tubes_\theta$ of $\tubes$, so that
\begin{equation}\label{broadAtScaleTheta}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| = \sum_{T_\theta\in\tubes_\theta}\Big|\bigcup_{T\in\tubes[T_\theta]}Y(T)\Big|.
\end{equation}
After a further refinement, we may suppose that each set $\tubes^{T_\theta}$ is $\delta^{3\eta}$-dense. Note that $\tubes^{T_\theta}$ is a set of $\delta/\theta$ tubes that satisfies the broadness condition
\[
\#\{T^{T_\theta}\in\tubes^{T_\theta}_{Y^{T_\theta}}(x),\ \angle(w, \operatorname{dir}(T^{T_\theta}))\leq r \} \leq r^\eta \big(\#\tubes^{T_\theta}_{Y^{T_\theta}}(x)\big),
\]
for all unit vectors $w$ and all $r\in[\delta/\theta,1]$. Thus a standard application of Wolff's hairbrush argument \cite{Wol95} for 2-broad tubes shows that
\[
\Big|\bigcup_{T^\theta\in\tubes^{T_\theta}}Y^{T_\theta}(T^{T_\theta})\Big| \gtrsim \delta^{(5/3)(3\eta)}(\delta/\theta)^{1/2}\Big((\delta/\theta)(\#\tubes^{T_\theta})\Big)^{1/2}.
\]
By \eqref{broadAtScaleTheta}, we conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{5\eta}\delta^{3/2}\theta^{1/2}\sum_{T_\theta\in\tubes_\theta}(\#\tubes^{T_\theta})^{1/2}\gtrsim \delta^{5\eta}\delta^{3/2}\theta^{1/2}(\#\tubes_\theta)^{1/2}(\#\tubes^{1/2}).
\]
\eqref{desiredTubesBd} now follows from the observation that $\#\tubes[T_\theta]\leq \theta \FS(\tubes)(\#\tubes)\lessapprox_\delta \delta^{-2\eta}\theta (\#\tubes)$, and thus $\#\tubes_\theta\gtrapprox_\delta \delta^{2\eta}\theta^{-1}$.
\end{proof}


### Operation 9: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 3 proof blocks (29 lines).

[REMOVED b0698]
\begin{lem}\label{bigVolumeOrKatzTaoAllScales}
Let $\sigma\in(0,2/3]$ and $\omega,\eps>0$. Suppose that $\cE(\sigma,\omega)$ is true. Then there exists $\eta,\alpha,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\[
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
		\]


	\item[(B)] There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that satisfies the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eps}$ (recall Definition \ref{KatzTaoConvexWolffAtEveryScaleDefn}).
\end{itemize}
\end{lem}


### Operation 10: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Use only the volume branch.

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


### Operation 11: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

Removed by this operation (2 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.

[REMOVED b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


### Operation 12: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 27 proof blocks (163 lines).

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


### Operation 13: remove `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): No proof use.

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


### Operation 14: remove `broadnessUnion` (Lemma 7.12)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 0 proof blocks (4 lines).

[REMOVED b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}


### Operation 15: remove `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 93 proof blocks (669 lines).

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


### Operation 16: add `new:frostman-zero` (Theorem N3.2)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

New theorem, label `frostmanZero`, printed as Theorem N3.2.

[NEW a0ef49fb27efaa7bc]
\label{frostmanZero}
\label{weakerPropEquivDE}The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. For $0<\sigma\le2/3$ the weak tube assertion $\TcE(\sigma,0)$ holds as well.

[NEW a17204103ec73e56d]
Fix $0<s\le2$ with $A(s)$. For fixed power gains use counterexample sequences with density $\delta^{o(1)}$ and required errors $\delta^{-o(1)}$, taking the input tolerance and lower-bound constant to zero. Bounded scales follow by packing and an average shade. In each original or round chart keep a $1/1000$ cap and separated phase color by incidence, contract into $B(0,1/1000)$ and extend centered units. Containment transfers convex tests and shades. In half-incidence subshadings keep labels above half their mean density, preserving a subpower count and the test slack.

[NEW ad05e9ed4c859ae9e]
Put $\nu=s/(20(1+s))$. Choose $e$ below half the all-scale tolerance of Theorem \ref{WZThm52} at loss $s/2$ and $0<e'<\min(e,\nu/2)$. Run the Frostman case of Lemma \ref{balancedConvexGaps} with initial density and global error sufficiently small. The short-gap alternative is Theorem \ref{WZThm52}. In a long normalized gap of fine radius $d=\tau/\theta$, the actual middle family has a small global Frostman error. On every intermediate scale $u$ in its core range, at least one surviving $u$ parent has relative error at least a fixed positive power. Writing $F$ for the middle global error and $N_u$ for the parent count, balance and the global test bound every relative error by $\lessapprox_\delta F N_u u^2$. Hence $N_u u^2\gtrapprox_\delta\delta^{-\eta_{j+1}/8}\ge d^{-\eta_{j+1}/8}$ if $\eta_j\ll\eta_{j+1}$. Proposition \ref{frostmanSignedGain} supplies both hypotheses of Proposition \ref{occupiedFrostmanProfile}; apply it inside that normalized gap at exponent $\eta_{j+1}/8$. Pass their dense parent shades through the other gaps by Lemma \ref{roundDensityProduct}. In relative scales at least $\delta^L$, use an average shade at cost $\delta^{2L}$ times its density, with $L$ below the gain. On smaller scales take the entering losses below $L$ times the relative tolerances. Their arbitrary-error bounds multiply the scale powers to $\delta^s$ and cost only small relative error powers. Choose $\eta_j$ backwards: apply the profile calculation at exponent $\eta_{j+1}/8$, writing its gain as $d^{-h_j}\ge\delta^{-e h_j}$. Take $\eta_j$ small compared to $e h_j/J_0$ and to $e$ times the input tolerance in that calculation. Take $1/M\ll\min_j(\eta_{j+1},e h_j)$, so the gain survives multiplication. This proves $A(s-g)$ for some $g>0$, choosing $g<s/2$. The admissible rates in $[0,2]$ include $2$ by one average shade and contain their infimum by spending half the arbitrary loss on a rate within that distance of it. Its infimum is therefore zero. The arbitrary-error and uniform shape bounds of Lemma \ref{frostmanPrismEstimates} give $\cE(\sigma,0)$, hence $\cD(\sigma,0)$. In the weak tube case use the same estimate at half the requested loss. The entering slab test gives $\ell^{-\sigma}\ge\delta^{\sigma\eta}$, which is absorbed by taking $\sigma\eta$ below the remaining loss.


### Operation 17: add `new:signed-frostman-gains` (Proposition N3.3)

Submitter's reason (a hint, never evidence): Prove the signed population gains as an input to the profile argument.

New proposition, label `frostmanSignedGain`, printed as Proposition N3.3.

[NEW a929d829281a645e2]
\label{frostmanSignedGain}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{frostmanPrismEstimates}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$.

[NEW af946d08d85ab3a0a]
For a fixed power gain, failure at every tolerance and constant yields a sequence with density $\delta^{o(1)}$ and required entering errors $\delta^{-o(1)}$. Bounded scales follow by packing and an average shade. Discard labels below half the average density, and apply Lemma \ref{centeredTubeModels} by count. The subset has an individual floor and contains the contracted shades in its new models. The convex tests transfer by containment and fixed volume ratios. Fixed factors in the thresholds are absorbed by the strict exponent margins below. Use the same normalization for round charts after half-incidence restrictions, retaining labels above half their new average density.

[NEW a4735894e5a49d9d3]
Use Lemma \ref{balancedPhaseMesh} for the mesh and Lemma \ref{roundDensityProduct} for the volume product. If a normalized shortest side is $\ge\delta^L$, a single average shade costs at most a factor $\delta^{2L}$ times its density, since $b^s/F\lesssim1$. In the other charts take the entering errors below $L$ times the corresponding relative tolerances, with $L$ smaller than the power gains.

[NEW a95020efef60bc39d]
Given $\xi>0$, we claim gains $\delta^{s-h}$ under the small convex Frostman test if $D=N\delta^2\ge\delta^{-\xi}$, and $\delta^{s-h}D$ under the small convex Katz--Tao test if $D\le\delta^\xi$, at sufficiently small density and test losses. The common admissible upper interval contains $(2,\infty)$, since $\delta^2\le D\lesssim\delta^{-2}$ by packing. Suppose their infimum $\xi_0$ is positive. Write $\zeta_1,\zeta_2,\zeta_3$ for the trichotomy tolerances. Choose $\zeta_1$ below the all-scale tolerance of Theorem \ref{WZThm52} at loss $s/2$, and choose the upper-test stopping margins for the all-scale sticky bound at that loss. Both middle gaps have logarithmic length $\ge c>0$. Choose admissible $\xi_0<\xi'<\xi''<(1+c/4)\xi_0$ and its common gain $h\le s/4$. Choose $\ell\ll c\xi_0$, then the second trichotomy and stopping losses below the threshold margins, $\ell h$ and $\ell$ times its input tolerance. Take $\zeta_3$ small compared with the flat aspect gain and its prism tolerances, and the entering loss much smaller still.

[NEW a0efe27449b4794da]
For high $D$, drop labels of density below $\delta^\eta/2$ and apply Proposition \ref{tubeTricotProp} to the actual centered fine family. Every retained label keeps its original transported shade floor. In (A), Theorem \ref{WZThm52} at loss $s/2$ gives the gain. In (C), use each factor's full group of contained fine labels. The original balanced-cover hypothesis and the individual shade floor give the count and density hypotheses of Lemma \ref{balancedPrismProduct}; the two relative convex tests are the other clauses of (C). Since $b/a\ge\delta^{-\zeta_2/100}$, use the product estimate at $\eps<s\zeta_2/200$ and take $\zeta_3$ and then the entering losses below its tolerance. In the low-$D$ case use Lemma \ref{balancedConvexGaps}. Its every-scale alternative gives the gain by Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[NEW aba64e3072098cb6e]
In the remaining three-gap case write $r_i,k_i$ for the radius ratios and branching counts, $D_i=k_i r_i^2$ and $t_i=\log(r_i)/\log(\delta)$. Nesting gives $\sum_i t_i=1$, and retention gives $|\log_{1/\delta}(\prod_iD_i/D)|=O(J_0u+\eta)+o(1)$. Put $\iota=1$ in the high case and $\iota=-1$ in the low case. If some endpoint has $t_i\ge\ell$ and $D_i^\iota\ge r_i^{-\xi''}$, apply the gain at $\xi'$ there, preserving the strict slack in half-incidence refinements. Use the arbitrary-error estimate on the other gaps with the local Frostman errors in the high case (the middle error is at most $O(\delta^{-2\zeta_2})$ by dividing its upper test by its normalized population), or small upper errors $M_i$ and $1/F_i\sim D_i/M_i$ in the low case. Use the marked-cell product with $L\ll\ell h$, gaining $\delta^{-\ell h}$ before the small test and near-unit losses. Otherwise both end contributions to $\log_{1/\delta}(D_i^\iota)$ sum to at most $(1-t_2)\xi''+4\ell+o(1)$ by phase packing and the singleton volume bound in the near-unit cases. For small losses and $\xi$ close to $\xi_0$, the middle contribution is at least $t_2\xi_0/4$. This contradicts the intermediate upper test in the high trichotomy branch (B), where $D_2\lesssim\delta^{-\zeta_2}$. In the low case it gives $D_2\le r_2^{\xi_0/4}$.

[NEW a8ab97494a6e2a70a]
Write $r=r_2$. The stopping rule gives the robust high upper test on the interior mesh. Choose a mesh scale $\rho$ within a factor $\delta^{-O(1/M)}$ of $r^{1-2e'}$, where $e'\ll \xi_0$ is the interior margin. Factor by Proposition \ref{assignedConvexFactoring}. Enlarge comparable boxes to common sides. Constant volume ratios preserve both tests, the upper one also by containment. Color half-overlap conflicts using that upper test in fixed John dilates, retaining full groups by load. Their assigned loads give $a^2\lesssim\sum_V|V|\lessapprox_r D_2(\rho/r)^2$ for the short sides $a\le b$ of the length-one factors. Hence $a\lesssim r^{\xi_0/10}$ for small $e'$ and mesh error. If $b\geq r^{2e'}$, this gives a fixed eccentricity power. Otherwise choose the next larger mesh scale $b'$ bigger than a fixed multiple of $b$. It remains in the admissible interior since $b\gtrsim\rho$ and the mesh is sufficiently fine. Keep the whole assigned $\tau$ subtrees, meeting the $\delta^u$ leaf floor by balance and subpower retention. Each $b'$ parent contains its attached rectangular factors after a fixed dilation: all fine axes in a factor have endpoint phases within $O(b)$, while distinct $b'$ parents have separated phases. Charge one factor per nonempty parent, with $O(1)$ charges per factor. The upper convex test on these factors bounds the $b'$ parent Katz--Tao constant by $\lessapprox_r b'^2/(ab)$. The robust high test at $b^\prime$ is at least $\delta^{-\eta_{j+1}/4}$, hence $b/a\ge\delta^{-\eta_{j+1}/8}$ by taking the mesh error sufficiently small. Use the eccentric volume product at this middle gap. The $\rho$ families in each factor have small convex Frostman error. Select an original union density class $B$ on physical $a$-cubes by retained incidence. Drop groups of negligible retained density and balance loads by incidence. In each $\rho$ tube the selected fine shades induce a dense shade on $\rho$ axial cells, by the fine incidence capacity per cell. Its points lie near the retained fine witnesses at distance $O(\rho)\leq O(a)$. Apply Lemma \ref{inducedFrostmanShade} to these $\rho$ shades. The dense factor shades are within $O(a)$ of the $\rho$ shades and thus of the fine witnesses. If there are $J$ factors, their convex Frostman error is at most $\lessapprox_r(Jab)^{-1}$. The normalized fine family in each factor has arbitrary convex Frostman error at most $\lessapprox_r M_{\rm fine}ab/(N_{\rm fine}r^2/J)$ by its absolute upper test and balanced loads. The product of the two errors is at most a subpower multiple of $M_{\rm fine}/(N_{\rm fine}r^2)$. Apply the two prism estimates of Lemma \ref{frostmanPrismEstimates} and integrate over the induced coarse union. Each $V$ meets $O(|V|/a^3)$ cubes, so the selected local fine union is at most $O(B|V|)$. Its prism lower bound therefore bounds $B$ below. Every induced coarse point has original fine density $\gtrsim B$ in an $O(a)$ ball; Fubini yields the product. The product of middle scales is $rb/a$, which gives the required power gain at this gap. Choose each $\eta_j$ below the next gain and the relative prism input tolerances. Multiplication gives the low-population gain, so both gains hold at the same $\xi<\xi_0$, a contradiction.


### Operation 18: remove `corOfInflateTubesToSlabsLem` (Corollary 5.19)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 0 proof blocks (10 lines).

[REMOVED b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}


### Operation 19: add `new:balanced-prism-product` (Lemma N3.4)

Submitter's reason (a hint, never evidence): Separate the conditional volume product from population selection.

New lemma, label `balancedPrismProduct`, printed as Lemma N3.4.

[NEW aa2d6bd6f229b5af4]
\label{balancedPrismProduct}
Assume $A(s)$ of Lemma \ref{frostmanPrismEstimates} for some $0\le s\le2$. For each $\eps>0$ take $\eta>0$ sufficiently small. Let $\delta\le a\le b\lesssim1$ and let coarse convex bodies with comparable John widths $a,b,1$ lie in a fixed ball. Give each body a group of contained essentially distinct fine $\delta$-tubes. Suppose their counts are comparable to each other to within $\delta^{-\eta}$, each group has average shade density at least $\delta^\eta$, and the coarse and local relative convex Frostman errors are at most $\delta^{-\eta}$. Then the fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s$. A fine label may belong to several groups.

[NEW adb627ee9654f45ba]
Enclose each coarse body in an orthogonal rectangle of common sides comparable to $a,b,1$. Choose a maximal essentially distinct subfamily of these rectangles. Assign each original body to a representative whose rectangle overlaps its own by at least half, assigning the representative bodies to themselves. By Lemma \ref{ellipsoidLem} every body assigned to a representative lies in a fixed John dilation of that representative. There are polynomially many representatives in $\delta^{-1}$, since rounding centers and rotations at mesh $c\delta$ forces rectangles with the same data to overlap by half for small fixed $c$. Give each representative its assigned body count as weight. Discard weights below the total divided by twice the representative count and keep a dyadic weight class by total weight. A convex test on the class counts the assigned original bodies in its fixed John dilation. Comparable weights, the subpower fraction of total weight and the fixed volume ratios transfer the outer relative test. Keep each selected rectangle's own original fine group. Intersecting a local test with its original body transfers the local relative test by the fixed volume ratio.

[NEW aa52d577ed3db9232]
Apply Lemma \ref{inducedFrostmanShade} to the resulting congruent boxes. Balance preserves a subpower share of boxes and yields induced density $\gtrapprox_\delta\delta^{O(\eta)}$. Their relative outer error and the error of every retained subshade group remain $\lessapprox_\delta\delta^{-O(\eta)}$. The mapped unit axis, transverse disk and determinant give inner John widths comparable to $\delta/b,\delta/a,1$. Use Lemma \ref{frostmanPrismEstimates} at loss $\eps/16$ in each chart with shortest width at most $\delta^{\eps/100}$, taking $\eta$ sufficiently small. In other charts one average shade gives volume $\gtrapprox_\delta\delta^{\eps/50+O(\eta)}$ in the normalized chart since the two short sides are at least $\delta^{\eps/100}$ up to constants. The inner and outer volume bounds are $\gtrsim_\eps\delta^{\eps/3}(\delta/a)^s$ and $\gtrsim_\eps\delta^{\eps/3}b^s$. The induced shade volume product gives the assertion.


### Operation 20: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 22 proof blocks (159 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 21: patch `equivDE` (Proposition 1.6)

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


### Operation 22: patch `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Transfer each test to actual assigned tube loads, including bounded charts and the zero-shape endpoint.

Removed by this operation (2 blocks):

[REMOVED b0249]
\begin{proof}
After pigeonholing, we can select a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ and a set $\mathcal{S}$ of essentially distinct $\delta\times b\times 1$ slabs with the following properties:
\begin{itemize}
	\item For each $T\in\tubes_1$ with corresponding slab $S(T)$, there is a slab $S\in\mathcal{S}$ comparable to $S(T)$. We denote this by $T\sim S$
	\item There is an integer $N$ so that each slab in $\mathcal{S}$, there are between $N$ and $2N$ tubes $T\in\tubes_1$ with $T\sim S$.
\end{itemize}
Abusing notation, we will replace each slab in $\mathcal{S}$ with its 10-fold dilate. Then
\begin{itemize}
\item[(i)] $\mathcal{S}$ covers $\tubes_1$,
\item[(ii)] $\#\tubes[S]\geq N$ for each $S\in\mathcal{S}$.
\item[(iii)] $\#\mathcal{S}\sim N^{-1}(\#\tubes_1)$.
\item[(iv)]The shading $Y(S)=S\cap\bigcup_{T\in\tubes}Y(T)$ is $\gtrsim \delta^{\eta}$ dense.
\end{itemize}
From Items (ii) and (iii) we conclude that
\[
\FS(\mathcal{S})\lesssim \FS(\tubes_1)\lessapprox_\delta\delta^{-\eta} \ell,
\]
and
\begin{equation}\label{boundCKTS}
\CKT(\mathcal{S}) \lesssim \CKT(\tubes_1)\frac{\#\mathcal{S}}{\#\tubes_1}\frac{|S|}{|T|}\lessapprox_\delta\delta^{-\eta}m\frac{\#\mathcal{S}}{\#\tubes}\frac{|S|}{|T|}.
\end{equation}
We would like to use Proposition \ref{EiffF} and apply the estimate $\cF(\sigma,\omega)$ to obtain a lower bound for the volume of $\bigcup Y(S)$. Before doing so, we should estimate the quantity $D$ from \eqref{defnOfD}. By  Remark~\ref{discussionOfDRemark}, Situation 2, and \eqref{boundCKTS}, we have

[REMOVED b0250]
\[
D\lesssim \Big( \sup_{S\in \mathcal{S}} \CKT(\mathcal{S}[N_b(S)])\Big)^{1/2}
\lessapprox_{\delta} \Big( \delta^{-\eta} m \frac{\#\mathcal{S}}{\#\tubes} \frac{|S|}{|T|} \Big)^{1/2}.
\]
If $\eta,\kappa>0$ are chosen sufficiently small depending on $\omega,\sigma,$ and $\eps$, then we can apply the estimate $\cF(\sigma,\omega)$ to conclude that
\begin{equation*}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| &\geq \Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big|\\
& \geq \kappa \delta^{\eps/2} b^{\omega}\CKT(\mathcal{S})^{-1}(\#\mathcal{S})|S|\Big(\CKT(\mathcal{S})^{-3/2}\FS(\mathcal{S})(\#\mathcal{S})|S|^{1/2}\Big)^{-\sigma} D^{-\sigma}\\
& \gtrapprox_\delta \kappa \delta^{\eps/2+2\eta} b^{\omega} m^{-1}(\#\tubes)|T|\Big(m^{-1}\ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma}\Big(m^{1/2} \frac{|S|}{|T|}\frac{(\#\mathcal{S})^{1/2}}{(\#\tubes)^{1/2}} D^{-1}\Big)^{\sigma}\\
& \gtrapprox_\delta \kappa \delta^{\eps/2+2\eta} b^{\omega} m^{-1}(\#\tubes)|T|\Big(m^{-1}\ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2}.\qedhere
\end{split}
\end{equation*}
\end{proof}


### Operation 23: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Discard thin parts by actual incidence rather than counting indices.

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


### `aLLbProp` (Proposition 5.1) after this entry, in full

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

[b0220]
With Proposition \ref{EiffF} in hand, we are now ready to prove Proposition \ref{aLLbProp}. Fix $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true (and thus by Proposition \ref{EiffF}, $\cF(\sigma,\omega)$ is true). Let $\kappa,\eta>0$ be small quantities to be specified below. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense, let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a set of congruent copies of an $a\times b\times 2$ prism $W_0$, as described in the statement of Proposition \ref{aLLbProp}.

[b0221]
\medskip

[b0222]
\noindent {\bf Step 1.}
 After dyadic pigeonholing, we can find a refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ with $\sum_{T\in\tubes_1}|Y_1(T)|\gtrapprox_\delta\sum_{T\in\tubes}|Y(T)|$, and a subset $\mathcal{W}_1\subset\mathcal{W}$ so that for each $W\in\mathcal{W}_1$ and each $x \in \bigcup_{T\in\tubes_1[W]}Y_1(T)$, we have
	\begin{equation}\label{densityRho}
		\Big| B(x, a) \cap \bigcup_{T\in\tubes}Y(T)\Big| \sim \lambda |B(x,a)|,\quad \textrm{with}\quad \lambda \geq |W|^{-1}\Big|\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big|,
	\end{equation}
where the ``density'' $\lambda=\lambda(W)$ is the same (up to a factor of 2) for all $W\in\mathcal{W}$. In words, \eqref{densityRho} says that if we blur the shading $\bigcup_{\tubes_1[W]}Y_1(T)$ at scale $a$ (for example by convolving with the characteristic function of $B(0,a)$), then each point in the shading has density $\sim \lambda$.

[b0223]
After further pigeonholing, we can ensure that each set $(\tubes_1[W], Y_1)_{\delta},\ W\in\mathcal{W}_1$ is $\approx_\delta \delta^{O(\eta)}$ dense; $\mathcal{W}_1$ is a $\approx_\delta \delta^{-O(\eta)}$ balanced cover of $\tubes_1$; and each set $\tubes_1^W$ obeys the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. Abusing notation, we will continue to refer to the output of this pigeonholing by $(\tubes_1,Y_1)_\delta$ and $\mathcal{W}_1$.

[b0224]
\medskip

[b0225]
\noindent {\bf Step 2.} Fix $W\in\mathcal{W}_1$. Then $(\tubes_1^W, Y_1^W)_{\delta/b\times \delta/a\times 1}$ is a collection of convex sets, each comparable to a $\delta/b\times \delta/a\times 1$ prism, with a $\delta^{O(\eta)}$-dense shading. We first consider the case where $b\geq\delta^{1-\eps/100}$, so $\delta/b \leq \delta^{\eps/100}$. In this case, the shading on $(\tubes_1^W, Y_1^W)_{\delta/b\times \delta/a\times 1}$ is $(\delta/b)^{O(\eta)/\eps}$ dense. If $\eta$ is selected sufficiently small, then we can apply the estimate $\cF(\sigma,\omega)$ with $\eps/2$ in place of $\eps$ (recall that $\cF(\sigma,\omega)$ is true in light of Proposition \ref{EiffF}) to conclude that
\begin{equation}\label{firstEstimateRescaledTubes}
\Big| \bigcup_{T^W \in \tubes_1^W}Y_1^W(T^W)\Big| \geq \kappa_\eps \big(\frac{\delta}{b}\big)^{\eps/2} \big(\frac{\delta}{a}\big)^\omega m_W^{-1}(\#\tubes^W)|T^W|
\Big(m_W^{-3/2}\ell_W(\#\tubes^W)|T^W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $m_W = \CKT(\tubes^W)$ and $\ell_W = \FS(\tubes^W)\leq \CFC(\tubes^W)\lessapprox_\delta\delta^{-O(\eta)}$. Recall as well that $|T^W| \sim |T|/|W|$. Note that the estimate $\cF(\sigma,\omega)$ involves the additional term ``$D$'' defined in \eqref{defnOfD}, but as discussed in Remark \ref{discussionOfDRemark}, Situation 3, we have $D\lesssim 1$.

[b0226]
Since $\CFC(\tubes^W)\lessapprox_\delta \delta^{-O(\eta)}$, we have that $m_W\lessapprox_\delta \delta^{-O(\eta)}|T^W|(\#\tubes^W)$, and thus \eqref{firstEstimateRescaledTubes} allows us to estimate the density $\lambda$ (recall that $\lambda$ was defined in \eqref{densityRho}):
\begin{equation}\label{secondEstimateRescaledTubes}
\lambda \geq \Big| \bigcup_{T^W \in \tubes^W}Y^W(T^W)\Big| \gtrapprox_\delta \kappa_\eps \big( \frac{ \delta}{b}\big)^{\eps/2} \delta^{O(\eta)} \big(\frac{\delta}{a}\big)^\omega
\Big((\#\tubes^W)^{1/2}|T^W|\Big)^{\sigma}.
\end{equation}
Note that Inequality \eqref{secondEstimateRescaledTubes} is currently only valid when $b\geq\delta^{1-\eps/100}$. Next we consider the case where $b<\delta^{1-\eps/100}$, so each $T^W\in\tubes_1^W$ has dimensions comparable to $d_1 \times d_2 \times 1$ for some $1\geq d_2\geq d_1 \geq\delta^{\eps/100}$. This is true because \[
\lambda \geq
|Y^W(T^W)| \geq \delta^{O(\eta)} |T^W|\geq \delta^{\eps/50 + O(\eta)}\geq \delta^{\eps/10}.
\]

[b0227]
\medskip

[b0228]
\noindent {\bf Step 3.} For each $W\in\mathcal{W}_1$, define the shading
\[
\tilde Y_1(W) = W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big).
\]
By \eqref{densityRho}, we have
\begin{equation}\label{twoScaleEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \lambda \Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|.
\end{equation}

[b0229]
Our next task is to show that $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $\delta^{O(\eta)}$ dense. The argument is shown in Figure \ref{thinTubesFatTubesBoxFig}. Fix $W\in\mathcal{W}$. Since $(\tubes_1^W,Y_1^W)$ is $\gtrapprox \delta^{O(\eta)}$ dense, we can select a refinement so that each $T\in\tubes_1[W]$ satisfies $|Y_1(T)|\gtrapprox\delta^{O(\eta)}|T|$. After pigeonholing, we can select a set $\tubes_a$ of essentially distinct $a$-tubes that form a $\approx_\delta 1$ balanced cover of $\tubes_1[W]$. Since $(\tubes_1^W,Y_1^W)$ satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$, we have that $\tubes_a$  satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. The shading $Y_a(T_a)=T_a\cap N_a\big(\bigcup_{T\in\tubes[W]}Y_1(T)\big)$ is $\approx_\delta \delta^{O(\eta)}$ dense. Applying Lemma \ref{cordobaLem} to $(\tubes_a^W, Y_a^W)_{a/b\times 1\times 1}$ and then undoing the scaling $\phi_W$, we conclude that
\[
\Big| W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big)\Big| \geq \Big|\bigcup_{T_a\in\tubes_a}Y_a(T_a)\Big|\gtrapprox_\delta\delta^{O(\eta)}|W|.
\]

[b0231]
\medskip

[b0232]
\noindent {\bf Step 4.}
It remains to estimate the RHS of \eqref{twoScaleEstimate}.
 We first consider the case where $a\leq\delta^{\eps/100}$.
In this case, $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $a^{O(\eta/\eps)}$ dense. If $\eta$ is selected sufficiently small depending on $\eps$, then we can apply the estimate $\cF(\sigma,\omega)$ to conclude that
\begin{equation}\label{firstEstimatePrismsW}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|  \geq \kappa_\eps a^{\eps/2} b^\omega \tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $\tilde m = \CKT(\mathcal{W}_1)$ and $\tilde\ell = \FS(\mathcal{W}_1).$  Note that the estimate $\cF(\sigma,\omega)$ involves the additional term ``$D$'' defined in \eqref{defnOfD}. However, we claim that both both Parts (A) and (B) of Proposition \ref{aLLbProp}, we have
\begin{equation}\label{DNotTooBigClaim}
D\lesssim\delta^{-\eta}.
\end{equation}

[b0233]
We verify this claim as follows. In Part (A) of Proposition \ref{aLLbProp}, we have the hypothesis that $\CKT(\mathcal{W})\leq\delta^{-\eta}$. As discussed in Remark \ref{discussionOfDRemark}, Situation 1, this ensures that $D\lesssim \delta^{-\eta}$. In Part (B) of Proposition \ref{aLLbProp}, we have the hypothesis that
\[
\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}\quad\textrm{for all}\ W\in\mathcal{W}.
\]
As discussed in Remark \ref{discussionOfDRemark}, Situation 2, this ensures that $D\lesssim \delta^{-\eta}$. This establishes \eqref{DNotTooBigClaim}.

[b0234]
In summary, we have established \eqref{firstEstimatePrismsW} when $a\leq\delta^{\eps/100}$. If instead $a>\delta^{\eps/100}$, then \eqref{firstEstimatePrismsW} follows from the estimate
\begin{equation}\label{eq: large a}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|\gtrsim \delta^{\eps/20} \gtrsim \delta^{\eps/20}  \tilde m^{-1}(\#\mathcal{W}_1)|W|.
\end{equation}

[b0235]
Combining \eqref{secondEstimateRescaledTubes}, \eqref{twoScaleEstimate}, and \eqref{firstEstimatePrismsW} (when $a \leq \delta^{\eps/100}$) or \eqref{eq: large a} (when $a\geq \delta^{\eps/100}$), we conclude that
\begin{equation}\label{volumeBdTrappedInPrisms}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
&\gtrapprox_\delta \delta^{\omega+\eps+O(\eta)- \eps^2/200}\Big(\frac{b}{a}\Big)^{\omega }\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma}\Big(\Big(\frac{\#\tubes}{\#\mathcal{W}_1}\Big)^{1/2}\frac{|T|}{|W|}\Big)^{\sigma}\\
& = \delta^{\omega+\eps-\eps^2/300}\Big(\frac{b}{a}\Big)^{\omega}\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)^{3/2}|W|^{3/2}(\#\tubes)^{-1/2}|T|^{-1}\Big)^{-\sigma}.
\end{split}
\end{equation}

[b0236]
\medskip

[NEW a649256e5ee7302eb]
For (A) apply $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} to the entering shades at loss $\eps$, since $(\delta b/a)^\omega\le1$.

[b0238]
Next we consider part (B). We have $\tilde m \lessapprox_\delta \delta^{-\eta}|W|(\#\mathcal{W}) \lessapprox_{\delta} \delta^{-\eta}|W|(\#\mathcal{W}_1)$, and $\tilde\ell\lessapprox_\delta \delta^{-\eta}$. Thus the RHS of \eqref{volumeBdTrappedInPrisms} becomes
\[
\delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\Big((\#\tubes)^{1/2}|T|\Big)^{\sigma}.
\]
This concludes the proof of Proposition \ref{aLLbProp}.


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

[NEW afe59da52ae6ab97f]
Use $\cD(\sigma,0)$ from Theorem \ref{frostmanZero} at loss $\omega/2$. Its input tolerance gives (A) with $\alpha=\omega/2$.


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW a8934417a482b01c7]
For $\sigma>0$ choose $\alpha$ from Proposition \ref{refinedInductionOnScaleProp} at $\zeta=\omega/2000$ under the assumed $\cE(\sigma,\omega)$. Take $\eta<\omega/8$ below the input tolerances. If the all-scale Katz--Tao test of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} holds at its tolerance, use it at loss $\omega/2$. The singleton slab test gives $(\#\tubes)\sqrt{|T|}\gtrsim\delta^\eta$, and $\omega/2+\sigma\eta<7\omega/8$. Otherwise apply the refined proposition, giving gain $\alpha$ in its volume case. In the remaining case and for $\sigma=0$ apply $\cD(\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\omega/2$. Take $g=\min(\alpha,\omega/8,1/4)$, omitting $\alpha$ for $\sigma=0$.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a24800a803f6ba37d]
Theorem \ref{frostmanZero} gives $\cD(1/2,0)$.


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW a4bda1b1d91229ca8]
Apply Theorem \ref{frostmanZero} at $\sigma=0$ for both stated assertions.


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a39cf8b9811b64520]
Theorem \ref{weakerPropEquivDE} proves $\cD(\sigma,0)$ and $\cE(\sigma,0)$. For $\sigma>0$ when the entering density and slab tests meet its $\TcE$ assertion at half the requested loss, that weak bound also gives the full estimate since $\ell\gtrsim1$. The zero-rate assertions give both assertions at all larger rates by monotonicity.


### `inflateTubesToSlabsLem` (Lemma 5.17) after this entry, in full

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

[NEW ab2e635c7df6a0cab]
If $b>1$, then $|S\cap B(0,1)|\lesssim\delta$ forces $b\lesssim\delta^{-\eta}$. Replace these plates by bounded-width plates with the same thin direction containing their intersections with the unit ball. Fixed normalization gives middle side comparable to one and does not lose the shade floor. The factor $b^{\omega+\sigma/2}$ lost by this reduction is absorbed by taking $\eta$ small. A common fixed contraction places all plates in the half-unit ball, with widths at most one after scaling. Write $v\sim\delta b$ for their volume.

[NEW a48a4b01ac8cf949f]
Choose maximal essentially distinct representative plates, assign each original plate to a representative sharing a fixed fraction of its volume, and choose a common dyadic assigned tube load $h$ among $k$ plates with $kh\gtrapprox_\delta N$, where $N=\#\tubes$. The positive strip tests of Lemma \ref{ellipsoidLem} put the assigned tubes in a fixed John dilation of their representative. A convex test containing a representative contains its assigned tubes after a fixed John enlargement. For a slab enlarge only its width. Counting disjoint assignments gives $M=\CKT(\mathcal S)\lessapprox_\delta m k v/(N|T|)$ and $\FS(\mathcal S)\lessapprox_\delta\ell$ for the representatives $\mathcal S$. Give them their intersections with the original union as shades.

[NEW afcaca62db7fb2771]
For $\sigma>0$ use $\cF(\sigma,\omega)$ from Proposition \ref{EiffF}; for $\sigma=0$ the same inequality follows from Lemma \ref{frostmanPrismEstimates} with $A(0)$ of Theorem \ref{frostmanZero} and relative error $M/(kv)$. Situation 2 of Remark \ref{discussionOfDRemark} bounds $D\lesssim M^{1/2}$. Applying $\cF$ at loss $\eps/2$ gives $\gtrapprox_\delta\delta^{\eps/2}b^\omega M^{-1+\sigma}k^{1-\sigma}v^{1-\sigma/2}\ell^{-\sigma}$. Since $-1+\sigma<0$, insert the upper bound on $M$. The result is $\gtrapprox_\delta\delta^{\eps/2}b^\omega m^{-1+\sigma}(N|T|)^{1-\sigma}v^{\sigma/2}\ell^{-\sigma}$, the required shape bound with room for the losses.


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

[NEW aec127a0ea04bce42]
For each part let $\tubes^{(i)}=\{T:Y_1(T)\cap E_i\ne\emptyset\}$. Use the parts $I_1$ with incidence at least $\delta^{2\eps_1}\delta^2r\,\#\tubes^{(i)}$. By the separated segment condition each tube occurs in $O(r^{-1})$ parts, so all other parts have total incidence $O(\delta^{2\eps_1}\delta^2\#\tubes)$. The entering refinement has incidence at least a constant times $\delta^{\eps_1+\eta}\delta^2\#\tubes$. Taking $\eta\ll\eps_1$ keeps a fixed fraction of that incidence. Every chosen part meets the relative density test for the next local application.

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

[b0753]
After dyadic pigeonholing, we can select a number $\mu'$ and a set of indices $I_1'\subset I_1$ so that $\mu_i\sim\mu'$ for each $i\in I_1'$. We will choose $\mu'$ in such a way that if we define  $\mathcal{G} = \{G_i\colon i\in I_1'\}$, define the shading
\[
Y(G_i) = \bigcup_{T\in \tubes^{(i)\prime}} Y^{(i)\prime}(T),
\]
and define the shading
\[
Y_2(T)=Y_1(T) \cap \bigcup_G Y(G),
\]
where the union is taken over those $G\in\mathcal{G}$ for which $T\in \tubes^{(i)\prime}$, then $(\tubes_1,Y_2)_\delta$ is a $\gtrapprox_\delta\delta^{\eps_2}$ refinement of $(\tubes_1,Y_1)_\delta$, and thus a $\gtrapprox_{\delta}\delta^{\eps_1+\eps_2}$ refinement of $(\tubes,Y)_\delta$.

[b0754]
Note that for each $G_i\in\mathcal{G}$, we have $Y(G_i)\subset G_i\cap E_i$, and thus the sets $\{Y(G)\colon G\in\mathcal{G}\}$ are disjoint. Furthermore, $|Y_1(G)|\geq\kappa_2\delta^{\eps_2}|G_i|$, and thus $(\mathcal{G},Y)_{\delta\times r\times r}$ is $\kappa_2\delta^{\eps_2}$ dense.

[b0755]
We have the following:
\begin{itemize}
\item[(i)] $\bigcup_{\tubes}Y_2(T) = \bigsqcup_{G\in\mathcal{G}}Y(G)$.
\item[(ii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
\item[(iii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $Y_2(T)\cap G \subset Y(G)$.
\end{itemize}
Item (iii) follows from the fact that if  $Y_2(T)\cap Y(G_i)\neq\emptyset$  for some $G_i\in\mathcal{G}$ (recall that $G_i$ is a prism associated to a set $E_i$), then there is a length-$r$ sub-tube $T^{(j)}\subset T$ so that $Y_2(T)\cap T^{(j)}\subset E_i\subset Y(G_i)$. Since the sub-tubes $\{T^{(j)}\}$ associated to $T$ are $100r$ separated, and $\operatorname{diam}(G)\leq 10r$, we conclude that $T^{(j)}$ is the only sub-tube from the above collection that intersects $G$.

[b0756]
We conclude that $(\mathcal{G}, Y)_{\delta\times r\times r}$ is a robustly $\kappa_2\delta^{\eps_2}$-dense two-scale grains decomposition of $(\tubes_1,Y_2)_\delta$ wrt the single 1-tube $\{T_1\}$. Finally, the desired bound on $r$ is given by \eqref{lowerBdOnR}.
\end{proof}


## Obligations

### O-patch:aLLbProp

Is the proof of `aLLbProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:direct-grain-volume

Is the proof of the new unit `new:direct-grain-volume` (operation above) a complete and correct proof of its statement?

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:frostman-zero

Is the proof of the new unit `new:frostman-zero` (operation above) a complete and correct proof of its statement?

### O-proof:new:signed-frostman-gains

Is the proof of the new unit `new:signed-frostman-gains` (operation above) a complete and correct proof of its statement?

### O-proof:new:balanced-prism-product

Is the proof of the new unit `new:balanced-prism-product` (operation above) a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:inflateTubesToSlabsLem

Is the proof of `inflateTubesToSlabsLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block a0ef49fb27efaa7bc of `new:frostman-zero`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW a0ef49fb27efaa7bc]
\label{frostmanZero}
\label{weakerPropEquivDE}The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. For $0<\sigma\le2/3$ the weak tube assertion $\TcE(\sigma,0)$ holds as well.

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:WiderGrainsSmallCKT@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `WiderGrainsSmallCKT`. That label was defined by text this entry removes and is now defined by the new block ac37a26b6aa182104 of `new:direct-grain-volume`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ac37a26b6aa182104]
\label{directGrainVolume}
\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$. 
Under the common setup of Section \ref{movesParallelStructureSec}, this is conclusion (A) for each move with its row of the table. For every $\eps>0$ the same estimate gives (A) of the slab alternative for any balanced $\rho$ cover with the entering broadness. In particular, each of the three move disjunctions and the slab factorization disjunction holds via its volume branch. For every $\zeta>0$ and $0<\sigma\le2/3$, this also gives the volume alternative of the refined induction estimate under the same entering two tests, with $\alpha=\omega/2$.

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

The kept passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`. That label was defined by text this entry removes and is now defined by the new block ac37a26b6aa182104 of `new:direct-grain-volume`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ac37a26b6aa182104]
\label{directGrainVolume}
\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$. 
Under the common setup of Section \ref{movesParallelStructureSec}, this is conclusion (A) for each move with its row of the table. For every $\eps>0$ the same estimate gives (A) of the slab alternative for any balanced $\rho$ cover with the entering broadness. In particular, each of the three move disjunctions and the slab factorization disjunction holds via its volume branch. For every $\zeta>0$ and $0<\sigma\le2/3$, this also gives the volume alternative of the refined induction estimate under the same entering two tests, with $\alpha=\omega/2$.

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

The kept passage below (block b0421 of `frame:7.5`) refers to `squareGrainsGetLonger`. That label was defined by text this entry removes and is now defined by the new block ac37a26b6aa182104 of `new:direct-grain-volume`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ac37a26b6aa182104]
\label{directGrainVolume}
\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$. 
Under the common setup of Section \ref{movesParallelStructureSec}, this is conclusion (A) for each move with its row of the table. For every $\eps>0$ the same estimate gives (A) of the slab alternative for any balanced $\rho$ cover with the entering broadness. In particular, each of the three move disjunctions and the slab factorization disjunction holds via its volume branch. For every $\zeta>0$ and $0<\sigma\le2/3$, this also gives the volume alternative of the refined induction estimate under the same entering two tests, with $\alpha=\omega/2$.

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

The kept passage below (block b0423 of `frame:7.5`) refers to `bigVolOrFactorFrostmanSlabLem`. That label was defined by text this entry removes and is now defined by the new block ac37a26b6aa182104 of `new:direct-grain-volume`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ac37a26b6aa182104]
\label{directGrainVolume}
\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$. 
Under the common setup of Section \ref{movesParallelStructureSec}, this is conclusion (A) for each move with its row of the table. For every $\eps>0$ the same estimate gives (A) of the slab alternative for any balanced $\rho$ cover with the entering broadness. In particular, each of the three move disjunctions and the slab factorization disjunction holds via its volume branch. For every $\zeta>0$ and $0<\sigma\le2/3$, this also gives the volume alternative of the refined induction estimate under the same entering two tests, with $\alpha=\omega/2$.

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

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ac37a26b6aa182104 of `new:direct-grain-volume`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ac37a26b6aa182104]
\label{directGrainVolume}
\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$. 
Under the common setup of Section \ref{movesParallelStructureSec}, this is conclusion (A) for each move with its row of the table. For every $\eps>0$ the same estimate gives (A) of the slab alternative for any balanced $\rho$ cover with the entering broadness. In particular, each of the three move disjunctions and the slab factorization disjunction holds via its volume branch. For every $\zeta>0$ and $0<\sigma\le2/3$, this also gives the volume alternative of the refined induction estimate under the same entering two tests, with $\alpha=\omega/2$.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ac37a26b6aa182104 of `new:direct-grain-volume`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`assignedConvexFactoring` is defined in block aa3740ed123f7c499 of `new:owned-ellipsoid-factors` (Proposition N1.7), statement:

[aa3740ed123f7c499]
\label{factoringConvexSetsProp}
Let $\mathcal U$ be a nonempty finite set of $N$ congruent convex bodies in the unit ball of $\mathbb R^3$, each containing a ball of radius $\delta>0$, and write $v$ for their common volume. Use $K=100^3e^{100\sqrt{\log(N/\delta)}}$. There are a subfamily $\mathcal U'$ and a congruent convex cover $\mathcal W$ with the following properties.
\begin{enumerate}[i)]
\item $\#\mathcal U'\ge N/K$.
\item The cover is $K$-balanced and $K$-almost partitioning, and
\[
\label{lotsOfUinW}
\#\mathcal U'[W]\ge K^{-1}\CKT(\mathcal U')|W|/v\qquad(W\in\mathcal W).
\]
\item The cover factors from above for the Katz--Tao convex test with error $K$.
\item The cover factors from below for the Frostman convex test with error $K$.
\end{enumerate}
\label{assignedConvexFactoring} One can choose congruent rectangular factors in a fixed ball and an assignment of each retained whole label to a containing factor. The assigned counts are $K$-balanced and meet the minimum load in (ii); the assigned families have normalized Frostman error at most $K$.
If $\CFC(\mathcal U)=1$ one may take the unit ball as the only factor, and if $\CKT(\mathcal U)=1$ one may take $\mathcal W=\mathcal U'=\mathcal U$.

`balancedConvexGaps` is defined in block aaf707ec2a10b7dd9 of `new:convex-gaps` (Lemma N2.2), statement:

[aaf707ec2a10b7dd9]
\label{balancedConvexGaps}
Fix $0<e'<e<1/20$, $J_0=2+\lceil1/(ee')\rceil$, separated losses $\eta_0\ll\cdots\ll\eta_{J_0+1}$ and $u\ll\eta_0$. Use Lemma \ref{balancedPhaseMesh} at large fixed $M$ with either initial convex error $\le\delta^{-\eta_0}$. A $\delta^{O(J_0u)}$ refinement has the corresponding every-scale tests at error $\delta^{-e-O(J_0\eta_{J_0})}$, or balanced nested covers at radii $1,\theta,\tau,\delta$ with $d=\tau/\theta\le\delta^e$. In each of these three gaps, each child family in its parent chart has $\CKT$ in the upper-test version, or $\CFC$ in the lower-test version, at most $\delta^{-O(J_0\eta_j)}$ for some step $j\le J_0$. In a retained $\theta$ parent choose any whole $\tau$ subtrees with at least $\delta^u$ of its step-$j$ leaves and any inherited mesh ratio $v\in[d^{1-e'},d^{e'}]$. Their occupied $v$ ancestors in the $\theta$ chart have $\CKT>\delta^{-\eta_{j+1}/4}$ in the upper-test version. In the lower-test version some ancestor's retained $\tau$ family has $\CFC>\delta^{-\eta_{j+1}/4}$ in its own chart.

`balancedPhaseMesh` is defined in block a2ef5f51072016310 of `new:centered-phase-mesh` (Lemma N1.2), statement:

[a2ef5f51072016310]
\label{centeredTubeModels}
\label{balancedPhaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors and the Frostman slab error increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

`centeredTubeModels` is defined in block a2ef5f51072016310 of `new:centered-phase-mesh` (Lemma N1.2), statement:

(printed above)

`discussionOfDRemark` is defined in block b0148 of `frame:5` (Section 5), fixed:

[b0148]
\begin{rem}\label{discussionOfDRemark}
If $\mathcal{P}$ is non-empty, then by selecting $\rho=a$ we see that the quantity $D = D(\mathcal{P})$ from \eqref{defnOfD} is always $\gtrsim 1$. In general, $D$ can be as large as $(b/a)^{1/2}$: when $\rho=b$, it is possible for about $(b/a)^3$ essentially distinct $a\times b\times 1$ prisms to fit inside the $b$ tube $N_b(P)$. If this happens, then the RHS of \eqref{defnOfD} becomes $\frac{ab}{b^2}(b/a)^{3/2}=(b/a)^{1/2}$. However, there are several important situations where we can guarantee that $D$ has size roughly 1. We describe three of these below.
\end{rem}

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`frostmanPrismEstimates` is defined in block a37f288a7d3ab255a of `new:frostman-prism-estimates` (Lemma N2.3), statement:

[a37f288a7d3ab255a]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense essentially distinct family of bodies with John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

`inducedFrostmanShade` is defined in block adf64b8ba4af120d5 of `new:induced-shades` (Lemma N1.8), statement:

[adf64b8ba4af120d5]
\label{inducedFrostmanShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundDensityProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`occupiedFrostmanProfile` is defined in block abbdbbe4157cdabc2 of `new:occupied-frostman-profile` (Proposition N2.1), statement:

[abbdbbe4157cdabc2]
\label{occupiedFrostmanProfile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{frostmanPrismEstimates} and put $\nu=s/(20(1+s))$. Suppose that for each $\xi'>0$ some $h',\eta'>0$ give shaded volume $\gtrsim\delta^{s-h'}$ if $F\le\delta^{-\eta'}$ and $D\ge\delta^{-\xi'}$, and $\gtrsim\delta^{s-h'}D$ if $M\le\delta^{-\eta'}$ and $D\le\delta^{\xi'}$, for $\delta^{\eta'}$-dense unit fine tubes in the unit ball. Here $F,M$ are the convex Frostman and Katz--Tao errors and $D=(\#\tubes)\delta^2$. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.

`roundDensityProduct` is defined in block adf64b8ba4af120d5 of `new:induced-shades` (Lemma N1.8), statement:

(printed above)

`tubeTricotProp` is defined in block b0259 of `tubeTricotProp` (Proposition 6.3), statement:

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

`grainsDecompBroad`, block b0716 of `grainsDecompBroad` (Lemma A.5):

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
