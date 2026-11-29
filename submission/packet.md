# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Local loads and slab tests
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state f5a157858c7fb57aedafe67c06ed83efb13866e8ff0b8a22887399f1d982f5ed (depth 4), 2646 lines, 49 pages
- resulting state: 1a16ee2ff14adf951b2db57db4348b0b8a8f38e478dc9d1878662e1d5e5e44e8 (depth 5), 2591 lines, 48 pages
- cut: 55 lines (an entry must cut at least 54, one page)
- obligations: 16

## Operations

### Operation 1: add `new:dyadic-heavy-direction-cubes` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Dyadic thresholds.

New lemma, label `findingGoodBroadness`, printed as Lemma N5.1.

[NEW abae6f5e99d98af89]
\label{findingGoodBroadness}
A finite nonempty direction multiset has selected lists broad inside their caps at scales $\geq\delta$ with constant error. The cap radius $\rho$ comes from a fixed $O(1+|\log\delta|)$-point mesh in $[\delta,1]$, and their centers are $100\rho$ separated. Each list contains $\gtrsim\rho^{\boldsymbol\beta}$ of the input, and together they retain a logarithmic fraction.

[NEW a64f3aec70e1ea01b]
In a small chart retaining fixed mass, remove a smallest dyadic cube of side $s\gtrsim\delta$ containing at least $cns^{\boldsymbol\beta}$ surviving entries, repeatedly until half the chart mass is removed, where $n$ is the input count and $c$ is fixed small. The root qualifies. Every strict descendant is below threshold, and a smaller cap meets $O(1)$ descendants of comparable side. For radii comparable to $s$ use the full list. Select a side by removed mass and a residue color. Use caps of radius $Cs$ with fixed $C$ for all charts, choosing the charts small enough and the residue spacing large enough for the stated radius and separation. For bounded-below $\delta$, use one unit cap from a fixed cover.


### Operation 2: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Use the common fixed radius mesh for direction multisets.

Removed by this operation (1 blocks):

[REMOVED a2ea1d0bbb6f77c92]
Use the empty cover for empty shades. At an occupied point let $n$ be its entering direction count with repetitions. In a fixed small chart capturing a constant fraction, repeatedly remove a smallest dyadic cube of side $s$ on the mesh stopped at $s\sim\delta$ containing at least $cns^{\boldsymbol\beta}$ of the surviving entries, until half that chart mass is removed. The chart root qualifies for small fixed $c$. Every strict descendant is below threshold, so a cap at radius $v\in[\delta,s]$ meets boundedly many comparable descendants and counts $O(nv^{\boldsymbol\beta})$ entries. This makes the removed list broad in its containing cap of radius $Cs\in[\delta,1]$, using its own total when $v\sim s$. For bounded-below $\delta$ use one cap from a fixed cover. Select a common cap radius $\rho$ and dyadic list count $[\nu,2\nu)$ by incidence, and retain a residue color of the cells by incidence so their caps at any point have centers $100\rho$ separated. Each list retains $\gtrsim\rho^{\boldsymbol\beta}n$ entries, so at most $O(\rho^{-\boldsymbol\beta})$ lists occur per point. Call the selected fine shades $Y_2$.


### Operation 3: add `new:unit-plane` (Lemma N5.2)

Submitter's reason (a hint, never evidence): Unit case.

New lemma, label `EiContainedInPlane`, printed as Lemma N5.2.

[NEW a670694a3429193c0]
\label{EiContainedInPlane}
At $r=1$ under the hypotheses of Corollary \ref{LemEiContainedInPlaneRescaled}, one $O(\delta)$ slab contains $\gtrsim\delta^\eps$ of the incident mass.

[NEW ac822b2f20cdf09f6]
Use the slab about the middle plane of the output prism.


### Operation 4: patch `EiffF` (Proposition 5.14)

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


### Operation 5: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Local loads

Removed by this operation (10 blocks):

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

[REMOVED aa7960f91f4522b8c]
Let $n_W=\#\mathcal P_1[W]$, $N=\#\mathcal P$ and $h\sim n_W/\#\tubes_W$. Inverse convex tests count these loads with bounded repetition, so $\tilde m\lesssim m|\hat P|/(h|P|)$. The slab containing $W$ gives $n_W\lesssim\ell N\sqrt{|W|}$. Set $\hat{\mathcal P}=\bigcup_W\hat{\mathcal P}_W$, of short sides $a',b'$. Below,
\begin{equation}\label{needToControlPInsideHatP}h\lesssim (D|\hat P|/|P|)^2.\end{equation}

[REMOVED aa99c28ef345d1148]
In the pullback of \eqref{volumeBdUnionTildeP} use $\#\tubes_W\sim n_W/h$, $3\sigma/2\le1$ and $n_W\sqrt h\lesssim D\ell N|\hat P|\sqrt{|W|}/|P|$. Its volume contribution is at least $a^{-\eps/4}(n_W/N)$ times \eqref{desiredIneqForPropEiffF}. Sum by disjointness and $\sum_Wn_W\gtrapprox_a a^{\eta_1}N$.


### Operation 6: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Relative slab counts

Removed by this operation (7 blocks):

[REMOVED b0373]
\begin{proof}[Proof of Lemma \ref{bigVolOrFactorFrostmanSlabLem}]
$\phantom{1}$\\
\noindent{\bf Step 1.}
We may suppose that $\rho\leq\delta^{\eps/10}$, or else Conclusion (B) follows by selecting a single $\rho$-tube that contains at least $\rho^4(\#\tubes)$ tubes from $\tubes$. We may also suppose that $\rho \geq \delta^{\eps/10}$, or else Conclusion (B) holds trivially by taking $\tubes'=\tubes$ and $\tubes_\rho'=\tubes_\rho$.

[REMOVED b0374]
By pigeonholing and replacing $\tubes_\rho$ by a subset $\tubes_{\rho,1}$, we can find a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ so that $\tubes_{\rho,1}$ is a balanced cover of $\tubes_1$, and furthermore each set $(\tubes_1^{T_\rho},Y^\rho)_{\delta/\rho}$ is $\gtrapprox_\delta\delta^{\eta}\gtrapprox_\rho\rho^{10\eta/\eps}$ dense.

[REMOVED b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.

[REMOVED b0376]
After further pigeonholing (which induces a further $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)$ and replaces $\tubes_{\rho,1}$ by a subset $\tubes_{\rho,2}$), we may suppose that the convex sets in $\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$ all have common dimensions (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$; call these dimensions $s\times t\times 1$. We may also suppose that the value of $\FS(\tubes_2^{T_\rho})$ is the same (up to a factor of 2) for all $T_\rho\in\tubes_{\rho,2}$, and that the mass $\sum_{T\in\tubes[T_\rho]}|Y_2(T)| $ is the same (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$.

[REMOVED b0377]
Let $\mathcal{W} = \bigcup_{T_\rho\in\tubes_\rho}\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$. To summarize, the situation is as follows:
\begin{itemize}
\item[(i)] We have $\sum_{T\in\tubes_2[T_\rho]}|Y_2(T)|\gtrapprox_\delta \delta^{\eps_1}\sum_{T\in\tubes[T_\rho]}|Y(T)|$ for each $T_\rho\in\tubes_{\rho,2}$.
\item[(ii)] We have a collection $\mathcal{W}$ of convex sets of dimensions $s\times t\times 1$, with $\tubes_2 \prec \mathcal{W} \prec \tubes_\rho$.
\item[(iii)] For each $T_\rho\in\tubes_{\rho,2}$, the sets $\bigcup_{\tubes_2[W]}Y_2(T),\ W\in\mathcal{W}[T_\rho]$ are disjoint.
\item[(iv)] For each $W\in\mathcal{W}$, we have $\FS(\tubes_2^W)\leq\delta^{-\eps_1}.$
\end{itemize}

[REMOVED ac491c79e2cdbb35c]
A positive parent slab of width $u$ has volume comparable to $u$ by the inner midpoint of its contained unit segment. In factor coordinates its width is $O(u\rho/s)$: the long axes differ by $O(\rho)$ and the transverse columns of the inverse parent normalization are $O(\rho)$. Averaging the factor tests by assigned count bounds the parent error by $O(\delta^{-\eps_1}\rho/s)$. Thus $s\ge\delta^{\eps/2}\rho$ gives (B) by balance and upward inheritance.

[REMOVED a70c1fc2310f2d7f3]
Otherwise (i) gives a point retaining $\gtrapprox_\delta\delta^{\eps_1}$ of its entering list. By (iii) it occurs in one factor, so the $O(t)$ direction cap and original broadness give $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Comparing with $s<\delta^{\eps/2}\rho$ gives
\begin{equation}\label{boundSvsT} s\le\delta^{\eps/400}t. \end{equation}


### Operation 7: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Relative slab counts

Removed by this operation (2 blocks):

[REMOVED b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[REMOVED b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.


### Operation 8: remove `equivDE` (Proposition 1.6)

Submitter's reason (a hint, never evidence): Only positive sigma enters the iteration.

Removed: the statement below and its 2 proof blocks (18 lines).

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}


### Operation 9: add `new:positive-sigma-equivalence` (Proposition N5.3)

Submitter's reason (a hint, never evidence): The iteration uses only positive sigma.

New proposition, label `equivDE`, printed as Proposition N5.3.

[NEW ad0efa00ae487b7c1]
\label{equivDE}
For $0<\sigma\le2/3$ and $\omega\ge0$ one has $\cE(\sigma,\omega)\Longleftrightarrow\cD(\sigma,\omega)$.

[NEW a2367b3e6ae7f34dc]
The implication $\cE\Rightarrow\cD$ follows by absorbing the two axiom errors in the loss. Suppose $\cD(\sigma,\omega)$ for $\sigma>0$. A single average shading gives $\cE(\sigma,2)$ by the tube case of Remark \ref{rmk: RHSF}. The infimum $w$ of admissible exponents for $\cE$ is attained, using an admissible exponent within half any prescribed loss. If $w>\omega$, choose $\omega<u<w$ and use $\cD(\sigma,u)$. Lemma \ref{weakerPropEquivDE} with $t=w-u$ and Proposition \ref{EiffF} improve $w$, a contradiction. This proves the desired implication.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW a8af2218ffc1fe400]
Use Lemma \ref{findingGoodBroadness} on each occupied point’s incident labels. Keep a common mesh radius $\rho$ and dyadic list size $[\nu,2\nu)$ by incidence, defining $Y_2$. There are $O(\rho^{-\boldsymbol\beta})$ lists per point by their lower counts. Use the empty cover for empty shades.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[a2945ec6be96f0999]
Through a point, each old cap meets only boundedly many parent lists, and each parent meets only boundedly many old caps, by angular separation and phase packing at radius $\rho$. Erase parent-point lists below $\lambda\nu$, where $\lambda$ is a sufficiently small subpower multiple of the cover refinement fraction of the entering $Y_2$ incidence. The charge per old cap is $O(\lambda\nu)$ against its $\gtrsim\nu$ incidences. Each surviving list therefore inherits the cap bounds with error $O(\lambda^{-1})$; inverse parent normalization sends a relative $v$ cap on these directions into a physical $O(\rho v)$ cap by the slope formula. The total count per point is $O(\rho^{-\boldsymbol\beta}\nu)$, so separation into lists of size at least $\lambda\nu$ gives the required number of active parents. Use the already selected balanced partitioning cover.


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

[NEW ad6f65d4ad85d0d3e]
In normalized $W$ take a separated net of the neighborhoods in \eqref{densityOfTildeBNbhd} and assign prisms to fixed dilates. Contract by a fixed factor, then extend about the closest axis points to the origin, giving radius-$c\tilde b$ unit tubes containing the contracted assignments. Angle and intercept packing permit bounded conflict coloring. Keep one color and dyadic load $h_W$, with $n_W\sim h_W\#\tubes_W$ labels. Their shades have density $\gtrsim a^{\eta_1}$.

[NEW ad901471e1d7be314]
Inverse convex tests count assignments, giving $\CKT(\tubes_W)\lesssim m|W||T|/(h_W|P|)$. Pull back capped strip widths, using balance and the volume of a positive slab comparable to its capped width, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. For small $\eta_1$ use $\TcE$ at loss $\eps/2$ when $\tilde b\le a^{\eps/5}$. Otherwise one shade of volume $\gtrsim a^{2\eps/5+\eta_1}$ suffices by the round population bound of Remarks \ref{rmk: RHSF} and \ref{discussionOfDRemark}. The scale term uses $\tilde b\gtrsim b$.

[NEW a30395bf99294850b]
Undo normalization, enclosing the resulting tubes by John boxes $\hat P\in\hat{\mathcal P}$ of volume $\sim |W||T|$ and sides $a'\gtrsim a,b'\gtrsim b,1$ by containment of their fine prisms. The slab test gives $n_W\lesssim\ell N|W|^{1/2}$ for $N=\#\mathcal P$, since $W$ lies in a strip of width $O(|W|^{1/2})$. Below we prove
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2 .
\end{equation}

[NEW aaae822cdedae7ff2]
Use the convex bound with exponent $3\sigma/2-1\le0$ and $\#\tubes_W\sim n_W/h_W$. In physical coordinates the bound is
\[
\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-3\sigma/2}n_W
\left(\frac{|W|^{1/2}|\hat P|}{n_W\sqrt{h_W}}\right)^\sigma .
\]
The parenthesis is $\gtrsim |P|/(D\ell N)$. Sum by parent disjointness and $\sum_W n_W\gtrapprox_a a^{\eta_1}N$ to obtain \ref{defnF}.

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

[NEW a85c3dfcd3b7dc645]
For bounded-below $\delta$ one average shade gives (A) by packing. Take $\eps\le1$. If $\rho>\delta^{\eps/10}$, select one parent by incidence, retaining $\gtrsim\rho^4$ by packing. Its original fine population is $\gtrsim\delta^\eta\rho^4\#\tubes$, so its relative slab error is $O(\delta^{-2\eta}\rho^{-4})$ by pulling back capped strip widths. If $\rho<\delta^{1-\eps/10}$, every positive relative slab has volume $\gtrsim(\delta/\rho)^2$. Both give (B), using upper slab inheritance by balance.

[NEW a78ddb6ffaceab920]
Otherwise put $d=\delta/\rho\le\delta^{\eps/10}$ and choose $\eps_1\le\eps\min(1,\boldsymbol\beta)/1600$ small for inflation. Before local factoring, join parents sharing a fine child. Sharing forces their phases to be $O(\rho)$-close by endpoint comparison, so packing bounds the degree. Keep a color by incidence, making the retained parent cover partitioning. Drop parents below fine density $\delta^{2\eta}$. Apply Proposition \ref{slabWolffFactoring} at scale comparable to $d$ and loss $\eps_1/3$ in each parent chart, where actual fine bodies have diameter $\sim1$ and inradius $\gtrsim d$ by the $O(\rho)$ angle bound. Choose common pulled-back John dimensions $s,t,1$ by incidence, retaining groups whole, and call the resulting partition factors $\mathcal W$. Their shade unions are disjoint inside each parent and each relative slab error is at most $\delta^{-\eps_1}$. The selection retains $\gtrapprox_\delta\delta^{\eps_1/3+2\eta}$ of the entering incidence. Choose one dyadic class of the fine loads by incidence. Write $(\tubes_2,Y_2)$ for this selection.

[NEW af39c9faaca1113fe]
In each retained parent, a positive slab of width $u$ has volume comparable to its capped width. Its image in factor coordinates has width $O(u\rho/s)$, since the long axes differ by $O(\rho)$ and the transverse scaling of the parent is $\rho^{-1}$. Averaging the factor bounds by assigned count gives relative slab error $O(\delta^{-\eps_1}\rho/s)$. If $s\ge\delta^{\eps/2}\rho$ this proves (B), the upper test following by balance. Otherwise some retained point keeps $\gtrapprox_\delta\delta^{\eps_1}$ of its parent list. All its retained labels are from one factor by disjointness, in a cap of width $O(t)$. Entering relative broadness forces $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$, hence
\begin{equation}\label{boundSvsT}s\le\delta^{\eps/400}t.\end{equation}

[b0385]
\medskip

[NEW a5f3658fea8ac4869]
Regularize $Y_2(T)$ by Lemma \ref{everySetHasARegularShadingLem}, obtaining $Y_3(T)$. In each parent discard point lists smaller than $c\delta^{3\eps_1/2}$ times their original lists in that parent, and discard tubes carrying less than $\delta^{3\eps_1/2+2\eta}|T|$ in the surviving lists. Repeat both deletions until stable. Point deletions cost at most $c\delta^{3\eps_1/2}$ times the original incidence, and tube deletions cost at most $\delta^{3\eps_1/2+2\eta}(\#\tubes)|T|$, so the retained mass is $\gtrapprox_\delta\delta^{\eps_1}$ times the input. Use the final labels for $\tubes_3=\tubes_4$ and write $Y_4$ for their surviving point lists. In the parent of a retained point list all its tubes belong to one $W$ by disjointness. Broadness of the entering list gives a partner at angle $\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$ for each retained tube at the point. Its regular shade is the original $Y_3$ on its retained label. Count and slab losses are powers $\delta^{O(\eps_1+\eta)}$, while the convex error decreases.

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


## Obligations

### O-proof:new:dyadic-heavy-direction-cubes

Is the proof of the new unit `new:dyadic-heavy-direction-cubes` (operation above) a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:unit-plane

Is the proof of the new unit `new:unit-plane` (operation above) a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:positive-sigma-equivalence

Is the proof of the new unit `new:positive-sigma-equivalence` (operation above) a complete and correct proof of its statement?

### O-ref:equivDE@b0033

The kept passage below (block b0033 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

Old text of `equivDE`:

[REMOVED b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

New text of `equivDE`:

[NEW ad0efa00ae487b7c1]
\label{equivDE}
For $0<\sigma\le2/3$ and $\omega\ge0$ one has $\cE(\sigma,\omega)\Longleftrightarrow\cD(\sigma,\omega)$.

Kept passage:

[b0033]
Propositions \ref{equivDE} and \ref{improvingProp} lead to a self-improving property for $\cE(\sigma,\omega)$ (or equivalently, for $\cD(\sigma,\omega)$). Since the collections of tubes in the definitions of $\cE$ and $\cD$ are essentially distinct and are contained in the unit ball, we always have $\#\tubes\lesssim\delta^{-4}$, and thus we can ``trade'' an improvement in $\omega$ for an improvement in $\sigma$. In particular, Proposition \ref{improvingProp} tells us that $\cE(\sigma,\omega)\implies\cD(\sigma-g(\sigma,\omega)/4,\omega)$.


### O-ref:equivDE@b0034

The kept passage below (block b0034 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0034]
By applying Propositions \ref{equivDE} and \ref{improvingProp}, we can upgrade an initial estimate $\cD(\sigma,\omega)$ to the improved estimate $\cD(\sigma-g(\sigma,\omega)/4,\omega)$. We can then iterate this process. In order to begin the iteration, we must prove that $\cD(\sigma,\omega)$ is true for some $\omega>0$ and $0\leq\sigma\leq 2/3$. In \cite{Wol95}, Wolff proved that every Kakeya set in $\RR^n$ has Hausdorff dimension at least $\frac{n+2}{2}$. In Appendix \ref{WolffHairbrushSec}, we will use a similar argument to show that $\cD(1/2,0)$ is true:


### O-ref:equivDE@b0036

The kept passage below (block b0036 of `frame:1.3`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block a30395bf99294850b of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED aa7960f91f4522b8c]
Let $n_W=\#\mathcal P_1[W]$, $N=\#\mathcal P$ and $h\sim n_W/\#\tubes_W$. Inverse convex tests count these loads with bounded repetition, so $\tilde m\lesssim m|\hat P|/(h|P|)$. The slab containing $W$ gives $n_W\lesssim\ell N\sqrt{|W|}$. Set $\hat{\mathcal P}=\bigcup_W\hat{\mathcal P}_W$, of short sides $a',b'$. Below,
\begin{equation}\label{needToControlPInsideHatP}h\lesssim (D|\hat P|/|P|)^2.\end{equation}

New text of `needToControlPInsideHatP`:

[NEW a30395bf99294850b]
Undo normalization, enclosing the resulting tubes by John boxes $\hat P\in\hat{\mathcal P}$ of volume $\sim |W||T|$ and sides $a'\gtrsim a,b'\gtrsim b,1$ by containment of their fine prisms. The slab test gives $n_W\lesssim\ell N|W|^{1/2}$ for $N=\#\mathcal P$, since $W$ lies in a strip of width $O(|W|^{1/2})$. Below we prove
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2 .
\end{equation}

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


### O-ref:equivDE@b0254

The kept passage below (block b0254 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0254]
Our goal in this section is to prove Proposition \ref{equivDE}. To do so, we will need a result from \cite{WZ23}, which (informally) says that if a set of $\delta$-tubes satisfies the Frostman Convex Wolff Axioms at many different scales, then the union of these tubes must have large volume. To state the result precisely, we recall Definition 2.12 from \cite{WZ23}.


### O-ref:equivDE@b0261

The kept passage below (block b0261 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.


### O-ref:equivDE@b0285

The kept passage below (block b0285 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.


### O-ref:equivDE@b0288

The kept passage below (block b0288 of `frame:6`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block af39c9faaca1113fe of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED a70c1fc2310f2d7f3]
Otherwise (i) gives a point retaining $\gtrapprox_\delta\delta^{\eps_1}$ of its entering list. By (iii) it occurs in one factor, so the $O(t)$ direction cap and original broadness give $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$. Comparing with $s<\delta^{\eps/2}\rho$ gives
\begin{equation}\label{boundSvsT} s\le\delta^{\eps/400}t. \end{equation}

New text of `boundSvsT`:

[NEW af39c9faaca1113fe]
In each retained parent, a positive slab of width $u$ has volume comparable to its capped width. Its image in factor coordinates has width $O(u\rho/s)$, since the long axes differ by $O(\rho)$ and the transverse scaling of the parent is $\rho^{-1}$. Averaging the factor bounds by assigned count gives relative slab error $O(\delta^{-\eps_1}\rho/s)$. If $s\ge\delta^{\eps/2}\rho$ this proves (B), the upper test following by balance. Otherwise some retained point keeps $\gtrapprox_\delta\delta^{\eps_1}$ of its parent list. All its retained labels are from one factor by disjointness, in a cap of width $O(t)$. Entering relative broadness forces $t\gtrapprox_\delta\delta^{2\eps_1/\boldsymbol\beta}\rho$, hence
\begin{equation}\label{boundSvsT}s\le\delta^{\eps/400}t.\end{equation}

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


### O-ref:equivDE@a1ec64bf25234269d

The kept passage below (block a1ec64bf25234269d of `new:complete-scale-closure`) refers to `equivDE`. That label was defined by text this entry removes and is now defined by the new block ad0efa00ae487b7c1 of `new:positive-sigma-equivalence`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `equivDE`: printed under the first obligation for this label.)

Kept passage:

[a1ec64bf25234269d]
The infimum $w$ of admissible $\cD$ exponents is attained by spending half each loss just above $w$. If $w>0$, Propositions \ref{equivDE} and \ref{improvingProp} contradict minimality. For loss $\eps$, choose $\sigma\le\eps/10$ and use \ref{equivDE} at $w=0$ with loss $\eps/2$. Use $\ell\lesssim\delta^{-2}$ and tube packing to get $m^{-3/2}\ell n\sqrt{|T|}\lesssim\delta^{-5}$, proving $\cE(0,0)$.


## Text the new blocks refer to

`EiffF` is defined in block b0184 of `EiffF` (Proposition 5.14), statement:

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`LemEiContainedInPlaneRescaled` is defined in block aaa6804d062a9210b of `new:local-planar-exits` (Corollary N4.1), statement:

[aaa6804d062a9210b]
\label{LemEiContainedInPlaneRescaled}
Given $\eps,\beta>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. There are nested prisms of dimensions comparable to $\delta,c,c$ and $\delta,r,r$. The inner prism lies in the $h/2$-ball about a retained point and contains subshades retaining $\gtrsim\delta^\eps$ of the incidence and mass $\gtrsim\nu\delta^{1+\eps}c^2$. Each retained tube exits the inner prism through its long ends, with the projected axial choice of Remark \ref{remarkLongEndsExitSquareGrain} when the contributing directions have axial speed bounded below.

`defnF` is defined in block b0146 of `frame:5` (Section 5), fixed:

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

`defnOfD` is defined in block b0146 of `frame:5` (Section 5), fixed:

(printed above)

`discussionOfDRemark` is defined in block b0148 of `frame:5` (Section 5), fixed:

[b0148]
\begin{rem}\label{discussionOfDRemark}
If $\mathcal{P}$ is non-empty, then by selecting $\rho=a$ we see that the quantity $D = D(\mathcal{P})$ from \eqref{defnOfD} is always $\gtrsim 1$. In general, $D$ can be as large as $(b/a)^{1/2}$: when $\rho=b$, it is possible for about $(b/a)^3$ essentially distinct $a\times b\times 1$ prisms to fit inside the $b$ tube $N_b(P)$. If this happens, then the RHS of \eqref{defnOfD} becomes $\frac{ab}{b^2}(b/a)^{3/2}=(b/a)^{1/2}$. However, there are several important situations where we can guarantee that $D$ has size roughly 1. We describe three of these below.
\end{rem}

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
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

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

`slabWolffFactoring` is defined in block a9d5536499f67bf34 of `new:nested-slab-factors` (Proposition N3.2), statement:

[a9d5536499f67bf34]
\label{slabWolffFactoring}
Given $\eps,d_0>0$, take $\eta>0$ sufficiently small. Let $\emptyset\ne\mathcal U$ consist of essentially distinct convex bodies in the three-dimensional unit ball, each of diameter at least $d_0$, containing a ball of radius $\delta$, and shaded with density at least $\delta^\eta$. There is a refinement $(\mathcal U',Y')$ retaining shaded volume $\gtrsim\delta^\eps(1+\log\#\mathcal U)^{-C}\sum_U|U|$ and a partitioning cover $\mathcal W$ with disjoint group shade unions and $\FS(\mathcal U'^W)\le\delta^{-\eps}$ for every $W$. If $\#\mathcal U\le\delta^{-O(1)}$, omit the logarithmic loss.

`weakerPropEquivDE` is defined in block b0262 of `weakerPropEquivDE` (Lemma 6.4), statement:

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

## Statements the kept paragraphs of the patched proofs cite

`inflateTubesToSlabsLem`, block b0247 of `inflateTubesToSlabsLem` (Lemma 5.17):

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}
