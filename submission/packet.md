# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Convex and grain estimates
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state a39ae2910d64c50513bd049cdf564cd31a53270dff6575fc673f611d3206bde6 (depth 1), 4512 lines, 84 pages
- resulting state: 67bdf5f0c627ee264486682afb217b7dbd539df9c5839ced581b95d60fe580d5 (depth 2), 4328 lines, 81 pages
- cut: 184 lines (an entry must cut at least 54, one page)
- obligations: 15

## Operations

### Operation 1: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 2: add `new:occupied-frostman-profile` (Proposition N2.1)

Submitter's reason (a hint, never evidence): The stated bounds.

New proposition, label `occupiedFrostmanProfile`, printed as Proposition N2.1.

[NEW abbdbbe4157cdabc2]
\label{occupiedFrostmanProfile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{frostmanPrismEstimates} and put $\nu=s/(20(1+s))$. Suppose that for each $\xi'>0$ some $h',\eta'>0$ give shaded volume $\gtrsim\delta^{s-h'}$ if $F\le\delta^{-\eta'}$ and $D\ge\delta^{-\xi'}$, and $\gtrsim\delta^{s-h'}D$ if $M\le\delta^{-\eta'}$ and $D\le\delta^{\xi'}$, for $\delta^{\eta'}$-dense unit fine tubes in the unit ball. Here $F,M$ are the convex Frostman and Katz--Tao errors and $D=(\#\tubes)\delta^2$. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.

[NEW a3e5bcf25a053ce7c]
Put $\lambda_0=\delta^\eta$, and choose $\eps_0>0$ below the fixed power gains used below. Choose the mesh of Lemma \ref{balancedPhaseMesh}. Its resolution may be chosen after the gain and the relative tolerances. For a prescribed large-error threshold $\delta^{-\theta}$, take $0<p<\theta/4$ below the upper-test tolerance of the assumed low-population gain at $\theta/2$. If $M<\delta^{-p}$ and $F\ge\delta^{-\theta}$, then $D\asymp M/F\lesssim\delta^{3\theta/4}$. The low-population estimate gains over $\delta^s/F$ since $M\gtrsim1$. Otherwise, when $M\ge\delta^{-p}$, Lemma \ref{frostmanPrismEstimates} gives copies with population-volume $\gtrsim\lambda M/L$ and relative error $O(L^2/\lambda)$ at shade density $\gtrsim\lambda/L$. Use the high-population gain at $p/2$ with sufficiently small entering loss and divide by the $O(F)$ copies. Thus either large error gives a fixed gain. Rebalance a half-incidence subshading by dyadic branching loads. At $R=\delta^\nu$ keep a separated grid color by fine incidence. For each occupied cell $B$ and fine tube carrying shade there, associate a radius-$O(\delta)$ tubelet of length comparable to $R$, about the fine axis centered near the cell center. It contains the part of the original shade in the cell; one may extend the short axis beyond an original endpoint. Group the tubelets in relative phase cells at mesh $\delta/R$ in $B$ coordinates. A centered padded representative of common radius $C\delta$ and common length $CR$ contains the assigned short pieces. Keep common dyadic group size and mean shade density by original incidence. Discard mean densities below $\lambda_0^2$, losing $O(\lambda_0^2N\delta^2)$ since each fine tube meets $O(1/R)$ cells. Select the largest shade in each group. The representative density is at least its group mean, and group masses are comparable, so retaining a subpower count of representatives retains a subpower share of original incidence. The representative family can be taken essentially distinct by a constant phase color. Retained original incidences are assigned to the same parent as their representative. Apply Proposition \ref{assignedConvexFactoring} inside each dilated cell to these tubelet models, retaining whole assigned groups. Select one dyadic class of factor sides by assigned incidence, then enlarge to common sides $a,b,L$, with $L\sim R$ and $\delta\lesssim a\le b\lesssim R$. The volume ratios and containment preserve both tests. Keep common representative populations and loads, and a half-overlap conflict color by incidence using Lemma \ref{ellipsoidLem} and the upper test in fixed John dilates. Lemmas \ref{inducedFrostmanShade} and \ref{frostmanPrismEstimates} applied in the factor charts give the local bound for the shaded union $U$
\[
|U\cap B|\gtrapprox_\delta\delta^{\eps_0}\left(\frac{\delta b}{Ra}\right)^s \sum_{V\text{ in the cell}}|V|.
\]
Indeed the middle scales in the outer and inner estimates are $b/R$ and $\delta/a$. The inner relative error is subpower before shade selection and $\lessapprox_\delta\lambda_0^{-O(1)}$ afterward, and the inverse outer relative error is bounded below by the normalized total volume of factors by their upper convex test. The induced shades are obtained from the representative tubelets in the cell, so the local fine volume is in the original shaded union there. Use relative prism losses below $\eps_0/10$ when the shortest width is $\le\delta^{\eps_0/100}$, and one average shade otherwise. Take $\eta$ below the relative tolerances. Sum the cell estimates. The factors $\mathcal V$ retain a subpower share of the original tube--cell incidence. Each tube has only $O(R\delta^2)$ shade in a cell; hence there are $\gtrapprox_\delta\lambda_0 N/R$ pairs.

[NEW a4ea048cf083bf00c]
Put $q=b/R$. Work at the nearest suitably larger mesh scales to $a$ and $q$; all constants and volume errors below can be absorbed by taking the logarithmic mesh sufficiently fine. Use the balanced ancestry of the profile input. Axes in $V$ meet a common $O(b)$ ball and have angular spread $O(q)$, so their global endpoint phases differ by $O(b+q)=O(q)$. Packing gives $O(1)$ $q$ parents per box. In each $q$ group shade the actual $a$ parents by their radius-$a$ sections of axial length comparable to $R$ near the assigned boxes. An original short piece inside $V$ has a comparable core on the common tubelet axis, and the $a$ parent differs by $O(a)$ there by true endpoint comparisons. Thus each such section lies in a fixed enlargement of $V$, with the fixed or mesh-width enlargement of its short side allowed. On any one $a$ parent the sections from separated $R$ cells have bounded overlap. Dividing the fine pair count by the balanced fine load gives $\gtrapprox_\delta\lambda_0 N_a/R$ distinct $a$-parent--cell pairs. Since each parent meets $O(1/R)$ cells, the sections give average shade density $\gtrapprox_\delta\lambda_0$. Keep $q$ parents above half that mean, a $\gtrapprox_\delta\lambda_0$ fraction by balance. Let $D_a=N_a a^2$ and $D_q=N_q q^2$ be the balanced population-volumes, $F_P$ the relative Frostman error of the $a$ parents in a $q$ parent $P$, and $M_P$ their normalized absolute upper error. Balanced upward inheritance gives the same global Frostman bound for the $a$ family. Dividing this global count by the common $a$-population per $q$ parent gives $F_P\lessapprox_\delta F_0D_q$. Also $M_P\gtrsim D_a/D_q$ by the ambient test in the normalized chart. The ratio $a/q\leq R$ is at most $\delta^{\nu/2}$ after fine mesh rounding. If either error is at least $\delta^{-\xi/4}$, use the large-error gain at exponent $\xi/8$ on the relative $a/q$ tubes. Since $\delta\lesssim a/q\le\delta^{\nu/2}$, the error qualifies and the shade floor meets the relative density tolerance when $\eta$ is small. It gives relative volume at least $\gtrapprox_\delta\delta^{-h}(a/q)^s/(F_0D_q)$ with $h$ the relative gain times $\nu/2$. If neither error is large and $D_q\geq\delta^{-\xi/2}$, use the arbitrary-error estimate directly, with denominator $F_P\leq\delta^{-\xi/4}$. After multiplying by $|P|\sim q^2$ and summing, the retained fraction costs $\gtrapprox_\delta\lambda_0$. Both cases gain a fixed power over $(a/q)^s$ since $\eta$ is small and $F_0\le\lambda_0^{-1}$. When $D_a\geq\delta^{-\xi}$ but $D_q<\delta^{-\xi/2}$, the lower bound on $M_P$ precludes the small-error case. These estimates remain valid with slack for the subpower or sufficiently fine mesh losses. The assigned boxes, enlarged by the mesh-width factors, contain the coarse shades just counted, and a box is charged in only boundedly many $q$ parents. Therefore if either $a$ or $q$ is in the intermediate range, $\sum_V|V|\gtrapprox_\delta\delta^{-h}(a/q)^s$ for some $h>0$. If neither is in the range, then $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$, because always $a\lesssim R$ and $q\gtrsim\delta/R$. All original fine labels incident to a given box are contained in a test of dimensions $O(a/R),O(b/R),O(1)$ by prolonging their short axes. Its volume is $O(|V|/R^3)$. The global Frostman test bounds this box's label count by $O(F_0N|V|/R^3)$. The $\gtrapprox_\delta\lambda_0 N/R$ pairs then give $\sum_V|V|\gtrapprox_\delta\lambda_0R^2/F_0$. In the first case multiply by $\delta^{\eps_0}(\delta q/a)^s$; the loss $\eps_0$ is below the fixed gain. In the other case the resulting volume is at least $\gtrapprox_\delta\delta^{\nu(s+2)+\eps_0}\lambda_0/F_0$. Since $\nu=s/(20(1+s))$, this again gains over $\delta^s$. Take $h$ below both fixed gains and the entering tolerances sufficiently small.


### Operation 3: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): No proof use.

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


### Operation 4: add `new:convex-gaps` (Lemma N2.2)

Submitter's reason (a hint, never evidence): The stated bounds.

New lemma, label `balancedConvexGaps`, printed as Lemma N2.2.

[NEW aaf707ec2a10b7dd9]
\label{balancedConvexGaps}
Fix $0<e'<e<1/20$, $J_0=2+\lceil1/(ee')\rceil$, separated losses $\eta_0\ll\cdots\ll\eta_{J_0+1}$ and $u\ll\eta_0$. Use Lemma \ref{balancedPhaseMesh} at large fixed $M$ with either initial convex error $\le\delta^{-\eta_0}$. A $\delta^{O(J_0u)}$ refinement has the corresponding every-scale tests at error $\delta^{-e-O(J_0\eta_{J_0})}$, or balanced nested covers at radii $1,\theta,\tau,\delta$ with $d=\tau/\theta\le\delta^e$. In each of these three gaps, each child family in its parent chart has $\CKT$ in the upper-test version, or $\CFC$ in the lower-test version, at most $\delta^{-O(J_0\eta_j)}$ for some step $j\le J_0$. In a retained $\theta$ parent choose any whole $\tau$ subtrees with at least $\delta^u$ of its step-$j$ leaves and any inherited mesh ratio $v\in[d^{1-e'},d^{e'}]$. Their occupied $v$ ancestors in the $\theta$ chart have $\CKT>\delta^{-\eta_{j+1}/4}$ in the upper-test version. In the lower-test version some ancestor's retained $\tau$ family has $\CFC>\delta^{-\eta_{j+1}/4}$ in its own chart.

[NEW a43337e5932470d14]
Apply the physical phase mesh of Lemma \ref{balancedPhaseMesh} to the centered input with the prescribed $M$. Balance means the branching counts at each level can be made equal by trimming to the lower end of its dyadic range. A requested radius between mesh levels can use the adjacent larger level at cost $\delta^{-O(1/M)}$.

[NEW a7002c312f94737ff]
A long adjacent ratio $d\leq\delta^e$ may be split at mesh ratios in $[d^{1-e'},d^{e'}]$. Every created logarithmic gap has length at least $ee'$ in units of $|\log\delta|$, bounding the number of splits by $J_0$. At step $j$ a coarse node qualifies if a choice of whole finer subtrees carrying $\delta^u$ of its leaves has inherited-mesh Katz--Tao error at most $\delta^{-\eta_{j+1}/4}$, or, in the Frostman variant, has lower Frostman errors at most this threshold in all retained intermediate groups. Split when qualifying nodes at a common interior radius carry $\delta^u$ of all leaves. This keeps at least $\delta^{2u}$ of them before balancing. For the new intermediate nodes, first keep a dyadic class of their selected fine-child loads by mass. Balance the selected tree bottom-up within dyadic branching classes, at subpower loss. At every previously installed level, the old nodes and the surviving nodes each have comparable leaf loads. The surviving node count is no larger than the old count, so the smallest surviving load is at least a constant times the global retained fraction of the largest old load. The same observation applies to the new middle level measured from the chosen dyadic class. Thus every affected relative test loses at most $\delta^{-O(u)}$ per split. In the Frostman variant the upper family inherits the relative test for the fine labels in its parent by assigning the comparable final loads to tested intermediate tubes; in the Katz--Tao variant the lower absolute test follows by restriction in the new parent chart. The errors fit the next tolerance and retention is $\delta^{O(J_0u)}$. Keeping whole fine shades after deleting initially lightly shaded labels preserves their density floor.

[NEW a9058d549da5e46be]
If all final gaps have ratio at least $\delta^e$, apply Lemma \ref{KTWSubMultiplicativeTubes} in the actual parent charts. It also multiplies the relative Frostman errors: for $n$ intermediate tubes of radius $r$ and $k$ fine children each, if $F_1,F_2$ are their relative errors then their absolute errors are $\sim F_1nr^2$ and $\sim F_2k(d/r)^2$ at fine radius $d$. Their product is $\sim F_1F_2nkd^2$, the Frostman normalization of the entire fine family. Balanced loads give the same bound up to the allowed subpower error. The next larger installed scale is within a factor $\delta^{-e}$ of every requested radius, so take $e$ small relative to the tolerance of Theorem \ref{WZThm52} or Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[NEW a06dace0d8297b9a7]
At a remaining long gap, discard the $\theta$ parents qualifying at any of its at most $M$ interior radii, costing at most $M\delta^u$ of the leaves. Choose one such gap by leaf count. Each retained $\tau$ node belongs to its unique intermediate mesh ancestor. Keeping whole $\tau$ subtrees forms exactly an allowed split, with the same charts and leaf count as in the qualification test. Thus the stated error failure holds for every such choice meeting the threshold. Outside this gap compose the installed tests from the root to $\theta$ and from $\tau$ to the fine scale. Balance and the per-split errors give $\delta^{-O(J_0\eta_j)}$ throughout. Choose the stopping losses backwards to reserve the gains at the next threshold and take $u$ smaller than the final tolerance.


### Operation 5: add `new:frostman-prism-estimates` (Lemma N2.3)

Submitter's reason (a hint, never evidence): The stated bounds.

New lemma, label `frostmanPrismEstimates`, printed as Lemma N2.3.

[NEW a37f288a7d3ab255a]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense essentially distinct family of bodies with John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

[NEW a9b8bbd8e4376e587]
Lemma \ref{frostmanCopyGain} gives the shape and augmentation bounds. Take the entering density exponent small enough to meet $A(s)$ on the augmented family in a fixed normalized ball. Its radius is comparable to $\delta$. Divide the resulting bound by the $O(F)$ copies, giving the arbitrary-error estimate $\gtrsim_\eps\delta^{s+\eps}/F$ for tubes.

[NEW a38fdee1849a75a8e]
The arbitrary-error bound is $\cE(0,s)$ because $1/F\sim m^{-1}N|T|$. The shape bound gives $\cE(\sigma,s+\sigma)$ for $0<\sigma\le2/3$. Apply Proposition \ref{EiffF}. For the John shapes of shortest dimension $a$, the $\cF$ bracket including $D$ is at most a fixed inverse power $a^{-C}$. Indeed $m\gtrsim1$, positive slab volumes are at least a constant times $a^3$, and $D\leq\sqrt N$. The population is polynomial in $1/a$: round John centers, axes and side lengths on a polynomial mesh, then use fixed-scale convex-body packing in each common John chart. In that chart all bodies lie in a fixed ball and have volume bounded below, so a fixed support-function net bounds the number of essentially distinct bodies. Since $b^\sigma\ge a^\sigma$, take $(C+1)\sigma<\eps/2$ and use the $\cF$ estimate at loss $\eps/2$. This proves the claimed prism bound.


### Operation 6: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): No proof use.

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 7: add `new:translated-tree` (Proposition N2.4)

Submitter's reason (a hint, never evidence): The stated bounds.

New proposition, label `factorizationProp`, printed as Proposition N2.4.

[NEW aa37ba2ced03140e2]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/10$, supply a nonempty family of $\delta/10$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW ad24f604da81446b4]
Choose $2/J<\eps/2$ and $\eta=6\eta_0$ for input exponent $\eta_0$. The requested $\delta$ cover has radius at most $\delta^{1-\eta_0}$ and at most $O(\delta^{-4\eta_0})$ children per parent by direction and intercept packing with bounded longitudinal repetition. Lemma \ref{KTWSubMultiplicativeTubes} gives $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\le\delta^{-\eta}$. Take the covers requested at $\delta^{j/J}$ with actual radii $\rho_j$, and add the sole root at $\rho_0=1$ and leaves at $\rho_J=\delta$. Consecutive ratios tend to zero and their reciprocals are at most $\delta^{-2/J}$.

[NEW a566ec7bfb6866fec]
Link each active node to a parent sharing one contained leaf; discard nodes with no descendants. A child lies in the parent enlarged by $O(\rho_j)$ because its unit endpoints differ from those of the shared leaf by $O(\rho_j)$. Select dyadic branching classes bottom-up by descendant mass. Branching at level $j$ is comparable to $k_j$ with $\prod_j k_j\gtrapprox_\delta\#\tubes$ and $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ by the convex test on the enlarged parent. Apply Lemma \ref{findingGoodRotationManyFamilies} at each level with radius parameter $\rho_{j-1}$ and maximum branching $M_j$. It gives $A_j=\lceil\rho_{j-1}^2/(M_j\rho_j^2)\rceil$ translations of length at most $\rho_{j-1}/4$. Each translated sibling multiset has $\sim A_jk_j$ members and $\CKT\lessapprox_\delta\delta^{-2\eta}$. Keep directions and unit lengths, contract midpoints by $1/10$ and use radii $C_0\rho_j$ (or $\delta/10$ at leaves). Images whose intersection diameter exceeds $1/2$ have original axes separated by at most $O(\rho_j)$ in angle and transverse position. A test box of volume $O(\rho_j^2)$ bounds conflict degree by $\lessapprox_\delta\delta^{-2\eta}$. Greedy thinning leaves between $\gtrapprox_\delta\delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ siblings. At each retained image use the original descendants with its accumulated shifts. Parent and child unit endpoints differ by $O(\rho_{j-1})$ after the added shift, including their longitudinal positions. Contracting midpoints preserves scale bounds on offsets; the child fits in the enlarged parent for large $C_0$ using $\rho_j/\rho_{j-1}=o(1)$. The shifts sum to less than one, so midpoint contraction and the unit length put the images in the unit ball for small $\delta$. Sibling separation and containment in separated ancestors make the levels partition the leaves. A test containing an image dilates tenfold to contain the original translated tube. The local convex bounds therefore multiply to $\CKT\lessapprox_\delta\delta^{-2J\eta}$ at the leaves. Each radius-$\rho_j$ parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ descendants, and counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global convex bound by normalized descendant capacity gives local Frostman convex error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. The radius mesh costs at most a fixed factor times $\delta^{-2/J}$. Leaves contain the contracted original translated tubes. The number of shifts is at most $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ by the bounds on $k_j$. Choose $\eta_0$ small relative to $\eps,J$.


### Operation 8: add `new:translation-average` (Lemma N2.5)

Submitter's reason (a hint, never evidence): The stated bounds.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N2.5.

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

[NEW a05563bcd1d015e98]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The midpoint must project onto the $a\times b$ face, so projected density $O(\rho^{-2})$ gives $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-c_0L}$. Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C\log(2/\delta)$ proves \eqref{favorableCKTBd}. Endpoint comparison through the translated child gives $O(1)$ contributing parents by phase packing. Sum their bounds.


### Operation 9: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): The stated bounds.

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


### Operation 10: patch `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): The stated bounds.

Removed by this operation (19 blocks):

[REMOVED b0717]
\begin{proof}
$\phantom{1}$\\
\noindent {\bf Step 1.}
Let $\eps_1$ be a small quantity to be chosen below.  Let $\tubes_1 = \{T\in\tubes\colon |Y(T)|\geq \frac{1}{2}\delta^{\eta}|T|\}$, and let $Y_1$ be the restriction of $Y$ to $\tubes_1$. Then $(\tubes_1,Y_1)_\delta$ is a $(1/2)$-refinement of $(\tubes,Y)_\delta$. Apply Proposition \ref{grainsDecompProp} to $E = \bigcup_{T\in\tubes_1}Y_1(T)$ with $\eps_1$ in place of $\eps$, and let $\mathcal{G}$ and $\{E_G\colon G\in\mathcal{G}\}$ be the output of that Proposition.

[REMOVED b0718]
For each $T\in\tubes_1$, there are at most $K_{\eps_1}\delta^{-\eps_1}(\#\mathcal{G})^{1/3}$ grains $G\in\mathcal{G}$ for which $T\cap E_G\neq\emptyset$. Define the set of ``significant'' grains
\[
\mathcal{G}_{T, \operatorname{sig}}=\big\{G\in\mathcal{G}\colon |T\cap E_G| \geq (\frac{1}{2}|Y_1(T)|)\big(K_{\eps_1}\delta^{-\eps_1}(\#\mathcal{G})^{1/3}\big)^{-1}\big\}.
\]
Then
\[
\Big| Y_1(T) \cap \bigsqcup_{G\in \mathcal{G}_{T, \operatorname{sig}}} E_G\Big| \geq \frac{1}{2}|Y_1(T)|.
\]

[REMOVED b0719]
Each set $Y_1(T)\cap E_G$ is contained in a sub-tube of length $\diam(T\cap E_G)$, and we have
\[
\delta^{\eta+\eps_1}K_{\eps_1}^{-1}(\#\mathcal{G})^{-1/3} \lesssim \diam(T\cap E_G)\leq K_{\eps_1}(\#\mathcal{G})^{-1/3}.
\]
The first inequality follows from the volume bound $|T\cap E_G|\gtrsim \delta^{\eta+\eps_1}|T|K_{\eps_1}^{-1} (\#\mathcal{G})^{-1/3}$, while the second follows from the diameter bound on $G$ coming from Proposition \ref{grainsDecompProp}.

[REMOVED b0720]
Define \begin{equation} \label{eq: rA5}
	 r = \kappa \delta^{\eta+\eps_1}K_{\eps_1}^{-1}(\#\mathcal{G})^{-1/3},
	\end{equation}  where $\kappa\sim 1$ is chosen so that each set $T\cap E_G$ has diameter at least $r$. Then for each grain $G\in\mathcal{G}_{T, \operatorname{sig}}$, we can choose a sub-tube $T_G\subset T$ of length $r$, so that
\begin{equation}\label{bigVolumeBdInsideTG}
|T_G\cap E_G| \gtrsim \delta^{\eta+\eps_1}K_{\eps_1}^{-2}|T\cap E_G| \gtrsim
\delta^{2\eta+2\eps_1}K_{\eps_1}^{-3}|T|(\#\mathcal{G})^{-1/3} \gtrsim \delta^{\eta + \eps_1}K_{\eps_1}^{-2} r|T|.
\end{equation}
Furthermore, we can choose these sub-tubes so that every pair of sub-tubes in the set $\{T_G\colon G\in \mathcal{G}_{T, \operatorname{sig}}\}$ either coincide or are interior-disjoint.

[REMOVED b0721]
Since the sets $\{E_G\}$ are disjoint, the volume bound \eqref{bigVolumeBdInsideTG} says that for each tube $T$, at most $\delta^{-\eta - \eps_1}K_{\eps_1}^{2}$ tubes from the set $\{T_G  \colon G\in \mathcal{G}_{T, \operatorname{sig}}\}$ can pairwise coincide (the sets $T_G$ are sub-tubes of $T$, as described previously). Thus for each $T\in\tubes_1$, we can select a set $Y_2(T)\subset Y_1(T)$ with the following properties:
\begin{itemize}
	\item
	\[
	|Y_2(T)|\gtrsim \delta^{2\eta+2\eps_1}K_{\eps_1}^{-4}|Y_1(T)|.
	\]
	(This follows from the first inequality in \eqref{bigVolumeBdInsideTG}, plus the fact that at most $\delta^{\eta + \eps_1}K_{\eps_1}^{-2}$ can coincide).
	\item There is a set $\{T^{(j)}\}$ of sub-tubes of $T$, each of length $r$. These tubes are $100r$ separated. Each of these sub-tubes $T^{(j)}$ intersects $Y_2(T)$, and for each sub-tube $T^{(j)}$ there is exactly one $G\in\mathcal{G}$ for which $Y_2(T)\cap T^{(j)}\cap E_G\neq\emptyset$.
\end{itemize}

[REMOVED b0722]
\medskip

[REMOVED b0723]
\noindent {\bf Step 2.}
In Step 1 we processed the tubes. In this step, we will process the grains in $\mathcal{G}$. Fix a grain $G$. Cover $G$ by boundedly overlapping balls $\{B_i\}$ of radius $2r$ (recall that $r$ was defined in Step 1).
We will select a $100r$-separated subset of $\{B_i\}$ (after re-indexing, we will denote this set by $\{B_i\}_{i=1}^M$ for some $M=M(G)\geq 1$) so that
\begin{equation}\label{sufficientMassPreservedInsideSmallerBalls}
\sum_{i=1}^M \sum_{T\in\tubes_1}|Y_2(T)\cap E_G\cap  B_i| \gtrsim \sum_{T\in\tubes_1}|Y_2(T)\cap E_G|.
\end{equation}
Since the balls are $100r$-separated, each sub-tube $T^{(j)}$ of length $r$ intersects at most one ball. Thus for each $T\in\tubes_1$ and each sub-tube $T^{(j)}$, there is at most one ball $B_i$ from the above collection for which $Y_2(T)\cap T^{(j)}\cap E_G \cap B_i\neq\emptyset$.

[REMOVED b0724]
We perform the above operation for each $G\in\mathcal{G}$. Let $\mathcal{G}'$ be the union of sets $\{B_i\cap G\colon i = 1,\ldots, M(G)\}$, as $G$ ranges over the grains in $\mathcal{G}$. For each $G'\in\mathcal{G}'$, define $E_{G'} = G'\cap E_G$, where $G\in\mathcal{G}$ is the (unique) grain that gave rise to $G'$. We have that the sets $\{E_{G'}\colon G'\in\mathcal{G}\}$ are disjoint.

[REMOVED b0725]
Define $Y_3(T) = Y_2(T)\cap \bigcup_{G'\in\mathcal{G}'}E_{G'}$. By \eqref{sufficientMassPreservedInsideSmallerBalls} we have that $(\tubes_1,Y_3)_\delta$ is a $\gtrsim 1$ refinement of $(\tubes_1,Y_2)_{\delta}$, which in turn is a $\gtrsim  \delta^{2\eta+2\eps_1}K_{\eps_1}^{-4}$ refinement of $(\tubes,Y)_\delta$. Furthermore, for each $T\in\tubes_1$ it is still the case that there is a set of $100r$-separated sub-tubes $\{T^{(j)}\}$, each of which has length $r$ and intersects $Y_3(T)$  (indeed, any sub-tubes $T^{(j)}$ from the previous collection that fail to intersect $Y_3(T)$ can be discarded), so that for each sub-tube $T^{(j)}$, there is exactly one $G'\in\mathcal{G}'$ with $T^{(j)}\cap E_{G'}\neq\emptyset$.

[REMOVED b0726]
\medskip

[REMOVED b0727]
\noindent {\bf Step 3.}
Let $\mu'\leq\mu$ and let $(\tubes_1,Y_4)_\delta$ be a $\gtrapprox_\delta1$ refinement  (we use $\gtrapprox_\delta$ to absorb the $K_{\eps_1}^{-4}$ factor) of $(\tubes_1,Y_3)_\delta$ with the property that $\#(\tubes_1)_{Y_4}(x)\sim\mu'$ for each $x\in\bigcup_{T\in\tubes_1}Y_4(T)$. Since $(\tubes_1,Y_4)_\delta$ is a $\approx_\delta \delta^{2\eta+2\eps_1}$ refinement of $(\tubes,Y)_\delta$, we have \begin{equation} \label{eq: mu'A5}
	\mu'\gtrapprox_\delta \delta^{2\eta+2\eps_1} \mu,
	\end{equation}  and hence $(\tubes_1,Y_4)_\delta$ is broad with error $\lessapprox_\delta \delta^{-3\eta-2\eps_1}$ and exponent $\beta$. We will select $\eta$ and $\eps_1$  sufficiently small, and $K$ sufficiently large so that $(\tubes_1,Y_4)_\delta$ is broad with error $\leq K\delta^{-\eps}$, and $\mu' \geq K^{-1}\delta^{\eps}\mu$ (c.f.~Conclusion (c) from Proposition \ref{grainsDecompBroad}).

[REMOVED b0728]
For each $G'\in\mathcal{G}'$, define $E'_{G'}=E_{G'}\cap\bigcup_{T\in\tubes_1}Y_4(T)$. After dyadic pigeonholing, we can select a set $\mathcal{G}''\subset\mathcal{G}'$ so that $|E'_{G'}|$ is the same (up to a factor of 2) for each $G'\in\mathcal{G}''$. For each $T\in\tubes_1$, define $Y_5(T) = Y_4(T)\cap\bigcup_{G''\in\mathcal{G}''}E'_{G''}$.

[REMOVED b0729]
Define $N = \#\mathcal{G}''$. Abusing notation, we will enumerate the elements of $\{E'_{G''}\colon G''\in\mathcal{G}''\}$ as $E_1,\ldots,E_N$.  Since $\#\tubes_Y(x)\sim \mu$ and   $K_{\eps_1}^{-1} \delta^{\eps_1} \frac{|E|}{\#\mathcal{G}} \leq |E_G|\leq K_{\eps_1} \delta^{-\eps_1} \frac{|E|}{\#\mathcal{G}}$ for each $G\in \mathcal{G}$ (the latter is true since $\mathcal{G}$ was the output of Proposition~\ref{grainsDecompProp}), we have
\begin{equation}\label{eq: lowerbdN}
\#\mathcal{G}\geq 	N=\#\mathcal{G}''\gtrapprox_{\delta} \delta^{2\eps_1} \#\mathcal{G}.
	\end{equation}

[REMOVED b0730]
Define $\tubes'=\tubes_1$ and $Y'(T) = Y_5(T)$. This choice of $(\tubes',Y')_\delta$ satisfies Conclusion (c) from Proposition \ref{grainsDecompBroad}.

[REMOVED b0731]
We have
\[
\bigcup_{T\in\tubes'}Y'(T) = \bigsqcup_{i=1}^N E_i,
\]
and if the constant $K=K(\eps_1)$ (recall that $\eps_1$ depends on $\eps$) is chosen sufficiently large, then for for each index $i=1,\ldots,N$ we have
\[
N^{-1}\Big|\bigcup_{T\in\tubes}Y(T)\Big|\lessapprox_\delta N^{-1}\Big|\bigcup_{T\in\tubes'}Y'(T)\Big| \lesssim |E_i| \leq K \delta (\operatorname{diam}(E_i))^2,
\]
where the final inequality is Corollary \ref{wonkewCor}. Thus we have established Conclusion (b) from Proposition \ref{grainsDecompBroad}. Recall that for each $T\in\tubes'$, we have a set $\{T^{(j)}\}$ of tube-segments, each of which has length $r$. These segments are $100r$-separated. Discarding segments if necessary, we may suppose that each tube segment $T^{(j)}$ intersects $Y'(T)$. It is still the case that for each surviving tube segments, there is exactly one index $i$ so that $Y'(T)\cap T^{(j)}\cap E_i\neq\emptyset$. This establishes Conclusions (d.i) and (d.ii).

[REMOVED b0732]
\medskip

[REMOVED b0733]
\noindent {\bf Step 4.}
It remains to establish Conclusion (a) from Proposition \ref{grainsDecompBroad}. We begin with Conclusion (a.i), i.e.~we must show that $N$ satisfies Inequality \eqref{boundOnN}.  In Step 3 we established Conclusion (d.ii). Combining this with \eqref{eq: rA5} and  \eqref{eq: lowerbdN}, we conclude that for each $T\in\tubes$, there are  $\lessapprox_{\delta}  \delta^{-2\eps_1}N^{1/3}$ indices $i$ for which $Y'(T)\cap E_i\neq\emptyset$. Thus by pigeonholing, there is an index $i$ so that
\[
\{\#T\in\tubes\colon Y'(T)\cap E_i\neq\emptyset\} \lessapprox_{\delta}  \delta^{-2\eps_1}N^{-2/3}(\#\tubes).
\]
Fix this index $i$, and denote the above set by $\tubes_i$.  We have
\begin{equation}\label{estimateNuMeasure}
\nu\big( \{(x,T,T')\in E_i \times \tubes_i^2\colon x \in Y'(T)\cap Y'(T'),\ \angle(\operatorname{dir}(T),\operatorname{dir}(T))\gtrapprox_\delta \delta^{ ( 3\eta+2\eps_1)/\beta}\big\} \lessapprox_{\delta}  \delta^{3-(3\eta+2\eps_1)/\beta}(\#\tubes_i)^2,
\end{equation}
where $\nu$ denotes the product of Lebesgue measure on $E_i$ with counting measure on $\tubes_i^2$. The above inequality is justified by the observation that for each pair $T,T'\in\tubes_i$ with $\angle(\operatorname{dir}(T),\operatorname{dir}(T'))\geq \delta^{( 3\eta+2\eps_1)/\beta}$, we have $|T\cap T'|\lesssim \delta^{3-( 3\eta+2\eps_1)/\beta}$.

[REMOVED b0734]
On the other hand, we have $|E_i| \gtrapprox_\delta  \delta^{\eps_1}N^{-1}\big(\mu^{-1}\delta^2(\#\tubes)\big)$, and since $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta \delta^{-( 3\eta+2\eps_1)}$, we have that for each $x\in E_i$ there are $\gtrsim (\mu')^2$ pairs $T,T'\in\tubes_i$ so that $(x,T,T')$ is in the above set. We conclude that by \eqref{eq: mu'A5},
\begin{equation*}
\begin{split}
\mu\delta^{2+ 6\eta+4\eps_1}N^{-1}(\#\tubes) &\lessapprox_\delta  (\mu')^2 \cdot\Big( \delta^{4\eta+2\eps_1}N^{-1}\mu'^{-1}\delta^2(\#\tubes)\Big) \lesssim \textrm{LHS}\ \eqref{estimateNuMeasure}\\
& \lesssim \textrm{RHS}\ \eqref{estimateNuMeasure} = \delta^{-(3\eta+2\eps_1)/\beta+3} (\#\tubes_i)^2 \lesssim K_{\eps_1}^2 \delta^{-(3\eta+2\eps_1)/\beta -4\eps_1+3}N^{-4/3}(\#\tubes)^2.
\end{split}
\end{equation*}
Re-arranging, we have
\[
N^{1/3} \lessapprox_\delta K_{\eps_1}^2 \mu^{-1}\delta^{-(3\eta+2\eps_1)/\beta - 6\eta- 8\eps_1+1}(\#\tubes).
\]
The claimed bound on $N$ now follows by selecting $3\eta+2\eps_1<\eps \beta/20$, and choosing $K$ appropriately.

[REMOVED b0735]
Finally,  Conclusion (a.ii) follows from the definition of $r$ and \eqref{eq: lowerbdN}.
\end{proof}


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

[NEW a358285a88eb71fe1]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$ and call its shifts $\mathcal A$. Each output tube $R$ contains $A(T)/10$ for some $A\in\mathcal A$. Use $A(Y(T))/10$ as its shade $\tilde Y(R)$. Its volume is $10^{-3}|Y(T)|\gtrsim \delta^{2\eta}|R|$. For the theorem tolerance $\eta_W$, take $2\eta<\eta_W$. Then at radius $d=\delta/10$ the shades have density at least $d^{\eta_W}$ and the error $O_e(\delta^{-e})$ is at most $d^{-\eta_W}$ for small $\delta$.

[NEW a98d25abc6ab54e0b]
Since these shades lie in the contracted shifted unions,
\begin{equation*}
 \kappa\delta^{\eps/2}\le\Big|\bigcup_R\tilde Y(R)\Big|\le10^{-3}\#\mathcal A\Big|\bigcup_TY(T)\Big|.
\end{equation*}
Now $\#\mathcal A(\#\tubes)|T|\lesssim_e\delta^{-e}$. Hence \eqref{katzTaoEveryScaleStickyKakeyaIneq} holds since $\eps/2+e<\eps$. At bounded-below $\delta$ use one shade and packing.


### `grainsDecompBroad` (Lemma A.5) after this entry, in full

[b0716]
\begin{lem}\label{grainsDecompBroad}
Let $\eps,\beta>0$. Then there exists $K,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ (and exponent $\beta$). Suppose there is a number $\mu$ so that $\#\tubes_Y(x)\in[\mu,2\mu)$ for all $x\in\bigcup_{T\in\tubes}Y(T)$. Then there exists the following:
\begin{itemize}
	\item A $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A partition $E = E_1\sqcup \ldots E_N$ of $\bigcup_{\tubes}Y'(T)$.
\end{itemize}
These objects have the following properties:
\begin{itemize}
	\item[(a)]
	\begin{itemize}
		\item[(i)]
	\begin{equation}\label{boundOnN}
		1\leq N\leq K\delta^{-\eps} \big(\delta \mu^{-1}\ \#\tubes\big)^3.
	\end{equation}
	\item [(ii)] $r\geq K^{-1}\delta^{\eps}N^{-1/3}$.
\end{itemize}

	\item[(b)] Each set $E_i$ has diameter at most $2r$, and volume
	\begin{equation}\label{upperLowerBdVolumeEi}
		K^{-1} N^{-1} \delta^{\eps} \Big| \bigcup_{T\in\tubes}Y(T)\Big| \leq |E_i| \leq K \delta \big(\operatorname{diam}(E_i)\big)^2.
	\end{equation}
	\item[(c)]  $(\tubes',Y')_\delta$ is broad with error $K\delta^{-\eps}$ (and exponent $\beta$), and $\#\tubes'_{Y'}(x)\geq K^{-1}\delta^\eps\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
	\item[(d)] For each $T\in\tubes'$,  there exists a set $\{T^{(j)}\}$ of pairwise $100r$-separated tube segments $T^{(j)}\subset T$, each of length $r$. This set has the following properties:
	\begin{itemize}

	\item[(i)] Each segment $T^{(j)}$ intersects $Y'(T)$, and $Y'(T)\subset \bigsqcup T^{(j)}$.

	\item[(ii)] If $T^{(j)}$ is a tube-segment, then $T^{(j)}\cap Y'(T)$ intersects exactly one set $E_i$.
\end{itemize}

\end{itemize}
\end{lem}

[NEW af9b387a439e9fc8c]
Write $U$ for the original shaded union, $n=\#\tubes$ and $M$ for its incidence volume, so $M\sim\mu|U|\gtrsim\delta^{2+\eta}n$. At bounded scales use one part and each whole tube as its own segment, taking $K$ large. Below take $p=\eta>0$ so small in terms of $\eps,\beta$ that all the fixed multiples of $p$ in the exponents below are less than $\eps$. Apply Proposition \ref{grainsDecompProp} at loss $p$ to an open enlargement of $U$ in the unit ball with excess below $(4K_p)^{-1}\delta^p|U|$. For the $H$ resulting pieces set $r=\max(2\delta,H^{-1/3})\sim H^{-1/3}$ by thickness. At least half the pieces meet $U$ in volume $\gtrsim\delta^p|U|/H$. The total tube-piece count is $O(\delta^{-p}nH^{1/3})$, so one such piece meets $O(\delta^{-p}nH^{-2/3})$ tubes. Broadness gives $\gtrsim\mu^2$ pairs through every occupied point at angle at least $\delta^{2p/\beta}$. Each pair overlaps by $O(\delta^{3-2p/\beta})$. Comparing pair incidence on this piece with the sum of pair overlaps yields $H^{1/3}\lesssim\delta^{1-(4+2/\beta)p}n/\mu$.

[NEW a02bbfd0d9581c1b6]
Cut each piece on a grid of side $r/100$, giving a bounded number of labels per piece. A tube--cube pair of captured mass $m$ and label count $j$ keeps its maximal label of mass at least $m/j$. Since $\sum m\gtrsim\delta^pM$, $m\lesssim\delta^2r$, and $\sum j\lesssim\delta^{-p}n/r$, Cauchy--Schwarz gives $\sum m/j\gtrsim\delta^{4p}M$. Keep a grid color by mass with cubes at distance greater than $200r$. Assign each surviving shade in a cube to a length-$r$ segment of its tube. The longitudinal interval of the cube can be covered by such a segment, using the end segment if necessary. These segments are $100r$-separated.

[NEW a250948523e2a91bc]
Peel points below $c_1\delta^{4p}\mu$ and tube-part incidences below $\delta^{6p}\delta^2r$. The former losses sum to at most $c_1\delta^{4p}\mu|U|$. There are $O(n/r)$ selected incidences, so the latter cost $O(\delta^{6p}\delta^2n)=O(\delta^{5p}M)$. Thus the stable refinement has mass $\gtrsim\delta^{4p}M$, indicated lower multiplicity, and the surviving broadness and one-label geometry.

[NEW a94020429e30ae044]
Theorem \ref{WonkewThm} on a ball of radius comparable to a part diameter gives its volume upper bound. Parts of diameter below $\delta$ satisfy the same bound by the ball volume. Choose a dyadic volume class of parts retaining a subpower share of the union, discarding first volumes below a sufficiently small power of $\delta$ times $|U|$, using the polynomial bound on $H$. This keeps entire point lists, so it preserves the broadness, multiplicity and segment conditions. Since point count is bounded above by $2\mu$, the remaining volume is $\gtrapprox_\delta\delta^{4p}|U|$, with comparable part volumes giving the asserted lower bound. For the number $N$ of retained parts we have $N\lesssim H$ and $N\gtrapprox_\delta\delta^{4p}|U|/(\delta r^2)$. The first pair estimate and the incidence lower bound give $r|U|/\delta\gtrsim\delta^{(5+2/\beta)p}$. Hence $Nr^3\gtrapprox_\delta\delta^{(9+2/\beta)p}$, which yields the asserted comparison of $r$ with $N^{-1/3}$. The upper bound on $N$ follows from that on $H$.


## Obligations

### O-proof:new:occupied-frostman-profile

Is the proof of the new unit `new:occupied-frostman-profile` (operation above) a complete and correct proof of its statement?

### O-proof:new:convex-gaps

Is the proof of the new unit `new:convex-gaps` (operation above) a complete and correct proof of its statement?

### O-proof:new:frostman-prism-estimates

Is the proof of the new unit `new:frostman-prism-estimates` (operation above) a complete and correct proof of its statement?

### O-proof:new:translated-tree

Is the proof of the new unit `new:translated-tree` (operation above) a complete and correct proof of its statement?

### O-proof:new:translation-average

Is the proof of the new unit `new:translation-average` (operation above) a complete and correct proof of its statement?

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecompBroad

Is the proof of `grainsDecompBroad` printed above under "after this entry, in full" a complete and correct proof of its statement?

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

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a03a408eb5340b94a of `new:translation-average`. Does the passage still hold, read with the new text in place of the old?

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

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

`assignedConvexFactoring` is defined in block aa3740ed123f7c499 of `new:owned-ellipsoid-factors` (Proposition N1.7), statement:

[aa3740ed123f7c499]
\label{factoringConvexSetsProp}
Let $\mathcal U$ be a nonempty finite set of $N$ congruent convex bodies in the unit ball of $\mathbb R^3$, each containing a ball of radius $\delta>0$, and write $v$ for their common volume. Use $K=100^3e^{100\sqrt{\log(N/\delta)}}$. There are a subfamily $\mathcal U'$ and a congruent convex cover $\mathcal W$ with the following properties.
\begin{enumerate}[i)]
\item $\#\mathcal U'\ge N/K$.
\item The cover is $K$-balanced and $K$-almost partitioning, and
\[
\label{lotsOfUinW}
\#\mathcal U'[W]\ge K^{-1}\CKT(\mathcal U')|W|/v\qquad(W\in\mathcal W).
\]
\item The cover factors from above for the Katz--Tao convex test with error $K$.
\item The cover factors from below for the Frostman convex test with error $K$.
\end{enumerate}
\label{assignedConvexFactoring} One can choose congruent rectangular factors in a fixed ball and an assignment of each retained whole label to a containing factor. The assigned counts are $K$-balanced and meet the minimum load in (ii); the assigned families have normalized Frostman error at most $K$.
If $\CFC(\mathcal U)=1$ one may take the unit ball as the only factor, and if $\CKT(\mathcal U)=1$ one may take $\mathcal W=\mathcal U'=\mathcal U$.

`balancedPhaseMesh` is defined in block a2ef5f51072016310 of `new:centered-phase-mesh` (Lemma N1.2), statement:

[a2ef5f51072016310]
\label{centeredTubeModels}
\label{balancedPhaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors and the Frostman slab error increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`frostmanCopyGain` is defined in block ab1576f481eb2ebeb of `new:frostman-copy-gain` (Lemma N1.9), statement:

[ab1576f481eb2ebeb]
\label{frostmanCopyGain}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume.

`grainsDecompProp` is defined in block b0713 of `grainsDecompProp` (Proposition A.4), statement:

[b0713]
\begin{prop}\label{grainsDecompProp}
Let $\eps>0$. Then there exists $K_\eps>0$ so that the following holds. Let $E\subset B(0,1)\subset\RR^3$ be open. Then there exists
\begin{itemize}
	\item A set $\mathcal{G}$ of semi-algebraic grains of thickness $100\delta$, each of which has diameter $\leq K_\eps (\#\mathcal{G})^{-1/3}$ and is defined by a polynomial of degree at most $K_\eps$.

	\item For each $G \in\mathcal{G}$, a set $E_G \subset E\cap G$. The sets $\{  E_G \colon G\in\mathcal{G}\}$ are disjoint.
\end{itemize}
Furthermore, we have
	\[
		\sum_{G\in\mathcal{G}}|E_G| \geq K_\eps^{-1} \delta^\eps |E|,
	\]
	and for each $G\in\mathcal{G}$ we have
	\[
		K_\eps^{-1} \delta^\eps\frac{|E|}{\#\mathcal{G}}\leq |E_G| \leq K_\eps \delta^{-\eps}\frac{|E|}{\#\mathcal{G}}.
	\]
Finally, for every $\delta$ tube $T$, we have
\begin{equation}\label{countNumberOfEGintersectT}
\#\{G\in\mathcal{G}\colon T\cap E_G\neq\emptyset\} \leq K_\eps \delta^{-\eps}(\#\mathcal{G})^{1/3}.
\end{equation}
\end{prop}

`inducedFrostmanShade` is defined in block adf64b8ba4af120d5 of `new:induced-shades` (Lemma N1.8), statement:

[adf64b8ba4af120d5]
\label{inducedFrostmanShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundDensityProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}
