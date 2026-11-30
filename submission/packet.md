# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Independent planar exits and grain radius
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 6b4425b9888d04cfbba6b1e51567cb616b3cecbc587121f8f992fe029d6b4ed6 (depth 3), 3265 lines, 61 pages
- resulting state: 1aa1770be85ae78bbe5c609ba232f54960d4f4e4c738506a209ebe3d10bdc3fb (depth 4), 2970 lines, 55 pages
- cut: 295 lines (an entry must cut at least 54, one page)
- obligations: 8

## Operations

### Operation 1: remove `LemEiContainedInPlaneRescaled` (Corollary A.7)

Submitter's reason (a hint, never evidence): Independent rescaled planar proof.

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


### Operation 2: add `new:local-planar-exits` (Corollary N4.1)

Submitter's reason (a hint, never evidence): Broad pairs and true exits.

New corollary, label `LemEiContainedInPlaneRescaled`, printed as Corollary N4.1.

[NEW aaa6804d062a9210b]
\label{LemEiContainedInPlaneRescaled}
Given $\eps,\beta>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. There are nested prisms of dimensions comparable to $\delta,c,c$ and $\delta,r,r$. The inner prism lies in the $h/2$-ball about a retained point and contains subshades retaining $\gtrsim\delta^\eps$ of the incidence and mass $\gtrsim\nu\delta^{1+\eps}c^2$. Each retained tube exits the inner prism through its long ends, with the projected axial choice of Remark \ref{remarkLongEndsExitSquareGrain} when the contributing directions have axial speed bounded below.

[NEW aa9d558e907569499]
Scale the ball to radius one and put $\tau=\delta/r$, $p=\delta^{2\eta}$ and $n=\#\tubes$. The incidence is at least $pn\tau^2$, broadness error is at most $p^{-1}$, and the union $V$ has measure at most $p^{-1}\tau$.

[NEW ab8d9cd16c538dae0]
If $\tau\geq p^{C_\beta'}$, keep a phase cell of mesh $\tau$ in fixed slope and intercept charts by incidence. Its axes stay within $O(\tau)$ of one plane on the ball. The $O(\tau^{-4})$ cells and $n\ge p\nu$ give this cell mass $\gtrsim p^{O_\beta(1)}n\tau^2\gtrsim p^{O_\beta(1)}\nu\tau$.

[NEW a620cafc5ba42b988]
Use acute axis angles and the broadness bound on two antipodal caps. For smaller $\tau$ set $s=p^{3/\beta}$ and $q=p^2s$. Hairs of retained volume at least $p\tau^2/2$ carry half the mass. Broadness gives at least $c p\nu$ transverse stems of angle $\geq s$ per hair point. Average integrated intersections over stems. One stem meets $\gtrsim \nu sp^2/\tau$ hairs, since each pair overlaps by $O(\tau^3/s)$. Each hair loses at most $O(\tau^2(q+\tau)/s)$ inside distance $q$ of the stem axis. Thus its outside brush has incidence $I\gtrsim\nu sp^3\tau$, and $\nu\lesssim n\tau/(sp^2)$.

[NEW a6774ad177999b15d]
Round the azimuth of the stem--hair planes modulo $\pi$ to a mesh of width $\tau$. Each hair is within $O(\tau)$ of its rounded plane in the bounded chart. If two hairs meet outside distance $q$ of the stem, their labels differ by $O(1/q)$ mesh units. For largest bin size $n_*$ there are $O(nn_*/q)$ such pairs. By broadness, pairs below angle $\vartheta=p^{C_\beta''}$ contribute $O(p^{-1}\vartheta^\beta\nu I)<I^2/(2|V|)$ to the brush's second moment for large $C_\beta''<C_\beta'$. The other pairs cost $O(\tau^3/\vartheta)$ each. Cauchy--Schwarz gives $n_*\gtrsim q\vartheta I^2/(n\tau^3|V|)\gtrsim p^{O_\beta(1)}n$, since $n\lesssim p^{-2}\nu/\tau$. The winning bin has mass $\gtrsim p^{O_\beta(1)}n\tau^2$ in one $O(\tau)$ slab. The mass is $\gtrsim p^{O_\beta(1)}\nu\tau$ by the upper bound on $\nu$.

[NEW a6e602899f76ca5c4]
Retain one fixed small direction cap by incidence. Rotate the slab plane by $O(\tau)$ to contain one selected line direction $v$, preserving its thin containment on the bounded chart. Use $e=v$ or the stated parent-axis projection. The cap and projection hypothesis give bounded-below axial speed. In physical coordinates tile the planar coordinates in $c$-cells and choose a cell by incidence, retaining $\gtrsim(c/r)^2$ of the mass. Use a fixed enlargement of the cell with thickness $O(\delta)$ in the plane normal, taking its two axial faces at distance $O(c)$ from the retained points. The axis crossings at these faces cost $O(c)$ in axial distance, within the true endpoint clearance, and lie in the slab and transverse widths by the slope bound. Keep $C\delta$ transverse clearance at both crossings for the full tube section. The whole prism lies within $h/2$ of a retained point by the choice of $C_0$. For the parent-axis option the other in-plane axis is transverse to the parent, so transverse contraction preserves these as the long-end faces. Scaling the two incidence bounds and using $c/r\gtrsim\delta^\eta$ gives the conclusion. Enlarge its planar sides to scale $r$.


### Operation 3: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Use the captured-mass radius.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 4: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Apply the local planar exit result.

Removed by this operation (10 blocks):

[REMOVED b0747]
After dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\sim(\log 1/\delta)^{-1}$ refinement, we may suppose there exists a number $\mu\geq 1$ so that $\#\tubes_Y(x)\in[\mu,2\mu)$ for every $x\in\bigcup_{T\in\tubes}Y(T)$; we still have that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$.

[REMOVED b0748]
Apply Lemma \ref{grainsDecompBroad} to $(\tubes,Y)_\delta$ with $\eps_1$ in place of $\eps$ and $\beta$ as above; we can do this, provided we select $\eta>0$ sufficiently small depending on $\eps_1$ and $\beta$. Let $K_1, N$, $(\tubes_1,Y_1)_\delta$, and $E_1,\ldots,E_N$ be the output of that lemma. In particular, $(\tubes_1,Y_1)$ is broad with error $K_1 \delta^{-\eps_1}$. Note that by Item (a), we have
\begin{equation}\label{lowerBdOnR}
r \geq K_1^{-2}\delta^{2\eps_1}(\delta \#\tubes)^{-1}  \mu.
\end{equation}

[REMOVED b0749]
Let $I_1$ denote the set of indices in $\{1,\ldots,N\}$ for which
\[
\#\{T\in\tubes_1 \colon Y_1(T)\cap E_i\neq\emptyset\} \leq 2  N^{-1}r^{-1}(\#\tubes),
\]
and let $I_2$ denote the remaining indices. For each $T\in\tubes_1$, there are at most $(100 r)^{-1}$ sets $E_i$ for which $Y_1(T)\cap E_i\neq\emptyset$. Thus

[REMOVED b0750]
\[
\#I_2 \leq \Big(  2N^{-1}r^{-1}(\#\tubes)\Big)^{-1}\sum_{T\in\tubes}\#\big(i\colon Y_1(T)\cap E_i\neq\emptyset \big)\leq N/2.
\]
We conclude that $\#I_1\geq N/2$. For each $i\in I_1$, define
\[
\tubes^{(i)} = \{T\in\tubes\colon Y_1(T)\cap E_i\neq\emptyset\}.
\]
We have
\begin{equation*}
\begin{split}
\sum_{T\in\tubes^{(i)}}|Y_1(T)\cap E_i|
& \geq K_1^{-1}\delta^{\eps_1} \mu|E_i|\\
&\geq \mu K_1^{-2}\delta^{2\eps_1} N^{-1} \Big| \bigcup_{T\in\tubes}Y(T)\Big|\\
&\geq K_1^{-1}N^{-1}\delta^{2\eps_1+\eta} (|T| \#\tubes)\\
&\geq K_1^{-2}\delta^{2\eps_1+\eta}N^{-1}(N  r/2)(|T| \# \tubes^{(i)})\\
& \geq K_1^{-3}\delta^{3\eps_1+\eta}(\delta^2 r)(\#\tubes^{(i)}).
\end{split}
\end{equation*}
In the above, the first inequality used  Conclusion (c) of Lemma \ref{grainsDecompBroad}; the second inequality used \eqref{upperLowerBdVolumeEi}; the third inequality used the fact that $(\tubes,Y)_\delta$ is $\delta^\eta$ dense, and $\#\tubes_Y(x)\sim\mu$ for each $x\in\bigcup Y(T)$; and the fourth inequality used the fact that $i\in I_1$.

[REMOVED b0751]
\medskip

[REMOVED b0752]
\noindent {\bf Step 2}.
By \eqref{upperLowerBdVolumeEi} we have $|E_i|\leq K \delta \big(\operatorname{diam}(E_i)\big)^2$, and by Conclusion (b) of Lemma \ref{grainsDecompBroad}, $\diam(E_i)\leq 2r$. Let $B_i$ be a ball of radius $r$ that contains $E_i$. For each $T\in\tubes^{(i)}$ define $Y^{(i)}(T) = Y_1(T) \cap E_i \subset B_i$. If $\delta_0$ and $\eps_1$ are chosen sufficiently small depending on $\eps_2$ and $\beta$, then   by Step 1,  $(\tubes^{(i)},Y^{(i)})_\delta$ satisfies the hypotheses of Corollary~\ref{LemEiContainedInPlaneRescaled}. Applying this Corollary, we obtain a set $G_i$ comparable to a $\delta\times r\times r$ prism; a number $\mu_i$; a set $\tubes^{(i)\prime}\subset\tubes^{(i)}$; and a sub-shading $Y^{(i)\prime}(T)\subset Y^{(i)}(T),\ T\in\tubes^{(i)\prime}$, so that the following holds:
\begin{itemize}
	\item Each $T\in\tubes^{(i)\prime}$ intersects $G_i$ and exits $G_i$ through its long ends, in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
	\item
\[
\sum_{T\in \tubes^{(i)\prime}}|Y^{(i)\prime}(T)| \geq \kappa_2 \delta^{\eps_2}\sum_{T\in\tubes^{(i)}}|Y^{(i)}(T)|.
\]
\item
\[
\Big| \bigcup_{T\in \tubes^{(i)\prime}}Y^{(i)\prime}(T)\Big| \geq \kappa_2 \delta^{1+\eps_2}r^2\gtrsim \kappa_2\delta^{\eps_2}|G_i|.
\]
\item For each $x\in \bigcup_{T\in \tubes^{(i)\prime}}Y^{(i)\prime}(T)$ we have $\#\tubes^{(i)\prime}_{Y^{(i)\prime}}(x)\sim\mu_i.$
\end{itemize}

[REMOVED b0753]
After dyadic pigeonholing, we can select a number $\mu'$ and a set of indices $I_1'\subset I_1$ so that $\mu_i\sim\mu'$ for each $i\in I_1'$. We will choose $\mu'$ in such a way that if we define  $\mathcal{G} = \{G_i\colon i\in I_1'\}$, define the shading
\[
Y(G_i) = \bigcup_{T\in \tubes^{(i)\prime}} Y^{(i)\prime}(T),
\]
and define the shading
\[
Y_2(T)=Y_1(T) \cap \bigcup_G Y(G),
\]
where the union is taken over those $G\in\mathcal{G}$ for which $T\in \tubes^{(i)\prime}$, then $(\tubes_1,Y_2)_\delta$ is a $\gtrapprox_\delta\delta^{\eps_2}$ refinement of $(\tubes_1,Y_1)_\delta$, and thus a $\gtrapprox_{\delta}\delta^{\eps_1+\eps_2}$ refinement of $(\tubes,Y)_\delta$.

[REMOVED b0754]
Note that for each $G_i\in\mathcal{G}$, we have $Y(G_i)\subset G_i\cap E_i$, and thus the sets $\{Y(G)\colon G\in\mathcal{G}\}$ are disjoint. Furthermore, $|Y_1(G)|\geq\kappa_2\delta^{\eps_2}|G_i|$, and thus $(\mathcal{G},Y)_{\delta\times r\times r}$ is $\kappa_2\delta^{\eps_2}$ dense.

[REMOVED b0755]
We have the following:
\begin{itemize}
\item[(i)] $\bigcup_{\tubes}Y_2(T) = \bigsqcup_{G\in\mathcal{G}}Y(G)$.
\item[(ii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
\item[(iii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $Y_2(T)\cap G \subset Y(G)$.
\end{itemize}
Item (iii) follows from the fact that if  $Y_2(T)\cap Y(G_i)\neq\emptyset$  for some $G_i\in\mathcal{G}$ (recall that $G_i$ is a prism associated to a set $E_i$), then there is a length-$r$ sub-tube $T^{(j)}\subset T$ so that $Y_2(T)\cap T^{(j)}\subset E_i\subset Y(G_i)$. Since the sub-tubes $\{T^{(j)}\}$ associated to $T$ are $100r$ separated, and $\operatorname{diam}(G)\leq 10r$, we conclude that $T^{(j)}$ is the only sub-tube from the above collection that intersects $G$.

[REMOVED b0756]
We conclude that $(\mathcal{G}, Y)_{\delta\times r\times r}$ is a robustly $\kappa_2\delta^{\eps_2}$-dense two-scale grains decomposition of $(\tubes_1,Y_2)_\delta$ wrt the single 1-tube $\{T_1\}$. Finally, the desired bound on $r$ is given by \eqref{lowerBdOnR}.
\end{proof}


### Operation 5: add `new:direct-grain-radius` (Lemma N4.2)

Submitter's reason (a hint, never evidence): Select a radius by retained labels.

New lemma, label `grainsDecompBroad`, printed as Lemma N4.2.

[NEW a80098fd13cdb3266]
\label{grainsDecompBroad}
For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in a ball of radius $r$ and
 \begin{equation}\label{upperLowerBdVolumeEi}
 |E_i|\leq K\delta(\operatorname{diam}E_i)^2 .
 \end{equation}
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.

[NEW a118192cee4503657]
Let $U$ be the shaded union, $n=\#\tubes$ and $M$ the incidence volume, so $M\sim\mu|U|\gtrsim\delta^{2+\eta}n$. Set $\eta=p>0$ with $(6+2/\beta)p<\eps$ and $p<\min(1/10,\beta/2)$. Apply Proposition \ref{grainsDecompProp} at loss $p$ to an open enlargement of $U$ in the ball with excess $<(4K_p)^{-1}\delta^p|U|$. For $H$ pieces put $r=\max(2\delta,H^{-1/3})\sim H^{-1/3}$ by thickness. At least half the pieces meet $U$ in volume $\gtrsim\delta^p|U|/H$. The total tube-piece count is $O(\delta^{-p}nH^{1/3})$, so one such piece meets $O(\delta^{-p}nH^{-2/3})$ tubes. Each occupied point supplies $\gtrsim\mu^2$ broad pairs at angle at least $\delta^{2p/\beta}$, each with overlap $O(\delta^{3-2p/\beta})$. Comparing the pair count times this overlap with $\mu^2\delta^p|U|/H$ gives $H^{1/3}\lesssim\delta^{1-(4+2/\beta)p}n/\mu$ using $M\sim\mu|U|\gtrsim\delta^{2+p}n$.

[NEW ad91801a3afc3e8ca]
Cut each piece on the same $r/100$ grid, giving $O(1)$ labels per piece. In a tube--cube pair let $m,j$ be its captured mass and label count. Its largest label has mass $\ge m/j$. The partition captures $\sum m\gtrsim\delta^p M$, with $m\lesssim\delta^2r$ and $\sum j\lesssim\delta^{-p}n/r$. By Cauchy--Schwarz the chosen labels retain $\gtrsim\delta^{4p}M$, since $(\sum m)^2\le(\sum m/j)(\sum mj)$ and $\sum mj\lesssim\delta^{-2p}M$. Keep one separated cube color by mass for $Ar$ separation of the segments.

[NEW aa000bd30198e9978]
Peel points below $c_1\delta^{4p}\mu$ and tube-part incidences below $\delta^{6p}\delta^2r$ until stable. Point losses total at most $c_1\delta^{4p}\mu|U|$. There are $O(n/r)$ labels since each tube meets $O(1/r)$ cubes and keeps one part per cube. Their deletions cost $O(\delta^{6p}\delta^2n)=O(\delta^{5p}M)$, so small $c_1$ preserves $\gtrsim\delta^{4p}M$. The two thresholds give broadness and (d).

[NEW ad74b350ab32d2c45]
For a part of diameter $D\ge\delta$, its points are $O(\delta)$ from the defining bounded-degree zero set in a ball of radius $O(D)$. Theorem \ref{WonkewThm} gives the bound in (b). For $D<\delta$, use $|E_i|\lesssim D^3$. Each part is in an $r$-ball by its defining cube.


### Operation 6: remove `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Replace by direct grain selection.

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


### Operation 7: remove `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): The rescaled proof is independent.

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


### Operation 8: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): The point-list cover supplies broadness.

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


### `GuthGrainsProp` (Proposition 7.15) after this entry, in full

[b0391]
\begin{prop}\label{GuthGrainsProp}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sim \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$;  and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{prop}

[b0746]
\begin{proof}[Proof of Proposition \ref{GuthGrainsProp}]
$\phantom{1}$\\
{\bf Step 1}.
Let $\delta_0, \eps_1,\eps_2$ be small numbers to be chosen below. We will select $\delta_0$ very small compared to $\eps_1$, $\eps_1$ very small compared to $\eps_{2}$, and $\eta,\kappa$ very small compared to $\eps_1$. These numbers depend on $\eps$ and $\beta$. We may suppose that $\delta\leq\delta_0$, or else the result is immediate provided we choose $\kappa$ sufficiently small so that $\kappa\delta^\eps(\delta\tubes)^{-1}\leq\delta$. In this case the set $\mathcal{G}$ consists of $\delta\times\delta\times\delta$ balls, and there is nothing to prove. Henceforth we shall assume that $\delta\leq\delta_0$.

[NEW a6fb7200cef716f36]
Use input tolerance $\eta/2$. Set $s=\delta^{2\eta}$. Discard shade points whose axis projections are within $s$ of their true endpoints, costing $O(s\delta^2\#\tubes)$. Discard points where less than half the original list remains, charging their remaining incidences to that loss. Broadness persists. Let $I$ be the axis segment of $T_1$ and $h=\delta^{C_\beta\eta}$ for large $C_\beta$. If $x$ is within $h$ of the boundary of $T_1$, its axis projection $a$ on any tube's segment satisfies $\operatorname{dist}(a,I)\geq1-h-\delta$. Both $a\pm sv$ lie in $T_1$ for its direction $v$. Convexity of the squared axial distance to $I$ and the transverse square identity give $s^2|v_\perp|^2\lesssim h+\delta$. Thus at such a point all directions lie in the two caps of radius $O(\sqrt{h+\delta}/s)$ around the parent axis, contradicting broadness for large $C_\beta$. Every shade point therefore has distance at least $h$ from the boundary and projects at least $h$ inside its true endpoints. Keep one dyadic level $[\mu,2\mu)$ of the surviving lists by incidence. Call the remaining shades $Y$ on the same tube set. Density is at least $\delta^\eta$ and broadness error at most $\delta^{-\eta}$, since the losses were logarithmic or constant.

[NEW ab4f186a6c4ce306f]
Apply Lemma \ref{grainsDecompBroad} at loss $\eps_1$ and large $A$, obtaining parts $E_i$ with radius $r$. On each part, restrict to the positive labels and apply Corollary \ref{LemEiContainedInPlaneRescaled} at loss $\eps_2/2$ with $\nu=2\mu$. The incidence floor gives its density and the retained lists give its multiplicity and broadness. Choose $\eps_1,C_\beta\eta$ below the corollary tolerance. Use its parent-axis choice in normalized parents, since slopes were $O(\rho)$ before transverse expansion. At bounded-below $\rho$, make the final prism in physical coordinates by constant comparability.

[NEW a12d2fe88188f1ea7]
In each output $G_i$ the retained mass is $\gtrsim\nu\delta^{1+\eps_2/2}c^2$, with $c=\min(r,h/C_0)$. The output is contained in $T_1$ by the interior margin and all retained tubes exit its long ends. Select one common dyadic fine multiplicity $\mu'$ on the union by incidence. Discard grains with less than a small reciprocal logarithmic fraction of their own plane mass remaining, losing at most half the selected incidence. For each surviving grain let $Y(G_i)$ be its retained local union and $Y_2(T)$ the union of selected fine subshades. Since each grain's multiplicity was $O(\nu)$ before the last restrictions, $|Y(G_i)|\gtrsim\delta^{\eps_2}|G_i|$. Altogether the retained incidence is $\gtrapprox_\delta\delta^{O(\eps_1+\eps_2)}$ of the input. The surviving grains $\mathcal G$ have disjoint shades in the respective $E_i$.

[NEW abf03f30da7fdedb1]
Meeting $Y(G_i)$ certifies a chosen exiting label. Its other segments miss $G_i$ by $Ar$ separation, so $Y_2(T)\cap G_i\subset Y(G_i)$. Half-volume overlap bounds the normal angle by $O(\delta/c)$ using the two thickness strips. Conflicting grains lie in a fixed dilate, and their disjoint dense shades bound the degree by $O(\delta^{-\eps_2})$. Retain one color by mass.

[NEW adb52f1e2abb5f005]
The retained mass and shrinking union give $\mu'\gtrapprox_\delta\delta^{O(\eps_1+\eps_2)}\mu$ and $\mu'\lesssim\mu$, so the broadness bound transfers. Each grain is inside $T_1$ with the verified incidence and density conditions. Finally $c\gtrsim hr\gtrapprox_\delta\delta^{\eps_1+C_\beta\eta}\mu'/(\delta\#\tubes)$, using Lemma \ref{grainsDecompBroad}. Choose $\eps_2,\eps_1,\eta$ sufficiently small for the claimed tolerances and radius bound.


## Obligations

### O-proof:new:local-planar-exits

Is the proof of the new unit `new:local-planar-exits` (operation above) a complete and correct proof of its statement?

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:direct-grain-radius

Is the proof of the new unit `new:direct-grain-radius` (operation above) a complete and correct proof of its statement?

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


### O-ref:grainsDecompBroad@b0736

The kept passage below (block b0736 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block a80098fd13cdb3266 of `new:direct-grain-radius`. Does the passage still hold, read with the new text in place of the old?

Old text of `grainsDecompBroad`:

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

New text of `grainsDecompBroad`:

[NEW a80098fd13cdb3266]
\label{grainsDecompBroad}
For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in a ball of radius $r$ and
 \begin{equation}\label{upperLowerBdVolumeEi}
 |E_i|\leq K\delta(\operatorname{diam}E_i)^2 .
 \end{equation}
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.

Kept passage:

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


### O-ref:LemEiContainedInPlaneRescaled@b0745

The kept passage below (block b0745 of `frame:A`) refers to `LemEiContainedInPlaneRescaled`. That label was defined by text this entry removes and is now defined by the new block aaa6804d062a9210b of `new:local-planar-exits`. Does the passage still hold, read with the new text in place of the old?

Old text of `LemEiContainedInPlaneRescaled`:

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

New text of `LemEiContainedInPlaneRescaled`:

[NEW aaa6804d062a9210b]
\label{LemEiContainedInPlaneRescaled}
Given $\eps,\beta>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. There are nested prisms of dimensions comparable to $\delta,c,c$ and $\delta,r,r$. The inner prism lies in the $h/2$-ball about a retained point and contains subshades retaining $\gtrsim\delta^\eps$ of the incidence and mass $\gtrsim\nu\delta^{1+\eps}c^2$. Each retained tube exits the inner prism through its long ends, with the projected axial choice of Remark \ref{remarkLongEndsExitSquareGrain} when the contributing directions have axial speed bounded below.

Kept passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-ref:grainsDecompBroad@b0745

The kept passage below (block b0745 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block a80098fd13cdb3266 of `new:direct-grain-radius`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecompBroad`: printed under the first obligation for this label.)

Kept passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


## Text the new blocks refer to

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

`grainsDecompProp` is defined in block b0713 of `grainsDecompProp` (Proposition A.4), statement:

[b0713]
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

`remarkLongEndsExitSquareGrain` is defined in block b0392 of `frame:7.3` (Section 7.3), fixed:

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}
