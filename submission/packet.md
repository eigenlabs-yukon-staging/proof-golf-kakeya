# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Quantified splits
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 08cec3ec3eb00b34a86f1baa4d8325826938acd5b6e8cec050d73983979942c4 (depth 2), 3649 lines, 68 pages
- resulting state: 6fac3c9bfce5761ce56c3efabc3109c321c78634d0ce73094ac1aa82eb778905 (depth 3), 3375 lines, 63 pages
- cut: 274 lines (an entry must cut at least 54, one page)
- obligations: 10

## Operations

### Operation 1: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (12 blocks):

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

[REMOVED b0458]
Note that \eqref{lotsOfMassInsidePDag} remains true if the shading $P^\dag\cap Y'(T)$ on the LHS of \eqref{lotsOfMassInsidePDag}  is replaced by $Y_{P^{\dag}}(T)$, provided the RHS is weakened by an additional $\approx_\delta 1$ factor, i.e. we have
\begin{equation}\label{YPDagHasEnoughMass}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)| \gtrapprox_\delta \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|.
\end{equation}


### Operation 2: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (12 blocks):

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


### Operation 3: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (22 blocks):

[REMOVED b0479]
\begin{itemize}
	\item[(a)] A consequence of Item (i) is that $\tubes_{\tilde\rho}$ is a partitioning cover of $\tubes_4$, and in fact more is true:  the sets $\{N_{100\tilde\rho}(T_{\tilde \rho})\colon T_{\tilde \rho}\in\tubes_{\tilde\rho}\}$ form a partitioning cover of of $\tubes_4$.
	\item[(b)] A consequence of Item (ii) is that for each $\tilde P\in \tilde{\mathcal{P}}_4$, there is a unique $T_{\tilde\rho}\in\tubes_{\tilde\rho}$ that satisfies the two properties $\tilde P\subset T_{\tilde \rho}$ and $\angle(\dir(\tilde P),\dir(T_{\tilde \rho}))\leq 2\tilde\rho$. This induces a partition
	\begin{equation}\label{mathcalP4Partition}
		\tilde{\mathcal{P}}_4=\bigsqcup_{\tubes_{\tilde \rho}} (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}.
	\end{equation}
	(C.f. Definition \ref{twoScaleGrainsDecomp}, Item (i).)
	\item[(c)] A consequence of Items (i) and (ii) is that if $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, $\tilde P\in (\tilde{\mathcal{P}}_4)_{T_{\tilde \rho}},$ and $T\in\tubes_{\tilde P}\cap\tubes_4,$ then $T\in\tubes_4[T_{\tilde\rho}]$. This is because $T$ exits $\tilde P$ through its long ends, and hence  $\angle(\dir(T),\dir(\tilde P))\leq 10\tilde\rho$.
\end{itemize}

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

[REMOVED b0481]
\medskip

[REMOVED b0482]
\noindent {\bf Step 7.}

[REMOVED b0483]
We would like to show that after a suitable refinement, $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ is a robustly $\delta^{\eps}$-dense  two-scale grains decomposition of $(\tubes_4,Y_4)_\delta$ wrt $\tubes_{\tilde \rho}$, in the sense of Definition \ref{twoScaleGrainsDecomp}. Currently, the biggest obstacle is Item (ii) from Definition \ref{twoScaleGrainsDecomp}. In particular, it need not be the case that the sets $\{Y_4(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}_4)_{T_{\tilde\rho}}\}$ are pairwise disjoint.

[REMOVED b0484]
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

[REMOVED b0485]
\noindent We will prove this claim in Step 8 below. Let us accept this claim for the moment.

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

[REMOVED b0492]
This concludes the proof of Lemma \ref{squareGrainsGetLonger}, except that we must still prove the Claim stated at the beginning of Step 7. We will do this below.

[REMOVED b0493]
\medskip

[REMOVED b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.

[REMOVED b0495]
Using Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading), we may select a $\gtrsim 1$ refinement $(\tilde{\mathcal P}',Y')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ with the property that each shading $Y'( \tilde P),\ \tilde P\in \tilde{\mathcal{P}}'$ is regular (recall Definition \ref{regularShading}) and satisfies $|Y'(\tilde P)|\gtrapprox_\delta  \delta^{4\eta+4\eps_1}|\tilde P|$.

[REMOVED b0496]
After dyadic pigeonholing, we may suppose there exists a number $\nu$ and a $\gtrapprox_\delta$ refinement $(\tilde{\mathcal P}'',Y'')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal P}',Y')_{\tilde a \times \tilde\rho\tilde c\times\tilde c}$ so that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$ and each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}}Y''(\tilde P)$, we have
$\#((\tilde{\mathcal{P}}''_{T_{\tilde \rho}})_{Y''}(x))\sim\nu$.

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

[REMOVED b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


### Operation 4: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (7 blocks):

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

[REMOVED b0441]
\medskip

[REMOVED b0442]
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

[REMOVED b0443]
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

[REMOVED b0444]
\medskip

[REMOVED b0445]
\noindent{\bf Step 3.}
Let $\tilde c= \delta^{-\boldsymbol{\omega}/100}c$; a bit later in the argument we will abuse notation and replace $\tilde c$ by a number of the form $K\delta^{-\boldsymbol{\omega}/100}c$ for $1\leq K\lesssim 1$. We will describe a procedure that finds a prism $\tilde P$ of dimensions $a\times \tilde \rho \tilde c\times\tilde c$, for some $\tilde \rho = \tilde \rho(\tilde P) \in [\delta^{1-\boldsymbol{\omega}/100},  \delta^{\boldsymbol{\omega}/100}]$, that satisfies some of the properties from Conclusion (C). This procedure is illustrated in Figure \ref{longThinSlabFig}. In Step 4, we will iterate this procedure multiple times.


### Operation 5: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Replace it by the actual quantitative split.

Removed: the statement below and its 16 proof blocks (109 lines).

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


### Operation 6: add `new:quantitative-split` (Proposition N3.1)

Submitter's reason (a hint, never evidence): Retain actual coarse factors and the disjoint normal cells; state the positive proportion of entering incidence kept.

New proposition, label `refinedInductionOnScaleProp`, printed as Proposition N3.1.

[NEW ada712a61914a87bc]
\label{refinedInductionOnScaleProp}
Let $0<\sigma\le2/3$ and $\omega,\zeta>0$, and assume $\cE(\sigma,\omega)$. There exist $\alpha,\eta,\kappa>0$ such that every $\delta^\eta$-dense $(\tubes,Y)_\delta$ with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ has one of the following properties. (A) Its union satisfies \begin{equation}\label{conclusionArefinedInductionOnScaleProp}\Big|\bigcup_TY(T)\Big|\ge\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)|T|^{1/2})^{-\sigma}.\end{equation} (B) There is a $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of density $\delta^\zeta$, a radius $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$ and a balanced partitioning $\rho$ cover factoring $\tubes'$ above and below for both the Katz--Tao convex and Frostman slab axioms with error at most $\delta^{-\zeta}$.

[NEW affb6bf2a5ece2b8b]
Fix $L\ll\sigma\zeta$, then $e_3$ small for the coarse volume tolerance at loss $L$, $e_2\ll\min(1,\omega)e_3$, and finally $e_1$ and the input tolerance sufficiently small for the ensuing estimates. Apply Proposition \ref{grainsDecomposition} at loss $e_1$. Its volume conclusion suffices; otherwise take the robust grains $\mathcal G$ of length $c$ and parents $\tubes_\rho$. Discard parents of relative fine density below $\delta^{3e_1}$, costing at most $\delta^{2e_1}$ of the refined incidence. Apply Proposition \ref{factoringConvexSetsProp} with fixed large padding to $\tubes_\rho$. Its subpower selection of balanced whole parents retains $\gtrapprox_\delta\delta^{4e_1}$ of the input incidence. If $\CKT(\tubes_\rho)\le\delta^{-\zeta}$, keep the remaining fine family: the upper slab test passes by balance, the local tests are inherited, and the density and incidence meet (B).

[NEW acb2ac410c0bac80c]
Otherwise let $Z$ be the actual congruent factors of sides $t,\theta,2$. Proposition \ref{PropALLbPropGen}(A) at loss $e_2$ applied to the two assigned covers gives (A) unless $t\ge\delta^{e_3}\theta$. The factor load bound gives at least $\gtrapprox_\delta\delta^{e_3-\zeta}(\theta/\rho)^2$ assigned $\rho$ tubes per factor. Write $J=\#\mathcal Z$. Keep these factors, with their original assignments, as the coarse bodies. Half-overlap would put both factors in fixed mutual dilates by the three face-strip tests, excluded by padded uniqueness. Their convex bound is inherited, and their slab bound passes from the fine inputs by balance and count retention.

[NEW a6f223fb8e37117ff]
Use Lemma \ref{unsaturatedGrainMask} on the retained fine family at mask loss $h\ll e_2(\omega+\sigma)$ with $e_1$ sufficiently small. Its gain suffices for (A); else restrict complete fine lists to the mask $E$. This preserves the common fine count $\mu_f$ in each $\rho$ parent. The grain shades partition those lists, and some grain retains relative density $\gtrapprox_\delta\delta^{O(e_1)}$. Its inradius test yields $a\le\delta^{1-e_2/10}$. In one sufficiently dense $\rho$ parent, the relative round fine bodies have both inherited tests and $D\lesssim\sqrt{\CKT}$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $e_2$ bound the fine multiplicity by
\[
\mu_f\lessapprox_\delta\delta^{-O(e_2)+\sigma\zeta-\sigma e_3}(\delta/\rho)^{-\omega}\big((N/J)\delta\rho/\theta^2\big)^\sigma .
\]
Here $N=\#\tubes$ and the population in this parent is comparable to the retained population divided by $\#\tubes_\rho\gtrapprox_\delta\delta^{e_3-\zeta}(\theta/\rho)^2J$.

[NEW a0bf020bcc9df2d30]
In each factor chart divide the two transverse axes by $\theta$. A grain's exiting child bounds its angle to the axis by $O(\theta)$. Its length remains comparable to $c$, its tangential area grows by $\sim\theta^{-1}$, and the determinant gives its thickness. Use congruent padded rectangular enclosures of sides comparable to $a/\theta,\rho c/\theta,c$, contracted by a fixed factor. Half-overlap conflicts cost a bounded phase color by packing the original distinct grains in the common chart. Remove low-density grain shades by the inherited average density, and regularize the survivors with density $\lambda=\delta^{O(e_1)}$ using Lemma \ref{everySetHasARegularShadingLem}. Apply Lemma \ref{linkedNormalCells} with $g\sim a/(\rho c)$ and $A=\min(1,C\delta^{1-e_2}/(\rho c))$, taking $e\ll e_2(\omega+\sigma)$. When $A<1$, the witness pulls back to physical inradius $\gtrsim\delta^{1-e_2}$, so the mask verifies its density premise. The loss $(g/A)^3$ is a small power $\delta^{O(e_2)}$.

[NEW a2c8dda4edafde55f]
In a cell of sides $gc,c,c$ the normalized second side is $r\sim\rho/\theta$. Containment bounds a grain's long-axis normal component by $O(g)$, so the stretched long vector has tangential size comparable to one. The stretched middle vector, of tangential size $O(r)$, is within $O(r)$ of that line by the second-side bound. Its original thin component is therefore $O(grc)$. Thus grain normals lie in an $O(g)$ cap. Since physical normals have axial component $O(\theta)$, the inverse normal map is uniformly Lipschitz there. Physical centers vary by $O(gc)$ normally and $O(c)$ tangentially. After a bounded finer subdivision the physical squares lie in twice one representative's square, giving cell convex bound $M\lesssim\delta^{-e_1}$.

[NEW a87aa1d22300b62e9]
Keep a common medium count $\mu_m$ by actual incidence on the disjoint cell unions, taking entire surviving lists in each factor. One cell has relative density at least $\delta^{O(e_2)}$ relative to its grain volumes. With volume $v$ and $n$ normalized grains, $\FS\lesssim M/(nv)$ and $D\lesssim\sqrt M$. Apply Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $e_3/2$ to obtain normalized union $\gtrapprox_\delta\delta^{e_3/2+O(e_2)}r^{\omega+\sigma}nv$. Dividing its incidence by this bound yields $\mu_m\lessapprox_\delta\delta^{-2e_3}(\rho/\theta)^{-\omega-\sigma}$.

[NEW a89fe6e9c01288515]
Coarsely shade each actual factor on its full sections at axial mesh $\theta$ where fine incidence is at least a small constant times $\delta^{C(e_1+e_2)}N|T|\theta/J$. There are $O(J/\theta)$ sections and the cutoff keeps a fixed share. Balance and axial capacity bound the incidence per factor section by $\lesssim N|T|\theta/J$, so the coarse shade is $\delta^{O(e_1+e_2)}$ dense. Any coarse point sees original fine-union volume at least the incidence threshold divided by $\mu_f\mu_m$ in a comparable $\theta$-ball. Integrating gives the factor $\delta^{O(e_1+e_2)}N|T|/(J\theta^2\mu_f\mu_m)$. Use Lemma \ref{ambientRelativeVolume} on the contracted factors at loss $L$; their tests, $D\lesssim\sqrt{\CKT}$ and $t\ge\delta^{e_3}\theta$ give coarse union $\gtrapprox_\delta\delta^{L+O(e_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiplication and the two multiplicity estimates give $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+L+O(e_3)}N|T|(N\delta)^{-\sigma}$. Take $L,e_3$ small compared with $\sigma\zeta$. For bounded-below $\delta$ a single average shade suffices.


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

[NEW a69a6330398f9196b]
Use input tolerance $\eta/10$, with $\eta$ as the proof tolerance. Unless (A) holds, use Lemma \ref{unsaturatedGrainMask} with $t\ll\eps_1(\boldsymbol\omega+\boldsymbol\sigma)$ and $\alpha<t/2$. Restrict the initial fine shades to $E$, retaining complete point lists. By the common count some grain has $E$ density $\gtrsim\delta^\eta$, so its inradius test gives $a\leq\delta^{1-\eps_1/2}$, allowing one fixed enlargement of the nominal $a$ below.

[NEW aea1ff0940cb5ef6f]
For $\rho\le\delta^{\boldsymbol\omega/100}$ the entering decomposition gives (B). Otherwise write $\tubes_1=\tubes$ and $Y_1=Y\cap E$. The common fine count $\mu_{\operatorname{fine}}$ from Definition \ref{twoScaleGrainsDecomp}(iii) persists on these masks. Packing bounds the number of $\rho$ parents through a point by $O(\rho^{-2})$, so $\sum_T|Y_1(T)|\lesssim\rho^{-2}\mu_{\operatorname{fine}}|\bigcup_TY(T)|$. Compare failure of (A) and $\sum_T|Y_1(T)|\gtrsim\delta^\eta(\#\tubes)|T|$, using $(\#\tubes)|T|^{1/2}\gtrsim\delta^\eta$ by the single-tube slab test. For small $\eta,\alpha$ this gives
\begin{equation}\label{muFineIsBig}\mu_{\operatorname{fine}}\ge\delta^{-24\boldsymbol\omega/25}.\end{equation}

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

[NEW a3e2937dcf94d7944]
For bounded-below $\delta$, one average shade gives (A) by packing. The entering grain density and common fine count give $\sum_P|P|\lesssim\delta^{-\eta}\mu_{\operatorname{fine}}^{-1}\sum_T|Y(T)|$. Some grain $P$ carries at least $\gtrsim\delta^\eta\mu_{\operatorname{fine}}|P|$ of the incidence. The contributing tubes exit $P$ and lie in a slab of width $O(a/c)$ by their normal slopes. The slab and unit-ball tests times the per-label capacity $O(c\delta^2)$ bound their incidence by $O(\delta^{-2\eta}a)$. Hence $\rho c^2\lesssim\delta^{-3\eta}\mu_{\operatorname{fine}}^{-1}$, so \eqref{muFineIsBig} and $\rho>\delta^{\boldsymbol\omega/100}$ give $c\le\delta^{\boldsymbol\omega/3}$ for small $\eta,\delta$.

[NEW ab1411f627d89b9d7]
Set $H=\tilde c=2\delta^{-\boldsymbol\omega/100}c$. Whenever at least half the fine incidence remains in $Y^\prime\subset Y_1$, form a temporary shade $Y^\ast$ by discarding true endpoint collars of length $KH$ on each tube, for a large fixed $K$ chosen for the merger. Their global cost $O(KH\delta^2\#\tubes)$ is negligible. Partition each tube axially into pieces of length at most $H/10$ and discard pieces of temporary mass below $p_0 H\delta^2$, $p_0=c_0\delta^\eta$ with small constant $c_0$. This costs $O(c_0\delta^\eta\delta^2\#\tubes)$. By the same incidence-to-volume comparison there is a grain $P$ with $\gtrsim\delta^\eta\mu_{\operatorname{fine}}ab/\delta^2$ exiting tubes in rich pieces meeting $P$. Bin normal slopes at mesh $a/H$ and keep one class by count, at cost $O(H/c)$. In the frame tilted by its central slope, put the long faces at axial distance $H/2$ about the center of $P$. Each rich $H/10$ piece meets $P$ and lies between those faces since $c\ll H$. Normal displacements are $O(a)$, and middle displacements are $O(\rho H)$, throughout that interval. With that fixed padded thickness parameter $a$, the prism $P^\dagger$ contains $P$ and all chosen pieces and has normal thickness $2a$, length $H$ and width $O(\rho H)$. Endpoint clearance ensures full-section exits.

[NEW a8fb51b8804ff7f90]
Call the chosen class $\mathcal H$, using $Y^\ast(T)$ in one chosen rich piece per label. The incidence per $|P^\dagger|$ is $\gtrsim\delta^{2\eta}\mu_{\operatorname{fine}}(c/H)^2\ge\delta^{-\boldsymbol\omega/4}$ by \eqref{muFineIsBig}. Corollary \ref{coveringTubesBroadCor} gives $\mathcal H'$, $Y_{P^\dagger}$ and the partitioning cover $\tubes_{\tilde\rho}^{\mathcal H}$. Subpower retention gives
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^\eta H\delta^2\#\mathcal H'.
\end{equation}
With $p=\delta^{2\eta}$, peel labels below $pH\delta^2$ and points below half their original parent count until neither applies. Each deleted label costs at most $pH\delta^2$. At each deleted point charge its remaining list to labels already removed there. The loss is at most $2pH\delta^2\#\mathcal H'$, preserving mass and broadness, and all surviving labels meet the floor. Use the remaining labels and shades as $\mathcal H'$ and $Y_{P^\dagger}$.

[NEW a710b9e023ead9182]
Subpower cover retention and the negligible peel loss preserve the rich-piece bound:
\begin{equation}\label{YPDagHasEnoughMass}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^{-\boldsymbol\omega/4}|P^\dagger|.
\end{equation}
Extend $Y_{P^\dagger}$ by empty shades on discarded labels.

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

[NEW a93258b7ae0acf070]
Write $k$ for the exiting label count in an extracted box and $I$ for its incidence. Broadness and $\tilde\rho\ge\delta^{1-\boldsymbol\omega/100}$ give a fixed share of pairs at angles $\gtrapprox_\delta\tilde\rho$ at every occupied point. Each pair overlaps by $\lessapprox_\delta\delta^3/\tilde\rho$. For $n$ labels use $I\gtrsim npH\delta^2$ and the box volume $\sim a\tilde\rho H^2$. Thus $\int k^2\lessapprox_\delta p^{-2}(a/\delta)I^2/|\tilde P|$ on each extracted box. Iterate the preceding extraction on the remaining $Y^\prime$, initially $Y_1$. Charge only the buffer deletions below. Use the actual exiting labels just constructed. For each such label delete from $Y^\prime(T)$ every point whose axial projection is within $A\tilde c$ of the extracted prism's projection. Here $A$ is a sufficiently large fixed constant for the merger below. The charge is $O_A(\tilde c\delta^2)$ per label, and its actual extracted incidence is $\gtrsim p\tilde c\delta^2$. Thus the procedure reaches half the original incidence after finitely many steps, and the actual retained label mass is at least a fixed multiple of $p$ times the charged mass.

[NEW aae15d965537f055c]
Keep the common length $H$. Denote the resulting boxes by $\tilde{\mathcal P}_1$ and their shaded unions by $Y_1(\tilde P)$. Let $Y_2(T)$ be the union of its labelled shades and keep $\tubes_2=\tubes_1$. The actual incidence is $\gtrapprox_\delta p$ of the original. The labels retain (a) the actual exits, (b) the grain density and (c) the cap inequality from the extraction. Keep one dyadic angular radius class by incidence. True exits give $qH\gtrsim\delta$ at the extracted angular radius $q$. Ordering the short sides preserves volume and the moment; the ordered middle ratio $r$ lies between fixed multiples of $q$ and $\delta^{-\eps_1}q$. The cap error costs only $\delta^{-O(\eps_1)}$ at $r$.

[NEW aed1d875f6791c840]
Take a maximal essentially distinct subfamily of comparable boxes and assign every box to a half-overlapping representative. Lemma \ref{ellipsoidLem} bounds their frame transitions in both directions. For $r\le1/C_1$ with fixed large $C_1$, this bounds the assigned slopes in the representative's transverse coordinates by constants times its respective widths divided by $H$. Use long faces a fixed multiple of $H$ apart to enclose the assigned shades and widen the short sides to cover true crossings, with middle-to-long ratio at least $q$. For $r>1/C_1$, select one fixed small direction cap of fine labels by incidence. Discard point lists and boxes retaining less than a small fixed fraction of their entering lists or mass, so the cap bounds and moment persist. Here $a/H\ll1$ by $c\ge\delta$. In each representative plane take the projected cap center as long axis. The selected slopes there are below $1/10$ across the middle coordinate and $O(a/H)$ across the normal, by the frame bounds. Thus both planar lengths may equal $CH$. In both cases the endpoint clearance $KH$ gives true exits with room for the full tube sections.

[NEW a75a0fd90221e3dcb]
Half-overlapping enlarged representatives have their original boxes in one fixed dilate, so phase packing bounds the conflict degree. Keep a color by incidence. Denote the essentially distinct outputs by $\tilde{\mathcal P}_3$, the ordered sides by $\tilde a,\tilde\rho\tilde c,\tilde c$ and the merged shades by $Y_3$. Minkowski transfers the moment. The cap bounds add in their common angular scale, since the assigned axes are within $O(\tilde\rho)$ and parallel labels through a point have bounded repetition. Each merged box contains its assigned original and projects to an interval of length $O(H)$ on each assigned tube. Restrict $Y_2$ to the surviving labels. The axial buffer separates successive labels' final projections, so $Y_2(T)$ restricted to a labelled box is precisely its shade there. Write $\tubes_{\tilde P}$ for the actual surviving labels of each merged prism.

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

[NEW a8584c180d89d42cf]
For labels from a robust length-$c$ decomposition, suppose each old grain routes to one box of length comparable to $c$ containing its assigned shade, and incoming mass dominates $\delta^3(\#\tubes)/c$. Bin each tube's old crossing intervals by midpoint at mesh $c/10$. In each bin the two extreme intervals' full-section cores cover the union except $O(\delta)$ end collars. Robust containment and disjoint old masks confine the other old labels to these collars. Discarding them costs $O(\delta^3(\#\tubes)/c)$. Of the at most two remaining labels per bin keep one by mass, then keep one spaced bin color. Their routed projections have length $O(c)$ and meet their old intervals, so are separated. The length extraction already gives separation. In the equal-length use take $H=c$ and choose $e$ after the entering moment loss.

[NEW a7b8310497252b69e]
If $r=\tilde\rho\le1/C_1$, enlarge the selected hosts of (i) along their axes to radius $C_1r$. The fine axis crosses each long slice of its grain, giving distance $O(rH)$ and angle $O(r)$. Thus the enlarged host contains both with angle at most $2C_1r$. Join half-overlapping hosts and hosts sharing a fine tube or compatible grain. These conflicts stay in bounded phase neighborhoods by the original strong separation. Keep a color by incidence and set $\tilde\rho=C_1r\ge\delta^{1-\boldsymbol\omega/100}$.

[NEW a8929072ec31c8376]
For $r>1/C_1$, let $l$ be the actual longest side, $p$ the grain center and $x$ the fine-axis crossing of its middle slice. True exits give $l\le1$ and distances at least $l/2$ to both fine endpoints. A grain-parallel unit axis centered at $(x+2p)/3$ accommodates the grain and fine tube at radial distances at most $2\sqrt2 l/3$ and $1-l/2+\sqrt2 l/3+O(\delta)$. This permits a fixed net for large $l$; for small $l$ net the fine axis. Keep one radius-one host by incidence and set $\tilde\rho=1$.

[NEW aab566d05110a1403]
Step 7. For each merged grain the entering count and incidence $k_P,I_P$ satisfy $\int k_P^2\le L I_P^2/|P|$ with $L\le\delta^{-u}$. Discard grain-point lists below $\delta^{2u}$ of their entering counts, losing at most $\delta^{2u}\sum_P I_P$, and select a dyadic common count $\mu$ by mass, keeping whole lists. The surviving caps lose only the reciprocal list fraction. The inverse parent direction map sends a radius-$v$ cap into an $O(\tilde\rho v)$ physical cap on the occurring directions, by the transverse slope formula. Delete grains with shade volume below $\delta^w|P|$: their incidence is at most $L^{1/2}\delta^{w/2}I_P$ by Cauchy--Schwarz.

[NEW adc6af6fd76eba839]
In parent coordinates enclose grains in boxes of sides $CA,C\tilde c,C\tilde c$, with $A=\tilde a/\tilde\rho$ and fixed $C$. Contract the chart by a fixed factor so the model thickness is at most one and length at most $1000$. Half-overlap neighbors contain comparable actual distinct grains in a fixed dilate, so a color loses only a constant. Regularize these model shades by Lemma \ref{everySetHasARegularShadingLem}; volume retention controls mass by the common count. They have density at least $\delta^{2w}$. Put $g=A/\tilde c$ and $s=\min(1,\delta^{-e/3}g)$. Apply Lemma \ref{linkedNormalCells} at $\lambda=\delta^{2w}$. Its thickening has physical inradius $\gtrsim\delta^{-e/3}\tilde a$ when $s<1$, so the mask gives the required upper test for $16w+t<e(\boldsymbol\omega+\boldsymbol\sigma)/3$ and a sufficiently small loss $e'$ in that lemma. Choose the color separately in each parent. This leaves disjoint chart cells at cost $\gtrsim\delta^e$. At any point one cell has $O(1)$ incident models by phase packing.

[NEW aa9d9fb0ea7d618a6]
Step 8. Keep one whole grain list per parent-point, losing only a further fixed factor. The masks are disjoint and separated label projections give the exit and shade-containment assertions. Write $d$ for the retained fine fraction of $\sum_P I_P$. Drop grains retaining below $dI_P/2$, losing at most half this mass. The moment gives shade density at least $d^2/(4L)$ by Cauchy--Schwarz. Drop empty fine tubes and balance the surviving parent populations by dyadic selection of whole parents. Convex error decreases and slab error costs the inverse population fraction. Take $e=\eps_2$, with $u\ll w\ll e(\boldsymbol\omega+\boldsymbol\sigma)$ and $e$ small for (C).


## Obligations

### O-patch:squareGrainsGetLonger

Is the proof of `squareGrainsGetLonger` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:quantitative-split

Is the proof of the new unit `new:quantitative-split` (operation above) a complete and correct proof of its statement?

### O-ref:YPDagHasEnoughMass@b0459

The kept passage below (block b0459 of `squareGrainsGetLonger`) refers to `YPDagHasEnoughMass`. That label was defined by text this entry removes and is now defined by the new block a710b9e023ead9182 of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

Old text of `YPDagHasEnoughMass`:

[REMOVED b0458]
Note that \eqref{lotsOfMassInsidePDag} remains true if the shading $P^\dag\cap Y'(T)$ on the LHS of \eqref{lotsOfMassInsidePDag}  is replaced by $Y_{P^{\dag}}(T)$, provided the RHS is weakened by an additional $\approx_\delta 1$ factor, i.e. we have
\begin{equation}\label{YPDagHasEnoughMass}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)| \gtrapprox_\delta \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|.
\end{equation}

New text of `YPDagHasEnoughMass`:

[NEW a710b9e023ead9182]
Subpower cover retention and the negligible peel loss preserve the rich-piece bound:
\begin{equation}\label{YPDagHasEnoughMass}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^{-\boldsymbol\omega/4}|P^\dagger|.
\end{equation}
Extend $Y_{P^\dagger}$ by empty shades on discarded labels.

Kept passage:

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


### O-ref:mostMassPreservedInTildeHPrime@b0460

The kept passage below (block b0460 of `squareGrainsGetLonger`) refers to `mostMassPreservedInTildeHPrime`. That label was defined by text this entry removes and is now defined by the new block a8fb51b8804ff7f90 of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

Old text of `mostMassPreservedInTildeHPrime`:

[REMOVED b0457]
Note that $Y_{P^{\dag}}(T)\subset P^\dag\cap Y'(T),$
and the latter set is contained in a tube segment of dimensions comparable to $\delta\times\delta\times \tilde c$. In particular, $Y_{P^{\dag}}(T)$ is \emph{not} a $\delta^{O(\eta)}$ dense shading of $T$. However, Corollary \ref{coveringTubesBroadCor} guarantees that the shadings are ``relatively'' dense inside $T\cap P^\dag$, thus
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)|\gtrapprox_\delta \delta^{2\eta}\tilde c\delta^2(\#\mathcal{H}').
\end{equation}

New text of `mostMassPreservedInTildeHPrime`:

[NEW a8fb51b8804ff7f90]
Call the chosen class $\mathcal H$, using $Y^\ast(T)$ in one chosen rich piece per label. The incidence per $|P^\dagger|$ is $\gtrsim\delta^{2\eta}\mu_{\operatorname{fine}}(c/H)^2\ge\delta^{-\boldsymbol\omega/4}$ by \eqref{muFineIsBig}. Corollary \ref{coveringTubesBroadCor} gives $\mathcal H'$, $Y_{P^\dagger}$ and the partitioning cover $\tubes_{\tilde\rho}^{\mathcal H}$. Subpower retention gives
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal H'}|Y_{P^\dagger}(T)|\gtrapprox_\delta\delta^\eta H\delta^2\#\mathcal H'.
\end{equation}
With $p=\delta^{2\eta}$, peel labels below $pH\delta^2$ and points below half their original parent count until neither applies. Each deleted label costs at most $pH\delta^2$. At each deleted point charge its remaining list to labels already removed there. The loss is at most $2pH\delta^2\#\mathcal H'$, preserving mass and broadness, and all surviving labels meet the floor. Use the remaining labels and shades as $\mathcal H'$ and $Y_{P^\dagger}$.

Kept passage:

[b0460]
By \eqref{mostMassPreservedInTildeHPrime} and pigeonholing, we can select $T_1\in\mathcal{H}'$ with $|Y_{P^\dag}(T_1)|\gtrapprox_\delta  \delta^{2\eta}\tilde c\delta^2$. Let $ T_{\tilde\rho}\in\tubes_{\tilde\rho}^{\mathcal{H}}$ be the (unique) $\tilde\rho$ tube with $T_1\in\mathcal{H}'[T_{\tilde\rho}]$. For each $x\in Y_{P^\dag}(T_1)$, the directions of the tubes in $\mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap centered at $\dir(T_{\tilde\rho})$. In particular, the intersection of each of these tubes with $P^\dag$ is contained in $P^\dag\cap N_{\tilde\rho\tilde c}(T_1)$; the latter set is contained in a $2a\times \tilde\rho\tilde c\times\tilde c$ prism; call this prism $\tilde P$---this is the green prism in Figure \ref{longThinSlabFig}. Note that since each $T\in\mathcal{H}'$ exits $P^\dag$ through its long ends, each of the tubes $T\in \mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ described above exit $\tilde P$ through its long ends.


### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ada712a61914a87bc]
\label{refinedInductionOnScaleProp}
Let $0<\sigma\le2/3$ and $\omega,\zeta>0$, and assume $\cE(\sigma,\omega)$. There exist $\alpha,\eta,\kappa>0$ such that every $\delta^\eta$-dense $(\tubes,Y)_\delta$ with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ has one of the following properties. (A) Its union satisfies \begin{equation}\label{conclusionArefinedInductionOnScaleProp}\Big|\bigcup_TY(T)\Big|\ge\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)|T|^{1/2})^{-\sigma}.\end{equation} (B) There is a $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of density $\delta^\zeta$, a radius $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$ and a balanced partitioning $\rho$ cover factoring $\tubes'$ above and below for both the Katz--Tao convex and Frostman slab axioms with error at most $\delta^{-\zeta}$.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:refinedInductionOnScaleProp@b0692

The kept passage below (block b0692 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0692]
We say an index $i$ is of Type C if $\rho_{i+1}/\rho_i \geq 2^{-N}\delta^{(1-\omega/100)^{N}}$; in this case no further splitting is required. If instead $\rho_{i+1}/\rho_i < 2^{-N}\delta^{(1-\omega/100)^{N}}$, then apply Proposition \ref{refinedInductionOnScaleProp} (refined induction on scales) with $\omega$ and $\sigma$ as above, and $\zeta=\eps$ to each arrangement $(\tubes_{\rho_{i+1}}^{T_{\rho_i}},Y_{\rho_{i+1}}^{T_{\rho_i}})_{\rho_{i+1}/\rho_i}$; we can do this provided $\eps_2$ is chosen sufficiently small depending on $\omega,\sigma,N,$ and $\eps$. If Conclusion (A) holds for at least one $T_{\rho_i}\in\tubes_{\rho_i}$, then we say the index $i$ is of Type A. Otherwise we say that the index $i$ is of Type B.


### O-ref:refinedInductionOnScaleProp@b0693

The kept passage below (block b0693 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0693]
Suppose there exists at least one index of Type A; call this index $i_0$. Let $\alpha_2 = \alpha_2(\omega,\sigma,\eps)$ be the output of Proposition \ref{refinedInductionOnScaleProp}. Then applying \eqref{averageDensityRhoIRhoIp1} to each index $i\neq i_0$; using Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} to estimate the contribution from index $i_0$; and using \eqref{productOfShadingEqn} to combine these estimates, we have
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| &
\gtrsim \prod_{\substack{i=1,\ldots,J-1 \\ i \neq i_0}}\Big(\delta^{\eps_1}\big(\frac{\rho_{i+1}}{\rho_i}\big)^{\omega}\big(\frac{\#\tubes_{\rho_{i+1}}}{\#\tubes_{\rho_i}}\big)|T_{\rho_{i+1}}\Big( \big(\frac{\#\tubes_{\rho_{i+1}}}{\#\tubes_{\rho_i}}\big)\big(\frac{|T_{\rho_{i+1}}}{|T_{\rho_i}|}\big)^{1/2} \Big)^{-\sigma}\Big)\cdot \\
& \qquad \cdot \Big(\delta^{\eps_1}\big(\frac{\rho_{i_0+1}}{\rho_{i_0}}\big)^{\omega-\alpha_2}\big(\frac{\#\tubes_{\rho_{i_0+1}}}{\#\tubes_{\rho_{i_0}}}\big)|T_{\rho_{i_0+1}}\Big( \big(\frac{\#\tubes_{\rho_{i_0+1}}}{\#\tubes_{\rho_{i_0}}}\big)\big(\frac{|T_{\rho_{i_0+1}}}{|T_{\rho_{i_0}}|}\big)^{1/2} \Big)^{-\sigma}\Big)\\
& \geq \delta^{\eps_1 J}\big(\frac{\rho_{i_0+1}}{\rho_{i_0}}\big)^{-\alpha_2}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
& \gtrsim \delta^{\eps_1 2^N -\alpha_2 (1-\omega/100)^{N}}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}
\end{split}
\end{equation}
Thus Conclusion (A) of Lemma \ref{bigVolumeOrFineDivisions} holds, provided we select $\alpha \leq \frac{1}{2}\alpha_2 (1-\omega/100)^{N}$ and $\eps_1<2^{-N-1}\alpha_2 (1-\omega/100)^{N}$.


### O-ref:refinedInductionOnScaleProp@b0695

The kept passage below (block b0695 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0695]
\noindent {\bf Step 3.}
Suppose instead that every index is of Type B or Type C. We will show that Conclusion (B) of Lemma \ref{bigVolumeOrFineDivisions} holds. For each index $i$ of Type B, starting with the lowest, we will perform the following procedure. After dyadic pigeonholing, there is a number $s\in \big[ \big(\frac{\rho_{i+1}}{\rho_i}\big)^{1-\frac{\omega}{100}},\ \big(\frac{\rho_{i+1}}{\rho_i}\big)^{\frac{\omega}{100}}\big]$ and a set $\tubes_{\rho_i}'\subset\tubes_{\rho_i}$ with $\#\tubes_{\rho_i}'\gtrapprox_\delta \#\tubes_{\rho_i}$ such that the output ``$\rho$'' from Proposition \ref{refinedInductionOnScaleProp} is between $s$ and $2s$ for each $T_{\rho_i}\in\tubes_{\rho_i}'$. Define $\rho_{i+1/2}=s\rho_i$. Then
\begin{equation}
\frac{\rho_{i+1/2}}{\rho_i}\geq s \geq \big(\frac{\rho_{i+1}}{\rho_i}\big)^{1-\frac{\omega}{100}}\geq (2^{-N+1}\delta^{(1-\omega/100)^{N-1}})^{1-\frac{\omega}{100}}\geq 2^{-N}\delta^{(1-\omega/100)^N}.
\end{equation}
Similarly, we have
\begin{equation}
\frac{\rho_{i+1}}{\rho_{i+1/2}}=\frac{\rho_{i+1}}{\rho_{i}}\frac{\rho_i}{\rho_{i+1/2}}\geq \frac{\rho_{i+1}}{\rho_{i}}\frac{1}{2s}\geq \frac{1}{2}\big(\frac{\rho_{i+1}}{\rho_{i}}\big)^{1-\frac{\omega}{100}}\geq 2^{-N}\delta^{(1-\omega/100)^N}.
\end{equation}
This verifies Item (i) from Conclusion (B) of Lemma \ref{bigVolumeOrFineDivisions}.


### O-ref:refinedInductionOnScaleProp@b0696

The kept passage below (block b0696 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block ada712a61914a87bc of `new:quantitative-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0696]
Let $\tubes_{\rho_{i+1/2}}$ be the union of the corresponding sets from  Proposition \ref{refinedInductionOnScaleProp}, and let
\[
\tubes_{\rho_{i+1}}'=\bigcup_{T_{\rho_{i+1/2}}\in\tubes_{\rho_{i+1/2}}}\tubes_{\rho_{i+1}}[T_{\rho_{i+1/2}}].
\]
Then for each $T_{\rho_i}\in\tubes_{\rho_i}'$, we have that $\tubes_{\rho_{i+1/2}}^{T_{\rho_i}}$ factors $(\tubes'_{\rho_{i+1}})^{T_{\rho_i}}$ above and below with respect to the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error $\delta^{-\eps}$.  This verifies Item (iii) from Conclusion (B) of Lemma \ref{bigVolumeOrFineDivisions}.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`PropALLbPropGen` is defined in block a5c19024cfe575b33 of `new:aspect-ratio-propositions` (Proposition N1.4), statement:

[a5c19024cfe575b33]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular prisms of dimensions comparable to $a\times b\times2$.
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

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.5), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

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

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`factoringConvexSetsProp` is defined in block a0480a16afaa79da4 of `new:assigned-convex-factoring` (Proposition N1.1), statement:

[a0480a16afaa79da4]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a subpower refinement $\mathcal U'$ and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. It satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors.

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

`linkedNormalCells` is defined in block ab7ad810dc048cf87 of `new:linked-normal-cells` (Lemma N2.2), statement:

[ab7ad810dc048cf87]
\label{linkedNormalCells}
Let $0<a\leq b\leq c\leq 1000$ and $a\leq1$, $0<\lambda\leq1$. Let $(\mathcal P,Y)_{a\times b\times c}$ consist of rectangles with regular $\lambda$-dense individual shades in $E$, and put $g=a/b$. Let $A\in[g,1]$. Fix $e>0$. When $A<1$, assume $|E\cap N_{bA}(P)|<c_e a^e\lambda^8|N_{bA}(P)|$ for all $P$, with $c_e$ sufficiently small. There is a $\gtrsim(g/A)^3$ refinement grouped in $gc,c,c$ boxes with disjoint shaded unions. Each $\square(P')\subset 2\square(P)$ among surviving rectangles pairs grains assigned to the same box. Normalizing one assigned box gives actual grains with John sides comparable to $b/c,b/c,1$.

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

`unsaturatedGrainMask` is defined in block aa415c029c42194c5 of `new:occupied-ball-cutoff` (Lemma N2.1), statement:

[aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.
