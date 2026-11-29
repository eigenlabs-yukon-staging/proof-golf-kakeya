# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Actual factors and dyadic packets
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 31a2eeb0d45c799d13aeff2e188732fdb34284ceaf8e3ee6b635b2d6dbe4f395 (depth 4), 2852 lines, 53 pages
- resulting state: 81e968c75800fb23cfc9012cc0961f5723a972a0573113721e31d03e4bb4795a (depth 5), 2774 lines, 52 pages
- cut: 78 lines (an entry must cut at least 54, one page)
- obligations: 3

## Operations

### Operation 1: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Use the density band in the tube proof.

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


### Operation 2: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Discard low-load lists.

Removed by this operation (1 blocks):

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 3: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Keep whole angular packets at one dyadic scale.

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


### Operation 4: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use padded factor labels, the angular cutoff and axial sections.

Removed by this operation (22 blocks):

[REMOVED b0602]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tubes_\rho$. We obtain a $\approx_\rho 1$ refinement of $\tubes_\rho$, which in turn induces a $\approx_\rho 1$ refinement of $(\tubes_1,Y_1)_\delta$ (abusing notation, we will continue to refer to these objects as $\tubes_\rho$ and $(\tubes_1,Y_1)_\delta$) and a collection $\mathcal{Z}$ of congruent convex sets that factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff Axioms and from below with respect to the Frostman Convex Wolff Axioms, both with error $\lessapprox_\rho 1$. Furthermore,
	\begin{equation}\label{lotsOfUinWAppliedToTRho}
		\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1}\quad\textrm{for each}\ Z\in\mathcal{Z}.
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

[REMOVED ab19f51385433c8f0]
The first cover is partitioning by Proposition \ref{grainsDecomposition}(B), and the $\mathcal Z$-cover is partitioning by Proposition \ref{factoringConvexSetsProp}. Use these partitions to prove (A).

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

[REMOVED ac17c0a0f9e84c8a3]
Write $N=\#\tubes$, $J=\#\tubes_\theta$, $u=|T|$ and $M=\mu_{\rm fine}\mu_{\rm medium}$. Of $O(J/\theta)$ parent $\theta$-cubes retain those of incidence at least $s=c_0\delta^{C\eps_1}Nu\theta/J$, keeping half by small absolute $c_0$ and large $C$. Balance, the $O(\theta u)$ capacity per fine tube and the coarse $\CKT$ overlap bound by endpoint comparison give mass at most $\lessapprox_\delta\delta^{-O(\eps_3)}Nu\theta/J$ per cube. Shade each parent by $\theta$-balls about one fine point of each marked cube, intersected with the parent. These have volume $\gtrsim\theta^3$ and bounded overlap there, so the coarse shade is $\delta^{O(\eps_1+\eps_3)}$ dense. Its points see fine volume $\gtrsim s/M$ within $O(\theta)$ by the within-parent count. Fubini supplies the factor $s/(\theta^3M)$.

[REMOVED ad1bf109e33dbf754]
Step 2 bounds $\CKT$ and Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) bounds $\FS$ by $\lessapprox_\delta\delta^{-O(\eps_3)}$. Use a fixed contraction into the half-ball and $D\lesssim1$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} give coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiply by the Fubini factor and use \eqref{upperBdMuFine} and \eqref{upperBdMuMedium} to get $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+L+O(\eps_3)}Nu(N\delta)^{-\sigma}$. This proves (A) for $L\ll\sigma\zeta$.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a21ca96cb23e306eb]
Put $L=1+\log(2/\delta)$. At bounded-below $\delta$ one tube carrying a fixed fraction of the mass suffices, by packing. Otherwise retain one dyadic pointwise multiplicity level $\mu$ by incidence. Use finitely many fixed bi-Lipschitz angular charts with dyadic grids. Retain one chart by incidence and points carrying $\gtrsim\mu$ directions in it. For a direction $v$ active at $x$ let $M_x(v)$ be the maximum of $\ell(Q)^{-\boldsymbol\beta}$ times the original active count in $Q$ over its ancestor cells down to the smallest side at least $\delta$. This lies between $c\mu$ and a fixed inverse power of $\delta$. Select one dyadic band $[t,2t)$ of these maxima by incidence.

[NEW a091f61a4cd42f3fc]
At each point assign a retained direction to its largest cell whose density reaches $t$. The assigned cells are disjoint, and each has original count at least $t\ell(Q)^{\boldsymbol\beta}$. Drop cells with fewer than $c/L$ of their original count assigned. Summing over the disjoint cells loses at most $c\mu/L$ incidences at a point, negligible for small $c$. Keep one scale $\rho$, one cell residue class, and one dyadic assigned packet count $\nu$, by incidence. The resulting shading $Y_2$ retains a reciprocal polylogarithmic fraction. At each point there are at most $O(L^C\rho^{-\boldsymbol\beta})$ active cells. A cap of radius $r\in[\delta,\rho]$ meets $O(1)$ grid cells of comparable side, and each such cell meeting a retained direction has count $O(t r^{\boldsymbol\beta})$ by its maximal density bound. Since every packet has count $\gtrsim t\rho^{\boldsymbol\beta}/L$, it is broad inside its enclosing ball with polylogarithmic error.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[NEW ad3c3ef1200ee7e1c]
Use the partitioning $\rho$-tube cover from the preceding step. A host through $x$ meets only $O(1)$ active direction cells. A fixed direction cell meets only $O(1)$ host directions through $x$, since angles and transverse intercepts vary by $O(\rho)$ and unit midpoints have bounded axial packing. Let $\tau$ be the retained incidence fraction in the host refinement. Delete lists smaller than $c\tau\nu$. The active-host bound makes the loss $O(c)$ of the retained mass. Each remaining list inherits broadness with error $O(\tau^{-1}L^C)$, since the intersecting original packets contribute $O(L^C(r/\rho)^{\boldsymbol\beta}\nu)$ in a cap of radius $r$, and rescaling the parent multiplies such angular scales by a factor comparable to $1/\rho$. Keep the assigned tube labels, allowing empty shades, to preserve cover balance. The active-host count and relative broadness give (i) and (ii).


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

[NEW aa4225f5aa1574b65]
For bounded-below $\delta$, one shade of at least average mass gives (A) by packing. Peel $\rho$ parents of fine density below $\delta^{3\eps_1}$ and apply Proposition \ref{factoringConvexSetsProp} with its padded rectangles. Balance and the density floor transfer the count retention to fine mass $\delta^{O(\eps_1)}$ by keeping whole parents. Use axial interval $[-1,1]$ in each box's orthonormal frame through the origin. A transverse width above one is reduced to a fixed smaller width by keeping a largest direction and intercept class at a small constant mesh, in the long plane if the other side is thin. This retains a fixed fraction since $\rho\leq\delta^{\omega/100}$. Move transverse intervals into $[-1,1]$ while covering their intersections with it. The reshaping uses bounded John dilations, hence preserves both tests and actual membership by padding. Color half-overlap conflicts: three strip tests from Lemma \ref{ellipsoidLem} put neighbors in a fixed dilate, and the coarse convex bound controls degree. Keep a color by fine incidence. The resulting essentially distinct boxes $\mathcal Z$ have common size $t\times\theta\times2$, and each retains $\gtrapprox_\delta m|Z|/|T_\rho|$ parents for $m=\CKT(\tubes_\rho)$ of the surviving family.

[NEW a64c0a7fe476cca38]
If $m\leq\delta^{-\zeta}$, return (B). The lower convex and slab tests are inherited in the complete retained parents, and their upper slab test follows by balance from the retained fine $\FS\leq \delta^{-O(\eps_1+\eta)}$. Their density is at least $\delta^{3\eps_1}$.

[NEW ade44667582670883]
Apply Proposition \ref{PropALLbPropGen} with loss $\eps_2$ using the two actual partitioning covers. For the common dimensions $t\times\theta\times2$ of $Z$, this gives (A) unless $t\geq\delta^{\eps_3}\theta$. Write $J=\#\mathcal Z$, $N=\#\tubes$ and $u=|T|$. By the high load bound, $\#\tubes_\rho\gtrapprox_\delta\delta^{\eps_3-\zeta}J(\theta/\rho)^2$. The surviving $\rho$ parents keep all their fine shades, so Definition \ref{twoScaleGrainsDecomp} gives their common multiplicity $\mu_f$ and disjoint actual grain shades. The local slab and convex tests and $\cE(\sigma,\omega)$ with loss $\eps_2$ in each $\rho$ parent give
\[
\mu_f\lessapprox_\delta\delta^{-O(\eps_2)+\sigma\zeta-\sigma\eps_3}(\delta/\rho)^{-\omega}
       \big((N/J)\delta\rho/\theta^2\big)^\sigma.
\]
Divide the parent incidence by its union lower bound, then use balance and the bound on $\#\tubes_\rho$.

[NEW a8a5cd8ada18d2d12]
Apply Lemma \ref{unsaturatedGrainMask} to the actual retained fine family with tolerance $h\ll\eps_2(\omega+\sigma)$, taking $\eps_1$ small for its input tolerance. Its first output gives (A) upon allowing the $\delta^{O(\eps_1)}$ population loss. Otherwise restrict all grain shades to its set $E$. The common fine multiplicity transfers its incidence retention to grain mass. The bound on $E$ tested on every grain, and the initial average grain density, give $a\leq\delta^{1-\eps_2/10}$ for sufficiently small $h$. In each $Z$ scale both transverse coordinates by $1/\theta$. The grains are contained in comparable rectangular models with sides $a/\theta,(\rho/\theta)c,c$, whose short normals are the transformed grain normals. The long axis makes angle $O(\theta)$ with the $Z$ axis, and the grain normal has longitudinal component $O(\theta)$. Thus the transformed long length is comparable to $c$, the tangent-plane area grows by $\sim1/\theta$, and the normal thickness grows by $\sim1/\theta$. Use congruent enclosures with these side lengths up to fixed factors.

[NEW ae128ffd9e10225a8]
Color the model conflicts in each $Z$. The distinct affine grains in each fixed dilate have comparable axes and volume, giving bounded degree by packing. Keep a color by incidence, regularize by Lemma \ref{everySetHasARegularShadingLem} and drop models below density $\delta^{C\eps_1}$ for large fixed $C$. Put $A=\delta^{1-\eps_2}/\rho$. If points with incident normal diameter greater than $C A/c$ carry half the mass, one regular model contains a subset of its shade of relative measure $\delta^{O(\eps_1)}$ on which at least one incident normal is separated from its own by $A/c$. This case is vacuous for $A/c\geq1$. Lemma \ref{OnePrismWithTangentPlanes} gives relative density $\gtrapprox_\delta\delta^{O(\eps_1)}$ of the normalized union in the thickening of this model by $(\rho c/\theta)(A/c)$. Its inverse has inradius $\gtrsim\delta^{1-\eps_2}$, contradicting the estimate for $E$ if $\eps_1\ll h\ll\eps_2(\omega+\sigma)$. Retain the points of small normal diameter, and one dyadic level $\mu_m$ of the resulting multiplicity inside the $Z$ labels, by incidence.

[NEW a7e68c8b055f7f1b5]
In each normalized $Z$, assign the grain models to a net of normal cells at spacing $\min(A/c,1)$ and corresponding center grids of widths $\min(A,c),c,c$. At every retained point only $O(1)$ cells are active, since the incident grains have normal diameter $O(A/c)$ and their centers lie in the corresponding box through the point. For this multiplicity estimate keep only points at which the assigned cell provides at least a fixed multiple of $\mu_m$ of the incident grains. This preserves a fixed fraction by summing over cells, so some nonempty cell has average shade density $\gtrapprox_\delta\delta^{O(\eps_1)}$. In its physical preimage the grain squares from Definition \ref{defnPSquare} have center range $O(c)$ tangentially and $O(A)$ normally, and normal range $O(A/c)$. Partition these ranges at the square's scales $c,a/\rho,a/(\rho c)$; at most $\delta^{-O(\eps_2)}$ subcells are needed since $A/(a/\rho)\leq\delta^{-\eps_2}$. Each subcell's squares fit in twice a representative's square. The local convex tests therefore give $\CKT\lessapprox_\delta\delta^{-O(\eps_1+\eps_2)}$ for its combined grain population.

[NEW ae70050c0a801a92d]
Normalize the cell by its widths $A_*=\min(A,c),c,c$. Its bounded tangent shear gives grain dimensions comparable to $a/(\theta A_*),r,1$, $r=\rho/\theta$, with both short sides in $[\delta^{O(\eps_2)}r,O(r)]$. Use congruent enclosing prisms and contract their common long side to one. Their Katz--Tao bound follows from containment of the affine grains in the models. The bound controls half-volume conflicts, since neighbors of one model fit in its fixed dilate. Keep one color by mass. With $n$ remaining models of volume $v$ and convex constant $m$, use $\FS\lesssim m/(nv)$ and $D\lesssim\sqrt m$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} give union $\gtrapprox_\delta\delta^{L+O(\eps_2)}r^{\omega+\sigma}nv$, for any fixed $L$ and small $\eps_2$. The union lies where the original cell count was $\gtrsim\mu_m$, and the original incidence is at most its original population times $O(v)$. The coloring cost is $\delta^{-O(\eps_2)}$ up to subpower factors, hence $\mu_m\lessapprox_\delta\delta^{-L-O(\eps_2)}r^{-\omega-\sigma}$.

[NEW a505ca367eb37c300]
In each $Z$, mark the intervals of an axial partition at length $\sim\theta$ carrying fine incidence at least $s=c_0\delta^{C\eps_1}Nu\theta/J$ and shade $Z$ by the corresponding full transverse sections. The count of intervals is $O(J/\theta)$, so small $c_0$ and large $C$ retain half the mass. The $O(\theta u)$ capacity per fine tube and balanced assigned populations bound each interval's mass by $\lessapprox_\delta Nu\theta/J$. This gives a $\gtrapprox_\delta\delta^{O(\eps_1)}$ dense coarse shading. Each shaded point sees at least $\gtrsim s/(\mu_f\mu_m)$ fine volume within $O(\theta)$. Fubini gives the coarse-to-fine factor $\gtrsim s/(\theta^3\mu_f\mu_m)$.

[NEW a22ccd815520b25fa]
Factoring and balanced upward inheritance give $\CKT,\FS\lessapprox_\delta\delta^{-O(\eps_1)}$ on $\mathcal Z$. Rescale all boxes by one half to apply $\cF$ from Proposition \ref{EiffF} with Lemma \ref{ambientRelativeVolume}; $D\lesssim\sqrt{\CKT}$ and $t\ge\delta^{\eps_3}\theta$ give coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiplying by the Fubini factor and inserting the two multiplicity bounds gives $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+2L+O(\eps_3)}Nu(N\delta)^{-\sigma}$. Choose $L$ small relative to $\sigma\zeta$ and then the $\eps_j$ in decreasing order to obtain (A).


## Obligations

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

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


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`OnePrismWithTangentPlanes` is defined in block a468fd054756c1ae8 of `new:weighted-transverse-prisms` (Lemma N2.2), statement:

[a468fd054756c1ae8]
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

`PropALLbPropGen` is defined in block aa9847a95c2ea7f54 of `new:aspect-ratio-propositions` (Proposition N4.2), statement:

[aa9847a95c2ea7f54]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent $a\times b\times2$ rectangular prisms.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat outputs of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B). In Section \ref{refinedInductionOnScaleSec}, $\tubes_\rho$ and $\mathcal Z$ are the partitioning covers from Propositions \ref{grainsDecomposition}(B) and \ref{factoringConvexSetsProp}, respectively.

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.4), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

`defnPSquare` is defined in block b0327 of `frame:7` (Section 7), fixed:

[b0327]
\begin{defn}\label{defnPSquare}
Let $P$ be a $a\times b\times c$ prism. Define $\square(P)$ to be the $\frac{ac}{b}\times c\times c$ prism containing $P$ with the same center and normal direction as $P$ (the latter condition means that $\Pi(P) = \Pi(\square(P))$.  Observe that both $\Pi(P)$ and $\Pi(\square(P))$ are defined up to accuracy $a/b$.

Let $\mathcal{P}$ be a set of $a\times b\times c$ prisms, and let $W$ be a convex set. Define
\[
\mathcal{P}\langle W\rangle = \{P\in\mathcal{P}\colon \square(P)\subset W\}.
\]
Note that since $P\subset\square(P)$, we have $\mathcal{P}\langle W\rangle\subset\mathcal{P}[W]$.
\end{defn}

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

`factoringConvexSetsProp` is defined in block a69f527c06a29bff0 of `new:assigned-convex-factoring` (Proposition N1.2), statement:

[a69f527c06a29bff0]
\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^3$, each of which contains a ball of radius $\delta$. For a fixed $D\geq1$ and $N=\#\mathcal U$, take $K=CD^3(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ for a sufficiently large constant. Thus $K\lessapprox_\delta1$ when $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^3$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate} There is always a choice of rectangular boxes for which each retained member belongs only to its assigned box among the concentric $D$-dilates. If the input consists of unit-length tubes in a fixed $1/100$-tube centered at the origin, each output box has length two and dyadic short dimensions at most one. It lies in a fixed concentric dilation of any tube containing the input family.

`twoScaleGrainsDecomp` is defined in block b0324 of `frame:7` (Section 7), fixed:

[b0324]
\begin{defn}\label{twoScaleGrainsDecomp}
Let $\lambda>0$, $0<\delta\leq\rho\leq 1$ and $\delta\leq a\leq b\leq c$ with $\rho = b/c$. Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their associated shading, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. We say $(\mathcal{P},Y)_{a\times b\times c}$ is a \emph{robustly $\lambda$-dense two-scale grains decomposition of $(\tubes,Y)_\delta$ with regard to (wrt) $\tubes_\rho$} if the following is true:
\begin{itemize}

\item[(i)] For each $P\in\mathcal{P}$, there is a unique $\tubes_\rho\in\tubes_{\rho}$ satisfying $P\subset T_\rho$ and $\angle(\dir(P),\dir(T_{\rho}))\leq 2\rho$. This induces a partition $\mathcal{P}=\bigsqcup_{\tubes_{\rho}} \mathcal{P}_{T_{\rho}}$.

\item[(ii)] For each $T_{\rho}\in\tubes_\rho$, the sets $\{Y(P)\colon P\in P\in\mathcal{P}_{T_\rho}\}$ are disjoint, and we have
\begin{equation}\label{equalityOfTubesGrains}
\bigcup_{T\in\tubes[T_\rho]}Y(T) = \bigsqcup_{P\in\mathcal{P}_{T_\rho}}Y(P).
\end{equation}

\item[(iii)] The pair $(\mathcal{P},Y)_{a\times b\times c}$ is $\lambda$-dense, and furthermore there exists a number $\mu$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in \eqref{equalityOfTubesGrains}$, we have $\#\tubes[T_\rho]_Y(x)\sim\mu$.


\item[(iv)] For each $T_{\rho}\in\tubes_\rho$ and each pair $T\in\tubes[T_\rho]$ and $P\in\mathcal{P}_{T_\rho}$ with $Y(T)\cap Y(P)\neq\emptyset$, we have that $T$ exits $P$ through the ``long end'' (See Figure \ref{exitLongEndsFig}), and $Y(T)\cap P \subset Y(P)$.
\end{itemize}
\end{defn}

`unsaturatedGrainMask` is defined in block aa415c029c42194c5 of `new:occupied-ball-cutoff` (Lemma N2.4), statement:

[aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.

## Statements the kept paragraphs of the patched proofs cite

`grainsDecomposition`, block b0332 of `grainsDecomposition` (Proposition 7.5):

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
