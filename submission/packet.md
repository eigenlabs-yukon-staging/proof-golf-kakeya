# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Quantitative split using shared normal cells
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 2cd745b11c89fb17c0b872bf67fa95a52fd8d3cd8330358ea4dfc5b11f664a2a (depth 4), 2746 lines, 51 pages
- resulting state: de7e85815a676a081b0a814ec1cd1a2f83a492cbd4e4dc3523988467183c3a7e (depth 5), 2684 lines, 50 pages
- cut: 62 lines (an entry must cut at least 54, one page)
- obligations: 9

## Operations

### Operation 1: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Quantitative output.

Removed: the statement below and its 25 proof blocks (140 lines).

[REMOVED b0598]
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


### Operation 2: add `new:quantitative-refined-split` (Proposition N5.1)

Submitter's reason (a hint, never evidence): Retain actual incidence.

New proposition, label `refinedInductionOnScaleProp`, printed as Proposition N5.1.

[NEW acaededcfb758d25f]
\label{refinedInductionOnScaleProp}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\le2/3$ and $\omega,\zeta>0$. There are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$ dense family $(\tubes,Y)_\delta$ with $\CKT,\FS\le\delta^{-\eta}$ has one of the following outputs. (A)
\begin{equation}\label{conclusionArefinedInductionOnScaleProp}
\left|\bigcup_{T\in\tubes}Y(T)\right|\ge\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)\sqrt{|T|})^{-\sigma}.
\end{equation}
(B) A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of density at least $\delta^\zeta$ has a balanced partitioning $\rho$ cover, $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, factoring it above and below for the Katz--Tao convex and Frostman slab tests with error $\delta^{-\zeta}$.

[NEW a00ac86e0ff3fcf52]
For bounded-below $\delta$ or $\omega\ge4$, an average shade gives (A) by tube packing with $\alpha+\eta<3\sigma$. Choose $L\ll\sigma\zeta$, $\eps_3\ll L$, $\eps_2\ll\min(\eps_3,\omega\eps_3)$, and $h\ll\eps_2(\omega+\sigma)$. Take $\eps_1$ small for the mask at $h$ and both relative volume tests at loss $\eps_2$, then $\alpha,\eta$ small. Apply Proposition \ref{grainsDecomposition} with tolerance $\eps_1$. Its first case gives (A). Otherwise take its $\delta^{\eps_1}$ refinement, balanced intermediate cover $\tubes_\rho$ and robust $a\times\rho c\times c$ decomposition.

[NEW a5caa9499e36c7d5d]
Peel $\rho$ parents below fine density $\delta^{3\eps_1}$. Apply Proposition \ref{factoringConvexSetsProp} with sufficiently large fixed rectangular padding, retaining $\delta^{O(\eps_1)}$ fine incidence by balance and the density floor. Let $m$ be the retained $\rho$ family's convex constant. If $m\leq\delta^{-\zeta}$, return (B): keeping whole parents preserves their lower tests, and balance and the fine population give the upper slab bound $\lessapprox_\delta\delta^{-O(\eps_1+\eta)}$. The retained incidence is $\gtrapprox_\delta\delta^{O(\eps_1)}$ of the input, and the density floor is at least $\delta^\zeta$.

[NEW a01751dbaf8fba05c]
Take axial intervals $[-1,1]$ through the origin. For transverse sides above one, select a fixed-mesh direction and intercept class in the wide coordinates and align the long axis with that class there. This leaves any thin direction fixed and retains a constant child fraction with both short widths at most one. The new boxes lie in fixed dilates of the old, so padding gives uniqueness. Volumes only decrease up to constants, so testing by intersection with the old box gives the lower relative convex bound. Each new box $Z$ retains $\gtrapprox_\delta m|Z|/|T_\rho|$ children. In any convex test the disjoint child loads sum to at most $m$ times its volume divided by $|T_\rho|$, supplying the upper test. Half-volume conflicts lie in fixed dilates by Lemma \ref{ellipsoidLem}; the upper test bounds their degree. Keep one color by incidence. The resulting $\mathcal Z$ has common dimensions $t\times\theta\times2$.

[NEW a34e4fce78ed76aad]
Apply Proposition \ref{PropALLbPropGen} with loss $\eps_2$ using the two actual partitioning covers. For the common dimensions $t\times\theta\times2$ of $Z$, this gives (A) unless $t\geq\delta^{\eps_3}\theta$. Write $J=\#\mathcal Z$, $N=\#\tubes$ and $u=|T|$. By the high load bound, $\#\tubes_\rho\gtrapprox_\delta\delta^{\eps_3-\zeta}J(\theta/\rho)^2$. The surviving $\rho$ parents keep all their fine shades, so Definition \ref{twoScaleGrainsDecomp} gives their common multiplicity $\mu_f$ and disjoint actual grain shades. The normalized actual fine bodies have short sides comparable to $\delta/\rho$, the local slab and convex bounds, and $D\lesssim\sqrt{\CKT}$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} with loss $\eps_2$ give
\[
\mu_f\lessapprox_\delta\delta^{-O(\eps_2)+\sigma\zeta-\sigma\eps_3}(\delta/\rho)^{-\omega}
       \big((N/J)\delta\rho/\theta^2\big)^\sigma.
\]
Divide the parent incidence by its union lower bound, then use balance and the bound on $\#\tubes_\rho$.

[NEW a0343e32d4acbab1f]
Apply Lemma \ref{unsaturatedGrainMask} to the actual retained fine family with tolerance $h\ll\eps_2(\omega+\sigma)$, taking $\eps_1$ small for its input tolerance. Its first output gives (A) upon allowing the $\delta^{O(\eps_1)}$ population loss. Otherwise restrict all grain shades to its set $E$. The common fine multiplicity transfers incidence retention to grain mass, so the robust input gives average grain density $\gtrapprox_\delta\delta^{O(\eps_1)}$ after these selections. The bound on $E$ tested on every grain, and the initial average grain density, give $a\leq\delta^{1-\eps_2/10}$ for sufficiently small $h$. In each $Z$ scale both transverse coordinates by $1/\theta$. The grains are contained in comparable rectangular models with sides $a/\theta,(\rho/\theta)c,c$, whose short normals are the transformed grain normals. The long axis makes angle $O(\theta)$ with the $Z$ axis, and the grain normal has longitudinal component $O(\theta)$. Thus the transformed long length is comparable to $c$, the tangent-plane area grows by $\sim1/\theta$, and the normal thickness grows by $\sim1/\theta$. Pad by a common factor and contract the chart by a fixed factor, giving congruent models of sides $a_*,b_*,c_*$ in the same ratios, with $a_*\le1,c_*\le1000$.

[NEW ada010d6a029dc5cd]
Color half-volume model conflicts using packing of the actual grains. Regularize their shades by Lemma \ref{everySetHasARegularShadingLem} and discard densities below $\lambda=\delta^{C\eps_1}$ for large $C$. Set $g=a_*/b_*=a/(\rho c)$ and $A=\min(1,\delta^{1-\eps_2}/(\rho c))$. Then $g\le A\le\delta^{-\eps_2}g$ by the bounds on $a$. When $A<1$, the pullback of the model thickening has inradius $\gtrsim\rho c A=\delta^{1-\eps_2}$. The upper density mask gives the hypothesis of Lemma \ref{linkedNormalCells} for $e,h,\eps_1$ small relative to $\eps_2(\omega+\sigma)$. Apply it separately in each $Z$, retaining $\gtrsim\delta^{3\eps_2}$ of the incidence.

[NEW a5c44661b32ffcacd]
Normalize a cell by $B$, with thin normal $n_0$. Each model long unit direction $e_1$ has $|e_1\cdot n_0|\lesssim g$ by containment, so $c_*Be_1$ has bounded norm and tangential component bounded below. For its middle direction $e_2$, the John sides give $|c_*Be_1\wedge b_*Be_2|\lesssim b_*/c_*$. Thus $Be_2=(e_2\cdot n_0)n_0/(gc_*)+O(1/c_*)$ is within $O(1/c_*)$ of $Be_1$'s line. The direction $n_0$ is transverse to that line, giving $|e_2\cdot n_0|\lesssim g$. Model normals differ by $O(g)$ and the cell bounds their centers. For the chart map $S_Z$, the backmap $\nu\mapsto S_Z^T\nu/|S_Z^T\nu|$ is uniformly Lipschitz since either $\theta\sim1$ or $|\nu_\perp|\gtrsim1$ by the original normal’s $O(\theta)$ axial component. Normal offsets divide by $|S_Z^T\nu|\gtrsim1$. A fixed phase subdivision fits each original square in twice its representative square, giving the local convex bound.

[NEW ac41a4b1a26d2120c]
The cells have disjoint shaded unions in each $Z$. Keep a common dyadic medium count $\mu_m$ over all cells, by shade incidence, and choose a cell with average resulting density $\gtrapprox_\delta\delta^{3\eps_2+O(\eps_1)}$. Use the cell normalization. Each actual grain is contained in a transformed model of comparable volume, hence has comparable John sides $r,r,1$, $r=\rho/\theta$, and retains essential distinctness. For their population $n$ and volume $v$, the local $M=\CKT\lesssim\delta^{-\eps_1}$ gives $\FS\lesssim M/(nv)$ and $D\lesssim\sqrt M$. For fixed $L>0$, Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} imply union $\gtrapprox_\delta\delta^{L+O(\eps_1)}r^{\omega+\sigma}nv$ for $\eps_2$ small relative to $L$. Since incidence is at most $nv$ and multiplicity is comparable to $\mu_m$, this bounds $\mu_m\lessapprox_\delta\delta^{-L-O(\eps_1)}r^{-\omega-\sigma}$. In every selected cell retain complete fine lists at the selected points.

[NEW a98b574c7c7960d46]
In each $Z$, mark the intervals of an axial partition at length $\sim\theta$ carrying fine incidence at least $s=c_0\delta^{C\eps_2}Nu\theta/J$ and shade $Z$ by the corresponding full transverse sections. The count of intervals is $O(J/\theta)$, so small $c_0$ and large $C$ retain half the mass. The $O(\theta u)$ capacity per fine tube and balanced assigned populations bound each interval's mass by $\lessapprox_\delta Nu\theta/J$. This gives a $\gtrapprox_\delta\delta^{O(\eps_2)}$ dense coarse shading. Each shaded point sees at least $\gtrsim s/(\mu_f\mu_m)$ fine volume within $O(\theta)$. Fubini gives the coarse-to-fine factor $\gtrsim s/(\theta^3\mu_f\mu_m)$.

[NEW af45eb697aa22fef5]
Factoring and balanced upward inheritance give $\CKT,\FS\lessapprox_\delta\delta^{-O(\eps_1)}$ on $\mathcal Z$. Apply a small fixed contraction to all boxes to apply $\cF$ from Proposition \ref{EiffF} with Lemma \ref{ambientRelativeVolume}; $D\lesssim\sqrt{\CKT}$ and $t\ge\delta^{\eps_3}\theta$ give coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiplying by the Fubini factor and inserting the two multiplicity bounds gives $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+2L+O(\eps_3)}Nu(N\delta)^{-\sigma}$. Choose $L$ small relative to $\sigma\zeta$ and then the $\eps_j$ in decreasing order to obtain (A).


### Operation 3: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Preserve the assigned interface.

Removed by this operation (1 blocks):

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 4: add `new:global-planar-interface` (Lemma N5.2)

Submitter's reason (a hint, never evidence): Preserve the assigned interface.

New lemma, label `EiContainedInPlane`, printed as Lemma N5.2.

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

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[NEW ab9e41e4f3569c273]
Let $\tau$ be the fraction of $Y_2$ incidence retained on $\tubes_2$. At any point a host meets $O(1)$ active packets by angular separation, and a packet meets $O(1)$ hosts by packing their directions and transverse positions within $O(\rho)$ and their unit-axis shifts in a bounded interval. Delete host lists of size below $c\tau\nu$. Each original packet contributes $\nu$ incidences, so the loss is $O(c\tau)$ of the $Y_2$ incidence. The packet cap bound divided by this list floor gives broadness error $O(\tau^{-1})$ after the angular stretch by $\sim 1/\rho$ in the parent. Keep the same partitioning cover. The host count gives (i), and the cap bound gives (ii).


## Obligations

### O-proof:new:quantitative-refined-split

Is the proof of the new unit `new:quantitative-refined-split` (operation above) a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:global-planar-interface

Is the proof of the new unit `new:global-planar-interface` (operation above) a complete and correct proof of its statement?

### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acaededcfb758d25f of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

Old text of `refinedInductionOnScaleProp`:

[REMOVED b0598]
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

New text of `refinedInductionOnScaleProp`:

[NEW acaededcfb758d25f]
\label{refinedInductionOnScaleProp}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\le2/3$ and $\omega,\zeta>0$. There are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$ dense family $(\tubes,Y)_\delta$ with $\CKT,\FS\le\delta^{-\eta}$ has one of the following outputs. (A)
\begin{equation}\label{conclusionArefinedInductionOnScaleProp}
\left|\bigcup_{T\in\tubes}Y(T)\right|\ge\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)\sqrt{|T|})^{-\sigma}.
\end{equation}
(B) A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ of density at least $\delta^\zeta$ has a balanced partitioning $\rho$ cover, $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, factoring it above and below for the Katz--Tao convex and Frostman slab tests with error $\delta^{-\zeta}$.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acaededcfb758d25f of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:refinedInductionOnScaleProp@b0692

The kept passage below (block b0692 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acaededcfb758d25f of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0692]
We say an index $i$ is of Type C if $\rho_{i+1}/\rho_i \geq 2^{-N}\delta^{(1-\omega/100)^{N}}$; in this case no further splitting is required. If instead $\rho_{i+1}/\rho_i < 2^{-N}\delta^{(1-\omega/100)^{N}}$, then apply Proposition \ref{refinedInductionOnScaleProp} (refined induction on scales) with $\omega$ and $\sigma$ as above, and $\zeta=\eps$ to each arrangement $(\tubes_{\rho_{i+1}}^{T_{\rho_i}},Y_{\rho_{i+1}}^{T_{\rho_i}})_{\rho_{i+1}/\rho_i}$; we can do this provided $\eps_2$ is chosen sufficiently small depending on $\omega,\sigma,N,$ and $\eps$. If Conclusion (A) holds for at least one $T_{\rho_i}\in\tubes_{\rho_i}$, then we say the index $i$ is of Type A. Otherwise we say that the index $i$ is of Type B.


### O-ref:refinedInductionOnScaleProp@b0693

The kept passage below (block b0693 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acaededcfb758d25f of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0693]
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


### O-ref:refinedInductionOnScaleProp@b0695

The kept passage below (block b0695 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acaededcfb758d25f of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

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


### O-ref:refinedInductionOnScaleProp@b0696

The kept passage below (block b0696 of `bigVolumeOrFineDivisions`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block acaededcfb758d25f of `new:quantitative-refined-split`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0696]
Let $\tubes_{\rho_{i+1/2}}$ be the union of the corresponding sets from  Proposition \ref{refinedInductionOnScaleProp}, and let
\[
\tubes_{\rho_{i+1}}'=\bigcup_{T_{\rho_{i+1/2}}\in\tubes_{\rho_{i+1/2}}}\tubes_{\rho_{i+1}}[T_{\rho_{i+1/2}}].
\]
Then for each $T_{\rho_i}\in\tubes_{\rho_i}'$, we have that $\tubes_{\rho_{i+1/2}}^{T_{\rho_i}}$ factors $(\tubes'_{\rho_{i+1}})^{T_{\rho_i}}$ above and below with respect to the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error $\delta^{-\eps}$.  This verifies Item (iii) from Conclusion (B) of Lemma \ref{bigVolumeOrFineDivisions}.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`LemEiContainedInPlaneRescaled` is defined in block aaa6804d062a9210b of `new:local-planar-exits` (Corollary N4.4), statement:

[aaa6804d062a9210b]
\label{LemEiContainedInPlaneRescaled}
Given $\eps,\beta>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. There are nested prisms of dimensions comparable to $\delta,c,c$ and $\delta,r,r$. The inner prism lies in the $h/2$-ball about a retained point and contains subshades retaining $\gtrsim\delta^\eps$ of the incidence and mass $\gtrsim\nu\delta^{1+\eps}c^2$. Each retained tube exits the inner prism through its long ends, with the projected axial choice of Remark \ref{remarkLongEndsExitSquareGrain} when the contributing directions have axial speed bounded below.

`PropALLbPropGen` is defined in block a5c19024cfe575b33 of `new:aspect-ratio-propositions` (Proposition N1.4), statement:

[a5c19024cfe575b33]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular prisms of dimensions comparable to $a\times b\times2$.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat outputs of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B). In Section \ref{refinedInductionOnScaleSec}, $\tubes_\rho$ and $\mathcal Z$ are the partitioning covers from Propositions \ref{grainsDecomposition}(B) and \ref{factoringConvexSetsProp}, respectively.

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.2), statement:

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

`factoringConvexSetsProp` is defined in block a69f527c06a29bff0 of `new:assigned-convex-factoring` (Proposition N1.5), statement:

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

`grainsDecomposition` is defined in block b0332 of `grainsDecomposition` (Proposition 7.5), statement:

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

`linkedNormalCells` is defined in block ab7ad810dc048cf87 of `new:linked-normal-cells` (Lemma N2.3), statement:

[ab7ad810dc048cf87]
\label{linkedNormalCells}
Let $0<a\leq b\leq c\leq 1000$ and $a\leq1$, $0<\lambda\leq1$. Let $(\mathcal P,Y)_{a\times b\times c}$ consist of rectangles with regular $\lambda$-dense individual shades in $E$, and put $g=a/b$. Let $A\in[g,1]$. Fix $e>0$. When $A<1$, assume $|E\cap N_{bA}(P)|<c_e a^e\lambda^8|N_{bA}(P)|$ for all $P$, with $c_e$ sufficiently small. There is a $\gtrsim(g/A)^3$ refinement grouped in $gc,c,c$ boxes with disjoint shaded unions. Each $\square(P')\subset 2\square(P)$ among surviving rectangles pairs grains assigned to the same box. Normalizing one assigned box gives actual grains with John sides comparable to $b/c,b/c,1$.

`twoScaleGrainsDecomp` is defined in block b0324 of `frame:7` (Section 7), fixed:

[b0324]
\begin{defn}\label{twoScaleGrainsDecomp}
Let $\lambda>0$, $0<\delta\leq\rho\leq 1$ and $\delta\leq a\leq b\leq c$ with $\rho = b/c$. Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their associated shading, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. We say $(\mathcal{P},Y)_{a\times b\times c}$ is a \emph{robustly $\lambda$-dense two-scale grains decomposition of $(\tubes,Y)_\delta$ with regard to (wrt) $\tubes_\rho$} if the following is true:
\begin{itemize}

\item[(i)] For each $P\in\mathcal{P}$, there is a unique $\tubes_\rho\in\tubes_{\rho}$ satisfying $P\subset T_\rho$ and $\angle(\dir(P),\dir(T_{\rho}))\leq 2\rho$. This induces a partition $\mathcal{P}=\bigsqcup_{\tubes_{\rho}} \mathcal{P}_{T_{\rho}}$.

\item[(ii)] For each $T_{\rho}\in\tubes_\rho$, the sets $\{Y(P)\colon P\in P\in\mathcal{P}_{T_\rho}\}$ are disjoint, and we have
\begin{equation}\label{equalityOfTubesGrains}
\bigcup_{T\in\tubes[T_\rho]}Y(T) = \bigsqcup_{P\in\mathcal{P}_{T_\rho}}Y(P).
\end{equation}

\item[(iii)] The pair $(\mathcal{P},Y)_{a\times b\times c}$ is $\lambda$-dense, and furthermore there exists a number $\mu$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in \eqref{equalityOfTubesGrains}$, we have $\#\tubes[T_\rho]_Y(x)\sim\mu$.


\item[(iv)] For each $T_{\rho}\in\tubes_\rho$ and each pair $T\in\tubes[T_\rho]$ and $P\in\mathcal{P}_{T_\rho}$ with $Y(T)\cap Y(P)\neq\emptyset$, we have that $T$ exits $P$ through the ``long end'' (See Figure \ref{exitLongEndsFig}), and $Y(T)\cap P \subset Y(P)$.
\end{itemize}
\end{defn}

`unsaturatedGrainMask` is defined in block aa415c029c42194c5 of `new:occupied-ball-cutoff` (Lemma N2.2), statement:

[aa415c029c42194c5]
\label{unsaturatedGrainMask}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq2/3$ and $\omega>0$. For $t>0$, then sufficiently small $z,\eta>0$, let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes),\FS(\tubes)\leq\delta^{-\eta}$. Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. Either $|U|\gtrsim\delta^{\omega-t/2}nu(n\sqrt u)^{-\sigma}$, or there is $E\subset U$ retaining a $1-O(\delta^z)$ fraction of shaded incidence, with
\[
|E\cap K|\lesssim\delta^{-t}(\delta/\min(R,1))^{\omega+\sigma}|K|
\]
whenever the convex body $K$ has inradius $R\ge\delta$.

## Statements the kept paragraphs of the patched proofs cite

`findingGoodBroadness`, block b0341 of `findingGoodBroadness` (Lemma 7.8):

[b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}
