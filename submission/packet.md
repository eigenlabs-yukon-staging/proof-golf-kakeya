# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Bootstrap at zero cardinality exponent using random normalization
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 0290d795f9862a79a6a137e2e39e8fb6b936bd8c2639ac2da4ea89c798bfa211 (depth 3), 4428 lines, 82 pages
- resulting state: e89e063e26ff941b50bb56c6db92736e0c74e853336737765c529e0683921c34 (depth 4), 4288 lines, 80 pages
- cut: 140 lines (an entry must cut at least 54, one page)
- obligations: 6

## Operations

### Operation 1: add `new:zero-exponent-transfer` (Lemma N4.1)

Submitter's reason (a hint, never evidence): One-scale thinning and translation preserve the linear density functional while making both Wolff constants small.

New lemma, label `zeroExponentTransfer`, printed as Lemma N4.1.

[NEW aaa6434d2e0f9323d]
\label{zeroExponentTransfer}
For $\omega\geq0$, Assertion $\cD(0,\omega)$ implies Assertion $\cE(0,\omega)$.

[NEW a99a74db3cdbe29d5]
Assume $\cD(0,\omega)$, fix $\eps>0$, and consider a nonempty $\delta^\eta$-dense shaded tube family with $m=\CKT(\tubes)$. At least $(\delta^\eta/2)\#\tubes$ tubes have shading density at least $\delta^\eta/2$. Partition their midpoints into cubes of fixed small side length, keep a largest class $\mathcal G$ of size $M\gtrsim\delta^\eta\#\tubes$, and translate the cube center to the origin. For small $\delta$, these unit tubes are in $B(0,3/4)$. Write $v=|T|$, $p=m^{-1}$ and $L=\lceil (pMv)^{-1}\rceil$. The test on the unit ball gives $pMv\lesssim1$, so $1\leq LpMv\lesssim1$.

[NEW a365c302c84e23b05]
Take $L$ independent translations by vectors uniform in $B(0,1/8)$, and independently keep each tube in each copy with probability $p$. For a fixed box $Q$ capable of containing a tube, set $H=|Q|/v\geq1$. Let $A_i$ be the number of tubes in $Q$ after the $i$-th translation before thinning, and let $X_i$ be its retained count. We have $pA_i\leq H$ by the original Katz--Tao bound, and $\mathbb E A_i\lesssim M|Q|$ by testing the translated midpoint of each tube. Conditionally on the translation,
\[
\mathbb E(e^{X_i/H}\mid A_i)\leq \exp(p A_i(e^{1/H}-1))\leq 1+C p A_i/H
\]
for an absolute $C$, using $pA_i/H\leq1$. Independence across copies and $LpMv\lesssim1$ give $\mathbb E e^{\sum_i X_i/H}\lesssim1$.

[NEW ad4feed7627b04d84]
A single polynomial-size collection of test boxes suffices. Intersect each convex test with the unit ball and, if it contains a tube, enclose it in a John box of comparable volume with sides at least $2\delta$. Round its center and lengths on a grid of mesh $\delta$, and its frame on a $\delta$-net of rotation matrices obtained by rounding their entries. The centers, lengths and matrices range over bounded sets, so the collection has cardinality $\delta^{-O(1)}$. Enlarging the rounded sides by $O(\delta)$ guarantees containment and keeps the volume comparable. Markov's inequality in the preceding exponential estimate and the union bound give Katz--Tao constant $O(\log(2/\delta))$ for the retained multiset with probability at least $3/4$. The total retained count is binomial with mean $LMp\geq1/v$, so with probability at least $3/4$ it is at least $1/(2v)$ for small $\delta$.

[NEW aba90f2b63279b2a3]
Fix an outcome satisfying both bounds. A tube has at most $O(\log(2/\delta))$ other copies meeting it in more than half its volume. Such a tube must make angle $O(\delta)$ with it, by the bound $O(\delta^3/\sin\angle)$ on the intersection volume, and hence these tubes lie in a common box of volume $O(v)$. Apply the multiset Katz--Tao bound to this box. Greedy deletion of conflicts leaves an essentially distinct subfamily of size $\gtrsim v^{-1}/\log(2/\delta)$. Its Frostman slab constant is at most its Katz--Tao constant divided by its total tube volume, thus $O(\log^2(2/\delta))$. All its shades have density at least $\delta^\eta/2$.

[NEW ab896ddee88d1b2e2]
Apply $\cD(0,\omega)$ with $\eps/2$, choosing $\eta$ below half its density exponent. For small $\delta$ the polylogarithmic errors meet its hypotheses. The output union has volume $\gtrsim\delta^{\omega+\eps/2}/\log(2/\delta)$ and is contained in the union of $L$ translates of the original shading union. Since $L\lesssim m/(Mv)$ and $M\gtrsim\delta^\eta\#\tubes$, taking $\eta\leq\eps/4$ and absorbing the logarithm gives $\cE(0,\omega)$. On any remaining bounded range of $\delta^{-1}$, a single shade has volume at least $\delta^\eta v$ and $m^{-1}(\#\tubes)v\lesssim1$, giving the claim by decreasing the constant.


### Operation 2: add `new:slab-density-versus-packing` (Lemma N4.2)

Submitter's reason (a hint, never evidence): An elementary packing bound on tubes in a maximizing box controls the bracket in the general assertions.

New lemma, label `slabDensityVersusPacking`, printed as Lemma N4.2.

[NEW a35d012da9b362a9c]
\label{slabDensityVersusPacking}
For any nonempty family $\tubes$ as in Definition \ref{defnCDE}, with $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, one has $\ell(\#\tubes)|T|^{1/2}\gtrsim m^{3/2}$.

[NEW a50a0734f27e43901]
Choose a bounded convex test giving at least half the Katz--Tao supremum, intersect it with the unit ball, and take a containing John box $Q$ of comparable volume. Its ordered side lengths are $a\leq b\leq c$ with $a\gtrsim\delta$, $c\sim1$, since a counted tube contains a radius-$\delta$ ball and a unit segment. Writing $N_Q=\#\tubes[Q]$, the choice gives $N_Q\gtrsim m ab/\delta^2$. Testing the Frostman slab axiom on the strip of width $a$ along the short axis of $Q$ intersected with the unit ball gives $\ell(\#\tubes)\gtrsim N_Q/a$.

[NEW a6db61febca832979]
We also have $N_Q\lesssim (ab/\delta^2)^2$. Indeed, for each axis direction of a contained tube pick its largest coordinate in absolute value and orient it positively there. The corresponding box side has length at least $1/\sqrt3$. Denote the two other side lengths by $a',b'$, so $a'b'\lesssim ab$. The two other direction coordinates have sizes $O(a'),O(b')$ because the entire unit segment is in the box. Divide each of those coordinates into intervals of length $c_0\delta$. The direction is determined up to $O(c_0\delta)$ by the two coordinates and the positive sign. Use the same mesh for the two coordinates of the intersection of the axis line with the central plane transverse to the largest coordinate; these vary over ranges $O(a'),O(b')$, by projecting the segment midpoint to that plane along its direction. Finally bin the longitudinal coordinate of the segment midpoint at mesh $c_0$. Two tubes in the same bins have axes at distance $O(c_0\delta)$ over a common axial interval of length $1-O(c_0)$, so their volume overlap exceeds half for a sufficiently small absolute $c_0$. Essential distinctness leaves at most one per bin, proving the bound.

[NEW ab288ea1dce9edd03]
Consequently $m\lesssim ab/\delta^2\lesssim(b/\delta)^2$, while $\ell(\#\tubes)|T|^{1/2}\gtrsim m b/\delta$. Combining proves the claim.


### Operation 3: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Start from a second-moment bound at zero cardinality exponent and run the improvement in omega. A direct one-scale transfer closes the loop.

Removed by this operation (2 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.

[REMOVED b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


### Operation 4: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Use the endpoint already proved by the zero-exponent transfer. The only extra factor needed is bounded by the slab-density consequence of packing.

Removed by this operation (22 blocks):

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

[REMOVED b0267]
If $\zeta_4$ and $\eta$ are chosen sufficiently small compared to $\zeta_1,\zeta_2,\zeta_3$, then we can apply Proposition \ref{tubeTricotProp} to $(\tubes,Y)_{\delta}$, with $\zeta_1,\zeta_2,\zeta_3$ as specified above. We will select $\zeta_1=\zeta_1(\omega)$ and $\eta$ sufficiently small so that if Conclusion (A) of Proposition \ref{tubeTricotProp} holds, then we can use Theorem \ref{WZThm52} to conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega},
\]
and hence \eqref{desiredOmegaOmegaPrimeVolumeBd} holds provided we choose $\alpha(\omega,t)\leq t$. Henceforth we shall assume that Conclusion (A) of Proposition \ref{tubeTricotProp} does \emph{not} hold.

[REMOVED b0268]
\medskip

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

[REMOVED b0274]
\medskip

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

[REMOVED b0277]
\medskip

[REMOVED b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).

[REMOVED b0279]
If the prisms in $\mathcal{W}$ are flat, in the sense that they are comparable to $a\times b\times 1$ prisms with $a\leq\delta^{\zeta_5}b$, then we can apply Proposition \ref{aLLbProp}(A) with $\eps_3 = \zeta_5\omega'/2$ to conclude that
\begin{equation}\label{conclusionStep4Flat}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{\omega'+\eps_3}\Big(\frac{b}{a}\Big)^{\omega'} (m')^{-1}(\#\tubes')|T|\big((m')^{-3/2}(\ell') (\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
&\gtrapprox \delta^{\omega'-\frac{\zeta_5\omega'}{2}+2\eta}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{split}
\end{equation}
In the second inequality, we used the fact that $\#\tubes'\geq \delta^{\eta}\#\tubes$; $\ell':=\FS(\tubes')\lessapprox \delta^{-\eta}$; $m':=\CKT(\tubes')\leq m$; and $\sigma\leq 2/3$. We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_5\omega}{4} \leq\frac{\zeta_5\omega'}{4}  $ and $\eta>0$ is chosen sufficiently small.

[REMOVED b0280]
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


### Operation 5: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): The endpoint transfer and bootstrap no longer use this proposition, so the full equivalence follows from the endpoint and the universal packing relation.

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


### Operation 6: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): The endpoint bootstrap starts from a second-moment estimate, so the original exponent-one-half bound can follow from the endpoint and a one-tube slab test.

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


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW abcfa4333c1a45a7f]
First, $\cD(0,1)$ is true. For a fixed tube $T$, any other tube intersecting $T$ at angle at most $\theta$, $\delta\leq\theta\leq2$, lies in an $O(\theta)\times O(\theta)\times O(1)$ box along $T$. Its cardinality bound is $O(m\theta^2/\delta^2)$, where $m=\CKT(\tubes)$. A tube at angle comparable to $\theta$ has intersection volume $O(\delta^3/\theta)$, by integrating over its axis over an interval of length $O(\delta/\theta)$. For angles $\leq\delta$ use volume $O(\delta^2)$. Summing over dyadic angles gives $\sum_{T'}|T\cap T'|\lesssim m\delta$. Thus the squared $L^2$ norm of the shading multiplicity is $\lesssim m\delta\#\tubes$. Its integral is at least $\delta^\eta(\#\tubes)|T|$, so Cauchy--Schwarz gives union volume $\gtrsim \delta^{1+3\eta}(\#\tubes)|T|$ when $m\leq\delta^{-\eta}$. For the loss $\eps>0$ in $\cD(0,1)$ choose $3\eta\leq\eps$.

[NEW a2ab7424d6deeeecb]
The set of $\omega\in[0,1]$ for which $\cD(0,\omega)$ holds is closed: at a limit exponent use a nearby valid exponent within $\eps/2$ and its inequality with loss $\eps/2$. Let $\omega_*$ be its minimum. If $\omega_*>0$, Lemma \ref{zeroExponentTransfer} gives $\cE(0,\omega_*)$, and Proposition \ref{improvingProp} gives $\cD$ at an exponent below $\omega_*$. By monotonicity the asserted estimate also holds at the maximum of that exponent and zero, still below $\omega_*$. Hence $\omega_*=0$. The transfer lemma then also gives $\cE(0,0)$.


### `weakerPropEquivDE` (Lemma 6.4) after this entry, in full

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

[NEW a751d8820f5e75536]
By Theorem \ref{cDAndcEAreTrue}, $\cE(0,0)$ holds. To verify $\TcE(\sigma,\omega'-\alpha)$ choose $\alpha=t/2$. For the families in its definition, Lemma \ref{slabDensityVersusPacking} and $\ell\leq\delta^{-\eta}$ give $m^{-3/2}(\#\tubes)|T|^{1/2}\gtrsim\delta^\eta$. Apply $\cE(0,0)$ with loss $\eps/2$ and take $\eta$ no larger than its density exponent and small enough that $\eta\sigma\leq\eps/2$. The extra factor in $\TcE$ costs at most a constant times $\delta^{-\eta\sigma}$, and $\omega'-\alpha\geq0$. This proves the assertion.


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW aeb403f882a746df4]
Theorem \ref{cDAndcEAreTrue} gives $\cE(0,0)$. By Lemma \ref{slabDensityVersusPacking} the bracket $m^{-3/2}\ell(\#\tubes)|T|^{1/2}$ in Assertion $\cE$ is bounded below by an absolute constant. Hence $\cE(0,0)$ implies $\cE(\sigma,\omega)$ in the stated range. To get $\cD(\sigma,\omega)$, apply $\cE(\sigma,\omega)$ with loss $\eps/2$ and use $1\leq m\leq\delta^{-\eta}$ and $\ell\leq\delta^{-\eta}$. The multiplier $m^{-1+3\sigma/2}\ell^{-\sigma}$ is at least $\delta^{\eta(1-\sigma/2)}$, since $\sigma\leq2/3$. Choose $\eta\leq\eps/2$ as well as small enough for density in $\cE$. Both assertions thus hold.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW acb10d990ffab10b2]
Test the Frostman slab axiom on a strip of width $O(\delta)$ containing one tube, intersected with the unit ball. For nonempty families with $\FS(\tubes)\leq\delta^{-\eta}$ this gives $(\#\tubes)|T|^{1/2}\gtrsim\delta^\eta$. Apply $\cD(0,0)$ from Theorem \ref{cDAndcEAreTrue} with loss $\eps/2$. Choosing $\eta\leq\eps$ in addition to the density and error requirements there, the factor $((\#\tubes)|T|^{1/2})^{-1/2}$ costs at most a constant times $\delta^{-\eps/2}$. This gives $\cD(1/2,0)$.


## Obligations

### O-proof:new:zero-exponent-transfer

Is the proof of the new unit `new:zero-exponent-transfer` (operation above) a complete and correct proof of its statement?

### O-proof:new:slab-density-versus-packing

Is the proof of the new unit `new:slab-density-versus-packing` (operation above) a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:weakerPropEquivDE

Is the proof of `weakerPropEquivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

## Text the new blocks refer to

`cDAndcEAreTrue` is defined in block b0037 of `cDAndcEAreTrue` (Theorem 1.9), statement:

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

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

`improvingProp` is defined in block b0032 of `improvingProp` (Proposition 1.7), statement:

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}
