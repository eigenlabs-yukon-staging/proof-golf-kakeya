# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Slab stopping
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 47fffc9f8d0f7b9e1b95d7244a1fd1ef31fe88f38100a41dc00c49eae9daa0d3 (depth 4), 2697 lines, 50 pages
- resulting state: b927294c958da33da66c577f5deec2d6a1e89057e54644ef233fe17f47eeb4e3 (depth 5), 2642 lines, 49 pages
- cut: 55 lines (an entry must cut at least 54, one page)
- obligations: 14

## Operations

### Operation 1: remove `new:nested-slab-factors` (Proposition N4.1)

Submitter's reason (a hint, never evidence): Shared stop.

Removed: the statement below and its 5 proof blocks (38 lines).

[REMOVED a3bb8b47f21c5650a]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball in $\RR^n$. If each has volume at least $v>0$ and shade density at least $\lambda>0$, the following holds. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body keeps density at least $\lambda/2$. Group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of each group's body volume contributed by bodies contained in any width-$u$ strip is $O_n(u/s_i)$.\label{slabWolffFactoring} In $\RR^3$, given $\eps,d_0>0$ take $\eta>0$ sufficiently small. If the bodies are essentially distinct, have diameter at least $d_0$, inradius at least $\delta$ and $\sum_U|Y(U)|\ge\delta^\eta\sum_U|U|$, there is a refinement $(\mathcal U^\prime,Y^\prime)$ retaining $\gtrsim\delta^\eps\sum_U|U|$ shaded volume and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$.


### Operation 2: add `new:clipped-slab-stopping` (Proposition N5.1)

Submitter's reason (a hint, never evidence): Shared stop.

New proposition, label `findingSlabsLem`, printed as Proposition N5.1.

[NEW acec949a476ce358a]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $H\ge2$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

[NEW a65d62f7e5d0deead]
Write $M=\sum_U|U|$ and $L=1+\log(2+\#\mathcal U/r)$. Take an active strip of width $s\le1$ and score $q=s^{-1}\sum_{U\subset S}|U|$ at least half the maximum until the maximum falls below $\lambda HM$. Record the contained bodies, clip other shades outside $S$, and peel those below density $\lambda/2$. Lemma \ref{ellipsoidLem} puts bodies cut in fraction $v$ in the width-$O(s/v)$ strip. Maximality, also using the centered unit strip, bounds their volume by $O(\min(M,qs/v))$. Integrating costs $O(qsL)$; peeled shades cost at most their clipping loss. If the residue carries half the original shade mass, its volume is at least $\lambda M/2$ and the stopping bound gives the first outcome.

[NEW a217b5455c95da244]
Otherwise recorded volume is $\gtrsim\lambda M/L$ on widths $O((\lambda H)^{-1})$. Keep one dyadic score range by volume. Its first maximum bounds the sum of selected body volumes in each strip by $O(qs)$, so the average containment degree by volume is bounded. Sample strips at a small constant rate, retaining a body only in its unique assigned sampled strip. Markov's inequality and independent sampling preserve a fixed share. Clipping gives disjoint shades.

[NEW aa4f12f76d82db3f6]
For the second assertion, discard shades below $\delta^\eta/2$. Apply the first in every normalized node at $H=\delta^{-\eps/3}$, halving the density floor per level. Original inradii and lengths remain bounded below by $c\delta$ and $c d_0$ since the inverse chart is bounded. John frames on $\delta$-nets and essential distinctness give polynomial population. Stop at the first outcome: a positive slab's volume controls its width by the contained core midpoint. Otherwise recurse in the strip intersections. Their relative volumes are $O((\lambda H)^{-1})\le\delta^{\eps/4}$ and originals have volume $\gtrsim\delta^3$, bounding depth. The first differing split gives partition and shade disjointness. Thus retention costs less than $\delta^\eps$ for small $\eta,\delta$. At bounded-below $\delta$ take one largest shade, whose normalized body contains the radius-$1/3$ ball and so has slab error at most one.


### Operation 3: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): One strip step.

Removed by this operation (10 blocks):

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


### Operation 4: patch `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Load sampling.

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


### Operation 5: patch `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Prefix tests.

Removed by this operation (1 blocks):

[REMOVED b0701]
We claim that if $\eps_1$ is chosen sufficiently small (depending on $N$ and $\eps$), then the output $(\tubes',Y')_\delta$ of Lemma \ref{bigVolumeOrFineDivisions} satisfies the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eps}$. We verify this as follows. Since $(1-\omega/100)^N<\eps$, for each $\rho\in[\delta,1]$ the interval $[\rho,\delta^{-\eps}\rho]$ contains at least one $\rho_i$. We have already noted that $\tubes_{\rho_i}$ satisfies Item (i) from Definition \ref{KatzTaoConvexWolffAtEveryScaleDefn}. It remains to verify Item (ii). Applying Lemma \ref{KTWSubMultiplicativeTubes}, we have that for each index $i$,
\[
\CKT(\tubes_i)\lesssim \prod_{j=i+1}^J \delta^{-2\eps_1}\lesssim \delta^{-2^{N+1}\eps_1}.
\]
We will select $\eps_1$ sufficiently small so that $\CKT(\tubes_i)\leq \delta^{-\eps}$ for all sufficiently small $\delta>0$. If $\delta>0$ is not sufficiently small, then Conclusion (A) always holds, provided we select $\kappa>0$ sufficiently small.
\end{proof}


### Operation 6: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Increasing product.

Removed by this operation (2 blocks):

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


### Operation 7: add `new:point-cap-partition` (Lemma N5.2)

Submitter's reason (a hint, never evidence): Caps.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.2.

[NEW a3348ca3c0017255b]
\label{findingGoodBroadness}
Given $0<\delta\le1$ and $\boldsymbol\beta>0$, a finite nonempty $\delta$-separated direction set has disjoint caps of a common radius $\rho\in[\delta,1]$ carrying selected lists. Each list contains $\gtrsim\rho^{\boldsymbol\beta}$ of the input and is broad with constant error at scales $[\delta,\rho]$. The lists together retain a fraction $\gtrsim(1+|\log\delta|)^{-1}$.

[NEW aa2dc79203c6cbedc]
Keep a fixed population fraction in a small spherical chart, with a dyadic cube tree down to side comparable to $\delta$. Write $n$ for the initial count. Until half the chart's points are removed, choose a smallest cube containing at least $c n\ell^{\boldsymbol\beta}$ surviving points, where $\ell$ is its side and $c$ is fixed small. The root qualifies. Record and remove the chosen points. A smaller cap of radius $h$ tests $O(1)$ strict descendant cubes of side comparable to $h$, all below the threshold. This proves broadness, using the full list bound for $h\sim\ell$.

[NEW a4252d2bde22ec38f]
Keep a side length by recorded population and a grid residue color so the circumscribed caps are disjoint. Their radii are comparable to that side, chosen in $[\delta,1]$, and the list-size floor and broadness persist.


### Operation 8: add `new:global-planar-corollary` (Lemma N5.3)

Submitter's reason (a hint, never evidence): True exits.

New lemma, label `EiContainedInPlane`, printed as Lemma N5.3.

[NEW a8030411aea901cc3]
\label{EiContainedInPlane}
For $\eps,\beta>0$ there are $\kappa,\eta>0$ such that any nonempty $\delta^\eta$-dense, $\delta^{-\eta}$-broad shaded tube family of exponent $\beta$ and union volume at most $\delta^{1-\eta}$ admits a plane $\Pi$. The tubes contained in $N_{2\delta}(\Pi)$ support subshades of constant dyadic multiplicity, retaining at least $\kappa\delta^\eps$ of the original incidence and with union volume at least $\kappa\delta^{1+\eps}$.

[NEW a3fea75cfb47e04c9]
Remove shade points within axial distance $h=\delta^{2\eta}$ of the true endpoints, costing $O(h\delta^2\#\tubes)$. At points losing more than half their list discard the remainder. Select a dyadic multiplicity by incidence. The losses are constant or logarithmic, broadness persists, and $h$ and the density and volume bounds meet the corollary's tolerance for small $\eta$. Invoke Corollary \ref{LemEiContainedInPlaneRescaled} at $r=1$, identity, and loss $\eps/4$. At bounded-below $\delta$, use one shade.

[NEW aead3825c3767685d]
Use its inner box with long coordinate $x$ and thin coordinate $z$, centered at the origin of these coordinates. Its true exits give each retained axis a nonvanishing $x$ component and equation $z=A+Bx$ with $|A|\lesssim\delta$ and $|B|\lesssim\delta/c$, where $c\sim h$. Select a bin of mesh $c_0\delta$ in $(A,B)$ by incidence; there are $O(1/c)$ bins. The plane corresponding to its center contains the full selected tubes in its $2\delta$ neighborhood for small fixed $c_0$, since the axes have bounded $x$ range. Keep a common dyadic output multiplicity. Dividing the retained mass by its upper multiplicity bound gives volume $\gtrapprox_\delta\delta^{1+\eps/4}c^3$, and its mass is still $\gtrapprox_\delta c\delta^{\eps/4}$ of the entering incidence. Small $\eta$ yields both claims.


### Operation 9: patch `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): Volume product.

Removed by this operation (1 blocks):

[REMOVED b0689]
If $\eps_2$ is chosen sufficiently small depending on $\eps_1$, then for each index $i$ and each $T_{\rho_i}\in\tubes_{\rho_i}$ we have
\begin{equation}\label{averageDensityRhoIRhoIp1}
\frac{1}{|T_{\rho_i}|}\Big|\bigcup_{T_{\rho_{i+1}}\in\tubes_{\rho_{i+1}}[T_{\rho_{i}}]}Y_{\rho_{i+1}}(T_{\rho_{i+1}})\Big|
\gtrsim \delta^{\eps_1}\big(\frac{\rho_{i+1}}{\rho_i}\big)^{\omega}\big(\frac{\#\tubes_{\rho_{i+1}}}{\#\tubes_{\rho_i}}\big)|T_{\rho_{i+1}}|\Big( \big(\frac{\#\tubes_{\rho_{i+1}}}{\#\tubes_{\rho_i}}\big)\big(\frac{|T_{\rho_{i+1}}}{|T_{\rho_i}|}\big)^{1/2} \Big)^{-\sigma}
\end{equation}
Indeed, \eqref{averageDensityRhoIRhoIp1} follows from the estimate $\cE(\sigma,\omega)$; this estimate can be applied, for example, when $\frac{\rho_{i+1}}{\rho_i} < \delta^{\eps_1}$ and $\eps_2$ is selected sufficiently small depending on $\omega,\sigma$, and $\eps_1$. If $\frac{\rho_{i+1}}{\rho_i} \geq \delta^{\eps_1}$, then \eqref{averageDensityRhoIRhoIp1} follows from the elementary fact that the volume of the LHS of \eqref{averageDensityRhoIRhoIp1} is bounded below by the volume of $Y_{\rho_{i+1}}(T_{\rho_{i+1}})$ for every $T_{\rho_{i+1}}\in\tubes_{\rho_{i+1}}[T_{\rho_i}]$.


### Operation 10: patch `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): Volume product.

Removed by this operation (1 blocks):

[REMOVED b0693]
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

[NEW a8a05a14fa7834b25]
An average shade handles bounded-below $\delta$. Fix $L=\eps/8$. Choose $e\ll L\min(1,\boldsymbol\beta,\boldsymbol\omega,\boldsymbol\beta\boldsymbol\omega)$ below one twentieth of the density tolerance of Lemma \ref{inflateTubesToSlabsLem} at loss $\eps\boldsymbol\omega/8000$. Endpoint phase packing bounds the parent cover degree, so constant-rate parent sampling and retaining unique labels keep a fixed share of incidence. Discard labels shaded below $c\delta^\eta$. Apply Lemma \ref{findingSlabsLem} to each normalized parent at $H=\delta^{-L}$. If the residue cases carry half the entering mass, they give lower slab error $O(\delta^{-L})$ by the unit-core midpoint. Dyadic count balance and upward inheritance of the fine slab test give (B).

[NEW a2828ecc317360bf0]
Otherwise use the recorded strip intersections in physical coordinates. Their short sides satisfy $s\lesssim\rho\delta^{L-O(\eta)}$ and $t\lesssim\rho$. For $\rho<1/10$, a contained unit core has transverse endpoint difference at most $2\rho$ in the physical parent. Thus the normalized strip normal has a transverse component bounded below, and its physical width is $O(\rho)$ times its normalized width. At larger $\rho$ the inverse map has bounded distortion. Select common dimensions by incidence, retaining $\delta^e$ of the original mass in the partition $\mathcal W$, with disjoint shade unions in each parent.

[NEW a735973b4ebc9c304]
Use $\eps_1=3e$. Regularize by Lemma \ref{everySetHasARegularShadingLem}. Peel label masses below $\delta^{3e}|T|$ and parent point lists below $\delta^{3e}$ of their original counts. Charge each label and parent point once, costing $O(\delta^{3e}\sum_T|T|)$. Let $Y_4$ be the peeled shades and $Y_3$ their regular original shades on $\tubes_3=\tubes_4$. Each retained point list lies in one factor. Since $\delta\lesssim s\lesssim\rho\delta^{L-O(\eta)}$, broadness supplies partners at angles $\gtrsim\delta^{(4e+\eta)/\boldsymbol\beta}\rho$, yielding this lower bound on $t$. Hence
\begin{equation}\label{boundSvsT}
s\le\delta^{\eps/400}t .
\end{equation}

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### `inflateTubesToSlabsLem` (Lemma 5.17) after this entry, in full

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

[NEW a63b273cd7f231232]
Put $U=\bigcup_TY(T)$ and $N=\#\tubes$. Clip the middle intervals to width four about the tube midpoints, preserving tubes and $S\cap U$. As $|S\cap U|\lesssim\delta$, one has $b\lesssim\delta^{-\eta}$, so replacing $b$ by $b_0\sim\min(b,1)$ costs $\delta^{O(\eta)(\omega+\sigma)}$. Take maximal essentially distinct clipped boxes and assign each tube to its chosen box or a half-overlapping one. Lemma \ref{ellipsoidLem} on the face strips put every assigned tube in a fixed dilate. Contract into the half-ball, using their $\delta^\eta$-dense shades from $U$ and volume $w\sim\delta b_0$.

[NEW a93e14b7bbc1def13]
Sample the boxes independently with probability their assigned load divided by the largest load $K$. The convex and slab expected counts are bounded by $Cm|V|/(K|T|)$ and $C\ell N|V|/K$ by disjoint assignment and test dilation. A largest group gives $K\lesssim\min(mw/|T|,\ell N\delta)$, so both bounds are $\gtrsim1$ on tests counting a box (volumes $\gtrsim w$ and $\gtrsim\delta$). Affine-functional signs on the fixed vertices give polynomially many halfspace patterns by hyperplane arrangements, hence also polynomially many rectangular and strip patterns. For each positive pattern take a test of near-minimal volume. John boxes then reduce convex tests to rectangles. Chernoff and the union bound give logarithmic loss, and the total count $J\gtrsim N/K$ has fixed positive probability by the second moment.

[NEW ac90e9722c2a69d5d]
Writing $B=\CKT\lessapprox_\delta mw/(K|T|)$, we have $D\lesssim\sqrt B$ and $\FS\lessapprox_\delta\ell N/(KJ)$. For $\sigma>0$, Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $\eps/2$ give $|U|\gtrapprox_\delta\delta^{\eps/2}b_0^\omega J w^{1-\sigma/2}B^{\sigma-1}(\ell N/K)^{-\sigma}$. Substitution cancels $K$ and gives \eqref{betterBoundPlanks}, absorbing the clipping loss.

[NEW a6bc0150ff8624977]
For $\sigma=0$, the singleton slab test and $m\le N\lesssim\delta^{-4}$ give $m^{-3/2}\ell N\sqrt{|T|}\gtrsim\delta^6$. Thus $\cE(0,\omega)$ implies $\cE(s,\omega+6s)$. Apply the positive case at loss $\eps/2$. Since $b\ge\delta$, $|S|\gtrsim|T|$ and $m^{-1}\ell N\sqrt{|T|}\lesssim\delta^{-1}$ by the convex test, the extra loss is at most $\delta^{7s}$ up to constants. Choose $0<s<\min(2/3,\eps/14)$.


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

[NEW a306dbd9a80b74396]
Use the gap bound and, for $J=1$, the fine test. Otherwise Lemma \ref{KTWSubMultiplicativeTubes} multiplies the root and child tests along each prefix, giving $(C\delta^{-\eps_1})^{2^N}$. For bounded-below $\delta$ one shade gives (A) by packing.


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

[b0424]
\begin{proof}[Proof of Proposition~\ref{grainsDecomposition}]
We proceed as follows. Let $\eta_0<\eta_1<\ldots<\eta_N$ be a sequence of numbers that we will determine below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta_0}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta_0}$ and $\FS(\tubes)\leq\delta^{-\eta_0}$. If $\eta_0$ is sufficiently small depending on $\eta_1$, then we can apply the iteration base case, Lemma \ref{existsTwoScaleGrainsLem}, with $\eta_1$ in place of $\eps$. If Conclusion (A) of Lemma \ref{existsTwoScaleGrainsLem} holds, then Conclusion (A) of Proposition \ref{grainsDecomposition} holds, and we are done.

[a9e2d290b6964e316]
In (C) use the $\delta^{\eta_1}$ refinement at common tolerance $\eta_1$.

[NEW a1d6684d5bba43c9b]
Apply Square, Width and Move 1 in order at successive tolerances $\eta_{j+1}$, restarting on (C). Absorb prior mass losses in any (A) gain. Three (B) outcomes give the bounds in the table, since dimensions persist and passing to subfamilies preserves the local convex bound. Put $\gamma=\min(\boldsymbol\zeta,\boldsymbol\omega/100)/2$ and $h=\gamma\min(1,\boldsymbol\zeta/1000)$. Every restart increases $c\rho^\gamma$ by $\delta^{-h}$ or more: a length gain absorbs even a factor $\delta$ radius loss, while Width increases the radius at fixed or larger length. The potential ranges from $\delta^{1+\gamma}$ to $1$, so $N=5+3\lceil(1+\gamma)/h\rceil$ bounds initialization and all calls. Choose $\eta_N$ within the final slab and gain margins and choose the earlier tolerances successively small enough for each next move and gain. Set $\eta=\eta_0$.

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.

[b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### `bigVolumeOrFineDivisions` (Lemma 11.1) after this entry, in full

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

[b0684]
\begin{proof}
$\phantom{1}$\\
{\bf Step 1.}
We will prove the result by induction on $N$. When $N=0$ there is almost nothing to prove; since the tubes in $\tubes$ are contained in the unit ball, we can select a $\sim 1$ refinement $\tubes'\subset\tubes$ that is contained in a single 1 tube. We have $J = 1$, and Conclusion (B) always holds (note that Item (iii) of Conclusion B is vacuously true when $J=1$.

[b0685]
Suppose now that the result has been proved for $N-1.$ Let $\theta\in(0,2/3]$ and let $\eps,\omega>0$. Let $\eps_1,\eps_2,\eta,\alpha,c>0$ be small quantities to be determined below. We will choose $\eps_1$ depending on $\eps,N,\theta,\omega$; $\eps_2$ small compared to $\eps_1$; and $\eta,\alpha,c$ small compared to $\eps_2$.

[b0686]
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and satisfy $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. If $\eta$ is chosen sufficiently small depending on $\omega,\sigma$, and $\eps_2$, then we can apply the induction hypothesis with $\eps_2$ in place of $\eps$; let $\alpha_1=\alpha_1(\omega,\sigma,\eps_2,N-1)$ be the corresponding value of $\alpha$.

[b0687]
If Conclusion (A) holds when we apply the induction hypothesis, then Conclusion (A) holds and we are done, provided we select $\alpha\leq\alpha_1$. Suppose instead that Conclusion (B) holds, i.e. there is a $\delta^{\eps_2}$ refinement $(\tubes',Y')_\delta$; scales $\delta = \rho_{J} < \rho_{J-1} < \ldots < \rho_0 = 1$ with $J\leq 2^{N-1}$ and $\rho_{i+1}/\rho_i\geq \delta^{(1-\omega/100)^{N-1}}$; and sets $\tubes_{\rho_j}$ satisfying Conclusion (B) with $\eps_2$ in place of $\eps$.

[b0688]
Replacing $(\tubes',Y')_\delta$ and each set $\tubes_{\rho_i}$ with a $(\log 1/\delta)^{-J}\geq (\log 1/\delta)^{-2^N}$ refinement, we can construct shadings $Y_{\rho_i}$ on $\tubes_{\rho_i}$ so that the following holds.
\begin{itemize}
	\item[(a)] $|Y_{\rho_0}(T_{\rho_0})|\gtrsim (\log 1/\delta)^{-2^N}\delta^{\eta}$, where $T_{\rho_0}$ is the unique tube in $\tubes_{\rho_0}$.
	\item[(b)] For each $T_{\rho_i}\in\tubes_{\rho_i}$, we have that $(\tubes_{\rho_{i+1}}^{T_{\rho_i}}, Y_{\rho_{i+1}}^{T_{\rho_i}})_{\rho_{i+1}/\rho_i}$ is $\gtrsim (\log 1/\delta)^{-2^N}\delta^{\eta}$ dense,  and $(Y_{\rho_J}, \tubes_{\rho_J} )_{\delta}$ is a $\gtrsim (\log 1/\delta)^{-2^N}$-refinement of $(\tubes', Y')_{\delta}$.
	\item[(c)] Item (iii) of Conclusion (B) remains true, with the error $\delta^{-\eps_2}$ weakened to $\lesssim (\log 1/\delta)^{2^N} \delta^{-\eps_2}$.
	\item[(d)] For each $i=1,\ldots,J-1$ and each $T_{\rho_{i-1}}\in\tubes_{\rho_{i-1}}$, we have that $\tubes_{\rho_i}^{T_{\rho_{i-1}}}$ is a balanced partitioning cover of $\tubes_{\rho_{i+1}}^{T_{\rho_{i-1}}}$.
	\item[(e)] For each $i = 0,\ldots, J-1$, the quantity
	\[
		\Big|\bigcup_{T\in\tubes_{\rho_{i+1}}[T_{\rho_i}]}Y_{\rho_{i+1}}(T_{\rho_{i+1}})\Big|
	\]
	is approximately the same (up to a multiplicative factor of 2) for each $T_{\rho_i}\in \tubes_{\rho_i}$.
	\item[(f)] We have
	\begin{equation}\label{productOfShadingEqn}
		\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \prod_{i=1}^{J-1}\Big( \sup_{T_{\rho_i\in\tubes_{\rho_i}}}\frac{1}{|T_{\rho_i}|}\Big|\bigcup_{T_{\rho_{i+1}}\in\tubes_{\rho_{i+1}}[T_{\rho_{i}}]}Y_{\rho_{i+1}}(T_{\rho_{i+1}})\Big|\Big).
	\end{equation}
\end{itemize}
Item (f) is obtained by selecting each shading $Y_{\rho_{i+1}}$ so that the union $\bigcup_{T_{\rho_{i+1}}\in\tubes_{\rho_{i+1}}[T_{\rho_{i}}]}Y_{\rho_{i+1}}(T_{\rho_{i+1}}) \subset Y_{\rho_i}(T_{\rho_i})$ has approximately the same density (up to a multiplicative factor of 2) on balls of radius $\rho_{i}$ contained in $Y_{\rho_i}(T_{\rho_i})$. By the previous item, the RHS of \eqref{productOfShadingEqn} is reduced by at most a factor of $2^J$ if the supremum in \eqref{productOfShadingEqn} is replaced by an infimum. Items (a) - (e) are obtained by dyadic pigeonholing; we omit the details.

[NEW ae21d8d4cc3685d66]
Put $d_i=\rho_{i+1}/\rho_i$, $k_i=\#\tubes_{\rho_{i+1}}/\#\tubes_{\rho_i}$ and $P_i=d_i^{\omega+2-\sigma}k_i^{1-\sigma}$. The balanced counts and adjacent upper or lower tests give errors $\delta^{-O(\eps_2)}$; for a single gap use the entering tests. The physical normalized child dimensions are comparable to $d_i,d_i,1$. Proposition \ref{EiffF} with Lemma \ref{ambientRelativeVolume} at half the loss gives normalized shaded union $\gtrsim\delta^{\eps_1}P_i$ when $d_i\le\delta^{\eps_1/10}$, using $D\lesssim\sqrt{\CKT}$ and choosing $\eps_2,\eta$ small. Otherwise $k_i d_i^2\lesssim\delta^{-O(\eps_2)}$, and one average shade of volume $\gtrapprox_\delta\delta^{O(\eta)}d_i^2$ gives the same bound.

[b0690]
\medskip

[b0691]
\noindent {\bf Step 2.}

[b0692]
We say an index $i$ is of Type C if $\rho_{i+1}/\rho_i \geq 2^{-N}\delta^{(1-\omega/100)^{N}}$; in this case no further splitting is required. If instead $\rho_{i+1}/\rho_i < 2^{-N}\delta^{(1-\omega/100)^{N}}$, then apply Proposition \ref{refinedInductionOnScaleProp} (refined induction on scales) with $\omega$ and $\sigma$ as above, and $\zeta=\eps$ to each arrangement $(\tubes_{\rho_{i+1}}^{T_{\rho_i}},Y_{\rho_{i+1}}^{T_{\rho_i}})_{\rho_{i+1}/\rho_i}$; we can do this provided $\eps_2$ is chosen sufficiently small depending on $\omega,\sigma,N,$ and $\eps$. If Conclusion (A) holds for at least one $T_{\rho_i}\in\tubes_{\rho_i}$, then we say the index $i$ is of Type A. Otherwise we say that the index $i$ is of Type B.

[NEW a8d838553f9039117]
For a Type A index $j$, the supremum relative volume gains $d_j^{-\alpha_2}$ by Proposition \ref{refinedInductionOnScaleProp}. In (f) we may include the root factor, which is at most one. Since $\prod_i d_i=\delta$ and $\prod_i k_i=\#\tubes'$, multiplication gives (A) with gain $\alpha<\alpha_2(1-\omega/100)^N/2$ after choosing $2^N\eps_1$ and the retention losses smaller than the remaining margin. For $\omega\geq 3$, one average shade already gives (A), by $(\#\tubes)\delta^2\lesssim\delta^{-\eta}$ and $(\#\tubes)\delta\gtrsim\delta^\eta$ from the entering tests.

[b0694]
\medskip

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

[b0696]
Let $\tubes_{\rho_{i+1/2}}$ be the union of the corresponding sets from  Proposition \ref{refinedInductionOnScaleProp}, and let
\[
\tubes_{\rho_{i+1}}'=\bigcup_{T_{\rho_{i+1/2}}\in\tubes_{\rho_{i+1/2}}}\tubes_{\rho_{i+1}}[T_{\rho_{i+1/2}}].
\]
Then for each $T_{\rho_i}\in\tubes_{\rho_i}'$, we have that $\tubes_{\rho_{i+1/2}}^{T_{\rho_i}}$ factors $(\tubes'_{\rho_{i+1}})^{T_{\rho_i}}$ above and below with respect to the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error $\delta^{-\eps}$.  This verifies Item (iii) from Conclusion (B) of Lemma \ref{bigVolumeOrFineDivisions}.

[b0697]
To conclude the proof, we re-index our sets $\tubes_{\rho_i}'$ and $\tubes_{\rho_{i+1/2}}$ using consecutive integers $1,2,3\ldots$, and let $\tubes'=\tubes_{\rho_{J'}}$, where $J'$ is the final index after re-indexing. Note that $J'\leq 2J-1\leq 2^N$. After re-indexing, we still have $\rho_0=1$ and $\rho_{J'}=\delta$. This concludes the induction step.
\end{proof}


## Obligations

### O-proof:new:clipped-slab-stopping

Is the proof of the new unit `new:clipped-slab-stopping` (operation above) a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:inflateTubesToSlabsLem

Is the proof of `inflateTubesToSlabsLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolumeOrKatzTaoAllScales

Is the proof of `bigVolumeOrKatzTaoAllScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:point-cap-partition

Is the proof of the new unit `new:point-cap-partition` (operation above) a complete and correct proof of its statement?

### O-proof:new:global-planar-corollary

Is the proof of the new unit `new:global-planar-corollary` (operation above) a complete and correct proof of its statement?

### O-patch:bigVolumeOrFineDivisions

Is the proof of `bigVolumeOrFineDivisions` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:slabWolffFactoring@b0103

The kept passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block acec949a476ce358a of `new:clipped-slab-stopping`. Does the passage still hold, read with the new text in place of the old?

Old text of `slabWolffFactoring`:

[REMOVED a3bb8b47f21c5650a]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball in $\RR^n$. If each has volume at least $v>0$ and shade density at least $\lambda>0$, the following holds. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body keeps density at least $\lambda/2$. Group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of each group's body volume contributed by bodies contained in any width-$u$ strip is $O_n(u/s_i)$.\label{slabWolffFactoring} In $\RR^3$, given $\eps,d_0>0$ take $\eta>0$ sufficiently small. If the bodies are essentially distinct, have diameter at least $d_0$, inradius at least $\delta$ and $\sum_U|Y(U)|\ge\delta^\eta\sum_U|U|$, there is a refinement $(\mathcal U^\prime,Y^\prime)$ retaining $\gtrsim\delta^\eps\sum_U|U|$ shaded volume and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$.

New text of `slabWolffFactoring`:

[NEW acec949a476ce358a]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $H\ge2$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

Kept passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-ref:findingSlabsLem@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`. That label was defined by text this entry removes and is now defined by the new block acec949a476ce358a of `new:clipped-slab-stopping`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingSlabsLem`:

[REMOVED a3bb8b47f21c5650a]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball in $\RR^n$. If each has volume at least $v>0$ and shade density at least $\lambda>0$, the following holds. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body keeps density at least $\lambda/2$. Group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of each group's body volume contributed by bodies contained in any width-$u$ strip is $O_n(u/s_i)$.\label{slabWolffFactoring} In $\RR^3$, given $\eps,d_0>0$ take $\eta>0$ sufficiently small. If the bodies are essentially distinct, have diameter at least $d_0$, inradius at least $\delta$ and $\sum_U|Y(U)|\ge\delta^\eta\sum_U|U|$, there is a refinement $(\mathcal U^\prime,Y^\prime)$ retaining $\gtrsim\delta^\eps\sum_U|U|$ shaded volume and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$.

New text of `findingSlabsLem`:

[NEW acec949a476ce358a]
\label{findingSlabsLem}
Let a finite family of convex bodies in the unit ball have inradius at least $r$ and individual shade density at least $\lambda$. For $H\ge2$ there is a refinement keeping individual density at least $\lambda/2$ and body volume $\gtrsim\lambda[1+\log(2+\#\mathcal U/r)]^{-2}\sum_U|U|$. Either its relative body-volume fraction in every strip of width $u\le1$ is $O(Hu)$, or it has a partitioning cover by strips of width $O((\lambda H)^{-1})$ whose assigned shade unions are disjoint.\label{slabWolffFactoring} In dimension three, for fixed $d_0,\eps>0$ and sufficiently small $\eta>0$, if the original bodies are essentially distinct, have diameter at least $d_0$ and inradius at least $\delta$, and entering density at least $\delta^\eta$, a refinement with disjoint group shade unions and a partitioning cover factors from below for the slab test at error $\delta^{-\eps}$ and retains $\gtrsim\delta^\eps\sum_U|U|$ shaded volume.

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block acec949a476ce358a of `new:clipped-slab-stopping`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0188

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block acec949a476ce358a of `new:clipped-slab-stopping`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block acec949a476ce358a of `new:clipped-slab-stopping`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block a735973b4ebc9c304 of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED a70c1fc2310f2d7f3]
Otherwise (i) gives a point retaining $\gtrapprox_\delta\delta^{\eps_1}$ of its entering list. By (iii) it occurs in one factor, so the $O(t)$ direction cap and original broadness give $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Comparing with $s<\delta^{\eps/2}\rho$ gives
\begin{equation}\label{boundSvsT} s\le\delta^{\eps/400}t. \end{equation}

New text of `boundSvsT`:

[NEW a735973b4ebc9c304]
Use $\eps_1=3e$. Regularize by Lemma \ref{everySetHasARegularShadingLem}. Peel label masses below $\delta^{3e}|T|$ and parent point lists below $\delta^{3e}$ of their original counts. Charge each label and parent point once, costing $O(\delta^{3e}\sum_T|T|)$. Let $Y_4$ be the peeled shades and $Y_3$ their regular original shades on $\tubes_3=\tubes_4$. Each retained point list lies in one factor. Since $\delta\lesssim s\lesssim\rho\delta^{L-O(\eta)}$, broadness supplies partners at angles $\gtrsim\delta^{(4e+\eta)/\boldsymbol\beta}\rho$, yielding this lower bound on $t$. Hence
\begin{equation}\label{boundSvsT}
s\le\delta^{\eps/400}t .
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

`LemEiContainedInPlaneRescaled` is defined in block aba15886701849fc9 of `new:local-planar-exits` (Corollary N4.2), statement:

[aba15886701849fc9]
\label{LemEiContainedInPlaneRescaled}
Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. There are nested physical prisms of dimensions comparable to $\rho\delta,\rho c,c$ and $\rho\delta,\rho r,r$, whose preimages have the corresponding John dimensions $\delta,c,c$ and $\delta,r,r$. The inner preimage lies in the $h/2$-ball about a retained point and contains subshades retaining $\gtrsim\delta^\eps$ of the input incidence and mass $\gtrsim\nu\delta^{1+\eps}c^2$. Their tubes exit through the physical long faces.

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.4), statement:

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

`inflateTubesToSlabsLem` is defined in block b0247 of `inflateTubesToSlabsLem` (Lemma 5.17), statement:

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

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
