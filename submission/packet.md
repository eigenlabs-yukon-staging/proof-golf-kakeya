# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Direct angular selection and conditional grain moves
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 2cd745b11c89fb17c0b872bf67fa95a52fd8d3cd8330358ea4dfc5b11f664a2a (depth 4), 2746 lines, 51 pages
- resulting state: 2816e72ed6760bbd79d122cce823ab2f4d2c548832c4ddcbe7d2d1d28ce3075e (depth 5), 2687 lines, 50 pages
- cut: 59 lines (an entry must cut at least 54, one page)
- obligations: 12

## Operations

### Operation 1: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): The pointwise cap selection is built directly on the incident lists.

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


### Operation 2: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Select a single class of actual angular lists without separate multiplicity classes for points and their caps.

Removed by this operation (1 blocks):

[REMOVED b0348]
\begin{proof}
Using dyadic pigeonholing, we can select a number $\mu\geq 1$ and a $(\log 1/\delta)^{-1}$ refinement $(\tubes,Y_1)_\delta$ of $(\tubes,Y)$ with the property that $\#\{T\in\tubes\colon x\in Y_1(T)\}\sim\mu$ for each $x\in\bigcup_{T\in\tubes}Y_1(T)$. Apply Lemma \ref{findingGoodBroadness} to each point $x\in \bigcup Y_1(T)$. We obtain a scale $\rho_x\in[\delta,1]$, and a set of disjoint $\rho_x$ balls $\mathcal{B}_x$ (each ball in $\mathcal{B}_x$ is a subset of $S^2$). After further dyadic pigeonholing we can select the following:
\begin{itemize}
	\item A common scale $\rho$;
	\item Multiplicities $\nu \geq 1$ and $N\lesssim\rho^{-\boldsymbol{\beta}}$;
	\item A set $\mathcal{B}$ of $\rho$ balls (each ball in $\mathcal{B}$ is a subset of $S^2$), whose $100\rho$ neighbourhoods are disjoint;
	\item A $\gtrsim (\log 1/\delta)^{-1}$ refinement $(\tubes,Y_2)_\delta$ of $(\tubes,Y_1)_\delta$.
\end{itemize}
We can select the above numbers and sets so that the following property holds: for each $x\in \bigcup_{\tubes} Y_2(T)$, the set of unit vectors $\{\dir(T)\colon x\in Y_2(T)\}\subset S^2$ can be covered by a union of $N$ balls from $\mathcal{B}$, and for each such ball, we have that the set $B\cap \{\dir(T)\colon x\in Y_2(T)\}$ has cardinality $\nu$ and is broad with error $O(1)$ inside $B$.


### Operation 3: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Charge erasures to angular lists and bound the number of active hosts by their actual incidence.

Removed by this operation (1 blocks):

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 4: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Test the length condition only after the width test succeeds and replace short grains directly.

Removed: the statement below and its 1 proof blocks (18 lines).

[REMOVED b0433]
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


### Operation 5: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): The conditional length replacement is proved within the iteration.

Removed by this operation (1 blocks):

[REMOVED b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### Operation 6: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Test only the currently unresolved condition, so the length reset needs no standalone trichotomy.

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


### Operation 7: patch `new:assigned-convex-factoring` (Proposition N1.5)

Submitter's reason (a hint, never evidence): The original capacity bounds all low-load costs, so no abstract graph pruning is needed.

Removed by this operation (1 blocks):

[REMOVED a49712ac63c670866]
Merge coincident boxes and denote the retained assigned family by $\mathcal V_0$. With $A=2C_1D^3$, the incidence sum for the $D$-dilates is at most $A\#\mathcal V_0$, so at least half the members belong to at most $2A$ dilated boxes. Sample each box independently with probability $p=1/(4A)$. Retain a member of degree at most $2A$ only if its assigned box is sampled and no other sampled dilated box contains it, giving probability at least $p/2$. With $R$ retained members, $S$ sampled boxes, and $H=mw/(8C_1v)$, we have $\mathbb E(R-HS)\geq p\#\mathcal V_0/8$. Fix a realization attaining this bound. Apply Lemma \ref{graphRefinementLemma} to the assignment graph with one edge per member. Since $R\ge HS$, it keeps at least $R/2$ members in boxes of load at least $h=H/4$.


### Operation 8: patch `new:assigned-convex-factoring` (Proposition N1.5)

Submitter's reason (a hint, never evidence): Use the same capacity in the two relative tests.

Removed by this operation (1 blocks):

[REMOVED a47ad7477f526ce71]
Each surviving box contains between $h$ and $2mw/v$ of the remaining members $\mathcal U^{\prime}$, and no member belongs to a second surviving $D$-dilate. This gives balance and \eqref{lotsOfUinW} since $\CKT(\mathcal U^{\prime})\leq 2m$. A convex test set containing some boxes contains their disjoint assigned populations, so $\#\mathcal W[Q]\leq64C_1|Q|/w$. Likewise $\#\mathcal U^{\prime}[Q]\leq2m|Q|/v$ for any convex $Q\subset W$, giving the normalized Frostman bound $O(1)$ by John comparability. We have $\#\mathcal U^{\prime}\geq N/(128C_1D^3LP)$. The bound $LP\lesssim(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ proves the claimed retention and error.


### Operation 9: remove `graphRefinementLemma` (Lemma 4.7)

Submitter's reason (a hint, never evidence): The direct bound on discarded load removes its only application.

Removed: the statement below and its 0 proof blocks (3 lines).

[REMOVED b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}


### Operation 10: remove `new:initial-grain-data` (Lemma N3.3)

Submitter's reason (a hint, never evidence): The grain iteration uses only the broad cover and the direct small-radius exclusion.

Removed: the statement below and its 2 proof blocks (15 lines).

[REMOVED a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.


### Operation 11: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): The point-level parent count excludes an inadmissible starting radius directly.

Removed by this operation (1 blocks):

[REMOVED ac3818f91efccd2f0]
Use $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\min(\zeta/2,1))$. Choose $\eta_0<\cdots<\eta_{N+1}$ as below, with total loss below $\zeta/2$ including final factoring. Apply Lemma \ref{existsTwoScaleGrainsLem} to the $\delta^{\eta_0}$ dense input with tolerance $\eta_1$. Its volume conclusion gives (A), and the other conclusion supplies the common hypotheses at tolerance $\eta_1$.


### Operation 12: add `new:global-planar-interface` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Preserve the assigned interface.

New lemma, label `EiContainedInPlane`, printed as Lemma N5.1.

[NEW a5350ba0ae60664e4]
\label{EiContainedInPlane}
Under the hypotheses of Corollary \ref{LemEiContainedInPlaneRescaled} with $r=1$, there is a plane whose $O(\delta)$-neighborhood contains a $\gtrsim\delta^\eps$ share of the shaded incidence.

[NEW a7c0fe6137175396f]
The middle plane of the output prism from Corollary \ref{LemEiContainedInPlaneRescaled} has this property by its short width and retained incidence.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a2209b901ce281f5d]
At each occupied point start with the full incident list of tube directions, allowing repetitions. While over half remains, choose a cap $B(v,s)$, $\delta\le s\le1$, which maximizes remaining count divided by $s^{\boldsymbol\beta}$. Record its contained list and delete all remaining entries in $B(v,1000s)$. A bounded number of unit caps covers the sphere, so each recorded list contains $\gtrsim s^{\boldsymbol\beta}$ times the original count. Maximality gives the cap bound at every radius at least $\delta$ for the recorded list, and bounds each deletion by a fixed multiple of its recorded count, also when the deleted radius exceeds one. Thus a fixed share is recorded.

[NEW a106b27aff46f8a91]
Choose a common dyadic radius $\rho$ and a recorded list size class $[\nu,2\nu)$ by integrated count. The chosen caps at any given point have comparable radii and centers separated by more than $100\rho$ from the greedy deletions. There are $O(\rho^{-\boldsymbol\beta})$ lists there, by their lower fractions of the full entering count. Retain each label's shade $Y_2(T)$ at exactly the points surviving these two selections.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[NEW a05f2a086d67185d2]
If a parent-point list retains fewer than $\lambda\nu$ entries, erase it. For each original angular list at that point, only $O(1)$ parents that can contain one of its fine tubes occur: all such parents pass through the point and have axes within $O(\rho)$ of that class or its antipode, so phase packing gives the bound. Each erased parent-point list costs at most $\lambda\nu$, and each active angular class has $\nu$ or more original entries. Thus the total charge is at most $O(\lambda)\sum_T|Y_2(T)|$. Take $\lambda$ a sufficiently small subpower multiple of the retained incidence fraction. Any retained parent-point list meets only $O(1)$ angular classes, and the cap bound for those original lists gives relative error $O(\lambda^{-1})$. Indeed inverse parent normalization sends a cap of radius $v$ on the occurring directions into a physical cap of radius $O(\rho v)$ by the transverse slope formula.

[NEW a2e7e8cc67c2d8c86]
At a point the retained lists are disjoint by the partition property and each has at least $\lambda\nu$ entries. The entering angular lists give total count $O(\rho^{-\boldsymbol\beta}\nu)$, so at most $O(\lambda^{-1}\rho^{-\boldsymbol\beta})$ parents are active. The balanced partitioning cover is the actual one just selected.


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

[NEW ac839975051e578c2]
Put $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\zeta/2)$. Set $N_0=\#\tubes$. At bounded-below $\delta$ or $\omega\ge8$, a single shade gives (A) by packing. Otherwise apply Corollary \ref{coveringTubesBroadCor}. If $\rho<\delta^{1-\omega/100}$, the active parent count and phase packing inside each parent give fine multiplicity $\lessapprox_\delta\rho^{-\boldsymbol\beta}(\rho/\delta)^2\ll\delta^{-\omega/2}$, since $\boldsymbol\beta\le\omega/100$. The retained incidence gives (A) by $N_0\delta\gtrsim\delta^\eta$ from the singleton slab test.

[NEW ac957a8a06c86d96d]
Otherwise use Corollary \ref{grainsDecompFromBroadCor}; failure of (A) and the same slab test give its small-union hypothesis for tolerance less than $\omega/4$. The broad extraction has subpower loss, so for small entering tolerance the result meets the hypotheses of the moves with tolerance $\eta_1$. The fine convex test decreases and the slab error costs at most the inverse fine population fraction.

[NEW a835a46e911dcf580]
At stage $j$ use tolerance $\eta_{j+1}$ in the move and assume the entering hypotheses at tolerance $\eta_j$. If $\rho>\delta^{\boldsymbol\omega/100}$, apply Lemma \ref{squareGrainsGetLonger}. Its (B) is excluded, so either its volume output holds or its length grows and we restart. When $\rho\le\delta^{\boldsymbol\omega/100}$, apply Lemma \ref{WiderGrainsSmallCKT}. Its (A) ends the proof. In (C), the length does not fall and the radius grows by $\delta^{-\boldsymbol\zeta/1000}$, so restart. Its (B) makes the local convex test true without changing the radius or the dimensions.

[NEW a22c2c9cd997ef3e8]
On the width (B) output, stop the moves if $c\ge\delta^{\boldsymbol\zeta}(\rho/\delta)(\#\tubes_\rho/\#\tubes)$. If this fails, use Corollary \ref{grainsDecompFromBroadCor} on that output with a new tolerance to replace the grains at the same radius. Its small-union hypothesis follows from failure of (A) and $(\#\tubes)\delta\gtrsim\delta^{O(\eta_{j+1})}$ by the singleton slab test. It gives length at least a fixed multiple of $(\rho/\delta)(\#\tubes_\rho/\#\tubes)$ before the corollary's refinement, so the length increases by at least $\delta^{-\boldsymbol\zeta/2}$ for small $\delta$. The corollary gives the common hypotheses again by monotonicity of the convex test and the inverse population fraction for the slab test.

[NEW ac7e2426b9f1f441a]
A length increase occurs $O(1/\boldsymbol\zeta+1/\boldsymbol\omega)$ times, and between such increases the radius increases $O(1/\boldsymbol\zeta)$ times. This supplies a fixed bound $N$ for all applications. Choose $\eta_{N+1}$ and then previous tolerances backwards, with total retention and error losses below $\zeta/2$ before the final slab factoring. Count each corollary application as a separate step. Choose the volume constants over the finitely many steps, absorbing the earlier incidence losses with the backward choices.

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.


### `new:assigned-convex-factoring` (Proposition N1.5) after this entry, in full

[a69f527c06a29bff0]
\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^3$, each of which contains a ball of radius $\delta$. For a fixed $D\geq1$ and $N=\#\mathcal U$, take $K=CD^3(1+\log(2+N))(1+\log(2+\delta^{-1}))^3$ for a sufficiently large constant. Thus $K\lessapprox_\delta1$ when $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^3$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate} There is always a choice of rectangular boxes for which each retained member belongs only to its assigned box among the concentric $D$-dilates. If the input consists of unit-length tubes in a fixed $1/100$-tube centered at the origin, each output box has length two and dyadic short dimensions at most one. It lies in a fixed concentric dilation of any tube containing the input family.

[acd97ad4a9ecdcdcb]
If $\CFC(\mathcal U)=1$, use the unit ball as the sole factor, since $\CKT(\mathcal U)=N|U|$. Its upper Katz--Tao and normalized lower Frostman constants are one, and the load inequality holds for $K\geq |B(0,1)|$. If $\CKT(\mathcal U)=1$, use each body as its own factor: the above test is the original one and a singleton in John coordinates has bounded Frostman constant. The rectangular alternative below is available also in these cases.

[a7f15afa24771da71]
Write $v=|U|$ for $U\in\mathcal U$. While any members remain, maximize their Katz--Tao ratio over convex test sets and delete all members in a maximizing set, assigning them to that set. A maximizer exists among the finite collection of closed convex hulls of subfamilies. The ratios decrease along this process and lie in $[1,N]$. Enclose each maximizing set in the box of its dilated John ellipsoid, rounding the sorted semiaxes up to the dyadic grid starting at $\delta$. For unit tubes in the fixed narrow tube, the hull lies in $B(0,3/5)$ and contains a unit segment. Center its long interval at the midpoint of the extreme projections and set the length to two. The second John semiaxis is at most $1/100$, since the two longest ellipsoid axes span a plane with a line perpendicular to the narrow tube. Thus the enlarged and rounded shorter sides are at most one. The boxes lie in a fixed John dilation of the hull, hence in a fixed concentric dilation of any tube containing the input. This enlarges volume by at most an absolute factor $C_1$, and there are at most $P=O((1+\log(1/\delta))^3)$ box dimensions. Jointly pigeonhole the box dimensions and the dyadic ratio level $[m,2m)$, retaining at least $N/(LP)$ assigned members, where $L=1+\lfloor\log_2 N\rfloor$. The suffix starting with the first selected step has Katz--Tao constant at most $2m$. Every selected box of common volume $w$ contains at least $mw/(C_1v)$ of its originally assigned members and at most $2mw/v$ members of that suffix.

[NEW a95f5c72c69b82162]
After merging coincident boxes, write $M$ for the assigned population. There are at most $C_1Mv/(mw)$ boxes. The sum of containment degrees in their $D$-dilates is at most $AM$ with $A=2C_1D^3$. Sample with probability $p=(4A)^{-1}$ and retain each degree-$\le2A$ body only if its assigned box is the unique sampled dilate containing it. The expected retained count is at least $pM/4$. Fix a sample attaining that count. Delete all boxes of load below $h=pmw/(8C_1v)$, which costs at most $pM/8$ by the bound on the number of original boxes.

[NEW a03319855f19f83cd]
Each surviving box has load between $h$ and $2mw/v$ with padded uniqueness. Since $\CKT(\mathcal U')\le2m$, this gives balance and \eqref{lotsOfUinW}. A convex test containing boxes contains their disjoint assigned loads, giving $\#\mathcal W[Q]\le 2m|Q|/(vh)$. The suffix bound inside each $W$, divided by its assigned count, gives the lower relative convex test by John comparability. These errors are $O(D^3)$. The retained count is at least $pN/(8LP)$, which proves the stated $K$.


## Obligations

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:new:assigned-convex-factoring

Is the proof of `new:assigned-convex-factoring` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:global-planar-interface

Is the proof of the new unit `new:global-planar-interface` (operation above) a complete and correct proof of its statement?

### O-frame:graphRefinementLemma@b0080

The fixed passage below (block b0080 of `frame:4.2`) refers to `graphRefinementLemma`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}

Fixed passage:

[b0080]
\noindent Lemma \ref{graphRefinementLemma} is proved via iteratively removing those vertices that have few neighbours. See e.g.~ \cite{DvGo15} for a proof.


### O-frame:findingGoodBroadness@b0346

The fixed passage below (block b0346 of `frame:7.1`) refers to `findingGoodBroadness`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}

Fixed passage:

[b0346]
\begin{rem}
Lemma \ref{findingGoodBroadness} is similar to the standard ``two-ends'' broadness reduction. However, the standard two-ends broadness reduction typically replaces $\mathcal{V}$ by $\mathcal{V}\cap B$ for a \emph{single} $\rho$ ball $B$. The resulting set has cardinality $\gtrsim\rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.  For our applications, this would have introduced an unacceptably large reduction in the cardinality of $\mathcal{V}$.
\end{rem}


### O-frame:findingBroadScale@b0367

The fixed passage below (block b0367 of `frame:7.2`) refers to `findingBroadScale`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Fixed passage:

[b0367]
Given a pair $(\tubes,Y)_\delta$, Lemma \ref{findingBroadScale} allows us to find a set $\tubes_\rho$ for which the pairs $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ are broad. The next result says that under suitable hypotheses, $\tubes_\rho$ will factor $\tubes$ with respect to the Frostman Slab Wolff axioms. The precise statement is as follows.


### O-frame:findingBroadScale@b0397

The fixed passage below (block b0397 of `frame:7.3`) refers to `findingBroadScale`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Fixed passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-frame:existsTwoScaleGrainsLem@b0399

The fixed passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Fixed passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-frame:existsTwoScaleGrainsLem@b0400

The fixed passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Fixed passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-frame:existsTwoScaleGrainsLem@b0402

The fixed passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a6cbfa36565acb948]
\label{existsTwoScaleGrainsLem}
For $\boldsymbol\zeta\leq1$, a shaded $\delta$-tube family either has union $\gtrapprox_\delta\delta^{\boldsymbol\omega/2}$ times its shaded mass, or has a subpower refinement broad with subpower error relative to a balanced partitioning $\rho$-cover with $\rho\in[\delta^{1-\boldsymbol\omega/100},1]$.\label{findingBroadScale}
Suppose also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For each $\eps>0$ there are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense input with $\CKT,\FS\leq\delta^{-\eta}$ satisfies (A) of \eqref{volumeLowerBoundConclusionA}, or (C) a $\delta^\eps$ refinement, cover and grains meeting the common input of the moves in Section \ref{movesParallelStructureSec} with tolerance $\eps$ and $a=\delta$.

Fixed passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


### O-frame:replaceGrainsWLongerEnsureLargeC@b0421

The fixed passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0433]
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

Fixed passage:

[b0421]
\begin{center}
\begin{tabular}{ | m{0.9cm} | m{1.9cm} | m{6cm}| m{6cm}| }
 \hline
{\bf Move} & {\bf Lemma} & {\bf Conclusion (B), Item (iv)} & {\bf Conclusion (C), Item (v)} \\
\hline
\#1 & \ref{replaceGrainsWLongerEnsureLargeC} & $c \geq \delta^{\boldsymbol{\zeta}} (\rho/\delta)\ (\#\tubes_\rho / \#\tubes_\delta)$ & $\tilde c\geq \delta^{-\boldsymbol{\zeta}}c$, $\tilde a=\delta,$ and $\tilde\rho=\rho$ \\
\hline
\#2 & \ref{squareGrainsGetLonger}  & $\rho\leq \delta^{\boldsymbol{\omega}/100}$ & $\tilde c\geq \delta^{-\boldsymbol{\omega}/100}c $ \\
\hline
\#3 & \ref{WiderGrainsSmallCKT}  & $\CKT^{\operatorname{loc}}(\mathcal{P}')\leq \delta^{-\boldsymbol{\zeta}}$ & $\tilde\rho\geq \delta^{-\boldsymbol{\zeta}/1000}\rho $ and $\tilde c\geq c$ \\
\hline
\end{tabular}
\end{center}


## Text the new blocks refer to

`LemEiContainedInPlaneRescaled` is defined in block aaa6804d062a9210b of `new:local-planar-exits` (Corollary N4.4), statement:

[aaa6804d062a9210b]
\label{LemEiContainedInPlaneRescaled}
Given $\eps,\beta>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. There are nested prisms of dimensions comparable to $\delta,c,c$ and $\delta,r,r$. The inner prism lies in the $h/2$-ball about a retained point and contains subshades retaining $\gtrsim\delta^\eps$ of the incidence and mass $\gtrsim\nu\delta^{1+\eps}c^2$. Each retained tube exits the inner prism through its long ends, with the projected axial choice of Remark \ref{remarkLongEndsExitSquareGrain} when the contributing directions have axial speed bounded below.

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

`grainsDecompFromBroadCor` is defined in block b0395 of `grainsDecompFromBroadCor` (Corollary 7.17), statement:

[b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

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

## Statements the kept paragraphs of the patched proofs cite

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
