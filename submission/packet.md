# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Actual tube covers and separated direction lists
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 76980ae2cee7f3ea56567974e6aa58a4f9741dca26bc78ac49b26b64cb7251f3 (depth 3), 2587 lines, 48 pages
- resulting state: 21ef9b3b05ff0ba7736a27b0f42b284d1d6bec80f0a712b3d73ba7c03f8fdd5c (depth 4), 2267 lines, 42 pages
- cut: 320 lines (an entry must cut at least 54, one page)
- obligations: 22

## Operations

### Operation 1: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Unused.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 2: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Unused.

Removed: the statement below and its 18 proof blocks (130 lines).

[REMOVED b0138]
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


### Operation 3: patch `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Use the zero rate.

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


### Operation 4: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Balance physical fibers.

Removed by this operation (2 blocks):

[REMOVED b0291]
Next we apply  Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_{\delta_i}}$; the output of Proposition \ref{factoringConvexSetsProp} is a $\approx 1$ refinement of $\tubes^{T_{\delta_i}}$ (this induces a $\approx 1$ refinement of $\tubes$ and all sets $\tubes_{\delta_j}$ for $j>i$; observe that \eqref{cardTubesTDeltaI} remains true after this refinement; to simplify notation, we still use $\tubes_{\delta_i}$ and $\tubes$ to denote these refinement) and a set $\mathcal{W}$ of convex subsets of $\RR^3$.  If $|W|\geq\delta^{\zeta_1/2}$, then $\CFC(\tubes^{T_{\delta_i}})\leq\delta^{-\zeta_1/2}$. In this case, we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 1}. If $|W|<\delta^{\zeta_1/2}$, then we say we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 2}.

[REMOVED b0292]
We now proceed as follows. For each $i=N-1,\ldots,1$, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 1, then we refine $\tubes_{\delta_i}$ to only consist of those $T_{\delta_i}$ for which $\tubes^{T_{\delta_i}}$ are of Type 1; observe that \eqref{cardTubesTDeltaI} remains true after this refinement. We say that $\tubes$ has passed stage $i$. On the other hand, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 2, then we say that $\tubes$ has failed stage $i$.


### Operation 5: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Separate parent phases.

Removed by this operation (8 blocks):

[REMOVED b0296]
Since the tubes in $\tubes_{\delta_i}$ are essentially distinct, we can further refine $\tubes_{\delta_i}$ by a $\sim 1$ factor so that every pair of distinct tubes  $T_{\delta_i},T_{\delta_i}'\in \tubes_{\delta_i}$ that intersect must satisfy $\angle\big(\dir(T_{\delta_i}),\ \dir(T_{\delta_i}')\big)\geq 100\delta_i$, so in particular we have
\begin{equation}\label{smallDiameterIntersectingRhoiTubes}
\operatorname{diam}(2T_{\delta_i}\cap 2T_{\delta_i}')\leq \frac{1}{2}.
\end{equation}

[REMOVED b0297]
Define
\[
\mathcal{W}=\bigsqcup_{T_{\delta_i}\in\tubes_{\delta_i}}\phi_{T_{\delta_i}}^{-1}\big(\mathcal{W}_{T_{\delta_i}}\big).
\]
Then $\mathcal{W}$ is a collection of convex sets, each of which is comparable to a $a\times b\times 1$ prism. Recall that since $\tubes$ failed stage $i$, we have that the prisms in $\mathcal{W}$ are substantially smaller than the tubes in $\tubes_{\delta_i}$; specifically, we have
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim \delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

[REMOVED b0298]
We claim that the convex sets in $\mathcal{W}$ are essentially distinct. To verify this claim, we argue as follows. Every pair of convex sets $W,W'$ from the same set $\mathcal{W}_{T_{\delta_i}}$ are essentially distinct. On the other hand, if $W\in \mathcal{W}_{T_{\delta_i}}$ and $W'\in \mathcal{W}_{T_{\delta_i}'}$ for distinct tubes $T_{\delta_i}$ and $T_{\delta_i}'$, then $\diam(W\cap W') \leq \diam(T_{\delta_i}\cap T_{\delta_i}')\leq \frac{1}{2}$ by \eqref{smallDiameterIntersectingRhoiTubes}, from which it follows that $W$ and $W'$ are essentially distinct.

[REMOVED b0299]
Since $\mathcal{W}$ is a $\approx_\delta 1$ balanced cover of $\tubes$, and $\CFC(\tubes)\lessapprox_\delta\delta^{-\eta}$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), we have $\CFC(\mathcal{W})\lessapprox_\delta\delta^{-\eta}$; we will select $\eta>0$ sufficiently small so that $\CFC(\mathcal{W})\lesssim\delta^{-\zeta_3}$.

[REMOVED b0300]
\medskip

[REMOVED b0301]
\noindent{\bf Step 3.} Suppose that the prisms in $\mathcal{W}$ are flat, in the sense that $a\leq\delta^{\zeta_2/100}b$. Our task is to show that $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.

[REMOVED b0302]
Each $W\in\mathcal{W}$ came from some set $\mathcal{W}_{T_{\delta_i}}$. We claim that if $W'\in\mathcal{W}$ satisfies $W'\subset N_{b}(W)$, then we must have that $W'$ came from the same set $\mathcal{W}_{T_{\delta_i}}$, i.e.
\begin{equation}\label{allWPrimeComeFromSameTube}
\mathcal{W}[N_{b}(W)] = (\mathcal{W}[T_{\delta_i}] )[N_b(W)]=\phi_{T_{\delta_i}}^{-1}(\mathcal{W}_{T_{\delta_i}})[N_{b}(W)].
\end{equation}
To verify this claim, we argue by contradiction: suppose instead that $W'$ came from a distinct tube $T_{\delta_i}'$, then we would have  $W'\subset N_{b}(W) \cap T_{\delta_i}' \subset 2T_{\delta_i}\cap T_{\delta_i}',$ and in particular the latter set would have diameter $\geq 1$. But this is forbidden by \eqref{smallDiameterIntersectingRhoiTubes}.

[REMOVED b0303]
\eqref{allWPrimeComeFromSameTube} implies that
\[
\CKT\big(\mathcal{W}[N_{b}(W)]\big) = \CKT\big( (\mathcal{W}[T_{\delta_i}])[N_{b}(W)] \big) \leq \CKT(\mathcal{W}_{T_{\rho_i}})\lessapprox_\delta 1.
\]
Thus $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.


### Operation 6: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use the first crossing.

Removed by this operation (6 blocks):

[REMOVED b0314]
Pigeonhole and refine $\tubes_{\rho}$ to consist of those tubes $T_{\rho}$ for which  $\CFC\big(\tubes_\tau^{T_{\rho}}\big)>\delta^{-\zeta_2/2}$  (such a refinement exists because \eqref{goodFrostmanBoundTauInsideRho} fails) and the corresponding sets $\mathcal{U}_{T_{\rho}}$  are comparable to $s\times t\times 1$ prisms for a common pair of numbers $(s,t)$.  In particular, this implies
\begin{equation}\label{ULessapproxBd}
|U|\lessapprox_\delta \delta^{\zeta_2/2}|T_\rho|.
\end{equation}
(C.f.~\eqref{WMuchSmallerThanTauDeltaI} when $s\geq \tau$. When $s\leq \tau$, this is true because $\tau \lesssim \delta^{\zeta_1/5}\delta_i\leq \delta^{\zeta_1/5}\rho$).

[REMOVED b0315]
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

[REMOVED b0316]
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

[REMOVED b0317]
Comparing \eqref{lotsOfTauInsideTPrime} and \eqref{minimalCoverOfTubesByRho}, we see that $t' \in [t, \delta^{\zeta_2/5}\rho] \subset [\delta_i, \delta^{\zeta_2/5}\rho]$ is an admissible scale that satisfies \eqref{minimalCoverOfTubesByRhoUpperLower}. But this contradicts the assumption that $\rho$ was the minimal such scale. We conclude that \eqref{sSmall} must hold.

[REMOVED b0318]
When \eqref{sSmall} holds,  we are  in precisely the same situation as the beginning of Step 3:
The set of flat (recall \eqref{sSmall}) prisms $\mathcal{U} = \bigcup_{T_\rho\in\tubes_\rho}\mathcal{U}_{T_\rho}$ plays the role of $\mathcal{W}$, and the set of essentially distinct $\rho$-tubes $\tubes_\rho$ plays the role of $\tubes_{\delta_i}$. An identical argument with the same numerology (up to harmless $\delta^{\eta}$ factors) shows that Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[REMOVED b0319]
Now suppose \eqref{sSmall} does not hold, so $\delta^{\zeta_2/100}t\leq s<\tau$.  If $s \geq \tau \delta^{\zeta_2/20}$, then together with $s\geq \delta^{\zeta_2/100}t$,
 \[
 \CKT(\tubes_\tau[T_\rho]) \leq \delta^{-\zeta_2/4} \CKT(\mathcal{U}_{T_\rho}) \lessapprox_{\delta} \delta^{-\zeta_2/4},
 \]
 which is a contradiction to \eqref{eq: CKTtubestauTrho}.  So we may assume $ s\leq \tau\delta^{\zeta_2/20}$ and $s\geq \delta^{\zeta_2/100}t$, and  we are in the same situation as the beginning of Step 4 with $(s,t)$ in place of $(a,b)$, $\mathcal{U}$ in place of $\mathcal{W}$, and $\tubes_\rho$ in place of $\tubes_{\delta_i}$. However, we have the additional condition that  $s/\rho \leq \delta^{\zeta_2/20} \tau/\delta_i$; this means that the prisms in $\mathcal{U}$ are substantially flatter than the prisms in $\mathcal{W}$. We return to the beginning of Step 4 and repeat the argument; we iterate this process until either Conclusion (B) or Conclusion (C) holds; this must occur after at most $20/\zeta_2$ iterations. Note that each iteration of this process induces a $\approx_\delta 1$ refinement of $\tubes$, etc.~but since this process repeats at most $20/\zeta_2$ times, this refinement is harmless.


### Operation 7: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use actual ancestors.

Removed by this operation (6 blocks):

[REMOVED b0305]
\noindent{\bf Step 4.}
Now we consider the case where the prisms in $\mathcal{W}$ are not flat, in the sense that $a> \delta^{\zeta_2/100}b$. Define $\tau$ to be the smallest admissible scale greater than or equal to $b$. Since at most $O( (b/a)^3)$ essentially distinct $a\times b\times 1$ prisms can fit inside a $b$-tube, and at most $O(\delta^{-4/N})=O(\delta^{-4\eta})$ essentially distinct $b$-tubes can fit inside a $\tau$-tube, we have that $\mathcal{W}[T_\tau]\lesssim \delta^{-4\eta}(b/a)^3\lesssim \delta^{-4\zeta_2/100}$ for every $\tau$-tube $T_{\tau}$ (for the last inequality we select $\eta\leq \zeta_2/400$). After pigeonholing $\tubes,\mathcal{W}$, and $\tubes_\tau$, we may suppose that $\tubes_\tau$ is a balanced partitioning cover of $\mathcal{W}$. We have
\begin{equation}\label{almostEqualCardBd}
1\leq \#\mathcal{W}[T_{\tau}]\lesssim\delta^{-4\zeta_2/100}\quad\textrm{for each}\ T_{\tau}\in\tubes_\tau.
\end{equation}
Since $\CFC(\tubes[W])\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, we conclude from \eqref{almostEqualCardBd} that $\CFC(\tubes[T_\tau])\lessapprox_\delta \delta^{-4\zeta_2/100}$ for each $T_\tau\in\tubes_\tau$; this gives us Conclusion (B.i).

[REMOVED b0306]
At this point, we have correctly identified the scale $\tau$ from Conclusion (B) of Proposition \ref{tubeTricotProp}. What about the scale $\rho$? One candidate is $\delta_i$; by \eqref{WMuchSmallerThanTauDeltaI} we have $\tau\lesssim \delta^{\zeta_1/4-2\zeta_2/100}\delta_i\leq \delta^{\zeta_1/5}\delta_i$, as specified in Conclusion (B).

[REMOVED b0307]
The scale $\delta_i$ satisfies some of the required properties of Conclusion (B). Recall that for each $T_{\delta_i}\in\tubes_{\delta_i}$, we have $\CKT(\mathcal{W}[T_{\delta_i}])\lessapprox_\delta 1$. Since $|T_\tau|=(b/a)|W|\leq \delta^{-\zeta_2/100}|W|$, by \eqref{almostEqualCardBd} we have
\begin{equation}\label{goodKatzTaoBoundTauInsideRhoI}
\CKT\big(\tubes_\tau[T_{\delta_i}]\big)\leq \delta^{-5\zeta_2/100}\quad\textrm{for each}\ T_{\delta_i}\in\tubes_{\delta_i}.
\end{equation}
This is half of Conclusion (B.ii). If $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{100\eta}(\delta_i/\tau)^2$ (in fact a weaker estimate $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{\zeta_2} (\delta_i/\tau)^2$ suffices), then after a refinement, $\tubes_{\delta_i}$ satisfies Conclusion (B.ii). Conclusion (B.iii) then follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), and we are done.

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

[REMOVED b0310]
Suppose for the moment that there exists a $\gtrapprox_{\delta} 1$-refinement of $\tubes_{\tau}$ (abusing notation, we will continue to call this set $\tubes_\tau$) such that
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC\big(\tubes_\tau^{T_{\rho}}\big)\leq \delta^{-\zeta_2/2}\quad\textrm{for at least half of the tubes}\ T_{\rho}\in\tubes_{\rho}.
\end{equation}
Then \eqref{minimalCoverOfTubesByRhoUpperLower} plus \eqref{goodFrostmanBoundTauInsideRho} implies that Conclusion (B.ii) holds, and Conclusion (B.iii) follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards). Thus if \eqref{goodFrostmanBoundTauInsideRho} is true, then Conclusion (B) of Proposition \ref{tubeTricotProp} holds, and we are done.


### Operation 8: add `new:bounded-incidence-aspect` (Proposition N4.1)

Submitter's reason (a hint, never evidence): Use the zero rate.

New proposition, label `aLLbProp`, printed as Proposition N4.1.

[NEW a82d35e1ad9ab7424]
\label{aLLbProp}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense. Let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes$.
\medskip
\noindent (A)
Suppose that $\mathcal{W}$ consists of congruent copies of an $a\times b\times2$ prism and factors $\tubes$ from below with respect to the Frostman Convex Wolff axioms and from above with respect to the Katz-Tao Convex Wolff axioms, both with with error $\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning  cover of $\tubes$, and that
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$ (this condition is satisfied, for example, if $\mathcal{W}$ is the output when Proposition \ref{factoringConvexSetsProp} is applied to $\tubes$). Then
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\medskip
\noindent (B)
Suppose that the members of $\mathcal W$ have John dimensions comparable to $a,b,1$, and that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that the members of $\mathcal W$ are essentially distinct, $\sum_{W\in\mathcal W}\#\tubes[W]\le\delta^{-\eta}\#\tubes$, and $\mathcal{W}$ satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

[NEW a2c6ff54d56dde810]
For (A), apply $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} at loss $\eps$, since $(\delta b/a)^\omega\le1$. For (B) it suffices to prove $|U|\gtrsim_\eps\delta^\eps$ for $U=\bigcup_TY(T)$, since phase packing gives $(\sqrt{\#\tubes}|T|)^\sigma\lesssim1$.

[NEW a3a4311864647053a]
Count all containment pairs $(T,W)$. Their shade incidence is at least the original incidence because $\mathcal W$ covers $\tubes$, whereas their number is at most $\delta^{-\eta}\#\tubes$. Groups with average density at least $\delta^{2\eta}/2$ therefore carry at least half the incidence. By balance and the upper bound $|Y(T)|\le |T|$, these groups constitute a $\delta^{O(\eta)}$ fraction of the boxes. Restriction preserves their local relative tests and worsens the outer relative test by at most the reciprocal retained fraction. Apply Lemma \ref{balancedPrismProduct} at $A(0)$ of Theorem \ref{frostmanZero} with these original groups and with the loss $\eps$, taking $\eta$ sufficiently small. This gives $|U|\gtrsim_\eps\delta^\eps$ and hence (B).


### Operation 9: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Cancel the overlap volumes.

Removed by this operation (2 blocks):

[REMOVED b0134]
\begin{proof}
Let $W\subset\RR^3$ be a convex set with $\tubes[W]\neq\emptyset$. Replacing $W$ by $W\cap B(0,1)$ and then enlarging $W$ by a constant factor, we may assume that $W$ is a prism of dimensions $a\times b\times 2$. Since $\tubes_\rho$ covers $\tubes$, we have
\begin{equation}\label{decomposeTubesW}
\tubes[W]=\bigcup_{T_\rho\in\tubes_\rho}(\tubes[T_\rho])[W]=\bigcup_{T_\rho\in\tubes_\rho}\tubes[T_\rho\cap W].
\end{equation}
Observe that if $\tubes[T_\rho\cap W]\neq\emptyset$, then $T_\rho\cap W$ must contain a unit line segment, and thus $T_\rho\subset N_{3\rho}(W)$.

[REMOVED b0135]
Let $\tilde a =\min(a,\rho)$ and $\tilde b = \min(b,\rho)$. Observe that
\[
|N_{3\rho}(W)|\sim \big(\frac{\rho}{\tilde a}\big)\big(\frac{\rho}{\tilde b}\big) |W|,
\]
and thus
\begin{equation}\label{numberTubesN3rhoW}
\#\tubes_\rho[N_{3\rho}(W)]  \leq  \CKT(\tubes_\rho) \frac{|N_{3\rho}W|}{|T_\rho|} \lesssim \CKT(\tubes_\rho) \frac{|W|}{\tilde a \tilde b}.
\end{equation}
On the other hand, if $\tubes[T_\rho\cap W]$ is non-empty, then $T_\rho\cap W$ is a convex set of dimensions bounded by  $2\tilde a \times2 \tilde b \times 1$, and thus
\begin{equation}\label{numerRescaledTubesInRhoW}
\#\tubes[T_\rho\cap W] \lesssim \CKT(\tubes[T_\rho])\frac{|T_\rho\cap W|}{|T|}\lesssim \CKT(\tubes^{T_\rho})\frac{\tilde a\tilde b}{|T|}.
\end{equation}
\eqref{CKTTubesBd} now follows by combining \eqref{decomposeTubesW}, \eqref{numberTubesN3rhoW}, and \eqref{numerRescaledTubesInRhoW}.
\end{proof}


### Operation 10: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Unused.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 11: patch `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Use owned loads.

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


### Operation 12: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Use heavy dyadic cells.

Removed: the statement below and its 4 proof blocks (30 lines).

[REMOVED b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}


### Operation 13: add `new:dyadic-heavy-direction-cubes` (Lemma N4.2)

Submitter's reason (a hint, never evidence): Use minimal heavy cells.

New lemma, label `findingGoodBroadness`, printed as Lemma N4.2.

[NEW aa3893e65646ccb84]
\label{findingGoodBroadness}
A finite nonempty direction multiset has selected lists broad inside their caps at scales $\geq\delta$ with constant error. The cap radius $\rho$ comes from a fixed $O(1+|\log\delta|)$-point mesh in $[\delta,1]$, and their centers are $1000\rho$ separated. Each list contains $\gtrsim\rho^{\boldsymbol\beta}$ of the input, and together they retain a logarithmic fraction.

[NEW a64f3aec70e1ea01b]
In a small chart retaining fixed mass, remove a smallest dyadic cube of side $s\gtrsim\delta$ containing at least $cns^{\boldsymbol\beta}$ surviving entries, repeatedly until half the chart mass is removed, where $n$ is the input count and $c$ is fixed small. The root qualifies. Every strict descendant is below threshold, and a smaller cap meets $O(1)$ descendants of comparable side. For radii comparable to $s$ use the full list. Select a side by removed mass and a residue color. Use caps of radius $Cs$ with fixed $C$ for all charts, choosing the charts small enough and the residue spacing large enough for the stated radius and separation. For bounded-below $\delta$, use one unit cap from a fixed cover.


### Operation 14: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

Submitter's reason (a hint, never evidence): Unused.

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

[NEW aac07d067de761ea8]
At every admissible radius $r$ phase-separate the actual mesh parents before any factoring. In finitely many narrow direction charts partition transverse slopes and intercepts at mesh $r$ and color cells by residue classes with a large fixed period. Each cell has $O(1)$ parents: sufficiently fine subcells and a short constant mesh for longitudinal midpoints force two tubes in one subcell to overlap by half. Include the chart and a distinct index for each parent in its cell in the color. At each radius keep one color by fine descendant count and keep its actual descendant groups. Retain all ancestors of the surviving fine tubes. Each of the boundedly many selections costs a constant factor. Rebalance the remaining mesh by successive dyadic branching counts and record its fine loads before any factoring. At each radius distinct surviving parents cannot have both directions and transverse intercepts within $Cr$, with $C$ fixed sufficiently large. Two parents containing a common unit tube have such close phases. Thus physical containment agrees with the actual ancestry for the surviving fine labels and mesh tubes at every pair of scales, and this property persists under all subsequent refinements.

[NEW a516b5ee8301bbba2]
Visit the admissible scales from fine to coarse, starting each test with balanced current branching, hence comparable fine loads. Keep fibers of relative error at most $\delta^{-\zeta_1/2}$ when they occur in at least half the current parents; otherwise try Step 2 in the failing parents. After a pass let $f$ be the retained fine fraction. Traverse the levels from fine to coarse. At each level delete entire fibers then below $\alpha$ times their load just before the pass, and retain one dyadic class of the remaining child counts by fine population. There are at most $D=1+\lceil\log_2\#\tubes\rceil$ classes, so if $\alpha=f/(4ND^N)$, at the end at least $f/(2D^N)$ of the entering leaves survive: each deletion costs at most $\alpha$ of the entering total and each class keeps at least $1/D$ of the remainder. Later deletions remove only entire fibers at each completed level. Thus branching stays balanced, and each previously tested surviving fiber has kept at least its $\alpha$ fraction of leaves. Its relative error grows by at most $\alpha^{-1}$. This applies also to the current tested fibers, using their load immediately upon passing as the pruning reference at that level. Step 2 passes retain a subpower $f$, as do the direct passes. There are only $N$ passes, so the errors and the total population have only subpower losses.

[b0293]
Suppose that $\tubes$ passes every stage $i = N-1,\ldots, 1$. Then by \eqref{cardTubesTDeltaI} we have that for each $i=1,\ldots,N$, the set $\tubes_{\delta_i}$ (this consists of those $\delta_i$-tubes that survived the refinements described above) is a $\approx_\delta 1$-balanced partitioning cover of $\tubes$. Furthermore, since $\tubes$ passed stage $i$, we have that for each $T_{\delta_i}\in\tubes_{\delta_i}$ we have that $\CFC(\tubes^{T_{\delta_i}})\lessapprox_\delta \delta^{-\zeta_1/2}.$ We conclude that $\tubes$ satisfies the Frostman Convex Wolff Axioms at every scale with error $O(\delta^{-\zeta_1})$, and hence Conclusion (A) of Proposition \ref{tubeTricotProp} holds.

[b0294]
\medskip

[b0295]
\noindent{\bf Step 2.}
Suppose that $\tubes$ fails some stage $i\geq 1$. After pigeonholing and replacing $\tubes_{\delta_i}$ and $\tubes$ by a $\approx_\delta 1$ refinement, we may suppose that there exists $\delta\leq a\leq b\leq 1$ so that for each $T_{\delta_i}\in\tubes_{\delta_i}$, the output of Proposition \ref{factoringConvexSetsProp} applied to $\tubes^{T_{\delta_i}}$ consists of a set $\mathcal{W}_{T_{\delta_i}}$ of $\frac{a}{\delta_i}\times \frac{b}{\delta_i}\times 1$ prisms that forms a $\approx_\delta 1$ balanced cover of $\tubes^{T_{\delta_i}}$, and factors $\tubes^{T_{\delta_i}}$ from above (resp.~below) with respect to the Katz-Tao Convex Wolff Axioms (resp.~Frostman Convex Wolff Axioms) with error $\lessapprox_\delta 1$.

[NEW a5ffab409ac057371]
If the factors of a parent have relative volume at least $\delta^{\zeta_1/2}$, sum the relative tests on their intersections with any convex test. Almost partition bounds the sum of full factor loads, giving relative error $\lessapprox_\delta\delta^{-\zeta_1/2}$ in the parent. By the common sizes one may retain a subpower class of such parents and count this stage as passed. Otherwise put $\mathcal W$ equal to the union of the physical factor families of the retained parents, of dimensions comparable to $a,b,1$, with
\[
\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim\delta^{\zeta_1/2}|T_{\delta_i}|.
\]
Inside each parent remove half-overlap conflicts by coloring. A neighbor lies in a fixed John dilation by Lemma \ref{ellipsoidLem}, so the local upper factor test bounds the degree by a subpower factor. Choose a color and a dyadic class of fine loads by incidence, and keep all fine labels of the surviving factors. By the local almost-partition bound this retains a subpower fraction of the fine labels. The local relative tests survive, and the balanced cover gives outer Frostman error $\lessapprox_\delta\delta^{-\eta}$ by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}.

[NEW a465d468f315db6b4]
\noindent{\bf Step 3.} Write $r$ for the parent radius. In its parent chart a factor has bounded diameter and meets the parent, so in physical space it lies within $O(r)$ of the parent axis. When two factors overlap by half, their intersection contains points with fixed positive separation, by the transverse area bound $O(ab)$. When $W'\subset N_b(W)$, take two such separated points in $W'$. In either case the points lie within $O(r)$ of both parent axes, since $b\lesssim r$. Their difference forces the parent directions to be $O(r)$-close, and either point gives the same bound for transverse intercepts. Hence both factors have the same parent. The union is essentially distinct. If $a\le\delta^{\zeta_2/100}b$, the upper test in that parent bounds $\CKT(\mathcal W[N_b(W)])\lessapprox_\delta1$, giving (C) for $\eta$ sufficiently small in terms of $\zeta_3$. The same test applies to the Step 5 families, whose mesh parents already have separated phases. The almost-partition bound in each parent also bounds the whole family, as the separation gives each fine tube only one parent in either application.

[b0304]
\medskip

[NEW aa1a4835c2b83880f]
\noindent{\bf Step 4.} Suppose $a>\delta^{\zeta_2/100}b$ and take the next admissible radius $\tau\ge b$. On the first pass, \eqref{WMuchSmallerThanTauDeltaI} gives $\tau\le\delta^{\zeta_1/5}\delta_i$ for sufficiently small $\eta$. Step 5 maintains this separation. Inside each actual $\delta_i$-parent assign each fine tube one of its factors, and discard factors receiving less than a subpower fraction of their loads, using the almost-partition bound. Fine tubes in a factor have phases within $O(b)$ of its axis, so their actual $\tau$-ancestors have phases within $O(\tau)$ of that axis. By phase and midpoint packing there are $O(1)$ such ancestors. Keep only the largest assigned group per factor. Discard $\tau$-parents retaining less than a subpower fraction of their recorded pre-factor mesh loads, at a threshold below half the current retained fraction of the recorded fine family. Select dyadic classes of fine loads and successive child counts to rebalance at $\tau$ and above, removing only whole retained $\tau$-groups. In each remaining parent the original loads of its assigned factors sum to at most a subpower multiple of its surviving load, by the assignment thresholds and the pre-factor load floor.

[NEW ac296f7cff0197eb5]
A factor attached to $T_\tau$ lies in a fixed enlargement of it because they contain a common unit tube and $b\le\tau$. For a convex test $K$ inside $T_\tau$, sum the local relative counts in $K\cap W$ over attached factors. Dividing by the retained load bounds the relative error by $\lessapprox_\delta\tau^2/(ab)\le\delta^{-\zeta_2/20}$. For the upper test inside $T_{\delta_i}$, charge each tested $T_\tau$ one distinct attached factor. The factors charged by tubes contained in $K$ lie in a fixed John dilation of $K$, since $K$ contains the whole tubes. The upper factor test inside that $\delta_i$-parent therefore gives
\begin{equation}\label{goodKatzTaoBoundTauInsideRhoI}
\CKT(\tubes_\tau[T_{\delta_i}])\lessapprox_\delta\tau^2/(ab)\le\delta^{-5\zeta_2/100}.
\end{equation}
If $\#\tubes_\tau/\#\tubes_{\delta_i}\ge\delta^{100\eta}(\delta_i/\tau)^2$, use $\rho=\delta_i$. For either (B) output, the early phase separation gives geometric partitioning at both levels. Select dyadic fine loads per $\tau$ by fine count. Drop $\rho$ parents whose remaining $\tau$ count fell below a sufficiently small subpower fraction of the entering count, losing less than half the retained population by disjointness. Then select dyadic $\tau$-counts per $\rho$ for balance with factor two. The population and both tests retain their power slack, and upward inheritance gives (B.iii).

[NEW a225715b3891c0211]
In the remaining case adjoin a radius-one root containing the mesh in the unit ball. Let $\rho$ be the first admissible $r\ge\delta_i$ such that $(\#\tubes_\tau/\#\tubes_r)(\tau/r)^2\ge\delta^{100\eta}$. At $r=1$ this holds by upward Frostman inheritance, which gives $\#\tubes_\tau\gtrapprox_\delta\delta^\eta\tau^{-2}$. A parent contains at most $O(\delta^{-4\eta})$ tubes at the preceding mesh scale by slope, intercept and midpoint packing. The ratio in the crossing test can therefore increase by at most $O(\delta^{-4\eta})$ in one step. By minimality,
\begin{equation}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2\le\#\tubes_\tau/\#\tubes_\rho\le\delta^{50\eta}(\rho/\tau)^2.
\end{equation}

[NEW a2d0fd432b544043b]
If at least half the $\rho$-parents admit a subpower fraction of their entering $\tau$-children satisfying
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC(\tubes_\tau^{T_\rho})\le\delta^{-\zeta_2/2},
\end{equation}
retain these groups and their fine descendants. Their upper test is at most the displayed relative bound times the entering normalized load, which is $\lessapprox_\delta\delta^{50\eta}$ by \eqref{minimalCoverOfTubesByRhoUpperLower} and balance. Their lower count is a subpower multiple of the other bound in that equation. The final balancing at (B) keeps both estimates within their slack and gives Conclusion (B).

[b0311]
\medskip

[b0312]
\noindent{\bf Step 5.} We claim that either \eqref{goodFrostmanBoundTauInsideRho} holds (and we are done, as discussed in the previous step), or else Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[b0313]
We will verify this claim as follows. Suppose that \eqref{goodFrostmanBoundTauInsideRho} fails.
Applying Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_\rho}$ and then undoing the scaling $\phi_{T_\rho}$, we obtain a refinement of $\tubes[T_\rho]$ (abusing notation, we will continue to call this set $\tubes[T_\rho]$), and a set $\mathcal{U}_{T_\rho}$ of $s\times t\times 1$ prisms contained in $T_\rho$ (so in particular $t\leq\rho$) that factors $\tubes[T_\rho]$ from below with respect to the Frostman Convex Wolff axioms with error $\lessapprox_\delta 1$ and each $T\in \tubes[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$.

[NEW a4cb59a19a72d26ce]
In each $T_\rho$ keep the actual $\tau$-parents carrying a subpower fraction of their entering fine load $n$ in the refined family just constructed. These parents retain a subpower fraction of the parent count by balance and the fine refinement size. If at least half the $T_\rho$ pass \eqref{goodFrostmanBoundTauInsideRho} on these parents, use that case with their retained fine descendants, rebalancing within the test slack. Otherwise retain failing $T_\rho$ and a dyadic class of their pairs of factor widths $s,t$, by retained population. Keep whole parent families of factors, so every tested high-load $\tau$ parent keeps a factor witness. The lower load in \eqref{minimalCoverOfTubesByRhoUpperLower} gives
\[
\label{eq: CKTtubestauTrho}
m_\tau:=\CKT(\tubes_\tau[T_\rho])\gtrapprox_\delta\delta^{-\zeta_2/2+100\eta}
\]
on the parents carrying the stated fine loads. A near-maximizing convex test counts the fine descendants of its tested parents, so the absolute refined fine error is $\gtrapprox_\delta n(\delta/\tau)^2m_\tau$. Item (ii) of Proposition \ref{factoringConvexSetsProp} gives at least $\gtrapprox_\delta nm_\tau st/\tau^2$ fine labels in each $U$. The total fine count is $\lessapprox_\delta n\#\tubes_\tau[T_\rho]$, while the failed relative test gives $m_\tau\ge\delta^{-\zeta_2/2}\#\tubes_\tau[T_\rho]\tau^2/\rho^2$. Thus
\[
\label{ULessapproxBd}
st\lessapprox_\delta\delta^{\zeta_2/2}\rho^2.
\]
Dividing a factor's lower fine count by the maximum fine load supplies $\gtrapprox_\delta m_\tau st/\tau^2$ actual $\tau$-ancestors with a fine witness in that factor, in the mesh before the new refinement.

[NEW abe787aad64fe8d1e]
If $s\ge\delta^{\zeta_2/100}t$ and $t\ge\tau$, take the next admissible radius $t'\ge t$. Then $t'\le t\delta^{-\eta}<\rho$ by \eqref{ULessapproxBd}. Fine witnesses in one $U$ have phases within $O(t)$ of its axis. Their actual $t'$-ancestors have phases within $O(t')$ of the same axis, so there are $O(1)$ by phase and midpoint packing. Some such parent has at least $\gtrapprox_\delta\delta^{-47\zeta_2/100}(t/\tau)^2$ actual $\tau$-descendants by the lower count and $st\ge\delta^{\zeta_2/100}t^2$. If $t'<\delta_i$, test with that tube inside its $\delta_i$-ancestor, contradicting \eqref{goodKatzTaoBoundTauInsideRhoI}. Otherwise the balanced loads in the mesh before the latest refinement give $\#\tubes_\tau/\#\tubes_{t'}\ge\delta^{100\eta}(t'/\tau)^2$, contradicting the definition of $\rho$.

[NEW a53ae0cc907f54bdd]
If $s<\delta^{\zeta_2/100}t$, apply the Step 2 factor selection and Step 3 test with the $\rho$-parents to obtain (C). Otherwise the preceding argument gives $t<\tau$. If $s\ge\tau\delta^{\zeta_2/20}$, charge each of the high-load $\tau$-parents one $U$ containing one of its surviving fine labels. Each $U$ has $O(1)$ charges by phase packing at radius $\tau$. If a convex test contains the charged tube, its fixed John dilation contains the assigned factor. The upper factor test gives $m_\tau\lessapprox_\delta\tau^2/(st)\le\delta^{-\zeta_2/8}$, contradicting \eqref{eq: CKTtubestauTrho}. Thus $s<\tau\delta^{\zeta_2/20}$ and $s\ge\delta^{\zeta_2/100}t$. Repeat Step 4 with $(s,t,\rho)$. The next admissible radius above $t$ is at most $\tau$, since $t<\tau\delta^{\zeta_2/25}$, so the separation persists. Also $s/\rho\le\delta^{\zeta_2/40}a/\delta_i$ by $a>\delta^{\zeta_2/100}b$, $\tau\le b\delta^{-\eta}$ and $\rho\ge\delta_i$. Since all first widths are $\gtrsim\delta$, this stops after $O(1/\zeta_2)$ steps, with only subpower losses.


### `KTWSubMultiplicativeTubes` (Lemma 4.12) after this entry, in full

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

[NEW a4b5fd045950bba64]
For bounded convex $W$ put $B=B(0,C\rho)$. By Brunn--Minkowski, $(1_W*1_B)^{1/3}$ is concave on $W+B$. Integrate on a half homothety about a maximum to get $\sup(1_W*1_B)\lesssim |W||B|/|W+B|$. A parent $R$ of any fine tube in $W$ lies in $W+B$ by endpoint comparison. Cover $R$ by $O(\rho^{-1})$ translates of $B$, giving $|R\cap W||W+B|\lesssim\rho^2|W|$. Sum the local convex tests on $R\cap W$ over parents counted in $W+B$.


### `inflateTubesToSlabsLem` (Lemma 5.17) after this entry, in full

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

[NEW ab2e635c7df6a0cab]
If $b>1$, then $|S\cap B(0,1)|\lesssim\delta$ forces $b\lesssim\delta^{-\eta}$. Replace these plates by bounded-width plates with the same thin direction containing their intersections with the unit ball. Fixed normalization gives middle side comparable to one and does not lose the shade floor. The factor $b^{\omega+\sigma/2}$ lost by this reduction is absorbed by taking $\eta$ small. A common fixed contraction places all plates in the half-unit ball, with widths at most one after scaling. Write $v\sim\delta b$ for their volume.

[NEW a48a4b01ac8cf949f]
Choose maximal essentially distinct representative plates, assign each original plate to a representative sharing a fixed fraction of its volume, and choose a common dyadic assigned tube load $h$ among $k$ plates with $kh\gtrapprox_\delta N$, where $N=\#\tubes$. The positive strip tests of Lemma \ref{ellipsoidLem} put the assigned tubes in a fixed John dilation of their representative. A convex test containing a representative contains its assigned tubes after a fixed John enlargement. For a slab enlarge only its width. Counting disjoint assignments gives $M=\CKT(\mathcal S)\lessapprox_\delta m k v/(N|T|)$ and $\FS(\mathcal S)\lessapprox_\delta\ell$ for the representatives $\mathcal S$. Give them their intersections with the original union as shades.

[NEW afcaca62db7fb2771]
For $\sigma>0$ use $\cF(\sigma,\omega)$ from Proposition \ref{EiffF}; for $\sigma=0$ the same inequality follows from Lemma \ref{frostmanPrismEstimates} with $A(0)$ of Theorem \ref{frostmanZero} and relative error $M/(kv)$. Situation 2 of Remark \ref{discussionOfDRemark} bounds $D\lesssim M^{1/2}$. Applying $\cF$ at loss $\eps/2$ gives $\gtrapprox_\delta\delta^{\eps/2}b^\omega M^{-1+\sigma}k^{1-\sigma}v^{1-\sigma/2}\ell^{-\sigma}$. Since $-1+\sigma<0$, insert the upper bound on $M$. The result is $\gtrapprox_\delta\delta^{\eps/2}b^\omega m^{-1+\sigma}(N|T|)^{1-\sigma}v^{\sigma/2}\ell^{-\sigma}$, the required shape bound with room for the losses.


## Obligations

### O-patch:PropALLbPropGen

Is the proof of `PropALLbPropGen` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:tubeTricotProp

Is the proof of `tubeTricotProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:bounded-incidence-aspect

Is the proof of the new unit `new:bounded-incidence-aspect` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:inflateTubesToSlabsLem

Is the proof of `inflateTubesToSlabsLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:dyadic-heavy-direction-cubes

Is the proof of the new unit `new:dyadic-heavy-direction-cubes` (operation above) a complete and correct proof of its statement?

### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

Old text of `PropALLbPropConclusionBEstimate`:

[REMOVED b0138]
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

New text of `PropALLbPropConclusionBEstimate`:

[NEW a82d35e1ad9ab7424]
\label{aLLbProp}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense. Let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes$.
\medskip
\noindent (A)
Suppose that $\mathcal{W}$ consists of congruent copies of an $a\times b\times2$ prism and factors $\tubes$ from below with respect to the Frostman Convex Wolff axioms and from above with respect to the Katz-Tao Convex Wolff axioms, both with with error $\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning  cover of $\tubes$, and that
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$ (this condition is satisfied, for example, if $\mathcal{W}$ is the output when Proposition \ref{factoringConvexSetsProp} is applied to $\tubes$). Then
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\medskip
\noindent (B)
Suppose that the members of $\mathcal W$ have John dimensions comparable to $a,b,1$, and that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that the members of $\mathcal W$ are essentially distinct, $\sum_{W\in\mathcal W}\#\tubes[W]\le\delta^{-\eta}\#\tubes$, and $\mathcal{W}$ satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

Old text of `eq: 5.1`:

[REMOVED b0138]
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

New text of `eq: 5.1`:

[NEW a82d35e1ad9ab7424]
\label{aLLbProp}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense. Let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes$.
\medskip
\noindent (A)
Suppose that $\mathcal{W}$ consists of congruent copies of an $a\times b\times2$ prism and factors $\tubes$ from below with respect to the Frostman Convex Wolff axioms and from above with respect to the Katz-Tao Convex Wolff axioms, both with with error $\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning  cover of $\tubes$, and that
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$ (this condition is satisfied, for example, if $\mathcal{W}$ is the output when Proposition \ref{factoringConvexSetsProp} is applied to $\tubes$). Then
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\medskip
\noindent (B)
Suppose that the members of $\mathcal W$ have John dimensions comparable to $a,b,1$, and that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that the members of $\mathcal W$ are essentially distinct, $\sum_{W\in\mathcal W}\#\tubes[W]\le\delta^{-\eta}\#\tubes$, and $\mathcal{W}$ satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

Old text of `aLLbProp`:

[REMOVED b0138]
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

New text of `aLLbProp`:

[NEW a82d35e1ad9ab7424]
\label{aLLbProp}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense. Let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes$.
\medskip
\noindent (A)
Suppose that $\mathcal{W}$ consists of congruent copies of an $a\times b\times2$ prism and factors $\tubes$ from below with respect to the Frostman Convex Wolff axioms and from above with respect to the Katz-Tao Convex Wolff axioms, both with with error $\delta^{-\eta}$. Suppose as well that $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning  cover of $\tubes$, and that
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$ (this condition is satisfied, for example, if $\mathcal{W}$ is the output when Proposition \ref{factoringConvexSetsProp} is applied to $\tubes$). Then
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\medskip
\noindent (B)
Suppose that the members of $\mathcal W$ have John dimensions comparable to $a,b,1$, and that $\mathcal{W}$ factors $\tubes$ from above and below with respect to the Frostman Convex Wolff Axioms, both with error $\leq\delta^{-\eta}$. Suppose as well that the members of $\mathcal W$ are essentially distinct, $\sum_{W\in\mathcal W}\#\tubes[W]\le\delta^{-\eta}\#\tubes$, and $\mathcal{W}$ satisfies the Katz-Tao Convex Wolff axioms at scale $b$ in the following sense: for all $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{equation}

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0150]
\noindent {\bf Situation 2.}
Suppose that for each $P\in\mathcal{P}$, we have $\CKT(\mathcal{P}[N_b(P)])\leq K,$ for some $K\geq 1$. This means that the Katz-Tao Convex Wolff constant of $\mathcal{P}$ might be large, but if we restrict attention to those prisms $\mathcal{P}'$ contained inside a tube of diameter $b$, then the Katz-Tao Convex Wolff constant of $\mathcal{P}'$ is small (this is the setup for Item (B) of Proposition \ref{aLLbProp}). Then for each $\rho\in[a,b]$ and $P\in\mathcal{P}$ we have
$
\#\mathcal{P}[N_\rho(P)]\lesssim K \frac{\rho\cdot b\cdot 1}{a\cdot b\cdot 1} =K\frac{\rho}{a},
$
and hence $D\lesssim K^{1/2}.$


### O-ref:aLLbProp@b0219

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0258]
When $\eps<\omega$, the conclusion of Theorem \ref{WZThm52} gives a volume estimate that is superior to the volume estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. However, the hypotheses of Assertion $\cE(\sigma,\omega)$ are weaker. The next result says that for every collection $\tubes$ of tubes that satisfies the Frostman Convex Wolff axioms, at least one of the following must occur:
\begin{itemize}
	\item[(A)] $\tubes$ satisfies the hypothesis of Theorem \ref{WZThm52}. This is good, provided we select $\eps<\omega$.
	\item[(B)] At a suitable scale, $\tubes$ satisfies the Katz-Tao Convex Wolff axioms with error roughly 1. This is good, if we know that $\cD(\sigma,\omega_1)$ is true for some $\omega_1<\omega.$
	\item[(C)] At a suitable scale, $\tubes$ is factored by flat rectangular prisms, and thus satisfies the hypotheses of Proposition \ref{aLLbProp}. This is good, since it gives a stronger volume estimate than $\cE(\sigma,\omega)$.
\end{itemize}
The precise statement is as follows.


### O-ref:aLLbProp@b0259

The kept passage below (block b0259 of `tubeTricotProp`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a82d35e1ad9ab7424 of `new:bounded-incidence-aspect`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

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


### O-ref:goodFrostmanBoundTauInsideRho@b0312

The kept passage below (block b0312 of `tubeTricotProp`) refers to `goodFrostmanBoundTauInsideRho`. That label was defined by text this entry removes and is now defined by the new block a2d0fd432b544043b of `tubeTricotProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `goodFrostmanBoundTauInsideRho`:

[REMOVED b0310]
Suppose for the moment that there exists a $\gtrapprox_{\delta} 1$-refinement of $\tubes_{\tau}$ (abusing notation, we will continue to call this set $\tubes_\tau$) such that
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC\big(\tubes_\tau^{T_{\rho}}\big)\leq \delta^{-\zeta_2/2}\quad\textrm{for at least half of the tubes}\ T_{\rho}\in\tubes_{\rho}.
\end{equation}
Then \eqref{minimalCoverOfTubesByRhoUpperLower} plus \eqref{goodFrostmanBoundTauInsideRho} implies that Conclusion (B.ii) holds, and Conclusion (B.iii) follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards). Thus if \eqref{goodFrostmanBoundTauInsideRho} is true, then Conclusion (B) of Proposition \ref{tubeTricotProp} holds, and we are done.

New text of `goodFrostmanBoundTauInsideRho`:

[NEW a2d0fd432b544043b]
If at least half the $\rho$-parents admit a subpower fraction of their entering $\tau$-children satisfying
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC(\tubes_\tau^{T_\rho})\le\delta^{-\zeta_2/2},
\end{equation}
retain these groups and their fine descendants. Their upper test is at most the displayed relative bound times the entering normalized load, which is $\lessapprox_\delta\delta^{50\eta}$ by \eqref{minimalCoverOfTubesByRhoUpperLower} and balance. Their lower count is a subpower multiple of the other bound in that equation. The final balancing at (B) keeps both estimates within their slack and gives Conclusion (B).

Kept passage:

[b0312]
\noindent{\bf Step 5.} We claim that either \eqref{goodFrostmanBoundTauInsideRho} holds (and we are done, as discussed in the previous step), or else Conclusion (C) of Proposition \ref{tubeTricotProp} holds.


### O-ref:goodFrostmanBoundTauInsideRho@b0313

The kept passage below (block b0313 of `tubeTricotProp`) refers to `goodFrostmanBoundTauInsideRho`. That label was defined by text this entry removes and is now defined by the new block a2d0fd432b544043b of `tubeTricotProp`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `goodFrostmanBoundTauInsideRho`: printed under the first obligation for this label.)

Kept passage:

[b0313]
We will verify this claim as follows. Suppose that \eqref{goodFrostmanBoundTauInsideRho} fails.
Applying Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_\rho}$ and then undoing the scaling $\phi_{T_\rho}$, we obtain a refinement of $\tubes[T_\rho]$ (abusing notation, we will continue to call this set $\tubes[T_\rho]$), and a set $\mathcal{U}_{T_\rho}$ of $s\times t\times 1$ prisms contained in $T_\rho$ (so in particular $t\leq\rho$) that factors $\tubes[T_\rho]$ from below with respect to the Frostman Convex Wolff axioms with error $\lessapprox_\delta 1$ and each $T\in \tubes[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$.


### O-ref:findingGoodBroadness@b0346

The kept passage below (block b0346 of `frame:7.1`) refers to `findingGoodBroadness`. That label was defined by text this entry removes and is now defined by the new block aa3893e65646ccb84 of `new:dyadic-heavy-direction-cubes`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingGoodBroadness`:

[REMOVED b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}

New text of `findingGoodBroadness`:

[NEW aa3893e65646ccb84]
\label{findingGoodBroadness}
A finite nonempty direction multiset has selected lists broad inside their caps at scales $\geq\delta$ with constant error. The cap radius $\rho$ comes from a fixed $O(1+|\log\delta|)$-point mesh in $[\delta,1]$, and their centers are $1000\rho$ separated. Each list contains $\gtrsim\rho^{\boldsymbol\beta}$ of the input, and together they retain a logarithmic fraction.

Kept passage:

[b0346]
\begin{rem}
Lemma \ref{findingGoodBroadness} is similar to the standard ``two-ends'' broadness reduction. However, the standard two-ends broadness reduction typically replaces $\mathcal{V}$ by $\mathcal{V}\cap B$ for a \emph{single} $\rho$ ball $B$. The resulting set has cardinality $\gtrsim\rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.  For our applications, this would have introduced an unacceptably large reduction in the cardinality of $\mathcal{V}$.
\end{rem}


### O-ref:findingGoodBroadness@b0348

The kept passage below (block b0348 of `coveringTubesBroadCor`) refers to `findingGoodBroadness`. That label was defined by text this entry removes and is now defined by the new block aa3893e65646ccb84 of `new:dyadic-heavy-direction-cubes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingGoodBroadness`: printed under the first obligation for this label.)

Kept passage:

[b0348]
\begin{proof}
Using dyadic pigeonholing, we can select a number $\mu\geq 1$ and a $(\log 1/\delta)^{-1}$ refinement $(\tubes,Y_1)_\delta$ of $(\tubes,Y)$ with the property that $\#\{T\in\tubes\colon x\in Y_1(T)\}\sim\mu$ for each $x\in\bigcup_{T\in\tubes}Y_1(T)$. Apply Lemma \ref{findingGoodBroadness} to each point $x\in \bigcup Y_1(T)$. We obtain a scale $\rho_x\in[\delta,1]$, and a set of disjoint $\rho_x$ balls $\mathcal{B}_x$ (each ball in $\mathcal{B}_x$ is a subset of $S^2$). After further dyadic pigeonholing we can select the following:
\begin{itemize}
	\item A common scale $\rho$;
	\item Multiplicities $\nu \geq 1$ and $N\lesssim\rho^{-\boldsymbol{\beta}}$;
	\item A set $\mathcal{B}$ of $\rho$ balls (each ball in $\mathcal{B}$ is a subset of $S^2$), whose $100\rho$ neighbourhoods are disjoint;
	\item A $\gtrsim (\log 1/\delta)^{-1}$ refinement $(\tubes,Y_2)_\delta$ of $(\tubes,Y_1)_\delta$.
\end{itemize}
We can select the above numbers and sets so that the following property holds: for each $x\in \bigcup_{\tubes} Y_2(T)$, the set of unit vectors $\{\dir(T)\colon x\in Y_2(T)\}\subset S^2$ can be covered by a union of $N$ balls from $\mathcal{B}$, and for each such ball, we have that the set $B\cap \{\dir(T)\colon x\in Y_2(T)\}$ has cardinality $\nu$ and is broad with error $O(1)$ inside $B$.


### O-frame:existsTwoScaleGrainsLem@b0399

The fixed passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-frame:existsTwoScaleGrainsLem@b0400

The fixed passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-frame:existsTwoScaleGrainsLem@b0402

The fixed passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`FrostmanWolffInheritedUpwardsDownwards` is defined in block b0070 of `frame:4.1` (Section 4.1), fixed:

[b0070]
\begin{rem}\label{FrostmanWolffInheritedUpwardsDownwards}$\phantom{1}$\\
(A) The Frostman Wolff constant is ``inherited upwards'' by covers. More precisely, if $\mathcal{U}$ and $\mathcal{W}$ are collections of convex subsets of $\RR^n$, and if $\mathcal{W}$ is a $K$-balanced cover of $\mathcal{U}$, then
\begin{equation}\label{FrostmanWolffInheritedUpwardsEqn}
\CFC(\mathcal{W})\lesssim K \CFC(\mathcal{U})\quad\textrm{and}\quad \FS(\mathcal{W})\lesssim K \FS(\mathcal{U}).
\end{equation}

\medskip
\noindent (B)
The Katz-Tao Wolff constant is ``inherited downwards'' by covers. More precisely, if $\mathcal{U}$ is a collection of convex subsets of $\RR^n$, and if $W$ is a convex subset of $\RR^n$, then
\begin{equation}
\CKT(\mathcal{U}^W) = \CKT(\mathcal{U}[W]) \leq \CKT(\mathcal{U}).
\end{equation}

\medskip
\noindent (C) The Frostman Slab Wolff Constant is ``sub-multiplicative'' with respect to covers. More precisely, if $\mathcal{U}\prec\mathcal{V}$ are collections of convex subsets of a convex set $W\subset \RR^n$, then in some situations we have that $\FS(\mathcal{U}^W)$ is controlled by $\max_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\FS(\mathcal{V}^W)$. In certain special cases, the same is true for the Katz-Tao Convex Wolff Constant.  See Section \ref{frostmanSlabTransitiveUnderCoversSec} for a precise statement.
\end{rem}

`balancedPrismProduct` is defined in block aa2d6bd6f229b5af4 of `new:balanced-prism-product` (Lemma N3.4), statement:

[aa2d6bd6f229b5af4]
\label{balancedPrismProduct}
Assume $A(s)$ of Lemma \ref{frostmanPrismEstimates} for some $0\le s\le2$. For each $\eps>0$ take $\eta>0$ sufficiently small. Let $\delta\le a\le b\lesssim1$ and let coarse convex bodies with comparable John widths $a,b,1$ lie in a fixed ball. Give each body a group of contained essentially distinct fine $\delta$-tubes. Suppose their counts are comparable to each other to within $\delta^{-\eta}$, each group has average shade density at least $\delta^\eta$, and the coarse and local relative convex Frostman errors are at most $\delta^{-\eta}$. Then the fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s$. A fine label may belong to several groups.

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

`factoringConvexSetsProp` is defined in block aa3740ed123f7c499 of `new:owned-ellipsoid-factors` (Proposition N1.7), statement:

[aa3740ed123f7c499]
\label{factoringConvexSetsProp}
Let $\mathcal U$ be a nonempty finite set of $N$ congruent convex bodies in the unit ball of $\mathbb R^3$, each containing a ball of radius $\delta>0$, and write $v$ for their common volume. Use $K=100^3e^{100\sqrt{\log(N/\delta)}}$. There are a subfamily $\mathcal U'$ and a congruent convex cover $\mathcal W$ with the following properties.
\begin{enumerate}[i)]
\item $\#\mathcal U'\ge N/K$.
\item The cover is $K$-balanced and $K$-almost partitioning, and
\[
\label{lotsOfUinW}
\#\mathcal U'[W]\ge K^{-1}\CKT(\mathcal U')|W|/v\qquad(W\in\mathcal W).
\]
\item The cover factors from above for the Katz--Tao convex test with error $K$.
\item The cover factors from below for the Frostman convex test with error $K$.
\end{enumerate}
\label{assignedConvexFactoring} One can choose congruent rectangular factors in a fixed ball and an assignment of each retained whole label to a containing factor. The assigned counts are $K$-balanced and meet the minimum load in (ii); the assigned families have normalized Frostman error at most $K$.
If $\CFC(\mathcal U)=1$ one may take the unit ball as the only factor, and if $\CKT(\mathcal U)=1$ one may take $\mathcal W=\mathcal U'=\mathcal U$.

`frostmanPrismEstimates` is defined in block a37f288a7d3ab255a of `new:frostman-prism-estimates` (Lemma N2.3), statement:

[a37f288a7d3ab255a]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense essentially distinct family of bodies with John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

`frostmanZero` is defined in block a0ef49fb27efaa7bc of `new:frostman-zero` (Theorem N3.2), statement:

[a0ef49fb27efaa7bc]
\label{frostmanZero}
\label{weakerPropEquivDE}The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. For $0<\sigma\le2/3$ the weak tube assertion $\TcE(\sigma,0)$ holds as well.
