# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Convex covers
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 57a5f06fb945b0791d5d8432409c7b8882a6e870319676759890ae6d43b8fc9c (depth 1), 4582 lines, 85 pages
- resulting state: 06d49cd13da18ba480892cba72544d08d7cd9d20e2d4f38defcb0b9b6f594918 (depth 2), 4130 lines, 77 pages
- cut: 452 lines (an entry must cut at least 54, one page)
- obligations: 27

## Operations

### Operation 1: add `new:aspect-ratio-propositions` (Proposition N2.1)

Submitter's reason (a hint, never evidence): Proof.

New proposition, label `PropALLbPropGen`, printed as Proposition N2.1.

[NEW a845ea4e23bdd2c68]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular $a\times b\times2$ prisms.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat outputs of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B) when $\xi,\gamma$ are sufficiently small for its tolerance.

[NEW ae6afef4995ef9add]
Write $N=\#\tubes$, $u=|T|$, $J=\#\mathcal W$ and $w=ab$. Let $\mathcal T_W$ be the union of the fine families of the intermediate tubes contained in $W$. Use uniform bounds $M_I,L_I$ for the normalized fine convex Katz--Tao and slab Frostman constants, and $M_O,L_O$ for the analogous constants of the coarse prisms after a fixed contraction into the central half-ball. Both cases have $\CFC(\tubes_\rho^W)\le K$. Situation 2 of Remark \ref{discussionOfDRemark} gives $D\lesssim K$ on the coarse family, since (A) has $M_O\le K$ and (B) assumes local Katz--Tao tests.

[NEW a3e9a0837500fe2dc]
Put $U=\bigcup_TY(T)$ and $n_W=\#\mathcal T_W$. One shading suffices at bounded-below $\delta$. Balance and cover multiplicity give $n_W\sim_{K^{O(1)}}N/J$. Select a dyadic $a$-ball density level $\lambda$ of $U$ by incidence mass. Discard densities below $\delta^C$ first: cubes of diameter $a$ meeting them carry $O(\delta^C)$ union volume and multiplicity is polynomial. Drop prisms below retained mass $\delta^{4\eta}n_Wu$. Each tube belongs to at most $K^2$ groups, so the discard is $O(\delta^{2\eta}Nu)$ and $\gtrapprox_\delta K^{-O(1)}J$ prisms remain. The retained union in $W$ has volume $O(\lambda w)$ by testing occupied $a$-cubes with balls centered on retained points. Shade $W$ within $2a$ of that union. Its shaded points see $\gtrsim\lambda$ density of $U$ in $3a$-balls, giving $|U|\gtrsim\lambda|\bigcup_WY(W)|$ by Fubini. In (A) apply Lemma \ref{ellipsoidLem} in three coordinate strips to put half-volume overlap neighbors in a fixed dilation of one prism. The convex test bounds their degree by $O(K)$, so a color retains $\gtrapprox_\delta K^{-O(1)}J$ prisms.

[NEW aa05a2c2d6fa09805]
For an intermediate tube $R$ with $n_R$ children, retained fine mass $I_R$ and union $U_R$, shade $S_R=N_{2a}(R)$ by $W\cap N_a(U_R)$. Since $|S_R|\sim a^2$, its density is $\gtrsim I_R/(n_Ru)$: an $a$-ball sees at most $O(an_Ru)$ incidences, and separated centers yield disjoint quarter-balls of volume $\gtrsim a^3$ inside $W$. Balance and retained mass give average shading density $K^{-O(1)}$ on the family. In John's coordinates these are $a/b\times1\times1$ bodies up to constants (use a thin normal in the two wider coordinate directions). The local Frostman convex test on the contained $R$ gives Katz--Tao constant $\lesssim K(\#\tubes_\rho[W])a/b$. Lemma \ref{cordobaLem} gives density $\gtrapprox_\delta K^{-O(1)}$ in the coarse shade.

[NEW a035126dbf9fc6916]
Use $\cF$ by Proposition \ref{EiffF}. Apply Lemma \ref{ambientRelativeVolume} with loss $e=\min(\eps,1)/8$ to the normalized fine population and the contracted coarse prisms. The fine $D\lesssim1$ follows from Situation 3 of Remark \ref{discussionOfDRemark} using the enclosing John box. The coarse prisms meet the input ball, so contraction centers them inside the half-ball. Restriction preserves the convex and $D$ bounds and costs $K^{O(1)}$ in the slab bound. Set $q=3\sigma/2-1$, $n=n_W$ and $v\sim u/w$. The two applications have middle scales $\delta/a,b$ and volume parameters $v,w$, respectively. Multiply their bounds by Fubini, using $nJ\sim_{K^{O(1)}}N$ and $vw\sim u$. For small $\eta$ this gives
\[
|U|\gtrsim\delta^{\omega+\eps/2}(b/a)^\omega(M_I M_O)^q(L_I L_O)^{-\sigma}Nu(N\sqrt u)^{-\sigma}.
\]

[NEW a5541a0d1f720151d]
For (A), $W$ has length two so normalized fine tube diameters exceed $1/100$. Each tube size has constant physical volume. Lemma \ref{frostmanSlabTransitiveUnderCovers} gives $L_I\lessapprox_\delta K^{O(1)}\ell^\prime$ by balance and the intermediate convex test. Also $M_I\le m$, $M_O\le K$, and the inverse strip tests give $L_O\lesssim K^{O(1)}\ell$. Absorb the $K$-losses.

[NEW acbc9345b186bdb8f]
For (B) the identity cover gives $M_I\lesssim K^{O(1)}Nu/(Jw)$ and $L_I\le K$ by local Frostman tests and balance. The outer Frostman test gives $M_O\lesssim KJw$ and $L_O\lesssim K$. The population factor is therefore at least $(Nu)^qNu(N\sqrt u)^{-\sigma}=(\sqrt N\,u)^\sigma$, up to $K$ powers absorbed as above.


### Operation 2: add `new:canonical-two-tolerance-trichotomy` (Proposition N2.2)

Submitter's reason (a hint, never evidence): Proof.

New proposition, label `tubeTricotProp`, printed as Proposition N2.2.

[NEW af2a75ac816a43f56]
\label{tubeTricotProp}
Fix $0<\gamma<\zeta_2/100$ and $\xi>0$ with $\zeta_1\geq\zeta_2>0$. There is a sufficiently small $\eta>0$ for which the following holds for all sufficiently small $\delta$. Let $\tubes$ be $\delta$-tubes contained in a fixed $1/1000$-tube through the origin. Each center segment is centered at the point of its axis nearest the origin. Suppose $\CFC(\tubes)\leq\delta^{-\eta}$. A subpower refinement has one of these properties:
\begin{enumerate}
\item[(A)] It satisfies Definition \ref{convexAtEveryScaleFromAssouadPaper} with error $\delta^{-\zeta_1}$.
\item[(B)] There are $\delta\leq\tau<\rho\leq1$, a balanced partitioning $\tau$-cover and a balanced partitioning $\rho$-cover of that cover, with $\tau\leq\delta^{\zeta_1/5}\rho$. Below each $\tau$ parent the normalized fine Frostman convex error is at most $\delta^{-\zeta_2}$. Inside each $\rho$ parent the $\tau$ population is at least $\delta^{\zeta_2}(\rho/\tau)^2$ and has Katz--Tao convex error at most $\delta^{-\zeta_2}$. The $\rho$-family has Frostman convex error $\lessapprox_\delta\delta^{-\eta}$.
\item[(C)] An essentially distinct family $\mathcal W$ of congruent $a\times b\times2$ prisms is a $\delta^{-e}$-balanced partitioning cover and factors the fine tubes above and below with respect to the Frostman convex axioms with error $O(\delta^{-e})$. Here either $a\leq\delta^\gamma b$ and $e=\xi$, or $a\leq\delta^{\zeta_2/100}b$ and $e=4\gamma$. In both cases $\delta\leq a\leq b\leq1$ and $\CKT(\mathcal W[N_b(W)])\lesssim\delta^{-e}$ for each factor $W$.
\end{enumerate}

[NEW a7d5280bb2b9afba0]
Testing in the narrow input tube forces $\delta^\eta$ small. On the mesh $r=\delta^{j/N}$ with $1/N=\eta$, use nested dyadic cells of spacing comparable to $r/1000$ in slope and transverse intercept coordinates. Center the unit-length $r$ parents at the corresponding axes, centered longitudinally at the nearest point to the origin. Moving phase coordinates by $h$ changes the segments by $O(h)$, so containment has transverse margin since adjacent radii differ by $\delta^{-\eta}$. At scale one use one axial parent and at scale $\delta$ use the original fine labels. At each intermediate scale color the cell indices by residues modulo a sufficiently large fixed integer. Same-color enlarged parents cannot intersect in diameter one: this would put the indices within a fixed distance by endpoint comparison. Choose a color by fine population at each scale. This gives nested partitioning covers, including any fixed prescribed enlargement. For clarity, after any subpower refinement of such a finite tree we can enforce balance and preserve every previous local Frostman bound up to subpower factors. Process the lower levels first. Discard nodes that retained less than a sufficiently small subpower fraction of their previous population, losing a negligible share of the current population at that level since the nodes are disjoint on the leaves. Keep a dyadic class of the remaining node populations by total retained count. At a later level only whole earlier nodes are removed. This gives comparable populations within every level and a subpower relative retention in each surviving node. All the costs remain subpower since the number of levels is fixed.

[NEW a4c52345418e39cac]
We use one assembly in both flat cases. In each enlarged parent let $W$ be a factor of its assigned $\tau$ tubes, allowing $\tau=\delta$. Keep common factor dimensions and a common assigned count by fine mass. The fine counts per $\tau$ tube are comparable by balance. If a fine tube belongs to another $W$, its $\tau$ parent is in $W+B(C\tau)$ by matching unit endpoints. The factor short side is $\gtrsim\tau$, so padded uniqueness rules this out within a parent. Across parents it is impossible by the enlarged-parent separation. More-than-half overlap of factors also forces a common parent, by projecting their intersection along the long axis to a segment of length exceeding one. In that parent all conflicting factors fit in one fixed dilate, so its local convex test bounds conflict degree by a subpower factor. Keep a color by mass. Factors contained in the $b$-neighborhood of another are in the same parent as the latter, since they contain unit segments and $b=O(r)$ at parent radius $r$; these tests were already enforced by the local upper factor bound. The upper Frostman test passes from fine tubes by balance. Thus a lower fine Frostman error $L$ within each factor yields (C) with error $\lessapprox_\delta L$, when its aspect threshold is satisfied.

[NEW ad5cab9a7f13b4e1b]
Process the levels from fine to coarse. In each parent $R$ factor its fine family by Proposition \ref{factoringConvexSetsProp}, in physical coordinates with fixed large padding. Keep the locally refined families. If at least half the retained population is in parents with $\CFC(\tubes^R)\leq\delta^{-\zeta_1/2}$, retain those parents and proceed, balancing as just described. If every level passes, we obtain (A). Otherwise at the first failure, at radius $r_i$, retain the bad parents. If $m_R$ is the local Katz--Tao constant and $n_R$ the retained fine count, then $\CFC(\tubes^R)\sim m_R |R|/(n_R|T|)$. The incidence lower bound in Proposition \ref{factoringConvexSetsProp} implies $|W|\lessapprox_\delta\delta^{\zeta_1/2}|R|$ for each factor there. Use the padded rectangular option, including for the exceptional constants. Retain common factor dimensions $a,b$ by dyadic selection of the assigned populations. The boxes have length two and lie in fixed enlargements of their parents.

[NEW ad2eb64d8a0a3e12d]
If $a\leq\delta^\gamma b$, assemble with $\tau=\delta$. The lower factor test gives subpower $L$, within the allowance $e=\xi$. In the other case choose the first mesh radius $\tau\geq Cb$ for a sufficiently large constant $C$. The volume bound gives $\tau\leq\delta^{\zeta_1/5}r_i$ for small $\eta$. Each factor has child axes within $O(b)$ in phase coordinates, so assign all its children to a $\tau$-tube centered at a nearest point of the phase grid of spacing comparable to $\tau/1000$ to one child axis. It is inside the factor's original $r_i$ parent by the margin of that mesh. Since $\tau$ is small, the new family lies in the concentric $1/100$-tube needed for the factor theorem. Color these $\tau$ centers to enforce unique containment of the fine tubes as above and balance the new tree by whole-node selections. The local Frostman tests below each $\tau$ tube follow by summing the original fine tests in $Q\cap W$ over its assigned factors for any convex $Q$: the error is $\lessapprox_\delta |T_\tau|/|W|\leq\delta^{-2\gamma}$. The same error bounds the $\tau$ Katz--Tao tests in each $r_i$ parent. Indeed, a convex test containing some $\tau$ tubes has a fixed dilation containing a distinct assigned factor for each of them, since the factor is in a fixed dilation of its $\tau$ tube. Use the original local test on the factors. These conclusions persist under keeping entire $\tau$ parents.

[NEW ac8520a4c6511d691]
In the balanced tree take the smallest mesh radius $\rho\geq r_i$ with $(\#\tubes_\tau)/(\#\tubes_\rho)\geq\delta^{100\eta}(\rho/\tau)^2$. Scale one qualifies by the upwards Frostman inheritance. If $\rho=r_i$, dyadically equalize its $\tau$ counts by fine mass. The preceding local tests and the population lower bound then give (B). Otherwise the preceding mesh fails. Each $\rho$ parent has $O(\delta^{-4\eta})$ children at that mesh by counting phase cells, so the population ratio at $\rho$ is between $\delta^{100\eta}(\rho/\tau)^2$ and $\delta^{50\eta}(\rho/\tau)^2$. Factor the $\tau$ families in each $\rho$ parent by Proposition \ref{factoringConvexSetsProp}, using a fixed large padding constant $D$, keeping the balanced fine descendants. If at least half the population is in parents whose resulting normalized Frostman constant is at most $\delta^{-\zeta_2/2}$, keep a dyadic class of their retained $\tau$ counts by fine mass. Factoring retained a subpower share in each parent, so the population bounds give the local Katz--Tao bound, and upward inheritance gives (B).

[NEW a1d145e65644771ba]
Otherwise keep the bad $\rho$ parents and take common short dimensions $s,t$ for their factors $V$, at subpower cost. In these parents $m_R\gtrapprox_\delta\delta^{-\zeta_2/2+100\eta}$ for the retained $\tau$ family. Each $V$ contains at least $\gtrapprox_\delta m_R|V|/|T_\tau|$ retained $\tau$ tubes, whence $st\lessapprox_\delta\delta^{\zeta_2/2-50\eta}\rho^2$ and $s\gtrsim\tau$. Suppose $s\geq\delta^{\zeta_2/100}t$. The first mesh radius $t'\geq t$ is below $\rho$ for small $\eta$. If $t'<r_i$, each round factor receives $\tau$ tubes from just one $r_i$ parent: its child phases lie within $O(t)$, so two different parents would conflict under the enlarged-parent coloring. Testing $V$ within that $r_i$ population contradicts its small $\tau$ Katz--Tao bound. If $t'\geq r_i$, a round factor accounts for $O(1)$ of the original $t'$ parents by direction and transverse packing. Summing its population lower bound gives at most $\lessapprox_\delta\delta^{\zeta_2/2-100\eta}(\#\tubes_\tau)\tau^2/(st)$ such factors. A subpower share of the original $t'$ parents survives by balance, so the ratio at $t'$ is $\gtrapprox_\delta\delta^{-2\zeta_2/5}(t'/\tau)^2$, contradicting the minimality of $\rho$.

[NEW aef9aa94f8a02f5ab]
The remaining factors $V$ meet the strong aspect threshold. In $V$ let $J$ be its $\tau$ count and $n$ the common fine count per $\tau$ tube, with volumes $u,v$ for these two body sizes. The lower Frostman bounds give fine and parent Katz--Tao errors $\lessapprox_\delta\delta^{-2\gamma}nu/v$ and $\lessapprox_\delta Jv/|V|$. Multiplying by Lemma \ref{KTWSubMultiplicativeTubes} gives fine error $\lessapprox_\delta\delta^{-2\gamma}Jnu/|V|$. Assemble with $L=\delta^{-2\gamma}$, using $e=4\gamma$.


### Operation 3: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Proof.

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


### Operation 4: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (5 blocks):

[REMOVED b0280]
Finally, we consider the case where the prisms in $\mathcal{W}$ are not flat, in the sense that $a\geq\delta^{\zeta_5}b$. In this case we can replace each prism $W\in\mathcal{W}$ by its $b$-neighbourhood, and then refine the corresponding set of $b$-tubes $\tubes_b$ by a factor of $(b/a)^3 \leq \delta^{-3\zeta_5}$ (this is the number of essentially distinct $a\times b\times 1$ prisms that can fit inside a $b$ tube) so that the tubes in $\tubes_b$ are essentially distinct. Since $|W|\lessapprox_\delta \delta^{\zeta_4}$ and $a\geq\delta^{\zeta_5}b$, we have
\begin{equation}\label{lowerBdOnB}
b\lessapprox_\delta \delta^{\zeta_4/2 - \zeta_5}\leq \delta^{\zeta_4/3}.
\end{equation}
To recap, the set $\tubes_b$ has the following properties.
\begin{itemize}
	\item $\CKT(\tubes_b)\lesssim \frac{b}{a}\CKT(\mathcal{W})\lessapprox_\delta \delta^{-\zeta_5}\leq b^{-3\zeta_5/\zeta_4}.$
	\item $\FS(\tubes_b)\lesssim\delta^{-3\zeta_5}\FS(\mathcal{W})\lessapprox_\delta \delta^{-3\zeta_5}\FS(\tubes) \lessapprox_\delta \delta^{-3\zeta_5-\eta}$.
	\item For each $T_b\in\tubes_b$, we have $\CFC(\tubes^{T_b})\lesssim \frac{b}{a}\CFC(\tubes^{W})\lessapprox_\delta \delta^{-\zeta_5}$, where $\mathcal{W}\ni W\subset T_b$ is the prism containing all of the tubes in $\tubes[T_b]$.
	\item For each $T_b\in\tubes_b$, we have $\#\tubes^{T_b} \lessapprox_{\delta}  \CKT(\mathcal{W}) \frac{b}{a}  \#\tubes^W \lessapprox_{\delta}  \frac{b}{a} m \frac{|W|}{|T|} \lessapprox_{\delta} \delta^{-2\zeta_5} m \frac{|T_b|}{|T|}.$
\end{itemize}
(For the second item above, we make crucial use of the fact that $\FS(\tubes)\leq\delta^{-\eta}$, which is why the conclusion of Lemma \ref{weakerPropEquivDE} only says that $\TcE(\sigma,\omega'-\alpha)$ is true, rather than the superficially stronger statement $\cE(\sigma,\omega'-\alpha)$).

[REMOVED b0281]
Mirroring the argument in Step 2, refine the shadings $Y(T)$ on each set of tubes $\tubes[T_b]$ to have average density on balls of radius $b$. We define the shading $Y_b(T_b)$ to be the union of those $b$-balls that intersect $\bigcup_{\tubes[T_b]}Y(T)$. Then $(\tubes_b, Y_b)_b$ is $\delta^{\eta}\geq b^{3\eta/\zeta_4}$ dense. We thus have the following analogue of \eqref{boundYTByProduct}:
\begin{equation}\label{boundYTByProductTwoTerms}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq
\bigg(\Big|\bigcup_{T_b\in\tubes_b}Y_\rho(T_b)\Big|\bigg)
\bigg( \inf_{T_b\in\tubes_b}\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|\bigg).
\end{equation}

[REMOVED b0282]
Let $\eps_4 = \frac{\zeta_4(\omega-\omega')}{12}$. If $\zeta_5$ and $\eta$ are selected sufficiently small depending on $\zeta_4$ and $\eps_4$ (which in turn depend on $\omega$ and $t$), then we can use the estimate \eqref{defnCDEqn} from Assertion $\cD(\sigma,\omega)$ to conclude that
\begin{equation}\label{volumeBdOnTb}
\Big|\bigcup_{T_b\in\tubes_b}Y_\rho(T_b)\Big| \gtrsim b^{\omega+\eps_4}(\#\tubes_b)|T_b|\big((\#\tubes_b)|T_b|^{1/2}\big)^{-\sigma}.
\end{equation}

[REMOVED b0283]
Finally, we would like to obtain the estimate
\begin{equation}\label{volumeBdOnTInsideTb}
\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|\gtrsim \delta^{\eps_4}\big(\frac{\delta}{b}\big)^{\omega'}\Big((\#\tubes^{T_b})^{1/2}\frac{|T|}{|T_b|}\Big)^{\sigma}.
\end{equation}
When $\delta/b>\delta^{\eps_4/2}$, we have that \eqref{volumeBdOnTInsideTb} follows from the elementary fact that the shading on each $Y(T)$ is $\gtrapprox \delta^{\eta}$ dense, and the union on the LHS of \eqref{volumeBdOnTInsideTb} is bounded by the volume of a single tube. On the other hand, when $\delta/b\leq\delta^{\eps_4/2}$, we have that \eqref{volumeBdOnTInsideTb} follows from the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega')$, provided $\zeta_5$ is chosen sufficiently small depending on $\zeta_4$ and $\eps_4$, since $\CFC(\tubes^{T_b})\lessapprox \delta^{-\zeta_5}$.

[REMOVED b0284]
Since $\#\tubes^{T_b}\lessapprox m \delta^{-2\zeta_5}\frac{|T|}{|T_b|}$ for each $T_b\in\tubes_b$ (where $m= \CKT(\tubes)$), \eqref{volumeBdOnTInsideTb} becomes
\begin{equation}\label{volumeBdOnTInsideTbUseful}
\Big|\bigcup_{T^{T_b} \in\tubes^{T_b}}Y^{T_b}(T^{T_b})\Big|
\gtrsim \delta^{\eps_4+2\zeta_5}\big(\frac{\delta}{b}\big)^{\omega'} m^{-1}(\#\tubes^{T_b})\frac{|T|}{|T_b|}\Big(m^{-3/2}(\#\tubes^{T_b})\Big(\frac{|T|}{|T_b|}\Big)^{1/2}\Big)^{-\sigma}.
\end{equation}
Combining \eqref{boundYTByProductTwoTerms}, \eqref{volumeBdOnTb}, \eqref{volumeBdOnTInsideTbUseful}, and \eqref{lowerBdOnB}, we conclude that if we select $\zeta_5\leq\zeta_4(\omega-\omega')/12$, then
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
& \geq  \delta^{\omega'+\eps_4+2\zeta_5}b^{\omega-\omega' + \eps_4} m^{-1}(\#\tubes)|T|\Big(m^{-3/2}(\#\tubes)|T|^{1/2}\Big)^{-\sigma}\\
& \geq  \delta^{\omega' - \frac{\zeta_4(\omega-\omega')}{12}} m^{-1}(\#\tubes)|T|\Big(m^{-3/2}(\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\end{split}
\end{equation}
We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_4t}{12},$ and $\eta>0$ is chosen sufficiently small.
\end{proof}


### Operation 5: remove `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Proof.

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


### Operation 6: add `new:compatible-compact-factors` (Proposition N2.3)

Submitter's reason (a hint, never evidence): Proof.

New proposition, label `factoringConvexSetsProp`, printed as Proposition N2.3.

[NEW a0480a16afaa79da4]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a subpower refinement $\mathcal U'$ and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. It satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors.

[NEW a2e77f9acc1058c90]
Repeatedly maximize the remaining body count divided by convex test volume and assign and remove all bodies in a maximizing hull. These maxima decrease and have polynomial range by the inradius and the fixed containing ball. Take outer John boxes with rounded dyadic axes, changing volumes by a fixed factor. In the centered narrow case the hull lies in $B(0,3/5)$ and its middle John axis is $O(1/100)$ by the transverse diameter bound. Center a length-two interval at the extreme projections' midpoint. Its box is still in a fixed John dilation of the hull, using the contained unit segment, and has the claimed short widths.

[NEW a5623a7bd624f2064]
Select common box dimensions and a dyadic maximizing count-density range $[m,2m)$ by assigned count. The first such suffix has at most $2m|Q|$ bodies in each convex test $Q$. For box volume $w$ the original assigned load is comparable to $mw$. Merge coincident boxes. The sum of padded containment degrees is $O(D^3)$ times the assigned count $M$.

[NEW a099c7c9a3f93fe64]
Sample each box with probability a sufficiently small multiple of $D^{-3}$. At least half the labels have degree $O(D^3)$; for each, the probability that its assigned box is the only sampled dilate containing it is $\gtrsim D^{-3}$. Fix a sample retaining this fraction. The assignment graph has one edge per retained body and $O(M/(mw))$ box vertices. Lemma \ref{graphRefinementLemma} retains half the labels with load $\gtrsim D^{-3}mw$ in each surviving box.

[NEW a3c8750e3e24d90e4]
The suffix bound gives $\CKT(\mathcal U')\lesssim mv$, hence (ii). Counting the disjoint assigned loads gives the upper box test. The suffix test inside each $W$, divided by its assigned load and normalized by volume, gives the lower relative test. The ball option uses $\CFC=1$ and its full-family count density. The individual tube option uses $\CKT=1$ and the normalized singleton test.


### Operation 7: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Proof.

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


### Operation 8: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Proof.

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


### Operation 9: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (11 blocks):

[REMOVED b0266]
We first consider the case where there exists a subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$, and $\CFC(\tubes')\leq\delta^{-\zeta_4}$ (this assumption will remain until Step 4, where we will consider the case where no such subset exists). Abusing notation slightly, we will continue to use $\tubes$ to refer to this subset. In particular, we have that
\begin{equation}\label{lotsOfTubes}
\#\tubes \gtrapprox_\delta \delta^{\eta+\zeta_4}m|T|^{-1},\quad\textrm{and}\quad \CFC(\tubes)\leq\delta^{-\zeta_4}.
\end{equation}

[REMOVED b0267]
If $\zeta_4$ and $\eta$ are chosen sufficiently small compared to $\zeta_1,\zeta_2,\zeta_3$, then we can apply Proposition \ref{tubeTricotProp} to $(\tubes,Y)_{\delta}$, with $\zeta_1,\zeta_2,\zeta_3$ as specified above. We will select $\zeta_1=\zeta_1(\omega)$ and $\eta$ sufficiently small so that if Conclusion (A) of Proposition \ref{tubeTricotProp} holds, then we can use Theorem \ref{WZThm52} to conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega},
\]
and hence \eqref{desiredOmegaOmegaPrimeVolumeBd} holds provided we choose $\alpha(\omega,t)\leq t$. Henceforth we shall assume that Conclusion (A) of Proposition \ref{tubeTricotProp} does \emph{not} hold.

[REMOVED b0268]
\medskip

[REMOVED b0269]
\noindent{\bf Step 2.} Suppose that Conclusion (B) of Proposition \ref{tubeTricotProp} holds. We will define shadings $Y_\tau$ and $Y_\rho$ on the sets of tubes $\tubes_\tau$ and $\tubes_\rho$ as follows. For each $T_\tau\in\tubes_\tau$, we refine the shading on $\tubes[T_{\tau}]$ to have average density on balls of radius $\tau$ (see \eqref{densityRho} and the surrounding discussion). We define the shading $Y_\tau(T_\tau)$ to be the union of those $\tau$-balls that intersect $\bigcup_{\tubes[T_\tau]}Y(T)$. We perform the analogous procedure to define $Y_{\rho}$ (this induces a refinement on the shadings $Y_\tau$ and $Y$).

[REMOVED b0270]
After these steps have been performed, $(\tubes_\rho, Y_\rho)_\rho$ is $\delta^{O(\eta)}$ dense; each pair $(\tubes_\tau^{T_\rho},Y_\tau^{T_\rho})_{\tau/\rho}$ is $\delta^{O(\eta)}$ dense; and each pair $(\tubes^{T_\tau}, Y^{T_{\tau}})_{\delta/\tau}$ is $\delta^{O(\eta)}$ dense. Furthermore, we have
\begin{equation}\label{boundYTByProduct}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq
\bigg(\Big|\bigcup_{T_\rho\in\tubes_\rho}Y_\rho(T_\rho)\Big|\bigg)
\bigg( \inf_{T_\rho\in\tubes_\rho}\Big|\bigcup_{T_\tau^{T_\rho} \in\tubes_\tau^{T_\rho}}Y_{\tau}^{T_\rho}(T_\tau^{T_\rho})\Big|\bigg)
\bigg( \inf_{T_\tau\in\tubes_\tau}\Big|\bigcup_{T^{T_\tau} \in\tubes^{T_\tau}}Y^{T_\tau}(T^{T_\tau})\Big|\bigg).
\end{equation}
Our next task is to estimate the three terms on the RHS of \eqref{boundYTByProduct} as follows.
\begin{align}
\label{estimateScaleRho}
\Big|\bigcup_{T_\rho\in\tubes_\rho}Y_\rho(T_\rho)\Big| & \geq \delta^{\eps_1}\rho^{\omega'}\big((\#\tubes_\rho)^{1/2}|T_\rho|\big)^\sigma,\\
\label{estimateScaleRhoTau}
\inf_{T_\rho\in\tubes_\rho}\Big|\bigcup_{T_\tau^{T_\rho} \in\tubes^{T_\rho}}Y_{\tau}^{T_\rho}(T_\tau^{T_\rho})\Big|
& \geq \delta^{\eps_1} \Big(\frac{\tau}{\rho}\Big)^{\omega}\Big(\Big(\frac{\#\tubes_\tau}{\#\tubes_\rho}\Big)^{1/2} \frac{|T_\tau|}{|T_\rho|}\Big)^\sigma,\\
\label{estimateScaleTauDelta}
\inf_{T_\tau\in\tubes_\tau}\Big|\bigcup_{T^{T_\tau} \in\tubes^{T_\tau}}Y^{T_\tau}(T^{T_\tau})\Big|
& \geq \delta^{\eps_1} \Big(\frac{\delta}{\tau}\Big)^{\omega'}\Big(\Big(\frac{\#\tubes}{\#\tubes_\tau}\Big)^{1/2} \frac{|T|}{|T_\tau|}\Big)^\sigma,
\end{align}
where $\eps_1 = \frac{\zeta_1}{24}(\omega-\omega')$.

[REMOVED b0271]
First, observe that if we choose $\eta$ sufficiently small, then \eqref{estimateScaleRho} (resp.~\eqref{estimateScaleRhoTau} or \eqref{estimateScaleTauDelta}) immediately holds if $\rho >\delta^{\eps_1/2}$ (resp.~$\delta/\tau > \delta^{\eps_1}/2$). This is because the volume of the union \eqref{estimateScaleRho} is bounded by the volume of a single tube. In particular, we have the following
\begin{itemize}
\item Either \eqref{estimateScaleRho} automatically holds, or $(\tubes_\rho,Y_\rho)_\rho$ is $\rho^{O(\eta/\eps_1)}$ dense and satisfies $\CFC(\tubes_\rho)\lesssim \rho^{-2\zeta_2/\eps_1}$.
\item Since $\eps_1\leq \zeta_1/24$ and $\tau \leq \delta^{\zeta_1/5}\rho$, each pair $(\tubes_\tau^{T_\rho},Y_\rho^{T_\rho})_{\tau/\rho}$ is $(\tau/\rho)^{O(\eta/\eps_1)}$ dense and satisfies $\CKT(\tubes_\tau^{T_\rho})\lesssim (\tau/\rho)^{-2\zeta_2/\eps_1}$ and $\#\tubes_\tau^{T_\rho} \geq (\tau/\rho)^{2\zeta_2/\eps_1}(\rho/\tau)^2$.
\item Either \eqref{estimateScaleTauDelta} automatically holds, or each pair $(\tubes^{T_\tau}, Y^{T_{\tau}})_{\delta/\tau}$ is $(\delta/\tau)^{O(\eta/\eps_1)}$ dense and satisfies $\CKT(\tubes^{T_\tau})\lesssim (\delta/\tau)^{-2\zeta_2/\eps_1}$.
\end{itemize}

[REMOVED b0272]
If we select $\eta$ and $\zeta_2$ sufficiently small, depending on $\omega$ and $t$ (recall that $t\leq \omega-\omega'$) ($\eta$ and $\zeta_2$ also depend on $\eps_1$, but $\eps_1$ only depends on $\zeta_1=\zeta_1(\omega)$, $\omega$ and $t$), then in light of the three bullet points above, the estimates \eqref{estimateScaleRho}, \eqref{estimateScaleRhoTau}, and \eqref{estimateScaleTauDelta} follow from $\cE(\sigma,\omega')$, $\cD(\sigma,\omega)$, and $\cE(\sigma,\omega')$, respectively.

[REMOVED b0273]
Combining \eqref{boundYTByProduct}, \eqref{estimateScaleRho}, \eqref{estimateScaleRhoTau}, and \eqref{estimateScaleTauDelta}, we conclude that
\begin{equation}\label{improvedFrostmanBd}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|  \geq \delta^{3\eps_1}\Big(\frac{\rho}{\tau}\Big)^{\omega-\omega'}\delta^{\omega'}\Big((\#\tubes)^{1/2}|T|\Big)^\sigma
\geq \delta^{\frac{\zeta_1(\omega-\omega')}{8}}\delta^{\omega'}\Big((\#\tubes)^{1/2}|T|\Big)^\sigma.
\end{equation}
Combining \eqref{lotsOfTubes} and \eqref{improvedFrostmanBd}, we verify that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_1 t}{16}$; $\zeta_4<\frac{\zeta_1 t}{17}$; and $\eta>0$ is chosen sufficiently small. Henceforth we shall assume that Conclusion (B) of Proposition \ref{tubeTricotProp} does \emph{not} hold.

[REMOVED b0274]
\medskip

[REMOVED b0275]
\noindent{\bf Step 3.} Suppose that Conclusion (C) of Proposition \ref{tubeTricotProp} holds, i.e. there is a set $\mathcal{W}$ of $a\times b\times 1$ prisms, with $a\leq\delta^{\zeta_2/100}b$, so that $\mathcal{W}$ satisfies the hypotheses of Proposition \ref{aLLbProp}(B): $\mathcal{W}$ factors $\tubes$ above and below with respect to the Frostman Convex Wolff Axioms with error $O(\delta^{-\zeta_3})$. And for each $W\in\mathcal{W}$ we have $\CKT(\mathcal{W}[N_b(W)])\lesssim\delta^{-\zeta_3}$.

[REMOVED b0276]
Let $\eps_2 = \zeta_2\omega/200$. If $\zeta_3$ is selected sufficiently small depending on $\zeta_2$ and $\eps_2$ (both of these numbers in turn ultimately only depend on $\omega$ and $t$) and if $\eta>0$ is selected sufficiently small, then by Proposition \ref{aLLbProp}(B) (with $\eps_2$ in place of $\eps$) we have
\begin{equation}\label{case3Estimate}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| &\gtrsim \delta^{\omega'+\eps_2}\Big(\frac{b}{a}\Big)^{\omega'}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}\\
& \geq \delta^{\omega'+\eps_2}\delta^{-\frac{\zeta_2\omega}{100}}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}\\
& \geq \delta^{\omega'-\frac{\zeta_2\omega}{200}}\big((\#\tubes)^{1/2}|T|\big)^{\sigma}.
\end{split}
\end{equation}
Combining \eqref{lotsOfTubes} and \eqref{case3Estimate},  we verify that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_2\omega}{400}$; $\zeta_4<\frac{\zeta_2\omega}{500}$; and $\eta>0$ is chosen sufficiently small.


### `weakerPropEquivDE` (Lemma 6.4) after this entry, in full

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

[b0263]
\begin{proof}
Let $\alpha = \alpha(\sigma, \omega,t)>0$ be a small number to be specified below. Let $\eta,\kappa>0$ be small numbers that depend on $\omega,\omega',$ and $\sigma$. Our goal is to prove that if $(\tubes,Y)_{\delta}$ is $\delta^{\eta}$ dense with $\FS(\tubes)\leq\delta^{-\eta}$, then
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_{T\in\tubes}\Big|\geq \kappa\delta^{\omega'-\alpha}m^{-1}(\#\tubes)|T|\Big( m^{-3/2} (\#\tubes)|T|^{1/2} \Big)^{-\sigma},
\end{equation}
with $m = \CKT(\tubes)$. Note that the estimate \eqref{desiredOmegaOmegaPrimeVolumeBd} is slightly stronger than the desired estimate $\TcE(\sigma, \omega'-\alpha)$, since there is no additional $\delta^{\eps}$ loss; this stronger estimate is possible since $\omega'-\omega>0$, which gives us a bit of ``wiggle room.''

[b0264]
\medskip

[b0265]
\noindent{\bf Step 1.}
Without loss of generality we may suppose that $|Y(T)|\geq \delta^{\eta}|T|$ for each $T\in\tubes$. Let $\zeta_i=\zeta_i(\sigma, \omega,t)$, $i=1,\ldots,5$ be small quantities to be chosen below; we will have $\zeta_{i+1}$ very small compared to $\zeta_i$, and $\eta$ very small compared to $\zeta_5$.

[NEW a13533acc1d94f69c]
Let $s_0=\inf\{s\geq\omega+t:\cE(\sigma,s)\text{ holds}\}$. It is attained by the arbitrary-loss quantifier in the definition. It suffices to prove the gain at $\omega'=s_0$, since the other exponents follow by monotonicity. Put $N=\#\tubes$ before the normalization below. The dimensionless factor in \eqref{desiredOmegaOmegaPrimeVolumeBd} is $(N|T|/m)^{1-3\sigma/2}(\sqrt N|T|)^\sigma$. Its first factor is $O(1)$ by the unit-ball test and the second by tube packing.

[NEW af450741e2aa5e787]
Keep a fixed fraction by count in a direction cap of radius $10^{-4}$, and retain a $C\delta$-separated axis net in slope and transverse intercept coordinates for large fixed $C$. Each discarded phase cell holds $O(1)$ tubes by longitudinal packing. Contract the family and shading by a fixed factor $c<10^{-4}$ and extend each axis about its nearest point to the origin to length one. The new radius is $c\delta$ and the family lies in the axial $1/1000$-tube. Phase separation is at least $Cc\delta$, ruling out half-volume overlap. Convex tests pull back on the contracted original bodies. A positive slab test has volume comparable to its capped width by the unit segment and its interior midpoint, so the inverse strip costs only a fixed factor. Densities also change by a fixed factor. Continue with the new radius as $\delta$, keeping the original $m,N$.

[NEW a25bab986b82c241c]
Choose $\zeta_1$ small enough for Theorem \ref{WZThm52} with volume exponent less than $\omega$. Choose $\gamma,\xi$ by the flat-case requirements below. If a subset of relative size at least $\delta^\eta$ has $\CFC\leq\delta^{-\zeta_4}$, choose $\zeta_4,\eta$ small enough to apply Proposition \ref{tubeTricotProp} to it. In (A), Theorem \ref{WZThm52} yields volume $\gtrsim\delta^\omega$, giving \eqref{desiredOmegaOmegaPrimeVolumeBd} if $\alpha\leq t$. In (B) and (C), the retained family has dense shadings and population $\gtrapprox_\delta\delta^{O(\eta)}N$.

[NEW a218830592f979d05]
At a tube-cover transition, suppose any halving of a parent's child incidence still has relative union volume at least $v_0$, uniformly over parents. Tile by cubes of diameter the parent radius $r$. Cubes meeting a parent have total volume $O(|P|)$, so the cubes of local child-union density below $c v_0$ carry less than half its incidence if $c$ is small. Shade $P$ by the intersections with $r$-balls centered at one child point from each other cube. This shade has density comparable from below to the child incidence density: each cube costs $O(r)$ of the full child volume and gives $\gtrsim r^3$ of parent shade with bounded overlap. Every coarse shaded point sees density $\gtrsim v_0$ of the pre-restriction fine union in a comparable ball. Fubini gives the product bound, and this procedure from fine to coarse keeps all populations and axiom tests.

[NEW a7b7fc97d8a9f26c6]
Normalize child families in parent coordinates by a fixed contraction and unit extensions along their axes about the nearest points to the origin. Write $d$ for the child-to-parent radius ratio. Conflicting extensions have original axes within $O(rd)$ in slope and intercept for parent radius $r$, so packing and coloring cost fixed factors. The convex tests pull back to the original contained children, and positive slab tests have width comparable to volume in the central half-ball. They preserve shade mass and cost at most $\delta^{O(\eta)}$ in the count and tests by the density floor.

[NEW ac52fe63e85854838]
For a normalized family of $n$ unit tubes of relative radius $d$ and volume $v$, write $P(d,n)=(\sqrt n\,v)^\sigma$. With density $\gtrapprox_\delta\delta^{O(\eta)}$ and convex Frostman error $\lessapprox_\delta\delta^{-a}$, we have $m\lessapprox_\delta\delta^{-a}nv$ and $\ell\lessapprox_\delta\delta^{-a}$. Substitution in $\cE(\sigma,\omega')$ gives union $\gtrapprox_\delta\delta^{L+a}d^{\omega'}P(d,n)$ for any fixed $L>0$ and small $\eta$, using loss $L/2$ when $d\le\delta^{L/4}$. For larger $d$ one shade suffices by tube packing and $d^2\ge\delta^{L/2}$.

[NEW aa00d8fefc6ae9486]
On a transition where the $\cD$ tests hold, its normalized result instead gives $\gtrsim\delta^Ld^\omega P(d,n)(nv)^{1-3\sigma/2}$. Transmit these bounds by the preceding cube construction, applicable to any half-mass restriction. With one $\cD$ transition of ratio $d$ and population $n_D$, the relative volumes, populations and scales telescope to $\delta^{\omega'}P(\delta,N')$ times $d^{\omega-\omega'}(n_Dv_D)^{1-3\sigma/2}$, at the product of the local losses, where $N'$ is the retained fine population.

[NEW afc44c7ae6a22252e]
In trichotomy case (B) use $\cD$ in the middle, at $d=\tau/\rho\le\delta^{\zeta_1/5}$. There $nv\gtrapprox_\delta\delta^{\zeta_2+O(\eta)}$ and $\CKT\lesssim\delta^{-\zeta_2}$, so $\FS\lessapprox_\delta\delta^{-2\zeta_2-O(\eta)}$. Both errors and the normalized density meet its tolerance for sufficiently small $\zeta_2,\eta$. The two convex Frostman families use the local $\cE$ bound with $a=\zeta_2$. The product thus gains $\delta^{-\zeta_1t/5+3L+3\zeta_2+O(\eta)}$, giving \eqref{desiredOmegaOmegaPrimeVolumeBd} when $L,\zeta_2,\eta$ are small.

[NEW aad806e9871a5645a]
In either flat alternative of (C), write $k$ for its aspect exponent, so that $b/a\geq\delta^{-k}$. Apply Proposition \ref{aLLbProp}(B) to its balanced essentially distinct prism factors, with loss $k\omega/2$. Use the local Katz--Tao tests and both Frostman convex tests from (C).

[NEW af75b733a944f8689]
For the alternative $k=\zeta_2/100$, choose $\gamma$ small enough to meet the required tolerance, and then choose $\xi$ for $k=\gamma$. The aspect gain is $\delta^{-k\omega}$, hence the displayed loss leaves exponent $\omega'-k\omega/2$. The retained population compares to \eqref{desiredOmegaOmegaPrimeVolumeBd} as above. Take $\alpha<\gamma\omega/4$ and $\eta$ small enough.

[b0277]
\medskip

[b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).

[b0279]
If the prisms in $\mathcal{W}$ are flat, in the sense that they are comparable to $a\times b\times 1$ prisms with $a\leq\delta^{\zeta_5}b$, then we can apply Proposition \ref{aLLbProp}(A) with $\eps_3 = \zeta_5\omega'/2$ to conclude that
\begin{equation}\label{conclusionStep4Flat}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{\omega'+\eps_3}\Big(\frac{b}{a}\Big)^{\omega'} (m')^{-1}(\#\tubes')|T|\big((m')^{-3/2}(\ell') (\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
&\gtrapprox \delta^{\omega'-\frac{\zeta_5\omega'}{2}+2\eta}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{split}
\end{equation}
In the second inequality, we used the fact that $\#\tubes'\geq \delta^{\eta}\#\tubes$; $\ell':=\FS(\tubes')\lessapprox \delta^{-\eta}$; $m':=\CKT(\tubes')\leq m$; and $\sigma\leq 2/3$. We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_5\omega}{4} \leq\frac{\zeta_5\omega'}{4}  $ and $\eta>0$ is chosen sufficiently small.

[NEW ade93313b85848414]
In the round case $a\geq\delta^{\zeta_5}b$, replace each factor $W$ by the radius-$Cb$ tube on one assigned fine axis. Centered unit endpoints of all assigned tubes are within $O(b)$ by box containment, so this tube contains them and $W$ lies in its fixed homothetic dilation. By John comparability a fixed dilation of any convex test on these parents counts all their factors. The factor bound gives $\CKT\lessapprox_\delta b/a$ and the same conflict degree, since half-volume overlap or a shared child forces phase proximity. Color and balance by population. The relative lower convex test also costs $O(b/a)$ by the volume comparison, while the slab error passes upwards by balance.

[NEW af2015029eea204d1]
Here $b\lessapprox_\delta\delta^{\zeta_4/2-\zeta_5}\leq\delta^{\zeta_4/3}$. Transmit the fine bound on any half-mass restriction at loss $L\ll\zeta_4t$. The product rule applies the $\cD$ transition to these parents and the $\cE$ transition below them, where the convex Frostman error is at most $\delta^{-O(\zeta_5)}$. Density and slab losses are admissible for small $\zeta_5,\eta$.

[NEW a9e348e5fb93559e4]
The assigned populations have $n_P\#\tubes_b\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}N$. For $v=|T|/|T_b|$, the original convex test gives $n_Pv\lesssim m$. Thus the top $\cD$ population factor is at least $\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}(N|T|/m)^{1-3\sigma/2}$. The scale gain is $b^{\omega-\omega'}\ge\delta^{-\zeta_4t/3}$. Taking $L,\zeta_5,\eta$ small relative to $\zeta_4t$ absorbs the product losses and proves \eqref{desiredOmegaOmegaPrimeVolumeBd} for a common positive $\alpha$. At bounded-below $\delta$ one average shade suffices by packing.


## Obligations

### O-proof:new:aspect-ratio-propositions

Is the proof of the new unit `new:aspect-ratio-propositions` (operation above) a complete and correct proof of its statement?

### O-proof:new:canonical-two-tolerance-trichotomy

Is the proof of the new unit `new:canonical-two-tolerance-trichotomy` (operation above) a complete and correct proof of its statement?

### O-patch:weakerPropEquivDE

Is the proof of `weakerPropEquivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:compatible-compact-factors

Is the proof of the new unit `new:compatible-compact-factors` (operation above) a complete and correct proof of its statement?

### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a0480a16afaa79da4 of `new:compatible-compact-factors`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a0480a16afaa79da4]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a subpower refinement $\mathcal U'$ and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. It satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors.

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a0480a16afaa79da4 of `new:compatible-compact-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a0480a16afaa79da4 of `new:compatible-compact-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a845ea4e23bdd2c68]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular $a\times b\times2$ prisms.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat outputs of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B) when $\xi,\gamma$ are sufficiently small for its tolerance.

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a845ea4e23bdd2c68]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular $a\times b\times2$ prisms.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat outputs of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B) when $\xi,\gamma$ are sufficiently small for its tolerance.

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a845ea4e23bdd2c68]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular $a\times b\times2$ prisms.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat outputs of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B) when $\xi,\gamma$ are sufficiently small for its tolerance.

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:PropALLbPropGen@b0142

The kept passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a845ea4e23bdd2c68]
\label{PropALLbPropGen}
Assume $\cE(\sigma,\omega)$ with $0<\sigma\leq 2/3$ and $\omega>0$. Given $\eps>0$, take $\eta>0$ sufficiently small and put $K=\delta^{-\eta}$. Let $(\tubes,Y)_\delta$ be $K^{-1}$ dense and $\delta\leq\rho\leq a\leq b\leq1$. Let $\tubes_\rho$ cover $\tubes$ and $\mathcal W$ cover $\tubes_\rho$, both $K$-balanced and $K$-almost partitioning. Let $\mathcal W$ consist of congruent rectangular $a\times b\times2$ prisms.
(A) Suppose that the first cover factors from below for the Frostman slab axioms with error $\ell^\prime$, and $\mathcal W$ factors from above for the Katz--Tao convex axioms and from below for the Frostman convex axioms with error $K$. Then for $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, the identity bound is
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{aLLbProp}The identity cover has $\ell^\prime\lesssim1$ by the singleton test. In general multiply the right-hand side by $(\ell^\prime)^{-\sigma}$.
(B) Suppose $\rho=\delta$, $\tubes_\rho=\tubes$, and $\mathcal W$ is essentially distinct. Suppose it factors $\tubes$ above and below for the Frostman convex axioms with error $K$, and each $\CKT(\mathcal W[N_b(W)])\leq K$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_TY(T)\Big|\gtrsim\delta^{\omega+\eps}(b/a)^\omega((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}
The flat outputs of Proposition \ref{tubeTricotProp}(C) meet the cover hypotheses of (B) when $\xi,\gamma$ are sufficiently small for its tolerance.

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:PropALLbPropGen@b0143

The kept passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:PropALLbPropGen@b0239

The kept passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0260 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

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

[NEW af2a75ac816a43f56]
\label{tubeTricotProp}
Fix $0<\gamma<\zeta_2/100$ and $\xi>0$ with $\zeta_1\geq\zeta_2>0$. There is a sufficiently small $\eta>0$ for which the following holds for all sufficiently small $\delta$. Let $\tubes$ be $\delta$-tubes contained in a fixed $1/1000$-tube through the origin. Each center segment is centered at the point of its axis nearest the origin. Suppose $\CFC(\tubes)\leq\delta^{-\eta}$. A subpower refinement has one of these properties:
\begin{enumerate}
\item[(A)] It satisfies Definition \ref{convexAtEveryScaleFromAssouadPaper} with error $\delta^{-\zeta_1}$.
\item[(B)] There are $\delta\leq\tau<\rho\leq1$, a balanced partitioning $\tau$-cover and a balanced partitioning $\rho$-cover of that cover, with $\tau\leq\delta^{\zeta_1/5}\rho$. Below each $\tau$ parent the normalized fine Frostman convex error is at most $\delta^{-\zeta_2}$. Inside each $\rho$ parent the $\tau$ population is at least $\delta^{\zeta_2}(\rho/\tau)^2$ and has Katz--Tao convex error at most $\delta^{-\zeta_2}$. The $\rho$-family has Frostman convex error $\lessapprox_\delta\delta^{-\eta}$.
\item[(C)] An essentially distinct family $\mathcal W$ of congruent $a\times b\times2$ prisms is a $\delta^{-e}$-balanced partitioning cover and factors the fine tubes above and below with respect to the Frostman convex axioms with error $O(\delta^{-e})$. Here either $a\leq\delta^\gamma b$ and $e=\xi$, or $a\leq\delta^{\zeta_2/100}b$ and $e=4\gamma$. In both cases $\delta\leq a\leq b\leq1$ and $\CKT(\mathcal W[N_b(W)])\lesssim\delta^{-e}$ for each factor $W$.
\end{enumerate}

Kept passage:

[b0260]
\noindent We will defer the proof of Proposition \ref{tubeTricotProp} to Section \ref{tubeTricotProp}.


### O-ref:tubeTricotProp@b0261

The kept passage below (block b0261 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:tubeTricotProp@b0288

The kept passage below (block b0288 of `frame:6`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:factoringConvexSetsProp@b0278

The kept passage below (block b0278 of `weakerPropEquivDE`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a0480a16afaa79da4 of `new:compatible-compact-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).


### O-ref:aLLbProp@b0279

The kept passage below (block b0279 of `weakerPropEquivDE`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0279]
If the prisms in $\mathcal{W}$ are flat, in the sense that they are comparable to $a\times b\times 1$ prisms with $a\leq\delta^{\zeta_5}b$, then we can apply Proposition \ref{aLLbProp}(A) with $\eps_3 = \zeta_5\omega'/2$ to conclude that
\begin{equation}\label{conclusionStep4Flat}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| & \gtrsim \delta^{\omega'+\eps_3}\Big(\frac{b}{a}\Big)^{\omega'} (m')^{-1}(\#\tubes')|T|\big((m')^{-3/2}(\ell') (\#\tubes)|T|^{1/2}\big)^{-\sigma}\\
&\gtrapprox \delta^{\omega'-\frac{\zeta_5\omega'}{2}+2\eta}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{split}
\end{equation}
In the second inequality, we used the fact that $\#\tubes'\geq \delta^{\eta}\#\tubes$; $\ell':=\FS(\tubes')\lessapprox \delta^{-\eta}$; $m':=\CKT(\tubes')\leq m$; and $\sigma\leq 2/3$. We conclude that \eqref{desiredOmegaOmegaPrimeVolumeBd} holds, provided $\alpha(\omega,t)\leq \frac{\zeta_5\omega}{4} \leq\frac{\zeta_5\omega'}{4}  $ and $\eta>0$ is chosen sufficiently small.


### O-ref:tubeTricotProp@b0289

The kept passage below (block b0289 of `frame:6.1`) refers to `tubeTricotProp`. That label was defined by text this entry removes and is now defined by the new block af2a75ac816a43f56 of `new:canonical-two-tolerance-trichotomy`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `tubeTricotProp`: printed under the first obligation for this label.)

Kept passage:

[b0289]
\subsection{Proof of Proposition \ref{tubeTricotProp}: A factoring trichotomy}$\phantom{1}$\\


### O-ref:factoringConvexSetsProp@b0527

The kept passage below (block b0527 of `WiderGrainsSmallCKT`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a0480a16afaa79da4 of `new:compatible-compact-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,


### O-ref:factoringConvexSetsProp@a910a7de5eb4730ff

The kept passage below (block a910a7de5eb4730ff of `new:assigned-convex-factoring`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a0480a16afaa79da4 of `new:compatible-compact-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[a910a7de5eb4730ff]
Apply Proposition \ref{factoringConvexSetsProp} at error $K$, obtaining $\mathcal U_1$ of size $N$ and constant $M=\CKT(\mathcal U_1)$. Let $v=|U|$. Take each factor's circumscribed John box. In each box coordinate shorten its interval of length $l$ to a subinterval of length $\min(l,2)$ containing the projections of all covered bodies. Their projections lie in the intersection of the original interval with $[-1,1]$, so this is possible; the new boxes lie in $B(0,6)$. They have common volume $w$, at most a constant times the old factor volume. Assign each member to one box coming from a factor containing it, and merge coincident boxes. The sum of original loads is at most $KN$ and each is at least $cK^{-1}Mw/v$. Hence there are at most $CK^2Nv/(Mw)$ boxes.


### O-ref:PropALLbPropGen@afc5d4338d0cdfdbc

The kept passage below (block afc5d4338d0cdfdbc of `new:retained-refined-split`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a845ea4e23bdd2c68 of `new:aspect-ratio-propositions`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[afc5d4338d0cdfdbc]
Write $t\times\theta\times2$ for the host dimensions, with $\rho\leq t\leq\theta\leq1$. Proposition \ref{PropALLbPropGen} at loss $\eps_2$ applies to the balanced covers. The fine convex, fine slab and local slab errors, and the retained population, cost $\delta^{O(\eps_1)}$ in its estimate. The gain $(\theta/t)^\omega$ yields (A) unless $t\geq\delta^{\eps_3}\theta$, since $\eps_2+O(\eps_1)<\omega\eps_3/2$. Keep the actual factors $Z$ as hosts, with their original assigned $\rho$ families, and dyadically equalize loads by incidence. The fixed-mesh selections kept a constant fraction by count in each kept parent, so the earlier fine density floor and the two balances give $\gtrapprox_\delta\delta^{O(\eps_1)}$ retention of the original fine incidence. The padded uniqueness and Lemma \ref{ellipsoidLem} exclude half-volume overlap of distinct hosts, taking the fixed padding sufficiently large.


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

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N1.3), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

`convexAtEveryScaleFromAssouadPaper` is defined in block b0255 of `frame:6` (Section 6), fixed:

[b0255]
\begin{defn}\label{convexAtEveryScaleFromAssouadPaper}
Let $K\geq 1,\delta>0$. We say a set $\tubes$ of $\delta$-tubes in $\RR^3$ satisfies the \emph{Frostman Convex Wolff Axioms at every scale with error $K$} if the tubes in $\tubes$ are essentially distinct, and for every $\rho_0\in [\delta,1]$, there exists $\rho\in [\rho_0, K\rho_0)$ and a set of $\rho$-tubes $\tubes_\rho$ that satisfies the following properties.
\begin{itemize}
	\item[(i)] $\tubes_\rho$ is a $K$-balanced partitioning cover of $\tubes$.
	\item[(ii)] For each $T_\rho\in\tubes_\rho$, $\tubes^{T_{\rho}}$ satisfies the Frostman Convex Wolff Axioms with error $K$.
\end{itemize}
\end{defn}

`cordobaLem` is defined in block a78ee87fdd71f324f of `new:cordoba-slab-overlap` (Lemma N1.7), statement:

[a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

`discussionOfDRemark` is defined in block b0148 of `frame:5` (Section 5), fixed:

[b0148]
\begin{rem}\label{discussionOfDRemark}
If $\mathcal{P}$ is non-empty, then by selecting $\rho=a$ we see that the quantity $D = D(\mathcal{P})$ from \eqref{defnOfD} is always $\gtrsim 1$. In general, $D$ can be as large as $(b/a)^{1/2}$: when $\rho=b$, it is possible for about $(b/a)^3$ essentially distinct $a\times b\times 1$ prisms to fit inside the $b$ tube $N_b(P)$. If this happens, then the RHS of \eqref{defnOfD} becomes $\frac{ab}{b^2}(b/a)^{3/2}=(b/a)^{1/2}$. However, there are several important situations where we can guarantee that $D$ has size roughly 1. We describe three of these below.
\end{rem}

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`frostmanSlabTransitiveUnderCovers` is defined in block b0123 of `frostmanSlabTransitiveUnderCovers` (Lemma 4.11), statement:

[b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}
