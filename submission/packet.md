# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Direct conditional volume for prisms
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 6a267ccc42acaea3b84ddfa20cc641f412cee874794fc4add97d362b00107897 (depth 4), 1836 lines, 34 pages
- resulting state: 985efdc7685b15ab1f83c9cbed00bc55deafdb56733e5b5032b952164450800c (depth 5), 1764 lines, 33 pages
- cut: 72 lines (an entry must cut at least 54, one page)
- obligations: 10

## Operations

### Operation 1: add `new:direction-caps` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Restore the directional broadness lemma referred to in the fixed two-ends remark.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.1.

[NEW abae6f5e99d98af89]
\label{findingGoodBroadness}
A finite nonempty direction multiset has selected lists broad inside their caps at scales $\geq\delta$ with constant error. The cap radius $\rho$ comes from a fixed $O(1+|\log\delta|)$-point mesh in $[\delta,1]$, and their centers are $100\rho$ separated. Each list contains $\gtrsim\rho^{\boldsymbol\beta}$ of the input, and together they retain a logarithmic fraction.

[NEW a64f3aec70e1ea01b]
In a small chart retaining fixed mass, remove a smallest dyadic cube of side $s\gtrsim\delta$ containing at least $cns^{\boldsymbol\beta}$ surviving entries, repeatedly until half the chart mass is removed, where $n$ is the input count and $c$ is fixed small. The root qualifies. Every strict descendant is below threshold, and a smaller cap meets $O(1)$ descendants of comparable side. For radii comparable to $s$ use the full list. Select a side by removed mass and a residue color. Use caps of radius $Cs$ with fixed $C$ for all charts, choosing the charts small enough and the residue spacing large enough for the stated radius and separation. For bounded-below $\delta$, use one unit cap from a fixed cover.


### Operation 2: patch `new:prism-bound` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Prove the relative estimate by an angular stopping tree and actual round tube shadows.

Removed by this operation (1 blocks):

[REMOVED a45939d2364f43cab]
The arbitrary-error bound is $\cE(0,s)$ because $1/F\sim m^{-1}N|T|$. Lemma \ref{copyGain} gives $\cE(\sigma,s+\sigma)$ for $0<\sigma\le2/3$. Apply Proposition \ref{EiffF}. For the John shapes of shortest dimension $a$, the $\cF$ bracket including $D$ is at most a fixed inverse power $a^{-C}$. Indeed $m\gtrsim1$, positive slab volumes are at least a constant times $a^3$, and $D\leq\sqrt N$. The population is polynomial in $1/a$: round the centers, generating segments and ellipsoid matrices of tubes, or the edge vectors of boxes, on a small $a$-mesh. These parameters are bounded. Bodies in one cell are Hausdorff-close relative to their shared inradius and therefore overlap by more than half. Since $b^\sigma\ge a^\sigma$, take $(C+1)\sigma<\eps/2$ and use the $\cF$ estimate at loss $\eps/2$. This proves the claimed prism bound.


### Operation 3: remove `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): The direct round-to-prism bound has no need of this ancillary result.

Removed: the statement below and its 11 proof blocks (69 lines).

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}


### Operation 4: remove `isolatePrismsBroad` (Lemma 5.15)

Submitter's reason (a hint, never evidence): The direct round-to-prism bound has no need of this ancillary result.

Removed: the statement below and its 1 proof blocks (22 lines).

[REMOVED b0191]
\begin{lem}\label{isolatePrismsBroad}
For all $\eps>0$, there exists $\eta,c>0$ so that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^\eta$ dense. Then there exists a refinement $(\mathcal{P}',Y')_{a\times b\times 1}$ with $\sum_{P'\in\mathcal{P}'}|Y'(P')|\gtrapprox_a a^\eps\sum_{P\in\mathcal{P}}|P|$ and cover $\mathcal{W}$ of $\mathcal{P}'$ by congruent convex sets, such that the following holds.
\begin{itemize}
	\item[(A)] The shading $Y'$ is regular, in the sense of Definition \ref{regularShading}.
	\item[(B)] $\mathcal{W}$ is a $\approx_a 1$ balanced cover of $\mathcal{P}'$, and factors $\mathcal{P}'$ from below with respect to the Frostman Slab Wolff axioms, with error $a^{-\eps}$.
	\item[(C)] All of the convex sets in $\bigcup_{W\in\mathcal{W}}\mathcal{P}^{\prime W}$ have the same dimensions up to a multiplicative factor of 2, i.e.~each one is comparable (after a suitable rigid transformation) to a common convex set $\tilde P$ (see Remark \ref{failureToBeCongrudentAfterRescaling} below).
	\item[(D)] For each $W\in\mathcal{W}$, the sets $\mathcal{P}^{\prime W}$ and their associated shading satisfy $\theta_{\operatorname{min}}\geq a^\eps$, in the sense of Definition \ref{thetaMinDefn}.
	\item[(E)] The sets $\bigcup_{P'\in\mathcal{P}'[W]}Y'(P)$, $W\in\mathcal{W}$ are pairwise disjoint.
\end{itemize}
\end{lem}


### Operation 5: remove `new:slab-factors` (Proposition N1.7)

Submitter's reason (a hint, never evidence): The direct round-to-prism bound has no need of this ancillary result.

Removed: the statement below and its 3 proof blocks (19 lines).

[REMOVED a696ce65a13bce248]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ by subsets of any prescribed convex container $R\subset B(0,1)$ of the input bodies, with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.


### Operation 6: remove `new:weighted-slabs` (Lemma N1.6)

Submitter's reason (a hint, never evidence): The direct round-to-prism bound has no need of this ancillary result.

Removed: the statement below and its 3 proof blocks (23 lines).

[REMOVED a87104921537849df]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body has shade density at least $\lambda/2$, and the group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of group body volume contained wholly in any width-$u$ strip is $O_n(u/s_i)$.


### `new:prism-bound` (Lemma N2.5) after this entry, in full

[a75aa8e68eaf0472c]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$ suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}/F$ on nonempty $\delta^\eta$-dense tube families of arbitrary relative convex Frostman error $F$. Under $A(s)$, a nonempty $a^\eta$-dense essentially distinct family of affine images of round tubes or boxes of John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

[NEW a9b4f806bc20aebb1]
Write $N=\#\mathcal P$ and let $U$ be the entering shaded union. Enter at one fixed ball containing all labels. At every node, shades are subsets of the entering shades on labels wholly contained in that node. Apply Lemma \ref{everySetHasARegularShadingLem} to rectangular envelopes. Fix a small exponent $L>0$ and then $\gamma>0$. In an occupied convex node $W$ use its John chart. Choose a common dyadic pair of short widths by current shade incidence and place the normalized bodies in rectangular envelopes with exactly common sides $a_W,b_W,c_W$ in those dyadic ranges, increasing the long side to a common bounded constant. The bounded inverse chart gives $a_W\gtrsim a$ and $b_W\gtrsim b$, and bounds the original long sides below in the new chart. The envelope volume is therefore comparable to the normalized body volume. By a common contraction take $c_W$ and all center norms small constants. Repeated identical envelopes have bounded multiplicity: their original bodies have uniformly bounded inradii in the envelope chart, so a constant-size Hausdorff net and essential distinctness bound their number. Keep the largest shade for each envelope and regularize it inside that rectangle. Use regularity at scales at least the short side. The shade remains a subset of the actual original body.

[NEW a2d4b6249870a2c30]
If the smaller short width is at least $a^\gamma$, stop at $W$. Otherwise classify points of the current shades by whether their incident rectangle normals, viewed up to sign, have diameter at most $a^\gamma$. If these points carry at least half the incidence, split. A shifted grid of side $C a^\gamma$ on the matrices $nn^{\mathsf T}$, where $n$ is the unit normal, captures the entire list of a fixed such point in one cell with probability at least $3/4$ for a fixed large $C$. In each cell use a representative normal and bin the center offsets of its rectangles on that normal with an independently shifted grid of width $C' a^\gamma$. At a narrow point these offsets have span $O(C a^\gamma)$, so the whole list is captured with probability at least $3/4$ for $C'$ large. Fix grids retaining a constant fraction of the narrow incidence. Each label has one cell and one bin. The corresponding padded strip contains its whole original body, since the narrow side is below $a^\gamma$ and angles to the representative are $O(C a^\gamma)$. Intersect with $W$ to get the next node in physical space. Retain only captured point lists; the child shade unions are disjoint. Child volumes are at most $a^{\gamma/2}|W|$ for small $a$, and each child contains a body of volume $\gtrsim a^2$. The depth is therefore at most $D=O(1/\gamma)$.

[NEW a81336313986d36e2]
If broad points carry half the incidence, stop at $W$ with these broad points as anchors. At any anchor of a rectangle one of the current regular companion rectangles has normal making angle at least $a^\gamma/2$ with its normal. Companions keep their regular shades from before the anchor restriction. If the short ratio $a_W/b_W$ is below $a^\gamma/10$, apply Lemma \ref{OnePrismWithTangentPlanes} to the rectangle with its anchor shade at angle comparable to $a^\gamma$. The resulting neighborhood fits in a round tube of radius $O(b_W)$, and its volume is at least a constant times $a^\gamma b_W^2$. When the ratio is larger, the anchor shade itself suffices. Thus, if both the anchor density and regular companion densities are $\gtrsim a^{2\eta}$, a round model of radius comparable to $b_W$ carries the union of actual shades in it at density $\gtrsim a^{\gamma+9\eta}$, absorbing the logarithmic losses. At a stop with $a_W\ge a^\gamma$, the anchor shades alone give a density bounded below by a constant times $a^{\gamma+2\eta}$, since $b_W$ is bounded above. In all cases use a common length, extending about the closest point on the representative axis after a fixed contraction of the chart. The round models lie in the unit ball, and contain their rectangles and the marked neighborhoods.

[NEW a0ad6c0dd4e05f893]
At any preparation step or anchor restriction discard a label whose available shade is below $a^{2\eta}$ times its body volume. Regularization loses at most a constant factor. The total cost of the low-density deletions is $O(D a^{2\eta}\sum_P |P|)$, since each label belongs to one node at each depth. The incidence retained by all the other choices through depth $D$ is a fraction at least a fixed inverse power of $1+|\log a|$, including the selections of common widths; thus these deletions preserve terminal incidence $\gtrsim a^{\eta+o(1)}\sum_P|P|$. Empty nodes can be discarded.

[NEW a1baa0ede65367cc4]
At a stop, net the axes of the round models at scale comparable to $b_W$, after selecting a fixed direction cap. Use separated phase cells and a range of comparable cell loads to keep $n_W$ actual anchored labels. This costs at most logarithmic factors. The original population is polynomial in $1/a$, since the centers, axes and ellipsoid data of affine tubes, or edge data of boxes, have bounded parameters and an $O(a)$ net with sufficiently small constant separates bodies that can be essentially distinct. A common fixed enlargement of the model radius within each class covers all its original rectangular labels. Fix the initial chart contraction small enough to leave all the enlarged patterns in the unit ball. Take the shade in each model from the actual node union. The models are essentially distinct after retaining a separated color. For a convex test containing some models, their assigned original labels are contained in its physical inverse image. Their equal loads therefore bound the model relative convex error $F_W$ by $C FN |W|/n_W$; constants allow the common chart contraction and the comparable original volumes. Also $F_W\gtrsim1$. The count satisfies $\sum_W n_W\gtrsim a^{\eta+o(1)}N$ by the terminal incidence and the volume of an original label.

[NEW a5dcd714653efb1f1]
When $b_W\le a^L$ use $A(s)$ on the round models at loss $\eps/4$. Choose $\gamma\ll L$ times its entering density tolerance, and then $\eta\ll\gamma$. Since $b_W\gtrsim a$, the scale loss in this estimate is bounded below by a constant times $a^{\eps/4}$. In the other case a single shade supplies the same relative lower bound $a^{\eps/2}b_W^s/F_W$ for $L\ll\eps$, since its volume is $\gtrsim a^{\gamma+9\eta}b_W^2$ and $F_W\gtrsim1$. Multiplying by $|W|$ and using $b_W\gtrsim b$ gives a physical lower bound $\gtrsim a^{\eps/2}b^s n_W/(FN)$ on the actual node union. Sum the disjoint terminal unions, which are subsets of $U$, and take $\eta$ below the remaining loss. For $a$ bounded below, one average shade suffices.


## Obligations

### O-proof:new:direction-caps

Is the proof of the new unit `new:direction-caps` (operation above) a complete and correct proof of its statement?

### O-patch:new:prism-bound

Is the proof of `new:prism-bound` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-frame:slabWolffFactoring@b0103

The fixed passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a696ce65a13bce248]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ by subsets of any prescribed convex container $R\subset B(0,1)$ of the input bodies, with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

Fixed passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-frame:findingSlabsLem@b0115

The fixed passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a87104921537849df]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body has shade density at least $\lambda/2$, and the group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of group body volume contained wholly in any width-$u$ strip is $O_n(u/s_i)$.

Fixed passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-frame:slabWolffFactoring@b0115

The fixed passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a696ce65a13bce248]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ by subsets of any prescribed convex container $R\subset B(0,1)$ of the input bodies, with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

Fixed passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-frame:EiffF@b0185

The fixed passage below (block b0185 of `frame:5.2`) refers to `EiffF`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

Fixed passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-frame:slabWolffFactoring@b0188

The fixed passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a696ce65a13bce248]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ by subsets of any prescribed convex container $R\subset B(0,1)$ of the input bodies, with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

Fixed passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-frame:EiffF@b0195

The fixed passage below (block b0195 of `frame:5.2`) refers to `EiffF`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

Fixed passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-frame:isolatePrismsBroad@b0195

The fixed passage below (block b0195 of `frame:5.2`) refers to `isolatePrismsBroad`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0191]
\begin{lem}\label{isolatePrismsBroad}
For all $\eps>0$, there exists $\eta,c>0$ so that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^\eta$ dense. Then there exists a refinement $(\mathcal{P}',Y')_{a\times b\times 1}$ with $\sum_{P'\in\mathcal{P}'}|Y'(P')|\gtrapprox_a a^\eps\sum_{P\in\mathcal{P}}|P|$ and cover $\mathcal{W}$ of $\mathcal{P}'$ by congruent convex sets, such that the following holds.
\begin{itemize}
	\item[(A)] The shading $Y'$ is regular, in the sense of Definition \ref{regularShading}.
	\item[(B)] $\mathcal{W}$ is a $\approx_a 1$ balanced cover of $\mathcal{P}'$, and factors $\mathcal{P}'$ from below with respect to the Frostman Slab Wolff axioms, with error $a^{-\eps}$.
	\item[(C)] All of the convex sets in $\bigcup_{W\in\mathcal{W}}\mathcal{P}^{\prime W}$ have the same dimensions up to a multiplicative factor of 2, i.e.~each one is comparable (after a suitable rigid transformation) to a common convex set $\tilde P$ (see Remark \ref{failureToBeCongrudentAfterRescaling} below).
	\item[(D)] For each $W\in\mathcal{W}$, the sets $\mathcal{P}^{\prime W}$ and their associated shading satisfy $\theta_{\operatorname{min}}\geq a^\eps$, in the sense of Definition \ref{thetaMinDefn}.
	\item[(E)] The sets $\bigcup_{P'\in\mathcal{P}'[W]}Y'(P)$, $W\in\mathcal{W}$ are pairwise disjoint.
\end{itemize}
\end{lem}

Fixed passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-frame:slabWolffFactoring@b0369

The fixed passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED a696ce65a13bce248]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ by subsets of any prescribed convex container $R\subset B(0,1)$ of the input bodies, with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

Fixed passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


## Text the new blocks refer to

`OnePrismWithTangentPlanes` is defined in block a143499a50475d5cd of `new:tangent` (Lemma N1.4), statement:

[a143499a50475d5cd]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ with $b\leq100$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\label{prismsWithTangentPlanes}Under the same hypotheses on the family and its shades, for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}
