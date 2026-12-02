# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Signed zero rate, tighter wording
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 839acc5991952acb50bbea12abd8d70194de14d2b7db3197c3eaa7ca6c98e324 (depth 2), 4124 lines, 77 pages
- resulting state: 596ce6f88c6e0f7742f5d7becc24496a9d81a237b876528df72c11872a08b0cd (depth 3), 1936 lines, 36 pages
- cut: 2188 lines (an entry must cut at least 54, one page)
- obligations: 46

## Operations

### Operation 1: add `new:signed` (Theorem N3.1)

Submitter's reason (a hint, never evidence): Prove zero rate.

New theorem, label `signed`, printed as Theorem N3.1.

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

[NEW a000560b95c95f293]
Under $A(s)$, $0<s\le2$, fix small $c,e>0$, $e'\ll\min(c,e)$ and a sequence with subpower entering Frostman error. Along a subsequence take the three gaps of Lemma \ref{convexGaps}, with middle obstruction $w$, ratio $d=\tau/\theta$, load $n$ and $D=nd^2$; the high case is $D>d^{-c+o(1)}$. For boxes of widths $a,b,1$, a box's phase cluster meets boundedly many ancestors at a mesh radius $x\gtrsim b$, and its largest owned group of whole subtrees keeps a subpower leaf share by balance. A shared axis puts the box in the padded $x$ parent, so summing owned tests on intersections transfers relative fine tests at cost $\lessapprox_\delta x^2/(ab)$. If the boxes have subpower absolute error, a convex test containing $k$ occupied $x$ parents contains in its fixed padding $k$ distinct boxes of volume $ab$, so the parents have absolute error $\lessapprox_\delta x^2/(ab)$ too. So if $b$ rounds up to an interior $x\lessapprox_\delta b$ and $b/a<\delta^{-w/4}$, these subtrees keep their share with both errors $\lessapprox_\delta b/a<\delta^{-w}$, contrary to robustness; hence $b/a\ge\delta^{-w/4}$ for either test. In the high case take the largest interior radius $x_0\le d^{e'}$, keep an individual shade floor, balance loads; the retained share and $O(x_0^{-4})$ phase groups give local absolute error $m\gtrapprox_\delta Dx_0^2$. Apply Proposition \ref{assignedFactoring}, selecting common widths by population. Each box owns $\gtrapprox_\delta mab/d^2$ labels but admits $O((b/d)^4)$ phases, so $a\gtrsim d$ gives $b\gtrapprox_\delta dm^{1/3}>d^{1-e'}$. Summing owned tests within the $x_0$ groups gives relative error $\lessapprox_\delta x_0^2/(ab)$, so robustness gives $ab\lessapprox_\delta\delta^wx_0^2$. If $b/a<\delta^{-w/4}$ then $b^2\lessapprox_\delta\delta^{3w/4}x_0^2$ and the next larger mesh radius is interior. For a balanced assignment of $N$ fine labels to $J$ boxes with entering relative error $F$, counting owned labels gives outer relative error $\lessapprox_\delta F$, and local inverse tests give $F_{\rm in}\lessapprox_\delta FJab$; so $F_{\rm in}F_{\rm out}\lessapprox_\delta F$ if the inner relative or outer absolute error is subpower. For the volume comparison, with fine scale $d$, discard boxes of low mean density by balanced incidence. In each retained box Lemma \ref{prismBound} on the normalized fine tubes of widths $d/b,d/a$ gives volume fraction $L=\delta^{o(1)}(d/a)^s/F_{\rm in}$ for any half-incidence subshading, so the $a$-cells of fine union density $\ge L/2$ keep half the incidence. Hosts are the balanced hosts of radius $\lesssim a$ in the low sign, else the fine labels. Mark each host's occupied height intervals of length $\sim$ its radius; its fine load bounds incidence per unit height by $O(d^2)$ per label, so the mean marked length is subpower. Add a radius-$Ca$ ball to each host and shade the horizontal disks on its marks. The normalized ball and the host axis projected off the short box axis give two unit widths, volume $\sim a^2/(ab)$ fixes the third, and tests count the original hosts. Lemma \ref{prismBound} gives an induced subpower shade in each padded box, on which the $O(a)$ ball average of the fine union is $\gtrsim L$ by a marked-cell witness. Integrating, Lemma \ref{prismBound} on the induced boxes with inherited outer tests gives volume $\gtrsim\delta^{o(1)}(db/a)^s/(F_{\rm in}F_{\rm out})$, uniformly by diagonalization.

[NEW ae2c7e6679e03b520]
In the high case $b/a\ge\delta^{-w/4}$. Balancing owned loads, the comparison with identity hosts and subpower inner errors gives every shading above the density floor in each middle parent relative volume $\gtrsim\delta^{o(1)}d^s(b/a)^s\ge d^s\delta^{-sw/8}$, uniformly along the sequence. For a fine family let $N=\#\tubes$, $D=N\delta^2$, $M=\CKT(\tubes)$, $F=\CFC(\tubes)$ and $U=\bigcup_TY(T)$. A sequence $\delta\to0$ is critical for $A(s)$ if its density is subpower and $\log(1/(F|U|))/\log(1/\delta)\to s$. Packing bounds population exponents by $2+o(1)$. Lemma \ref{centeredModels} transfers the subpower-sequence form of $A(s)$ to separated cylinders. Conversely, with an individual density floor, a round critical sequence passes to centered cylinders whose normalized product rises only by subpowers and cannot fall by a fixed power by $A(s)$, so count and errors keep their exponents. The signed exponent is $\pm\log D/\log(1/\delta)$, with plus for subpower $F$ and minus for subpower $M$. For each sign let $\xi_*$ be the supremum of positive signed population exponents of critical families with that subpower entering error. If $\xi_*>0$, take a diagonal critical sequence realizing it, with $2e$ below the sticky tolerance at loss $s/2$, $c<\xi_*/4$ and $e'\ll\min(e,c)$, and apply Lemma \ref{convexGaps}, using the gaps above in the high case. Convert a relative short mesh by Lemma \ref{centeredModels} and use Theorem \ref{WZThm52}. An absolute short submesh satisfies the hypotheses of (F), proved next. At level $j$ draw $A_j=\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ independent horizontal shifts uniformly from a disk of radius $c_0r_{j-1}$, $c_0$ small and fixed, the same for all $O(\delta^{-4})$ sibling lists. A shifted cylinder lies in a positive convex test $Q$ only if its axis does, which by averaging over shift and height has probability $O(|Q|/(c_0r_{j-1})^2)$; so the shifted copies of a list in $Q$ have mean count $\lesssim|Q|/r_j^2$, while one shift adds at most the subpower list error times $|Q|/r_j^2$. Rounding John boxes on $\delta$-nets to polynomially many tests, Chernoff and the union bound keep all shifted absolute tests $\lessapprox_\delta1$. Selecting a large fixed phase separation in each list loses only subpowers, as the test of a phase cluster bounds conflicts, and the small disk and endpoint slack preserve sibling containment, so every list has $(r_{j-1}/r_j)^2$ labels up to subpowers. Each copied parent carries its original list under the preceding translation, parent separation keeps child lists distinct, and Lemma \ref{phaseProduct} composes the sibling tests, so balance gives subpower relative tests in each installed parent. Path shifts are sums of one shift per level, and Lemma \ref{centeredModels} converts to a nested round mesh of the translated fine tubes and shades; with the next larger installed radius at other scales it has every-scale Frostman error $\delta^{-2e+o(1)}$. This proves (F). Its union lies in at most $\delta^{-o(1)}/D$ contracted translates of $U$ given by multiplying shift counts, so Theorem \ref{WZThm52} divided by this count gives $|U|\gtrsim\delta^{s/2+o(1)}D$, contradicting criticality as $FD=\delta^{o(1)}$. Let $r_0=1,r_1=\theta,r_2=\tau,r_3=\delta$, $q_i=r_i/r_{i-1}$, $F_i$ the relative error of the normalized children of an $r_{i-1}$ parent and $D_i=n_iq_i^2$, so $D=\delta^{o(1)}\prod_iD_i$ and $F=\delta^{o(1)}\prod_i\sup F_i$, the high relative errors being subpower and the low ones $\delta^{o(1)}/D_i$. For subpower floors $\lambda_i$, decreasing from fine to coarse, let $I_i$ be the infimum of $F_i|U_i|$ over these parents and all shadings of their normalized children of mean density at least $\lambda_i$. Let $S_3$ be the union of the $\delta$-cells where a tube's shade has fraction $\ge\lambda_3$, so $\fint_{B(y,C\delta)}1_U\ge\alpha_3\gtrsim\lambda_3$ on $S_3$. Given $S_i$, mark the height cells of length $\sim r_{i-1}$ of each parent where the normalized union of its child shadings $S_i\cap T$ has fraction $\ge c_0I_i/\sup F_i$, and let $S_{i-1}$ be their union. On unmarked cells these shadings have mean density below $\lambda_i$ by definition of $I_i$, so the marks keep half the incidence; as a child carries $O(r_{i-1})$ of its volume per cell, $S_{i-1}$ has subpower mean density on the parents. If $\fint_{B(y,Cr_i)}1_U\ge\alpha_i$ on $S_i$, Fubini gives $\alpha_i|S_i\cap B(x,Cr_{i-1})|\le\int_{B(x,2Cr_{i-1})}1_U$, so $\alpha_{i-1}\gtrsim\alpha_ic_0I_i/\sup F_i$ on $S_{i-1}$. At the unit scale $F|U|\gtrsim\delta^{o(1)}\prod_iI_i$. $I_i\ge\delta^{o(1)}q_i^s$ by $A(s)$ for positive logarithmic lengths, and by one shade otherwise. As $\prod_iq_i=\delta$, criticality forces matching upper bounds termwise, so along a subsequence with convergent lengths and weighted populations each positive-length gap has critical near-minimizers. The entering exponent is the length-weighted average of the local ones. Positive-length terms are $\le\xi_*$ by criticality, vanishing lengths contribute $o(1)$ by packing, and the middle length is $\ge e$, so that gap realizes $\xi_*$. In the high sign $D=d^{-\xi_*+o(1)}$, and the high case gain contradicts the middle infimum. In the low sign $D\le d^{\xi_*/2+o(1)}$. Take the mesh radius $\rho$ just above $d^{1-2e'}$ up to subpowers, keep an individual density floor, balance loads, and apply Proposition \ref{assignedFactoring} to the occupied parents. The boxes of common widths have subpower absolute error and total volume $\lessapprox_\delta D(\rho/d)^2$. If $b/a<\delta^{-w/4}$, then $\rho\lesssim b$ and $b^2\lessapprox_\delta\delta^{-w/4}d^{\xi_*/2-4e'}\ll d^{2e'}$, shrinking $w\ll e\xi_*$ and $e'\ll\xi_*$. So $b/a\ge\delta^{-w/4}$ by the attachment criterion. Rebalance host counts per padded box, keeping fine loads balanced. All descendant labels lie in their host's padded box, whose host occupancy has subpower relative error by ownership. The two comparisons above gain $(b/a)^s$ over $d^s/F$ with subpower loss in fine count and density, the same contradiction. A critical sequence with $F\ge\delta^{-p}$ on a subsequence, $p>0$, is thinned to subpower absolute error by drawing $\lceil N/M\rceil$ labels without replacement. With probability $\ge\lambda/2$ the sampled mean shade density is at least half the original mean $\lambda$. With tests rounded as for the shifts, each has expected sample count $\le2|Q|/|T|$, and hypergeometric Chernoff bounds give absolute error $O(\log(2/\delta))$ off probability below $\lambda/2$. So $D'\sim1/F$, $F'|U'|\le\delta^{-o(1)}F|U|$, so the sample is critical by $A(s)$, contrary to the low sign. So $F$ is subpower on critical sequences, and so is $M$, as $D\sim M/F$ has no positive exponent by the high sign. Let $s$ be the least admissible rate, finite by $A(2)$ from one average shade and admissible by the arbitrary loss. If $s>0$, diagonal failures at rates tending up to $s$ give a critical sequence with subpower errors. Apply the relative gap lemma to its cylinder models with $e$ below the sticky tolerance at loss $s/2$ and $e'<\nu/2$, $\nu=s/(20(1+s))$. The sticky theorem excludes the converted short mesh, and the infimum comparison gives a critical middle chart; relabel its fine radius $\delta$, its positive logarithmic length keeping losses subpower. In an inherited $v$ parent, the inverse chart test bounds the relative error of the fine children by $Fv^2N/N_{\rm local}$, with $N_{\rm local}=\delta^{o(1)}N/N_v$ by balance. So robustness forces $D_v=N_vv^2$ above a fixed negative power of $\delta$ on $[\delta^{1-\nu/2},\delta^{\nu/2}]$. Divide each height strip of length $R=\delta^\nu$ into $R$-cubes. A cylinder meets boundedly many cubes in a strip; keep its largest shade portion there, carried by the cylinder over the whole interval. The volume per pair is $O(R\delta^2)$, so deleting a smaller subpower density floor retains $\delta^{o(1)}N/R$ pairs. Factor the indexed cell models by Proposition \ref{assignedFactoring}, with common physical widths $a,b$ selected by retained pair weight, and compare volumes with identity hosts for the boxes $V$. Each cell has subpower inner relative errors and inverse outer error $\gtrapprox_\delta$ its total normalized box volume. The carried unions in distinct cubes have disjoint original parts, so with $q=b/R$, $|U|\ge\delta^{o(1)}(\delta q/a)^s\sum_V|V|$, and criticality gives $\sum_V|V|\le\delta^{o(1)}(a/q)^s$. Round $a,q$ up on the mesh at subpower loss. As $a\lesssim R$ and $q\gtrsim\delta/R$, missing the interior for both gives $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$. Then each box's assigned original unit tubes fit a test of volume $O(|V|R^{-3})$, prolonging its contained pieces from the cell, and the global relative test counting their pairs gives $\sum_V|V|\gtrsim\delta^{o(1)}R^2$, contradicting the upper bound as $s(1-\nu)>2\nu$. Otherwise mark the whole height interval on an $a$ parent whenever a descendant's piece survives there, assigning the mark to one owning box, whose $O(a)$ padding contains it since the box contains the descendant model throughout the interval. Comparing endpoint slices, each box meets boundedly many $q$ parents through owned descendants, so the physical coarse unions summed over $q$ parents have volume $\lesssim\delta^{o(1)}\sum_V|V|$, allowing the rounding loss. By balance the surviving pairs give $\delta^{o(1)}N_a/R$ marks on disjoint intervals per parent, so the aggregate density and the share of $q$ parents above half its mean are subpower. Shearing each $q$ parent to its literal $Q_{a/q}$ labels, including empty shades, some retained $q$ parent has normalized union $|U_P|\le\delta^{o(1)}(a/q)^s/D_q$. A normalized convex test of volume $z$ counting $k$ models counts all their fine descendants in its inverse physical test of volume $O(q^2z)$, so $k\le\delta^{o(1)}N_aq^2z$ by the global test and $F_P\le\delta^{o(1)}D_q$. As $a/q\lesssim R=\delta^\nu$, the new density is subpower at its fine scale, so $A(s)$ gives $F_P\ge\delta^{o(1)}D_q$ and a critical local sequence with absolute error $\delta^{o(1)}F_PD_a/D_q=\delta^{o(1)}D_a$. One of $a,q$ is interior, contradicting subpower errors on critical sequences. So $s=0$. In a John test of widths $a,b,1$ near $m=\CKT(\tubes)$, endpoint packing gives $m\lesssim ab/\delta^2$ and its thin slab $mb\lesssim\FS(\tubes)N\delta^2$, so $m^{3/2}\lesssim\FS(\tubes)N\delta$. Apply $A(0)$ of Lemma \ref{prismBound} for \eqref{defnCEEstimate}. The fixed implications give $\cD$ and $\TcE$, and rate monotonicity the equivalence. Under the entering density and tests, $\cD(\sigma,0)$ at loss $\omega/2$ gives \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.


### Operation 2: add `new:owned-factors-with-extremes` (Proposition N3.2)

Submitter's reason (a hint, never evidence): Include the extreme covers.

New proposition, label `assignedFactoring`, printed as Proposition N3.2.

[NEW a3a122ad9cee7263c]
\label{assignedFactoring}
For a nonempty indexed family of $N$ round tubes or the bounded-phase $Q_\delta$ models of Lemma \ref{centeredModels}, of common volume $v$ in a fixed ball, put $K=C(1+\log(N/\delta))^3$, $C$ dimensional. A refinement $\tubes'$ of $\ge N/K$ labels has a cover in a fixed ball by congruent rectangles $\mathcal W$ of long width $\sim1$, each label assigned to one containing it. Owned loads are $K$-balanced and $\ge K^{-1}\CKT(\tubes')|W|/v$. The cover has absolute, and the owned and full containment groups relative, convex error $\le K$, the latter in their factor charts. Full loads are $K$-balanced; each retained label lies in boundedly many boxes. \label{factoringConvexSetsProp}For round tubes one may keep all labels, with the ambient ball as cover if $\CFC=1$, singletons if $\CKT=1$.

[NEW a69ba83d26fdab59b]
Successively peel hulls maximizing remaining tube volume per hull volume. As each has length $\sim1$, pigeonhole dyadically the two short John widths and the decreasing maximizing density, which lies in $[1,N]$; the selected class owns $\gtrsim N/(1+\log(N/\delta))^3$ labels, and at its first removal the remaining labels have absolute error at most $m$, twice the bottom of the class. Enclose the hulls in equal John rectangles of volume $w$, fixed dilates of the hulls, merging coincident ones. Each owns $\gtrsim mw/v$ labels, while the entering absolute test bounds its full count by $mw/v$, so incidences are comparable to the selected population. Discard labels in over $C'$ boxes, $C'$ large, losing a quarter at most by Markov, and prune the ownership graph by Lemma \ref{graphRefinementLemma}, keeping half its edges and owned loads $\gtrsim mw/v$. Full loads lie between owned loads and $mw/v$. A test on the boxes counts disjoint owned labels, giving the absolute bound; local tests over owned or full loads give the relative ones. If $\CFC=1$ then $\CKT=Nv$ and the ball owns $N\sim\CKT|B(0,1)|/v$ labels; if $\CKT=1$ each singleton owns one label.


### Operation 3: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): The label moves to the signed theorem, whose (F) is the multi-scale factorization; b0637 stays accurate navigation.

Removed: the statement below and its 17 proof blocks (100 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 4: remove `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Its label moves to the signed theorem.

Removed: the statement below and its 3 proof blocks (23 lines).

[REMOVED b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}


### Operation 5: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Direct zero-rate conclusion.

Removed by this operation (1 blocks):

[REMOVED b0702]
\begin{proof}[Proof of Proposition \ref{improvingProp}]
Fix $\omega,\sigma>0$ and suppose that $\cE(\sigma,\omega)$ is true. Let $\eta_1$ be the output of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with $\omega/2$ in place of $\eps$. Let $\alpha_2,\eta_2,c_2$ be the output of Lemma \ref{bigVolumeOrKatzTaoAllScales} with $\eta_1$ in place of $\eps$. Then for every pair $(\tubes,Y)_\delta$ that is $\delta^{\eta_2}$ dense and satisfies $\CKT(\tubes)\leq\delta^{-\eta_2}$, $\FS(\tubes)\leq\delta^{-\eta_2}$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega - \min(\alpha_2,\omega/2)}(\#\tubes)|T|\Big((\#\tubes)|T|\Big)^{-\sigma}.
\end{equation}
In particular, we have that $\cD(\sigma,\omega-g(\sigma,\omega))$ is true, where $g(\sigma,\omega) = \min(\alpha_2,\omega/2)$.
\end{proof}


### Operation 6: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

Submitter's reason (a hint, never evidence): The label moves to the signed theorem, the same dichotomy without assuming E(sigma,omega); its (B) is called (C) there.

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


### Operation 7: add `new:single-scale-translations` (Lemma N3.3)

Submitter's reason (a hint, never evidence): Restates the translation lemma, printing it for the O-ref at b0637.

New lemma, label `singleScaleTranslations`, printed as Lemma N3.3.

[NEW a868f84a5a1e794fb]
\label{singleScaleTranslations}
Let $\eps>0$, $0<\delta\le\rho\le1$, and let $\tubes_1,\dots,\tubes_K$, $K\le\delta^{-10}$, be lists of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. Some $\lceil\rho^2/(M\delta^2)\rceil$ translations $A\in\mathfrak A_\rho$ map each $\tubes_j$ to a multiset $\bigsqcup_AA(\tubes_j)$ with $\CKT\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j)$.

[NEW a92dc64a4cb6b655b]
Lemma \ref{findingGoodRotationManyFamilies} gives $\lceil\rho^2/(M\delta^2)\rceil$ translations of length $\le\rho/4$ satisfying \eqref{favorableCKTBd}; these move every point by at most $\rho$, so lie in $\mathfrak A_\rho$.


### Operation 8: patch `new:prism-bound` (Lemma N2.2)

Submitter's reason (a hint, never evidence): Wording only ("Thus" becomes "So").

Removed by this operation (1 blocks):

[REMOVED a01b3f560acc1d79a]
At each unflagged anchor, the incident thin affine planes admit signed equations $n\cdot x=h$ whose unit normals and offsets range over $O(\theta)$, since the chart is bounded and each plane passes within $O(a_j)$ of the anchor. Finitely many sign conventions and shifted grids for $(n,h)$ place the whole list in one bin. Keep one grid and convention by incidence. Each retained point belongs to just one bin. For a representative $(n_0,h_0)$, expand $n_0\cdot x-h_0$ by $\theta^{-1}$. The bodies stay bounded because their signed forms are close. On their tangent planes this map is bi-Lipschitz with fixed bounds by $|n_0\cdot v|\lesssim\theta|v|$. The expanded thin width is $O(a_j/\theta)\lesssim b$, so the two longer widths remain comparable to $b,1$. Its determinant gives thin width comparable to $a_{j+1}$. Since $a\gtrsim\Delta$, the aspect threshold forces a stop within $O(1/t)$ steps. The finite choices lose fixed incidence factors, while the density cutoffs lose $O_t(\Delta^t)$ of the initial label volume in physical units. Thus a subpower share survives.


### Operation 9: remove `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 3 proof blocks (26 lines).

[REMOVED b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}


### Operation 10: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 27 proof blocks (163 lines).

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


### Operation 11: remove `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 6 proof blocks (56 lines).

[REMOVED b0332]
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


### Operation 12: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Subsumed.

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


### Operation 13: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 22 proof blocks (159 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 14: remove `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 2 proof blocks (12 lines).

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}


### Operation 15: remove `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 16 proof blocks (98 lines).

[REMOVED b0368]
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


### Operation 16: remove `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 30 proof blocks (210 lines).

[REMOVED b0259]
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


### Operation 17: remove `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 93 proof blocks (669 lines).

[REMOVED b0502]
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


### Operation 18: remove `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 63 proof blocks (420 lines).

[REMOVED b0437]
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


### Operation 19: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 3 proof blocks (29 lines).

[REMOVED b0698]
\begin{lem}\label{bigVolumeOrKatzTaoAllScales}
Let $\sigma\in(0,2/3]$ and $\omega,\eps>0$. Suppose that $\cE(\sigma,\omega)$ is true. Then there exists $\eta,\alpha,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\[
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
		\]


	\item[(B)] There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that satisfies the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eps}$ (recall Definition \ref{KatzTaoConvexWolffAtEveryScaleDefn}).
\end{itemize}
\end{lem}


### Operation 20: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 14 proof blocks (115 lines).

[REMOVED b0683]
\begin{lem}\label{bigVolumeOrFineDivisions}
Let $\sigma\in(0,2/3]$; $\omega,\eps>0$ and $N\geq 1$. Suppose that $\cE(\sigma,\omega)$ is true. Then there exists $\eta,\alpha,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\[
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
		\]


	\item[(B)] There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a number $J\leq 2^N$; scales $\delta=\rho_J<\rho_{J-1}<\ldots<\rho_0 = 1$; and sets $\tubes_{\rho_j},\ j=0,\ldots,J$, so that the following holds
	\begin{itemize}
		\item[(i)] $\rho_{i+1}/\rho_i\geq \delta^{(1-\omega/100)^N}$ for each $i = 0,\ldots,J-1$.
		\item[(ii)] $\tubes' = \tubes_{\rho_J},$ and $\tubes_{\rho_0}$ consists of a single 1 tube.
		\item[(iii)] For each $i=1,\ldots,J-1$ and each $T_{\rho_{i-1}}\in\tubes_{\rho_{i-1}}$, we have that $\tubes_{\rho_i}^{T_{\rho_{i-1}}}$ factors $\tubes_{\rho_{i+1}}^{T_{\rho_{i-1}}}$ from above and below with regard to the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error $\delta^{-\eps}$.
	\end{itemize}
\end{itemize}
\end{lem}


### Operation 21: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 19 proof blocks (157 lines).

[REMOVED b0076]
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


### Operation 22: remove `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 2 proof blocks (18 lines).

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}


### Operation 23: remove `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 2 proof blocks (39 lines).

[REMOVED b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}


### Operation 24: remove `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Subsumed.

Removed: the statement below and its 1 proof blocks (10 lines).

[REMOVED b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW ad9702ec45103cacd]
Theorem \ref{zeroRate} gives $\cD(\sigma,0)$ for $\sigma\le2/3$, so $g=\min(1,\omega/2)$ works by monotonicity in the rate; for $\sigma-g/4<0$ use the convention of Theorem \ref{zeroRate}.


### `new:prism-bound` (Lemma N2.2) after this entry, in full

[a24d650cb4cc62806]
\label{prismBound}
Let $U$ be the shaded union and $F$ the relative convex error. For $s\ge0$ let $A(s)$ mean that each $\eps>0$ admits $\eta,\kappa>0$ giving $|U|\ge\kappa\delta^{s+\eps}/F$ on all $\delta^\eta$-dense round tube shadings. Under $A(s)$, along sequences $\Delta\to0$, an indexed family of bounded-ball convex bodies of John dimensions $a,b,1$, $\Delta\lesssim a\le b\lesssim1$, with polynomially many labels and mean shade density $\Delta^{o(1)}$ has $F|U|\gtrsim\Delta^{o(1)}b^s$.

[a22c30d5e6e62ce36]
Fix the desired loss $\eps$ and put $\theta=\Delta^t$ with small $t$. Pad at step $j$ to congruent $a_j\times b_j\times c_j$ prisms with $a_j\sim a\theta^{-j}$, $b_j\sim b$, and $c_j\sim1$. Discard density below $\Delta^t$ and regularize by Lemma \ref{everySetHasARegularShadingLem}. Stop if half the incidence has angular diameter, including the reference, plus $a_j/b_j$ at least $\theta/100$. On those points retain reference shades of density at least $\Delta^{2t}$. Lemma \ref{OnePrismWithTangentPlanes} at angle $\max(a_j/b_j,\theta/100)$ fills a fraction $\gtrapprox_\Delta\Delta^{9t}$ of their $b_j$-neighborhoods.

[NEW a7c70d76e044c6da0]
At each unflagged anchor, the incident thin affine planes admit signed equations $n\cdot x=h$ whose unit normals and offsets range over $O(\theta)$, since the chart is bounded and each plane passes within $O(a_j)$ of the anchor. Finitely many sign conventions and shifted grids for $(n,h)$ place the whole list in one bin. Keep one grid and convention by incidence. Each retained point belongs to just one bin. For a representative $(n_0,h_0)$, expand $n_0\cdot x-h_0$ by $\theta^{-1}$. The bodies stay bounded because their signed forms are close. On their tangent planes this map is bi-Lipschitz with fixed bounds by $|n_0\cdot v|\lesssim\theta|v|$. The expanded thin width is $O(a_j/\theta)\lesssim b$, so the two longer widths remain comparable to $b,1$. Its determinant gives thin width comparable to $a_{j+1}$. Since $a\gtrsim\Delta$, the aspect threshold forces a stop within $O(1/t)$ steps. The finite choices lose fixed incidence factors, while the density cutoffs lose $O_t(\Delta^t)$ of the initial label volume in physical units. So a subpower share survives.

[a37f7cc3a9e9463b3]
In a terminal chart of determinant $J$, contract and assign padded unit $b$-models of the reference neighborhoods to an essentially distinct maximal subfamily. Half-overlap gives angle $O(b)$ by the intersection bound $O(b^3/\sin\gamma)$ and hence containment in fixed dilates. Keep a dyadic load class representing $n$ original labels. Tests on the representatives count those originals after padding and pulling back, giving relative error $\lesssim_t FN/(Jn)$, where $N$ is the original label count. If $b\le\Delta^{\eps/10}$, choose $t$ below the $A(s)$ density tolerance at loss $\eps/4$ so the carried neighborhood shades qualify. Otherwise one representative shade suffices, by $b^2\ge\Delta^{\eps/5}$ and the relative error bounded below. Dividing by $J$ and summing the disjoint terminal contributions now gives $F|U|\gtrsim_\eps\Delta^\eps b^s$, for every $\eps>0$.


## Obligations

### O-proof:new:signed

Is the proof of the new unit `new:signed` (operation above) a complete and correct proof of its statement?

### O-proof:new:owned-factors-with-extremes

Is the proof of the new unit `new:owned-factors-with-extremes` (operation above) a complete and correct proof of its statement?

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:single-scale-translations

Is the proof of the new unit `new:single-scale-translations` (operation above) a complete and correct proof of its statement?

### O-patch:new:prism-bound

Is the proof of `new:prism-bound` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:equivDE@b0033

The kept passage below (block b0033 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `equivDE`:

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

New text of `equivDE`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0033]
Propositions \ref{equivDE} and \ref{improvingProp} lead to a self-improving property for $\cE(\sigma,\omega)$ (or equivalently, for $\cD(\sigma,\omega)$). Since the collections of tubes in the definitions of $\cE$ and $\cD$ are essentially distinct and are contained in the unit ball, we always have $\#\tubes\lesssim\delta^{-4}$, and thus we can ``trade'' an improvement in $\omega$ for an improvement in $\sigma$. In particular, Proposition \ref{improvingProp} tells us that $\cE(\sigma,\omega)\implies\cD(\sigma-g(\sigma,\omega)/4,\omega)$.


### O-ref:equivDE@b0034

The kept passage below (block b0034 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0034]
By applying Propositions \ref{equivDE} and \ref{improvingProp}, we can upgrade an initial estimate $\cD(\sigma,\omega)$ to the improved estimate $\cD(\sigma-g(\sigma,\omega)/4,\omega)$. We can then iterate this process. In order to begin the iteration, we must prove that $\cD(\sigma,\omega)$ is true for some $\omega>0$ and $0\leq\sigma\leq 2/3$. In \cite{Wol95}, Wolff proved that every Kakeya set in $\RR^n$ has Hausdorff dimension at least $\frac{n+2}{2}$. In Appendix \ref{WolffHairbrushSec}, we will use a similar argument to show that $\cD(1/2,0)$ is true:


### O-ref:WolffHairbrush@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `WolffHairbrush`:

[REMOVED b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

New text of `WolffHairbrush`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:equivDE@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:cDAndcEAreTrue@b0040

The kept passage below (block b0040 of `frame:1.3`) refers to `cDAndcEAreTrue`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `cDAndcEAreTrue`:

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

New text of `cDAndcEAreTrue`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows


### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a3a122ad9cee7263c of `new:owned-factors-with-extremes`. Does the passage still hold, read with the new text in place of the old?

Old text of `factoringConvexSetsProp`:

[REMOVED b0076]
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

New text of `factoringConvexSetsProp`:

[NEW a3a122ad9cee7263c]
\label{assignedFactoring}
For a nonempty indexed family of $N$ round tubes or the bounded-phase $Q_\delta$ models of Lemma \ref{centeredModels}, of common volume $v$ in a fixed ball, put $K=C(1+\log(N/\delta))^3$, $C$ dimensional. A refinement $\tubes'$ of $\ge N/K$ labels has a cover in a fixed ball by congruent rectangles $\mathcal W$ of long width $\sim1$, each label assigned to one containing it. Owned loads are $K$-balanced and $\ge K^{-1}\CKT(\tubes')|W|/v$. The cover has absolute, and the owned and full containment groups relative, convex error $\le K$, the latter in their factor charts. Full loads are $K$-balanced; each retained label lies in boundedly many boxes. \label{factoringConvexSetsProp}For round tubes one may keep all labels, with the ambient ball as cover if $\CFC=1$, singletons if $\CKT=1$.

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a3a122ad9cee7263c of `new:owned-factors-with-extremes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a3a122ad9cee7263c of `new:owned-factors-with-extremes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:factoringConvexSetsProp@b0138

The kept passage below (block b0138 of `aLLbProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a3a122ad9cee7263c of `new:owned-factors-with-extremes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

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


### O-ref:equivDE@b0254

The kept passage below (block b0254 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0254]
Our goal in this section is to prove Proposition \ref{equivDE}. To do so, we will need a result from \cite{WZ23}, which (informally) says that if a set of $\delta$-tubes satisfies the Frostman Convex Wolff Axioms at many different scales, then the union of these tubes must have large volume. To state the result precisely, we recall Definition 2.12 from \cite{WZ23}.


### O-ref:tubeTricotProp@b0260

The kept passage below (block b0260 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `tubeTricotProp`:

[REMOVED b0259]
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

New text of `tubeTricotProp`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0260]
\noindent We will defer the proof of Proposition \ref{tubeTricotProp} to Section \ref{tubeTricotProp}.


### O-ref:equivDE@b0261

The kept passage below (block b0261 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:tubeTricotProp@b0261

The kept passage below (block b0261 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:equivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:equivDE@b0288

The kept passage below (block b0288 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:tubeTricotProp@b0288

The kept passage below (block b0288 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:tubeTricotProp@b0289

The kept passage below (block b0289 of `frame:6.1`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0289]
\subsection{Proof of Proposition \ref{tubeTricotProp}: A factoring trichotomy}$\phantom{1}$\\


### O-ref:grainsDecomposition@b0322

The kept passage below (block b0322 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `grainsDecomposition`:

[REMOVED b0332]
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

New text of `grainsDecomposition`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0322]
The purpose of this section is to prove a structural statement for unions of $\delta$ tubes in $\RR^3$, in the spirit of the Katz-\L{}aba-Tao and Guth results described above. This is Proposition \ref{grainsDecomposition} below. As discussed in the introduction, Proposition \ref{grainsDecomposition} is a key step in the proof of Proposition \ref{improvingProp}---Proposition \ref{grainsDecomposition} helps us find the correct scales and arrangements of convex sets to which we can apply Assertion $\cE(\sigma,\omega)$.


### O-ref:grainsDecomposition@b0323

The kept passage below (block b0323 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0323]
In brief, Proposition \ref{grainsDecomposition} explores what happens when we cover an arrangement of $\delta$-tubes by $\rho$-tubes, apply (a variant of) Guth's grains theorem inside each re-scaled $\rho$-tube, and then analyze how the resulting grains coming from the $\delta$ tubes inside different $\rho$-tubes interact. The specific hypotheses and conclusions of Proposition \ref{grainsDecomposition} are somewhat technical; they were adapted to match the needs of the arguments in Section \ref{refinedInductionOnScaleSec}. In order to state Proposition \ref{grainsDecomposition} we will require a few definitions.


### O-ref:grainsDecomposition@b0333

The kept passage below (block b0333 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0333]
\noindent An overview for the proof of Proposition \ref{grainsDecomposition} is outlined in Section \ref{twoScaleGrainsDecompIntro}.


### O-ref:grainsDecomposition@b0334

The kept passage below (block b0334 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0334]
\medskip
\noindent{\bf Fixing $\omega$ and $\sigma$}. In our proof of Proposition \ref{grainsDecomposition}, the values of $\omega>0$, $\sigma\in(0,2/3]$ and $\zeta>0$ will never change. Thus to simplify our exposition below, we will fix values of $\boldsymbol{\omega}$, $\boldsymbol{\sigma},$ and $\boldsymbol{\zeta}$, which will remain unchanged throughout Sections \ref{twoScaleGrainsSec} and \ref{moves123Sec}. In particular, some of our definitions (such as Definition \ref{broadnessDefn}, which defines broadness) will depend on these quantities. By fixing them in advance, we can suppress this dependence.


### O-ref:existsTwoScaleGrainsLem@b0399

The kept passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `existsTwoScaleGrainsLem`:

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

New text of `existsTwoScaleGrainsLem`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-ref:existsTwoScaleGrainsLem@b0400

The kept passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-ref:existsTwoScaleGrainsLem@b0402

The kept passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


### O-ref:grainsDecomposition@b0419

The kept passage below (block b0419 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0419]
\subsection{Using Moves \#1, \#2, \#3 to prove Proposition \ref{grainsDecomposition}}


### O-ref:WiderGrainsSmallCKT@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `WiderGrainsSmallCKT`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `WiderGrainsSmallCKT`:

[REMOVED b0502]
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

New text of `WiderGrainsSmallCKT`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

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


### O-ref:replaceGrainsWLongerEnsureLargeC@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `replaceGrainsWLongerEnsureLargeC`:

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

New text of `replaceGrainsWLongerEnsureLargeC`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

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


### O-ref:squareGrainsGetLonger@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `squareGrainsGetLonger`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `squareGrainsGetLonger`:

[REMOVED b0437]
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

New text of `squareGrainsGetLonger`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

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


### O-ref:grainsDecomposition@b0422

The kept passage below (block b0422 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0422]
We will now match the Conclusions of Proposition \ref{grainsDecomposition} to their counterparts from Moves \#1, \#2, \#3.


### O-ref:bigVolOrFactorFrostmanSlabLem@b0423

The kept passage below (block b0423 of `frame:7.5`) refers to `bigVolOrFactorFrostmanSlabLem`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `bigVolOrFactorFrostmanSlabLem`:

[REMOVED b0368]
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

New text of `bigVolOrFactorFrostmanSlabLem`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0423]
\begin{itemize}
	\item Conclusion (A) for Moves \#1, \#2, \#3 matches Conclusion (A) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Items (i) and (iii) for Moves \#1, \#2, \#3 matches Conclusion (B), Items (i) and (iii), respectively, of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (ii) for Moves \#1, \#2, \#3, plus Lemma \ref{bigVolOrFactorFrostmanSlabLem} either yields Conclusion (A), or Conclusion (B), Item (ii) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#1 matches Conclusion (B), Item (iv) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#2, plus the hypothesis $\rho\geq\delta^{1-\boldsymbol{\omega}/100}$, matches Conclusion (B), Item (v) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (v) for Move \#3 matches Conclusion (B), Item (vi) of  Proposition \ref{grainsDecomposition}.
\end{itemize}


### O-ref:grainsDecomposition@b0423

The kept passage below (block b0423 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0423]
\begin{itemize}
	\item Conclusion (A) for Moves \#1, \#2, \#3 matches Conclusion (A) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Items (i) and (iii) for Moves \#1, \#2, \#3 matches Conclusion (B), Items (i) and (iii), respectively, of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (ii) for Moves \#1, \#2, \#3, plus Lemma \ref{bigVolOrFactorFrostmanSlabLem} either yields Conclusion (A), or Conclusion (B), Item (ii) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#1 matches Conclusion (B), Item (iv) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#2, plus the hypothesis $\rho\geq\delta^{1-\boldsymbol{\omega}/100}$, matches Conclusion (B), Item (v) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (v) for Move \#3 matches Conclusion (B), Item (vi) of  Proposition \ref{grainsDecomposition}.
\end{itemize}


### O-ref:katzTaoEveryScaleStickyKakeyaThm@b0630

The kept passage below (block b0630 of `frame:10`) refers to `katzTaoEveryScaleStickyKakeyaThm`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `katzTaoEveryScaleStickyKakeyaThm`:

[REMOVED b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

New text of `katzTaoEveryScaleStickyKakeyaThm`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:factorizationProp@b0635

The kept passage below (block b0635 of `frame:10`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `factorizationProp`:

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

New text of `factorizationProp`:

[NEW a4425aae617d47b72]
\label{signed}
\label{zeroRate}\label{weakerPropEquivDE}$A(0)$ of Lemma \ref{prismBound} holds. \label{cDAndcEAreTrue}\label{tubeTricotProp}\label{WolffHairbrush}For $0\le\sigma\le2/3$, $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold, $\TcE(\sigma,0)$ if $\sigma>0$, and \label{equivDE}$\cD(\sigma,\omega)$, $\cE(\sigma,\omega)$ are equivalent for $\omega\ge0$, with $\cD(\sigma,\omega):=\cD(0,\omega)$ for $\sigma<0$. \label{katzTaoEveryScaleStickyKakeyaThm}\label{grainVolume}\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
For $0\le\sigma\le2/3$, $\omega,\zeta>0$ and suitable $\eta,\kappa>0$, every $\delta^\eta$-dense shading with $\CKT,\FS\le\delta^{-\eta}$ has (A), so (A) or (B):
\begin{enumerate}
\item[(A)] \eqref{volumeLowerBoundConclusionA} holds with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, with $\delta\le a\le b\le c\le1$, $\rho=b/c$. Requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative also for the absolute convex test. (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ for the original fine family, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, (vi) local grain $\CKT\le\delta^{-\zeta}$; (vii) the refinement is broad with error $\delta^{-\zeta}$ relative to $\tubes_\rho$.
\end{enumerate}
(A) also holds for each move with the common setup and its table row, and for the slab alternative with the entering balanced broad cover. \label{existsTwoScaleGrainsLem}Under this label, (B) is called (C). \label{factorizationProp}(F) Let a nested submesh of Lemma \ref{convexGaps} have bounded depth, endpoint slack, ratios $r_j/r_{j-1}\in[\delta^e,o(1)]$, balanced branching $k_j\lesssim\delta^{o(1)}(r_{j-1}/r_j)^2$ and subpower sibling absolute tests. At each level $j$ some $\lceil r_{j-1}^2/(k_jr_j^2)\rceil$ translations in $\mathfrak A_{r_{j-1}}$ map each list to a multiset with absolute tests $\lessapprox_\delta1$, and sublists keeping $\delta^{o(1)}$ of each list have composed translates of their fine tubes and shades forming a nested round mesh with every-scale Frostman error $\delta^{-2e+o(1)}$.

Kept passage:

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.


### O-ref:factorizationProp@b0637

The kept passage below (block b0637 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0637]
We begin with a single-scale version of Proposition \ref{factorizationProp}. We first need the following definition.


### O-ref:factorizationProp@b0662

The kept passage below (block b0662 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.


### O-ref:katzTaoEveryScaleStickyKakeyaThm@b0682

The kept passage below (block b0682 of `frame:11`) refers to `katzTaoEveryScaleStickyKakeyaThm`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `katzTaoEveryScaleStickyKakeyaThm`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:WolffHairbrush@b0757

The kept passage below (block b0757 of `frame:B`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `WolffHairbrush`: printed under the first obligation for this label.)

Kept passage:

[b0757]
\section{Wolff's hairbrush argument and the proof of Proposition \ref{WolffHairbrush}}\label{WolffHairbrushSec}


### O-ref:WolffHairbrush@b0758

The kept passage below (block b0758 of `frame:B`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block a4425aae617d47b72 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `WolffHairbrush`: printed under the first obligation for this label.)

Kept passage:

[b0758]
The goal of this section is to prove Proposition \ref{WolffHairbrush}. We will restate it here in an expanded form.


## Text the new blocks refer to

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`centeredModels` is defined in block a2e57300f7838e37f of `new:phase-mesh-and-gaps` (Lemma N2.3), statement:

[a2e57300f7838e37f]
\label{centeredModels}
Fix large $C$ and small $c$. Take bounded phases with $|p|,|u|\le c$ and separation $Cr$ at radius $r$. Write $Q_r(p,u)=\{(z,y):|z|\le1,\ |y-p-zu|\le r\}$. Any round tube family with an individual density floor supplies separated $Q_\delta$ models of a constant fraction of its labels after fixed contraction and a constant radius change. Both convex tests increase by at most constants. Conversely the separated models carry their contracted shadings into distinct centered round tubes at comparable radius, with constant test losses. This conversion also preserves containment of a nested mesh whose child phases differ by a sufficiently small multiple of the parent radius and whose consecutive radius ratios tend to zero.
\label{convexGaps}
For such sequences with subpower absolute or relative convex error take a balanced mesh $r_i=\delta^{i/L}$, with $L\to\infty$ sufficiently slowly. The phases at each radius $r_i$ are $Cr_i$-separated. Descendant phases differ from their ancestor's by a sufficiently small fixed multiple of its radius. Fix $0<e'<e<1/20$. Along a subsequence after a subpower refinement there are either a nested submesh from $1$ to $\delta$ of a bounded number (depending only on $e,e'$) of balanced installed levels, with consecutive ratios tending to zero but at least $\delta^e$ and corresponding subpower sibling tests, giving the every-scale error $\delta^{-e+o(1)}$, or three balanced gaps at $1,\theta,\tau,\delta$ with subpower local errors and $d=\tau/\theta\le\delta^e$. In the latter case some fixed $w>0$ works in each middle parent. At each inherited relative radius in $[d^{1-e'},d^{e'}]$ any selection of whole $\tau$ subtrees retaining $\delta^w$ of the leaves has occupied ancestor absolute error above $\delta^{-w}$, or child relative error above $\delta^{-w}$ in some ancestor, for the respective tests. The parent shear sends $(p,u,r)$ exactly to $((p-P)/\theta,(u-U)/\theta,r/\theta)$ and preserves these tests and charges. \label{phaseProduct} For two installed cylinder levels, the absolute error of the fine union is bounded, up to constants, by the parent error times the largest child-group error.

`convexGaps` is defined in block a2e57300f7838e37f of `new:phase-mesh-and-gaps` (Lemma N2.3), statement:

(printed above)

`defnCEEstimate` is defined in block b0018 of `frame:1.2` (Section 1.2), fixed:

[b0018]
\begin{defn}\label{defnCDE}
Let $\sigma, \omega \geq 0$.
\begin{itemize}
\item We say that \emph{Assertion $\cD(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa ,\eta>0$ such that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense and obey the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error at most $\delta^{-\eta}$. Then
\begin{equation}\label{defnCDEqn}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\omega+\eps}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{equation}



\item  We say that \emph{Assertion $\cE(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa,\eta>0$ such that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense. Then
\begin{equation}\label{defnCEEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\omega+\eps}m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where  $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{itemize}
\end{defn}

`favorableCKTBd` is defined in block ace6690eecafcb6d8 of `new:translate` (Lemma N2.1), statement:

[ace6690eecafcb6d8]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation} For bounded-phase common-height cylinders of Lemma \ref{centeredModels}, the first assertion holds with horizontal shifts of length at most $c_0\rho$ for any fixed $c_0>0$ (with constant depending on $c_0$).

`findingGoodRotationManyFamilies` is defined in block ace6690eecafcb6d8 of `new:translate` (Lemma N2.1), statement:

(printed above)

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`phaseProduct` is defined in block a2e57300f7838e37f of `new:phase-mesh-and-gaps` (Lemma N2.3), statement:

(printed above)

`prismBound` is defined in block a24d650cb4cc62806 of `new:prism-bound` (Lemma N2.2), statement:

[a24d650cb4cc62806]
\label{prismBound}
Let $U$ be the shaded union and $F$ the relative convex error. For $s\ge0$ let $A(s)$ mean that each $\eps>0$ admits $\eta,\kappa>0$ giving $|U|\ge\kappa\delta^{s+\eps}/F$ on all $\delta^\eta$-dense round tube shadings. Under $A(s)$, along sequences $\Delta\to0$, an indexed family of bounded-ball convex bodies of John dimensions $a,b,1$, $\Delta\lesssim a\le b\lesssim1$, with polynomially many labels and mean shade density $\Delta^{o(1)}$ has $F|U|\gtrsim\Delta^{o(1)}b^s$.

`volumeLowerBoundConclusionA` is defined in block b0407 of `frame:7.4` (Section 7.4), fixed:

[b0407]
\medskip
\noindent\fbox{
    \parbox{\textwidth}{
    \noindent {\bf Common setup for Moves \#1, \#2, \#3: Conclusion (A).}
		\begin{equation}\label{volumeLowerBoundConclusionA}
		\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
		\end{equation}
    }
}
In Inequality \eqref{volumeLowerBoundConclusionA}, $\kappa,\alpha>0$ are the quantities from the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} described above.

## Statements the kept paragraphs of the patched proofs cite

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}
