# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Weighted local slabs and direct tube-strip composition
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 0290d795f9862a79a6a137e2e39e8fb6b936bd8c2639ac2da4ea89c798bfa211 (depth 3), 4428 lines, 82 pages
- resulting state: 8431e0594bb32821d05d2da77d10fc040b8b7f9ee118f3295f8e6454b2539680 (depth 4), 4372 lines, 81 pages
- cut: 56 lines (an entry must cut at least 54, one page)
- obligations: 13

## Operations

### Operation 1: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Limit the radius range to that used in the applications, and replace the separated-line construction with weighted local incidences.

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


### Operation 2: add `new:weighted-tangent-planes` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Use all base points as weights and obtain a direct volume bound on the weighted incidence distribution. Boundary trimming at a density-dependent radius eliminates base shading regularization and the separated-line selection.

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N4.1.

[NEW abcd2d284eac36ff5]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq1$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Assume each point of $Y_0(P_0)$ lies in a shading $Y(P)$. Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

[NEW a0ea7fafe4c6e43c4]
Put $h=b\theta$. A maximal $2a$-separated subset of $Y_0(P_0)$ has size $\gtrsim |Y_0(P_0)|/a^3$. The disjoint $a$-balls centered there are in $N_h(P_0)$, and regularity gives shading volume $\gtrapprox_a\lambda a^3$ in each, by using a shaded prism at its center. This gives $\gtrapprox_a\lambda^2|P_0|$ in total and handles $h<2a$.

[NEW adf48f7686c1855bf]
Otherwise select a subset $E\subset Y_0(P_0)$ of comparable mass up to logarithms on which the angle supremum belongs to one dyadic interval $[\gamma,2\gamma]$, with $\gamma\gtrsim\theta$. Set $\lambda_0=|E|/|P_0|$, $d=c_0\lambda_0 h$, and $r=d/\gamma$, where $c_0$ is sufficiently small. If $d<a$, the preceding estimate suffices because $h/a\lesssim\lambda_0^{-1}$ and $\lambda_0\gtrapprox_a\lambda$. Henceforth $d\geq a$ and $r\gtrsim a$.

[NEW a9a24b8a61548b9db]
Remove points projected within $10r$ of the edges of the $b\times c$ face, costing at most $O(r/b)|P_0|\leq |E|/2$. Partition the face into squares of side $r$. In each square select a shaded prism at each remaining point $y$ with angle between $\gamma/2$ and $2\gamma$, using a fixed ordering for measurability. Keep the most populous sector of tangential normal directions in a bounded sector decomposition, using volume to count points. The selected tangential components have size $\sim\gamma$ and scalar product $\gtrsim\gamma$ with one tangential unit vector $e$.

[NEW a035d7dafb90e111d]
For each square let $E_Q$ be its retained set and intersect its selected prisms and shadings with the radius-$4r$ ball centered at the square's center in the midplane. The pieces are in $N_h(P_0)$, since their projection stays inside the face and their excess normal distance is at most $a+O(r\gamma)\leq h$. They have bounded overlap between squares in tangential projection. Each piece contains its prism intersected with the ball of radius $\max(a,r)$ at an assigned point. Such an intersection contains a box of dimensions comparable to $a\times r\times r$ with the original prism axes, even at a corner. Regularity gives density $\gtrapprox_a\lambda$ in the piece.

[NEW ad9ba643b6fc54b28]
Divide the normal and tangential coordinates by $d$ and $r$, respectively. With $t=a/d$ the transformed pieces $S_P$ have bounded diameter and volume $\sim t$, and their normals are proportional to $(d n_{\perp},r n_{\mathrm{tan}})$ of size $\sim d$. They are therefore in strips of half-width $O(t)$, and each contains a planar disk of constant radius perpendicular to its transformed normal, which has positive scalar product bounded below with $e$ after unit normalization. The disk follows by transforming a face-parallel square of side $\gtrsim r$ in the subbox.

[NEW af50245bba7399565]
Give $S_P$ weight $w_P$ equal to the normalized volume of base points assigned to it. If a convex $W$ contains a piece, every $e$-parallel segment of length $l$ in $W$ has an endpoint at distance $\gtrsim l$ from that piece's disk plane. The hull of the disk and endpoint gives $l\lesssim |W|$. The projection of the normalized $E_Q$ onto $e^\perp$ has area $O(t)$, so $\sum_{S_P\subset W} w_P\leq |E_Q\cap W|\lesssim t|W|$ by Fubini, measuring $E_Q$ in normalized coordinates.

[NEW a1f463bdf7206d297]
Apply the overlap bound in Lemma \ref{integratedSlabOverlap} to a strip of half-width $O(t)$ containing a fixed piece and the family meeting that piece in a bounded ball. Its weighted packing bound gives total weight $O(t)$ and strip weight $O(tu)$ at width $u$. The resulting sum of weighted relative overlaps is $O(t^2(1+|\log t|))$. Writing $Y(S_P)$ for the normalized shadings, the function $\sum_P (w_P/|S_P|)\chi_{Y(S_P)}$ has squared $L^2$ norm $\lesssim t(1+|\log t|)\sum_P w_P$ and integral $\gtrapprox_a\lambda\sum_P w_P$. Cauchy--Schwarz gives union volume $\gtrapprox_a\lambda^2t^{-1}\sum_P w_P$. Undo the normalization and add the squares with bounded overlap, obtaining $\gtrapprox_a\lambda^2(d/a)|E|$ inside $N_h(P_0)$. Since $d=c_0\lambda_0 h$ and $|N_h(P_0)|\sim(h/a)|P_0|$, this proves the claim.


### Operation 3: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Only the tube-in-prism case is used.

Removed: the statement below and its 4 proof blocks (27 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 4: add `new:tube-slab-transitivity` (Lemma N4.2)

Submitter's reason (a hint, never evidence): For equal-length parent tubes a single thickening captures all relevant parents; the strip loss cancels the local width factor and no integration loss is necessary.

New lemma, label `frostmanSlabTransitiveUnderCovers`, printed as Lemma N4.2.

[NEW ab99657dd98714728]
\label{frostmanSlabTransitiveUnderCovers}
Let $W$ be an $a\times b\times 2$ prism, $\delta\leq\rho\leq a\leq b\leq1$, and let $\mathcal U$ be a family of $\delta$-tubes covered by a family $\mathcal V$ of $\rho$-tubes, all in $W$. Suppose $\#\mathcal U[V]\leq K\#\mathcal U/\#\mathcal V$ for every $V\in\mathcal V$. Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal U^W)\lesssim K\Big(\sup_{V\in\mathcal V}\FS(\mathcal U^V)\Big)\FS(\mathcal V^W).
\end{equation}

[NEW a0d2fea91582072c4]
Test on a slab in the unit ball in $W$-coordinates that contains a normalized child tube. Clip its normal coordinate interval to $[-1,1]$ and write $s$ for its half-width and $t$ for the half-width of the physical preimage strip. The normalized child has diameter bounded below since $W$ has bounded diameter. The midpoint of two separated points lies a fixed distance inside the ball, so the test slab has volume $\gtrsim s$ by slicing along the longer side of its interval from that midpoint.

[NEW a639b2a267da5aae5]
Any parent containing a counted child lies in the thickening of the physical strip by $4\rho$. Indeed its axis is within $3\rho$ of the child's unit axis, by matching the child's endpoints to points of the parent axis and accounting for the remaining length at most $2\rho$. The enlarged strip in $W$-coordinates has half-width $O(s(1+\rho/t))$. The outer Frostman axiom therefore bounds the number of relevant parents by $\lesssim \FS(\mathcal V^W)s(1+\rho/t)\#\mathcal V$. In parent coordinates the physical test strip has width $O(t/\rho)$, since the shortest semiaxis of the parent ellipsoid is comparable to $\rho$. By its Frostman axiom the count per parent is at most $\lesssim \FS(\mathcal U^V)\min(1,t/\rho)K\#\mathcal U/\#\mathcal V$. Multiplying bounds the total count, since $(1+\rho/t)\min(1,t/\rho)\leq2$, and $s$ is controlled by the original slab volume.


### Operation 5: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Integrate the original cap bound over all retained points, rather than build and apply a second pointwise broadness estimate at a selected point. Use the input loss hierarchy to retain slack in the flatness exponent.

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

[NEW a728b4218b717c83d]
Fix a retained $T_\rho$. By the per-parent factoring construction and Item (iii), the retained tubes shaded at a point belong to one prism of dimensions $s\times t\times1$. Their axes make angle $O(t)$ with its long axis. Normalizing $T_\rho$ takes the cap to radius $Ct/\rho\geq\delta/\rho$, since $t\gtrsim\delta$ and the transverse coordinates are scaled by $\sim\rho^{-1}$. Broadness therefore bounds the retained pointwise multiplicity by $\lesssim\delta^{-\eta}(t/\rho)^{\boldsymbol\beta}$ times the original multiplicity, with the trivial bound when $t/\rho$ is comparable to one. Integrate and use the mass lower bound in Item (i) to obtain
\[
t\gtrapprox_\delta \rho\,\delta^{(\eps_1+\eta)/\boldsymbol\beta}.
\]

[NEW a912a840120d84168]
By \eqref{WSignificantlySmallerTRho} and the preceding estimate, choosing $\eta\leq\eps_1/2$ gives
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta \delta^{\eps/200}(\rho/t)^2
\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}
\leq\delta^{\eps/400}
\end{equation}
for sufficiently small $\delta$, since $\eps_1=\eps\boldsymbol\beta/1600$. For $\delta$ bounded below decrease $\kappa$ in (A), since $\#\tubes\lesssim\delta^{-2-\eta}$ by the unit-ball test and one shading has volume at least $\delta^\eta|T|$.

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

### O-proof:new:weighted-tangent-planes

Is the proof of the new unit `new:weighted-tangent-planes` (operation above) a complete and correct proof of its statement?

### O-proof:new:tube-slab-transitivity

Is the proof of the new unit `new:tube-slab-transitivity` (operation above) a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:frostmanSlabTransitiveUnderCovers@b0241

The kept passage below (block b0241 of `PropALLbPropGen`) refers to `frostmanSlabTransitiveUnderCovers`. That label was defined by text this entry removes and is now defined by the new block ab99657dd98714728 of `new:tube-slab-transitivity`. Does the passage still hold, read with the new text in place of the old?

Old text of `frostmanSlabTransitiveUnderCovers`:

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}

New text of `frostmanSlabTransitiveUnderCovers`:

[NEW ab99657dd98714728]
\label{frostmanSlabTransitiveUnderCovers}
Let $W$ be an $a\times b\times 2$ prism, $\delta\leq\rho\leq a\leq b\leq1$, and let $\mathcal U$ be a family of $\delta$-tubes covered by a family $\mathcal V$ of $\rho$-tubes, all in $W$. Suppose $\#\mathcal U[V]\leq K\#\mathcal U/\#\mathcal V$ for every $V\in\mathcal V$. Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal U^W)\lesssim K\Big(\sup_{V\in\mathcal V}\FS(\mathcal U^V)\Big)\FS(\mathcal V^W).
\end{equation}

Kept passage:

[b0241]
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


### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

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

[NEW abcd2d284eac36ff5]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq1$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Assume each point of $Y_0(P_0)$ lies in a shading $Y(P)$. Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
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


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block a912a840120d84168 of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}

New text of `boundSvsT`:

[NEW a912a840120d84168]
By \eqref{WSignificantlySmallerTRho} and the preceding estimate, choosing $\eta\leq\eps_1/2$ gives
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta \delta^{\eps/200}(\rho/t)^2
\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}
\leq\delta^{\eps/400}
\end{equation}
for sufficiently small $\delta$, since $\eps_1=\eps\boldsymbol\beta/1600$. For $\delta$ bounded below decrease $\kappa$ in (A), since $\#\tubes\lesssim\delta^{-2-\eta}$ by the unit-ball test and one shading has volume at least $\delta^\eta|T|$.

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### O-ref:OnePrismWithTangentPlanes@b0494

The kept passage below (block b0494 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### O-ref:OnePrismWithTangentPlanes@b0498

The kept passage below (block b0498 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0498]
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


### O-ref:OnePrismWithTangentPlanes@b0513

The kept passage below (block b0513 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block abcd2d284eac36ff5 of `new:weighted-tangent-planes`. Does the passage still hold, read with the new text in place of the old?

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


## Text the new blocks refer to

`integratedSlabOverlap` is defined in block ac8ca9745bed76c52 of `new:integrated-slab-containment` (Lemma N3.1), statement:

[ac8ca9745bed76c52]
\label{integratedSlabOverlap}
Let $H$ be a hyperplane in $\RR^n$, let $s>0$, and let $\mathcal V$ be a finite family of bounded convex bodies of positive volume with nonnegative weights $w_V$. Either take $a_V=|V\cap N_s(H)|/|V|$, or take coefficients $a_V\in[0,1]$ such that $a_V\geq t>0$ implies $V\subset N_{Cs/t}(H)$ for some fixed $C\geq1$. \label{ellipsoidLem} The overlap coefficients satisfy this containment with $C=C_n$. Suppose that $\sum_{V\subset N_u(H)}w_V\leq D u$ for every $u\geq s$, and write $M=\sum_V w_V$. If $M>0$, then
\[
\sum_{V\in\mathcal V}w_Va_V\lesssim_{n,C} Ds\big(1+\log_+(M/(Ds))\big),
\]
where $\log_+(x)=\max(0,\log x)$ for $x>0$. In the overlap case the implicit constant depends only on $n$. The sum is zero when $M=0$.

`regularShading` is defined in block b0162 of `frame:5.1` (Section 5.1), fixed:

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}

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
