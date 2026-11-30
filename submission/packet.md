# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Volume bounds
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 069e12fd3c889f981e7fe024afca59beaf5e26b0c59dca7c90c47d8b01f80c67 (depth 3), 2894 lines, 54 pages
- resulting state: b2a4be9036b5992a66d93dfccdec7d0733025649282a3a98bb562bc98f2b9c4c (depth 4), 2429 lines, 45 pages
- cut: 465 lines (an entry must cut at least 54, one page)
- obligations: 23

## Operations

### Operation 1: add `new:zero-rate-weak-tube` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

New lemma, label `weakerPropEquivDE`, printed as Lemma N4.1.

[NEW ada5d72b00c3e8385]
\label{weakerPropEquivDE}
For every $0<\sigma\le2/3$, $\TcE(\sigma,0)$ holds.

[NEW a5ed526c1fd47ea41]
For requested loss $\eps>0$ apply the $\cE(\sigma,0)$ estimate of Theorem \ref{frostmanZero} at loss $\eps/2$. Its additional slab factor is $\ell^{-\sigma}\ge\delta^{\sigma\eta}$ under the entering small slab test. Take $\eta$ below the density tolerance and require $\sigma\eta\le\eps/2$. This yields the claimed bound.


### Operation 2: patch `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the zero-rate prism estimate in each retained factor.

Removed by this operation (2 blocks):

[REMOVED b0225]
\noindent {\bf Step 2.} Fix $W\in\mathcal{W}_1$. Then $(\tubes_1^W, Y_1^W)_{\delta/b\times \delta/a\times 1}$ is a collection of convex sets, each comparable to a $\delta/b\times \delta/a\times 1$ prism, with a $\delta^{O(\eta)}$-dense shading. We first consider the case where $b\geq\delta^{1-\eps/100}$, so $\delta/b \leq \delta^{\eps/100}$. In this case, the shading on $(\tubes_1^W, Y_1^W)_{\delta/b\times \delta/a\times 1}$ is $(\delta/b)^{O(\eta)/\eps}$ dense. If $\eta$ is selected sufficiently small, then we can apply the estimate $\cF(\sigma,\omega)$ with $\eps/2$ in place of $\eps$ (recall that $\cF(\sigma,\omega)$ is true in light of Proposition \ref{EiffF}) to conclude that
\begin{equation}\label{firstEstimateRescaledTubes}
\Big| \bigcup_{T^W \in \tubes_1^W}Y_1^W(T^W)\Big| \geq \kappa_\eps \big(\frac{\delta}{b}\big)^{\eps/2} \big(\frac{\delta}{a}\big)^\omega m_W^{-1}(\#\tubes^W)|T^W|
\Big(m_W^{-3/2}\ell_W(\#\tubes^W)|T^W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $m_W = \CKT(\tubes^W)$ and $\ell_W = \FS(\tubes^W)\leq \CFC(\tubes^W)\lessapprox_\delta\delta^{-O(\eta)}$. Recall as well that $|T^W| \sim |T|/|W|$. Note that the estimate $\cF(\sigma,\omega)$ involves the additional term ``$D$'' defined in \eqref{defnOfD}, but as discussed in Remark \ref{discussionOfDRemark}, Situation 3, we have $D\lesssim 1$.

[REMOVED b0226]
Since $\CFC(\tubes^W)\lessapprox_\delta \delta^{-O(\eta)}$, we have that $m_W\lessapprox_\delta \delta^{-O(\eta)}|T^W|(\#\tubes^W)$, and thus \eqref{firstEstimateRescaledTubes} allows us to estimate the density $\lambda$ (recall that $\lambda$ was defined in \eqref{densityRho}):
\begin{equation}\label{secondEstimateRescaledTubes}
\lambda \geq \Big| \bigcup_{T^W \in \tubes^W}Y^W(T^W)\Big| \gtrapprox_\delta \kappa_\eps \big( \frac{ \delta}{b}\big)^{\eps/2} \delta^{O(\eta)} \big(\frac{\delta}{a}\big)^\omega
\Big((\#\tubes^W)^{1/2}|T^W|\Big)^{\sigma}.
\end{equation}
Note that Inequality \eqref{secondEstimateRescaledTubes} is currently only valid when $b\geq\delta^{1-\eps/100}$. Next we consider the case where $b<\delta^{1-\eps/100}$, so each $T^W\in\tubes_1^W$ has dimensions comparable to $d_1 \times d_2 \times 1$ for some $1\geq d_2\geq d_1 \geq\delta^{\eps/100}$. This is true because \[
\lambda \geq
|Y^W(T^W)| \geq \delta^{O(\eta)} |T^W|\geq \delta^{\eps/50 + O(\eta)}\geq \delta^{\eps/10}.
\]


### Operation 3: patch `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the zero-rate estimate for Part A.

Removed by this operation (1 blocks):

[REMOVED b0220]
With Proposition \ref{EiffF} in hand, we are now ready to prove Proposition \ref{aLLbProp}. Fix $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true (and thus by Proposition \ref{EiffF}, $\cF(\sigma,\omega)$ is true). Let $\kappa,\eta>0$ be small quantities to be specified below. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense, let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a set of congruent copies of an $a\times b\times 2$ prism $W_0$, as described in the statement of Proposition \ref{aLLbProp}.


### Operation 4: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 5: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 22 proof blocks (159 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 6: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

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


### Operation 7: add `new:small-kt-slab-inflation` (Lemma N4.2)

Submitter's reason (a hint, never evidence): Count the original plates.

New lemma, label `inflateTubesToSlabsLem`, printed as Lemma N4.2.

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

[NEW acffb432fe6e8437d]
Choose a maximal essentially distinct subfamily of the original plates. An unchosen plate overlaps a chosen representative in at least half its volume up to constants. Apply Lemma \ref{ellipsoidLem} to the three John coordinate strips of the representative. Each contains a constant fraction of the other plate, so that plate and its assigned tube lie in a fixed John dilation. Keep the representatives themselves and choose a dyadic load $h$ by count, giving $k$ plates with $kh\gtrapprox_\delta N$. Their original shades have density $\gtrsim\delta^\eta$. If a convex test $K$ contains a plate, its fixed John dilation contains all those assigned tubes: the widths of the plate in any axis of the test box are bounded by the corresponding widths of $K$. Hence the relative convex error is $O(m/(kh\delta^2))$.

[NEW a8b69527629576f0d]
After fixed contraction the plate family has relative convex error $F_S\lesssim m/(kh\delta^2)$ and density $\gtrsim\delta^\eta$. Theorem \ref{frostmanZero} and Proposition \ref{EiffF} give $\cF(\sigma_0,\sigma_0)$ for any $0<\sigma_0\le2/3$. Its bracket in Definition \ref{defnOfD} is at most $\delta^{-C}$ for an absolute $C$: the absolute convex test is at least one, positive slab tests contain a whole plate, $D\le\sqrt k$, and rounding centers and orientations gives polynomial population for essentially distinct plates. Take $(C+1)\sigma_0<\eps/4$ and apply the estimate at loss $\eps/4$, choosing the density tolerance accordingly. Since $b\ge\delta$ and the leading ratio is $F_S^{-1}$, it gives $|U|\gtrapprox_\delta\delta^{\eps/2}N\delta^2/m$.

[NEW a49209a68e8450d5f]
Place one plate in a strip of width $O(\delta)$. By Lemma \ref{ellipsoidLem}, tubes with overlap fraction at least $t$ lie in the concentric strip of width $O(\delta/t)$. The slab count and integration in $t$ bound the shaded intersection with the plate by $\lessapprox_\delta\ell N\delta^3$. Hence $\delta^\eta\delta b\lessapprox_\delta\ell N\delta^3$, giving $m^{-1}\ell N\sqrt{|T|}\gtrapprox_\delta\delta^{2\eta}(b/\delta)^{1/2}$ because $m\le\delta^{-\eta}$. Take $\eta$ sufficiently small relative to $\eps$ and use $b^\omega\le1$.


### Operation 8: remove `corOfInflateTubesToSlabsLem` (Corollary 5.19)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 0 proof blocks (10 lines).

[REMOVED b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}


### Operation 9: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

Removed by this operation (2 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.

[REMOVED b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


### Operation 10: patch `new:frostman-zero` (Theorem N3.2)

Submitter's reason (a hint, never evidence): Use the stated centered-model lemma after enforcing the individual shade floor.

Removed by this operation (1 blocks):

[REMOVED a1c67d8b869f19008]
Fix $s>0$ with $A(s)$. For fixed power gains use counterexample sequences with density $\delta^{o(1)}$ and required errors $\delta^{-o(1)}$, taking the input tolerance and lower-bound constant to zero. Bounded scales follow by packing and an average shade. In each original or round chart keep a $1/1000$ cap and separated phase color by incidence, contract into $B(0,1/1000)$ and extend centered units. Containment transfers convex tests and shades. In half-incidence subshadings keep labels above half their mean density, preserving a subpower count and the test slack.


### Operation 11: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use the adjacent phase-packing bound at the first crossing.

Removed by this operation (2 blocks):

[REMOVED b0308]
Suppose instead that $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}< \delta^{100\eta}(\delta_i/\tau)^2$. Let $\rho$ be the minimum of all admissible scales in $[\delta_i,1]$ for which
\begin{equation}\label{minimalCoverOfTubesByRho}
\frac{\#\tubes_\tau}{\#\tubes_\rho}\geq \delta^{100\eta}(\rho/\tau)^2.
\end{equation}
Such a choice of $\rho\in[\rho_i,1]$ must exist, since $\CFC(\tubes_{\tau})\lessapprox_\delta \delta^{-\eta},$ and hence $\#\tubes_{\tau}\gtrapprox_\delta\delta^\eta\tau^{-2},$ from which it follows that $\rho=1$ satisfies \eqref{minimalCoverOfTubesByRho} and hence $\rho=1$ is a valid candidate.

[REMOVED b0309]
In particular, for this choice of $\rho$ we have
\begin{equation}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2 \leq \frac{\#\tubes_\tau}{\#\tubes_\rho} \leq \delta^{50\eta}(\rho/\tau)^2,
\end{equation}
since if the RHS of \eqref{minimalCoverOfTubesByRhoUpperLower} failed, then \eqref{minimalCoverOfTubesByRho} would hold for a smaller admissible scale, which would contradict the minimality of $\rho$.


### Operation 12: patch `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Only the second case needs this test.

Removed by this operation (1 blocks):

[REMOVED b0233]
We verify this claim as follows. In Part (A) of Proposition \ref{aLLbProp}, we have the hypothesis that $\CKT(\mathcal{W})\leq\delta^{-\eta}$. As discussed in Remark \ref{discussionOfDRemark}, Situation 1, this ensures that $D\lesssim \delta^{-\eta}$. In Part (B) of Proposition \ref{aLLbProp}, we have the hypothesis that
\[
\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}\quad\textrm{for all}\ W\in\mathcal{W}.
\]
As discussed in Remark \ref{discussionOfDRemark}, Situation 2, this ensures that $D\lesssim \delta^{-\eta}$. This establishes \eqref{DNotTooBigClaim}.


### Operation 13: patch `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the induced shade statement directly.

Removed by this operation (2 blocks):

[REMOVED b0228]
\noindent {\bf Step 3.} For each $W\in\mathcal{W}_1$, define the shading
\[
\tilde Y_1(W) = W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big).
\]
By \eqref{densityRho}, we have
\begin{equation}\label{twoScaleEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \lambda \Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|.
\end{equation}

[REMOVED b0229]
Our next task is to show that $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $\delta^{O(\eta)}$ dense. The argument is shown in Figure \ref{thinTubesFatTubesBoxFig}. Fix $W\in\mathcal{W}$. Since $(\tubes_1^W,Y_1^W)$ is $\gtrapprox \delta^{O(\eta)}$ dense, we can select a refinement so that each $T\in\tubes_1[W]$ satisfies $|Y_1(T)|\gtrapprox\delta^{O(\eta)}|T|$. After pigeonholing, we can select a set $\tubes_a$ of essentially distinct $a$-tubes that form a $\approx_\delta 1$ balanced cover of $\tubes_1[W]$. Since $(\tubes_1^W,Y_1^W)$ satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$, we have that $\tubes_a$  satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. The shading $Y_a(T_a)=T_a\cap N_a\big(\bigcup_{T\in\tubes[W]}Y_1(T)\big)$ is $\approx_\delta \delta^{O(\eta)}$ dense. Applying Lemma \ref{cordobaLem} to $(\tubes_a^W, Y_a^W)_{a/b\times 1\times 1}$ and then undoing the scaling $\phi_W$, we conclude that
\[
\Big| W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big)\Big| \geq \Big|\bigcup_{T_a\in\tubes_a}Y_a(T_a)\Big|\gtrapprox_\delta\delta^{O(\eta)}|W|.
\]


### Operation 14: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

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


### Operation 15: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### Operation 16: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

Removed by this operation (16 blocks):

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

[REMOVED b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### Operation 17: patch `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the stated bounds.

Removed by this operation (1 blocks):

[REMOVED a649256e5ee7302eb]
For (A) apply $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} to the entering shades at loss $\eps$, since $(\delta b/a)^\omega\le1$.


### Operation 18: patch `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

Removed by this operation (5 blocks):

[REMOVED b0240]
The proof of Proposition \ref{PropALLbPropGen} is almost identical to the proof of  Proposition \ref{aLLbProp}. Rather than present a more complicated unified proof of the two results, for clarity of exposition we have opted to instead briefly sketch the proof of Proposition \ref{PropALLbPropGen} and highlight where the two proofs differ.

[REMOVED b0241]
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

[REMOVED b0242]
The next step is to define a dense shading on $\mathcal{W}$; it is here that we use the fact that $\mathcal{W}$ factors $\tubes_\rho$ from below with respect to the Frostman Convex Wolff axioms with error $\leq \delta^{-\eta}$ --- this allows us to use the same argument as in Step 3 from the proof of Proposition \ref{aLLbProp} to show that the shading $\tilde{Y}_1(W)$ is $\delta^{O(\eta)}$ dense.

[REMOVED b0243]
Finally, we have the following analogue of \eqref{firstEstimatePrismsW}:
\begin{equation}\label{firstEstimatePrismsWAnalogue}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|  \gtrsim a^{\eps/2} b^\omega \tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W})|W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $\tilde m = \CKT(\mathcal{W}_1)\leq\delta^{-\eta}$ (by hypothesis) and $\tilde\ell = \FS(\mathcal{W}_1)\lessapprox\delta^{-\eta}\ell$ (by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) ).

[REMOVED b0244]
Combining \eqref{secondEstimateRescaledTubesAnalogue} and \eqref{firstEstimatePrismsWAnalogue} (using the same argument that was used to obtain \eqref{volumeBdTrappedInPrisms}), we conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim  \delta^{\eps+\omega } \big(\frac{b}{a}\big)^\omega m^{-1}(\#\tubes)|T| \Big(m^{-3/2}\ell \ell'(\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\]


### Operation 19: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 20: patch `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Use the stated volume bound.

Removed by this operation (1 blocks):

[REMOVED b0434]
\begin{proof}
If Conclusion (B) fails, then we discard the cover $(\mathcal{P},Y)_{a\times b\times c}$ and replace it with the cover coming from Corollary \ref{grainsDecompFromBroadCor} applied to $(\tubes,Y)_\delta$ and $\tubes_\rho$. Conclusion (C) of Lemma \ref{replaceGrainsWLongerEnsureLargeC} was chosen to match the output of Corollary \ref{grainsDecompFromBroadCor}. Note that the prisms coming from Corollary \ref{grainsDecompFromBroadCor} have length $\tilde c\geq \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$. If Conclusion (B) fails, then this quantity is $\geq \delta^{-\boldsymbol{\zeta}}c$, as claimed.
\end{proof}


### `aLLbProp` (Proposition 5.1) after this entry, in full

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

[NEW a457526b7bc7ec06c]
For (A) use $\cE(\sigma,0)$ in Theorem \ref{frostmanZero} at loss $\eps$, since $(\delta b/a)^\omega\le1$. For (B), fix $0<\sigma\le2/3$ and $\omega>0$ with $\cE(\sigma,\omega)$, and use $\cF(\sigma,\omega)$ by Proposition \ref{EiffF}. It suffices to prove the estimate for $0<\eps\le1$; choose the density tolerance below all losses used below. Let $(\tubes,Y)_\delta$ and $\mathcal W$ have the stated (B) properties.

[b0221]
\medskip

[b0222]
\noindent {\bf Step 1.}
 After dyadic pigeonholing, we can find a refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ with $\sum_{T\in\tubes_1}|Y_1(T)|\gtrapprox_\delta\sum_{T\in\tubes}|Y(T)|$, and a subset $\mathcal{W}_1\subset\mathcal{W}$ so that for each $W\in\mathcal{W}_1$ and each $x \in \bigcup_{T\in\tubes_1[W]}Y_1(T)$, we have
	\begin{equation}\label{densityRho}
		\Big| B(x, a) \cap \bigcup_{T\in\tubes}Y(T)\Big| \sim \lambda |B(x,a)|,\quad \textrm{with}\quad \lambda \geq |W|^{-1}\Big|\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big|,
	\end{equation}
where the ``density'' $\lambda=\lambda(W)$ is the same (up to a factor of 2) for all $W\in\mathcal{W}$. In words, \eqref{densityRho} says that if we blur the shading $\bigcup_{\tubes_1[W]}Y_1(T)$ at scale $a$ (for example by convolving with the characteristic function of $B(0,a)$), then each point in the shading has density $\sim \lambda$.

[b0223]
After further pigeonholing, we can ensure that each set $(\tubes_1[W], Y_1)_{\delta},\ W\in\mathcal{W}_1$ is $\approx_\delta \delta^{O(\eta)}$ dense; $\mathcal{W}_1$ is a $\approx_\delta \delta^{-O(\eta)}$ balanced cover of $\tubes_1$; and each set $\tubes_1^W$ obeys the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. Abusing notation, we will continue to refer to the output of this pigeonholing by $(\tubes_1,Y_1)_\delta$ and $\mathcal{W}_1$.

[b0224]
\medskip

[NEW a1c9cffec84655474]
\noindent{\bf Step 2.} In a retained $W$, the normalized fine tubes have John dimensions comparable to $\delta/b,\delta/a,1$. Their relative convex error is $\lessapprox_\delta\delta^{-O(\eta)}$ and their average shade density is $\gtrapprox_\delta\delta^{O(\eta)}$. Put $d=\delta/b$. When $d\le\delta^{\eps/100}$, use $A(0)$ of Theorem \ref{frostmanZero} in Lemma \ref{frostmanPrismEstimates} at loss $\eps/8$. The density is at least $d^{O(\eta/\eps)}$ and the relative error costs $\delta^{O(\eta)}$, so the normalized volume is $\gtrapprox_\delta\delta^{\eps/8+O(\eta)}$. Otherwise a single average shade gives volume $\gtrapprox_\delta\delta^{\eps/50+O(\eta)}$, since the two transverse widths are at least $d$.

[NEW a32b6c1107d4c20c9]
Write $n_W=\#\tubes_1[W]$. Partition directions by a dominant coordinate of the fine axes in the frame of $W$. That coordinate has width comparable to one, and the other two widths have product $\sim ab$. Intercepts on two fixed sections normal to this coordinate each lie in rectangles of area $O(ab)$ by the coordinate ranges on the unit segments. Meshes of width $c\delta$ for these intercepts and a sufficiently short constant mesh for axial midpoints force half-overlap within each cell. Thus $n_W\lesssim(ab/\delta^2)^2$ and $n_W^{1/2}|T^W|\lesssim1$. By \eqref{densityRho} and $(\delta/a)^\omega\le1$, both regimes give
\begin{equation}\label{secondEstimateRescaledTubes}
\lambda\gtrsim\delta^{\eps/4}(\delta/a)^\omega(n_W^{1/2}|T^W|)^\sigma
\end{equation}
for sufficiently small $\eta$, absorbing the subpower losses.

[b0227]
\medskip

[NEW afeadcf26bb891a4a]
\noindent{\bf Step 3.} Apply Lemma \ref{inducedFrostmanShade} separately within each $W$ to its retained fine labels and local relative test. This gives a shade $\tilde Y_1(W)$ of density $\gtrapprox_\delta\delta^{O(\eta)}$ within $O(a)$ of the retained fine points. Balls of a sufficiently large fixed multiple of radius $a$ centered on these shades contain an $a$-ball witnessing \eqref{densityRho}. Integrating this original union density and exchanging the order gives
\begin{equation}\label{twoScaleEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\gtrsim\lambda\Big|\bigcup_{W\in\mathcal W_1}\tilde Y_1(W)\Big|.
\end{equation}

[b0231]
\medskip

[b0232]
\noindent {\bf Step 4.}
It remains to estimate the RHS of \eqref{twoScaleEstimate}.
 We first consider the case where $a\leq\delta^{\eps/100}$.
In this case, $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $a^{O(\eta/\eps)}$ dense. If $\eta$ is selected sufficiently small depending on $\eps$, then we can apply the estimate $\cF(\sigma,\omega)$ to conclude that
\begin{equation}\label{firstEstimatePrismsW}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|  \geq \kappa_\eps a^{\eps/2} b^\omega \tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $\tilde m = \CKT(\mathcal{W}_1)$ and $\tilde\ell = \FS(\mathcal{W}_1).$  Note that the estimate $\cF(\sigma,\omega)$ involves the additional term ``$D$'' defined in \eqref{defnOfD}. However, we claim that both both Parts (A) and (B) of Proposition \ref{aLLbProp}, we have
\begin{equation}\label{DNotTooBigClaim}
D\lesssim\delta^{-\eta}.
\end{equation}

[NEW a276f98e6be30f468]
The local upper test in (B) gives $D\lesssim\delta^{-\eta}$ by Situation 2 of Remark \ref{discussionOfDRemark}.

[b0234]
In summary, we have established \eqref{firstEstimatePrismsW} when $a\leq\delta^{\eps/100}$. If instead $a>\delta^{\eps/100}$, then \eqref{firstEstimatePrismsW} follows from the estimate
\begin{equation}\label{eq: large a}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|\gtrsim \delta^{\eps/20} \gtrsim \delta^{\eps/20}  \tilde m^{-1}(\#\mathcal{W}_1)|W|.
\end{equation}

[b0235]
Combining \eqref{secondEstimateRescaledTubes}, \eqref{twoScaleEstimate}, and \eqref{firstEstimatePrismsW} (when $a \leq \delta^{\eps/100}$) or \eqref{eq: large a} (when $a\geq \delta^{\eps/100}$), we conclude that
\begin{equation}\label{volumeBdTrappedInPrisms}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
&\gtrapprox_\delta \delta^{\omega+\eps+O(\eta)- \eps^2/200}\Big(\frac{b}{a}\Big)^{\omega }\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma}\Big(\Big(\frac{\#\tubes}{\#\mathcal{W}_1}\Big)^{1/2}\frac{|T|}{|W|}\Big)^{\sigma}\\
& = \delta^{\omega+\eps-\eps^2/300}\Big(\frac{b}{a}\Big)^{\omega}\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)^{3/2}|W|^{3/2}(\#\tubes)^{-1/2}|T|^{-1}\Big)^{-\sigma}.
\end{split}
\end{equation}

[b0236]
\medskip

[b0238]
Next we consider part (B). We have $\tilde m \lessapprox_\delta \delta^{-\eta}|W|(\#\mathcal{W}) \lessapprox_{\delta} \delta^{-\eta}|W|(\#\mathcal{W}_1)$, and $\tilde\ell\lessapprox_\delta \delta^{-\eta}$. Thus the RHS of \eqref{volumeBdTrappedInPrisms} becomes
\[
\delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\Big((\#\tubes)^{1/2}|T|\Big)^{\sigma}.
\]
This concludes the proof of Proposition \ref{aLLbProp}.


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a230348834e659566]
Theorem \ref{frostmanZero} gives both zero-rate assertions. For $\eps>0$ and $\sigma>0$, whenever the input meets the density and slab tests of Lemma \ref{weakerPropEquivDE} at rate and loss $\eps/2$, that lemma yields the $\cE$ estimate at loss $\eps$ since $\ell\gtrsim1$. Otherwise use the zero-rate theorem. Both assertions hold at all larger rates.


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW a4bda1b1d91229ca8]
Apply Theorem \ref{frostmanZero} at $\sigma=0$ for both stated assertions.


### `new:frostman-zero` (Theorem N3.2) after this entry, in full

[ae115b813ca40c55e]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$.

[NEW ad3fa7fb003cb6d16]
Fix $s>0$ with $A(s)$ as defined in Lemma \ref{frostmanPrismEstimates}. Failure of a fixed power gain gives counterexample sequences of density $\delta^{o(1)}$ and required errors $\delta^{-o(1)}$, by taking the tolerance and lower-bound constant to zero. Bounded scales follow by packing and an average shade. In each original or round chart discard labels below half the mean shade density before applying Lemma \ref{centeredTubeModels}. Its constant label fraction retains the individual density floor and its test comparisons allow the transported models. After a half-incidence refinement repeat the density cutoff. This retains a subpower count and preserves both test margins.

[a1758b77b251d19bb]
Proposition \ref{frostmanSignedGain} supplies both population gains. Given $\xi>0$, $A(s)$ itself improves by a positive power over $\delta^s/F$ whenever the convex Frostman error $F$ or the convex Katz--Tao error $M$ is at least $\delta^{-\xi}$. If $M$ is large, apply the augmentation of Lemma \ref{frostmanPrismEstimates}. Its total tube volume is $\gtrsim\lambda M/L$ and its Frostman error at most $O(L^2/\lambda)$. The entering density loss can be taken arbitrarily small, so this is in the high-population regime at a slightly smaller exponent. If $F$ is large and $M$ is below a sufficiently small inverse power, then $D\asymp M/F$ is in a low-population class and its upper test lies within the tolerance of the low-population gain. Choose the dividing power of $M$ small enough for the latter, and use the high-population result at half that power in the former. Rebalance a half-incidence subshading by dyadic branching loads. At $R=\delta^\nu$ keep a separated grid color by fine incidence. For each occupied cell $B$ and fine tube carrying shade there, associate a radius-$O(\delta)$ tubelet of length comparable to $R$, about the fine axis centered near the cell center. It contains the part of the original shade in the cell; one may extend the short axis beyond an original endpoint. Group the tubelets in relative phase cells at mesh $\delta/R$ in $B$ coordinates. A centered padded representative of common radius $C\delta$ and common length $CR$ contains the assigned short pieces. Keep common dyadic group size and mean shade density by original incidence. Discard mean densities below a smaller power than the entering density first, since a fine tube meets $O(1/R)$ cells. Select the largest shade in each group. The representative density is at least its group mean, and group masses are comparable, so retaining a subpower count of representatives retains a subpower share of original incidence. The representative family can be taken essentially distinct by a constant phase color. Retained original incidences are assigned to the same parent as their representative. Apply Proposition \ref{assignedConvexFactoring} inside each dilated cell to these tubelet models, retaining whole assigned groups. Select one dyadic class of factor sides by assigned incidence, then enlarge to common sides $a,b,L$, with $L\sim R$ and $\delta\lesssim a\le b\lesssim R$. The volume ratios and containment preserve both tests. Keep common representative populations and loads, and a half-overlap conflict color by incidence using Lemma \ref{ellipsoidLem} and the upper test in fixed John dilates. Lemmas \ref{inducedFrostmanShade} and \ref{frostmanPrismEstimates} applied in the factor charts give the local bound for the shaded union $U$
\[
|U\cap B|\gtrapprox_\delta \left(\frac{\delta b}{Ra}\right)^s \sum_{V\text{ in the cell}}|V|.
\]
Indeed the middle scales in the outer and inner estimates are $b/R$ and $\delta/a$. The inner relative error is subpower, and the inverse outer relative error is bounded below by the normalized total volume of factors by their upper convex test. The induced shades are obtained from the representative tubelets in the cell, so the local fine volume is in the original shaded union there. Sum the cell estimates. The factors $\mathcal V$ retain a subpower share of the original tube--cell incidence. Each tube has only $O(R\delta^2)$ shade in a cell; hence there are at least a subpower multiple of $N/R$ pairs.

[a6f6c575763190d05]
Suppose the original tube family is balanced and has small global convex Frostman error $F_0$, and has tube population-volume at least $\delta^{-\xi}$ at every intermediate scale in $[\delta^{1-\nu/2},\delta^{\nu/2}]$ in its uniform centered phase covers. Put $q=b/R$. Work at the nearest suitably larger mesh scales to $a$ and $q$; all constants and volume errors below can be absorbed by taking the logarithmic mesh sufficiently fine. Use the balanced ancestry of the profile input. Axes in $V$ meet a common $O(b)$ ball and have angular spread $O(q)$, so their global endpoint phases differ by $O(b+q)=O(q)$. Packing gives $O(1)$ $q$ parents per box. In each $q$ group shade the actual $a$ parents by their radius-$a$ sections of axial length comparable to $R$ near the assigned boxes. An original short piece inside $V$ has a comparable core on the common tubelet axis, and the $a$ parent differs by $O(a)$ there by true endpoint comparisons. Thus each such section lies in a fixed enlargement of $V$, with the fixed or mesh-width enlargement of its short side allowed. On any one $a$ parent the sections from separated $R$ cells have bounded overlap. Dividing the fine pair count by the balanced fine load gives $\gtrapprox_\delta N_a/R$ distinct $a$-parent--cell pairs. Keep $q$ parents with subpower local density by incidence. Let $D_a=N_a a^2$ and $D_q=N_q q^2$ be the balanced population-volumes, $F_P$ the relative Frostman error of the $a$ parents in a $q$ parent $P$, and $M_P$ their normalized absolute upper error. Balanced upward inheritance gives the same global Frostman bound for the $a$ family. Dividing this global count by the common $a$-population per $q$ parent gives $F_P\lessapprox_\delta F_0D_q$. Also $M_P\gtrsim D_a/D_q$ by the ambient test in the normalized chart. The ratio $a/q\leq R$ is at most $\delta^{\nu/2}$ after fine mesh rounding. If either error is at least $\delta^{-\xi/4}$, use the large convex error gain on the relative $a/q$ tubes. It gives relative volume at least $\gtrapprox_\delta\delta^{-h}(a/q)^s/(F_0D_q)$ with $h$ the relative gain times $\nu/2$. If neither error is large and $D_q\geq\delta^{-\xi/2}$, use the arbitrary-error estimate directly, with denominator $F_P\leq\delta^{-\xi/4}$. After multiplying by $|P|\sim q^2$ and summing in $P$, this gains a power over $(a/q)^s$. When $D_a\geq\delta^{-\xi}$ but $D_q<\delta^{-\xi/2}$, the lower bound on $M_P$ precludes the small-error case. These estimates remain valid with slack for the subpower or sufficiently fine mesh losses. The assigned boxes, enlarged by the mesh-width factors, contain the coarse shades just counted, and a box is charged in only boundedly many $q$ parents. Therefore if either $a$ or $q$ is in the intermediate range, $\sum_V|V|\gtrapprox_\delta\delta^{-h}(a/q)^s$ for some $h>0$. If neither is in the range, then $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$, because always $a\lesssim R$ and $q\gtrsim\delta/R$. All original fine labels incident to a given box are contained in a test of dimensions $O(a/R),O(b/R),O(1)$ by prolonging their short axes. Its volume is $O(|V|/R^3)$. The global Frostman test bounds this box's label count by $O(F_0N|V|/R^3)$. The lower $N/R$ net incidence then yields $\sum_V|V|\gtrapprox_\delta R^2/F_0$. In the first case multiply the lower factor volume bound by $(\delta q/a)^s$ to gain over $\delta^s$. In the other case the resulting volume is at least $\gtrapprox_\delta\delta^{\nu(s+2)}/F_0$. Choose $\nu<s/(10(1+s))$; this again gains over $\delta^s$. Thus the high profile of actual intermediate populations forces a power gain for the normalized problem. Run the Frostman case of Lemma \ref{balancedConvexGaps} with initial density and global error sufficiently small. The short-gap alternative is Theorem \ref{WZThm52}. In a long normalized gap of fine radius $d=\tau/\theta$, the actual middle family has a small global Frostman error. On every intermediate scale $u$ in its core range, at least one surviving $u$ parent has relative error at least a fixed positive power. Writing $F$ for the middle global error and $N_u$ for the parent count, balance and the global test bound every relative error by $\lessapprox_\delta F N_u u^2$. Hence $N_u u^2\gtrapprox_\delta\delta^{-\eta_{j+1}/8}\ge d^{-\eta_{j+1}/8}$ if $\eta_j\ll\eta_{j+1}$. Take $e^\prime<\nu/2$. The profile gain applies inside that gap. Pass their dense parent shades through the other gaps by Lemma \ref{roundDensityProduct}. In relative scales at least $\delta^L$, use an average shade at cost $\delta^{2L}$ times its density, with $L$ below the gain. On smaller scales take the entering losses below $L$ times the relative tolerances. Their arbitrary-error bounds multiply the scale powers to $\delta^s$ and cost only small relative error powers. Choose $\eta_j$ backwards: apply the profile calculation at exponent $\eta_{j+1}/8$, writing its gain as $d^{-h_j}\ge\delta^{-e h_j}$. Take $\eta_j$ small compared to $e h_j/J_0$ and to $e$ times the input tolerance in that calculation. Take $1/M\ll\min_j(\eta_{j+1},e h_j)$, so the gain survives multiplication. This proves $A(s-g)$ for some $g>0$, choosing $g<s/2$. The set of admissible rates is nonempty by one average shade and closed at its infimum by spending half the arbitrary loss above it. Its infimum is therefore zero. The arbitrary-error and uniform shape bounds of Lemma \ref{frostmanPrismEstimates} now give $\cE(\sigma,0)$, hence $\cD(\sigma,0)$ by Definition \ref{defnCDE}.


### `tubeTricotProp` (Proposition 6.3) after this entry, in full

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

[b0290]
{\bf Step 1.}
We begin by regularizing the set $\tubes$. Let $\eta>0$ be a small quantity to be determined below, with $N=1/\eta$ an integer. Define $\delta_i = \delta^{i/N},\ i=1,\ldots, N$. By iterated pigeonholing and replacing $\tubes$ by a $|\log\delta|^{-N}$-refinement, we may suppose that for each $i=1,\ldots,N$ there exists a set $\tubes_{\delta_i}$ of $\delta_i$-tubes that is a balanced partitioning cover of $\tubes_{\delta_{i+1}}$. We will call numbers of the form $\delta_i$ ``admissible scales.'' In particular, for each admissible scale $\delta_i$, we have
\begin{equation}\label{cardTubesTDeltaI}
\#\tubes[T_{\delta_i}]\approx_\delta \frac{\#\tubes\phantom{_{\delta_i}}}{\#\tubes_{\delta_i}}\quad\textrm{for every}\ T_{\delta_i}\in\tubes_{\delta_i}.
\end{equation}

[b0291]
Next we apply  Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_{\delta_i}}$; the output of Proposition \ref{factoringConvexSetsProp} is a $\approx 1$ refinement of $\tubes^{T_{\delta_i}}$ (this induces a $\approx 1$ refinement of $\tubes$ and all sets $\tubes_{\delta_j}$ for $j>i$; observe that \eqref{cardTubesTDeltaI} remains true after this refinement; to simplify notation, we still use $\tubes_{\delta_i}$ and $\tubes$ to denote these refinement) and a set $\mathcal{W}$ of convex subsets of $\RR^3$.  If $|W|\geq\delta^{\zeta_1/2}$, then $\CFC(\tubes^{T_{\delta_i}})\leq\delta^{-\zeta_1/2}$. In this case, we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 1}. If $|W|<\delta^{\zeta_1/2}$, then we say we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 2}.

[b0292]
We now proceed as follows. For each $i=N-1,\ldots,1$, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 1, then we refine $\tubes_{\delta_i}$ to only consist of those $T_{\delta_i}$ for which $\tubes^{T_{\delta_i}}$ are of Type 1; observe that \eqref{cardTubesTDeltaI} remains true after this refinement. We say that $\tubes$ has passed stage $i$. On the other hand, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 2, then we say that $\tubes$ has failed stage $i$.

[b0293]
Suppose that $\tubes$ passes every stage $i = N-1,\ldots, 1$. Then by \eqref{cardTubesTDeltaI} we have that for each $i=1,\ldots,N$, the set $\tubes_{\delta_i}$ (this consists of those $\delta_i$-tubes that survived the refinements described above) is a $\approx_\delta 1$-balanced partitioning cover of $\tubes$. Furthermore, since $\tubes$ passed stage $i$, we have that for each $T_{\delta_i}\in\tubes_{\delta_i}$ we have that $\CFC(\tubes^{T_{\delta_i}})\lessapprox_\delta \delta^{-\zeta_1/2}.$ We conclude that $\tubes$ satisfies the Frostman Convex Wolff Axioms at every scale with error $O(\delta^{-\zeta_1})$, and hence Conclusion (A) of Proposition \ref{tubeTricotProp} holds.

[b0294]
\medskip

[b0295]
\noindent{\bf Step 2.}
Suppose that $\tubes$ fails some stage $i\geq 1$. After pigeonholing and replacing $\tubes_{\delta_i}$ and $\tubes$ by a $\approx_\delta 1$ refinement, we may suppose that there exists $\delta\leq a\leq b\leq 1$ so that for each $T_{\delta_i}\in\tubes_{\delta_i}$, the output of Proposition \ref{factoringConvexSetsProp} applied to $\tubes^{T_{\delta_i}}$ consists of a set $\mathcal{W}_{T_{\delta_i}}$ of $\frac{a}{\delta_i}\times \frac{b}{\delta_i}\times 1$ prisms that forms a $\approx_\delta 1$ balanced cover of $\tubes^{T_{\delta_i}}$, and factors $\tubes^{T_{\delta_i}}$ from above (resp.~below) with respect to the Katz-Tao Convex Wolff Axioms (resp.~Frostman Convex Wolff Axioms) with error $\lessapprox_\delta 1$.

[b0296]
Since the tubes in $\tubes_{\delta_i}$ are essentially distinct, we can further refine $\tubes_{\delta_i}$ by a $\sim 1$ factor so that every pair of distinct tubes  $T_{\delta_i},T_{\delta_i}'\in \tubes_{\delta_i}$ that intersect must satisfy $\angle\big(\dir(T_{\delta_i}),\ \dir(T_{\delta_i}')\big)\geq 100\delta_i$, so in particular we have
\begin{equation}\label{smallDiameterIntersectingRhoiTubes}
\operatorname{diam}(2T_{\delta_i}\cap 2T_{\delta_i}')\leq \frac{1}{2}.
\end{equation}

[b0297]
Define
\[
\mathcal{W}=\bigsqcup_{T_{\delta_i}\in\tubes_{\delta_i}}\phi_{T_{\delta_i}}^{-1}\big(\mathcal{W}_{T_{\delta_i}}\big).
\]
Then $\mathcal{W}$ is a collection of convex sets, each of which is comparable to a $a\times b\times 1$ prism. Recall that since $\tubes$ failed stage $i$, we have that the prisms in $\mathcal{W}$ are substantially smaller than the tubes in $\tubes_{\delta_i}$; specifically, we have
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim \delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

[b0298]
We claim that the convex sets in $\mathcal{W}$ are essentially distinct. To verify this claim, we argue as follows. Every pair of convex sets $W,W'$ from the same set $\mathcal{W}_{T_{\delta_i}}$ are essentially distinct. On the other hand, if $W\in \mathcal{W}_{T_{\delta_i}}$ and $W'\in \mathcal{W}_{T_{\delta_i}'}$ for distinct tubes $T_{\delta_i}$ and $T_{\delta_i}'$, then $\diam(W\cap W') \leq \diam(T_{\delta_i}\cap T_{\delta_i}')\leq \frac{1}{2}$ by \eqref{smallDiameterIntersectingRhoiTubes}, from which it follows that $W$ and $W'$ are essentially distinct.

[b0299]
Since $\mathcal{W}$ is a $\approx_\delta 1$ balanced cover of $\tubes$, and $\CFC(\tubes)\lessapprox_\delta\delta^{-\eta}$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), we have $\CFC(\mathcal{W})\lessapprox_\delta\delta^{-\eta}$; we will select $\eta>0$ sufficiently small so that $\CFC(\mathcal{W})\lesssim\delta^{-\zeta_3}$.

[b0300]
\medskip

[b0301]
\noindent{\bf Step 3.} Suppose that the prisms in $\mathcal{W}$ are flat, in the sense that $a\leq\delta^{\zeta_2/100}b$. Our task is to show that $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.

[b0302]
Each $W\in\mathcal{W}$ came from some set $\mathcal{W}_{T_{\delta_i}}$. We claim that if $W'\in\mathcal{W}$ satisfies $W'\subset N_{b}(W)$, then we must have that $W'$ came from the same set $\mathcal{W}_{T_{\delta_i}}$, i.e.
\begin{equation}\label{allWPrimeComeFromSameTube}
\mathcal{W}[N_{b}(W)] = (\mathcal{W}[T_{\delta_i}] )[N_b(W)]=\phi_{T_{\delta_i}}^{-1}(\mathcal{W}_{T_{\delta_i}})[N_{b}(W)].
\end{equation}
To verify this claim, we argue by contradiction: suppose instead that $W'$ came from a distinct tube $T_{\delta_i}'$, then we would have  $W'\subset N_{b}(W) \cap T_{\delta_i}' \subset 2T_{\delta_i}\cap T_{\delta_i}',$ and in particular the latter set would have diameter $\geq 1$. But this is forbidden by \eqref{smallDiameterIntersectingRhoiTubes}.

[b0303]
\eqref{allWPrimeComeFromSameTube} implies that
\[
\CKT\big(\mathcal{W}[N_{b}(W)]\big) = \CKT\big( (\mathcal{W}[T_{\delta_i}])[N_{b}(W)] \big) \leq \CKT(\mathcal{W}_{T_{\rho_i}})\lessapprox_\delta 1.
\]
Thus $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.

[b0304]
\medskip

[b0305]
\noindent{\bf Step 4.}
Now we consider the case where the prisms in $\mathcal{W}$ are not flat, in the sense that $a> \delta^{\zeta_2/100}b$. Define $\tau$ to be the smallest admissible scale greater than or equal to $b$. Since at most $O( (b/a)^3)$ essentially distinct $a\times b\times 1$ prisms can fit inside a $b$-tube, and at most $O(\delta^{-4/N})=O(\delta^{-4\eta})$ essentially distinct $b$-tubes can fit inside a $\tau$-tube, we have that $\mathcal{W}[T_\tau]\lesssim \delta^{-4\eta}(b/a)^3\lesssim \delta^{-4\zeta_2/100}$ for every $\tau$-tube $T_{\tau}$ (for the last inequality we select $\eta\leq \zeta_2/400$). After pigeonholing $\tubes,\mathcal{W}$, and $\tubes_\tau$, we may suppose that $\tubes_\tau$ is a balanced partitioning cover of $\mathcal{W}$. We have
\begin{equation}\label{almostEqualCardBd}
1\leq \#\mathcal{W}[T_{\tau}]\lesssim\delta^{-4\zeta_2/100}\quad\textrm{for each}\ T_{\tau}\in\tubes_\tau.
\end{equation}
Since $\CFC(\tubes[W])\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, we conclude from \eqref{almostEqualCardBd} that $\CFC(\tubes[T_\tau])\lessapprox_\delta \delta^{-4\zeta_2/100}$ for each $T_\tau\in\tubes_\tau$; this gives us Conclusion (B.i).

[b0306]
At this point, we have correctly identified the scale $\tau$ from Conclusion (B) of Proposition \ref{tubeTricotProp}. What about the scale $\rho$? One candidate is $\delta_i$; by \eqref{WMuchSmallerThanTauDeltaI} we have $\tau\lesssim \delta^{\zeta_1/4-2\zeta_2/100}\delta_i\leq \delta^{\zeta_1/5}\delta_i$, as specified in Conclusion (B).

[b0307]
The scale $\delta_i$ satisfies some of the required properties of Conclusion (B). Recall that for each $T_{\delta_i}\in\tubes_{\delta_i}$, we have $\CKT(\mathcal{W}[T_{\delta_i}])\lessapprox_\delta 1$. Since $|T_\tau|=(b/a)|W|\leq \delta^{-\zeta_2/100}|W|$, by \eqref{almostEqualCardBd} we have
\begin{equation}\label{goodKatzTaoBoundTauInsideRhoI}
\CKT\big(\tubes_\tau[T_{\delta_i}]\big)\leq \delta^{-5\zeta_2/100}\quad\textrm{for each}\ T_{\delta_i}\in\tubes_{\delta_i}.
\end{equation}
This is half of Conclusion (B.ii). If $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{100\eta}(\delta_i/\tau)^2$ (in fact a weaker estimate $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{\zeta_2} (\delta_i/\tau)^2$ suffices), then after a refinement, $\tubes_{\delta_i}$ satisfies Conclusion (B.ii). Conclusion (B.iii) then follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), and we are done.

[NEW abdd7510d683c00ac]
In the remaining case adjoin the radius-one root containing the mesh and let $\rho$ be the first admissible radius with normalized load $(\#\tubes_\tau/\#\tubes_\rho)(\tau/\rho)^2$ at least $\delta^{100\eta}$. Such a radius exists by the upward Frostman test at the root. Across one mesh step the normalized load increases by at most $O(\delta^{-4\eta})$, since phase packing bounds the number of preceding tubes per parent. Hence
\begin{equation}\label{minimalCoverOfTubesByRho}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2\le\#\tubes_\tau/\#\tubes_\rho\le\delta^{50\eta}(\rho/\tau)^2.
\end{equation}

[b0310]
Suppose for the moment that there exists a $\gtrapprox_{\delta} 1$-refinement of $\tubes_{\tau}$ (abusing notation, we will continue to call this set $\tubes_\tau$) such that
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC\big(\tubes_\tau^{T_{\rho}}\big)\leq \delta^{-\zeta_2/2}\quad\textrm{for at least half of the tubes}\ T_{\rho}\in\tubes_{\rho}.
\end{equation}
Then \eqref{minimalCoverOfTubesByRhoUpperLower} plus \eqref{goodFrostmanBoundTauInsideRho} implies that Conclusion (B.ii) holds, and Conclusion (B.iii) follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards). Thus if \eqref{goodFrostmanBoundTauInsideRho} is true, then Conclusion (B) of Proposition \ref{tubeTricotProp} holds, and we are done.

[b0311]
\medskip

[b0312]
\noindent{\bf Step 5.} We claim that either \eqref{goodFrostmanBoundTauInsideRho} holds (and we are done, as discussed in the previous step), or else Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[b0313]
We will verify this claim as follows. Suppose that \eqref{goodFrostmanBoundTauInsideRho} fails.
Applying Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_\rho}$ and then undoing the scaling $\phi_{T_\rho}$, we obtain a refinement of $\tubes[T_\rho]$ (abusing notation, we will continue to call this set $\tubes[T_\rho]$), and a set $\mathcal{U}_{T_\rho}$ of $s\times t\times 1$ prisms contained in $T_\rho$ (so in particular $t\leq\rho$) that factors $\tubes[T_\rho]$ from below with respect to the Frostman Convex Wolff axioms with error $\lessapprox_\delta 1$ and each $T\in \tubes[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$.

[b0314]
Pigeonhole and refine $\tubes_{\rho}$ to consist of those tubes $T_{\rho}$ for which  $\CFC\big(\tubes_\tau^{T_{\rho}}\big)>\delta^{-\zeta_2/2}$  (such a refinement exists because \eqref{goodFrostmanBoundTauInsideRho} fails) and the corresponding sets $\mathcal{U}_{T_{\rho}}$  are comparable to $s\times t\times 1$ prisms for a common pair of numbers $(s,t)$.  In particular, this implies
\begin{equation}\label{ULessapproxBd}
|U|\lessapprox_\delta \delta^{\zeta_2/2}|T_\rho|.
\end{equation}
(C.f.~\eqref{WMuchSmallerThanTauDeltaI} when $s\geq \tau$. When $s\leq \tau$, this is true because $\tau \lesssim \delta^{\zeta_1/5}\delta_i\leq \delta^{\zeta_1/5}\rho$).

[b0315]
Suppose for the moment that $s\geq \tau$.  Then $\CFC(\tubes_{\tau}^U)\lessapprox_{\delta} 1$ by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards).   By \eqref{minimalCoverOfTubesByRhoUpperLower} and our hypothesis that $\CFC(\tubes_{\tau}^{T_{\rho}}) > \delta^{-\zeta_2/2}$, we have
\begin{equation}\label{eq: CKTtubestauTrho}
	 \CKT(\tubes_{\tau}[T_{\rho}]) \geq \delta^{-\zeta_2/2+100\eta}.
\end{equation} We conclude that  by Item ii) of Proposition~\ref{factoringConvexSetsProp},
\[
\#(\tubes[T_\rho])[U]\gtrapprox_{\delta} \CKT(\tubes[T_\rho]) \Big(\frac{|U|}{|T|}\Big) \quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\]
Since $s\geq \tau$ and $\tau$ is an admissible scale, we have
\[
\CKT(\tubes[T_\rho]) \gtrapprox_{\delta} \frac{\#\tubes}{\#\tubes_\tau} \frac{|T|}{|T_\tau|} \CKT(\tubes_\tau[T_\rho]),
\]
and so
\begin{equation}\label{numberOfTTauInWPrime}
\#(\tubes_\tau[T_\rho])[U] \gtrapprox_\delta
\CKT\big(\tubes_\tau[T_{\rho}]\big)\Big(\frac{|U|}{|T_{\tau}|}\Big)
\geq \delta^{-\zeta_2/2+100\eta}\Big(\frac{|U|}{|T_{\tau}|}\Big)\quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\end{equation}

[b0316]
\noindent We will show that
\begin{equation}\label{sSmall}
s<\delta^{\zeta_2/100}t.
\end{equation}
To verify \eqref{sSmall}, suppose to the contrary that $s\geq\delta^{\zeta_2/100}t$; we will obtain a contradiction. If $s\geq\delta^{\zeta_2/100}t$ then  $t\leq \delta^{\zeta_2/4}\rho$.  By \eqref{numberOfTTauInWPrime} and the fact that each tube in $\tubes_{\tau}[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$, we have
\[
\# \mathcal{U}_{T_\rho}  \lessapprox_{\delta} \frac{ \#\tubes_{\tau}[T_{\rho}]}{\inf_{U\in \mathcal{U}_{T_\rho}}\#(\tubes_{\tau}[T_{\rho}])[U]}\lessapprox_\delta \delta^{\zeta_2/2-100\eta}  (\#\tubes_\tau[T_\rho])\frac{|T_{\tau}|}{|U|}\leq \delta^{\frac{48}{100}\zeta_2}(\#\tubes_\tau[T_\rho])\big(\frac{\tau}{t}\big)^2,
\]
and thus if $t'$ is the smallest admissible scale greater than or equal to $t$, then
\begin{equation}\label{lotsOfTauInsideTPrime}
\#\tubes_{t'} \leq \# \Big( \bigcup_{T_\rho\in\tubes_\rho}\mathcal{U}_{T_\rho}\Big) \lessapprox_\delta  \delta^{\frac{48}{100}\zeta_2}(\#\tubes_\tau)\big(\frac{\tau}{t}\big)^2\leq \delta^{\frac{47}{100}\zeta_2}(\#\tubes_\tau)\big(\frac{\tau}{t'}\big)^2.
\end{equation}
From \eqref{lotsOfTauInsideTPrime} we see that $t'\geq\delta_i$ --- if not, then there would exist a $t'$-tube $T_{t'}$ with $\#\tubes_\tau[T_{t'}]\gtrapprox_\delta \delta^{-\frac{47}{100}\zeta_2}\frac{|T_{t'}|}{|T_{\tau}|}$, and this $t'$-tube would be contained in some $\delta_i$-tube; but this violates \eqref{goodKatzTaoBoundTauInsideRhoI}.

[b0317]
Comparing \eqref{lotsOfTauInsideTPrime} and \eqref{minimalCoverOfTubesByRho}, we see that $t' \in [t, \delta^{\zeta_2/5}\rho] \subset [\delta_i, \delta^{\zeta_2/5}\rho]$ is an admissible scale that satisfies \eqref{minimalCoverOfTubesByRhoUpperLower}. But this contradicts the assumption that $\rho$ was the minimal such scale. We conclude that \eqref{sSmall} must hold.

[b0318]
When \eqref{sSmall} holds,  we are  in precisely the same situation as the beginning of Step 3:
The set of flat (recall \eqref{sSmall}) prisms $\mathcal{U} = \bigcup_{T_\rho\in\tubes_\rho}\mathcal{U}_{T_\rho}$ plays the role of $\mathcal{W}$, and the set of essentially distinct $\rho$-tubes $\tubes_\rho$ plays the role of $\tubes_{\delta_i}$. An identical argument with the same numerology (up to harmless $\delta^{\eta}$ factors) shows that Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[b0319]
Now suppose \eqref{sSmall} does not hold, so $\delta^{\zeta_2/100}t\leq s<\tau$.  If $s \geq \tau \delta^{\zeta_2/20}$, then together with $s\geq \delta^{\zeta_2/100}t$,
 \[
 \CKT(\tubes_\tau[T_\rho]) \leq \delta^{-\zeta_2/4} \CKT(\mathcal{U}_{T_\rho}) \lessapprox_{\delta} \delta^{-\zeta_2/4},
 \]
 which is a contradiction to \eqref{eq: CKTtubestauTrho}.  So we may assume $ s\leq \tau\delta^{\zeta_2/20}$ and $s\geq \delta^{\zeta_2/100}t$, and  we are in the same situation as the beginning of Step 4 with $(s,t)$ in place of $(a,b)$, $\mathcal{U}$ in place of $\mathcal{W}$, and $\tubes_\rho$ in place of $\tubes_{\delta_i}$. However, we have the additional condition that  $s/\rho \leq \delta^{\zeta_2/20} \tau/\delta_i$; this means that the prisms in $\mathcal{U}$ are substantially flatter than the prisms in $\mathcal{W}$. We return to the beginning of Step 4 and repeat the argument; we iterate this process until either Conclusion (B) or Conclusion (C) holds; this must occur after at most $20/\zeta_2$ iterations. Note that each iteration of this process induces a $\approx_\delta 1$ refinement of $\tubes$, etc.~but since this process repeats at most $20/\zeta_2$ times, this refinement is harmless.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a24800a803f6ba37d]
Theorem \ref{frostmanZero} gives $\cD(1/2,0)$.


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

[NEW a26de82bd82bc1b8e]
Apply $\cD(\boldsymbol\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\boldsymbol\omega/2$, using its tolerance for the entering tests and shade density. This gives (A) with $\alpha=\boldsymbol\omega/2$.


### `PropALLbPropGen` (Proposition 5.2) after this entry, in full

[b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

[NEW af24d26583578783c]
Use $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} with loss $\eps$. The additional factors cost only a fixed constant since $(\delta b/a)^\omega\le1$ and the nonempty local families give $\ell^{\prime}\gtrsim1$ by the ambient slab test.


### `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1) after this entry, in full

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

[NEW ac29d007749d3ed6f]
Apply $\cD(\boldsymbol\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\boldsymbol\omega/2$. The original entering tests and shade density meet its tolerance. This gives (A) with $\alpha=\boldsymbol\omega/2$.


## Obligations

### O-proof:new:zero-rate-weak-tube

Is the proof of the new unit `new:zero-rate-weak-tube` (operation above) a complete and correct proof of its statement?

### O-patch:aLLbProp

Is the proof of `aLLbProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:small-kt-slab-inflation

Is the proof of the new unit `new:small-kt-slab-inflation` (operation above) a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:new:frostman-zero

Is the proof of `new:frostman-zero` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:tubeTricotProp

Is the proof of `tubeTricotProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:PropALLbPropGen

Is the proof of `PropALLbPropGen` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:replaceGrainsWLongerEnsureLargeC

Is the proof of `replaceGrainsWLongerEnsureLargeC` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:twoScaleEstimate@b0232

The kept passage below (block b0232 of `aLLbProp`) refers to `twoScaleEstimate`. That label was defined by text this entry removes and is now defined by the new block afeadcf26bb891a4a of `aLLbProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `twoScaleEstimate`:

[REMOVED b0228]
\noindent {\bf Step 3.} For each $W\in\mathcal{W}_1$, define the shading
\[
\tilde Y_1(W) = W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big).
\]
By \eqref{densityRho}, we have
\begin{equation}\label{twoScaleEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \lambda \Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|.
\end{equation}

New text of `twoScaleEstimate`:

[NEW afeadcf26bb891a4a]
\noindent{\bf Step 3.} Apply Lemma \ref{inducedFrostmanShade} separately within each $W$ to its retained fine labels and local relative test. This gives a shade $\tilde Y_1(W)$ of density $\gtrapprox_\delta\delta^{O(\eta)}$ within $O(a)$ of the retained fine points. Balls of a sufficiently large fixed multiple of radius $a$ centered on these shades contain an $a$-ball witnessing \eqref{densityRho}. Integrating this original union density and exchanging the order gives
\begin{equation}\label{twoScaleEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\gtrsim\lambda\Big|\bigcup_{W\in\mathcal W_1}\tilde Y_1(W)\Big|.
\end{equation}

Kept passage:

[b0232]
\noindent {\bf Step 4.}
It remains to estimate the RHS of \eqref{twoScaleEstimate}.
 We first consider the case where $a\leq\delta^{\eps/100}$.
In this case, $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $a^{O(\eta/\eps)}$ dense. If $\eta$ is selected sufficiently small depending on $\eps$, then we can apply the estimate $\cF(\sigma,\omega)$ to conclude that
\begin{equation}\label{firstEstimatePrismsW}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|  \geq \kappa_\eps a^{\eps/2} b^\omega \tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $\tilde m = \CKT(\mathcal{W}_1)$ and $\tilde\ell = \FS(\mathcal{W}_1).$  Note that the estimate $\cF(\sigma,\omega)$ involves the additional term ``$D$'' defined in \eqref{defnOfD}. However, we claim that both both Parts (A) and (B) of Proposition \ref{aLLbProp}, we have
\begin{equation}\label{DNotTooBigClaim}
D\lesssim\delta^{-\eta}.
\end{equation}


### O-ref:secondEstimateRescaledTubes@b0235

The kept passage below (block b0235 of `aLLbProp`) refers to `secondEstimateRescaledTubes`. That label was defined by text this entry removes and is now defined by the new block a32b6c1107d4c20c9 of `aLLbProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `secondEstimateRescaledTubes`:

[REMOVED b0226]
Since $\CFC(\tubes^W)\lessapprox_\delta \delta^{-O(\eta)}$, we have that $m_W\lessapprox_\delta \delta^{-O(\eta)}|T^W|(\#\tubes^W)$, and thus \eqref{firstEstimateRescaledTubes} allows us to estimate the density $\lambda$ (recall that $\lambda$ was defined in \eqref{densityRho}):
\begin{equation}\label{secondEstimateRescaledTubes}
\lambda \geq \Big| \bigcup_{T^W \in \tubes^W}Y^W(T^W)\Big| \gtrapprox_\delta \kappa_\eps \big( \frac{ \delta}{b}\big)^{\eps/2} \delta^{O(\eta)} \big(\frac{\delta}{a}\big)^\omega
\Big((\#\tubes^W)^{1/2}|T^W|\Big)^{\sigma}.
\end{equation}
Note that Inequality \eqref{secondEstimateRescaledTubes} is currently only valid when $b\geq\delta^{1-\eps/100}$. Next we consider the case where $b<\delta^{1-\eps/100}$, so each $T^W\in\tubes_1^W$ has dimensions comparable to $d_1 \times d_2 \times 1$ for some $1\geq d_2\geq d_1 \geq\delta^{\eps/100}$. This is true because \[
\lambda \geq
|Y^W(T^W)| \geq \delta^{O(\eta)} |T^W|\geq \delta^{\eps/50 + O(\eta)}\geq \delta^{\eps/10}.
\]

New text of `secondEstimateRescaledTubes`:

[NEW a32b6c1107d4c20c9]
Write $n_W=\#\tubes_1[W]$. Partition directions by a dominant coordinate of the fine axes in the frame of $W$. That coordinate has width comparable to one, and the other two widths have product $\sim ab$. Intercepts on two fixed sections normal to this coordinate each lie in rectangles of area $O(ab)$ by the coordinate ranges on the unit segments. Meshes of width $c\delta$ for these intercepts and a sufficiently short constant mesh for axial midpoints force half-overlap within each cell. Thus $n_W\lesssim(ab/\delta^2)^2$ and $n_W^{1/2}|T^W|\lesssim1$. By \eqref{densityRho} and $(\delta/a)^\omega\le1$, both regimes give
\begin{equation}\label{secondEstimateRescaledTubes}
\lambda\gtrsim\delta^{\eps/4}(\delta/a)^\omega(n_W^{1/2}|T^W|)^\sigma
\end{equation}
for sufficiently small $\eta$, absorbing the subpower losses.

Kept passage:

[b0235]
Combining \eqref{secondEstimateRescaledTubes}, \eqref{twoScaleEstimate}, and \eqref{firstEstimatePrismsW} (when $a \leq \delta^{\eps/100}$) or \eqref{eq: large a} (when $a\geq \delta^{\eps/100}$), we conclude that
\begin{equation}\label{volumeBdTrappedInPrisms}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
&\gtrapprox_\delta \delta^{\omega+\eps+O(\eta)- \eps^2/200}\Big(\frac{b}{a}\Big)^{\omega }\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma}\Big(\Big(\frac{\#\tubes}{\#\mathcal{W}_1}\Big)^{1/2}\frac{|T|}{|W|}\Big)^{\sigma}\\
& = \delta^{\omega+\eps-\eps^2/300}\Big(\frac{b}{a}\Big)^{\omega}\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)^{3/2}|W|^{3/2}(\#\tubes)^{-1/2}|T|^{-1}\Big)^{-\sigma}.
\end{split}
\end{equation}


### O-ref:twoScaleEstimate@b0235

The kept passage below (block b0235 of `aLLbProp`) refers to `twoScaleEstimate`. That label was defined by text this entry removes and is now defined by the new block afeadcf26bb891a4a of `aLLbProp`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `twoScaleEstimate`: printed under the first obligation for this label.)

Kept passage:

[b0235]
Combining \eqref{secondEstimateRescaledTubes}, \eqref{twoScaleEstimate}, and \eqref{firstEstimatePrismsW} (when $a \leq \delta^{\eps/100}$) or \eqref{eq: large a} (when $a\geq \delta^{\eps/100}$), we conclude that
\begin{equation}\label{volumeBdTrappedInPrisms}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
&\gtrapprox_\delta \delta^{\omega+\eps+O(\eta)- \eps^2/200}\Big(\frac{b}{a}\Big)^{\omega }\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma}\Big(\Big(\frac{\#\tubes}{\#\mathcal{W}_1}\Big)^{1/2}\frac{|T|}{|W|}\Big)^{\sigma}\\
& = \delta^{\omega+\eps-\eps^2/300}\Big(\frac{b}{a}\Big)^{\omega}\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)^{3/2}|W|^{3/2}(\#\tubes)^{-1/2}|T|^{-1}\Big)^{-\sigma}.
\end{split}
\end{equation}


### O-ref:betterBoundPlanks@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `betterBoundPlanks`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `betterBoundPlanks`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `inflateTubesToSlabsLem`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `inflateTubesToSlabsLem`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0251

The kept passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.


### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block ada5d72b00c3e8385 of `new:zero-rate-weak-tube`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW ada5d72b00c3e8385]
\label{weakerPropEquivDE}
For every $0<\sigma\le2/3$, $\TcE(\sigma,0)$ holds.

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:minimalCoverOfTubesByRhoUpperLower@b0310

The kept passage below (block b0310 of `tubeTricotProp`) refers to `minimalCoverOfTubesByRhoUpperLower`. That label was defined by text this entry removes and is now defined by the new block abdd7510d683c00ac of `tubeTricotProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `minimalCoverOfTubesByRhoUpperLower`:

[REMOVED b0309]
In particular, for this choice of $\rho$ we have
\begin{equation}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2 \leq \frac{\#\tubes_\tau}{\#\tubes_\rho} \leq \delta^{50\eta}(\rho/\tau)^2,
\end{equation}
since if the RHS of \eqref{minimalCoverOfTubesByRhoUpperLower} failed, then \eqref{minimalCoverOfTubesByRho} would hold for a smaller admissible scale, which would contradict the minimality of $\rho$.

New text of `minimalCoverOfTubesByRhoUpperLower`:

[NEW abdd7510d683c00ac]
In the remaining case adjoin the radius-one root containing the mesh and let $\rho$ be the first admissible radius with normalized load $(\#\tubes_\tau/\#\tubes_\rho)(\tau/\rho)^2$ at least $\delta^{100\eta}$. Such a radius exists by the upward Frostman test at the root. Across one mesh step the normalized load increases by at most $O(\delta^{-4\eta})$, since phase packing bounds the number of preceding tubes per parent. Hence
\begin{equation}\label{minimalCoverOfTubesByRho}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2\le\#\tubes_\tau/\#\tubes_\rho\le\delta^{50\eta}(\rho/\tau)^2.
\end{equation}

Kept passage:

[b0310]
Suppose for the moment that there exists a $\gtrapprox_{\delta} 1$-refinement of $\tubes_{\tau}$ (abusing notation, we will continue to call this set $\tubes_\tau$) such that
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC\big(\tubes_\tau^{T_{\rho}}\big)\leq \delta^{-\zeta_2/2}\quad\textrm{for at least half of the tubes}\ T_{\rho}\in\tubes_{\rho}.
\end{equation}
Then \eqref{minimalCoverOfTubesByRhoUpperLower} plus \eqref{goodFrostmanBoundTauInsideRho} implies that Conclusion (B.ii) holds, and Conclusion (B.iii) follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards). Thus if \eqref{goodFrostmanBoundTauInsideRho} is true, then Conclusion (B) of Proposition \ref{tubeTricotProp} holds, and we are done.


### O-ref:minimalCoverOfTubesByRhoUpperLower@b0315

The kept passage below (block b0315 of `tubeTricotProp`) refers to `minimalCoverOfTubesByRhoUpperLower`. That label was defined by text this entry removes and is now defined by the new block abdd7510d683c00ac of `tubeTricotProp`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `minimalCoverOfTubesByRhoUpperLower`: printed under the first obligation for this label.)

Kept passage:

[b0315]
Suppose for the moment that $s\geq \tau$.  Then $\CFC(\tubes_{\tau}^U)\lessapprox_{\delta} 1$ by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards).   By \eqref{minimalCoverOfTubesByRhoUpperLower} and our hypothesis that $\CFC(\tubes_{\tau}^{T_{\rho}}) > \delta^{-\zeta_2/2}$, we have
\begin{equation}\label{eq: CKTtubestauTrho}
	 \CKT(\tubes_{\tau}[T_{\rho}]) \geq \delta^{-\zeta_2/2+100\eta}.
\end{equation} We conclude that  by Item ii) of Proposition~\ref{factoringConvexSetsProp},
\[
\#(\tubes[T_\rho])[U]\gtrapprox_{\delta} \CKT(\tubes[T_\rho]) \Big(\frac{|U|}{|T|}\Big) \quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\]
Since $s\geq \tau$ and $\tau$ is an admissible scale, we have
\[
\CKT(\tubes[T_\rho]) \gtrapprox_{\delta} \frac{\#\tubes}{\#\tubes_\tau} \frac{|T|}{|T_\tau|} \CKT(\tubes_\tau[T_\rho]),
\]
and so
\begin{equation}\label{numberOfTTauInWPrime}
\#(\tubes_\tau[T_\rho])[U] \gtrapprox_\delta
\CKT\big(\tubes_\tau[T_{\rho}]\big)\Big(\frac{|U|}{|T_{\tau}|}\Big)
\geq \delta^{-\zeta_2/2+100\eta}\Big(\frac{|U|}{|T_{\tau}|}\Big)\quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\end{equation}


### O-ref:minimalCoverOfTubesByRho@b0317

The kept passage below (block b0317 of `tubeTricotProp`) refers to `minimalCoverOfTubesByRho`. That label was defined by text this entry removes and is now defined by the new block abdd7510d683c00ac of `tubeTricotProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `minimalCoverOfTubesByRho`:

[REMOVED b0308]
Suppose instead that $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}< \delta^{100\eta}(\delta_i/\tau)^2$. Let $\rho$ be the minimum of all admissible scales in $[\delta_i,1]$ for which
\begin{equation}\label{minimalCoverOfTubesByRho}
\frac{\#\tubes_\tau}{\#\tubes_\rho}\geq \delta^{100\eta}(\rho/\tau)^2.
\end{equation}
Such a choice of $\rho\in[\rho_i,1]$ must exist, since $\CFC(\tubes_{\tau})\lessapprox_\delta \delta^{-\eta},$ and hence $\#\tubes_{\tau}\gtrapprox_\delta\delta^\eta\tau^{-2},$ from which it follows that $\rho=1$ satisfies \eqref{minimalCoverOfTubesByRho} and hence $\rho=1$ is a valid candidate.

New text of `minimalCoverOfTubesByRho`:

[NEW abdd7510d683c00ac]
In the remaining case adjoin the radius-one root containing the mesh and let $\rho$ be the first admissible radius with normalized load $(\#\tubes_\tau/\#\tubes_\rho)(\tau/\rho)^2$ at least $\delta^{100\eta}$. Such a radius exists by the upward Frostman test at the root. Across one mesh step the normalized load increases by at most $O(\delta^{-4\eta})$, since phase packing bounds the number of preceding tubes per parent. Hence
\begin{equation}\label{minimalCoverOfTubesByRho}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2\le\#\tubes_\tau/\#\tubes_\rho\le\delta^{50\eta}(\rho/\tau)^2.
\end{equation}

Kept passage:

[b0317]
Comparing \eqref{lotsOfTauInsideTPrime} and \eqref{minimalCoverOfTubesByRho}, we see that $t' \in [t, \delta^{\zeta_2/5}\rho] \subset [\delta_i, \delta^{\zeta_2/5}\rho]$ is an admissible scale that satisfies \eqref{minimalCoverOfTubesByRhoUpperLower}. But this contradicts the assumption that $\rho$ was the minimal such scale. We conclude that \eqref{sSmall} must hold.


### O-ref:minimalCoverOfTubesByRhoUpperLower@b0317

The kept passage below (block b0317 of `tubeTricotProp`) refers to `minimalCoverOfTubesByRhoUpperLower`. That label was defined by text this entry removes and is now defined by the new block abdd7510d683c00ac of `tubeTricotProp`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `minimalCoverOfTubesByRhoUpperLower`: printed under the first obligation for this label.)

Kept passage:

[b0317]
Comparing \eqref{lotsOfTauInsideTPrime} and \eqref{minimalCoverOfTubesByRho}, we see that $t' \in [t, \delta^{\zeta_2/5}\rho] \subset [\delta_i, \delta^{\zeta_2/5}\rho]$ is an admissible scale that satisfies \eqref{minimalCoverOfTubesByRhoUpperLower}. But this contradicts the assumption that $\rho$ was the minimal such scale. We conclude that \eqref{sSmall} must hold.


### O-ref:inflateTubesToSlabsLem@b0372

The kept passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`centeredTubeModels` is defined in block a2ef5f51072016310 of `new:centered-phase-mesh` (Lemma N1.9), statement:

[a2ef5f51072016310]
\label{centeredTubeModels}
\label{balancedPhaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors and the Frostman slab error increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

`defnOfD` is defined in block b0146 of `frame:5` (Section 5), fixed:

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

`ellipsoidLem` is defined in block a58138387cf7ff99c of `new:positive-slices` (Lemma N1.8), statement:

[a58138387cf7ff99c]
\label{ellipsoidLem}
Let $U\subset\RR^n$ be convex with $0<|U|<\infty$, let $H$ be a hyperplane, and let $s>0$. If $|U\cap N_s(H)|=t|U|$ for $t>0$, then $U\subset N_{C_ns/t}(H)$.

`frostmanPrismEstimates` is defined in block a37f288a7d3ab255a of `new:frostman-prism-estimates` (Lemma N2.3), statement:

[a37f288a7d3ab255a]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense essentially distinct family of bodies with John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

`frostmanZero` is defined in block ae115b813ca40c55e of `new:frostman-zero` (Theorem N3.2), statement:

[ae115b813ca40c55e]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$.

`inducedFrostmanShade` is defined in block adf64b8ba4af120d5 of `new:induced-shades` (Lemma N2.2), statement:

[adf64b8ba4af120d5]
\label{inducedFrostmanShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundDensityProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.

## Statements the kept paragraphs of the patched proofs cite

`factoringConvexSetsProp`, block b0076 of `factoringConvexSetsProp` (Proposition 4.6):

[b0076]
\begin{prop}\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a finite set of congruent convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. Let $K = 100^n e^{100 \sqrt{\log(\delta^{-1} \# \mathcal{U})}}$ (the exact shape of $K$ is not important; what matters is that if $\#\mathcal{U}\leq\delta^{-100}$, then $K\lessapprox_\delta 1$).

Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^n$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced, $K$-almost partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate}
\end{prop}

`WZThm52`, block b0257 of `WZThm52` (Theorem 6.2):

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`aLLbProp`, block b0138 of `aLLbProp` (Proposition 5.1):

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
