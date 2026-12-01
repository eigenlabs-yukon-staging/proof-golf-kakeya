# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Critical spatial profiles and projected grain parts
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 51d5ea6b24692276ae274a87d5e3f4b6f9c6627f2bcaee026ba571be976ba7e3 (depth 3), 2516 lines, 47 pages
- resulting state: 67b374f60d3a4560c6cc0c3bd510eb216c0b192cce55368c873e25fdfd45fc71 (depth 4), 2236 lines, 42 pages
- cut: 280 lines (an entry must cut at least 54, one page)
- obligations: 9

## Operations

### Operation 1: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Use a direct proof.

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


### Operation 2: remove `LemEiContainedInPlaneRescaled` (Corollary A.7)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 3: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 4: remove `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 5: add `new:planes` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Supply the stated result.

New lemma, label `LemEiContainedInPlaneRescaled`, printed as Lemma N4.1.

[NEW a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

[NEW a0fe63c93f8b1c93e]
For (i) scale the ball to unit radius. Write $\tau=\delta/r$, $p=\delta^{2\eta}$ and $n=\#\tubes$. The unit-chart incidence is at least $pn\tau^2$, point multiplicity lies in $[p\nu,\nu]$, broadness costs at most $p^{-1}$ and the union $V$ has volume at most $p^{-1}\tau$. We first find planar incidence $\gtrsim p^{C_\beta}\nu\tau$ without using endpoint clearance.

[NEW a1b32abcf2e771f36]
If $\tau\ge p^{C_\beta'}$, average over plane normals and offsets in the fixed ball. Each axis lies within $O(\tau)$ of the plane throughout the ball with probability $\gtrsim\tau^2$. This gives the required incidence since $n\ge p\nu$. Otherwise put $s=p^{3/\beta}$ and $q=p^2s$. Hairs of shade volume at least $p\tau^2/2$ carry half the incidence. Each shaded point of a hair has at least $cp\nu$ stems at acute angle $\ge s$ by broadness. Average the integrated intersections over stems. A stem meets $\gtrsim\nu sp^2/\tau$ of these hairs, using the overlap $O(\tau^3/s)$ of a transverse pair. Each loses at most $O(\tau^2(q+\tau)/s)$ shade within distance $q$ of the stem axis. The outside incidence $I$ is $\gtrsim\nu sp^3\tau$.

[NEW a4b87f2dbbf6be49b]
Bin their azimuth around the stem modulo $\pi$ at spacing $\tau$ and let $I_*$ be the heaviest bin incidence. The number of hairs in any union of bins is bounded by the incidence there divided by $cp\tau^2$. An outside intersection restricts their azimuth separation to $O(\tau/q)$. For $\vartheta=p^{C_\beta''}$ with $C_\beta''<C_\beta'$ sufficiently large, pairs at angle below $\vartheta$ contribute at most $O(p^{-1}\vartheta^\beta\nu I)\le I^2/(2|V|)$ to the outside second moment. The other pairs contribute at most $O(II_* /(p^2\tau\vartheta q))$ by the bin counts and overlap $O(\tau^3/\vartheta)$. Cauchy--Schwarz gives $I_*\gtrsim I p^2\tau\vartheta q/|V|$, hence the required bound. These hairs are within $O(\tau)$ of the bin plane. Undo scaling to get incidence $\gtrsim p^{C_\beta}\nu\delta r^2$.

[NEW acc5b5e879c9896bf]
Retain a sufficiently small fixed direction cap by incidence and rotate the selected thin plane by $O(\delta/r)$ to contain one selected direction $v$. Let $R$ be the rotation whose first axis is along $A_\rho v$ and whose first two axes span the image plane. The linear map $B=\operatorname{diag}(1,\rho^{-1},\rho^{-1})R^{-1}A_\rho$ has determinant of absolute value one and bounded norm: the transverse part of $A_\rho$ is $O(\rho)$, and its original axial direction makes sine at most $\rho/c_*$ with the first axis of $R$. Hence $B^{-1}$ is bounded. In the $B$ chart the shades still lie in a thin plane-parallel slab of thickness $O(\delta)$, and their small directional cap is about the first axis. Tile the two planar coordinates by $c$-cells and keep one by incidence, retaining a constant multiple of $(c/r)^2$ of the planar mass. Enlarge that cell's sides by fixed constants. Using normal slopes $O(\delta/r)$, place its axial faces with space for full cross-sections, at axial distance $O(c)$ from the retained points. The true endpoint clearance survives $B$ and suffices for these crossings on choosing $C_0$ large. The padded cell lies within $O(c)$ of a retained point, hence so does its preimage, which is within $h/2$ by $C_0$. Scaling the transverse coordinates by $\rho$ gives the physical sides and exits. The ball estimate and cell fraction give the stated preimage incidence since $|\det B|=1$. The retained subset of the $r$-ball lies in this same slab, giving the larger enclosure by the bounded chart.

[NEW adb02d0f37131c3b2]
For (ii), let $U$ be the shaded union, $n=\#\tubes$ and $M$ the incidence volume, so $M\sim\mu|U|\gtrsim\delta^{2+\eta}n$. Set $\eta=p>0$ with $(6+2/\beta)p<\eps$ and $p<\min(1/10,\beta/2)$. Apply Proposition \ref{grainsDecompProp} at loss $p$ to an open enlargement of $U$ in the ball with excess $<(4K_p)^{-1}\delta^p|U|$. For $H$ pieces put $r=\min(1,\max(2\delta,K_pH^{-1/3}))\sim_p H^{-1/3}$ by thickness. Each part fits an $r$-ball by the diameter bound, using the ambient ball when $r=1$. At least half the pieces meet $U$ in volume $\gtrsim\delta^p|U|/H$. The total tube-piece count is $O(\delta^{-p}nH^{1/3})$, so one such piece meets $O(\delta^{-p}nH^{-2/3})$ tubes. Each occupied point supplies $\gtrsim\mu^2$ broad pairs at angle at least $\delta^{2p/\beta}$, each with overlap $O(\delta^{3-2p/\beta})$. Comparing the pair count times this overlap with $\mu^2\delta^p|U|/H$ gives $H^{1/3}\lesssim\delta^{1-(4+2/\beta)p}n/\mu$ using $M\sim\mu|U|\gtrsim\delta^{2+p}n$.

[NEW ab50e556e199f0376]
Delete points of multiplicity below $c_1\delta^p\mu$ and positive tube--part shades below $\delta^{6p}\delta^2r$ until neither deletion applies. Point losses cost at most $c_1\delta^p\mu|U|$. Pair losses cost $O(\delta^{5p}\delta^2 n)=O(\delta^{4p}M)$ by the original tube--piece count. The remaining lists preserve broadness and retain $\gtrsim\delta^pM$.

[NEW add1720d5b6d55cb1]
Apply Theorem \ref{WonkewThm} in a fixed enlargement of each part ball to the bounded-degree zero set within its thickness-$100\delta$ neighborhood. This gives (b).


### Operation 6: remove `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 7: remove `new:profile` (Proposition N2.4)

Submitter's reason (a hint, never evidence): Use only the exclusion of critical populated families in the iteration.

Removed: the statement below and its 3 proof blocks (46 lines).

[REMOVED adcc213bb7d3db275]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. Suppose for every $\theta>0$ some $h',\eta'>0$ give volume $\gtrsim\delta^{s-h'}/F$ for $\delta^{\eta'}$-dense unit tubes when $\max(F,M)\geq\delta^{-\theta}$. Here $F,M$ are the relative and absolute convex errors. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.


### Operation 8: add `new:critical-profile` (Proposition N4.2)

Submitter's reason (a hint, never evidence): A single coarse chart meeting the averaged upper volume bound would itself be critical, with large absolute or relative error.

New proposition, label `profile`, printed as Proposition N4.2.

[NEW a6c704e026adf402f]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. An $A(s)$-critical sequence, with $\delta\to0$, has shade density at least $\delta^{o(1)}$ and $F|U|=\delta^{s+o(1)}$, where $U$ is the shaded union and $F$ is the relative convex error. Suppose for every $p>0$ no critical sequence has $\max(F,M)\ge\delta^{-p}$, where $M$ is absolute convex error. Then no critical sequence of centered fine tubes with relative error and balanced phase mesh ratios at most $\delta^{-o(1)}$ can have $D_v=N_vv^2\ge\delta^{-\xi}$ on every mesh radius in $[\delta^{1-\nu/2},\delta^{\nu/2}]$, for any fixed $\xi>0$. Here $N_v$ counts occupied parents, with physical containment and balanced subtrees as in Lemma \ref{phaseMesh}. Lemma \ref{convexGaps} supplies the subpower adjacent ratios.

[NEW a61193ebb380d98a9]
Let $R=\delta^\nu$ and $N$ be the fine count. On a grid keep a separated color of spatial $R$-cells by fine incidence. In each cell take indexed centered unit models of radius comparable to $\delta/R$ for its incident fine axes, carrying the contracted local shades. Each fine tube has $O(1/R)$ such cells. Discard model shades below a subpower density floor smaller than the mean; bounded per-pair capacity and the entering incidence give $\delta^{o(1)}N/R$ remaining tube--cell pairs.

[NEW a54fb0dcab207abd8]
Apply the rectangular option of Proposition \ref{assignedFactoring} to the indexed models. Keep common physical widths $a,b$ by owned population across the cells and call the factors $V$. The models serve as their own round hosts. In each cell their local relative errors are subpower, and the inverse outer error is at least the total normalized box volume up to subpowers. Lemma \ref{prismProduct} with arbitrary loss therefore gives $|U|\ge\delta^{o(1)}(\delta q/a)^s\sum_V|V|$ for $q=b/R$. Criticality implies $\sum_V|V|\le\delta^{o(1)}(a/q)^s$.

[NEW a46ac5479c8fc19da]
Round widths up on the mesh, absorbing subpower factors. If neither rounded radius lies in the interior range, $a\lesssim\delta^{1-\nu/2}$ and $q\gtrsim\delta^{\nu/2}$ because $a\lesssim R$ and $q\gtrsim\delta/R$. Prolong the axis pieces in $V$ to the original unit tubes. They are contained in a convex test of volume $O(|V|/R^3)$. Counting their retained pairs with the global relative test gives $\sum_V|V|\ge\delta^{o(1)}R^2$. This contradicts the upper bound since $s(1-\nu)>2\nu$.

[NEW a342ebd945bbf92e9]
Otherwise use these mesh parents. Axes in $V$ meet a common $O(b)$ ball with angular spread $O(q)$, so phase packing gives $O(1)$ possible $q$ parents after fixed scale padding. Shade each actual $a$ parent by axial sections of length comparable to $R$ at the cells of its owned pieces. The phase endpoint comparison puts each section in a fixed or subpower enlargement of $V$. Pieces in separated cells have bounded overlap on one parent. Balancing the fine load, the retained pairs contain $\delta^{o(1)} N_a/R$ distinct $a$-parent--cell pairs and therefore give subpower mean shade density. Keep the $\delta^{o(1)}$ fraction of $q$ parents with at least half this mean.

[NEW a0672185f69d6b515]
A box is charged in only boundedly many $q$ parents. In each $q$ chart carry coarse shades to contracted centered unit models. Keep a separated phase color by coarse shade incidence, preserving subpower mean density and load. Transverse dilation by $q^{-1}$ has determinant $q^{-2}$; axes differ by $O(q)$ along unit length, giving fixed John dilation comparison to their $a/q$ models. Thus some retained chart has union volume $|U_P|\le\delta^{o(1)}(a/q)^s/D_q$, since its physical volume is $\sim q^2|U_P|$. A test of normalized volume $z$ counting $k$ model $a$ parents contains their $kN/N_a$ original fine descendants up to subpowers, in a padded physical test of volume $O(q^2z)$. The global error bounds $k$ by $\delta^{o(1)}N_aq^2z$. Divide by the balanced retained load $\delta^{o(1)}N_a/N_q$ to get local relative error $F_P\le\delta^{o(1)}D_q$. Apply $A(s)$ at width $a/q$, a fixed power of $\delta$ up to constants in the exponent. It forces $F_P\ge\delta^{o(1)}D_q$ and this is a critical sequence of local families. By their balanced load, $M_P=\delta^{o(1)} F_P D_a/D_q=\delta^{o(1)}D_a$. One of $D_a,D_q$ is at least $\delta^{-\xi+o(1)}$, contradicting the large-error hypothesis.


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

[NEW a945d8de611ceee8f]
Put $s=\delta^{4\eta}$ and $h=\delta^{2C_\beta\eta}$. Delete shades projecting within $s$ of a true endpoint, at cost $O(s\delta^2\#\tubes)$, and discard point lists that lost at least half by charging them to this cost. At a surviving point within $h$ of the parent boundary, its projection $z$ on an axis of unit direction $v$ is at distance at least $1-h-\delta$ from the parent segment $I$. Since $z\pm sv$ are in the parent, averaging their squared distances to $I$ gives $1\ge(1-h-\delta)^2+s^2|v_\perp|^2$, by convexity of the squared distance along the axial coordinate. Thus the whole surviving list lies in two axial caps of radius $O(\sqrt{h+\delta}/s)$, impossible by broadness for large $C_\beta$ and small $\eta$. Keep one dyadic multiplicity range $[\mu,2\mu)$ by incidence. The resulting density and broadness error are $\delta^{2\eta}$ and $\delta^{-2\eta}$, and $h\le s$ is a margin to the true endpoints as well.

[NEW ad5ed804289abef5d]
Choose $2\eta$ below the input tolerance of Lemma \ref{grainsDecompBroad} at loss $\eps_1$. In each resulting part $E_i$ at radius $r$, its shade and list bounds allow Corollary \ref{LemEiContainedInPlaneRescaled} at loss $\eps_2/2$ with $\nu=2\mu$, since $\eps_1,2C_\beta\eta$ are below its tolerance. Use the identity in the unit parent and $A_\rho$ in Remark \ref{remarkLongEndsExitSquareGrain}. Each physical unit direction $u$ has transverse part at most $2\rho$ by its endpoints. Hence $|A_\rho^{-1}u|^2\le5$, and the normalized unit direction $v$ satisfies $|A_\rho v|\ge1/\sqrt5$. This gives the required true physical exits.

[NEW a461bba8a39d79458]
Each output $G_i$ lies in $T_1$ by clearance and has exiting incidence $\gtrsim\nu\delta^{\eps_2/2}|G_i|$, with common $c=\min(r,h/C_0)$. For each tube group the positive pairs by the radius-$r$ axial bins of their part centers. A bin has $O(\delta^{-2\eps_1})$ pairs: their disjoint entering tube--part shades each had volume at least $\delta^{2\eps_1}\delta^2r$ and fit a bounded enlargement of its axial segment. Keep a heaviest local subshade per bin and one residue by mass with separation $Ar$ for fixed large $A$. At least a $\gtrsim\delta^{2\eps_1}$ share of the exiting incidence remains.

[NEW ac0d130d7743cb7df]
Keep one dyadic point-list size $[\mu',2\mu')$ by incidence. Discard grains with surviving incidence below $\nu\delta^{3\eps_1+\eps_2/2}|G_i|$, costing less than half by the entering exiting mass and bin losses. Their disjoint remaining point unions shade the grains at density $\gtrsim\delta^{3\eps_1+\eps_2/2}$. Define $Y_2(T)$ as the union of its surviving subshades. The original incidence per part is $O(\nu\delta r^2)$ and $c/r\gtrsim h$, so the retained incidence fraction is $\gtrapprox_\delta\delta^{O(\eps_1+\eps_2)}$.

[NEW a0fc490a4a380b708]
Meeting $Y(G_i)$ certifies a chosen exiting label. Its other segments miss $G_i$, within $O(r)$ of its part center, by $Ar$ separation, so $Y_2(T)\cap G_i\subset Y(G_i)$. At overlap exceeding half the larger volume, slice the other rectangular grain along each edge. In any coordinate strip of the reference, each edge projection is at most twice the strip width by the half-volume bound. This puts the conflicting grain in a fixed dilate. Their disjoint dense shades bound the degree by $O(\delta^{-\eps_2})$. Retain one color by mass.

[NEW a95a11848e057e60f]
The retained incidence on a smaller union gives $\mu'\gtrapprox_\delta\mu\delta^{O(\eps_1+\eps_2)}$, which gives the broadness bound by the original lists. The radius bound follows from $c\gtrsim hr\gtrapprox_\delta\delta^{\eps_1+2C_\beta\eta}\mu'/(\delta\#\tubes)$ by Lemma \ref{grainsDecompBroad}. Choose $\eps_2,\eps_1,\eta$ small for the asserted exponents.


## Obligations

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:planes

Is the proof of the new unit `new:planes` (operation above) a complete and correct proof of its statement?

### O-proof:new:critical-profile

Is the proof of the new unit `new:critical-profile` (operation above) a complete and correct proof of its statement?

### O-ref:grainsDecompBroad@b0736

The kept passage below (block b0736 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block a79be906a0d02c589 of `new:planes`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Kept passage:

[b0736]
Lemma \ref{grainsDecompBroad} says nothing about the shape of the sets $\{E_i\}$. The next result will help us show that a substantial portion of each set $E_i$ must be contained in the $\delta$ neighbourhood of a plane.   The idea is that since the volume of $E_{i}$ is small, each point $x\in E_i$ is broad, and $E_i\cap T$ is dense for each tube $T\in \tubes_i$,  we can find many ``triangles'' formed by three tubes from $\tubes_i$ that pairwise intersect at distinct points. Since every triple of lines that pairwise intersect at distinct points must be coplanar, this in turn forces a significant subset of  $E_i$ to be planar.


### O-ref:EiContainedInPlane@b0743

The kept passage below (block b0743 of `frame:A`) refers to `EiContainedInPlane`. That label was defined by text this entry removes and is now defined by the new block a79be906a0d02c589 of `new:planes`. Does the passage still hold, read with the new text in place of the old?

Old text of `EiContainedInPlane`:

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

New text of `EiContainedInPlane`:

[NEW a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Kept passage:

[b0743]
Next, we record the following re-scaled variant of Lemma \ref{EiContainedInPlane}


### O-ref:LemEiContainedInPlaneRescaled@b0745

The kept passage below (block b0745 of `frame:A`) refers to `LemEiContainedInPlaneRescaled`. That label was defined by text this entry removes and is now defined by the new block a79be906a0d02c589 of `new:planes`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a79be906a0d02c589]
\label{LemEiContainedInPlaneRescaled}
\begin{enumerate}
\item[(i)] \label{EiContainedInPlane}Given $\eps,\beta,c_*>0$, take $\eta,\delta_0>0$ sufficiently small. In an $r$-ball, $\delta\leq r\leq1$ and $\delta\leq\delta_0$, suppose a nonempty tube family has shades of total incidence at least $\delta^\eta\delta^2r(\#\tubes)$, multiplicity in $[\delta^\eta\nu,\nu]$, broadness with exponent $\beta$ and error $\delta^{-\eta}$, and union volume at most $\delta^{1-\eta}r^2$. A plane captures incidence $\gtrsim\nu\delta^{1+\eps}r^2$ on axes within $O(\delta)$ throughout the ball, at angle $O(\delta/r)$ to the plane. Assume their points project at least $h\geq\delta^\eta$ inside the true endpoints. Put $c=\min(r,h/C_0)$ for a fixed large $C_0$. For a prescribed axial contraction $A_\rho$ of transverse ratio $\rho\in(0,1]$, assume $|A_\rho v|\ge c_*$ for all contributing unit directions. A physical prism of sides comparable to $\rho\delta,\rho c,c$ has preimage of John dimensions $\delta,c,c$ within both $O(c)$ and $h/2$ of a retained point. It carries the $A_\rho$ images of input subshades of incidence $\gtrsim\nu\delta^{1+\eps}c^2$ measured before $A_\rho$, and their tubes exit its physical long faces.
\item[(ii)] \label{grainsDecompBroad}For $\eps,\beta>0$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The retained point lists have sizes in $[K^{-1}\delta^\eps\mu,2\mu]$. Its radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in an $r$-ball and has volume at most $K\delta r^2$.
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each nonempty tube--part shade has volume $\ge K^{-1}\delta^\eps\delta^2r$.
\end{enumerate}

Kept passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-ref:grainsDecompBroad@b0745

The kept passage below (block b0745 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block a79be906a0d02c589 of `new:planes`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecompBroad`: printed under the first obligation for this label.)

Kept passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


### O-ref:profile@ae4277c30e3f58330

The kept passage below (block ae4277c30e3f58330 of `new:signed`) refers to `profile`. That label was defined by text this entry removes and is now defined by the new block a6c704e026adf402f of `new:critical-profile`. Does the passage still hold, read with the new text in place of the old?

Old text of `profile`:

[REMOVED adcc213bb7d3db275]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. Suppose for every $\theta>0$ some $h',\eta'>0$ give volume $\gtrsim\delta^{s-h'}/F$ for $\delta^{\eta'}$-dense unit tubes when $\max(F,M)\geq\delta^{-\theta}$. Here $F,M$ are the relative and absolute convex errors. Given $\xi>0$, some $h>0$ gives $|\bigcup_TY(T)|\gtrsim\delta^{s-h}$ for $\delta^\eta$-dense centered fine tubes of global convex Frostman error $F_0\le\delta^{-\eta}$ on a sufficiently fine balanced phase mesh, if $\#\tubes_u\,u^2\ge\delta^{-\xi}$ at all its scales $u\in[\delta^{1-\nu/2},\delta^{\nu/2}]$. Take $\eta$ sufficiently small in terms of the fixed gains.

New text of `profile`:

[NEW a6c704e026adf402f]
\label{profile}
Let $s>0$ satisfy $A(s)$ of Lemma \ref{prismBound} and put $\nu=s/(20(1+s))$. An $A(s)$-critical sequence, with $\delta\to0$, has shade density at least $\delta^{o(1)}$ and $F|U|=\delta^{s+o(1)}$, where $U$ is the shaded union and $F$ is the relative convex error. Suppose for every $p>0$ no critical sequence has $\max(F,M)\ge\delta^{-p}$, where $M$ is absolute convex error. Then no critical sequence of centered fine tubes with relative error and balanced phase mesh ratios at most $\delta^{-o(1)}$ can have $D_v=N_vv^2\ge\delta^{-\xi}$ on every mesh radius in $[\delta^{1-\nu/2},\delta^{\nu/2}]$, for any fixed $\xi>0$. Here $N_v$ counts occupied parents, with physical containment and balanced subtrees as in Lemma \ref{phaseMesh}. Lemma \ref{convexGaps} supplies the subpower adjacent ratios.

Kept passage:

[ae4277c30e3f58330]
A family with $F\ge\delta^{-p}$ and subpower density can be thinned to subpower $M$ by drawing $\lceil N/M\rceil$ labels without replacement. Its sampled average shade density is at least half the original mean $\lambda$ with probability at least $\lambda/2$. Round John boxes for positive convex tests to polynomially many boxes of comparable volume, using their side lengths $\gtrsim\delta$. A rounded test has expected sample count at most $2|Q|/|T|$. Hypergeometric Chernoff bounds yield absolute error $O(\log(2/\delta))$ except on probability below $\lambda/2$. The sample has $D'\sim1/F$, so the low signed gain at $p/2$ applies. When $\max(F,M)\ge\delta^{-\theta}$ and $F<\delta^{-p}$, take $p<\theta/4$ below the high-sign error tolerance at $\theta/2$. Then $D\gtrsim\delta^{-3\theta/4}$ and the high sign applies. Diagonal selection as for the signed gains converts these sequence bounds to the uniform large-error input of Proposition \ref{profile}.


### O-ref:profile@a8fcf0f832799736b

The kept passage below (block a8fcf0f832799736b of `new:signed`) refers to `profile`. That label was defined by text this entry removes and is now defined by the new block a6c704e026adf402f of `new:critical-profile`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `profile`: printed under the first obligation for this label.)

Kept passage:

[a8fcf0f832799736b]
Take the least admissible rate $s$, which exists by packing at rate $2$ and the arbitrary-loss definition of $A(s)$. If $s>0$, a diagonal sequence testing rates increasing to $s$ is critical. By the large-error gains both its errors are subpower. Center the critical sequence as above and run the relative case of Lemma \ref{convexGaps} with $e$ below the sticky tolerance at loss $s/2$ and $e'<\nu/2$, where $\nu=s/(20(1+s))$. The short-gap case gains by Theorem \ref{WZThm52}. Inside each $v$ ancestor the retained fine children have local relative error at most $Fv^2N/N_{\rm local}$ up to constants, by testing in the global middle chart of error $F$. Balanced loads $N_{\rm local}\sim N/N_v$ up to subpowers give error at most $F D_v\delta^{o(1)}$, where $D_v=N_vv^2$. Robust failure makes $D_v\ge\delta^{-w+o(1)}$ throughout the interior, so Proposition \ref{profile} rules out a critical sequence among such middle families. Selection of a violating chart would give one, so their gain is uniform. Marked-cell multiplication with $A(s)$ on the other gaps contradicts criticality. Thus $s=0$.


## Text the new blocks refer to

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

`assignedFactoring` is defined in block a00671d15d5393407 of `new:owned-round-factors` (Proposition N2.1), statement:

[a00671d15d5393407]
\label{assignedFactoring}
For a nonempty indexed family of $N$ round $\delta$-tubes of common volume $v$ in the unit ball, put $K=C(1+\log(N/\delta))^3$ for a dimensional $C$. A refinement $\tubes'$ of at least $N/K$ labels has a cover by congruent rectangles $\mathcal W$ of long width comparable to one, with each whole label assigned to a containing rectangle. The owned loads are $K$-balanced and at least $K^{-1}\CKT(\tubes')|W|/v$. The cover has absolute convex error at most $K$ and the owned groups have relative convex error at most $K$ in their factor charts. The rectangles stay in a fixed John dilate of any convex body $R$ containing the input.

`convexGaps` is defined in block af53b0478e6079f87 of `new:convex-gaps` (Lemma N3.3), statement:

[af53b0478e6079f87]
\label{convexGaps}
For a sequence $\delta\to0$, a factor is subpower if it is $\delta^{o(1)}$. Fix $0<e'<e<1/20$ and consider centered models with subpower absolute or relative convex error. Along a subsequence, after retaining a subpower fraction of fine labels, either there are the corresponding every-scale tests with error $\delta^{-e+o(1)}$, or there are three balanced round gaps with ratios from radii $1,\theta,\tau,\delta$, middle ratio $d=\tau/\theta\le\delta^e$, and subpower local errors of the chosen kind. Its inherited mesh has radii $\delta^{j/L}$ with $L\to\infty$, so adjacent ratios are subpower. For some $w>0$, each selection of whole $\tau$ subtrees retaining $\delta^w$ of a middle parent's leaves has the following property at every inherited relative mesh scale in $[d^{1-e'},d^{e'}]$. The occupied ancestors have absolute error exceeding $\delta^{-w}$ in the upper-test case. In the lower-test case at least one such ancestor has retained child relative error exceeding $\delta^{-w}$.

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

`phaseMesh` is defined in block a6405e23ca74ec46f of `new:phase-mesh` (Lemma N1.2), statement:

[a6405e23ca74ec46f]
\label{centeredModels}
\label{phaseMesh}
Every radius-$\delta$ tube family in the unit ball has radius-$\delta/1000$ centered models of a constant fraction of its labels, in a cap of aperture $1/1000$ with center norms at most $1/1000$, containing the corresponding tubes contracted by $1/1000$. Both convex errors increase at most by constants. With those center and cap bounds, a family has, for fixed $M\ge1$ and sufficiently small $\delta$, a subpower refinement on the physical mesh $r_i=\delta^{i/M}$ for $0\le i\le M$, with partitioning parent tubes of radius $r_i$, nested separated phase cells, and comparable branching at every level.

`prismBound` is defined in block a3065a87dcbca48ae of `new:prism-bound` (Lemma N2.5), statement:

[a3065a87dcbca48ae]
\label{prismBound}
For $s\ge0$ let $A(s)$ mean that for each $\eps>0$ suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}/F$ on nonempty $\delta^\eta$-dense tube families of arbitrary relative convex Frostman error $F$. Under $A(s)$, fix $C>0$. For each $\eps>0$ and suitably small $\eta>0$, an indexed nonempty $\Delta^\eta$-dense family of at most $\Delta^{-C}$ affine round tubes or boxes of John dimensions $a,b,1$ in a fixed ball, $0<\Delta\lesssim a\le b\lesssim1$, has shaded volume $\gtrsim\Delta^\eps b^s/F$ at arbitrary relative convex error $F$.

`prismProduct` is defined in block a3d2611e081c25c33 of `new:rectangular-product` (Lemma N2.6), statement:

[a3d2611e081c25c33]
\label{prismProduct}
Assume $A(s)$ of Lemma \ref{prismBound} for $s\ge0$. Given $\eps>0$ take $\eta>0$ sufficiently small. Nonempty indexed rectangular boxes of comparable sides $a,b,1$, $\delta\lesssim a\le b\lesssim1$, in a fixed ball have outer relative error $F_{\rm out}$. Each box contains a nonempty group of indexed fine $\delta$-tubes of local relative error at most $F_{\rm in}$. Their total fine shade incidence is positive, with aggregate density at least $\delta^\eta$ and partition into round hosts of common radius $\rho\lesssim a$ contained in their boxes, with relative host error at most $\delta^{-\eta}$. Host counts per box and fine loads per host are balanced to within $\delta^{-\eta}$. Then the original fine shaded union has volume $\gtrsim_\eps\delta^\eps(\delta b/a)^s/(F_{\rm in}F_{\rm out})$. Assume polynomial fine population in $1/\delta$. A fine label may occur in different boxes. If $F_{\rm in}\le\delta^{-\eta}$ one can use each fine tube as its own host.

`remarkLongEndsExitSquareGrain` is defined in block b0392 of `frame:7.3` (Section 7.3), fixed:

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}
