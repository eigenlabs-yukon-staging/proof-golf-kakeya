# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Short grains and translated covers
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state c8d061fa85bd205e469dd24bfce916fd8bcb8056fd7ea403e71ead48f2283d62 (depth 3), 3279 lines, 61 pages
- resulting state: d1cada3be8bd1c720645fc3f4f99462398c736b27df998fd4774fed001ce9f6f (depth 4), 2528 lines, 47 pages
- cut: 751 lines (an entry must cut at least 54, one page)
- obligations: 41

## Operations

### Operation 1: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Proof.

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


### Operation 2: remove `corFactoringSingleScale` (Corollary 10.8)

Submitter's reason (a hint, never evidence): Proof.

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


### Operation 3: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 4: add `new:translated-tree` (Proposition N4.1)

Submitter's reason (a hint, never evidence): Proof.

New proposition, label `factorizationProp`, printed as Proposition N4.1.

[NEW aa37ba2ced03140e2]
\label{factorizationProp}
For $\eps>0$ and sufficiently small $\delta$, let a nonempty set $\tubes$ of $\delta$ tubes in the unit ball satisfy the Katz--Tao Convex Wolff axioms at every scale with sufficiently small error exponent. At most $O_\eps(\delta^{-\eps}/((\#\tubes)|T|))$ translates, contracted by $1/10$, supply a nonempty family of $\delta/10$ tubes in the unit ball with Frostman Convex Wolff error $O_\eps(\delta^{-\eps})$ at every scale. Each output tube contains one contracted input tube from these translates.

[NEW ae3b2a30e4aa0c39c]
Choose $2/J<\eps/2$ and $\eta=6\eta_0$ for input exponent $\eta_0$. The requested $\delta$ cover has radius at most $\delta^{1-\eta_0}$ and at most $O(\delta^{-4\eta_0})$ children per parent by direction and intercept packing with bounded longitudinal repetition. Lemma \ref{KTWSubMultiplicativeTubes} gives $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\le\delta^{-\eta}$.

[NEW abe70846689f61d1f]
Take the covers requested at $\delta^{j/J}$ with actual radii $\rho_j$, and add the sole root at $\rho_0=1$ and leaves at $\rho_J=\delta$. Consecutive ratios tend to zero and their reciprocals are at most $\delta^{-2/J}$.

[NEW aa6d1e1d57b651139]
Link each active node to a parent sharing one contained leaf; discard nodes with no descendants. A child lies in the parent enlarged by $O(\rho_j)$ because its unit endpoints differ from those of the shared leaf by $O(\rho_j)$. Select dyadic branching classes bottom-up by descendant mass. Branching at level $j$ is comparable to $k_j$ with $\prod_j k_j\gtrapprox_\delta\#\tubes$ and $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ by the convex test on the enlarged parent.

[NEW a5e0f0c32346d5dec]
Apply Lemma \ref{findingGoodRotationManyFamilies} at each level with radius parameter $\rho_{j-1}$ and maximum branching $M_j$. It gives $A_j=\lceil\rho_{j-1}^2/(M_j\rho_j^2)\rceil$ translations of length at most $\rho_{j-1}/4$. Each translated sibling multiset has $\sim A_jk_j$ members and $\CKT\lessapprox_\delta\delta^{-2\eta}$. Keep directions and unit lengths, contract midpoints by $1/10$ and use radii $C_0\rho_j$ (or $\delta/10$ at leaves). Images whose intersection diameter exceeds $1/2$ have original axes separated by at most $O(\rho_j)$ in angle and transverse position. A test box of volume $O(\rho_j^2)$ bounds conflict degree by $\lessapprox_\delta\delta^{-2\eta}$. Greedy thinning leaves between $\gtrapprox_\delta\delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$ siblings.

[NEW a6cc376ccaed35244]
At each retained image use the original descendants with its accumulated shifts. Parent and child unit endpoints differ by $O(\rho_{j-1})$ after the added shift, including their longitudinal positions. Contracting midpoints preserves scale bounds on offsets; the child fits in the enlarged parent for large $C_0$ using $\rho_j/\rho_{j-1}=o(1)$. The shifts sum to less than one, so midpoint contraction and the unit length put the images in the unit ball for small $\delta$. Sibling separation and containment in separated ancestors make the levels partition the leaves.

[NEW af9a5a5f85c22bef2]
A test containing an image dilates tenfold to contain the original translated tube. The local convex bounds therefore multiply to $\CKT\lessapprox_\delta\delta^{-2J\eta}$ at the leaves. Each radius-$\rho_j$ parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ descendants, and counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global convex bound by normalized descendant capacity gives local Frostman convex error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. The radius mesh costs at most a fixed factor times $\delta^{-2/J}$.

[NEW aeada3f99b6f4f6e4]
Leaves contain the contracted original translated tubes. The number of shifts is at most $\prod_j A_j\lessapprox_\delta\delta^{-J\eta}/((\#\tubes)|T|)$ by the bounds on $k_j$. Choose $\eta_0$ small relative to $\eps,J$.


### Operation 5: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (1 blocks):

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 6: patch `new:initial-grain-data` (Lemma N3.2)

Submitter's reason (a hint, never evidence): Use parent-aligned cells to give the same common initialization data.

Removed by this operation (1 blocks):

[REMOVED ae8606c7b21717644]
For larger $\rho$, failure of (A) and the same slab test give the small union of Corollary \ref{grainsDecompFromBroadCor} at loss less than $\min(\eps/3,\boldsymbol\omega/4)$. The corollary gives (C), absorbing the subpower cover loss. Convex bounds decrease and slab bounds cost at most the inverse retained label fraction.


### Operation 7: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 8: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (1 blocks):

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


### Operation 9: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use the two-move grain output.

Removed by this operation (1 blocks):

[REMOVED aae05567b272c385e]
Choose $L\ll\sigma\zeta$, $\eps_3$ small for the coarse volume tolerance at loss $L$, and $\eps_2\ll\min(1,\omega)\eps_3$, then $\eps_1$ small for the ensuing volume estimates, and $\alpha,\eta$ small for these choices. Apply Proposition \ref{grainsDecomposition} with tolerance $\eps_1$. Its volume output gives (A); otherwise write $\rho,c,(\tubes_1,Y_1),\tubes_\rho,(\mathcal G,Y)$ for its cover and robust decomposition data.


### Operation 10: add `new:robust-grains` (Proposition N4.2)

Submitter's reason (a hint, never evidence): Two geometric moves and one slab refinement suffice without the length output.

New proposition, label `robustGrainDataForInduction`, printed as Proposition N4.2.

[NEW ad54efe4e0bdfd833]
\label{robustGrainDataForInduction}
Fix $\omega>0$, $0<\sigma\le 2/3$ and $0<\zeta<\omega/1000$ with $\cE(\sigma,\omega)$ true. There are $\alpha,\eta,\kappa>0$ such that a $\delta^\eta$-dense family $(\tubes,Y)_\delta$ with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ has one of these conclusions. (A) Its shaded union has volume at least $\kappa\delta^{\omega-\alpha}(\#\tubes)|T|((\#\tubes)|T|^{1/2})^{-\sigma}$. (B) There is a $\delta^\zeta$ refinement of density $\delta^\zeta$ and errors $\CKT,\FS\le\delta^{-\zeta}$, a balanced partitioning $\rho$ cover factoring it above and below for the slab axioms at error $\delta^{-\zeta}$, and a robustly $\delta^\zeta$-dense two-scale grain decomposition $\mathcal G$ relative to that cover. Its dimensions satisfy $\delta\le a\le b\le c\le1$ and $\rho=b/c\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and $\CKT^{\mathrm{loc}}(\mathcal G)\le\delta^{-\zeta}$.

[NEW abea0844335086812]
Set $(\boldsymbol\sigma,\boldsymbol\omega,\boldsymbol\zeta)=(\sigma,\omega,\zeta/2)$. Apply Lemma \ref{existsTwoScaleGrainsLem} at the first tolerance. On its common data apply Lemmas \ref{squareGrainsGetLonger} and \ref{WiderGrainsSmallCKT} in order with successive tolerances. An (A) output ends the proof: the fine count has lost at most the initial density exponent and the sum of earlier refinement exponents, and these losses are absorbed by the volume gain. On (C) restart. Square increases $c$ by a fixed power of $\delta^{-1}$, and Width increases $\rho$ by a fixed power without decreasing $c$. Since $c,\rho\in[\delta,1]$, the number of restarts is bounded. Choose input tolerances backwards, below each later volume gain, with sum below a small fraction of $\zeta$. Two (B) outputs supply the common robust data and the required radius and local convex bounds.

[NEW a2472fe9f8419d16f]
Reserve a final tolerance $\xi\ll\zeta$ for Lemma \ref{bigVolOrFactorFrostmanSlabLem}, with the preceding tolerances small for it. If its volume output holds, the choice of earlier tolerances absorbs the accumulated fine count losses in its gain. Otherwise write $I,N,\mu,s$ for the entering incidence, fine count, common multiplicity and tolerance. The slab refinement retains $\delta^\xi I$ and a subset of the partitioning parents. Intersect the old grain masks with their new parent unions, and keep a common dyadic point-count class by incidence. Within a parent these are restrictions by common masks, so true exits, shade containment and disjointness persist.

[NEW a3ac0ec80803408ff]
Keep every slab-output label in the selected parents, including labels with empty masks. Select a common dyadic parent population by remaining shaded incidence. This only deletes whole parents, so the lower slab tests persist. The resulting incidence $I'\gtrapprox_\delta\delta^\xi I$ gives the fine density and a lower bound on the retained label fraction since $I\ge\delta^sN|T|$. Thus the global slab error grows by at most the inverse count fraction, and balance gives the upper slab test by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}. Both convex tests decrease. The entering grain density gives $\mu\sum_P|P|\lesssim\delta^{-s}I$, and the retained point lists have size $O(\mu)$. Hence the remaining grain density is $\gtrapprox_\delta\delta^{s+\xi}$. These losses fit (B).


### Operation 11: add `new:local-translation-averaging` (Lemma N4.3)

Submitter's reason (a hint, never evidence): Proof.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N4.3.

[NEW a94c551ebfbc6744e]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation}

[NEW a18b3683ef1e93653]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$, using the identity if $N=1$. Otherwise take independent uniform shifts in $B(0,\rho/4)$, with $NM\le2\rho^2/\delta^2$. In a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. Each shifted count $Z_i\le H=\CKT(\tubes_j)|Q|/|T|$. The midpoint must project onto the $a\times b$ face, so projected density $O(\rho^{-2})$ gives $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Chernoff gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-c_0L}$.

[NEW a762bb23cbfc98dc9]
Enclose each convex test intersected with the ball of all translates by a John box. Its sides are $\gtrsim\delta$ if it counts a tube. Round the center, dilated sides, and rotation on $\delta$-nets to maintain containment and comparable volume. There are $\delta^{-O(1)}$ boxes. Union bound over the boxes and $K$ families with $L=C\log(2/\delta)$ proves \eqref{favorableCKTBd}.


### Operation 12: remove `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): The aligned short-grain initialization avoids this auxiliary result.

Removed: the statement below and its 11 proof blocks (91 lines).

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}


### Operation 13: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 14: remove `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 3 proof blocks (26 lines).

[REMOVED b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}


### Operation 15: remove `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): The aligned short-grain initialization avoids this auxiliary result.

Removed: the statement below and its 6 proof blocks (55 lines).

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


### Operation 16: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): The direct cap selection is already in the retained cover proof.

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


### Operation 17: remove `grainsDecompProp` (Proposition A.4)

Submitter's reason (a hint, never evidence): The aligned-cell proof does not use polynomial partitioning.

Removed: the statement below and its 0 proof blocks (22 lines).

[REMOVED b0713]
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


### Operation 18: remove `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 19 proof blocks (159 lines).

[REMOVED b0716]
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


### Operation 19: remove `grainsDecompFromBroadCor` (Corollary 7.17)

Submitter's reason (a hint, never evidence): The aligned short-grain initialization avoids this auxiliary result.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}


### Operation 20: remove `LemEiContainedInPlaneRescaled` (Corollary A.7)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 0 proof blocks (23 lines).

[REMOVED b0744]
\begin{cor}\label{LemEiContainedInPlaneRescaled}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds. Let $0<\delta<r\leq 1$ and let $B\subset \RR^3$ be a ball of radius $r$.  Let $(\tubes,Y)_\delta$ be broad with error $\delta^{-\eta}$  (and exponent $\beta$). Suppose that $Y(T)\subset B$ for each $T\in\tubes$, and $\sum_{T\in\tubes}|Y(T)|\geq\delta^\eta \delta^2 r(\#\tubes)$. Suppose furthermore that the tubes in $\tubes$ are contained in a 1 tube $T_1$, and that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq r^2 \delta^{1-\eta}.
\]
Then there is a set $\tubes'\subset\tubes$; a number $\mu$; a shading $Y'(T)\subset Y(T)$, $T\in\tubes'$; a prism $P$ of dimensions comparable to $\delta\times r\times r$ so that each $T\in\tubes'$ satisfies $T\cap P\neq\emptyset$, and $T$ exists $P$ through its long sides, in the sense of Remark \ref{remarkLongEndsExitSquareGrain}. Furthermore, we have
\begin{itemize}
	\item[(a)] $\#\tubes'_{Y'}(x)\sim\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
\item[(b)]
\begin{equation}\label{mostMassInPlaneInsideGrain}
\sum_{T\in\tubes'}|Y'(T)|\geq \kappa \delta^\eps\sum_{T\in\tubes}|Y(T)|.
\end{equation}
\item[(c)]
\begin{equation}\label{planeMostlyFullInsideGrain}
\Big|\bigcup_{T\in\tubes'}Y'(T)\Big|\geq \kappa \delta^{1+\eps}r^2.
\end{equation}
\end{itemize}
\end{cor}


### Operation 21: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Joint closure.

Removed by this operation (2 blocks):

[REMOVED b0286]
\begin{proof}[Proof of Proposition \ref{equivDE}]
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0,$ and suppose that Assertion $\cD(\sigma,\omega)$ is true. Fix $t>0$ and let $\alpha=\alpha(\sigma, \omega,t)>0$ be the output of
 Lemma \ref{weakerPropEquivDE}. Since a $\delta$-tube has volume $\sim\delta^2$, we always have that $\cE(\sigma, 2)$ is true. Now suppose that $\cE(\sigma, \omega')$ is true for some $\omega'\in [\omega+t,2]$. Applying Lemma \ref{weakerPropEquivDE} followed by Proposition \ref{EiffF}, we have
 \[
\cE(\sigma, \omega')\implies \TcE(\sigma, \omega'-\alpha)\implies \cE(\sigma, \omega'-\alpha).
 \]
 Iterating the above argument, we conclude that $\cE(\sigma, \omega'')$ is true for some $\omega''\leq\omega+t$, so in particular $\cE(\sigma, \omega+t)$ is true.

[REMOVED b0287]
However, $t>0$ was arbitrary, and by the definition of  $\cE$, it is clear that the set
 \[
 \{\omega'\in [\omega,2]\colon \cE(\sigma, \omega')\ \textrm{is true}\}
 \]
 is a closed interval. We conclude that $\cE(\sigma,\omega)$ is true.
\end{proof}


### Operation 22: remove `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 5 proof blocks (95 lines).

[REMOVED b0737]
\begin{lem}\label{EiContainedInPlane}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and broad with error $\leq \delta^{-\eta}$ (and exponent $\beta$). Suppose that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq \delta^{1-\eta}.
\]
Then there is a plane $\Pi$ so that if we define $\tubes'=\{T\in\tubes\colon T\subset N_{2\delta}(\Pi)\}$, then there is a shading $\{Y'(T)\colon T\in\tubes'\}$ and a number $\mu$ so that
\begin{itemize}
	\item[(a)] $\#\tubes'_{Y'}(x)\sim\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
\item[(b)]
	\begin{equation}\label{mostMassInPlane}
	\sum_{T\in\tubes'}|Y'(T)|  \geq \kappa \delta^{\eps}\sum_{T\in\tubes}|Y(T)|.
	\end{equation}
\item[(c)]
\begin{equation}\label{planeMostlyFull}
\Big|\bigcup_{T\in\tubes'}Y'(T)\Big| \geq \kappa\delta^{1+\eps},
\end{equation}
\end{itemize}
\end{lem}


### Operation 23: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): The aligned short-grain initialization avoids this auxiliary result.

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


### Operation 24: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Use the zero-rate conclusion at sigma one half.

Removed by this operation (2 blocks):

[REMOVED b0760]
\begin{proof}
The proof uses a standard ``bilinear'' or ``robust transversality'' argument to reduce to the case where a typical pair of intersecting tubes make large angle (i.e.~the unit vectors $\operatorname{dir}(T)$ and $\operatorname{dir}(T')$ are far from parallel), followed by Wolff's hairbrush argument. Since these arguments are covered in detail elsewhere (see e.g.~\cite[\S 2.4]{KaZa21}), we will just provide a brief sketch.

[REMOVED b0761]
Fix $\eps>0$ and let $\eta>0$ be a small quantity to be chosen below. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Applying standard reductions, we may replace $(\tubes,Y)_\delta$ by a $\geq\delta^{\eta}$ dense refinement so that the following holds: There exists a number $\theta\in[\delta,1]$ so that for each $x\in \bigcup_{T\in\tubes}Y(T)$, there is a vector $v = v(x)$ so that $\angle(v, \operatorname{dir}(T))\leq\theta$ for each $T\in\tubes$ with $x\in Y(T)$, and for each unit vector $w\in\RR^3$ and each $r\in[\delta,\theta]$, we have
\[
\#\{T\in\tubes_Y(x),\ \angle(w, \operatorname{dir}(T))\leq r \} \leq (r/\theta)^\eta \#\tubes_Y(x).
\]
Furthermore, there exists a balanced partitioning cover $\tubes_\theta$ of $\tubes$, so that
\begin{equation}\label{broadAtScaleTheta}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| = \sum_{T_\theta\in\tubes_\theta}\Big|\bigcup_{T\in\tubes[T_\theta]}Y(T)\Big|.
\end{equation}
After a further refinement, we may suppose that each set $\tubes^{T_\theta}$ is $\delta^{3\eta}$-dense. Note that $\tubes^{T_\theta}$ is a set of $\delta/\theta$ tubes that satisfies the broadness condition
\[
\#\{T^{T_\theta}\in\tubes^{T_\theta}_{Y^{T_\theta}}(x),\ \angle(w, \operatorname{dir}(T^{T_\theta}))\leq r \} \leq r^\eta \big(\#\tubes^{T_\theta}_{Y^{T_\theta}}(x)\big),
\]
for all unit vectors $w$ and all $r\in[\delta/\theta,1]$. Thus a standard application of Wolff's hairbrush argument \cite{Wol95} for 2-broad tubes shows that
\[
\Big|\bigcup_{T^\theta\in\tubes^{T_\theta}}Y^{T_\theta}(T^{T_\theta})\Big| \gtrsim \delta^{(5/3)(3\eta)}(\delta/\theta)^{1/2}\Big((\delta/\theta)(\#\tubes^{T_\theta})\Big)^{1/2}.
\]
By \eqref{broadAtScaleTheta}, we conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{5\eta}\delta^{3/2}\theta^{1/2}\sum_{T_\theta\in\tubes_\theta}(\#\tubes^{T_\theta})^{1/2}\gtrsim \delta^{5\eta}\delta^{3/2}\theta^{1/2}(\#\tubes_\theta)^{1/2}(\#\tubes^{1/2}).
\]
\eqref{desiredTubesBd} now follows from the observation that $\#\tubes[T_\theta]\leq \theta \FS(\tubes)(\#\tubes)\lessapprox_\delta \delta^{-2\eta}\theta (\#\tubes)$, and thus $\#\tubes_\theta\gtrapprox_\delta \delta^{2\eta}\theta^{-1}$.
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

[NEW a1e9195e0b230833c]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$. The contracted shades have density $\gtrsim\delta^{2\eta}$, so the theorem gives union $\gtrsim\delta^{\eps/2}$ for small $\eta,\delta$. Undo contraction and divide by the translation count. At bounded-below $\delta$, one shade and packing suffice.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a2ea1d0bbb6f77c92]
Use the empty cover for empty shades. At an occupied point let $n$ be its entering direction count with repetitions. In a fixed small chart capturing a constant fraction, repeatedly remove a smallest dyadic cube of side $s$ on the mesh stopped at $s\sim\delta$ containing at least $cns^{\boldsymbol\beta}$ of the surviving entries, until half that chart mass is removed. The chart root qualifies for small fixed $c$. Every strict descendant is below threshold, so a cap at radius $v\in[\delta,s]$ meets boundedly many comparable descendants and counts $O(nv^{\boldsymbol\beta})$ entries. This makes the removed list broad in its containing cap of radius $Cs\in[\delta,1]$, using its own total when $v\sim s$. For bounded-below $\delta$ use one cap from a fixed cover. Select a common cap radius $\rho$ and dyadic list count $[\nu,2\nu)$ by incidence, and retain a residue color of the cells by incidence so their caps at any point have centers $100\rho$ separated. Each list retains $\gtrsim\rho^{\boldsymbol\beta}n$ entries, so at most $O(\rho^{-\boldsymbol\beta})$ lists occur per point. Call the selected fine shades $Y_2$.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[NEW a25d322d8433117da]
Let $d$ be the incidence fraction retained in the parent selection. At a point each old cap contributes to only $O(1)$ parent lists by endpoint comparison and phase packing; each parent sees $O(1)$ old caps. Drop lists below $c d\nu$, costing $O(cd\nu)$ per old cap and less than half the retained incidence for small $c$. Dividing the cap estimates by list size and using the relative slope map gives broadness $O(d^{-1})$. Total point count is $O(\rho^{-\boldsymbol\beta}\nu)$, which bounds the number of surviving parent lists by $O(d^{-1}\rho^{-\boldsymbol\beta})$.


### `new:initial-grain-data` (Lemma N3.2) after this entry, in full

[a2678323c0aadbdb7]
\label{existsTwoScaleGrainsLem}
A shaded tube family has a subpower refinement with a balanced partitioning $\rho$ cover, subpower relative broadness error, and $\lessapprox_\delta\rho^{-\boldsymbol\beta}$ active parents per point.\label{findingBroadScale} Assume also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For every tolerance $\eps$ and sufficiently small $\eta$, an input of density at least $\delta^\eta$ and $\CKT,\FS\leq\delta^{-\eta}$ either satisfies (A) of \eqref{volumeLowerBoundConclusionA}, for suitable gain and constant, or (C) has a $\delta^\eps$ refinement giving the common move input at tolerance $\eps$ with $a=\delta$.

[aa21d09ac5daf9e58]
Corollary \ref{coveringTubesBroadCor} gives the first claim. In the second claim a single shade and packing suffice for $\boldsymbol\omega\ge8$ or bounded-below $\delta$. Otherwise, through one point a parent contributes $O((\rho/\delta)^2)$ fine tubes by angular packing. If $\rho<\delta^{1-\boldsymbol\omega/100}$ then the active-parent bound, $\boldsymbol\beta\le\boldsymbol\omega/100$, and retained mass give (A) using $(\#\tubes)\delta\gtrsim\delta^\eta$ from the singleton slab test.

[NEW a5d689a395a420ba3]
Let $r$ be the radius of the selected cover. Fix large $K$. If $r>1/K$, keep one parent and one fixed small bin of directions and segment midpoints by incidence; both selections have bounded cost. If the bin retains an incidence fraction $f$, discard point lists below $f/2$ of their original size; their cost is at most half the retained incidence. Endpoint comparison puts the retained tubes in the $r_*=1/(100K)$-tube centered on one selected axis segment, if the bin mesh is small compared with $r_*$. Broadness transfers because both parent chart distortions are bounded. Reset $r=r_*$; for sufficiently small $\delta$ it still exceeds $\delta^{1-\boldsymbol\omega/100}$.

[NEW a1ac633574630ec6c]
Enlarge each resulting parent to radius $\rho=Kr$. Join original parent axes whose slopes and transverse intercepts differ by at most a sufficiently large fixed multiple of $\rho$. Phase packing bounds the degree since only boundedly many unit longitudinal offsets are possible. Keep a color by incidence. By endpoint comparison any two enlarged hosts containing the same fine tube would be joined, as would any two half-overlapping hosts. The relative broadness persists under this fixed change of chart.

[NEW a70949e823100eb54]
Put $a=b=\delta$ and $c=\delta/\rho$. Delete the $C_1c$ true endpoint collars of the fine shades, costing $O(c\delta^2\#\tubes)$, negligible since $c\lesssim\delta^{\boldsymbol\omega/100}$. Discard point lists below half their original count, charging to these deletions, so broadness remains. In each host tile by core cells of sides $\delta,\delta,c$ along its axis. Pad each cell to a prism of axial length $O(c)$ and transverse widths $O(\delta)$. Fine axes through the core have slope $O(r)$ and move $O(rc)=O(\delta)$ across the long interval. Thus their full sections cross both axial faces within the true endpoints by the collar removal.

[NEW a3465d0bdca8bc070]
The padded prism lies in the enlarged host: its transverse distance to the axis is at most $r+O(\delta)$, and its axial range lies within $r$ of the host's true axial interval, by the fine endpoint clearance. Choose $K$ above the padding constants. Another host containing this prism with the allowed angular agreement in Definition \ref{twoScaleGrainsDecomp} would have a joined phase. A half-overlap of prisms from different hosts also forces angle $O(\delta/c)$ and nearby transverse intercepts, excluded by the same coloring.

[NEW a40fed8c0568cf2e2]
Keep one spaced color of core cells by incidence in each host, so a padded prism meets no other chosen core there. Take the full retained point lists on these cores, and select a common dyadic count by incidence. Discard grains with shade density below $\delta^e$, where the fixed $e$ is small compared with $\eps$. Each fine tube meets $O(1/c)$ cells by its slope, so the discarded incidence is $O(\delta^e\delta^2\#\tubes)$. The masks thus give grain density and common multiplicity. Their separation gives shade containment for each assigned crossing. Remove empty tubes and balance the fine populations by a dyadic choice of whole hosts. The total subpower incidence loss gives the required refinement and density. The convex error decreases and the slab error costs the inverse retained count fraction. Take the input loss sufficiently small for (C).


### `refinedInductionOnScaleProp` (Proposition 9.1) after this entry, in full

[b0598]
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

[NEW aa1e8012bc115cd6b]
Choose $L\ll\sigma\zeta$, $\eps_3$ small for the coarse volume tolerance at loss $L$, and $\eps_2\ll\min(1,\omega)\eps_3$, then $\eps_1$ small for the ensuing volume estimates, and $\alpha,\eta$ small for these choices. Apply Proposition \ref{robustGrainDataForInduction} with tolerance $\eps_1$. Its volume output gives (A); otherwise write $\rho,c,(\tubes_1,Y_1),\tubes_\rho,(\mathcal G,Y)$ for its cover and robust decomposition data.

[a3ca3cabe302aa581]
Discard parents of local fine density below $\delta^{3\eps_1}$ and apply Proposition \ref{factoringConvexSetsProp} to the remaining $\rho$-tubes with fixed padding. Keeping their whole fine families retains $\delta^{O(\eps_1)}$ of the incidence by balance. The congruent factors $\mathcal Z$ give the upper Katz--Tao and lower Frostman convex tests. If the retained $m=\CKT(\tubes_\rho)$ is at most $\delta^{-\zeta}$, the upper slab test passes by balance and the lower tests are inherited from the grains output, so (B) holds. Otherwise the factor load bound gives \begin{equation}\label{lotsOfRhoTubesInsideEachZ}\#\tubes_\rho[Z]\gtrapprox_\delta\delta^{-\zeta}|Z|/|T_\rho|.\end{equation}

[b0607]
First, we claim that either Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, or else the prisms in $\mathcal{Z}$ are almost tubes. Indeed, let $t\times\theta\times 2$ be the dimensions of the prisms in $\mathcal{Z}$. If $\eps_1$ is chosen sufficiently small depending on $\eps_2, \omega,$ and $\sigma$, then by applying Proposition \ref{PropALLbPropGen} with $\eps_2$ in place of $\eps$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes_1}Y_1(T)\Big| \gtrsim   \delta^{\omega+\eps_2}\Big(\frac{\theta}{t}\Big)^{\omega} (\#\tubes)|T|\big( (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where the implicit constant depends on $\eps_2$. In particular, we may suppose that
\begin{equation}\label{tAlmostTheta}
t \geq \delta^{\eps_3}\theta,
\end{equation}
or else Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\eps_2\leq \eps_3\omega/2$ and $\alpha\leq\eps_3\omega/2$. Replace each $t\times\theta\times 2$ prism $Z\in\mathcal{Z}$ with its coaxial $\theta$-tube. After dyadic pigeonholing and replacing $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ with a $\approx_\delta 1$ refinement, we can find a balanced cover $\tubes_\theta$ of $\tubes_\rho$ that factors $\tubes_\theta$ from below with respect to the Frostman Convex Wolff Axioms and from above with respect to the Katz-Tao Wolff Axioms, both with error $\lessapprox_\delta \delta^{-\eps_3}$.

[b0608]
\eqref{lotsOfRhoTubesInsideEachZ} implies that for each $T_\theta\in\tubes_\theta$ we have $\#\tubes_\rho[T_\theta]\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2$, and hence
\begin{equation}\label{manyTubesRho}
\#\tubes_\rho\gtrapprox_\delta \delta^{\eps_3-\zeta}(\theta/\rho)^2(\#\tubes_\theta).
\end{equation}

[b0609]
\medskip

[b0610]
\noindent{\bf Step 3.}
For each $T_\theta\in\tubes_\theta$, define
\[
\mathcal{G}_{T_\theta}=\bigcup_{T_\rho\in\tubes_\rho[T_\theta]}\mathcal{G}_{T_\rho}.
\]
We claim that either Conclusion (A) holds (for a suitably chosen value of $\alpha$), or else there is a $\approx_\delta 1$ refinement of $(\mathcal{G},Y)_{a\times\rho c\times c}$ so that the following holds: $a\in [\delta, \delta^{1-\eps_1}]$ and for each $T_\theta\in\tubes_\theta$ and each $G\in\mathcal{G}_{T_\theta}$, the set of grains $G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ is contained in a prism of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho}\times \theta c \times c$ (compare this with the dimensions of $G$, which are $a\times \rho c \times c$). The argument is identical to the argument in Steps 1 and 2 from Lemma \ref{WiderGrainsSmallCKT}; we refer the reader to those Steps for details.

[b0611]
We shall suppose henceforth that for each $T_\theta\in\tubes_\theta$ and each $G\in\mathcal{G}_{T_\theta}$, the set of grains $G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ is contained in a prism of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho}\times \theta c \times c$.

[b0612]
\medskip

[a34290186de32d74d]
Restrict grain masks by whole fine lists, preserving the common $\mu_{\operatorname{fine}}$. Choose a retained $\rho$ parent of relative fine incidence density $\gtrapprox_\delta\delta^{O(\eps_1)}$, by balance and mass retention. In its actual coordinates the short lengths are comparable to $\delta/\rho$, the local tests hold, and $D\lesssim\sqrt{\CKT}$. Apply Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} at loss $\eps_2$. Divide incidence by the lower union bound, using balanced populations and \eqref{manyTubesRho}: \begin{equation}\label{upperBdMuFine}\mu_{\operatorname{fine}}\lessapprox_\delta\delta^{-O(\eps_2)+\sigma\zeta-\sigma\eps_3}(\delta/\rho)^{-\omega}\big((\#\tubes_1/\#\tubes_\theta)\delta\rho/\theta^2\big)^\sigma.\end{equation}

[b0617]
After refining the pair $(\mathcal{G},Y)_{a\times\rho c \times c}$ by a $\approx_\delta 1$ factor (this in turn refines $(\tubes_1,Y_1)_\delta$ by a similar quantity), we can find a number $\mu_{\operatorname{medium}}$ so that for each $T_\theta\in\tubes_\theta$ and each $x\in\bigcup_{G\in\mathcal{G}_{T_\theta}}Y(G)$, we have
\[
\#\{G \in \mathcal{G}_{T_\theta} \colon x\in Y(G)\} \sim \mu_{\operatorname{medium}}.
\]

[b0618]
Our task is to estimate $\mu_{\operatorname{medium}}$. Recalling the conclusion of Step 3, we can cover $T_\theta$ by rectangular prisms $P$ of dimensions comparable to $\frac{\theta \delta^{1-\eps_2}}{\rho} \times \theta c \times c$, so that every pair of grains $G,G'\in\mathcal{G}_{T_\theta}$ with $Y(G)\cap Y(G')\neq\emptyset$ are contained in a common prism. Let $\mathcal{P}$ denote this set of prisms; then for each $P\in\mathcal{P}$, $\mathcal{G}_{T_\theta}^P$ is a set of prisms, each of which has dimensions roughly $\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1$ (more precisely, each prism in $\mathcal{G}_{T_\theta}^P$ has dimensions comparable to $s\times t\times 1$, where $s,t\in [\delta^{\eps_2}\frac{\rho}{\theta},\frac{\rho}{\theta}]$; this additional $\delta^{\eps_2}$ factor will be harmless).  After pigeonholing, we may assume that the lengths $s$ and $t$ are the same for every $T_{\theta}\in \mathbb{T}_{\theta}$ and every $P\in \mathcal{P}$.

[b0619]
We have $\CKT(\mathcal{G}_{T_\theta}^P)\lesssim\delta^{-\eps_2} \CKT^{\operatorname{loc}}(\mathcal{G}) \leq\delta^{-\eps_1-\eps_2}$, while
\[
\FS(\mathcal{G}_{T_\theta}^P)\leq \CFC(\mathcal{G}_{T_\theta}^P)\leq \CKT(\mathcal{G}_{T_\theta}^P)(\rho/\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}\leq \delta^{-\eps_1 -2\eps_2}(\rho/\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}.
\]

[b0620]
If $\eps_2$ is selected sufficiently small depending on $\eps_3$, $\omega$, and $\sigma$, then we can apply Assertion $\cE(\sigma,\omega)$ to conclude that
\begin{equation*}
\begin{split}
\Big|\bigcup_{G^P \in \mathcal{G}_{T_\theta}^P}Y^P(G^P)\Big| & \geq \big(\frac{\rho}{\theta}\big)^{\omega+\eps_3} \delta^{5\eps_2} (\#\mathcal{G}_{T_\theta}^P)|G^P|\Big( \big[(\rho\theta)^{-2}(\#\mathcal{G}_{T_\theta}^P)^{-1}\big]\big[\#\mathcal{G}_{T_\theta}^P\big]\big[|G^P|^{1/2}] \Big)^{-\sigma}\\
&\gtrapprox_\delta \big(\frac{\rho}{\theta}\big)^{\omega+\eps_3}  \delta^{5\eps_2} (\#\mathcal{G}_{T_\theta}^P)|G^P|\big(\frac{\rho}{\theta}\big)^{\sigma},
\end{split}
\end{equation*}
and thus
\begin{equation}\label{upperBdMuMedium}
\mu_{\operatorname{medium}} \lessapprox_\delta \delta^{-2\eps_3} \big(\frac{\rho}{\theta}\big)^{-\omega-\sigma}.
\end{equation}

[b0621]
\medskip

[ac17c0a0f9e84c8a3]
Write $N=\#\tubes$, $J=\#\tubes_\theta$, $u=|T|$ and $M=\mu_{\rm fine}\mu_{\rm medium}$. Of $O(J/\theta)$ parent $\theta$-cubes retain those of incidence at least $s=c_0\delta^{C\eps_1}Nu\theta/J$, keeping half by small absolute $c_0$ and large $C$. Balance, the $O(\theta u)$ capacity per fine tube and the coarse $\CKT$ overlap bound by endpoint comparison give mass at most $\lessapprox_\delta\delta^{-O(\eps_3)}Nu\theta/J$ per cube. Shade each parent by $\theta$-balls about one fine point of each marked cube, intersected with the parent. These have volume $\gtrsim\theta^3$ and bounded overlap there, so the coarse shade is $\delta^{O(\eps_1+\eps_3)}$ dense. Its points see fine volume $\gtrsim s/M$ within $O(\theta)$ by the within-parent count. Fubini supplies the factor $s/(\theta^3M)$.

[ad1bf109e33dbf754]
Step 2 bounds $\CKT$ and Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) bounds $\FS$ by $\lessapprox_\delta\delta^{-O(\eps_3)}$. Use a fixed contraction into the half-ball and $D\lesssim1$. Proposition \ref{EiffF} and Lemma \ref{ambientRelativeVolume} give coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiply by the Fubini factor and use \eqref{upperBdMuFine} and \eqref{upperBdMuMedium} to get $\gtrapprox_\delta\delta^{\omega-\sigma\zeta+L+O(\eps_3)}Nu(N\delta)^{-\sigma}$. This proves (A) for $L\ll\sigma\zeta$.


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a84f2602a7ac7c9a6]
Theorem \ref{cDAndcEAreTrue} gives both assertions at rate zero, so both hold for every $\omega\ge0$ by monotonicity.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a28501f50eef3c376]
Use the $\cD(1/2,0)$ conclusion of Theorem \ref{cDAndcEAreTrue}.


## Obligations

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:translated-tree

Is the proof of the new unit `new:translated-tree` (operation above) a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:new:initial-grain-data

Is the proof of `new:initial-grain-data` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:robust-grains

Is the proof of the new unit `new:robust-grains` (operation above) a complete and correct proof of its statement?

### O-proof:new:local-translation-averaging

Is the proof of the new unit `new:local-translation-averaging` (operation above) a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-frame:grainsDecomposition@b0322

The fixed passage below (block b0322 of `frame:7`) refers to `grainsDecomposition`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0322]
The purpose of this section is to prove a structural statement for unions of $\delta$ tubes in $\RR^3$, in the spirit of the Katz-\L{}aba-Tao and Guth results described above. This is Proposition \ref{grainsDecomposition} below. As discussed in the introduction, Proposition \ref{grainsDecomposition} is a key step in the proof of Proposition \ref{improvingProp}---Proposition \ref{grainsDecomposition} helps us find the correct scales and arrangements of convex sets to which we can apply Assertion $\cE(\sigma,\omega)$.


### O-frame:grainsDecomposition@b0323

The fixed passage below (block b0323 of `frame:7`) refers to `grainsDecomposition`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0323]
In brief, Proposition \ref{grainsDecomposition} explores what happens when we cover an arrangement of $\delta$-tubes by $\rho$-tubes, apply (a variant of) Guth's grains theorem inside each re-scaled $\rho$-tube, and then analyze how the resulting grains coming from the $\delta$ tubes inside different $\rho$-tubes interact. The specific hypotheses and conclusions of Proposition \ref{grainsDecomposition} are somewhat technical; they were adapted to match the needs of the arguments in Section \ref{refinedInductionOnScaleSec}. In order to state Proposition \ref{grainsDecomposition} we will require a few definitions.


### O-frame:grainsDecomposition@b0333

The fixed passage below (block b0333 of `frame:7`) refers to `grainsDecomposition`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0333]
\noindent An overview for the proof of Proposition \ref{grainsDecomposition} is outlined in Section \ref{twoScaleGrainsDecompIntro}.


### O-frame:grainsDecomposition@b0334

The fixed passage below (block b0334 of `frame:7`) refers to `grainsDecomposition`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0334]
\medskip
\noindent{\bf Fixing $\omega$ and $\sigma$}. In our proof of Proposition \ref{grainsDecomposition}, the values of $\omega>0$, $\sigma\in(0,2/3]$ and $\zeta>0$ will never change. Thus to simplify our exposition below, we will fix values of $\boldsymbol{\omega}$, $\boldsymbol{\sigma},$ and $\boldsymbol{\zeta}$, which will remain unchanged throughout Sections \ref{twoScaleGrainsSec} and \ref{moves123Sec}. In particular, some of our definitions (such as Definition \ref{broadnessDefn}, which defines broadness) will depend on these quantities. By fixing them in advance, we can suppress this dependence.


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


### O-frame:GuthGrainsProp@b0392

The fixed passage below (block b0392 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}


### O-frame:grainsDecompFromBroadCor@b0392

The fixed passage below (block b0392 of `frame:7.3`) refers to `grainsDecompFromBroadCor`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

Fixed passage:

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}


### O-frame:GuthGrainsProp@b0393

The fixed passage below (block b0393 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0393]
Proposition \ref{GuthGrainsProp} is a variant of Guth's grains decomposition from \cite{Gut14}. Since this precise statement does not appear in \cite{Gut14} (the hypotheses in \cite{Gut14} are stated slightly differently), we will provide a proof in Appendix \ref{guthGrainsDecompAppendix}.


### O-frame:GuthGrainsProp@b0394

The fixed passage below (block b0394 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0394]
If $(\tubes,Y)_\delta$ is broad relative to a set of $\rho$ tubes $\tubes_\rho$, then we can apply Proposition \ref{GuthGrainsProp} to each re-scaled set $(\tubes^{T_\rho},Y^{T_\rho})_\delta$.


### O-frame:GuthGrainsProp@b0396

The fixed passage below (block b0396 of `frame:7.3`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0396]
Note that the estimate on the size of $c$ in Corollary \ref{grainsDecompFromBroadCor} omits the term $\mu$ (though this term is used to compensate for the $\delta^{\eps}$ loss in Proposition \ref{GuthGrainsProp}); this is because the weaker estimate  $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$ will be sufficient in the arguments that follow.


### O-frame:grainsDecompFromBroadCor@b0396

The fixed passage below (block b0396 of `frame:7.3`) refers to `grainsDecompFromBroadCor`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

Fixed passage:

[b0396]
Note that the estimate on the size of $c$ in Corollary \ref{grainsDecompFromBroadCor} omits the term $\mu$ (though this term is used to compensate for the $\delta^{\eps}$ loss in Proposition \ref{GuthGrainsProp}); this is because the weaker estimate  $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$ will be sufficient in the arguments that follow.


### O-frame:grainsDecompFromBroadCor@b0397

The fixed passage below (block b0397 of `frame:7.3`) refers to `grainsDecompFromBroadCor`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

Fixed passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-frame:grainsDecomposition@b0419

The fixed passage below (block b0419 of `frame:7.5`) refers to `grainsDecomposition`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0419]
\subsection{Using Moves \#1, \#2, \#3 to prove Proposition \ref{grainsDecomposition}}


### O-frame:replaceGrainsWLongerEnsureLargeC@b0421

The fixed passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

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


### O-frame:grainsDecomposition@b0422

The fixed passage below (block b0422 of `frame:7.5`) refers to `grainsDecomposition`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0422]
We will now match the Conclusions of Proposition \ref{grainsDecomposition} to their counterparts from Moves \#1, \#2, \#3.


### O-frame:grainsDecomposition@b0423

The fixed passage below (block b0423 of `frame:7.5`) refers to `grainsDecomposition`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0423]
\begin{itemize}
	\item Conclusion (A) for Moves \#1, \#2, \#3 matches Conclusion (A) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Items (i) and (iii) for Moves \#1, \#2, \#3 matches Conclusion (B), Items (i) and (iii), respectively, of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (ii) for Moves \#1, \#2, \#3, plus Lemma \ref{bigVolOrFactorFrostmanSlabLem} either yields Conclusion (A), or Conclusion (B), Item (ii) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#1 matches Conclusion (B), Item (iv) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#2, plus the hypothesis $\rho\geq\delta^{1-\boldsymbol{\omega}/100}$, matches Conclusion (B), Item (v) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (v) for Move \#3 matches Conclusion (B), Item (vi) of  Proposition \ref{grainsDecomposition}.
\end{itemize}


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

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block a94c551ebfbc6744e of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a94c551ebfbc6744e]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation}

Kept passage:

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0659

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a94c551ebfbc6744e of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a94c551ebfbc6744e]
\label{findingGoodRotationManyFamilies}
For $\eps>0$, $0<\delta\le\rho\le1$, consider $K\le\delta^{-10}$ families $\tubes_j$ of at most $M$ $\delta$ tubes in $B(0,4)$. There are $\lceil\rho^2/(M\delta^2)\rceil$ translations $\mathcal A$ of length at most $\rho/4$ satisfying
\begin{equation}\label{favorableCKTBd}
\CKT(\bigsqcup_A A(\tubes_j))\lesssim_\eps\delta^{-\eps}\CKT(\tubes_j).
\end{equation}

Kept passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-frame:favorableCKTBdInsideRho@b0661

The fixed passage below (block b0661 of `frame:10.1`) refers to `favorableCKTBdInsideRho`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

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

Fixed passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a94c551ebfbc6744e of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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


### O-frame:GuthGrainsProp@b0704

The fixed passage below (block b0704 of `frame:A`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0704]
Our goal in this section is to prove Proposition \ref{GuthGrainsProp}. For the reader's convenience, we reproduce it here. In what follows, recall that broadness is defined in Definition \ref{broadnessDefnShading}. This definition assumes a small parameter $\beta>0,$ which was defined in Section \ref{broadnessSection}. In Section \ref{broadnessSection}, an explicit value of $\beta$ was chosen, which depends on $\omega$ and $\zeta$. In the results below, however, we will allow $\beta$ to be any positive number (though in $\mathbb{R}^n$, we will always have $\beta\in (0, n-1]$), and subsequent quantities (such as $\eta$ and $K_1$) may depend on $\beta$. In particular, the results proved in this section are applicable in Section \ref{twoScaleGrainsSec}.


### O-frame:GuthGrainsProp@b0706

The fixed passage below (block b0706 of `frame:A`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0706]
To prove Proposition \ref{GuthGrainsProp}, we shall repeatedly apply the Guth-Katz polynomial partitioning theorem \cite{GuKa15} to decompose a (large portion of) $\bigcup_{\tubes} Y(T)$ into a union of thin neighbourhoods of semi-algebraic sets. This idea was first used by Guth \cite{Gut16b, Gut18} in the context of the Fourier restriction problem, and later by Guth and the second author \cite{GuZa18} in the context of the Kakeya problem.


### O-frame:grainsDecompProp@b0715

The fixed passage below (block b0715 of `frame:A`) refers to `grainsDecompProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0713]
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

Fixed passage:

[b0715]
Using Proposition \ref{grainsDecompProp}, we have the following structure theorem about arrangements of tubes.


### O-frame:grainsDecompBroad@b0736

The fixed passage below (block b0736 of `frame:A`) refers to `grainsDecompBroad`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0716]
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

Fixed passage:

[b0736]
Lemma \ref{grainsDecompBroad} says nothing about the shape of the sets $\{E_i\}$. The next result will help us show that a substantial portion of each set $E_i$ must be contained in the $\delta$ neighbourhood of a plane.   The idea is that since the volume of $E_{i}$ is small, each point $x\in E_i$ is broad, and $E_i\cap T$ is dense for each tube $T\in \tubes_i$,  we can find many ``triangles'' formed by three tubes from $\tubes_i$ that pairwise intersect at distinct points. Since every triple of lines that pairwise intersect at distinct points must be coplanar, this in turn forces a significant subset of  $E_i$ to be planar.


### O-frame:EiContainedInPlane@b0743

The fixed passage below (block b0743 of `frame:A`) refers to `EiContainedInPlane`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0737]
\begin{lem}\label{EiContainedInPlane}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and broad with error $\leq \delta^{-\eta}$ (and exponent $\beta$). Suppose that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq \delta^{1-\eta}.
\]
Then there is a plane $\Pi$ so that if we define $\tubes'=\{T\in\tubes\colon T\subset N_{2\delta}(\Pi)\}$, then there is a shading $\{Y'(T)\colon T\in\tubes'\}$ and a number $\mu$ so that
\begin{itemize}
	\item[(a)] $\#\tubes'_{Y'}(x)\sim\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
\item[(b)]
	\begin{equation}\label{mostMassInPlane}
	\sum_{T\in\tubes'}|Y'(T)|  \geq \kappa \delta^{\eps}\sum_{T\in\tubes}|Y(T)|.
	\end{equation}
\item[(c)]
\begin{equation}\label{planeMostlyFull}
\Big|\bigcup_{T\in\tubes'}Y'(T)\Big| \geq \kappa\delta^{1+\eps},
\end{equation}
\end{itemize}
\end{lem}

Fixed passage:

[b0743]
Next, we record the following re-scaled variant of Lemma \ref{EiContainedInPlane}


### O-frame:GuthGrainsProp@b0745

The fixed passage below (block b0745 of `frame:A`) refers to `GuthGrainsProp`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

Fixed passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-frame:LemEiContainedInPlaneRescaled@b0745

The fixed passage below (block b0745 of `frame:A`) refers to `LemEiContainedInPlaneRescaled`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0744]
\begin{cor}\label{LemEiContainedInPlaneRescaled}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds. Let $0<\delta<r\leq 1$ and let $B\subset \RR^3$ be a ball of radius $r$.  Let $(\tubes,Y)_\delta$ be broad with error $\delta^{-\eta}$  (and exponent $\beta$). Suppose that $Y(T)\subset B$ for each $T\in\tubes$, and $\sum_{T\in\tubes}|Y(T)|\geq\delta^\eta \delta^2 r(\#\tubes)$. Suppose furthermore that the tubes in $\tubes$ are contained in a 1 tube $T_1$, and that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq r^2 \delta^{1-\eta}.
\]
Then there is a set $\tubes'\subset\tubes$; a number $\mu$; a shading $Y'(T)\subset Y(T)$, $T\in\tubes'$; a prism $P$ of dimensions comparable to $\delta\times r\times r$ so that each $T\in\tubes'$ satisfies $T\cap P\neq\emptyset$, and $T$ exists $P$ through its long sides, in the sense of Remark \ref{remarkLongEndsExitSquareGrain}. Furthermore, we have
\begin{itemize}
	\item[(a)] $\#\tubes'_{Y'}(x)\sim\mu$ for each $x\in\bigcup_{T\in\tubes'}Y'(T)$.
\item[(b)]
\begin{equation}\label{mostMassInPlaneInsideGrain}
\sum_{T\in\tubes'}|Y'(T)|\geq \kappa \delta^\eps\sum_{T\in\tubes}|Y(T)|.
\end{equation}
\item[(c)]
\begin{equation}\label{planeMostlyFullInsideGrain}
\Big|\bigcup_{T\in\tubes'}Y'(T)\Big|\geq \kappa \delta^{1+\eps}r^2.
\end{equation}
\end{itemize}
\end{cor}

Fixed passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-frame:grainsDecompBroad@b0745

The fixed passage below (block b0745 of `frame:A`) refers to `grainsDecompBroad`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0716]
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

Fixed passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


## Text the new blocks refer to

`FrostmanWolffInheritedUpwardsDownwards` is defined in block b0070 of `frame:4.1` (Section 4.1), fixed:

[b0070]
\begin{rem}\label{FrostmanWolffInheritedUpwardsDownwards}$\phantom{1}$\\
(A) The Frostman Wolff constant is ``inherited upwards'' by covers. More precisely, if $\mathcal{U}$ and $\mathcal{W}$ are collections of convex subsets of $\RR^n$, and if $\mathcal{W}$ is a $K$-balanced cover of $\mathcal{U}$, then
\begin{equation}\label{FrostmanWolffInheritedUpwardsEqn}
\CFC(\mathcal{W})\lesssim K \CFC(\mathcal{U})\quad\textrm{and}\quad \FS(\mathcal{W})\lesssim K \FS(\mathcal{U}).
\end{equation}

\medskip
\noindent (B)
The Katz-Tao Wolff constant is ``inherited downwards'' by covers. More precisely, if $\mathcal{U}$ is a collection of convex subsets of $\RR^n$, and if $W$ is a convex subset of $\RR^n$, then
\begin{equation}
\CKT(\mathcal{U}^W) = \CKT(\mathcal{U}[W]) \leq \CKT(\mathcal{U}).
\end{equation}

\medskip
\noindent (C) The Frostman Slab Wolff Constant is ``sub-multiplicative'' with respect to covers. More precisely, if $\mathcal{U}\prec\mathcal{V}$ are collections of convex subsets of a convex set $W\subset \RR^n$, then in some situations we have that $\FS(\mathcal{U}^W)$ is controlled by $\max_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\FS(\mathcal{V}^W)$. In certain special cases, the same is true for the Katz-Tao Convex Wolff Constant.  See Section \ref{frostmanSlabTransitiveUnderCoversSec} for a precise statement.
\end{rem}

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

`bigVolOrFactorFrostmanSlabLem` is defined in block b0368 of `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14), statement:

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

`cDAndcEAreTrue` is defined in block a35e3573561d2cfbb of `new:complete-scale-closure` (Theorem N3.1), statement:

[a35e3573561d2cfbb]
\label{cDAndcEAreTrue}
Assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold for $0\le\sigma\le2/3$.

`existsTwoScaleGrainsLem` is defined in block a2678323c0aadbdb7 of `new:initial-grain-data` (Lemma N3.2), statement:

[a2678323c0aadbdb7]
\label{existsTwoScaleGrainsLem}
A shaded tube family has a subpower refinement with a balanced partitioning $\rho$ cover, subpower relative broadness error, and $\lessapprox_\delta\rho^{-\boldsymbol\beta}$ active parents per point.\label{findingBroadScale} Assume also $\cE(\boldsymbol\sigma,\boldsymbol\omega)$. For every tolerance $\eps$ and sufficiently small $\eta$, an input of density at least $\delta^\eta$ and $\CKT,\FS\leq\delta^{-\eta}$ either satisfies (A) of \eqref{volumeLowerBoundConclusionA}, for suitable gain and constant, or (C) has a $\delta^\eps$ refinement giving the common move input at tolerance $\eps$ with $a=\delta$.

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

`EiffF`, block b0184 of `EiffF` (Proposition 5.14):

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}
