# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Actual ancestry for the factoring trichotomy
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 085526f8eb130b65723d7f2f161d6495e447861bccc7629fa1faba0b54803b16 (depth 1), 4306 lines, 80 pages
- resulting state: 7496fb4694f447fbc61358e4c4c2a17d9686d4b2c96404dcfe11d679b370d9a4 (depth 2), 4249 lines, 79 pages
- cut: 57 lines (an entry must cut at least 54, one page)
- obligations: 3

## Operations

### Operation 1: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Separate the actual mesh before choosing physical factors.

Removed by this operation (2 blocks):

[REMOVED b0291]
Next we apply  Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_{\delta_i}}$; the output of Proposition \ref{factoringConvexSetsProp} is a $\approx 1$ refinement of $\tubes^{T_{\delta_i}}$ (this induces a $\approx 1$ refinement of $\tubes$ and all sets $\tubes_{\delta_j}$ for $j>i$; observe that \eqref{cardTubesTDeltaI} remains true after this refinement; to simplify notation, we still use $\tubes_{\delta_i}$ and $\tubes$ to denote these refinement) and a set $\mathcal{W}$ of convex subsets of $\RR^3$.  If $|W|\geq\delta^{\zeta_1/2}$, then $\CFC(\tubes^{T_{\delta_i}})\leq\delta^{-\zeta_1/2}$. In this case, we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 1}. If $|W|<\delta^{\zeta_1/2}$, then we say we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 2}.

[REMOVED b0292]
We now proceed as follows. For each $i=N-1,\ldots,1$, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 1, then we refine $\tubes_{\delta_i}$ to only consist of those $T_{\delta_i}$ for which $\tubes^{T_{\delta_i}}$ are of Type 1; observe that \eqref{cardTubesTDeltaI} remains true after this refinement. We say that $\tubes$ has passed stage $i$. On the other hand, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 2, then we say that $\tubes$ has failed stage $i$.


### Operation 2: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Separate parent phases before testing the flat factors.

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


### Operation 3: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use the actual ancestors of the fine tubes.

Removed by this operation (3 blocks):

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


### Operation 4: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use the one-step increase of the normalized descendant count.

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


### Operation 5: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Retain local loads in the good coarse test.

Removed by this operation (1 blocks):

[REMOVED b0310]
Suppose for the moment that there exists a $\gtrapprox_{\delta} 1$-refinement of $\tubes_{\tau}$ (abusing notation, we will continue to call this set $\tubes_\tau$) such that
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC\big(\tubes_\tau^{T_{\rho}}\big)\leq \delta^{-\zeta_2/2}\quad\textrm{for at least half of the tubes}\ T_{\rho}\in\tubes_{\rho}.
\end{equation}
Then \eqref{minimalCoverOfTubesByRhoUpperLower} plus \eqref{goodFrostmanBoundTauInsideRho} implies that Conclusion (B.ii) holds, and Conclusion (B.iii) follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards). Thus if \eqref{goodFrostmanBoundTauInsideRho} is true, then Conclusion (B) of Proposition \ref{tubeTricotProp} holds, and we are done.


### Operation 6: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): One loaded parent contradicts the first occupied mesh scale.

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

[NEW a865745da0d0e887c]
Visit the admissible scales from fine to coarse. Pass a stage by retaining its actual fibers with relative Frostman error $\le\delta^{-\zeta_1/2}$ if they occur in at least half its parents. Otherwise try Step 2 on the remaining parents. Whenever a stage passes, prune finer groups carrying less than a subpower fraction of their previous loads, in fine-to-coarse order. The thresholds can be smaller than the retained fraction divided by twice the number of levels, so less than half the new population is lost. The earlier relative bounds survive by restriction with the load floors. A stage passed through Step 2 uses the same pruning and advances to the next radius.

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

[NEW ac41dab893bfe7273]
\noindent{\bf Step 3.} Write $r$ for the parent radius. In its parent chart a factor has bounded diameter and meets the parent, so in physical space it lies within $O(r)$ of the parent axis. When two factors overlap by half, their intersection contains points with fixed positive separation, by the transverse area bound $O(ab)$. When $W'\subset N_b(W)$, take two such separated points in $W'$. In either case the points lie within $O(r)$ of both parent axes, since $b\lesssim r$. Their difference forces the parent directions to be $O(r)$-close, and either point gives the same bound for transverse intercepts. Hence both factors have the same parent. The union is essentially distinct. If $a\le\delta^{\zeta_2/100}b$, the upper test in that parent bounds $\CKT(\mathcal W[N_b(W)])\lessapprox_\delta1$, giving (C) for $\eta$ sufficiently small in terms of $\zeta_3$. The same test applies to the Step 5 families, whose mesh parents already have separated phases.

[b0304]
\medskip

[NEW aa1a4835c2b83880f]
\noindent{\bf Step 4.} Suppose $a>\delta^{\zeta_2/100}b$ and take the next admissible radius $\tau\ge b$. On the first pass, \eqref{WMuchSmallerThanTauDeltaI} gives $\tau\le\delta^{\zeta_1/5}\delta_i$ for sufficiently small $\eta$. Step 5 maintains this separation. Inside each actual $\delta_i$-parent assign each fine tube one of its factors, and discard factors receiving less than a subpower fraction of their loads, using the almost-partition bound. Fine tubes in a factor have phases within $O(b)$ of its axis, so their actual $\tau$-ancestors have phases within $O(\tau)$ of that axis. By phase and midpoint packing there are $O(1)$ such ancestors. Keep only the largest assigned group per factor. Discard $\tau$-parents retaining less than a subpower fraction of their recorded pre-factor mesh loads, at a threshold below half the current retained fraction of the recorded fine family. Select dyadic classes of fine loads and successive child counts to rebalance at $\tau$ and above, removing only whole retained $\tau$-groups. In each remaining parent the original loads of its assigned factors sum to at most a subpower multiple of its surviving load, by the assignment thresholds and the pre-factor load floor.

[NEW a3e972939581db5d4]
A factor attached to $T_\tau$ lies in a fixed enlargement of it because they contain a common unit tube and $b\le\tau$. For a convex test $K$ inside $T_\tau$, sum the local relative counts in $K\cap W$ over attached factors. Dividing by the retained load bounds the relative error by $\lessapprox_\delta\tau^2/(ab)\le\delta^{-\zeta_2/20}$. For the upper test inside $T_{\delta_i}$, charge each tested $T_\tau$ one distinct attached factor. The factors charged by tubes contained in $K$ lie in a fixed John dilation of $K$, since $K$ contains the whole tubes. The upper factor test inside that $\delta_i$-parent therefore gives
\begin{equation}\label{goodKatzTaoBoundTauInsideRhoI}
\CKT(\tubes_\tau[T_{\delta_i}])\lessapprox_\delta\tau^2/(ab)\le\delta^{-5\zeta_2/100}.
\end{equation}
If $\#\tubes_\tau/\#\tubes_{\delta_i}\ge\delta^{100\eta}(\delta_i/\tau)^2$, use $\rho=\delta_i$. For either (B) output, the early phase separation gives geometric partitioning at both levels. Select dyadic fine loads per $\tau$ and then dyadic $\tau$-counts per $\rho$, retaining subpower shares of the entering loads and obtaining balance with factor two. The population and both tests retain their power slack, and upward inheritance gives (B.iii).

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

[NEW afc97f5694d071b24]
In each $T_\rho$ keep the actual $\tau$-parents carrying a subpower fraction of their entering fine load $n$ in the refined family just constructed. These parents retain a subpower fraction of the parent count by balance and the fine refinement size. If at least half the $T_\rho$ pass \eqref{goodFrostmanBoundTauInsideRho} on these parents, use that case with their retained fine descendants, rebalancing within the test slack. Otherwise retain failing $T_\rho$ and select common dimensions $s,t,1$ for the factors by dyadic classes. The lower load in \eqref{minimalCoverOfTubesByRhoUpperLower} gives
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


## Obligations

### O-patch:tubeTricotProp

Is the proof of `tubeTricotProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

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


## Text the new blocks refer to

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

`ellipsoidLem` is defined in block a58138387cf7ff99c of `new:positive-slices` (Lemma N1.7), statement:

[a58138387cf7ff99c]
\label{ellipsoidLem}
Let $U\subset\RR^n$ be convex with $0<|U|<\infty$, let $H$ be a hyperplane, and let $s>0$. If $|U\cap N_s(H)|=t|U|$ for $t>0$, then $U\subset N_{C_ns/t}(H)$.

`factoringConvexSetsProp` is defined in block b0076 of `factoringConvexSetsProp` (Proposition 4.6), statement:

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

## Statements the kept paragraphs of the patched proofs cite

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
