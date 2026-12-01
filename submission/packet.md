# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Indexed plates and retained physical grain exits
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 7278b3becd492c82480fe13e3930e3becaac62a206aa58d843a8101979b08108 (depth 3), 2541 lines, 48 pages
- resulting state: d5a0db8b19391e93f4e9be4538295731d99357155093aa154a7bb7a1354169bd (depth 4), 1674 lines, 31 pages
- cut: 867 lines (an entry must cut at least 54, one page)
- obligations: 41

## Operations

### Operation 1: remove `PropALLbPropGen` (Proposition 5.2)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 2: remove `aLLbProp` (Proposition 5.1)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 3: add `new:aspect-family` (Proposition N4.1)

Submitter's reason (a hint, never evidence): Supply the stated result.

New proposition, label `aLLbProp`, printed as Proposition N4.1.

[NEW a4382e557a9e9fab2]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

[NEW a34c8636b88a6c7e2]
For the general (A) estimate use $\cE(\sigma,0)$ from Theorem \ref{zeroRate} at loss $\eps$. The remaining factor $(\delta b/a)^\omega(\ell')^{-\sigma}$ is bounded. A local slab bound has the required lower floor by its ambient test, and at singleton scale one may use $\ell'=1$. In (B) every original fine label occurs in a full cover, so the containment-pair bound gives the assigned mean density. Use $A(0)$ from Theorem \ref{zeroRate} and identity hosts in Lemma \ref{prismProduct} at tolerance $2\eta$, giving $\gtrsim_\eps\delta^\eps$. Now $(\delta b/a)^\omega\lesssim1$ and phase packing bounds $(\#\tubes)^{1/2}|T|$.


### Operation 4: patch `GuthGrainsProp` (Proposition 7.15)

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


### Operation 5: remove `LemEiContainedInPlaneRescaled` (Corollary A.7)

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


### Operation 6: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 7: remove `EiContainedInPlane` (Lemma A.6)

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


### Operation 8: add `new:planes` (Lemma N4.2)

Submitter's reason (a hint, never evidence): Supply the stated result.

New lemma, label `LemEiContainedInPlaneRescaled`, printed as Lemma N4.2.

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


### Operation 9: remove `grainsDecompBroad` (Lemma A.5)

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


### Operation 10: remove `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 3 proof blocks (33 lines).

[REMOVED b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}


### Operation 11: remove `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Use the current proof.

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


### Operation 12: remove `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 11 proof blocks (69 lines).

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}


### Operation 13: remove `existsTwoScaleGrainsLem` (Lemma 7.18)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 0 proof blocks (18 lines).

[REMOVED b0398]
\begin{lem}\label{existsTwoScaleGrainsLem}
Suppose that $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is true and let $\eps>0$. Then there exists $\alpha,\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.

\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
\end{equation}

\item[(C)] There exist the following:
\begin{itemize}
	\item A scale $\rho\in [\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}]$.
	\item A $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A balanced partitioning cover $\tubes_\rho$ of $\tubes'$.
	\item Numbers $\delta\leq b\leq c$ with $b/c=\rho$ and $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$.
	\item A pair $(\mathcal{P},Y)_{\delta \times b\times c}$.
\end{itemize}
So that the following holds:
\begin{itemize}
	\item[(i)] $(\tubes',Y')_\delta$ is broad with error $\leq\delta^{-\eps}$ relative to the cover $\tubes_\rho$.
	\item[(ii)]$(\mathcal{P},Y)_{\delta \times b\times c}$ is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho$.
\end{itemize}
\end{itemize}
\end{lem}


### Operation 14: remove `findingBroadScale` (Lemma 7.11)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 6 proof blocks (37 lines).

[REMOVED b0352]
\begin{lem}\label{findingBroadScale}
Let $\delta>0$ and let $(\tubes,Y)_\delta$ be a pair of $\delta$ tubes and their associated shading. Then at least one of the following must occur:
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\begin{equation}\label{goodConclusionR1R2Scale}
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrapprox_\delta \delta^{\boldsymbol{\omega}/2} \sum_{T\in\tubes}|Y(T)|.
		\end{equation}

	\item[(B)] There is a scale $\rho\in[\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}],$ a $\approx_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)$, and a balanced partitioning cover $\tubes_\rho$ of $\tubes$, so that  $(\tubes',Y')_\delta$ is broad with error $O(1)$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{lem}


### Operation 15: add `new:cover` (Lemma N4.3)

Submitter's reason (a hint, never evidence): Supply the stated result.

New lemma, label `findingBroadScale`, printed as Lemma N4.3.

[NEW a769591b7fee483a4]
\label{findingBroadScale}
Every shaded $\delta$-tube family admits a balanced partitioning cover with relative broadness $O(1)$. \label{existsTwoScaleGrainsLem} Under the entering hypotheses of Proposition \ref{grainsDecomposition}, for each loss $\eps$ and suitably small input tolerance, either (A) its volume conclusion holds with $\alpha=\omega/2$, or (C) its two-scale grains conclusion (B) holds at loss $\eps$ with relative broadness error $\delta^{-\eps}$.

[NEW ae7f7bba239c22c41]
The singleton cover partitions because the tubes are distinct and have equal volume. Its width-one lists are broad. Theorem \ref{zeroRate} excludes tightness at a fixed positive rate, giving the conditional input to Corollary \ref{grainsDecompFromBroadCor}. Apply (A) of Lemma \ref{grainVolume} for the second assertion.


### Operation 16: remove `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 8 proof blocks (54 lines).

[REMOVED b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}


### Operation 17: add `new:slab` (Lemma N4.4)

Submitter's reason (a hint, never evidence): Use one plate index per original tube so convex tests count the load without selecting or balancing plate representatives.

New lemma, label `inflateTubesToSlabsLem`, printed as Lemma N4.4.

[NEW ac18423e375ea217c]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. For a nonempty $(\tubes,Y)_\delta$ put $m=\CKT(\tubes)$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a prism of dimensions comparable to $\delta,b,1$ $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation} \label{corOfInflateTubesToSlabsLem}In the weaker round case the container may be a radius-$b$ tube with the same density.

[NEW a81ba2b62d2d61c07]
Shade each indexed plate by $U$. A convex test $Q$ clipped to their containing ball and counting $j$ indices contains their distinct fine tubes, so $j\lesssim m|Q|/|T|$ and $j\lesssim\ell Nu$ by its thinnest John slab of width $u$. A contained plate gives $|Q|\gtrsim ub$. By comparable plate volumes their relative error is $\lesssim\min(m/(N|T|),\ell/b)$. Since $N\lesssim\delta^{-4}$, Lemma \ref{prismBound} at precision $\delta$ with $A(0)$ of Theorem \ref{zeroRate} gives $|U|\gtrsim\delta^\eps\max(N|T|/m,b/\ell)$ after decreasing the input tolerance. Interpolate with weights $1-\sigma,\sigma$ and use $b\ge\sqrt{\delta b}$ and $b^\omega\le1$.

[NEW aafb053ebd5ba153a]
A round parent lies within $O(b)$ of the fine axis. Averaging comparable plates about that axis captures $\gtrsim\delta/b$ of its shaded volume, so a plate has relative density $\gtrsim\delta^\eta$.


### Operation 18: remove `corOfInflateTubesToSlabsLem` (Corollary 5.19)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 0 proof blocks (10 lines).

[REMOVED b0252]
\begin{cor}\label{corOfInflateTubesToSlabsLem}
Let $\omega>0,\sigma\in (0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\eta,c>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $\rho\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\rho$ tube $T_\rho\supset T$ with $\big|T_\rho \cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|T_\rho|$. Then
\begin{equation}\label{betterBoundPlankscor}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps \rho^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma}   \Big( \frac{\rho}{\delta} \Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{cor}


### Operation 19: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Use the current proof.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### Operation 20: remove `ellipsoidLem` (Lemma 4.9)

Submitter's reason (a hint, never evidence): Use disjoint slices for positive-volume tests.

Removed: the statement below and its 2 proof blocks (9 lines).

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}


### Operation 21: add `new:strip-overlap` (Lemma N4.5)

Submitter's reason (a hint, never evidence): Use disjoint slices for positive-volume tests.

New lemma, label `ellipsoidLem`, printed as Lemma N4.5.

[NEW a76c1458625b7286d]
\label{ellipsoidLem}
For a convex body $U\subset\RR^n$ and a strip $N_s(H)$ with $|U\cap N_s(H)|\ge t|U|>0$, one has $U\subset N_{K_ns/t}(H)$, where $K_n$ is dimensional.

[NEW a4d9b30677dbf6dd6]
Let $A=U\cap N_s(H)$ and $z\in U$ have distance $h\ge10s$ from $H$. For $u\in[0,1/2]$ spaced by $4s/h$, the sets $(1-u)A+uz\subset U$ have disjoint height ranges normal to $H$. Each has volume at least $2^{-n}|A|$, so $|U|\gtrsim_n h|A|/s$. Thus $h\lesssim_n s/t$, also for $h<10s$.


### Operation 22: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Use the proof.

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


### Operation 23: add `new:factor` (Proposition N4.6)

Submitter's reason (a hint, never evidence): Keep the round-tube cover and its two extremal cases used by the fixed passages.

New proposition, label `factoringConvexSetsProp`, printed as Proposition N4.6.

[NEW af157a2a9f8fd2281]
\label{factoringConvexSetsProp}
Every nonempty round tube family $\tubes$ in the unit ball has a refinement with a congruent rectangular cover $\mathcal W$. If $\CFC(\tubes)=1$, the ball alone may instead cover $\tubes$. If $\CKT(\tubes)=1$, take $\mathcal W=\tubes$ without refinement.

[NEW a99fc201618bd6c4b]
Keep all labels in the two special cases. Otherwise apply Proposition \ref{assignedFactoring}.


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

[NEW aecd3b868b78fa0db]
Meeting $Y(G_i)$ certifies a chosen exiting label. Its other segments miss $G_i$, within $O(r)$ of its part center, by $Ar$ separation, so $Y_2(T)\cap G_i\subset Y(G_i)$. At overlap exceeding half the larger grain volume, Lemma \ref{ellipsoidLem} on the three John strips puts the conflicting grain in a fixed dilate. Their disjoint dense shades bound the degree by $O(\delta^{-\eps_2})$. Retain one color by mass.

[NEW a95a11848e057e60f]
The retained incidence on a smaller union gives $\mu'\gtrapprox_\delta\mu\delta^{O(\eps_1+\eps_2)}$, which gives the broadness bound by the original lists. The radius bound follows from $c\gtrsim hr\gtrapprox_\delta\delta^{\eps_1+2C_\beta\eta}\mu'/(\delta\#\tubes)$ by Lemma \ref{grainsDecompBroad}. Choose $\eps_2,\eps_1,\eta$ small for the asserted exponents.


## Obligations

### O-proof:new:aspect-family

Is the proof of the new unit `new:aspect-family` (operation above) a complete and correct proof of its statement?

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:planes

Is the proof of the new unit `new:planes` (operation above) a complete and correct proof of its statement?

### O-proof:new:cover

Is the proof of the new unit `new:cover` (operation above) a complete and correct proof of its statement?

### O-proof:new:slab

Is the proof of the new unit `new:slab` (operation above) a complete and correct proof of its statement?

### O-proof:new:strip-overlap

Is the proof of the new unit `new:strip-overlap` (operation above) a complete and correct proof of its statement?

### O-proof:new:factor

Is the proof of the new unit `new:factor` (operation above) a complete and correct proof of its statement?

### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block af157a2a9f8fd2281 of `new:factor`. Does the passage still hold, read with the new text in place of the old?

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

[NEW af157a2a9f8fd2281]
\label{factoringConvexSetsProp}
Every nonempty round tube family $\tubes$ in the unit ball has a refinement with a congruent rectangular cover $\mathcal W$. If $\CFC(\tubes)=1$, the ball alone may instead cover $\tubes$. If $\CKT(\tubes)=1$, take $\mathcal W=\tubes$ without refinement.

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block af157a2a9f8fd2281 of `new:factor`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


### O-ref:ellipsoidLem@b0107

The kept passage below (block b0107 of `frame:4.3`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block a76c1458625b7286d of `new:strip-overlap`. Does the passage still hold, read with the new text in place of the old?

Old text of `ellipsoidLem`:

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

New text of `ellipsoidLem`:

[NEW a76c1458625b7286d]
\label{ellipsoidLem}
For a convex body $U\subset\RR^n$ and a strip $N_s(H)$ with $|U\cap N_s(H)|\ge t|U|>0$, one has $U\subset N_{K_ns/t}(H)$, where $K_n$ is dimensional.

Kept passage:

[b0107]
Combining Lemma \ref{ellipsoidLem} with a Cordoba-style $L^2$ argument, we obtain the following.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block af157a2a9f8fd2281 of `new:factor`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:PropALLbPropConclusionBEstimate@b0139

The kept passage below (block b0139 of `frame:5`) refers to `PropALLbPropConclusionBEstimate`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4382e557a9e9fab2]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:eq: 5.1@b0139

The kept passage below (block b0139 of `frame:5`) refers to `eq: 5.1`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4382e557a9e9fab2]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.


### O-ref:aLLbProp@b0140

The kept passage below (block b0140 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4382e557a9e9fab2]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).


### O-ref:PropALLbPropGen@b0142

The kept passage below (block b0142 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a4382e557a9e9fab2]
\label{aLLbProp}
Fix $\omega>0$, $0<\sigma\le2/3$ and $\eps>0$. For suitable $\eta,\kappa>0$, take nonempty $\delta^\eta$-dense $(\tubes,Y)_\delta$, and put $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$.
(A) For $\delta\le a\le b\le1$,
\begin{equation}\label{eq: 5.1}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega m^{-1}(\#\tubes)|T|
(m^{-3/2}\ell(\#\tubes)|T|^{1/2})^{-\sigma}.
\end{equation}
\label{PropALLbPropGen}With $\delta\le\rho\le a$ and $\ell'\ge1/100$, the same bound holds with the additional factor $(\ell')^{-\sigma}$. Part (A) is its specialization to $\rho=\delta$ and the singleton local slab bound.
(B) Let $\delta\lesssim a\le b\lesssim1$. A nonempty family $\mathcal W$ of essentially distinct boxes of comparable widths $a,b,1$ carries nonempty assigned groups of whole fine labels from $\tubes$, balanced to within $\delta^{-\eta}$, with local and outer relative errors at most $\delta^{-\eta}$ and aggregate shade density at least $\delta^{2\eta}$. This includes the full groups of a balanced cover with those tests, at most $\delta^{-\eta}\#\tubes$ containment pairs, and $\CKT(\mathcal W[N_b(W)])\le\delta^{-\eta}$ for all $W\in\mathcal W$. Then
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\Big|\bigcup_T Y(T)\Big|\ge\kappa\delta^{\omega+\eps}(b/a)^\omega
((\#\tubes)^{1/2}|T|)^\sigma.
\end{equation}

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:aLLbProp@b0142

The kept passage below (block b0142 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.


### O-ref:PropALLbPropGen@b0143

The kept passage below (block b0143 of `frame:5`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0143

The kept passage below (block b0143 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.


### O-ref:aLLbProp@b0150

The kept passage below (block b0150 of `frame:5`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0150]
\noindent {\bf Situation 2.}
Suppose that for each $P\in\mathcal{P}$, we have $\CKT(\mathcal{P}[N_b(P)])\leq K,$ for some $K\geq 1$. This means that the Katz-Tao Convex Wolff constant of $\mathcal{P}$ might be large, but if we restrict attention to those prisms $\mathcal{P}'$ contained inside a tube of diameter $b$, then the Katz-Tao Convex Wolff constant of $\mathcal{P}'$ is small (this is the setup for Item (B) of Proposition \ref{aLLbProp}). Then for each $\rho\in[a,b]$ and $P\in\mathcal{P}$ we have
$
\#\mathcal{P}[N_\rho(P)]\lesssim K \frac{\rho\cdot b\cdot 1}{a\cdot b\cdot 1} =K\frac{\rho}{a},
$
and hence $D\lesssim K^{1/2}.$


### O-frame:EiffF@b0185

The fixed passage below (block b0185 of `frame:5.2`) refers to `EiffF`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

Fixed passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-frame:EiffF@b0195

The fixed passage below (block b0195 of `frame:5.2`) refers to `EiffF`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it.

Removed text of the label:

[REMOVED b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

Fixed passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:aLLbProp@b0219

The kept passage below (block b0219 of `frame:5.3`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `aLLbProp`: printed under the first obligation for this label.)

Kept passage:

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}


### O-ref:PropALLbPropGen@b0239

The kept passage below (block b0239 of `frame:5.4`) refers to `PropALLbPropGen`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `PropALLbPropGen`: printed under the first obligation for this label.)

Kept passage:

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}


### O-ref:betterBoundPlanks@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`. That label was defined by text this entry removes and is now defined by the new block ac18423e375ea217c of `new:slab`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ac18423e375ea217c]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. For a nonempty $(\tubes,Y)_\delta$ put $m=\CKT(\tubes)$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a prism of dimensions comparable to $\delta,b,1$ $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation} \label{corOfInflateTubesToSlabsLem}In the weaker round case the container may be a radius-$b$ tube with the same density.

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac18423e375ea217c of `new:slab`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ac18423e375ea217c]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. For a nonempty $(\tubes,Y)_\delta$ put $m=\CKT(\tubes)$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a prism of dimensions comparable to $\delta,b,1$ $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation} \label{corOfInflateTubesToSlabsLem}In the weaker round case the container may be a radius-$b$ tube with the same density.

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0251

The kept passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac18423e375ea217c of `new:slab`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.


### O-ref:aLLbProp@b0258

The kept passage below (block b0258 of `frame:6`) refers to `aLLbProp`. That label was defined by text this entry removes and is now defined by the new block a4382e557a9e9fab2 of `new:aspect-family`. Does the passage still hold, read with the new text in place of the old?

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


### O-ref:findingBroadScale@b0367

The kept passage below (block b0367 of `frame:7.2`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block a769591b7fee483a4 of `new:cover`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingBroadScale`:

[REMOVED b0352]
\begin{lem}\label{findingBroadScale}
Let $\delta>0$ and let $(\tubes,Y)_\delta$ be a pair of $\delta$ tubes and their associated shading. Then at least one of the following must occur:
\begin{itemize}
	\item[(A)] \itemizeEqnVSpacing
		\begin{equation}\label{goodConclusionR1R2Scale}
			\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrapprox_\delta \delta^{\boldsymbol{\omega}/2} \sum_{T\in\tubes}|Y(T)|.
		\end{equation}

	\item[(B)] There is a scale $\rho\in[\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}],$ a $\approx_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)$, and a balanced partitioning cover $\tubes_\rho$ of $\tubes$, so that  $(\tubes',Y')_\delta$ is broad with error $O(1)$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{lem}

New text of `findingBroadScale`:

[NEW a769591b7fee483a4]
\label{findingBroadScale}
Every shaded $\delta$-tube family admits a balanced partitioning cover with relative broadness $O(1)$. \label{existsTwoScaleGrainsLem} Under the entering hypotheses of Proposition \ref{grainsDecomposition}, for each loss $\eps$ and suitably small input tolerance, either (A) its volume conclusion holds with $\alpha=\omega/2$, or (C) its two-scale grains conclusion (B) holds at loss $\eps$ with relative broadness error $\delta^{-\eps}$.

Kept passage:

[b0367]
Given a pair $(\tubes,Y)_\delta$, Lemma \ref{findingBroadScale} allows us to find a set $\tubes_\rho$ for which the pairs $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ are broad. The next result says that under suitable hypotheses, $\tubes_\rho$ will factor $\tubes$ with respect to the Frostman Slab Wolff axioms. The precise statement is as follows.


### O-ref:inflateTubesToSlabsLem@b0372

The kept passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac18423e375ea217c of `new:slab`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


### O-ref:findingBroadScale@b0397

The kept passage below (block b0397 of `frame:7.3`) refers to `findingBroadScale`. That label was defined by text this entry removes and is now defined by the new block a769591b7fee483a4 of `new:cover`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingBroadScale`: printed under the first obligation for this label.)

Kept passage:

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows


### O-ref:existsTwoScaleGrainsLem@b0399

The kept passage below (block b0399 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a769591b7fee483a4 of `new:cover`. Does the passage still hold, read with the new text in place of the old?

Old text of `existsTwoScaleGrainsLem`:

[REMOVED b0398]
\begin{lem}\label{existsTwoScaleGrainsLem}
Suppose that $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is true and let $\eps>0$. Then there exists $\alpha,\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then at least one of the following must hold.

\begin{itemize}
\item[(A)]\itemizeEqnVSpacing
\begin{equation}
\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
\end{equation}

\item[(C)] There exist the following:
\begin{itemize}
	\item A scale $\rho\in [\delta^{1-\boldsymbol{\omega}/100},\delta^{\boldsymbol{\omega}/100}]$.
	\item A $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A balanced partitioning cover $\tubes_\rho$ of $\tubes'$.
	\item Numbers $\delta\leq b\leq c$ with $b/c=\rho$ and $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$.
	\item A pair $(\mathcal{P},Y)_{\delta \times b\times c}$.
\end{itemize}
So that the following holds:
\begin{itemize}
	\item[(i)] $(\tubes',Y')_\delta$ is broad with error $\leq\delta^{-\eps}$ relative to the cover $\tubes_\rho$.
	\item[(ii)]$(\mathcal{P},Y)_{\delta \times b\times c}$ is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho$.
\end{itemize}
\end{itemize}
\end{lem}

New text of `existsTwoScaleGrainsLem`:

[NEW a769591b7fee483a4]
\label{findingBroadScale}
Every shaded $\delta$-tube family admits a balanced partitioning cover with relative broadness $O(1)$. \label{existsTwoScaleGrainsLem} Under the entering hypotheses of Proposition \ref{grainsDecomposition}, for each loss $\eps$ and suitably small input tolerance, either (A) its volume conclusion holds with $\alpha=\omega/2$, or (C) its two-scale grains conclusion (B) holds at loss $\eps$ with relative broadness error $\delta^{-\eps}$.

Kept passage:

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}


### O-ref:existsTwoScaleGrainsLem@b0400

The kept passage below (block b0400 of `frame:7.3`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a769591b7fee483a4 of `new:cover`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.


### O-ref:existsTwoScaleGrainsLem@b0402

The kept passage below (block b0402 of `frame:7.4`) refers to `existsTwoScaleGrainsLem`. That label was defined by text this entry removes and is now defined by the new block a769591b7fee483a4 of `new:cover`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `existsTwoScaleGrainsLem`: printed under the first obligation for this label.)

Kept passage:

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.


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


### O-ref:ellipsoidLem@a0a2550ce0ea2b7bb

The kept passage below (block a0a2550ce0ea2b7bb of `new:clipped-slab-stopping`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block a76c1458625b7286d of `new:strip-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `ellipsoidLem`: printed under the first obligation for this label.)

Kept passage:

[a0a2550ce0ea2b7bb]
Write $M=\sum_U|U|$ and $L=1+\log(2+\#\mathcal U/r)$. Take an active strip of width $s\le1$ and score $q=s^{-1}\sum_{U\subset S}|U|$ at least half the maximum until the maximum falls below $\lambda HM$. Record the contained bodies, clip other shades outside $S$, and peel those below density $\lambda/2$. Lemma \ref{ellipsoidLem} puts bodies cut in fraction $v$ in the width-$O(s/v)$ strip. Maximality for widths at most one and $q\ge2M$ for larger widths bound their volume by $O(\min(M,qs/v))$. Integrating costs $O(qsL)$; the remaining mass of a peeled body is at most its cumulative clipping loss, since it entered at density at least $\lambda$. If the residue carries half the original shade mass, its volume is at least $\lambda M/2$ and the stopping bound gives the first outcome.


### O-ref:ellipsoidLem@ab91d8988b8ebd81a

The kept passage below (block ab91d8988b8ebd81a of `new:cordoba-overlap`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block a76c1458625b7286d of `new:strip-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `ellipsoidLem`: printed under the first obligation for this label.)

Kept passage:

[ab91d8988b8ebd81a]
Fix $S\subset N_{C\delta}(H)$. The slabs $V$ meeting $S$ lie in a ball $B$ of bounded radius. Those with $|V\cap S|/|V|\geq t>0$ are in $B\cap N_{C_nC\delta/t}(H)$ by Lemma \ref{ellipsoidLem}. The convex test gives total volume $O(m\min(1,\delta/t))$. Integrate in $t\in(0,1]$ to obtain $\sum_V|V\cap S|\lesssim m|S|(1+|\log\delta|)$. Summing this controls the squared $L^2$ norm of $\sum_S1_{Y(S)}$. Cauchy--Schwarz on its support gives \eqref{cordobaEstimate}, since its integral is at least $\lambda\sum_S|S|$.


### O-ref:ellipsoidLem@ae41d36376a0c1a28

The kept passage below (block ae41d36376a0c1a28 of `new:prism-bound`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block a76c1458625b7286d of `new:strip-overlap`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `ellipsoidLem`: printed under the first obligation for this label.)

Kept passage:

[ae41d36376a0c1a28]
In each terminal chart with Jacobian $J$, contract by a fixed factor and enclose the reference neighborhoods in padded unit round models at radius comparable to $b$. Assign each model to a representative from a maximal essentially distinct subfamily. For a half-overlap apply Lemma \ref{ellipsoidLem} to the representative’s three John-coordinate strips. Their fixed enlargements contain the assigned model. Keep a dyadic class representing $n$ original labels with common load. Each representative carries its own actual neighborhood shade. A convex test counts the assigned originals inside a fixed dilation pulled back to the original chart, giving relative error $\lesssim_t FN/(Jn)$. If $b\le \Delta^{\eps/16}$, use $A(s)$ at loss $\eps/4$ with $t,\eta$ below its density tolerance on this range. For larger $b$ a single representative shade suffices by $b^2\ge \Delta^{\eps/8}$ and the relative error bounded below. Divide the volume by $J$ to obtain $\gtrapprox_\Delta \Delta^{\eps/2}b^s n/(FN)$. The disjoint terminal unions and the surviving reference count give the result.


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

`grainVolume` is defined in block a46505c9b6f2a025b of `new:grains` (Lemma N3.1), statement:

[a46505c9b6f2a025b]
\label{grainVolume}
\label{grainsDecomposition}\label{refinedInductionOnScaleProp}\label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\sigma\le2/3$, $\omega>0$ and $\zeta>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube shading with $\CKT,\FS\le\delta^{-\eta}$ has conclusion (A) below. In particular it satisfies the following structural disjunction.
\begin{enumerate}
\item[(A)] The volume satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\omega/2$.
\item[(B)] A $\delta^\zeta$ refinement $(\tubes',Y')_\delta$ and its $\rho$-cover $\tubes_\rho$ carry $(\mathcal G,Y)_{a\times b\times c}$, where $\delta\le a\le b\le c\le1$ and $\rho=b/c$. The density and grain requirements (i), (iii) of the common conclusion (B) in Section \ref{movesParallelStructureSec} hold with $\eps=\zeta$. (ii) The balanced partitioning cover factors above and below for the slab test at error $\delta^{-\zeta}$; in the refined induction alternative the same holds for the absolute convex test. The remaining requirements are (iv) \label{cSuffBig}$c\ge\delta^\zeta(\rho/\delta)(\#\tubes_\rho/\#\tubes_\delta)$ on the original fine population, (v) $\rho\in[\delta^{1-\omega/100},\delta^{\omega/100}]$, and (vi) local grain $\CKT\le\delta^{-\zeta}$.
\end{enumerate}
The volume conclusion also supplies (A) for each move with the common setup and its row of the table, for the slab alternative with the entering balanced broad cover, and for the refined induction estimate with its entering density and two tests. In particular, \label{improvingProp} $\cD(\sigma,\omega-g(\sigma,\omega))$ holds with $g(\sigma,\omega)=\min(1,\omega/2)$.

`grainsDecompFromBroadCor` is defined in block b0395 of `grainsDecompFromBroadCor` (Corollary 7.17), statement:

[b0395]
\begin{cor}\label{grainsDecompFromBroadCor}
Let $\eps>0$. Then there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$.
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. Suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to the cover $\tubes_\rho$, and that $\big|\bigcup_{T\in\tubes}Y(T)|\leq\delta^{\eps}(\#\tubes)|T|$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$ that is $\delta^\eps$ dense; a subset $\tubes_\rho'\subset \tubes_\rho$; a number $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$; and a pair $(\mathcal{P},Y)_{\delta \times b\times c}$ with $\rho=b/c$ that is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_\rho'$. Finally, $(\tubes',Y')_\delta$ is broad with error $\leq \kappa^{-1}\delta^{-\eps}$ relative to the cover $\tubes_\rho'$.
\end{cor}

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

`grainsDecomposition` is defined in block a46505c9b6f2a025b of `new:grains` (Lemma N3.1), statement:

(printed above)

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

`zeroRate` is defined in block abe3eba65be079bfe of `new:signed` (Theorem N3.2), statement:

[abe3eba65be079bfe]
\label{signed}
Fix $0<s\le2$ with $A(s)$ as in Lemma \ref{prismBound}. Given $\xi>0$, there are $h,\eta,\kappa>0$ such that the following holds for nonempty families of $\delta^\eta$-dense $\delta$-tubes in the unit ball. Put $D=(\#\tubes)\delta^2$. If $\CFC(\tubes)\le\delta^{-\eta}$ and $D\ge\delta^{-\xi}$, their shaded union has volume at least $\kappa\delta^{s-h}$. If $\CKT(\tubes)\le\delta^{-\eta}$ and $D\le\delta^\xi$, it has volume at least $\kappa\delta^{s-h}D$. \label{zeroRate} \label{weakerPropEquivDE}The estimate $A(0)$ of Lemma \ref{prismBound} holds. At $0\le\sigma\le2/3$ both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold. In particular, \label{WolffHairbrush}$\cD(1/2,0)$ holds, and \label{cDAndcEAreTrue}$\cD(0,0),\cE(0,0)$ hold. For $0<\sigma\le2/3$ also $\TcE(\sigma,0)$ holds. \label{equivDE} Thus $\cD(\sigma,\omega)\Longleftrightarrow\cE(\sigma,\omega)$ for $0\le\sigma\le2/3$ and $\omega\ge0$. \label{tubeTricotProp} Under $A(s)$ fix small $c>0$ and use the Frostman case of Lemma \ref{convexGaps} with $e',\eta_j\ll c,e$ and its retained centered labels. One obtains (A) its every-scale tests, or the three gaps of that lemma, with $d=\tau/\theta$, and either (B) middle population $\lesssim d^{-c}$ , or (C) in each middle parent a relative volume gain $\gtrsim d^s\delta^{-s\eta_{j+1}/64}$ for every $\delta^w$-dense shading of its actual $\tau$ labels, $0<w\ll u$. Case (C) follows by factoring the shaded labels into flat boxes. Take the stated losses with $\eta_j$ below the corresponding prism tolerances.
