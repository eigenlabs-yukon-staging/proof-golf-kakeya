# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Signed endpoint and grain volume
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 81b4df24d428407ce7848e10bac8c87ab28cceb4f5ef71912f7bab3c2ef539d4 (depth 1), 4656 lines, 87 pages
- resulting state: 856ac0b675bb25a639213a88251e2de3a989b962f09ed6bc58dce35f1385b883 (depth 2), 2462 lines, 46 pages
- cut: 2194 lines (an entry must cut at least 54, one page)
- obligations: 48

## Operations

### Operation 1: remove `grainsDecomposition` (Proposition 7.5)

Submitter's reason (a hint, never evidence): One volume estimate also supplies the named structural disjunction.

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


### Operation 2: remove `broadnessUnion` (Lemma 7.12)

Submitter's reason (a hint, never evidence): Direct.

Removed: the statement below and its 0 proof blocks (4 lines).

[REMOVED b0360]
\begin{lem}\label{broadnessUnion}
Let $\delta>0$, let $B\subset S^{n-1}$ be a disk, and let $\mathcal{V}_i$, $i=1,\ldots,N$ be sets of unit vectors in $B$. Suppose that each set $\mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$. Then the multi-set $\bigsqcup_{i=1}^N \mathcal{V}_i$ is broad with error $K$ at scales $\geq\delta$ inside $B$.
\end{lem}


### Operation 3: remove `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Direct.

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


### Operation 4: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Direct.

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


### Operation 5: remove `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Direct.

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


### Operation 6: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Direct.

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


### Operation 7: add `new:signed` (Theorem N2.1)

Submitter's reason (a hint, never evidence): Direct.

New theorem, label `signed`, printed as Theorem N2.1.

[NEW a1709b79240abd1a9]
\label{signed}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{prismBound}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for nonempty families of $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$. \label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{WolffHairbrush}$\cD(1/2,0)$ holds, and \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{equivDE} Thus $\cD(\sigma,\omega)\Longleftrightarrow\cE(\sigma,\omega)$ for $0\le\sigma\le2/3$ and $\omega\ge0$. \label{tubeTricotProp} Independently of the rate hypothesis, let $e,c>0$ be small, $0<e'\ll\min(e,c)$, and use the losses and the physical mesh of Lemma \ref{convexGaps}, with $\eta_j$ small compared with $c$. At small $\delta$, take a nonempty unit-ball $\delta$-tube family with convex Frostman error $\le\delta^{-\eta_0/2}$. Use Lemma \ref{centeredModels} when needed, with $\delta$ now the model radius. A subfamily retaining at least $\delta^{O(J_0u)}$ of the centered fine labels has one of these outcomes.
\begin{enumerate}
\item[(A)] It satisfies the every-scale relative tests of Lemma \ref{convexGaps}.
\item[(B)] It has the three balanced gaps $1,\theta,\tau,\delta$ of that lemma, with middle ratio $d\le\delta^e$ and middle population at most $d^{-c}$ up to constants. The middle absolute convex error in each parent chart is at most $\lesssim\delta^{-c-O(J_0\eta_j)}$.
\item[(C)] It has the same three gaps. In every middle parent, any $\delta^w$-dense shading of its actual $\tau$-labels, $0<w\ll u$, admits assigned groups of covered round models in essentially distinct boxes of common comparable chart dimensions $a,b,1$, with $b/a\ge\delta^{-\eta_{j+1}/16}$. Each retained model carries its shade with an individual floor $\gtrsim\delta^w$. The group sizes are subpower balanced, the inner and outer relative convex errors are $\lessapprox_\delta\delta^{-O(J_0\eta_j)}$, and the construction retains a $\delta^{O(w)}$ share up to subpower loss.
\end{enumerate}

[NEW a60500d103e46705b]
In a physical $\theta$ parent rotate to its axis and dilate transversely by $\theta^{-1}$. Keep one narrow directional cap by count and contract the axial intervals about the common origin and center the unit models at the closest points of their axes to that origin. At scale $v$ the inherited axes differ by $O(v)$ across the unit interval; fixed radius multipliers increasing toward coarser levels absorb this difference and the finer radii. Color the endpoint phase net at each level to separate centers by more than the padded diameters. Retained models then have exactly their inherited parents, and carry the contracted shades. Each model and its contracted body lie in fixed centered dilates of each other, so a convex test containing either contains the other in a fixed dilate of the test. In the low case this also puts the models inside fixed John dilates of their assigned factors. Balance whole selected subtrees bottom-up, retaining a subpower share.

[NEW ab164be2401ccb222]
Use the Frostman output of Lemma \ref{convexGaps}, including its retained count. The later chart refinements in (C) act only within the callback. Its every-scale alternative is (A). Otherwise let $d=\tau/\theta$ and take a common middle population $D\sim nd^2$ by balance, where $n$ is a parent load. If $D\le d^{-c}$, multiply the relative error by $nd^2$ to get (B). Otherwise work in each middle parent, put $q=\eta_{j+1}/4$, and let $x_0$ be the last relative mesh radius at most $d^{e'}$. Carry whole fine subtrees, using the retained leaf counts of the robust test.

[NEW aba62d53441ac7b36]
Remove children below half the entering shade mean, keeping at least $\delta^w n/2$ labels each with density $\gtrsim\delta^w$. Factor their actual $x_0$-groups by the localized rectangular option of Proposition \ref{assignedFactoring} and select common dyadic widths by owned population. There are $O(x_0^{-4})$ ancestors by phase packing. Discard those with fewer than $\delta^{2w}n x_0^4$ retained labels, losing $O(\delta^{2w} n)$. Each remaining factorization family thus has absolute error $m\gtrsim\delta^{2w}D x_0^2$ by its ambient test. The subpower selections and the individual shade floor preserve more than $\delta^u$ of the fine leaves and incidence.

[NEW abd303a7e0d691905]
Write $a,b$ for the physical widths divided by $\theta$. An owned factor has $\gtrapprox_\delta m ab/d^2$ labels. Its labels lie in one $O(b\theta)$ phase cluster, giving $O((b/d)^4)$ labels. Since $a\gtrsim d$, this forces $b\gtrapprox_\delta d m^{1/3}>d^{1-e'}$ using $x_0\ge d^{2e'}$, $d\le\delta^e$ and the chosen losses. For a convex test inside a parent at $x_0$, sum the relative tests on the intersections with the owned boxes, multiplying each by its load. The resulting parent error is $\lessapprox_\delta x_0^2/(ab)$. The robust failure at $x_0$ forces $ab\lessapprox_\delta\delta^q x_0^2$.

[NEW a14a0c1750eead856]
At any mesh radius $x$ above a large fixed multiple of $b$, phase packing gives $O(1)$ parents per factor. Assign the largest group to one parent and keep those whole labels. Each factor lies in a fixed John dilate of its assigned $x$ parent. Its retained relative test, summed with owned loads over the boxes in a parent, gives parent-chart fine error $\lessapprox_\delta x^2/(ab)$. Also a convex test of the occupied $x$ parents counts at least one distinct attached box per parent after fixed dilation, giving absolute error $\lessapprox_\delta x^2/(ab)$ when the factor upper test is subpower. If $b/a<\delta^{-q/4}$ the first such radius is in $[d^{1-e'},x_0)$ and the relative bound is at most $\delta^{-q}$, contradicting robustness.

[NEW a14655cac9124c8cf]
Each factor follows its child axis up to $O(\theta)$, so dilation scales the short quotient widths by $\sim\theta^{-1}$, and a box of widths $\sim a,b,1$ encloses its round models. For half-overlap of enlarged boxes, Lemma \ref{ellipsoidLem} puts originals in fixed John dilates. Their upper test bounds conflicts inside each parent, and fixed phase separation excludes conflicts across parents. Keep a color and dyadic load class by count. Counting disjoint owned labels gives the outer test, and intersecting with the original boxes gives the inner tests.

[NEW ab22d562ee41156ee]
For a fixed power gain, failure at every tolerance and constant yields a sequence with density $\delta^{o(1)}$ and required entering errors $\delta^{-o(1)}$. Bounded scales follow by packing and an average shade. Discard labels below half the average density, and apply Lemma \ref{centeredModels} by count. The subset has an individual floor and contains the contracted shades in its new models. The convex tests transfer by containment and fixed volume ratios. Fixed factors in the thresholds are absorbed by the strict exponent margins below. Use the same normalization for round charts after half-incidence restrictions, retaining labels above half their new average density.

[NEW a145f89bf2a6f761b]
Use Lemma \ref{phaseMesh} for the mesh; use the following volume product. If a normalized shortest side is $\ge\delta^L$, a single average shade costs at most a factor $\delta^{2L}$ times its density, since $b^s/F\lesssim1$. In the other charts take the entering errors below $L$ times the corresponding relative tolerances, with $L$ smaller than the power gains.

[NEW a84363dc791b61b1e]
Let the three nested round levels have common radii within each level. Suppose the lower relative volumes $b_i$ hold for arbitrary child shadings of density at least $c\lambda$ for sufficiently small $c$, where $\lambda$ is the entering individual floor. We obtain volume $\gtrsim\lambda^2\prod_i b_i$. Let $U$ be the original fine union and $d$ the fine radius. Each fine tube sees $O(d^{-1})$ cubes of side $d$, so removing points in cubes of $U$-density below a small multiple of $\lambda$ preserves at least half its shade. The survivors see $U$ at density $\gtrsim\lambda$ in comparable balls. In a parent of radius $R$ mark axial length-$R$ cells where the child shade union has density at least $c_1 b_i$. The unmarked cells cannot hold half the child incidence by the local hypothesis for small $c_1$. Each child supplies at most a constant times $R$ of its full volume to a cell, so marked cells form a parent shade of density at least a fixed fraction of the current average. Integrate the child density witnesses over the child union in a marked cell. All child balls here have common radius, so reversing the order counts each fine point over at most one child-ball volume, and gives parent-ball density at least the old witness density times $\gtrsim b_i$. Repeat up to the root, choosing $c$ below the accumulated fixed loss. Integrating root witnesses yields the desired product.

[NEW ac204f4ac1de28a44]
The common admissible upper interval contains $(2,\infty)$ by phase packing and the single tube volume. Suppose its infimum $\xi_0$ is positive. Choose $e$ below the two all-scale tolerances at loss $s/2$ and $c,e'\ll\min(e,\xi_0)$ with $e'\ll c$. Take $\xi_0<\xi'<\xi''<(1+e/4)\xi_0$ with common gain $h\le s/4$ at $\xi'$. Choose $\ell\ll e\xi_0$ and the stopping losses below the threshold margins, $\ell h$, and $\ell$ times the input tolerance at $\xi'$.

[NEW aea7e9aa7d4330391]
Use the Frostman trichotomy just proved for high $D$ and the upper case of Lemma \ref{convexGaps} for low $D$. Their every-scale options give the gain by Theorem \ref{WZThm52} or Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}, respectively. In (C), the balanced assigned boxes allow Lemma \ref{prismProduct} at loss below $s\eta_{j+1}/32$, taking $\eta_j$ below its relative tolerances. This gives a middle volume gain for the marked-cell product with its other two round bounds.

[NEW a31bd1bf254d4af93]
In the remaining three-gap case write $r_i,k_i$ for the radius ratios and branching counts up to subpower factors, $D_i=k_i r_i^2$ and $t_i=\log(r_i)/\log(\delta)$. Nesting gives $\sum_i t_i=1$, and retention gives $|\log_{1/\delta}(\prod_iD_i/D)|=O(J_0u+\eta)+o(1)$. Put $\iota=1$ in the high case and $\iota=-1$ in the low case. If some endpoint has $t_i\ge\ell$ and $D_i^\iota\ge r_i^{-\xi''}$, apply the gain at $\xi'$ there, preserving the strict slack in half-incidence refinements. Use the arbitrary-error estimate on the other gaps with the local relative tests in the high case, or small upper errors $M_i$ and $1/F_i\sim D_i/M_i$ in the low case. Use the marked-cell product with $L\ll\ell h$, gaining $\delta^{-\ell h}$ before the small test and near-unit losses. Otherwise both end contributions to $\log_{1/\delta}(D_i^\iota)$ sum to at most $(1-t_2)\xi''+4\ell+o(1)$ by phase packing and the singleton volume bound in the near-unit cases. For small losses and $\xi$ close to $\xi_0$, the middle contribution is at least $t_2\xi_0/4$. For high $D$ this contradicts the small middle population in (B), since $c\ll\xi_0$. For low $D$ it gives $D_2\le r_2^{\xi_0/4}$.

[NEW ab783b90807d2d475]
Write $r=r_2$. The stopping rule gives the robust high upper test on the interior mesh. Choose a mesh scale $\rho$ within a factor $\delta^{-O(1/M)}$ of $r^{1-2e'}$, where $e'\ll \xi_0$ is the interior margin. After the shade floor, select a dyadic $\rho$-host load by fine count and use Proposition \ref{assignedFactoring} on the physical $\rho\theta$ hosts with its localized rectangular option. For normalized factor widths $a,b,1$, disjoint owned loads give $\sum_V|V|\lessapprox_r D_2(\rho/r)^2$. Suppose $b/a<\delta^{-\eta_{j+1}/8}$. Then $b^2\lessapprox_r\delta^{-\eta_{j+1}/8}D_2(\rho/r)^2\ll r^{4e'}$, since $D_2\le r^{\xi_0/4}$ and $e',\eta_{j+1}/e$ are sufficiently small. Also $b\gtrsim\rho$. Thus the next mesh radius $b'$ above a fixed multiple of $b$ is interior. Retain whole assigned $\tau$ subtrees. The shade floor at $\delta^w$ and subpower selections keep more than $\delta^u$ of original leaves for $w\ll u$. The absolute factor comparison then bounds the $b'$-test by $\lessapprox_r (b')^2/(ab)<\delta^{-\eta_{j+1}/4}$ for sufficiently fine mesh, a contradiction. The factors therefore have $b/a\ge\delta^{-\eta_{j+1}/8}$. Use the round charts above at $\rho,r$. Pad to common enclosing boxes and color half-overlap using the factor upper test in fixed John dilates. Choose colors by fine count. Prune hosts below half the aggregate fine-retention fraction and balance fine loads. Then prune factors below half the aggregate host-retention fraction and balance host loads. Summing old loads bounds each pruning loss by half; balanced fine loads transfer host retention to fine retention. For $J$ factors and retained fine population $N_{\rm fine}$ of absolute error $M_{\rm fine}$ in the chart, the outer error is $\lessapprox_r(Jab)^{-1}$ and balance bounds the inner error by $\lessapprox_r M_{\rm fine}abJ/(N_{\rm fine}r^2)$. Lemma \ref{prismProduct} thus costs their product $\lessapprox_r M_{\rm fine}/(N_{\rm fine}r^2)$. The middle scale product $rb/a$ gives the gap gain. Choose each $\eta_j$ below the next gain and the relative prism input tolerances. Multiplying gives both gains at one $\xi<\xi_0$.

[NEW ac0cad7f9661e440a]
For a fixed threshold $\max(F,M)\ge\delta^{-\theta}$ choose $p<\theta/4$ below the low-sign tolerance at $\theta/2$. If $M<\delta^{-p}$ then $D\sim M/F\lesssim\delta^{3\theta/4}$, so the low signed estimate gains over $\delta^s/F$ by $M\gtrsim1$. Otherwise factor the labels above half the mean shade density by Proposition \ref{assignedFactoring}. With the factorization’s absolute error $m$, color half-overlaps by its box upper test in fixed John dilates (Lemma \ref{ellipsoidLem}). For the retained count $N'$, the outer error is $\lessapprox_\delta m/(N'\delta^2)$ by the upper label test and the total owned load. Identity hosts in Lemma \ref{prismProduct} give $\gtrapprox_\delta\delta^{s+\eps}(b/a)^s(M/m)/F$ with small retained-count losses. Take $\eps\ll\min(p,\kappa s)$. Thus only $m>\delta^{-p/2}$ and $b/a<\delta^{-\kappa}$ remain.

[NEW a581ab3918df9bcd3]
In each factor use the round chart of transverse scale $b$. Its radius $r\sim\delta/b$ and owned load give population-volume $\gtrapprox_\delta ma/b$, so $r\le\delta^{p/8}$ by packing if $\kappa\ll p$. Its relative test costs $O(b/a)$ beyond the box error. For each local subshade of density $\delta^w$ keep labels above half mean, then select the centered phase models by count. Their count and density only lose powers $\delta^{O(w)}$. Choose $\kappa,w$ small relative to $p$ times the high-sign tolerance and gain at $p/4$. Then the surviving population-volume is $\gtrapprox_\delta\delta^{-p/2+\kappa+O(w)}\ge r^{-p/4}$ and the relative test and shade meet that tolerance. The high estimate in this round chart gives physical volume $\gtrsim b^2r^{s-h}$, a power gain over $|W|(\delta/a)^s$ since $(b/a)^{1-s}\ge\delta^\kappa$ for $s\le2$. Apply the local-input form of Lemma \ref{prismProduct} with $\eta\ll w$. This proves the large-error hypothesis of Proposition \ref{profile}.

[NEW aaa64f4ccbe75a59b]
Put $\nu=s/(20(1+s))$. Choose $e$ below half the all-scale tolerance of Theorem \ref{WZThm52} at loss $s/2$ and $0<e'<\min(e,\nu/2)$. After the individual shade floor and centered selection above, run the Frostman case of Lemma \ref{convexGaps} with initial density and global error sufficiently small. The short-gap alternative is Theorem \ref{WZThm52}. In a long gap put $d=\tau/\theta$ and use the round charts above, balancing whole $\tau$ subtrees. With shade exponent $w\ll u$, balance retains more than $\delta^u$ of original whole subtrees in each kept parent, so robustness applies in the inherited mesh. On the corresponding physical mesh the global test $F\lessapprox_\delta\delta^{-O(J_0\eta_j)}$ and comparable descendant loads bound each local relative error by $\lessapprox_\delta F N_v v^2$. The robust failure gives $N_v v^2\gtrapprox_\delta\delta^{-\eta_{j+1}/8}\ge d^{-\eta_{j+1}/8}$ if $\eta_j\ll\eta_{j+1}$. Apply Proposition \ref{profile} at exponent $\eta_{j+1}/16$ using $A(s)$ and the large-error gain, then the marked-cell product across the other gaps. Use the near-unit cutoff above with $L$ below the gain. Their arbitrary-error bounds multiply the scale powers to $\delta^s$ and cost only small relative error powers. Choose $\eta_j$ backwards: apply the profile calculation at exponent $\eta_{j+1}/16$, writing its gain as $d^{-h_j}\ge\delta^{-e h_j}$. Take $\eta_j$ small compared to $e h_j/J_0$ and to $e$ times the input tolerance in that calculation. Take $1/M\ll\min_j(\eta_{j+1},e h_j)$, so the gain survives multiplication. The complementary inputs, with global $F$ above the chosen small-error threshold, use the large-error bound above at that threshold. Thus $A(s-g)$ holds for some $g>0$ smaller than both gains and $s/2$. The admissible rates in $[0,2]$ include $2$ by one average shade and contain their infimum by spending half the arbitrary loss on a rate within that distance of it. Its infimum is therefore zero. The arbitrary-error bound of Lemma \ref{prismBound} and the uniform shape bound of Lemma \ref{copyGain} give $\cE(\sigma,0)$, hence $\cD(\sigma,0)$. The fixed implication $\cE\Rightarrow\TcE$ in Section \ref{tubesVsPrismsSubSec} gives the weak assertion. Monotonicity in the rate proves the stated equivalence.


### Operation 8: remove `replaceGrainsWLongerEnsureLargeC` (Lemma 8.1)

Submitter's reason (a hint, never evidence): Direct.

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


### Operation 9: add `new:grains` (Lemma N2.2)

Submitter's reason (a hint, never evidence): Direct.

New lemma, label `grainVolume`, printed as Lemma N2.2.

[NEW a076dbb7fcef0a019]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. The cover (ii) partitions the refined tubes, is balanced and factors from above and below for the slab test at error $\delta^{-\zeta}$. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.

[NEW a316426a981233fb8]
Apply $\cD(\sigma,0)$ of Theorem \ref{zeroRate} at loss $\omega/2$.


### Operation 10: remove `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Direct.

Removed: the statement below and its 3 proof blocks (26 lines).

[REMOVED b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}


### Operation 11: remove `squareGrainsGetLonger` (Lemma 8.2)

Submitter's reason (a hint, never evidence): Direct.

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


### Operation 12: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Direct.

Removed: the statement below and its 22 proof blocks (159 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 13: remove `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Direct.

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


### Operation 14: remove `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use the volume bound.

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


### Operation 15: remove `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Use the endpoint theorem.

Removed: the statement below and its 2 proof blocks (39 lines).

[REMOVED b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}


### Operation 16: remove `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Use the endpoint theorem.

Removed: the statement below and its 2 proof blocks (12 lines).

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}


### Operation 17: add `new:aspect-family` (Proposition N2.3)

Submitter's reason (a hint, never evidence): Use the endpoint theorem once for the common aspect estimate and its singleton specialization.

New proposition, label `aLLbProp`, printed as Proposition N2.3.

[NEW aa97d433a065dd5ff]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

[NEW a08e416a81920940f]
For the general (A) estimate use $\cE(\sigma,0)$ from Theorem \ref{zeroRate} at loss $\eps$. The remaining factor $(\delta b/a)^\omega(\ell')^{-\sigma}$ is bounded. A local slab bound has the required lower floor by its ambient test, and at singleton scale one may use $\ell'=1$. In (B) the nonempty groups and density give positive fine incidence. For a full balanced cover the groups are nonempty, and all original labels occur, so the containment-pair bound gives the required mean density. With $A(0)$ from Theorem \ref{zeroRate}, Lemma \ref{prismProduct} gives $\gtrsim_\eps\delta^\eps$. Now $(\delta b/a)^\omega\lesssim1$ and phase packing bounds $(\#\tubes)^{1/2}|T|$.


### Operation 18: remove `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): The common endpoint immediately proves both positive-rate assertions.

Removed: the statement below and its 2 proof blocks (18 lines).

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}


### Operation 19: remove `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Use the volume bound.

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

Submitter's reason (a hint, never evidence): Use the volume bound.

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


### Operation 21: patch `improvingProp` (Proposition 1.7)

Submitter's reason (a hint, never evidence): Direct.

Removed by this operation (1 blocks):

[REMOVED b0702]
\begin{proof}[Proof of Proposition \ref{improvingProp}]
Fix $\omega,\sigma>0$ and suppose that $\cE(\sigma,\omega)$ is true. Let $\eta_1$ be the output of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with $\omega/2$ in place of $\eps$. Let $\alpha_2,\eta_2,c_2$ be the output of Lemma \ref{bigVolumeOrKatzTaoAllScales} with $\eta_1$ in place of $\eps$. Then for every pair $(\tubes,Y)_\delta$ that is $\delta^{\eta_2}$ dense and satisfies $\CKT(\tubes)\leq\delta^{-\eta_2}$, $\FS(\tubes)\leq\delta^{-\eta_2}$, we have
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega - \min(\alpha_2,\omega/2)}(\#\tubes)|T|\Big((\#\tubes)|T|\Big)^{-\sigma}.
\end{equation}
In particular, we have that $\cD(\sigma,\omega-g(\sigma,\omega))$ is true, where $g(\sigma,\omega) = \min(\alpha_2,\omega/2)$.
\end{proof}


### Operation 22: add `new:factor` (Proposition N2.4)

Submitter's reason (a hint, never evidence): Use assigned factors.

New proposition, label `factoringConvexSetsProp`, printed as Proposition N2.4.

[NEW ab1d64d2e83e58193]
\label{factoringConvexSetsProp}
For every input of Proposition \ref{assignedFactoring}, there is a congruent cover satisfying its conclusions (i)--(iv) at its exact $K$, including both stated special cases.

[NEW a5a06cf57627a842e]
Use the congruent option of Proposition \ref{assignedFactoring}, whose degree pruning is Lemma \ref{graphRefinementLemma}.


### Operation 23: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Use assigned factors.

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


### `improvingProp` (Proposition 1.7) after this entry, in full

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

[NEW a5da55658d662a647]
Take $g=\min(1,\omega)/8$. In the all-scale case Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} at loss $\omega/2$ suffices, since the singleton slab test gives $(\#\tubes)\sqrt{|T|}\gtrsim\delta^\eta$ with $\eta<\omega/8$. Otherwise the first clause of Proposition \ref{refinedInductionOnScaleProp} gives (A) with $\alpha=\omega/2$. Choose the entering tolerance below both thresholds.


## Obligations

### O-proof:new:signed

Is the proof of the new unit `new:signed` (operation above) a complete and correct proof of its statement?

### O-proof:new:grains

Is the proof of the new unit `new:grains` (operation above) a complete and correct proof of its statement?

### O-proof:new:aspect-family

Is the proof of the new unit `new:aspect-family` (operation above) a complete and correct proof of its statement?

### O-patch:improvingProp

Is the proof of `improvingProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:factor

Is the proof of the new unit `new:factor` (operation above) a complete and correct proof of its statement?

### O-ref:equivDE@b0033

The kept passage below (block b0033 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `equivDE`:

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

New text of `equivDE`:

[NEW a1709b79240abd1a9]
\label{signed}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{prismBound}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for nonempty families of $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$. \label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{WolffHairbrush}$\cD(1/2,0)$ holds, and \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{equivDE} Thus $\cD(\sigma,\omega)\Longleftrightarrow\cE(\sigma,\omega)$ for $0\le\sigma\le2/3$ and $\omega\ge0$. \label{tubeTricotProp} Independently of the rate hypothesis, let $e,c>0$ be small, $0<e'\ll\min(e,c)$, and use the losses and the physical mesh of Lemma \ref{convexGaps}, with $\eta_j$ small compared with $c$. At small $\delta$, take a nonempty unit-ball $\delta$-tube family with convex Frostman error $\le\delta^{-\eta_0/2}$. Use Lemma \ref{centeredModels} when needed, with $\delta$ now the model radius. A subfamily retaining at least $\delta^{O(J_0u)}$ of the centered fine labels has one of these outcomes.
\begin{enumerate}
\item[(A)] It satisfies the every-scale relative tests of Lemma \ref{convexGaps}.
\item[(B)] It has the three balanced gaps $1,\theta,\tau,\delta$ of that lemma, with middle ratio $d\le\delta^e$ and middle population at most $d^{-c}$ up to constants. The middle absolute convex error in each parent chart is at most $\lesssim\delta^{-c-O(J_0\eta_j)}$.
\item[(C)] It has the same three gaps. In every middle parent, any $\delta^w$-dense shading of its actual $\tau$-labels, $0<w\ll u$, admits assigned groups of covered round models in essentially distinct boxes of common comparable chart dimensions $a,b,1$, with $b/a\ge\delta^{-\eta_{j+1}/16}$. Each retained model carries its shade with an individual floor $\gtrsim\delta^w$. The group sizes are subpower balanced, the inner and outer relative convex errors are $\lessapprox_\delta\delta^{-O(J_0\eta_j)}$, and the construction retains a $\delta^{O(w)}$ share up to subpower loss.
\end{enumerate}

Kept passage:

[b0033]
Propositions \ref{equivDE} and \ref{improvingProp} lead to a self-improving property for $\cE(\sigma,\omega)$ (or equivalently, for $\cD(\sigma,\omega)$). Since the collections of tubes in the definitions of $\cE$ and $\cD$ are essentially distinct and are contained in the unit ball, we always have $\#\tubes\lesssim\delta^{-4}$, and thus we can ``trade'' an improvement in $\omega$ for an improvement in $\sigma$. In particular, Proposition \ref{improvingProp} tells us that $\cE(\sigma,\omega)\implies\cD(\sigma-g(\sigma,\omega)/4,\omega)$.


### O-ref:equivDE@b0034

The kept passage below (block b0034 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0034]
By applying Propositions \ref{equivDE} and \ref{improvingProp}, we can upgrade an initial estimate $\cD(\sigma,\omega)$ to the improved estimate $\cD(\sigma-g(\sigma,\omega)/4,\omega)$. We can then iterate this process. In order to begin the iteration, we must prove that $\cD(\sigma,\omega)$ is true for some $\omega>0$ and $0\leq\sigma\leq 2/3$. In \cite{Wol95}, Wolff proved that every Kakeya set in $\RR^n$ has Hausdorff dimension at least $\frac{n+2}{2}$. In Appendix \ref{WolffHairbrushSec}, we will use a similar argument to show that $\cD(1/2,0)$ is true:


### O-ref:WolffHairbrush@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `WolffHairbrush`:

[REMOVED b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

New text of `WolffHairbrush`:

[NEW a1709b79240abd1a9]
\label{signed}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{prismBound}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for nonempty families of $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$. \label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{WolffHairbrush}$\cD(1/2,0)$ holds, and \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{equivDE} Thus $\cD(\sigma,\omega)\Longleftrightarrow\cE(\sigma,\omega)$ for $0\le\sigma\le2/3$ and $\omega\ge0$. \label{tubeTricotProp} Independently of the rate hypothesis, let $e,c>0$ be small, $0<e'\ll\min(e,c)$, and use the losses and the physical mesh of Lemma \ref{convexGaps}, with $\eta_j$ small compared with $c$. At small $\delta$, take a nonempty unit-ball $\delta$-tube family with convex Frostman error $\le\delta^{-\eta_0/2}$. Use Lemma \ref{centeredModels} when needed, with $\delta$ now the model radius. A subfamily retaining at least $\delta^{O(J_0u)}$ of the centered fine labels has one of these outcomes.
\begin{enumerate}
\item[(A)] It satisfies the every-scale relative tests of Lemma \ref{convexGaps}.
\item[(B)] It has the three balanced gaps $1,\theta,\tau,\delta$ of that lemma, with middle ratio $d\le\delta^e$ and middle population at most $d^{-c}$ up to constants. The middle absolute convex error in each parent chart is at most $\lesssim\delta^{-c-O(J_0\eta_j)}$.
\item[(C)] It has the same three gaps. In every middle parent, any $\delta^w$-dense shading of its actual $\tau$-labels, $0<w\ll u$, admits assigned groups of covered round models in essentially distinct boxes of common comparable chart dimensions $a,b,1$, with $b/a\ge\delta^{-\eta_{j+1}/16}$. Each retained model carries its shade with an individual floor $\gtrsim\delta^w$. The group sizes are subpower balanced, the inner and outer relative convex errors are $\lessapprox_\delta\delta^{-O(J_0\eta_j)}$, and the construction retains a $\delta^{O(w)}$ share up to subpower loss.
\end{enumerate}

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:equivDE@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:cDAndcEAreTrue@b0040

The kept passage below (block b0040 of `frame:1.3`) refers to `cDAndcEAreTrue`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `cDAndcEAreTrue`:

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

New text of `cDAndcEAreTrue`:

[NEW a1709b79240abd1a9]
\label{signed}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{prismBound}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for nonempty families of $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$. \label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{WolffHairbrush}$\cD(1/2,0)$ holds, and \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{equivDE} Thus $\cD(\sigma,\omega)\Longleftrightarrow\cE(\sigma,\omega)$ for $0\le\sigma\le2/3$ and $\omega\ge0$. \label{tubeTricotProp} Independently of the rate hypothesis, let $e,c>0$ be small, $0<e'\ll\min(e,c)$, and use the losses and the physical mesh of Lemma \ref{convexGaps}, with $\eta_j$ small compared with $c$. At small $\delta$, take a nonempty unit-ball $\delta$-tube family with convex Frostman error $\le\delta^{-\eta_0/2}$. Use Lemma \ref{centeredModels} when needed, with $\delta$ now the model radius. A subfamily retaining at least $\delta^{O(J_0u)}$ of the centered fine labels has one of these outcomes.
\begin{enumerate}
\item[(A)] It satisfies the every-scale relative tests of Lemma \ref{convexGaps}.
\item[(B)] It has the three balanced gaps $1,\theta,\tau,\delta$ of that lemma, with middle ratio $d\le\delta^e$ and middle population at most $d^{-c}$ up to constants. The middle absolute convex error in each parent chart is at most $\lesssim\delta^{-c-O(J_0\eta_j)}$.
\item[(C)] It has the same three gaps. In every middle parent, any $\delta^w$-dense shading of its actual $\tau$-labels, $0<w\ll u$, admits assigned groups of covered round models in essentially distinct boxes of common comparable chart dimensions $a,b,1$, with $b/a\ge\delta^{-\eta_{j+1}/16}$. Each retained model carries its shade with an individual floor $\gtrsim\delta^w$. The group sizes are subpower balanced, the inner and outer relative convex errors are $\lessapprox_\delta\delta^{-O(J_0\eta_j)}$, and the construction retains a $\delta^{O(w)}$ share up to subpower loss.
\end{enumerate}

Kept passage:

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows


### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ab1d64d2e83e58193 of `new:factor`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ab1d64d2e83e58193]
\label{factoringConvexSetsProp}
For every input of Proposition \ref{assignedFactoring}, there is a congruent cover satisfying its conclusions (i)--(iv) at its exact $K$, including both stated special cases.

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ab1d64d2e83e58193 of `new:factor`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ab1d64d2e83e58193 of `new:factor`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aa97d433a065dd5ff]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aa97d433a065dd5ff]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aa97d433a065dd5ff]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:PropALLbPropGen@b0142

The kept passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW aa97d433a065dd5ff]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:PropALLbPropGen@b0143

The kept passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:PropALLbPropGen@b0239

The kept passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}


### O-ref:equivDE@b0254

The kept passage below (block b0254 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0254]
Our goal in this section is to prove Proposition \ref{equivDE}. To do so, we will need a result from \cite{WZ23}, which (informally) says that if a set of $\delta$-tubes satisfies the Frostman Convex Wolff Axioms at many different scales, then the union of these tubes must have large volume. To state the result precisely, we recall Definition 2.12 from \cite{WZ23}.


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block aa97d433a065dd5ff of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0260 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a1709b79240abd1a9]
\label{signed}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{prismBound}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for nonempty families of $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$. \label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{WolffHairbrush}$\cD(1/2,0)$ holds, and \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{equivDE} Thus $\cD(\sigma,\omega)\Longleftrightarrow\cE(\sigma,\omega)$ for $0\le\sigma\le2/3$ and $\omega\ge0$. \label{tubeTricotProp} Independently of the rate hypothesis, let $e,c>0$ be small, $0<e'\ll\min(e,c)$, and use the losses and the physical mesh of Lemma \ref{convexGaps}, with $\eta_j$ small compared with $c$. At small $\delta$, take a nonempty unit-ball $\delta$-tube family with convex Frostman error $\le\delta^{-\eta_0/2}$. Use Lemma \ref{centeredModels} when needed, with $\delta$ now the model radius. A subfamily retaining at least $\delta^{O(J_0u)}$ of the centered fine labels has one of these outcomes.
\begin{enumerate}
\item[(A)] It satisfies the every-scale relative tests of Lemma \ref{convexGaps}.
\item[(B)] It has the three balanced gaps $1,\theta,\tau,\delta$ of that lemma, with middle ratio $d\le\delta^e$ and middle population at most $d^{-c}$ up to constants. The middle absolute convex error in each parent chart is at most $\lesssim\delta^{-c-O(J_0\eta_j)}$.
\item[(C)] It has the same three gaps. In every middle parent, any $\delta^w$-dense shading of its actual $\tau$-labels, $0<w\ll u$, admits assigned groups of covered round models in essentially distinct boxes of common comparable chart dimensions $a,b,1$, with $b/a\ge\delta^{-\eta_{j+1}/16}$. Each retained model carries its shade with an individual floor $\gtrsim\delta^w$. The group sizes are subpower balanced, the inner and outer relative convex errors are $\lessapprox_\delta\delta^{-O(J_0\eta_j)}$, and the construction retains a $\delta^{O(w)}$ share up to subpower loss.
\end{enumerate}

Kept passage:

[b0260]
\noindent We will defer the proof of Proposition \ref{tubeTricotProp} to Section \ref{tubeTricotProp}.


### O-ref:equivDE@b0261

The kept passage below (block b0261 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:tubeTricotProp@b0261

The kept passage below (block b0261 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:equivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW a1709b79240abd1a9]
\label{signed}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{prismBound}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for nonempty families of $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$. \label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{WolffHairbrush}$\cD(1/2,0)$ holds, and \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{equivDE} Thus $\cD(\sigma,\omega)\Longleftrightarrow\cE(\sigma,\omega)$ for $0\le\sigma\le2/3$ and $\omega\ge0$. \label{tubeTricotProp} Independently of the rate hypothesis, let $e,c>0$ be small, $0<e'\ll\min(e,c)$, and use the losses and the physical mesh of Lemma \ref{convexGaps}, with $\eta_j$ small compared with $c$. At small $\delta$, take a nonempty unit-ball $\delta$-tube family with convex Frostman error $\le\delta^{-\eta_0/2}$. Use Lemma \ref{centeredModels} when needed, with $\delta$ now the model radius. A subfamily retaining at least $\delta^{O(J_0u)}$ of the centered fine labels has one of these outcomes.
\begin{enumerate}
\item[(A)] It satisfies the every-scale relative tests of Lemma \ref{convexGaps}.
\item[(B)] It has the three balanced gaps $1,\theta,\tau,\delta$ of that lemma, with middle ratio $d\le\delta^e$ and middle population at most $d^{-c}$ up to constants. The middle absolute convex error in each parent chart is at most $\lesssim\delta^{-c-O(J_0\eta_j)}$.
\item[(C)] It has the same three gaps. In every middle parent, any $\delta^w$-dense shading of its actual $\tau$-labels, $0<w\ll u$, admits assigned groups of covered round models in essentially distinct boxes of common comparable chart dimensions $a,b,1$, with $b/a\ge\delta^{-\eta_{j+1}/16}$. Each retained model carries its shade with an individual floor $\gtrsim\delta^w$. The group sizes are subpower balanced, the inner and outer relative convex errors are $\lessapprox_\delta\delta^{-O(J_0\eta_j)}$, and the construction retains a $\delta^{O(w)}$ share up to subpower loss.
\end{enumerate}

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:equivDE@b0288

The kept passage below (block b0288 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:tubeTricotProp@b0288

The kept passage below (block b0288 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:tubeTricotProp@b0289

The kept passage below (block b0289 of `frame:6.1`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0289]
\subsection{Proof of Proposition \ref{tubeTricotProp}: A factoring trichotomy}$\phantom{1}$\\


### O-ref:grainsDecomposition@b0322

The kept passage below (block b0322 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a076dbb7fcef0a019]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. The cover (ii) partitions the refined tubes, is balanced and factors from above and below for the slab test at error $\delta^{-\zeta}$. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.

Kept passage:

[b0322]
The purpose of this section is to prove a structural statement for unions of $\delta$ tubes in $\RR^3$, in the spirit of the Katz-\L{}aba-Tao and Guth results described above. This is Proposition \ref{grainsDecomposition} below. As discussed in the introduction, Proposition \ref{grainsDecomposition} is a key step in the proof of Proposition \ref{improvingProp}---Proposition \ref{grainsDecomposition} helps us find the correct scales and arrangements of convex sets to which we can apply Assertion $\cE(\sigma,\omega)$.


### O-ref:grainsDecomposition@b0323

The kept passage below (block b0323 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0323]
In brief, Proposition \ref{grainsDecomposition} explores what happens when we cover an arrangement of $\delta$-tubes by $\rho$-tubes, apply (a variant of) Guth's grains theorem inside each re-scaled $\rho$-tube, and then analyze how the resulting grains coming from the $\delta$ tubes inside different $\rho$-tubes interact. The specific hypotheses and conclusions of Proposition \ref{grainsDecomposition} are somewhat technical; they were adapted to match the needs of the arguments in Section \ref{refinedInductionOnScaleSec}. In order to state Proposition \ref{grainsDecomposition} we will require a few definitions.


### O-ref:grainsDecomposition@b0333

The kept passage below (block b0333 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0333]
\noindent An overview for the proof of Proposition \ref{grainsDecomposition} is outlined in Section \ref{twoScaleGrainsDecompIntro}.


### O-ref:grainsDecomposition@b0334

The kept passage below (block b0334 of `frame:7`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0334]
\medskip
\noindent{\bf Fixing $\omega$ and $\sigma$}. In our proof of Proposition \ref{grainsDecomposition}, the values of $\omega>0$, $\sigma\in(0,2/3]$ and $\zeta>0$ will never change. Thus to simplify our exposition below, we will fix values of $\boldsymbol{\omega}$, $\boldsymbol{\sigma},$ and $\boldsymbol{\zeta}$, which will remain unchanged throughout Sections \ref{twoScaleGrainsSec} and \ref{moves123Sec}. In particular, some of our definitions (such as Definition \ref{broadnessDefn}, which defines broadness) will depend on these quantities. By fixing them in advance, we can suppress this dependence.


### O-ref:grainsDecomposition@b0419

The kept passage below (block b0419 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0419]
\subsection{Using Moves \#1, \#2, \#3 to prove Proposition \ref{grainsDecomposition}}


### O-ref:WiderGrainsSmallCKT@b0421

The kept passage below (block b0421 of `frame:7.5`) refers to `WiderGrainsSmallCKT`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a076dbb7fcef0a019]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. The cover (ii) partitions the refined tubes, is balanced and factors from above and below for the slab test at error $\delta^{-\zeta}$. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.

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

The kept passage below (block b0421 of `frame:7.5`) refers to `replaceGrainsWLongerEnsureLargeC`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a076dbb7fcef0a019]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. The cover (ii) partitions the refined tubes, is balanced and factors from above and below for the slab test at error $\delta^{-\zeta}$. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.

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

The kept passage below (block b0421 of `frame:7.5`) refers to `squareGrainsGetLonger`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a076dbb7fcef0a019]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. The cover (ii) partitions the refined tubes, is balanced and factors from above and below for the slab test at error $\delta^{-\zeta}$. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.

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

The kept passage below (block b0422 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecomposition`: printed under the first obligation for this label.)

Kept passage:

[b0422]
We will now match the Conclusions of Proposition \ref{grainsDecomposition} to their counterparts from Moves \#1, \#2, \#3.


### O-ref:bigVolOrFactorFrostmanSlabLem@b0423

The kept passage below (block b0423 of `frame:7.5`) refers to `bigVolOrFactorFrostmanSlabLem`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a076dbb7fcef0a019]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. The cover (ii) partitions the refined tubes, is balanced and factors from above and below for the slab test at error $\delta^{-\zeta}$. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.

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

The kept passage below (block b0423 of `frame:7.5`) refers to `grainsDecomposition`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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


### O-ref:refinedInductionOnScaleProp@b0630

The kept passage below (block b0630 of `frame:10`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a076dbb7fcef0a019]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. The cover (ii) partitions the refined tubes, is balanced and factors from above and below for the slab test at error $\delta^{-\zeta}$. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests.

Kept passage:

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.


### O-ref:refinedInductionOnScaleProp@b0682

The kept passage below (block b0682 of `frame:11`) refers to `refinedInductionOnScaleProp`. That label was defined by text this entry removes and is now defined by the new block a076dbb7fcef0a019 of `new:grains`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `refinedInductionOnScaleProp`: printed under the first obligation for this label.)

Kept passage:

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.


### O-ref:WolffHairbrush@b0757

The kept passage below (block b0757 of `frame:B`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `WolffHairbrush`: printed under the first obligation for this label.)

Kept passage:

[b0757]
\section{Wolff's hairbrush argument and the proof of Proposition \ref{WolffHairbrush}}\label{WolffHairbrushSec}


### O-ref:WolffHairbrush@b0758

The kept passage below (block b0758 of `frame:B`) refers to `WolffHairbrush`. That label was defined by text this entry removes and is now defined by the new block a1709b79240abd1a9 of `new:signed`. Does the passage still hold, read with the new text in place of the old?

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

`assignedFactoring` is defined in block aace07ba07745f051 of `new:assigned-factors` (Proposition N1.2), statement:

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

`centeredModels` is defined in block a6405e23ca74ec46f of `new:phase-mesh` (Lemma N1.1), statement:

[a6405e23ca74ec46f]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

`convexGaps` is defined in block a40646d0da9523e30 of `new:convex-gaps` (Lemma N1.9), statement:

[a40646d0da9523e30]
\label{convexGaps}
Fix $0<e'<e<1/20$, $J_0=2+\lceil1/(ee')\rceil$, separated losses $\eta_0\ll\cdots\ll\eta_{J_0+1}$ and $u\ll\eta_0$. Use Lemma \ref{phaseMesh} at large fixed $M$ with either initial convex error $\le\delta^{-\eta_0}$. A subfamily retaining at least a $\delta^{O(J_0u)}$ fraction of fine labels has the corresponding every-scale tests at error $\delta^{-e-O(J_0\eta_{J_0})}$, or balanced nested covers at radii $1,\theta,\tau,\delta$ with $d=\tau/\theta\le\delta^e$. In each of these three gaps, each child family in its parent chart has $\CKT$ in the upper-test version, or $\CFC$ in the lower-test version, at most $\delta^{-O(J_0\eta_j)}$ for some step $j\le J_0$. In a retained $\theta$ parent choose any whole $\tau$ subtrees with at least $\delta^u$ of its retained leaves and any inherited mesh ratio $v\in[d^{1-e'},d^{e'}]$. Their occupied $v$ ancestors in the $\theta$ chart have $\CKT>\delta^{-\eta_{j+1}/4}$ in the upper-test version. In the lower-test version some ancestor's retained $\tau$ family has $\CFC>\delta^{-\eta_{j+1}/4}$ in its own chart.

`copyGain` is defined in block a173f2ddaee638217 of `new:shape-calibration` (Lemma N1.7), statement:

[a173f2ddaee638217]
\label{copyGain}
For a nonempty essentially distinct unit $\delta$-tube family in the unit ball, with $M=\CKT$, $\ell=\FS$ and $N$ labels, one has $M^{-3/2}\ell N\sqrt{|T|}\gtrsim1$.

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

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

`phaseMesh` is defined in block a6405e23ca74ec46f of `new:phase-mesh` (Lemma N1.1), statement:

(printed above)

`prismBound` is defined in block a75aa8e68eaf0472c of `new:prism-bound` (Lemma N1.5), statement:

[a75aa8e68eaf0472c]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$ suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}/F$ on nonempty $\delta^\eta$-dense tube families of arbitrary relative convex Frostman error $F$. Under $A(s)$, a nonempty $a^\eta$-dense essentially distinct family of affine images of round tubes or boxes of John dimensions $a,b,1$ in a fixed ball has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

`prismProduct` is defined in block a3bc3a9505c458781 of `new:rectangular-product` (Lemma N1.6), statement:

[a3bc3a9505c458781]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty essentially distinct rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a nonempty group of essentially distinct fine $\delta$-tubes of local relative error at most $F_{\rm in}$. Their total fine shade incidence is positive, with aggregate density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. A fine label may occur in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host. If each local restricted union has relative volume at least $B$ whenever its shade density is at least a fixed $\delta^w$, the bound is also $\gtrsim_\eps\delta^\eps b^s B/F_{\rm out}$ for $\eta$ sufficiently small compared to $w$.

`profile` is defined in block adcc213bb7d3db275 of `new:profile` (Proposition N1.8), statement:

[adcc213bb7d3db275]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. Suppose for every $\theta>0$ some $h',\eta'>0$ give volume $\gtrsim\delta^{s-h'}/F$ for $\delta^{\eta'}$-dense unit tubes when $\max(F,M)\geq\delta^{-\theta}$. Here $F,M$ are the relative and absolute convex errors. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.

`tubesVsPrismsSubSec` is defined in block b0182 of `frame:5.2` (Section 5.2), heading:

[b0182]
\subsection{Assertions $\cF$, $\cE$, and $\TcE$ are equivalent}\label{tubesVsPrismsSubSec}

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
