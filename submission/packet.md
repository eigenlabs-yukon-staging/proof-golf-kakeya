# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Direct rectangular products with the full prism equivalence
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state bd22bbcd2fd0e8ce04e3fd13f4917a03ce4eb5fdb64dca9722e77a6336b2850c (depth 4), 1971 lines, 37 pages
- resulting state: f45bf02b254b0ca422f479a78f90f4f000ddfb213c81ac5ef75432844f6dcd29 (depth 5), 1889 lines, 35 pages
- cut: 82 lines (an entry must cut at least 54, one page)
- obligations: 10

## Operations

### Operation 1: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Remove the unused directional reduction.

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


### Operation 2: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Use the local assigned chart proof without a global initial common chart.

Removed by this operation (4 blocks):

[REMOVED b0196]
\begin{proof}[Proof of Proposition \ref{EiffF}]
It suffices to prove that $\TcE(\sigma,\omega)\implies \cF(\sigma,\omega)$. Fix $0 <\sigma\leq 2/3,\ \omega> 0$, and suppose $\TcE(\sigma,\omega)$ is true. Fix $\eps>0$. Then there exists $\eta_0>0$ so that the volume estimate \eqref{TCEEstimate} holds for all pairs $(\tubes,Y)_{\delta}$ that are $\delta^{\eta_0}$ dense and satisfy $\FS(\tubes)\leq\delta^{-\eta_0}$.

[REMOVED b0197]
Let $\kappa,\eta>0$ be quantities to be determined below. Let $0<a\leq b\leq 1$ and let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Our goal is to prove that
\begin{equation}\label{desiredIneqForPropEiffF}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
with $m,\ell$, and $D$ as defined in \eqref{defnOfD}.

[REMOVED b0198]
\medskip

[REMOVED b0199]
\noindent {\bf Step 1.}
Let $\eta_1$ be a small quantity to be determined later (we will select $\eta_1$ very small compared to $\eta_0$, and $\eta$ very small compared to $\eta_1$). We will choose $\eta>0$ sufficiently small so that we can apply Lemma \ref{isolatePrismsBroad} with $\eta_1/4$ in place of $\eps$ to $(\mathcal{P},Y)_{a\times b \times 1}$. Denote the output of that lemma by $(\mathcal{P}_1,Y_1)_{a\times b\times 1}$ and $\mathcal{W}$. By Conclusion (B) of Lemma \ref{isolatePrismsBroad} we have $\FS(\mathcal{P}_1^{W})\leq a^{-\eta_1/4}$ for each $W\in\mathcal{W}_1$. By Conclusion (E) of Lemma \ref{isolatePrismsBroad}, we have
\begin{equation}\label{disjointnessOfP1}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \sum_{W\in\mathcal{W}}\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big|.
\end{equation}


### Operation 3: remove `new:induced` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Keep only the local box projection and the round lift.

Removed: the statement below and its 3 proof blocks (48 lines).

[REMOVED a91ce64e048ba5745]
\label{inducedShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.


### Operation 4: remove `new:prism-product` (Lemma N2.6)

Submitter's reason (a hint, never evidence): The aggregate product now works directly in its rectangular boxes.

Removed: the statement below and its 3 proof blocks (35 lines).

[REMOVED a44fcf9ad88c946b5]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$, and fix $\eps>0$. Take $\eta>0$ sufficiently small. Let a nonempty essentially distinct family of convex bodies of comparable John widths $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer convex Frostman error $F_{\rm out}$. Give each body a nonempty group of essentially distinct whole fine $\delta$-tubes, with local convex Frostman error at most $F_{\rm in}$. The groups are balanced to within $\delta^{-\eta}$ and have total shade incidence at least $\delta^\eta$ times their total volume. The same fine label may occur in different bodies. Suppose each group partitions into whole fine families hosted by contained round tubes of a common radius $\rho\lesssim a$. The host populations per body and fine loads per host are balanced to within $\delta^{-\eta}$ and the host groups have relative convex Frostman error at most $\delta^{-\eta}$. Then the fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm out}F_{\rm in})$. For $F_{\rm out},F_{\rm in}\le\delta^{-\eta}$ use each fine tube as its own host and spend half the allowed loss.


### Operation 5: add `new:round-lift` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Use the geometric operation only at its live scope.

New lemma, label `roundProduct`, printed as Lemma N5.1.

[NEW a917eee9e920d20b5]
\label{roundProduct}
In a partitioning tree of at most three nested round covers of unit length, with root of radius one, give each fine tube a shade of density at least $\lambda$. At level $i$, suppose any shading of the children of a parent, of aggregate density at least $c\lambda$, has union of volume at least $b_i$ times the parent volume. For a sufficiently small absolute $c>0$ the original fine shaded union has volume $\gtrsim\lambda^2\prod_i b_i$.

[NEW a2dc3af6015ec3b42]
Let $U$ be the original fine union and $d$ the fine radius. Each fine tube sees $O(d^{-1})$ cubes of side $d$, so removing points in cubes of $U$-density below a small multiple of $\lambda$ preserves at least half its shade. The survivors see $U$ at density $\gtrsim\lambda$ in comparable balls. In a parent of radius $R$ mark axial length-$R$ cells where the child shade union has density at least $c_1 b_i$. The unmarked cells cannot hold half the child incidence by the local hypothesis for small $c_1$. Each child supplies at most a constant times $R$ of its full volume to a cell, so marked cells form a parent shade of density at least a fixed fraction of the current average. Integrate the child density witnesses over the child union in a marked cell. Reversing the order costs at most one child ball per unit volume, and gives parent-ball density at least the old witness density times $\gtrsim b_i$. Repeat up to the root, choosing $c$ below the accumulated fixed loss. Integrating root witnesses yields the desired product.


### Operation 6: add `new:rectangular-product` (Lemma N5.2)

Submitter's reason (a hint, never evidence): Use the geometric operation only at its live scope.

New lemma, label `prismProduct`, printed as Lemma N5.2.

[NEW a9dbb028c78b2a708]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty essentially distinct rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a group of essentially distinct fine $\delta$-tubes of local relative error at most $F_{\rm in}$. The groups have aggregate shade density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. A fine label may occur in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host.

[NEW a617f786a00b2a4a0]
Let $U$ be the fine union. Choose cubes of side $a$ of a common $U$-density $\Lambda$ by fine incidence. Polynomial bounds on cubes and tagged multiplicities follow from phase and box packing, so sufficiently low densities carry negligible incidence. Keep boxes above half the resulting mean density, so each kept box has density $\gtrapprox_\delta\delta^{O(\eta)}$ and the count fraction has the same lower bound. The restricted fine union in any kept box $W$ occupies volume $O(\Lambda|W|)$. Its John chart contains actual affine round tubes with dimensions comparable to $\delta/b,\delta/a,1$. Lemma \ref{prismBound} at loss $\eps/16$ gives $\Lambda\gtrsim\delta^{\eps/4}(\delta/a)^s/F_{\rm in}$, using an average shade instead for shortest normalized width at least $\delta^{\eps/100}$. When $a\ge\delta^{\eps/100}$ that fine lower bound in one box suffices, since $|W|\gtrsim a^2$ and $b^s/F_{\rm out}\lesssim1$.

[NEW a6b0f897a3587e72d]
Otherwise mark each host's length-$\rho$ axial cells that meet its selected fine shades. At most $O(\rho\delta^2)$ of one fine shade lies in a cell, so balance gives mean host density $\gtrapprox_\delta\delta^{O(\eta)}$ in each box. Project to its middle and long coordinates and divide the middle coordinate by $b$. Each projected axis has length comparable to one, by its long component when $b\ll1$ and its small short component otherwise. Enlarge the projected marks by the image of an $O(a)$ ball, of transverse width comparable to $w=a/b$ across each projected axis. The marked axial intervals project to length comparable to their total length, hence to the individual shade fraction. Thus the resulting shades in covering rectangles of width $w$ and length comparable to one have mean density $\gtrapprox_\delta\delta^{O(\eta)}$. A planar convex test containing these rectangles, pulled back and crossed with the short interval, counts their host tubes and gives absolute error $O(nw\delta^{-\eta})$ for $n$ hosts. Lemma \ref{cordobaLem} gives union area $\gtrapprox_\delta\delta^{O(\eta)}$. Reflect excess area across the projection rectangle sides. This decreases scaled distances to centers inside, with bounded multiplicity. Lift the clipped union by whole short fibers. This is a box shade within $O(a)$ of the marks.

[NEW a50401465e3e3cce0]
Every induced point sees the original $U$-density $\gtrsim\Lambda$ in an $O(a)$ ball, using the original cube of a fine witness for its mark. Reverse the incidence integral to obtain $|U|\gtrsim\Lambda$ times the induced box shade union. The outer error costs the reciprocal retained fraction. Lemma \ref{prismBound} at loss $\eps/16$ gives induced union volume $\gtrsim\delta^{\eps/4}b^s/F_{\rm out}$. Choose $\eta$ below the prism tolerances in both applications.


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[NEW a22bb748a0f19d557]
Only $\TcE\Rightarrow\cF$ needs proof. Fix the desired loss $\eps>0$, and choose $\eta_1>0$ sufficiently small for $\TcE$ at loss $\eps/4$. On an $a^\eta$-dense input with $\eta$ sufficiently small, apply Lemma \ref{isolatePrismsBroad} with exponent $\eta_1/4$. Write $\mathcal P_1,Y_1,\mathcal W$ for its output. By (B) each relative slab constant is at most $a^{-\eta_1/4}$, and by (E) their shaded unions pull back to pairwise disjoint sets. Use $m,\ell,D$ from \eqref{defnOfD}.

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[a78745ff95a93cc09]
Inside each $W$ take a separated net of the neighborhoods in \eqref{densityOfTildeBNbhd}, at $r=\tilde b$. Assign the prism labels to the dilated net tubes. After fixed contraction, extend their axes to centered unit segments and keep a bounded conflict color by phase packing. Choose one local dyadic load $h_W$, retaining $n_W\sim kh_W\gtrapprox_a\#\mathcal P_1[W]$ labels on $k$ unit tubes of radius comparable to $r$ shaded by the contracted union at density $\gtrsim a^{\eta_1}$.

[ad14c0a97a423603e]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Enclose each pulled-back tube dilation by its outer John rectangle and truncate each coordinate interval to the projection interval of the fixed input ball. The resulting rectangles $\hat{\mathcal P}$ contain the assigned whole prisms, have short sides $a',b'$ and long side comparable to one, and satisfy $|\hat P|\lesssim vr^2$. The packing below gives
\begin{equation}\label{needToControlPInsideHatP}h_W\lesssim (D|\hat P|/p)^2.\end{equation}

[afee762457faca2cf]
Use $\TcE$ with loss $\eps/2$ if $r\le a^{\eps/5}$; otherwise one shade suffices, since $M\gtrsim kr^2$ and $k\lesssim r^{-4}$ bound the dimensionless tube factor. The normalized bound multiplied by $v$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega v r^{2-\sigma}k^{1-\sigma}M^{3\sigma/2-1}$. Substitute the convex bound and $k\sim n_W/h_W$. The remaining quotient is $(\sqrt v\,vr^2/(n_W\sqrt{h_W}))^\sigma\gtrsim(p/(D\ell N))^\sigma$ by the packing bound and $|\hat P|\lesssim vr^2$, with coefficient $a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}p^{1-3\sigma/2}n_W$. Sum using disjointness and $\sum_Wn_W\gtrapprox_a a^{\eta_1/4+\eta}N$.

[b0217]
Fix $\hat P\in\hat{\mathcal P}$. Let $\mathcal{P}^\dag$ be a maximal set of essentially distinct $\min(a',b)\times b\times 1$ prisms contained in $\hat P$, so that each $P\in\mathcal{P}[\hat P]$ is contained in at least one $P^\dag\in\mathcal{P}^\dag$. We claim that
\begin{equation}\label{cardPDag}
\#\mathcal{P}^\dag \sim (|\hat P|/|P^\dag|)^2.
\end{equation}
Indeed, when $a'\leq b$, the RHS of \eqref{cardPDag} is $(b'/b)^2$ and the numerology comes from the fact that a $b'\times 1$ rectangle can be filled with about $(b'/b)^2$ essentially distinct $b\times 1$ rectangles. When $a'\geq b$ the RHS of \eqref{cardPDag} is $(a'b'/b^2)^2$, and the numerology comes from the fact that a $a'\times b'\times 1$ prism can be filled with about $(b'/a')^2$ essentially distinct $a'\times a'\times 1$ tubes, and each of these tubes can be filled with about $(a'/b)^4$ essentially distinct $b\times b\times 1$ tubes.

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


## Obligations

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:round-lift

Is the proof of the new unit `new:round-lift` (operation above) a complete and correct proof of its statement?

### O-proof:new:rectangular-product

Is the proof of the new unit `new:rectangular-product` (operation above) a complete and correct proof of its statement?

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


### O-ref:prismProduct@a6d6688547bafdaf3

The kept passage below (block a6d6688547bafdaf3 of `new:aspect`) refers to `prismProduct`. That label was defined by text this entry removes and is now defined by the new block a9dbb028c78b2a708 of `new:rectangular-product`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismProduct`:

[REMOVED a44fcf9ad88c946b5]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$, and fix $\eps>0$. Take $\eta>0$ sufficiently small. Let a nonempty essentially distinct family of convex bodies of comparable John widths $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer convex Frostman error $F_{\rm out}$. Give each body a nonempty group of essentially distinct whole fine $\delta$-tubes, with local convex Frostman error at most $F_{\rm in}$. The groups are balanced to within $\delta^{-\eta}$ and have total shade incidence at least $\delta^\eta$ times their total volume. The same fine label may occur in different bodies. Suppose each group partitions into whole fine families hosted by contained round tubes of a common radius $\rho\lesssim a$. The host populations per body and fine loads per host are balanced to within $\delta^{-\eta}$ and the host groups have relative convex Frostman error at most $\delta^{-\eta}$. Then the fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm out}F_{\rm in})$. For $F_{\rm out},F_{\rm in}\le\delta^{-\eta}$ use each fine tube as its own host and spend half the allowed loss.

New text of `prismProduct`:

[NEW a9dbb028c78b2a708]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty essentially distinct rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a group of essentially distinct fine $\delta$-tubes of local relative error at most $F_{\rm in}$. The groups have aggregate shade density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. A fine label may occur in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host.

Kept passage:

[a6d6688547bafdaf3]
In the full-cover case every fine label occurs, so the pair count and entering density give the mean density floor. For either choice of groups, Lemma \ref{prismProduct} with $A(0)$ from Theorem \ref{zeroRate} gives $\gtrsim_\eps\delta^\eps$. Phase packing and $(\delta b/a)^\omega\lesssim1$ give (B).


### O-ref:prismProduct@adb5863e4b86d9453

The kept passage below (block adb5863e4b86d9453 of `new:profile`) refers to `prismProduct`. That label was defined by text this entry removes and is now defined by the new block a9dbb028c78b2a708 of `new:rectangular-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismProduct`: printed under the first obligation for this label.)

Kept passage:

[adb5863e4b86d9453]
Put $\lambda_0=\delta^\eta$, and choose $\eps_0>0$ below the fixed power gains used below. Choose the mesh of Lemma \ref{phaseMesh}. Its resolution may be chosen after the gain and the relative tolerances. Rebalance a half-incidence subshading by dyadic branching loads. At $R=\delta^\nu$ keep a separated grid color by fine incidence. For each occupied cell $B$ and fine tube carrying shade there, associate a radius-$O(\delta)$ tubelet of length comparable to $R$, about the fine axis centered near the cell center. It contains the part of the original shade in the cell; one may extend the short axis beyond an original endpoint. Group the tubelets in relative phase cells at mesh $\delta/R$ in $B$ coordinates. A centered padded representative of common radius $C\delta$ and common length $CR$ contains the assigned short pieces. Keep common dyadic group size and mean shade density by original incidence. Discard mean densities below $\lambda_0^2$, losing $O(\lambda_0^2N\delta^2)$ since each fine tube meets $O(1/R)$ cells. Select the largest shade in each group. The representative density is at least its group mean, and group masses are comparable, so retaining a subpower count of representatives retains a subpower share of original incidence. The representative family can be taken essentially distinct by a constant phase color. Retained original incidences are assigned to the same parent as their representative. Apply Proposition \ref{assignedFactoring} inside each dilated cell to these tubelet models, retaining whole assigned groups. Select one dyadic class of factor sides by assigned incidence, then enlarge to common sides $a,b,L$, with $L\sim R$ and $\delta\lesssim a\le b\lesssim R$. The volume ratios and containment preserve both tests. Keep common representative populations and loads, and a half-overlap conflict color by incidence using Lemma \ref{ellipsoidLem} and the upper test in fixed John dilates. Apply Lemma \ref{prismProduct} in the cell using the representative tubelets as their own hosts, after the common length normalization. The inner and host errors are subpower before shading and $\lessapprox_\delta\lambda_0^{-O(1)}$ afterward. The upper convex test of the factors bounds the inverse outer error below by a subpower multiple of their normalized total volume. Undoing the cell chart gives $|U\cap B|\gtrapprox_\delta\delta^{\eps_0}(\delta b/(Ra))^s\sum_{V\text{ in the cell}}|V|$. Choose $\eta$ below the tolerance for loss $\eps_0$. Sum the cell estimates. The factors $\mathcal V$ retain a subpower share of the original tube--cell incidence. Each tube has only $O(R\delta^2)$ shade in a cell; hence there are $\gtrapprox_\delta\lambda_0 N/R$ pairs.


### O-ref:roundProduct@a840377702ee6e74c

The kept passage below (block a840377702ee6e74c of `new:signed`) refers to `roundProduct`. That label was defined by text this entry removes and is now defined by the new block a917eee9e920d20b5 of `new:round-lift`. Does the passage still hold, read with the new text in place of the old?

Old text of `roundProduct`:

[REMOVED a91ce64e048ba5745]
\label{inducedShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.

New text of `roundProduct`:

[NEW a917eee9e920d20b5]
\label{roundProduct}
In a partitioning tree of at most three nested round covers of unit length, with root of radius one, give each fine tube a shade of density at least $\lambda$. At level $i$, suppose any shading of the children of a parent, of aggregate density at least $c\lambda$, has union of volume at least $b_i$ times the parent volume. For a sufficiently small absolute $c>0$ the original fine shaded union has volume $\gtrsim\lambda^2\prod_i b_i$.

Kept passage:

[a840377702ee6e74c]
Use Lemma \ref{phaseMesh} for the mesh and Lemma \ref{roundProduct} for the volume product. If a normalized shortest side is $\ge\delta^L$, a single average shade costs at most a factor $\delta^{2L}$ times its density, since $b^s/F\lesssim1$. In the other charts take the entering errors below $L$ times the corresponding relative tolerances, with $L$ smaller than the power gains.


### O-ref:prismProduct@af18a81fdf61352cd

The kept passage below (block af18a81fdf61352cd of `new:signed`) refers to `prismProduct`. That label was defined by text this entry removes and is now defined by the new block a9dbb028c78b2a708 of `new:rectangular-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismProduct`: printed under the first obligation for this label.)

Kept passage:

[af18a81fdf61352cd]
Use Proposition \ref{tubeTricotProp} for high $D$ and the upper case of Lemma \ref{convexGaps} for low $D$. Their every-scale options give the gain by Theorem \ref{WZThm52} or Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}, respectively. In (C), the balanced assigned boxes allow Lemma \ref{prismProduct} at loss below $s\eta_{j+1}/32$, taking $\eta_j$ below its relative tolerances. This gives a middle volume gain for the marked-cell product with its other two round bounds.


### O-ref:prismProduct@a22a8aba4c86b44e0

The kept passage below (block a22a8aba4c86b44e0 of `new:signed`) refers to `prismProduct`. That label was defined by text this entry removes and is now defined by the new block a9dbb028c78b2a708 of `new:rectangular-product`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismProduct`: printed under the first obligation for this label.)

Kept passage:

[a22a8aba4c86b44e0]
Write $r=r_2$. The stopping rule gives the robust high upper test on the interior mesh. Choose a mesh scale $\rho$ within a factor $\delta^{-O(1/M)}$ of $r^{1-2e'}$, where $e'\ll \xi_0$ is the interior margin. After the shade floor, select a dyadic $\rho$-host load by fine count and use Proposition \ref{assignedFactoring} on the physical $\rho\theta$ hosts with its localized rectangular option. For normalized factors $V$ of John widths comparable to $a,b,1$, assigned loads give $a^2\lesssim\sum_V|V|\lessapprox_r D_2(\rho/r)^2$. Hence $a\lesssim r^{\xi_0/10}$ for small $e'$ and mesh error. If $b\geq r^{2e'}$, this gives a fixed eccentricity power. Otherwise choose the next larger mesh scale $b'$ bigger than a fixed multiple of $b$. It remains in the admissible interior since $b\gtrsim\rho$ and the mesh is sufficiently fine. Keep whole assigned $\tau$ subtrees. With entering density $\delta^w$, the floor and subpower selections retain above $\delta^u$ of the original leaves for $w\ll u$. Each $b'$ parent contains its attached rectangular factors after a fixed dilation: all fine axes in a factor have endpoint phases within $O(b)$, while distinct $b'$ parents have separated phases. Charge one factor per nonempty parent, with $O(1)$ charges per factor. The upper convex test on these factors bounds the $b'$ parent Katz--Tao constant by $\lessapprox_r b'^2/(ab)$. The robust high test at $b^\prime$ is at least $\delta^{-\eta_{j+1}/4}$, hence $b/a\ge\delta^{-\eta_{j+1}/8}$ by taking the mesh error sufficiently small. Use the round charts above at $\rho,r$. Pad to common enclosing boxes and color half-overlap using the factor upper test in fixed John dilates. Choose colors by fine count. Prune hosts below half the aggregate fine-retention fraction and balance fine loads. Then prune factors below half the aggregate host-retention fraction and balance host loads. Summing old loads bounds each pruning loss by half; balanced fine loads transfer host retention to fine retention. For $J$ factors and retained fine population $N_{\rm fine}$ of absolute error $M_{\rm fine}$ in the chart, the outer error is $\lessapprox_r(Jab)^{-1}$ and balance bounds the inner error by $\lessapprox_r M_{\rm fine}abJ/(N_{\rm fine}r^2)$. Lemma \ref{prismProduct} thus costs their product $\lessapprox_r M_{\rm fine}/(N_{\rm fine}r^2)$. The middle scale product $rb/a$ gives the gap gain. Choose each $\eta_j$ below the next gain and the relative prism input tolerances. Multiplying gives both gains at one $\xi<\xi_0$.


### O-ref:roundProduct@ae5a36e7ec805a00a

The kept passage below (block ae5a36e7ec805a00a of `new:signed`) refers to `roundProduct`. That label was defined by text this entry removes and is now defined by the new block a917eee9e920d20b5 of `new:round-lift`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `roundProduct`: printed under the first obligation for this label.)

Kept passage:

[ae5a36e7ec805a00a]
Put $\nu=s/(20(1+s))$. Choose $e$ below half the all-scale tolerance of Theorem \ref{WZThm52} at loss $s/2$ and $0<e'<\min(e,\nu/2)$. Run the Frostman case of Lemma \ref{convexGaps} with initial density and global error sufficiently small. The short-gap alternative is Theorem \ref{WZThm52}. In a long gap put $d=\tau/\theta$ and use the round charts above, balancing whole $\tau$ subtrees. With shade exponent $w\ll u$, balance retains more than $\delta^u$ of original whole subtrees in each kept parent, so robustness applies in the inherited mesh. On the corresponding physical mesh the global test $F\lessapprox_\delta\delta^{-O(J_0\eta_j)}$ and comparable descendant loads bound each local relative error by $\lessapprox_\delta F N_v v^2$. The robust failure gives $N_v v^2\gtrapprox_\delta\delta^{-\eta_{j+1}/8}\ge d^{-\eta_{j+1}/8}$ if $\eta_j\ll\eta_{j+1}$. Apply Proposition \ref{profile} at exponent $\eta_{j+1}/16$ using $A(s)$ and the large-error gain, then Lemma \ref{roundProduct} across the other gaps. Use the near-unit cutoff above with $L$ below the gain. Their arbitrary-error bounds multiply the scale powers to $\delta^s$ and cost only small relative error powers. Choose $\eta_j$ backwards: apply the profile calculation at exponent $\eta_{j+1}/16$, writing its gain as $d^{-h_j}\ge\delta^{-e h_j}$. Take $\eta_j$ small compared to $e h_j/J_0$ and to $e$ times the input tolerance in that calculation. Take $1/M\ll\min_j(\eta_{j+1},e h_j)$, so the gain survives multiplication. This proves $A(s-g)$ for some $g>0$, choosing $g<s/2$. The admissible rates in $[0,2]$ include $2$ by one average shade and contain their infimum by spending half the arbitrary loss on a rate within that distance of it. Its infimum is therefore zero. The arbitrary-error bound of Lemma \ref{prismBound} and the uniform shape bound of Lemma \ref{copyGain} give $\cE(\sigma,0)$, hence $\cD(\sigma,0)$. The fixed implication $\cE\Rightarrow\TcE$ in Section \ref{tubesVsPrismsSubSec} gives the weak assertion.


## Text the new blocks refer to

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-overlap` (Lemma N1.1), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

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

`isolatePrismsBroad` is defined in block b0191 of `isolatePrismsBroad` (Lemma 5.15), statement:

[b0191]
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

`prismBound` is defined in block a1f7ee0b85b131028 of `new:prism-bound` (Lemma N2.5), statement:

[a1f7ee0b85b131028]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on nonempty $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, a nonempty $\delta^\eta$-dense tube family with arbitrary convex Frostman error $F$ has volume $\gtrsim_\eps\delta^{s+\eps}/F$ for sufficiently small $\eta$. Also a nonempty $a^\eta$-dense essentially distinct family of affine images of round tubes or boxes of John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.
