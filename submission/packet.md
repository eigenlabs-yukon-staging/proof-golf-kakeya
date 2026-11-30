# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Assigned positive-volume factors
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: the paper as published (state 994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c), 4715 lines, 88 pages
- resulting state: 46590940b21cd4e141ddfb8adfcd1973383c5fe311329d0b7f09b71f3349969c (depth 1), 4323 lines, 81 pages
- cut: 392 lines (an entry must cut at least 54, one page)
- obligations: 31

## Operations

### Operation 1: remove `factoringConvexSetsProp` (Proposition 4.6)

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


### Operation 2: add `new:assigned-convex-factoring` (Proposition N1.1)

Submitter's reason (a hint, never evidence): Proof.

New proposition, label `factoringConvexSetsProp`, printed as Proposition N1.1.

[NEW ad90cdf22739abc41]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a subpower refinement $\mathcal U'$ and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. It satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors. The output factors can be made essentially distinct. For the regular John-box choice and a prescribed convex container holding the input bodies, the factors may be intersected with it, remaining comparable to the stated boxes and preserving the associated estimates and assigned loads.

[NEW a2e77f9acc1058c90]
Repeatedly maximize the remaining body count divided by convex test volume and assign and remove all bodies in a maximizing hull. These maxima decrease and have polynomial range by the inradius and the fixed containing ball. Take outer John boxes with rounded dyadic axes, changing volumes by a fixed factor. In the centered narrow case the hull lies in $B(0,3/5)$ and its middle John axis is $O(1/100)$ by the transverse diameter bound. Center a length-two interval at the extreme projections' midpoint. Its box is still in a fixed John dilation of the hull, using the contained unit segment, and has the claimed short widths.

[NEW a5623a7bd624f2064]
Select common box dimensions and a dyadic maximizing count-density range $[m,2m)$ by assigned count. The first such suffix has at most $2m|Q|$ bodies in each convex test $Q$. For box volume $w$ the original assigned load is comparable to $mw$. Merge coincident boxes. The sum of padded containment degrees is $O(D^3)$ times the assigned count $M$.

[NEW a099c7c9a3f93fe64]
Sample each box with probability a sufficiently small multiple of $D^{-3}$. At least half the labels have degree $O(D^3)$; for each, the probability that its assigned box is the only sampled dilate containing it is $\gtrsim D^{-3}$. Fix a sample retaining this fraction. The assignment graph has one edge per retained body and $O(M/(mw))$ box vertices. Lemma \ref{graphRefinementLemma} retains half the labels with load $\gtrsim D^{-3}mw$ in each surviving box.

[NEW a3c8750e3e24d90e4]
The suffix bound gives $\CKT(\mathcal U')\lesssim mv$, hence (ii). Counting the disjoint assigned loads gives the upper box test. The suffix test inside each $W$, divided by its assigned load and normalized by volume, gives the lower relative test. The ball option uses $\CFC=1$ and its full-family count density. The individual tube option uses $\CKT=1$ and the normalized singleton test.

[NEW a37e6d0b2540146d2]
For bodies contained in a prescribed convex container, the maximizing hulls lie in that container. Intersect the output boxes with it after the selection. These intersections still contain their maximizing hulls, so each is comparable in John coordinates to its original box and keeps the assigned bodies. Use the John center of the maximizing hull for both dilations, so padded uniqueness persists. A convex test counting the intersections in a common box-volume class counts their original boxes in a fixed convex enlargement. Thus the upper test persists, and the relative lower test improves as the factor volume decreases. Merge coincident factors and use the upper test to color the half-overlap conflicts: all comparable conflicting factors lie in one fixed John enlargement by Lemma \ref{ellipsoidLem}. Keep a color by assigned mass. This also gives essentially distinct outputs if there is no container restriction.


### Operation 3: add `new:cordoba-slab-overlap` (Lemma N1.2)

Submitter's reason (a hint, never evidence): Proof.

New lemma, label `cordobaLem`, printed as Lemma N1.2.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ab91d8988b8ebd81a]
Fix $S\subset N_{C\delta}(H)$. The slabs $V$ meeting $S$ lie in a ball $B$ of bounded radius. Those with $|V\cap S|/|V|\geq t>0$ are in $B\cap N_{C_nC\delta/t}(H)$ by Lemma \ref{ellipsoidLem}. The convex test gives total volume $O(m\min(1,\delta/t))$. Integrate in $t\in(0,1]$ to obtain $\sum_V|V\cap S|\lesssim m|S|(1+|\log\delta|)$. Summing this controls the squared $L^2$ norm of $\sum_S1_{Y(S)}$. Cauchy--Schwarz on its support gives \eqref{cordobaEstimate}, since its integral is at least $\lambda\sum_S|S|$.


### Operation 4: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Proof.

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 5: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Reuse the current parent phase coloring.

Removed by this operation (2 blocks):

[REMOVED b0302]
Each $W\in\mathcal{W}$ came from some set $\mathcal{W}_{T_{\delta_i}}$. We claim that if $W'\in\mathcal{W}$ satisfies $W'\subset N_{b}(W)$, then we must have that $W'$ came from the same set $\mathcal{W}_{T_{\delta_i}}$, i.e.
\begin{equation}\label{allWPrimeComeFromSameTube}
\mathcal{W}[N_{b}(W)] = (\mathcal{W}[T_{\delta_i}] )[N_b(W)]=\phi_{T_{\delta_i}}^{-1}(\mathcal{W}_{T_{\delta_i}})[N_{b}(W)].
\end{equation}
To verify this claim, we argue by contradiction: suppose instead that $W'$ came from a distinct tube $T_{\delta_i}'$, then we would have  $W'\subset N_{b}(W) \cap T_{\delta_i}' \subset 2T_{\delta_i}\cap T_{\delta_i}',$ and in particular the latter set would have diameter $\geq 1$. But this is forbidden by \eqref{smallDiameterIntersectingRhoiTubes}.

[REMOVED b0303]
\eqref{allWPrimeComeFromSameTube} implies that
\[
\CKT\big(\mathcal{W}[N_{b}(W)]\big) = \CKT\big( (\mathcal{W}[T_{\delta_i}])[N_{b}(W)] \big) \leq \CKT(\mathcal{W}_{T_{\rho_i}})\lessapprox_\delta 1.
\]
Thus $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.


### Operation 6: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Local loads

Removed by this operation (4 blocks):

[REMOVED b0196]
\begin{proof}[Proof of Proposition \ref{EiffF}]
It suffices to prove that $\TcE(\sigma,\omega)\implies \cF(\sigma,\omega)$. Fix $0 <\sigma\leq 2/3,\ \omega> 0$, and suppose $\TcE(\sigma,\omega)$ is true. Fix $\eps>0$. Then there exists $\eta_0>0$ so that the volume estimate \eqref{TCEEstimate} holds for all pairs $(\tubes,Y)_{\delta}$ that are $\delta^{\eta_0}$ dense and satisfy $\FS(\tubes)\leq\delta^{-\eta_0}$.

[REMOVED b0197]
Let $\kappa,\eta>0$ be quantities to be determined below. Let $0<a\leq b\leq 1$ and let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Our goal is to prove that
\begin{equation}\label{desiredIneqForPropEiffF}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
with $m,\ell$, and $D$ as defined in \eqref{defnOfD}.

[REMOVED b0198]
\medskip

[REMOVED b0199]
\noindent {\bf Step 1.}
Let $\eta_1$ be a small quantity to be determined later (we will select $\eta_1$ very small compared to $\eta_0$, and $\eta$ very small compared to $\eta_1$). We will choose $\eta>0$ sufficiently small so that we can apply Lemma \ref{isolatePrismsBroad} with $\eta_1/4$ in place of $\eps$ to $(\mathcal{P},Y)_{a\times b \times 1}$. Denote the output of that lemma by $(\mathcal{P}_1,Y_1)_{a\times b\times 1}$ and $\mathcal{W}$. By Conclusion (B) of Lemma \ref{isolatePrismsBroad} we have $\FS(\mathcal{P}_1^{W})\leq a^{-\eta_1/4}$ for each $W\in\mathcal{W}_1$. By Conclusion (E) of Lemma \ref{isolatePrismsBroad}, we have
\begin{equation}\label{disjointnessOfP1}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \sum_{W\in\mathcal{W}}\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big|.
\end{equation}


### Operation 7: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Local loads

Removed by this operation (15 blocks):

[REMOVED b0202]
\medskip
\noindent{\bf Step 2.} As noted above, each set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$ tube. Let $\tubes_W$ be a maximal, essentially distinct subset of $\{N_{\tilde b}(P^W)\colon P^W\in\mathcal{P}_1^W\}$. For each $T\in\tubes_W$, define the shading
\[
Y(T) = T\cap \bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W).
\]
Then \eqref{densityOfTildeBNbhd} says that $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim  a^{\eta_1}$ dense. After pigeonholing and refining  $\mathcal{W}$ and $\tubes_W$ (which induces a refinement on $\mathcal{P}_1^W$), we can ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same (up to a factor of 2) for each $T\in\tubes_W, W\in \mathcal{W}$. Abusing notation, we continue to refer to these refined sets as $\mathcal{W}, \tubes_W$ and $\mathcal{P}_1^W$.

[REMOVED b0203]
At this point, $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, and we still have $\FS(\mathcal{P}_1^W)\lessapprox_a a^{-2\eta_1}.$ Since $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, by Remark  \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (i.e.~Frostman Wolff constants are inherited upwards), we have that $\tilde\ell := \max_{W\in\mathcal{W}}\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Finally, define $\tilde m := \max_{W\in\mathcal{W}} \CKT(\tubes_W)$.

[REMOVED b0204]
\medskip
\noindent{\bf Step 3.} At this point, we have covered our set of prisms $\mathcal{P}_1$ by a collection of convex sets $\mathcal{W}$. For each rescaled set $\mathcal{P}_1^W$, we have located a collection of tubes $\tubes_W$, whose shadings are almost full. The relation between the volumes of these objects is as follows:
\begin{equation}\label{relationVolumePWT}
\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big| \sim |W|\Big|\bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W)\Big| \geq |W|\Big|\bigcup_{T\in\tubes_W}Y(T)\Big|.
\end{equation}

[REMOVED b0205]
Our next task is to estimate the volume of $\bigcup_{\tubes_W}Y(T)$. First we consider the case where $\tilde b \leq a^{\eps/5}$. In this case, $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim {\tilde b}^{5\eta_1/\eps}$ dense, and $\FS(\tubes_W)\lessapprox_a {\tilde b}^{-10\eta_1/\eps}$. If $\eta_1$ is selected sufficiently small depending on $\eta_0$ and $\eps$ (for example, $\eta_1 = \eps\eta_0/20$ will suffice), then we can apply the estimate $\TcE(\sigma,\omega)$ with $\eps/2$ in place of $\eps$ to conclude that
\begin{equation}\label{volumeBdUnionTildeP}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \gtrsim  \tilde b^{\omega+\eps/2}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2}\tilde \ell (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}\\
& \gtrapprox_a a^{\eps/2+2\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2} (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}
On the other hand, if $\tilde b  \geq a^{\eps/5}$, then the estimate \eqref{volumeBdUnionTildeP} follows from the fact that for every $T\in\tubes_W$ we have
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \geq |Y(T)| \gtrsim a^{\eta_1}{\tilde b}^2\geq a^{\eps/2},
\end{split}
\end{equation}
which is stronger than \eqref{volumeBdUnionTildeP}.

[REMOVED b0206]
\medskip

[REMOVED b0207]
\noindent{\bf Step 4.}
We have estimated the volume of $\bigcup_{\tubes_W}Y(T)$ for each $W\in\mathcal{W}$. Our next task is to combine these estimates in order to estimate the volume of $\bigcup_{P\in\mathcal{P}}Y(P)$.

[REMOVED b0208]
We know that each prism $W\in\mathcal{W}$ has the same dimensions up to a factor of 2; call these dimensions $s\times t\times 1$. Then for each $W\in\mathcal{W}$ and each $T\in \tubes_W$, we have that $\phi_W^{-1}(T)$ is comparable to a rectangular prism of dimensions $s\tilde b\times t\tilde b\times 1$.

[REMOVED b0209]
Let $\hat{\mathcal{P}}_W=\{ \phi_W^{-1}(T)\colon T\in\tubes_W\}$, i.e.~$\hat{\mathcal{P}}_W$ is a set of $s\tilde b\times t\tilde b\times 1$ prisms contained in $W$; $|T|\sim|\hat P|/|W|$; and $\#\hat{\mathcal{P}}_W=\#\tubes_W$. For each $W\in\mathcal{W}$ and each $\hat P =  \phi_W^{-1}(T) \in \hat{\mathcal{P}}_W$, define the natural shading $\hat Y(\hat P) = \phi_W^{-1}(Y(T))$.

[REMOVED b0210]
\eqref{disjointnessOfP1} allows us to combine the (rescaled) volume estimates \eqref{relationVolumePWT} and \eqref{volumeBdUnionTildeP} from each $W\in\mathcal{W}$. Defining $\hat{\mathcal{P}}=\bigsqcup \hat{\mathcal{P}}_W$, we have
\begin{equation}\label{volumeEstimateY2T}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a |W| \sum_{W\in\mathcal{W}}\Big[a^{\eps/2+\eta_1\sigma}b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}}_W)\frac{|\hat P|}{|W|}\Big(\tilde m^{-3/2} (\#\hat{\mathcal{P}}_W)\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\Big].\\
& \approx_a a^{\eps/2+\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}})|\hat P|\Big(\tilde m^{-3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}

[REMOVED b0211]
\medskip

[REMOVED b0212]
\noindent{\bf Step 5.} To understand the RHS of \eqref{volumeEstimateY2T} we must estimate $\tilde m$. Recall that in Step 2, we have pigeonholed to ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same for each $T\in\tubes_W,\ W\in\mathcal{W}$. Thus each $\hat P\in\hat{\mathcal{P}}$ satisfies $\#\mathcal{P}_1[\hat P]\approx_a \frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}$. Thus we have
\begin{equation}\label{estimateForTildeM}
\tilde m \lessapprox_a m \frac{|\hat P|}{|P|}\frac{\#\hat{\mathcal{P}}}{\#\mathcal{P}_1}.
\end{equation}
Thus we can estimate the RHS of \eqref{volumeEstimateY2T} as follows.
\begin{equation}\label{secondEstimateBigcupCalP}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a a^{\eps/2+\eta_1\sigma} b^{\omega}m^{-1}(\#\mathcal{P}_1)|P|
\Big( m^{-3/2}\Big(\frac{|P|}{|\hat P|}\frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}\Big)^{3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\\
&
\gtrapprox_a a^{\eps/2+3\eta_1} b^{\omega}m^{-1}(\#\mathcal{P})|P|
\Big( m^{-3/2} (\#\mathcal{P})|P|^{1/2}\Big)^{-\sigma}\\
&\qquad\qquad\qquad\qquad\qquad\cdot \Big[(\#\mathcal{W})|W|^{1/2}\Big]^{\sigma}\Big[\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2}\Big]^{-\sigma}.
\end{split}
\end{equation}
In the above computation, we used the fact that $\#\mathcal{P}_1\gtrapprox_a\delta^{-\eta_1}(\#\mathcal{P}).$

[REMOVED b0213]
\medskip

[REMOVED b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.

[REMOVED b0215]
\medskip

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip


### Operation 8: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Use the local clipped factors inside each retained parent.

Removed by this operation (1 blocks):

[REMOVED b0295]
\noindent{\bf Step 2.}
Suppose that $\tubes$ fails some stage $i\geq 1$. After pigeonholing and replacing $\tubes_{\delta_i}$ and $\tubes$ by a $\approx_\delta 1$ refinement, we may suppose that there exists $\delta\leq a\leq b\leq 1$ so that for each $T_{\delta_i}\in\tubes_{\delta_i}$, the output of Proposition \ref{factoringConvexSetsProp} applied to $\tubes^{T_{\delta_i}}$ consists of a set $\mathcal{W}_{T_{\delta_i}}$ of $\frac{a}{\delta_i}\times \frac{b}{\delta_i}\times 1$ prisms that forms a $\approx_\delta 1$ balanced cover of $\tubes^{T_{\delta_i}}$, and factors $\tubes^{T_{\delta_i}}$ from above (resp.~below) with respect to the Katz-Tao Convex Wolff Axioms (resp.~Frostman Convex Wolff Axioms) with error $\lessapprox_\delta 1$.


### Operation 9: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Test actual retained loads before rebalancing only the passing levels.

Removed by this operation (3 blocks):

[REMOVED b0291]
Next we apply  Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_{\delta_i}}$; the output of Proposition \ref{factoringConvexSetsProp} is a $\approx 1$ refinement of $\tubes^{T_{\delta_i}}$ (this induces a $\approx 1$ refinement of $\tubes$ and all sets $\tubes_{\delta_j}$ for $j>i$; observe that \eqref{cardTubesTDeltaI} remains true after this refinement; to simplify notation, we still use $\tubes_{\delta_i}$ and $\tubes$ to denote these refinement) and a set $\mathcal{W}$ of convex subsets of $\RR^3$.  If $|W|\geq\delta^{\zeta_1/2}$, then $\CFC(\tubes^{T_{\delta_i}})\leq\delta^{-\zeta_1/2}$. In this case, we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 1}. If $|W|<\delta^{\zeta_1/2}$, then we say we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 2}.

[REMOVED b0292]
We now proceed as follows. For each $i=N-1,\ldots,1$, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 1, then we refine $\tubes_{\delta_i}$ to only consist of those $T_{\delta_i}$ for which $\tubes^{T_{\delta_i}}$ are of Type 1; observe that \eqref{cardTubesTDeltaI} remains true after this refinement. We say that $\tubes$ has passed stage $i$. On the other hand, if at least half the sets $\tubes^{T_{\delta_i}},\ T_{\delta_i}\in\tubes_{\delta_i}$ are of Type 2, then we say that $\tubes$ has failed stage $i$.

[REMOVED b0293]
Suppose that $\tubes$ passes every stage $i = N-1,\ldots, 1$. Then by \eqref{cardTubesTDeltaI} we have that for each $i=1,\ldots,N$, the set $\tubes_{\delta_i}$ (this consists of those $\delta_i$-tubes that survived the refinements described above) is a $\approx_\delta 1$-balanced partitioning cover of $\tubes$. Furthermore, since $\tubes$ passed stage $i$, we have that for each $T_{\delta_i}\in\tubes_{\delta_i}$ we have that $\CFC(\tubes^{T_{\delta_i}})\lessapprox_\delta \delta^{-\zeta_1/2}.$ We conclude that $\tubes$ satisfies the Frostman Convex Wolff Axioms at every scale with error $O(\delta^{-\zeta_1})$, and hence Conclusion (A) of Proposition \ref{tubeTricotProp} holds.


### Operation 10: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Test the larger parent radius by counting the coarser labels touched by final fine factors.

Removed by this operation (7 blocks):

[REMOVED b0313]
We will verify this claim as follows. Suppose that \eqref{goodFrostmanBoundTauInsideRho} fails.
Applying Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_\rho}$ and then undoing the scaling $\phi_{T_\rho}$, we obtain a refinement of $\tubes[T_\rho]$ (abusing notation, we will continue to call this set $\tubes[T_\rho]$), and a set $\mathcal{U}_{T_\rho}$ of $s\times t\times 1$ prisms contained in $T_\rho$ (so in particular $t\leq\rho$) that factors $\tubes[T_\rho]$ from below with respect to the Frostman Convex Wolff axioms with error $\lessapprox_\delta 1$ and each $T\in \tubes[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$.

[REMOVED b0314]
Pigeonhole and refine $\tubes_{\rho}$ to consist of those tubes $T_{\rho}$ for which  $\CFC\big(\tubes_\tau^{T_{\rho}}\big)>\delta^{-\zeta_2/2}$  (such a refinement exists because \eqref{goodFrostmanBoundTauInsideRho} fails) and the corresponding sets $\mathcal{U}_{T_{\rho}}$  are comparable to $s\times t\times 1$ prisms for a common pair of numbers $(s,t)$.  In particular, this implies
\begin{equation}\label{ULessapproxBd}
|U|\lessapprox_\delta \delta^{\zeta_2/2}|T_\rho|.
\end{equation}
(C.f.~\eqref{WMuchSmallerThanTauDeltaI} when $s\geq \tau$. When $s\leq \tau$, this is true because $\tau \lesssim \delta^{\zeta_1/5}\delta_i\leq \delta^{\zeta_1/5}\rho$).

[REMOVED b0315]
Suppose for the moment that $s\geq \tau$.  Then $\CFC(\tubes_{\tau}^U)\lessapprox_{\delta} 1$ by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards).   By \eqref{minimalCoverOfTubesByRhoUpperLower} and our hypothesis that $\CFC(\tubes_{\tau}^{T_{\rho}}) > \delta^{-\zeta_2/2}$, we have
\begin{equation}\label{eq: CKTtubestauTrho}
	 \CKT(\tubes_{\tau}[T_{\rho}]) \geq \delta^{-\zeta_2/2+100\eta}.
\end{equation} We conclude that  by Item ii) of Proposition~\ref{factoringConvexSetsProp},
\[
\#(\tubes[T_\rho])[U]\gtrapprox_{\delta} \CKT(\tubes[T_\rho]) \Big(\frac{|U|}{|T|}\Big) \quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\]
Since $s\geq \tau$ and $\tau$ is an admissible scale, we have
\[
\CKT(\tubes[T_\rho]) \gtrapprox_{\delta} \frac{\#\tubes}{\#\tubes_\tau} \frac{|T|}{|T_\tau|} \CKT(\tubes_\tau[T_\rho]),
\]
and so
\begin{equation}\label{numberOfTTauInWPrime}
\#(\tubes_\tau[T_\rho])[U] \gtrapprox_\delta
\CKT\big(\tubes_\tau[T_{\rho}]\big)\Big(\frac{|U|}{|T_{\tau}|}\Big)
\geq \delta^{-\zeta_2/2+100\eta}\Big(\frac{|U|}{|T_{\tau}|}\Big)\quad\textrm{for each}\ U\in \mathcal{U}_{T_\rho}.
\end{equation}

[REMOVED b0316]
\noindent We will show that
\begin{equation}\label{sSmall}
s<\delta^{\zeta_2/100}t.
\end{equation}
To verify \eqref{sSmall}, suppose to the contrary that $s\geq\delta^{\zeta_2/100}t$; we will obtain a contradiction. If $s\geq\delta^{\zeta_2/100}t$ then  $t\leq \delta^{\zeta_2/4}\rho$.  By \eqref{numberOfTTauInWPrime} and the fact that each tube in $\tubes_{\tau}[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$, we have
\[
\# \mathcal{U}_{T_\rho}  \lessapprox_{\delta} \frac{ \#\tubes_{\tau}[T_{\rho}]}{\inf_{U\in \mathcal{U}_{T_\rho}}\#(\tubes_{\tau}[T_{\rho}])[U]}\lessapprox_\delta \delta^{\zeta_2/2-100\eta}  (\#\tubes_\tau[T_\rho])\frac{|T_{\tau}|}{|U|}\leq \delta^{\frac{48}{100}\zeta_2}(\#\tubes_\tau[T_\rho])\big(\frac{\tau}{t}\big)^2,
\]
and thus if $t'$ is the smallest admissible scale greater than or equal to $t$, then
\begin{equation}\label{lotsOfTauInsideTPrime}
\#\tubes_{t'} \leq \# \Big( \bigcup_{T_\rho\in\tubes_\rho}\mathcal{U}_{T_\rho}\Big) \lessapprox_\delta  \delta^{\frac{48}{100}\zeta_2}(\#\tubes_\tau)\big(\frac{\tau}{t}\big)^2\leq \delta^{\frac{47}{100}\zeta_2}(\#\tubes_\tau)\big(\frac{\tau}{t'}\big)^2.
\end{equation}
From \eqref{lotsOfTauInsideTPrime} we see that $t'\geq\delta_i$ --- if not, then there would exist a $t'$-tube $T_{t'}$ with $\#\tubes_\tau[T_{t'}]\gtrapprox_\delta \delta^{-\frac{47}{100}\zeta_2}\frac{|T_{t'}|}{|T_{\tau}|}$, and this $t'$-tube would be contained in some $\delta_i$-tube; but this violates \eqref{goodKatzTaoBoundTauInsideRhoI}.

[REMOVED b0317]
Comparing \eqref{lotsOfTauInsideTPrime} and \eqref{minimalCoverOfTubesByRho}, we see that $t' \in [t, \delta^{\zeta_2/5}\rho] \subset [\delta_i, \delta^{\zeta_2/5}\rho]$ is an admissible scale that satisfies \eqref{minimalCoverOfTubesByRhoUpperLower}. But this contradicts the assumption that $\rho$ was the minimal such scale. We conclude that \eqref{sSmall} must hold.

[REMOVED b0318]
When \eqref{sSmall} holds,  we are  in precisely the same situation as the beginning of Step 3:
The set of flat (recall \eqref{sSmall}) prisms $\mathcal{U} = \bigcup_{T_\rho\in\tubes_\rho}\mathcal{U}_{T_\rho}$ plays the role of $\mathcal{W}$, and the set of essentially distinct $\rho$-tubes $\tubes_\rho$ plays the role of $\tubes_{\delta_i}$. An identical argument with the same numerology (up to harmless $\delta^{\eta}$ factors) shows that Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[REMOVED b0319]
Now suppose \eqref{sSmall} does not hold, so $\delta^{\zeta_2/100}t\leq s<\tau$.  If $s \geq \tau \delta^{\zeta_2/20}$, then together with $s\geq \delta^{\zeta_2/100}t$,
 \[
 \CKT(\tubes_\tau[T_\rho]) \leq \delta^{-\zeta_2/4} \CKT(\mathcal{U}_{T_\rho}) \lessapprox_{\delta} \delta^{-\zeta_2/4},
 \]
 which is a contradiction to \eqref{eq: CKTtubestauTrho}.  So we may assume $ s\leq \tau\delta^{\zeta_2/20}$ and $s\geq \delta^{\zeta_2/100}t$, and  we are in the same situation as the beginning of Step 4 with $(s,t)$ in place of $(a,b)$, $\mathcal{U}$ in place of $\mathcal{W}$, and $\tubes_\rho$ in place of $\tubes_{\delta_i}$. However, we have the additional condition that  $s/\rho \leq \delta^{\zeta_2/20} \tau/\delta_i$; this means that the prisms in $\mathcal{U}$ are substantially flatter than the prisms in $\mathcal{W}$. We return to the beginning of Step 4 and repeat the argument; we iterate this process until either Conclusion (B) or Conclusion (C) holds; this must occur after at most $20/\zeta_2$ iterations. Note that each iteration of this process induces a $\approx_\delta 1$ refinement of $\tubes$, etc.~but since this process repeats at most $20/\zeta_2$ times, this refinement is harmless.


### Operation 11: patch `tubeTricotProp` (Proposition 6.3)

Submitter's reason (a hint, never evidence): Bounded phase conflicts.

Removed by this operation (3 blocks):

[REMOVED b0296]
Since the tubes in $\tubes_{\delta_i}$ are essentially distinct, we can further refine $\tubes_{\delta_i}$ by a $\sim 1$ factor so that every pair of distinct tubes  $T_{\delta_i},T_{\delta_i}'\in \tubes_{\delta_i}$ that intersect must satisfy $\angle\big(\dir(T_{\delta_i}),\ \dir(T_{\delta_i}')\big)\geq 100\delta_i$, so in particular we have
\begin{equation}\label{smallDiameterIntersectingRhoiTubes}
\operatorname{diam}(2T_{\delta_i}\cap 2T_{\delta_i}')\leq \frac{1}{2}.
\end{equation}

[REMOVED b0297]
Define
\[
\mathcal{W}=\bigsqcup_{T_{\delta_i}\in\tubes_{\delta_i}}\phi_{T_{\delta_i}}^{-1}\big(\mathcal{W}_{T_{\delta_i}}\big).
\]
Then $\mathcal{W}$ is a collection of convex sets, each of which is comparable to a $a\times b\times 1$ prism. Recall that since $\tubes$ failed stage $i$, we have that the prisms in $\mathcal{W}$ are substantially smaller than the tubes in $\tubes_{\delta_i}$; specifically, we have
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim \delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

[REMOVED b0298]
We claim that the convex sets in $\mathcal{W}$ are essentially distinct. To verify this claim, we argue as follows. Every pair of convex sets $W,W'$ from the same set $\mathcal{W}_{T_{\delta_i}}$ are essentially distinct. On the other hand, if $W\in \mathcal{W}_{T_{\delta_i}}$ and $W'\in \mathcal{W}_{T_{\delta_i}'}$ for distinct tubes $T_{\delta_i}$ and $T_{\delta_i}'$, then $\diam(W\cap W') \leq \diam(T_{\delta_i}\cap T_{\delta_i}')\leq \frac{1}{2}$ by \eqref{smallDiameterIntersectingRhoiTubes}, from which it follows that $W$ and $W'$ are essentially distinct.


### Operation 12: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Proof.

Removed by this operation (2 blocks):

[REMOVED b0134]
\begin{proof}
Let $W\subset\RR^3$ be a convex set with $\tubes[W]\neq\emptyset$. Replacing $W$ by $W\cap B(0,1)$ and then enlarging $W$ by a constant factor, we may assume that $W$ is a prism of dimensions $a\times b\times 2$. Since $\tubes_\rho$ covers $\tubes$, we have
\begin{equation}\label{decomposeTubesW}
\tubes[W]=\bigcup_{T_\rho\in\tubes_\rho}(\tubes[T_\rho])[W]=\bigcup_{T_\rho\in\tubes_\rho}\tubes[T_\rho\cap W].
\end{equation}
Observe that if $\tubes[T_\rho\cap W]\neq\emptyset$, then $T_\rho\cap W$ must contain a unit line segment, and thus $T_\rho\subset N_{3\rho}(W)$.

[REMOVED b0135]
Let $\tilde a =\min(a,\rho)$ and $\tilde b = \min(b,\rho)$. Observe that
\[
|N_{3\rho}(W)|\sim \big(\frac{\rho}{\tilde a}\big)\big(\frac{\rho}{\tilde b}\big) |W|,
\]
and thus
\begin{equation}\label{numberTubesN3rhoW}
\#\tubes_\rho[N_{3\rho}(W)]  \leq  \CKT(\tubes_\rho) \frac{|N_{3\rho}W|}{|T_\rho|} \lesssim \CKT(\tubes_\rho) \frac{|W|}{\tilde a \tilde b}.
\end{equation}
On the other hand, if $\tubes[T_\rho\cap W]$ is non-empty, then $T_\rho\cap W$ is a convex set of dimensions bounded by  $2\tilde a \times2 \tilde b \times 1$, and thus
\begin{equation}\label{numerRescaledTubesInRhoW}
\#\tubes[T_\rho\cap W] \lesssim \CKT(\tubes[T_\rho])\frac{|T_\rho\cap W|}{|T|}\lesssim \CKT(\tubes^{T_\rho})\frac{\tilde a\tilde b}{|T|}.
\end{equation}
\eqref{CKTTubesBd} now follows by combining \eqref{decomposeTubesW}, \eqref{numberTubesN3rhoW}, and \eqref{numerRescaledTubesInRhoW}.
\end{proof}


### Operation 13: patch `refinedInductionOnScaleProp` (Proposition 9.1)

Submitter's reason (a hint, never evidence): Factor one class of actual subordinate shading masses, preserving the density within each retained parent.

Removed by this operation (1 blocks):

[REMOVED b0602]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tubes_\rho$. We obtain a $\approx_\rho 1$ refinement of $\tubes_\rho$, which in turn induces a $\approx_\rho 1$ refinement of $(\tubes_1,Y_1)_\delta$ (abusing notation, we will continue to refer to these objects as $\tubes_\rho$ and $(\tubes_1,Y_1)_\delta$) and a collection $\mathcal{Z}$ of congruent convex sets that factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff Axioms and from below with respect to the Frostman Convex Wolff Axioms, both with error $\lessapprox_\rho 1$. Furthermore,
	\begin{equation}\label{lotsOfUinWAppliedToTRho}
		\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1}\quad\textrm{for each}\ Z\in\mathcal{Z}.
	\end{equation}


### Operation 14: remove `findingSlabsLem` (Lemma 4.10)

Submitter's reason (a hint, never evidence): Weighted strip counts.

Removed: the statement below and its 6 proof blocks (75 lines).

[REMOVED b0108]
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


### Operation 15: add `new:weighted-slab-selection` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Weighted strip counts.

New lemma, label `findingSlabsLem`, printed as Lemma N1.3.

[NEW a87104921537849df]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body has shade density at least $\lambda/2$, and the group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of group body volume contained wholly in any width-$u$ strip is $O_n(u/s_i)$.

[NEW a57892aeda0f66277]
At each step choose $S_i$ with $q_i=s_i^{-1}\sum_{U\subset S_i}|U|$ at least half the current maximum. Assign the contained bodies, clip the remaining shadings outside $S_i$, and discard any below half the original density threshold. For a body with overlap fraction at least $t$ with $S_i$, Lemma \ref{ellipsoidLem} puts it in $N_{C_ns_i/t}(H_i)$. The total volume of such bodies is $O_n(q_i s_i/t)$ by maximality, also for widths exceeding one by the centered unit-width test. Integrate its minimum with the total volume over $0<t\leq1$. Since $q_i s_i\geq v$, the clipped shading volume at this step is $O_n(Lq_i s_i)$. Charging removed bodies yields total assigned volume $\gtrsim_n\lambda L^{-1}\sum_U|U|$. The assigned shading unions are already disjoint.

[NEW ac3151c6ff62587cd]
Keep one dyadic range of $q_i$ by assigned volume, retaining volume $M\gtrsim_n\lambda L^{-2}\sum_U|U|$. There are $O_n(L)$ ranges, since $q_i\geq v$ and $s_i\gtrsim_n v$. All these assignments were present at the first selected step. Its maximal strip test bounds the total selected volume contained in any $S_i$ by $4q_i s_i$. Thus $\sum_U d_U|U|\leq4M$, where $d_U$ counts selected slabs containing $U$. Sample slabs independently with probability $p=1/8$. Retain a body when only its assigned slab is sampled among those containing it. The union bound gives expected retained volume at least $pM/2$. Subtract one quarter of the expected assigned volume in sampled slabs and fix a realization achieving that difference. Discard sampled groups below one quarter retention. At least $pM/4$ survives, with an actual partition and the prescribed density.

[NEW ae85db7a5fa3c2c46]
The first selected maximality test counts $O_n(q_i u)$ in every width-$u$ strip, while each surviving group has volume $\gtrsim q_i s_i$.


### Operation 16: remove `slabWolffFactoring` (Proposition 4.8)

Submitter's reason (a hint, never evidence): Nest actual partitions.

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


### Operation 17: add `new:nested-slab-factors` (Proposition N1.4)

Submitter's reason (a hint, never evidence): Count incidences.

New proposition, label `slabWolffFactoring`, printed as Proposition N1.4.

[NEW afd721322f087ca57]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$.

[NEW a8b44d310c14cb4ad]
Start at the unit ball. In each node $W$ apply Lemma \ref{findingSlabsLem} in its John coordinates at density $2^{-j}\delta^\eta$ at depth $j$, with volume floor $c\delta^3$. Use children $W\cap\phi_W^{-1}S$ for its partitioning slabs of widths $s$. First differing splits give literal partition and disjoint shading. Stop a child when $s\ge c_1\delta^{\eps/2}$. Otherwise $|W\cap\phi_W^{-1}S|\lesssim s|W|\le\delta^{\eps/2}|W|$ for small $c_1$. Every node contains an input body, so depth is $O(1+1/\eps)$. The lemma's retention and successive density halves give the required mass for small $\eta$ and $\delta$.

[NEW a903ef76a879eb7ab]
For a terminal child, the inverse John map into the parent has bounded norm. A positive slab test in child coordinates contains a segment of length $\gtrsim d_0$, with midpoint a fixed distance inside the unit ball. Its capped strip width is comparable to its volume, and the inverse test is contained in a strip of comparable width. The relative strip estimate gives $\FS\lesssim_{d_0}1/s\le\delta^{-\eps}$ for small $\delta$.

[NEW a525f1348f0ed0739]
At bounded-below $\delta$ there are only boundedly many bodies: compactness in Hausdorff distance at uniform inradius implies nearby bodies overlap more than half. Use one body of largest shade as its own factor. Its John image contains the central radius-$1/3$ ball, and every slab containing that ball in the unit ball has volume greater than one. Bounded inverse John maps give $d_0\gtrsim1$ for tubes and preserve essential distinctness.


### Operation 18: remove `ellipsoidLem` (Lemma 4.9)

Submitter's reason (a hint, never evidence): Use positive-volume bodies.

Removed: the statement below and its 2 proof blocks (9 lines).

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}


### Operation 19: add `new:positive-slice-containment` (Lemma N1.5)

Submitter's reason (a hint, never evidence): Use disjoint homothetic slices.

New lemma, label `ellipsoidLem`, printed as Lemma N1.5.

[NEW a58138387cf7ff99c]
\label{ellipsoidLem}
Let $U\subset\RR^n$ be convex with $0<|U|<\infty$, let $H$ be a hyperplane, and let $s>0$. If $|U\cap N_s(H)|=t|U|$ for $t>0$, then $U\subset N_{C_ns/t}(H)$.

[NEW a3b38d014cda2a93d]
For $x\in U$ at distance $d>0$ from $H$, the sets $v x+(1-v)(U\cap N_s(H))$, $v\in[0,1/2]$, lie in $U$ and have volume $\ge2^{-n}t|U|$. Spacing $v$ by $3s/d$ gives $\gtrsim 1+d/s$ copies with disjoint normal projections. Hence $d\lesssim_n s/t$.


### `tubeTricotProp` (Proposition 6.3) after this entry, in full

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

[b0290]
{\bf Step 1.}
We begin by regularizing the set $\tubes$. Let $\eta>0$ be a small quantity to be determined below, with $N=1/\eta$ an integer. Define $\delta_i = \delta^{i/N},\ i=1,\ldots, N$. By iterated pigeonholing and replacing $\tubes$ by a $|\log\delta|^{-N}$-refinement, we may suppose that for each $i=1,\ldots,N$ there exists a set $\tubes_{\delta_i}$ of $\delta_i$-tubes that is a balanced partitioning cover of $\tubes_{\delta_{i+1}}$. We will call numbers of the form $\delta_i$ ``admissible scales.'' In particular, for each admissible scale $\delta_i$, we have
\begin{equation}\label{cardTubesTDeltaI}
\#\tubes[T_{\delta_i}]\approx_\delta \frac{\#\tubes\phantom{_{\delta_i}}}{\#\tubes_{\delta_i}}\quad\textrm{for every}\ T_{\delta_i}\in\tubes_{\delta_i}.
\end{equation}

[NEW af1d34f7a9953422a]
Process the admissible levels from fine to coarse. Factor each current normalized parent by Proposition \ref{factoringConvexSetsProp} with that parent as container and fixed large padding. Mark its output Type 1 when some actual factor has normalized volume at least $\delta^{\zeta_1/2}$, and Type 2 otherwise. In Type 1 the load bound gives $\CFC\lessapprox_\delta\delta^{-\zeta_1/2}$. If the Type 2 outputs hold at least half the retained leaf count, keep their actual factors and stop at this first failure.

[NEW ad96834b52bcedb2a]
Otherwise take the Type 1 outputs and rebalance from fine to coarse. At each previous level, after the finer choices, discard nodes below a sufficiently small subpower share of their entering leaf count, then select one dyadic class. The cutoff costs at most that share times the old population by disjointness. Later deletions remove whole earlier nodes. The earlier lower tests lose only the inverse within-node retention. If every level passes, the balanced covers inherit the global upper Frostman bound. Their scale ratios and local lower tests give (A) by the margin over the Type 1 exponent.

[b0294]
\medskip

[NEW ab0f78c517335836e]
Use the actual Type 2 factors of the failing level. Select common physical short John sides $a,b$ of the clipped factors by assigned fine mass, retaining only parents with subpower relative retention and balancing by a dyadic class. Call the normalized surviving factors $\mathcal W_{T_{\delta_i}}$. Their lengths are comparable to one since they contain unit fine segments. The clipped factors are inside their parent and their padded rectangular boxes have comparable dimensions. Whole-factor selection preserves the local upper and lower tests and the retained loads.

[NEW a943182bd4a170484]
A half-overlap of clipped factors has diameter $\gtrsim1$ by their short-side cross sections, forcing their parents' slope and intercept phases within $O(\delta_i)$. Near-parent conflicts have bounded degree by essential distinctness and phase packing. Keep one color by fine count. Factors in a common parent are already essentially distinct by factoring. The physical union $\mathcal W$ is therefore essentially distinct, and the failed volume test gives
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim\delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

[b0299]
Since $\mathcal{W}$ is a $\approx_\delta 1$ balanced cover of $\tubes$, and $\CFC(\tubes)\lessapprox_\delta\delta^{-\eta}$, by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), we have $\CFC(\mathcal{W})\lessapprox_\delta\delta^{-\eta}$; we will select $\eta>0$ sufficiently small so that $\CFC(\mathcal{W})\lesssim\delta^{-\zeta_3}$.

[b0300]
\medskip

[b0301]
\noindent{\bf Step 3.} Suppose that the prisms in $\mathcal{W}$ are flat, in the sense that $a\leq\delta^{\zeta_2/100}b$. Our task is to show that $\mathcal{W}$ and our refined set $\tubes$ satisfies the conditions of Conclusion (C) from Proposition \ref{tubeTricotProp}.

[NEW a1dae4c40ff288b66]
Dilate the factors in their John frames to common sizes within the chosen padding. Same-parent half-overlap conflicts have bounded degree by the upper convex test on a fixed John dilate. A shared unit tube or half-overlap across parents forces nearby phases. At radius $r$ color the parents by phase, then color the factors within each retained parent. Keep a fixed assigned mass fraction. Comparable dilations preserve the local relative tests, and balanced loads pass the fine Frostman test upwards.

[NEW a010286146ee442cf]
If a rectangular factor is in $N_b(W)$, with $W$ belonging to the $r$ parent $R$, its unit segment is within $O(r)$ of the axis line of $R$. Its original parent's slope and intercept then differ by $O(r)$, including boundedly many longitudinal positions. The essentially distinct parent packing leaves $O(1)$ possibilities. Sum their local upper convex tests on the restricted families, giving $\CKT(\mathcal W[N_b(W)])\lessapprox_\delta1$. This supplies (C).

[b0304]
\medskip

[b0305]
\noindent{\bf Step 4.}
Now we consider the case where the prisms in $\mathcal{W}$ are not flat, in the sense that $a> \delta^{\zeta_2/100}b$. Define $\tau$ to be the smallest admissible scale greater than or equal to $b$. Since at most $O( (b/a)^3)$ essentially distinct $a\times b\times 1$ prisms can fit inside a $b$-tube, and at most $O(\delta^{-4/N})=O(\delta^{-4\eta})$ essentially distinct $b$-tubes can fit inside a $\tau$-tube, we have that $\mathcal{W}[T_\tau]\lesssim \delta^{-4\eta}(b/a)^3\lesssim \delta^{-4\zeta_2/100}$ for every $\tau$-tube $T_{\tau}$ (for the last inequality we select $\eta\leq \zeta_2/400$). After pigeonholing $\tubes,\mathcal{W}$, and $\tubes_\tau$, we may suppose that $\tubes_\tau$ is a balanced partitioning cover of $\mathcal{W}$. We have
\begin{equation}\label{almostEqualCardBd}
1\leq \#\mathcal{W}[T_{\tau}]\lesssim\delta^{-4\zeta_2/100}\quad\textrm{for each}\ T_{\tau}\in\tubes_\tau.
\end{equation}
Since $\CFC(\tubes[W])\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, we conclude from \eqref{almostEqualCardBd} that $\CFC(\tubes[T_\tau])\lessapprox_\delta \delta^{-4\zeta_2/100}$ for each $T_\tau\in\tubes_\tau$; this gives us Conclusion (B.i).

[b0306]
At this point, we have correctly identified the scale $\tau$ from Conclusion (B) of Proposition \ref{tubeTricotProp}. What about the scale $\rho$? One candidate is $\delta_i$; by \eqref{WMuchSmallerThanTauDeltaI} we have $\tau\lesssim \delta^{\zeta_1/4-2\zeta_2/100}\delta_i\leq \delta^{\zeta_1/5}\delta_i$, as specified in Conclusion (B).

[b0307]
The scale $\delta_i$ satisfies some of the required properties of Conclusion (B). Recall that for each $T_{\delta_i}\in\tubes_{\delta_i}$, we have $\CKT(\mathcal{W}[T_{\delta_i}])\lessapprox_\delta 1$. Since $|T_\tau|=(b/a)|W|\leq \delta^{-\zeta_2/100}|W|$, by \eqref{almostEqualCardBd} we have
\begin{equation}\label{goodKatzTaoBoundTauInsideRhoI}
\CKT\big(\tubes_\tau[T_{\delta_i}]\big)\leq \delta^{-5\zeta_2/100}\quad\textrm{for each}\ T_{\delta_i}\in\tubes_{\delta_i}.
\end{equation}
This is half of Conclusion (B.ii). If $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{100\eta}(\delta_i/\tau)^2$ (in fact a weaker estimate $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}\geq \delta^{\zeta_2} (\delta_i/\tau)^2$ suffices), then after a refinement, $\tubes_{\delta_i}$ satisfies Conclusion (B.ii). Conclusion (B.iii) then follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff Axioms are inherited upwards), and we are done.

[b0308]
Suppose instead that $\frac{\#\tubes_\tau}{\#\tubes_{\delta_i}}< \delta^{100\eta}(\delta_i/\tau)^2$. Let $\rho$ be the minimum of all admissible scales in $[\delta_i,1]$ for which
\begin{equation}\label{minimalCoverOfTubesByRho}
\frac{\#\tubes_\tau}{\#\tubes_\rho}\geq \delta^{100\eta}(\rho/\tau)^2.
\end{equation}
Such a choice of $\rho\in[\rho_i,1]$ must exist, since $\CFC(\tubes_{\tau})\lessapprox_\delta \delta^{-\eta},$ and hence $\#\tubes_{\tau}\gtrapprox_\delta\delta^\eta\tau^{-2},$ from which it follows that $\rho=1$ satisfies \eqref{minimalCoverOfTubesByRho} and hence $\rho=1$ is a valid candidate.

[b0309]
In particular, for this choice of $\rho$ we have
\begin{equation}\label{minimalCoverOfTubesByRhoUpperLower}
\delta^{100\eta}(\rho/\tau)^2 \leq \frac{\#\tubes_\tau}{\#\tubes_\rho} \leq \delta^{50\eta}(\rho/\tau)^2,
\end{equation}
since if the RHS of \eqref{minimalCoverOfTubesByRhoUpperLower} failed, then \eqref{minimalCoverOfTubesByRho} would hold for a smaller admissible scale, which would contradict the minimality of $\rho$.

[b0310]
Suppose for the moment that there exists a $\gtrapprox_{\delta} 1$-refinement of $\tubes_{\tau}$ (abusing notation, we will continue to call this set $\tubes_\tau$) such that
\begin{equation}\label{goodFrostmanBoundTauInsideRho}
\CFC\big(\tubes_\tau^{T_{\rho}}\big)\leq \delta^{-\zeta_2/2}\quad\textrm{for at least half of the tubes}\ T_{\rho}\in\tubes_{\rho}.
\end{equation}
Then \eqref{minimalCoverOfTubesByRhoUpperLower} plus \eqref{goodFrostmanBoundTauInsideRho} implies that Conclusion (B.ii) holds, and Conclusion (B.iii) follows from Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (Frostman Wolff axioms are inherited upwards). Thus if \eqref{goodFrostmanBoundTauInsideRho} is true, then Conclusion (B) of Proposition \ref{tubeTricotProp} holds, and we are done.

[b0311]
\medskip

[b0312]
\noindent{\bf Step 5.} We claim that either \eqref{goodFrostmanBoundTauInsideRho} holds (and we are done, as discussed in the previous step), or else Conclusion (C) of Proposition \ref{tubeTricotProp} holds.

[NEW a1f023b50710751fb]
In each $\rho$ parent $R$ apply Proposition \ref{factoringConvexSetsProp} to its normalized fine family with the container and padding options. Pull the retained factors back and keep their actual assigned loads. Write $n$ for the balanced entering fine count per $\tau$ tube, up to subpower factors. For testing at scale $\tau$ mark the parents retaining at least a sufficiently small subpower share of this count. The unmarked parents account for less than half the retained fine mass in each $R$, by the factoring retention. By entering balance, the marked $\tau$ tubes constitute a subpower refinement in every $R$. Hence they are an eligible refinement in \eqref{goodFrostmanBoundTauInsideRho}. Failure of that bound leaves at least half the $\rho$ parents with bad relative test for the marked tubes. Keep these parents. Their marked count and the lower bound in \eqref{minimalCoverOfTubesByRhoUpperLower} give Katz--Tao constant $m_R\gtrapprox_\delta\delta^{-\zeta_2/2+100\eta}$.

[NEW a8dcea56615504f83]
Each convex test on the marked $\tau$ tubes contains their surviving fine descendants. Hence the fine Katz--Tao constant in $R$ is $\gtrapprox_\delta m_R n |T|/|T_\tau|$. The assigned load of every actual factor $U$ is therefore $\gtrapprox_\delta m_R n|U|/|T_\tau|$. Select common nominal short dimensions $s,t$ by fine mass, keeping whole groups with their original loads. Since no factor carries more than all the fine tubes in $R$, entering balance and the upper count in \eqref{minimalCoverOfTubesByRhoUpperLower} give $st\lessapprox_\delta\delta^{\zeta_2/2-50\eta}\rho^2$. By balance, each factor touches at least $\gtrapprox_\delta m_R st/\tau^2$ of the entering $\tau$ tubes, where touch means that the factor has an assigned fine descendant of that tube.

[NEW ad77a4dae8c399bc8]
Assume $s\geq\delta^{\zeta_2/100}t$. If $t<\tau$, endpoint comparison and phase packing make each factor touch only $O(1)$ entering $\tau$ parents. The upper fine count in $U$ from each such parent is $\lessapprox_\delta\delta^{-4\zeta_2/100}n|U|/|T_\tau|$ by its relative lower convex test from Step 4, applied to the intersection with $U$. Their sum contradicts the factor load. Thus $t\ge\tau$. For the first admissible radius $t'\ge t$, the bound on $st$ puts $t'$ below $\rho$ with a fixed power margin.

[NEW af2e7b46ebf5f37eb]
If $t'<\delta_i$, a factor touches $\tau$ tubes from only $O(1)$ old $\delta_i$ parents by the phases of their unit descendants. All these touched $\tau$ tubes lie in one rectangular test of sides $O(t'),O(t'),O(1)$ about the factor axis, by endpoint comparison. Sum the local estimates \eqref{goodKatzTaoBoundTauInsideRhoI} in this test. This gives at most $\lessapprox_\delta\delta^{-5\zeta_2/100}(t'/\tau)^2$ touched tubes, contradicting the load bound and $t'/t\le\delta^{-\eta}$.

[NEW ab246f8b78b6ed00c]
If $t'\ge\delta_i$, each factor touches at most $O(1)$ of the original $t'$ parents by the same phase count. A subpower fraction of those parents survives by leaf balance and retained fine mass. But disjoint fine loads give at most $\lessapprox_\delta\delta^{\zeta_2/2-100\eta}(\#\tubes_\tau)\tau^2/(st)$ factors in total. Consequently $(\#\tubes_\tau)/(\#\tubes_{t'})\gtrapprox_\delta\delta^{-2\zeta_2/5}(t'/\tau)^2$, contradicting the minimality of $\rho$. Here the original $t'$ parents refer to the regularized tree at the count comparison, before the factor selection.

[NEW a3a9d77ab36937e30]
It follows that $s<\delta^{\zeta_2/100}t$. Apply the rectangular assembly of the flat branch with current parent radius $\rho$, using the original padded box records of these fine factors. The subpower local tests and global loss meet the prescribed $\zeta_3$ for sufficiently small input loss. This is (C).


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[NEW a22bb748a0f19d557]
Only $\TcE\Rightarrow\cF$ needs proof. Fix the desired loss $\eps>0$, and choose $\eta_1>0$ sufficiently small for $\TcE$ at loss $\eps/4$. On an $a^\eta$-dense input with $\eta$ sufficiently small, apply Lemma \ref{isolatePrismsBroad} with exponent $\eta_1/4$. Write $\mathcal P_1,Y_1,\mathcal W$ for its output. By (B) each relative slab constant is at most $a^{-\eta_1/4}$, and by (E) their shaded unions pull back to pairwise disjoint sets. Use $m,\ell,D$ from \eqref{defnOfD}.

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[NEW a78745ff95a93cc09]
Inside each $W$ take a separated net of the neighborhoods in \eqref{densityOfTildeBNbhd}, at $r=\tilde b$. Assign the prism labels to the dilated net tubes. After fixed contraction, extend their axes to centered unit segments and keep a bounded conflict color by phase packing. Choose one local dyadic load $h_W$, retaining $n_W\sim kh_W\gtrapprox_a\#\mathcal P_1[W]$ labels on $k$ unit tubes of radius comparable to $r$ shaded by the contracted union at density $\gtrsim a^{\eta_1}$.

[NEW aa9aef316e787d378]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Let $\hat{\mathcal P}$ be the pulled-back enclosures, of sides $a',b',1$ and volume $\sim vr^2$, each containing its assigned load. The packing below gives
\begin{equation}\label{needToControlPInsideHatP}h_W\lesssim (D|\hat P|/p)^2.\end{equation}

[NEW a8a741278ad95513f]
Use $\TcE$ with loss $\eps/2$ if $r\le a^{\eps/5}$; otherwise one shade suffices, since $M\gtrsim kr^2$ and $k\lesssim r^{-4}$ bound the dimensionless tube factor. The normalized bound multiplied by $v$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega v r^{2-\sigma}k^{1-\sigma}M^{3\sigma/2-1}$. Substitute the convex bound and $k\sim n_W/h_W$. The remaining quotient is $(\sqrt v\,|\hat P|/(n_W\sqrt{h_W}))^\sigma\gtrsim(p/(D\ell N))^\sigma$, with coefficient $a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}p^{1-3\sigma/2}n_W$. Sum using disjointness and $\sum_Wn_W\gtrapprox_a a^{\eta_1/4+\eta}N$.

[b0217]
Fix $\hat P\in\hat{\mathcal P}$. Let $\mathcal{P}^\dag$ be a maximal set of essentially distinct $\min(a',b)\times b\times 1$ prisms contained in $\hat P$, so that each $P\in\mathcal{P}[\hat P]$ is contained in at least one $P^\dag\in\mathcal{P}^\dag$. We claim that
\begin{equation}\label{cardPDag}
\#\mathcal{P}^\dag \sim (|\hat P|/|P^\dag|)^2.
\end{equation}
Indeed, when $a'\leq b$, the RHS of \eqref{cardPDag} is $(b'/b)^2$ and the numerology comes from the fact that a $b'\times 1$ rectangle can be filled with about $(b'/b)^2$ essentially distinct $b\times 1$ rectangles. When $a'\geq b$ the RHS of \eqref{cardPDag} is $(a'b'/b^2)^2$, and the numerology comes from the fact that a $a'\times b'\times 1$ prism can be filled with about $(b'/a')^2$ essentially distinct $a'\times a'\times 1$ tubes, and each of these tubes can be filled with about $(a'/b)^4$ essentially distinct $b\times b\times 1$ tubes.

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


### `KTWSubMultiplicativeTubes` (Lemma 4.12) after this entry, in full

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

[NEW a4b5fd045950bba64]
For bounded convex $W$ put $B=B(0,C\rho)$. By Brunn--Minkowski, $(1_W*1_B)^{1/3}$ is concave on $W+B$. Integrate on a half homothety about a maximum to get $\sup(1_W*1_B)\lesssim |W||B|/|W+B|$. A parent $R$ of any fine tube in $W$ lies in $W+B$ by endpoint comparison. Cover $R$ by $O(\rho^{-1})$ translates of $B$, giving $|R\cap W||W+B|\lesssim\rho^2|W|$. Sum the local convex tests on $R\cap W$ over parents counted in $W+B$.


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

[NEW a624a1752e611f8ad]
For $R\in\tubes_\rho$ put $M_R=\sum_{T\in\tubes_1[R]}|Y_1(T)|$. Delete parents with $M_R<(2\#\tubes_\rho)^{-1}\sum_R M_R$, losing at most half of the shaded incidence. There are $O(1+\log\#\tubes_\rho)$ remaining dyadic ranges of $M_R$; keep one by incidence. Apply Proposition \ref{factoringConvexSetsProp} to its $\rho$-tubes, using the regular rectangular-box factors $\mathcal Z$. Keep the full fine family and its entire shading for each retained parent. The factoring selection retains a subpower fraction of the parents, so comparable $M_R$ implies a $\approx_\rho1$ fine refinement. Each retained parent still carries its entering normalized fine family and density. Denote the retained families and shades by $\tubes_\rho,\tubes_1,Y_1$. The factors give both asserted Wolff tests with subpower errors and
\begin{equation}\label{lotsOfUinWAppliedToTRho}
\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1} \quad (Z\in\mathcal Z).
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

[b0606]
Our goal is to show that Conclusion (A) of Proposition \ref{refinedInductionOnScaleProp} holds, provided $\alpha>0$ is chosen appropriately.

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

[b0613]
\noindent{\bf Step 4.}
By dyadic pigeonholing we can find a number $\mu_{\operatorname{fine}}$ and a $\approx_\delta 1$ refinement of $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, we have
\[
\#\big((\tubes_1[T_\rho])_{Y_1}(x)\big) \sim \mu_{\operatorname{fine}}.
\]
We can choose these refinements so it continues to be the case that $(\tubes_1^{T_\rho}, Y_1^{T_\rho})_{\delta/\rho}$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense and $\FS(\tubes_1^{T_\rho})\lessapprox_\delta\delta^{-\eps_1}$ for each $T_\rho\in\tubes_\rho$ (recall that we still have $\CKT(\tubes_1^{T_\rho})\leq\delta^{-\eta}$).

[b0614]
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

[b0615]
\medskip

[b0616]
\noindent{\bf Step 5.}
In previous applications of induction on scale, the estimate \eqref{upperBdMuFine} would be paired with a multiplicity estimate on the tubes in $\tubes_\rho$. Our innovation, however, is to pair the estimate \eqref{upperBdMuFine} with a multiplicity estimate on $\mathcal{G}$.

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

[b0622]
\noindent{\bf Step 6.}
At this point, we have estimated the quantities $\mu_{\operatorname{fine}}$ and $\mu_{\operatorname{medium}}$. The former allows us to control the number of $\delta$ tubes that contribute to (a specific point in) a grain, while the latter allows us to control the number of grains that contribute to (a specific point in) a $\theta$ tube.

[b0623]
It remains to place a dense shading on $\tubes_\theta$ and obtain a corresponding multiplicity estimate for the number of $\theta$ tubes that contribute to (a specific point in) $\RR^3$.  After dyadic pigeonholing, we can refine $(\tubes_1,Y_1)_\delta$ and $\tubes_\rho$ so that for each $T_\theta\in\tubes_\theta$ and each $x\in\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)$, we have that $|B(x,\theta)\cap\bigcup_{T\in\tubes_1[T_\theta]}Y(T)|$ has roughly the same volume. Let $Y(T_\theta)=T_\theta\cap N_\theta\big(\bigcup_{T\in\tubes_1[T_\theta]}Y_1(T)\big);$ then $(\tubes_\theta,Y)_\theta$ is $\gtrapprox_\delta \delta^{\eps_1}$ dense. After further pigeonholing we can find a number $\mu_{\operatorname{coarse}}$ so that
\[
\# (\tubes_\theta)_Y(x) \sim\mu_{\operatorname{coarse}}\quad\textrm{for each}\ x\in\bigcup_{T_\theta\in\tubes_\theta}Y(T_\theta).
\]

[b0624]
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

[b0625]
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


## Obligations

### O-proof:new:assigned-convex-factoring

Is the proof of the new unit `new:assigned-convex-factoring` (operation above) a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-patch:tubeTricotProp

Is the proof of `tubeTricotProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:refinedInductionOnScaleProp

Is the proof of `refinedInductionOnScaleProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:weighted-slab-selection

Is the proof of the new unit `new:weighted-slab-selection` (operation above) a complete and correct proof of its statement?

### O-proof:new:nested-slab-factors

Is the proof of the new unit `new:nested-slab-factors` (operation above) a complete and correct proof of its statement?

### O-proof:new:positive-slice-containment

Is the proof of the new unit `new:positive-slice-containment` (operation above) a complete and correct proof of its statement?

### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ad90cdf22739abc41 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ad90cdf22739abc41]
\label{factoringConvexSetsProp}
Fix $D\ge1$. A nonempty family $\mathcal U$ of convex bodies of comparable volume $v$ and inradius at least $\delta$ in a fixed ball, of polynomial population in $1/\delta$, has a subpower refinement $\mathcal U'$ and a balanced partitioning cover $\mathcal W$ by congruent rectangular boxes in a fixed ball, with subpower errors. It satisfies:
\begin{enumerate}[i)]
\item Each retained body is in only its assigned $D$-dilate.
\item Every box has load $\gtrapprox_\delta\CKT(\mathcal U')|W|/v$.
\item The cover factors from above for the Katz--Tao convex test and from below for the Frostman convex test.
\end{enumerate}
For unit tubes in a centered $1/100$-tube whose unit segments are centered at their nearest axis points to the origin, the boxes have length two, dyadic short sides at most one, and lie in a fixed concentric dilation of any containing tube. Without padded uniqueness, for tubes in the unit ball with $\CFC=1$ the ball may be the sole factor, and when $\CKT=1$ the tubes may be the factors. The output factors can be made essentially distinct. For the regular John-box choice and a prescribed convex container holding the input bodies, the factors may be intersected with it, remaining comparable to the stated boxes and preserving the associated estimates and assigned loads.

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ad90cdf22739abc41 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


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


### O-ref:ellipsoidLem@b0107

The kept passage below (block b0107 of `frame:4.3`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block a58138387cf7ff99c of `new:positive-slice-containment`. Does the passage still hold, read with the new text in place of the old?

Old text of `ellipsoidLem`:

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

New text of `ellipsoidLem`:

[NEW a58138387cf7ff99c]
\label{ellipsoidLem}
Let $U\subset\RR^n$ be convex with $0<|U|<\infty$, let $H$ be a hyperplane, and let $s>0$. If $|U\cap N_s(H)|=t|U|$ for $t>0$, then $U\subset N_{C_ns/t}(H)$.

Kept passage:

[b0107]
Combining Lemma \ref{ellipsoidLem} with a Cordoba-style $L^2$ argument, we obtain the following.


### O-ref:findingSlabsLem@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`. That label was defined by text this entry removes and is now defined by the new block a87104921537849df of `new:weighted-slab-selection`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingSlabsLem`:

[REMOVED b0108]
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

New text of `findingSlabsLem`:

[NEW a87104921537849df]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of convex bodies in the unit ball, of volumes at least $v>0$, each with density at least $\lambda>0$. Put $L=1+\log(2+\#\mathcal U/v)$. There is a partitioning cover of a refinement by slabs $S_i=N_{s_i}(H_i)$ with $s_i\leq1$. Each retained body has shade density at least $\lambda/2$, and the group shade unions are disjoint. The retained body volume is $\gtrsim_n\lambda L^{-2}\sum_U|U|$. The fraction of group body volume contained wholly in any width-$u$ strip is $O_n(u/s_i)$.

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:ellipsoidLem@b0130

The kept passage below (block b0130 of `frostmanSlabTransitiveUnderCovers`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block a58138387cf7ff99c of `new:positive-slice-containment`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `ellipsoidLem`: printed under the first obligation for this label.)

Kept passage:

[b0130]
On the other hand, by Lemma \ref{ellipsoidLem} we have
\begin{equation}\label{controlNumberVWithThetaIntersection}
\begin{split}
\#\{V\in\mathcal{V}\colon |V\cap S|\sim t|V|\} & \leq \#\{V\in\mathcal{V}\colon V\subset N_{K_n s/t}(H) \}\\
&\lesssim \FS(\mathcal{V})|B(0,1)\cap N_{K_n s/t}(H)|(\#\mathcal{V})\\
& \lesssim t^{-1}\FS(\mathcal{V})|S|(\#\mathcal{V}),
\end{split}
\end{equation}
where the final inequality used \eqref{linearGrowthInTheta}.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ad90cdf22739abc41 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:factoringConvexSetsProp@b0138

The kept passage below (block b0138 of `aLLbProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ad90cdf22739abc41 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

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


### O-ref:cordobaLem@b0229

The kept passage below (block b0229 of `aLLbProp`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

Old text of `cordobaLem`:

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}

New text of `cordobaLem`:

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Kept passage:

[b0229]
Our next task is to show that $(\mathcal{W}_1,\tilde Y_1)_{a\times b\times 1}$ is $\delta^{O(\eta)}$ dense. The argument is shown in Figure \ref{thinTubesFatTubesBoxFig}. Fix $W\in\mathcal{W}$. Since $(\tubes_1^W,Y_1^W)$ is $\gtrapprox \delta^{O(\eta)}$ dense, we can select a refinement so that each $T\in\tubes_1[W]$ satisfies $|Y_1(T)|\gtrapprox\delta^{O(\eta)}|T|$. After pigeonholing, we can select a set $\tubes_a$ of essentially distinct $a$-tubes that form a $\approx_\delta 1$ balanced cover of $\tubes_1[W]$. Since $(\tubes_1^W,Y_1^W)$ satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$, we have that $\tubes_a$  satisfies the Frostman Convex Wolff axioms with error $\lessapprox_\delta \delta^{-O(\eta)}$. The shading $Y_a(T_a)=T_a\cap N_a\big(\bigcup_{T\in\tubes[W]}Y_1(T)\big)$ is $\approx_\delta \delta^{O(\eta)}$ dense. Applying Lemma \ref{cordobaLem} to $(\tubes_a^W, Y_a^W)_{a/b\times 1\times 1}$ and then undoing the scaling $\phi_W$, we conclude that
\[
\Big| W \cap N_a\Big(\bigcup_{T\in\tubes_1[W]}Y_1(T)\Big)\Big| \geq \Big|\bigcup_{T_a\in\tubes_a}Y_a(T_a)\Big|\gtrapprox_\delta\delta^{O(\eta)}|W|.
\]


### O-ref:cordobaEstimate@b0159

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaEstimate`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

Old text of `cordobaEstimate`:

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}

New text of `cordobaEstimate`:

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

Kept passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-ref:cordobaLem@b0159

The kept passage below (block b0159 of `frame:5.1`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

Kept passage:

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}


### O-ref:cordobaLem@b0177

The kept passage below (block b0177 of `OnePrismWithTangentPlanes`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

Kept passage:

[b0177]
Applying Lemma \ref{cordobaLem} (a Cordoba-type $L^2$ argument for slabs), we conclude that
\[
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big|\gtrapprox_a\lambda^2(\#\mathcal{S})|S| \gtrapprox_a \lambda^2\big(\lambda \frac{b\theta}{a}\big)\big(\frac{a}{b\theta}\big) = \lambda^3.
\]
To conclude the proof, we verify that
\begin{equation}
\begin{split}
\Big|N_{b \theta}\big(P_0 \cap B(x,b')\big) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big|
&\geq \Big|N_{b \theta}\big(P_0 \cap B(x,b')\big)\cap\bigcup_{y\in E'}Y(P_y)\Big|\\
&\geq (b\theta)(b')^2 \Big|\phi_Q\Big(B(x,b')\cap\bigcup_{y\in E'}Y(P_y)\Big)\Big|\\
&\geq (b\theta)(b')^2 \Big|\phi_Q\Big(B(x,b')\cap\bigcup_{i=1}^N Y(P_{y_i})\Big)\Big|\\
&\geq (b\theta)(b')^2 \Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrapprox_a \lambda^3 (b\theta)(b')^2.\qedhere
\end{split}
\end{equation}
This establishes \eqref{localizedNBThetaNbhdBd}, as desired.
\end{proof}


### O-ref:slabWolffFactoring@b0188

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block aa9aef316e787d378 of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW aa9aef316e787d378]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Let $\hat{\mathcal P}$ be the pulled-back enclosures, of sides $a',b',1$ and volume $\sim vr^2$, each containing its assigned load. The packing below gives
\begin{equation}\label{needToControlPInsideHatP}h_W\lesssim (D|\hat P|/p)^2.\end{equation}

Kept passage:

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


### O-ref:WMuchSmallerThanTauDeltaI@b0306

The kept passage below (block b0306 of `tubeTricotProp`) refers to `WMuchSmallerThanTauDeltaI`. That label was defined by text this entry removes and is now defined by the new block a943182bd4a170484 of `tubeTricotProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `WMuchSmallerThanTauDeltaI`:

[REMOVED b0297]
Define
\[
\mathcal{W}=\bigsqcup_{T_{\delta_i}\in\tubes_{\delta_i}}\phi_{T_{\delta_i}}^{-1}\big(\mathcal{W}_{T_{\delta_i}}\big).
\]
Then $\mathcal{W}$ is a collection of convex sets, each of which is comparable to a $a\times b\times 1$ prism. Recall that since $\tubes$ failed stage $i$, we have that the prisms in $\mathcal{W}$ are substantially smaller than the tubes in $\tubes_{\delta_i}$; specifically, we have
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim \delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

New text of `WMuchSmallerThanTauDeltaI`:

[NEW a943182bd4a170484]
A half-overlap of clipped factors has diameter $\gtrsim1$ by their short-side cross sections, forcing their parents' slope and intercept phases within $O(\delta_i)$. Near-parent conflicts have bounded degree by essential distinctness and phase packing. Keep one color by fine count. Factors in a common parent are already essentially distinct by factoring. The physical union $\mathcal W$ is therefore essentially distinct, and the failed volume test gives
\begin{equation}\label{WMuchSmallerThanTauDeltaI}
|W|\lesssim\delta^{\zeta_1/2}|T_{\delta_i}|.
\end{equation}

Kept passage:

[b0306]
At this point, we have correctly identified the scale $\tau$ from Conclusion (B) of Proposition \ref{tubeTricotProp}. What about the scale $\rho$? One candidate is $\delta_i$; by \eqref{WMuchSmallerThanTauDeltaI} we have $\tau\lesssim \delta^{\zeta_1/4-2\zeta_2/100}\delta_i\leq \delta^{\zeta_1/5}\delta_i$, as specified in Conclusion (B).


### O-ref:factoringConvexSetsProp@b0278

The kept passage below (block b0278 of `weakerPropEquivDE`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ad90cdf22739abc41 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:slabWolffFactoring@b0375

The kept passage below (block b0375 of `bigVolOrFactorFrostmanSlabLem`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block afd721322f087ca57 of `new:nested-slab-factors`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.


### O-ref:cordobaLem@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `cordobaLem`. That label was defined by text this entry removes and is now defined by the new block a78ee87fdd71f324f of `new:cordoba-slab-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `cordobaLem`: printed under the first obligation for this label.)

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### O-ref:factoringConvexSetsProp@b0527

The kept passage below (block b0527 of `WiderGrainsSmallCKT`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block ad90cdf22739abc41 of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,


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

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}

`isolatePrismsBroad` is defined in block b0191 of `isolatePrismsBroad` (Lemma 5.15), statement:

[b0191]
\begin{lem}\label{isolatePrismsBroad}
For all $\eps>0$, there exists $\eta,c>0$ so that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^\eta$ dense. Then there exists a refinement $(\mathcal{P}',Y')_{a\times b\times 1}$ with $\sum_{P'\in\mathcal{P}'}|Y'(P')|\gtrapprox_a a^\eps\sum_{P\in\mathcal{P}}|P|$ and cover $\mathcal{W}$ of $\mathcal{P}'$ by congruent convex sets, such that the following holds.
\begin{itemize}
	\item[(A)] The shading $Y'$ is regular, in the sense of Definition \ref{regularShading}.
	\item[(B)] $\mathcal{W}$ is a $\approx_a 1$ balanced cover of $\mathcal{P}'$, and factors $\mathcal{P}'$ from below with respect to the Frostman Slab Wolff axioms, with error $a^{-\eps}$.
	\item[(C)] All of the convex sets in $\bigcup_{W\in\mathcal{W}}\mathcal{P}^{\prime W}$ have the same dimensions up to a multiplicative factor of 2, i.e.~each one is comparable (after a suitable rigid transformation) to a common convex set $\tilde P$ (see Remark \ref{failureToBeCongrudentAfterRescaling} below).
	\item[(D)] For each $W\in\mathcal{W}$, the sets $\mathcal{P}^{\prime W}$ and their associated shading satisfy $\theta_{\operatorname{min}}\geq a^\eps$, in the sense of Definition \ref{thetaMinDefn}.
	\item[(E)] The sets $\bigcup_{P'\in\mathcal{P}'[W]}Y'(P)$, $W\in\mathcal{W}$ are pairwise disjoint.
\end{itemize}
\end{lem}

## Statements the kept paragraphs of the patched proofs cite

`aLLbProp`, block b0138 of `aLLbProp` (Proposition 5.1):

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

`prismsWithTangentPlanes`, block b0181 of `prismsWithTangentPlanes` (Corollary 5.13):

[b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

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

`PropALLbPropGen`, block b0141 of `PropALLbPropGen` (Proposition 5.2):

[b0141]
\begin{prop}\label{PropALLbPropGen}
Let $\omega>0,\ 0<\sigma\leq 2/3$, and suppose $\cE(\sigma,\omega)$ is true. Then for all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $0<\delta\leq\rho\leq a\leq b\leq 1$. Let $(\tubes,Y)_{\delta}$ be $\delta^{\eta}$ dense and let $\tubes_\rho$ be a $\delta^{-\eta}$ balanced cover of $\tubes$. Let $\mathcal{W}$ be a $\delta^{-\eta}$ balanced cover of $\tubes_\rho$ consisting of congruent copies of an $a\times b\times 2$ prism.

Suppose that $\tubes_\rho$ factors $\tubes$ from below with respect to the Frostman Slab Wolff Axioms with error $\ell'$. Suppose that $\mathcal{W}$ factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff axioms and from below with respect to the Frostman Convex Wolff axioms, both with error $\delta^{-\eta}$. Then
\begin{equation}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{\omega+\eps}\Big(\frac{b}{a}\Big)^{\omega} m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell \ell' (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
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
