# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Volume products with owned round hosts
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 4b4af9a301a9ebdd913502542d9d2bc78b1f01f3e37a64d0ef745424aef58990 (depth 1), 4653 lines, 87 pages
- resulting state: d1cddc6f19f05569d99ab5dd699d5f8224f830c5d0b78f01701183b30871a203 (depth 2), 4535 lines, 84 pages
- cut: 118 lines (an entry must cut at least 54, one page)
- obligations: 15

## Operations

### Operation 1: add `new:convex-gaps` (Lemma N2.1)

Submitter's reason (a hint, never evidence): Direct proof.

New lemma, label `convexGaps`, printed as Lemma N2.1.

[NEW a678e10bd92e4cbb4]
\label{convexGaps}
Fix $0<e'<e<1/20$, $J_0=2+\lceil1/(ee')\rceil$, separated losses $\eta_0\ll\cdots\ll\eta_{J_0+1}$ and $u\ll\eta_0$. Use Lemma \ref{phaseMesh} at large fixed $M$ with either initial convex error $\le\delta^{-\eta_0}$. A $\delta^{O(J_0u)}$ refinement has the corresponding every-scale tests at error $\delta^{-e-O(J_0\eta_{J_0})}$, or balanced nested covers at radii $1,\theta,\tau,\delta$ with $d=\tau/\theta\le\delta^e$. In each of these three gaps, each child family in its parent chart has $\CKT$ in the upper-test version, or $\CFC$ in the lower-test version, at most $\delta^{-O(J_0\eta_j)}$ for some step $j\le J_0$. In a retained $\theta$ parent choose any whole $\tau$ subtrees with at least $\delta^u$ of its retained leaves and any inherited mesh ratio $v\in[d^{1-e'},d^{e'}]$. Their occupied $v$ ancestors in the $\theta$ chart have $\CKT>\delta^{-\eta_{j+1}/4}$ in the upper-test version. In the lower-test version some ancestor's retained $\tau$ family has $\CFC>\delta^{-\eta_{j+1}/4}$ in its own chart.

[NEW ac9fb3ccb6ad982ab]
Apply the physical phase mesh of Lemma \ref{phaseMesh} to the centered input with the prescribed $M$. Balance means the branching counts at each level can be made equal by trimming to the lower end of its dyadic range. A requested radius between mesh levels can use the adjacent larger level at cost $\delta^{-O(1/M)}$.

[NEW a7002c312f94737ff]
A long adjacent ratio $d\leq\delta^e$ may be split at mesh ratios in $[d^{1-e'},d^{e'}]$. Every created logarithmic gap has length at least $ee'$ in units of $|\log\delta|$, bounding the number of splits by $J_0$. At step $j$ a coarse node qualifies if a choice of whole finer subtrees carrying $\delta^u$ of its leaves has inherited-mesh Katz--Tao error at most $\delta^{-\eta_{j+1}/4}$, or, in the Frostman variant, has lower Frostman errors at most this threshold in all retained intermediate groups. Split when qualifying nodes at a common interior radius carry $\delta^u$ of all leaves. This keeps at least $\delta^{2u}$ of them before balancing. For the new intermediate nodes, first keep a dyadic class of their selected fine-child loads by mass. Balance the selected tree bottom-up within dyadic branching classes, at subpower loss. At every previously installed level, the old nodes and the surviving nodes each have comparable leaf loads. The surviving node count is no larger than the old count, so the smallest surviving load is at least a constant times the global retained fraction of the largest old load. The same observation applies to the new middle level measured from the chosen dyadic class. Thus every affected relative test loses at most $\delta^{-O(u)}$ per split. In the Frostman variant the upper family inherits the relative test for the fine labels in its parent by assigning the comparable final loads to tested intermediate tubes; in the Katz--Tao variant the lower absolute test follows by restriction in the new parent chart. The errors fit the next tolerance and retention is $\delta^{O(J_0u)}$. Keeping whole fine shades after deleting initially lightly shaded labels preserves their density floor.

[NEW a9058d549da5e46be]
If all final gaps have ratio at least $\delta^e$, apply Lemma \ref{KTWSubMultiplicativeTubes} in the actual parent charts. It also multiplies the relative Frostman errors: for $n$ intermediate tubes of radius $r$ and $k$ fine children each, if $F_1,F_2$ are their relative errors then their absolute errors are $\sim F_1nr^2$ and $\sim F_2k(d/r)^2$ at fine radius $d$. Their product is $\sim F_1F_2nkd^2$, the Frostman normalization of the entire fine family. Balanced loads give the same bound up to the allowed subpower error. The next larger installed scale is within a factor $\delta^{-e}$ of every requested radius, so take $e$ small relative to the tolerance of Theorem \ref{WZThm52} or Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[NEW a0aaf1bc69a94155d]
For a remaining long gap in the last balanced tree, discard the $\theta$ parents qualifying at any of its $M$ interior radii, losing at most $M\delta^u$ of the leaves. Choose one long gap. These operations keep whole $\theta$ fibers, with every $\tau$ subtree and its fine load intact within each surviving parent. Thus the retained local leaf count is exactly the one tested at the stopping step. A selection of whole $\tau$ subtrees with the stated floor would have qualified if its error met the threshold. Outside the gap, compose the installed tests; balance and the per-split errors give $\delta^{-O(J_0\eta_j)}$ throughout. Reserve these tolerances backwards and choose $u$ smaller than the last one.


### Operation 2: add `new:translated-tree` (Proposition N2.2)

Submitter's reason (a hint, never evidence): Direct proof.

New proposition, label `factorizationProp`, printed as Proposition N2.2.

[NEW aa37ba2ced03140e2]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/10$, supply a nonempty family of $\delta/10$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW ad24f604da81446b4]
Choose $2/J<\eps/2$ and $\eta=6\eta_0$ for input exponent $\eta_0$. The requested $\delta$ cover has radius at most $\delta^{1-\eta_0}$ and at most $O(\delta^{-4\eta_0})$ children per parent by direction and intercept packing with bounded longitudinal repetition. Lemma \ref{KTWSubMultiplicativeTubes} gives $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\le\delta^{-\eta}$. Take the covers requested at $\delta^{j/J}$ with actual radii $\rho_j$, and add the sole root at $\rho_0=1$ and leaves at $\rho_J=\delta$. Consecutive ratios tend to zero and their reciprocals are at most $\delta^{-2/J}$.

[NEW a566ec7bfb6866fec]
Link each active node to a parent sharing one contained leaf; discard nodes with no descendants. A child lies in the parent enlarged by $O(\rho_j)$ because its unit endpoints differ from those of the shared leaf by $O(\rho_j)$. Select dyadic branching classes bottom-up by descendant mass. Branching at level $j$ is comparable to $k_j$ with $\prod_j k_j\gtrapprox_\delta\#\tubes$ and $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ by the convex test on the enlarged parent. Apply Lemma \ref{findingGoodRotationManyFamilies} at each level with radius parameter $\rho_{j-1}$ and maximum branching $M_j$. It gives $A_j=\lceil\rho_{j-1}^2/(M_j\rho_j^2)\rceil$ translations of length at most $\rho_{j-1}/4$. Each translated sibling multiset has $\sim A_jk_j$ members and $\CKT\lessapprox_\delta\delta^{-2\eta}$. Keep directions and unit lengths, contract midpoints by $1/10$ and use radii $C_0\rho_j$ (or $\delta/10$ at leaves). Images whose intersection diameter exceeds $1/2$ have original axes separated by at most $O(\rho_j)$ in angle and transverse position. A test box of volume $O(\rho_j^2)$ bounds conflict degree by $\lessapprox_\delta\delta^{-2\eta}$. Greedy thinning leaves between $\gtrapprox_\delta\delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ siblings. At each retained image use the original descendants with its accumulated shifts. Parent and child unit endpoints differ by $O(\rho_{j-1})$ after the added shift, including their longitudinal positions. Contracting midpoints preserves scale bounds on offsets; the child fits in the enlarged parent for large $C_0$ using $\rho_j/\rho_{j-1}=o(1)$. The shifts sum to less than one, so midpoint contraction and the unit length put the images in the unit ball for small $\delta$. Sibling separation and containment in separated ancestors make the levels partition the leaves. A test containing an image dilates tenfold to contain the original translated tube. The local convex bounds therefore multiply to $\CKT\lessapprox_\delta\delta^{-2J\eta}$ at the leaves. Each radius-$\rho_j$ parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ descendants, and counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global convex bound by normalized descendant capacity gives local Frostman convex error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. The radius mesh costs at most a fixed factor times $\delta^{-2/J}$. Leaves contain the contracted original translated tubes. The number of shifts is at most $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ by the bounds on $k_j$. Choose $\eta_0$ small relative to $\eps,J$.


### Operation 3: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Use the volume bound.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 4: add `new:profile` (Proposition N2.3)

Submitter's reason (a hint, never evidence): Direct proof.

New proposition, label `profile`, printed as Proposition N2.3.

[NEW adcc213bb7d3db275]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. Suppose for every $\theta>0$ some $h',\eta'>0$ give volume $\gtrsim\delta^{s-h'}/F$ for $\delta^{\eta'}$-dense unit tubes when $\max(F,M)\geq\delta^{-\theta}$. Here $F,M$ are the relative and absolute convex errors. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.

[NEW adb5863e4b86d9453]
Put $\lambda_0=\delta^\eta$, and choose $\eps_0>0$ below the fixed power gains used below. Choose the mesh of Lemma \ref{phaseMesh}. Its resolution may be chosen after the gain and the relative tolerances. Rebalance a half-incidence subshading by dyadic branching loads. At $R=\delta^\nu$ keep a separated grid color by fine incidence. For each occupied cell $B$ and fine tube carrying shade there, associate a radius-$O(\delta)$ tubelet of length comparable to $R$, about the fine axis centered near the cell center. It contains the part of the original shade in the cell; one may extend the short axis beyond an original endpoint. Group the tubelets in relative phase cells at mesh $\delta/R$ in $B$ coordinates. A centered padded representative of common radius $C\delta$ and common length $CR$ contains the assigned short pieces. Keep common dyadic group size and mean shade density by original incidence. Discard mean densities below $\lambda_0^2$, losing $O(\lambda_0^2N\delta^2)$ since each fine tube meets $O(1/R)$ cells. Select the largest shade in each group. The representative density is at least its group mean, and group masses are comparable, so retaining a subpower count of representatives retains a subpower share of original incidence. The representative family can be taken essentially distinct by a constant phase color. Retained original incidences are assigned to the same parent as their representative. Apply Proposition \ref{assignedFactoring} inside each dilated cell to these tubelet models, retaining whole assigned groups. Select one dyadic class of factor sides by assigned incidence, then enlarge to common sides $a,b,L$, with $L\sim R$ and $\delta\lesssim a\le b\lesssim R$. The volume ratios and containment preserve both tests. Keep common representative populations and loads, and a half-overlap conflict color by incidence using Lemma \ref{ellipsoidLem} and the upper test in fixed John dilates. Apply Lemma \ref{prismProduct} in the cell using the representative tubelets as their own hosts, after the common length normalization. The inner and host errors are subpower before shading and $\lessapprox_\delta\lambda_0^{-O(1)}$ afterward. The upper convex test of the factors bounds the inverse outer error below by a subpower multiple of their normalized total volume. Undoing the cell chart gives $|U\cap B|\gtrapprox_\delta\delta^{\eps_0}(\delta b/(Ra))^s\sum_{V\text{ in the cell}}|V|$. Choose $\eta$ below the tolerance for loss $\eps_0$. Sum the cell estimates. The factors $\mathcal V$ retain a subpower share of the original tube--cell incidence. Each tube has only $O(R\delta^2)$ shade in a cell; hence there are $\gtrapprox_\delta\lambda_0 N/R$ pairs.

[NEW a4ea048cf083bf00c]
Put $q=b/R$. Work at the nearest suitably larger mesh scales to $a$ and $q$; all constants and volume errors below can be absorbed by taking the logarithmic mesh sufficiently fine. Use the balanced ancestry of the profile input. Axes in $V$ meet a common $O(b)$ ball and have angular spread $O(q)$, so their global endpoint phases differ by $O(b+q)=O(q)$. Packing gives $O(1)$ $q$ parents per box. In each $q$ group shade the actual $a$ parents by their radius-$a$ sections of axial length comparable to $R$ near the assigned boxes. An original short piece inside $V$ has a comparable core on the common tubelet axis, and the $a$ parent differs by $O(a)$ there by true endpoint comparisons. Thus each such section lies in a fixed enlargement of $V$, with the fixed or mesh-width enlargement of its short side allowed. On any one $a$ parent the sections from separated $R$ cells have bounded overlap. Dividing the fine pair count by the balanced fine load gives $\gtrapprox_\delta\lambda_0 N_a/R$ distinct $a$-parent--cell pairs. Since each parent meets $O(1/R)$ cells, the sections give average shade density $\gtrapprox_\delta\lambda_0$. Keep $q$ parents above half that mean, a $\gtrapprox_\delta\lambda_0$ fraction by balance. Let $D_a=N_a a^2$ and $D_q=N_q q^2$ be the balanced population-volumes, $F_P$ the relative Frostman error of the $a$ parents in a $q$ parent $P$, and $M_P$ their normalized absolute upper error. Balanced upward inheritance gives the same global Frostman bound for the $a$ family. Dividing this global count by the common $a$-population per $q$ parent gives $F_P\lessapprox_\delta F_0D_q$. Also $M_P\gtrsim D_a/D_q$ by the ambient test in the normalized chart. The ratio $a/q\leq R$ is at most $\delta^{\nu/2}$ after fine mesh rounding. If either error is at least $\delta^{-\xi/4}$, use the large-error gain at exponent $\xi/8$ on the relative $a/q$ tubes. Since $\delta\lesssim a/q\le\delta^{\nu/2}$, the error qualifies and the shade floor meets the relative density tolerance when $\eta$ is small. It gives relative volume at least $\gtrapprox_\delta\delta^{-h}(a/q)^s/(F_0D_q)$ with $h$ the relative gain times $\nu/2$. If neither error is large and $D_q\geq\delta^{-\xi/2}$, use the arbitrary-error estimate directly, with denominator $F_P\leq\delta^{-\xi/4}$. After multiplying by $|P|\sim q^2$ and summing, the retained fraction costs $\gtrapprox_\delta\lambda_0$. Both cases gain a fixed power over $(a/q)^s$ since $\eta$ is small and $F_0\le\lambda_0^{-1}$. When $D_a\geq\delta^{-\xi}$ but $D_q<\delta^{-\xi/2}$, the lower bound on $M_P$ precludes the small-error case. These estimates remain valid with slack for the subpower or sufficiently fine mesh losses. The assigned boxes, enlarged by the mesh-width factors, contain the coarse shades just counted, and a box is charged in only boundedly many $q$ parents. Therefore if either $a$ or $q$ is in the intermediate range, $\sum_V|V|\gtrapprox_\delta\delta^{-h}(a/q)^s$ for some $h>0$. If neither is in the range, then $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$, because always $a\lesssim R$ and $q\gtrsim\delta/R$. All original fine labels incident to a given box are contained in a test of dimensions $O(a/R),O(b/R),O(1)$ by prolonging their short axes. Its volume is $O(|V|/R^3)$. The global Frostman test bounds this box's label count by $O(F_0N|V|/R^3)$. The $\gtrapprox_\delta\lambda_0 N/R$ pairs then give $\sum_V|V|\gtrapprox_\delta\lambda_0R^2/F_0$. In the first case multiply by $\delta^{\eps_0}(\delta q/a)^s$; the loss $\eps_0$ is below the fixed gain. In the other case the resulting volume is at least $\gtrapprox_\delta\delta^{\nu(s+2)+\eps_0}\lambda_0/F_0$. Since $\nu=s/(20(1+s))$, this again gains over $\delta^s$. Take $h$ below both fixed gains and the entering tolerances sufficiently small.


### Operation 5: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Direct proof.

Removed by this operation (2 blocks):

[REMOVED b0633]
Apply Proposition \ref{factorizationProp} with a small value $\eps_1$ in place of $\eps$. We may do this, provided $\eta$ is selected sufficiently small depending on $\eps_1$. Let $\tilde\tubes \subset \bigcup_{i=1}^N A_i(\tubes)$ be the output from Proposition \ref{factorizationProp}. Note that each $\tilde T\in\tilde\tubes$ is of the form $\tilde T = A_i(T)$ for some index $i$ and some $T\in\tubes$, and hence we can define the shading $\tilde Y(\tilde T) = A_i(Y(T))$; we have $|\tilde Y(\tilde T)| = |Y(T)|\geq\delta^{2\eta}|T|$, and hence $(\tilde T, \tilde Y)_\delta$ is $\delta^{2\eta}$ dense.

[REMOVED b0634]
If $\eps_1$ and $\eta$ are chosen sufficiently small depending on $\eps$, then we can apply Theorem \ref{WZThm52} to conclude that
\[
N\Big|\bigcup_{T\in\tubes}Y(T)\Big| =  \sum_{i=1}^N\Big|\bigcup_{T\in\tubes}A_i(Y(T))\Big|\geq \Big| \bigcup_{i=1}^N \bigcup_{T\in\tubes}A_i(Y(T))\Big| \geq \Big|\bigcup_{\tilde T\in\tilde \tubes}\tilde Y(\tilde T)\Big| \geq \kappa_\eps \delta^{\eps}.
\]
Re-arranging and noting that $N\leq K_{\eps}(\#\tubes)^{-1}|T|^{-1}$, we obtain \eqref{katzTaoEveryScaleStickyKakeyaIneq}, with $\kappa=\kappa_{\eps} K_{\eps}^{-1}$.
\end{proof}


### Operation 6: add `new:translate` (Lemma N2.4)

Submitter's reason (a hint, never evidence): Direct proof.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N2.4.

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

[NEW a05563bcd1d015e98]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The midpoint must project onto the $a\times b$ face, so projected density $O(\rho^{-2})$ gives $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-c_0L}$. Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C\log(2/\delta)$ proves \eqref{favorableCKTBd}. Endpoint comparison through the translated child gives $O(1)$ contributing parents by phase packing. Sum their bounds.


### Operation 7: add `new:prism-bound` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Direct proof.

New lemma, label `prismBound`, printed as Lemma N2.5.

[NEW a1f7ee0b85b131028]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on nonempty $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, a nonempty $\delta^\eta$-dense tube family with arbitrary convex Frostman error $F$ has volume $\gtrsim_\eps\delta^{s+\eps}/F$ for sufficiently small $\eta$. Also a nonempty $a^\eta$-dense essentially distinct family of affine images of round tubes or boxes of John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

[NEW a7a08e79abf571fcb]
Lemma \ref{copyGain} gives the shape and augmentation bounds. Take the entering density exponent small enough to meet $A(s)$ on the augmented family in a fixed normalized ball. Its radius is comparable to $\delta$. Divide the resulting bound by the $O(F)$ copies, giving the arbitrary-error estimate $\gtrsim_\eps\delta^{s+\eps}/F$ for tubes.

[NEW a06765f0546b4c2e2]
The arbitrary-error bound is $\cE(0,s)$ because $1/F\sim m^{-1}N|T|$. The shape bound gives $\cE(\sigma,s+\sigma)$ for $0<\sigma\le2/3$. Apply Proposition \ref{EiffF}. For the John shapes of shortest dimension $a$, the $\cF$ bracket including $D$ is at most a fixed inverse power $a^{-C}$. Indeed $m\gtrsim1$, positive slab volumes are at least a constant times $a^3$, and $D\leq\sqrt N$. The population is polynomial in $1/a$: round the centers, generating segments and ellipsoid matrices of tubes, or the edge vectors of boxes, on a small $a$-mesh. These parameters are bounded. Bodies in one cell are Hausdorff-close relative to their shared inradius and therefore overlap by more than half. Since $b^\sigma\ge a^\sigma$, take $(C+1)\sigma<\eps/2$ and use the $\cF$ estimate at loss $\eps/2$. This proves the claimed prism bound.


### Operation 8: add `new:rectangular-product` (Lemma N2.6)

Submitter's reason (a hint, never evidence): Use the geometric operation only at its live scope.

New lemma, label `prismProduct`, printed as Lemma N2.6.

[NEW a9dbb028c78b2a708]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty essentially distinct rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a group of essentially distinct fine $\delta$-tubes of local relative error at most $F_{\rm in}$. The groups have aggregate shade density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. A fine label may occur in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host.

[NEW a617f786a00b2a4a0]
Let $U$ be the fine union. Choose cubes of side $a$ of a common $U$-density $\Lambda$ by fine incidence. Polynomial bounds on cubes and tagged multiplicities follow from phase and box packing, so sufficiently low densities carry negligible incidence. Keep boxes above half the resulting mean density, so each kept box has density $\gtrapprox_\delta\delta^{O(\eta)}$ and the count fraction has the same lower bound. The restricted fine union in any kept box $W$ occupies volume $O(\Lambda|W|)$. Its John chart contains actual affine round tubes with dimensions comparable to $\delta/b,\delta/a,1$. Lemma \ref{prismBound} at loss $\eps/16$ gives $\Lambda\gtrsim\delta^{\eps/4}(\delta/a)^s/F_{\rm in}$, using an average shade instead for shortest normalized width at least $\delta^{\eps/100}$. When $a\ge\delta^{\eps/100}$ that fine lower bound in one box suffices, since $|W|\gtrsim a^2$ and $b^s/F_{\rm out}\lesssim1$.

[NEW a6b0f897a3587e72d]
Otherwise mark each host's length-$\rho$ axial cells that meet its selected fine shades. At most $O(\rho\delta^2)$ of one fine shade lies in a cell, so balance gives mean host density $\gtrapprox_\delta\delta^{O(\eta)}$ in each box. Project to its middle and long coordinates and divide the middle coordinate by $b$. Each projected axis has length comparable to one, by its long component when $b\ll1$ and its small short component otherwise. Enlarge the projected marks by the image of an $O(a)$ ball, of transverse width comparable to $w=a/b$ across each projected axis. The marked axial intervals project to length comparable to their total length, hence to the individual shade fraction. Thus the resulting shades in covering rectangles of width $w$ and length comparable to one have mean density $\gtrapprox_\delta\delta^{O(\eta)}$. A planar convex test containing these rectangles, pulled back and crossed with the short interval, counts their host tubes and gives absolute error $O(nw\delta^{-\eta})$ for $n$ hosts. Lemma \ref{cordobaLem} gives union area $\gtrapprox_\delta\delta^{O(\eta)}$. Reflect excess area across the projection rectangle sides. This decreases scaled distances to centers inside, with bounded multiplicity. Lift the clipped union by whole short fibers. This is a box shade within $O(a)$ of the marks.

[NEW a50401465e3e3cce0]
Every induced point sees the original $U$-density $\gtrsim\Lambda$ in an $O(a)$ ball, using the original cube of a fine witness for its mark. Reverse the incidence integral to obtain $|U|\gtrsim\Lambda$ times the induced box shade union. The outer error costs the reciprocal retained fraction. Lemma \ref{prismBound} at loss $\eps/16$ gives induced union volume $\gtrsim\delta^{\eps/4}b^s/F_{\rm out}$. Choose $\eta$ below the prism tolerances in both applications.


### Operation 9: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Use the volume bound.

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 10: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): Use the volume bound.

Removed: the statement below and its 0 proof blocks (14 lines).

[REMOVED b0660]
\begin{cor}\label{corFactoringSingleScale}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $\tubes$ be a set of $\delta$-tubes, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that for each $T_\rho\in\tubes_\rho$, we have that $\tubes^{T_\rho}$ is regular with granularity $(\delta/\rho)^{\eta}$.

Then there exists a set of rigid transformations $\mathcal{A}$ with $\#\mathcal{A} =   2\big \lceil \frac{\#\tubes_\rho}{\#\tubes\phantom{_\rho}} \frac{|T_\rho|}{|T|}\big\rceil$ and
\begin{equation}\label{ATRhoSubset3TRho}
A(T_\rho)\subset N_{3\rho}(T_\rho)\quad\textrm{for each}\ A\in\mathcal{A},\ T_\rho\in\tubes_\rho,
\end{equation}
so that

\begin{equation}\label{favorableCKTBdInsideRho}
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes)\Big)[N_{3\rho}(T_\rho)]\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho.
\end{equation}
\end{cor}


### Operation 11: remove `new:induced` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Keep only the local box projection and the round lift.

Removed: the statement below and its 3 proof blocks (48 lines).

[REMOVED a91ce64e048ba5745]
\label{inducedShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.


### `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2) after this entry, in full

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

[b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.

[NEW a1e9195e0b230833c]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$. The contracted shades have density $\gtrsim\delta^{2\eta}$, so the theorem gives union $\gtrsim\delta^{\eps/2}$ for small $\eta,\delta$. Undo contraction and divide by the translation count. At bounded-below $\delta$, one shade and packing suffice.


## Obligations

### O-proof:new:convex-gaps

Is the proof of the new unit `new:convex-gaps` (operation above) a complete and correct proof of its statement?

### O-proof:new:translated-tree

Is the proof of the new unit `new:translated-tree` (operation above) a complete and correct proof of its statement?

### O-proof:new:profile

Is the proof of the new unit `new:profile` (operation above) a complete and correct proof of its statement?

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:translate

Is the proof of the new unit `new:translate` (operation above) a complete and correct proof of its statement?

### O-proof:new:prism-bound

Is the proof of the new unit `new:prism-bound` (operation above) a complete and correct proof of its statement?

### O-proof:new:rectangular-product

Is the proof of the new unit `new:rectangular-product` (operation above) a complete and correct proof of its statement?

### O-ref:factorizationProp@b0635

The kept passage below (block b0635 of `frame:10`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

Old text of `factorizationProp`:

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

New text of `factorizationProp`:

[NEW aa37ba2ced03140e2]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/10$, supply a nonempty family of $\delta/10$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

Kept passage:

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.


### O-ref:factorizationProp@b0632

The kept passage below (block b0632 of `katzTaoEveryScaleStickyKakeyaThm`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.


### O-ref:factorizationProp@b0637

The kept passage below (block b0637 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0637]
We begin with a single-scale version of Proposition \ref{factorizationProp}. We first need the following definition.


### O-ref:favorableCKTBd@b0641

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

Old text of `favorableCKTBd`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `favorableCKTBd`:

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

Kept passage:

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0659

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingGoodRotationManyFamilies`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `findingGoodRotationManyFamilies`:

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

Kept passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-ref:favorableCKTBdInsideRho@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

Old text of `favorableCKTBdInsideRho`:

[REMOVED b0660]
\begin{cor}\label{corFactoringSingleScale}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $\tubes$ be a set of $\delta$-tubes, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that for each $T_\rho\in\tubes_\rho$, we have that $\tubes^{T_\rho}$ is regular with granularity $(\delta/\rho)^{\eta}$.

Then there exists a set of rigid transformations $\mathcal{A}$ with $\#\mathcal{A} =   2\big \lceil \frac{\#\tubes_\rho}{\#\tubes\phantom{_\rho}} \frac{|T_\rho|}{|T|}\big\rceil$ and
\begin{equation}\label{ATRhoSubset3TRho}
A(T_\rho)\subset N_{3\rho}(T_\rho)\quad\textrm{for each}\ A\in\mathcal{A},\ T_\rho\in\tubes_\rho,
\end{equation}
so that

\begin{equation}\label{favorableCKTBdInsideRho}
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes)\Big)[N_{3\rho}(T_\rho)]\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho.
\end{equation}
\end{cor}

New text of `favorableCKTBdInsideRho`:

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

Kept passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translate`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingGoodRotationManyFamilies`: printed under the first obligation for this label.)

Kept passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-ref:factorizationProp@b0662

The kept passage below (block b0662 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block aa37ba2ced03140e2 of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`KTWSubMultiplicativeTubes` is defined in block b0133 of `KTWSubMultiplicativeTubes` (Lemma 4.12), statement:

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`assignedFactoring` is defined in block aace07ba07745f051 of `new:assigned-factors` (Proposition N1.5), statement:

[aace07ba07745f051]
\label{assignedFactoring}
Let $\mathcal U$ be a nonempty finite set of $N$ congruent convex bodies in the unit ball of $\mathbb R^3$, each containing a ball of radius $\delta>0$, and write $v$ for their common volume. Use $K=100^3e^{100\sqrt{\log(N/\delta)}}$. There are a subfamily $\mathcal U'$ and a congruent convex cover $\mathcal W$ with the following properties.
\begin{enumerate}[i)]
\item $\#\mathcal U'\ge N/K$.
\item The cover is $K$-balanced and $K$-almost partitioning, and
\[
\label{assignedLoads}
\#\mathcal U'[W]\ge K^{-1}\CKT(\mathcal U')|W|/v\qquad(W\in\mathcal W).
\]
\item The cover factors from above for the Katz--Tao convex test with error $K$.
\item The cover factors from below for the Frostman convex test with error $K$.
\end{enumerate}
 One can choose congruent rectangular factors in a fixed ball and an assignment of each retained whole label to a containing factor. The assigned counts are $K$-balanced and meet the minimum load in (ii); the assigned families have normalized Frostman error at most $K$.
If a convex body $R$ contains the entering labels, every rectangular factor lies in a fixed John dilation of $R$.
If $\CFC(\mathcal U)=1$ one may take the unit ball as the only factor, and if $\CKT(\mathcal U)=1$ one may take $\mathcal W=\mathcal U'=\mathcal U$.

`copyGain` is defined in block a0e1d13269da2e4b9 of `new:copy-gain` (Lemma N1.8), statement:

[a0e1d13269da2e4b9]
\label{copyGain}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume.

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-overlap` (Lemma N1.1), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`phaseMesh` is defined in block a7c730b4158fce7dc of `new:phase-mesh` (Lemma N1.2), statement:

[a7c730b4158fce7dc]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors and the Frostman slab error increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.
