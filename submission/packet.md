# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: A signed gap proof through the finite flat aspect alternative
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 6e3282526adc408115914044369e35c46bea0c58130865068452b4ee57e2d515 (depth 2), 4166 lines, 78 pages
- resulting state: 0f2abceaa5059b5899afaf5304c75e703999a5b75d530de2afac25f170fefe95 (depth 3), 1955 lines, 37 pages
- cut: 2211 lines (an entry must cut at least 54, one page)
- obligations: 46

## Operations

### Operation 1: remove `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

Removed: the statement below and its 3 proof blocks (26 lines).

[REMOVED b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}


### Operation 2: remove `broadnessUnion` (Lemma 7.12)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

Removed: the statement below and its 0 proof blocks (4 lines).

[REMOVED b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}


### Operation 3: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 4: remove `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 5: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 6: add `new:grains` (Lemma N3.1)

Submitter's reason (a hint, never evidence): Use the proof.

New lemma, label `grainVolume`, printed as Lemma N3.1.

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

[NEW a8b33fb392d24e448]
Apply $\cD(\sigma,0)$ of Theorem \ref{zeroRate} at loss $\omega/2$ for the volume outcome. Monotonicity in the rate gives the concluding assertion.


### Operation 7: add `new:signed` (Theorem N3.2)

Submitter's reason (a hint, never evidence): Prove the least rate is zero.

New theorem, label `signed`, printed as Theorem N3.2.

[NEW afa41f11e60702439]
\label{signed}
\label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{tubeTricotProp}The relative trichotomy and its finite-scale consequences hold with the three alternatives and loads specified in Theorem \ref{flatTrichotomy}.

[NEW a2d816013c6de150d]
Let the three nested round levels have common radii within each level. Suppose the relative lower bounds $b_i$ hold for arbitrary child shadings of density at least $c\lambda$, where $c$ is a small constant and $\lambda$ the fine shade floor. In a radius-$R$ parent put the caps into the end cells, and mark axial length-$R$ cells with child union density at least $c_1b_i$. The unmarked cells cannot carry half the child incidence, by the local hypothesis for small $c_1$. A child contributes at most $O(R)$ of its volume to each cell. Hence the marked cells form a parent shade of density at least a fixed fraction of the current mean. At the first level each marked point already sees the fine union at density $\gtrsim b_i$ in an $O(R)$ ball. At later levels integrate the child ball witnesses over the child union in a marked cell. The common child-ball volume bounds the reverse multiplicity, giving parent-ball density at least the old witness density times $\gtrsim b_i$. Take $c$ below the accumulated fixed density loss. A root witness gives $|U|\gtrsim\prod_i b_i$ for the fine union $U$.

[NEW a7158aa672f6db4c5]
Theorem \ref{flatTrichotomy} gives the relative trichotomy and its finite form in the inherited round charts.

[NEW a6ebbe9a3479921b7]
For a fine family let $N=\#\tubes$, $D=N\delta^2$, $M=\CKT(\tubes)$, $F=\CFC(\tubes)$ and $U=\bigcup_TY(T)$. For $A(s)$, call a sequence $\delta\to0$ critical if its density is subpower and $\log(1/(F|U|))/\log(1/\delta)\to s$. The absolute normalization is equivalent to dividing the union by $D$ when the absolute error is subpower, since $M\sim FD$. Phase packing bounds either population exponent by $2+o(1)$. Retain an individual subpower shade floor and use Lemma \ref{centeredModels}; restricting by count, fixed chart padding, and carrying the contracted shades preserve the critical property by $A(s)$.

[NEW ab7bcde80bca087a5]
The signed exponent is $\pm\log D/\log(1/\delta)$, with plus for subpower $F$ and minus for subpower $M$. For either sign let $\xi_*$ be the supremum of the positive signed population exponents of critical families with the corresponding subpower entering error. If $\xi_*>0$, choose a critical exponent sufficiently close to it. Choose $e$ below the two sticky tolerances at loss $s/2$, $c<\xi_*/4$ and $e'\ll\min(e,c)$. Apply Lemma \ref{convexGaps}, using the Frostman trichotomy in the high case. The every-scale alternative gains by Theorem \ref{WZThm52} or Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[NEW a88f841b88c61b3af]
Let $q_i$ be the gap ratios and $D_i=n_iq_i^2$ their balanced population-volumes, so $D=\delta^{o(1)}\prod_i D_i$. Uniformly over the local parents, $F_i=\delta^{o(1)}$ in the high sign and $F_i=\delta^{o(1)}/D_i$ in the low sign, by $M_i\sim F_iD_i$. Consequently $F=\delta^{o(1)}\prod_i\sup F_i$. Taking the infimum of $F_i|U_i|$ over the local parents and all shadings above the marked-cell floor in gap $i$, the product gives $F|U|\gtrsim\delta^{o(1)}$ times the product of those infima. Each is at least $\gtrsim q_i^{s+\eps}$ by $A(s)$ at any fixed $\eps>0$ on gaps of positive limiting length. On a vanishing gap, packing and one average shade give a subpower lower bound.

[NEW aa69aa2c47956bfaf]
If some gap of positive limiting logarithmic length has signed exponent strictly above $\xi_*$ in its own radius ratio, it has a uniform gain for all its retained parents and all shadings above the marked-cell floor. Otherwise choose successively a parent and shading with $F_i|U_i|\le q_i^{s-h}$ for $h\downarrow0$ on a subsequence tending to zero. Their density and entering test remain subpower in $q_i$, so $A(s)$ makes this a critical sequence at the forbidden signed exponent. Multiply the resulting fixed gain by the two other $A(s)$ bounds as above, taking $\varepsilon$ smaller than the gain times the limiting logarithmic length. This contradicts criticality of the starting sequence.

[NEW a47aa79ad91ec73a8]
The logarithmic population is the sum of the gap logarithmic populations, by balance. Since the long middle gap has length at least $e$, it must have signed exponent at least $\xi_*/2$ in its own ratio on choosing the entering exponent close enough to the supremum. This excludes (B) in the high case, and its (C) gains via marked cells. In the low case use the flat factor argument below. Thus neither signed critical class has a positive population exponent.

[NEW a7ee1e8e76f5a2a1f]
For the low sign use $d$ and $D=nd^2\le d^{\xi_*/2+o(1)}$ in the middle chart. Take $\rho$ at the next mesh radius above $d^{1-2e'}$ up to the mesh subpower loss. Keep an individual subpower shade floor, balance loads and factor the round models of the occupied $\rho$ parents. The transferred tests and the ownership bound give factors $V$ of common normalized widths $a,b,1$ with $\sum_V|V|\lessapprox_\delta D(\rho/d)^2$. If $b/a<\delta^{-w/2}$, this implies $b^2\lessapprox_\delta\delta^{-w/2}d^{\xi_*/2-4e'}\ll d^{2e'}$, after shrinking $w\ll e\xi_*$ and $e'\ll\xi_*$. Also $b\gtrsim\rho$. At the next interior mesh radius $x\ge Cb$, comparable to $b$ up to subpowers, the owned phases of each box lie in an $O(b)$ cluster and meet only $O(1)$ separated $x$ parents. Keep its largest group of whole hosts, preserving a fixed share. Each occupied $x$ parent has a distinct attached box in its fixed dilation by the endpoint comparison. The absolute box test in a padded convex test counting those parents gives an absolute parent bound $\lessapprox_\delta x^2/(ab)$, at most $\delta^{-w/2-o(1)}$, contradicting robustness because density pruning and load choices keep more than $\delta^w$ of original leaves. Thus $b/a\ge\delta^{-w/2}$.

[NEW a9f82ada80c1a6aca]
The factoring proposition gives subpower inner relative tests for the owned $\rho$ hosts after padding. Keep a dyadic host-count class of boxes and the inherited balanced fine loads per host. Each padded box contains its hosts and their descendants. For $J$ of these boxes and $N_f$ retained fine labels, the outer relative error is $\lessapprox_\delta(Jab)^{-1}$. The inner relative errors are $\lessapprox_\delta M_fabJ/(N_fd^2)$ by balance and the entering fine absolute error $M_f$. Lemma \ref{prismProduct} with the middle scale product $db/a$ gains a fixed power over $d^sN_fd^2/M_f$. Lost labels and density cost only subpowers, uniformly on the entering floor.

[NEW a32e1bd069707fc23]
A critical sequence with $F\ge\delta^{-p}$ on a subsequence for some $p>0$ can be thinned to subpower absolute error by drawing $\lceil N/M\rceil$ labels without replacement. Its sampled average shade density is at least half the original mean $\lambda$ with probability at least $\lambda/2$. Round John boxes for positive convex tests to polynomially many boxes of comparable volume, using their side lengths $\gtrsim\delta$. A rounded test has expected sample count at most $2|Q|/|T|$. Hypergeometric Chernoff bounds yield absolute error $O(\log(2/\delta))$ except on probability below $\lambda/2$. Thus $D'\sim1/F$, and $F'|U'|\le\delta^{-o(1)}F|U|$ by $M'=\delta^{-o(1)}$. Applying $A(s)$ shows the sample is critical, contrary to the low sign. Hence $F$ is subpower on every critical sequence. If $M$ has a positive exponent then $D\sim M/F$ does also, contrary to the high sign.

[NEW adef83b5b918c5687]
Take $s=\inf\{t:A(t)\}$, finite by packing at rate $2$. The arbitrary-loss definition gives $A(s)$. If $s>0$, diagonal counterexamples to $A(s-h)$ with $h\downarrow0$ and density exponents tending to zero give a critical sequence. The preceding exclusions make both its errors subpower. Center the critical sequence as above and run the relative case of Lemma \ref{convexGaps} with $e$ below the sticky tolerance at loss $s/2$ and $e'<\nu/2$, where $\nu=s/(20(1+s))$. The short-gap case gains by Theorem \ref{WZThm52}. Inside each $v$ ancestor the retained fine children have local relative error at most $Fv^2N/N_{\rm local}$ up to constants, by testing in the global middle chart of error $F$. Balanced loads $N_{\rm local}\sim N/N_v$ up to subpowers give error at most $F D_v\delta^{o(1)}$, where $D_v=N_vv^2$. Robust failure makes $D_v\ge\delta^{-w+o(1)}$ throughout the interior. If no middle sequence were critical at the prescribed subpower shade floor, diagonal selection as above gives a uniform gain there. The relative normalized product with $A(s)$ on the other gaps would contradict criticality. Relabel such a middle sequence by its own fine radius $\delta$, retaining $N,F,M,U$ for its count, errors and union. This gap has fixed positive logarithmic length, so the entering relative error, shade floor and adjacent mesh ratios are subpower in that radius. Its occupied population $D_v$ is bounded below by a fixed negative power of $\delta$ at all mesh radii in $[\delta^{1-\nu/2},\delta^{\nu/2}]$.

[NEW ab68d3c06a0583d6c]
Put $R=\delta^\nu$. Tile space by $R$-cubes and keep the part of each fine shade in each cube. Its axis segment incident to that cube supplies an indexed centered model of width comparable to $\delta/R$ in its enlarged unit chart. A tube meets $O(R^{-1})$ cubes and contributes at most $O(R\delta^2)$ of shade to each, so deleting pair shades below a sufficiently smaller subpower density leaves $\delta^{o(1)}N/R$ pairs.

[NEW af3a13d2acf014477]
Factor the indexed cell models by Proposition \ref{assignedFactoring}, selecting common physical widths $a,b$ by retained pair weight. For the resulting physical boxes $V$, use identity hosts in Lemma \ref{prismProduct}. Each cell has subpower inner relative errors and inverse outer error at least its total normalized box volume up to subpowers. The carried unions in distinct cubes have disjoint original parts, so with $q=b/R$ this gives $|U|\ge\delta^{o(1)}(\delta q/a)^s\sum_V|V|$. Criticality gives $\sum_V|V|\le\delta^{o(1)}(a/q)^s$.

[NEW aad576c32c22c40bc]
Round $a,q$ upward on the mesh at subpower loss. Since $a\lesssim R$ and $q\gtrsim\delta/R$, missing the interior for both would give $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$. Each box's assigned original unit tubes fit a test of volume $O(|V|R^{-3})$ by prolonging its contained pieces from the cell. The global relative test counts their pairs and gives $\sum_V|V|\gtrsim\delta^{o(1)}R^2$, contradicting the upper bound because $s(1-\nu)>2\nu$.

[NEW ae004634b10aa3a61]
All owned pieces of a box have mutual position separation $O(b)$ in its cell and direction separation $O(q)$, so only boundedly many $q$ parents can have those pieces as descendants. For each owned piece mark the axial section of length comparable to $R$ of its actual $a$ parent near that cell. The section lies in a padded copy of $V$ by the $a$-phase endpoint bound. The marked sections have bounded overlap on each axis, since their cells are on the fixed grid and within $O(R)$ of that axis segment. The balanced fine loads give at least $\delta^{o(1)}N_a/R$ different marked parent--cell pairs. The coarse mean shade density is therefore subpower, and a subpower share of $q$ parents have at least half that mean.

[NEW adb6cd2a9be180bd4]
Shear the $q$ parent along its axis, dividing both slope and intercept differences by $q$. The $Ca$ phase separation makes the fixed-padded round $a/q$ models essentially distinct, including those with empty shades. The summed physical volume of their shades' unions is bounded by $\delta^{o(1)}\sum_V|V|$, by the box charge bound. Thus some retained $q$ parent has normalized union $|U_P|\le\delta^{o(1)}(a/q)^s/D_q$. A normalized convex test of volume $z$ counting $k$ models contains their actual fine descendants in a padded physical test of volume $O(q^2 z)$. The global test then gives $k\le\delta^{o(1)}N_aq^2 z$ and the local relative error satisfies $F_P\le\delta^{o(1)}D_q$. Now $A(s)$ gives $F_P\ge\delta^{o(1)}D_q$ and makes this a critical local sequence. Its absolute error is $\delta^{o(1)}F_P D_a/D_q=\delta^{o(1)}D_a$. At least one of $a,q$ lies in the occupied interior, contradicting the exclusion of fixed-power errors on critical sequences.

[NEW afa60716d2f082b2d]
This rules out a critical middle sequence. The marked-cell argument then rules out the critical sequence at the least admissible rate, so $s=0$.

[NEW a94c226d367d0619f]
For $\cE(\sigma,0)$ let $N=\#\tubes$ and $\ell=\FS$. Clip each positive convex test in the unit ball, with John widths comparable to $a,b,1$. If it counts $k$ tubes, phase packing and the thinnest slab give $k\lesssim\min((ab/\delta^2)^2,\ell Na)$. Thus $m=k\delta^2/(ab)$ obeys $m^{3/2}\lesssim mb/\delta\lesssim\ell N\delta$, also for the supremal test. Apply $A(0)$ and the fixed implications $\cE\Rightarrow\cD$ and $\cE\Rightarrow\TcE$. Monotonicity in the rate gives the equivalence.


### Operation 8: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

Removed: the statement below and its 22 proof blocks (159 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 9: remove `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

Removed: the statement below and its 2 proof blocks (12 lines).

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}


### Operation 10: remove `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 11: remove `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 12: remove `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 13: remove `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 14: remove `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

Removed: the statement below and its 1 proof blocks (13 lines).

[REMOVED b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}


### Operation 15: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 16: remove `bigVolumeOrFineDivisions` (Lemma 11.1)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 17: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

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


### Operation 18: add `new:factoring-extremes` (Proposition N3.3)

Submitter's reason (a hint, never evidence): Prove the ordinary round-tube extreme covering choices within the assigned factoring result.

New proposition, label `factoringConvexSetsProp`, printed as Proposition N3.3.

[NEW aba8d8d4daecfd429]
\label{factoringConvexSetsProp}
The owned rectangular refinement of Proposition \ref{assignedFactoring} exists for round families. After restricting its assigned labels to at least a $\gamma$ share, a further refinement retains at least half of that restriction, with every retained box owning at least $\gamma/4$ times the original mean load. In Proposition \ref{assignedFactoring}, for a set of round tubes one may keep all labels and use the ambient ball as the cover when $\CFC=1$, or use the singleton tubes when $\CKT=1$.

[NEW a969736eef1143e5c]
Apply Proposition \ref{assignedFactoring}. On the restricted assignment graph between boxes and labels, Lemma \ref{graphRefinementLemma} keeps half the edges and enforces the lower load. The previous upper load bound still holds. If $\CFC=1$, then $\CKT\sim Nv$ and the ball owns $N\sim\CKT|B(0,1)|/v$ labels. Its local relative test has error one. If $\CKT=1$, each singleton owns one label, and by hypothesis the resulting cover has absolute error one.


### Operation 19: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

Removed: the statement below and its 5 proof blocks (48 lines).

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}


### Operation 20: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the direct rate proof.

Removed: the statement below and its 18 proof blocks (140 lines).

[REMOVED b0138]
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


### Operation 21: add `new:aspect-family` (Proposition N3.4)

Submitter's reason (a hint, never evidence): Supply the stated result.

New proposition, label `aLLbProp`, printed as Proposition N3.4.

[NEW a011f217afa9f2247]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of indexed boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with at most $\delta^{-10}$ label--box incidences, local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation} The owned flat factors in alternative (C) of Theorem \ref{flatTrichotomy} give the input to (B) within each middle chart, at sufficiently small entering tolerances.

[NEW abf35bad96191687b]
For the general (A) estimate use $\cE(\sigma,0)$ from Theorem \ref{zeroRate} at loss $\eps$. The remaining factor $(\delta b/a)^\omega(\ell')^{-\sigma}$ is bounded. A local slab bound has the required lower floor by its ambient test, and at singleton scale one may use $\ell'=1$. For the full-cover input to (B), every original fine label occurs, so its containment-pair bound gives the required mean density. Use $A(0)$ from Theorem \ref{zeroRate} and identity hosts in Lemma \ref{prismProduct} at loss $\eps/2$ and tolerance at least $2\eta$, giving $\gtrsim_\eps\delta^\eps$ for $2\eta<\eps/2$. Now $(\delta b/a)^\omega\lesssim1$ and phase packing bounds $(\#\tubes)^{1/2}|T|$.

[NEW a792dbf397747b0ff]
For alternative (C) of Theorem \ref{flatTrichotomy}, use its indexed owned groups as these groups in the middle chart. Since its fine radius ratio $d$ satisfies $\delta\lesssim d\le\delta^e$, a sufficiently small $\delta$-power tolerance and the full shades in the finite statement give the label balance, two relative tests and density in (B) at scale $d$. The local absolute test of that alternative gives the corresponding $d$-power test on the individual $b$-neighborhoods.


### Operation 22: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Use the direct zero-rate theorem under the retained statement.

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


### Operation 23: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Use the direct zero-rate theorem under the retained statement.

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


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a535c57bced8e3e0d]
Theorem \ref{zeroRate} gives $\cE(\sigma,0)$ and $\cD(\sigma,0)$. Monotonicity gives both estimates at every $\omega\ge0$.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a1dc2841085cf617a]
Use the estimate $\cD(\sigma,0)$ from Theorem \ref{zeroRate} at $\sigma=1/2$.


## Obligations

### O-proof:new:grains

Is the proof of the new unit `new:grains` (operation above) a complete and correct proof of its statement?

### O-proof:new:signed

Is the proof of the new unit `new:signed` (operation above) a complete and correct proof of its statement?

### O-proof:new:factoring-extremes

Is the proof of the new unit `new:factoring-extremes` (operation above) a complete and correct proof of its statement?

### O-proof:new:aspect-family

Is the proof of the new unit `new:aspect-family` (operation above) a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:improvingProp@b0033

The kept passage below (block b0033 of `frame:1.3`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

Old text of `improvingProp`:

[REMOVED b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

New text of `improvingProp`:

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

Kept passage:

[b0033]
Propositions \ref{equivDE} and \ref{improvingProp} lead to a self-improving property for $\cE(\sigma,\omega)$ (or equivalently, for $\cD(\sigma,\omega)$). Since the collections of tubes in the definitions of $\cE$ and $\cD$ are essentially distinct and are contained in the unit ball, we always have $\#\tubes\lesssim\delta^{-4}$, and thus we can ``trade'' an improvement in $\omega$ for an improvement in $\sigma$. In particular, Proposition \ref{improvingProp} tells us that $\cE(\sigma,\omega)\implies\cD(\sigma-g(\sigma,\omega)/4,\omega)$.


### O-ref:improvingProp@b0034

The kept passage below (block b0034 of `frame:1.3`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0034]
By applying Propositions \ref{equivDE} and \ref{improvingProp}, we can upgrade an initial estimate $\cD(\sigma,\omega)$ to the improved estimate $\cD(\sigma-g(\sigma,\omega)/4,\omega)$. We can then iterate this process. In order to begin the iteration, we must prove that $\cD(\sigma,\omega)$ is true for some $\omega>0$ and $0\leq\sigma\leq 2/3$. In \cite{Wol95}, Wolff proved that every Kakeya set in $\RR^n$ has Hausdorff dimension at least $\frac{n+2}{2}$. In Appendix \ref{WolffHairbrushSec}, we will use a similar argument to show that $\cD(1/2,0)$ is true:


### O-ref:improvingProp@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:cDAndcEAreTrue@b0040

The kept passage below (block b0040 of `frame:1.3`) refers to `cDAndcEAreTrue`. That label was defined by text this entry removes and is now defined by the new block afa41f11e60702439 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `cDAndcEAreTrue`:

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

New text of `cDAndcEAreTrue`:

[NEW afa41f11e60702439]
\label{signed}
\label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{tubeTricotProp}The relative trichotomy and its finite-scale consequences hold with the three alternatives and loads specified in Theorem \ref{flatTrichotomy}.

Kept passage:

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows


### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block aba8d8d4daecfd429 of `new:factoring-extremes`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aba8d8d4daecfd429]
\label{factoringConvexSetsProp}
The owned rectangular refinement of Proposition \ref{assignedFactoring} exists for round families. After restricting its assigned labels to at least a $\gamma$ share, a further refinement retains at least half of that restriction, with every retained box owning at least $\gamma/4$ times the original mean load. In Proposition \ref{assignedFactoring}, for a set of round tubes one may keep all labels and use the ambient ball as the cover when $\CFC=1$, or use the singleton tubes when $\CKT=1$.

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block aba8d8d4daecfd429 of `new:factoring-extremes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block aba8d8d4daecfd429 of `new:factoring-extremes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `PropALLbPropConclusionBEstimate`:

[REMOVED b0138]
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

New text of `PropALLbPropConclusionBEstimate`:

[NEW a011f217afa9f2247]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of indexed boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with at most $\delta^{-10}$ label--box incidences, local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation} The owned flat factors in alternative (C) of Theorem \ref{flatTrichotomy} give the input to (B) within each middle chart, at sufficiently small entering tolerances.

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `eq: 5.1`:

[REMOVED b0138]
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

New text of `eq: 5.1`:

[NEW a011f217afa9f2247]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of indexed boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with at most $\delta^{-10}$ label--box incidences, local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation} The owned flat factors in alternative (C) of Theorem \ref{flatTrichotomy} give the input to (B) within each middle chart, at sufficiently small entering tolerances.

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `aLLbProp`:

[REMOVED b0138]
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

New text of `aLLbProp`:

[NEW a011f217afa9f2247]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of indexed boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with at most $\delta^{-10}$ label--box incidences, local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation} The owned flat factors in alternative (C) of Theorem \ref{flatTrichotomy} give the input to (B) within each middle chart, at sufficiently small entering tolerances.

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:PropALLbPropGen@b0142

The kept passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `PropALLbPropGen`:

[REMOVED b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{prop}

New text of `PropALLbPropGen`:

[NEW a011f217afa9f2247]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of indexed boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with at most $\delta^{-10}$ label--box incidences, local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation} The owned flat factors in alternative (C) of Theorem \ref{flatTrichotomy} give the input to (B) within each middle chart, at sufficiently small entering tolerances.

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:PropALLbPropGen@b0143

The kept passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0150]
\noindent {\bf Situation 2.}
Suppose that for each $P\in\mathcal{P}$, we have $\CKT(\mathcal{P}[N_b(P)])\leq K,$ for some $K\geq 1$. This means that the Katz-Tao Convex Wolff constant of $\mathcal{P}$ might be large, but if we restrict attention to those prisms $\mathcal{P}'$ contained inside a tube of diameter $b$, then the Katz-Tao Convex Wolff constant of $\mathcal{P}'$ is small (this is the setup for Item (B) of Proposition \ref{aLLbProp}). Then for each $\rho\in[a,b]$ and $P\in\mathcal{P}$ we have
$
\#\mathcal{P}[N_\rho(P)]\lesssim K \frac{\rho\cdot b\cdot 1}{a\cdot b\cdot 1} =K\frac{\rho}{a},
$
and hence $D\lesssim K^{1/2}.$


### O-ref:aLLbProp@b0219

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:PropALLbPropGen@b0239

The kept passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a011f217afa9f2247 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0258]
When $\eps<\omega$, the conclusion of Theorem \ref{WZThm52} gives a volume estimate that is superior to the volume estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. However, the hypotheses of Assertion $\cE(\sigma,\omega)$ are weaker. The next result says that for every collection $\tubes$ of tubes that satisfies the Frostman Convex Wolff axioms, at least one of the following must occur:
\begin{itemize}
	\item[(A)] $\tubes$ satisfies the hypothesis of Theorem \ref{WZThm52}. This is good, provided we select $\eps<\omega$.
	\item[(B)] At a suitable scale, $\tubes$ satisfies the Katz-Tao Convex Wolff axioms with error roughly 1. This is good, if we know that $\cD(\sigma,\omega_1)$ is true for some $\omega_1<\omega.$
	\item[(C)] At a suitable scale, $\tubes$ is factored by flat rectangular prisms, and thus satisfies the hypotheses of Proposition \ref{aLLbProp}. This is good, since it gives a stronger volume estimate than $\cE(\sigma,\omega)$.
\end{itemize}
The precise statement is as follows.


### O-ref:tubeTricotProp@b0260

The kept passage below (block b0260 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block afa41f11e60702439 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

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

[NEW afa41f11e60702439]
\label{signed}
\label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{tubeTricotProp}The relative trichotomy and its finite-scale consequences hold with the three alternatives and loads specified in Theorem \ref{flatTrichotomy}.

Kept passage:

[b0260]
\noindent We will defer the proof of Proposition \ref{tubeTricotProp} to Section \ref{tubeTricotProp}.


### O-ref:tubeTricotProp@b0261

The kept passage below (block b0261 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block afa41f11e60702439 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block afa41f11e60702439 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW afa41f11e60702439]
\label{signed}
\label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{tubeTricotProp}The relative trichotomy and its finite-scale consequences hold with the three alternatives and loads specified in Theorem \ref{flatTrichotomy}.

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:tubeTricotProp@b0288

The kept passage below (block b0288 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block afa41f11e60702439 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:tubeTricotProp@b0289

The kept passage below (block b0289 of `frame:6.1`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block afa41f11e60702439 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0289]
\subsection{Proof of Proposition \ref{tubeTricotProp}: A factoring trichotomy}$\phantom{1}$\\


### O-ref:grainsDecomposition@b0322

The kept passage below (block b0322 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

Kept passage:

[b0322]
The purpose of this section is to prove a structural statement for unions of $\delta$ tubes in $\RR^3$, in the spirit of the Katz-\L{}aba-Tao and Guth results described above. This is Proposition \ref{grainsDecomposition} below. As discussed in the introduction, Proposition \ref{grainsDecomposition} is a key step in the proof of Proposition \ref{improvingProp}---Proposition \ref{grainsDecomposition} helps us find the correct scales and arrangements of convex sets to which we can apply Assertion $\cE(\sigma,\omega)$.


### O-ref:improvingProp@b0322

The kept passage below (block b0322 of `frame:7`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0322]
The purpose of this section is to prove a structural statement for unions of $\delta$ tubes in $\RR^3$, in the spirit of the Katz-\L{}aba-Tao and Guth results described above. This is Proposition \ref{grainsDecomposition} below. As discussed in the introduction, Proposition \ref{grainsDecomposition} is a key step in the proof of Proposition \ref{improvingProp}---Proposition \ref{grainsDecomposition} helps us find the correct scales and arrangements of convex sets to which we can apply Assertion $\cE(\sigma,\omega)$.


### O-ref:grainsDecomposition@b0323

The kept passage below (block b0323 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0323]
In brief, Proposition \ref{grainsDecomposition} explores what happens when we cover an arrangement of $\delta$-tubes by $\rho$-tubes, apply (a variant of) Guth's grains theorem inside each re-scaled $\rho$-tube, and then analyze how the resulting grains coming from the $\delta$ tubes inside different $\rho$-tubes interact. The specific hypotheses and conclusions of Proposition \ref{grainsDecomposition} are somewhat technical; they were adapted to match the needs of the arguments in Section \ref{refinedInductionOnScaleSec}. In order to state Proposition \ref{grainsDecomposition} we will require a few definitions.


### O-ref:grainsDecomposition@b0333

The kept passage below (block b0333 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0333]
\noindent An overview for the proof of Proposition \ref{grainsDecomposition} is outlined in Section \ref{twoScaleGrainsDecompIntro}.


### O-ref:grainsDecomposition@b0334

The kept passage below (block b0334 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0334]
\medskip
\noindent{\bf Fixing $\omega$ and $\sigma$}. In our proof of Proposition \ref{grainsDecomposition}, the values of $\omega>0$, $\sigma\in(0,2/3]$ and $\zeta>0$ will never change. Thus to simplify our exposition below, we will fix values of $\boldsymbol{\omega}$, $\boldsymbol{\sigma},$ and $\boldsymbol{\zeta}$, which will remain unchanged throughout Sections \ref{twoScaleGrainsSec} and \ref{moves123Sec}. In particular, some of our definitions (such as Definition \ref{broadnessDefn}, which defines broadness) will depend on these quantities. By fixing them in advance, we can suppress this dependence.


### O-ref:grainsDecomposition@b0419

The kept passage below (block b0419 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0419]
\subsection{Using Moves \#1, \#2, \#3 to prove Proposition \ref{grainsDecomposition}}


### O-ref:WiderGrainsSmallCKT@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `WiderGrainsSmallCKT`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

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

The kept passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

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

The kept passage below (block b0421 of `frame:7.5`) refers to `squareGrainsGetLonger`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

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

The kept passage below (block b0422 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0422]
We will now match the Conclusions of Proposition \ref{grainsDecomposition} to their counterparts from Moves \#1, \#2, \#3.


### O-ref:bigVolOrFactorFrostmanSlabLem@b0423

The kept passage below (block b0423 of `frame:7.5`) refers to `bigVolOrFactorFrostmanSlabLem`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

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

The kept passage below (block b0423 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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


### O-ref:improvingProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:improvingProp@b0681

The kept passage below (block b0681 of `frame:11`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0681]
\section{Multi-scale analysis and the proof of Proposition \ref{improvingProp}}


### O-ref:improvingProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `improvingProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `improvingProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a46505c9b6f2a025b of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


## Text the new blocks refer to

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`assignedFactoring` is defined in block a00671d15d5393407 of `new:owned-round-factors` (Proposition N2.1), statement:

[a00671d15d5393407]
\label{assignedFactoring}
For a nonempty indexed family of $N$ round $\delta$-tubes of common volume $v$ in the unit ball, put $K=C(1+\log(N/\delta))^3$ for a dimensional $C$. A refinement $\tubes'$ of at least $N/K$ labels has a cover by congruent rectangles $\mathcal W$ of long width comparable to one, with each whole label assigned to a containing rectangle. The owned loads are $K$-balanced and at least $K^{-1}\CKT(\tubes')|W|/v$. The cover has absolute convex error at most $K$ and the owned groups have relative convex error at most $K$ in their factor charts. The rectangles stay in a fixed John dilate of any convex body $R$ containing the input.

`centeredModels` is defined in block a21b841b86ec07695 of `new:phase-mesh-and-gaps` (Lemma N2.6), statement:

[a21b841b86ec07695]
\label{centeredModels}
For a fixed $C>100$, every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant share of its labels, with cap aperture and center norms at most $1/1000$. They contain the corresponding tubes contracted by $1/1000$, with both convex errors increased by at most constants. Write the axes as $(z,p+zu)$ in this cap. \label{phaseMesh}For each fixed positive integer $L$, a centered family with these cap and center bounds and fine radius $\delta$ has, for small enough $\delta$, a subpower refinement in a balanced partitioning round mesh of radii $r_i=\delta^{i/L}$, $0\le i\le L$, with $Cr_i$-separated phases $(p,u)$ at each level.
\label{convexGaps} On sequences of these centered families with subpower absolute or relative convex error take $1\ll L\ll\log(1/\delta)$, where subpower means $\delta^{o(1)}$. Fix $0<e'<e<1/20$. Along a subsequence retain a subpower share of leaves with either the corresponding every-scale tests at $\delta^{-e+o(1)}$ error, or three balanced round gaps at radii $1,\theta,\tau,\delta$ with subpower local errors of that kind and $d=\tau/\theta\le\delta^e$. In the latter case some $w>0$ works in each middle parent for every selection of whole $\tau$ subtrees retaining $\delta^w$ of its leaves. At each inherited relative radius in $[d^{1-e'},d^{e'}]$, the occupied ancestors have absolute error above $\delta^{-w}$ for the absolute test, or some ancestor has retained child relative error above $\delta^{-w}$ for the relative test. \label{inheritedRoundChart} In a selected middle parent its axis shear produces a comparable separated round hierarchy with the same ownership, loads and convex tests up to fixed factors.

`convexGaps` is defined in block a21b841b86ec07695 of `new:phase-mesh-and-gaps` (Lemma N2.6), statement:

(printed above)

`flatTrichotomy` is defined in block a112c7eece792a13a of `new:conditional-flat-trichotomy` (Theorem N2.7), statement:

[a112c7eece792a13a]
\label{flatTrichotomy}
Under $A(s)$ with $0<s\le2$, fix small $c,e>0$ and $e'\ll\min(c,e)$. For a sequence with subpower entering Frostman error, along a subsequence there are the subpower refinements of Lemma \ref{convexGaps}, yielding (A) its every-scale tests or its three gaps. In the latter case either (B) with common middle load $n$ up to subpowers and radius ratio $d$, the normalized population $D=nd^2$ is at most $d^{-c+o(1)}$, or (C) in every middle parent, every shading above a prescribed subpower density floor has a further flat rectangular factorization giving relative volume $\gtrsim d^s\delta^{-h}$ for some $h>0$. The gain $h$ is uniform on that floor along the retained sequence. The trichotomy also holds at finite scales in the following sense. For any $\gamma>0$ there are $\eta,h_0>0$ such that an entering relative error at most $\delta^{-\eta}$ admits a $\delta^\gamma$ refinement for all sufficiently small $\delta$. In (A) use error $\delta^{-2e}$. Otherwise the local relative errors on the three gaps are at most $\delta^{-\gamma}$, with $d\le\delta^e$. In (B) the middle absolute error is at most $\delta^{-2c}$ and its normalized population is at least $\delta^\gamma$. In (C) the fine population of each middle chart has balanced owned rectangular factors with $b/a\ge\delta^{-h_0}$, inner and outer relative errors at most $\delta^{-\gamma}$, and local absolute error at most $\delta^{-\gamma}$ on the boxes in each $b$-neighborhood. Use the centered middle round models supplied by \ref{inheritedRoundChart}. \label{hostAttachment} Within an entering round parent, for owned factors of short widths $a,b$, this attachment at a mesh radius $x\ge Cb$ transfers the owned relative tests at cost $\lessapprox_\delta x^2/(ab)$. If the boxes have subpower absolute error, then this also bounds the occupied $x$ parents' absolute error.

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}

`katzTaoEveryScaleStickyKakeyaThm` is defined in block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2), statement:

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`movesParallelStructureSec` is defined in block b0401 of `frame:7.4` (Section 7.4), heading:

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

`prismBound` is defined in block a3065a87dcbca48ae of `new:prism-bound` (Lemma N2.4), statement:

[a3065a87dcbca48ae]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$ suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}/F$ on nonempty $\delta^\eta$-dense tube families of arbitrary relative convex Frostman error $F$. Under $A(s)$, fix $C>0$. For each $\eps>0$ and suitably small $\eta>0$, an indexed nonempty $\Delta^\eta$-dense family of at most $\Delta^{-C}$ affine round tubes or boxes of John dimensions $a,b,1$ in a fixed ball, $0<\Delta\lesssim a\le b\lesssim1$, has shaded volume $\gtrsim\Delta^\eps b^s/F$ at arbitrary relative convex error $F$.

`prismProduct` is defined in block aef0f74be02abe1bc of `new:rectangular-product` (Lemma N2.5), statement:

[aef0f74be02abe1bc]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty indexed rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a nonempty group of indexed fine $\delta$-tubes of local relative error at most $F_{\rm in}$. Their total fine shade incidence is positive, with aggregate density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. The total number of indexed fine label--box incidences is polynomial in $1/\delta$, allowing a label in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host.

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
