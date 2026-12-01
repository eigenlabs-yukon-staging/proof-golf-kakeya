# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: One actual factor at the first crossing
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 08e8fa0c701e7bb2173857282441b03174d58c9753066f88485925ba1c935c84 (depth 4), 2101 lines, 39 pages
- resulting state: 4c42a9caa4d719180ea1d8159d48b1380b50dd7a09223a154580fd1ff64f94b0 (depth 5), 2047 lines, 38 pages
- cut: 54 lines (an entry must cut at least 54, one page)
- obligations: 14

## Operations

### Operation 1: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Use weighted transverse slab incidence.

Removed: the statement below and its 9 proof blocks (72 lines).

[REMOVED b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}


### Operation 2: remove `prismsWithTangentPlanes` (Corollary 5.13)

Submitter's reason (a hint, never evidence): Use the angular diameter of the incident planes.

Removed: the statement below and its 0 proof blocks (8 lines).

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}


### Operation 3: add `new:weighted-transverse-prisms` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Apply the slab overlap bound to spaced reference points.

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N5.1.

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

[NEW ac2e445cf8072abb8]
The finite angular lower bound requires $E_0=Y_0(P_0)\subset\bigcup_PY(P)$. Put $H=1+|\log a|$, and $h=c_0\lambda b\theta/H$. If $h\lesssim a$, use $\lambda a\gtrapprox_a\lambda^4 b\theta$. Otherwise choose partners at angles at least $\theta/2$ and keep a dyadic class $\varphi$ of anchor mass $\gtrsim\lambda abc/H$. Put $r=h/\varphi\in[a,\min(1,b/100)]$. The $3r$ tangential face collars cost $O(ra(b+c))$, less than half this mass for small $c_0$.

[NEW aa892c8ac13902b70]
Partition the anchors into cubes of side $r/100$. At each anchor choose a partner of angle comparable to $\varphi$ and take its shade in the $r$-ball. This portion is inside $N_{b\theta}(P_0)$ since its tangential coordinates stay between the reference faces and its normal displacement is $O(a+\varphi r)$. In one cube divide normal and tangential coordinates by $h$ and $r$ respectively. The anchors now lie in a bounded $t\times1\times1$ box with $t=a/h$. Each companion portion lies in a slab of this size, and regularity gives it volume $\gtrapprox_a\lambda t$. The rescaled slab normals have uniformly positive tangential projection because $r\varphi=h$.

[NEW a5c14d35406991cc9]
Select one fixed small cap of partner normals by anchor mass. Fubini along a direction in the reference plane transverse to their slab faces gives a line containing anchor length $\gtrsim M/t$ if the normalized entering mass is $M$: the perpendicular projection has area $O(t)$. Pick $\gtrsim M/t^2$ anchors spaced by $t$ there. Use one $O(t)\times1\times1$ enclosing slab per chosen partner containing its anchor. A convex test containing $j$ such slabs contains their anchor span and one full slab face, hence has volume $\gtrsim jt$ by transversality, also for $j=1$. Lemma \ref{cordobaLem} yields normalized union $\gtrapprox_a\lambda^2 M/t$. Undo the chart and sum: the enlarged physical cubes overlap boundedly, so the volume is $\gtrapprox_a \lambda^2(h/a)(\lambda abc/H)\gtrapprox_a\lambda^4 b\theta bc$.


### Operation 4: add `new:transverse-prism-family` (Corollary N5.2)

Submitter's reason (a hint, never evidence): Recover the tangent diameter conclusion from one transverse witness.

New corollary, label `prismsWithTangentPlanes`, printed as Corollary N5.2.

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

[NEW a59bf5e15ba28251f]
For each shaded point of $P_0$, one member of the pair attaining the angular diameter makes angle at least half that diameter with $P_0$. Thus Lemma \ref{OnePrismWithTangentPlanes} applies with $\theta=\max(a/b,\min(1,\theta_{\operatorname{min}}/3))$. Its neighborhood is contained in the one in the claim and has comparable volume.


### Operation 5: patch `new:tube-trichotomy` (Proposition N1.5)

Submitter's reason (a hint, never evidence): Inspect the actual factoring output and use one overloaded factor to contradict the first crossing.

Removed by this operation (3 blocks):

[REMOVED a2b0af96cda4f47de]
Write $n_r=\#\tubes_r$ for the balanced retained cover sizes. Write $D_r=(n_\tau/n_r)(\tau/r)^2$. Take the first mesh radius $\rho\in[\delta_i,1]$ with $D_\rho\ge\delta^{100\eta}$, which exists by the inherited global Frostman test at $\tau$ and the singleton test there. If $\rho=\delta_i$, the upper test just proved gives (B.ii), and the inherited upper Frostman test gives (B.iii). Otherwise the previous mesh radius $q=\delta^{1/N}\rho$ has $D_q<\delta^{100\eta}$, and phase packing gives $D_\rho\lesssim(\rho/q)^2D_q$. Thus
\begin{equation}\label{minimalCoverOfTubesByRhoUpperLower}\label{minimalCoverOfTubesByRho}
\delta^{100\eta}\le D_\rho\le\delta^{50\eta}.
\end{equation} Fix $s_0=c(1+\log(1/\delta))^{-C}$ with $c$ small and $C$ large so that factoring in any $\rho$ parent retains at least $10s_0$ of its intermediate tubes. If in at least half the $\rho$ parents a restriction retains at least an $s_0$ fraction of their $\tau$ tubes and satisfies
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC(\tubes_\tau^{T_\rho})\le\delta^{-\zeta_2/2},
\end{equation}
keep a dyadic range of their retained $\tau$ loads, with their complete fine groups. The absolute tests are bounded by the relative error times $O(D_\rho)$; the within-parent retention gives the required lower population. This gives (B.ii), and (B.iii) follows from the inherited upper Frostman test.

[REMOVED ad1849417f561656a]
In every remaining $\rho$ parent $R$, factor the actual intermediate family by Proposition \ref{factoringConvexSetsProp} using $R$ as container and sufficiently large fixed padding. Its retained intermediate family is an eligible restriction for \eqref{goodFrostmanBoundTauInsideRho}, by the choice of $s_0$, and fails that test. Denote the absolute convex error of this retained family by $m_R$. Its population is at least an $s_0$ fraction of the entering count, so \eqref{minimalCoverOfTubesByRhoUpperLower} gives $m_R\gtrapprox_\delta\delta^{-\zeta_2/2+100\eta}$. Retain the original fine groups of the surviving intermediate tubes. Select common physical short sides $s,t$ and a dyadic class of assigned intermediate loads by incidence, keeping a subpower fraction of the entering intermediate population. Each actual factor $V$ has load $\gtrapprox_\delta m_R st/\tau^2$. The parent population bound in \eqref{minimalCoverOfTubesByRhoUpperLower} implies $st\lessapprox_\delta\delta^{\zeta_2/2-50\eta}\rho^2$. The contained tubes give $s\gtrsim\tau$. If $s\ge\delta^{\zeta_2/75}t$, take the first mesh radius $t'$ above a fixed multiple of $t$. It is below $\rho$ with a fixed power margin. If $t'<\delta_i$, the assigned tubes meet only boundedly many old $\delta_i$ parents by their phase coordinates, and their own test box of physical volume $O(t'^2)$ and \eqref{goodKatzTaoBoundTauInsideRhoI} bound their count by $\lessapprox_\delta\delta^{-5\gamma}(t'/\tau)^2$. This contradicts the load lower bound.

[REMOVED a9cbe9531e4ea9d98]
If $t'\ge\delta_i$, each factor's intermediate tubes meet $O(1)$ original $t'$ parents by phase comparison. Balance and the retained intermediate population give a subpower share of those parents. There are at most $\lessapprox_\delta\delta^{\zeta_2/2-100\eta}n_\tau\tau^2/(st)$ factors by their disjoint assigned intermediate loads. Therefore $D_{t'}\gtrapprox_\delta\delta^{-2\zeta_2/5}$, contradicting the minimality of $\rho$. So the factors are flat. Retain one dyadic class of actual assigned fine loads after restoring all complete fine groups, which costs only a fixed fraction by the two intermediate load balances. Apply the rectangular assembly already described with current parent radius $\rho$. Within a $\rho$ parent, any fine tube in a final box puts its $\tau$ parent in the old factor's fixed padded dilate by endpoint comparison and $s\gtrsim\tau$. Use that padding for the intermediate factorer, so its uniqueness gives fine-label uniqueness. The below convex Frostman error for its fine labels is $\lessapprox_\delta\delta^{-5\gamma}$: Lemma \ref{KTWSubMultiplicativeTubes} multiplies the local upper test on the assigned intermediate tubes in a factor and the relative upper tests of their actual fine groups. If the factor has $k$ intermediate tubes of balanced fine load $n$, the two absolute constants are bounded by a subpower multiple of $k|T_\tau|/|V|$ and by $\lessapprox_\delta\delta^{-5\gamma}n|T|/|T_\tau|$, respectively. Their product bounds the fine absolute test and dividing by the fine population-volume per factor gives the claimed error. This assembly has the other required tests with subpower losses and original global loss $\delta^{-\eta}$. Since $\gamma=\zeta_3/1000$, the second flat alternative holds.


### `new:tube-trichotomy` (Proposition N1.5) after this entry, in full

[abc1c6dbeb3a1e6a6]
\label{tubeTricotProp}
Fix $1\ge\zeta_1\ge\zeta_2\ge\zeta_3>0$. For $\eta>0$ sufficiently small, a nonempty family $\tubes$ of $\delta$-tubes with $\CFC(\tubes)\le\delta^{-\eta}$ admits centered tube models of a constant fraction of its labels in one narrow cap, containing the corresponding contracted tubes after a fixed similarity. A subpower refinement of these models satisfies one of the following, with $\delta$ now the model radius. For sufficiently small input radius use the input directly if it is already centered in a cap of aperture $1/1000$ with centers in $B(0,1/1000)$.
\begin{enumerate}
\item[(A)] The refined family satisfies the every-scale Frostman convex tests at error $\delta^{-\zeta_1}$ in Definition \ref{convexAtEveryScaleFromAssouadPaper}.
\item[(B)] There are $\delta\le\tau\le\delta^{\zeta_1/5}\rho<\rho\le1$ and balanced partitioning covers $\tubes_\tau$ of the refinement and $\tubes_\rho$ of $\tubes_\tau$. Every $\tau$ parent has relative fine error $\CFC(\tubes^{T_\tau})\lesssim\delta^{-\zeta_2}$. Every $\rho$ parent has at least $\delta^{\zeta_2}(\rho/\tau)^2$ intermediate tubes and $\CKT(\tubes_\tau^{T_\rho})\lesssim\delta^{-\zeta_2}$. The coarse family has $\CFC(\tubes_\rho)\lessapprox_\delta\delta^{-\eta}$.
\item[(C)] Let $\gamma=\zeta_3/1000$. There is an essentially distinct, balanced partitioning cover by congruent $a\times b\times2$ boxes, $\delta\le a<b\le1$. The errors of balance, both relative convex Frostman tests, and $\max_W\CKT(\mathcal W[N_b(W)])$ are all $O(\delta^{-2\eta})$ if $a\le\delta^{\gamma/2}b$, or all $O(\delta^{-\zeta_3})$ with $a\le\delta^{\zeta_2/100}b$.
\end{enumerate}

[a0ca19919e2074674]
If the input radius lies above a fixed small cutoff depending on the tolerances, phase packing bounds the population. Keep one label, contract by $1/1000$, and center and extend its axis as below. For its model radius $d$, one enclosing $2d\times1\times2$ box gives (C), since $2d\le d^{\gamma/2}$. All its tests have bounded errors depending only on the cutoff.  Apply Lemma \ref{centeredTubeModels} when normalization is required and use Lemma \ref{balancedPhaseMesh} at the model radius with $M=N=\lceil1/\eta\rceil$, writing its radii as $\delta_i$.

[a577ac85be236e686]
Process the mesh from the fine tubes to the root. Factor each current normalized parent by Proposition \ref{factoringConvexSetsProp} with that parent as container and fixed large padding. Mark its output Type 1 when some actual factor has normalized volume at least $\delta^{\zeta_1/2}$, and Type 2 otherwise. In Type 1 the selected congruent model boxes have comparable volume after clipping, so every retained factor has relative volume $\gtrsim\delta^{\zeta_1/2}$. Sum the below-factor tests on the intersections with a test body, dividing by the total assigned load; this gives $\CFC\lessapprox_\delta\delta^{-\zeta_1/2}$ on the retained parent family. If the Type 2 outputs hold at least half the retained leaf count, keep their actual factors and stop at this first failure. Otherwise take the Type 1 outputs and rebalance from fine to coarse. At each previous level, after the finer choices, discard nodes below a sufficiently small subpower share of their entering leaf count, then select one dyadic class. The cutoff costs at most that share times the old population by disjointness. Later deletions remove whole earlier nodes. The earlier lower tests lose only the inverse within-node retention. If every level passes, the balanced covers inherit the global upper Frostman bound. Their scale ratios and local lower tests give (A) by the margin over the Type 1 exponent.

[af57f7f3e8d377cb5]
Use the actual Type 2 factors of the failing level. Select common physical short John sides $a,b$ of the clipped factors and one dyadic class of assigned fine loads by fine count, retaining only parents with subpower relative retention and balancing by a dyadic class. Call the normalized surviving factors $\mathcal W_{T_{\delta_i}}$. Their lengths are comparable to one since they contain unit fine segments. The clipped factors are inside their parent and their padded rectangular boxes have comparable dimensions. Whole-factor selection preserves the local upper and lower tests and the retained loads. A half-overlap of clipped factors has diameter $\gtrsim1$ by their short-side cross sections, forcing their parents' slope and intercept phases within $O(\delta_i)$. Near-parent conflicts have bounded degree by essential distinctness and phase packing. Keep one color by fine count. Factors in a common parent are already essentially distinct by factoring. The physical union $\mathcal W$ is therefore essentially distinct, and the failed volume test gives
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim\delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

[a3b2086f72eeb95fa]
Since $\mathcal{W}$ is a $\approx_\delta 1$ balanced cover of $\tubes$, and $\CFC(\tubes)\lessapprox_\delta\delta^{-\eta}$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), we have $\CFC(\mathcal{W})\lessapprox_\delta\delta^{-\eta}$; we will select $\eta>0$ sufficiently small so that $\CFC(\mathcal{W})\lesssim\delta^{-\zeta_3}$. If $a\le\delta^{\gamma}b$, use the following flat assembly. Enlarge both short sides to common sizes within the padding. Center the length-two interval at the extreme longitudinal projections of the assigned tube hull in the unit ball. Each old factor contains a unit tube, so this remains within fixed padding. Write $a,b$ for the final short sides; the $\delta^{\gamma}$ threshold absorbs fixed enlargement in the declared $\delta^{\gamma/2}$ margin. Same-parent half-overlap conflicts have subpower degree by the upper convex test on a fixed John dilate. A shared unit tube or half-overlap across parents forces nearby phases. At the current parent radius $r$ (first $\delta_i$, later $\rho$), color the parents by phase, then color the factors within each retained parent. Keep a subpower share of the assigned mass. Comparable dilations preserve the local relative tests, and balanced loads pass the fine Frostman test upwards. Padded uniqueness excludes other factors in the same parent, and the parent color excludes any shared tube across parents. Thus the final factors partition the retained labels. If a rectangular factor is in $N_b(W)$, with $W$ belonging to the $r$ parent $R$, its unit segment is within $O(r)$ of the axis line of $R$. Its original parent's slope and intercept then differ by $O(r)$, including boundedly many longitudinal positions. The essentially distinct parent packing leaves $O(1)$ possibilities. Sum their local upper convex tests on the restricted families, giving $\CKT(\mathcal W[N_b(W)])\lessapprox_\delta1$. This supplies the first (C), with $O(\delta^{-2\eta})$ errors for small $\delta$.

[aff431beede9a7415]
If the factors are not flat, take $\tau$ the least mesh radius at least $C b$ with $C$ fixed large. Equation \eqref{WMuchSmallerThanTauDeltaI} and $a>\delta^{\gamma}b$ give $\tau\le\delta^{\zeta_1/5}\delta_i$. Use the actual fine-label mesh cover at $\tau$. Within one factor the axes of its assigned unit tubes have slope and transverse intercept separation $O(b)$, by comparing their two ends in that factor; for centered tubes these phases control the true endpoints. Separated $\tau$ parents therefore put every retained factor's assigned fine labels in one $\tau$ parent. Keep a dyadic range of actual fine loads per $\tau$ parent by fine count, keeping its factors whole. At each larger mesh level select a dyadic range of actual $\tau$-descendant counts by retention of whole subtrees. This discards only a subpower fraction and keeps each surviving factor’s entire tested fine family. In a $\tau$ parent's convex test $Q$, sum the lower Frostman tests on $Q\cap W$ in all its assigned factors. The sum of their fine loads is its fine population and $|T_\tau|/|W|\lesssim\delta^{-5\gamma}$, so this proves (B.i). For any convex test $K$ counting these $\tau$ parents in a $\delta_i$ parent, choose one assigned factor for each counted $\tau$ parent. These factors are distinct. Each has a unit fine tube contained in $K$ and lies within $O(b)$ of that tube's axis over a longitudinal interval of length $O(1)$. A fixed dilation of a John box for $K$ therefore contains each factor: both short dimensions of $K$ are $\gtrsim\tau$, and extrapolating the unit axis by $O(1)$ changes its projection on any box axis by at most a constant multiple of the corresponding side. The local upper factor test and the volume ratio give
\begin{equation}\label{goodKatzTaoBoundTauInsideRhoI}
\CKT(\tubes_\tau[T_{\delta_i}])\lesssim\delta^{-5\gamma}.
\end{equation}

[NEW a5bb51a028db134c9]
Write $n_q=\#\tubes_q$ for the retained mesh counts. Let $\rho$ be the first mesh radius in $[\delta_i,1]$ with $(n_\tau/n_\rho)(\tau/\rho)^2\ge\delta^{100\eta}$. The root qualifies by upward Frostman inheritance. If $\rho=\delta_i$, the preceding local bounds give (B). Otherwise the previous mesh fails, and phase packing bounds its branching by $O(\delta^{-4\eta})$, giving the upper bound $\delta^{50\eta}$ for the normalized ratio at $\rho$. Factor the actual $\tau$ tubes in each $\rho$ parent with fixed large padding and its parent as container. Keep the full fine groups. Each output retains a subpower fraction there. If at least half the entering parents have factored $\tau$ family of relative error at most $\delta^{-\zeta_2/2}$, retain those parents and a dyadic class of their loads. The crossing bounds give the required local count and upper error, and upward inheritance gives the coarse Frostman bound. This gives (B).

[NEW aa3c13c7157ec9417]
Otherwise simultaneously retain the bad parents and a common dyadic class of physical factor sides $s,t$ by load. In each bad parent the upper convex error of its factored family is $\gtrapprox_\delta\delta^{-\zeta_2/2+100\eta}$ by the crossing lower count and the relative failure. Each surviving factor $V$ counts at least $\gtrapprox_\delta\delta^{-\zeta_2/2+100\eta}st/\tau^2$ intermediate tubes, by the minimum load in Proposition \ref{factoringConvexSetsProp}. Comparing this with the crossing upper count gives $st\lessapprox_\delta\delta^{\zeta_2/2-50\eta}\rho^2$, and $s\gtrsim\tau$ by containment.

[NEW af2853634a6bfcc10]
If $s\ge\delta^{\zeta_2/75}t$, take the first mesh scale $t'$ above a large fixed multiple of $t$. It is below $\rho$ by the volume bound. The intermediate tubes counted by one $V$ have phases within $O(t)$, so their actual $t'$ ancestors have phases within $O(t')$ and there are only $O(1)$ by phase packing. Some actual $t'$ ancestor thus carries $\gtrapprox_\delta\delta^{-47\zeta_2/100}(t'/\tau)^2$ intermediate tubes. For $t'<\delta_i$, test with this tube in its $\delta_i$ ancestor to contradict \eqref{goodKatzTaoBoundTauInsideRhoI}. Otherwise the balanced intermediate loads before the $\rho$ factoring give $(n_\tau/n_{t'})(\tau/t')^2\ge\delta^{100\eta}$, contradicting the first crossing.

[NEW a664ec37230ddfca0]
The remaining factors are flat, with room for fixed enlargement to common boxes. Use the rectangular assembly with $\rho$ parents and full fine groups. If a fine tube lies in a final box, its $\tau$ parent is in the old factor's fixed padded dilate by endpoint comparison and $s\gtrsim\tau$. Padded uniqueness thus supplies the fine partition inside each $\rho$ parent. In a factor of volume $v$ with $k$ intermediate tubes of balanced fine load $n$, the absolute test on the intermediate tubes is $\lessapprox_\delta k|T_\tau|/v$. The upper test on their normalized fine groups is $\lessapprox_\delta\delta^{-5\gamma}n|T|/|T_\tau|$. Lemma \ref{KTWSubMultiplicativeTubes} multiplies these, giving relative fine error $\lessapprox_\delta\delta^{-5\gamma}$. The assembly supplies the other errors with only subpower losses and entering error $\delta^{-\eta}$, giving the second flat case.


## Obligations

### O-proof:new:weighted-transverse-prisms

Is the proof of the new unit `new:weighted-transverse-prisms` (operation above) a complete and correct proof of its statement?

### O-proof:new:transverse-prism-family

Is the proof of the new unit `new:transverse-prism-family` (operation above) a complete and correct proof of its statement?

### O-patch:new:tube-trichotomy

Is the proof of `new:tube-trichotomy` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

Old text of `OnePrismWithTangentPlanes`:

[REMOVED b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}

New text of `OnePrismWithTangentPlanes`:

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismsWithTangentPlanes`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `prismsWithTangentPlanes`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0167]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.45]{prisms_fill_out_tube_good}
 \put (90,32) {$P_0$}
 \put (-5,27) {$N_{b\theta}(P_0)$}
\end{overpic}
\caption{The geometry of Lemma \ref{OnePrismWithTangentPlanes}.
For each $x\in Y_0(P_0)$, there is a prism (red) from $\mathcal{P}$ that intersects $P_0$ at $x$ at angle at least $\theta_{\operatorname{min}}$. For clarify, only two such prisms have been drawn. The union of these (red) prisms fills out a large fraction of every $b$-ball centered at a point of $P_0$.}
\label{prismsFillOutTubeFig}
\end{figure}


### O-ref:OnePrismWithTangentPlanes@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `nbhdMostlyFull`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `nbhdMostlyFull`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


## Text the new blocks refer to

`KTWSubMultiplicativeTubes` is defined in block b0133 of `KTWSubMultiplicativeTubes` (Lemma 4.12), statement:

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-overlap` (Lemma N1.2), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

`factoringConvexSetsProp` is defined in block a836e0059cd737f82 of `new:convex-factoring` (Proposition N1.4), statement:

[a836e0059cd737f82]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a refinement $\mathcal U'$ retaining at least $c_D(1+\log(1/\delta))^{-4}$ of its labels, and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. The retention constant depends only on $D$ and the fixed geometric and polynomial bounds. The cover satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
Regular factors of unit tubes in the unit ball can have long side two; if those tubes lie in one $1/100$-tube, both short sides are at most one. For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors. The output factors can be made essentially distinct. For the regular John-box choice and a prescribed convex container holding the input bodies, the factors may be intersected with it, remaining comparable to the stated boxes and preserving the associated estimates and assigned loads.

`regularShading` is defined in block b0162 of `frame:5.1` (Section 5.1), fixed:

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}
