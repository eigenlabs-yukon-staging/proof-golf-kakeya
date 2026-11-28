# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Local covers
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 9976f1a4b1fddcb2bd3e2a00eb2804058d70b808bbed72aa22168f526763f4f3 (depth 3), 3473 lines, 65 pages
- resulting state: d1946a34206b4259f12eabd27e0956240060a7ef0fee417adc9de456614f1a4b (depth 4), 3219 lines, 60 pages
- cut: 254 lines (an entry must cut at least 54, one page)
- obligations: 31

## Operations

### Operation 1: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Square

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

Submitter's reason (a hint, never evidence): Square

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


### Operation 3: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Square

Removed by this operation (3 blocks):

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


### Operation 4: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Count actual active fine tubes in the exiting family directly.

Removed by this operation (4 blocks):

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

[REMOVED b0459]
We claim that
\begin{equation}\label{rhoDagBig}
\tilde\rho\geq\delta^{1-\boldsymbol{\omega}/100}.
\end{equation}
We verify this claim as follows. Each point $x\in P^\dag$ is contained in at most $(\tilde\rho/\delta)^2 (\tilde\rho)^{-2\boldsymbol{\beta}}$ of the shadings $\{Y_{P^\dag}(T),\ T\in\mathcal{H}\}$. Thus if \eqref{rhoDagBig} failed, then by \eqref{YPDagHasEnoughMass} we would have
\[
|P^\dag|\geq \Big|\bigcup_{T\in\mathcal{H}}P^\dag\cap Y_{P^\dag}(T)\Big|\gtrapprox_\delta \Big(\big(\frac{\tilde\rho}{\delta}\big)^2 (\tilde\rho)^{-2\boldsymbol{\beta}}\Big)^{-1}\Big(\delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|\Big)\gtrsim \delta^{-\frac{1}{8}\boldsymbol{\omega}}|P^\dag|,
\]
which is impossible. For the final inequality, we used the assumption that $\boldsymbol{\beta}\leq\boldsymbol{\omega}/100$.


### Operation 5: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Square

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


### Operation 6: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Square

Removed by this operation (2 blocks):

[REMOVED b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.

[REMOVED b0495]
Using Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading), we may select a $\gtrsim 1$ refinement $(\tilde{\mathcal P}',Y')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ with the property that each shading $Y'( \tilde P),\ \tilde P\in \tilde{\mathcal{P}}'$ is regular (recall Definition \ref{regularShading}) and satisfies $|Y'(\tilde P)|\gtrapprox_\delta  \delta^{4\eta+4\eps_1}|\tilde P|$.


### Operation 7: patch `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Square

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


### Operation 8: add `new:weighted-transverse-prisms` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Transverse

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N4.1.

[NEW a32d83d75dace5725]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Assume also $Y_0(P_0)\subset\bigcup_{P\in\mathcal P}Y(P)$. Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

[NEW a2e432050f5a02632]
Put $H=1+\max(0,\log(1/a))$, $h=c_0\lambda b\theta/H$ and $E_0=Y_0(P_0)$, with $c_0$ small. If $h\le Ca$ for large fixed $C$, then $|E_0|\ge\lambda abc\gtrapprox_a\lambda^4 b\theta bc$. Otherwise the supremum angle is at least $\theta/2$. Keep a dyadic level $\theta_1$ of shaded mass $\gtrsim|E_0|/H$. With $r=h/\theta_1$ we have $a\le r\le\min(1,b/100)$. Strips within $3r$ of the four tangential faces have volume $O(ra(b+c))\lesssim c_0\lambda abc/H$. Discarding them leaves $\gtrsim\lambda abc/H$.

[NEW a1144e36e294f359f]
Tile the base set by cubes of side $r/100$. For each point $y$ in a cube choose an incident prism of angle comparable to $\theta_1$ and take its shading in $B(y,r)$. Regularity gives shaded volume $\gtrapprox_a\lambda ar^2$. These portions lie in $N_{b\theta}(P_0)$: the tangential coordinates stay inside the base faces, and the normal displacement is $O(a+r\theta_1)\leq b\theta$. For each occupied cube, normalize by scaling its normal coordinate by $h^{-1}$ and the two others by $r^{-1}$. In a bounded box the base anchors then have thickness $t=a/h$ and the incident pieces lie in slabs of thickness $O(t)$ with normal tangential projections bounded below. Indeed the scaled normal coefficients are $h$ times the original normal component and $r$ times the tangent components, of magnitude comparable to $\theta_1 r=h$. Each incident piece has normalized shading volume $\gtrapprox_a\lambda t$.

[NEW ad9acb7235af2a9a3]
For a cube with anchor mass $M$, keep one fixed small cap of the incident normals retaining a constant fraction of $M$. In the direction of the cap center's tangential projection, Fubini finds a line with normalized anchor length $\gtrsim M/(ar^2)$, because the transverse area of the base is $O(t)$. Pick $J\gtrsim M/(tr^2a)$ anchors spaced by $t$ on this line and index them in order. If slabs $i,j$ meet, a common point in the bounded box gives $t|i-j|\lesssim t+|v_i-v_j|$ by the two slab equations and the transverse projection bound, where $v_i,v_j$ are the normals. Thus for $|i-j|$ above a constant the overlap volume is $O(t/|i-j|)$ by projection onto the plane of the normals; for closer indices it is $O(t)$. The squared $L^2$ norm of the sum of shadings is $O(Jt\log(2J))$.

[NEW af6f2001abbbc72a7]
Cauchy--Schwarz gives normalized union size $\gtrapprox_a\lambda^2 Jt\gtrapprox_a\lambda^2 M/(ar^2)$, using $J=O(1/t)$ by taking a maximal separated set. Undo the scaling to get $\gtrapprox_a\lambda^2(h/a)M$. The physical neighborhoods for distinct cubes overlap only a bounded number of times. Summing over cubes gives $\gtrapprox_a\lambda^2(h/a)\lambda abc/H\gtrapprox_a\lambda^4 b\theta bc$, which is the claimed bound because $b\theta\geq a$ and $\theta\leq1$.


### Operation 9: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Transverse

Removed: the statement below and its 9 proof blocks (82 lines).

[REMOVED b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}


### Operation 10: add `new:transverse-prism-family` (Corollary N4.2)

Submitter's reason (a hint, never evidence): Transverse

New corollary, label `prismsWithTangentPlanes`, printed as Corollary N4.2.

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

[NEW a59bf5e15ba28251f]
For each shaded point of $P_0$, one member of the pair attaining the angular diameter makes angle at least half that diameter with $P_0$. Thus Lemma \ref{OnePrismWithTangentPlanes} applies with $\theta=\max(a/b,\min(1,\theta_{\operatorname{min}}/3))$. Its neighborhood is contained in the one in the claim and has comparable volume.


### Operation 11: remove `prismsWithTangentPlanes` (Corollary 5.13)

Submitter's reason (a hint, never evidence): Transverse

Removed: the statement below and its 0 proof blocks (8 lines).

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}


### Operation 12: patch `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Convexprop

Removed by this operation (1 blocks):

[REMOVED b0701]
We claim that if $\eps_1$ is chosen sufficiently small (depending on $N$ and $\eps$), then the output $(\tubes',Y')_\delta$ of Lemma \ref{bigVolumeOrFineDivisions} satisfies the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eps}$. We verify this as follows. Since $(1-\omega/100)^N<\eps$, for each $\rho\in[\delta,1]$ the interval $[\rho,\delta^{-\eps}\rho]$ contains at least one $\rho_i$. We have already noted that $\tubes_{\rho_i}$ satisfies Item (i) from Definition \ref{KatzTaoConvexWolffAtEveryScaleDefn}. It remains to verify Item (ii). Applying Lemma \ref{KTWSubMultiplicativeTubes}, we have that for each index $i$,
\[
\CKT(\tubes_i)\lesssim \prod_{j=i+1}^J \delta^{-2\eps_1}\lesssim \delta^{-2^{N+1}\eps_1}.
\]
We will select $\eps_1$ sufficiently small so that $\CKT(\tubes_i)\leq \delta^{-\eps}$ for all sufficiently small $\delta>0$. If $\delta>0$ is not sufficiently small, then Conclusion (A) always holds, provided we select $\kappa>0$ sufficiently small.
\end{proof}


### Operation 13: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Flatness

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


### Operation 14: remove `corOfInflateTubesToSlabsLem` (Corollary 5.19)

Submitter's reason (a hint, never evidence): Old Inflation Cor

Removed: the statement below and its 0 proof blocks (10 lines).

[REMOVED b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}


### Operation 15: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): De Equiv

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


### Operation 16: patch `ellipsoidLem` (Lemma 4.9)

Submitter's reason (a hint, never evidence): Ellipsoid

Removed by this operation (2 blocks):

[REMOVED b0105]
\begin{proof}
Without loss of generality we may suppose that the hyperplane $H$ is given by $\{x_1=0\}$. Let $f(t) = |U\cap \{x_1=t\}|^{\frac{1}{n-1}}$ (here $|\cdot|$ denotes $(n-1)$-dimensional Lebesgue measure), and let $I =\supp(f)$. Our task is to show that $|I|\leq K_n s/t$.

[REMOVED b0106]
By Brunn's theorem, $f$ is concave on $I$. The result now follows by comparing the estimates $t|U| = |U\cap N_s(H)|\leq (2s)(\sup f)^{n-1}$ and $|U|\geq K_n|I|(\sup f)^{n-1}$ (the latter is a consequence of the concavity of $f$).
\end{proof}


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


### Operation 18: add `new:initial-broad-scale` (Lemma N4.3)

Submitter's reason (a hint, never evidence): Graininit

New lemma, label `findingBroadScale`, printed as Lemma N4.3.

[NEW a23469f8bf7c5524d]
\label{findingBroadScale}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement with a balanced partitioning $\rho$-cover relative to which it is broad with subpower error, for $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.

[NEW ad21a3e72174a1f04]
For $\boldsymbol\omega\geq8$, packing gives $\#\tubes\lesssim\delta^{-4}$ and the volume bound. Otherwise Corollary \ref{coveringTubesBroadCor} gives $\lessapprox_\delta\rho^{-\boldsymbol\beta}$ active parents per point. In one parent their tubes through a point pack in $O((\rho/\delta)^2)$ directional cells with bounded repetition. For $\rho<\delta^{1-\boldsymbol\omega/100}$ integrate this multiplicity bound, using $\boldsymbol\beta\leq\boldsymbol\omega/100$ and subpower mass retention.


### Operation 19: add `new:initial-grain-data` (Lemma N4.4)

Submitter's reason (a hint, never evidence): Graininit

New lemma, label `existsTwoScaleGrainsLem`, printed as Lemma N4.4.

[NEW ae5f62c7581dc75b4]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$ assume $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For every $\eps>0$ there are $\alpha,\eta,\kappa>0$ so that, for a $\delta^\eta$-dense input $(\tubes,Y)_\delta$ with $\CKT,\FS\leq\delta^{-\eta}$, either (A) the volume bound \eqref{volumeLowerBoundConclusionA} holds, or (C) a $\delta^\eps$ refinement, a cover and grains meet the input conditions of the three moves in Section \ref{movesParallelStructureSec}, with tolerance $\eps$ and $a=\delta$.

[NEW a74fe403bda098131]
The slab test on one tube gives $(\#\tubes)\delta\gtrsim\delta^\eta$, so the volume alternative in Lemma \ref{findingBroadScale} gives (A) for small $\alpha,\eta$. Otherwise failure of (A) gives volume at most $O(\kappa)\delta^{\boldsymbol\omega-\alpha-\boldsymbol\sigma\eta}(\#\tubes)|T|$. Broad extraction retains $\gtrapprox_\delta\delta^\eta$ of the population by mass. Apply Corollary \ref{grainsDecompFromBroadCor} with tolerance $\eps'<\min(\eps/3,\boldsymbol\omega/4)$, taking $\eta$ smaller than its density and broadness tolerance. Its output is (C): convex constants decrease and the slab constant costs at most the inverse population fraction. At bounded-below scales one average shading and packing give (A).


### Operation 20: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Graininit

Removed by this operation (1 blocks):

[REMOVED b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### Operation 21: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Graininit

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


### Operation 22: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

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

[NEW a4efacf47ad351a81]
Apply Lemma \ref{unsaturatedGrainMask} with $t<\eps_1(\boldsymbol\omega+\boldsymbol\sigma)/10$, and choose $\alpha<t/2$. Bounded-below $\delta$ follows from one shading and packing upon decreasing the constant in (A). Unless (A) holds, let $E$ be the mask. It retains at least $99/100$ of the fine incidence mass. Start all refinements on $E$. By the common multiplicity and disjointness in Definition \ref{twoScaleGrainsDecomp}, this retains a constant fraction of grain mass as well and at every retained point all the original incident fine tubes remain.

[NEW a6fb05a557bd43d8b]
If $a>\delta^{1-\eps_1}$, test each original grain at radius $\delta^{1-\eps_1}$. The mask gives total grain mass $O(\delta^{\eps_1(\boldsymbol\omega+\boldsymbol\sigma)-t})\sum_P|P|$, contradicting the retained density. Hence
\begin{equation}\label{aAlmostDelta}
a\leq\delta^{1-\eps_1}.
\end{equation}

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

[NEW a973fda6c37c70dd6]
Let $Y^\prime\subset Y_1$ retain half its incidence mass. Put $h=\min(1,\tilde c)$. On each tube discard longitudinal pieces of length at most $h/10$ having mass below $\delta^{2\eta}h\delta^2$. A partition with $O(1/h)$ pieces per tube loses $O(\delta^{2\eta}(\#\tubes)|T|)$ mass. Call the surviving incidences regular. The original multiplicity $\mu_0$ and grain density give $\sum_P|P|\lesssim\delta^{-\eta}\mu_0^{-1}\sum_T|Y(T)|$. Each regular incidence lies in one grain shading in its parent. Some grain $P$ therefore gets regular mass $\gtrapprox_\delta\delta^\eta\mu_0|P|$. Each tube contributes $O(c\delta^2)$, so there are $\gtrapprox_\delta\delta^\eta\mu_{\operatorname{fine}}ab/\delta^2$ such tubes, using $\mu_{\operatorname{fine}}\lesssim\mu_0$. These form $\mathcal H$ and exit $P$ through its long ends by Definition \ref{twoScaleGrainsDecomp}. Their normal slopes are $O(a/c)$, so they lie in one slab of that width. The slab test and unit-ball convex test give $\#\mathcal H\lesssim\delta^{-\eta}(a/c)\#\tubes\lesssim\delta^{-2\eta}a/(c\delta^2)$. Thus $\rho c^2\lessapprox_\delta\delta^{-3\eta}\mu_{\operatorname{fine}}^{-1}$. By \eqref{muFineIsBig} and $\rho>\delta^{\boldsymbol\omega/100}$ we have $c\leq\delta^{\boldsymbol\omega/3}$ for small $\eta,\delta$, hence $h=\tilde c$. The ball $B$ of radius $\tilde c/4$ centered at $P$ contains the longitudinal piece of every incidence counted in $P$, since $c=o(\tilde c)$ and $\delta=o(\tilde c)$. Thus each $T\in\mathcal H$ contributes at least $\delta^{2\eta}\tilde c\delta^2$ of $Y^\prime(T)$ inside $B$. Summing gives $\gtrapprox_\delta\delta^{3\eta+\boldsymbol\omega/100}\mu_{\operatorname{fine}} a\rho\tilde c^2\geq\delta^{-\boldsymbol\omega/2}a\rho\tilde c^2$ by \eqref{muFineIsBig}. Center the candidate extensions longitudinally at $P$'s center, so these pieces lie between their end planes.

[b0454]
We claim that by pigeonholing, we can select a prism $P^\dag\supset P$ (the larger prism on the right side of Figure \ref{longThinSlabFig}) of dimensions $2a\times 2\rho\tilde c\times\tilde c$ so that
\begin{equation}\label{lotsOfMassInsidePDag}
\sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}}|P^\dag  \cap Y'(T)| \gtrsim \delta^{2\eta} \sum_{\substack{T\in \mathcal{H}\\ T\ \textrm{long end}\ P^\dag}} |P^{\dag}\cap T|  \gtrsim \delta^{-\frac{1}{4}\boldsymbol{\omega}}|P^\dag|,
\end{equation}
where ``$T\ \textrm{long end}\ P^\dag$'' means that $T$ exits $P^\dag$ through its long ends.

[b0455]
To verify this claim, note that for each tube $T\in \mathcal{H},$ there exists at least one $a\times \rho\tilde c\times\tilde c$ prism $P^\dag$ so that $T$ exits $P^\dag$ through its long end. On the other hand, there are only $\lesssim (\tilde c/c)^2 = \delta^{-\frac{1}{50}\boldsymbol{\omega}}$ essentially distinct prisms of dimensions $a\times \rho\tilde c\times\tilde c$ that contain $P$. The result now follows from pigeonholing. (Note that if $T$ exits a prism $P_1^\dag$ through its long ends, and if $P_2^\dag$ is comparable to $P_1^\dag$, then $T'$ exits the 2-fold thickening of $P_2^\dag$ through its long ends, where the 2-fold thickening is the prism obtained by increasing the two smaller dimensions of $P_2^\dag$ by a factor of 2. This is why the dimension of our prisms have increased to  $2a\times 2\rho\tilde c\times\tilde c$ at this step).

[NEW a5895b3afe990d352]
Apply Corollary \ref{coveringTubesBroadCor} only to the exiting family in \eqref{lotsOfMassInsidePDag}, shading each tube by $P^\dagger\cap Y'(T)$. Write $\mathcal H'$, $Y_{P^\dagger}$ and $\tubes_{\tilde\rho}^{\mathcal H}$ for its output at radius $\tilde\rho$. Its incidence mass $I$ retains a subpower share of the exiting input mass. Since each input tube exits, its intersection has volume comparable to $\tilde c\delta^2$. Thus \eqref{lotsOfMassInsidePDag} gives both $I\gtrapprox_\delta\delta^{-\boldsymbol\omega/4}|P^\dagger|$ and
\begin{equation}\label{mostMassPreservedInTildeHPrime}
I\gtrapprox_\delta\delta^{2\eta}\tilde c\delta^2(\#\mathcal H').
\end{equation}

[NEW a30c42dcf103faa78]
At a point each parent contributes $O((\tilde\rho/\delta)^2)$ tubes by directional packing at scale $\delta$. The covering corollary gives $\lessapprox_\delta \tilde\rho^{-\boldsymbol\beta}$ active parents. When $\boldsymbol\omega\ge4$, the unit-ball convex test and density give (A) from one shading. Otherwise, if $\tilde\rho<\delta^{1-\boldsymbol\omega/100}$, the product of the two counts is at most $\lessapprox_\delta\delta^{-3\boldsymbol\omega/100}$ using $\boldsymbol\beta\le\boldsymbol\omega/100$. Its integral on $P^\dagger$ contradicts the lower bound on $I$. Hence $\tilde\rho\ge\delta^{1-\boldsymbol\omega/100}$.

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

[b0462]
\medskip

[b0463]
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

[b0464]
We will now iteratively apply the argument from Step 3. We begin by setting $(\tubes,Y')=(\tubes,Y_1)$ and $\tilde{\mathcal{P}}_0=\emptyset$. As long as $\sum |Y'(T)|\geq\frac{1}{2}\sum |Y_1(T)|$, we proceed as follows:
\begin{itemize}
\item  Apply the argument from Step 3.
\item Place the prism $\tilde P$ located in Step 3 into the multiset $\tilde{\mathcal{P}}_0$ (i.e. if the prism is already present, then we add another copy).
\item For each $T\in\tubes_{\tilde P}$, replace the shading $Y'(T)$ with $Y'(T)\backslash Y_{\tilde P}(T)$.
\end{itemize}
We repeat the above steps until $\sum |Y'(T)|<\frac{1}{2}\sum |Y_1(T)|$, at which point we halt.

[b0465]
Let us examine the output from the above procedure. First, we have
\begin{equation}\label{massBdTildeP}
\sum_{\tilde P\in\tilde{\mathcal{P}}_0}\sum_{T\in\tubes_{\tilde P}} |Y_{\tilde P}(T)| \geq\frac{1}{2}\sum_{T\in\tubes}|Y_1(T)|\gtrapprox_\delta \sum_{T\in\tubes}|Y(T)|.
\end{equation}

[b0466]
After dyadic pigeonholing, we can select a multiset $\tilde{\mathcal{P}}_1\subset \tilde{\mathcal{P}}_0$ so that each $\tilde P\in \tilde{\mathcal{P}}_1$ has a common value of $\tilde\rho$ (up to a factor of 2). Abusing notation slightly, we will denote this value by $\tilde\rho$. We will choose $\tilde{\mathcal{P}}_1$ so that the bound \eqref{massBdTildeP} (the first and final terms) remains true with $\tilde{\mathcal{P}}_1$ in place of $\tilde{\mathcal{P}}_0$.

[b0467]
For each $T\in\tubes_1$, define $Y_2(T) = \bigcup_{\tilde P} Y_{\tilde P}(T)$, where the union is taken over those $\tilde P\in\tilde{\mathcal P}_1$ with $T\in\tubes_{\tilde P}$. For notational consistency, define $\tubes_2=\tubes_1$. Then $(\tubes_2,Y_2)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$.

[b0468]
\medskip

[b0469]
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

[b0473]
Note that Item (b) above continues to hold for our newly constructed prisms and their associated shading. Crucially, Item (c) also continues to hold; this follows from Lemma \ref{broadnessUnion} (a union of sets of broad vectors is broad).  More specifically, the sets of broad vectors through each point are disjoint because in Step 4, for each $T\in \tubes_{\tilde{P}}$, we have replaced the shading $Y'(T)$ with $Y'(T)\setminus Y_{\tilde{P}}(T)$, so through each point $x$, there is  at most one  $\tilde{P}$ such that $x\in Y_{\tilde{P}}(T)$.  Since the sets are disjoint, their union is a set instead of multi-set, so Lemma~\ref{broadnessUnion} implies that the union (as a set)  of sets of broad vectors is broad.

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

[b0486]
The pair $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ and $(\tubes_5,Y_5)_\delta$ now satisfy Items (i), (ii), and (iv) from Definition \ref{twoScaleGrainsDecomp}. Items (i) and (ii) are immediate. We can verify Item (iv) as follows: If $T$ and $\tilde P$ are associated to a common $\rho$ tube, and if $Y_5(T)\cap Y_5(\tilde P)\neq\emptyset$, then we must have $T\in\tubes_4\cap\tubes_{\tilde P}$, and hence we have that $T$ exits $\tilde P$ through its long end, and also $Y_5(T)\cap\tilde P\subset Y_5(\tilde P)$ (this follows from the definition of the shading $Y_5$ from \eqref{defnOfY5Shading}), as desired.

[b0487]
It remains to obtain Item (iii) from Definition \ref{twoScaleGrainsDecomp}. By dyadic pigeonholing, there is a number $\mu$; a set $\tubes_{\tilde\rho}'$; and an $\approx_\delta1$ refinement $(\tubes_6,Y_6)_\delta$ of $(\tubes_5,Y_5)_\delta$ so that the following holds:
\begin{itemize}
	\item $\tubes_{\tilde\rho}'$ is a balanced partitioning cover of $\tubes_6$.
	\item For each $T_{\tilde\rho}\in\tubes_{\tilde\rho}'$ and each $x\in\bigcup_{T\in\tubes_6[T_{\tilde\rho}]}Y_6(T)$, we have $\#\big((\tubes_6[T_{\tilde\rho}])_{Y_6}(x)\big)\sim\mu$.
\end{itemize}

[b0488]
Let $\tilde{\mathcal{P}}_6 = \bigcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}'}(\tilde{\mathcal{P}}_5)_{T_{\tilde\rho}}$ and let $Y_6(\tilde P)\subset Y_5(\tilde P)$ be the shading so that \eqref{unionShadingY4EqualsY5} continues to hold with $(\tubes_6,Y_6)_\delta$ in place of  $(\tubes_5,Y_5)_\delta$, and $(\tilde{\mathcal{P}}_6,Y_6)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ in place of $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$.

[NEW a5cdc50ce61e4388a]
Choose the mesh radius $\tau_i\le\tilde\rho\le\delta^{-\eps_1}\tau_i$. An old $\tau_i$ parent sharing a fine tube with a new parent $R$ lies in $N_{100\tilde\rho}(R)$ by endpoint comparison. Thus at each point of the $Y_5$ union in $R$, some such old parent supplies $\gtrsim\mu_i$ incidences from $Y_1$ inside that enlargement. No original fine tube is in two such enlargements by Step 6. Disjointness of the $Y_5$ grain shadings in each parent therefore gives $\sum_P|Y_5(P)|\lesssim\mu_i^{-1}\sum_T|Y_1(T)|$.

[NEW a9dde8ed6825c60c4]
Step 6 gives density $\gtrapprox_\delta\delta^{4\eta+4\eps_1}$ on $\mathcal P_4$, and the coarse refinement to $Y_5$ has mass fraction $\gtrapprox_\delta\delta^{\eps_2}$. Hence $\sum_{P\in\mathcal P_6}|P|\lessapprox_\delta\delta^{-4\eta-4\eps_1-\eps_2}\mu_i^{-1}\sum_T|Y_1(T)|$. At any point in $R$, contributing old parents have phase distance $O(\tilde\rho)$ from $R$. Packing directions and midpoints at scale $\tau_i$ gives $O(\delta^{-5\eps_1})$ such parents, each contributing $O(\mu_i)$ fine incidences. Thus $\mu\lesssim\delta^{-5\eps_1}\mu_i$. The disjoint $Y_6$ union has mass $\gtrapprox_\delta\delta^{\eps_2+5\eps_1}\mu_i^{-1}\sum_T|Y_1(T)|$ by the two fine refinements and Step 4. Their quotient gives density $\gtrapprox_\delta\delta^{4\eta+9\eps_1+2\eps_2}\ge\delta^\eps$, completing (C).

[b0492]
This concludes the proof of Lemma \ref{squareGrainsGetLonger}, except that we must still prove the Claim stated at the beginning of Step 7. We will do this below.

[b0493]
\medskip

[NEW a2c261a3a805f3ef4]
Discard $Y_4$ grain shades below a small constant multiple of the mean density. Then apply Lemma \ref{everySetHasARegularShadingLem} in each parent's coordinates at the normalized short scale and pull back. The resulting $(\tilde{\mathcal P}',Y')$ retains a constant fraction of the mass, with individual density $\gtrapprox_\delta\delta^{4\eta+4\eps_1}$ and regularity in the coordinates of the angle test.

[b0496]
After dyadic pigeonholing, we may suppose there exists a number $\nu$ and a $\gtrapprox_\delta$ refinement $(\tilde{\mathcal P}'',Y'')_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal P}',Y')_{\tilde a \times \tilde\rho\tilde c\times\tilde c}$ so that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$ and each point $x\in \bigcup_{\tilde P\in(\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}}Y''(\tilde P)$, we have
$\#((\tilde{\mathcal{P}}''_{T_{\tilde \rho}})_{Y''}(x))\sim\nu$.

[NEW a36fb0efc08ae9d3f]
Consider
\begin{equation}\label{nuGeqDeltaEps2}
\nu\ge\delta^{-\eps_2}.
\end{equation}
For small $\delta$ put $g=\tilde a/(\tilde\rho\tilde c)$. In parent coordinates their sides are comparable to $g\tilde c,\tilde c,\tilde c$ by the $O(\tilde\rho)$ inclination. At a point, normals in a cap of radius $h\ge g$ occupy $O((h/g)^2)$ cells of radius $g$. In each cell the grains through the point lie in one comparable box, and a fixed vertex grid bounds their essentially distinct count. Thus a cap of radius $c_0\sqrt\nu g$, with small absolute $c_0$, cannot contain all the active normals. Taking it centered at any active grain gives a partner making angle $\gtrsim\sqrt\nu g$.

[NEW a6a86a912ca64a575]
Choose a grain $P_0$ whose $Y''$ density is $\gtrapprox_\delta\delta^{4\eta+4\eps_1}$ by retained grain mass. In its parent coordinates all neighboring $Y'$ shades are regular and have this density by Step 8. The angular bound permits Lemma \ref{OnePrismWithTangentPlanes} with angle comparable to $\sqrt\nu g$ (bounded above by one) and reference shade $Y''(P_0)$. The resulting dense neighborhood pulls back to a convex region containing a ball of radius comparable to $R=\sqrt\nu\tilde a$: its normalized thickening has radius comparable to $R/\tilde\rho$, and the least stretching of the inverse is comparable to $\tilde\rho$. The density of the pulled-back $Y'$ union there is at least $\gtrapprox_\delta\delta^{16\eta+16\eps_1}$.

[NEW a854a6638873b2eae]
Here $R\gtrsim\delta^{1-\eps_2/2}$. All surviving grain shadings lie in $E$, so the mask bound at radius $\delta^{1-\eps_2/8}$ is $O(\delta^{\eps_2(\boldsymbol\omega+\boldsymbol\sigma)/8-t})$. This contradicts the lower bound for $\eps_1$ small compared with $\eps_2(\boldsymbol\omega+\boldsymbol\sigma)$ and small $\eta$. Thus the high-multiplicity case cannot occur unless (A) held earlier.

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


### `bigVolumeOrKatzTaoAllScales` (Lemma 11.2) after this entry, in full

[b0698]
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

[b0699]
\begin{proof}
Let $\eps_1>0$ be a small quantity to be chosen below. Select $N$ sufficiently large so that $(1-\omega/100)^N<\eps$. Apply Lemma \ref{bigVolumeOrFineDivisions} to $(\tubes,Y)_\delta$ with this choice of $N$, with $\eps_1$ in place of $\eps$, and with $\omega,\sigma$ as above. If Conclusion (A) of Lemma \ref{bigVolumeOrFineDivisions} holds, then Conclusion (A) of Lemma \ref{bigVolumeOrKatzTaoAllScales} holds and we are done.

[b0700]
Suppose instead that Conclusion (B) of Lemma \ref{bigVolumeOrFineDivisions} holds. After a harmless refinement we can suppose that each set $\tubes_{\rho_i}$ is a balanced partitioning cover of $\tubes_{\rho_{i+1}}$, and hence $\tubes_{\rho_i}$ is a $2^J\leq\delta^{-\eps}$ balanced partitioning cover of $\tubes'$.

[NEW a60ad8785f2274446]
The first above-factor bound in the sole root gives $\CKT(\tubes_{\rho_1})\leq\delta^{-\eps_1}$ when $J\geq2$. The later below-factor bounds and Lemma \ref{KTWSubMultiplicativeTubes} give $\lesssim_J\delta^{-J\eps_1}$ at each level. For $J=1$ use the input bound with $\eta<\eps$. Take $2^N\eps_1<\eps/2$. The strict mesh exponent and balanced covers then give (B) at small $\delta$. At bounded-below $\delta$ an average shading gives (A) with smaller $\kappa$.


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

[NEW a2430e32e400c7600]
By Item (iii) the retained tubes through each shaded point of a fixed $T_\rho$ belong to one prism of dimensions $s\times t\times1$. Their axes lie in a cap of radius $O(t/\rho)$ after normalizing $T_\rho$, since $t\gtrsim\delta$. The input broadness bounds the retained multiplicity by $O(\delta^{-\eta}(t/\rho)^{\boldsymbol\beta})$ times the original, also when $t\sim\rho$. Integrate and apply (i) to get $t/\rho\gtrapprox_\delta\delta^{(\eps_1+\eta)/\boldsymbol\beta}$. Hence \eqref{WSignificantlySmallerTRho} gives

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


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a828731b51f7698df]
The implication $\cE\Rightarrow\cD$ follows by absorbing the two axiom errors in the loss. Suppose $\cD(\sigma,\omega)$ for $\sigma,\omega>0$. A single average shading gives $\cE(\sigma,2)$ since $m\gtrsim(\#\tubes)|T|$, $\ell\gtrsim1$ and $3\sigma/2\le1$. The infimum $w$ of admissible exponents for $\cE$ is attained, using an admissible exponent within half any prescribed loss. If $w>\omega$, apply Lemma \ref{weakerPropEquivDE} with $t=w-\omega$, then Proposition \ref{EiffF} at a positive improved exponent below $w$, contradicting minimality. This proves the desired implication.

[NEW a937b98ee0c582557]
For $\omega=0$ take positive exponents smaller than half the prescribed loss. For $\sigma=0$, the single-tube slab test gives $(\#\tubes)\delta\gtrsim\delta^\eta$ under $\cD$ hypotheses, so $\cD(0,\omega)$ gives $\cD(\sigma,\omega)$ for all positive $\sigma\le2/3$ with a smaller input exponent. The resulting $\cE(\sigma,\omega)$ gives $\cE(0,\omega)$ by taking $\sigma$ small relative to the loss: the bracket in Definition \ref{defnCDE} is $O(\delta^{-5})$ by the volume floor in positive slab tests and tube packing.


### `ellipsoidLem` (Lemma 4.9) after this entry, in full

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

[NEW abf633c8dda06e5e4]
Take a John ellipsoid $E$ of $U$ and let $w$ be its half-width normal to $H$. Every section of $nE$ parallel to $H$ has area $O_n(|E|/w)$, by affine change of variables from a ball. Since $E\subset U\subset nE$, this gives $t\lesssim_n s/w$. The projection of $U$ has length at most $2nw$ and meets the interval of radius $s$ about $H$, so the claimed containment follows.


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

[NEW a33b0d7a7123e6afa]
Set $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\min(\zeta/2,1))$. Packing gives (A) at bounded-below $\delta$. Otherwise assume (A) fails and initialize by Lemma \ref{existsTwoScaleGrainsLem}. The single-tube slab test and the cumulative population loss bound the original union by $\delta^{\omega/2}$ times the current tube volume. When $c<\delta^{\zeta/2}(\rho/\delta)\#\tubes_\rho/\#\tubes_{\rm current}$, use Corollary \ref{grainsDecompFromBroadCor} with a small fraction of the next tolerance. Its length is at least $\delta^{-\zeta/3}c$ at the same $\rho$. Balance the inherited partition by whole-parent dyadic selection and restart. Density and broadness come from the corollary, and the slab error grows at most inversely with the retained population.

[NEW a872a9d1bf45610c3]
Apply Lemmas \ref{squareGrainsGetLonger} and \ref{WiderGrainsSmallCKT} in order. Restart on (C). An (A) contradicts the assumed bound after prior losses. Two (B) outputs preserve dimensions and give the scale and local count bounds within the $\zeta/2$ length slack.

[NEW a9696a0b868d8e5dc]
For $s=\min(\zeta/3,\omega/100)$ the potential $\rho c^{2/s}\in[\delta^{1+2/s},1]$ gains at least $\delta^{-1}$ on a length reset or Move 2 restart, and $\delta^{-\boldsymbol\zeta/1000}$ on a Move 3 restart. Choose more tolerances than this bounds the applications, and choose them backwards for the next hypotheses and volume gains with sum below $\zeta/2$, reserving the last for slab factoring. Take the input exponent smaller than the initial tolerance requires, and use $(\tubes',Y')_\delta$, $\tubes_\rho$, $(\mathcal G,Y)_{a\times b\times c}$ for the final triple.

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.


## Obligations

### O-patch:squareGrainsGetLonger

Is the proof of `squareGrainsGetLonger` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:weighted-transverse-prisms

Is the proof of the new unit `new:weighted-transverse-prisms` (operation above) a complete and correct proof of its statement?

### O-proof:new:transverse-prism-family

Is the proof of the new unit `new:transverse-prism-family` (operation above) a complete and correct proof of its statement?

### O-patch:bigVolumeOrKatzTaoAllScales

Is the proof of `bigVolumeOrKatzTaoAllScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:ellipsoidLem

Is the proof of `ellipsoidLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:initial-broad-scale

Is the proof of the new unit `new:initial-broad-scale` (operation above) a complete and correct proof of its statement?

### O-proof:new:initial-grain-data

Is the proof of the new unit `new:initial-grain-data` (operation above) a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a32d83d75dace5725 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

Old text of `OnePrismWithTangentPlanes`:

[REMOVED b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}

New text of `OnePrismWithTangentPlanes`:

[NEW a32d83d75dace5725]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Assume also $Y_0(P_0)\subset\bigcup_{P\in\mathcal P}Y(P)$. Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismsWithTangentPlanes`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `prismsWithTangentPlanes`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a32d83d75dace5725 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0167]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.45]{prisms_fill_out_tube_good}
 \put (90,32) {$P_0$}
 \put (-5,27) {$N_{b\theta}(P_0)$}
\end{overpic}
\caption{The geometry of Lemma \ref{OnePrismWithTangentPlanes}.
For each $x\in Y_0(P_0)$, there is a prism (red) from $\mathcal{P}$ that intersects $P_0$ at $x$ at angle at least $\theta_{\operatorname{min}}$. For clarify, only two such prisms have been drawn. The union of these (red) prisms fills out a large fraction of every $b$-ball centered at a point of $P_0$.}
\label{prismsFillOutTubeFig}
\end{figure}


### O-ref:OnePrismWithTangentPlanes@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a32d83d75dace5725 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `nbhdMostlyFull`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `nbhdMostlyFull`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a32d83d75dace5725 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a32d83d75dace5725 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:findingBroadScale@b0367

The kept passage below (block b0367 of `frame:7.2`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block a23469f8bf7c5524d of `new:initial-broad-scale`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a23469f8bf7c5524d]
\label{findingBroadScale}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement with a balanced partitioning $\rho$-cover relative to which it is broad with subpower error, for $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.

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


### O-ref:findingBroadScale@b0397

The kept passage below (block b0397 of `frame:7.3`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block a23469f8bf7c5524d of `new:initial-broad-scale`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingBroadScale`: printed under the first obligation for this label.)

Kept passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-ref:existsTwoScaleGrainsLem@b0399

The kept passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block ae5f62c7581dc75b4 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ae5f62c7581dc75b4]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$ assume $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For every $\eps>0$ there are $\alpha,\eta,\kappa>0$ so that, for a $\delta^\eta$-dense input $(\tubes,Y)_\delta$ with $\CKT,\FS\leq\delta^{-\eta}$, either (A) the volume bound \eqref{volumeLowerBoundConclusionA} holds, or (C) a $\delta^\eps$ refinement, a cover and grains meet the input conditions of the three moves in Section \ref{movesParallelStructureSec}, with tolerance $\eps$ and $a=\delta$.

Kept passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-ref:existsTwoScaleGrainsLem@b0400

The kept passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block ae5f62c7581dc75b4 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-ref:existsTwoScaleGrainsLem@b0402

The kept passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block ae5f62c7581dc75b4 of `new:initial-grain-data`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


### O-ref:mostMassPreservedInTildeHPrime@b0460

The kept passage below (block b0460 of `squareGrainsGetLonger`) refers to `mostMassPreservedInTildeHPrime`. That label was defined by text this entry removes and is now defined by the new block a5895b3afe990d352 of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

Old text of `mostMassPreservedInTildeHPrime`:

[REMOVED b0457]
Note that $Y_{P^{\dag}}(T)\subset P^\dag\cap Y'(T),$
and the latter set is contained in a tube segment of dimensions comparable to $\delta\times\delta\times \tilde c$. In particular, $Y_{P^{\dag}}(T)$ is \emph{not} a $\delta^{O(\eta)}$ dense shading of $T$. However, Corollary \ref{coveringTubesBroadCor} guarantees that the shadings are ``relatively'' dense inside $T\cap P^\dag$, thus
\begin{equation}\label{mostMassPreservedInTildeHPrime}
\sum_{T\in\mathcal{H}'}|Y_{P^{\dag}}(T)|\gtrapprox_\delta \delta^{2\eta}\tilde c\delta^2(\#\mathcal{H}').
\end{equation}

New text of `mostMassPreservedInTildeHPrime`:

[NEW a5895b3afe990d352]
Apply Corollary \ref{coveringTubesBroadCor} only to the exiting family in \eqref{lotsOfMassInsidePDag}, shading each tube by $P^\dagger\cap Y'(T)$. Write $\mathcal H'$, $Y_{P^\dagger}$ and $\tubes_{\tilde\rho}^{\mathcal H}$ for its output at radius $\tilde\rho$. Its incidence mass $I$ retains a subpower share of the exiting input mass. Since each input tube exits, its intersection has volume comparable to $\tilde c\delta^2$. Thus \eqref{lotsOfMassInsidePDag} gives both $I\gtrapprox_\delta\delta^{-\boldsymbol\omega/4}|P^\dagger|$ and
\begin{equation}\label{mostMassPreservedInTildeHPrime}
I\gtrapprox_\delta\delta^{2\eta}\tilde c\delta^2(\#\mathcal H').
\end{equation}

Kept passage:

[b0460]
By \eqref{mostMassPreservedInTildeHPrime} and pigeonholing, we can select $T_1\in\mathcal{H}'$ with $|Y_{P^\dag}(T_1)|\gtrapprox_\delta  \delta^{2\eta}\tilde c\delta^2$. Let $ T_{\tilde\rho}\in\tubes_{\tilde\rho}^{\mathcal{H}}$ be the (unique) $\tilde\rho$ tube with $T_1\in\mathcal{H}'[T_{\tilde\rho}]$. For each $x\in Y_{P^\dag}(T_1)$, the directions of the tubes in $\mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ are broad with error $\lessapprox_\delta 1$ inside the $\tilde\rho$ cap centered at $\dir(T_{\tilde\rho})$. In particular, the intersection of each of these tubes with $P^\dag$ is contained in $P^\dag\cap N_{\tilde\rho\tilde c}(T_1)$; the latter set is contained in a $2a\times \tilde\rho\tilde c\times\tilde c$ prism; call this prism $\tilde P$---this is the green prism in Figure \ref{longThinSlabFig}. Note that since each $T\in\mathcal{H}'$ exits $P^\dag$ through its long ends, each of the tubes $T\in \mathcal{H}'[T_{\tilde\rho}]_{Y_{P^\dag}}(x)$ described above exit $\tilde P$ through its long ends.


### O-ref:nuGeqDeltaEps2@b0500

The kept passage below (block b0500 of `squareGrainsGetLonger`) refers to `nuGeqDeltaEps2`. That label was defined by text this entry removes and is now defined by the new block a36fb0efc08ae9d3f of `squareGrainsGetLonger`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a36fb0efc08ae9d3f]
Consider
\begin{equation}\label{nuGeqDeltaEps2}
\nu\ge\delta^{-\eps_2}.
\end{equation}
For small $\delta$ put $g=\tilde a/(\tilde\rho\tilde c)$. In parent coordinates their sides are comparable to $g\tilde c,\tilde c,\tilde c$ by the $O(\tilde\rho)$ inclination. At a point, normals in a cap of radius $h\ge g$ occupy $O((h/g)^2)$ cells of radius $g$. In each cell the grains through the point lie in one comparable box, and a fixed vertex grid bounds their essentially distinct count. Thus a cap of radius $c_0\sqrt\nu g$, with small absolute $c_0$, cannot contain all the active normals. Taking it centered at any active grain gives a partner making angle $\gtrsim\sqrt\nu g$.

Kept passage:

[b0500]
Finally, we will consider the case where \eqref{nuGeqDeltaEps2} fails, i.e.
\begin{equation}\label{nuLeqDeltaEps2}
\nu \leq \delta^{-\eps_2}.
\end{equation}
This means that for each $T_{\tilde\rho}\in\tubes_{\tilde\rho}$, the sets $\{Y''(\tilde P)\colon \tilde P \in (\tilde{\mathcal{P}}'')_{T_{\tilde \rho}}\}$ are $\leq \delta^{-\eps_2}$ overlapping. By pigeonholing, we can select a refinement $(\tilde{\mathcal{P}}_5,Y_5)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ of $(\tilde{\mathcal{P}}_4,Y_4)_{\tilde a\times\tilde\rho\tilde c\times\tilde c}$ satisfying the four Items listed in Step 7.
\end{proof}


### O-ref:OnePrismWithTangentPlanes@b0513

The kept passage below (block b0513 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a32d83d75dace5725 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
\end{equation}


### O-ref:OnePrismWithTangentPlanes@a40728cc818438440

The kept passage below (block a40728cc818438440 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a32d83d75dace5725 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[a40728cc818438440]
Apply the mask bound at radius $\delta^{1-\eps_1}$ to $N_{b\theta_0}(P_0)$, with inradius $\gtrsim b\theta_0\gtrsim\delta^{1-K\eps_1}$. The $Y_2$ union is in $E$, so its density there is $O(\delta^{\eps_1(\boldsymbol\omega+\boldsymbol\sigma)-\chi})$. Lemma \ref{OnePrismWithTangentPlanes} at a fixed small multiple of $\theta_0$ gives density $\gtrapprox_\delta\delta^{8\eta}$ in a comparable subneighborhood for that union, contradicting the upper bound. Henceforth shaded pairs have angle $O(A)$.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`KTWSubMultiplicativeTubes` is defined in block b0133 of `KTWSubMultiplicativeTubes` (Lemma 4.12), statement:

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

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

`defnCDE` is defined in block b0018 of `frame:1.2` (Section 1.2), fixed:

[b0018]
\begin{defn}\label{defnCDE}
Let $\sigma, \omega \geq 0$.
\begin{itemize}
\item We say that \emph{Assertion $\cD(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa ,\eta>0$ such that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense and obey the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error at most $\delta^{-\eta}$. Then
\begin{equation}\label{defnCDEqn}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\omega+\eps}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{equation}



\item  We say that \emph{Assertion $\cE(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa,\eta>0$ such that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense. Then
\begin{equation}\label{defnCEEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\omega+\eps}m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where  $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{itemize}
\end{defn}

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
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

`regularShading` is defined in block b0162 of `frame:5.1` (Section 5.1), fixed:

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}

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

`unsaturatedGrainMask` is defined in block ac99f8f34ba01e322 of `new:unsaturated-grain-mask` (Lemma N2.4), statement:

[ac99f8f34ba01e322]
\label{unsaturatedGrainMask}
Fix $0<\sigma\leq2/3$, $\omega>0$ and $0<t<1$, and assume $\cE(\sigma,\omega)$. For sufficiently small $\eta,\delta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$, and $u=|T|$. Either $|U|\geq\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or a measurable set $E\subset U$ retains at least $99/100$ of the shaded incidence mass. For every bounded convex $K$ with inradius at least a fixed multiple of $r\in[\delta,1]$, this set satisfies
\[
|K\cap E|\lesssim\delta^{-t}(\delta/r)^{\omega+\sigma}|K|.
\]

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

`weakerPropEquivDE` is defined in block b0262 of `weakerPropEquivDE` (Lemma 6.4), statement:

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

## Statements the kept paragraphs of the patched proofs cite

`broadnessUnion`, block b0360 of `broadnessUnion` (Lemma 7.12):

[b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}

`bigVolumeOrFineDivisions`, block b0683 of `bigVolumeOrFineDivisions` (Lemma 11.1):

[b0683]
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
