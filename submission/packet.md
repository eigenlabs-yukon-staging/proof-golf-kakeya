# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Volume bounds
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 53944da91a637948f54eb613dbc08257e8446c9e26f83c2a58916bd36bb7b5b1 (depth 4), 3078 lines, 57 pages
- resulting state: 4104389ce619869538dd9f95c5848e9a41be41ce166218e044fc529dce76e1bc (depth 5), 2319 lines, 43 pages
- cut: 759 lines (an entry must cut at least 54, one page)
- obligations: 12

## Operations

### Operation 1: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

Removed by this operation (1 blocks):

[REMOVED b0702]
\begin{proof}[Proof of Proposition \ref{improvingProp}]
Fix $\omega,\sigma>0$ and suppose that $\cE(\sigma,\omega)$ is true. Let $\eta_1$ be the output of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with $\omega/2$ in place of $\eps$. Let $\alpha_2,\eta_2,c_2$ be the output of Lemma \ref{bigVolumeOrKatzTaoAllScales} with $\eta_1$ in place of $\eps$. Then for every pair $(\tubes,Y)_\delta$ that is $\delta^{\eta_2}$ dense and satisfies $\CKT(\tubes)\leq\delta^{-\eta_2}$, $\FS(\tubes)\leq\delta^{-\eta_2}$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega - \min(\alpha_2,\omega/2)}(\#\tubes)|T|\Big((\#\tubes)|T|\Big)^{-\sigma}.
\end{equation}
In particular, we have that $\cD(\sigma,\omega-g(\sigma,\omega))$ is true, where $g(\sigma,\omega) = \min(\alpha_2,\omega/2)$.
\end{proof}


### Operation 2: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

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


### Operation 3: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): No remaining use.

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


### Operation 4: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Prove the zero-rate tube estimate directly.

Removed: the statement below and its 20 proof blocks (159 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 5: patch `new:frostman-zero` (Theorem N4.1)

Submitter's reason (a hint, never evidence): Use the stated centered-model lemma after enforcing the individual shade floor.

Removed by this operation (1 blocks):

[REMOVED a1c67d8b869f19008]
Fix $s>0$ with $A(s)$. For fixed power gains use counterexample sequences with density $\delta^{o(1)}$ and required errors $\delta^{-o(1)}$, taking the input tolerance and lower-bound constant to zero. Bounded scales follow by packing and an average shade. In each original or round chart keep a $1/1000$ cap and separated phase color by incidence, contract into $B(0,1/1000)$ and extend centered units. Containment transfers convex tests and shades. In half-incidence subshadings keep labels above half their mean density, preserving a subpower count and the test slack.


### Operation 6: remove `broadnessUnion` (Lemma 7.12)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 0 proof blocks (4 lines).

[REMOVED b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}


### Operation 7: remove `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 3 proof blocks (26 lines).

[REMOVED b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}


### Operation 8: patch `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

Removed by this operation (1 blocks):

[REMOVED b0434]
\begin{proof}
If Conclusion (B) fails, then we discard the cover $(\mathcal{P},Y)_{a\times b\times c}$ and replace it with the cover coming from Corollary \ref{grainsDecompFromBroadCor} applied to $(\tubes,Y)_\delta$ and $\tubes_\rho$. Conclusion (C) of Lemma \ref{replaceGrainsWLongerEnsureLargeC} was chosen to match the output of Corollary \ref{grainsDecompFromBroadCor}. Note that the prisms coming from Corollary \ref{grainsDecompFromBroadCor} have length $\tilde c\geq \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$. If Conclusion (B) fails, then this quantity is $\geq \delta^{-\boldsymbol{\zeta}}c$, as claimed.
\end{proof}


### Operation 9: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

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


### Operation 10: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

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


### Operation 11: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

Removed by this operation (27 blocks):

[REMOVED b0599]
\begin{proof}
\noindent{\bf Step 1.}
Let $\eps_1,\eps_2,\eps_3$ be small numbers to be chosen below. We will select $\eps_1$ very small compared to $\eps_{2}$ and $\eps_2$ very small compared to $\eps_3$. These numbers depend on $\omega,\sigma,$ and $\zeta$. We will select $\eta$ and $\alpha$ very small compared to $\eps_1$.

[REMOVED b0600]
Apply Proposition \ref{grainsDecomposition} (two scale grains decomposition) to $(\tubes,Y)$ with $\eps_1$ in place of $\zeta$, and let $\alpha_1 = \alpha_1(\omega,\sigma,\eps_1)$ be the output of that proposition. If Conclusion (A) of Proposition \ref{grainsDecomposition} holds, then \eqref{conclusionArefinedInductionOnScaleProp} is true (provided we select $\alpha\leq\alpha_1$), and we are done.

[REMOVED b0601]
Next, suppose Conclusion (B) of Proposition \ref{grainsDecomposition} holds. Let $\rho, c$, $(\tubes_1,Y_1)_\delta,$ $\tubes_\rho,$ and $(\mathcal{G},Y)_{  a \times \rho c \times c}$ be the output from Proposition \ref{grainsDecomposition}, Conclusion (B).

[REMOVED a508693cf61d589f0]
For $R\in\tubes_\rho$ put $M_R=\sum_{T\in\tubes_1[R]}|Y_1(T)|$. Delete parents with $M_R<(2\#\tubes_\rho)^{-1}\sum_R M_R$, losing at most half of the shaded incidence. There are $O(1+\log\#\tubes_\rho)$ remaining dyadic ranges of $M_R$; keep one by incidence. Keep one fixed phase class of $\rho$ tubes, chosen by subordinate shade mass, so their unit axes and endpoints are within $1/1000$ of the same segment. Their original radius is at most $\delta^{\omega/100}$, so for sufficiently small $\delta$ they lie in a common $1/100$-tube. Apply Proposition \ref{factoringConvexSetsProp} to its $\rho$-tubes, using the regular rectangular-box factors $\mathcal Z$. Keep the full fine family and its entire shading for each retained parent. The factoring selection retains a subpower fraction of the parents, so comparable $M_R$ implies a $\approx_\rho1$ fine refinement. Each retained parent still carries its entering normalized fine family and density. Denote the retained families and shades by $\tubes_\rho,\tubes_1,Y_1$. The factors give both asserted Wolff tests with subpower errors and
\begin{equation}\label{lotsOfUinWAppliedToTRho}
\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1} \quad (Z\in\mathcal Z).
\end{equation}

[REMOVED b0603]
If $\CKT(\tubes_\rho)\leq\delta^{-\zeta},$ then provided we select $\eps_1\leq\zeta/2$, we have that $(\tubes_1,Y_1)$ and $\tubes_\rho$ satisfy Conclusion (B) of Proposition \ref{refinedInductionOnScaleProp}, and we are done. Indeed; by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) we have $\FS(\tubes_\rho)\lesssim\FS(\tubes_1)\lessapprox_\delta \delta^{-\eta_1-\eps_1}\leq\delta^{-\zeta}$, while by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(B) we have $\CKT(\tubes_1^{T_\rho})\lesssim \CKT(\tubes)\leq\delta^{-\eta}$ for each $T_\rho\in\tubes_\rho$.

[REMOVED b0604]
\medskip

[REMOVED b0605]
\noindent{\bf Step 2.}
We now consider the case where $\CKT(\tubes_\rho) > \delta^{-\zeta}$, and hence
\begin{equation}\label{lotsOfRhoTubesInsideEachZ}
\#\tubes_\rho[Z]\gtrsim \delta^{-\zeta}\frac{|Z|}{|T_\rho|}\quad\textrm{for each}\ Z\in\mathcal{Z}.
\end{equation}

[REMOVED b0606]
Our goal is to show that Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\alpha>0$ is chosen appropriately.

[REMOVED b0607]
First, we claim that either Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, or else the prisms in $\mathcal{Z}$ are almost tubes. Indeed, let $t\times\theta\times 2$ be the dimensions of the prisms in $\mathcal{Z}$. If $\eps_1$ is chosen sufficiently small depending on $\eps_2, \omega,$ and $\sigma$, then by applying Proposition \ref{PropALLbPropGen} with $\eps_2$ in place of $\eps$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes_1}Y_1(T)\Big| \gtrsim   \delta^{\omega+\eps_2}\Big(\frac{\theta}{t}\Big)^{\omega} (\#\tubes)|T|\big( (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where the implicit constant depends on $\eps_2$. In particular, we may suppose that
\begin{equation}\label{tAlmostTheta}
t \geq \delta^{\eps_3}\theta,
\end{equation}
or else Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\eps_2\leq \eps_3\omega/2$ and $\alpha\leq\eps_3\omega/2$. Replace each $t\times\theta\times 2$ prism $Z\in\mathcal{Z}$ with its coaxial $\theta$-tube. After dyadic pigeonholing and replacing $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ with a $\approx_\delta 1$ refinement, we can find a balanced cover $\tubes_\theta$ of $\tubes_\rho$ that factors $\tubes_\theta$ from below with respect to the Frostman Convex Wolff Axioms and from above with respect to the Katz-Tao Wolff Axioms, both with error $\lessapprox_\delta \delta^{-\eps_3}$.

[REMOVED b0608]
\eqref{lotsOfRhoTubesInsideEachZ} implies that for each $T_\theta\in\tubes_\theta$ we have $\#\tubes_\rho[T_\theta]\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2$, and hence
\begin{equation}\label{manyTubesRho}
\#\tubes_\rho\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2(\#\tubes_\theta).
\end{equation}

[REMOVED b0609]
\medskip

[REMOVED b0610]
\noindent{\bf Step 3.}
For each $T_\theta\in\tubes_\theta$, define
\[
\mathcal{G}_{T_\theta}=\bigcup_{T_\rho\in\tubes_\rho[T_\theta]}\mathcal{G}_{T_\rho}.
\]
We claim that either Conclusion (A) holds (for a suitably chosen value of $\alpha$), or else there is a $\approx_\delta 1$ refinement of $(\mathcal{G},Y)_{a\times\rho c\times c}$ so that the following holds: $a\in [\delta, \delta^{1-\eps_1}]$ and for each $T_\theta\in\tubes_\theta$ and each $G\in\mathcal{G}_{T_\theta}$, the set of grains $G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ is contained in a prism of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho}\times \theta c \times c$ (compare this with the dimensions of $G$, which are $a\times \rho c \times c$). The argument is identical to the argument in Steps 1 and 2 from Lemma \ref{WiderGrainsSmallCKT}; we refer the reader to those Steps for details.

[REMOVED b0611]
We shall suppose henceforth that for each $T_\theta\in\tubes_\theta$ and each $G\in\mathcal{G}_{T_\theta}$, the set of grains $G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ is contained in a prism of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho}\times \theta c \times c$.

[REMOVED b0612]
\medskip

[REMOVED b0613]
\noindent{\bf Step 4.}
By dyadic pigeonholing we can find a number $\mu_{\operatorname{fine}}$ and a $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have
\[
\#\big((\tubes_1[T_\rho])_{Y_1}(x)\big) \sim \mu_{\operatorname{fine}}.
\]
We can choose these refinements so it continues to be the case that $(\tubes_1^{T_\rho}, Y_1^{T_\rho})_{\delta/\rho}$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense and $\FS(\tubes_1^{T_\rho})\lessapprox_\delta\delta^{-\eps_1}$ for each $T_\rho\in\tubes_\rho$ (recall that we still have $\CKT(\tubes_1^{T_\rho})\leq\delta^{-\eta}$).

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

[REMOVED b0617]
After refining the pair $(\mathcal{G},Y)_{a\times\rho c \times c}$ by a $\approx_\delta 1$ factor (this in turn refines $(\tubes_1,Y_1)_\delta$ by a similar quantity), we can find a number $\mu_{\operatorname{medium}}$ so that for each $T_\theta\in\tubes_\theta$ and each $x\in\bigcup_{G\in\mathcal{G}_{T_\theta}}Y(G)$, we have
\[
\#\{G \in \mathcal{G}_{T_\theta} \colon x\in Y(G)\} \sim \mu_{\operatorname{medium}}.
\]

[REMOVED b0618]
Our task is to estimate $\mu_{\operatorname{medium}}$. Recalling the conclusion of Step 3, we can cover $T_\theta$ by rectangular prisms $P$ of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho} \times \theta c \times c$, so that every pair of grains $G,G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ are contained in a common prism. Let $\mathcal{P}$ denote this set of prisms; then for each $P\in\mathcal{P}$, $\mathcal{G}_{T_\theta}^P$ is a set of prisms, each of which has dimensions roughly $\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1$ (more precisely, each prism in $\mathcal{G}_{T_\theta}^P$ has dimensions comparable to $s\times t\times 1$, where $s,t\in [\delta^{\eps_2}\frac{\rho}{\theta},\frac{\rho}{\theta}]$; this additional $\delta^{\eps_2}$ factor will be harmless).  After pigeonholing, we may assume that the lengths $s$ and $t$ are the same for every $T_{\theta}\in \mathbb{T}_{\theta}$ and every $P\in \mathcal{P}$.

[REMOVED b0619]
We have $\CKT(\mathcal{G}_{T_\theta}^P)\lesssim\delta^{-\eps_2} \CKT^{\operatorname{loc}}(\mathcal{G}) \leq\delta^{-\eps_1-\eps_2}$, while
\[
\FS(\mathcal{G}_{T_\theta}^P)\leq \CFC(\mathcal{G}_{T_\theta}^P)\leq \CKT(\mathcal{G}_{T_\theta}^P)(\rho/\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}\leq \delta^{-\eps_1 -2\eps_2}(\rho/\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}.
\]

[REMOVED b0620]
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

[REMOVED b0621]
\medskip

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


### Operation 12: patch `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

Removed by this operation (5 blocks):

[REMOVED b0240]
The proof of Proposition \ref{PropALLbPropGen} is almost identical to the proof of  Proposition \ref{aLLbProp}. Rather than present a more complicated unified proof of the two results, for clarity of exposition we have opted to instead briefly sketch the proof of Proposition \ref{PropALLbPropGen} and highlight where the two proofs differ.

[REMOVED b0241]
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

[REMOVED b0242]
The next step is to define a dense shading on $\mathcal{W}$; it is here that we use the fact that $\mathcal{W}$ factors $\tubes_\rho$ from below with respect to the Frostman Convex Wolff axioms with error $\leq \delta^{-\eta}$ --- this allows us to use the same argument as in Step 3 from the proof of Proposition \ref{aLLbProp} to show that the shading $\tilde{Y}_1(W)$ is $\delta^{O(\eta)}$ dense.

[REMOVED b0243]
Finally, we have the following analogue of \eqref{firstEstimatePrismsW}:
\begin{equation}\label{firstEstimatePrismsWAnalogue}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|  \gtrsim a^{\eps/2} b^\omega \tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W})|W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $\tilde m = \CKT(\mathcal{W}_1)\leq\delta^{-\eta}$ (by hypothesis) and $\tilde\ell = \FS(\mathcal{W}_1)\lessapprox\delta^{-\eta}\ell$ (by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) ).

[REMOVED b0244]
Combining \eqref{secondEstimateRescaledTubesAnalogue} and \eqref{firstEstimatePrismsWAnalogue} (using the same argument that was used to obtain \eqref{volumeBdTrappedInPrisms}), we conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim  \delta^{\eps+\omega } \big(\frac{b}{a}\big)^\omega m^{-1}(\#\tubes)|T| \Big(m^{-3/2}\ell \ell'(\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\]


### Operation 13: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

Removed by this operation (2 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.

[REMOVED b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


### Operation 14: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): No remaining use.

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


### Operation 15: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 16: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 17: add `new:zero-rate-weak-tube` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

New lemma, label `weakerPropEquivDE`, printed as Lemma N5.1.

[NEW ada5d72b00c3e8385]
\label{weakerPropEquivDE}
For every $0<\sigma\le2/3$, $\TcE(\sigma,0)$ holds.

[NEW a5ed526c1fd47ea41]
For requested loss $\eps>0$ apply the $\cE(\sigma,0)$ estimate of Theorem \ref{frostmanZero} at loss $\eps/2$. Its additional slab factor is $\ell^{-\sigma}\ge\delta^{\sigma\eta}$ under the entering small slab test. Take $\eta$ below the density tolerance and require $\sigma\eta\le\eps/2$. This yields the claimed bound.


### Operation 18: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

Removed by this operation (16 blocks):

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

[REMOVED b0385]
\medskip

[REMOVED b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[REMOVED b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.

[REMOVED b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### Operation 19: remove `corOfInflateTubesToSlabsLem` (Corollary 5.19)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 0 proof blocks (10 lines).

[REMOVED b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW a8934417a482b01c7]
For $\sigma>0$ choose $\alpha$ from Proposition \ref{refinedInductionOnScaleProp} at $\zeta=\omega/2000$ under the assumed $\cE(\sigma,\omega)$. Take $\eta<\omega/8$ below the input tolerances. If the all-scale Katz--Tao test of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} holds at its tolerance, use it at loss $\omega/2$. The singleton slab test gives $(\#\tubes)\sqrt{|T|}\gtrsim\delta^\eta$, and $\omega/2+\sigma\eta<7\omega/8$. Otherwise apply the refined proposition, giving gain $\alpha$ in its volume case. In the remaining case and for $\sigma=0$ apply $\cD(\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\omega/2$. Take $g=\min(\alpha,\omega/8,1/4)$, omitting $\alpha$ for $\sigma=0$.


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a230348834e659566]
Theorem \ref{frostmanZero} gives both zero-rate assertions. For $\eps>0$ and $\sigma>0$, whenever the input meets the density and slab tests of Lemma \ref{weakerPropEquivDE} at rate and loss $\eps/2$, that lemma yields the $\cE$ estimate at loss $\eps$ since $\ell\gtrsim1$. Otherwise use the zero-rate theorem. Both assertions hold at all larger rates.


### `new:frostman-zero` (Theorem N4.1) after this entry, in full

[ae115b813ca40c55e]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$.

[NEW a3901d9a2046117ed]
Fix $s>0$ with $A(s)$. Failure of a fixed power gain gives counterexample sequences of density $\delta^{o(1)}$ and required errors $\delta^{-o(1)}$, by taking the tolerance and lower-bound constant to zero. Bounded scales follow by packing and an average shade. In each original or round chart discard labels below half the mean shade density before applying Lemma \ref{centeredTubeModels}. Its constant label fraction retains the individual density floor and its test comparisons allow the transported models. After a half-incidence refinement repeat the density cutoff. This retains a subpower count and preserves both test margins.

[a940b26c4b95cc3fd]
Use the mesh of Lemma \ref{balancedPhaseMesh} and Lemma \ref{roundDensityProduct} on the round gaps. In any chart with normalized shortest side $\ge\delta^L$, one average shade incurs a loss $\delta^{2L}$ times its density, since $b^s/F\lesssim1$. Otherwise take the entering losses below $L$ times the relative tolerances. Take $L$ small compared with each gain.

[a5ef5d1ffe2680498]
Given $\xi>0$, we claim gains $\delta^{s-h}$ under the small convex Frostman test if $D=N\delta^2\ge\delta^{-\xi}$, and $\delta^{s-h}D$ under the small convex Katz--Tao test if $D\le\delta^\xi$, at sufficiently small density and test losses. The common admissible upper interval contains $(2,\infty)$, since $\delta^2\le D\lesssim\delta^{-2}$ by packing. Suppose their infimum $\xi_0$ is positive. Write $\zeta_1,\zeta_2,\zeta_3$ for the trichotomy tolerances. Choose $\zeta_1$ below the all-scale tolerance of Theorem \ref{WZThm52} at loss $s/2$, and choose the upper-test stopping margins for the all-scale sticky bound at that loss. Both middle gaps have logarithmic length $\ge c>0$. Choose admissible $\xi_0<\xi'<\xi''<(1+c/4)\xi_0$ and its common gain $h\le s/4$. Choose $\ell\ll c\xi_0$, then the second trichotomy and stopping losses below the threshold margins, $\ell h$ and $\ell$ times its input tolerance. Take $\zeta_3$ small for the second flat aspect gain, and the entering loss $\ll u,\zeta_3$ small for the first.

[a7111e8f3615c7d64]
For high $D$ apply Proposition \ref{tubeTricotProp} after dropping labels of density below $\delta^\eta/2$, transporting the contracted fine shades. In (A), the centered models have density $\gtrsim\delta^\eta$ and radius $d\asymp\delta$. Theorem \ref{WZThm52} gives volume $\gtrsim\delta^{s/2}$, which gives the gain after undoing contraction. In (C), select a dyadic class of box loads, using one label per tube--box incidence. The normalized fine dimensions are $\delta/b,\delta/a,1$ by the mapped unit-order axis, transverse disk and determinant. Lemmas \ref{frostmanPrismEstimates} and \ref{inducedFrostmanShade} multiply the two middle scales to $\delta b/a$, with the loss chosen below the respective shape gain $s\gamma/2$ or $s\zeta_2/100$. The first error goes to zero with the entering loss, the second with $\zeta_3$; choose each within the two relative input tolerances. In the low-$D$ case use Lemma \ref{balancedConvexGaps}. Its every-scale alternative gives the gain by Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[aba64e3072098cb6e]
In the remaining three-gap case write $r_i,k_i$ for the radius ratios and branching counts, $D_i=k_i r_i^2$ and $t_i=\log(r_i)/\log(\delta)$. Nesting gives $\sum_i t_i=1$, and retention gives $|\log_{1/\delta}(\prod_iD_i/D)|=O(J_0u+\eta)+o(1)$. Put $\iota=1$ in the high case and $\iota=-1$ in the low case. If some endpoint has $t_i\ge\ell$ and $D_i^\iota\ge r_i^{-\xi''}$, apply the gain at $\xi'$ there, preserving the strict slack in half-incidence refinements. Use the arbitrary-error estimate on the other gaps with the local Frostman errors in the high case (the middle error is at most $O(\delta^{-2\zeta_2})$ by dividing its upper test by its normalized population), or small upper errors $M_i$ and $1/F_i\sim D_i/M_i$ in the low case. Use the marked-cell product with $L\ll\ell h$, gaining $\delta^{-\ell h}$ before the small test and near-unit losses. Otherwise both end contributions to $\log_{1/\delta}(D_i^\iota)$ sum to at most $(1-t_2)\xi''+4\ell+o(1)$ by phase packing and the singleton volume bound in the near-unit cases. For small losses and $\xi$ close to $\xi_0$, the middle contribution is at least $t_2\xi_0/4$. This contradicts the intermediate upper test in the high trichotomy branch (B), where $D_2\lesssim\delta^{-\zeta_2}$. In the low case it gives $D_2\le r_2^{\xi_0/4}$.

[afc3a89e72203f709]
Write $r=r_2$. The stopping rule gives the robust high upper test on the interior mesh. Choose a mesh scale $\rho$ within a factor $\delta^{-O(1/M)}$ of $r^{1-2e'}$, where $e'\ll \xi_0$ is the interior margin. Factor the $\rho$ family by Proposition \ref{factoringConvexSetsProp}, keeping full assigned groups. Its upper box test is subpower. Every representative has a descendant and the retained representatives have $\CKT\gtrsim1$. Their assigned loads give $a^2\lesssim\sum_V|V|\lessapprox_r D_2(\rho/r)^2$ for the short sides $a\le b$ of the length-one factors. Hence $a\lesssim r^{\xi_0/10}$ for small $e'$ and mesh error. If $b\geq r^{2e'}$, this gives a fixed eccentricity power. Otherwise choose the next larger mesh scale $b'$ bigger than a fixed multiple of $b$. It remains in the admissible interior since $b\gtrsim\rho$ and the mesh is sufficiently fine. Keep the whole assigned $\tau$ subtrees, meeting the $\delta^u$ leaf floor by balance and subpower retention. Each $b'$ parent contains its attached rectangular factors after a fixed dilation: all fine axes in a factor have endpoint phases within $O(b)$, while distinct $b'$ parents have separated phases. Charge one factor per nonempty parent, with $O(1)$ charges per factor. The upper convex test on these factors bounds the $b'$ parent Katz--Tao constant by $\lessapprox_r b'^2/(ab)$. The robust high test at $b^\prime$ is at least $\delta^{-\eta_{j+1}/4}$, hence $b/a\ge\delta^{-\eta_{j+1}/8}$ by taking the mesh error sufficiently small. Use the eccentric volume product at this middle gap. The $\rho$ families in each factor have small convex Frostman error. Select an original union density class $B$ on physical $a$-cubes by retained incidence. Drop groups of negligible retained density and balance loads by incidence. In each $\rho$ tube the selected fine shades induce a dense shade on $\rho$ axial cells, by the fine incidence capacity per cell. Its points lie near the retained fine witnesses at distance $O(\rho)\leq O(a)$. Apply Lemma \ref{inducedFrostmanShade} to these $\rho$ shades. The dense factor shades are within $O(a)$ of the $\rho$ shades and thus of the fine witnesses. If there are $J$ factors, their convex Frostman error is at most $\lessapprox_r(Jab)^{-1}$. The normalized fine family in each factor has arbitrary convex Frostman error at most $\lessapprox_r M_{\rm fine}ab/(N_{\rm fine}r^2/J)$ by its absolute upper test and balanced loads. The product of the two errors is at most a subpower multiple of $M_{\rm fine}/(N_{\rm fine}r^2)$. Apply the two prism estimates of Lemma \ref{frostmanPrismEstimates} and integrate over the induced coarse union. Each $V$ meets $O(|V|/a^3)$ cubes, so the selected local fine union is at most $O(B|V|)$. Its prism lower bound therefore bounds $B$ below. Every induced coarse point has original fine density $\gtrsim B$ in an $O(a)$ ball; Fubini yields the product. The product of middle scales is $rb/a$, which gives the required power gain at this gap. Choose each $\eta_j$ below the next gain and the relative prism input tolerances. Multiplication gives the low-population gain, so both gains hold at the same $\xi<\xi_0$, a contradiction.

[adc0ef143a55b0117]
In particular, given $\xi>0$, $A(s)$ itself improves by a positive power over $\delta^s/F$ whenever the convex Frostman error $F$ or the convex Katz--Tao error $M$ is at least $\delta^{-\xi}$. If $M$ is large, apply the augmentation of Lemma \ref{frostmanPrismEstimates}. Its total tube volume is $\gtrsim\lambda M/L$ and its Frostman error at most $O(L^2/\lambda)$. The entering density loss can be taken arbitrarily small, so this is in the high-population regime at a slightly smaller exponent. If $F$ is large and $M$ is below a sufficiently small inverse power, then $D\asymp M/F$ is in a low-population class and its upper test lies within the tolerance of the low-population gain. Choose the dividing power of $M$ small enough for the latter, and use the high-population result at half that power in the former. Rebalance a half-incidence subshading by dyadic branching loads. At $R=\delta^\nu$ keep a separated grid color by fine incidence. For each occupied cell $B$ and fine tube carrying shade there, associate a radius-$O(\delta)$ tubelet of length comparable to $R$, about the fine axis centered near the cell center. It contains the part of the original shade in the cell; one may extend the short axis beyond an original endpoint. Group the tubelets in relative phase cells at mesh $\delta/R$ in $B$ coordinates. A fixed padded representative contains the assigned short pieces. Keep common dyadic group size and mean shade density by original incidence. Discard mean densities below a smaller power than the entering density first, since a fine tube meets $O(1/R)$ cells. Select the largest shade in each group. The representative density is at least its group mean, and group masses are comparable, so retaining a subpower count of representatives retains a subpower share of original incidence. The representative family can be taken essentially distinct by a constant phase color. Retained original incidences are assigned to the same parent as their representative. Apply Proposition \ref{factoringConvexSetsProp} inside each dilated cell to these tubelet models, retaining whole assigned groups. The factor boxes have physical sides $a,b,R$, with $\delta\lesssim a\leq b\lesssim R$. Select a common dyadic size of the boxes by assigned incidence; in the cells that remain, select a common size of the representative population and a common dyadic assigned load. The relative Frostman tests on each factor and its outer convex upper test are subpower by factoring. Lemmas \ref{inducedFrostmanShade} and \ref{frostmanPrismEstimates} applied in the factor charts give the local bound for the shaded union $U$
\[
|U\cap B|\gtrapprox_\delta \left(\frac{\delta b}{Ra}\right)^s \sum_{V\text{ in the cell}}|V|.
\]
Indeed the middle scales in the outer and inner estimates are $b/R$ and $\delta/a$. The inner relative error is subpower, and the inverse outer relative error is bounded below by the normalized total volume of factors by their upper convex test. The induced shades are obtained from the representative tubelets in the cell, so the local fine volume is in the original shaded union there. Sum the cell estimates. The factors $\mathcal V$ retain a subpower share of the original tube--cell incidence. Each tube has only $O(R\delta^2)$ shade in a cell; hence there are at least a subpower multiple of $N/R$ pairs.

[a35246ce862d3120f]
Suppose the original tube family is balanced and has small global convex Frostman error $F_0$, and has tube population-volume at least $\delta^{-\xi}$ at every intermediate scale in $[\delta^{1-\nu/2},\delta^{\nu/2}]$ in its uniform centered phase covers. Put $q=b/R$. Work at the nearest suitably larger mesh scales to $a$ and $q$; all constants and volume errors below can be absorbed by taking the logarithmic mesh sufficiently fine. Use the balanced ancestry of the profile input. Axes in $V$ meet a common $O(b)$ ball and have angular spread $O(q)$, so their global endpoint phases differ by $O(b+q)=O(q)$. Packing gives $O(1)$ $q$ parents per box. In each $q$ group shade the actual $a$ parents by their radius-$a$ sections of axial length comparable to $R$ near the assigned boxes. An original short piece inside $V$ has a comparable core on the common tubelet axis, and the $a$ parent differs by $O(a)$ there by true endpoint comparisons. Thus each such section lies in a fixed enlargement of $V$, with the fixed or mesh-width enlargement of its short side allowed. On any one $a$ parent the sections from separated $R$ cells have bounded overlap. Dividing the fine pair count by the balanced fine load gives $\gtrapprox_\delta N_a/R$ distinct $a$-parent--cell pairs. Keep $q$ parents with subpower local density by incidence. Let $D_a=N_a a^2$ and $D_q=N_q q^2$ be the balanced population-volumes, $F_P$ the relative Frostman error of the $a$ parents in a $q$ parent $P$, and $M_P$ their normalized absolute upper error. Balanced upward inheritance gives the same global Frostman bound for the $a$ family. Dividing this global count by the common $a$-population per $q$ parent gives $F_P\lessapprox_\delta F_0D_q$. Also $M_P\gtrsim D_a/D_q$ by the ambient test in the normalized chart. The ratio $a/q\leq R$ is at most $\delta^{\nu/2}$ after fine mesh rounding. If either error is at least $\delta^{-\xi/4}$, use the large convex error gain on the relative $a/q$ tubes. It gives relative volume at least $\gtrapprox_\delta\delta^{-h}(a/q)^s/(F_0D_q)$ with $h$ the relative gain times $\nu/2$. If neither error is large and $D_q\geq\delta^{-\xi/2}$, use the arbitrary-error estimate directly, with denominator $F_P\leq\delta^{-\xi/4}$. After multiplying by $|P|\sim q^2$ and summing in $P$, this gains a power over $(a/q)^s$. When $D_a\geq\delta^{-\xi}$ but $D_q<\delta^{-\xi/2}$, the lower bound on $M_P$ precludes the small-error case. These estimates remain valid with slack for the subpower or sufficiently fine mesh losses. The assigned boxes, enlarged by the mesh-width factors, contain the coarse shades just counted, and a box is charged in only boundedly many $q$ parents. Therefore if either $a$ or $q$ is in the intermediate range, $\sum_V|V|\gtrapprox_\delta\delta^{-h}(a/q)^s$ for some $h>0$. If neither is in the range, then $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$, because always $a\lesssim R$ and $q\gtrsim\delta/R$. All original fine labels incident to a given box are contained in a test of dimensions $O(a/R),O(b/R),O(1)$ by prolonging their short axes. Its volume is $O(|V|/R^3)$. The global Frostman test bounds this box's label count by $O(F_0N|V|/R^3)$. The lower $N/R$ net incidence then yields $\sum_V|V|\gtrapprox_\delta R^2/F_0$. In the first case multiply the lower factor volume bound by $(\delta q/a)^s$ to gain over $\delta^s$. In the other case the resulting volume is at least $\gtrapprox_\delta\delta^{\nu(s+2)}/F_0$. Choose $\nu<s/(10(1+s))$; this again gains over $\delta^s$. Thus the high profile of actual intermediate populations forces a power gain for the normalized problem. Run the Frostman case of Lemma \ref{balancedConvexGaps} with initial density and global error sufficiently small. The short-gap alternative is Theorem \ref{WZThm52}. In a long normalized gap of fine radius $d=\tau/\theta$, the actual middle family has a small global Frostman error. On every intermediate scale $u$ in its core range, at least one surviving $u$ parent has relative error at least a fixed positive power. Writing $F$ for the middle global error and $N_u$ for the parent count, balance and the global test bound every relative error by $\lessapprox_\delta F N_u u^2$. Hence $N_u u^2\gtrapprox_\delta\delta^{-\eta_{j+1}/8}\ge d^{-\eta_{j+1}/8}$ if $\eta_j\ll\eta_{j+1}$. Take $e^\prime<\nu/2$. The profile gain applies inside that gap. Pass dense parent shades up through the remaining two gaps by the marked-cell estimate. Their arbitrary-error bounds multiply the scale powers to $\delta^s$ and cost only small relative error powers. Choose $\eta_j$ backwards: apply the profile calculation at exponent $\eta_{j+1}/8$, writing its gain as $d^{-h_j}\ge\delta^{-e h_j}$. Take $\eta_j$ small compared to $e h_j/J_0$ and to $e$ times the input tolerance in that calculation. Take $1/M\ll\min_j(\eta_{j+1},e h_j)$, so the gain survives multiplication. This proves $A(s-g)$ for some $g>0$, choosing $g<s/2$. The set of admissible rates is nonempty by one average shade and closed at its infimum by spending half the arbitrary loss above it. Its infimum is therefore zero. The arbitrary-error and uniform shape bounds of Lemma \ref{frostmanPrismEstimates} now give $\cE(\sigma,0)$, hence $\cD(\sigma,0)$ by Definition \ref{defnCDE}.


### `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1) after this entry, in full

[b0433]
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

[NEW ac29d007749d3ed6f]
Apply $\cD(\boldsymbol\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\boldsymbol\omega/2$. The original entering tests and shade density meet its tolerance. This gives (A) with $\alpha=\boldsymbol\omega/2$.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a24800a803f6ba37d]
Theorem \ref{frostmanZero} gives $\cD(1/2,0)$.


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

[NEW a573aecf5cc167599]
Use Theorem \ref{frostmanZero} in the form $\cD(\sigma,0)$ at loss $\omega/2$. Its entering tolerance and constant give (A) with $\alpha=\omega/2$.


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

[NEW af24d26583578783c]
Use $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} with loss $\eps$. The additional factors cost only a fixed constant since $(\delta b/a)^\omega\le1$ and the nonempty local families give $\ell^{\prime}\gtrsim1$ by the ambient slab test.


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW a4bda1b1d91229ca8]
Apply Theorem \ref{frostmanZero} at $\sigma=0$ for both stated assertions.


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

[NEW a26de82bd82bc1b8e]
Apply $\cD(\boldsymbol\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\boldsymbol\omega/2$, using its tolerance for the entering tests and shade density. This gives (A) with $\alpha=\boldsymbol\omega/2$.


## Obligations

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:new:frostman-zero

Is the proof of `new:frostman-zero` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:replaceGrainsWLongerEnsureLargeC

Is the proof of `replaceGrainsWLongerEnsureLargeC` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:PropALLbPropGen

Is the proof of `PropALLbPropGen` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:zero-rate-weak-tube

Is the proof of the new unit `new:zero-rate-weak-tube` (operation above) a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block ada5d72b00c3e8385 of `new:zero-rate-weak-tube`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW ada5d72b00c3e8385]
\label{weakerPropEquivDE}
For every $0<\sigma\le2/3$, $\TcE(\sigma,0)$ holds.

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


## Text the new blocks refer to

`centeredTubeModels` is defined in block a2ef5f51072016310 of `new:centered-phase-mesh` (Lemma N1.6), statement:

[a2ef5f51072016310]
\label{centeredTubeModels}
\label{balancedPhaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors and the Frostman slab error increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

`frostmanZero` is defined in block ae115b813ca40c55e of `new:frostman-zero` (Theorem N4.1), statement:

[ae115b813ca40c55e]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$.

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`refinedInductionOnScaleProp` is defined in block b0598 of `refinedInductionOnScaleProp` (Proposition 9.1), statement:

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

## Statements the kept paragraphs of the patched proofs cite

`WZThm52`, block b0257 of `WZThm52` (Theorem 6.2):

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}
