# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Axial margins
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 2c086992dc375e3c02900aa2cbb7aa196f7ea7206170c1a58dbbe2a79e897a43 (depth 2), 3738 lines, 70 pages
- resulting state: 9b77c2a08511f94c5c02f1c03c375c4a748b4ecc44cf62966fff150f370c8223 (depth 3), 3357 lines, 63 pages
- cut: 381 lines (an entry must cut at least 54, one page)
- obligations: 23

## Operations

### Operation 1: patch `squareGrainsGetLonger` (Lemma 8.2)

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


### Operation 2: patch `squareGrainsGetLonger` (Lemma 8.2)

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


### Operation 3: patch `squareGrainsGetLonger` (Lemma 8.2)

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


### Operation 4: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Affine frame net

Removed by this operation (4 blocks):

[REMOVED b0470]
First, the prisms in $\tilde{\mathcal P}_1$ might not be essentially distinct. This is not a minor failure fixable by a $\sim 1$ refinement, but instead a dramatic failure --- it is possible that a very large number of prisms from $\tilde{\mathcal P}_1$ are all pairwise comparable, or even identical. We can fix this problem by merging comparable $2 a \times\tilde\rho\tilde c\times\tilde c$ prisms in $\tilde{\mathcal P}_1$ into a single $4 a\times \tilde\rho(2\tilde c)\times(2\tilde c)$ prism. We will refer to this new, post-merger set of prisms as $\tilde{\mathcal{P}}_2$. Our shading $Y_2(\tilde P)$ on our newly constructed prisms is given by the union of the shadings of the corresponding prisms from $\tilde{\mathcal P}_1$, and the set $\tubes_{\tilde P}\subset\tubes_2$ is the union of the sets $\{\tubes_{\tilde P_1}\}$ from the corresponding prisms from $\tilde{\mathcal P}_1$.

[REMOVED b0471]
Item (a) from the start of Step 5 might no longer hold for our newly constructed prisms $\tilde{\mathcal{P}}_2$, but this is a minor failure --- we can restore it by replacing each $4 a \times2\tilde\rho(2\tilde c)\times(2\tilde c)$ prism by the prism of dimensions $100  a\times 100\tilde\rho\tilde c\times 2\tilde c$ with the same center and axes (see Figure \ref{comparablePrismsBadExitFig}). Annoyingly, this might destroy the property that the prisms are essentially distinct, but this time, this is only a minor failure --- essential distinctness can be restored by a $\sim 1$ refinement of the prisms (this refinement induces a $\sim 1$ refinement of the shading $Y_2$ on $\tubes_2$). Denote the new set of prisms created through this process by $\tilde{\mathcal{P}}_3$. Abusing notation slightly, we will redefine the quantities $\tilde c,$ and $\tilde\rho$ and let $\tilde a=100a$ (increasing each by a $\sim 1$ multiplicative factor) so that the prisms in $\tilde{\mathcal{P}}_3$ still have dimensions $\tilde a\times\tilde \rho\tilde c\times\tilde c$.

[REMOVED b0472]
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

[REMOVED b0473]
Note that Item (b) above continues to hold for our newly constructed prisms and their associated shading. Crucially, Item (c) also continues to hold; this follows from Lemma \ref{broadnessUnion} (a union of sets of broad vectors is broad).  More specifically, the sets of broad vectors through each point are disjoint because in Step 4, for each $T\in \tubes_{\tilde{P}}$, we have replaced the shading $Y'(T)$ with $Y'(T)\setminus Y_{\tilde{P}}(T)$, so through each point $x$, there is  at most one  $\tilde{P}$ such that $x\in Y_{\tilde{P}}(T)$.  Since the sets are disjoint, their union is a set instead of multi-set, so Lemma~\ref{broadnessUnion} implies that the union (as a set)  of sets of broad vectors is broad.


### Operation 5: patch `squareGrainsGetLonger` (Lemma 8.2)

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


### Operation 6: patch `squareGrainsGetLonger` (Lemma 8.2)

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


### Operation 7: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Graininit

Removed by this operation (2 blocks):

[REMOVED b0424]
\begin{proof}[Proof of Proposition~\ref{grainsDecomposition}]
We proceed as follows. Let $\eta_0<\eta_1<\ldots<\eta_N$ be a sequence of numbers that we will determine below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta_0}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta_0}$ and $\FS(\tubes)\leq\delta^{-\eta_0}$. If $\eta_0$ is sufficiently small depending on $\eta_1$, then we can apply the iteration base case, Lemma \ref{existsTwoScaleGrainsLem}, with $\eta_1$ in place of $\eps$. If Conclusion (A) of Lemma \ref{existsTwoScaleGrainsLem} holds, then Conclusion (A) of Proposition \ref{grainsDecomposition} holds, and we are done.

[REMOVED b0425]
Suppose instead that Conclusion (B) of Lemma \ref{existsTwoScaleGrainsLem} holds. The output of Conclusion (B) is precisely the set of objects required for the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses}, with $\eta_1$ in place of $\eta$.


### Operation 8: patch `squareGrainsGetLonger` (Lemma 8.2)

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


### Operation 9: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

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


### Operation 10: add `new:initial-grain-data` (Lemma N3.1)

Submitter's reason (a hint, never evidence): Graininit

New lemma, label `existsTwoScaleGrainsLem`, printed as Lemma N3.1.

[NEW a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

[NEW ad21a3e72174a1f04]
For $\boldsymbol\omega\geq8$, packing gives $\#\tubes\lesssim\delta^{-4}$ and the volume bound. Otherwise Corollary \ref{coveringTubesBroadCor} gives $\lessapprox_\delta\rho^{-\boldsymbol\beta}$ active parents per point. In one parent their tubes through a point pack in $O((\rho/\delta)^2)$ directional cells with bounded repetition. For $\rho<\delta^{1-\boldsymbol\omega/100}$ integrate this multiplicity bound, using $\boldsymbol\beta\leq\boldsymbol\omega/100$ and subpower mass retention.

[NEW af67cbb15dd587f0f]
The slab test on one tube gives $(\#\tubes)\delta\gtrsim\delta^\eta$, so the volume alternative just proved gives (A) for small $\alpha,\eta$. Otherwise failure of (A) gives volume at most $O(\kappa)\delta^{\boldsymbol\omega-\alpha-\boldsymbol\sigma\eta}(\#\tubes)|T|$. Broad extraction retains $\gtrapprox_\delta\delta^\eta$ of the population by mass. Apply Corollary \ref{grainsDecompFromBroadCor} with tolerance $\eps'<\min(\eps/3,\boldsymbol\omega/4)$, taking $\eta$ smaller than its density and broadness tolerance. Its output is (C): convex constants decrease and the slab constant costs at most the inverse population fraction. At bounded-below scales one average shading and packing give (A).


### Operation 11: add `new:weighted-slab-selection` (Lemma N3.2)

Submitter's reason (a hint, never evidence): Weighted strips

New lemma, label `findingSlabsLem`, printed as Lemma N3.2.

[NEW a789b8d5511e53756]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body keeps density at least $\lambda/2$. Group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of each group's body volume contributed by bodies contained in any width-$u$ strip is $O_n(u/s_i)$.

[NEW a57892aeda0f66277]
At each step choose $S_i$ with $q_i=s_i^{-1}\sum_{U\subset S_i}|U|$ at least half the current maximum. Assign the contained bodies, clip the remaining shadings outside $S_i$, and discard any below half the original density threshold. For a body with overlap fraction at least $t$ with $S_i$, Lemma \ref{ellipsoidLem} puts it in $N_{C_ns_i/t}(H_i)$. The total volume of such bodies is $O_n(q_i s_i/t)$ by maximality, also for widths exceeding one by the centered unit-width test. Integrate its minimum with the total volume over $0<t\leq1$. Since $q_i s_i\geq v$, the clipped shading volume at this step is $O_n(Lq_i s_i)$. Charging removed bodies yields total assigned volume $\gtrsim_n\lambda L^{-1}\sum_U|U|$. The assigned shading unions are already disjoint.

[NEW ac3151c6ff62587cd]
Keep one dyadic range of $q_i$ by assigned volume, retaining volume $M\gtrsim_n\lambda L^{-2}\sum_U|U|$. There are $O_n(L)$ ranges, since $q_i\geq v$ and $s_i\gtrsim_n v$. All these assignments were present at the first selected step. Its maximal strip test bounds the total selected volume contained in any $S_i$ by $4q_i s_i$. Thus $\sum_U d_U|U|\leq4M$, where $d_U$ counts selected slabs containing $U$. Sample slabs independently with probability $p=1/8$. Retain a body when only its assigned slab is sampled among those containing it. The union bound gives expected retained volume at least $pM/2$. Subtract one quarter of the expected assigned volume in sampled slabs and fix a realization achieving that difference. Discard sampled groups below one quarter retention. At least $pM/4$ survives, with an actual partition and the prescribed density.

[NEW ae85db7a5fa3c2c46]
The first selected maximality test counts $O_n(q_i u)$ in every width-$u$ strip, while each surviving group has volume $\gtrsim q_i s_i$.


### Operation 12: add `new:nested-slab-factors` (Proposition N3.3)

Submitter's reason (a hint, never evidence): Selector

New proposition, label `slabWolffFactoring`, printed as Proposition N3.3.

[NEW a9d5536499f67bf34]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$. If $\#\mathcal U\le\delta^{-O(1)}$, omit the logarithmic loss.

[NEW a8b44d310c14cb4ad]
Start at the unit ball. In each node $W$ apply Lemma \ref{findingSlabsLem} in its John coordinates at density $2^{-j}\delta^\eta$ at depth $j$, with volume floor $c\delta^3$. Use children $W\cap\phi_W^{-1}S$ for its partitioning slabs of widths $s$. First differing splits give literal partition and disjoint shading. Stop a child when $s\ge c_1\delta^{\eps/2}$. Otherwise $|W\cap\phi_W^{-1}S|\lesssim s|W|\le\delta^{\eps/2}|W|$ for small $c_1$. Every node contains an input body, so depth is $O(1+1/\eps)$. The lemma's retention and successive density halves give the required mass for small $\eta$ and $\delta$.

[NEW a7f3d5334ed5838f9]
For a terminal child, the inverse John map into the parent has bounded norm. A positive slab test in child coordinates contains a segment of length $\gtrsim d_0$, with midpoint a fixed distance inside the unit ball. Its capped strip width is comparable to its volume, and the inverse test is contained in a strip of comparable width. The relative strip estimate gives $\FS\lesssim_{d_0}1/s\le\delta^{-\eps}$ for small $\delta$. For polynomial populations use loss $\eps/2$ and absorb the logarithm.

[NEW a525f1348f0ed0739]
At bounded-below $\delta$ there are only boundedly many bodies: compactness in Hausdorff distance at uniform inradius implies nearby bodies overlap more than half. Use one body of largest shade as its own factor. Its John image contains the central radius-$1/3$ ball, and every slab containing that ball in the unit ball has volume greater than one. Bounded inverse John maps give $d_0\gtrsim1$ for tubes and preserve essential distinctness.


### Operation 13: patch `squareGrainsGetLonger` (Lemma 8.2)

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


### Operation 14: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Slabs

Removed by this operation (15 blocks):

[REMOVED b0202]
\medskip
\noindent{\bf Step 2.} As noted above, each set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$ tube. Let $\tubes_W$ be a maximal, essentially distinct subset of $\{N_{\tilde b}(P^W)\colon P^W\in\mathcal{P}_1^W\}$. For each $T\in\tubes_W$, define the shading
\[
Y(T) = T\cap \bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W).
\]
Then \eqref{densityOfTildeBNbhd} says that $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim  a^{\eta_1}$ dense. After pigeonholing and refining  $\mathcal{W}$ and $\tubes_W$ (which induces a refinement on $\mathcal{P}_1^W$), we can ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same (up to a factor of 2) for each $T\in\tubes_W, W\in \mathcal{W}$. Abusing notation, we continue to refer to these refined sets as $\mathcal{W}, \tubes_W$ and $\mathcal{P}_1^W$.

[REMOVED b0203]
At this point, $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, and we still have $\FS(\mathcal{P}_1^W)\lessapprox_a a^{-2\eta_1}.$ Since $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, by Remark  \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (i.e.~Frostman Wolff constants are inherited upwards), we have that $\tilde\ell := \max_{W\in\mathcal{W}}\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Finally, define $\tilde m := \max_{W\in\mathcal{W}} \CKT(\tubes_W)$.

[REMOVED b0204]
\medskip
\noindent{\bf Step 3.} At this point, we have covered our set of prisms $\mathcal{P}_1$ by a collection of convex sets $\mathcal{W}$. For each rescaled set $\mathcal{P}_1^W$, we have located a collection of tubes $\tubes_W$, whose shadings are almost full. The relation between the volumes of these objects is as follows:
\begin{equation}\label{relationVolumePWT}
\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big| \sim |W|\Big|\bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W)\Big| \geq |W|\Big|\bigcup_{T\in\tubes_W}Y(T)\Big|.
\end{equation}

[REMOVED b0205]
Our next task is to estimate the volume of $\bigcup_{\tubes_W}Y(T)$. First we consider the case where $\tilde b \leq a^{\eps/5}$. In this case, $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim {\tilde b}^{5\eta_1/\eps}$ dense, and $\FS(\tubes_W)\lessapprox_a {\tilde b}^{-10\eta_1/\eps}$. If $\eta_1$ is selected sufficiently small depending on $\eta_0$ and $\eps$ (for example, $\eta_1 = \eps\eta_0/20$ will suffice), then we can apply the estimate $\TcE(\sigma,\omega)$ with $\eps/2$ in place of $\eps$ to conclude that
\begin{equation}\label{volumeBdUnionTildeP}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \gtrsim  \tilde b^{\omega+\eps/2}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2}\tilde \ell (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}\\
& \gtrapprox_a a^{\eps/2+2\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2} (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}
On the other hand, if $\tilde b  \geq a^{\eps/5}$, then the estimate \eqref{volumeBdUnionTildeP} follows from the fact that for every $T\in\tubes_W$ we have
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \geq |Y(T)| \gtrsim a^{\eta_1}{\tilde b}^2\geq a^{\eps/2},
\end{split}
\end{equation}
which is stronger than \eqref{volumeBdUnionTildeP}.

[REMOVED b0206]
\medskip

[REMOVED b0207]
\noindent{\bf Step 4.}
We have estimated the volume of $\bigcup_{\tubes_W}Y(T)$ for each $W\in\mathcal{W}$. Our next task is to combine these estimates in order to estimate the volume of $\bigcup_{P\in\mathcal{P}}Y(P)$.

[REMOVED b0208]
We know that each prism $W\in\mathcal{W}$ has the same dimensions up to a factor of 2; call these dimensions $s\times t\times 1$. Then for each $W\in\mathcal{W}$ and each $T\in \tubes_W$, we have that $\phi_W^{-1}(T)$ is comparable to a rectangular prism of dimensions $s\tilde b\times t\tilde b\times 1$.

[REMOVED b0209]
Let $\hat{\mathcal{P}}_W=\{ \phi_W^{-1}(T)\colon T\in\tubes_W\}$, i.e.~$\hat{\mathcal{P}}_W$ is a set of $s\tilde b\times t\tilde b\times 1$ prisms contained in $W$; $|T|\sim|\hat P|/|W|$; and $\#\hat{\mathcal{P}}_W=\#\tubes_W$. For each $W\in\mathcal{W}$ and each $\hat P =  \phi_W^{-1}(T) \in \hat{\mathcal{P}}_W$, define the natural shading $\hat Y(\hat P) = \phi_W^{-1}(Y(T))$.

[REMOVED b0210]
\eqref{disjointnessOfP1} allows us to combine the (rescaled) volume estimates \eqref{relationVolumePWT} and \eqref{volumeBdUnionTildeP} from each $W\in\mathcal{W}$. Defining $\hat{\mathcal{P}}=\bigsqcup \hat{\mathcal{P}}_W$, we have
\begin{equation}\label{volumeEstimateY2T}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a |W| \sum_{W\in\mathcal{W}}\Big[a^{\eps/2+\eta_1\sigma}b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}}_W)\frac{|\hat P|}{|W|}\Big(\tilde m^{-3/2} (\#\hat{\mathcal{P}}_W)\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\Big].\\
& \approx_a a^{\eps/2+\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}})|\hat P|\Big(\tilde m^{-3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}

[REMOVED b0211]
\medskip

[REMOVED b0212]
\noindent{\bf Step 5.} To understand the RHS of \eqref{volumeEstimateY2T} we must estimate $\tilde m$. Recall that in Step 2, we have pigeonholed to ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same for each $T\in\tubes_W,\ W\in\mathcal{W}$. Thus each $\hat P\in\hat{\mathcal{P}}$ satisfies $\#\mathcal{P}_1[\hat P]\approx_a \frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}$. Thus we have
\begin{equation}\label{estimateForTildeM}
\tilde m \lessapprox_a m \frac{|\hat P|}{|P|}\frac{\#\hat{\mathcal{P}}}{\#\mathcal{P}_1}.
\end{equation}
Thus we can estimate the RHS of \eqref{volumeEstimateY2T} as follows.
\begin{equation}\label{secondEstimateBigcupCalP}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a a^{\eps/2+\eta_1\sigma} b^{\omega}m^{-1}(\#\mathcal{P}_1)|P|
\Big( m^{-3/2}\Big(\frac{|P|}{|\hat P|}\frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}\Big)^{3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\\
&
\gtrapprox_a a^{\eps/2+3\eta_1} b^{\omega}m^{-1}(\#\mathcal{P})|P|
\Big( m^{-3/2} (\#\mathcal{P})|P|^{1/2}\Big)^{-\sigma}\\
&\qquad\qquad\qquad\qquad\qquad\cdot \Big[(\#\mathcal{W})|W|^{1/2}\Big]^{\sigma}\Big[\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2}\Big]^{-\sigma}.
\end{split}
\end{equation}
In the above computation, we used the fact that $\#\mathcal{P}_1\gtrapprox_a\delta^{-\eta_1}(\#\mathcal{P}).$

[REMOVED b0213]
\medskip

[REMOVED b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.

[REMOVED b0215]
\medskip

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip


### Operation 15: remove `slabWolffFactoring` (Proposition 4.8)

Submitter's reason (a hint, never evidence): Selector

Removed: the statement below and its 5 proof blocks (50 lines).

[REMOVED b0102]
\begin{prop}\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $\delta^{-\eps}$.

	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.

	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log \#\mathcal{U})^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{prop}


### Operation 16: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Mask

Removed by this operation (1 blocks):

[REMOVED b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### Operation 17: remove `findingBroadScale` (Lemma 7.11)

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


### Operation 18: remove `findingSlabsLem` (Lemma 4.10)

Submitter's reason (a hint, never evidence): Selector

Removed: the statement below and its 6 proof blocks (75 lines).

[REMOVED b0108]
\begin{lem}\label{findingSlabsLem}
Let $\lambda\in(0,1]$, let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\lambda|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U)\subset Y(U),\ U\in\mathcal{U}'$; and a set $\mathcal{S}$ of infinite slabs (i.e.~the $s$-neighbourhood of a hyperplane in $\RR^n$) with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{S}$ is a partitioning cover of $\mathcal{U'}$.

	\item If $S\in\mathcal{S}$ has thickness $s$, then the (rescaled) sets $\mathcal{U}'[S]$ have Frostman Slab Wolff constant $O(s^{-1})$. More concretely, if $\tilde S \subset S$ is a $s\times 2\times\ldots\times 2$ slab that contains the convex sets from $\mathcal{U}'[S]$, then $\FS(\mathcal{U}^{'\tilde S})\lesssim s^{-1}$.

	\item The sets $\bigcup_{U\in\mathcal{U}'[S]}Y'(U)$, $S\in\mathcal{S}$ are pairwise disjoint.

	\item $|Y'(U)|\geq \frac{\lambda}{2}|U|$ for each $U\in\mathcal{U'}$, and
	\begin{equation}\label{enoughMassPreserved}
		\sum_{U\in\mathcal{U}'}|U| \gtrsim \log(\lambda^{-1}\delta^{-1}\#\mathcal{U})^{-1}\lambda \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{lem}


### Operation 19: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Relative slab widths

Removed by this operation (7 blocks):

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

[NEW a6578822b74d72c27]
In the longer-grain extraction set $\tilde c=2\delta^{-\boldsymbol{\omega}/100}c$. Packing gives (A) at bounded-below scales. Let $Y^\prime\subset Y_1$ retain half its incidence mass. Put $h=\min(1,\tilde c)$. On each tube discard longitudinal pieces of length at most $h/10$ having mass below $\delta^\eta h\delta^2$. A partition with $O(1/h)$ pieces per tube loses $O(\delta^\eta(\#\tubes)|T|)$ mass. Call these incidences regular. The original within-parent count $\mu_0$ of Definition \ref{twoScaleGrainsDecomp}(iii) and grain density give $\sum_P|P|\lesssim\delta^{-\eta}\mu_0^{-1}\sum_T|Y(T)|$. Each incidence belongs to one grain in its parent, so some $P$ gets regular mass $\gtrapprox_\delta\delta^\eta\mu_0|P|$. Each tube contributes $O(c\delta^2)$, so there are $\gtrapprox_\delta\delta^\eta\mu_{\operatorname{fine}}ab/\delta^2$ such tubes, using $\mu_{\operatorname{fine}}\lesssim\mu_0$. These $\mathcal H$ tubes exit $P$ by Definition \ref{twoScaleGrainsDecomp} and occupy a slab of width $O(a/c)$ by their normal slopes. The slab and unit-ball tests give $\#\mathcal H\lesssim\delta^{-\eta}(a/c)\#\tubes\lesssim\delta^{-2\eta}a/(c\delta^2)$. Thus $\rho c^2\lessapprox_\delta\delta^{-3\eta}\mu_{\operatorname{fine}}^{-1}$. By \eqref{muFineIsBig} and $\rho>\delta^{\boldsymbol\omega/100}$ we have $c\leq\delta^{\boldsymbol\omega/3}$ for small $\eta,\delta$, hence $h=\tilde c$. Each $T\in\mathcal H$ has a rich piece of length $H/10$ meeting $P$, with $H=\tilde c$ and mass $\ge\delta^\eta H\delta^2$.

[NEW ae80299bc0dc4701d]
Bin normal slopes at mesh $a/H$, using $O(H/c)$ bins. Tilt the long axis by the bin center in the normal plane. Longitudinal speeds remain bounded below, and from crossings of $P$ the normal and middle offsets over $O(H)$ are $O(a),O(\rho H)$. Trim rich pieces within $10s$ of true projected endpoints, where $s=\delta^{2\eta}H\gg\delta$. This costs $O(s\delta^2)$ per tube. Each piece spans at most $H/10$. Choose a length-$H$ window containing it, with both faces at least $s$ from the true ends and start on mesh $s$. The $O(H)$ range gives $O(\delta^{-2\eta})$ choices.

[NEW aaf9a4ffc6fd8f51c]
Choose a class by count. Its box $P^\dagger$ of dimensions comparable to $a,\rho H,H$ contains every selected trimmed piece and has true exits, by the offset bounds. By \eqref{muFineIsBig} after both bin losses,
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{T\in\mathcal H}|Y'(T)\cap P^\dagger|\gtrsim\delta^\eta H\delta^2\#\mathcal H\gtrsim\delta^{-\boldsymbol\omega/4}|P^\dagger|.
\end{equation}
Here $\mathcal H$ denotes the chosen class. Apply Corollary \ref{coveringTubesBroadCor} to these shades, giving $\mathcal H'\subset\mathcal H$, $Y_{P^\dagger}$ and partition $\tubes^{\mathcal H}_{\tilde\rho}$.

[NEW ab9f906bcef8fd5b0]
Subpower retention gives
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^\eta H\delta^2\#\mathcal H'.
\end{equation}
With $p=\delta^{2\eta}$, peel labels below $pH\delta^2$ and points below half their original parent count until neither applies. Each deleted label costs at most $pH\delta^2$. At each deleted point charge its remaining list to labels already removed there. The loss is at most $2pH\delta^2\#\mathcal H'$, preserving mass and broadness, and all surviving labels meet the floor.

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

[NEW a545017f2c437419a]
Inset the two long-end planes of each extracted box by $\lambda H$, where $\lambda=\delta^{8(\eta+\eps_1)}$. Restrict all its labels to the same inset box, keeping complete point lists. Each label loses $O(\lambda H\delta^2)$, negligible compared with $pH\delta^2$, while the grain union loses at most $O(\lambda)$ times the old box volume. The density and cap inequalities persist. Choose $8(\eta+\eps_1)<\boldsymbol\omega/100$. True exits imply endpoint clearance $\gtrsim\lambda H$ (in particular $\lambda H\gg\delta$). Merge at common length $H_*=(1-2\lambda)H\geq \delta^{-\boldsymbol\omega/100}c$.

[NEW a802867d8d83adba7]
Iterate the preceding extraction on the remaining $Y^\prime$, initially $Y_1$. Use the actual inset labels just constructed. For each such label delete from $Y^\prime(T)$ every point whose axial projection is within $A\tilde c$ of the extracted prism's projection. Here $A$ is a sufficiently large fixed constant for the merger below. The charge is $O_A(\tilde c\delta^2)$ per label, and its actual extracted incidence is $\gtrsim p\tilde c\delta^2$. Thus the procedure reaches half the original incidence after finitely many steps, and the actual retained label mass is at least a fixed multiple of $p$ times the charged mass.

[NEW aa5dafbfc70bb3579]
Keep the common inset length $H_*$ and select a dyadic angular class by extracted incidence. Denote the resulting boxes by $\tilde{\mathcal P}_1$ and their shaded unions by $Y_1(\tilde P)$. Let $Y_2(T)$ be the union of its labelled shades and keep $\tubes_2=\tubes_1$. The actual incidence is $\gtrapprox_\delta p$ of the original. The labels retain (a) the actual exits, (b) the grain density and (c) the cap inequality from the extraction.

[NEW a82b47c4ed00bc79c]
Use a maximal $q$-separated set of input box frames, $q=\lambda^2$, in affine cube coordinates. Separation means their transition differs from the identity by more than $q$ in matrix or translation, with both directions tested. Assign each box to a nearby frame. Enlarge each representative to common widths that are large fixed multiples of the short and middle widths, and to length $(1+Cq)H_*$. This contains every assigned box. Its long faces meet every assigned axis within $O(qH_*)$ of the old crossing. By the slope bounds the new widths contain those crossings with transverse margin $C_1\delta$, and the inset clearance exceeds these extensions. Thus all assigned exits and shades survive.

[NEW a3065825279c82998]
By Lemma \ref{ellipsoidLem} in coordinate strips, half-overlapping frames and their inverses lie in a bounded chart. Packing the twelve coefficients at mesh $cq$ gives $O(q^{-12})$ conflicts. Color and retain one color by actual incidence. The essentially distinct outputs form $\tilde{\mathcal P}_3$. Write the thin side and length as $\tilde a,\tilde c$. The middle-to-long ratio capped at one is $\tilde\rho$, comparable to the selected angle. Unite assigned label lists and restrict $Y_2$ accordingly.

[NEW a99ea858fc85d70fe]
For a fixed tube, a point of any later extracted label lies outside the $A\tilde c$ enlargement removed at an earlier one. Each extracted box and its merged box project to intervals of diameter $O(\tilde c)$, and the latter contains the former. Hence the final projections of its labelled boxes are disjoint. In particular $Y_2(T)$ restricted to an assigned box is exactly its labelled shade there. The merged grain shade is dense by its contained original grain. The assigned axes differ by $O(\tilde\rho)$, so the cap inequalities add. Parallel tubes through a point have bounded multiplicity by phase packing, which gives the same bound for the resulting direction set up to a constant. Denote the merged grain shadings by $Y_3$.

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

[NEW afcc8f240a3fc0b14]
Through a retained point, the old angle cell at scale $\tau_i$ fixes the transverse position up to $O(\tau_i)$, and unit centers have bounded axial packing. All contributing directions are within $O(\tilde\rho)$ of that of $R$, so at most $O((\tilde\rho/\tau_i)^2)$ parents contribute. Hence $\mu\lesssim\delta^{-2\eps_1}\mu_i$. The fine retention, including the axial charge and the merger class selection, is $\gtrapprox_\delta\delta^{\eps_2+240(\eta+\eps_1)}I$. Dividing by $\mu$ and the volume bound above gives grain density $\gtrapprox_\delta\delta^{244\eta+246\eps_1+2\eps_2}\ge\delta^\eps$ for the chosen losses. This proves (C).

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

[NEW adccf7bc4c6c19644]
Suppose \begin{equation}\label{nuGeqDeltaEps2}\nu\geq\delta^{-e}.\end{equation}
Use $e=\eps_2$. For Width, the closing steps take its $\eps_4$ as their $\eps_2$, an intermediate $\eps_1$ absorbing its proxy losses, and the Width mask $E$. In parent coordinates the grains have sides $\tilde a/\tilde\rho,\tilde c,\tilde c$ up to constants. Normal cells of radius $\tilde a/(\tilde\rho\tilde c)$ have $O(1)$ active grains at a point by packing. Hence every reference at the point has a regular partner with angle $\gtrsim\nu^{1/2}\tilde a/(\tilde\rho\tilde c)$. Choose a reference with $Y''$ density $\gtrapprox_\delta\delta^w$ by retained volume, with $w$ above the density losses. Lemma \ref{OnePrismWithTangentPlanes} gives $\gtrapprox_\delta\delta^{4w}$ density in the thickened grain. Its inverse convex image has inradius $\gtrsim\nu^{1/2}\tilde a$ by the least stretch $\tilde\rho$. All shades lie in $E$, contrary to its inradius bound since $\tilde a\ge\delta$ and $t+4w<e(\boldsymbol\omega+\boldsymbol\sigma)/3$.

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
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

[NEW ac3818f91efccd2f0]
Use $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\min(\zeta/2,1))$. Choose $\eta_0<\cdots<\eta_{N+1}$ as below, with total loss below $\zeta/2$ including final factoring. Apply Lemma \ref{existsTwoScaleGrainsLem} to the $\delta^{\eta_0}$ dense input with tolerance $\eta_1$. Its volume conclusion gives (A), and the other conclusion supplies the common hypotheses at tolerance $\eta_1$.

[b0426]
We now repeatedly apply Moves \#1, \#2, \#3, with $\eta_{j+1}$ in place of $\eps$ at stage $j$. We may do so, provided $\eta_j$ is sufficiently small compared to $\eta_{j+1}$.

[b0427]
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

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.

[b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[b0196]
\begin{proof}[Proof of Proposition \ref{EiffF}]
It suffices to prove that $\TcE(\sigma,\omega)\implies \cF(\sigma,\omega)$. Fix $0 <\sigma\leq 2/3,\ \omega> 0$, and suppose $\TcE(\sigma,\omega)$ is true. Fix $\eps>0$. Then there exists $\eta_0>0$ so that the volume estimate \eqref{TCEEstimate} holds for all pairs $(\tubes,Y)_{\delta}$ that are $\delta^{\eta_0}$ dense and satisfy $\FS(\tubes)\leq\delta^{-\eta_0}$.

[b0197]
Let $\kappa,\eta>0$ be quantities to be determined below. Let $0<a\leq b\leq 1$ and let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Our goal is to prove that
\begin{equation}\label{desiredIneqForPropEiffF}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
with $m,\ell$, and $D$ as defined in \eqref{defnOfD}.

[b0198]
\medskip

[b0199]
\noindent {\bf Step 1.}
Let $\eta_1$ be a small quantity to be determined later (we will select $\eta_1$ very small compared to $\eta_0$, and $\eta$ very small compared to $\eta_1$). We will choose $\eta>0$ sufficiently small so that we can apply Lemma \ref{isolatePrismsBroad} with $\eta_1/4$ in place of $\eps$ to $(\mathcal{P},Y)_{a\times b \times 1}$. Denote the output of that lemma by $(\mathcal{P}_1,Y_1)_{a\times b\times 1}$ and $\mathcal{W}$. By Conclusion (B) of Lemma \ref{isolatePrismsBroad} we have $\FS(\mathcal{P}_1^{W})\leq a^{-\eta_1/4}$ for each $W\in\mathcal{W}_1$. By Conclusion (E) of Lemma \ref{isolatePrismsBroad}, we have
\begin{equation}\label{disjointnessOfP1}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \sum_{W\in\mathcal{W}}\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big|.
\end{equation}

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[NEW ad6f65d4ad85d0d3e]
In normalized $W$ take a separated net of the neighborhoods in \eqref{densityOfTildeBNbhd} and assign prisms to fixed dilates. Contract by a fixed factor, then extend about the closest axis points to the origin, giving radius-$c\tilde b$ unit tubes containing the contracted assignments. Angle and intercept packing permit bounded conflict coloring. Keep one color and dyadic load $h_W$, with $n_W\sim h_W\#\tubes_W$ labels. Their shades have density $\gtrsim a^{\eta_1}$.

[NEW ad901471e1d7be314]
Inverse convex tests count assignments, giving $\CKT(\tubes_W)\lesssim m|W||T|/(h_W|P|)$. Pull back capped strip widths, using balance and the volume of a positive slab comparable to its capped width, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. For small $\eta_1$ use $\TcE$ at loss $\eps/2$ when $\tilde b\le a^{\eps/5}$. Otherwise one shade of volume $\gtrsim a^{2\eps/5+\eta_1}$ suffices by the round population bound of Remarks \ref{rmk: RHSF} and \ref{discussionOfDRemark}. The scale term uses $\tilde b\gtrsim b$.

[NEW a30395bf99294850b]
Undo normalization, enclosing the resulting tubes by John boxes $\hat P\in\hat{\mathcal P}$ of volume $\sim |W||T|$ and sides $a'\gtrsim a,b'\gtrsim b,1$ by containment of their fine prisms. The slab test gives $n_W\lesssim\ell N|W|^{1/2}$ for $N=\#\mathcal P$, since $W$ lies in a strip of width $O(|W|^{1/2})$. Below we prove
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2 .
\end{equation}

[NEW a87a2ac5eae4729b2]
Use the convex bound with exponent $3\sigma/2-1\le0$ and $\#\tubes_W\sim n_W/h_W$. In physical coordinates the bound is
\[
\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-3\sigma/2}n_W
\left(\frac{|W|^{1/2}|\hat P|}{n_W\sqrt{h_W}}\right)^\sigma .
\]
The parenthesis is $\gtrsim |P|/(D\ell N)$. Sum by \eqref{disjointnessOfP1} and $\sum_W n_W\gtrapprox_a a^{\eta_1}N$ to obtain \ref{defnF}.

[b0217]
Fix $\hat P\in\hat{\mathcal P}$. Let $\mathcal{P}^\dag$ be a maximal set of essentially distinct $\min(a',b)\times b\times 1$ prisms contained in $\hat P$, so that each $P\in\mathcal{P}[\hat P]$ is contained in at least one $P^\dag\in\mathcal{P}^\dag$. We claim that
\begin{equation}\label{cardPDag}
\#\mathcal{P}^\dag \sim (|\hat P|/|P^\dag|)^2.
\end{equation}
Indeed, when $a'\leq b$, the RHS of \eqref{cardPDag} is $(b'/b)^2$ and the numerology comes from the fact that a $b'\times 1$ rectangle can be filled with about $(b'/b)^2$ essentially distinct $b\times 1$ rectangles. When $a'\geq b$ the RHS of \eqref{cardPDag} is $(a'b'/b^2)^2$, and the numerology comes from the fact that a $a'\times b'\times 1$ prism can be filled with about $(b'/a')^2$ essentially distinct $a'\times a'\times 1$ tubes, and each of these tubes can be filled with about $(a'/b)^4$ essentially distinct $b\times b\times 1$ tubes.

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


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

[NEW a423ee596ef7d468b]
A positive slab of relative width $u$ in $T_\rho$ has comparable volume by its contained unit segment. Its width after normalizing a factor is $O(u\rho/s)$. Weight the local factor slab bounds by their assigned populations to obtain $\FS(\tubes_2^{T_\rho})\lesssim\delta^{-\eps_1}\rho/s$. If $s\ge\delta^{\eps/2}\rho$, balance parent populations dyadically and use upward inheritance for (B).

[NEW a86350bc4be8b7315]
Otherwise in a parent choose a point retaining $\gtrapprox_\delta\delta^{\eps_1}$ of the original list by (i). Its retained tubes lie in one factor by (iii) and point in an $O(t)$ cap. Original broadness gives $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Consequently
\begin{equation}\label{boundSvsT}
s\lessapprox_\delta\delta^{\eps/2-2\eps_1/\boldsymbol\beta}t\le\delta^{\eps/400}t.
\end{equation}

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


## Obligations

### O-patch:squareGrainsGetLonger

Is the proof of `squareGrainsGetLonger` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:initial-grain-data

Is the proof of the new unit `new:initial-grain-data` (operation above) a complete and correct proof of its statement?

### O-proof:new:weighted-slab-selection

Is the proof of the new unit `new:weighted-slab-selection` (operation above) a complete and correct proof of its statement?

### O-proof:new:nested-slab-factors

Is the proof of the new unit `new:nested-slab-factors` (operation above) a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:slabWolffFactoring@b0103

The kept passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a9d5536499f67bf34 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

Old text of `slabWolffFactoring`:

[REMOVED b0102]
\begin{prop}\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $\delta^{-\eps}$.

	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.

	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log \#\mathcal{U})^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{prop}

New text of `slabWolffFactoring`:

[NEW a9d5536499f67bf34]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$. If $\#\mathcal U\le\delta^{-O(1)}$, omit the logarithmic loss.

Kept passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-ref:findingSlabsLem@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a789b8d5511e53756 of `new:weighted-slab-selection`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingSlabsLem`:

[REMOVED b0108]
\begin{lem}\label{findingSlabsLem}
Let $\lambda\in(0,1]$, let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\lambda|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U)\subset Y(U),\ U\in\mathcal{U}'$; and a set $\mathcal{S}$ of infinite slabs (i.e.~the $s$-neighbourhood of a hyperplane in $\RR^n$) with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{S}$ is a partitioning cover of $\mathcal{U'}$.

	\item If $S\in\mathcal{S}$ has thickness $s$, then the (rescaled) sets $\mathcal{U}'[S]$ have Frostman Slab Wolff constant $O(s^{-1})$. More concretely, if $\tilde S \subset S$ is a $s\times 2\times\ldots\times 2$ slab that contains the convex sets from $\mathcal{U}'[S]$, then $\FS(\mathcal{U}^{'\tilde S})\lesssim s^{-1}$.

	\item The sets $\bigcup_{U\in\mathcal{U}'[S]}Y'(U)$, $S\in\mathcal{S}$ are pairwise disjoint.

	\item $|Y'(U)|\geq \frac{\lambda}{2}|U|$ for each $U\in\mathcal{U'}$, and
	\begin{equation}\label{enoughMassPreserved}
		\sum_{U\in\mathcal{U}'}|U| \gtrsim \log(\lambda^{-1}\delta^{-1}\#\mathcal{U})^{-1}\lambda \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{lem}

New text of `findingSlabsLem`:

[NEW a789b8d5511e53756]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body keeps density at least $\lambda/2$. Group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of each group's body volume contributed by bodies contained in any width-$u$ strip is $O_n(u/s_i)$.

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a9d5536499f67bf34 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0188

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a9d5536499f67bf34 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block a30395bf99294850b of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW a30395bf99294850b]
Undo normalization, enclosing the resulting tubes by John boxes $\hat P\in\hat{\mathcal P}$ of volume $\sim |W||T|$ and sides $a'\gtrsim a,b'\gtrsim b,1$ by containment of their fine prisms. The slab test gives $n_W\lesssim\ell N|W|^{1/2}$ for $N=\#\mathcal P$, since $W$ lies in a strip of width $O(|W|^{1/2})$. Below we prove
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2 .
\end{equation}

Kept passage:

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


### O-ref:findingBroadScale@b0367

The kept passage below (block b0367 of `frame:7.2`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block a6cbfa36565acb948 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Kept passage:

[b0367]
Given a pair $(\tubes,Y)_\delta$, Lemma \ref{findingBroadScale} allows us to find a set $\tubes_\rho$ for which the pairs $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ are broad. The next result says that under suitable hypotheses, $\tubes_\rho$ will factor $\tubes$ with respect to the Frostman Slab Wolff axioms. The precise statement is as follows.


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a9d5536499f67bf34 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:slabWolffFactoring@b0375

The kept passage below (block b0375 of `bigVolOrFactorFrostmanSlabLem`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a9d5536499f67bf34 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block a86350bc4be8b7315 of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}

New text of `boundSvsT`:

[NEW a86350bc4be8b7315]
Otherwise in a parent choose a point retaining $\gtrapprox_\delta\delta^{\eps_1}$ of the original list by (i). Its retained tubes lie in one factor by (iii) and point in an $O(t)$ cap. Original broadness gives $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Consequently
\begin{equation}\label{boundSvsT}
s\lessapprox_\delta\delta^{\eps/2-2\eps_1/\boldsymbol\beta}t\le\delta^{\eps/400}t.
\end{equation}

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

The kept passage below (block b0397 of `frame:7.3`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block a6cbfa36565acb948 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingBroadScale`: printed under the first obligation for this label.)

Kept passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-ref:existsTwoScaleGrainsLem@b0399

The kept passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a6cbfa36565acb948 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Kept passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-ref:existsTwoScaleGrainsLem@b0400

The kept passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a6cbfa36565acb948 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-ref:existsTwoScaleGrainsLem@b0402

The kept passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a6cbfa36565acb948 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0460 of `squareGrainsGetLonger`) refers to `mostMassPreservedInTildeHPrime`. That label was defined by text this entry removes and is now defined by the new block ab9f906bcef8fd5b0 of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

Old text of `mostMassPreservedInTildeHPrime`:

[REMOVED b0457]
Note that $Y_{P^{\dag}}(T)\subset P^\dag\cap Y'(T),$
and the latter set is contained in a tube segment of dimensions comparable to $\delta\times\delta\times \tilde c$. In particular, $Y_{P^{\dag}}(T)$ is \emph{not} a $\delta^{O(\eta)}$ dense shading of $T$. However, Corollary \ref{coveringTubesBroadCor} guarantees that the shadings are ``relatively'' dense inside $T\cap P^\dag$, thus
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)|\gtrapprox_\delta \delta^{2\eta}\tilde c\delta^2(\#\mathcal{H}').
\end{equation}

New text of `mostMassPreservedInTildeHPrime`:

[NEW ab9f906bcef8fd5b0]
Subpower retention gives
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^\eta H\delta^2\#\mathcal H'.
\end{equation}
With $p=\delta^{2\eta}$, peel labels below $pH\delta^2$ and points below half their original parent count until neither applies. Each deleted label costs at most $pH\delta^2$. At each deleted point charge its remaining list to labels already removed there. The loss is at most $2pH\delta^2\#\mathcal H'$, preserving mass and broadness, and all surviving labels meet the floor.

Kept passage:

[b0460]
By \eqref{mostMassPreservedInTildeHPrime} and pigeonholing, we can select $T_1\in\mathcal{H}'$ with $|Y_{P^\dag}(T_1)|\gtrapprox_\delta  \delta^{2\eta}\tilde c\delta^2$. Let $ T_{\tilde\rho}\in\tubes_{\tilde\rho}^{\mathcal{H}}$ be the (unique) $\tilde\rho$ tube with $T_1\in\mathcal{H}'[T_{\tilde\rho}]$. For each $x\in Y_{P^\dag}(T_1)$, the directions of the tubes in $\mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap centered at $\dir(T_{\tilde\rho})$. In particular, the intersection of each of these tubes with $P^\dag$ is contained in $P^\dag\cap N_{\tilde\rho\tilde c}(T_1)$; the latter set is contained in a $2a\times \tilde\rho\tilde c\times\tilde c$ prism; call this prism $\tilde P$---this is the green prism in Figure \ref{longThinSlabFig}. Note that since each $T\in\mathcal{H}'$ exits $P^\dag$ through its long ends, each of the tubes $T\in \mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ described above exit $\tilde P$ through its long ends.


### O-ref:nuGeqDeltaEps2@b0500

The kept passage below (block b0500 of `squareGrainsGetLonger`) refers to `nuGeqDeltaEps2`. That label was defined by text this entry removes and is now defined by the new block adccf7bc4c6c19644 of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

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

[NEW adccf7bc4c6c19644]
Suppose \begin{equation}\label{nuGeqDeltaEps2}\nu\geq\delta^{-e}.\end{equation}
Use $e=\eps_2$. For Width, the closing steps take its $\eps_4$ as their $\eps_2$, an intermediate $\eps_1$ absorbing its proxy losses, and the Width mask $E$. In parent coordinates the grains have sides $\tilde a/\tilde\rho,\tilde c,\tilde c$ up to constants. Normal cells of radius $\tilde a/(\tilde\rho\tilde c)$ have $O(1)$ active grains at a point by packing. Hence every reference at the point has a regular partner with angle $\gtrsim\nu^{1/2}\tilde a/(\tilde\rho\tilde c)$. Choose a reference with $Y''$ density $\gtrapprox_\delta\delta^w$ by retained volume, with $w$ above the density losses. Lemma \ref{OnePrismWithTangentPlanes} gives $\gtrapprox_\delta\delta^{4w}$ density in the thickened grain. Its inverse convex image has inradius $\gtrsim\nu^{1/2}\tilde a$ by the least stretch $\tilde\rho$. All shades lie in $E$, contrary to its inradius bound since $\tilde a\ge\delta$ and $t+4w<e(\boldsymbol\omega+\boldsymbol\sigma)/3$.

Kept passage:

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


## Text the new blocks refer to

`OnePrismWithTangentPlanes` is defined in block a468fd054756c1ae8 of `new:weighted-transverse-prisms` (Lemma N2.1), statement:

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

`coveringTubesBroadCor` is defined in block b0347 of `coveringTubesBroadCor` (Corollary 7.10), statement:

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

`defnF` is defined in block b0146 of `frame:5` (Section 5), fixed:

[b0146]
\begin{defn}\label{defnF}
We say that \emph{Assertion $\cF(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa,\eta>0$ such that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Then
\begin{equation}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
where
\begin{equation}\label{defnOfD}
m = \CKT(\mathcal{P}),\quad \ell = \FS(\mathcal{P}),\quad\textrm{and}\quad  D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\end{defn}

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

`grainsDecompFromBroadCor` is defined in block b0395 of `grainsDecompFromBroadCor` (Corollary 7.17), statement:

[b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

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

`unsaturatedGrainMask` is defined in block aa415c029c42194c5 of `new:occupied-ball-cutoff` (Lemma N2.3), statement:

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

`isolatePrismsBroad`, block b0191 of `isolatePrismsBroad` (Lemma 5.15):

[b0191]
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

`inflateTubesToSlabsLem`, block b0247 of `inflateTubesToSlabsLem` (Lemma 5.17):

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}
