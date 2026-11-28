# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Partitioned slabs and shared caps
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state ade2b839c7bb02c11ac26207fa6ba3ad86771b714b148792f797ec063936bb3f (depth 4), 3225 lines, 60 pages
- resulting state: cb66f30223c7fa366bec7cc799a6ea5073ddd4bf1c47c429e43de17a032195bc (depth 5), 3170 lines, 59 pages
- cut: 55 lines (an entry must cut at least 54, one page)
- obligations: 17

## Operations

### Operation 1: remove `slabWolffFactoring` (Proposition 4.8)

Submitter's reason (a hint, never evidence): Expose literal nesting of the slab partitions.

Removed: the statement below and its 5 proof blocks (50 lines).

[REMOVED b0102]
\begin{prop}\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $\delta^{-\eps}$.

	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.

	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log \#\mathcal{U})^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{prop}


### Operation 2: add `new:nested-slab-factors` (Proposition N5.1)

Submitter's reason (a hint, never evidence): Count incidences.

New proposition, label `slabWolffFactoring`, printed as Proposition N5.1.

[NEW afd721322f087ca57]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

[NEW a6b25def1f61d9159]
Start at the unit ball. In each node $W$ apply Lemma \ref{findingSlabsLem} in its John coordinates at density $2^{-j}\delta^\eta$ at depth $j$, with inradius floor $c\delta$. Use children $W\cap\phi_W^{-1}S$ for its partitioning slabs of widths $s$. First differing splits give literal partition and disjoint shading. Stop a child when $s\ge c_1\delta^{\eps/2}$. Otherwise $|W\cap\phi_W^{-1}S|\lesssim s|W|\le\delta^{\eps/2}|W|$ for small $c_1$. Every node contains an input body, so depth is $O(1+1/\eps)$. The lemma's retention and successive density halves give the required mass for small $\eta$ and $\delta$.

[NEW a6aad7f553a7509a4]
A terminal child in its parent's John coordinates lies in the rectangular truncation of $S$ of long sides two. The affine map from child John coordinates into the normalized truncation has bounded norm, so width-$r$ strip tests there come from strips of width $O(r)$. A positive slab test in child coordinates contains a body of diameter $\gtrsim d_0$ and thus a segment whose midpoint is a fixed distance inside the ball. Its capped strip width is comparable to its volume. The relative slab test of Lemma \ref{findingSlabsLem} gives $\FS\lesssim_{d_0}1/s\le\delta^{-\eps}$ for small $\delta$.

[NEW a525f1348f0ed0739]
At bounded-below $\delta$ there are only boundedly many bodies: compactness in Hausdorff distance at uniform inradius implies nearby bodies overlap more than half. Use one body of largest shade as its own factor. Its John image contains the central radius-$1/3$ ball, and every slab containing that ball in the unit ball has volume greater than one. Bounded inverse John maps give $d_0\gtrsim1$ for tubes and preserve essential distinctness.


### Operation 3: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Use the anchor formulation.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### Operation 4: add `new:anchor-slab-inflation` (Lemma N5.2)

Submitter's reason (a hint, never evidence): Use the assigned population only once in the convex and slab tests.

New lemma, label `inflateTubesToSlabsLem`, printed as Lemma N5.2.

[NEW a3134a20269cd99ef]
\label{inflateTubesToSlabsLem}
Assume $\cE(\sigma,\omega)$ for $0<\sigma\le2/3$ and $\omega>0$. Given $\eps>0$ and fixed $B\ge1$, take $\eta>0$ small. Let $(\tubes,Y)_\delta$ have $n$ tubes of volume $u$, union $U$, $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$. Suppose $\delta\le b\le B$ and at least $\delta^\eta n$ tubes each lie in a prism of dimensions comparable to $\delta,b,1$ with $U$-density at least $\delta^\eta$. Then, for $w=\delta b$,
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{\sigma-1}\ell^{-\sigma}(nu)^{1-\sigma}w^{\sigma/2}.
\end{equation}

[NEW a44a1264f22746c7d]
Take a maximal essentially distinct subfamily of the supplied prisms. Each intersecting discarded prism with overlap exceeding half the larger volume lies in a fixed dilate of its representative, by comparing the three coordinate strips. Assign each supplied tube to one containing dilated representative. The dilated families have bounded conflict degree: half-volume overlap of dilates puts their originals in a bounded ball in representative coordinates with volumes bounded below. Essential distinctness and a fixed fine grid for vertices give bounded packing there. Keep a color and a dyadic class of assigned counts by mass; write $J$ for the retained prism count and $k$ for each comparable assigned count. Then $Jk\gtrapprox_\delta\delta^\eta n$.

[NEW a2cbb34b9e3b8719d]
Shade the dilated prisms by $U$ and contract the whole arrangement into the central half-ball by a fixed factor. Convex and positive slab tests count disjoint assignments, giving $M=\CKT\lesssim mw/(ku)$ and $L=\FS\lessapprox_\delta\delta^{-\eta}\ell$. Indeed a slab containing one contracted prism has volume comparable to its width capped at one, also bounding the inverse test volume up to a constant. The definition gives $D\lesssim\sqrt M$ by the convex count and $|N_r(P)|\ge|P|$. Use $\cF$ from Proposition \ref{EiffF} with loss $\eps/2$. Its union bound is $\gtrapprox_\delta\delta^{\eps/2+O(\eta)}b^\omega \ell^{-\sigma}J^{1-\sigma}w^{1-\sigma/2}M^{\sigma-1}$. Substitute the upper bound for $M$ and the retained count, then undo the contraction. Bounded-below $\delta$ follows from one supplied shading and packing.

[NEW a36bcad702ec0c2cd]
For Corollary \ref{corOfInflateTubesToSlabsLem}, for $\rho\le1$ average coaxial $\delta\times C\rho\times C$ prisms about each fine axis. Every point of its dense containing tube lies in them for an angular fraction $\gtrsim\delta/\rho$, giving an anchor of the required density. For $\rho>1$, one containing tube gives volume $\gtrsim\delta^\eta\rho^2$, so $\rho\lesssim\delta^{-\eta/2}$. The corollary's right-hand side is $O(\delta^{\eps+\sigma/2}\rho^{\omega+\sigma/2})$ using $nu\lesssim m$ and $\ell\gtrsim1$, sufficient for small $\eta$.


### Operation 5: add `new:common-angular-caps` (Lemma N5.3)

Submitter's reason (a hint, never evidence): Use one cap selection for both covering results.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.3.

[NEW a63c03e934d977215]
\label{findingGoodBroadness}
Use the spherical or acute-axis angular metric. Fix $\gamma>0$. For $0<d\leq1$ and each dyadic radius $r\in[d,1]$, including the endpoints, fix a maximal $r/10$-separated angular net. Any finite direction set $\mathcal V$ has disjoint subsets in net caps that retain a constant fraction of $\mathcal V$. Every selected $r$-cap has $\gtrsim r^{\gamma}\#\mathcal V$ selected directions broad with error $O_\gamma(1)$ at radii $[d,r]$ relative to that cap. The centers of selected caps of equal radius $r$ are $900r$-separated.

[NEW a0348534d49bfbcee]
Among remaining directions maximize $r^{-\gamma}$ times a net cap's count. Keep that cap and delete directions within $1000r$, continuing until half the input is deleted. The deleted region is covered by $O(1)$ net caps of radius $r$, so the maximizing cap keeps a fixed fraction. Radius-one testing gives count $\gtrsim r^\gamma\#\mathcal V$ while half remain. Cover any test cap at $s\in[d,r]$ by $O(1)$ net caps at comparable radius to get relative broadness by maximality. Later caps of equal radius reach outside the deleted region, giving center separation at least $999r$.


### Operation 6: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

Removed by this operation (6 blocks):

[REMOVED b0378]
By Items (ii) and (iv), for each $T_\rho\in\tubes_\rho$ we have
\begin{equation}\label{crudeEstimateFSTubes2TRho}
\FS(\tubes_2^{T_\rho})\leq \Big(\sup_{W\in\mathcal{W}[T_\rho]}\FS(\tubes_2^W)\Big)\Big(\frac{|T_\rho|}{|W|}\Big)^{100} \leq \delta^{-\eps/2}\Big(\frac{|T_\rho|}{|W|}\Big)^{100}.
\end{equation}
The last term in the above inequality is an (intentionally) crude estimate for the number of essentially distinct $s\times t\times 1$ prisms that can fit inside a $\rho$-tube.

[REMOVED b0379]
If $\Big(\frac{|T_\rho|}{|W|}\Big)^{100}\leq \delta^{-\eps/2}$, then Conclusion (B) holds with $(\tubes',Y')_{\delta} = (\tubes_2,Y_2)$ and $\tubes_\rho = \tubes_{\rho,2}$ and we are done.

[REMOVED b0380]
\medskip

[REMOVED b0381]
\noindent{\bf Step 2.}
We shall suppose henceforth that
\begin{equation}\label{WSignificantlySmallerTRho}
|W|\leq \delta^{\eps/200}|T_\rho|.
\end{equation}
Our goal is to prove the \eqref{conclusionBigVolumeInFactorFrostmanSlab} holds for an appropriate choice of $\alpha$.

[REMOVED a2430e32e400c7600]
By Item (iii) the retained tubes through each shaded point of a fixed $T_\rho$ belong to one prism of dimensions $s\times t\times1$. Their axes lie in a cap of radius $O(t/\rho)$ after normalizing $T_\rho$, since $t\gtrsim\delta$. The input broadness bounds the retained multiplicity by $O(\delta^{-\eta}(t/\rho)^{\boldsymbol\beta})$ times the original, also when $t\sim\rho$. Integrate and apply (i) to get $t/\rho\gtrapprox_\delta\delta^{(\eps_1+\eta)/\boldsymbol\beta}$. Hence \eqref{WSignificantlySmallerTRho} gives

[REMOVED af47d230826dabf44]
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta\delta^{\eps/200}(\rho/t)^2\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}\le\delta^{\eps/400},
\end{equation}
since $\eta\le\eps_1/2$ and $\eps_1=\eps\boldsymbol\beta/1600$. At bounded-below $\delta$ one shading gives (A) for smaller $\kappa$ by the unit-ball count.


### Operation 7: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Choose the anchor tolerance before the slab loss.

Removed by this operation (1 blocks):

[REMOVED b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.


### Operation 8: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Share the pointwise angular selection.

Removed by this operation (1 blocks):

[REMOVED afb6955f9527f163e]
At each point keep one tube per direction at bounded packing cost. For dyadic $r\in[\delta,1]$ and the endpoints, use radius-$r$ caps from an $r/10$-net. Maximize the remaining cap count weighted by $r^{-\boldsymbol\beta}$, keep that cap's directions, and remove all those within $1000r$. Iterate until half the directions are removed. Each removed region is covered by $O(1)$ net caps at scale $r$, so a fixed fraction survives. The radius-one test gives count $\gtrsim r^{\boldsymbol\beta}$ times the original count. Covering each smaller test cap by $O(1)$ net caps at a comparable radius gives broadness by maximality.


### Operation 9: patch `new:centered-broad-cover` (Corollary N2.2)

Submitter's reason (a hint, never evidence): Share the pointwise angular selection.

Removed by this operation (1 blocks):

[REMOVED a2896c30ce0dd1494]
At each point keep one tube per unoriented direction at bounded packing cost and let $m$ be its count. Greedily select a cap maximizing $r^{-\gamma}$ times its remaining count over dyadic $r\in[\delta,1]$ and $r/10$ nets of centers. Delete the remaining directions within $1000r$ and continue until half have been deleted. The deleted cap is covered by boundedly many radius-$r$ net caps. Thus the selected caps retain constant mass, each holding $\gtrsim r^\gamma m$ directions by the radius-one test. A test cap of radius $s\in[\delta,r]$ is covered by boundedly many net caps at scale comparable to $s$, giving the relative broad bound by maximality.


### `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14) after this entry, in full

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

[b0373]
\begin{proof}[Proof of Lemma \ref{bigVolOrFactorFrostmanSlabLem}]
$\phantom{1}$\\
\noindent{\bf Step 1.}
We may suppose that $\rho\leq\delta^{\eps/10}$, or else Conclusion (B) follows by selecting a single $\rho$-tube that contains at least $\rho^4(\#\tubes)$ tubes from $\tubes$. We may also suppose that $\rho \geq \delta^{\eps/10}$, or else Conclusion (B) holds trivially by taking $\tubes'=\tubes$ and $\tubes_\rho'=\tubes_\rho$.

[b0374]
By pigeonholing and replacing $\tubes_\rho$ by a subset $\tubes_{\rho,1}$, we can find a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ so that $\tubes_{\rho,1}$ is a balanced cover of $\tubes_1$, and furthermore each set $(\tubes_1^{T_\rho},Y^\rho)_{\delta/\rho}$ is $\gtrapprox_\delta\delta^{\eta}\gtrapprox_\rho\rho^{10\eta/\eps}$ dense.

[NEW a02d83e07195df7f1]
Take $\eta_A$ from Lemma \ref{inflateTubesToSlabsLem} at loss $\eps\boldsymbol\omega/4000$, then choose $\eps_1\le\eps\boldsymbol\beta/1600$ with $\eps_1\ll\eta_A$. Apply Proposition \ref{slabWolffFactoring} at tolerance $\eps_1$ in each normalized $T_\rho$, factoring a refinement by $\mathcal W_{T_\rho}$ with mass fraction $\gtrapprox_\delta(\delta/\rho)^{\eps_1}$ and slab error $(\delta/\rho)^{-\eps_1}\le\delta^{-\eps_1}$. Take $\eta\ll\eps_1$. The Step 3 mass bound supplies at least $\gtrapprox_\delta\delta^{2\eps_1+\eta}\#\tubes$ tubes of $Y_4$ density $\gtrapprox_\delta\delta^{2\eps_1+\eta}$. Their anchor densities below are $\gtrapprox_\delta\delta^{6\eps_1+\eta}$, fitting $\eta_A$.

[b0376]
After further pigeonholing (which induces a further $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)$ and replaces $\tubes_{\rho,1}$ by a subset $\tubes_{\rho,2}$), we may suppose that the convex sets in $\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$ all have common dimensions (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$; call these dimensions $s\times t\times 1$. We may also suppose that the value of $\FS(\tubes_2^{T_\rho})$ is the same (up to a factor of 2) for all $T_\rho\in\tubes_{\rho,2}$, and that the mass $\sum_{T\in\tubes[T_\rho]}|Y_2(T)| $ is the same (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$.

[b0377]
Let $\mathcal{W} = \bigcup_{T_\rho\in\tubes_\rho}\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$. To summarize, the situation is as follows:
\begin{itemize}
\item[(i)] We have $\sum_{T\in\tubes_2[T_\rho]}|Y_2(T)|\gtrapprox_\delta \delta^{\eps_1}\sum_{T\in\tubes[T_\rho]}|Y(T)|$ for each $T_\rho\in\tubes_{\rho,2}$.
\item[(ii)] We have a collection $\mathcal{W}$ of convex sets of dimensions $s\times t\times 1$, with $\tubes_2 \prec \mathcal{W} \prec \tubes_\rho$.
\item[(iii)] For each $T_\rho\in\tubes_{\rho,2}$, the sets $\bigcup_{\tubes_2[W]}Y_2(T),\ W\in\mathcal{W}[T_\rho]$ are disjoint.
\item[(iv)] For each $W\in\mathcal{W}$, we have $\FS(\tubes_2^W)\leq\delta^{-\eps_1}.$
\end{itemize}

[NEW a2452a8f040ba845f]
For a retained parent $R=T_\rho$, a slab test $S$ in its normalization with positive tube count contains a segment of length $\gtrsim1$. The midpoint of the segment is a fixed distance inside the unit ball, so the strip width, capped at one, is $O(|S|)$. For each assigned factor $W\subset R$, the map $\phi_R\phi_W^{-1}$ has bounded norm and determinant comparable to $|W|/|R|$. The inverse thus expands the test strip width to at most $O(|R||S|/|W|)$. By Proposition \ref{slabWolffFactoring} the factor cover partitions the fine tubes in $R$. Sum (iv) with the local populations as weights to get $\FS(\tubes_2^R)\lesssim\delta^{-\eps_1}|R|/|W|$.

[NEW a8843c3475b3e6548]
If $|W|\geq\delta^{\eps/2}|R|$, balance the retained parents by dyadic pigeonholing of their populations. By (i) and density the new family has at least $\gtrapprox_\delta\delta^{\eps_1+\eta}\#\tubes$ members, so its balanced cover inherits the slab bound by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A). This gives (B).

[NEW a9c4d26f872c9e1e4]
Otherwise $st\lesssim\delta^{\eps/2}\rho^2$. By (iii), at every point of the refined shading in $R$ its tubes lie in one factor, hence in one direction cap of radius $O(t)$. The original broadness bound in the normalization of $R$ bounds their number by $O(\delta^{-\eta}(t/\rho)^{\boldsymbol{\beta}})$ times the original count at that point. A fixed directional multiplicity is harmless, since essentially distinct parallel tubes through one point have bounded count. Integration and (i) give $(t/\rho)^{\boldsymbol{\beta}}\gtrapprox_\delta \delta^{\eps_1+\eta}$, so for $\eta<\eps_1$ we have $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol{\beta}}\rho$. Thus \begin{equation}\label{boundSvsT} s/t\lessapprox_\delta\delta^{\eps/2-4\eps_1/\boldsymbol{\beta}}\leq\delta^{\eps/400}.\end{equation} At bounded-below $\delta$, one shading and the unit-ball count give (A) with smaller $\kappa$.

[b0385]
\medskip

[b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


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

[a6686e7a19e039edb]
Fix tie orders and pigeonhole the radius $\rho$ and dyadic count by incidence mass. Trim every selected cap to a common count $\nu$, preserving broadness. Color the $\rho$-net by conflicts within $300\rho$ and keep the largest color by incidence mass. Its $\mathcal B$ has disjoint $100\rho$ neighborhoods. Retain these incidences as $Y_2$. The initial cap counts give $O(\rho^{-\boldsymbol\beta})$ caps per point.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[a4e5b1d08f62307a1]
Angular separation gives $O(1)$ caps per parent-point group. Tube packing gives $O(1)$ such groups per active cap, proving (i). If the cover preserves mass fraction $f$, discard groups of multiplicity below $cf\nu$. These lose $O(cf)$ times the pre-cover mass, so half the covered mass survives for small absolute $c$. In each remaining group the cap bounds give relative broadness with error $O(f^{-1})\approx_\delta1$, also after normalization. Delete empty tubes, then dyadically balance whole parent populations by mass. The tripled parents have the same groups.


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

### O-proof:new:nested-slab-factors

Is the proof of the new unit `new:nested-slab-factors` (operation above) a complete and correct proof of its statement?

### O-proof:new:anchor-slab-inflation

Is the proof of the new unit `new:anchor-slab-inflation` (operation above) a complete and correct proof of its statement?

### O-proof:new:common-angular-caps

Is the proof of the new unit `new:common-angular-caps` (operation above) a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:new:centered-broad-cover

Is the proof of `new:centered-broad-cover` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:slabWolffFactoring@b0103

The kept passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

Old text of `slabWolffFactoring`:

[REMOVED b0102]
\begin{prop}\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $\delta^{-\eps}$.

	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.

	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log \#\mathcal{U})^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{prop}

New text of `slabWolffFactoring`:

[NEW afd721322f087ca57]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

Kept passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-ref:slabWolffFactoring@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0188

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:betterBoundPlanks@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`. That label was defined by text this entry removes and is now defined by the new block a3134a20269cd99ef of `new:anchor-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a3134a20269cd99ef]
\label{inflateTubesToSlabsLem}
Assume $\cE(\sigma,\omega)$ for $0<\sigma\le2/3$ and $\omega>0$. Given $\eps>0$ and fixed $B\ge1$, take $\eta>0$ small. Let $(\tubes,Y)_\delta$ have $n$ tubes of volume $u$, union $U$, $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$. Suppose $\delta\le b\le B$ and at least $\delta^\eta n$ tubes each lie in a prism of dimensions comparable to $\delta,b,1$ with $U$-density at least $\delta^\eta$. Then, for $w=\delta b$,
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{\sigma-1}\ell^{-\sigma}(nu)^{1-\sigma}w^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a3134a20269cd99ef of `new:anchor-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a3134a20269cd99ef]
\label{inflateTubesToSlabsLem}
Assume $\cE(\sigma,\omega)$ for $0<\sigma\le2/3$ and $\omega>0$. Given $\eps>0$ and fixed $B\ge1$, take $\eta>0$ small. Let $(\tubes,Y)_\delta$ have $n$ tubes of volume $u$, union $U$, $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$. Suppose $\delta\le b\le B$ and at least $\delta^\eta n$ tubes each lie in a prism of dimensions comparable to $\delta,b,1$ with $U$-density at least $\delta^\eta$. Then, for $w=\delta b$,
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{\sigma-1}\ell^{-\sigma}(nu)^{1-\sigma}w^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0251

The kept passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a3134a20269cd99ef of `new:anchor-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:inflateTubesToSlabsLem@b0372

The kept passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a3134a20269cd99ef of `new:anchor-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block a9c4d26f872c9e1e4 of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED af47d230826dabf44]
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta\delta^{\eps/200}(\rho/t)^2\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}\le\delta^{\eps/400},
\end{equation}
since $\eta\le\eps_1/2$ and $\eps_1=\eps\boldsymbol\beta/1600$. At bounded-below $\delta$ one shading gives (A) for smaller $\kappa$ by the unit-ball count.

New text of `boundSvsT`:

[NEW a9c4d26f872c9e1e4]
Otherwise $st\lesssim\delta^{\eps/2}\rho^2$. By (iii), at every point of the refined shading in $R$ its tubes lie in one factor, hence in one direction cap of radius $O(t)$. The original broadness bound in the normalization of $R$ bounds their number by $O(\delta^{-\eta}(t/\rho)^{\boldsymbol{\beta}})$ times the original count at that point. A fixed directional multiplicity is harmless, since essentially distinct parallel tubes through one point have bounded count. Integration and (i) give $(t/\rho)^{\boldsymbol{\beta}}\gtrapprox_\delta \delta^{\eps_1+\eta}$, so for $\eta<\eps_1$ we have $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol{\beta}}\rho$. Thus \begin{equation}\label{boundSvsT} s/t\lessapprox_\delta\delta^{\eps/2-4\eps_1/\boldsymbol{\beta}}\leq\delta^{\eps/400}.\end{equation} At bounded-below $\delta$, one shading and the unit-ball count give (A) with smaller $\kappa$.

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### O-ref:inflateTubesToSlabsLem@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a3134a20269cd99ef of `new:anchor-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### O-ref:slabWolffFactoring@b0541

The kept passage below (block b0541 of `WiderGrainsSmallCKT`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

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

`corOfInflateTubesToSlabsLem` is defined in block b0252 of `corOfInflateTubesToSlabsLem` (Corollary 5.19), statement:

[b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}

`findingSlabsLem` is defined in block b0108 of `findingSlabsLem` (Lemma 4.10), statement:

[b0108]
\begin{lem}\label{findingSlabsLem}
Let $\lambda\in(0,1]$, let $\mathcal{U}$ be a collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\lambda|U|$.

Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U)\subset Y(U),\ U\in\mathcal{U}'$; and a set $\mathcal{S}$ of infinite slabs (i.e.~the $s$-neighbourhood of a hyperplane in $\RR^n$) with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{S}$ is a partitioning cover of $\mathcal{U'}$.

	\item If $S\in\mathcal{S}$ has thickness $s$, then the (rescaled) sets $\mathcal{U}'[S]$ have Frostman Slab Wolff constant $O(s^{-1})$. More concretely, if $\tilde S \subset S$ is a $s\times 2\times\ldots\times 2$ slab that contains the convex sets from $\mathcal{U}'[S]$, then $\FS(\mathcal{U}^{'\tilde S})\lesssim s^{-1}$.

	\item The sets $\bigcup_{U\in\mathcal{U}'[S]}Y'(U)$, $S\in\mathcal{S}$ are pairwise disjoint.

	\item $|Y'(U)|\geq \frac{\lambda}{2}|U|$ for each $U\in\mathcal{U'}$, and
	\begin{equation}\label{enoughMassPreserved}
		\sum_{U\in\mathcal{U}'}|U| \gtrsim \log(\lambda^{-1}\delta^{-1}\#\mathcal{U})^{-1}\lambda \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate}
\end{lem}

## Statements the kept paragraphs of the patched proofs cite

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}
