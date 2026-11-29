# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Round occupancy and grain progress
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 70b2fc9797a3fdbbab5dfa7d2fd01b3683fcd2a8b69a69e66c99d3e13610f85c (depth 1), 4272 lines, 80 pages
- resulting state: 82266b2f24450889a22725f63a2e25bb464211b0b0bbfcd8ae09f6958eed2f5b (depth 2), 3764 lines, 70 pages
- cut: 508 lines (an entry must cut at least 54, one page)
- obligations: 27

## Operations

### Operation 1: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Caps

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


### Operation 2: add `new:phase-broad-cover` (Lemma N2.1)

Submitter's reason (a hint, never evidence): Common cap selection

New lemma, label `centeredBroadCover`, printed as Lemma N2.1.

[NEW adb9247cd9b74b1db]
\label{centeredBroadCover}
Let $(\tubes,Y)_\delta$ be a shaded tube family and $\gamma>0$. There is a subpower refinement with a balanced partitioning cover at radius $\rho\in[\delta,1]$, with at most $\lessapprox_\delta\rho^{-\gamma}$ active parent shaded unions per point. The refinement is broad with exponent $\gamma$ and error $O_\gamma(1)$ relative to the cover. The parents may be chosen to be threefold dilations of unit capsules, or genuine unit capsules if the child midpoints are their axes' closest points to the origin.

[NEW a80a42678bb83bca1]
\label{findingGoodBroadness}At each point retain one tube per unoriented direction at bounded packing cost. The following cap selection applies to any finite direction set of size $m$. Maximize $r^{-\gamma}$ times the remaining count of a cap over dyadic $r\in[\delta,1]$, also including the endpoints, and centers from an $r/10$ net. Keep the maximizing cap and delete directions within $1000r$ of its center. Iterate until at least half the directions have been deleted. The deleted region is covered by boundedly many net caps of that radius, so the selected count is a fixed fraction of the deleted count. Each selected cap has count at least a constant times $r^\gamma m$ by the radius-one test. The same maximality, testing each smaller cap by boundedly many net caps at a comparable radius, gives relative broadness. At equal radii the cap centers are separated by $999r$.

[NEW aa9b2083cf89ce2a0]
Pigeonhole one radius $r$ and one cap population class by incidence, trimming the caps to a common count $\nu$. Bin the input axes in direction and transverse intercept cells of mesh $r/100$. Assign each to its cell, whose representative axis defines a parent centered at the closest point to the origin. For centered input, corresponding endpoints differ by less than $r/2$, so each parent can be a genuine unit capsule of radius $2r$. For arbitrary input the unit ball bounds the axial projections in $[-1,1]$, so use a length-three capsule of radius $2r$, a threefold-dilated unit capsule. If $2r>1$ take one radius-one capsule through the origin with the prescribed axial length. In the other cases, conflict coloring at angular and transverse distances $O(r)$ excludes common children and half-volume overlaps by phase comparison. The bounded degree allows a color of constant incidence mass.

[NEW aacb8d028b62ab889]
At a point a surviving parent sees only one selected cap, and a cap sees boundedly many parents since the point fixes the intercept up to $O(r)$. Drop parent-points of count below $c\nu$. A cap loses at most $O(c\nu)$ through this pruning, so small fixed $c$ preserves a fixed share of the colored incidence. The remaining lists inherit the relative cap bounds, since they retain at least $c\nu$ directions of their assigned caps. Slopes in the parent normalization are divided by $\rho$, so normalized test radii correspond to physical radii up to absolute factors. There are $O(r^{-\gamma})$ active caps per point. Select whole parents by a dyadic population class to make the cover balanced.


### Operation 3: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Dilated phase cover

Removed by this operation (3 blocks):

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

[REMOVED b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 4: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assigned proxy groups

Removed by this operation (2 blocks):

[REMOVED b0590]
Fix a prism $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ and a point $x\in Y(Q)$. The set of prisms $P\in\mathcal{P}_Q$ with $x\in Y'(P)$ point in directions that satisfy $\angle(\dir(P),\dir(Q))\leq\tilde\rho$, and this set of directions is $\rho$-separated and broad with error $\lessapprox_\delta 1$ at scales $\geq\rho$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$. For each such $P$ (contained in a $\rho$ tube $T_{\rho}$), the set of tubes $T\in\tubes[T_\rho]$ with $x\in Y'(T)$ are broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ at scales $\geq\delta$, inside a cap of diameter $\rho$ centered at $\dir(P)$. Thus by Lemma \ref{broadnessAcrossScales} (broadness combines across scales) and Items (ii) and (iii) of Definition~\ref{twoScaleGrainsDecomp}, we have that the set of tubes $T\in\tubes'$ associated to the point $x\in Y(Q)$ point in directions that are broad with error $\lessapprox_{\delta}\delta^{-2\eps_2}$ at scales $\geq\delta$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$.

[REMOVED b0591]
Note that even though the conclusion of Lemma~\ref{broadnessAcrossScales} is a statement about multi-sets, here it is also true in the sense of sets.  Indeed,  Item (ii) of Definition~\ref{twoScaleGrainsDecomp} says that for each point $x\in \bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}}}Y(Q)$, we have that the sets
$\{ \dir (T):  T\in \tubes[T_\rho] \text{ and } x\in Y'(T)\cap Y'(P)\}$ are disjoint, as $P$ ranges over the elements of $\bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}} } \mathcal{P}_Q$ that are contained in $T_\rho$.
 In particular, we can construct a set $\tubes_{\tilde\rho}$ of $\tilde\rho$ tubes that covers $\tubes'$, so that $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ relative to  $\tubes_{\tilde{\rho}}$.


### Operation 5: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assigned proxy groups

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


### Operation 6: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assigned proxy groups

Removed by this operation (17 blocks):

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

[REMOVED b0540]
\medskip

[REMOVED b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}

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

[REMOVED b0550]
\medskip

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


### Operation 7: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assigned proxy groups

Removed by this operation (23 blocks):

[REMOVED b0556]
\noindent{\bf Step 9.}
We shall now return to the start of Step 7, except, instead of assuming \eqref{thetaBig}, we will instead suppose that
\begin{equation}\label{thetaSmall}
\theta< \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
Informally, \eqref{thetaSmall} says that the prisms $V\in\mathcal{V}_{T_\tau}$ are flat.

[REMOVED b0557]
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

[REMOVED b0558]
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

[REMOVED b0559]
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

[REMOVED b0560]
Abusing notation, we will refine $\tubes^{\dag}$ so that each $T^\dag\in\tubes^\dag$ satisfies \eqref{YXBigShading}. By dyadic pigeonholing and replacing $\tubes^\dag$ by a $\approx_\delta 1$ refinement (abusing notation, we will continue to refer to this set as $\tubes^\dag$), we can select a number $M$ and a set $\mathcal{X}$ of essentially distinct $\rho\times\frac{\tau' \rho}{\theta}\times 1$ prisms of cardinality $\#\mathcal{X}=M^{-1}(\#\tubes^\dag)$, so that
\begin{itemize}
	\item[(a)] For each $X\in\mathcal{X}$, there are $\sim M$ tubes $T^\dag\in\tubes^\dag$ with $T^\dag\subset X$ and $X(T^\dag)$ comparable to $X$. Denote this latter set by $\tubes^\dag_X$.
	\item[(b)] Each set $\tubes^\dag[X],\ X\in\mathcal{X}$ has the same cardinality (up to a factor of 2).
\end{itemize}
Note that $\tubes^\dag_X\subset\tubes^\dag[X]$, but the two sets need not be equal; it could be the case that $\#\tubes^\dag[X]$ is much larger than $\#\mathcal{X}$. In particular, $\tubes^\dag = \bigsqcup_{X\in\mathcal{X}}\tubes^\dag_X$, but $\mathcal{X}$ might not be a partitioning cover of $\tubes^\dag$. For example, there could exist a tube in $\mathbb{T}^{\dag}[X]$ that is contained in a different prism $V'$; such a tube will be also be contained in the set $\mathbb{T}^{\dag}_{X'},$ where $X'$ a prism with orientation compatible with $V'$ (recall Figure \ref{boxControllsHairbrushFigure}). In particular, it is possible that $X$ and $X'$ intersect transversely.

[REMOVED b0561]
\medskip

[REMOVED b0562]
\noindent{\bf Step 10.}
In Step 9 we fixed a choice of $\tau$ tube $T_{\tau}\in \tubes_{\tau}$ and a $\theta\times\tau'\times 1$ prism $V\in\mathcal{V}_{T_{\tau}}$. We then constructed a pair $(\mathcal{X},Y)_{\rho\times\frac{\tau'}{\theta}\rho\times 1}$. The set $\mathcal{X}$ depended on the choice of prism $V\in\mathcal{V}_{T_{\tau}}$; we will highlight this dependence by writing $\mathcal{X}_V$. In this step we will analyze the interaction between different collections $\mathcal{X}_V$.

[REMOVED b0563]
Define $\mathcal{V} = \bigcup_{T_\tau\in\tubes_\tau}\mathcal{V}_{T_\tau}$. Note that $\mathcal{V}$ is a set of $\theta\times\tau'\times 1$ prisms contained in $W$ (the set $W$ was fixed at Step 5). The quantity $M$ from Step 9 depends on the choice of $V$, but after pigeonholing and refining $\mathcal{V}$ we may suppose that this number is the same (up to a factor of 2) for every $V\in\mathcal{V}$.

[REMOVED b0564]
We will first  consider the case where
\begin{equation}\label{notTooMuchOverlap}
\# \mathbb{T}^{\dag}_X \sim M \leq \delta^{-\boldsymbol{\zeta}/100}\frac{|X|}{|T^\dag|}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds.

[REMOVED b0565]
Recall from Figure \ref{boxControllsHairbrushFigure} that the prisms $X\in\mathcal{X}_V$ and $V$ have compatible orientations, in the sense that $X^V$ is a prism of dimensions comparable to $\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1$. Thus we will refer to the set $(\mathcal{X}_V^V,Y^V)_{\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1})$ as $(\tubes_{\frac{\rho}{\theta},V},Y_V)_{\frac{\rho}{\theta}}$.

[REMOVED b0566]
We claim that
\begin{equation}\label{minOverlappingVs}
		\textrm{the sets}\ \Big\{\ \bigcup_{ X\in \mathcal{X}_V} Y(  X),\ V\in\mathcal{V}\Big\}\quad\textrm{are}\ \leq\delta^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
	\end{equation}
This claim follows from combining \eqref{boundedOverlapSets} and \eqref{disjointSetsV} (and noting that $\tau^{-\boldsymbol{\beta}}\leq \delta^{-\boldsymbol{\beta}}$).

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


### Operation 8: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Assigned proxy groups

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


### Operation 9: add `new:transverse-prism-family` (Corollary N2.2)

Submitter's reason (a hint, never evidence): Transverse

New corollary, label `prismsWithTangentPlanes`, printed as Corollary N2.2.

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

[NEW a59bf5e15ba28251f]
For each shaded point of $P_0$, one member of the pair attaining the angular diameter makes angle at least half that diameter with $P_0$. Thus Lemma \ref{OnePrismWithTangentPlanes} applies with $\theta=\max(a/b,\min(1,\theta_{\operatorname{min}}/3))$. Its neighborhood is contained in the one in the claim and has comparable volume.


### Operation 10: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Per-grain angle test

Removed by this operation (14 blocks):

[REMOVED b0511]
Let $\mathcal{P}_3=\mathcal{P}_2$. By dyadic pigeonholing, we can select a number $\theta_0\in [\frac{a}{b},1]$ and a $(\log 1/\delta)^{-1}$ refinement $(\mathcal{P}_3,Y_3)_{a\times b\times c}$ of $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ so that for each $x\in\bigcup_{P\in\mathcal{P}_3}Y_3(P)$, we have $\theta(x)\sim\theta_0$, where $\theta(x)$ is as defined in Definition \ref{thetaMinDefn}.

[REMOVED b0512]
We first consider the case where $\theta_0\geq \delta^{-\eps_1}(a/b)$. Our goal is to show that Conclusion (A) holds. Let $\mathcal{P}_3'\subset\mathcal{P}_3$ be the set of those prisms for which $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$. Then for each $x\in Y_3(P_0)$, we have

[REMOVED b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
\end{equation}

[REMOVED b0514]
Recall that \eqref{thickenedNeighbourhoodDense} holds for each $P_0\in\mathcal{P}_3'$, and $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ is a $\gtrapprox_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$. After replacing $(\mathcal{P}_3', Y_3)_{a\times b\times c}$ by a further $\sim 1$ refinement $(\mathcal{P}_3', Y_3')_{a\times b\times c}$, we can suppose that for each $x\in \bigcup_{P\in\mathcal{P}_3'}Y'_3$, we have
\[
\Big|N_{b \theta_0}(x) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta_0}(x)|.
\]

[REMOVED b0515]
Finally, if $(\tubes_1,Y_1')_\delta$ is the refinement of $(\tubes_1,Y_1)_\delta$ induced by $(\mathcal{P}_3',Y_3')_{a\times b\times c}$, then by Definition~\ref{twoScaleGrainsDecomp}, Item (ii), $(\tubes_1,Y_1')_\delta$ is a  $\approx_\delta 1$-refinement of $(\tubes_1,Y_1)_\delta$, and  for each $x\in\bigcup_{T\in\tubes_1'}Y_1'(T)$ we have
\begin{equation}\label{thickenedNeighbourhoodDenseBall}
\Big|N_{b \theta_0}(x) \cap \bigcup_{T\in\tubes_1'}Y(T)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta_0}(x)|.
\end{equation}

[REMOVED b0516]
Since $b\theta_0\geq \delta^{-\eps_1}a$, by Corollary \ref{corOfInflateTubesToSlabsLem} we see that Conclusion (A) holds, provided we select $\eta>0$ sufficiently small depending on $\eps_1$, and select  $\alpha\leq \eps_1 \boldsymbol{\omega}/2$.

[REMOVED b0517]
Henceforth we shall suppose that $\theta_0\leq \delta^{-\eps_1}(a/b)$, i.e.
\begin{equation}
\sup_x \sup_{P,P'\in (\mathcal{P}_3)_{Y_3}(x)}\angle\big(\Pi(P),\ \Pi(P')\big) \leq \delta^{-\eps_1}(a/b).
\end{equation}

[REMOVED b0518]
\medskip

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


### Operation 11: add `new:weighted-transverse-prisms` (Lemma N2.3)

Submitter's reason (a hint, never evidence): Transverse

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N2.3.

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

[NEW aa89ac9c0bf48886a]
Put $H=1+\max(0,\log(1/a))$, $h=c_0\lambda b\theta/H$ and $E_0=Y_0(P_0)$, with $c_0$ small. The angle condition puts $E_0$ in the shaded union. If $h\le Ca$ for large fixed $C$, then $|E_0|\ge\lambda abc\gtrapprox_a\lambda^4 b\theta bc$. Otherwise the supremum angle is at least $\theta/2$. Keep a dyadic level $\theta_1$ of shaded mass $\gtrsim|E_0|/H$. With $r=h/\theta_1$ we have $a\le r\le\min(1,b/100)$. Strips within $3r$ of the four tangential faces have volume $O(ra(b+c))\lesssim c_0\lambda abc/H$. Discarding them leaves $\gtrsim\lambda abc/H$.

[NEW a1144e36e294f359f]
Tile the base set by cubes of side $r/100$. For each point $y$ in a cube choose an incident prism of angle comparable to $\theta_1$ and take its shading in $B(y,r)$. Regularity gives shaded volume $\gtrapprox_a\lambda ar^2$. These portions lie in $N_{b\theta}(P_0)$: the tangential coordinates stay inside the base faces, and the normal displacement is $O(a+r\theta_1)\leq b\theta$. For each occupied cube, normalize by scaling its normal coordinate by $h^{-1}$ and the two others by $r^{-1}$. In a bounded box the base anchors then have thickness $t=a/h$ and the incident pieces lie in slabs of thickness $O(t)$ with normal tangential projections bounded below. Indeed the scaled normal coefficients are $h$ times the original normal component and $r$ times the tangent components, of magnitude comparable to $\theta_1 r=h$. Each incident piece has normalized shading volume $\gtrapprox_a\lambda t$.

[NEW ad9acb7235af2a9a3]
For a cube with anchor mass $M$, keep one fixed small cap of the incident normals retaining a constant fraction of $M$. In the direction of the cap center's tangential projection, Fubini finds a line with normalized anchor length $\gtrsim M/(ar^2)$, because the transverse area of the base is $O(t)$. Pick $J\gtrsim M/(tr^2a)$ anchors spaced by $t$ on this line and index them in order. If slabs $i,j$ meet, a common point in the bounded box gives $t|i-j|\lesssim t+|v_i-v_j|$ by the two slab equations and the transverse projection bound, where $v_i,v_j$ are the normals. Thus for $|i-j|$ above a constant the overlap volume is $O(t/|i-j|)$ by projection onto the plane of the normals; for closer indices it is $O(t)$. The squared $L^2$ norm of the sum of shadings is $O(Jt\log(2J))$.

[NEW af6f2001abbbc72a7]
Cauchy--Schwarz gives normalized union size $\gtrapprox_a\lambda^2 Jt\gtrapprox_a\lambda^2 M/(ar^2)$, using $J=O(1/t)$ by taking a maximal separated set. Undo the scaling to get $\gtrapprox_a\lambda^2(h/a)M$. The physical neighborhoods for distinct cubes overlap only a bounded number of times. Summing over cubes gives $\gtrapprox_a\lambda^2(h/a)\lambda abc/H\gtrapprox_a\lambda^4 b\theta bc$, which is the claimed bound because $b\theta\geq a$ and $\theta\leq1$.


### Operation 12: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Transverse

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


### Operation 13: remove `prismsWithTangentPlanes` (Corollary 5.13)

Submitter's reason (a hint, never evidence): Transverse

Removed: the statement below and its 0 proof blocks (8 lines).

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}


### Operation 14: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Absolute density mask

Removed by this operation (4 blocks):

[REMOVED b0504]
First, we may suppose that
\begin{equation}\label{aAlmostDeltaStep3}
a\leq \delta^{1-\eps_1},
\end{equation}
or else Conclusion (A) immediately holds, provided we choose $\alpha$ and $\eta$ sufficiently small depending on $\eps_1$. The argument is identical to the argument in Step 1 of the proof of Lemma \ref{squareGrainsGetLonger}.

[REMOVED b0505]
Next we will regularize the set $\tubes$. By dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\gtrsim(\log 1/\delta)^{-1/\eps_1}$ refinement $(\tubes_1,Y_1)_\delta$, we can suppose that

[REMOVED b0506]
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

[REMOVED b0507]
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


### Operation 15: add `new:occupied-ball-cutoff` (Lemma N2.4)

Submitter's reason (a hint, never evidence): Marks.

New lemma, label `unsaturatedGrainMask`, printed as Lemma N2.4.

[NEW aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.

[NEW a9159af10d482ffb8]
At dyadic $r\in[\delta,1]$ mark $x$ with $|B(x,r)\cap U|>\lambda r^3$, $\lambda=\delta^{-t}(\delta/r)^{\omega+\sigma}$. If marks carry $\delta^{2z}$ of incidence, at least $\gtrsim\delta^{2z+\eta}n$ tubes have marked mass $\gtrsim\delta^{2z+\eta}u$. Their marked balls give dense $Cr$ anchors by axial capacity $O(ru)$ per interval of length $r$. Assign to dilates of a separated net, color conflicts by packing and balance counts $k$ by mass. For $J$ anchors, $Jk\gtrapprox_\delta\delta^{2z+\eta}n$. Their convex constant is $M\lesssim\delta^{-\eta}r^2/(ku)$ by disjoint assignments, and their slab constant $L\lessapprox_\delta\delta^{-O(z+\eta)}$ by inverse strips and balance. After fixed contraction use Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $t/8$, with $D\lesssim\sqrt M$. The bound $\delta^{t/8}r^{\omega+2-\sigma}J^{1-\sigma}M^{\sigma-1}L^{-\sigma}$ is $\gtrapprox_\delta\delta^{t/8+O(z+\eta)}r^{\omega+\sigma}(nu)^{1-\sigma}$. Fubini inserts $\lambda$ since the anchor shades see marked balls within $O(r)$.

[NEW a648ec066df02c7ed]
At bounded-below $\delta$ take $E=U$. Otherwise delete the marks at those radii and the endpoints, costing $O(\delta^z)$ of input incidence. Tile a test body by cubes of diameter $r$, the largest test radius at most $\min(R,1)$. Cubes meeting the body lie in its fixed dilation about an inball. Each cube meeting $E$ is in the $r$-ball of an unmarked point, so summing gives the asserted bound.


### Operation 16: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Potential

Removed by this operation (1 blocks):

[REMOVED b0429]
This completes the proof of Proposition \ref{grainsDecomposition}, except that we have not proved Moves \#1, \#2, \#3. We shall do so in the next section.
\end{proof}


### Operation 17: patch `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Potential

Removed by this operation (4 blocks):

[REMOVED b0424]
\begin{proof}[Proof of Proposition~\ref{grainsDecomposition}]
We proceed as follows. Let $\eta_0<\eta_1<\ldots<\eta_N$ be a sequence of numbers that we will determine below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta_0}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta_0}$ and $\FS(\tubes)\leq\delta^{-\eta_0}$. If $\eta_0$ is sufficiently small depending on $\eta_1$, then we can apply the iteration base case, Lemma \ref{existsTwoScaleGrainsLem}, with $\eta_1$ in place of $\eps$. If Conclusion (A) of Lemma \ref{existsTwoScaleGrainsLem} holds, then Conclusion (A) of Proposition \ref{grainsDecomposition} holds, and we are done.

[REMOVED b0425]
Suppose instead that Conclusion (B) of Lemma \ref{existsTwoScaleGrainsLem} holds. The output of Conclusion (B) is precisely the set of objects required for the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses}, with $\eta_1$ in place of $\eta$.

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


### Operation 18: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Overlap

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 19: add `new:cordoba-slab-overlap` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Overlap

New lemma, label `cordobaLem`, printed as Lemma N2.5.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ab91d8988b8ebd81a]
Fix $S\subset N_{C\delta}(H)$. The slabs $V$ meeting $S$ lie in a ball $B$ of bounded radius. Those with $|V\cap S|/|V|\geq t>0$ are in $B\cap N_{C_nC\delta/t}(H)$ by Lemma \ref{ellipsoidLem}. The convex test gives total volume $O(m\min(1,\delta/t))$. Integrate in $t\in(0,1]$ to obtain $\sum_V|V\cap S|\lesssim m|S|(1+|\log\delta|)$. Summing this controls the squared $L^2$ norm of $\sum_S1_{Y(S)}$. Cauchy--Schwarz on its support gives \eqref{cordobaEstimate}, since its integral is at least $\lambda\sum_S|S|$.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a702f0770b18c740a]
Apply Lemma \ref{centeredBroadCover} with $\gamma=\boldsymbol\beta$ and the threefold-dilated parents.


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

[NEW a7dd6ebbceeac7fd3]
Unless (A) holds, take the common unmarked set $E$ supplied by Lemma \ref{unsaturatedGrainMask} with $t\ll\eps_1(\boldsymbol\omega+\boldsymbol\sigma)$ and $\alpha<t/2$. Put $Y_1(T)=Y(T)\cap E$ and $\tubes_1=\tubes$. Complete point lists persist, so the common input multiplicity and grain density give some grain of retained density $\gtrsim\delta^\eta$. Its inradius test gives $a\leq\delta^{1-\eps_1}$, since otherwise the allowed density is smaller.

[b0508]
\medskip

[b0509]
\noindent \noindent{\bf Step 2.}
Let $\mathcal{P}_1=\mathcal{P}$. For each $P\in\mathcal{P}_1$, define $Y_1(P) = Y(P)\cap\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, where $T_\rho\in\tubes_\rho$ is the unique $\rho$ tube with $P\in T_\rho$ and $\angle(\dir(P),\dir(T_\rho))\leq 2\rho$. Since $(\tubes_1,Y_1)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes,Y)_\delta$, by Definition \ref{twoScaleGrainsDecomp} Items  (ii) and (iii) we have that $(\mathcal{P}_1,Y_1)_{a\times b\times c}$ is a $\approx_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$.

[b0510]
Apply Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading) to each shading $Y_1(P),\ P\in\mathcal{P}_1$. This gives us a regular sub-shading $Y_2(P)\subset Y_1(P)$. Let $\mathcal{P}_2\subset\mathcal{P}_1$ be those prisms for which $|Y_2(P)|\geq\delta^{2\eta}|P|$; we have that $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ is a $\gtrsim 1$ refinement of $(\mathcal{P}_1,Y_1)_{a\times b\times c}$.

[NEW a05645ca3aba78099]
Put $g=a/b$, $K=2+8/(\boldsymbol\omega+\boldsymbol\sigma)$ and $A=\delta^{-K\eps_1}g$. Call a point high if two active $Y_2$ grain planes have angle at least $A$. For any reference grain through such a point one partner is separated by angle at least $A/2$. If the high set in that grain has volume at least $\delta^{4\eta}|P|$, apply Lemma \ref{OnePrismWithTangentPlanes} on those points with the regular $Y_2$ family. Its neighborhood has inradius $\gtrsim bA$ and unmarked density $\gtrapprox_\delta\delta^{16\eta}$, contradicting the inradius estimate since $bA\geq\delta^{1-K\eps_1}$ and $t,\eta\ll\eps_1$. Thus deleting the high set from each $Y_2(P)$ loses negligible grain mass, since these grains each have density $\geq\delta^{2\eta}$. Put $\mathcal P_3=\mathcal P_2$ and call the retained shadings $Y_3$. They satisfy the pairwise angle bound $A$.

[NEW abccaf467ca8c6365]
Discard grains below a small reciprocal-log multiple of density $\delta^\eta$. Group squares by a $g$-net of normals and center grid $gc,c,c$. Join cells within angle $O(A)$, normal displacement $O(Ac)$ and tangential displacement $O(c)$. These bounds hold for meeting shadings by Step 2, or with $A=g$ for double-square containment or common box containment. Two angle coordinates and one normal coordinate give degree $O((A/g)^3)$. Keep one color by mass. Its $gc,c,c$ boxes $Z$ have disjoint shaded unions and contain only assigned squares.

[NEW ae9fde90d489f7bd6]
At bounded-below $\delta$ or $\boldsymbol\omega\ge4$ one shading gives (A) by packing. The normal error $O(g)$ and determinant give normalized grain dimensions comparable to $\rho,\rho,1$. Contract after $\phi_Z$ using $\psi_Z$, and cover each grain by a unit $\rho$-tube about its axis centered at its closest point to the origin. At small $\rho$ these tubes are in the ball. Conflicting proxies give bounded relative grain coordinates, so packing and coloring retain essentially distinct proxies $\tilde\tubes_Z$ with transported shadings $\tilde Y_5$. Grain tests transfer by fixed John dilation. At bounded-below $\rho$ packing gives $m=O(1)$ directly; take $\tilde\tubes_Z'=\tilde\tubes_Z$.

[NEW a47d39841f6281dbc]
Pigeonhole proxy counts and individual shading volumes by mass. Denote the original grains and retained shadings by $(\mathcal P_5,Y_5)$. Each selected normalized family is $\gtrapprox_\delta\delta^\eta$ dense.

[b0525]
\medskip

[b0526]
\noindent{\bf Step 4.}
For notational convenience, we will fix a prism $Z\in\mathcal{Z}$. In what follows, we will find certain quantities (for example certain scales, multiplicities, etc.), and navigate between different cases depending on the specifics of the arrangement $\tilde\tubes_Z$. However, by pigeonholing the set $\mathcal{Z}$, we may suppose that all quantities described below are the same (up to a factor of 2) for each $Z\in\mathcal{Z}$, and thus the same cases occur for each $Z\in\mathcal{Z}$.

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,

[b0528]
\begin{equation}\label{tubesInW}
\CKT(\tilde\tubes'_Z)\leq m,\quad\textrm{and}\quad \#\tilde\tubes_Z'[W]\approx_\delta m \frac{|W|}{|\tilde T|}\quad\ \textrm{for each}\ W\in\mathcal{W}_Z.
\end{equation}

[NEW afbb8544463763072]
If $m\leq c_0\delta^{-\boldsymbol\zeta}$ on at least half the $Z$, keep the original grains indexed by $\tilde\tubes_Z'$ and pull back their shadings. The cell coloring makes $\mathcal P'\langle2\square(P)\rangle$ lie in one $Z$. Proxy comparison and a sufficiently small absolute $c_0$ give the required local Katz--Tao bound. For each selected grain $P$ restore all original incidences on its retained point set, using $Y(T)$ for the tubes of its original parent. Original multiplicity and broadness hold on these masks. Keep a dyadic level of the nonempty fine tube populations per parent by incidence mass, giving a balanced partitioning cover. The retained mass fraction and grain density are $\gtrapprox_\delta\delta^{3K\eps_1+O(\eta)}$, and the exit and containment properties persist under these shading restrictions. This gives Conclusion (B). Otherwise retain the other half, so that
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

[NEW a078650372e409a9c]
Fix $\beta_*=\min(\boldsymbol\zeta\boldsymbol\sigma,\boldsymbol\omega)/2000$ before choosing $\eps_2$. Apply Corollary \ref{centeredBroadCover} to the proxies with exponent $\beta_*/2$. Keep its cover $\tubes_\tau$ and original broad counts. Drop tubes shaded below $\delta^{2\eta}|\tilde T|$, losing negligible mass.
\begin{equation}\label{boundedOverlapSets}
\sup_x\#\{T_\tau:x\in\bigcup_{\tilde T\in\tilde\tubes[T_\tau]}\tilde Y(\tilde T)\}\lessapprox_\delta\tau^{-\beta_*/2}\leq\delta^{-\beta_*}.
\end{equation}

[NEW a936b7e33c309cf58]
Step 6. Use $V=W\cap T_\tau$ for each broad parent, with its assigned proxies and shades. The partition preserves \eqref{boundedOverlapSets}. A nonempty group contains a full $\rho$ tube, and $V$ has diameter $\sim1$ and short John sides $\rho\lesssim\theta\leq\tau'\lesssim\tau$, with $\theta\lesssim s$ by containment in $W$. Discard groups below $\delta^{3\eps_2/2}$ density, a negligible loss as their total proxy volume in $W$ is $O(m|W|)$ and its input mass is $\gtrapprox_\delta\delta^\eta m|W|$. Select common dimensions by shaded mass. Discard any $W$ below retained mass $\delta^{\eta+\eps_2/10}m|W|$, again costing a negligible total.

[NEW a82e92c048aa42cd0]
Step 7. For the common test put $r=\rho/\theta$. The tested bodies in $V$ have count $n_V$, physical volume $p_V$, normalized short scale $\gtrsim\delta$, middle scale comparable to $r$, $D\lesssim1$ and density $\gtrapprox_\delta\delta^{\eps_3}$. After contraction their convex constant is $O(k)$ for $k\gtrsim\delta^{-9\boldsymbol\zeta/10}$. Require $\sum_Vn_Vp_V/k\gtrapprox_\delta\delta^{2\eps_2}|W|$ and $\sqrt{p_V/|V|}\gtrsim\delta^{\boldsymbol\zeta/20}r$. All tested shades lie in the pre-Step 9 group unions.

[NEW acb86bceeaa709111]
The slab constant is bounded by the Frostman convex constant, hence by $O(k|V|/(n_Vp_V))$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} with loss $\eps_4$ therefore give physical union at least
\[
\gtrapprox_\delta\delta^{\eps_4}r^{\boldsymbol\omega}(n_Vp_V/k)(k^{-1/2}\sqrt{|V|/p_V})^{-\boldsymbol\sigma},
\]
where substitution uses $3\boldsymbol\sigma/2-1\leq0$. The bracket's power contributes $\gtrsim\delta^{-2\boldsymbol\zeta\boldsymbol\sigma/5}r^{\boldsymbol\sigma}$. Summing with \eqref{boundedOverlapSets} gives $\gtrapprox_\delta\delta^{-\boldsymbol\zeta\boldsymbol\sigma/4}r^{\boldsymbol\omega+\boldsymbol\sigma}|W|$ for small losses.

[NEW a0001bdab4aa7bfbb]
The pullback $\psi_Z^{-1}W$ has inradius $\gtrsim sa/\rho\gtrsim\theta a/\rho$. Its bound from Lemma \ref{unsaturatedGrainMask} is at most $O(\delta^{-t}r^{\boldsymbol\omega+\boldsymbol\sigma})$, since $a\ge\delta$. This contradicts the obtained density for $t<\boldsymbol\zeta\boldsymbol\sigma/4$.

[NEW ab28497adb77549b7]
In the almost-round case
\begin{equation}\label{thetaBig}
\theta\geq\delta^{\boldsymbol\zeta/10}\tau'.
\end{equation}
The proxy tubes lie in a coaxial John box of dimensions comparable to $\theta,\tau',1$. Situation 3 of Remark \ref{discussionOfDRemark} gives normalized short dimensions comparable to $\rho/\tau',r$ and $D\lesssim1$. These bounds hold in the John coordinates of $V$, by its box count $O((x\tau^\prime/\rho)^2)$ for a neighborhood radius $x$: bounded diagonal changes only enlarge the counted physical box by fixed factors. Taking $p_V=|\tilde T|$ gives $\sqrt{p_V/|V|}\gtrsim\delta^{\boldsymbol\zeta/20}r$. The convex constant is $O(m)$ by affine invariance, and retained mass gives $\sum_Vn_Vp_V/m\gtrapprox_\delta\delta^{2\eps_2}|W|$. The common test gives (A).

[b0555]
\medskip

[NEW a93612105d7233bcd]
In Step 9 the convex factors satisfy
\begin{equation}\label{thetaSmall}
\theta<\delta^{\boldsymbol\zeta/10}\tau'.
\end{equation}

[NEW af82d81806fc235bc]
For each assigned stem $T_0$ take the box $X(T_0)$ along its axis with transverse widths $C\rho,C\rho\tau'/\theta$ in the normal and planar directions of $V$, and length $C$. Set
\begin{equation}\label{shadingOfX}Y(X)=X\cap\bigcup_{T\ {\rm in}\ V:\,\tilde Y(T)\cap \tilde Y(T_0)\ne\varnothing}\tilde Y(T).\end{equation}


[NEW a778c65308433f831]
Put $h=\rho\tau'/\theta$, $g=\delta^{C\eps_2/\beta_*}$ and $D=C_0\rho/(g\tau')$ for large constants. In each $V$ discard individual densities below $\delta^{7\eps_2/4}/2$, select a dyadic shading volume by mass and apply Lemma \ref{everySetHasARegularShadingLem}. This retains subpower mass. Discard points where local multiplicity is below $\delta^{C\eps_2/4}$ times that in $T_\tau$ before Step 6. Inside $T_\tau$ there is only one group $V$, so integrating this point threshold loses $O(\delta^{C\eps_2/4})$ of the original mass, negligible. Keep factors where half the regularized mass survives. There a constant fraction of the selected tubes have good shading $\gtrsim\delta^{7\eps_2/4}\rho^2$ by uniformity. Step 5 broadness supplies a regularized brush tube through each good stem point at angle $\gtrsim g\tau'$ from its stem, also after projection since $\theta\ll g\tau'$.

[NEW a3ccb9704a293877b]
Select $N\gtrsim\delta^{7\eps_2/4}/D$ good points separated longitudinally by $D$. Regularity in balls of radius $ch/\tau'\gg\rho$ gives brush mass $\gtrapprox_\delta\delta^{7\eps_2/4}\rho^2 h/\tau'$ per point in \eqref{shadingOfX}, since relative normal and planar slopes are $O(\theta)$ and $O(\tau')$. In projected stem coordinates $(z,y)$, the brush strips have section width $O(D)$ and axes $z=z_i+s_i y$ with intercepts separated by $\gtrsim jD$ for indices $j$ apart, taking $C_0$ large. Overlap at $|y|\lesssim h$ forces slope difference $\gtrsim jD/h$, hence overlap area $O(Dh/j)$. Lift inside $X$ at cost $O(\rho)$, including diagonal volume $O(Dh\rho)$. Cauchy--Schwarz and the harmonic sum give
\begin{equation}\label{YXBigShading}
|Y(X)|\gtrapprox_\delta\delta^{21\eps_2/4}g^2\rho h\gtrapprox_\delta\delta^{\eps_3}|X|.
\end{equation}
Keep the original stem shadings and the pre-pruning box shadings.

[NEW ad1c62bfaef9ea04e]
In normalized $V$, assign stems to enlarged boxes of a maximal separated net, inheriting representative shadings. The boxes $\mathcal X_V$ have John dimensions $r,r,1$ by bounded shear. Packing permits coloring for essential distinctness with constant mass loss. Select common dyadic assigned count $M$ by mass, with disjoint stem groups $(\tilde\tubes[V])_X$.

[NEW a00d1b1432ea5bf9f]
Put $v=\rho^2\tau'/\theta\sim |X|$, $p=|\tilde T|$ and $k=mv/(Mp)$. If $M\leq\delta^{-\boldsymbol\zeta/10}v/p$, then \eqref{mLarge} gives $k\gtrsim\delta^{-9\boldsymbol\zeta/10}$. Every convex test on the normalized, contracted boxes counts $M$ disjoint original stems per box in its inverse test, giving $\CKT\lesssim k$. With $n_V=\#\mathcal X_V$, retained mass gives $\sum_Vn_Vv/k\gtrapprox_\delta\delta^{2\eps_2}|W|$.

[NEW af996f111a705e281]
The normalized boxes have both short radii comparable to $r$, with $r\geq\delta$, and $D\lesssim1$ by packing the essentially distinct boxes in each test neighborhood. Their density is given by \eqref{YXBigShading} and $\sqrt{v/|V|}\sim r$. Their shadings lie in the pre-selection union in $V$ by \eqref{shadingOfX}, so the common test gives (A).

[NEW a3f3c287a4c4bf7c8]
Step 12. Use the exponent of Definition \ref{broadnessDefn}. In the complementary case
\begin{equation}\label{TooMuchOverlap}M>\delta^{-\boldsymbol\zeta/10}v/p.\end{equation}
Let $\mathcal X=\bigsqcup_V\mathcal X_V$ and $\tilde\tubes_X=(\tilde\tubes[V])_X$. Their common density lower bound permits retaining groups of density $\gtrapprox_\delta\delta^{2\eps_2}$ by mass.

[b0579]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to each pair $(\tilde\tubes_X,\tilde Y)_\rho$, for each $X\in\mathcal{X}$. This yields a scale $\tilde\rho$ and a $\gtrapprox_\delta 1$ refinement $(\tilde\tubes_X',\tilde Y')_\rho$ that is broad with error $\lessapprox_\delta 1$ with regard to a balanced partitioning cover of $\tilde\rho$ tubes.

[NEW aaba533b956aad110]
Keep a dyadic radius $\tilde\rho$ by mass. At a point there are $\lessapprox_\delta\delta^{-\boldsymbol\beta}$ active parents, and in each cap the direction strip of width $O(\rho)$ from $X$ has $O(\tilde\rho/\rho)$ cells at scale $\rho$, with bounded multiplicity by packing. The retained mass $\gtrapprox_\delta\delta^{2\eps_2}M|\tilde T|$ is therefore $\lessapprox_\delta\delta^{-\boldsymbol\beta}(\tilde\rho/\rho)|X|$. By \eqref{TooMuchOverlap} and $2\eps_2+\boldsymbol\beta<19\boldsymbol\zeta/200$,
\begin{equation}\label{tildeRhoBig}\tilde\rho\gtrapprox_\delta\delta^{-\boldsymbol\zeta/200}\rho.\end{equation}

[NEW a0a054abd5f9a8998]
In each $X$, use the groups of tubes assigned to the $\tilde\rho$ parents from the preceding broad cover. Retain groups of density $\gtrapprox_\delta\delta^{2\eps_2}$, preserving a subpower share of the mass. For such a group, enclose the intersection of its parent tube with $X$ in a prism $U$ of dimensions comparable to $\rho\times\tilde\rho\times1$. Its thin axis is normal to the broad plane of $X$, and its long axis $e_1$ is the planar projection of a child direction. The enclosure follows from the slab thickness of $X$ and the radius and length of the parent. Attach the original group to $U$, keeping separate labels if these enclosures coincide, and let $Y(U)$ be the union of its child shadings.

[NEW a5cc677e9da79a762]
Write $n$ for the population of the group and $\mu(x)$ for its shaded multiplicity. Broadness gives $\gtrsim\mu(x)^2$ ordered pairs making angle at least $\gamma\tilde\rho$ at each shaded point, where $\gamma\gtrapprox_\delta1$ is small enough by broadness and $\gamma\tilde\rho\gg\rho$ by \eqref{tildeRhoBig}. Parallel incidences have bounded multiplicity by packing. Each such pair overlaps in volume $O(\rho^3/(\gamma\tilde\rho))$. Thus Cauchy--Schwarz gives $|Y(U)|\gtrapprox_\delta \delta^{4\eps_2}\rho\tilde\rho$, by squaring the incidence mass and dividing by the integrated pair bound.

[NEW aaa4aa24b019bbba4]
Let $\mathcal Q$ be John boxes enclosing the inverse images under $\psi_Z$, with transported shadings $Y(Q)$ and assigned original grains $\mathcal P_Q$. The inverse map has norm $O(c)$, and each $Q$ contains an assigned grain. Take dimension parameters $\tilde c=c$ and $\tilde a\leq\tilde b\leq c$ comparable to the actual short sides. The longest dimension is comparable to $c$, and the shorter dimensions satisfy $\tilde a\gtrsim a$, $\tilde b\gtrsim b$ and $\tilde a\tilde b\sim ac\tilde\rho$ by the determinant. Keep a common dyadic level of these dimensions by mass. If $\tilde a>\delta^{-\eps_3}a$, the density of $Y(Q)$ contradicts the inradius bound from Lemma \ref{unsaturatedGrainMask}, since $\eps_2,t\ll\eps_3(\boldsymbol\omega+\boldsymbol\sigma)$. Hence we may assume
\begin{equation}\label{aPrimeSmall}
\tilde a\leq\delta^{-\eps_3}a.
\end{equation}

[NEW ae73aa3b2b00cb28c]
Put $q=\tilde\rho$ in the normalized coordinates and write $A$ for the linear part of $\psi_Z^{-1}$. Child directions lie within $O(\rho)$ of the plane of $X$. Their planar projections have image lengths $\sim c$ because the original grains have length $\sim c$ and $\|A\|\lesssim c$. For the in-plane unit normal $e_2$ to $e_1$, put $s=|\operatorname{proj}_{(Ae_1)^\perp}Ae_2|$. The enclosure gives $sq\lesssim\tilde b\lesssim c\rho+sq$, by its planar parallelogram and its projection perpendicular to $Ae_1$. The determinant and thickness bounds give $\tilde b/c\geq\delta^{-\boldsymbol\zeta/400}\rho$, hence $sq\sim\tilde b$. The planar area formula gives angular distortion comparable to $s/c$ on the projected directions, since the area factor is $|Ae_1|s$ and the image lengths are $\sim c$. The normal components cost angle $O(\rho)$. Thus a physical cap of radius $h\geq\rho$ tests at most two normalized caps of radius $O(hc/s)$, proving relative broadness at physical radius $\tilde\rho=\tilde b/c$.

[NEW a76489167ccef1895]
Write $Y^\prime(P)$ for each inverse-image child shading on its original grain $P$. Include every original $Y(T)$ incidence of its own parent on this mask. The common input multiplicity transfers the retained shaded mass to a $\gtrapprox_\delta\delta^{2\eps_2}$ dense fine refinement $(\tubes',Y')_\delta$. Its shaded union is $\bigcup_QY(Q)$. Each $Y(Q)$ is the union of the retained shadings from $\mathcal P_Q$ and has density $\gtrapprox_\delta\delta^{8\eps_2}$.

[b0589]
The pair $(\mathcal{Q},Y)_{\tilde a\times \tilde b\times c}$ has some of the desired properties from Conclusion (C) of Lemma \ref{WiderGrainsSmallCKT}. Observe that for each $Q\in\mathcal{Q},$ $\dir(Q)$ is defined up to uncertainty $\tilde\rho$. Thus after a refinement of $\mathcal{Q}$ and $\tubes'$, we can find a set of $\tilde\rho$ tubes $\tubes_{\tilde\rho}$ and a partition $\mathcal{Q}=\bigsqcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\mathcal{Q}_{T_{\tilde\rho}}$, so that each $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ is contained in $T_{\tilde\rho}$ and satisfies $\angle(\dir(Q),\dir(T_{\tilde\rho}))\leq\tilde\rho$.

[NEW a143f08ae113d8f23]
At a point in $Y(Q)$, a test cap of radius $h$ meets only contributing old grains with axis within $O(\max(h,\rho))$ of its center. The coarse cap bound counts their fraction, and within each the fine cap bound counts a fraction $\lessapprox_\delta\delta^{-2\eps_2}\min(1,(h/\rho)^{\boldsymbol\beta})$. Their product is $\lessapprox_\delta\delta^{-2\eps_2}(h/\tilde\rho)^{\boldsymbol\beta}$, since the original grain multiplicity gives comparable fine counts. In the merger below each assigned $Q$ axis lies within $O(\tilde\rho)$ of the new prism axis. Sum over whole $Q$ shade groups. The old parent partition and disjoint grain shadings count each incidence once, so bounded parallel multiplicity gives local broadness before assigning the fine cover.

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

[NEW a267020f382b00f6b]
Use $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\min(\zeta/2,1))$ and initialize by (C) of Lemma \ref{existsTwoScaleGrainsLem}. Run Lemmas \ref{replaceGrainsWLongerEnsureLargeC}, \ref{squareGrainsGetLonger}, \ref{WiderGrainsSmallCKT} in order, restarting at any (C). For $s=\min(\boldsymbol\zeta,\omega/100)$ the potential $\rho c^{2/s}\in[\delta^{1+2/s},1]$ gains $\delta^{-1}$ on length restarts and $\delta^{-\boldsymbol\zeta/1000}$ on width restarts. Thus there are boundedly many moves. Choose tolerances backwards for the next hypotheses and volume gains, with sum below $\zeta/2$ and slack for slab factoring. Any (A) supplies the gain. Three consecutive (B)'s give $(\tubes',Y')_\delta,\tubes_\rho,(\mathcal G,Y)_{a\times b\times c}$, with the input dimensions and the length bound by the population slack. Bounded-below scales follow from packing.

[b0428]
The refinement $(\tubes',Y')_\delta$, the set $\tubes_{\rho}$, and the pair $(\mathcal{G},Y)_{a\times b\times c}$ satisfy all of the conclusions of Proposition \ref{grainsDecomposition}, Conclusion (B), except that for Item (ii), we have not yet shown that $\tubes_\rho$ factors $\tubes'$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\zeta}$. However, since $(\tubes',Y')_\delta$ is broad with respect to $\tubes_\rho$, we can apply Lemma \ref{bigVolOrFactorFrostmanSlabLem} and conclude that either either this is indeed the case (after replacing $(\tubes',Y')_\delta$, $\tubes_\rho$, and $(\mathcal{G},Y)_{a\times b\times c}$  by a suitable refinement), or else Conclusion (A) of Proposition \ref{grainsDecomposition} holds.


## Obligations

### O-proof:new:phase-broad-cover

Is the proof of the new unit `new:phase-broad-cover` (operation above) a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WiderGrainsSmallCKT

Is the proof of `WiderGrainsSmallCKT` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:transverse-prism-family

Is the proof of the new unit `new:transverse-prism-family` (operation above) a complete and correct proof of its statement?

### O-proof:new:weighted-transverse-prisms

Is the proof of the new unit `new:weighted-transverse-prisms` (operation above) a complete and correct proof of its statement?

### O-proof:new:occupied-ball-cutoff

Is the proof of the new unit `new:occupied-ball-cutoff` (operation above) a complete and correct proof of its statement?

### O-patch:grainsDecomposition

Is the proof of `grainsDecomposition` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-ref:cordobaLem@b0229

The kept passage below (block b0229 of `aLLbProp`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

Old text of `cordobaLem`:

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}

New text of `cordobaLem`:

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Kept passage:

[b0229]
Our next task is to show that $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $\delta^{O(\eta)}$ dense. The argument is shown in Figure \ref{thinTubesFatTubesBoxFig}. Fix $W\in\mathcal{W}$. Since $(\tubes_1^W,Y_1^W)$ is $\gtrapprox \delta^{O(\eta)}$ dense, we can select a refinement so that each $T\in\tubes_1[W]$ satisfies $|Y_1(T)|\gtrapprox\delta^{O(\eta)}|T|$. After pigeonholing, we can select a set $\tubes_a$ of essentially distinct $a$-tubes that form a $\approx_\delta 1$ balanced cover of $\tubes_1[W]$. Since $(\tubes_1^W,Y_1^W)$ satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$, we have that $\tubes_a$  satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. The shading $Y_a(T_a)=T_a\cap N_a\big(\bigcup_{T\in\tubes[W]}Y_1(T)\big)$ is $\approx_\delta \delta^{O(\eta)}$ dense. Applying Lemma \ref{cordobaLem} to $(\tubes_a^W, Y_a^W)_{a/b\times 1\times 1}$ and then undoing the scaling $\phi_W$, we conclude that
\[
\Big| W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big)\Big| \geq \Big|\bigcup_{T_a\in\tubes_a}Y_a(T_a)\Big|\gtrapprox_\delta\delta^{O(\eta)}|W|.
\]


### O-ref:cordobaEstimate@b0159

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaEstimate`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

Old text of `cordobaEstimate`:

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}

New text of `cordobaEstimate`:

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Kept passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-ref:cordobaLem@b0159

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

Kept passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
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


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismsWithTangentPlanes`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `prismsWithTangentPlanes`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `nbhdMostlyFull`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `nbhdMostlyFull`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:findingGoodBroadness@b0346

The kept passage below (block b0346 of `frame:7.1`) refers to `findingGoodBroadness`. That label was defined by text this entry removes and is now defined by the new block a80a42678bb83bca1 of `new:phase-broad-cover`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a80a42678bb83bca1]
\label{findingGoodBroadness}At each point retain one tube per unoriented direction at bounded packing cost. The following cap selection applies to any finite direction set of size $m$. Maximize $r^{-\gamma}$ times the remaining count of a cap over dyadic $r\in[\delta,1]$, also including the endpoints, and centers from an $r/10$ net. Keep the maximizing cap and delete directions within $1000r$ of its center. Iterate until at least half the directions have been deleted. The deleted region is covered by boundedly many net caps of that radius, so the selected count is a fixed fraction of the deleted count. Each selected cap has count at least a constant times $r^\gamma m$ by the radius-one test. The same maximality, testing each smaller cap by boundedly many net caps at a comparable radius, gives relative broadness. At equal radii the cap centers are separated by $999r$.

Kept passage:

[b0346]
\begin{rem}
Lemma \ref{findingGoodBroadness} is similar to the standard ``two-ends'' broadness reduction. However, the standard two-ends broadness reduction typically replaces $\mathcal{V}$ by $\mathcal{V}\cap B$ for a \emph{single} $\rho$ ball $B$. The resulting set has cardinality $\gtrsim\rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.  For our applications, this would have introduced an unacceptably large reduction in the cardinality of $\mathcal{V}$.
\end{rem}


### O-ref:cordobaLem@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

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

The kept passage below (block b0494 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### O-ref:OnePrismWithTangentPlanes@b0498

The kept passage below (block b0498 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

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


### O-ref:mLarge@b0537

The kept passage below (block b0537 of `WiderGrainsSmallCKT`) refers to `mLarge`. That label was defined by text this entry removes and is now defined by the new block afbb8544463763072 of `WiderGrainsSmallCKT`. Does the passage still hold, read with the new text in place of the old?

Old text of `mLarge`:

[REMOVED b0534]
In summary, if \eqref{mSmall} holds, then Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. Henceforth we will suppose that \eqref{mSmall} fails, i.e.
\begin{equation}\label{mLarge}
m > \delta^{-\boldsymbol{\zeta}}.
\end{equation}

New text of `mLarge`:

[NEW afbb8544463763072]
If $m\leq c_0\delta^{-\boldsymbol\zeta}$ on at least half the $Z$, keep the original grains indexed by $\tilde\tubes_Z'$ and pull back their shadings. The cell coloring makes $\mathcal P'\langle2\square(P)\rangle$ lie in one $Z$. Proxy comparison and a sufficiently small absolute $c_0$ give the required local Katz--Tao bound. For each selected grain $P$ restore all original incidences on its retained point set, using $Y(T)$ for the tubes of its original parent. Original multiplicity and broadness hold on these masks. Keep a dyadic level of the nonempty fine tube populations per parent by incidence mass, giving a balanced partitioning cover. The retained mass fraction and grain density are $\gtrapprox_\delta\delta^{3K\eps_1+O(\eta)}$, and the exit and containment properties persist under these shading restrictions. This gives Conclusion (B). Otherwise retain the other half, so that
\begin{equation}\label{mLarge}m>c_0\delta^{-\boldsymbol\zeta}.\end{equation}

Kept passage:

[b0537]
In the arguments that follow, we will analyze the pairs $(\tilde\tubes'_Z[W],\tilde Y_5)_\rho$ constructed in Step 4. For notational convenience, we will refer to such a pair as $(\tilde\tubes,\tilde Y)_\rho$. Recall that this pair is $\gtrapprox_\delta \delta^{\eta}$ dense; the cardinality of $\tilde\tubes$ is given by \eqref{tubesInW}; and $m$ satisfies \eqref{mLarge}. In particular, we have
\begin{equation}\label{CFCTildeTubes}
\CFC(\tilde\tubes^W)\lessapprox_\delta 1.
\end{equation}


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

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

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.4), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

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

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`existsTwoScaleGrainsLem` is defined in block b0398 of `existsTwoScaleGrainsLem` (Lemma 7.18), statement:

[b0398]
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

`regularShading` is defined in block b0162 of `frame:5.1` (Section 5.1), fixed:

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}

`replaceGrainsWLongerEnsureLargeC` is defined in block b0433 of `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1), statement:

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

`coveringTubesBroadCor`, block b0347 of `coveringTubesBroadCor` (Corollary 7.10):

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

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
