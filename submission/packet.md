# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: The weak equivalence from the zero-rate estimate
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 1fbb745fee132fef2b9cdf59446069b6c8610083c8a996b33ec449674b433169 (depth 4), 2517 lines, 47 pages
- resulting state: e4acf86d49881c4352bee5fdd1b40124e8be341c68ff55be59bace9e9c92c7ae (depth 5), 2444 lines, 46 pages
- cut: 73 lines (an entry must cut at least 54, one page)
- obligations: 1

## Operations

### Operation 1: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Use the sticky case and a single convex test at the zero rate.

Removed by this operation (18 blocks):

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

[REMOVED a13533acc1d94f69c]
Let $s_0=\inf\{s\geq\omega+t:\cE(\sigma,s)\text{ holds}\}$. It is attained by the arbitrary-loss quantifier in the definition. It suffices to prove the gain at $\omega'=s_0$, since the other exponents follow by monotonicity. Put $N=\#\tubes$ before the normalization below. The dimensionless factor in \eqref{desiredOmegaOmegaPrimeVolumeBd} is $(N|T|/m)^{1-3\sigma/2}(\sqrt N|T|)^\sigma$. Its first factor is $O(1)$ by the unit-ball test and the second by tube packing.

[REMOVED af450741e2aa5e787]
Keep a fixed fraction by count in a direction cap of radius $10^{-4}$, and retain a $C\delta$-separated axis net in slope and transverse intercept coordinates for large fixed $C$. Each discarded phase cell holds $O(1)$ tubes by longitudinal packing. Contract the family and shading by a fixed factor $c<10^{-4}$ and extend each axis about its nearest point to the origin to length one. The new radius is $c\delta$ and the family lies in the axial $1/1000$-tube. Phase separation is at least $Cc\delta$, ruling out half-volume overlap. Convex tests pull back on the contracted original bodies. A positive slab test has volume comparable to its capped width by the unit segment and its interior midpoint, so the inverse strip costs only a fixed factor. Densities also change by a fixed factor. Continue with the new radius as $\delta$, keeping the original $m,N$.

[REMOVED a605ae949baae63c1]
Choose $\zeta_1$ small enough for Theorem \ref{WZThm52} with volume exponent less than $\omega$. Choose $\zeta_2$ for the middle test, then $\zeta_3$ for the flat test. If a subset of relative size at least $\delta^\eta$ has $\CFC\leq\delta^{-\zeta_4}$, choose $\zeta_4,\eta$ small enough to apply Proposition \ref{tubeTricotProp} to it. In (A), Theorem \ref{WZThm52} yields volume $\gtrsim\delta^\omega$, giving \eqref{desiredOmegaOmegaPrimeVolumeBd} if $\alpha\leq t$. In (B) and (C), the retained family has dense shadings and population $\gtrapprox_\delta\delta^{O(\eta)}N$.

[REMOVED a218830592f979d05]
At a tube-cover transition, suppose any halving of a parent's child incidence still has relative union volume at least $v_0$, uniformly over parents. Tile by cubes of diameter the parent radius $r$. Cubes meeting a parent have total volume $O(|P|)$, so the cubes of local child-union density below $c v_0$ carry less than half its incidence if $c$ is small. Shade $P$ by the intersections with $r$-balls centered at one child point from each other cube. This shade has density comparable from below to the child incidence density: each cube costs $O(r)$ of the full child volume and gives $\gtrsim r^3$ of parent shade with bounded overlap. Every coarse shaded point sees density $\gtrsim v_0$ of the pre-restriction fine union in a comparable ball. Fubini gives the product bound, and this procedure from fine to coarse keeps all populations and axiom tests.

[REMOVED a7b7fc97d8a9f26c6]
Normalize child families in parent coordinates by a fixed contraction and unit extensions along their axes about the nearest points to the origin. Write $d$ for the child-to-parent radius ratio. Conflicting extensions have original axes within $O(rd)$ in slope and intercept for parent radius $r$, so packing and coloring cost fixed factors. The convex tests pull back to the original contained children, and positive slab tests have width comparable to volume in the central half-ball. They preserve shade mass and cost at most $\delta^{O(\eta)}$ in the count and tests by the density floor.

[REMOVED ac52fe63e85854838]
For a normalized family of $n$ unit tubes of relative radius $d$ and volume $v$, write $P(d,n)=(\sqrt n\,v)^\sigma$. With density $\gtrapprox_\delta\delta^{O(\eta)}$ and convex Frostman error $\lessapprox_\delta\delta^{-a}$, we have $m\lessapprox_\delta\delta^{-a}nv$ and $\ell\lessapprox_\delta\delta^{-a}$. Substitution in $\cE(\sigma,\omega')$ gives union $\gtrapprox_\delta\delta^{L+a}d^{\omega'}P(d,n)$ for any fixed $L>0$ and small $\eta$, using loss $L/2$ when $d\le\delta^{L/4}$. For larger $d$ one shade suffices by tube packing and $d^2\ge\delta^{L/2}$.

[REMOVED aa00d8fefc6ae9486]
On a transition where the $\cD$ tests hold, its normalized result instead gives $\gtrsim\delta^Ld^\omega P(d,n)(nv)^{1-3\sigma/2}$. Transmit these bounds by the preceding cube construction, applicable to any half-mass restriction. With one $\cD$ transition of ratio $d$ and population $n_D$, the relative volumes, populations and scales telescope to $\delta^{\omega'}P(\delta,N')$ times $d^{\omega-\omega'}(n_Dv_D)^{1-3\sigma/2}$, at the product of the local losses, where $N'$ is the retained fine population.

[REMOVED afc44c7ae6a22252e]
In trichotomy case (B) use $\cD$ in the middle, at $d=\tau/\rho\le\delta^{\zeta_1/5}$. There $nv\gtrapprox_\delta\delta^{\zeta_2+O(\eta)}$ and $\CKT\lesssim\delta^{-\zeta_2}$, so $\FS\lessapprox_\delta\delta^{-2\zeta_2-O(\eta)}$. Both errors and the normalized density meet its tolerance for sufficiently small $\zeta_2,\eta$. The two convex Frostman families use the local $\cE$ bound with $a=\zeta_2$. The product thus gains $\delta^{-\zeta_1t/5+3L+3\zeta_2+O(\eta)}$, giving \eqref{desiredOmegaOmegaPrimeVolumeBd} when $L,\zeta_2,\eta$ are small.

[REMOVED ae88ec92c64b05551]
In (C) put $k=\zeta_2/100$. The stated cover and local tests permit Proposition \ref{aLLbProp}(B) at loss $k\omega/2$ for sufficiently small $\zeta_3$. Its aspect gain is at least $\delta^{-k\omega}$, giving rate $\omega^\prime-k\omega/2$. Take $\alpha<k\omega/4$ and absorb the retained population loss by choosing $\eta$ sufficiently small.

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

[REMOVED ac2ce96d95ee766b0]
In the round case $a\geq\delta^{\zeta_5}b$, use for each factor a tube of radius $Cb\sim b$ centered on an assigned fine tube. The true centered endpoints of all assigned tubes differ by $O(b)$, by their containment in the same $a\times b\times2$ box. The factor is in a fixed dilate of this parent. Conflicting or sharing parents have nearby phases, so all their factors lie in a fixed dilate of one parent. Their upper convex test bounds the conflict degree by $\lessapprox_\delta b/a$. A color and a dyadic population class therefore give an essentially distinct balanced partitioning cover $\tubes_b$, losing at most a power $\delta^{O(\zeta_5)}$ up to subpower factors. Also $b\lessapprox_\delta\delta^{\zeta_4/2-\zeta_5}\leq\delta^{\zeta_4/3}$.

[REMOVED a840429ec504e9b4e]
Convex tests count the associated factors in fixed dilates, giving $\CKT(\tubes_b)\lessapprox_\delta b/a$. Inside each parent the inherited below-factor convex test loses $O(b/a)$ by the ratio of volumes. Slab Frostman passes upwards by balance from the retained fine family. Transmit the fine bound above on any half-mass restriction, with fresh loss $L\ll\zeta_4t$. Use the product rule with the $\cD$ transition on the parents at $b$ and the $\cE$ transition below them at $\delta/b$ with convex Frostman error $\delta^{-O(\zeta_5)}$. The slab and density losses are admissible when $\zeta_5,\eta$ are sufficiently small.

[REMOVED a9e348e5fb93559e4]
The assigned populations have $n_P\#\tubes_b\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}N$. For $v=|T|/|T_b|$, the original convex test gives $n_Pv\lesssim m$. Thus the top $\cD$ population factor is at least $\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}(N|T|/m)^{1-3\sigma/2}$. The scale gain is $b^{\omega-\omega'}\ge\delta^{-\zeta_4t/3}$. Taking $L,\zeta_5,\eta$ small relative to $\zeta_4t$ absorbs the product losses and proves \eqref{desiredOmegaOmegaPrimeVolumeBd} for a common positive $\alpha$. At bounded-below $\delta$ one average shade suffices by packing.


### `weakerPropEquivDE` (Lemma 6.4) after this entry, in full

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

[NEW a65599054d658ae33]
Fix $\alpha<\min(t/2,\omega/4)$ and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$, $u=|T|$ and $U=\bigcup_TY(T)$. Let the input be $\delta^\eta$ dense with $\ell\le\delta^{-\eta}$. Choose $\zeta_1$ for Theorem \ref{WZThm52} at loss $\omega/2$, and smaller fixed $\zeta_2,\zeta_3$ for Proposition \ref{tubeTricotProp}. If $\delta$ is sufficiently small and the entering relative convex error is at most $\delta^{-\eta_0/2}$, where $\eta_0$ is the trichotomy tolerance, drop labels below half the mean shade density. This keeps $\gtrsim\delta^\eta N$ labels, so their relative test fits $\eta_0$ for $\eta\ll\eta_0$. Apply the trichotomy, keeping their full shades. In (A) use the sticky theorem, taking $\eta$ below its density tolerance. The dimensionless tube factor in $\TcE$ is $O((\sqrt N u)^\sigma)=O(1)$ since $m\gtrsim Nu$, $\sigma\le2/3$ and phase packing gives $N\lesssim\delta^{-4}$. Thus the sticky volume at loss $\omega/2$ suffices. Use the following bound in (B), (C), and for the rest of the inputs.

[NEW af6924a1bf5451a45]
Choose a positive convex test achieving $m$ up to a fixed factor and intersect it with the unit ball. Enclose it in a comparable John box of volume $v$. The box has long side comparable to one. Choose an axial coordinate with absolute direction component at least $1/\sqrt3$. Its box side is comparable to one, and the remaining widths $a,b$ satisfy $ab\sim v$. At two fixed planes perpendicular to that coordinate a unit distance apart, the extrapolated intercepts lie in rectangles of sides $O(a),O(b)$, since the axis spans comparable axial distance in the box. Their $\delta$-scale cells, with bounded longitudinal positions in each phase cell, give $O((v/u)^2)$ labels. Thus $mv/u\lesssim(v/u)^2$ and $v\gtrsim mu$. A slab of capped volume $O(\sqrt v)$ contains the box by its shortest width, giving $\ell N\sqrt v\gtrsim mv/u$. Hence $m^{-3/2}N\sqrt u\gtrsim1/\ell\gtrsim\delta^\eta$. Theorem \ref{frostmanZero} and Lemma \ref{frostmanPrismEstimates} give $|U|\gtrsim\delta^{\eps/2}Nu/m$, which implies $\TcE(\sigma,\omega'-\alpha)$ for $\eta$ sufficiently small compared with $\eps$.


## Obligations

### O-patch:weakerPropEquivDE

Is the proof of `weakerPropEquivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

## Text the new blocks refer to

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`frostmanPrismEstimates` is defined in block a8897923162647437 of `new:frostman-prism-estimates` (Lemma N2.3), statement:

[a8897923162647437]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. If $A(s)$ holds, the lower bound at arbitrary convex Frostman error $F$ is $\gtrsim\delta^{s+\eps}/F$ at sufficiently small density loss. An $a^\eta$-dense family of bodies with John dimensions $a,b,1$ likewise has volume $\gtrsim a^\eps b^s/F$ for suitably small $\eta$.

`frostmanZero` is defined in block a041a2d7d08f2b553 of `new:frostman-zero` (Theorem N3.1), statement:

[a041a2d7d08f2b553]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds.

`tubeTricotProp` is defined in block b0259 of `tubeTricotProp` (Proposition 6.3), statement:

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
