# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Grain widening
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state aa36ee5a98cfaaa9dae46edfde3a111b6a6a3bb5697934f0da7e0de3f8d77ad5 (depth 1), 4402 lines, 82 pages
- resulting state: 91d353f26284fe81bafb6a54aae65a18a888ac76a2ad64eae38fa01fadfaa7c9 (depth 2), 4062 lines, 76 pages
- cut: 340 lines (an entry must cut at least 54, one page)
- obligations: 11

## Operations

### Operation 1: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Thin band

Removed by this operation (9 blocks):

[REMOVED b0580]
After dyadic pigeonholing and refining the set $\mathcal{X}$, we can suppose that the scale $\tilde\rho$ from Corollary \ref{coveringTubesBroadCor} is the same for each prism $X$. We claim that
\begin{equation}\label{tildeRhoBig}
\tilde\rho\gtrapprox_\delta \delta^{-\boldsymbol{\zeta}/200}\rho.
\end{equation}
To verify this claim, observe that for each $X\in\mathcal{X}$, the sets $\{\tilde Y'(\tilde T)\colon \tilde T\in\tilde\tubes_X'\}$ are $\lessapprox_\delta (\tau'/\tilde\rho)^{\boldsymbol{\beta}}(\tilde\rho/\rho)$ overlapping. This is because the tubes from $\tilde\tubes'_X$ whose shadings pass through a common point $x$ must point in directions confined to a $\rho\times \tau'$ region in the unit sphere $S^2\subset \RR^3$ (we identify $S^2$ with the set of directions of tubes in $\RR^3$). Since these tubes are essentially distinct and pass through a common point, they must point in $\rho$ separated directions. Thus at most $\rho/\tilde\rho$ tubes can point in directions confined to a $\rho\times \tilde\rho$ region in $S^2$ (this corresponds to those $\rho$ tubes contained in a single $\tilde\rho$ tube), and at most $(\tau'/\tilde\rho)^{\boldsymbol{\beta}}$ distinct $\tilde\rho$ tubes can contribute to the count. This implies that
\[
\Big|\bigcup_{\tilde T\in\tilde\tubes'_X}\tilde Y'(\tilde T)\Big|
\gtrapprox_\delta
\Big(\frac{\tilde\rho}{\tau'}\Big)^{\boldsymbol{\beta}}\Big(\frac{\rho}{\tilde\rho}\Big)\sum_{\tilde T\in\tilde\tubes'_X}|\tilde Y'(\tilde T)|
\geq \delta^{-\boldsymbol{\zeta}/200}\Big(\frac{\rho}{\tilde\rho}\Big)|X|,
\]
where the second inequality used \eqref{TooMuchOverlap} and $\boldsymbol{\beta}< \boldsymbol{\zeta}/200$. Since the set on the LHS is contained in $X$, we obtain \eqref{tildeRhoBig}, as claimed.

[REMOVED b0581]
Next, for each prism $X\in\mathcal{X}$ there exists a set $\{U\}$ of essentially distinct $\rho\times\tilde\rho\times 1$ prisms, each of which are contained in $X$, so that these sets form a partitioning cover of $\tilde\tubes_X'$, and for each such $U$, the pair $(\tilde\tubes_X'[U],\tilde Y')_{\rho}$ is broad with error $\lessapprox_\delta 1$ relative to the cap of diameter $\tilde\rho$ centered at the point $\dir(U)$. See Figure \ref{breakXIntoUFig}.

[REMOVED b0582]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.5]{breakXIntroU}
 \put (35,3) {$\delta^{-\frac{\zeta}{20}}\rho$}
 \put (55,10) {$\tilde\rho$}
 \put (73,12) {$\rho$}
 \put (47,96) {$\rho$}
 \put (81,53) {$1$}
\end{overpic}
\caption{We find a set of $\rho\times\tilde\rho\times 1$ prisms (blue) inside $X$ (black prism), which forms a partitioning cover of  $\tilde\tubes_X'$
 (red lines). A typical pair of tubes from  $\tilde\tubes_X'$ inside a common (blue) $\rho\times\tilde\rho\times 1$ prism intersect at angle roughly $\tilde\rho$.}
\label{breakXIntoUFig}
\end{figure}

[REMOVED b0583]
For each such prism $U$, define
\[
Y(U) = \bigcup_{\tilde T\in\tilde\tubes_X'[U]}\tilde Y'(\tilde T).
\]
Then a Cordoba-style $L^2$ argument shows that for each prism $U$ for which $(\tilde\tubes_X'[U],\tilde Y')_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense (here $\tilde Y'$ denotes the restriction of the shading on $\tilde\tubes_X'$ to $\tilde\tubes_X'[U]$), we have $|Y(U)|\gtrapprox_\delta \delta^{8\eps_2}|U|$. Let $\mathcal{U}$ denote the set of all prisms $U$ for which this holds, as $X$ ranges over the elements of $\mathcal{X}$. Note, however, that the prisms in $\mathcal{U}$ need not be essentially distinct.

[REMOVED b0584]
\medskip

[REMOVED b0585]
\noindent{\bf Step 13}.
Our task in this step is to unwind the various transformations and rescalings from the previous step, and to understand what the prisms $U$ (and their associated shadings $Y(U)$) correspond to in the original space in which the tubes $\tubes$ and prisms $\mathcal{P}$ reside.

[REMOVED b0586]
In Step 12, we fixed a choice of $Z\in\mathcal{Z}$ and $W\in\mathcal{W}_Z$.  Recall that $\tilde \tubes$ comes from $(\mathcal{P}_5\langle Z \rangle )^Z$, and is a set of $\rho \times \rho \times 1$-tubes. We obtained a set $\mathcal{U}=\mathcal{U}_{W,Z}$ of $\rho\times\tilde{\rho}\times 1$ prisms (this $\mathcal{U}$ is different from the set $\mathcal{U}$ in Step 3, the latter $\mathcal{U}$ was defined to introduce $\mathcal{Z}$ and only appeared within Step 3),  and a shading $Y(U)$ on these prisms. These prisms are contained inside $W$. Undoing the linear transformation $\phi_Z$, we have a set $\phi_Z^{-1}(\mathcal{U}_{W,Z})$ of prisms.  After pigeonholing, we may assume that these prisms are of dimensions $\tilde a\times \tilde b\times c$, for some $\tilde a\geq a$ and $\tilde b\geq b$. Since the linear transformation $\phi_Z$ distorts volume by a factor of  $(a/\rho) c^2$, we have that  $(\tilde a \tilde b) = a c \tilde{\rho}$. The dimensions $\tilde a, \tilde b$ depend on the choice of $W$ and $Z$, but after pigeonholing, we may suppose that these values are the same (up to a factor of 2) for all $Z\in\mathcal{Z}$ and all $W\in\mathcal{W}_Z$. We claim (provided $\eps_2$ is chosen sufficiently small compared to $\eps_3$)  that either
\begin{equation}\label{aPrimeSmall}
\tilde a\leq \delta^{-\eps_3}a,
\end{equation}
or else Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds (provided $\alpha$ is chosen sufficiently small, depending on $\eps_3$). The argument is identical to the argument in Step 1 of Lemma \ref{squareGrainsGetLonger}; we refer the reader there for details.

[REMOVED b0587]
Henceforth we shall assume that \eqref{aPrimeSmall} holds. Abusing notation, we will re-define $\tilde\rho = \tilde b/c$; this re-definition might decrease the value of $\tilde\rho$ by as much as $\delta^{\eps_3}$, and \eqref{tildeRhoBig} might be weakened to $\tilde\rho\geq \delta^{-\boldsymbol{\zeta}/400}\rho$. With this re-definition of $\tilde\rho$, we clearly have $\tilde b=\tilde\rho c$.

[REMOVED b0588]
Let
\[
\mathcal{Q} = \bigcup_{Z\in\mathcal{Z}}\bigcup_{W\in\mathcal{W}_Z}\phi_Z^{-1}(\mathcal{U}_{Z,W}).
\]
For each $Q\in\mathcal{Q}$ of the form $Q =\phi_Z^{-1}(U)$, define the shading $Y(Q)=\phi_Z^{-1}(Y(U))$  and define the set $\mathcal{P}_Q\subset \mathcal{P}[Q]$ as $\phi_Z^{-1} (\tilde\tubes_X'[U])$, where $X$ is the $\rho \times \frac{\tau'}{\theta}\rho \times 1$-prism associated to $U$ (see Step 12). Summarizing our conclusions thus far, we have the following.
\begin{itemize}
	\item Each $Q\in\mathcal{Q}$ is a prism of dimensions $\tilde a\times \tilde b\times c$, with $\tilde b =\tilde\rho c$.
	\item For each $Q\in\mathcal{Q}$, there is a set $\mathcal{P}_Q\subset\mathcal{P}[Q]$. Define $\mathcal{P}'=\bigcup_{Q\in\mathcal{Q}}\mathcal{P}_Q$. There is a shading $Y'(P)\subset Y(P)$, so that $(\mathcal{P}',Y')_{a\times b\times c}$ is a $\gtrapprox_\delta \delta^{2\eps_2}$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$.
	\item Each $Q\in\mathcal{Q}$ has a shading $Y(Q)$ given by
	\[
		Y(Q) = \bigcup_{P\in\mathcal{P}_Q}Y'(P).
	\]
	We have $|Y(Q)|\gtrapprox_\delta\delta^{8\eps_2}|Q|$ for each $Q\in\mathcal{Q}$.
	\item For each $Q\in\mathcal{Q}$ and each $x\in Y(Q)$, the prisms $P\in \mathcal{P}_Q$ with $x\in Y'(P)$ point in directions that are broad with error $\lessapprox_\delta 1$ inside a cap of radius $\tilde b/c$ centered at $\operatorname{dir}(Q)$ (these correspond to the tubes $\tilde\tubes'_X[U]$ and their associated shading, which are broad with error $\lessapprox_\delta 1$ inside the $\rho\times\tilde\rho\times 1$ prism $U$).
	\item The refinement of $(\tubes,Y)_\delta$ induced by the refinement $(\mathcal{P}',Y')_{a\times b\times c}$ of $(\mathcal{P},Y)_{a\times b\times c}$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense. If we denote this refinement by $(\tubes',Y')_\delta$, then (by the definition of being an induced refinement) we have
	\[
		\bigcup_{T\in\tubes'}Y'(T)= \bigcup_{Q\in\mathcal{Q}}Y(Q).
	\]
\end{itemize}


### Operation 2: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Angular counts

Removed by this operation (1 blocks):

[REMOVED b0590]
Fix a prism $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ and a point $x\in Y(Q)$. The set of prisms $P\in\mathcal{P}_Q$ with $x\in Y'(P)$ point in directions that satisfy $\angle(\dir(P),\dir(Q))\leq\tilde\rho$, and this set of directions is $\rho$-separated and broad with error $\lessapprox_\delta 1$ at scales $\geq\rho$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$. For each such $P$ (contained in a $\rho$ tube $T_{\rho}$), the set of tubes $T\in\tubes[T_\rho]$ with $x\in Y'(T)$ are broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ at scales $\geq\delta$, inside a cap of diameter $\rho$ centered at $\dir(P)$. Thus by Lemma \ref{broadnessAcrossScales} (broadness combines across scales) and Items (ii) and (iii) of Definition~\ref{twoScaleGrainsDecomp}, we have that the set of tubes $T\in\tubes'$ associated to the point $x\in Y(Q)$ point in directions that are broad with error $\lessapprox_{\delta}\delta^{-2\eps_2}$ at scales $\geq\delta$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$.


### Operation 3: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assignments

Removed by this operation (4 blocks):

[REMOVED b0551]
\noindent{\bf Step 8.}
Let us analyze \eqref{volumeBdTildeTubesMore}. First, the set on the LHS of \eqref{volumeBdTildeTubesMore} is contained in $W$, which is a prism of dimensions $s\times t\times 1$. Second, the quantities $\eps_3$ and $\boldsymbol{\beta}$ are chosen after $\boldsymbol{\zeta}$ and $\boldsymbol{\sigma}$, so we can select the former quantities to ensure that $\delta^{-2\eps_3+\boldsymbol{\beta}-\boldsymbol{\zeta}\boldsymbol{\sigma}/4}\geq \delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}$.

[REMOVED b0552]
Thus by pigeonholing, we can select a ball $B$ of radius $\theta$ (recall that $\rho\leq \theta\leq s$) with the property that
\begin{equation}\label{bigBallIntersection}
\Big| B \cap \bigcup_{\tilde T\in\tilde\tubes}\tilde Y(T)\Big| \gtrapprox \delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B|.
\end{equation}

[REMOVED b0553]
Recall that at the beginning of Step 4 we fixed a prism $Z\in\mathcal{Z}$. The set of $\rho$ tubes $\tilde \tubes$ are the images of prisms from $\mathcal{P}_3\langle Z\rangle$ under the linear map $\phi_Z$. Let $B^\dag = \phi_Z^{-1}(B)$, where $B$ is the ball described above. Then $B^\dag$ is an ellipsoid of dimensions $\theta \frac{a}{\rho}\times \theta  c\times \theta  c$. By \eqref{bigBallIntersection}, we have
\begin{equation}\label{bigBDagBallEstimate}
\Big| B^\dag \cap \bigcup_{P \in \mathcal{P}_1}Y_1(P)\Big| \gtrapprox \delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}\Big(\frac{\rho}{\theta }\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B^\dag|.
\end{equation}
Let $1\leq i\leq \eps_1^{-1}$ be the index so that $\delta^{i\eps_1}\leq \theta  \frac{a}{\rho}<\delta^{(i-1)\eps_1}$. Such an index exists since $\theta \in [\rho,1]$ and $\delta\leq \frac{a}{\rho}  = \frac{ac}{b}\leq c \leq 1$.   Recall that we defined $\tau_i = \delta^{i\eps_1}$,  so $ \theta  a /\rho \leq \tau_i \delta^{-\eps_1}$ implies  $\rho/\theta \geq  \delta^{\eps_1}  a /\tau_i\geq \delta^{1+\eps_1}/\tau_i $.   Then there exists a ball $B_{\tau_i}$ of radius $\tau_i$,  so that
\begin{equation}\label{lambdaILowerBd}
\lambda_i  \geq \Big|B_{\tau_i}\cap\bigcup_{T\in\tubes_1} Y_1(T)\Big| |B_{\tau_i}|^{-1}
\geq \delta^{3\eps_1-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}}
\geq\delta^{4\eps_1-\boldsymbol{\zeta}\boldsymbol{\sigma}/5} \Big(\frac{\delta}{\tau_i}\Big)^{\boldsymbol{\omega}}\frac{|T|^{\boldsymbol{\sigma}/2}}{|T_{\tau_i}|^{\boldsymbol{\sigma}/2}}.
\end{equation}
Combining \eqref{tubesVolumeBdDensity} and \eqref{lambdaILowerBd}, we conclude that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds, provided we select $\eps_1 \leq  \frac{1}{100}\boldsymbol{\zeta}\boldsymbol{\sigma}$ and select $\alpha$ sufficiently small.

[REMOVED b0554]
This concludes our analysis of the case where \eqref{thetaBig} holds (the analysis of this case began at the start of Step 7). Henceforth we shall suppose that \eqref{thetaBig} fails.


### Operation 4: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Relative radius

Removed by this operation (8 blocks):

[REMOVED b0542]
After pigeonholing, we may suppose that the sets in $\mathcal{V}_{T_\tau}$ have the same dimensions, and furthermore these dimensions are common across all $T_\tau\in\tubes_\tau$. Denote these dimensions $\theta\times\tau'\times 1$. Since $V\subset T_\tau$, we must have $\tau'\leq\tau$. We claim that this inequality is almost tight, in the sense that
\begin{equation}\label{tauPrimeSize}
\delta^{\eps_2/\boldsymbol{\beta}}\tau\lessapprox_\delta \tau' \leq\tau.
\end{equation}
To verify this claim, note that $(\tilde \tubes,\tilde Y)_\rho$ is broad with error $\lessapprox_\delta 1$ relative to the cover $\tubes_\tau$. Since  $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tilde\tubes[T_\tau], \tilde Y)_\rho$, by pigeonholing there is at least one point $x$ for which the tubes in $\tilde\tubes'_{Y'}(x)$ point in directions that are broad with error $\lessapprox_\delta \delta^{-\eps_2}$ inside a cap of radius $\tau$. This means that there are at least two tubes from this set that make an angle $\gtrapprox_\delta \delta^{\eps_2/\boldsymbol{\beta}}\tau$. On the other hand, by \eqref{disjointSetsV} we have that the pair of tubes described above must be contained in a common $\theta\times\tau'\times 1$ prism. This establishes \eqref{tauPrimeSize}.

[REMOVED b0543]
Let $\tilde\tubes'$ be the union of the sets $\tilde\tubes'[T_\tau]$, as $T_\tau$ ranges over the elements of $\tubes_\tau$. Let $\tilde Y'$ be the associated shading on $\tilde\tubes'$ coming from the pairs $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$. Abusing notation, we will rename this pair $(\tilde\tubes,\tilde Y)_\rho$. At this point in the argument, this pair is $\gtrapprox_\delta \delta^{\eta+ \eps_2}\geq \delta^{2\eps_2}$ dense.

[REMOVED b0544]
\medskip

[REMOVED b0545]
\noindent{\bf Step 7.}
We first consider the case where the prisms $\mathcal{V}_{T_\tau}$ from Step 6 are almost tubes, in the sense that
\begin{equation}\label{thetaBig}
\theta\geq \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
If \eqref{thetaBig} is true, then each set $\tilde\tubes^V$ consists of prisms of dimensions $\frac{\rho}{\tau'}\times\frac{\rho}{\theta}\times 1$. The pair $(\tilde\tubes^V,\tilde Y^V)_{\rho/\tau'\times  \rho/\theta \times 1}$ is $\gtrapprox_\delta\delta^{2\eps_2}$ dense. Let us suppose for the moment that
\begin{equation}\label{rhoSmallDeltaSqrtEps2}
\rho\leq\delta^{\sqrt \eps_2}.
\end{equation}
If we select $\eps_2$ sufficiently small so that $\eps_2 \leq \frac{1}{2}\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}$, and hence $\frac{8\eps_2\boldsymbol{\beta}}{\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}-8\eps_2}\leq \frac{16\sqrt\eps_2}{\boldsymbol{\omega}}$, then by \eqref{tauNotTooSmall} and \eqref{tauPrimeSize}, we have $\delta^{2\eps_2}\geq \big(\frac{\rho}{\tau'}\big)^{\frac{32\sqrt{\eps_2}}{\boldsymbol{\omega}}}$.

[REMOVED b0546]
Thus if $\eps_2$ is chosen sufficiently small compared to $\eps_3$ and $\boldsymbol{\omega}$, and if \eqref{rhoSmallDeltaSqrtEps2} is true, then we can apply the estimate $\cF(\boldsymbol{\sigma},\boldsymbol{\omega})$ (recall Definition \ref{defnF} and Remark \ref{discussionOfDRemark}, Situation 3) to estimate the volume of each (rescaled) set $(\tilde\tubes^V,\tilde Y^V)_{\rho/\tau'\times \rho/\theta \times 1}$, with $\eps_3$ in place of $\eps$ and $32\sqrt{\eps_2}/\boldsymbol{\omega}$ in place of $\eta$. This gives the estimate
\begin{equation}\label{volumeBoundTV}
\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y^V(\tilde T^V)\Big| \gtrsim \delta^{\eps_3}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} \tilde m^{-1} (\#\tilde\tubes[V])|\tilde T^V|\Big(\tilde m^{-3/2} \tilde \ell (\#\tilde\tubes[V])|\tilde T^V|^{1/2}\Big)^{-\boldsymbol{\sigma}},
\end{equation}
where we define
\begin{equation}\label{tildeMTildeLDefn}
\tilde m = \CKT(\tilde\tubes[V])\leq \CKT(\tilde\tubes) \leq  m\quad\textrm{and}\quad \tilde\ell = \FS(\tilde\tubes[V])\lesssim \delta^{-\eps_2}.
\end{equation}
(for the first inequality, we used \eqref{tubesInW}). On the other hand, if \eqref{rhoSmallDeltaSqrtEps2} is false, then \eqref{volumeBoundTV} follows from the fact that the LHS of \eqref{volumeBoundTV} is bounded below by the volume of a single shading $|\tilde Y^V(T^V)|$, and we can select a tube with volume
\begin{equation}\label{volumeOfASingleShading}
|\tilde Y^V(T^V)| \gtrapprox \delta^{2\eps_2}|T^V| = \delta^{2\eps_2}\frac{\rho^2}{\tau'\theta} \geq \delta^{2\eps_2}\rho^2\geq \delta^{3\eps_2}\geq\delta^{\eps_3} .
\end{equation}
Since $\sigma \in (0, 2/3]$, by Remark~\ref{rmk: RHSF} and Remark \ref{discussionOfDRemark}, Situation 3,
\begin{equation}\label{complicatedBdBy1}
\tilde m^{-1}(\#\tilde\tubes[V])|\tilde T^V|\Big(\tilde m^{-3/2} \tilde \ell (\#\tilde\tubes[V])|\tilde T^V|^{1/2}\Big)^{-\boldsymbol{\sigma}}
 \lesssim 1.
\end{equation}

[REMOVED b0547]
Combining \eqref{volumeOfASingleShading} and \eqref{complicatedBdBy1} establishes \eqref{volumeBoundTV} in the case where \eqref{rhoSmallDeltaSqrtEps2} is false. We conclude that \eqref{volumeBoundTV} holds, independently of whether \eqref{rhoSmallDeltaSqrtEps2} is true or false.

[REMOVED b0548]
Undoing the scaling $\phi_V$ and substituting the values of $\tilde m$ and $\tilde \ell$ from \eqref{tildeMTildeLDefn}, we have
\begin{equation}\label{boundForTildeTInsideV}
\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y(\tilde T)\Big|
\gtrsim \delta^{2\eps_3} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m^{-1}(\#\tilde\tubes[V])|\tilde T|\Big( m^{-3/2} (\#\tilde\tubes[V])\frac{|\tilde T|^{1/2}}{|V|^{1/2}}\Big)^{-\boldsymbol{\sigma}}.
\end{equation}

[REMOVED b0549]
By \eqref{boundedOverlapSets}, \eqref{disjointSetsV} (recall that we have renamed $\tilde Y'$ as $\tilde Y$), and \eqref{boundForTildeTInsideV}, we have
\begin{equation}\label{volumeBdTildeTubes}
\begin{split}
\Big| \bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big|
&\gtrsim \tau^{\boldsymbol{\beta}}\sum_{T_\tau\in\tubes_\tau}\sum_{V\in\mathcal{V}_{T_\tau}}\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y(\tilde T)\Big|\\
& \gtrsim \delta^{2\eps_3+\boldsymbol{\beta}} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m^{-1}(\#\tilde\tubes)|\tilde T|\Big( m^{-3/2} (\#\tilde\tubes[V])\frac{|\tilde T|^{1/2}}{|V|^{1/2}}\Big)^{-\boldsymbol{\sigma}}.
\end{split}
\end{equation}
Next,  by \eqref{CFCTildeTubes} and using the fact that $(\tilde \tubes' [T_\tau], Y')_\rho$ is a $\gtrapprox_\delta \delta^{\eps_2}$ refinement of $(\tubes [T_\tau], \tilde Y)_\rho$,  we have that $\CFC(\tilde\tubes^W) \lessapprox_\delta \delta^{-2\eps_2}$.     By \eqref{tubesInW}, $ \#\tilde \tubes \gtrapprox_\delta \delta^{2\eps_2} \Big ( m \frac{|W|}{|\tilde T|} \Big)$.  Since
\[
\#\tilde\tubes[V]\leq \CFC (\tilde\tubes^W)\frac{|V|}{| W|}(\#\tilde\tubes)\lessapprox_\delta \delta^{-2\eps_2} \frac{|V|}{|W|}\Big( m \frac{| W|}{|\tilde T|}\Big),
\]
using
\eqref{mLarge}, \eqref{tauPrimeSize}, \eqref{thetaBig}, and \eqref{volumeBdTildeTubes} we conclude that
\begin{equation}\label{volumeBdTildeTubesMore}
\begin{split}
\Big| \bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big| & \gtrapprox_\delta \delta^{2\eps_3+\boldsymbol{\beta}-\boldsymbol{\zeta}\boldsymbol{\sigma}/2} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m^{-1}(m \frac{| W|}{|\tilde T|})|\tilde T|\Big( m^{-1} \big(m \frac{|V|}{|\tilde T|}\big)\frac{|\tilde T|^{1/2}}{|V|^{1/2}}\Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta \delta^{2\eps_3+\boldsymbol{\beta}-\boldsymbol{\zeta}\boldsymbol{\sigma}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |W|.
\end{split}
\end{equation}


### Operation 5: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assigned counts

Removed by this operation (12 blocks):

[REMOVED b0567]
Observe that for each $V\in\mathcal{V}$, we have
\begin{equation}\label{computeEllRhoTHeta}
\FS(\tubes_{\frac{\rho}{\theta},V})\lessapprox_\delta \delta^{-2\eps_2}.
\end{equation}
This is because $\FS(\tilde\tubes^V)\lessapprox_\delta \delta^{-2\eps_2}$ (recall that $\mathcal{V}$ factors $\tilde\tubes$ from below with small error with respect to the Frostman Slab Wolff Axioms), and by Item (b) from Step 9, each $X\in\mathcal{X}_V$ contains the same number (up to a factor of 2) of  tubes from $\tilde\tubes[V]$. This means that $\FS(\mathcal{X}_V^V)\lessapprox_\delta \delta^{-2\eps_2}$, which is precisely \eqref{computeEllRhoTHeta}.

[REMOVED b0568]
Define
\begin{equation}\label{defnMRhoTheta}
m_{\frac{\rho}{\theta}}=m M^{-1}\frac{|X|}{|\tilde T|},
\end{equation}
where $m$ is as defined in \eqref{tubesInW}, and $|X| = \rho\times\frac{\tau'}{\theta}\rho\times 1 = \frac{\tau'}{\theta}\rho^2$ is the volume of a prism from $\mathcal{X}_V$. We have
\begin{equation}\label{computeMRhoTHeta}
\CKT(\tubes_{\frac{\rho}{\theta},V})\lessapprox_\delta m M^{-1}\frac{|X|}{|\tilde T|}\leq m_{\frac{\rho}{\theta}}.
\end{equation}

[REMOVED b0569]
Finally, we compute
\begin{equation}\label{boundSumTubesInV}
\sum_{V\in\mathcal{V}} (\#\tubes_{\frac{\rho}{\theta},V})\gtrapprox_\delta M^{-1} \#\tilde\tubes[W] \gtrapprox mM^{-1}\frac{|W|}{|\tilde T|},
\end{equation}
where $W$ is the prism fixed at Step 5, and the final inequality used \eqref{tubesInW}.

[REMOVED b0570]
Fix a choice of $V\in\mathcal{V}$. Applying the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ to $(\tubes_{\frac{\rho}{\theta},V},Y_V)_{\rho/\theta}$ with $\eps_4$ in place of $\eps$ and using \eqref{computeEllRhoTHeta}, we have
\begin{equation}
\begin{split}
\Big| \bigcup_{T_{\frac{\rho}{\theta}}\in\tubes_{\frac{\rho}{\theta},V}}Y_V(T_{\frac{\rho}{\theta}})\Big|
&\gtrapprox_\delta \delta^{\eps_4+2\eps_2}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m_{\frac{\rho}{\theta}}^{-1}(\#\tubes_{\frac{\rho}{\theta},V})|T_{\frac{\rho}{\theta}}|
\Big(m_{\frac{\rho}{\theta}}^{-3/2} (\#\tubes_{\frac{\rho}{\theta},V})|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}.
\end{split}
\end{equation}
In the above inequality, we used \eqref{computeMRhoTHeta} plus the fact that $\boldsymbol{\sigma}\leq 2/3$ (the latter inequality allows us to replace  $\CKT(\tubes_{\frac{\rho}{\theta},V})$ with the potentially larger quantity $m_{\frac{\rho}{\theta}}$). Undoing the scaling $\phi_V$ and using \eqref{minOverlappingVs}, we conclude that
\begin{equation}\label{boundInsideWZ}
\begin{split}
\Big|\bigcup_{\tilde T\in\tilde\tubes}Y(\tilde T)\Big| &\geq \Big|\bigcup_{V\in\mathcal{V}}\bigcup_{X\in\mathcal{X}_V}Y(X)\Big|\\
&\geq\delta^{\boldsymbol{\beta}}\sum_{V\in\mathcal{V}}\Big|\bigcup_{X\in\mathcal{X}_V}Y(X)\Big|\\
&\geq  \delta^{\boldsymbol{\beta}} \frac{|X|}{|T_{\frac{\rho}{\theta}}|}\sum_{V\in\mathcal{V}}\Big| \bigcup_{T_{\frac{\rho}{\theta}}\in\tubes_{\frac{\rho}{\theta},V}}Y_V(T_{\frac{\rho}{\theta}})\Big|\\
&\gtrapprox_\delta  \delta^{\boldsymbol{\beta}} \frac{|X|}{|T_{\frac{\rho}{\theta}}|} \cdot
\delta^{\eps_4+2\eps_2}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m_{\frac{\rho}{\theta}}^{-1}\Big(\sum_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\Big)|T_{\frac{\rho}{\theta}}|
\Big(m_{\frac{\rho}{\theta}}^{-3/2} \big(\sup_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta  \delta^{\boldsymbol{\beta}+2\eps_4} \frac{|X|}{|T_{\frac{\rho}{\theta}}|} \cdot
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m_{\frac{\rho}{\theta}}^{-1}\Big(mM^{-1}\frac{|W|}{|\tilde T|}\Big)|T_{\frac{\rho}{\theta}}|
\Big(m_{\frac{\rho}{\theta}}^{-3/2} \big(\sup_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}},
\end{split}
\end{equation}
where the final inequality used \eqref{boundSumTubesInV}. Substituting \eqref{defnMRhoTheta} and simplifying, we obtain
\begin{equation}\label{reduceLHSboundInsideWZ}
\begin{split}
\textrm{LHS}\ \eqref{boundInsideWZ} &\gtrapprox_\delta \delta^{\boldsymbol{\beta}+2\eps_4} \frac{|X|}{|T_{\frac{\rho}{\theta}}|} \cdot
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} \Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{-1}\Big(mM^{-1}\frac{|W|}{|\tilde T|}\Big)|T_{\frac{\rho}{\theta}}|\\
&\qquad\qquad\qquad\qquad\cdot \Big(\Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{-3/2} \big(\sup_{V\in\mathcal{V}}\#\tubes_{\frac{\rho}{\theta},V}\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta \delta^{\boldsymbol{\beta}+2\eps_4}
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} |W|  \Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{\boldsymbol{\sigma}/2}     \Big(\Big(m M^{-1}\frac{|X|}{|\tilde T|}\Big)^{-1} \big(M^{-1}(\sup_{V\in \mathcal{V}} \#\tilde\tubes[V])\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
&\gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4 }
\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} |W|\Big(m^{-1} \frac{|\tilde T|}{|X|} \big(\#\tilde\tubes[V]\big)|T_{\frac{\rho}{\theta}}|^{1/2} \Big)^{-\boldsymbol{\sigma}},
\end{split}
\end{equation}
where the second inequality used the fact that $\#\tubes_{\frac{\rho}{\theta},V}\sim M^{-1}(\#\tilde\tubes[V])$  for each $V\in\mathcal{V}=\mathcal{V}$, and the third inequality used \eqref{mLarge}, \eqref{notTooMuchOverlap}, $|T^{\dag}|=|\tilde{T}|$, and the fact that $\boldsymbol{\beta}$ and $\eps_4$ are small compared to $\boldsymbol{\sigma}\boldsymbol{\zeta}$.

[REMOVED b0571]
Observe that the set on the LHS of \eqref{reduceLHSboundInsideWZ} is contained in $|W|$, while the RHS involves the term $|W|$. Thus \eqref{reduceLHSboundInsideWZ} gives a lower bound for the density of $\bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)$ inside $W$. This bound contains the term $\delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4 }$ --- this quantity is much larger than 1, and this will eventually allow us to conclude that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds.

[REMOVED b0572]
Let us analyze the final term in brackets $(\cdots)^{-\boldsymbol{\sigma}}$. We have
\begin{equation}\label{reduceInsideBrackets}
\begin{split}
m^{-1} \frac{|\tilde T|}{|X|} \big(\#\tilde\tubes[V]\big)|T_{\frac{\rho}{\theta}}|^{1/2}
&\leq m^{-1} \frac{|\tilde T|}{|X|} \Big(\CFC(\tilde\tubes^W)\frac{|V|}{|W|}(\#\tilde \tubes[W])\Big)|T_{\frac{\rho}{\theta}}|^{1/2}\\
&\lessapprox_\delta  m^{-1} \frac{|\tilde T|}{|X|} \Big(\frac{|V|}{|W|}(m\frac{|W|}{|\tilde T|})\Big)|T_{\frac{\rho}{\theta}}|^{1/2}\\
&= \frac{|V|}{|X|}|T_{\frac{\rho}{\theta}}|^{1/2}\\
& = \frac{\theta}{\rho},
\end{split}
\end{equation}
where the second inequality used \eqref{CFCTildeTubes} and \eqref{tubesInW}.

[REMOVED b0573]
Combining \eqref{reduceLHSboundInsideWZ} and \eqref{reduceInsideBrackets}, we conclude that
\begin{equation}\label{tildeTubesLargeVolume}
\Big|\bigcup_{\tilde T\in\tilde\tubes}Y(\tilde T)\Big| \gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |W|.
\end{equation}

[REMOVED b0574]
\medskip

[REMOVED b0575]
\noindent{\bf Step 11.}
We can now argue similarly to our reasoning in Step 8. The set on the LHS of \eqref{tildeTubesLargeVolume} is contained in $W$, which is a prism of dimensions $s\times t\times 1$, with $\delta\leq \rho\leq\theta\leq s\leq 1$. Thus there exists a ball $B_\theta$ of radius $\theta$ so that
\begin{equation*}
\Big|B_\theta  \cap \bigcup_{\tilde T\in\tilde\tubes}Y(\tilde T)\Big|\gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B_\theta|.
\end{equation*}
Recall that at the beginning of Step 4 we fixed a prism $Z\in\mathcal{Z}$. The set of $\rho$ tubes $\tilde \tubes$ are the images of prisms from $\mathcal{P}_3\langle Z\rangle$ under the linear map $\phi_Z$. Let $B^\dag = \phi_Z^{-1}(B_\theta)$; $B^\dag$ is an ellipsoid of dimensions $\theta \frac{a}{\rho}\times \theta c\times\theta c$, which satisfies
\[
\Big|B^\dag \cap \bigcup_{T_1\in\tubes_1}Y_1(T)\Big| \gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}+\boldsymbol{\sigma}} |B^\dag|.
\]
This is the analogue of \eqref{bigBDagBallEstimate}. An identical argument (in particular, note that
$a\in [\delta, 1]$) shows that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds, provided we select $\alpha<\boldsymbol{\sigma}\boldsymbol{\zeta}/10$. This concludes our analysis of the case where \eqref{notTooMuchOverlap} holds.

[REMOVED b0576]
\medskip

[REMOVED b0577]
\noindent{\bf Step 12}.
We shall now return to the start of Step 10, except, instead of assuming \eqref{notTooMuchOverlap}, we will instead suppose that
\begin{equation}\label{TooMuchOverlap}
M > \delta^{-\boldsymbol{\zeta}/100}\frac{|X|}{|\tilde T|}.
\end{equation}
We summarize the situation thus far:
\begin{itemize}
	\item We have fixed a choice of $Z\in\mathcal{Z}$ (these are prisms of dimensions $\frac{a}{\rho}\times c\times c$) and $W\in\mathcal{W}_Z$.
	\item We have a set $\tilde\tubes$ of $\rho$ tubes contained in $W$.
	\item We have a set $\mathcal{V}$ of $\theta\times\tau'\times 1$ prisms contained in $W$.
	\item For each $V\in\mathcal{V}$, we have a set $\mathcal{X}_V$ of $\rho\times\frac{\tau'}{\theta}\rho\times 1$ prisms, and a partition $\tilde\tubes[V]=\bigsqcup_{X\in\mathcal{X}_V}(\tilde\tubes[V])_X$.
	\item Each set $(\tilde\tubes[V])_X$ has cardinality roughly $M$, where $M$ satisfies \eqref{TooMuchOverlap}.
	\item We have a shading $\tilde Y$ on $\tilde \tubes$ so that $(\tilde \tubes, \tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense.
\end{itemize}

[REMOVED b0578]
Let $\mathcal{X} = \bigcup_{V\in\mathcal{V}}\mathcal{X}_V$ (this is a slight abuse of notation, since in Step 9 we defined $\mathcal{X}$ to be a set of the form $\mathcal{X}_V$, where the prism $V$ was fixed in advance). To simplify notation, define $\tilde\tubes_X = (\tilde\tubes[V])_X$, where $V$ is the (unique) prism for which $X\in\mathcal{X}_V$. Since $(\tilde\tubes, \tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense, after a harmless refinement of $\mathcal{X}$ we may suppose that each pair $(\tilde\tubes_X,\tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense, where $\tilde Y$ is the restriction of the shading on $\tilde\tubes$ to the set $\tilde\tubes_X$.


### Operation 6: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Local counts

Removed by this operation (6 blocks):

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


### Operation 7: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Local counts

Removed by this operation (5 blocks):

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


### Operation 8: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Proxy tubes

Removed by this operation (8 blocks):

[REMOVED b0519]
\noindent{\bf Step 3.}
Recall the discussion following Definition \ref{defnPSquare} (the quantity ``$K$'' in that discussion is $\delta^{-\eps_1}$ in this context); after replacing $(\mathcal{P}_3,Y_3)_{a\times b\times c}$ by a $\sim 1$ refinement, which we will denote by $(\mathcal{P}_4,Y_4)_{a\times b\times c}$ (which in turn induces a $\sim 1$ refinement $(\tubes_4,Y_4)_\delta$ of $(\tubes_1,Y_1)_\delta)$, we can find a set $\mathcal{U}$ of pairwise distinct prisms of dimensions $\delta^{-\eps_1}\frac{ac}{b} \times c\times c$ so that the following holds.
\begin{itemize}
	\item[(a)] The sets $\{\mathcal{P}_4\langle U\rangle\colon U\in \mathcal{U}\}$ are a partition  of $\mathcal{P}_4$.
	\item[(b)] The sets $\big\{\bigcup_{P\in\mathcal{P}_4\langle U\rangle }Y_4(P)\colon  U\in\mathcal{U}\big\}$ are disjoint.
\end{itemize}

[REMOVED b0520]
Each $U\in\mathcal{U}$ is a prism of dimensions $\delta^{-\eps_1}\frac{ac}{b} \times c\times c=\delta^{-\eps_1}\frac{a}{\rho} \times c\times c$. Thus for each $U\in\mathcal{U}$, there is a set $\{Z\}$ of $\lesssim\delta^{-3\eps_1}$ prisms of dimensions comparable to $\frac{a}{\rho}\times c\times c$ with the property that for each $P\in\mathcal{P}_4\langle U\rangle$, there is a prism $Z$ from this collection with $\square(P)\subset Z$ (recall that $\rho = b/c$, and thus $\square(P)$ is a prism of dimensions comparable to $\frac{a}{\rho}\times c\times c$).

[REMOVED b0521]
Let $Z_U$ be a prism of dimensions comparable to $\frac{a}{\rho}\times c\times c$ that maximizes
\[
\#\{ P\in \mathcal{P}_4\colon \square(P)\subset Z\},
\]
so in particular $\#\mathcal{P}_4\langle Z_U\rangle \gtrsim\delta^{3\eps_1}(\#\mathcal{P}_4\langle U\rangle )$. Let $\mathcal{Z} = \{Z_U\colon U\in\mathcal{U}\}$; let $\mathcal{P}_5=\bigcup_{U\in\mathcal{U}}\mathcal{P}_4\langle Z_U\rangle $; and let $Y_5$ be the restriction of $Y_4$ to $\mathcal{P}_5$. Then $(\mathcal{P}_5,Y_5)_{a\times b\times c}$ is a $\gtrsim\delta^{3\eps_1}$ refinement of $(\mathcal{P}_4,Y_4)_{a\times b\times c}$, and we have the following analogue of Items (a) and (b).

[REMOVED b0522]
\begin{itemize}
	\item[(a$'$)] The sets $\{\mathcal{P}_4\langle Z\rangle\colon Z\in \mathcal{Z}\}$ become a partition  of $\mathcal{P}_5$.
	\item[(b$'$)] The sets $\big\{\bigcup_{P\in\mathcal{P}_5\langle Z\rangle }Y_5(P)\colon Z\in\mathcal{Z}\big\}$ are disjoint.
\end{itemize}

[REMOVED b0523]
For each $Z\in\mathcal{Z}$, the sets in $(\mathcal{P}_5\langle Z\rangle)^Z$ are convex sets of dimensions comparable to $\rho\times\rho\times 1$, i.e. the sets are comparable to $\rho$ tubes. To record this useful fact, we will define $(\tilde\tubes_Z, \tilde Y_5)_{\rho} = ((\mathcal{P}_5\langle Z\rangle)^Z,Y_5^Z)_{\rho\times\rho\times 1}$.

[REMOVED b0524]
After replacing $(\mathcal{P}_5,Y_5)_{a\times b\times c}$ and $\mathcal{Z}$ with $\approx_\delta 1$ refinements, we may suppose that each set $\tilde\tubes_Z$ has approximately the same size (up to a factor of 2) for each $Z\in\mathcal{Z}$, and similarly each set $|\tilde Y_5(\tilde T)|$ has approximately the same size for each $\tilde T\in\tilde\tubes_Z$. Furthermore, we can suppose that each pair  $(\tilde\tubes_Z, \tilde Y_5)_{\rho}$ is $\gtrapprox_\delta \delta^{\eta}$ dense (indeed, recall that $(\mathcal{P},Y)_{a\times b\times c}$ is $\delta^\eta$ dense;  $(\mathcal{P}_4,Y_4)_{a\times b\times c}$  is a $\gtrapprox_{\delta}1$-refinement of $(\mathcal{P},Y)_{a\times b\times c}$; and $(\mathcal{P}_5\langle Z\rangle,Y_5)_{a\times b\times c}$ is a $\approx_\delta 1$ refinement of $(\mathcal{P}_4  \langle Z\rangle,Y_4)_{a\times b\times c}$).

[REMOVED b0525]
\medskip

[REMOVED b0526]
\noindent{\bf Step 4.}
For notational convenience, we will fix a prism $Z\in\mathcal{Z}$. In what follows, we will find certain quantities (for example certain scales, multiplicities, etc.), and navigate between different cases depending on the specifics of the arrangement $\tilde\tubes_Z$. However, by pigeonholing the set $\mathcal{Z}$, we may suppose that all quantities described below are the same (up to a factor of 2) for each $Z\in\mathcal{Z}$, and thus the same cases occur for each $Z\in\mathcal{Z}$.


### Operation 9: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assignments

Removed by this operation (6 blocks):

[REMOVED b0529]
We first consider the case where
\begin{equation}\label{mSmall}
m\leq\delta^{-\boldsymbol{\zeta}}.
\end{equation}
Our goal is to show that Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} holds.

[REMOVED b0530]
As described at the beginning of Step 4, we can suppose that \eqref{mSmall} is true for at least half the prisms $Z\in\mathcal{Z}$. Let $\mathcal{P}_6\subset\mathcal{P}_5$ be given by $\mathcal{P}_6=\bigcup_Z \phi_Z^{-1}(\tilde\tubes_Z')$, where the union is taken over those prisms in $\mathcal{Z}$ for which \eqref{mSmall} holds (note that $\mathcal{P}_6\subset\mathcal{P}_5$, since each tube in $\tilde \tubes_Z'\subset \tilde \tubes_Z$ is the image of a prism from $\mathcal{P}_5$ under the map $\phi_Z$). Let $Y_6$ be the restriction of $Y_5$ to $\mathcal{P}_6$.

[REMOVED b0531]
We have that $(\mathcal{P}_6,Y_6)_{a\times b\times c}$ is a $\gtrapprox_\delta 1$ refinement of $(\mathcal{P}_5,Y_5)$. Undoing the scaling $\phi_Z$,
 we have that for each $P\in\mathcal{P}_6$,
\[
\CKT\big(\mathcal{P}_6\langle 2\square(P)\rangle \big) \lesssim \sup_{Z\in\mathcal{Z}}\CKT(\mathcal{P}_6\langle Z\rangle)\leq m.
\]
We conclude that
\[
\CKT^{\operatorname{loc}}(\mathcal{P}_6)\lesssim m.
\]

[REMOVED b0532]
Applying a final dyadic pigeonholing, we can select a $\approx_\delta 1$ refinement $(\mathcal{P}',Y')_{a\times b\times c}$ of $(\mathcal{P}_6,Y_6)_{a\times b\times c}$ (this in turn induces a   $\gtrapprox_{\delta} \delta^{3\eps_1}$ refinement $(\tubes',Y')_\delta$ of $(\tubes_4,Y_4)_\delta$) and a set $\tubes_\rho'\subset\tubes_\rho$ so that the following holds: $\tubes_\rho'$ is a balanced partitioning cover of $(\tubes',Y')_\delta$, and $(\mathcal{P}',Y')_{a\times b\times c}$ is a robustly $\approx_\delta \delta^{3\eps_1}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes'_\rho$.

[REMOVED b0533]
Since $\CKT^{\operatorname{loc}}(\mathcal{P}')\lesssim m$, Conclusion (B), Item (iv) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. $(\mathcal{P}',Y')_{a\times b\times c}$ satisfies Conclusion (B), Item (iii) by construction. $(\tubes',Y')_\delta$ satisfies Conclusion (B), Item (i), provided $\eps_1$ is chosen sufficiently small depending on $\eps$.  Finally, since
\[
\#\big(\tubes'[T_\rho]_{Y'}(x)\big)\gtrapprox_\delta\delta^{3\eps_1} \#(\tubes[T_\rho])_Y(x)\quad\textrm{for every}\ T_\rho\in\tubes_\rho'\ \textrm{and every}\ x\in\bigcup_{T\in\tubes'[T_\rho]}Y'(T),
\]
and since (by hypothesis) $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to $\tubes_\rho$, we conclude that $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta\delta^{-\eta-3 \eps_1}$ relative to $\tubes_\rho'$. We will select $\eta$ and $\eps_1$ sufficiently small so that this quantity is $\leq\delta^{-\eps}$. This verifies Conclusion (B), Item (ii) \footnote{To be precise, we can only ensure that the error is $\leq\delta^{-\eps}$ provided $\delta>0$ is sufficiently small, depending on the implicit constant in the above $\gtrapprox$ notation. However if this fails then Conclusion (A) holds, provided we select $\kappa>0$ sufficiently small.}.

[REMOVED b0534]
In summary, if \eqref{mSmall} holds, then Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. Henceforth we will suppose that \eqref{mSmall} fails, i.e.
\begin{equation}\label{mLarge}
m > \delta^{-\boldsymbol{\zeta}}.
\end{equation}


### Operation 10: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Density integral

Removed by this operation (5 blocks):

[REMOVED b0269]
\noindent{\bf Step 2.} Suppose that Conclusion (B) of Proposition \ref{tubeTricotProp} holds. We will define shadings $Y_\tau$ and $Y_\rho$ on the sets of tubes $\tubes_\tau$ and $\tubes_\rho$ as follows. For each $T_\tau\in\tubes_\tau$, we refine the shading on $\tubes[T_{\tau}]$ to have average density on balls of radius $\tau$ (see \eqref{densityRho} and the surrounding discussion). We define the shading $Y_\tau(T_\tau)$ to be the union of those $\tau$-balls that intersect $\bigcup_{\tubes[T_\tau]}Y(T)$. We perform the analogous procedure to define $Y_{\rho}$ (this induces a refinement on the shadings $Y_\tau$ and $Y$).

[REMOVED b0270]
After these steps have been performed, $(\tubes_\rho, Y_\rho)_\rho$ is $\delta^{O(\eta)}$ dense; each pair $(\tubes_\tau^{T_\rho},Y_\tau^{T_\rho})_{\tau/\rho}$ is $\delta^{O(\eta)}$ dense; and each pair $(\tubes^{T_\tau}, Y^{T_{\tau}})_{\delta/\tau}$ is $\delta^{O(\eta)}$ dense. Furthermore, we have
\begin{equation}\label{boundYTByProduct}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq
\bigg(\Big|\bigcup_{T_\rho\in\tubes_\rho}Y_\rho(T_\rho)\Big|\bigg)
\bigg( \inf_{T_\rho\in\tubes_\rho}\Big|\bigcup_{T_\tau^{T_\rho} \in\tubes_\tau^{T_\rho}}Y_{\tau}^{T_\rho}(T_\tau^{T_\rho})\Big|\bigg)
\bigg( \inf_{T_\tau\in\tubes_\tau}\Big|\bigcup_{T^{T_\tau} \in\tubes^{T_\tau}}Y^{T_\tau}(T^{T_\tau})\Big|\bigg).
\end{equation}
Our next task is to estimate the three terms on the RHS of \eqref{boundYTByProduct} as follows.
\begin{align}
\label{estimateScaleRho}
\Big|\bigcup_{T_\rho\in\tubes_\rho}Y_\rho(T_\rho)\Big| & \geq \delta^{\eps_1}\rho^{\omega'}\big((\#\tubes_\rho)^{1/2}|T_\rho|\big)^\sigma,\\
\label{estimateScaleRhoTau}
\inf_{T_\rho\in\tubes_\rho}\Big|\bigcup_{T_\tau^{T_\rho} \in\tubes^{T_\rho}}Y_{\tau}^{T_\rho}(T_\tau^{T_\rho})\Big|
& \geq \delta^{\eps_1} \Big(\frac{\tau}{\rho}\Big)^{\omega}\Big(\Big(\frac{\#\tubes_\tau}{\#\tubes_\rho}\Big)^{1/2} \frac{|T_\tau|}{|T_\rho|}\Big)^\sigma,\\
\label{estimateScaleTauDelta}
\inf_{T_\tau\in\tubes_\tau}\Big|\bigcup_{T^{T_\tau} \in\tubes^{T_\tau}}Y^{T_\tau}(T^{T_\tau})\Big|
& \geq \delta^{\eps_1} \Big(\frac{\delta}{\tau}\Big)^{\omega'}\Big(\Big(\frac{\#\tubes}{\#\tubes_\tau}\Big)^{1/2} \frac{|T|}{|T_\tau|}\Big)^\sigma,
\end{align}
where $\eps_1 = \frac{\zeta_1}{24}(\omega-\omega')$.

[REMOVED b0271]
First, observe that if we choose $\eta$ sufficiently small, then \eqref{estimateScaleRho} (resp.~\eqref{estimateScaleRhoTau} or \eqref{estimateScaleTauDelta}) immediately holds if $\rho >\delta^{\eps_1/2}$ (resp.~$\delta/\tau > \delta^{\eps_1}/2$). This is because the volume of the union \eqref{estimateScaleRho} is bounded by the volume of a single tube. In particular, we have the following
\begin{itemize}
\item Either \eqref{estimateScaleRho} automatically holds, or $(\tubes_\rho,Y_\rho)_\rho$ is $\rho^{O(\eta/\eps_1)}$ dense and satisfies $\CFC(\tubes_\rho)\lesssim \rho^{-2\zeta_2/\eps_1}$.
\item Since $\eps_1\leq \zeta_1/24$ and $\tau \leq \delta^{\zeta_1/5}\rho$, each pair $(\tubes_\tau^{T_\rho},Y_\rho^{T_\rho})_{\tau/\rho}$ is $(\tau/\rho)^{O(\eta/\eps_1)}$ dense and satisfies $\CKT(\tubes_\tau^{T_\rho})\lesssim (\tau/\rho)^{-2\zeta_2/\eps_1}$ and $\#\tubes_\tau^{T_\rho} \geq (\tau/\rho)^{2\zeta_2/\eps_1}(\rho/\tau)^2$.
\item Either \eqref{estimateScaleTauDelta} automatically holds, or each pair $(\tubes^{T_\tau}, Y^{T_{\tau}})_{\delta/\tau}$ is $(\delta/\tau)^{O(\eta/\eps_1)}$ dense and satisfies $\CKT(\tubes^{T_\tau})\lesssim (\delta/\tau)^{-2\zeta_2/\eps_1}$.
\end{itemize}

[REMOVED b0272]
If we select $\eta$ and $\zeta_2$ sufficiently small, depending on $\omega$ and $t$ (recall that $t\leq \omega-\omega'$) ($\eta$ and $\zeta_2$ also depend on $\eps_1$, but $\eps_1$ only depends on $\zeta_1=\zeta_1(\omega)$, $\omega$ and $t$), then in light of the three bullet points above, the estimates \eqref{estimateScaleRho}, \eqref{estimateScaleRhoTau}, and \eqref{estimateScaleTauDelta} follow from $\cE(\sigma,\omega')$, $\cD(\sigma,\omega)$, and $\cE(\sigma,\omega')$, respectively.

[REMOVED b0273]
Combining \eqref{boundYTByProduct}, \eqref{estimateScaleRho}, \eqref{estimateScaleRhoTau}, and \eqref{estimateScaleTauDelta}, we conclude that
\begin{equation}\label{improvedFrostmanBd}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|  \geq \delta^{3\eps_1}\Big(\frac{\rho}{\tau}\Big)^{\omega-\omega'}\delta^{\omega'}\Big((\#\tubes)^{1/2}|T|\Big)^\sigma
\geq \delta^{\frac{\zeta_1(\omega-\omega')}{8}}\delta^{\omega'}\Big((\#\tubes)^{1/2}|T|\Big)^\sigma.
\end{equation}
Combining \eqref{lotsOfTubes} and \eqref{improvedFrostmanBd}, we verify that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_1 t}{16}$; $\zeta_4<\frac{\zeta_1 t}{17}$; and $\eta>0$ is chosen sufficiently small. Henceforth we shall assume that Conclusion (B) of Proposition \ref{tubeTricotProp} does \emph{not} hold.


### Operation 11: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Fixed exponent

Removed by this operation (4 blocks):

[REMOVED b0263]
\begin{proof}
Let $\alpha = \alpha(\sigma, \omega,t)>0$ be a small number to be specified below. Let $\eta,\kappa>0$ be small numbers that depend on $\omega,\omega',$ and $\sigma$. Our goal is to prove that if $(\tubes,Y)_{\delta}$ is $\delta^{\eta}$ dense with $\FS(\tubes)\leq\delta^{-\eta}$, then
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_{T\in\tubes}\Big|\geq \kappa\delta^{\omega'-\alpha}m^{-1}(\#\tubes)|T|\Big( m^{-3/2} (\#\tubes)|T|^{1/2} \Big)^{-\sigma},
\end{equation}
with $m = \CKT(\tubes)$. Note that the estimate \eqref{desiredOmegaOmegaPrimeVolumeBd} is slightly stronger than the desired estimate $\TcE(\sigma, \omega'-\alpha)$, since there is no additional $\delta^{\eps}$ loss; this stronger estimate is possible since $\omega'-\omega>0$, which gives us a bit of ``wiggle room.''

[REMOVED b0264]
\medskip

[REMOVED b0265]
\noindent{\bf Step 1.}
Without loss of generality we may suppose that $|Y(T)|\geq \delta^{\eta}|T|$ for each $T\in\tubes$. Let $\zeta_i=\zeta_i(\sigma, \omega,t)$, $i=1,\ldots,5$ be small quantities to be chosen below; we will have $\zeta_{i+1}$ very small compared to $\zeta_i$, and $\eta$ very small compared to $\zeta_5$.

[REMOVED b0266]
We first consider the case where there exists a subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$, and $\CFC(\tubes')\leq\delta^{-\zeta_4}$ (this assumption will remain until Step 4, where we will consider the case where no such subset exists). Abusing notation slightly, we will continue to use $\tubes$ to refer to this subset. In particular, we have that
\begin{equation}\label{lotsOfTubes}
\#\tubes \gtrapprox_\delta \delta^{\eta+\zeta_4}m|T|^{-1},\quad\textrm{and}\quad \CFC(\tubes)\leq\delta^{-\zeta_4}.
\end{equation}


### Operation 12: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Balance

Removed by this operation (4 blocks):

[REMOVED b0281]
Mirroring the argument in Step 2, refine the shadings $Y(T)$ on each set of tubes $\tubes[T_b]$ to have average density on balls of radius $b$. We define the shading $Y_b(T_b)$ to be the union of those $b$-balls that intersect $\bigcup_{\tubes[T_b]}Y(T)$. Then $(\tubes_b, Y_b)_b$ is $\delta^{\eta}\geq b^{3\eta/\zeta_4}$ dense. We thus have the following analogue of \eqref{boundYTByProduct}:
\begin{equation}\label{boundYTByProductTwoTerms}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq
\bigg(\Big|\bigcup_{T_b\in\tubes_b}Y_\rho(T_b)\Big|\bigg)
\bigg( \inf_{T_b\in\tubes_b}\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|\bigg).
\end{equation}

[REMOVED b0282]
Let $\eps_4 = \frac{\zeta_4(\omega-\omega')}{12}$. If $\zeta_5$ and $\eta$ are selected sufficiently small depending on $\zeta_4$ and $\eps_4$ (which in turn depend on $\omega$ and $t$), then we can use the estimate \eqref{defnCDEqn} from Assertion $\cD(\sigma,\omega)$ to conclude that
\begin{equation}\label{volumeBdOnTb}
\Big|\bigcup_{T_b\in\tubes_b}Y_\rho(T_b)\Big| \gtrsim b^{\omega+\eps_4}(\#\tubes_b)|T_b|\big((\#\tubes_b)|T_b|^{1/2}\big)^{-\sigma}.
\end{equation}

[REMOVED b0283]
Finally, we would like to obtain the estimate
\begin{equation}\label{volumeBdOnTInsideTb}
\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|\gtrsim \delta^{\eps_4}\big(\frac{\delta}{b}\big)^{\omega'}\Big((\#\tubes^{T_b})^{1/2}\frac{|T|}{|T_b|}\Big)^{\sigma}.
\end{equation}
When $\delta/b>\delta^{\eps_4/2}$, we have that \eqref{volumeBdOnTInsideTb} follows from the elementary fact that the shading on each $Y(T)$ is $\gtrapprox \delta^{\eta}$ dense, and the union on the LHS of \eqref{volumeBdOnTInsideTb} is bounded by the volume of a single tube. On the other hand, when $\delta/b\leq\delta^{\eps_4/2}$, we have that \eqref{volumeBdOnTInsideTb} follows from the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega')$, provided $\zeta_5$ is chosen sufficiently small depending on $\zeta_4$ and $\eps_4$, since $\CFC(\tubes^{T_b})\lessapprox \delta^{-\zeta_5}$.

[REMOVED b0284]
Since $\#\tubes^{T_b}\lessapprox m \delta^{-2\zeta_5}\frac{|T|}{|T_b|}$ for each $T_b\in\tubes_b$ (where $m= \CKT(\tubes)$), \eqref{volumeBdOnTInsideTb} becomes
\begin{equation}\label{volumeBdOnTInsideTbUseful}
\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|
\gtrsim \delta^{\eps_4+2\zeta_5}\big(\frac{\delta}{b}\big)^{\omega'} m^{-1}(\#\tubes^{T_b})\frac{|T|}{|T_b|}\Big(m^{-3/2}(\#\tubes^{T_b})\Big(\frac{|T|}{|T_b|}\Big)^{1/2}\Big)^{-\sigma}.
\end{equation}
Combining \eqref{boundYTByProductTwoTerms}, \eqref{volumeBdOnTb}, \eqref{volumeBdOnTInsideTbUseful}, and \eqref{lowerBdOnB}, we conclude that if we select $\zeta_5\leq\zeta_4(\omega-\omega')/12$, then
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
& \geq  \delta^{\omega'+\eps_4+2\zeta_5}b^{\omega-\omega' + \eps_4} m^{-1}(\#\tubes)|T|\Big(m^{-3/2}(\#\tubes)|T|^{1/2}\Big)^{-\sigma}\\
& \geq  \delta^{\omega' - \frac{\zeta_4(\omega-\omega')}{12}} m^{-1}(\#\tubes)|T|\Big(m^{-3/2}(\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\end{split}
\end{equation}
We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_4t}{12},$ and $\eta>0$ is chosen sufficiently small.
\end{proof}


### Operation 13: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Wider range

Removed by this operation (1 blocks):

[REMOVED b0564]
We will first  consider the case where
\begin{equation}\label{notTooMuchOverlap}
\# \mathbb{T}^{\dag}_X \sim M \leq \delta^{-\boldsymbol{\zeta}/100}\frac{|X|}{|T^\dag|}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds.


### Operation 14: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Aspect gain

Removed by this operation (2 blocks):

[REMOVED b0275]
\noindent{\bf Step 3.} Suppose that Conclusion (C) of Proposition \ref{tubeTricotProp} holds, i.e. there is a set $\mathcal{W}$ of $a\times b\times 1$ prisms, with $a\leq\delta^{\zeta_2/100}b$, so that $\mathcal{W}$ satisfies the hypotheses of Proposition \ref{aLLbProp}(B): $\mathcal{W}$ factors $\tubes$ above and below with respect to the Frostman Convex Wolff Axioms with error $O(\delta^{-\zeta_3})$. And for each $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\lesssim\delta^{-\zeta_3}$.

[REMOVED b0276]
Let $\eps_2 = \zeta_2\omega/200$. If $\zeta_3$ is selected sufficiently small depending on $\zeta_2$ and $\eps_2$ (both of these numbers in turn ultimately only depend on $\omega$ and $t$) and if $\eta>0$ is selected sufficiently small, then by Proposition \ref{aLLbProp}(B) (with $\eps_2$ in place of $\eps$) we have
\begin{equation}\label{case3Estimate}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| &\gtrsim \delta^{\omega'+\eps_2}\Big(\frac{b}{a}\Big)^{\omega'}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}\\
& \geq \delta^{\omega'+\eps_2}\delta^{-\frac{\zeta_2\omega}{100}}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}\\
& \geq \delta^{\omega'-\frac{\zeta_2\omega}{200}}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{split}
\end{equation}
Combining \eqref{lotsOfTubes} and \eqref{case3Estimate},  we verify that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_2\omega}{400}$; $\zeta_4<\frac{\zeta_2\omega}{500}$; and $\eta>0$ is chosen sufficiently small.


### Operation 15: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): One overlap count

Removed by this operation (2 blocks):

[REMOVED b0538]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to the set $\tilde\tubes$. Denote the ``output'' scale of this Corollary by $\tau$ (in Corollary \ref{coveringTubesBroadCor}, this output scale is called $\rho$, but that variable is already in use). Abusing notation, we will continue to use $(\tilde\tubes,\tilde Y)_\rho$ to refer to the output of Corollary \ref{coveringTubesBroadCor}. Thus there is a set $\tubes_\tau$ that forms a balanced partitioning cover of $\tilde\tubes$, and $(\tilde\tubes,\tilde Y)_\rho$ is broad with error $\lessapprox_\delta 1$ relative to $\tubes_{\tau}$. Furthermore,
\begin{equation}\label{boundedOverlapSets}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes[T_\tau]}\tilde Y(\tilde T), \quad T_\tau\in\tubes_{\tau}\quad \textrm{are}\ \lesssim\tau^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
\end{equation}

[REMOVED b0539]
We claim that
\begin{equation}\label{tauNotTooSmall}
\tau\geq \rho^{1-\boldsymbol{\omega}/8},
\end{equation}
or else Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds, and we are done. To verify this claim, note that if \eqref{tauNotTooSmall} failed, then the sets $\{\tilde Y(\tilde T)\colon \tilde T\in\tilde\tubes\}$ are $\lesssim \rho^{-\boldsymbol{\omega}/4}\tau^{-\boldsymbol{\beta}}\leq\delta^{-\boldsymbol{\omega}/2}$ overlapping; but this fact, combined with Item (b$'$) from Step 3, gives Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT}.


### Operation 16: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Local counts

Removed by this operation (2 blocks):

[REMOVED b0215]
\medskip

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip


### Operation 17: add `new:ambient-relative-volume` (Lemma N2.1)

Submitter's reason (a hint, never evidence): Uniform relative estimate

New lemma, label `ambientRelativeVolume`, printed as Lemma N2.1.

[NEW aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

[NEW a3d72dbd581312e23]
For $a\leq\delta^{L/8}$ the density is at least $a^{8\eta/L}$. Apply $\cF$ with loss $L/2$, selecting $\eta$ for that assertion and using $a\geq c\delta$. Otherwise one shading has volume $\gtrsim\delta^\eta a b\geq\delta^{\eta+L/4}$. Since $b\leq1$ and the dimensionless factor is bounded in Remark \ref{rmk: RHSF}, this proves the bound for $\eta<L/4$.


### `WiderGrainsSmallCKT` (Lemma 8.3) after this entry, in full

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

[b0503]
\begin{proof}
\noindent{\bf Step 1.}
Let $0<\eps_1<\cdots <\eps_4$ be small quantities to be chosen below. We will choose $\eps_i$ very small compared to $\eps_{i+1}$ for each $i=1,\ldots, 3$; we will choose $\eps_4$ very small compared to $\eps$; we will choose $\alpha,\eta$ very small compared to $\eps_1$.

[b0504]
First, we may suppose that
\begin{equation}\label{aAlmostDeltaStep3}
a\leq \delta^{1-\eps_1},
\end{equation}
or else Conclusion (A) immediately holds, provided we choose $\alpha$ and $\eta$ sufficiently small depending on $\eps_1$. The argument is identical to the argument in Step 1 of the proof of Lemma \ref{squareGrainsGetLonger}.

[b0505]
Next we will regularize the set $\tubes$. By dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\gtrsim(\log 1/\delta)^{-1/\eps_1}$ refinement $(\tubes_1,Y_1)_\delta$, we can suppose that

[b0506]
\begin{itemize}
	\item[(a)]
		For each scale of the form $\tau_i=\delta^{\eps_1 i}$, $i=1,\ldots,\eps_1^{-1}$, there exists a ``density'' $\lambda_i$ so that
		\begin{equation}
		\Big| B(x,\tau_i)\cap\bigcup_{T\in\tubes}Y(T)\Big| \sim \lambda_i |B(x,\tau_i)|\quad\textrm{for every}\ x\in\bigcup_{T\in\tubes_1}Y_1(T).
		\end{equation}
	\item[(b)] For each $i=1,\ldots,\eps_1^{-1}$, there is a pair $(\tubes_{\tau_i},Y_{\tau_i})_{\tau_i}$ that is $\gtrapprox_\delta \delta^{\eta}$ dense. Furthermore, $\tubes_{\tau_i}$ is a balanced partitioning cover of $\tubes_1$; and for each $T_{\tau_i}$ we have
	\[
		Y_{\tau_i}(T_{\tau_i})\subset T_{\tau_i}\cap \bigcup_{T\in\tubes_1}N_{\tau_i}(Y_1(T)).
	\]
\end{itemize}

[b0507]
From the above items, we have that $\FS(\tubes_{\tau_i})\lesssim\FS(\tubes_1)\lesssim (\log 1/\delta)^{-1/\eps_1}\delta^{-\eta}$, and
\[
\CKT(\tubes_{\tau_i})\lesssim \CKT(\tubes_1)\frac{\#\tubes_{\tau_i}}{\#\tubes_1}\frac{|T_{\tau_i}|}{|T|}.
\]
If $\eta>0$ is selected sufficiently small depending on $\eps_1$, then we can apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ (with $\eps_1$ in place of $\eps$) to conclude that
\begin{equation}\label{tubesVolumeBdDensity}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{2\eps_1} \lambda_i \tau_i^{\boldsymbol{\omega}} \CKT(\tubes_{\tau_i})^{-1}(\#\tubes_{\tau_i})|T_{\tau_i}|\Big(\CKT(\tubes_{\tau_i})^{-3/2}\FS(\tubes_{\tau_i}) (\#\tubes_{\tau_i})|T_{\tau_i}|^{1/2} \Big)^{-\boldsymbol{\sigma}}\\
& \gtrapprox_{\delta} \delta^{2\eps_1+ O(\eta)}   \Big[\lambda_i\Big(\frac{\tau_i}{\delta}\Big)^{\boldsymbol{\omega}}  \Big(\frac{|T_{\tau_i}|  (\#\tubes_{\tau_i})^{1/2}}{|T| (\#\tubes)^{1/2}} \Big)^{\boldsymbol{\sigma}} \Big]
\delta^{\boldsymbol{\omega}}(\#\tubes)|T| \Big((\#\tubes)|T|^{1/2}\Big)^{-\boldsymbol{\sigma}}\\
& \gtrapprox \delta^{3\eps_1}  \Big[\lambda_i\Big(\frac{\tau_i}{\delta}\Big)^{\boldsymbol{\omega}} \frac{|T_{\tau_i}|^{\boldsymbol{\sigma}/2}}{|T|^{\boldsymbol{\sigma}/2}}\Big]
\delta^{\boldsymbol{\omega}}(\#\tubes)|T| \Big((\#\tubes)|T|^{1/2}\Big)^{-\boldsymbol{\sigma}}.
\end{split}
\end{equation}
For the last inequality, we used the fact that $\CKT(\tubes_1)\lessapprox_{\delta} \delta^{-\eta}$, and so $(\#\tubes)/(\#\tubes_{\tau_i}) \lessapprox_{\delta} \delta^{-\eta} |T_{\tau_i}|/|T|$.
In particular, if there is an index $i$ for which  $\lambda_i\Big(\frac{\tau_i}{\delta}\Big)^{\boldsymbol{\omega}} \frac{|T_{\tau_i}|^{\boldsymbol{\sigma}/2}}{|T|^{\boldsymbol{\sigma}/2}}$
is substantially larger than 1, then we will obtain Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT}.

[b0508]
\medskip

[b0509]
\noindent \noindent{\bf Step 2.}
Let $\mathcal{P}_1=\mathcal{P}$. For each $P\in\mathcal{P}_1$, define $Y_1(P) = Y(P)\cap\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, where $T_\rho\in\tubes_\rho$ is the unique $\rho$ tube with $P\in T_\rho$ and $\angle(\dir(P),\dir(T_\rho))\leq 2\rho$. Since $(\tubes_1,Y_1)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes,Y)_\delta$, by Definition \ref{twoScaleGrainsDecomp} Items  (ii) and (iii) we have that $(\mathcal{P}_1,Y_1)_{a\times b\times c}$ is a $\approx_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$.

[b0510]
Apply Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading) to each shading $Y_1(P),\ P\in\mathcal{P}_1$. This gives us a regular sub-shading $Y_2(P)\subset Y_1(P)$. Let $\mathcal{P}_2\subset\mathcal{P}_1$ be those prisms for which $|Y_2(P)|\geq\delta^{2\eta}|P|$; we have that $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ is a $\gtrsim 1$ refinement of $(\mathcal{P}_1,Y_1)_{a\times b\times c}$.

[b0511]
Let $\mathcal{P}_3=\mathcal{P}_2$. By dyadic pigeonholing, we can select a number $\theta_0\in [\frac{a}{b},1]$ and a $(\log 1/\delta)^{-1}$ refinement $(\mathcal{P}_3,Y_3)_{a\times b\times c}$ of $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ so that for each $x\in\bigcup_{P\in\mathcal{P}_3}Y_3(P)$, we have $\theta(x)\sim\theta_0$, where $\theta(x)$ is as defined in Definition \ref{thetaMinDefn}.

[b0512]
We first consider the case where $\theta_0\geq \delta^{-\eps_1}(a/b)$. Our goal is to show that Conclusion (A) holds. Let $\mathcal{P}_3'\subset\mathcal{P}_3$ be the set of those prisms for which $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$. Then for each $x\in Y_3(P_0)$, we have

[b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
\end{equation}

[b0514]
Recall that \eqref{thickenedNeighbourhoodDense} holds for each $P_0\in\mathcal{P}_3'$, and $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ is a $\gtrapprox_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$. After replacing $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ by a further $\sim 1$ refinement $(\mathcal{P}_3', Y_3')_{a\times b\times c}$, we can suppose that for each $x\in \bigcup_{P\in\mathcal{P}_3'}Y'_3$, we have
\[
\Big|N_{b \theta_0}(x) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta_0}(x)|.
\]

[b0515]
Finally, if $(\tubes_1,Y_1')_\delta$ is the refinement of $(\tubes_1,Y_1)_\delta$ induced by $(\mathcal{P}_3',Y_3')_{a\times b\times c}$, then by Definition~\ref{twoScaleGrainsDecomp}, Item (ii), $(\tubes_1,Y_1')_\delta$ is a  $\approx_\delta 1$-refinement of $(\tubes_1,Y_1)_\delta$, and  for each $x\in\bigcup_{T\in\tubes_1'}Y_1'(T)$ we have
\begin{equation}\label{thickenedNeighbourhoodDenseBall}
\Big|N_{b \theta_0}(x) \cap \bigcup_{T\in\tubes_1'}Y(T)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta_0}(x)|.
\end{equation}

[b0516]
Since $b\theta_0\geq \delta^{-\eps_1}a$, by Corollary \ref{corOfInflateTubesToSlabsLem} we see that Conclusion (A) holds, provided we select $\eta>0$ sufficiently small depending on $\eps_1$, and select  $\alpha\leq \eps_1 \boldsymbol{\omega}/2$.

[b0517]
Henceforth we shall suppose that $\theta_0\leq \delta^{-\eps_1}(a/b)$, i.e.
\begin{equation}
\sup_x \sup_{P,P'\in (\mathcal{P}_3)_{Y_3}(x)}\angle\big(\Pi(P),\ \Pi(P')\big) \leq \delta^{-\eps_1}(a/b).
\end{equation}

[b0518]
\medskip

[NEW a620d8290c385bd23]
For bounded $\delta^{-1}$, one shading gives (A). {\bf Steps 3 and 4.} Discard grains below a small reciprocal-logarithmic multiple of $\delta^\eta|P|$, losing at most half the shaded mass. Put $g=a/b$ and $A=\min(1,\delta^{-\eps_1}g)$. Group $\square(P)$ by a $g$-net of unoriented normals and center grids of spacings $gc,c,c$ in the corresponding axes. Meeting grain shadings force normal angle $O(A)$ and center difference $O(c)$ with normal component $O(Ac)$ by Step 2. The same bounds hold when one square lies in twice the other or both fit in a common $O(gc)\times O(c)\times O(c)$ box. Join cells with these proximities. There are $O((A/g)^2)$ nearby normals and $O(A/g)$ nearby centers per normal, so a color retains a $\gtrsim(g/A)^3$ share of the mass.

[NEW a2f506931ac6a343c]
Enclose each retained cell's squares in a prism $Z$ of dimensions comparable to $gc\times c\times c$, giving $\mathcal Z$ and $(\mathcal P_5,Y_5)$. The color makes the $Z$-level shaded unions disjoint, giving (b$'$), and confines $\mathcal P_5\langle Z\rangle$ and $\mathcal P_5\langle2\square(P)\rangle$ to their own cells. Pigeonhole cell masses and populations. The error $O(g)$ in the normal direction makes the shorter vectors in John coordinates $O(\rho)$, and the determinant and definite length give dimensions comparable to $\rho,\rho,1$. For small $\rho$, contract by a fixed factor and take radius-$\rho$ tubes about unit axial segments centered at the axes' nearest points to the origin. These tubes lie in the unit ball and contain the contracted grains. Conflicts force the original grains into a bounded John coordinate box, so essential distinctness bounds the degree. Keep one color by shaded mass. Denote the tubes and transported shadings by $\tilde\tubes_Z,\tilde Y_5$, where $\psi_Z$ is $\phi_Z$ followed by contraction. For $\rho$ bounded below let $\tilde\tubes_Z^\prime=\tilde\tubes_Z$ be the normalized grains with transported shadings. Packing gives $m=\CKT(\tilde\tubes_Z)=O(1)$, so go directly to the small-$m$ case. A fixed John dilation of a test body also contains the proxies of its grains, which have axial length $\sim1$ and inradius $\gtrsim\rho$. Thus $\CKT$ transfers to the grains up to a constant.

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,

[b0528]
\begin{equation}\label{tubesInW}
\CKT(\tilde\tubes'_Z)\leq m,\quad\textrm{and}\quad \#\tilde\tubes_Z'[W]\approx_\delta m \frac{|W|}{|\tilde T|}\quad\ \textrm{for each}\ W\in\mathcal{W}_Z.
\end{equation}

[NEW ac681c6700feb8bed]
If $m\leq c_0\delta^{-\boldsymbol\zeta}$ on at least half the $Z$, keep the original grains indexed by $\tilde\tubes_Z'$ and pull back their shadings. Testing $\mathcal P'\langle2\square(P)\rangle$ only sees its own coarse cell, hence only one $Z$. Proxy comparison and a sufficiently small absolute $c_0$ give the required local Katz--Tao bound. The fine tube shadings are induced by the retained point sets in the grains. Indeed $Y_1$ was selected by conditions on the common set of points, and each subsequent grain restriction retains all original fine incidences at any surviving point in its original $\rho$ parent. Thus multiplicity and angular broadness there are inherited without loss. Keep a dyadic level of the nonempty fine tube populations per parent by incidence mass, giving a balanced partitioning cover. The retained mass fraction and grain density are $\gtrapprox_\delta\delta^{3\eps_1+O(\eta)}$, and the exit and containment properties persist under these shading restrictions. This gives Conclusion (B). Otherwise retain the other half, so that
\begin{equation}\label{mLarge}m>c_0\delta^{-\boldsymbol\zeta}.\end{equation}

[b0535]
\medskip

[b0536]
\noindent{\bf Step 5.}
In Step 4, we fixed a choice of prism $Z\in\mathcal{Z}$. We will continue to fix this choice of $Z$, and in additional we will fix a choice of $W\in\mathcal{W}_Z$. As in Step 4, we can assume (by dyadic pigeonholing) that all relevant scales, multiplicities, etc.~are approximately the same (up to a factor of 2) for each $Z\in\mathcal{Z}$ and each $W\in\mathcal{W}_Z$).

[b0537]
In the arguments that follow, we will analyze the pairs $(\tilde\tubes'_Z[W],\tilde Y_5)_\rho$ constructed in Step 4. For notational convenience, we will refer to such a pair as $(\tilde\tubes,\tilde Y)_\rho$. Recall that this pair is $\gtrapprox_\delta \delta^{\eta}$ dense; the cardinality of $\tilde\tubes$ is given by \eqref{tubesInW}; and $m$ satisfies \eqref{mLarge}. In particular, we have
\begin{equation}\label{CFCTildeTubes}
\CFC(\tilde\tubes^W)\lessapprox_\delta 1.
\end{equation}

[NEW af693bed09d7f187d]
Apply Corollary \ref{coveringTubesBroadCor} to the genuine proxies with auxiliary $\zeta_*\leq\boldsymbol\zeta$, setting for Steps 5--11 $\boldsymbol\beta=\boldsymbol\omega\zeta_*/50<\min(\boldsymbol\zeta\boldsymbol\sigma,\boldsymbol\omega)/100$. Use exponent $\boldsymbol\beta/2$ in the corollary. Rename its refined pair $(\tilde\tubes,\tilde Y)_\rho$. Its balanced partitioning cover $\tubes_\tau$ gives broadness with subpower error and \begin{equation}\label{boundedOverlapSets}\sup_x\#\{T_\tau:x\in\bigcup_{\tilde T\in\tilde\tubes[T_\tau]}\tilde Y(\tilde T)\}\lessapprox_\delta\tau^{-\boldsymbol\beta/2}\leq\delta^{-\boldsymbol\beta}.\end{equation}

[b0540]
\medskip

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}

[NEW a915b970333877916]
Use the hull factors $V\subset W\cap T_\tau$. Choose a common dyadic class of dimensions $\theta\times\tau^\prime\times1$ by mass. Discard factors of density below $\delta^{2\eps_2}$, losing a negligible fraction since Step 6 gives average density $\gtrapprox_\delta\delta^{\eta+\eps_2}$. Rename the remaining union $(\tilde\tubes,\tilde Y)_\rho$.

[NEW a6c7e3efe56bdf2ce]
Step 7. Consider the almost-round case \begin{equation}\label{thetaBig}\theta\geq\delta^{\boldsymbol\zeta/10}\tau^\prime.\end{equation} Write $d=\rho/\tau^\prime$, $f=\rho/\theta$, $n_V=\#\tilde\tubes[V]$ and $v=|\tilde T|/|V|$. The grains are comparable to $\rho$ tubes before normalization. A contained axis has transverse components $O(\theta),O(\tau^\prime)$ and a longitudinal component bounded below after permuting axes of comparable lengths. A bounded shear in the John coordinates of $V$ straightens that axis, giving grain dimensions comparable to $d,f,1$ and $v\sim df$.

[NEW aa3aa1f07396d0d9d]
For $d\leq x\leq f$, undoing the normalization and aligning with a reference grain sends its $x$-neighborhood into a box of dimensions $O(\rho)\times O(x\tau^\prime)\times O(1)$, since $x\theta\leq\rho$. The contained grains have slopes and transverse offsets in intervals of lengths $O(\rho)$ and $O(x\tau^\prime)$ in the two short directions. Quantizing these at mesh $\rho$ gives $O((x/d)^2)$ classes. Within each class essential distinctness bounds the count by packing in a common $\rho\times\rho\times1$ box after straightening the reference axis of that class. The normalized neighborhood has volume $\gtrsim xf$, so $D\lesssim1$.

[NEW a1bc2c00eb6e4ccd6]
Contract the normalized family into the central half-ball. Positive slab tests have volume comparable to the strip width capped at one, and the inverse strips have at most comparable measure in the original normalized ball. The slab bound is therefore $\lessapprox_\delta\delta^{-\eps_2}$ by below-factorization. The convex bound is at most $m$ by \eqref{tubesInW}.

[NEW ac6b607dff54f23ee]
Apply Lemma \ref{ambientRelativeVolume} with loss $\eps_3$ using $\cF$ from Proposition \ref{EiffF} and $d\gtrsim\delta$. Undo the determinant and substitute the axiom bounds by the nonpositive convex and slab exponents. This gives

[NEW ac46519da96fd28e2]
\begin{equation}\label{boundForTildeTInsideV}\Big|\bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y(\tilde T)\Big|\gtrsim\delta^{2\eps_3}f^{\boldsymbol\omega}m^{-1}n_V|\tilde T|(m^{-3/2}n_V\sqrt v)^{-\boldsymbol\sigma}.\end{equation}

[NEW a6ce73f218445f9d4]
Put $p=|\tilde T|$ and $n_V=\#\tilde\tubes[V]$. Testing $V$ in the convex Katz--Tao axiom gives $n_Vp\lesssim m|V|$. Thus the bracket in \eqref{boundForTildeTInsideV} is at most $O(m^{-1/2}\sqrt{|V|/p})$. By \eqref{mLarge} and $|V|\lesssim\delta^{-\boldsymbol\zeta/10}\theta^2$ from \eqref{thetaBig}, its negative power contributes at least $\gtrsim\delta^{-9\boldsymbol\zeta\boldsymbol\sigma/20}(\rho/\theta)^{\boldsymbol\sigma}$. Sum \eqref{boundForTildeTInsideV} using disjointness within each $T_\tau$ and overlap at most $\delta^{-\boldsymbol\beta}$ across $T_\tau$. The retained mass in Step 6 and \eqref{tubesInW} give $\sum_V n_Vp\gtrapprox_\delta\delta^{2\eps_2}m|W|$. With $\eps_2$ sufficiently small, the result is
\begin{equation}\label{volumeBdTildeTubesMore}
\Big|\bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big|\gtrapprox_\delta \delta^{2\eps_3+\boldsymbol\beta-\boldsymbol\zeta\boldsymbol\sigma/4}(\rho/\theta)^{\boldsymbol\omega+\boldsymbol\sigma}|W|.
\end{equation}

[b0550]
\medskip

[NEW aa8ad22b8943db6be]
{\bf Step 8.} We use one pullback comparison in both almost-round estimates. Suppose $S\subset W$ has preimage under $\psi_Z$ contained in $\bigcup_TY_1(T)$, and $|S|\gtrapprox_\delta\delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}(\rho/q)^{\boldsymbol{\omega}+\boldsymbol{\sigma}}|W|$ for $\rho\leq q\leq s$. Take the mesh radius $\tau_i\leq qa/\rho$ immediately below $qa/\rho$. The shortest John axis of $\psi_Z^{-1}W$ is $\gtrsim sa/\rho\gtrsim\tau_i$. Cover that body by cubes of diameter $\tau_i$ in its John coordinates of total volume $O(|\psi_Z^{-1}W|)$. Every cube meeting the preimage of $S$ lies in a radius-$\tau_i$ ball centered on the retained union, hence contains at most $O(\lambda_i\tau_i^3)$ of it. Canceling the Jacobian gives $\lambda_i\gtrsim |S|/|W|$. Since $\tau_i\gtrsim\delta^{\eps_1} qa/\rho$ and $a\geq\delta$, the gain including the loss in \eqref{tubesVolumeBdDensity} is at least $\gtrapprox_\delta\delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5+\eps_1(3+\boldsymbol{\omega}+\boldsymbol{\sigma})}$, proving (A) when $\eps_1,\alpha$ are sufficiently small.

[NEW a43f3a2a616341750]
Apply the comparison to \eqref{volumeBdTildeTubesMore} with $q=\theta$. Here $\rho\leq\theta\leq s$, and the inverse images of the shadings are retained grain shadings and hence lie in $\bigcup_TY_1(T)$. The losses $2\eps_3+\boldsymbol{\beta}$ fit within the margin between $\boldsymbol{\zeta}\boldsymbol{\sigma}/4$ and $\boldsymbol{\zeta}\boldsymbol{\sigma}/5$. This completes the case of \eqref{thetaBig}.

[b0555]
\medskip

[b0556]
\noindent{\bf Step 9.}
We shall now return to the start of Step 7, except, instead of assuming \eqref{thetaBig}, we will instead suppose that
\begin{equation}\label{thetaSmall}
\theta< \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
Informally, \eqref{thetaSmall} says that the prisms $V\in\mathcal{V}_{T_\tau}$ are flat.

[b0557]
Recall that in Steps 4 and 5, we fixed a prism $Z\in\mathcal{Z}$ and a prism $W\in\mathcal{W}_Z$.  In this step, we will fix a $\tau$ tube $T_{\tau}\in \tubes_{\tau}$ and a $\theta\times\tau'\times 1$ prism $V\in\mathcal{V}_{T_{\tau}}$. Define $\tubes^\dag = \tilde\tubes[V]$ and let $Y^\dag$ be the restriction of $\tilde Y$ to $\tubes^\dag$. Thus $(\tubes^\dag,Y^\dag)_{\rho}$ is a set of $\rho$ tubes contained in $V$, and
\begin{equation}\label{goodFSConstant}
\FS( (\tubes^\dag)^V)\lessapprox_\delta \delta^{-\eps_2}.
\end{equation}
After pigeonholing, we may suppose that $(\tubes^\dag,Y^\dag)_{\rho}$ is $\gtrapprox_\delta\delta^{2\eps_2}$ dense.
For each ``stem'' $T^\dag_0 \in \tubes^\dag$, define the ``hairbrush''
\[
\mathcal{H}(T^\dag_0)=\{T^\dag\in\tubes^\dag\colon Y^\dag(T_0^{\dag} )\cap Y^\dag(T^{\dag})\neq\emptyset\}.
\]
We claim that for each tube $T^\dag_0\in\tubes^\dag$, the set
\begin{equation}\label{shadingOfX}
N_{(\tau'/\theta)\rho }(T^\dag_0) \cap \bigcup_{T^{\dag} \in\mathcal{H}(T^\dag_0)}Y^\dag(T^\dag)
\end{equation}
is contained in a rectangular prism of dimensions comparable to $\rho\times (\tau' /\theta)\rho \times 1$; we will call this rectangular prism $X=X(T^{\dag}_0)$. This claim follows from straightforward geometric considerations --- See Figure \ref{boxControllsHairbrushFigure}. Define $Y(X)$ to be the set \eqref{shadingOfX}, so $Y(X)\subset X$.

[b0558]
\begin{figure}[h!]
\centering
\begin{overpic}[scale=0.5]{box_controlls_hairbrush}
 \put (3,72) {$X(T^{\dag}_0)$}
 \put (12,54) {$T^{\dag}_0$}
 \put (73,53) {$V$}
\end{overpic}
\caption{All tubes (red) in this figure intersect the stem tube $T^\dag_0$ (black). Since each tube is contained in the $\theta\times\tau'\times 1$ prism $V$, each tube makes angle $\lesssim \theta/\tau'$ with the plane $\Pi(V)$. Since each red tube intersect $T^\dag_0$, the union of these tubes, intersected with the $(\tau'/\theta)\rho$ neighbourhood of $T^\dag_0$, are contained in the prism $X=X(T^{\dag}_0)$ (green) of dimensions $\frac{\theta}{\tau'}\cdot (\frac{\tau'}{\theta})\rho \times   (\frac{\tau'}{\theta})\rho \times 1=\rho\times  (\frac{\tau'}{\theta})\rho \times 1$.
}
\label{boxControllsHairbrushFigure}
\end{figure}

[b0559]
Next, we claim that if $\eps_2$ is chosen sufficiently small compared to $\eps_3$, then for a $\gtrapprox_\delta 1$ fraction of the tubes $T^\dag_0\in \tubes^{\dag}$ we have
\begin{equation}\label{YXBigShading}
| Y(X)| \gtrapprox_\delta \delta^{\eps_3}|X|,\quad \textrm{where}\ X = X(T^\dag_0).
\end{equation}
The estimate \eqref{YXBigShading} says that the shading $Y(X)$ is $\gtrapprox_\delta \delta^{\eps_3}$ dense. This is a standard Cordoba-type $L^2$ argument. In brief, let $Y^\ddag(T^\dag)\subset Y^\dag(T^\dag),\  T^\dag\in\tubes^\dag$ be a regular shading, in the sense of Definition \ref{regularShading}, with $|Y^\ddag(T^\dag)|\geq \frac{1}{2}|Y^\dag(T^\dag)|$. By pigeonholing, a $\gtrapprox_\delta 1$ fraction of the tubes $T^\dag_0\in \tubes^{\dag}$ satisfy
\begin{equation}\label{stillHighMult}
|\{x\in Y^\dag(T^\dag_0)\colon \# \tubes^\dag_{Y^\ddag}(x) \geq \frac{1}{4} \#\tubes^\dag_{Y^\dag}(x)\}| \gtrapprox_\delta\delta^{2\eps_1}|T^\dag_0|.
\end{equation}
For each point $x$ in the set on the LHS of \eqref{stillHighMult}, we can select a tube $T^\dag\in\tubes^\dag$ with $x\in Y^{\ddag}(T)$ and $\angle(\dir(T^\dag_0),\dir(T^\dag))\gtrapprox_\delta \tau$ (recall that in Step 5, we refined our pair $(\tilde\tubes,\tilde Y)_\rho$ to be broad with error $\lessapprox_\delta 1$ relative to $\tubes_\tau$). We now choose a $\delta/\tau$-separated set of points from the LHS of \eqref{stillHighMult}, and consider the corresponding tubes $\{T^\dag\}$. Since each shading $Y^{\ddag}(T^\dag)$ is regular, we have  that the sum of the volumes of these shadings, restricted to $X$, has volume $\gtrapprox_\delta \delta^{2\eps_1}|X|$:
\[
\sum_{\{T^{\dag}\} } |Y^{\ddag}(T^{\dag})\cap X| \gtrapprox_\delta \delta^{2\eps_1}|X|.
\]
Finally, we use a Cordoba-style $L^2$ argument to show that the corresponding shadings $\{Y^{\ddag}(T)\}$ are almost disjoint inside $X$; this gives \eqref{YXBigShading}.

[b0560]
Abusing notation, we will refine $\tubes^{\dag}$ so that each $T^\dag\in\tubes^\dag$ satisfies \eqref{YXBigShading}. By dyadic pigeonholing and replacing $\tubes^\dag$ by a $\approx_\delta 1$ refinement (abusing notation, we will continue to refer to this set as $\tubes^\dag$), we can select a number $M$ and a set $\mathcal{X}$ of essentially distinct $\rho\times\frac{\tau' \rho}{\theta}\times 1$ prisms of cardinality $\#\mathcal{X}=M^{-1}(\#\tubes^\dag)$, so that
\begin{itemize}
	\item[(a)] For each $X\in\mathcal{X}$, there are $\sim M$ tubes $T^\dag\in\tubes^\dag$ with $T^\dag\subset X$ and $X(T^\dag)$ comparable to $X$. Denote this latter set by $\tubes^\dag_X$.
	\item[(b)] Each set $\tubes^\dag[X],\ X\in\mathcal{X}$ has the same cardinality (up to a factor of 2).
\end{itemize}
Note that $\tubes^\dag_X\subset\tubes^\dag[X]$, but the two sets need not be equal; it could be the case that $\#\tubes^\dag[X]$ is much larger than $\#\mathcal{X}$. In particular, $\tubes^\dag = \bigsqcup_{X\in\mathcal{X}}\tubes^\dag_X$, but $\mathcal{X}$ might not be a partitioning cover of $\tubes^\dag$. For example, there could exist a tube in $\mathbb{T}^{\dag}[X]$ that is contained in a different prism $V'$; such a tube will be also be contained in the set $\mathbb{T}^{\dag}_{X'},$ where $X'$ a prism with orientation compatible with $V'$ (recall Figure \ref{boxControllsHairbrushFigure}). In particular, it is possible that $X$ and $X'$ intersect transversely.

[b0561]
\medskip

[b0562]
\noindent{\bf Step 10.}
In Step 9 we fixed a choice of $\tau$ tube $T_{\tau}\in \tubes_{\tau}$ and a $\theta\times\tau'\times 1$ prism $V\in\mathcal{V}_{T_{\tau}}$. We then constructed a pair $(\mathcal{X},Y)_{\rho\times\frac{\tau'}{\theta}\rho\times 1}$. The set $\mathcal{X}$ depended on the choice of prism $V\in\mathcal{V}_{T_{\tau}}$; we will highlight this dependence by writing $\mathcal{X}_V$. In this step we will analyze the interaction between different collections $\mathcal{X}_V$.

[b0563]
Define $\mathcal{V} = \bigcup_{T_\tau\in\tubes_\tau}\mathcal{V}_{T_\tau}$. Note that $\mathcal{V}$ is a set of $\theta\times\tau'\times 1$ prisms contained in $W$ (the set $W$ was fixed at Step 5). The quantity $M$ from Step 9 depends on the choice of $V$, but after pigeonholing and refining $\mathcal{V}$ we may suppose that this number is the same (up to a factor of 2) for every $V\in\mathcal{V}$.

[NEW a5ad0da50e2403dfb]
If $\boldsymbol\omega\geq4$, packing gives $\delta^{\boldsymbol\omega}(\#\tubes)((\#\tubes)\delta)^{-\boldsymbol\sigma}\lesssim\delta^{3\boldsymbol\sigma}$, so one $\delta^\eta$-dense shading gives (A) for $\alpha+\eta<3\boldsymbol\sigma$. Assume $\boldsymbol\omega<4$ and first take \begin{equation}\label{notTooMuchOverlap}M\leq\delta^{-\boldsymbol\zeta/10}|X|/|T^\dag|.\end{equation}

[b0565]
Recall from Figure \ref{boxControllsHairbrushFigure} that the prisms $X\in\mathcal{X}_V$ and $V$ have compatible orientations, in the sense that $X^V$ is a prism of dimensions comparable to $\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1$. Thus we will refer to the set $(\mathcal{X}_V^V,Y^V)_{\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1})$ as $(\tubes_{\frac{\rho}{\theta},V},Y_V)_{\frac{\rho}{\theta}}$.

[b0566]
We claim that
\begin{equation}\label{minOverlappingVs}
		\textrm{the sets}\ \Big\{\ \bigcup_{ X\in \mathcal{X}_V} Y(  X),\ V\in\mathcal{V}\Big\}\quad\textrm{are}\ \leq\delta^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
	\end{equation}
This claim follows from combining \eqref{boundedOverlapSets} and \eqref{disjointSetsV} (and noting that $\tau^{-\boldsymbol{\beta}}\leq \delta^{-\boldsymbol{\beta}}$).

[NEW a2ed075733c1bcba9]
Set $r=\rho/\theta$, $v=|X|\sim\rho^2\tau'/\theta$, $p=|\tilde T|\sim\rho^2$, and $k=mv/(Mp)$. Write $n_V=\#\mathcal X_V$. A convex body containing a subcollection of the $X$'s in $\mathcal X_V$ contains $\gtrsim M$ assigned tubes per $X$, with no repetitions by Step 9. The Katz--Tao test on those tubes, after the affine normalization and a fixed contraction of the normalized boxes into the central half-ball, gives $\CKT(\tubes_{r,V})\lesssim k$. Testing $V$ itself gives $Mn_Vp\lesssim m|V|$. Also $\sum_V n_V\gtrapprox_\delta \delta^{2\eps_2}m|W|/(Mp)$, since the assignments retain a subpower fraction of the tubes after Step 6, whose mass and the initial count in \eqref{tubesInW} give the factor $\delta^{2\eps_2}$. Finally, \eqref{notTooMuchOverlap} and \eqref{mLarge} give $k\gtrsim \delta^{-9\boldsymbol{\zeta}/10}$. A slab test containing a contracted box pulls back to a strip of width $O(|S|)$, since the box is in the central half-ball. It counts the $\gtrsim M$ assigned tubes of each such box in the normalization of $V$. The original slab bound in \eqref{goodFSConstant} and the subpower refinement in Step 9 give $\FS(\tubes_{r,V})\lessapprox_\delta\delta^{-2\eps_2}$, since the number of assigned tubes is comparable to $Mn_V$.

[NEW a13a7f331b26bf259]
Since $\theta\leq1$, we have $r\geq\delta$. The contracted boxes satisfy $D\lesssim1$ since each tested neighborhood is comparable to a single box and contains boundedly many essentially distinct boxes by packing. Apply Lemma \ref{ambientRelativeVolume} with loss $\eps_4$ and density from \eqref{YXBigShading}, using Proposition \ref{EiffF}. Substitute the upper Katz--Tao bound since $-1+3\boldsymbol{\sigma}/2\leq0$. By the slab bound and $v/|V|\sim r^2$, the resulting bracket is bounded above by
\[
k^{-3/2}\FS(\tubes_{r,V})n_V r
\lessapprox_\delta \delta^{-2\eps_2} k^{-1/2} (|V|/v)r
\sim \delta^{-2\eps_2} k^{-1/2}r^{-1}.
\]
Undoing the normalization and fixed contraction gives a local union volume $\gtrapprox_\delta \delta^{\eps_4+2\eps_2\boldsymbol{\sigma}}r^{\boldsymbol{\omega}+\boldsymbol{\sigma}} k^{\boldsymbol{\sigma}/2}(n_Vv/k)$. Sum over $V$ using \eqref{minOverlappingVs}. The sum of $n_Vv/k$ is $\gtrapprox_\delta\delta^{2\eps_2}|W|$. The power gain from $k$ absorbs these losses, since $\boldsymbol{\beta}<\boldsymbol{\sigma}\boldsymbol{\zeta}/100$ and $\eps_4$ can be chosen sufficiently small. Hence
\begin{equation}\label{tildeTubesLargeVolume}
\Big|\bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big|
\gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} r^{\boldsymbol{\omega}+\boldsymbol{\sigma}}|W|.
\end{equation}

[NEW a0f338a8c82987e7a]
{\bf Step 11.} Apply the pullback comparison of Step 8 to the union in \eqref{tildeTubesLargeVolume}, again with $q=\theta$. Containment in $W$ gives $\rho\leq\theta\leq s$, and the inverse image consists of retained grain shadings in $\bigcup_TY_1(T)$. Thus Conclusion (A) holds in the case of \eqref{notTooMuchOverlap}.

[NEW a594d513befad172d]
Step 12. Use the exponent of Definition \ref{broadnessDefn} again. In the complementary case
\begin{equation}\label{TooMuchOverlap}M>\delta^{-\boldsymbol\zeta/10}|X|/|\tilde T|.\end{equation}
Use the collection $\mathcal X$ of boxes from Step 9 with their $V$ labels, and put $\tilde\tubes_X=(\tilde\tubes[V])_X$. These populations are disjoint and have size comparable to $M$. Discard groups of relative shading density below a sufficiently small reciprocal-logarithmic multiple of $\delta^{2\eps_2}$. The average density from Step 6 ensures that at least half the shaded mass survives.

[b0579]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to each pair $(\tilde\tubes_X,\tilde Y)_\rho$, for each $X\in\mathcal{X}$. This yields a scale $\tilde\rho$ and a $\gtrapprox_\delta 1$ refinement $(\tilde\tubes_X',\tilde Y')_\rho$ that is broad with error $\lessapprox_\delta 1$ with regard to a balanced partitioning cover of $\tilde\rho$ tubes.

[NEW a6a3ae630a3234d8c]
Keep one dyadic radius class $\tilde\rho$ by mass. At a point the corollary counts $\lessapprox_\delta\delta^{-\boldsymbol\beta}$ active parents, using $\tilde\rho\geq\rho\geq\delta$. Within each cap, the direction strip of width $O(\rho)$ from containment in $X$ has $O(\tilde\rho/\rho)$ cells at scale $\rho$, with bounded multiplicity per cell at a point by essential distinctness. Thus the retained incidence mass $\gtrapprox_\delta\delta^{2\eps_2}M|\tilde T|$ is at most $\lessapprox_\delta\delta^{-\boldsymbol\beta}(\tilde\rho/\rho)|X|$. By \eqref{TooMuchOverlap} and $2\eps_2+\boldsymbol\beta<19\boldsymbol\zeta/200$,
\begin{equation}\label{tildeRhoBig}\tilde\rho\gtrapprox_\delta\delta^{-\boldsymbol\zeta/200}\rho.\end{equation}

[NEW a0a054abd5f9a8998]
In each $X$, use the groups of tubes assigned to the $\tilde\rho$ parents from the preceding broad cover. Retain groups of density $\gtrapprox_\delta\delta^{2\eps_2}$, preserving a subpower share of the mass. For such a group, enclose the intersection of its parent tube with $X$ in a prism $U$ of dimensions comparable to $\rho\times\tilde\rho\times1$. Its thin axis is normal to the broad plane of $X$, and its long axis $e_1$ is the planar projection of a child direction. The enclosure follows from the slab thickness of $X$ and the radius and length of the parent. Attach the original group to $U$, keeping separate labels if these enclosures coincide, and let $Y(U)$ be the union of its child shadings.

[NEW a5cc677e9da79a762]
Write $n$ for the population of the group and $\mu(x)$ for its shaded multiplicity. Broadness gives $\gtrsim\mu(x)^2$ ordered pairs making angle at least $\gamma\tilde\rho$ at each shaded point, where $\gamma\gtrapprox_\delta1$ is small enough by broadness and $\gamma\tilde\rho\gg\rho$ by \eqref{tildeRhoBig}. Parallel incidences have bounded multiplicity by packing. Each such pair overlaps in volume $O(\rho^3/(\gamma\tilde\rho))$. Thus Cauchy--Schwarz gives $|Y(U)|\gtrapprox_\delta \delta^{4\eps_2}\rho\tilde\rho$, by squaring the incidence mass and dividing by the integrated pair bound.

[NEW a26d58ff08e10e019]
Let $\mathcal Q$ be John boxes enclosing the inverse images under $\psi_Z$, with transported shadings $Y(Q)$ and assigned original grains $\mathcal P_Q$. The inverse map has norm $O(c)$, and each $Q$ contains an assigned grain. Its longest dimension is therefore comparable to $c$, and its shorter dimensions satisfy $\tilde a\gtrsim a$, $\tilde b\gtrsim b$ and $\tilde a\tilde b\sim ac\tilde\rho$ by the determinant. Keep a common dyadic level of these dimensions by mass. If $\tilde a>\delta^{-\eps_3}a$, take the largest density-mesh radius below $\tilde a$. Cubes of that diameter meeting $Q$ have total volume $O(|Q|)$, so some cube has density $\gtrapprox_\delta\delta^{4\eps_2}$ of the surviving fine union. A retained point in the cube centers the ball testing the mesh density. Then \eqref{tubesVolumeBdDensity} gives (A), since the radius is at least $\delta^{\eps_1}\tilde a$ and $\eps_1,\eps_2,\eta$ are small compared to $\eps_3$. Hence we may assume
\begin{equation}\label{aPrimeSmall}
\tilde a\leq\delta^{-\eps_3}a.
\end{equation}

[NEW ae73aa3b2b00cb28c]
Put $q=\tilde\rho$ in the normalized coordinates and write $A$ for the linear part of $\psi_Z^{-1}$. Child directions lie within $O(\rho)$ of the plane of $X$. Their planar projections have image lengths $\sim c$ because the original grains have length $\sim c$ and $\|A\|\lesssim c$. For the in-plane unit normal $e_2$ to $e_1$, put $s=|\operatorname{proj}_{(Ae_1)^\perp}Ae_2|$. The enclosure gives $sq\lesssim\tilde b\lesssim c\rho+sq$, by its planar parallelogram and its projection perpendicular to $Ae_1$. The determinant and thickness bounds give $\tilde b/c\geq\delta^{-\boldsymbol\zeta/400}\rho$, hence $sq\sim\tilde b$. The planar area formula gives angular distortion comparable to $s/c$ on the projected directions, since the area factor is $|Ae_1|s$ and the image lengths are $\sim c$. The normal components cost angle $O(\rho)$. Thus a physical cap of radius $h\geq\rho$ tests at most two normalized caps of radius $O(hc/s)$, proving relative broadness at physical radius $\tilde\rho=\tilde b/c$.

[NEW a6a35f0cff6b43707]
Restrict each original grain shading to its retained inverse-image child shading, keeping all associated fine incidences there. The per-grain fine multiplicity from the input decomposition and the retained levels transfers the shaded mass to a $\gtrapprox_\delta\delta^{2\eps_2}$ dense fine refinement $(\tubes',Y')_\delta$. Its shaded union is $\bigcup_QY(Q)$. Each $Y(Q)$ is the union of the retained shadings from $\mathcal P_Q$ and has density $\gtrapprox_\delta\delta^{8\eps_2}$.

[b0589]
The pair $(\mathcal{Q},Y)_{\tilde a\times \tilde b\times c}$ has some of the desired properties from Conclusion (C) of Lemma \ref{WiderGrainsSmallCKT}. Observe that for each $Q\in\mathcal{Q},$ $\dir(Q)$ is defined up to uncertainty $\tilde\rho$. Thus after a refinement of $\mathcal{Q}$ and $\tubes'$, we can find a set of $\tilde\rho$ tubes $\tubes_{\tilde\rho}$ and a partition $\mathcal{Q}=\bigsqcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\mathcal{Q}_{T_{\tilde\rho}}$, so that each $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ is contained in $T_{\tilde\rho}$ and satisfies $\angle(\dir(Q),\dir(T_{\tilde\rho}))\leq\tilde\rho$.

[NEW a6049eac74c71d8b9]
At $x\in Y(Q)$ count the contributing old grains with labels. Their coarse directions have the cap bound just proved. Each has comparably many shaded fine directions, broad on its $\rho$ cap with error $\lessapprox_\delta\delta^{-2\eps_2}$. A test cap of radius $h$ meets only grain directions within $O(\max(h,\rho))$ of its center, and within each eligible grain counts a fraction at most $\lessapprox_\delta\delta^{-2\eps_2}\min(1,(h/\rho)^{\boldsymbol\beta})$. The normalized angular factors multiply to $(h/\tilde\rho)^{\boldsymbol\beta}$. This passes to direction counts because only boundedly many parallel fine tubes meet $x$.

[b0591]
Note that even though the conclusion of Lemma~\ref{broadnessAcrossScales} is a statement about multi-sets, here it is also true in the sense of sets.  Indeed,  Item (ii) of Definition~\ref{twoScaleGrainsDecomp} says that for each point $x\in \bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}}}Y(Q)$, we have that the sets
$\{ \dir (T):  T\in \tubes[T_\rho] \text{ and } x\in Y'(T)\cap Y'(P)\}$ are disjoint, as $P$ ranges over the elements of $\bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}} } \mathcal{P}_Q$ that are contained in $T_\rho$.
 In particular, we can construct a set $\tubes_{\tilde\rho}$ of $\tilde\rho$ tubes that covers $\tubes'$, so that $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ relative to  $\tubes_{\tilde{\rho}}$.

[b0592]
\medskip

[b0593]
\noindent{\bf Step 14}.

[b0594]
We would like to show that $(\tubes',Y')_\delta$, $\mathcal{Q}$ and its associated shading $Y$, and $\tilde\tubes$ satisfy Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT}. First, the prisms in $\mathcal{Q}$ might not be essentially distinct. This can be fixed, however, using the same argument as was employed in Step 5 from the proof of Lemma \ref{squareGrainsGetLonger}. In brief, we merge comparable prisms from $\mathcal{Q}$ into a single prism. Denote the resulting set of prisms by $\tilde{\mathcal P}$; these are essentially distinct prisms of dimensions comparable to $\tilde a\times\tilde b\times c$. Let $\tilde Y$ be the shading on the prisms of $\tilde{\mathcal{P}}$ obtained by taking the union of the shadings $Y(Q),\ Q\subset \tilde P$. We define
\[
\mathcal{P}_{\tilde P}=\bigcup_{\substack{Q\in\mathcal{Q}\\ Q\subset\tilde P}}\mathcal{P}_Q.
\]
 Note that if $P\in\mathcal{P}_{\tilde P}$, then $\angle(\dir(P),\dir(\tilde P))\lesssim \tilde b/c =\tilde\rho$. Thus after enlarging $\tilde a$ and $\tilde b$ by a constant factor if needed, we can ensure that if (i): $T\cap P\neq\emptyset$, (ii): $T$ exists $P$ through its long ends, and (iii): $P\in\mathcal{P}_{\tilde P}$, then $T\cap\tilde P\neq\emptyset$ and $T$ exists $\tilde P$ through its long ends.
At this point, the pair $(\tubes',Y')_\delta$ and $(\tilde{\mathcal{P}},\tilde Y)_{\tilde a\times\tilde b\times c}$ satisfy some of the requirements of Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT}. The situation matches the setup at the end of Step 5 in the proof of Lemma \ref{squareGrainsGetLonger}.

[b0595]
We now proceed with the same argument that was used in Steps 6 -- 8 from the proof of Lemma \ref{squareGrainsGetLonger}. We conclude that either Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds (this is the same as Conclusion (A) of Lemma \ref{squareGrainsGetLonger}), or else there is a set $\tubes_{\tilde\rho}$ and a further refinement of $(\tubes',Y')_\delta$ and $(\tilde P,\tilde Y)_{\tilde a\times\tilde b\times c}$ that satisfies Items (i), (ii), and (iii) of Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT} (Items (i), (ii), and (iii) of Conclusion (C) from Lemma \ref{squareGrainsGetLonger}). Note that Item (iv) Conclusion (C) is also satisfied, since $\tilde\rho\geq\delta^{-\boldsymbol{\zeta}/400}\rho$. We conclude that Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT} holds.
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

[NEW ac3ece86302d59e89]
In each normalized $W$, take a maximal separated tube net from \eqref{densityOfTildeBNbhd}, enlarge it by a fixed factor, and assign each prism to a containing tube. Contract by a fixed factor and extend each contracted axis about its nearest point to the origin to a unit segment, giving tubes of radius $c\tilde b\leq1/8$ in the unit ball. Each tube still contains its contracted assigned prisms and shading. Color conflicting extended tubes by packing the original net at angular and transverse spacing $\tilde b$ and longitudinal spacing one. One color retains a constant share by population. Keep a dyadic level of assigned populations in this parent, at subpower cost. Write $\tubes_W$ for these tubes, $h_W$ for the population of each up to a factor of two, and $n_W\sim h_W\#\tubes_W$ for their total assigned population. Shade the tubes by intersection with the contracted local shaded union. Equation \eqref{densityOfTildeBNbhd} gives density $\gtrsim a^{\eta_1}$.

[NEW a9c3b5077aee6519d]
Pulling back slab tests, whose capped widths are $O(|S|)$ when a unit tube is counted, and using assigned balance gives $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Similarly every convex test, pulled back from the normalization of $W$, counts disjoint assigned prisms, giving $\CKT(\tubes_W)\lesssim m |W||T|/(h_W|P|)$ for a coarse tube $T\in\tubes_W$. If $\tilde b\leq a^{\eps/5}$, the density and slab bounds meet the hypotheses of $\TcE(\sigma,\omega)$ with loss $\eps/2$ by taking $\eta_1$ sufficiently small. Its dimensionless factor $\CKT(\tubes_W)^{3\sigma/2-1}(\#\tubes_W)^{1-\sigma}|T|^{1-\sigma/2}$ is bounded above by a constant: use $\CKT(\tubes_W)\gtrsim\max(1,(\#\tubes_W)|T|)$ and $\#\tubes_W\lesssim |T|^{-2}$. Hence for $\tilde b>a^{\eps/5}$ one tube's shading gives the same lower bound with loss $a^{\eps/2+O(\eta_1)}$ and scale factor $b^\omega$.

[b0208]
We know that each prism $W\in\mathcal{W}$ has the same dimensions up to a factor of 2; call these dimensions $s\times t\times 1$. Then for each $W\in\mathcal{W}$ and each $T\in \tubes_W$, we have that $\phi_W^{-1}(T)$ is comparable to a rectangular prism of dimensions $s\tilde b\times t\tilde b\times 1$.

[NEW a1e85c11a3271c253]
Undo both normalizations and take John boxes $\hat{\mathcal P}$ of longest side $\sim1$ by the preceding dimensions. Each box contains its assigned prisms, so its shorter dimensions $a',b'$ satisfy $a'\gtrsim a$ and $b'\gtrsim b$. Also $|\hat P|\sim |W||T|$. Put $N=\#\mathcal P$, $J=\#\mathcal W$ and $L=\min_{W,\hat P}|\hat P|/(|P|\sqrt{h_W})$, with the minimum over boxes in their assigned parent.

[NEW a88e416535692516d]
Substituting the convex bound with $3\sigma/2-1\leq0$ and undoing both normalizations, the contribution of $W$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-\sigma/2}n_W(|W|^{1/2}L/n_W)^\sigma$. Here $n_W\leq\#\mathcal P_1[W]\lessapprox_a N/J$ by the original balance. Summing the disjoint contributions, with $\sum_W n_W\gtrapprox_a a^{\eta_1}N$, gives
\begin{equation}\label{secondEstimateBigcupCalP}
\Big|\bigcup_PY(P)\Big|\gtrapprox_a
a^{\eps/2+O(\eta_1)} b^\omega m^{-1}N|P|(m^{-3/2}N|P|^{1/2})^{-\sigma}
[J|W|^{1/2}]^\sigma L^\sigma .
\end{equation}

[b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.

[NEW af85b0ccabd57bf31]
The contained population calculation below proves
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2
\end{equation}
for every box in $W$. Thus $L\gtrsim D^{-1}$, and the preceding slab estimate gives \eqref{desiredIneqForPropEiffF} for sufficiently small $\eta_1$.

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


### `weakerPropEquivDE` (Lemma 6.4) after this entry, in full

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

[NEW a1f37615d379bf5c1]
Fix $\omega^\prime\geq\omega+t$. Choose successive small exponents $\zeta_1,\ldots,\zeta_5$ and a working $\eta$. Start with a $\delta^{\eta/3}$ dense family having slab constant at most $\delta^{-\eta/3}$. Write $N,m$ for its original population and convex constant. We seek \begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega^\prime-\alpha}m^{-1}N|T|(m^{-3/2}N|T|^{1/2})^{-\sigma}.\end{equation}

[NEW a38a859b9ef37d68f]
The right-hand coefficient is $(Nu/m)^{1-3\sigma/2}(\sqrt N\,u)^\sigma$ with $u=|T|$. Its first base is bounded by the unit-ball test. Keep tubes of density at least $\delta^{\eta/3}/2$. There are $\gtrsim\delta^{\eta/3}N$ of these, so their slab constant is $O(\delta^{-2\eta/3})\leq\delta^{-\eta}$ for small $\delta$. If some subset of relative size at least $\delta^\eta$ has convex Frostman constant at most $\delta^{-\zeta_4}$, restrict to it for the trichotomy.

[b0267]
If $\zeta_4$ and $\eta$ are chosen sufficiently small compared to $\zeta_1,\zeta_2,\zeta_3$, then we can apply Proposition \ref{tubeTricotProp} to $(\tubes,Y)_{\delta}$, with $\zeta_1,\zeta_2,\zeta_3$ as specified above. We will select $\zeta_1=\zeta_1(\omega)$ and $\eta$ sufficiently small so that if Conclusion (A) of Proposition \ref{tubeTricotProp} holds, then we can use Theorem \ref{WZThm52} to conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega},
\]
and hence \eqref{desiredOmegaOmegaPrimeVolumeBd} holds provided we choose $\alpha(\omega,t)\leq t$. Henceforth we shall assume that Conclusion (A) of Proposition \ref{tubeTricotProp} does \emph{not} hold.

[b0268]
\medskip

[NEW af24c7f8d9c190588]
We use the following volume comparison in the two cases involving tube covers. Take equal-radius parent tubes $P$, each with a local shaded family of thinner tubes contained in it and of density at least $\delta^{O(\eta)}$ on average. Tile space by cubes of side the parent radius $r$. For each parent take a dyadic level of the density of its child union on these cubes that preserves a reciprocal logarithmic fraction of its incidence mass, and restrict its child shadings to that level. There are polynomially many cubes and child tubes, so levels below $\delta^C$ contribute negligible mass for large fixed $C$. If the selected density is $\lambda_P$, the local retained union has volume $\lesssim\lambda_P|P|$ because $O(r^{-1})$ cubes meet $P$. Shade $P$ by its intersections with radius-$r$ balls centered at one retained point of each selected cube. This is $\gtrapprox_\delta\delta^{O(\eta)}$ dense: each selected cube contains at most $O(r|T|)$ shading per child, so the retained mass requires $\gtrapprox_\delta\delta^{O(\eta)}r^{-1}$ cubes, whose balls have bounded overlap and intersect $P$ in volume $\gtrsim r^3$ each. At each point in the parent shading the full child union has density $\gtrsim\lambda_P$ in a ball of radius $O(r)$. Integrating and using Fubini gives a lower bound for the child union by the parent shading union volume times $\inf_P\lambda_P$. Thus at each transition we may multiply by the least local retained child union volume in parent coordinates. Applying this from fine to coarse allows later restrictions of parent shadings without changing the previous comparison.

[NEW a06fc16e68e4bd0f6]
For a normalized family of $d$ tubes of $\gtrapprox_\delta\delta^{O(\eta)}$ dense shading and $\CFC\lessapprox_\delta\delta^{-a}$, write $n$ for its population and $v$ for its tube volume. Both $\CKT\lessapprox_\delta\delta^{-a}nv$ and $\FS\lessapprox_\delta\delta^{-a}$. The former may be substituted into $\cE$ since $-1+3\sigma/2\leq0$. For any fixed loss $L>0$, this gives a normalized union lower bound $\gtrapprox_\delta\delta^{L+a}d^{\omega'}(\sqrt n\,v)^\sigma$. Apply $\cE$ with loss $L$ for $d\leq\delta^{L/4}$ and $\eta$ sufficiently small. For larger $d$ the same estimate follows from one shading, since $d^2>\delta^{L/2}$ and $\sqrt n\,v\lesssim1$ by tube packing.

[NEW a2b6781b87ccad848]
In trichotomy case (B) perform the volume comparison at the scales $\tau$ and $\rho$. At the outer and inner transitions use the preceding estimate with $\omega'$ and $a=\zeta_2$ at both transitions. At the middle ratio $d=\tau/\rho\leq\delta^{\zeta_1/5}$ the population satisfies $nv\gtrsim\delta^{\zeta_2}$ and the convex Katz--Tao constant is $\lesssim\delta^{-\zeta_2}$, giving a Frostman slab constant $\lesssim\delta^{-2\zeta_2}$. Apply $\cD(\sigma,\omega)$ with loss $L$ and $\zeta_2$ sufficiently small. Its resulting factor $nv(n\sqrt v)^{-\sigma}$ is $(\sqrt n\,v)^\sigma(nv)^{1-3\sigma/2}$, so this middle baseline costs at most a further $\delta^{\zeta_2}$.

[NEW a2c53455a5e5ec7a4]
Balance makes the product of the three populations comparable up to subpower factors to $\#\tubes$ after refinement; the three normalized tube volumes multiply to $|T|$ up to constants. The scale factors multiply to $\delta^{\omega'}(\rho/\tau)^{\omega'-\omega}\geq\delta^{\omega'-\zeta_1 t/5}$. Thus the union is $\gtrapprox_\delta\delta^{\omega'-\zeta_1t/5+3L+3\zeta_2}((\#\tubes)^{1/2}|T|)^\sigma$. Population refinements here cost at most $\delta^{O(\eta)}$ beyond subpower factors. The strict gain persists when $L,\zeta_2$ are small compared to $\zeta_1t$.

[b0274]
\medskip

[NEW a4ae6b73099a38e52]
In case (C) apply Proposition \ref{aLLbProp}(B) with loss $\zeta_2\omega/200$, taking $\zeta_3$ and $\eta$ sufficiently small. The aspect condition gives an improvement in the scale exponent of at least $\zeta_2\omega/200$. Its population factor is $((\#\tubes)^{1/2}|T|)^\sigma$ for the retained family. The comparison with \eqref{desiredOmegaOmegaPrimeVolumeBd} in the preceding case applies here with the same $\delta^{O(\eta)}$ population loss.

[b0277]
\medskip

[b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).

[b0279]
If the prisms in $\mathcal{W}$ are flat, in the sense that they are comparable to $a\times b\times 1$ prisms with $a\leq\delta^{\zeta_5}b$, then we can apply Proposition \ref{aLLbProp}(A) with $\eps_3 = \zeta_5\omega'/2$ to conclude that
\begin{equation}\label{conclusionStep4Flat}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{\omega'+\eps_3}\Big(\frac{b}{a}\Big)^{\omega'} (m')^{-1}(\#\tubes')|T|\big((m')^{-3/2}(\ell') (\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
&\gtrapprox \delta^{\omega'-\frac{\zeta_5\omega'}{2}+2\eta}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{split}
\end{equation}
In the second inequality, we used the fact that $\#\tubes'\geq \delta^{\eta}\#\tubes$; $\ell':=\FS(\tubes')\lessapprox \delta^{-\eta}$; $m':=\CKT(\tubes')\leq m$; and $\sigma\leq 2/3$. We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_5\omega}{4} \leq\frac{\zeta_5\omega'}{4}  $ and $\eta>0$ is chosen sufficiently small.

[b0280]
Finally, we consider the case where the prisms in $\mathcal{W}$ are not flat, in the sense that $a\geq\delta^{\zeta_5}b$. In this case we can replace each prism $W\in\mathcal{W}$ by its $b$-neighbourhood, and then refine the corresponding set of $b$-tubes $\tubes_b$ by a factor of $(b/a)^3 \leq \delta^{-3\zeta_5}$ (this is the number of essentially distinct $a\times b\times 1$ prisms that can fit inside a $b$ tube) so that the tubes in $\tubes_b$ are essentially distinct. Since $|W|\lessapprox_\delta \delta^{\zeta_4}$ and $a\geq\delta^{\zeta_5}b$, we have
\begin{equation}\label{lowerBdOnB}
b\lessapprox_\delta \delta^{\zeta_4/2 - \zeta_5}\leq \delta^{\zeta_4/3}.
\end{equation}
To recap, the set $\tubes_b$ has the following properties.
\begin{itemize}
	\item $\CKT(\tubes_b)\lesssim \frac{b}{a}\CKT(\mathcal{W})\lessapprox_\delta \delta^{-\zeta_5}\leq b^{-3\zeta_5/\zeta_4}.$
	\item $\FS(\tubes_b)\lesssim\delta^{-3\zeta_5}\FS(\mathcal{W})\lessapprox_\delta \delta^{-3\zeta_5}\FS(\tubes) \lessapprox_\delta \delta^{-3\zeta_5-\eta}$.
	\item For each $T_b\in\tubes_b$, we have $\CFC(\tubes^{T_b})\lesssim \frac{b}{a}\CFC(\tubes^{W})\lessapprox_\delta \delta^{-\zeta_5}$, where $\mathcal{W}\ni W\subset T_b$ is the prism containing all of the tubes in $\tubes[T_b]$.
	\item For each $T_b\in\tubes_b$, we have $\#\tubes^{T_b} \lessapprox_{\delta}  \CKT(\mathcal{W}) \frac{b}{a}  \#\tubes^W \lessapprox_{\delta}  \frac{b}{a} m \frac{|W|}{|T|} \lessapprox_{\delta} \delta^{-2\zeta_5} m \frac{|T_b|}{|T|}.$
\end{itemize}
(For the second item above, we make crucial use of the fact that $\FS(\tubes)\leq\delta^{-\eta}$, which is why the conclusion of Lemma \ref{weakerPropEquivDE} only says that $\TcE(\sigma,\omega'-\alpha)$ is true, rather than the superficially stronger statement $\cE(\sigma,\omega'-\alpha)$).

[NEW affe51df53c7eb594]
For the almost-round factors choose a fresh loss $L>0$ small compared to $\zeta_4t$, then perform the volume comparison above at radius $b$, using the fine families of the retained factors assigned to the parents. Select a dyadic population level of parents by the mass of their assigned families. The shadings on retained fine tubes are still individually dense, so the comparison gives dense shadings on the parents. The bounds of Step 4, together with $b\leq\delta^{\zeta_4/3}$, allow $\cD(\sigma,\omega)$ on the parent family with loss $L$ when $\zeta_5,\eta$ are sufficiently small. Apply the local estimate from the preceding comparison to the fine families at $d=\delta/b$ and $a=O(\zeta_5)$.

[NEW a69d1f72e0b5ace32]
Write $n_P$ for the fine population in one parent and $v=|T|/|T_b|$ for the normalized volume. The original convex Katz--Tao test gives $n_Pv\leq m$. Therefore $(\sqrt{n_P}\,v)^\sigma$ dominates $m^{-1}n_Pv(m^{-3/2}n_P\sqrt v)^{-\sigma}$, since their ratio in the reverse order is $(n_Pv/m)^{1-3\sigma/2}$. Multiply by the parent estimate. The retained assigned populations give $n_P\#\tubes_b\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}N$, and the volume ratios cancel. The scale factor is $\delta^{\omega'}b^{\omega-\omega'}\geq\delta^{\omega'-\zeta_4t/3}$. Losses in this case are at most $\delta^{2L+O(\zeta_5+\eta)}$ up to subpower factors, including the population discarded at Step 4. Taking $L,\zeta_5,\eta$ sufficiently small relative to $\zeta_4t$ gives \eqref{desiredOmegaOmegaPrimeVolumeBd} with $\alpha>0$ independent of $\omega^\prime$. For $\delta$ bounded below, one shading suffices by packing.


## Obligations

### O-patch:WiderGrainsSmallCKT

Is the proof of `WiderGrainsSmallCKT` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:weakerPropEquivDE

Is the proof of `weakerPropEquivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:ambient-relative-volume

Is the proof of the new unit `new:ambient-relative-volume` (operation above) a complete and correct proof of its statement?

### O-ref:secondEstimateBigcupCalP@b0214

The kept passage below (block b0214 of `EiffF`) refers to `secondEstimateBigcupCalP`. That label was defined by text this entry removes and is now defined by the new block a88e416535692516d of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `secondEstimateBigcupCalP`:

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

New text of `secondEstimateBigcupCalP`:

[NEW a88e416535692516d]
Substituting the convex bound with $3\sigma/2-1\leq0$ and undoing both normalizations, the contribution of $W$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-\sigma/2}n_W(|W|^{1/2}L/n_W)^\sigma$. Here $n_W\leq\#\mathcal P_1[W]\lessapprox_a N/J$ by the original balance. Summing the disjoint contributions, with $\sum_W n_W\gtrapprox_a a^{\eta_1}N$, gives
\begin{equation}\label{secondEstimateBigcupCalP}
\Big|\bigcup_PY(P)\Big|\gtrapprox_a
a^{\eps/2+O(\eta_1)} b^\omega m^{-1}N|P|(m^{-3/2}N|P|^{1/2})^{-\sigma}
[J|W|^{1/2}]^\sigma L^\sigma .
\end{equation}

Kept passage:

[b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block af85b0ccabd57bf31 of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW af85b0ccabd57bf31]
The contained population calculation below proves
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2
\end{equation}
for every box in $W$. Thus $L\gtrsim D^{-1}$, and the preceding slab estimate gives \eqref{desiredIneqForPropEiffF} for sufficiently small $\eta_1$.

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


### O-ref:desiredOmegaOmegaPrimeVolumeBd@b0267

The kept passage below (block b0267 of `weakerPropEquivDE`) refers to `desiredOmegaOmegaPrimeVolumeBd`. That label was defined by text this entry removes and is now defined by the new block a1f37615d379bf5c1 of `weakerPropEquivDE`. Does the passage still hold, read with the new text in place of the old?

Old text of `desiredOmegaOmegaPrimeVolumeBd`:

[REMOVED b0263]
\begin{proof}
Let $\alpha = \alpha(\sigma, \omega,t)>0$ be a small number to be specified below. Let $\eta,\kappa>0$ be small numbers that depend on $\omega,\omega',$ and $\sigma$. Our goal is to prove that if $(\tubes,Y)_{\delta}$ is $\delta^{\eta}$ dense with $\FS(\tubes)\leq\delta^{-\eta}$, then
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_{T\in\tubes}\Big|\geq \kappa\delta^{\omega'-\alpha}m^{-1}(\#\tubes)|T|\Big( m^{-3/2} (\#\tubes)|T|^{1/2} \Big)^{-\sigma},
\end{equation}
with $m = \CKT(\tubes)$. Note that the estimate \eqref{desiredOmegaOmegaPrimeVolumeBd} is slightly stronger than the desired estimate $\TcE(\sigma, \omega'-\alpha)$, since there is no additional $\delta^{\eps}$ loss; this stronger estimate is possible since $\omega'-\omega>0$, which gives us a bit of ``wiggle room.''

New text of `desiredOmegaOmegaPrimeVolumeBd`:

[NEW a1f37615d379bf5c1]
Fix $\omega^\prime\geq\omega+t$. Choose successive small exponents $\zeta_1,\ldots,\zeta_5$ and a working $\eta$. Start with a $\delta^{\eta/3}$ dense family having slab constant at most $\delta^{-\eta/3}$. Write $N,m$ for its original population and convex constant. We seek \begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega^\prime-\alpha}m^{-1}N|T|(m^{-3/2}N|T|^{1/2})^{-\sigma}.\end{equation}

Kept passage:

[b0267]
If $\zeta_4$ and $\eta$ are chosen sufficiently small compared to $\zeta_1,\zeta_2,\zeta_3$, then we can apply Proposition \ref{tubeTricotProp} to $(\tubes,Y)_{\delta}$, with $\zeta_1,\zeta_2,\zeta_3$ as specified above. We will select $\zeta_1=\zeta_1(\omega)$ and $\eta$ sufficiently small so that if Conclusion (A) of Proposition \ref{tubeTricotProp} holds, then we can use Theorem \ref{WZThm52} to conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega},
\]
and hence \eqref{desiredOmegaOmegaPrimeVolumeBd} holds provided we choose $\alpha(\omega,t)\leq t$. Henceforth we shall assume that Conclusion (A) of Proposition \ref{tubeTricotProp} does \emph{not} hold.


### O-ref:desiredOmegaOmegaPrimeVolumeBd@b0279

The kept passage below (block b0279 of `weakerPropEquivDE`) refers to `desiredOmegaOmegaPrimeVolumeBd`. That label was defined by text this entry removes and is now defined by the new block a1f37615d379bf5c1 of `weakerPropEquivDE`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `desiredOmegaOmegaPrimeVolumeBd`: printed under the first obligation for this label.)

Kept passage:

[b0279]
If the prisms in $\mathcal{W}$ are flat, in the sense that they are comparable to $a\times b\times 1$ prisms with $a\leq\delta^{\zeta_5}b$, then we can apply Proposition \ref{aLLbProp}(A) with $\eps_3 = \zeta_5\omega'/2$ to conclude that
\begin{equation}\label{conclusionStep4Flat}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{\omega'+\eps_3}\Big(\frac{b}{a}\Big)^{\omega'} (m')^{-1}(\#\tubes')|T|\big((m')^{-3/2}(\ell') (\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
&\gtrapprox \delta^{\omega'-\frac{\zeta_5\omega'}{2}+2\eta}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{split}
\end{equation}
In the second inequality, we used the fact that $\#\tubes'\geq \delta^{\eta}\#\tubes$; $\ell':=\FS(\tubes')\lessapprox \delta^{-\eta}$; $m':=\CKT(\tubes')\leq m$; and $\sigma\leq 2/3$. We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_5\omega}{4} \leq\frac{\zeta_5\omega'}{4}  $ and $\eta>0$ is chosen sufficiently small.


### O-ref:mLarge@b0537

The kept passage below (block b0537 of `WiderGrainsSmallCKT`) refers to `mLarge`. That label was defined by text this entry removes and is now defined by the new block ac681c6700feb8bed of `WiderGrainsSmallCKT`. Does the passage still hold, read with the new text in place of the old?

Old text of `mLarge`:

[REMOVED b0534]
In summary, if \eqref{mSmall} holds, then Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. Henceforth we will suppose that \eqref{mSmall} fails, i.e.
\begin{equation}\label{mLarge}
m > \delta^{-\boldsymbol{\zeta}}.
\end{equation}

New text of `mLarge`:

[NEW ac681c6700feb8bed]
If $m\leq c_0\delta^{-\boldsymbol\zeta}$ on at least half the $Z$, keep the original grains indexed by $\tilde\tubes_Z'$ and pull back their shadings. Testing $\mathcal P'\langle2\square(P)\rangle$ only sees its own coarse cell, hence only one $Z$. Proxy comparison and a sufficiently small absolute $c_0$ give the required local Katz--Tao bound. The fine tube shadings are induced by the retained point sets in the grains. Indeed $Y_1$ was selected by conditions on the common set of points, and each subsequent grain restriction retains all original fine incidences at any surviving point in its original $\rho$ parent. Thus multiplicity and angular broadness there are inherited without loss. Keep a dyadic level of the nonempty fine tube populations per parent by incidence mass, giving a balanced partitioning cover. The retained mass fraction and grain density are $\gtrapprox_\delta\delta^{3\eps_1+O(\eta)}$, and the exit and containment properties persist under these shading restrictions. This gives Conclusion (B). Otherwise retain the other half, so that
\begin{equation}\label{mLarge}m>c_0\delta^{-\boldsymbol\zeta}.\end{equation}

Kept passage:

[b0537]
In the arguments that follow, we will analyze the pairs $(\tilde\tubes'_Z[W],\tilde Y_5)_\rho$ constructed in Step 4. For notational convenience, we will refer to such a pair as $(\tilde\tubes,\tilde Y)_\rho$. Recall that this pair is $\gtrapprox_\delta \delta^{\eta}$ dense; the cardinality of $\tilde\tubes$ is given by \eqref{tubesInW}; and $m$ satisfies \eqref{mLarge}. In particular, we have
\begin{equation}\label{CFCTildeTubes}
\CFC(\tilde\tubes^W)\lessapprox_\delta 1.
\end{equation}


### O-ref:thetaBig@b0556

The kept passage below (block b0556 of `WiderGrainsSmallCKT`) refers to `thetaBig`. That label was defined by text this entry removes and is now defined by the new block a6c7e3efe56bdf2ce of `WiderGrainsSmallCKT`. Does the passage still hold, read with the new text in place of the old?

Old text of `thetaBig`:

[REMOVED b0545]
\noindent{\bf Step 7.}
We first consider the case where the prisms $\mathcal{V}_{T_\tau}$ from Step 6 are almost tubes, in the sense that
\begin{equation}\label{thetaBig}
\theta\geq \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
If \eqref{thetaBig} is true, then each set $\tilde\tubes^V$ consists of prisms of dimensions $\frac{\rho}{\tau'}\times\frac{\rho}{\theta}\times 1$. The pair $(\tilde\tubes^V,\tilde Y^V)_{\rho/\tau'\times  \rho/\theta \times 1}$ is $\gtrapprox_\delta\delta^{2\eps_2}$ dense. Let us suppose for the moment that
\begin{equation}\label{rhoSmallDeltaSqrtEps2}
\rho\leq\delta^{\sqrt \eps_2}.
\end{equation}
If we select $\eps_2$ sufficiently small so that $\eps_2 \leq \frac{1}{2}\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}$, and hence $\frac{8\eps_2\boldsymbol{\beta}}{\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}-8\eps_2}\leq \frac{16\sqrt\eps_2}{\boldsymbol{\omega}}$, then by \eqref{tauNotTooSmall} and \eqref{tauPrimeSize}, we have $\delta^{2\eps_2}\geq \big(\frac{\rho}{\tau'}\big)^{\frac{32\sqrt{\eps_2}}{\boldsymbol{\omega}}}$.

New text of `thetaBig`:

[NEW a6c7e3efe56bdf2ce]
Step 7. Consider the almost-round case \begin{equation}\label{thetaBig}\theta\geq\delta^{\boldsymbol\zeta/10}\tau^\prime.\end{equation} Write $d=\rho/\tau^\prime$, $f=\rho/\theta$, $n_V=\#\tilde\tubes[V]$ and $v=|\tilde T|/|V|$. The grains are comparable to $\rho$ tubes before normalization. A contained axis has transverse components $O(\theta),O(\tau^\prime)$ and a longitudinal component bounded below after permuting axes of comparable lengths. A bounded shear in the John coordinates of $V$ straightens that axis, giving grain dimensions comparable to $d,f,1$ and $v\sim df$.

Kept passage:

[b0556]
\noindent{\bf Step 9.}
We shall now return to the start of Step 7, except, instead of assuming \eqref{thetaBig}, we will instead suppose that
\begin{equation}\label{thetaSmall}
\theta< \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
Informally, \eqref{thetaSmall} says that the prisms $V\in\mathcal{V}_{T_\tau}$ are flat.


### O-ref:boundedOverlapSets@b0566

The kept passage below (block b0566 of `WiderGrainsSmallCKT`) refers to `boundedOverlapSets`. That label was defined by text this entry removes and is now defined by the new block af693bed09d7f187d of `WiderGrainsSmallCKT`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundedOverlapSets`:

[REMOVED b0538]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to the set $\tilde\tubes$. Denote the ``output'' scale of this Corollary by $\tau$ (in Corollary \ref{coveringTubesBroadCor}, this output scale is called $\rho$, but that variable is already in use). Abusing notation, we will continue to use $(\tilde\tubes,\tilde Y)_\rho$ to refer to the output of Corollary \ref{coveringTubesBroadCor}. Thus there is a set $\tubes_\tau$ that forms a balanced partitioning cover of $\tilde\tubes$, and $(\tilde\tubes,\tilde Y)_\rho$ is broad with error $\lessapprox_\delta 1$ relative to $\tubes_{\tau}$. Furthermore,
\begin{equation}\label{boundedOverlapSets}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes[T_\tau]}\tilde Y(\tilde T), \quad T_\tau\in\tubes_{\tau}\quad \textrm{are}\ \lesssim\tau^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
\end{equation}

New text of `boundedOverlapSets`:

[NEW af693bed09d7f187d]
Apply Corollary \ref{coveringTubesBroadCor} to the genuine proxies with auxiliary $\zeta_*\leq\boldsymbol\zeta$, setting for Steps 5--11 $\boldsymbol\beta=\boldsymbol\omega\zeta_*/50<\min(\boldsymbol\zeta\boldsymbol\sigma,\boldsymbol\omega)/100$. Use exponent $\boldsymbol\beta/2$ in the corollary. Rename its refined pair $(\tilde\tubes,\tilde Y)_\rho$. Its balanced partitioning cover $\tubes_\tau$ gives broadness with subpower error and \begin{equation}\label{boundedOverlapSets}\sup_x\#\{T_\tau:x\in\bigcup_{\tilde T\in\tilde\tubes[T_\tau]}\tilde Y(\tilde T)\}\lessapprox_\delta\tau^{-\boldsymbol\beta/2}\leq\delta^{-\boldsymbol\beta}.\end{equation}

Kept passage:

[b0566]
We claim that
\begin{equation}\label{minOverlappingVs}
		\textrm{the sets}\ \Big\{\ \bigcup_{ X\in \mathcal{X}_V} Y(  X),\ V\in\mathcal{V}\Big\}\quad\textrm{are}\ \leq\delta^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
	\end{equation}
This claim follows from combining \eqref{boundedOverlapSets} and \eqref{disjointSetsV} (and noting that $\tau^{-\boldsymbol{\beta}}\leq \delta^{-\boldsymbol{\beta}}$).


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`aLLbProp` is defined in block b0138 of `aLLbProp` (Proposition 5.1), statement:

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

`broadnessDefn` is defined in block b0338 of `frame:7.1` (Section 7.1), fixed:

[b0338]
\begin{defn}\label{broadnessDefn}
Let $\delta>0$ and $K\geq 1$. We say a multi-set $\mathcal{V}\subset S^{n-1}$ of unit vectors in $\RR^n$ is \emph{broad with error $K$ at scales $\geq\delta$} if for all unit vectors $v_0\in\RR^n$ and all $r\in[\delta,1]$ we have
\[
\# \{v\in\mathcal{V}\colon \angle(v,v_0)\leq r\} \leq K r^{\boldsymbol{\beta}} (\#\mathcal{V}).
\]

More generally, let $\mathcal{V}$ be contained in a disk $D\subset S^{n-1}$ of radius $\rho$. We say $\mathcal{V}$ is broad with error $K$ at scales $\geq\delta$ inside $D$ if for all unit vectors $v_0\in\RR^n$ and all $r\in[\delta,\rho]$ we have
\[
\# \{v\in\mathcal{V}\colon \angle(v,v_0)\leq r\} \leq K (r/\rho)^{\boldsymbol{\beta}} (\#\mathcal{V}).
\]
\end{defn}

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

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

## Statements the kept paragraphs of the patched proofs cite

`squareGrainsGetLonger`, block b0437 of `squareGrainsGetLonger` (Lemma 8.2):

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

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`OnePrismWithTangentPlanes`, block b0166 of `OnePrismWithTangentPlanes` (Lemma 5.10):

[b0166]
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

`corOfInflateTubesToSlabsLem`, block b0252 of `corOfInflateTubesToSlabsLem` (Corollary 5.19):

[b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}

`broadnessAcrossScales`, block b0362 of `broadnessAcrossScales` (Lemma 7.13):

[b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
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

`prismsWithTangentPlanes`, block b0181 of `prismsWithTangentPlanes` (Corollary 5.13):

[b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

`WZThm52`, block b0257 of `WZThm52` (Theorem 6.2):

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`tubeTricotProp`, block b0259 of `tubeTricotProp` (Proposition 6.3):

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
