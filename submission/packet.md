# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: The positive weak estimate from the zero-rate assertion
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 6f6e3778ed262293e2cecfbb03fa647bb8b478e8f03d13ebfec4b26fdcc5c569 (depth 4), 2963 lines, 55 pages
- resulting state: dd7d69e60c1d46cfba72c757b773e6ad1de821684adbf8c3da50f570e81ffb58 (depth 5), 2811 lines, 53 pages
- cut: 152 lines (an entry must cut at least 54, one page)
- obligations: 1

## Operations

### Operation 1: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): The zero-rate result proves the whole target weak estimate; the named trichotomy still provides its original sticky branch.

Removed by this operation (21 blocks):

[REMOVED b0263]
\begin{proof}
Let $\alpha = \alpha(\sigma, \omega,t)>0$ be a small number to be specified below. Let $\eta,\kappa>0$ be small numbers that depend on $\omega,\omega',$ and $\sigma$. Our goal is to prove that if $(\tubes,Y)_{\delta}$ is $\delta^{\eta}$ dense with $\FS(\tubes)\leq\delta^{-\eta}$, then
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_{T\in\tubes}\Big|\geq \kappa\delta^{\omega'-\alpha}m^{-1}(\#\tubes)|T|\Big( m^{-3/2} (\#\tubes)|T|^{1/2} \Big)^{-\sigma},
\end{equation}
with $m = \CKT(\tubes)$. Note that the estimate \eqref{desiredOmegaOmegaPrimeVolumeBd} is slightly stronger than the desired estimate $\TcE(\sigma, \omega'-\alpha)$, since there is no additional $\delta^{\eps}$ loss; this stronger estimate is possible since $\omega'-\omega>0$, which gives us a bit of ``wiggle room.''

[REMOVED b0264]
\medskip

[REMOVED a31b3f6afab58de50]
At radii bounded below a single average shade and phase packing give the desired estimate with a tolerance-dependent constant, so take the input radius sufficiently small. Keep individually dense labels and use the centered models of Lemma \ref{centeredTubeModels} on them, transporting their shades. The total selection retains $\delta^{O(\eta)}$ of the entering population. Its stated test comparison preserves the absolute convex bound and costs at most the inverse retained fraction in the relative slab test. The model volume estimate implies \eqref{desiredOmegaOmegaPrimeVolumeBd} after undoing the contraction: the powers of count and convex error are $1-\sigma>0$ and $3\sigma/2-1\le0$, so only the small count loss costs a power. Take half the gain proved below for the entering family, with its density and slab tolerance chosen small relative to that gain and the model tolerance. Now let $\delta,\tubes,Y,m$ denote the model radius, tubes, transported shades and their absolute convex error; prove the indicated gain on these models. Choose $\zeta_1,\ldots,\zeta_5$ successively small and the entering losses smaller.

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

[REMOVED a40cf715f168393ec]
If (C) holds, the common $a\times b\times2$ cover has $a\le\delta^{\zeta_2/100}b$ and the two convex Frostman tests and local Katz--Tao test in Proposition \ref{aLLbProp}(B). Apply that proposition to the transported shades.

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


### `weakerPropEquivDE` (Lemma 6.4) after this entry, in full

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

[NEW ac0ceae3068a47b87]
Fix $\omega,t>0$ and take $\alpha=t/2$. For $\omega'\ge\omega+t$ put $s=\omega'-\alpha>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\ell=\FS(\tubes)\le\delta^{-\eta}$, and write $m=\CKT(\tubes)$, $N=\#\tubes$, and $u=|T|$. Discard the shades below the individual floor in the sticky assertion of Theorem \ref{stickyOutputVolume}. If this family admits the centered sticky output of Proposition \ref{tubeTricotProp} at the tolerance of that assertion for $s$, the entering union has volume $\gtrsim\delta^{s/2}$. This implies the desired bound, because $m\gtrsim Nu$ and $3\sigma/2\le1$ give $m^{-1}Nu(m^{-3/2}N\sqrt u)^{-\sigma}\lesssim(\sqrt N u)^\sigma\lesssim1$, using fine phase packing.

[NEW a9922478ab13eeb49]
In every other case apply $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} at loss $s/2$ to the entering shaded family. Choose $\eta$ within its density tolerance and with $\eta\sigma\le s/2$. Its lower bound has the desired shape times $\ell^{-\sigma}$ and the factor $\delta^{s/2}$. The relative slab test absorbs the former into the remaining rate, establishing $\TcE(\sigma,s)$.


## Obligations

### O-patch:weakerPropEquivDE

Is the proof of `weakerPropEquivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

## Text the new blocks refer to

`frostmanZero` is defined in block a898660775b034c20 of `new:frostman-zero` (Theorem N3.1), statement:

[a898660775b034c20]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. \label{stickyOutputVolume} For every $\omega>0$ take $\zeta>0$ sufficiently small. From a $\delta^\eta$-dense tube family, discard labels of shade density below $\delta^\eta/2$, with $\eta$ sufficiently small. If the retained family has the centered output (A) of Proposition \ref{tubeTricotProp} at all-scale error at most $d^{-\zeta}$ for model radius $d$, then the entering union has volume $\gtrsim\delta^{\omega/2}$.

`stickyOutputVolume` is defined in block a898660775b034c20 of `new:frostman-zero` (Theorem N3.1), statement:

(printed above)

`tubeTricotProp` is defined in block ab80d19ff81d4140f of `new:partitioning-trichotomy` (Proposition N1.5), statement:

[ab80d19ff81d4140f]
\label{tubeTricotProp}
Fix $1\ge\zeta_1\ge\zeta_2\ge\zeta_3>0$. For $\eta>0$ sufficiently small, a nonempty family $\tubes$ of $\delta$-tubes with $\CFC(\tubes)\le\delta^{-\eta}$ admits centered tube models of a constant fraction of its labels in one narrow cap, containing the corresponding contracted tubes after a fixed similarity. A subpower refinement of these models satisfies one of the following, with $\delta$ now the model radius. For sufficiently small input radius use the input directly if it is already centered in a cap of aperture $1/1000$ with centers in $B(0,1/1000)$.
\begin{enumerate}
\item[(A)] The refined family satisfies the every-scale Frostman convex tests at error $\delta^{-\zeta_1}$ in Definition \ref{convexAtEveryScaleFromAssouadPaper}.
\item[(B)] There are $\delta\le\tau\le\delta^{\zeta_1/5}\rho<\rho\le1$ and balanced partitioning covers $\tubes_\tau$ of the refinement and $\tubes_\rho$ of $\tubes_\tau$. Every $\tau$ parent has relative fine error $\CFC(\tubes^{T_\tau})\lesssim\delta^{-\zeta_2}$. Every $\rho$ parent has at least $\delta^{\zeta_2}(\rho/\tau)^2$ intermediate tubes and $\CKT(\tubes_\tau^{T_\rho})\lesssim\delta^{-\zeta_2}$. The coarse family has $\CFC(\tubes_\rho)\lessapprox_\delta\delta^{-\eta}$.
\item[(C)] For $\delta\le a<b\le1$ and $a\le\delta^{\zeta_2/100}b$, the refinement has an essentially distinct, $\delta^{-\zeta_3}$-balanced partitioning cover $\mathcal W$ by congruent $a\times b\times2$ prisms. The cover factors it above and below for convex Frostman tests at error $O(\delta^{-\zeta_3})$, and $\CKT(\mathcal W[N_b(W)])\lesssim\delta^{-\zeta_3}$ for each $W$.
\end{enumerate}
