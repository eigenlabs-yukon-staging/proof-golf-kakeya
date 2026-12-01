# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Indexed prism transfer with rectangular anchor tests
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 5620d26a62d014b7358317b8f4f53a712390d47b60885229c3cff7a8ecf5f374 (depth 1), 4634 lines, 86 pages
- resulting state: b32e6a144d2972fdfaec5cf08deb1d23edf0e25752834f02e2739a487e626505 (depth 2), 4408 lines, 82 pages
- cut: 226 lines (an entry must cut at least 54, one page)
- obligations: 15

## Operations

### Operation 1: remove `new:assigned-factors` (Proposition N1.5)

Submitter's reason (a hint, never evidence): The retained applications only need assignments of indexed round tubes.

Removed: the statement below and its 4 proof blocks (45 lines).

[REMOVED a1e085a07c05d82c9]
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
For any fixed $C>1$, the rectangular option may retain a $c_C$ fraction of its owned labels on factors with no containment $V\subset CW$ for distinct factors, with dilation about the box center. If a convex body $R$ contains the entering labels, every rectangular factor lies in a fixed John dilation of $R$.
If $\CFC(\mathcal U)=1$ one may take the unit ball as the only factor, and if $\CKT(\mathcal U)=1$ one may take $\mathcal W=\mathcal U'=\mathcal U$.


### Operation 2: add `new:owned-round-factors` (Proposition N2.1)

Submitter's reason (a hint, never evidence): Only the round-tube applications need this auxiliary factorization. A unit segment fixes the long John width, and ownership directly supplies the upper and local relative convex tests.

New proposition, label `assignedFactoring`, printed as Proposition N2.1.

[NEW a00671d15d5393407]
\label{assignedFactoring}
For a nonempty indexed family of $N$ round $\delta$-tubes of common volume $v$ in the unit ball, put $K=C(1+\log(N/\delta))^3$ for a dimensional $C$. A refinement $\tubes'$ of at least $N/K$ labels has a cover by congruent rectangles $\mathcal W$ of long width comparable to one, with each whole label assigned to a containing rectangle. The owned loads are $K$-balanced and at least $K^{-1}\CKT(\tubes')|W|/v$. The cover has absolute convex error at most $K$ and the owned groups have relative convex error at most $K$ in their factor charts. The rectangles stay in a fixed John dilate of any convex body $R$ containing the input.

[NEW ae3765779e706cad9]
For rectangles successively peel hulls maximizing remaining tube volume divided by hull volume. Since each has length comparable to one, pigeonhole just the two short John widths and decreasing maximizing density, all dyadically. The density lies in $[1,N]$, so the selected class owns at least a fraction $1/O((1+\log(N/\delta))^3)$ of the labels. At its first removal the remaining labels have absolute error at most $m$, twice the bottom of the density class. Enclose the hulls in equal-size John rectangles of common volume $w$, each a fixed dilation enlargement of its hull and hence lying in a fixed John dilate of $R$. Each owns $\gtrsim mw/v$ labels. Merge coincident rectangles. The ownership graph has disjoint label groups and $O(N_1v/(mw))$ boxes for $N_1$ owned labels. Lemma \ref{graphRefinementLemma} retains half its edges with every surviving box owning $\gtrsim mw/v$ labels. All loads are also at most $mw/v$ by the entering upper test, and $\CKT(\tubes')\le m$. A test containing rectangles counts their disjoint loads and gives their absolute bound. Inside one rectangle the same test divided by its owned load in John coordinates gives the relative bound.


### Operation 3: add `new:translated-tree` (Proposition N2.2)

Submitter's reason (a hint, never evidence): Supply the stated result.

New proposition, label `factorizationProp`, printed as Proposition N2.2.

[NEW a420220fc6deb82af]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/1000$, supply a nonempty family of $\delta/1000$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW a96914d704f696079]
Let $\eta_0$ be the input error exponent. Center the models by Lemma \ref{centeredModels} and take its balanced mesh $r_j\sim\delta^{j/J}$ with $2/J<\eps/2$. At any mesh level assign each representative through a fine descendant to an original covering tube of radius $r_j\lesssim q\lesssim r_j\delta^{-\eta_0}$. A cover owns $O((q/r_j)^4)$ representatives by phase packing. The assigned covers of a convex test fit its John box padded by $O(q)$ in the short directions and a fixed factor axially, by endpoint comparison after undoing the fixed contraction. The volume ratio is $O((q/r_j)^2)$, so the canonical absolute tests cost $O(\delta^{-5\eta_0})$, including at the fine radius. Put $\eta=6\eta_0$.

[NEW a5189f72f8bc15a9f]
Write $k_j$ for the common branching up to constants. A parent test gives $k_j\lesssim\delta^{-\eta}(r_{j-1}/r_j)^2$. Simultaneously translate sibling lists by Lemma \ref{findingGoodRotationManyFamilies} at loss $\eta$, using $A_j=\lceil r_{j-1}^2/(M_jr_j^2)\rceil$ shifts for maximum load $M_j\sim k_j$. Recenter axes after translation. This costs only constant factors in convex tests, by padding axially, so their absolute error is $\lessapprox_\delta\delta^{-2\eta}$. For large fixed $C_0$, select a phase color with separation greater than $100C_0r_j$ at each list. The convex test of an $O(r_j)$ phase cluster bounds conflicts by $\lessapprox_\delta\delta^{-2\eta}$. The surviving sibling counts are at least $\gtrapprox_\delta\delta^{2\eta}(r_{j-1}/r_j)^2$ and at most $\lessapprox_\delta\delta^{-\eta}(r_{j-1}/r_j)^2$.

[NEW a580f55af95f30367]
Use radius $C_0r_j$ at intermediate nodes and the fine model radius at leaves. Shifts along a path sum to less than $1/2$, so the centered output models lie in the unit ball and the fine models contain the contracted original translated segments with their radius neighborhoods. A child differs from its parent by $O(r_{j-1})$ in phase, so large fixed $C_0$ gives containment. The larger separation of distinct parents also separates their child lists. Transfer the absolute sibling tests by fixed padding to these larger models. Lemma \ref{KTWSubMultiplicativeTubes} bounds the local fine absolute tests by $\lessapprox_\delta\delta^{-2J\eta}$. The lower branching bounds give local populations at least $\gtrapprox_\delta\delta^{2J\eta}$ times normalized radius capacity, and balance costs $\lessapprox_\delta\delta^{-3J\eta}$. This gives the local Frostman tests at every mesh level, and the mesh misses any radius by at most $O(\delta^{-2/J})$. The copy count $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ follows by multiplying the upper population bounds and the original balanced branching. Take $\eta_0$ small relative to $\eps,J$.


### Operation 4: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 5: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): The new factorization supplies containing models for contracted shades rather than exact isometric copies. Carry out the full shading, tolerance, and volume comparisons for that different output.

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


### Operation 6: add `new:translate` (Lemma N2.3)

Submitter's reason (a hint, never evidence): Supply the stated result.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N2.3.

[NEW a03a408eb5340b94a]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M\ge1$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation} If the lists partition $\tubes$ under essentially distinct $\rho$ parents, for each parent $R$,
\begin{equation}\label{favorableCKTBdInsideRho}\CKT((\bigsqcup_A A(\tubes))[N_{3\rho}(R)])\lesssim_\eps\delta^{-\eps}\CKT(\tubes).\end{equation}

[NEW a05563bcd1d015e98]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The midpoint must project onto the $a\times b$ face, so projected density $O(\rho^{-2})$ gives $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-c_0L}$. Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C\log(2/\delta)$ proves \eqref{favorableCKTBd}. Endpoint comparison through the translated child gives $O(1)$ contributing parents by phase packing. Sum their bounds.


### Operation 7: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 8: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 9: add `new:profile` (Proposition N2.4)

Submitter's reason (a hint, never evidence): Use all indexed local tubelets and pass their actual ownership pairs to the coarse ancestry estimate.

New proposition, label `profile`, printed as Proposition N2.4.

[NEW adcc213bb7d3db275]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. Suppose for every $\theta>0$ some $h',\eta'>0$ give volume $\gtrsim\delta^{s-h'}/F$ for $\delta^{\eta'}$-dense unit tubes when $\max(F,M)\geq\delta^{-\theta}$. Here $F,M$ are the relative and absolute convex errors. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.

[NEW a76731e71e9bacc4a]
Write $N=\#\tubes$, $U=\bigcup_TY(T)$, $\lambda_0=\delta^\eta$, and $R=\delta^\nu$. Choose $\eps_0$ below the eventual gain. Use the balanced mesh of Lemma \ref{phaseMesh}, rebalanced after half-incidence cuts. Keep a separated color of spatial $R$-cells by fine incidence. In each retained $R$-cell $B$ use a fixed contraction in the $R$ chart and extend the incident axes to centered unit models of common radius comparable to $\delta/R$. Carry the corresponding local shades and keep indices even for coincident models. Discard model shades below density $\lambda_0^2$, costing $O(\lambda_0^2N\delta^2)$ since each fine tube meets $O(1/R)$ cells.

[NEW a83c2926e47182f1d]
Produce rectangular factors $V$ for the indexed models in each dilated cell by the rectangular option of Proposition \ref{assignedFactoring}. Keep a common dyadic range of physical widths $a,b$ across cells by owned count. The models are their own indexed round hosts. Lemma \ref{prismProduct} in each cell gives $|U\cap B|\gtrapprox_\delta\delta^{\eps_0}(\delta b/(Ra))^s\sum_{V\text{ in the cell}}|V|$, since the inverse outer relative error is at least a subpower multiple of the normalized total volume of boxes, and the inner and host errors are subpower with the indicated density floor. Take $\eta$ sufficiently small for this loss. Sum over the retained cells $B$. Before the factorization the model labels carried $\gtrapprox_\delta\lambda_0 N/R$ original pairs, by the entering incidence and per-pair capacity $O(R\delta^2)$. The subsequent selections  keep a subpower fraction by count.

[NEW abbe89675331240c1]
Put $q=b/R$. Work at the nearest suitably larger mesh scales to $a$ and $q$; all constants and volume errors below can be absorbed by taking the logarithmic mesh sufficiently fine. Use the balanced ancestry of the profile input. Axes in $V$ meet a common $O(b)$ ball and have angular spread $O(q)$, so their global endpoint phases differ by $O(b+q)=O(q)$. Packing gives $O(1)$ $q$ parents per box. In each $q$ group shade the actual $a$ parents by their radius-$a$ sections of axial length comparable to $R$ near the assigned boxes. An original short piece inside $V$ has a comparable core on the common tubelet axis, and the $a$ parent differs by $O(a)$ there by true endpoint comparisons. Thus each such section lies in a fixed enlargement of $V$, with the fixed or mesh-width enlargement of its short side allowed. On any one $a$ parent the sections from separated $R$ cells have bounded overlap. Dividing the fine pair count by the balanced fine load gives $\gtrapprox_\delta\lambda_0 N_a/R$ distinct $a$-parent--cell pairs. Since each parent meets $O(1/R)$ cells, the sections give average shade density $\gtrapprox_\delta\lambda_0$. Keep $q$ parents above half that mean, a $\gtrapprox_\delta\lambda_0$ fraction by balance. Write $D_v=N_vv^2$ with $N_v=\#\tubes_v$ for $v=a,q$. In a normalized $q$ parent $P$, let $F_P,M_P$ be the relative and absolute convex errors of the retained $a$ family. Balanced global inheritance gives $F_P\lessapprox_\delta F_0 D_q$, while the balanced entering load gives $F_P\lessapprox_\delta \delta^{-O(\eta)} M_P D_q/D_a$. The ratio $a/q\lesssim R$ is at most $\delta^{\nu/2}$ after rounding. If either error exceeds $\delta^{-\xi/4}$, use the prescribed large-error gain to get local relative volume $\gtrapprox_\delta\delta^{-h}(a/q)^s/(F_0 D_q)$. Otherwise $\max(D_a,D_q)\ge\delta^{-\xi}$ implies $F_P\lessapprox_\delta\delta^{\xi/2}F_0D_q$ by the two comparisons and $F_0\gtrsim1$, so $A(s)$ gives the same bound at smaller $h$. Here $\delta\lesssim a/q\le\delta^{\nu/2}$ transfers the density, error thresholds and gain. Sum with weights $q^2$ over the retained fraction of $q$ parents and absorb $\lambda_0/F_0$ into the gain. The assigned boxes, enlarged by the mesh-width factors, contain the coarse shades just counted, and a box is charged in only boundedly many $q$ parents. Therefore if either $a$ or $q$ is in the intermediate range, $\sum_V|V|\gtrapprox_\delta\delta^{-h}(a/q)^s$ for some $h>0$. If neither is in the range, then $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$, because always $a\lesssim R$ and $q\gtrsim\delta/R$. All original fine labels incident to a given box are contained in a test of dimensions $O(a/R),O(b/R),O(1)$ by prolonging their short axes. Its volume is $O(|V|/R^3)$. The global Frostman test bounds this box's label count by $O(F_0N|V|/R^3)$. The $\gtrapprox_\delta\lambda_0 N/R$ pairs then give $\sum_V|V|\gtrapprox_\delta\lambda_0R^2/F_0$. In the first case multiply by $\delta^{\eps_0}(\delta q/a)^s$; the loss $\eps_0$ is below the fixed gain. In the other case the resulting volume is at least $\gtrapprox_\delta\delta^{\nu(s+2)+\eps_0}\lambda_0/F_0$. Since $\nu=s/(20(1+s))$, this again gains over $\delta^s$. Take $h$ below both fixed gains and the entering tolerances sufficiently small.


### Operation 10: add `new:prism-bound` (Lemma N2.5)

Submitter's reason (a hint, never evidence): Use exact rectangular enclosures for the local transverse filling test and rescale only the normal when the incident lists are flat. Use one global resolution for the volume losses.

New lemma, label `prismBound`, printed as Lemma N2.5.

[NEW a3065a87dcbca48ae]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$ suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}/F$ on nonempty $\delta^\eta$-dense tube families of arbitrary relative convex Frostman error $F$. Under $A(s)$, fix $C>0$. For each $\eps>0$ and suitably small $\eta>0$, an indexed nonempty $\Delta^\eta$-dense family of at most $\Delta^{-C}$ affine round tubes or boxes of John dimensions $a,b,1$ in a fixed ball, $0<\Delta\lesssim a\le b\lesssim1$, has shaded volume $\gtrsim\Delta^\eps b^s/F$ at arbitrary relative convex error $F$.

[NEW a904f8afb0e02ce71]
For bounded-below $\Delta$ one average shade suffices. Set $\theta=\Delta^t$ with $t$ small. In bounded depth-$j$ charts enclose the actual bodies in common rectangles of widths comparable to $a_j=a\theta^{-j},b,1$. Carry each label shade and regularize it on its rectangular enclosure by Lemma \ref{everySetHasARegularShadingLem}. Before regularizing and after taking reference shades, discard densities below $\Delta^{2\eta}$. Each such discard costs $O_t(\Delta^{2\eta})$ of the entering total label volume.

[NEW a8321127a987c353d]
Stop if the enclosing width ratio is at least $\theta/100$; one shade has density $\gtrsim_t\Delta^{2\eta}\theta$ in its $b$-neighborhood. Also stop if half the incidence sees a partner normal at angle at least $\theta$. In unit coordinates of a reference $b$-cube the anchors lie in thickness $d=a_j/b$. Keep a $\gtrsim\theta^2$ share in one partner-normal cap of radius $c\theta$. For retained mass $M$, Fubini along the tangential projection of the cap center gives $\gtrsim M/d^2$ anchors spaced by $d$ on one line. In a unit ball about an anchor the rectangular partner contains one-sided edge intervals giving volume $\gtrsim d$. Its regular shade has volume $\gtrapprox_\Delta\Delta^{2\eta}d$ there, in a padded $d\times1\times1$ slab. A test of $j$ slabs has volume $\gtrsim jd\theta$: use one whole slab and the hull of a face with the transverse anchor span. Lemma \ref{cordobaLem} gives union volume $\gtrapprox_\Delta\Delta^{4\eta}\theta M/d$. Summing over boundedly overlapping enlarged cubes yields neighborhood density $\gtrapprox_\Delta\Delta^{O(t+\eta)}$ in $N_{Cb}$ of each retained reference.

[NEW a058a1845a1ae52e8]
Otherwise the unflagged anchors have pointwise normal diameter at most $2\theta$ by the triangle inequality. Finite shifted grids for the normal projection matrices put each such list in one cell of diameter $O(\theta)$ in at least one grid. Keep one grid by incidence and retain lists in single cells; their shaded unions are disjoint across cells. Each body has normal extent $O_t(\theta)$ in its bin, so one shifted strip residue of width $O_t(\theta)$ retains a constant incidence share in disjoint strips containing their whole labels. In the strip rescale that normal by $\theta^{-1}$ and translate its offset to zero. This chart remains bounded. On every plane whose normal is in the bin the map and its inverse restricted to the image have bounded norm, since the component along the representative normal is $O(\theta)$ on that plane. The transformed thickness is $O_t(a_j/\theta)=O_t(b)$, so the two long widths stay comparable to $b,1$. The determinant scales volume by $\theta^{-1}$, giving shortest width comparable to $a_{j+1}$. The constants accumulated at at most $O(1/t)$ steps are harmless, and retained incidence in original units is at least a logarithmic fraction of the input, less the discarded $O_t(\Delta^{2\eta})$ share of original label volume per step.

[NEW ae41d36376a0c1a28]
In each terminal chart with Jacobian $J$, contract by a fixed factor and enclose the reference neighborhoods in padded unit round models at radius comparable to $b$. Assign each model to a representative from a maximal essentially distinct subfamily. For a half-overlap apply Lemma \ref{ellipsoidLem} to the representative’s three John-coordinate strips. Their fixed enlargements contain the assigned model. Keep a dyadic class representing $n$ original labels with common load. Each representative carries its own actual neighborhood shade. A convex test counts the assigned originals inside a fixed dilation pulled back to the original chart, giving relative error $\lesssim_t FN/(Jn)$. If $b\le \Delta^{\eps/16}$, use $A(s)$ at loss $\eps/4$ with $t,\eta$ below its density tolerance on this range. For larger $b$ a single representative shade suffices by $b^2\ge \Delta^{\eps/8}$ and the relative error bounded below. Divide the volume by $J$ to obtain $\gtrapprox_\Delta \Delta^{\eps/2}b^s n/(FN)$. The disjoint terminal unions and the surviving reference count give the result.


### Operation 11: add `new:rectangular-product` (Lemma N2.6)

Submitter's reason (a hint, never evidence): Test indexed widened hosts in the same prism theorem, and use padded outer boxes directly for the volume comparison.

New lemma, label `prismProduct`, printed as Lemma N2.6.

[NEW a3d2611e081c25c33]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty indexed rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a nonempty group of indexed fine $\delta$-tubes of local relative error at most $F_{\rm in}$. Their total fine shade incidence is positive, with aggregate density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. Assume polynomial fine population in $1/\delta$. A fine label may occur in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host.

[NEW abd314733a0928825]
Let $U$ be the fine shaded union. Discard boxes below half the aggregate density. Balance gives a $\gtrsim\delta^{O(\eta)}$ fraction above the cutoff. In any such box $W$, every half-incidence restriction has relative volume at least $\Lambda\gtrsim\delta^{\eps/4}(\delta/a)^s/F_{\rm in}$: use Lemma \ref{prismBound} at precision $\delta$ and loss $\eps/16$ on the affine tubes in the $W$ chart, of John widths comparable to $\delta/b,\delta/a,1$. Partition each $W$ into cells with sides comparable to $a$. Keep fine shades in cells where their union density is at least $\Lambda/2$. They retain at least half the incidence, since the other cells would otherwise contradict the local lower bound.

[NEW a88d8cc899e27f2d6]
Mark each host's axial $\rho$-cells meeting retained fine shade. A fine tube contributes at most $O(\rho\delta^2)$ in one cell, so the balance assumptions give mean marked length fraction $\gtrapprox_\delta\delta^{O(\eta)}$. Widen the hosts to radius $Ca$ and shade the corresponding axial intervals with full widened sections. They stay within $O(a)$ of their marks. In the $W$ chart their John widths are $a/b,1,1$: the scaled direction has an order-one component off the short axis, the $a$-ball spans the short axis, and the volume is comparable to $a/b$. Every test counting widened indexed hosts counts their original hosts, so their relative error remains small. Lemma \ref{prismBound} at precision $\delta$ gives union density $\gtrsim\delta^w$ for any fixed $w>0$ at sufficiently small $\eta$. The widened shades lie in a fixed dilate of the box.

[NEW a3f342890bbb21771]
Every induced point sees the original $U$-density $\gtrsim\Lambda$ in an $O(a)$ ball, using the retained cell of a fine witness for its mark. Reverse the incidence integral to obtain $|U|\gtrsim\Lambda$ times the induced box shade union. The dilated boxes have outer relative error bounded by the same test divided by the retained fraction, since each contains its entering box. Lemma \ref{prismBound} at precision $\delta$ and loss $\eps/16$ gives induced union volume $\gtrsim\delta^{\eps/4}b^s/F_{\rm out}$. Use $w$ sufficiently small for this last prism application, then take $\eta$ below the earlier input tolerances.


### Operation 12: remove `new:induced` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 3 proof blocks (48 lines).

[REMOVED a91ce64e048ba5745]
\label{inducedShade}
In a fixed ball consider at most $d^{-C_0}$ labelled tubelets, allowing repeats across groups, of radius $d$ and length comparable to $L$, assigned by containment to congruent $a\times b\times L$ boxes with $d\le a\le b\le L$. In each box $W$, the group of $n_W$ assigned tubelets has shade density at least $\lambda\ge d^{C_0}$, and at most $C n_W |K|/|W|$ of its labels lie in any convex $K\subset W$. One can retain a subpower share of incidence with whole groups and subshades of relative average density $\gtrapprox_d\lambda$ in each retained group, and induce box shades within $O(a)$ of the retained fine points, of density $\gtrapprox_d C^{-1}\lambda^2$. If each such subshade union occupies at least a fraction $q$ of its box, each induced shade point sees at least that density up to a constant in an $O(a)$ ball of the original fine union $U$, and $|U|\gtrsim q|\bigcup_WY(W)|$. \label{roundProduct}For three nested partitioning round covers rooted at unit radius, suppose fine shades are individually $\lambda$ dense. At step $i$, suppose each group of children has relative union at least $b_i$ for every shade of density at least $c\lambda$, with $c$ sufficiently small. Then the fine union has volume $\gtrsim\lambda^2\prod_i b_i$.


### Operation 13: remove `new:copy-gain` (Lemma N1.6)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 1 proof blocks (32 lines).

[REMOVED a0e1d13269da2e4b9]
\label{copyGain}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume.


### Operation 14: remove `new:unit-brush` (Lemma N1.7)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 3 proof blocks (22 lines).

[REMOVED a20cfcbcbcfde188b]
\label{unitBrush}
For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.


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

[NEW a9e46ba523a7d211b]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$ and call its shifts $\mathcal A$. Each output tube $R$ contains $A(T)/1000$ for some $A\in\mathcal A$. Use $A(Y(T))/1000$ as its shade $\tilde Y(R)$. Its volume is $10^{-9}|Y(T)|\gtrsim \delta^{2\eta}|R|$. For the theorem tolerance $\eta_W$, take $2\eta<\eta_W$. Then at radius $d=\delta/1000$ the shades have density at least $d^{\eta_W}$ and the error $O_e(\delta^{-e})$ is at most $d^{-\eta_W}$ for small $\delta$.

[NEW ab93020305f7e9b3d]
Since these shades lie in the contracted shifted unions,
\begin{equation*}
 \kappa\delta^{\eps/2}\le\Big|\bigcup_R\tilde Y(R)\Big|\le10^{-9}\#\mathcal A\Big|\bigcup_TY(T)\Big|.
\end{equation*}
Now $\#\mathcal A(\#\tubes)|T|\lesssim_e\delta^{-e}$. Hence \eqref{katzTaoEveryScaleStickyKakeyaIneq} holds since $\eps/2+e<\eps$. At bounded-below $\delta$ use one shade and packing.


## Obligations

### O-proof:new:owned-round-factors

Is the proof of the new unit `new:owned-round-factors` (operation above) a complete and correct proof of its statement?

### O-proof:new:translated-tree

Is the proof of the new unit `new:translated-tree` (operation above) a complete and correct proof of its statement?

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:translate

Is the proof of the new unit `new:translate` (operation above) a complete and correct proof of its statement?

### O-proof:new:profile

Is the proof of the new unit `new:profile` (operation above) a complete and correct proof of its statement?

### O-proof:new:prism-bound

Is the proof of the new unit `new:prism-bound` (operation above) a complete and correct proof of its statement?

### O-proof:new:rectangular-product

Is the proof of the new unit `new:rectangular-product` (operation above) a complete and correct proof of its statement?

### O-ref:factorizationProp@b0635

The kept passage below (block b0635 of `frame:10`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

Old text of `factorizationProp`:

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

New text of `factorizationProp`:

[NEW a420220fc6deb82af]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/1000$, supply a nonempty family of $\delta/1000$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

Kept passage:

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.


### O-ref:factorizationProp@b0632

The kept passage below (block b0632 of `katzTaoEveryScaleStickyKakeyaThm`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.


### O-ref:factorizationProp@b0637

The kept passage below (block b0637 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0662 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block a420220fc6deb82af of `new:translated-tree`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.


## Text the new blocks refer to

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

`centeredModels` is defined in block a6405e23ca74ec46f of `new:phase-mesh` (Lemma N1.2), statement:

[a6405e23ca74ec46f]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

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

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}

`phaseMesh` is defined in block a6405e23ca74ec46f of `new:phase-mesh` (Lemma N1.2), statement:

(printed above)
