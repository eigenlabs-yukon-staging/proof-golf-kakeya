# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: True grain exits
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 9d7b6021e9df9b522e96f527ab4dbb6a45402285c7e8ddbc8ad287f71968c03f (depth 2), 3823 lines, 71 pages
- resulting state: ede33f1b5f700eaab3fbce13b0cb6b9097d54155c85c773fef1072cfa136cc85 (depth 3), 3370 lines, 63 pages
- cut: 453 lines (an entry must cut at least 54, one page)
- obligations: 29

## Operations

### Operation 1: add `new:locally-thinned-factorization` (Proposition N3.1)

Submitter's reason (a hint, never evidence): Translated tree

New proposition, label `factorizationProp`, printed as Proposition N3.1.

[NEW ae80a43254b281fbb]
\label{factorizationProp}
For every $\eps>0$ there are $\eta,K>0$ such that the following holds. Suppose that a nonempty collection $\tubes$ of $\delta$ tubes satisfies the Katz--Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$, and let $\tubes_*\subset\tubes$ have size at least $\frac12\delta^\eta\#\tubes$. There are at most $K\delta^{-\eps}/((\#\tubes)|T|)$ translations and a nonempty collection of $\delta/10$ tubes in the unit ball satisfying the Frostman Convex Wolff axioms at every scale with error $K\delta^{-\eps}$. Each output tube contains the image under the homothety of ratio $1/10$ about the origin of one of the translated tubes from $\tubes_*$.

[NEW a971f013b40681335]
Choose $J$ with $2/J<\eps/2$, and let $\eta=6\eta_0$ for input exponent $\eta_0$. The cover at $\delta$ has radius at most $\delta^{1-\eta_0}$ and packing gives at most $O(\delta^{-4\eta_0})$ children: two angles, two transverse positions and bounded longitudinal repetition. Lemma \ref{KTWSubMultiplicativeTubes} gives $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\leq\delta^{-\eta}$.

[NEW abe70846689f61d1f]
Take the covers requested at $\delta^{j/J}$ with actual radii $\rho_j$, and add the sole root at $\rho_0=1$ and leaves at $\rho_J=\delta$. Consecutive ratios tend to zero and their reciprocals are at most $\delta^{-2/J}$.

[NEW a32aec2023430c65d]
Keep $\tubes_*$ as leaves. Link each active node to a parent sharing one contained leaf; discard nodes with no descendants. A child lies in the parent enlarged by $O(\rho_j)$ because its unit endpoints differ from those of the shared leaf by $O(\rho_j)$. Select dyadic branching classes bottom-up by descendant mass. Branching at level $j$ is comparable to $k_j$ with $\prod_j k_j\gtrapprox_\delta\delta^\eta\#\tubes$ and $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ by the convex test on the enlarged parent.

[NEW a5e0f0c32346d5dec]
Apply Lemma \ref{findingGoodRotationManyFamilies} at each level with radius parameter $\rho_{j-1}$ and maximum branching $M_j$. It gives $A_j=\lceil\rho_{j-1}^2/(M_j\rho_j^2)\rceil$ translations of length at most $\rho_{j-1}/4$. Each translated sibling multiset has $\sim A_jk_j$ members and $\CKT\lessapprox_\delta\delta^{-2\eta}$. Keep directions and unit lengths, contract midpoints by $1/10$ and use radii $C_0\rho_j$ (or $\delta/10$ at leaves). Images whose intersection diameter exceeds $1/2$ have original axes separated by at most $O(\rho_j)$ in angle and transverse position. A test box of volume $O(\rho_j^2)$ bounds conflict degree by $\lessapprox_\delta\delta^{-2\eta}$. Greedy thinning leaves between $\gtrapprox_\delta\delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ siblings.

[NEW adf7f94bd78177bc5]
At each retained image use the original descendants with its accumulated shifts. Parent and child unit endpoints differ by $O(\rho_{j-1})$ after the added shift, including their longitudinal positions. Contracting midpoints preserves scale bounds on offsets; the child fits in the enlarged parent for large $C_0$ using $\rho_j/\rho_{j-1}=o(1)$. The shifts sum to less than one, so midpoint contraction and the unit length put the images in the unit ball for small $\delta$. The common accumulated translation preserves sibling separation, and containment in separated ancestors gives separation across branches. Thus the levels partition the leaves.

[NEW af9a5a5f85c22bef2]
A test containing an image dilates tenfold to contain the original translated tube. The local convex bounds therefore multiply to $\CKT\lessapprox_\delta\delta^{-2J\eta}$ at the leaves. Each radius-$\rho_j$ parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ descendants, and counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global convex bound by normalized descendant capacity gives local Frostman convex error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. The radius mesh costs at most a fixed factor times $\delta^{-2/J}$.

[NEW a7a64ecd59d72b8e7]
Leaves contain the contracted original translated tubes. The number of shifts is at most $\prod_j A_j\lessapprox_\delta\delta^{-(J+1)\eta}/((\#\tubes)|T|)$ by the bounds on $k_j$. Choose $\eta_0$ small relative to $\eps,J$. At bounded-below $\delta$, take the identity and one contracted and extended tube from $\tubes_*$, enlarging $K$.


### Operation 2: add `new:local-translation-averaging` (Lemma N3.2)

Submitter's reason (a hint, never evidence): Sticky

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N3.2.

[NEW af4ab3761e4203c7b]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

[NEW af8eb20aa5dc04543]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$. If $N=1$ use the identity. Otherwise draw $N$ independent uniform translations in $B(0,\rho/4)$, so $NM\le 2\rho^2/\delta^2$. For a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. With $H=\CKT(\tubes_j)|Q|/|T|$, each translated count $Z_i$ is at most $H$. The midpoint must project into the $a\times b$ face, with projected translation density $O(\rho^{-2})$, giving $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff for $Z_i/H\in[0,1]$ gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-cL}$.

[NEW a295d2696bf778327]
Intersect convex tests with the fixed ball containing all translates and enclose the intersections in John boxes. Tests counting tubes have all sides $\gtrsim\delta$. Round the frame on a $\delta$-net of $SO(3)$ and the center and enlarged side lengths on $\delta$-grids. This keeps containment and comparable volume; there are $\delta^{-O(1)}$ boxes. A union bound over them and the $K$ families with $L=C(1+\log(1/\delta)+\log(2+K))$ gives \eqref{favorableCKTBd}, since $L\lesssim_\eps\delta^{-\eps}\log(2+K)$.


### Operation 3: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Axial extraction

Removed by this operation (7 blocks):

[REMOVED b0447]
Recall that $(\tubes_1,Y_1)_\delta$ is $\gtrapprox_\delta\delta^{\eta}$ dense. This means that for a typical tube and a typical point $x\in Y_1(T)$, we expect $|B(x,\tilde c)\cap Y_1(T)|$ to have size $\gtrapprox_\delta \delta^{\eta} \tilde c \delta^2$. This should also hold for any (reasonably dense) sub-shading $Y'(T)\subset Y_1(T)$. The next definition makes this heuristic precise: Given a shading  $Y'(T)\subset T$, we define $Y'_{\operatorname{reg}}(T)\subset Y'(T)$ to consist of those points $x\in Y(T)$ for which
\begin{equation}\label{bigOnTildeCBalls}
|B(x, \tilde c)\cap Y'(T)|\geq\frac{1}{100} \delta^{2\eta} \tilde c\delta^2,
\end{equation}
i.e. $Y'_{\operatorname{reg}}$ consists of those points where $Y'(T)$ has at density at least $\delta^{2\eta}/100$ at scale $\tilde c$. Observe that if $(\tubes_1,Y')_\delta$ is $\delta^{2\eta}$ dense, then $(\tubes,Y'_{\operatorname{reg}})$ is a $\sim 1$ refinement of $(\tubes_1,Y')$.

[REMOVED b0448]
With the above definition, we proceed as follows. Let $(\tubes_1,Y')_\delta$ be any refinement of $(\tubes_1,Y_1)_\delta$ that satisfies $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$ (so in particular, $(\tubes_1,Y')_\delta$ is $\gtrapprox_\delta \delta^\eta$ dense).

[REMOVED b0449]
We claim that we can select a $\rho$ tube $T_\rho$; a $\delta$ tube $T_{\operatorname{stem}}\in\tubes_1[T_\rho]$; a prism $P\in\mathcal{P}_{T_\rho}$ (recall Definition \ref{twoScaleGrainsDecomp}, Item (i)) and a number $\kappa\sim 1$ so that the set
\begin{equation}\label{defnE}
E = \{x \in Y'(T_{\operatorname{stem}})\cap Y(P)\colon \#\tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)\geq \kappa \mu_{\operatorname{fine}}\}
\end{equation}
satisfies
\begin{equation}\label{EIsLarge}
|E|\gtrsim \delta^{2\eta}c\delta^2.
\end{equation}

[REMOVED b0450]
To verify this claim, let us temporarily define the refinement $(\tubes_1,Y'')_\delta$ given by
\[
Y''(T) = Y'(T)\cap\{x\colon \#\tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)\geq \kappa \mu_{\operatorname{fine}}\},
\]
where $T_\rho$ is the unique $\rho$ tube from $\tubes_\rho$ containing $T_{\operatorname{stem}}$. If $\kappa\sim 1$ is chosen sufficiently small, then $(\tubes_1,Y'')_\delta$ is a $1/2$ refinement of $(\tubes_1,Y')_\delta$. By pigeonholing we can select a tube $T_{\operatorname{stem}}$ and a point $x\in T_{\operatorname{stem}}$ so that the two adjacent tube segments $T_{\operatorname{seg}}^{(1)},T_{\operatorname{seg}}^{(2)}$ of length $c/10$ whose intersection contains $x$ (see Figure \ref{tubeSegmentsAndPrism}, Left) satisfy $|Y''(T_{\operatorname{stem}})\cap T_{\operatorname{seg}}^{(i)}|\gtrsim \delta^{2\eta}c\delta^2$, $i=1,2$. Next, select a prism $P\in\mathcal{P}_{T_\rho}$ with $x\in Y(P)$  (by Definition~\ref{twoScaleGrainsDecomp}, Item (ii), such $P$ is unique); by Definition \ref{twoScaleGrainsDecomp}, Item (iv), at least one of the segments $T_{\operatorname{seg}}^{(i)}$  must be almost contained in $P$, in the sense that $T_{\operatorname{seg}}^{(i)}\backslash N_\delta(x)\subset P$  (see Figure \ref{tubeSegmentsAndPrism}, Right), and thus the set $E$ from \eqref{defnE} contains at least one of the sets $\big(Y''(T_{\operatorname{stem}})\cap T_{\operatorname{seg}}^{(i)}\big)\backslash N_\delta(x)$. This yields the volume bound \eqref{EIsLarge}.

[REMOVED b0451]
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

[REMOVED b0452]
Since $(\tubes_1,Y_1)_\delta$ is broad with error $\lessapprox_\delta \delta^{-\eta}$ relative to $\tubes_\rho$, we have that for each $x\in E$, there are $\gtrapprox_\delta \mu_{\operatorname{fine}}$ tubes $T\in \tubes_1[T_\rho]_{Y_{\operatorname{reg}}'}(x)$ with $\angle(T,T_{\operatorname{stem}})\gtrapprox_\delta \delta^{\eta/\boldsymbol{\beta}}\rho$. Since each such tube intersects $T_{\operatorname{stem}}$ in a set of dimensions at most $\delta\times\delta\times \frac{\delta}{\delta^{\eta/\boldsymbol{\beta}}\rho}$, we conclude that there is a set $\mathcal{H} = \mathcal{H}(T_{\operatorname{stem}})\subset \tubes_1[T_\rho]$ with the following properties:
\begin{itemize}
\item $\#\mathcal{H}\gtrapprox_{\delta} (\mu_{\operatorname{fine}} \delta^{-1} c)(\delta^{\eta/\boldsymbol{\beta}}\rho) \delta^{2\eta}$.
\item Each $T\in \mathcal{H}$ intersects $P$, and exits $P$ through the ``long ends.''
\item Each $T\in \mathcal{H}$ satisfies $|B\cap Y'(T)| \gtrsim \delta^{2\eta}|B\cap T| \sim \delta^{2\eta}\tilde c \delta^2$, where $B$ is the ball of radius $\tilde c$ with the same center as $P$.
\end{itemize}
The second item follows from Definition \ref{twoScaleGrainsDecomp} Item (iv), plus the fact that $T\in \mathcal{H}$ implies that $T$ and $P$ are both associated to the same $\rho$ tube, and $Y(T)\cap  Y(P)\neq\emptyset$. The third item follows from the fact that the set $E$ from \eqref{defnE} was defined with respect to the shading $Y_{\operatorname{reg}}'$ (recall \eqref{bigOnTildeCBalls} for the definition of $Y_{\operatorname{reg}}'$).

[REMOVED b0453]
As a consequence, using $a\in [\delta, \delta^{1-\eps_1}]$, $\tilde{c}=c\delta^{-\boldsymbol{\omega}/100}$, and \eqref{muFineIsBig},  we have
\[
\sum_{T\in \mathcal{H}}|B \cap Y'(T)| \gtrsim \Big(\mu_{\operatorname{fine}}\delta^{-1+2\eta +\eta/\boldsymbol{\beta}} c\rho \Big)\Big(\delta^{2\eta}\tilde c \delta^2\Big)\gtrsim \mu_{\operatorname{fine}}\delta^{\eta/\boldsymbol{\beta}+4\eta+\boldsymbol{\omega}/100 +\eps_1}(a\cdot \rho\tilde c\cdot \tilde c)\gtrsim \delta^{-\frac{1}{2}\boldsymbol{\omega}}(a\cdot \rho\tilde c\cdot\tilde c),
\]
where $B$ is the ball of radius $\tilde c$ with the same center as $P$. To ensure that the final inequality holds, we select $\eta\leq \boldsymbol{\beta}\boldsymbol{\omega}/100$ and $\eps_1\leq \boldsymbol{\omega}/100$.


### Operation 4: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Axial extraction

Removed by this operation (8 blocks):

[REMOVED b0462]
\medskip

[REMOVED b0463]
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

[REMOVED b0464]
We will now iteratively apply the argument from Step 3. We begin by setting $(\tubes,Y')=(\tubes,Y_1)$ and $\tilde{\mathcal{P}}_0=\emptyset$. As long as $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$, we proceed as follows:
\begin{itemize}
\item  Apply the argument from Step 3.
\item Place the prism $\tilde P$ located in Step 3 into the multiset $\tilde{\mathcal{P}}_0$ (i.e. if the prism is already present, then we add another copy).
\item For each $T\in\tubes_{\tilde P}$, replace the shading $Y'(T)$ with $Y'(T)\backslash Y_{\tilde P}(T)$.
\end{itemize}
We repeat the above steps until $\sum |Y'(T)|<\frac{1}{2}\sum |Y_1(T)|$, at which point we halt.

[REMOVED b0465]
Let us examine the output from the above procedure. First, we have
\begin{equation}\label{massBdTildeP}
\sum_{\tilde P\in\tilde{\mathcal{P}}_0}\sum_{T\in\tubes_{\tilde P}} |Y_{\tilde P}(T)| \geq\frac{1}{2}\sum_{T\in\tubes}|Y_1(T)|\gtrapprox_\delta \sum_{T\in\tubes}|Y(T)|.
\end{equation}

[REMOVED b0466]
After dyadic pigeonholing, we can select a multiset $\tilde{\mathcal{P}}_1\subset \tilde{\mathcal{P}}_0$ so that each $\tilde P\in \tilde{\mathcal{P}}_1$ has a common value of $\tilde\rho$ (up to a factor of 2). Abusing notation slightly, we will denote this value by $\tilde\rho$. We will choose $\tilde{\mathcal{P}}_1$ so that the bound \eqref{massBdTildeP} (the first and final terms) remains true with $\tilde{\mathcal{P}}_1$ in place of $\tilde{\mathcal{P}}_0$.

[REMOVED b0467]
For each $T\in\tubes_1$, define $Y_2(T) = \bigcup_{\tilde P} Y_{\tilde P}(T)$, where the union is taken over those $\tilde P\in\tilde{\mathcal P}_1$ with $T\in\tubes_{\tilde P}$. For notational consistency, define $\tubes_2=\tubes_1$. Then $(\tubes_2,Y_2)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$.

[REMOVED b0468]
\medskip

[REMOVED b0469]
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


### Operation 5: add `new:initial-grain-data` (Lemma N3.3)

Submitter's reason (a hint, never evidence): Graininit

New lemma, label `existsTwoScaleGrainsLem`, printed as Lemma N3.3.

[NEW ae62873997382444d]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$ or $\boldsymbol\omega\geq8$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

[NEW ad21a3e72174a1f04]
For $\boldsymbol\omega\geq8$, packing gives $\#\tubes\lesssim\delta^{-4}$ and the volume bound. Otherwise Corollary \ref{coveringTubesBroadCor} gives $\lessapprox_\delta\rho^{-\boldsymbol\beta}$ active parents per point. In one parent their tubes through a point pack in $O((\rho/\delta)^2)$ directional cells with bounded repetition. For $\rho<\delta^{1-\boldsymbol\omega/100}$ integrate this multiplicity bound, using $\boldsymbol\beta\leq\boldsymbol\omega/100$ and subpower mass retention.

[NEW af67cbb15dd587f0f]
The slab test on one tube gives $(\#\tubes)\delta\gtrsim\delta^\eta$, so the volume alternative just proved gives (A) for small $\alpha,\eta$. Otherwise failure of (A) gives volume at most $O(\kappa)\delta^{\boldsymbol\omega-\alpha-\boldsymbol\sigma\eta}(\#\tubes)|T|$. Broad extraction retains $\gtrapprox_\delta\delta^\eta$ of the population by mass. Apply Corollary \ref{grainsDecompFromBroadCor} with tolerance $\eps'<\min(\eps/3,\boldsymbol\omega/4)$, taking $\eta$ smaller than its density and broadness tolerance. Its output is (C): convex constants decrease and the slab constant costs at most the inverse population fraction. At bounded-below scales one average shading and packing give (A).


### Operation 6: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Axial extraction

Removed by this operation (6 blocks):

[REMOVED b0486]
The pair $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ and $(\tubes_5,Y_5)_\delta$ now satisfy Items (i), (ii), and (iv) from Definition \ref{twoScaleGrainsDecomp}. Items (i) and (ii) are immediate. We can verify Item (iv) as follows: If $T$ and $\tilde P$ are associated to a common $\rho$ tube, and if $Y_5(T)\cap Y_5(\tilde P)\neq\emptyset$, then we must have $T\in\tubes_4\cap\tubes_{\tilde P}$, and hence we have that $T$ exits $\tilde P$ through its long end, and also $Y_5(T)\cap\tilde P\subset Y_5(\tilde P)$ (this follows from the definition of the shading $Y_5$ from \eqref{defnOfY5Shading}), as desired.

[REMOVED b0487]
It remains to obtain Item (iii) from Definition \ref{twoScaleGrainsDecomp}. By dyadic pigeonholing, there is a number $\mu$; a set $\tubes_{\tilde\rho}'$; and an $\approx_\delta1$ refinement $(\tubes_6,Y_6)_\delta$ of $(\tubes_5,Y_5)_\delta$ so that the following holds:
\begin{itemize}
	\item $\tubes_{\tilde\rho}'$ is a balanced partitioning cover of $\tubes_6$.
	\item For each $T_{\tilde\rho}\in\tubes_{\tilde\rho}'$ and each $x\in\bigcup_{T\in\tubes_6[T_{\tilde\rho}]}Y_6(T)$, we have $\#\big((\tubes_6[T_{\tilde\rho}])_{Y_6}(x)\big)\sim\mu$.
\end{itemize}

[REMOVED b0488]
Let $\tilde{\mathcal{P}}_6 = \bigcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}$ and let $Y_6(\tilde P)\subset Y_5(\tilde P)$ be the shading so that \eqref{unionShadingY4EqualsY5} continues to hold with $(\tubes_6,Y_6)_\delta$ in place of  $(\tubes_5,Y_5)_\delta$, and $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ in place of $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.

[REMOVED b0489]
The triple $(\tubes_6,Y_6)_\delta$, $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$, and $\tubes_{\tilde\rho}$ continue to satisfy Items (i), (ii), and (iv) from Definition \ref{twoScaleGrainsDecomp}. To verify Item (iii), we need to estimate the density of the shading on $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$. From \eqref{volumeLowerBoundSumOfGrains}, we have
\begin{equation}\label{upperBdSumVolumePrisms}
\sum_{\tilde P \in\tilde{\mathcal{P}}_6}|\tilde P|\lessapprox_\delta \delta^{-4\eta-4\eps_1}\mu_i^{-1}\sum_{T\in\tubes_2}|Y_2(T)|.
\end{equation}

[REMOVED b0490]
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

[REMOVED b0491]
Comparing \eqref{upperBdSumVolumePrisms} and \eqref{lowerBdOnMassOfShading}, we conclude that $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$  is $\gtrapprox_\delta\delta^{4\eta+6\eps_1+\eps_2}\geq\delta^{2\eps_2}$ dense. We now select $\eps_2$ sufficiently small (depending on $\eps$) so that this quantity is $\geq\delta^{\eps}$. We conclude that Conclusion (C) of Lemma \ref{squareGrainsGetLonger} holds.


### Operation 7: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Mask

Removed by this operation (3 blocks):

[REMOVED b0497]
First, we will consider the case where
\begin{equation}\label{nuGeqDeltaEps2}
\nu \geq \delta^{-\eps_2}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{squareGrainsGetLonger} is true for a suitably chosen value of $\alpha$.  Observe that the prisms in $((\tilde{\mathcal{P}}')_{T_{\tilde \rho}})_{Y'}(x)$ are essentially distinct, and they all satisfy $\angle(\dir(T_{\tilde \rho}),\dir(\tilde P))\leq 2\tilde \rho$. Furthermore, they all (by definition) pass through the common point $x$. Thus for each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_ {\tilde \rho}}}Y''(\tilde P)$, there must exist a pair of prisms $\tilde P,\tilde P'$ from this set with
\[
\angle\big(\Pi(\tilde P^{T_{\tilde \rho}}),\ \Pi\big((\tilde P')^{T_{\tilde \rho}}\big)\big)\gtrsim \nu^{1/2}   (\tilde a/(\tilde \rho \tilde c)).
\]
(For comparison, $\Pi(\tilde P^{T_{\tilde \rho}})$ and $\Pi\big((\tilde P')^{T_{\tilde \rho}}\big)$ are defined up to uncertainty $\tilde a/ ( \tilde \rho \tilde c )$ ).

[REMOVED b0498]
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

[REMOVED b0499]
But this means that after refining $(\tubes_4,Y_4)_\delta$ by an $\approx_\delta 1$ factor, there is a pair $(\tubes_4',Y_4')_\delta$ so that for each $x\in\bigcup_{T\in\tubes_4'}Y_4'(T)$, we have
\begin{equation}\label{tubesIntersectWithBallLowerBd}
\Big|B(x, \nu^{1/2}\tilde a)\cap\bigcup_{T\in\tubes}Y(T)\Big|\gtrapprox_\delta \delta^{O(\eta+\eps_1)}|B(x, \nu^{1/2}\tilde a )|.
\end{equation}
By Corollary \ref{corOfInflateTubesToSlabsLem} (and using \eqref{nuGeqDeltaEps2}), we conclude that Conclusion (A) holds, provided $\alpha\leq \boldsymbol{\omega}\eps_2/2$, and provided $\eps_1$ and $\eta$ are selected sufficiently small (depending on $\boldsymbol{\omega},\eps_2,$ and the implicit constant on the RHS of \eqref{tubesIntersectWithBallLowerBd}).


### Operation 8: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Sticky

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 9: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Axial extraction

Removed by this operation (1 blocks):

[REMOVED b0473]
Note that Item (b) above continues to hold for our newly constructed prisms and their associated shading. Crucially, Item (c) also continues to hold; this follows from Lemma \ref{broadnessUnion} (a union of sets of broad vectors is broad).  More specifically, the sets of broad vectors through each point are disjoint because in Step 4, for each $T\in \tubes_{\tilde{P}}$, we have replaced the shading $Y'(T)$ with $Y'(T)\setminus Y_{\tilde{P}}(T)$, so through each point $x$, there is  at most one  $\tilde{P}$ such that $x\in Y_{\tilde{P}}(T)$.  Since the sets are disjoint, their union is a set instead of multi-set, so Lemma~\ref{broadnessUnion} implies that the union (as a set)  of sets of broad vectors is broad.


### Operation 10: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

Submitter's reason (a hint, never evidence): Graininit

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


### Operation 11: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Mask

Removed by this operation (2 blocks):

[REMOVED b0439]
First, we claim that either
\begin{equation}\label{aAlmostDelta}
a\leq \delta^{1-\eps_1},
\end{equation}
or else Conclusion (A) immediately holds, provided we choose $\alpha$ and $\eta$ sufficiently small depending on $\eps_1$.

[REMOVED b0440]
We verify this claim as follows. Suppose that \eqref{aAlmostDelta} fails. Then after replacing $(\tubes,Y)_\delta$ by an $\approx_\delta 1$ refinement, we have that for each $x\in\bigcup_{T\in\tubes}Y(T)$,
\[
\Big|B(x,\delta^{1-\eps_1})\cap\bigcup_{T\in\tubes}Y(T)\Big|\gtrsim \delta^{\eta}|B(x,\delta^{1-\eps_1})|.
\]
But from this it follows (see Corollary \ref{corOfInflateTubesToSlabsLem}) that Conclusion (A) holds, provided we select $\alpha\leq \boldsymbol{\omega}\eps_1/2$ and $\eta>0$ sufficiently small. Henceforth we shall suppose that \eqref{aAlmostDelta} holds.


### Operation 12: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Sticky

Removed by this operation (3 blocks):

[REMOVED b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.

[REMOVED b0633]
Apply Proposition \ref{factorizationProp} with a small value $\eps_1$ in place of $\eps$. We may do this, provided $\eta$ is selected sufficiently small depending on $\eps_1$. Let $\tilde\tubes \subset \bigcup_{i=1}^N A_i(\tubes)$ be the output from Proposition \ref{factorizationProp}. Note that each $\tilde T\in\tilde\tubes$ is of the form $\tilde T = A_i(T)$ for some index $i$ and some $T\in\tubes$, and hence we can define the shading $\tilde Y(\tilde T) = A_i(Y(T))$; we have $|\tilde Y(\tilde T)| = |Y(T)|\geq\delta^{2\eta}|T|$, and hence $(\tilde T, \tilde Y)_\delta$ is $\delta^{2\eta}$ dense.

[REMOVED b0634]
If $\eps_1$ and $\eta$ are chosen sufficiently small depending on $\eps$, then we can apply Theorem \ref{WZThm52} to conclude that
\[
N\Big|\bigcup_{T\in\tubes}Y(T)\Big| =  \sum_{i=1}^N\Big|\bigcup_{T\in\tubes}A_i(Y(T))\Big|\geq \Big| \bigcup_{i=1}^N \bigcup_{T\in\tubes}A_i(Y(T))\Big| \geq \Big|\bigcup_{\tilde T\in\tilde \tubes}\tilde Y(\tilde T)\Big| \geq \kappa_\eps \delta^{\eps}.
\]
Re-arranging and noting that $N\leq K_{\eps}(\#\tubes)^{-1}|T|^{-1}$, we obtain \eqref{katzTaoEveryScaleStickyKakeyaIneq}, with $\kappa=\kappa_{\eps} K_{\eps}^{-1}$.
\end{proof}


### Operation 13: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Mask

Removed by this operation (1 blocks):

[REMOVED b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### Operation 14: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Sticky

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 15: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Actual exits

Removed by this operation (4 blocks):

[REMOVED b0454]
We claim that by pigeonholing, we can select a prism $P^\dag\supset P$ (the larger prism on the right side of Figure \ref{longThinSlabFig}) of dimensions $2a\times 2\rho\tilde c\times\tilde c$ so that
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}}|P^\dag  \cap Y'(T)| \gtrsim \delta^{2\eta} \sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}} |P^{\dag}\cap T|  \gtrsim \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|,
\end{equation}
where ``$T\ \textrm{long end}\ P^\dag$'' means that $T$ exits $P^\dag$ through its long ends.

[REMOVED b0455]
To verify this claim, note that for each tube $T\in \mathcal{H},$ there exists at least one $a\times \rho\tilde c\times\tilde c$ prism $P^\dag$ so that $T$ exits $P^\dag$ through its long end. On the other hand, there are only $\lesssim (\tilde c/c)^2 = \delta^{-\frac{1}{50}\boldsymbol{\omega}}$ essentially distinct prisms of dimensions $a\times \rho\tilde c\times\tilde c$ that contain $P$. The result now follows from pigeonholing. (Note that if $T$ exits a prism $P_1^\dag$ through its long ends, and if $P_2^\dag$ is comparable to $P_1^\dag$, then $T'$ exits the 2-fold thickening of $P_2^\dag$ through its long ends, where the 2-fold thickening is the prism obtained by increasing the two smaller dimensions of $P_2^\dag$ by a factor of 2. This is why the dimension of our prisms have increased to  $2a\times 2\rho\tilde c\times\tilde c$ at this step).

[REMOVED b0456]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to the set $\mathcal{H}$ with the shading $P^\dag\cap Y'(T)$, $T\in\mathcal{H}$. We obtain a scale $\tilde\rho\in[\delta,1]$; a set $\mathcal{H}'\subset\mathcal{H}$ (each $T\in\mathcal{H}'$ exists $P^\dag$ through its long ends); a sub-shading of the shadings $\{P^\dag\cap Y'(T), T\in\mathcal{H}'\}$, which we will denote by $Y_{P^{\dag}}(T)$; and a balanced partitioning cover $\tubes^{\mathcal{H}}_{\tilde\rho}$ of $\mathcal{H}'$.

[REMOVED b0457]
Note that $Y_{P^{\dag}}(T)\subset P^\dag\cap Y'(T),$
and the latter set is contained in a tube segment of dimensions comparable to $\delta\times\delta\times \tilde c$. In particular, $Y_{P^{\dag}}(T)$ is \emph{not} a $\delta^{O(\eta)}$ dense shading of $T$. However, Corollary \ref{coveringTubesBroadCor} guarantees that the shadings are ``relatively'' dense inside $T\cap P^\dag$, thus
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)|\gtrapprox_\delta \delta^{2\eta}\tilde c\delta^2(\#\mathcal{H}').
\end{equation}


### Operation 16: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Cap width

Removed by this operation (3 blocks):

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


### Operation 17: remove `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Closure

Removed: the statement below and its 2 proof blocks (12 lines).

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}


### Operation 18: add `new:complete-scale-closure` (Theorem N3.4)

Submitter's reason (a hint, never evidence): Closure

New theorem, label `cDAndcEAreTrue`, printed as Theorem N3.4.

[NEW a3ce9e3226014d185]
\label{cDAndcEAreTrue}
For every $0\leq\sigma\leq 2/3$, the assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold.

[NEW a6fb37a939482f20b]
For fixed $0<\sigma\leq2/3$ put $n=\#\tubes$, $m=\CKT(\tubes)$. Tubes meeting $T$ at angle at most $s\ge\delta$ lie in a cylinder of volume $O(s^2)$, so there are $O(ms^2/\delta^2)$. Summing the pair overlap $O(\delta^3/s)$ on dyadic angle bins (including the innermost) gives $\sum_{T'}|T\cap T'|\lesssim m\delta$. Cauchy--Schwarz gives union $\gtrsim\delta^{3+2\eta}n/m$. Since $m\le\delta^{-\eta}$ and the one-tube slab test gives $n\delta\gtrsim\delta^\eta$, this proves $\cD(\sigma,1)$.

[NEW ad96e7aec034037a4]
The infimum $w$ of admissible exponents in $[0,1]$ is attained by spending half each requested loss on exponent approximation. If $w>0$, Proposition \ref{equivDE} gives $\cE(\sigma,w)$ and Proposition \ref{improvingProp} strictly improves $w$, a contradiction. Hence $\cD(\sigma,0)$ and, by Proposition \ref{equivDE}, $\cE(\sigma,0)$ hold.

[NEW aa9c653942e50d232]
Obtain $\cD(0,0)$ from $\cD(s,0)$ at loss $\eps/2$ with $0<s\le\min(2/3,\eps/6)$, using $(\#\tubes)|T|^{1/2}\lesssim\delta^{-3}$ by packing. Proposition \ref{equivDE} gives $\cE(0,0)$.


### Operation 19: add `new:cordoba-slab-overlap` (Lemma N3.5)

Submitter's reason (a hint, never evidence): Overlap

New lemma, label `cordobaLem`, printed as Lemma N3.5.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ab91d8988b8ebd81a]
Fix $S\subset N_{C\delta}(H)$. The slabs $V$ meeting $S$ lie in a ball $B$ of bounded radius. Those with $|V\cap S|/|V|\geq t>0$ are in $B\cap N_{C_nC\delta/t}(H)$ by Lemma \ref{ellipsoidLem}. The convex test gives total volume $O(m\min(1,\delta/t))$. Integrate in $t\in(0,1]$ to obtain $\sum_V|V\cap S|\lesssim m|S|(1+|\log\delta|)$. Summing this controls the squared $L^2$ norm of $\sum_S1_{Y(S)}$. Cauchy--Schwarz on its support gives \eqref{cordobaEstimate}, since its integral is at least $\lambda\sum_S|S|$.


### Operation 20: remove `findingBroadScale` (Lemma 7.11)

Submitter's reason (a hint, never evidence): Graininit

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


### Operation 21: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Axial extraction

Removed by this operation (1 blocks):

[REMOVED b0480]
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


### Operation 22: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Overlap

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 23: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Potential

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

[NEW ac212588c4eed2296]
Use input tolerance $\eta/10$, with $\eta$ as the proof tolerance. Unless (A) holds, use Lemma \ref{unsaturatedGrainMask} with $t\ll\eps_1(\boldsymbol\omega+\boldsymbol\sigma)$ and $\alpha<t/2$. Restrict the initial fine shades to $E$, retaining complete point lists. By the common count some grain has $E$ density $\gtrsim\delta^\eta$, so its inradius test gives $a\leq\delta^{1-\eps_1}$.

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

[NEW a0bbbf85d5c1f5258]
Packing gives (A) at bounded-below scales. Let $Y^\prime\subset Y_1$ retain half its incidence mass. Put $h=\min(1,\tilde c)$. On each tube discard longitudinal pieces of length at most $h/10$ having mass below $\delta^\eta h\delta^2$. A partition with $O(1/h)$ pieces per tube loses $O(\delta^\eta(\#\tubes)|T|)$ mass. Call these incidences regular. The original within-parent count $\mu_0$ of Definition \ref{twoScaleGrainsDecomp}(iii) and grain density give $\sum_P|P|\lesssim\delta^{-\eta}\mu_0^{-1}\sum_T|Y(T)|$. Each incidence belongs to one grain in its parent, so some $P$ gets regular mass $\gtrapprox_\delta\delta^\eta\mu_0|P|$. Each tube contributes $O(c\delta^2)$, so there are $\gtrapprox_\delta\delta^\eta\mu_{\operatorname{fine}}ab/\delta^2$ such tubes, using $\mu_{\operatorname{fine}}\lesssim\mu_0$. These $\mathcal H$ tubes exit $P$ by Definition \ref{twoScaleGrainsDecomp} and occupy a slab of width $O(a/c)$ by their normal slopes. The slab and unit-ball tests give $\#\mathcal H\lesssim\delta^{-\eta}(a/c)\#\tubes\lesssim\delta^{-2\eta}a/(c\delta^2)$. Thus $\rho c^2\lessapprox_\delta\delta^{-3\eta}\mu_{\operatorname{fine}}^{-1}$. By \eqref{muFineIsBig} and $\rho>\delta^{\boldsymbol\omega/100}$ we have $c\leq\delta^{\boldsymbol\omega/3}$ for small $\eta,\delta$, hence $h=\tilde c$. Each $T\in\mathcal H$ has a rich piece of length $H/10$ meeting $P$, with $H=\tilde c$ and mass $\ge\delta^\eta H\delta^2$.

[NEW ae80299bc0dc4701d]
Bin normal slopes at mesh $a/H$, using $O(H/c)$ bins. Tilt the long axis by the bin center in the normal plane. Longitudinal speeds remain bounded below, and from crossings of $P$ the normal and middle offsets over $O(H)$ are $O(a),O(\rho H)$. Trim rich pieces within $10s$ of true projected endpoints, where $s=\delta^{2\eta}H\gg\delta$. This costs $O(s\delta^2)$ per tube. Each piece spans at most $H/10$. Choose a length-$H$ window containing it, with both faces at least $s$ from the true ends and start on mesh $s$. The $O(H)$ range gives $O(\delta^{-2\eta})$ choices.

[NEW aaf9a4ffc6fd8f51c]
Choose a class by count. Its box $P^\dagger$ of dimensions comparable to $a,\rho H,H$ contains every selected trimmed piece and has true exits, by the offset bounds. By \eqref{muFineIsBig} after both bin losses,
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{T\in\mathcal H}|Y'(T)\cap P^\dagger|\gtrsim\delta^\eta H\delta^2\#\mathcal H\gtrsim\delta^{-\boldsymbol\omega/4}|P^\dagger|.
\end{equation}
Here $\mathcal H$ denotes the chosen class. Apply Corollary \ref{coveringTubesBroadCor} to these shades, giving $\mathcal H'\subset\mathcal H$, $Y_{P^\dagger}$ and partition $\tubes^{\mathcal H}_{\tilde\rho}$.

[NEW aa9f5980ebf0c5482]
Subpower retention gives
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^\eta H\delta^2\#\mathcal H'.
\end{equation}
Peel tubes below $pH\delta^2$ for $p=\delta^{2\eta}$ and points below half their original parent list size. Point losses charge once to preceding tube deletions costing at most $pH\delta^2\#\mathcal H'$. The aggregate and broadness persist, with each surviving hair above the required floor.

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

[NEW a5806be12a857400b]
Iterate the preceding extraction on the remaining $Y^\prime$, initially $Y_1$. Use the exact identity $Y_{\tilde P}(T)=Y_{P^\dagger}(T)$ just proved for its assigned tubes. For each such label delete from $Y^\prime(T)$ every point whose axial projection is within $A\tilde c$ of the extracted prism's projection. Here $A$ is a sufficiently large fixed constant for the merger below. The charge is $O_A(\tilde c\delta^2)$ per label, and its actual extracted incidence is at least $p\tilde c\delta^2$. Thus the procedure reaches half the original incidence after finitely many steps, and the actual retained label mass is at least a fixed multiple of $p$ times the charged mass.

[NEW a757d6b399d113050]
Keep the common length $\tilde c$ and select a dyadic angular class by extracted incidence. Denote the resulting boxes by $\tilde{\mathcal P}_1$ and their shaded unions by $Y_1(\tilde P)$. Let $Y_2(T)$ be the union of its labelled shades and keep $\tubes_2=\tubes_1$. The actual incidence is $\gtrapprox_\delta p$ of the original. The labels retain (a) the actual exits, (b) the grain density and (c) the cap inequality from the extraction.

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

[NEW a1b75776dec88d0bb]
For a fixed tube, a point of any later extracted label lies outside the $A\tilde c$ enlargement removed at an earlier one. Each extracted box and its merged box project to intervals of diameter $O(\tilde c)$, and the latter contains the former. Hence the final projections of its labelled boxes are disjoint. In particular $Y_2(T)$ restricted to an assigned box is exactly its labelled shade there. The merged grain shade is dense by its contained original grain. The cap inequalities add over the merged labelled lists. Parallel tubes through a point have bounded multiplicity by phase packing, which gives the same bound for the resulting direction set up to a constant. Denote the merged grain shadings by $Y_3$.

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

[NEW a267d704e87e0a253]
Before normalizing multiplicity, consider the whole retained list at each parent-point. Disjointness in the Step 7 claim assigns a unique grain $P$ there. Write $k$ for the list size and $k_0$ for its original $Y_3$ count in $P$. The sum of $k_0$ integrated over these points is at most the original $Y_2$ incidence by the disjoint label identities from Step 5. Hence lists with $k/k_0<\delta^{2\eps_2}$ account for at most $\delta^{2\eps_2}$ of the $Y_2$ incidence, negligible compared with the Step 7 retention. Select a common dyadic class of $(k,k/k_0)$ by incidence, keeping the whole lists. Call the resulting common fine count $\mu$ up to a factor two. All retained lists satisfy the cap bound with additional loss at most $\delta^{-2\eps_2}$.

[NEW aa7c3b5c80a84e2c7]
Drop tubes whose shades are empty and keep a dyadic population class of whole parents by incidence. Write $\tubes_{\tilde\rho}'$ for these parents, $(\tubes_6,Y_6)$ for the retained fine system, and $\mathcal P_6$ for the grains of these parents with nonempty retained shade. Let $Y_6(P)$ be the retained parent-points in $Y_5(P)$. For any retained intersection of a fine shade with $Y_6(P)$, the unique grain mask in \eqref{defnOfY5Shading} makes that tube an assigned label of $P$, so it exits. The physical separation from Step 5 means any of its remaining shade in $P$ comes from this grain alone. The disjoint union identity also persists. The cover is balanced, and cap and multiplicity bounds persist since whole lists were selected. The convex bound is monotone, and the slab bound loses at most the reciprocal of the retained tube fraction.

[NEW a2ac1e4ad7ac3ec91]
Write $I=\sum_T|Y_1(T)|$ and choose $\tau_i\leq\tilde\rho\leq\delta^{-\eps_1}\tau_i$. An old parent sharing a fine tube with $R$ lies in $N_{100\tilde\rho}(R)$ by endpoint comparison. At each point of the $Y_5$ grain union in $R$, one such old parent supplies $\gtrsim\mu_i$ original incidences. The enlarged parents have disjoint fine populations, so the disjoint $Y_5$ unions sum to $O(I/\mu_i)$. By Step 6 density and Step 7 coarse retention, $\sum_{P\in\mathcal P_6}|P|\lessapprox_\delta\delta^{-4\eta-4\eps_1-\eps_2}I/\mu_i$.

[NEW a0624f4b5840ddcca]
Through a retained point, the old angle cell at scale $\tau_i$ fixes the transverse position up to $O(\tau_i)$, and unit centers have bounded axial packing. All contributing directions are within $O(\tilde\rho)$ of that of $R$, so at most $O((\tilde\rho/\tau_i)^2)$ parents contribute. Hence $\mu\lesssim\delta^{-2\eps_1}\mu_i$. The fine retention, including the axial charge, is $\gtrapprox_\delta\delta^{\eps_2+8\eta}I$. Dividing by $\mu$ and the volume bound above gives grain density $\gtrapprox_\delta\delta^{12\eta+6\eps_1+2\eps_2}\ge\delta^\eps$ for the chosen losses. This proves (C).

[b0492]
This concludes the proof of Lemma \ref{squareGrainsGetLonger}, except that we must still prove the Claim stated at the beginning of Step 7. We will do this below.

[b0493]
\medskip

[NEW abea257ecc3240539]
Step 8. Relabel $(\tilde{\mathcal P}_4,Y_4)$ as $(\tilde{\mathcal P},Y)$. Choose the regular subshades below in parent coordinates.

[b0495]
Using Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading), we may select a $\gtrsim 1$ refinement $(\tilde{\mathcal P}',Y')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ with the property that each shading $Y'( \tilde P),\ \tilde P\in \tilde{\mathcal{P}}'$ is regular (recall Definition \ref{regularShading}) and satisfies $|Y'(\tilde P)|\gtrapprox_\delta  \delta^{4\eta+4\eps_1}|\tilde P|$.

[b0496]
After dyadic pigeonholing, we may suppose there exists a number $\nu$ and a $\gtrapprox_\delta$ refinement $(\tilde{\mathcal P}'',Y'')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal P}',Y')_{\tilde a \times \tilde\rho\tilde c\times\tilde c}$ so that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$ and each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}}Y''(\tilde P)$, we have
$\#((\tilde{\mathcal{P}}''_{T_{\tilde \rho}})_{Y''}(x))\sim\nu$.

[NEW a033f1b30077505e1]
Suppose \begin{equation}\label{nuGeqDeltaEps2}\nu\geq\delta^{-e}.\end{equation}
Use $e=\eps_2$ here; Width uses $\eps_4$ and its initial $E$. In parent coordinates the grains have sides $\tilde a/\tilde\rho,\tilde c,\tilde c$ up to constants. Normal cells of radius $\tilde a/(\tilde\rho\tilde c)$ have $O(1)$ active grains at a point by packing. Hence every reference at the point has a regular partner with angle $\gtrsim\nu^{1/2}\tilde a/(\tilde\rho\tilde c)$. Choose a reference with $Y''$ density $\gtrapprox_\delta\delta^w$ by retained volume, with $w$ above the density losses. Lemma \ref{OnePrismWithTangentPlanes} gives $\gtrapprox_\delta\delta^{4w}$ density in the thickened grain. Its inverse convex image has inradius $\gtrsim\nu^{1/2}\tilde a$ by the least stretch $\tilde\rho$. All shades lie in $E$, contrary to its inradius bound since $\tilde a\ge\delta$ and $t+4w<e(\boldsymbol\omega+\boldsymbol\sigma)/3$.

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


### `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2) after this entry, in full

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

[NEW ac9f2bffe36a7f2f6]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$ to the input, with $\tubes_*$ the tubes of shading density $\ge\delta^\eta/2$, numbering at least $\delta^\eta\#\tubes/2$. The contracted shades have density $\gtrsim\delta^\eta$. The theorem gives union $\gtrsim\delta^{\eps/2}$ for small $\eta,\delta$. Undo the contraction and divide by the translation count. At bounded-below $\delta$, use one shading and packing.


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

[b0373]
\begin{proof}[Proof of Lemma \ref{bigVolOrFactorFrostmanSlabLem}]
$\phantom{1}$\\
\noindent{\bf Step 1.}
We may suppose that $\rho\leq\delta^{\eps/10}$, or else Conclusion (B) follows by selecting a single $\rho$-tube that contains at least $\rho^4(\#\tubes)$ tubes from $\tubes$. We may also suppose that $\rho \geq \delta^{\eps/10}$, or else Conclusion (B) holds trivially by taking $\tubes'=\tubes$ and $\tubes_\rho'=\tubes_\rho$.

[b0374]
By pigeonholing and replacing $\tubes_\rho$ by a subset $\tubes_{\rho,1}$, we can find a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ so that $\tubes_{\rho,1}$ is a balanced cover of $\tubes_1$, and furthermore each set $(\tubes_1^{T_\rho},Y^\rho)_{\delta/\rho}$ is $\gtrapprox_\delta\delta^{\eta}\gtrapprox_\rho\rho^{10\eta/\eps}$ dense.

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.

[b0376]
After further pigeonholing (which induces a further $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)$ and replaces $\tubes_{\rho,1}$ by a subset $\tubes_{\rho,2}$), we may suppose that the convex sets in $\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$ all have common dimensions (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$; call these dimensions $s\times t\times 1$. We may also suppose that the value of $\FS(\tubes_2^{T_\rho})$ is the same (up to a factor of 2) for all $T_\rho\in\tubes_{\rho,2}$, and that the mass $\sum_{T\in\tubes[T_\rho]}|Y_2(T)| $ is the same (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$.

[b0377]
Let $\mathcal{W} = \bigcup_{T_\rho\in\tubes_\rho}\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$. To summarize, the situation is as follows:
\begin{itemize}
\item[(i)] We have $\sum_{T\in\tubes_2[T_\rho]}|Y_2(T)|\gtrapprox_\delta \delta^{\eps_1}\sum_{T\in\tubes[T_\rho]}|Y(T)|$ for each $T_\rho\in\tubes_{\rho,2}$.
\item[(ii)] We have a collection $\mathcal{W}$ of convex sets of dimensions $s\times t\times 1$, with $\tubes_2 \prec \mathcal{W} \prec \tubes_\rho$.
\item[(iii)] For each $T_\rho\in\tubes_{\rho,2}$, the sets $\bigcup_{\tubes_2[W]}Y_2(T),\ W\in\mathcal{W}[T_\rho]$ are disjoint.
\item[(iv)] For each $W\in\mathcal{W}$, we have $\FS(\tubes_2^W)\leq\delta^{-\eps_1}.$
\end{itemize}

[b0378]
By Items (ii) and (iv), for each $T_\rho\in\tubes_\rho$ we have
\begin{equation}\label{crudeEstimateFSTubes2TRho}
\FS(\tubes_2^{T_\rho})\leq \Big(\sup_{W\in\mathcal{W}[T_\rho]}\FS(\tubes_2^W)\Big)\Big(\frac{|T_\rho|}{|W|}\Big)^{100} \leq \delta^{-\eps/2}\Big(\frac{|T_\rho|}{|W|}\Big)^{100}.
\end{equation}
The last term in the above inequality is an (intentionally) crude estimate for the number of essentially distinct $s\times t\times 1$ prisms that can fit inside a $\rho$-tube.

[b0379]
If $\Big(\frac{|T_\rho|}{|W|}\Big)^{100}\leq \delta^{-\eps/2}$, then Conclusion (B) holds with $(\tubes',Y')_{\delta} = (\tubes_2,Y_2)$ and $\tubes_\rho = \tubes_{\rho,2}$ and we are done.

[b0380]
\medskip

[b0381]
\noindent{\bf Step 2.}
We shall suppose henceforth that
\begin{equation}\label{WSignificantlySmallerTRho}
|W|\leq \delta^{\eps/200}|T_\rho|.
\end{equation}
Our goal is to prove the \eqref{conclusionBigVolumeInFactorFrostmanSlab} holds for an appropriate choice of $\alpha$.

[NEW aa9ca0998d916c7bf]
By (iii) each retained point in $T_\rho$ uses one $s\times t\times1$ prism. Its tubes lie in a relative cap of radius $O(t/\rho)$ since $t\gtrsim\delta$. Broadness bounds the retained count by $O(\delta^{-\eta}(t/\rho)^{\boldsymbol\beta})$ times the input count. Integrate and use (i) to get $t/\rho\gtrapprox_\delta\delta^{(\eps_1+\eta)/\boldsymbol\beta}$.

[NEW af47d230826dabf44]
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta\delta^{\eps/200}(\rho/t)^2\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}\le\delta^{\eps/400},
\end{equation}
since $\eta\le\eps_1/2$ and $\eps_1=\eps\boldsymbol\beta/1600$. At bounded-below $\delta$ one shading gives (A) for smaller $\kappa$ by the unit-ball count.

[b0385]
\medskip

[b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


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

[NEW a267020f382b00f6b]
Use $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\min(\zeta/2,1))$ and initialize by (C) of Lemma \ref{existsTwoScaleGrainsLem}. Run Lemmas \ref{replaceGrainsWLongerEnsureLargeC}, \ref{squareGrainsGetLonger}, \ref{WiderGrainsSmallCKT} in order, restarting at any (C). For $s=\min(\boldsymbol\zeta,\omega/100)$ the potential $\rho c^{2/s}\in[\delta^{1+2/s},1]$ gains $\delta^{-1}$ on length restarts and $\delta^{-\boldsymbol\zeta/1000}$ on width restarts. Thus there are boundedly many moves. Choose tolerances backwards for the next hypotheses and volume gains, with sum below $\zeta/2$ and slack for slab factoring. Any (A) supplies the gain. Three consecutive (B)'s give $(\tubes',Y')_\delta,\tubes_\rho,(\mathcal G,Y)_{a\times b\times c}$, with the input dimensions and the length bound by the population slack. Bounded-below scales follow from packing.

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.

[b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


## Obligations

### O-proof:new:locally-thinned-factorization

Is the proof of the new unit `new:locally-thinned-factorization` (operation above) a complete and correct proof of its statement?

### O-proof:new:local-translation-averaging

Is the proof of the new unit `new:local-translation-averaging` (operation above) a complete and correct proof of its statement?

### O-patch:squareGrainsGetLonger

Is the proof of `squareGrainsGetLonger` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:initial-grain-data

Is the proof of the new unit `new:initial-grain-data` (operation above) a complete and correct proof of its statement?

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:complete-scale-closure

Is the proof of the new unit `new:complete-scale-closure` (operation above) a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:cDAndcEAreTrue@b0040

The kept passage below (block b0040 of `frame:1.3`) refers to `cDAndcEAreTrue`. That label was defined by text this entry removes and is now defined by the new block a3ce9e3226014d185 of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

Old text of `cDAndcEAreTrue`:

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

New text of `cDAndcEAreTrue`:

[NEW a3ce9e3226014d185]
\label{cDAndcEAreTrue}
For every $0\leq\sigma\leq 2/3$, the assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold.

Kept passage:

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows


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


### O-ref:findingBroadScale@b0367

The kept passage below (block b0367 of `frame:7.2`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block ae62873997382444d of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ae62873997382444d]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$ or $\boldsymbol\omega\geq8$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Kept passage:

[b0367]
Given a pair $(\tubes,Y)_\delta$, Lemma \ref{findingBroadScale} allows us to find a set $\tubes_\rho$ for which the pairs $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ are broad. The next result says that under suitable hypotheses, $\tubes_\rho$ will factor $\tubes$ with respect to the Frostman Slab Wolff axioms. The precise statement is as follows.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block af47d230826dabf44 of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}

New text of `boundSvsT`:

[NEW af47d230826dabf44]
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta\delta^{\eps/200}(\rho/t)^2\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}\le\delta^{\eps/400},
\end{equation}
since $\eta\le\eps_1/2$ and $\eps_1=\eps\boldsymbol\beta/1600$. At bounded-below $\delta$ one shading gives (A) for smaller $\kappa$ by the unit-ball count.

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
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


### O-ref:findingBroadScale@b0397

The kept passage below (block b0397 of `frame:7.3`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block ae62873997382444d of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingBroadScale`: printed under the first obligation for this label.)

Kept passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-ref:existsTwoScaleGrainsLem@b0399

The kept passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block ae62873997382444d of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ae62873997382444d]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$ or $\boldsymbol\omega\geq8$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Kept passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-ref:existsTwoScaleGrainsLem@b0400

The kept passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block ae62873997382444d of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-ref:existsTwoScaleGrainsLem@b0402

The kept passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block ae62873997382444d of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


### O-ref:lotsOfMassInsidePDag@b0458

The kept passage below (block b0458 of `squareGrainsGetLonger`) refers to `lotsOfMassInsidePDag`. That label was defined by text this entry removes and is now defined by the new block aaf9a4ffc6fd8f51c of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

Old text of `lotsOfMassInsidePDag`:

[REMOVED b0454]
We claim that by pigeonholing, we can select a prism $P^\dag\supset P$ (the larger prism on the right side of Figure \ref{longThinSlabFig}) of dimensions $2a\times 2\rho\tilde c\times\tilde c$ so that
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}}|P^\dag  \cap Y'(T)| \gtrsim \delta^{2\eta} \sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}} |P^{\dag}\cap T|  \gtrsim \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|,
\end{equation}
where ``$T\ \textrm{long end}\ P^\dag$'' means that $T$ exits $P^\dag$ through its long ends.

New text of `lotsOfMassInsidePDag`:

[NEW aaf9a4ffc6fd8f51c]
Choose a class by count. Its box $P^\dagger$ of dimensions comparable to $a,\rho H,H$ contains every selected trimmed piece and has true exits, by the offset bounds. By \eqref{muFineIsBig} after both bin losses,
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{T\in\mathcal H}|Y'(T)\cap P^\dagger|\gtrsim\delta^\eta H\delta^2\#\mathcal H\gtrsim\delta^{-\boldsymbol\omega/4}|P^\dagger|.
\end{equation}
Here $\mathcal H$ denotes the chosen class. Apply Corollary \ref{coveringTubesBroadCor} to these shades, giving $\mathcal H'\subset\mathcal H$, $Y_{P^\dagger}$ and partition $\tubes^{\mathcal H}_{\tilde\rho}$.

Kept passage:

[b0458]
Note that \eqref{lotsOfMassInsidePDag} remains true if the shading $P^\dag\cap Y'(T)$ on the LHS of \eqref{lotsOfMassInsidePDag}  is replaced by $Y_{P^{\dag}}(T)$, provided the RHS is weakened by an additional $\approx_\delta 1$ factor, i.e. we have
\begin{equation}\label{YPDagHasEnoughMass}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)| \gtrapprox_\delta \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|.
\end{equation}


### O-ref:mostMassPreservedInTildeHPrime@b0460

The kept passage below (block b0460 of `squareGrainsGetLonger`) refers to `mostMassPreservedInTildeHPrime`. That label was defined by text this entry removes and is now defined by the new block aa9f5980ebf0c5482 of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

Old text of `mostMassPreservedInTildeHPrime`:

[REMOVED b0457]
Note that $Y_{P^{\dag}}(T)\subset P^\dag\cap Y'(T),$
and the latter set is contained in a tube segment of dimensions comparable to $\delta\times\delta\times \tilde c$. In particular, $Y_{P^{\dag}}(T)$ is \emph{not} a $\delta^{O(\eta)}$ dense shading of $T$. However, Corollary \ref{coveringTubesBroadCor} guarantees that the shadings are ``relatively'' dense inside $T\cap P^\dag$, thus
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)|\gtrapprox_\delta \delta^{2\eta}\tilde c\delta^2(\#\mathcal{H}').
\end{equation}

New text of `mostMassPreservedInTildeHPrime`:

[NEW aa9f5980ebf0c5482]
Subpower retention gives
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^\eta H\delta^2\#\mathcal H'.
\end{equation}
Peel tubes below $pH\delta^2$ for $p=\delta^{2\eta}$ and points below half their original parent list size. Point losses charge once to preceding tube deletions costing at most $pH\delta^2\#\mathcal H'$. The aggregate and broadness persist, with each surviving hair above the required floor.

Kept passage:

[b0460]
By \eqref{mostMassPreservedInTildeHPrime} and pigeonholing, we can select $T_1\in\mathcal{H}'$ with $|Y_{P^\dag}(T_1)|\gtrapprox_\delta  \delta^{2\eta}\tilde c\delta^2$. Let $ T_{\tilde\rho}\in\tubes_{\tilde\rho}^{\mathcal{H}}$ be the (unique) $\tilde\rho$ tube with $T_1\in\mathcal{H}'[T_{\tilde\rho}]$. For each $x\in Y_{P^\dag}(T_1)$, the directions of the tubes in $\mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap centered at $\dir(T_{\tilde\rho})$. In particular, the intersection of each of these tubes with $P^\dag$ is contained in $P^\dag\cap N_{\tilde\rho\tilde c}(T_1)$; the latter set is contained in a $2a\times \tilde\rho\tilde c\times\tilde c$ prism; call this prism $\tilde P$---this is the green prism in Figure \ref{longThinSlabFig}. Note that since each $T\in\mathcal{H}'$ exits $P^\dag$ through its long ends, each of the tubes $T\in \mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ described above exit $\tilde P$ through its long ends.


### O-ref:nuGeqDeltaEps2@b0500

The kept passage below (block b0500 of `squareGrainsGetLonger`) refers to `nuGeqDeltaEps2`. That label was defined by text this entry removes and is now defined by the new block a033f1b30077505e1 of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

Old text of `nuGeqDeltaEps2`:

[REMOVED b0497]
First, we will consider the case where
\begin{equation}\label{nuGeqDeltaEps2}
\nu \geq \delta^{-\eps_2}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{squareGrainsGetLonger} is true for a suitably chosen value of $\alpha$.  Observe that the prisms in $((\tilde{\mathcal{P}}')_{T_{\tilde \rho}})_{Y'}(x)$ are essentially distinct, and they all satisfy $\angle(\dir(T_{\tilde \rho}),\dir(\tilde P))\leq 2\tilde \rho$. Furthermore, they all (by definition) pass through the common point $x$. Thus for each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_ {\tilde \rho}}}Y''(\tilde P)$, there must exist a pair of prisms $\tilde P,\tilde P'$ from this set with
\[
\angle\big(\Pi(\tilde P^{T_{\tilde \rho}}),\ \Pi\big((\tilde P')^{T_{\tilde \rho}}\big)\big)\gtrsim \nu^{1/2}   (\tilde a/(\tilde \rho \tilde c)).
\]
(For comparison, $\Pi(\tilde P^{T_{\tilde \rho}})$ and $\Pi\big((\tilde P')^{T_{\tilde \rho}}\big)$ are defined up to uncertainty $\tilde a/ ( \tilde \rho \tilde c )$ ).

New text of `nuGeqDeltaEps2`:

[NEW a033f1b30077505e1]
Suppose \begin{equation}\label{nuGeqDeltaEps2}\nu\geq\delta^{-e}.\end{equation}
Use $e=\eps_2$ here; Width uses $\eps_4$ and its initial $E$. In parent coordinates the grains have sides $\tilde a/\tilde\rho,\tilde c,\tilde c$ up to constants. Normal cells of radius $\tilde a/(\tilde\rho\tilde c)$ have $O(1)$ active grains at a point by packing. Hence every reference at the point has a regular partner with angle $\gtrsim\nu^{1/2}\tilde a/(\tilde\rho\tilde c)$. Choose a reference with $Y''$ density $\gtrapprox_\delta\delta^w$ by retained volume, with $w$ above the density losses. Lemma \ref{OnePrismWithTangentPlanes} gives $\gtrapprox_\delta\delta^{4w}$ density in the thickened grain. Its inverse convex image has inradius $\gtrsim\nu^{1/2}\tilde a$ by the least stretch $\tilde\rho$. All shades lie in $E$, contrary to its inradius bound since $\tilde a\ge\delta$ and $t+4w<e(\boldsymbol\omega+\boldsymbol\sigma)/3$.

Kept passage:

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


### O-ref:factorizationProp@b0635

The kept passage below (block b0635 of `frame:10`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block ae80a43254b281fbb of `new:locally-thinned-factorization`. Does the passage still hold, read with the new text in place of the old?

Old text of `factorizationProp`:

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

New text of `factorizationProp`:

[NEW ae80a43254b281fbb]
\label{factorizationProp}
For every $\eps>0$ there are $\eta,K>0$ such that the following holds. Suppose that a nonempty collection $\tubes$ of $\delta$ tubes satisfies the Katz--Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$, and let $\tubes_*\subset\tubes$ have size at least $\frac12\delta^\eta\#\tubes$. There are at most $K\delta^{-\eps}/((\#\tubes)|T|)$ translations and a nonempty collection of $\delta/10$ tubes in the unit ball satisfying the Frostman Convex Wolff axioms at every scale with error $K\delta^{-\eps}$. Each output tube contains the image under the homothety of ratio $1/10$ about the origin of one of the translated tubes from $\tubes_*$.

Kept passage:

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.


### O-ref:factorizationProp@b0637

The kept passage below (block b0637 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block ae80a43254b281fbb of `new:locally-thinned-factorization`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0637]
We begin with a single-scale version of Proposition \ref{factorizationProp}. We first need the following definition.


### O-ref:favorableCKTBd@b0641

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block af4ab3761e4203c7b of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

Old text of `favorableCKTBd`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `favorableCKTBd`:

[NEW af4ab3761e4203c7b]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

Kept passage:

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0659

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block af4ab3761e4203c7b of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingGoodRotationManyFamilies`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `findingGoodRotationManyFamilies`:

[NEW af4ab3761e4203c7b]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

Kept passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-ref:findingGoodRotationManyFamilies@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block af4ab3761e4203c7b of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingGoodRotationManyFamilies`: printed under the first obligation for this label.)

Kept passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-ref:factorizationProp@b0662

The kept passage below (block b0662 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block ae80a43254b281fbb of `new:locally-thinned-factorization`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.


## Text the new blocks refer to

`KTWSubMultiplicativeTubes` is defined in block b0133 of `KTWSubMultiplicativeTubes` (Lemma 4.12), statement:

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

`OnePrismWithTangentPlanes` is defined in block a468fd054756c1ae8 of `new:weighted-transverse-prisms` (Lemma N2.3), statement:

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

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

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

`coveringTubesBroadCor` is defined in block b0347 of `coveringTubesBroadCor` (Corollary 7.10), statement:

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`equivDE` is defined in block b0030 of `equivDE` (Proposition 1.6), statement:

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

`grainsDecompFromBroadCor` is defined in block b0395 of `grainsDecompFromBroadCor` (Corollary 7.17), statement:

[b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

`improvingProp` is defined in block b0032 of `improvingProp` (Proposition 1.7), statement:

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`replaceGrainsWLongerEnsureLargeC` is defined in block b0433 of `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1), statement:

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

`unsaturatedGrainMask` is defined in block aa415c029c42194c5 of `new:occupied-ball-cutoff` (Lemma N2.5), statement:

[aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.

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

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`inflateTubesToSlabsLem`, block b0247 of `inflateTubesToSlabsLem` (Lemma 5.17):

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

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
