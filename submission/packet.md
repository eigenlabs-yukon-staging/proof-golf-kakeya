# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Direct slab-cover consequence and joint affine plane bins
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state ae80462439424f1d3d9f959ea44404db66e8e9e9e76f3237844a150dedfcae6f (depth 3), 1989 lines, 37 pages
- resulting state: eed83e69e9cdb0c7878787be004835e66ce79a39efe9a6e9ae02a28dafa49dda (depth 4), 1900 lines, 36 pages
- cut: 89 lines (an entry must cut at least 54, one page)
- obligations: 2

## Operations

### Operation 1: patch `new:prism-bound` (Lemma N2.2)

Submitter's reason (a hint, never evidence): Use one affine plane coefficient grid for both normals and offsets, with the companion density floor set before each angular stop.

Removed by this operation (3 blocks):

[REMOVED a5bc663de6f687494]
Fix any desired loss $\eps>0$, then $t>0$ below the tolerances specified below. Put $\theta=\Delta^t$. At depth $j$ the chart enclosures have widths comparable to $a_j=a\theta^{-j},b,1$. Before regularizing by Lemma \ref{everySetHasARegularShadingLem} and after selecting reference shades, discard individual shade densities below $\Delta^{t}$. The total discarded incidence in original units over the bounded depth is $O_t(\Delta^t)$ of the entering label volume.

[REMOVED ae403eb38de8f5f85]
Pad to congruent enclosures before regularizing. Flag the points on each reference shade where the angular diameter plus $a_j/b$ is at least $\theta/100$, including the reference in its incident list. If half the incidence is flagged, keep those points as reference shades. Lemma \ref{OnePrismWithTangentPlanes} at angle $\max(a_j/b,\theta/100)$ and density floor $\Delta^{2t}$ fills a fraction $\gtrapprox_\Delta\Delta^{9t}$ of each retained $b$-neighborhood.

[REMOVED ae7765f450fd8dd94]
At unflagged anchors the angular lists have diameter $O(\theta)$. Use finitely many shifted grids for the normal matrices, with cells of diameter $O(\theta)$. In one such bin all incident bodies project along its normal into an interval about the anchor of length $O_t(\theta)$. Finitely many shifted strip grids of that width give, at every anchor, a joint choice containing the normal list in one bin and the bodies in one strip. Fix a joint choice by incidence. The retained unions are disjoint across its bins and strips. In the strip rescale that normal by $\theta^{-1}$ and translate its offset to zero. This chart remains bounded. On every plane whose normal is in the bin the map and its inverse restricted to the image have bounded norm, since the component along the representative normal is $O(\theta)$ on that plane. The transformed thickness is $O_t(a_j/\theta)=O_t(b)$, so the two long widths stay comparable to $b,1$. The determinant scales volume by $\theta^{-1}$, giving shortest width comparable to $a_{j+1}$. The constants accumulated at at most $O(1/t)$ steps are harmless, and retained incidence in original units is at least a logarithmic fraction of the input, less the discarded $O_t(\Delta^t)$ share of original label volume per step.


### Operation 2: patch `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Use the original zero-rate tube estimate directly and absorb the stated slab factor.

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


### Operation 3: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): The direct estimate does not require transitivity of the slab error.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### `new:prism-bound` (Lemma N2.2) after this entry, in full

[a24d650cb4cc62806]
\label{prismBound}
Let $U$ be the shaded union and $F$ the relative convex error. For $s\ge0$ let $A(s)$ mean that each $\eps>0$ admits $\eta,\kappa>0$ giving $|U|\ge\kappa\delta^{s+\eps}/F$ on all $\delta^\eta$-dense round tube shadings. Under $A(s)$, along sequences $\Delta\to0$, an indexed family of bounded-ball convex bodies of John dimensions $a,b,1$, $\Delta\lesssim a\le b\lesssim1$, with polynomially many labels and mean shade density $\Delta^{o(1)}$ has $F|U|\gtrsim\Delta^{o(1)}b^s$.

[NEW a22c30d5e6e62ce36]
Fix the desired loss $\eps$ and put $\theta=\Delta^t$ with small $t$. Pad at step $j$ to congruent $a_j\times b_j\times c_j$ prisms with $a_j\sim a\theta^{-j}$, $b_j\sim b$, and $c_j\sim1$. Discard density below $\Delta^t$ and regularize by Lemma \ref{everySetHasARegularShadingLem}. Stop if half the incidence has angular diameter, including the reference, plus $a_j/b_j$ at least $\theta/100$. On those points retain reference shades of density at least $\Delta^{2t}$. Lemma \ref{OnePrismWithTangentPlanes} at angle $\max(a_j/b_j,\theta/100)$ fills a fraction $\gtrapprox_\Delta\Delta^{9t}$ of their $b_j$-neighborhoods.

[NEW a01b3f560acc1d79a]
At each unflagged anchor, the incident thin affine planes admit signed equations $n\cdot x=h$ whose unit normals and offsets range over $O(\theta)$, since the chart is bounded and each plane passes within $O(a_j)$ of the anchor. Finitely many sign conventions and shifted grids for $(n,h)$ place the whole list in one bin. Keep one grid and convention by incidence. Each retained point belongs to just one bin. For a representative $(n_0,h_0)$, expand $n_0\cdot x-h_0$ by $\theta^{-1}$. The bodies stay bounded because their signed forms are close. On their tangent planes this map is bi-Lipschitz with fixed bounds by $|n_0\cdot v|\lesssim\theta|v|$. The expanded thin width is $O(a_j/\theta)\lesssim b$, so the two longer widths remain comparable to $b,1$. Its determinant gives thin width comparable to $a_{j+1}$. Since $a\gtrsim\Delta$, the aspect threshold forces a stop within $O(1/t)$ steps. The finite choices lose fixed incidence factors, while the density cutoffs lose $O_t(\Delta^t)$ of the initial label volume in physical units. Thus a subpower share survives.

[a37f7cc3a9e9463b3]
In a terminal chart of determinant $J$, contract and assign padded unit $b$-models of the reference neighborhoods to an essentially distinct maximal subfamily. Half-overlap gives angle $O(b)$ by the intersection bound $O(b^3/\sin\gamma)$ and hence containment in fixed dilates. Keep a dyadic load class representing $n$ original labels. Tests on the representatives count those originals after padding and pulling back, giving relative error $\lesssim_t FN/(Jn)$, where $N$ is the original label count. If $b\le\Delta^{\eps/10}$, choose $t$ below the $A(s)$ density tolerance at loss $\eps/4$ so the carried neighborhood shades qualify. Otherwise one representative shade suffices, by $b^2\ge\Delta^{\eps/5}$ and the relative error bounded below. Dividing by $J$ and summing the disjoint terminal contributions now gives $F|U|\gtrsim_\eps\Delta^\eps b^s$, for every $\eps>0$.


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

[NEW ac604ad7ce9838bf2]
Apply $\cE(\sigma,0)$ of Theorem \ref{zeroRate} at loss $\eps$. The local below-cover slab bound has $\ell'\gtrsim1$: in any nonempty rescaled child group the ambient fixed-thickness slab counts the full group. Since $\delta b/a\le1$, multiplying the zero-rate bound's right side by $(\delta b/a)^\omega(\ell')^{-\sigma}$ costs only a constant, giving the stated estimate.


## Obligations

### O-patch:new:prism-bound

Is the proof of `new:prism-bound` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:PropALLbPropGen

Is the proof of `PropALLbPropGen` printed above under "after this entry, in full" a complete and correct proof of its statement?

## Text the new blocks refer to

`OnePrismWithTangentPlanes` is defined in block a5a9fcae555eb4c63 of `new:indexed-transverse` (Lemma N2.4), statement:

[a5a9fcae555eb4c63]
\label{OnePrismWithTangentPlanes}
Let $0<a\le b\le c$ with $b\le100$ and $\lambda>0$. An $a\times b\times c$ reference prism $P_0$ has shade $X$ of density at least $\lambda$. The regular companion shades on indexed prisms of the same size have density at least $\lambda$. At each $x\in X$ require a nonempty incident shade list. If $\theta\ge a/b$ is at most $a/b$ plus the diameter of the incident tangent planes together with $\Pi(P_0)$ at every $x\in X$, then
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b\theta}(P_0)\cap\bigcup_PY(P)\Big|\gtrapprox_a\lambda^4|N_{b\theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}For a reference in the shaded family the hypothesis holds at its $\theta_{\min}$ from Definition \ref{thetaMinDefn}.

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`zeroRate` is defined in block ab32a963c099de76e of `new:signed` (Theorem N3.1), statement:

[ab32a963c099de76e]
\label{signed}
\label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{tubeTricotProp}Under $A(s)$ with $0<s\le2$, fix small $c,e>0$ and $e'\ll\min(c,e)$. For a sequence with subpower entering Frostman error, along a subsequence there are the subpower refinements of Lemma \ref{convexGaps}, yielding (A) its every-scale tests or its three gaps. In the latter case either (B) with common middle load $n$ up to subpowers and radius ratio $d$, the normalized population $D=nd^2$ is at most $d^{-c+o(1)}$, or (C) in every middle parent, every shading above a prescribed subpower density floor has a further flat rectangular factorization giving relative volume $\gtrsim d^s\delta^{-h}$ for some $h>0$. The gain $h$ is uniform on that floor along the retained sequence. \label{WolffHairbrush}In particular $\cD(1/2,0)$ holds. \label{equivDE}For $0\le\sigma\le2/3$ and $\omega\ge0$, $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega)$ are equivalent. \label{katzTaoEveryScaleStickyKakeyaThm} For each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^\eps(\#\tubes)|T|$ under density $\delta^\eta$ and every-scale Katz--Tao Convex Wolff error $\delta^{-\eta}$. \label{grainVolume} \label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.
