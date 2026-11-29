# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Split
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state a41ccd0b5501ded67eab47c70074c79edcdd25e7615b8a7af487f631fd03303a (depth 4), 2764 lines, 52 pages
- resulting state: 10d25fdf483bcb1cbb6001f4478009b20b52eb6cd95393e01c78abf7dcdc8fbe (depth 5), 2687 lines, 50 pages
- cut: 77 lines (an entry must cut at least 54, one page)
- obligations: 9

## Operations

### Operation 1: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Split.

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

Submitter's reason (a hint, never evidence): Mass.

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

[NEW aa400a91e82533fe8]
Keep the actual assigned boxes, using their common dimensions comparable to $t\times\theta\times2$ with $\rho\le t\le\theta\le1$. The bounded containing ball and the presence of a radius-$\rho$ unit child give these parameters by truncating the short widths at one. The assigned loads and all convex tests remain in the original boxes.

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

[NEW a27281f4e2b5a8ae9]
Let $B$ normalize the cell. The normalized John sides $r,r,1$, $r=\rho/\theta$, bound the image area of a $b_*\times c_*$ model face by $O(r)$. For its unit normal $\nu$, the area factor $|\det B|\,|B^{-T}\nu|$ is therefore $O(c_*^{-2})$. Since $|\det B|\sim(g c_*^3)^{-1}$, the component of $\nu$ parallel to the cell plane is $O(g)$. The cell also bounds normal center offsets by $O(gc_*)$. For the chart map $S_Z$, the backmap $\nu\mapsto S_Z^T\nu/|S_Z^T\nu|$ is uniformly Lipschitz since either $\theta\sim1$ or $|\nu_\perp|\gtrsim1$ by the original normal’s $O(\theta)$ axial component. Normal offsets divide by $|S_Z^T\nu|\gtrsim1$. A fixed phase subdivision fits each original square in twice its representative square, giving the local convex bound.

[NEW ac41a4b1a26d2120c]
The cells have disjoint shaded unions in each $Z$. Keep a common dyadic medium count $\mu_m$ over all cells, by shade incidence, and choose a cell with average resulting density $\gtrapprox_\delta\delta^{3\eps_2+O(\eps_1)}$. Use the cell normalization. Each actual grain is contained in a transformed model of comparable volume, hence has comparable John sides $r,r,1$, $r=\rho/\theta$, and retains essential distinctness. For their population $n$ and volume $v$, the local $M=\CKT\lesssim\delta^{-\eps_1}$ gives $\FS\lesssim M/(nv)$ and $D\lesssim\sqrt M$. For fixed $L>0$, Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} imply union $\gtrapprox_\delta\delta^{L+O(\eps_1)}r^{\omega+\sigma}nv$ for $\eps_2$ small relative to $L$. Since incidence is at most $nv$ and multiplicity is comparable to $\mu_m$, this bounds $\mu_m\lessapprox_\delta\delta^{-L-O(\eps_1)}r^{-\omega-\sigma}$. In every selected cell retain complete fine lists at the selected points.

[NEW a98b574c7c7960d46]
In each $Z$, mark the intervals of an axial partition at length $\sim\theta$ carrying fine incidence at least $s=c_0\delta^{C\eps_2}Nu\theta/J$ and shade $Z$ by the corresponding full transverse sections. The count of intervals is $O(J/\theta)$, so small $c_0$ and large $C$ retain half the mass. The $O(\theta u)$ capacity per fine tube and balanced assigned populations bound each interval's mass by $\lessapprox_\delta Nu\theta/J$. This gives a $\gtrapprox_\delta\delta^{O(\eps_2)}$ dense coarse shading. Each shaded point sees at least $\gtrsim s/(\mu_f\mu_m)$ fine volume within $O(\theta)$. Fubini gives the coarse-to-fine factor $\gtrsim s/(\theta^3\mu_f\mu_m)$.

[NEW a08e8ca961de89d37]
Factoring and balanced upward inheritance give $\CKT,\FS\lessapprox_\delta\delta^{-O(\eps_1)}$ on $\mathcal Z$. Half overlap would put both boxes in fixed dilates by Lemma \ref{ellipsoidLem}, contrary to padded uniqueness of their children. A fixed contraction preserves distinctness and fits the actual boxes in the unit ball. Apply $\cF$ from Proposition \ref{EiffF} with Lemma \ref{ambientRelativeVolume}; $D\lesssim\sqrt{\CKT}$ and $t\ge\delta^{\eps_3}\theta$ give coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiplying by the Fubini factor and inserting the two multiplicity bounds gives $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+2L+O(\eps_3)}Nu(N\delta)^{-\sigma}$. Choose $L$ small relative to $\sigma\zeta$ and then the $\eps_j$ in decreasing order to obtain (A).


### Operation 3: add `new:point-cap-partition` (Lemma N5.2)

Submitter's reason (a hint, never evidence): Caps.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.2.

[NEW a3348ca3c0017255b]
\label{findingGoodBroadness}
Given $0<\delta\le1$ and $\boldsymbol\beta>0$, a finite nonempty $\delta$-separated direction set has disjoint caps of a common radius $\rho\in[\delta,1]$ carrying selected lists. Each list contains $\gtrsim\rho^{\boldsymbol\beta}$ of the input and is broad with constant error at scales $[\delta,\rho]$. The lists together retain a fraction $\gtrsim(1+|\log\delta|)^{-1}$.

[NEW a6b946cb882d85dbd]
Until less than half the input remains, maximize the surviving cap count divided by $s^{\boldsymbol\beta}$, $\delta\le s\le1$. Record the surviving points in a maximizing cap and delete its $1000$-dilate. The maximizing ratio bounds every smaller cap test on the recorded points and the deletion-to-record count ratio. For dilates of radius greater than one, use a bounded cover by unit caps. Testing a fixed unit cap cover gives the recorded count lower bound since at least half the input remains at each choice.

[NEW ae5865df89c4d8978]
Choose one dyadic radius class by total recorded mass and enlarge its caps to the upper endpoint, capped at one. A later recorded point survived deletion by the earlier enlarged cap of radius $1000s$, so their centers are separated by more than the sum of the common radii. Enlarging the radius by at most two changes broadness and the count floor by at most fixed factors.


### Operation 4: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Convolution.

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


## Obligations

### O-proof:new:quantitative-refined-split

Is the proof of the new unit `new:quantitative-refined-split` (operation above) a complete and correct proof of its statement?

### O-proof:new:point-cap-partition

Is the proof of the new unit `new:point-cap-partition` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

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

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.5), statement:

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

`factoringConvexSetsProp` is defined in block a0480a16afaa79da4 of `new:assigned-convex-factoring` (Proposition N1.1), statement:

[a0480a16afaa79da4]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a subpower refinement $\mathcal U'$ and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. It satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors.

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
