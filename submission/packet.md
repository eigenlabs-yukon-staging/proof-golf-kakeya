# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Volume bounds
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state dfc1b564da387a62f9a22da7cd3f7acfa1dc7b591e0a6d7623efaa08b8dc518e (depth 3), 2736 lines, 51 pages
- resulting state: d92175da8b2b9726864f10ccb5534e0a27e31bbd29a71222fee1f83447b18887 (depth 4), 2483 lines, 46 pages
- cut: 253 lines (an entry must cut at least 54, one page)
- obligations: 12

## Operations

### Operation 1: patch `new:frostman-zero` (Theorem N3.1)

Submitter's reason (a hint, never evidence): Use the stated centered-model lemma after enforcing the individual shade floor.

Removed by this operation (1 blocks):

[REMOVED a1c67d8b869f19008]
Fix $s>0$ with $A(s)$. For fixed power gains use counterexample sequences with density $\delta^{o(1)}$ and required errors $\delta^{-o(1)}$, taking the input tolerance and lower-bound constant to zero. Bounded scales follow by packing and an average shade. In each original or round chart keep a $1/1000$ cap and separated phase color by incidence, contract into $B(0,1/1000)$ and extend centered units. Containment transfers convex tests and shades. In half-incidence subshadings keep labels above half their mean density, preserving a subpower count and the test slack.


### Operation 2: add `new:small-kt-slab-inflation` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Count the original plates.

New lemma, label `inflateTubesToSlabsLem`, printed as Lemma N4.1.

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

[NEW acffb432fe6e8437d]
Choose a maximal essentially distinct subfamily of the original plates. An unchosen plate overlaps a chosen representative in at least half its volume up to constants. Apply Lemma \ref{ellipsoidLem} to the three John coordinate strips of the representative. Each contains a constant fraction of the other plate, so that plate and its assigned tube lie in a fixed John dilation. Keep the representatives themselves and choose a dyadic load $h$ by count, giving $k$ plates with $kh\gtrapprox_\delta N$. Their original shades have density $\gtrsim\delta^\eta$. If a convex test $K$ contains a plate, its fixed John dilation contains all those assigned tubes: the widths of the plate in any axis of the test box are bounded by the corresponding widths of $K$. Hence the relative convex error is $O(m/(kh\delta^2))$.

[NEW a8b69527629576f0d]
After fixed contraction the plate family has relative convex error $F_S\lesssim m/(kh\delta^2)$ and density $\gtrsim\delta^\eta$. Theorem \ref{frostmanZero} and Proposition \ref{EiffF} give $\cF(\sigma_0,\sigma_0)$ for any $0<\sigma_0\le2/3$. Its bracket in Definition \ref{defnOfD} is at most $\delta^{-C}$ for an absolute $C$: the absolute convex test is at least one, positive slab tests contain a whole plate, $D\le\sqrt k$, and rounding centers and orientations gives polynomial population for essentially distinct plates. Take $(C+1)\sigma_0<\eps/4$ and apply the estimate at loss $\eps/4$, choosing the density tolerance accordingly. Since $b\ge\delta$ and the leading ratio is $F_S^{-1}$, it gives $|U|\gtrapprox_\delta\delta^{\eps/2}N\delta^2/m$.

[NEW a49209a68e8450d5f]
Place one plate in a strip of width $O(\delta)$. By Lemma \ref{ellipsoidLem}, tubes with overlap fraction at least $t$ lie in the concentric strip of width $O(\delta/t)$. The slab count and integration in $t$ bound the shaded intersection with the plate by $\lessapprox_\delta\ell N\delta^3$. Hence $\delta^\eta\delta b\lessapprox_\delta\ell N\delta^3$, giving $m^{-1}\ell N\sqrt{|T|}\gtrapprox_\delta\delta^{2\eta}(b/\delta)^{1/2}$ because $m\le\delta^{-\eta}$. Take $\eta$ sufficiently small relative to $\eps$ and use $b^\omega\le1$.


### Operation 3: patch `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Use the stated bounds.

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


### Operation 4: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### Operation 5: remove `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 22 proof blocks (159 lines).

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}


### Operation 6: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Use the stated bounds.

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


### Operation 7: patch `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the stated bounds.

Removed by this operation (1 blocks):

[REMOVED b0237]
\noindent {\bf Step 5.}
It remains to analyze the RHS of \eqref{volumeBdTrappedInPrisms}. Our analysis will differ for Parts (A) and (B) of Proposition \ref{aLLbProp}. We begin with Part (A). We have $\tilde m \lesssim \delta^{-\eta}$, and since $\mathcal{W}_1$ is a $\approx_\delta\delta^{-O(\eta)}$ balanced cover of $\tubes_1$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (i.e.~Frostman Wolff constants are inherited upwards) we have $ \delta^{\eta} \tilde \ell \lessapprox_\delta \FS(\tubes)=\ell$. Since  $\mathcal{W}$ is a $\delta^{-\eta}$-balanced, $\delta^{-\eta}$-almost partitioning cover of $\tubes$,
$\#\tubes[W] \geq  \delta^{\eta}\CKT(\tubes)\frac{|W|}{|T|}$  for each $W\in \mathcal{W}$,  and $\mathcal{W}_1$ is a refinement of $\mathcal{W}$, we have
$(\#\mathcal{W}_1)|W|\gtrapprox_\delta \delta^{\eta}m^{-1}(\# \tubes)|T|$. The RHS of \eqref{volumeBdTrappedInPrisms} becomes
\[
\delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\Big( m^{-3/2} \ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma},
\]
as claimed.


### Operation 8: add `new:zero-rate-weak-tube` (Lemma N4.2)

Submitter's reason (a hint, never evidence): Use the zero-rate theorem.

New lemma, label `weakerPropEquivDE`, printed as Lemma N4.2.

[NEW ada5d72b00c3e8385]
\label{weakerPropEquivDE}
For every $0<\sigma\le2/3$, $\TcE(\sigma,0)$ holds.

[NEW a5ed526c1fd47ea41]
For requested loss $\eps>0$ apply the $\cE(\sigma,0)$ estimate of Theorem \ref{frostmanZero} at loss $\eps/2$. Its additional slab factor is $\ell^{-\sigma}\ge\delta^{\sigma\eta}$ under the entering small slab test. Take $\eta$ below the density tolerance and require $\sigma\eta\le\eps/2$. This yields the claimed bound.


### Operation 9: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Use the stated bounds.

Removed by this operation (2 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.

[REMOVED b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


### Operation 10: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): No remaining use.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### `new:frostman-zero` (Theorem N3.1) after this entry, in full

[ae115b813ca40c55e]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$.

[NEW ad3fa7fb003cb6d16]
Fix $s>0$ with $A(s)$ as defined in Lemma \ref{frostmanPrismEstimates}. Failure of a fixed power gain gives counterexample sequences of density $\delta^{o(1)}$ and required errors $\delta^{-o(1)}$, by taking the tolerance and lower-bound constant to zero. Bounded scales follow by packing and an average shade. In each original or round chart discard labels below half the mean shade density before applying Lemma \ref{centeredTubeModels}. Its constant label fraction retains the individual density floor and its test comparisons allow the transported models. After a half-incidence refinement repeat the density cutoff. This retains a subpower count and preserves both test margins.

[a940b26c4b95cc3fd]
Use the mesh of Lemma \ref{balancedPhaseMesh} and Lemma \ref{roundDensityProduct} on the round gaps. In any chart with normalized shortest side $\ge\delta^L$, one average shade incurs a loss $\delta^{2L}$ times its density, since $b^s/F\lesssim1$. Otherwise take the entering losses below $L$ times the relative tolerances. Take $L$ small compared with each gain.

[a95020efef60bc39d]
Given $\xi>0$, we claim gains $\delta^{s-h}$ under the small convex Frostman test if $D=N\delta^2\ge\delta^{-\xi}$, and $\delta^{s-h}D$ under the small convex Katz--Tao test if $D\le\delta^\xi$, at sufficiently small density and test losses. The common admissible upper interval contains $(2,\infty)$, since $\delta^2\le D\lesssim\delta^{-2}$ by packing. Suppose their infimum $\xi_0$ is positive. Write $\zeta_1,\zeta_2,\zeta_3$ for the trichotomy tolerances. Choose $\zeta_1$ below the all-scale tolerance of Theorem \ref{WZThm52} at loss $s/2$, and choose the upper-test stopping margins for the all-scale sticky bound at that loss. Both middle gaps have logarithmic length $\ge c>0$. Choose admissible $\xi_0<\xi'<\xi''<(1+c/4)\xi_0$ and its common gain $h\le s/4$. Choose $\ell\ll c\xi_0$, then the second trichotomy and stopping losses below the threshold margins, $\ell h$ and $\ell$ times its input tolerance. Take $\zeta_3$ small compared with the flat aspect gain and its prism tolerances, and the entering loss much smaller still.

[a85c265feead94cf7]
For high $D$, drop labels of density below $\delta^\eta/2$ and apply Proposition \ref{tubeTricotProp} to the actual centered fine family. Every retained label keeps its original transported shade floor. In (A), Theorem \ref{WZThm52} at loss $s/2$ gives the gain. In (C), take a maximal essentially distinct set of boxes and assign each remaining box to a representative it overlaps by half. Each assigned box lies in a fixed John dilate of its representative, by the three coordinate strip tests of Lemma \ref{ellipsoidLem}. Distinct representative boxes have polynomial population by phase and orientation packing. Discard classes with individual weight below a sufficiently small power of $\delta$, and keep one dyadic weight class by original assigned box count, where a weight is the fraction of original boxes assigned to a representative. A convex test on representatives counts their assigned boxes in a fixed John enlargement, so the selected boxes retain the outer relative bound up to subpower loss. In each chosen box use every contained fine label. The balanced loads and individual floor give relative incidence density at least $\delta^\eta/2$. Apply Lemma \ref{inducedFrostmanShade} to these groups, which permits repetitions across boxes. Balance makes a retained subpower incidence share retain a subpower fraction of the boxes. The mapped unit axis and transverse disk and the determinant give inner dimensions comparable to $\delta/b,\delta/a,1$. The two prism estimates of Lemma \ref{frostmanPrismEstimates} therefore use middle sides $\delta/a$ and $b$. Their product is $\delta b/a$, and both scale errors cost arbitrarily small powers when $\zeta_3$ and then the entering density loss are small compared with the aspect gain $s\zeta_2/100$. In the low-$D$ case use Lemma \ref{balancedConvexGaps}. Its every-scale alternative gives the gain by Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[aba64e3072098cb6e]
In the remaining three-gap case write $r_i,k_i$ for the radius ratios and branching counts, $D_i=k_i r_i^2$ and $t_i=\log(r_i)/\log(\delta)$. Nesting gives $\sum_i t_i=1$, and retention gives $|\log_{1/\delta}(\prod_iD_i/D)|=O(J_0u+\eta)+o(1)$. Put $\iota=1$ in the high case and $\iota=-1$ in the low case. If some endpoint has $t_i\ge\ell$ and $D_i^\iota\ge r_i^{-\xi''}$, apply the gain at $\xi'$ there, preserving the strict slack in half-incidence refinements. Use the arbitrary-error estimate on the other gaps with the local Frostman errors in the high case (the middle error is at most $O(\delta^{-2\zeta_2})$ by dividing its upper test by its normalized population), or small upper errors $M_i$ and $1/F_i\sim D_i/M_i$ in the low case. Use the marked-cell product with $L\ll\ell h$, gaining $\delta^{-\ell h}$ before the small test and near-unit losses. Otherwise both end contributions to $\log_{1/\delta}(D_i^\iota)$ sum to at most $(1-t_2)\xi''+4\ell+o(1)$ by phase packing and the singleton volume bound in the near-unit cases. For small losses and $\xi$ close to $\xi_0$, the middle contribution is at least $t_2\xi_0/4$. This contradicts the intermediate upper test in the high trichotomy branch (B), where $D_2\lesssim\delta^{-\zeta_2}$. In the low case it gives $D_2\le r_2^{\xi_0/4}$.

[a3c411cf7169bb7e1]
Write $r=r_2$. The stopping rule gives the robust high upper test on the interior mesh. Choose a mesh scale $\rho$ within a factor $\delta^{-O(1/M)}$ of $r^{1-2e'}$, where $e'\ll \xi_0$ is the interior margin. Factor the $\rho$ family by Proposition \ref{assignedConvexFactoring}, keeping full assigned groups. Its upper box test is subpower. Every representative has a descendant and the retained representatives have $\CKT\gtrsim1$. Their assigned loads give $a^2\lesssim\sum_V|V|\lessapprox_r D_2(\rho/r)^2$ for the short sides $a\le b$ of the length-one factors. Hence $a\lesssim r^{\xi_0/10}$ for small $e'$ and mesh error. If $b\geq r^{2e'}$, this gives a fixed eccentricity power. Otherwise choose the next larger mesh scale $b'$ bigger than a fixed multiple of $b$. It remains in the admissible interior since $b\gtrsim\rho$ and the mesh is sufficiently fine. Keep the whole assigned $\tau$ subtrees, meeting the $\delta^u$ leaf floor by balance and subpower retention. Each $b'$ parent contains its attached rectangular factors after a fixed dilation: all fine axes in a factor have endpoint phases within $O(b)$, while distinct $b'$ parents have separated phases. Charge one factor per nonempty parent, with $O(1)$ charges per factor. The upper convex test on these factors bounds the $b'$ parent Katz--Tao constant by $\lessapprox_r b'^2/(ab)$. The robust high test at $b^\prime$ is at least $\delta^{-\eta_{j+1}/4}$, hence $b/a\ge\delta^{-\eta_{j+1}/8}$ by taking the mesh error sufficiently small. Use the eccentric volume product at this middle gap. The $\rho$ families in each factor have small convex Frostman error. Select an original union density class $B$ on physical $a$-cubes by retained incidence. Drop groups of negligible retained density and balance loads by incidence. In each $\rho$ tube the selected fine shades induce a dense shade on $\rho$ axial cells, by the fine incidence capacity per cell. Its points lie near the retained fine witnesses at distance $O(\rho)\leq O(a)$. Apply Lemma \ref{inducedFrostmanShade} to these $\rho$ shades. The dense factor shades are within $O(a)$ of the $\rho$ shades and thus of the fine witnesses. If there are $J$ factors, their convex Frostman error is at most $\lessapprox_r(Jab)^{-1}$. The normalized fine family in each factor has arbitrary convex Frostman error at most $\lessapprox_r M_{\rm fine}ab/(N_{\rm fine}r^2/J)$ by its absolute upper test and balanced loads. The product of the two errors is at most a subpower multiple of $M_{\rm fine}/(N_{\rm fine}r^2)$. Apply the two prism estimates of Lemma \ref{frostmanPrismEstimates} and integrate over the induced coarse union. Each $V$ meets $O(|V|/a^3)$ cubes, so the selected local fine union is at most $O(B|V|)$. Its prism lower bound therefore bounds $B$ below. Every induced coarse point has original fine density $\gtrsim B$ in an $O(a)$ ball; Fubini yields the product. The product of middle scales is $rb/a$, which gives the required power gain at this gap. Choose each $\eta_j$ below the next gain and the relative prism input tolerances. Multiplication gives the low-population gain, so both gains hold at the same $\xi<\xi_0$, a contradiction.

[ac0e6c3337936adcb]
In particular, given $\xi>0$, $A(s)$ itself improves by a positive power over $\delta^s/F$ whenever the convex Frostman error $F$ or the convex Katz--Tao error $M$ is at least $\delta^{-\xi}$. If $M$ is large, apply the augmentation of Lemma \ref{frostmanPrismEstimates}. Its total tube volume is $\gtrsim\lambda M/L$ and its Frostman error at most $O(L^2/\lambda)$. The entering density loss can be taken arbitrarily small, so this is in the high-population regime at a slightly smaller exponent. If $F$ is large and $M$ is below a sufficiently small inverse power, then $D\asymp M/F$ is in a low-population class and its upper test lies within the tolerance of the low-population gain. Choose the dividing power of $M$ small enough for the latter, and use the high-population result at half that power in the former. Rebalance a half-incidence subshading by dyadic branching loads. At $R=\delta^\nu$ keep a separated grid color by fine incidence. For each occupied cell $B$ and fine tube carrying shade there, associate a radius-$O(\delta)$ tubelet of length comparable to $R$, about the fine axis centered near the cell center. It contains the part of the original shade in the cell; one may extend the short axis beyond an original endpoint. Group the tubelets in relative phase cells at mesh $\delta/R$ in $B$ coordinates. A centered padded representative of common radius $C\delta$ and common length $CR$ contains the assigned short pieces. Keep common dyadic group size and mean shade density by original incidence. Discard mean densities below a smaller power than the entering density first, since a fine tube meets $O(1/R)$ cells. Select the largest shade in each group. The representative density is at least its group mean, and group masses are comparable, so retaining a subpower count of representatives retains a subpower share of original incidence. The representative family can be taken essentially distinct by a constant phase color. Retained original incidences are assigned to the same parent as their representative. Apply Proposition \ref{assignedConvexFactoring} inside each dilated cell to these tubelet models, retaining whole assigned groups. The factor boxes have physical sides $a,b,R$, with $\delta\lesssim a\leq b\lesssim R$. Select a common dyadic size of the boxes by assigned incidence; in the cells that remain, select a common size of the representative population and a common dyadic assigned load. The relative Frostman tests on each factor and its outer convex upper test are subpower by factoring. Lemmas \ref{inducedFrostmanShade} and \ref{frostmanPrismEstimates} applied in the factor charts give the local bound for the shaded union $U$
\[
|U\cap B|\gtrapprox_\delta \left(\frac{\delta b}{Ra}\right)^s \sum_{V\text{ in the cell}}|V|.
\]
Indeed the middle scales in the outer and inner estimates are $b/R$ and $\delta/a$. The inner relative error is subpower, and the inverse outer relative error is bounded below by the normalized total volume of factors by their upper convex test. The induced shades are obtained from the representative tubelets in the cell, so the local fine volume is in the original shaded union there. Sum the cell estimates. The factors $\mathcal V$ retain a subpower share of the original tube--cell incidence. Each tube has only $O(R\delta^2)$ shade in a cell; hence there are at least a subpower multiple of $N/R$ pairs.

[a35246ce862d3120f]
Suppose the original tube family is balanced and has small global convex Frostman error $F_0$, and has tube population-volume at least $\delta^{-\xi}$ at every intermediate scale in $[\delta^{1-\nu/2},\delta^{\nu/2}]$ in its uniform centered phase covers. Put $q=b/R$. Work at the nearest suitably larger mesh scales to $a$ and $q$; all constants and volume errors below can be absorbed by taking the logarithmic mesh sufficiently fine. Use the balanced ancestry of the profile input. Axes in $V$ meet a common $O(b)$ ball and have angular spread $O(q)$, so their global endpoint phases differ by $O(b+q)=O(q)$. Packing gives $O(1)$ $q$ parents per box. In each $q$ group shade the actual $a$ parents by their radius-$a$ sections of axial length comparable to $R$ near the assigned boxes. An original short piece inside $V$ has a comparable core on the common tubelet axis, and the $a$ parent differs by $O(a)$ there by true endpoint comparisons. Thus each such section lies in a fixed enlargement of $V$, with the fixed or mesh-width enlargement of its short side allowed. On any one $a$ parent the sections from separated $R$ cells have bounded overlap. Dividing the fine pair count by the balanced fine load gives $\gtrapprox_\delta N_a/R$ distinct $a$-parent--cell pairs. Keep $q$ parents with subpower local density by incidence. Let $D_a=N_a a^2$ and $D_q=N_q q^2$ be the balanced population-volumes, $F_P$ the relative Frostman error of the $a$ parents in a $q$ parent $P$, and $M_P$ their normalized absolute upper error. Balanced upward inheritance gives the same global Frostman bound for the $a$ family. Dividing this global count by the common $a$-population per $q$ parent gives $F_P\lessapprox_\delta F_0D_q$. Also $M_P\gtrsim D_a/D_q$ by the ambient test in the normalized chart. The ratio $a/q\leq R$ is at most $\delta^{\nu/2}$ after fine mesh rounding. If either error is at least $\delta^{-\xi/4}$, use the large convex error gain on the relative $a/q$ tubes. It gives relative volume at least $\gtrapprox_\delta\delta^{-h}(a/q)^s/(F_0D_q)$ with $h$ the relative gain times $\nu/2$. If neither error is large and $D_q\geq\delta^{-\xi/2}$, use the arbitrary-error estimate directly, with denominator $F_P\leq\delta^{-\xi/4}$. After multiplying by $|P|\sim q^2$ and summing in $P$, this gains a power over $(a/q)^s$. When $D_a\geq\delta^{-\xi}$ but $D_q<\delta^{-\xi/2}$, the lower bound on $M_P$ precludes the small-error case. These estimates remain valid with slack for the subpower or sufficiently fine mesh losses. The assigned boxes, enlarged by the mesh-width factors, contain the coarse shades just counted, and a box is charged in only boundedly many $q$ parents. Therefore if either $a$ or $q$ is in the intermediate range, $\sum_V|V|\gtrapprox_\delta\delta^{-h}(a/q)^s$ for some $h>0$. If neither is in the range, then $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$, because always $a\lesssim R$ and $q\gtrsim\delta/R$. All original fine labels incident to a given box are contained in a test of dimensions $O(a/R),O(b/R),O(1)$ by prolonging their short axes. Its volume is $O(|V|/R^3)$. The global Frostman test bounds this box's label count by $O(F_0N|V|/R^3)$. The lower $N/R$ net incidence then yields $\sum_V|V|\gtrapprox_\delta R^2/F_0$. In the first case multiply the lower factor volume bound by $(\delta q/a)^s$ to gain over $\delta^s$. In the other case the resulting volume is at least $\gtrapprox_\delta\delta^{\nu(s+2)}/F_0$. Choose $\nu<s/(10(1+s))$; this again gains over $\delta^s$. Thus the high profile of actual intermediate populations forces a power gain for the normalized problem. Run the Frostman case of Lemma \ref{balancedConvexGaps} with initial density and global error sufficiently small. The short-gap alternative is Theorem \ref{WZThm52}. In a long normalized gap of fine radius $d=\tau/\theta$, the actual middle family has a small global Frostman error. On every intermediate scale $u$ in its core range, at least one surviving $u$ parent has relative error at least a fixed positive power. Writing $F$ for the middle global error and $N_u$ for the parent count, balance and the global test bound every relative error by $\lessapprox_\delta F N_u u^2$. Hence $N_u u^2\gtrapprox_\delta\delta^{-\eta_{j+1}/8}\ge d^{-\eta_{j+1}/8}$ if $\eta_j\ll\eta_{j+1}$. Take $e^\prime<\nu/2$. The profile gain applies inside that gap. Pass dense parent shades up through the remaining two gaps by the marked-cell estimate. Their arbitrary-error bounds multiply the scale powers to $\delta^s$ and cost only small relative error powers. Choose $\eta_j$ backwards: apply the profile calculation at exponent $\eta_{j+1}/8$, writing its gain as $d^{-h_j}\ge\delta^{-e h_j}$. Take $\eta_j$ small compared to $e h_j/J_0$ and to $e$ times the input tolerance in that calculation. Take $1/M\ll\min_j(\eta_{j+1},e h_j)$, so the gain survives multiplication. This proves $A(s-g)$ for some $g>0$, choosing $g<s/2$. The set of admissible rates is nonempty by one average shade and closed at its infimum by spending half the arbitrary loss above it. Its infimum is therefore zero. The arbitrary-error and uniform shape bounds of Lemma \ref{frostmanPrismEstimates} now give $\cE(\sigma,0)$, hence $\cD(\sigma,0)$ by Definition \ref{defnCDE}.


### `equivDE` (Proposition 1.6) after this entry, in full

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

[NEW a230348834e659566]
Theorem \ref{frostmanZero} gives both zero-rate assertions. For $\eps>0$ and $\sigma>0$, whenever the input meets the density and slab tests of Lemma \ref{weakerPropEquivDE} at rate and loss $\eps/2$, that lemma yields the $\cE$ estimate at loss $\eps$ since $\ell\gtrsim1$. Otherwise use the zero-rate theorem. Both assertions hold at all larger rates.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a24800a803f6ba37d]
Theorem \ref{frostmanZero} gives $\cD(1/2,0)$.


### `aLLbProp` (Proposition 5.1) after this entry, in full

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

[b0220]
With Proposition \ref{EiffF} in hand, we are now ready to prove Proposition \ref{aLLbProp}. Fix $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true (and thus by Proposition \ref{EiffF}, $\cF(\sigma,\omega)$ is true). Let $\kappa,\eta>0$ be small quantities to be specified below. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense, let $\delta\leq a\leq b\leq 1$, and let $\mathcal{W}$ be a set of congruent copies of an $a\times b\times 2$ prism $W_0$, as described in the statement of Proposition \ref{aLLbProp}.

[b0221]
\medskip

[b0222]
\noindent {\bf Step 1.}
 After dyadic pigeonholing, we can find a refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ with $\sum_{T\in\tubes_1}|Y_1(T)|\gtrapprox_\delta\sum_{T\in\tubes}|Y(T)|$, and a subset $\mathcal{W}_1\subset\mathcal{W}$ so that for each $W\in\mathcal{W}_1$ and each $x \in \bigcup_{T\in\tubes_1[W]}Y_1(T)$, we have
	\begin{equation}\label{densityRho}
		\Big| B(x, a) \cap \bigcup_{T\in\tubes}Y(T)\Big| \sim \lambda |B(x,a)|,\quad \textrm{with}\quad \lambda \geq |W|^{-1}\Big|\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big|,
	\end{equation}
where the ``density'' $\lambda=\lambda(W)$ is the same (up to a factor of 2) for all $W\in\mathcal{W}$. In words, \eqref{densityRho} says that if we blur the shading $\bigcup_{\tubes_1[W]}Y_1(T)$ at scale $a$ (for example by convolving with the characteristic function of $B(0,a)$), then each point in the shading has density $\sim \lambda$.

[b0223]
After further pigeonholing, we can ensure that each set $(\tubes_1[W], Y_1)_{\delta},\ W\in\mathcal{W}_1$ is $\approx_\delta \delta^{O(\eta)}$ dense; $\mathcal{W}_1$ is a $\approx_\delta \delta^{-O(\eta)}$ balanced cover of $\tubes_1$; and each set $\tubes_1^W$ obeys the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. Abusing notation, we will continue to refer to the output of this pigeonholing by $(\tubes_1,Y_1)_\delta$ and $\mathcal{W}_1$.

[b0224]
\medskip

[b0225]
\noindent {\bf Step 2.} Fix $W\in\mathcal{W}_1$. Then $(\tubes_1^W, Y_1^W)_{\delta/b\times \delta/a\times 1}$ is a collection of convex sets, each comparable to a $\delta/b\times \delta/a\times 1$ prism, with a $\delta^{O(\eta)}$-dense shading. We first consider the case where $b\geq\delta^{1-\eps/100}$, so $\delta/b \leq \delta^{\eps/100}$. In this case, the shading on $(\tubes_1^W, Y_1^W)_{\delta/b\times \delta/a\times 1}$ is $(\delta/b)^{O(\eta)/\eps}$ dense. If $\eta$ is selected sufficiently small, then we can apply the estimate $\cF(\sigma,\omega)$ with $\eps/2$ in place of $\eps$ (recall that $\cF(\sigma,\omega)$ is true in light of Proposition \ref{EiffF}) to conclude that
\begin{equation}\label{firstEstimateRescaledTubes}
\Big| \bigcup_{T^W \in \tubes_1^W}Y_1^W(T^W)\Big| \geq \kappa_\eps \big(\frac{\delta}{b}\big)^{\eps/2} \big(\frac{\delta}{a}\big)^\omega m_W^{-1}(\#\tubes^W)|T^W|
\Big(m_W^{-3/2}\ell_W(\#\tubes^W)|T^W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $m_W = \CKT(\tubes^W)$ and $\ell_W = \FS(\tubes^W)\leq \CFC(\tubes^W)\lessapprox_\delta\delta^{-O(\eta)}$. Recall as well that $|T^W| \sim |T|/|W|$. Note that the estimate $\cF(\sigma,\omega)$ involves the additional term ``$D$'' defined in \eqref{defnOfD}, but as discussed in Remark \ref{discussionOfDRemark}, Situation 3, we have $D\lesssim 1$.

[b0226]
Since $\CFC(\tubes^W)\lessapprox_\delta \delta^{-O(\eta)}$, we have that $m_W\lessapprox_\delta \delta^{-O(\eta)}|T^W|(\#\tubes^W)$, and thus \eqref{firstEstimateRescaledTubes} allows us to estimate the density $\lambda$ (recall that $\lambda$ was defined in \eqref{densityRho}):
\begin{equation}\label{secondEstimateRescaledTubes}
\lambda \geq \Big| \bigcup_{T^W \in \tubes^W}Y^W(T^W)\Big| \gtrapprox_\delta \kappa_\eps \big( \frac{ \delta}{b}\big)^{\eps/2} \delta^{O(\eta)} \big(\frac{\delta}{a}\big)^\omega
\Big((\#\tubes^W)^{1/2}|T^W|\Big)^{\sigma}.
\end{equation}
Note that Inequality \eqref{secondEstimateRescaledTubes} is currently only valid when $b\geq\delta^{1-\eps/100}$. Next we consider the case where $b<\delta^{1-\eps/100}$, so each $T^W\in\tubes_1^W$ has dimensions comparable to $d_1 \times d_2 \times 1$ for some $1\geq d_2\geq d_1 \geq\delta^{\eps/100}$. This is true because \[
\lambda \geq
|Y^W(T^W)| \geq \delta^{O(\eta)} |T^W|\geq \delta^{\eps/50 + O(\eta)}\geq \delta^{\eps/10}.
\]

[b0227]
\medskip

[b0228]
\noindent {\bf Step 3.} For each $W\in\mathcal{W}_1$, define the shading
\[
\tilde Y_1(W) = W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big).
\]
By \eqref{densityRho}, we have
\begin{equation}\label{twoScaleEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \lambda \Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|.
\end{equation}

[b0229]
Our next task is to show that $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $\delta^{O(\eta)}$ dense. The argument is shown in Figure \ref{thinTubesFatTubesBoxFig}. Fix $W\in\mathcal{W}$. Since $(\tubes_1^W,Y_1^W)$ is $\gtrapprox \delta^{O(\eta)}$ dense, we can select a refinement so that each $T\in\tubes_1[W]$ satisfies $|Y_1(T)|\gtrapprox\delta^{O(\eta)}|T|$. After pigeonholing, we can select a set $\tubes_a$ of essentially distinct $a$-tubes that form a $\approx_\delta 1$ balanced cover of $\tubes_1[W]$. Since $(\tubes_1^W,Y_1^W)$ satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$, we have that $\tubes_a$  satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. The shading $Y_a(T_a)=T_a\cap N_a\big(\bigcup_{T\in\tubes[W]}Y_1(T)\big)$ is $\approx_\delta \delta^{O(\eta)}$ dense. Applying Lemma \ref{cordobaLem} to $(\tubes_a^W, Y_a^W)_{a/b\times 1\times 1}$ and then undoing the scaling $\phi_W$, we conclude that
\[
\Big| W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big)\Big| \geq \Big|\bigcup_{T_a\in\tubes_a}Y_a(T_a)\Big|\gtrapprox_\delta\delta^{O(\eta)}|W|.
\]

[b0231]
\medskip

[b0232]
\noindent {\bf Step 4.}
It remains to estimate the RHS of \eqref{twoScaleEstimate}.
 We first consider the case where $a\leq\delta^{\eps/100}$.
In this case, $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $a^{O(\eta/\eps)}$ dense. If $\eta$ is selected sufficiently small depending on $\eps$, then we can apply the estimate $\cF(\sigma,\omega)$ to conclude that
\begin{equation}\label{firstEstimatePrismsW}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|  \geq \kappa_\eps a^{\eps/2} b^\omega \tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma},
\end{equation}
where $\tilde m = \CKT(\mathcal{W}_1)$ and $\tilde\ell = \FS(\mathcal{W}_1).$  Note that the estimate $\cF(\sigma,\omega)$ involves the additional term ``$D$'' defined in \eqref{defnOfD}. However, we claim that both both Parts (A) and (B) of Proposition \ref{aLLbProp}, we have
\begin{equation}\label{DNotTooBigClaim}
D\lesssim\delta^{-\eta}.
\end{equation}

[b0233]
We verify this claim as follows. In Part (A) of Proposition \ref{aLLbProp}, we have the hypothesis that $\CKT(\mathcal{W})\leq\delta^{-\eta}$. As discussed in Remark \ref{discussionOfDRemark}, Situation 1, this ensures that $D\lesssim \delta^{-\eta}$. In Part (B) of Proposition \ref{aLLbProp}, we have the hypothesis that
\[
\CKT(\mathcal{W}[N_b(W)])\leq\delta^{-\eta}\quad\textrm{for all}\ W\in\mathcal{W}.
\]
As discussed in Remark \ref{discussionOfDRemark}, Situation 2, this ensures that $D\lesssim \delta^{-\eta}$. This establishes \eqref{DNotTooBigClaim}.

[b0234]
In summary, we have established \eqref{firstEstimatePrismsW} when $a\leq\delta^{\eps/100}$. If instead $a>\delta^{\eps/100}$, then \eqref{firstEstimatePrismsW} follows from the estimate
\begin{equation}\label{eq: large a}
\Big|\bigcup_{W\in\mathcal{W}_1}\tilde Y_1(W)\Big|\gtrsim \delta^{\eps/20} \gtrsim \delta^{\eps/20}  \tilde m^{-1}(\#\mathcal{W}_1)|W|.
\end{equation}

[b0235]
Combining \eqref{secondEstimateRescaledTubes}, \eqref{twoScaleEstimate}, and \eqref{firstEstimatePrismsW} (when $a \leq \delta^{\eps/100}$) or \eqref{eq: large a} (when $a\geq \delta^{\eps/100}$), we conclude that
\begin{equation}\label{volumeBdTrappedInPrisms}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|
&\gtrapprox_\delta \delta^{\omega+\eps+O(\eta)- \eps^2/200}\Big(\frac{b}{a}\Big)^{\omega }\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)|W|^{1/2}\Big)^{-\sigma}\Big(\Big(\frac{\#\tubes}{\#\mathcal{W}_1}\Big)^{1/2}\frac{|T|}{|W|}\Big)^{\sigma}\\
& = \delta^{\omega+\eps-\eps^2/300}\Big(\frac{b}{a}\Big)^{\omega}\tilde m^{-1}(\#\mathcal{W}_1)|W|\Big(\tilde m^{-3/2}\tilde\ell(\#\mathcal{W}_1)^{3/2}|W|^{3/2}(\#\tubes)^{-1/2}|T|^{-1}\Big)^{-\sigma}.
\end{split}
\end{equation}

[b0236]
\medskip

[NEW a649256e5ee7302eb]
For (A) apply $\cE(\sigma,0)$ of Theorem \ref{frostmanZero} to the entering shades at loss $\eps$, since $(\delta b/a)^\omega\le1$.

[b0238]
Next we consider part (B). We have $\tilde m \lessapprox_\delta \delta^{-\eta}|W|(\#\mathcal{W}) \lessapprox_{\delta} \delta^{-\eta}|W|(\#\mathcal{W}_1)$, and $\tilde\ell\lessapprox_\delta \delta^{-\eta}$. Thus the RHS of \eqref{volumeBdTrappedInPrisms} becomes
\[
\delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega}\Big((\#\tubes)^{1/2}|T|\Big)^{\sigma}.
\]
This concludes the proof of Proposition \ref{aLLbProp}.


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW a4bda1b1d91229ca8]
Apply Theorem \ref{frostmanZero} at $\sigma=0$ for both stated assertions.


## Obligations

### O-patch:new:frostman-zero

Is the proof of `new:frostman-zero` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:small-kt-slab-inflation

Is the proof of the new unit `new:small-kt-slab-inflation` (operation above) a complete and correct proof of its statement?

### O-patch:equivDE

Is the proof of `equivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:aLLbProp

Is the proof of `aLLbProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:zero-rate-weak-tube

Is the proof of the new unit `new:zero-rate-weak-tube` (operation above) a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:betterBoundPlanks@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `betterBoundPlanks`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `betterBoundPlanks`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `inflateTubesToSlabsLem`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `inflateTubesToSlabsLem`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0251

The kept passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.


### O-ref:weakerPropEquivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `weakerPropEquivDE`. That label was defined by text this entry removes and is now defined by the new block ada5d72b00c3e8385 of `new:zero-rate-weak-tube`. Does the passage still hold, read with the new text in place of the old?

Old text of `weakerPropEquivDE`:

[REMOVED b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

New text of `weakerPropEquivDE`:

[NEW ada5d72b00c3e8385]
\label{weakerPropEquivDE}
For every $0<\sigma\le2/3$, $\TcE(\sigma,0)$ holds.

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:inflateTubesToSlabsLem@b0372

The kept passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`centeredTubeModels` is defined in block a2ef5f51072016310 of `new:centered-phase-mesh` (Lemma N1.3), statement:

[a2ef5f51072016310]
\label{centeredTubeModels}
\label{balancedPhaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors and the Frostman slab error increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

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

`ellipsoidLem` is defined in block a58138387cf7ff99c of `new:positive-slices` (Lemma N1.7), statement:

[a58138387cf7ff99c]
\label{ellipsoidLem}
Let $U\subset\RR^n$ be convex with $0<|U|<\infty$, let $H$ be a hyperplane, and let $s>0$. If $|U\cap N_s(H)|=t|U|$ for $t>0$, then $U\subset N_{C_ns/t}(H)$.

`frostmanPrismEstimates` is defined in block aff381d7b56517708 of `new:frostman-prism-estimates` (Lemma N2.5), statement:

[aff381d7b56517708]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense family of bodies with John dimensions $a,b,1$ has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

`frostmanZero` is defined in block ae115b813ca40c55e of `new:frostman-zero` (Theorem N3.1), statement:

[ae115b813ca40c55e]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$.

## Statements the kept paragraphs of the patched proofs cite

`WZThm52`, block b0257 of `WZThm52` (Theorem 6.2):

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`katzTaoEveryScaleStickyKakeyaThm`, block b0629 of `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2):

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

`tubeTricotProp`, block b0259 of `tubeTricotProp` (Proposition 6.3):

[b0259]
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

`factoringConvexSetsProp`, block b0076 of `factoringConvexSetsProp` (Proposition 4.6):

[b0076]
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
