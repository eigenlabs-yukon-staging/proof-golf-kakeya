# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Shared angular and scale tests
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 5add7adfd2a80c050b51eeca30e464406cf3bbcce5e7971ef5331e2e0b76ad4f (depth 4), 3186 lines, 59 pages
- resulting state: 612124e92a788eddd036864a28c569bffd7a7c218743c68bd595184d504fbce2 (depth 5), 3132 lines, 58 pages
- cut: 54 lines (an entry must cut at least 54, one page)
- obligations: 6

## Operations

### Operation 1: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Threshold mass

Removed by this operation (4 blocks):

[REMOVED b0622]
\noindent{\bf Step 6.}
At this point, we have estimated the quantities $\mu_{\operatorname{fine}}$ and $\mu_{\operatorname{medium}}$. The former allows us to control the number of $\delta$ tubes that contribute to (a specific point in) a grain, while the latter allows us to control the number of grains that contribute to (a specific point in) a $\theta$ tube.

[REMOVED b0623]
It remains to place a dense shading on $\tubes_\theta$ and obtain a corresponding multiplicity estimate for the number of $\theta$ tubes that contribute to (a specific point in) $\RR^3$.  After dyadic pigeonholing, we can refine $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\theta\in\tubes_\theta$ and each $x\in\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)$, we have that $|B(x,\theta)\cap\bigcup_{T\in\tubes_1[T_\theta]}Y(T)|$ has roughly the same volume. Let $Y(T_\theta)=T_\theta\cap N_\theta\big(\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)\big);$ then $(\tubes_\theta,Y)_\theta$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense. After further pigeonholing we can find a number $\mu_{\operatorname{coarse}}$ so that
\[
\# (\tubes_\theta)_Y(x) \sim\mu_{\operatorname{coarse}}\quad\textrm{for each}\ x\in\bigcup_{T_\theta\in\tubes_\theta}Y(T_\theta).
\]

[REMOVED b0624]
By Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A), we have $\FS(\tubes_\theta)\lesssim\FS(\tubes)\lessapprox_\delta\delta^{-\eps_1}$, and $\CKT(\tubes_\theta)\lesssim \delta^{-\eps_3}\CKT(\mathcal{Z})\lessapprox_\delta \delta^{-\eps_3}$. Thus if $\eps_1$ is chosen sufficiently small compared to $\eps_2$, then we can apply $\cE(\sigma,\omega)$ to conclude that
\begin{equation*}
\begin{split}
\Big|\bigcup_{T_\theta\in\tubes_\theta}Y(T_\theta)\Big|& \gtrsim \theta^{\omega+\eps_2 +\eps_3}(\#\tubes_\theta)|T_\theta|\Big((\#\tubes_\theta)|T_\theta|^{1/2}\Big)^{-\sigma},
\end{split}
\end{equation*}
and hence
\begin{equation}\label{upperBdMuCoarse}
\mu_{\operatorname{coarse}}\lesssim \theta^{-\omega-\eps_2-\eps_3}\Big((\#\tubes_\theta)\theta\Big)^{\sigma}.
\end{equation}

[REMOVED b0625]
Combining \eqref{upperBdMuFine}, \eqref{upperBdMuMedium}, and \eqref{upperBdMuCoarse}, we conclude that for each $x\in\RR^3$ we have
\begin{equation}
\begin{split}
\#\{T\in\tubes_1\colon x\in Y_1(T)\} & \leq \mu_{\operatorname{fine}}\ \mu_{\operatorname{medium}}\ \mu_{\operatorname{coarse}}\\
& \lessapprox
\delta^{-4\eps_3+\sigma\zeta} \delta^{-\omega}\Big((\#\tubes)\delta\Big)^{\sigma}.
\end{split}
\end{equation}
We conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrapprox_\delta \delta^{\omega + 4\eps_3 - \sigma\zeta}(\#\tubes_1)|T|\Big((\#\tubes)|T|^{1/2}\Big)^{-\sigma}.
\]
Since $\#\tubes_1\gtrapprox_\delta \delta^{\eps_1}(\#\tubes)$, we have that Conclusion (A) holds, provided we select $\eps_3 < \sigma\zeta/10$ and $\alpha<\sigma\zeta/10$.
\end{proof}


### Operation 2: patch `bigVolumeOrKatzTaoAllScales` (Lemma 11.2)

Submitter's reason (a hint, never evidence): Propagate local convex tests

Removed by this operation (1 blocks):

[REMOVED b0701]
We claim that if $\eps_1$ is chosen sufficiently small (depending on $N$ and $\eps$), then the output $(\tubes',Y')_\delta$ of Lemma \ref{bigVolumeOrFineDivisions} satisfies the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eps}$. We verify this as follows. Since $(1-\omega/100)^N<\eps$, for each $\rho\in[\delta,1]$ the interval $[\rho,\delta^{-\eps}\rho]$ contains at least one $\rho_i$. We have already noted that $\tubes_{\rho_i}$ satisfies Item (i) from Definition \ref{KatzTaoConvexWolffAtEveryScaleDefn}. It remains to verify Item (ii). Applying Lemma \ref{KTWSubMultiplicativeTubes}, we have that for each index $i$,
\[
\CKT(\tubes_i)\lesssim \prod_{j=i+1}^J \delta^{-2\eps_1}\lesssim \delta^{-2^{N+1}\eps_1}.
\]
We will select $\eps_1$ sufficiently small so that $\CKT(\tubes_i)\leq \delta^{-\eps}$ for all sufficiently small $\delta>0$. If $\delta>0$ is not sufficiently small, then Conclusion (A) always holds, provided we select $\kappa>0$ sufficiently small.
\end{proof}


### Operation 3: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Charge by cap

Removed by this operation (1 blocks):

[REMOVED b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


### Operation 4: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): one ambient fine bound

Removed by this operation (3 blocks):

[REMOVED b0614]
If $\eps_1$ is chosen sufficiently small depending on $\eps_2$, then we can apply the estimate $\cE(\sigma,\omega)$ to conclude that for each $T_\rho\in\tubes_\rho$, we have
\[
\Big|\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)\Big| \gtrsim   \big(\frac{\delta}{\rho}\big)^{\omega+\eps_2}(\#\tubes_1[T_\rho])  |T| \Big((\#\tubes_1[T_\rho])\big(\frac{|T|}{|T_\rho|}\big)^{1/2}\Big)^{-\sigma},
\]
where the implicit constant depends on $\eps_2$, and hence by \eqref{manyTubesRho},
\begin{equation}\label{upperBdMuFine}
\mu_{\operatorname{fine}}
\lesssim   \Big(\frac{\delta}{\rho}\Big)^{-\omega-\eps_2}\Big(\frac{\#\tubes_1}{\#\tubes_\rho} \frac{\delta}{\rho}\Big)^{\sigma}
\lessapprox_\delta \delta^{-2\eps_3+\sigma\zeta}\Big(\frac{\delta}{\rho}\Big)^{-\omega}\Big(\frac{\#\tubes_1}{\#\tubes_\theta} \frac{\delta\rho}{\theta^2}\Big)^{\sigma}.
\end{equation}

[REMOVED b0615]
\medskip

[REMOVED b0616]
\noindent{\bf Step 5.}
In previous applications of induction on scale, the estimate \eqref{upperBdMuFine} would be paired with a multiplicity estimate on the tubes in $\tubes_\rho$. Our innovation, however, is to pair the estimate \eqref{upperBdMuFine} with a multiplicity estimate on $\mathcal{G}$.


### Operation 5: patch `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Test one radius

Removed by this operation (3 blocks):

[REMOVED b0363]
\begin{proof}
Let $\mathcal{V} = \bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$. By hypothesis, there is a number $M_1$ so that $M_1\leq \#\mathcal{V}_u\leq 2M_1$ for each set $\mathcal{V}_u$. Let $X=\sup_{u_0}\#\{ u\in\mathcal{U}\colon \angle(u,u_0)\leq\rho\}$, where the supremum is taken over all unit vectors $u_0\in S^{n-1}$. Since $\mathcal{U}$ is broad with error $K_1$ at scales $\geq \rho$, if we choose a unit vector $u_0$ achieving the above supremum, then
\[
X \leq \#\{u\in\mathcal{U}\colon \angle(u,u_0)\leq\rho\}\leq K_1 \rho^{\boldsymbol{\beta}}(\#\mathcal{U}),
\]
and thus $\#\mathcal{U}\geq K_1^{-1}\rho^{-\boldsymbol{\beta}}X$.

[REMOVED b0364]
First we consider the case where $r\in[\delta,\rho]$. For each unit vector $v_0$, there are at most $O(X)$ vectors $u\in\mathcal{U}$ for which $\{v\in\mathcal{V}_u\colon \angle(v,v_0)\leq r\}$ is non-empty. For each such $u$, we have
\begin{equation*}
\#\{v\in\mathcal{V}_u\colon \angle(v,v_0)\leq r\}
\lesssim K_2(r/\rho)^{\boldsymbol{\beta}}(2M_1)
\lesssim K_1K_2r^{\boldsymbol{\beta}}(\#\mathcal{U})X^{-1}M_1.
\end{equation*}
Thus the total contribution from all such $u$ is $\lesssim K_1K_2r^{\boldsymbol{\beta}}(\#\mathcal{V})$, as desired.

[REMOVED b0365]
Next we consider the case where $r\in[\rho,1]$. Then
\begin{equation*}
\#\{v\in\mathcal{V}\colon \angle(v,v_0)\leq r\}
\lesssim  2M_1(\#\{u\in\mathcal{U}\colon \angle(u,v_0)\leq 2r\})
\leq M_1 K_1 r^{\boldsymbol{\beta}}(\#\mathcal{U}) = K_1 r^{\boldsymbol{\beta}}(\#\mathcal{V}).\qedhere
\end{equation*}
\end{proof}


### Operation 6: add `new:common-angular-caps` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Use one cap selection for both covering results.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.1.

[NEW a63c03e934d977215]
\label{findingGoodBroadness}
Use the spherical or acute-axis angular metric. Fix $\gamma>0$. For $0<d\leq1$ and each dyadic radius $r\in[d,1]$, including the endpoints, fix a maximal $r/10$-separated angular net. Any finite direction set $\mathcal V$ has disjoint subsets in net caps that retain a constant fraction of $\mathcal V$. Every selected $r$-cap has $\gtrsim r^{\gamma}\#\mathcal V$ selected directions broad with error $O_\gamma(1)$ at radii $[d,r]$ relative to that cap. The centers of selected caps of equal radius $r$ are $900r$-separated.

[NEW a0348534d49bfbcee]
Among remaining directions maximize $r^{-\gamma}$ times a net cap's count. Keep that cap and delete directions within $1000r$, continuing until half the input is deleted. The deleted region is covered by $O(1)$ net caps of radius $r$, so the maximizing cap keeps a fixed fraction. Radius-one testing gives count $\gtrsim r^\gamma\#\mathcal V$ while half remain. Cover any test cap at $s\in[d,r]$ by $O(1)$ net caps at comparable radius to get relative broadness by maximality. Later caps of equal radius reach outside the deleted region, giving center separation at least $999r$.


### Operation 7: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Share the pointwise angular selection.

Removed by this operation (1 blocks):

[REMOVED afb6955f9527f163e]
At each point keep one tube per direction at bounded packing cost. For dyadic $r\in[\delta,1]$ and the endpoints, use radius-$r$ caps from an $r/10$-net. Maximize the remaining cap count weighted by $r^{-\boldsymbol\beta}$, keep that cap's directions, and remove all those within $1000r$. Iterate until half the directions are removed. Each removed region is covered by $O(1)$ net caps at scale $r$, so a fixed fraction survives. The radius-one test gives count $\gtrsim r^{\boldsymbol\beta}$ times the original count. Covering each smaller test cap by $O(1)$ net caps at a comparable radius gives broadness by maximality.


### Operation 8: patch `new:centered-broad-cover` (Corollary N2.2)

Submitter's reason (a hint, never evidence): Share the pointwise angular selection.

Removed by this operation (1 blocks):

[REMOVED a2896c30ce0dd1494]
At each point keep one tube per unoriented direction at bounded packing cost and let $m$ be its count. Greedily select a cap maximizing $r^{-\gamma}$ times its remaining count over dyadic $r\in[\delta,1]$ and $r/10$ nets of centers. Delete the remaining directions within $1000r$ and continue until half have been deleted. The deleted cap is covered by boundedly many radius-$r$ net caps. Thus the selected caps retain constant mass, each holding $\gtrsim r^\gamma m$ directions by the radius-one test. A test cap of radius $s\in[\delta,r]$ is covered by boundedly many net caps at scale comparable to $s$, giving the relative broad bound by maximality.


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

[b0599]
\begin{proof}
\noindent{\bf Step 1.}
Let $\eps_1,\eps_2,\eps_3$ be small numbers to be chosen below. We will select $\eps_1$ very small compared to $\eps_{2}$ and $\eps_2$ very small compared to $\eps_3$. These numbers depend on $\omega,\sigma,$ and $\zeta$. We will select $\eta$ and $\alpha$ very small compared to $\eps_1$.

[b0600]
Apply Proposition \ref{grainsDecomposition} (two scale grains decomposition) to $(\tubes,Y)$ with $\eps_1$ in place of $\zeta$, and let $\alpha_1 = \alpha_1(\omega,\sigma,\eps_1)$ be the output of that proposition. If Conclusion (A) of Proposition \ref{grainsDecomposition} holds, then \eqref{conclusionArefinedInductionOnScaleProp} is true (provided we select $\alpha\leq\alpha_1$), and we are done.

[b0601]
Next, suppose Conclusion (B) of Proposition \ref{grainsDecomposition} holds. Let $\rho, c$, $(\tubes_1,Y_1)_\delta,$ $\tubes_\rho,$ and $(\mathcal{G},Y)_{  a \times \rho c \times c}$ be the output from Proposition \ref{grainsDecomposition}, Conclusion (B).

[b0602]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tubes_\rho$. We obtain a $\approx_\rho 1$ refinement of $\tubes_\rho$, which in turn induces a $\approx_\rho 1$ refinement of $(\tubes_1,Y_1)_\delta$ (abusing notation, we will continue to refer to these objects as $\tubes_\rho$ and $(\tubes_1,Y_1)_\delta$) and a collection $\mathcal{Z}$ of congruent convex sets that factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff Axioms and from below with respect to the Frostman Convex Wolff Axioms, both with error $\lessapprox_\rho 1$. Furthermore,
	\begin{equation}\label{lotsOfUinWAppliedToTRho}
		\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1}\quad\textrm{for each}\ Z\in\mathcal{Z}.
	\end{equation}

[b0603]
If $\CKT(\tubes_\rho)\leq\delta^{-\zeta},$ then provided we select $\eps_1\leq\zeta/2$, we have that $(\tubes_1,Y_1)$ and $\tubes_\rho$ satisfy Conclusion (B) of Proposition \ref{refinedInductionOnScaleProp}, and we are done. Indeed; by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) we have $\FS(\tubes_\rho)\lesssim\FS(\tubes_1)\lessapprox_\delta \delta^{-\eta_1-\eps_1}\leq\delta^{-\zeta}$, while by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(B) we have $\CKT(\tubes_1^{T_\rho})\lesssim \CKT(\tubes)\leq\delta^{-\eta}$ for each $T_\rho\in\tubes_\rho$.

[b0604]
\medskip

[b0605]
\noindent{\bf Step 2.}
We now consider the case where $\CKT(\tubes_\rho) > \delta^{-\zeta}$, and hence
\begin{equation}\label{lotsOfRhoTubesInsideEachZ}
\#\tubes_\rho[Z]\gtrsim \delta^{-\zeta}\frac{|Z|}{|T_\rho|}\quad\textrm{for each}\ Z\in\mathcal{Z}.
\end{equation}

[a1b9d6650ed66124b]
The factors $\mathcal Z$ form a partitioning cover of $\tubes_\rho$ by Proposition \ref{factoringConvexSetsProp}(ii).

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

[b0612]
\medskip

[b0613]
\noindent{\bf Step 4.}
By dyadic pigeonholing we can find a number $\mu_{\operatorname{fine}}$ and a $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have
\[
\#\big((\tubes_1[T_\rho])_{Y_1}(x)\big) \sim \mu_{\operatorname{fine}}.
\]
We can choose these refinements so it continues to be the case that $(\tubes_1^{T_\rho}, Y_1^{T_\rho})_{\delta/\rho}$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense and $\FS(\tubes_1^{T_\rho})\lessapprox_\delta\delta^{-\eps_1}$ for each $T_\rho\in\tubes_\rho$ (recall that we still have $\CKT(\tubes_1^{T_\rho})\leq\delta^{-\eta}$).

[NEW ad437b23cf62d75de]
Apply Lemma \ref{ambientRelativeVolume} with $\eps_1\ll\eta(\eps_2)$ and $\cF$ from Proposition \ref{EiffF} and loss $\eps_2$ in the normalized fine family, where $D\lesssim1$ by packing. Divide the fine incidence mass by the union bound, using axiom losses $\delta^{-O(\eps_1)}$ and balance $\lessapprox_\delta\#\tubes_1/\#\tubes_\rho$ for the local count. Substitution of \eqref{manyTubesRho} gives

[NEW aa78555a08499fd4a]
\begin{equation}\label{upperBdMuFine}
\mu_{\operatorname{fine}}\lessapprox_\delta\delta^{-2\eps_3+\sigma\zeta}(\delta/\rho)^{-\omega}\left(\frac{\#\tubes_1}{\#\tubes_\theta}\frac{\delta\rho}{\theta^2}\right)^\sigma.
\end{equation}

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

[NEW afbf983095c136b74]
Write $N=\#\tubes$, $J=\#\tubes_\theta$, $u=|T|$ and $M=\mu_{\operatorname{fine}}\mu_{\operatorname{medium}}$. Keep the full coarse family, allowing empty shadings. The fine incidences have multiplicity $O(M)$ within a parent and total mass $\gtrapprox_\delta\delta^{O(\eps_1)}Nu$. In each parent use $O(\theta^{-1})$ grid cells of diameter $\theta$, keeping those of incidence mass at least $s=c_0\delta^{C\eps_1}Nu\theta/J$. Large $C$ and small $c_0$ ensure half the mass survives. Endpoint comparison bounds cover degree by $O(\CKT(\tubes_\theta))$. Balance gives cell capacity $\lessapprox_\delta\delta^{-O(\eps_3)}\theta uN/J$, using $O(\theta u)$ per tube. Thus $\gtrapprox_\delta\delta^{O(\eps_1+\eps_3)}J/\theta$ cells survive.

[NEW ada153a42a722e813]
Shade each parent within distance $O(\theta)$ of its surviving cells. Each occupied cell supplies volume $\gtrsim\theta^3$ there with bounded overlap. Every coarse shaded point sees fine mass $\gtrsim s/M$ in an $O(\theta)$ ball. Fubini therefore bounds the fine union below by the coarse union times $s/(\theta^3 M)$.

[NEW aa156e1c0c66de5e0]
After fixed contraction, convex tests count the associated $Z$ of volume $\gtrsim\delta^{\eps_3}\theta^2$ in fixed dilates, giving $\CKT\lessapprox_\delta\delta^{-\eps_3}$. Positive slab tests have inverse width $O(|S|)$ and count fine tubes by the two balances and the cover degree, giving $\FS\lessapprox_\delta\delta^{-O(\eps_1+\eps_3)}$. By packing $D\lesssim1$. Choose $L\ll\sigma\zeta$ and then $\eps_3\ll\eta(L)$ for Lemma \ref{ambientRelativeVolume}. That lemma at loss $L$, with $\cF$ from Proposition \ref{EiffF} gives coarse volume $\gtrapprox_\delta\delta^{L+O(\eps_1+\eps_3)}\theta^\omega J\theta^2(J\theta)^{-\sigma}$. Multiplying the Fubini factor and substituting \eqref{upperBdMuFine} and \eqref{upperBdMuMedium} gives the exponent $\omega-\sigma\zeta+L+O(\eps_1+\eps_3)$. Take the losses small compared to $\sigma\zeta$ to obtain (A).


### `bigVolumeOrKatzTaoAllScales` (Lemma 11.2) after this entry, in full

[b0698]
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

[b0699]
\begin{proof}
Let $\eps_1>0$ be a small quantity to be chosen below. Select $N$ sufficiently large so that $(1-\omega/100)^N<\eps$. Apply Lemma \ref{bigVolumeOrFineDivisions} to $(\tubes,Y)_\delta$ with this choice of $N$, with $\eps_1$ in place of $\eps$, and with $\omega,\sigma$ as above. If Conclusion (A) of Lemma \ref{bigVolumeOrFineDivisions} holds, then Conclusion (A) of Lemma \ref{bigVolumeOrKatzTaoAllScales} holds and we are done.

[b0700]
Suppose instead that Conclusion (B) of Lemma \ref{bigVolumeOrFineDivisions} holds. After a harmless refinement we can suppose that each set $\tubes_{\rho_i}$ is a balanced partitioning cover of $\tubes_{\rho_{i+1}}$, and hence $\tubes_{\rho_i}$ is a $2^J\leq\delta^{-\eps}$ balanced partitioning cover of $\tubes'$.

[NEW a60ad8785f2274446]
The first above-factor bound in the sole root gives $\CKT(\tubes_{\rho_1})\leq\delta^{-\eps_1}$ when $J\geq2$. The later below-factor bounds and Lemma \ref{KTWSubMultiplicativeTubes} give $\lesssim_J\delta^{-J\eps_1}$ at each level. For $J=1$ use the input bound with $\eta<\eps$. Take $2^N\eps_1<\eps/2$. The strict mesh exponent and balanced covers then give (B) at small $\delta$. At bounded-below $\delta$ an average shading gives (A) with smaller $\kappa$.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a8ea9b9b3f3897873]
At each point keep one tube per direction by packing, and apply Lemma \ref{findingGoodBroadness} at $d=\delta$ and $\gamma=\boldsymbol\beta$ to its direction set.

[a9be9093d7f889bf8]
Fix tie orders and pigeonhole the radius $\rho$ and dyadic count by incidence mass. Trim every selected cap to a common count $\nu$, preserving broadness. Color the $\rho$-net by conflicts within $300\rho$ and keep the largest color by incidence mass. Its $\mathcal B$ has disjoint $100\rho$ neighborhoods. Retain these incidences as $Y_2$. At each point the $O(\rho^{-\boldsymbol\beta})$ active caps each contribute $O(1)$ parents by phase packing.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[NEW a4e5b1d08f62307a1]
Angular separation gives $O(1)$ caps per parent-point group. Tube packing gives $O(1)$ such groups per active cap, proving (i). If the cover preserves mass fraction $f$, discard groups of multiplicity below $cf\nu$. These lose $O(cf)$ times the pre-cover mass, so half the covered mass survives for small absolute $c$. In each remaining group the cap bounds give relative broadness with error $O(f^{-1})\approx_\delta1$, also after normalization. Delete empty tubes, then dyadically balance whole parent populations by mass. The tripled parents have the same groups.


### `broadnessAcrossScales` (Lemma 7.13) after this entry, in full

[b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}

[NEW a1da5fdef9d644866]
For a radius-$r$ test put $h=\max(r,\rho)$. Eligible centers lie in the concentric $2h$ cap, covered by boundedly many $h$-caps, so their fraction is $O(K_1h^{\boldsymbol\beta})$. Each contributes fraction at most $K_2(r/h)^{\boldsymbol\beta}$ by relative broadness or the full count. Comparable populations allow multiplication, giving fraction $O(K_1K_2r^{\boldsymbol\beta})$.


### `new:centered-broad-cover` (Corollary N2.2) after this entry, in full

[aeb6b6e5c1f02727c]
\label{centeredBroadCover}
Let $\gamma>0$ and $(\tubes,Y)_\delta$ be a shaded tube family with each axial midpoint the closest point on its axis to the origin. There is a subpower refinement with a balanced partitioning cover by genuine unit-length $\rho$ tubes, $\rho\in[\delta,1]$. At each point at most $\lessapprox_\delta\rho^{-\gamma}$ parent shaded unions are active. The refinement is broad with exponent $\gamma$ and error $O_\gamma(1)$ relative to the cover.

[NEW af166324e1b739d79]
At each point keep one tube per unoriented direction by packing and apply Lemma \ref{findingGoodBroadness} at $d=\delta$, keeping all radii.

[a7beb421dd7bb740c]
Pigeonhole by incidence mass to one $r$ and count level, trimming surviving caps to common count $\nu$. Color the angular net at distance $300r$ and keep one color by mass. There are $O(r^{-\gamma})$ active caps per point. Bin the surviving tube directions and transverse midpoint projections at mesh $r/100$. In each cell's frame a midpoint has axial coordinate $O(r/100)$ since it is perpendicular to its direction and has norm at most one. Corresponding endpoints in one cell are within $r/2$. Hence the genuine unit parent of radius $2r$ about a representative segment contains the cell. When $2r>1$ use one radius-one parent covering the unit ball.

[aa4c65183abf9f359]
In the small-$r$ case join parent phase neighbors at angular and transverse distances $O(r)$. The degree is bounded, and the conflicts include both half-volume overlap and sharing a child. Keep a color by mass for a partitioning cover with $\rho=2r$.

[adeb058faccd1236d]
Each active parent at a point sees only one angular cap by separation. A parent seeing a cap has direction within $O(r)$ of its center and transverse distance $O(r)$ from the point, so there are $O(1)$ per cap. Discard parent point sets with count below $c\nu$ for a small absolute $c$. Their mass is at most $O(c)$ times the angular mass before the spatial color, which kept a constant fraction. Each active parent then inherits broadness with bounded error. For $\rho<1$, in parent slope coordinates normalization divides slopes by $\rho$, so normalized test radii correspond to physical radii up to a factor comparable to $\rho$. For the radius-one parent the angular normalization is the identity. Dyadically select whole parents by their retained populations to balance the cover without changing local shadings.


## Obligations

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolumeOrKatzTaoAllScales

Is the proof of `bigVolumeOrKatzTaoAllScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:broadnessAcrossScales

Is the proof of `broadnessAcrossScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:common-angular-caps

Is the proof of the new unit `new:common-angular-caps` (operation above) a complete and correct proof of its statement?

### O-patch:new:centered-broad-cover

Is the proof of `new:centered-broad-cover` printed above under "after this entry, in full" a complete and correct proof of its statement?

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

`ambientRelativeVolume` is defined in block aad498ee41b977417 of `new:ambient-relative-volume` (Lemma N2.1), statement:

[aad498ee41b977417]
\label{ambientRelativeVolume}
Assume $\cF(\sigma,\omega)$ with $0<\sigma\leq2/3$. For each $L,c>0$ there exists $\eta>0$ such that for $0<\delta\leq1$ and $c\delta\leq a\leq b\leq1$, every $\delta^\eta$ dense $(\mathcal P,Y)_{a\times b\times1}$ satisfies the bound in Definition \ref{defnF} with $\delta^L$ in place of $a^\eps$.

## Statements the kept paragraphs of the patched proofs cite

`grainsDecomposition`, block b0332 of `grainsDecomposition` (Proposition 7.5):

[b0332]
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

`WiderGrainsSmallCKT`, block b0502 of `WiderGrainsSmallCKT` (Lemma 8.3):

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

`bigVolumeOrFineDivisions`, block b0683 of `bigVolumeOrFineDivisions` (Lemma 11.1):

[b0683]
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
