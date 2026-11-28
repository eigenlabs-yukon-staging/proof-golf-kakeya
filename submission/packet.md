# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Wider grain density
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 3bf249f72b53578d018504938369126c84373d8718a63f5af193731e8a0f9bf3 (depth 3), 3879 lines, 72 pages
- resulting state: 789eea51072b92ca16afd90da6456e69f59cb38d463a7828629adb789a9b167b (depth 4), 3759 lines, 70 pages
- cut: 120 lines (an entry must cut at least 54, one page)
- obligations: 19

## Operations

### Operation 1: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Count separated pairs in each shaded grain group.

Removed by this operation (8 blocks):

[REMOVED b0581]
Next, for each prism $X\in\mathcal{X}$ there exists a set $\{U\}$ of essentially distinct $\rho\times\tilde\rho\times 1$ prisms, each of which are contained in $X$, so that these sets form a partitioning cover of $\tilde\tubes_X'$, and for each such $U$, the pair $(\tilde\tubes_X'[U],\tilde Y')_{\rho}$ is broad with error $\lessapprox_\delta 1$ relative to the cap of diameter $\tilde\rho$ centered at the point $\dir(U)$. See Figure \ref{breakXIntoUFig}.

[REMOVED b0582]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.5]{breakXIntroU}
 \put (35,3) {$\delta^{-\frac{\zeta}{20}}\rho$}
 \put (55,10) {$\tilde\rho$}
 \put (73,12) {$\rho$}
 \put (47,96) {$\rho$}
 \put (81,53) {$1$}
\end{overpic}
\caption{We find a set of $\rho\times\tilde\rho\times 1$ prisms (blue) inside $X$ (black prism), which forms a partitioning cover of  $\tilde\tubes_X'$
 (red lines). A typical pair of tubes from  $\tilde\tubes_X'$ inside a common (blue) $\rho\times\tilde\rho\times 1$ prism intersect at angle roughly $\tilde\rho$.}
\label{breakXIntoUFig}
\end{figure}

[REMOVED b0583]
For each such prism $U$, define
\[
Y(U) = \bigcup_{\tilde T\in\tilde\tubes_X'[U]}\tilde Y'(\tilde T).
\]
Then a Cordoba-style $L^2$ argument shows that for each prism $U$ for which $(\tilde\tubes_X'[U],\tilde Y')_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense (here $\tilde Y'$ denotes the restriction of the shading on $\tilde\tubes_X'$ to $\tilde\tubes_X'[U]$), we have $|Y(U)|\gtrapprox_\delta \delta^{8\eps_2}|U|$. Let $\mathcal{U}$ denote the set of all prisms $U$ for which this holds, as $X$ ranges over the elements of $\mathcal{X}$. Note, however, that the prisms in $\mathcal{U}$ need not be essentially distinct.

[REMOVED b0584]
\medskip

[REMOVED b0585]
\noindent{\bf Step 13}.
Our task in this step is to unwind the various transformations and rescalings from the previous step, and to understand what the prisms $U$ (and their associated shadings $Y(U)$) correspond to in the original space in which the tubes $\tubes$ and prisms $\mathcal{P}$ reside.

[REMOVED b0586]
In Step 12, we fixed a choice of $Z\in\mathcal{Z}$ and $W\in\mathcal{W}_Z$.  Recall that $\tilde \tubes$ comes from $(\mathcal{P}_5\langle Z \rangle )^Z$, and is a set of $\rho \times \rho \times 1$-tubes. We obtained a set $\mathcal{U}=\mathcal{U}_{W,Z}$ of $\rho\times\tilde{\rho}\times 1$ prisms (this $\mathcal{U}$ is different from the set $\mathcal{U}$ in Step 3, the latter $\mathcal{U}$ was defined to introduce $\mathcal{Z}$ and only appeared within Step 3),  and a shading $Y(U)$ on these prisms. These prisms are contained inside $W$. Undoing the linear transformation $\phi_Z$, we have a set $\phi_Z^{-1}(\mathcal{U}_{W,Z})$ of prisms.  After pigeonholing, we may assume that these prisms are of dimensions $\tilde a\times \tilde b\times c$, for some $\tilde a\geq a$ and $\tilde b\geq b$. Since the linear transformation $\phi_Z$ distorts volume by a factor of  $(a/\rho) c^2$, we have that  $(\tilde a \tilde b) = a c \tilde{\rho}$. The dimensions $\tilde a, \tilde b$ depend on the choice of $W$ and $Z$, but after pigeonholing, we may suppose that these values are the same (up to a factor of 2) for all $Z\in\mathcal{Z}$ and all $W\in\mathcal{W}_Z$. We claim (provided $\eps_2$ is chosen sufficiently small compared to $\eps_3$)  that either
\begin{equation}\label{aPrimeSmall}
\tilde a\leq \delta^{-\eps_3}a,
\end{equation}
or else Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds (provided $\alpha$ is chosen sufficiently small, depending on $\eps_3$). The argument is identical to the argument in Step 1 of Lemma \ref{squareGrainsGetLonger}; we refer the reader there for details.

[REMOVED b0587]
Henceforth we shall assume that \eqref{aPrimeSmall} holds. Abusing notation, we will re-define $\tilde\rho = \tilde b/c$; this re-definition might decrease the value of $\tilde\rho$ by as much as $\delta^{\eps_3}$, and \eqref{tildeRhoBig} might be weakened to $\tilde\rho\geq \delta^{-\boldsymbol{\zeta}/400}\rho$. With this re-definition of $\tilde\rho$, we clearly have $\tilde b=\tilde\rho c$.

[REMOVED b0588]
Let
\[
\mathcal{Q} = \bigcup_{Z\in\mathcal{Z}}\bigcup_{W\in\mathcal{W}_Z}\phi_Z^{-1}(\mathcal{U}_{Z,W}).
\]
For each $Q\in\mathcal{Q}$ of the form $Q =\phi_Z^{-1}(U)$, define the shading $Y(Q)=\phi_Z^{-1}(Y(U))$  and define the set $\mathcal{P}_Q\subset \mathcal{P}[Q]$ as $\phi_Z^{-1} (\tilde\tubes_X'[U])$, where $X$ is the $\rho \times \frac{\tau'}{\theta}\rho \times 1$-prism associated to $U$ (see Step 12). Summarizing our conclusions thus far, we have the following.
\begin{itemize}
	\item Each $Q\in\mathcal{Q}$ is a prism of dimensions $\tilde a\times \tilde b\times c$, with $\tilde b =\tilde\rho c$.
	\item For each $Q\in\mathcal{Q}$, there is a set $\mathcal{P}_Q\subset\mathcal{P}[Q]$. Define $\mathcal{P}'=\bigcup_{Q\in\mathcal{Q}}\mathcal{P}_Q$. There is a shading $Y'(P)\subset Y(P)$, so that $(\mathcal{P}',Y')_{a\times b\times c}$ is a $\gtrapprox_\delta \delta^{2\eps_2}$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$.
	\item Each $Q\in\mathcal{Q}$ has a shading $Y(Q)$ given by
	\[
		Y(Q) = \bigcup_{P\in\mathcal{P}_Q}Y'(P).
	\]
	We have $|Y(Q)|\gtrapprox_\delta\delta^{8\eps_2}|Q|$ for each $Q\in\mathcal{Q}$.
	\item For each $Q\in\mathcal{Q}$ and each $x\in Y(Q)$, the prisms $P\in \mathcal{P}_Q$ with $x\in Y'(P)$ point in directions that are broad with error $\lessapprox_\delta 1$ inside a cap of radius $\tilde b/c$ centered at $\operatorname{dir}(Q)$ (these correspond to the tubes $\tilde\tubes'_X[U]$ and their associated shading, which are broad with error $\lessapprox_\delta 1$ inside the $\rho\times\tilde\rho\times 1$ prism $U$).
	\item The refinement of $(\tubes,Y)_\delta$ induced by the refinement $(\mathcal{P}',Y')_{a\times b\times c}$ of $(\mathcal{P},Y)_{a\times b\times c}$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense. If we denote this refinement by $(\tubes',Y')_\delta$, then (by the definition of being an induced refinement) we have
	\[
		\bigcup_{T\in\tubes'}Y'(T)= \bigcup_{Q\in\mathcal{Q}}Y(Q).
	\]
\end{itemize}


### Operation 2: patch `WiderGrainsSmallCKT` (Lemma 8.3)

Submitter's reason (a hint, never evidence): Count repeated directions with their multiplicities.

Removed by this operation (1 blocks):

[REMOVED b0590]
Fix a prism $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ and a point $x\in Y(Q)$. The set of prisms $P\in\mathcal{P}_Q$ with $x\in Y'(P)$ point in directions that satisfy $\angle(\dir(P),\dir(Q))\leq\tilde\rho$, and this set of directions is $\rho$-separated and broad with error $\lessapprox_\delta 1$ at scales $\geq\rho$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$. For each such $P$ (contained in a $\rho$ tube $T_{\rho}$), the set of tubes $T\in\tubes[T_\rho]$ with $x\in Y'(T)$ are broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ at scales $\geq\delta$, inside a cap of diameter $\rho$ centered at $\dir(P)$. Thus by Lemma \ref{broadnessAcrossScales} (broadness combines across scales) and Items (ii) and (iii) of Definition~\ref{twoScaleGrainsDecomp}, we have that the set of tubes $T\in\tubes'$ associated to the point $x\in Y(Q)$ point in directions that are broad with error $\lessapprox_{\delta}\delta^{-2\eps_2}$ at scales $\geq\delta$ inside a cap of diameter $\tilde\rho$ centered at $\dir(Q)$.


### Operation 3: patch `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Use direct incidence estimates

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


### Operation 4: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Count overlaps

Removed: the statement below and its 9 proof blocks (82 lines).

[REMOVED b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}


### Operation 5: remove `prismsWithTangentPlanes` (Corollary 5.13)

Submitter's reason (a hint, never evidence): Count overlaps

Removed: the statement below and its 0 proof blocks (8 lines).

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}


### Operation 6: add `new:weighted-transverse-prisms` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Count overlaps

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N4.1.

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

[NEW a99174d23a98ec81f]
Let $H=1+\max(0,\log(1/a))$, put $h=c_0\lambda b\theta/H$ for a small absolute $c_0$, and write $E_0=Y_0(P_0)$. The angle hypothesis gives $E_0\subset\bigcup_PY(P)$. If $h\leq Ca$ for a fixed large $C$, then $|E_0|\geq\lambda abc\gtrapprox_a\lambda^4 b\theta bc$, proving the result. Otherwise the angle supremum is at least $\theta/2$. Select a dyadic level $\theta_1$ of it retaining mass $\gtrsim |E_0|/H$ and set $r=h/\theta_1$. Then $a\leq r\leq \min(1,b/100)$ for small $c_0$. Discard the strips within $3r$ of the four tangential faces of the base prism. They have volume $O(ra(b+c))\lesssim c_0\lambda abc/H$, so the remaining base set has volume $\gtrsim\lambda abc/H$.

[NEW a1144e36e294f359f]
Tile the base set by cubes of side $r/100$. For each point $y$ in a cube choose an incident prism of angle comparable to $\theta_1$ and take its shading in $B(y,r)$. Regularity gives shaded volume $\gtrapprox_a\lambda ar^2$. These portions lie in $N_{b\theta}(P_0)$: the tangential coordinates stay inside the base faces, and the normal displacement is $O(a+r\theta_1)\leq b\theta$. For each occupied cube, normalize by scaling its normal coordinate by $h^{-1}$ and the two others by $r^{-1}$. In a bounded box the base anchors then have thickness $t=a/h$ and the incident pieces lie in slabs of thickness $O(t)$ with normal tangential projections bounded below. Indeed the scaled normal coefficients are $h$ times the original normal component and $r$ times the tangent components, of magnitude comparable to $\theta_1 r=h$. Each incident piece has normalized shading volume $\gtrapprox_a\lambda t$.

[NEW ad9acb7235af2a9a3]
For a cube with anchor mass $M$, keep one fixed small cap of the incident normals retaining a constant fraction of $M$. In the direction of the cap center's tangential projection, Fubini finds a line with normalized anchor length $\gtrsim M/(ar^2)$, because the transverse area of the base is $O(t)$. Pick $J\gtrsim M/(tr^2a)$ anchors spaced by $t$ on this line and index them in order. If slabs $i,j$ meet, a common point in the bounded box gives $t|i-j|\lesssim t+|v_i-v_j|$ by the two slab equations and the transverse projection bound, where $v_i,v_j$ are the normals. Thus for $|i-j|$ above a constant the overlap volume is $O(t/|i-j|)$ by projection onto the plane of the normals; for closer indices it is $O(t)$. The squared $L^2$ norm of the sum of shadings is $O(Jt\log(2J))$.

[NEW af6f2001abbbc72a7]
Cauchy--Schwarz gives normalized union size $\gtrapprox_a\lambda^2 Jt\gtrapprox_a\lambda^2 M/(ar^2)$, using $J=O(1/t)$ by taking a maximal separated set. Undo the scaling to get $\gtrapprox_a\lambda^2(h/a)M$. The physical neighborhoods for distinct cubes overlap only a bounded number of times. Summing over cubes gives $\gtrapprox_a\lambda^2(h/a)\lambda abc/H\gtrapprox_a\lambda^4 b\theta bc$, which is the claimed bound because $b\theta\geq a$ and $\theta\leq1$.


### Operation 7: add `new:transverse-prism-family` (Corollary N4.2)

Submitter's reason (a hint, never evidence): Count overlaps

New corollary, label `prismsWithTangentPlanes`, printed as Corollary N4.2.

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

[NEW a59bf5e15ba28251f]
For each shaded point of $P_0$, one member of the pair attaining the angular diameter makes angle at least half that diameter with $P_0$. Thus Lemma \ref{OnePrismWithTangentPlanes} applies with $\theta=\max(a/b,\min(1,\theta_{\operatorname{min}}/3))$. Its neighborhood is contained in the one in the claim and has comparable volume.


### Operation 8: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Use rate closure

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


### `WiderGrainsSmallCKT` (Lemma 8.3) after this entry, in full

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

[b0503]
\begin{proof}
\noindent{\bf Step 1.}
Let $0<\eps_1<\cdots <\eps_4$ be small quantities to be chosen below. We will choose $\eps_i$ very small compared to $\eps_{i+1}$ for each $i=1,\ldots, 3$; we will choose $\eps_4$ very small compared to $\eps$; we will choose $\alpha,\eta$ very small compared to $\eps_1$.

[b0504]
First, we may suppose that
\begin{equation}\label{aAlmostDeltaStep3}
a\leq \delta^{1-\eps_1},
\end{equation}
or else Conclusion (A) immediately holds, provided we choose $\alpha$ and $\eta$ sufficiently small depending on $\eps_1$. The argument is identical to the argument in Step 1 of the proof of Lemma \ref{squareGrainsGetLonger}.

[a956d983b88277014]
Choose $\gamma=1/J$ small compared to $\eps_1\min(1,\boldsymbol{\omega}+\boldsymbol{\sigma})$ and use $\tau_i=\delta^{i\gamma}$ for $1\leq i\leq J$. At all these radii, dyadically select the densities of $U=\bigcup_TY(T)$ in balls centered at shaded points, retaining a subpower refinement $(\tubes_1,Y_1)_\delta$ on which each density is comparable to a constant $\lambda_i$. There are $O(\log(1/\delta))$ relevant levels per radius: cubes of diameter $\tau_i$ meeting points of density below $\delta^C$ carry $O(\delta^C)$ total union volume, and tube multiplicity is $O(\delta^{-4})$.

[ad059483aee939b8b]
Independently at each radius, contract the fine configuration by $1/100$ for the auxiliary coarse estimate only. Use unit segments centered at the nearest points to the origin on their axes, with a direction net and transverse lattices of mesh $\tau_i/100$, to cover the contracted fine tubes by actual $\tau_i$-tubes in the unit ball. The contracted axes have length $1/100$ and stay near the origin, so there is room at both ends. Assign each fine tube to one parent, and color the parents by overlap greater than half their volume. This relation forces axes and transverse positions within $O(\tau_i)$ and has bounded degree. Keep a color and then a dyadic assigned population class by shaded mass. These selections retain subpower mass for that radius without changing $(\tubes_1,Y_1)$.

[a0d67d61bbecb3174]
Shade each parent by its intersections with radius-$\tau_i$ balls at retained points, one from each occupied cube of diameter $\tau_i$. They have bounded overlap and intersection volume $\gtrsim\tau_i^3$ in the parent. Each assigned fine tube contributes at most $O(\tau_i|T|)$ per cube, so balance and the retained incidence mass give average coarse density $\gtrapprox_\delta\delta^\eta$. At each coarse shaded point the contracted original union has density $\gtrsim\lambda_i$ in a ball of radius $O(\tau_i)$, by the fine point that generated it. Integrating gives $|U|\gtrsim\lambda_i|\bigcup Y_{\tau_i}|$.

[a48e956ec7750b237]
If $n=\#\tubes$, $N=\#\tubes_{\tau_i}$, $u=|T|$ and $v=|T_{\tau_i}|$, balance and the fine tests give $\CKT(\tubes_{\tau_i})\lessapprox_\delta\delta^{-O(\eta)}Nv/(nu)$ and $\FS(\tubes_{\tau_i})\lessapprox_\delta\delta^{-O(\eta)}$. The retained population is $\gtrapprox_\delta\delta^\eta n$ by shaded mass. Count assigned fine tubes in the inverse images of convex and slab tests. A slab containing a coarse tube has volume comparable to its thickness capped at one, since the tube midpoint is near zero. The inverse strip in the original ball has volume bounded by a constant times the same quantity. Apply $\cE$ with loss $\gamma$ and $\eta$ sufficiently small, since $\tau_i\leq\delta^\gamma$, and insert these upper bounds. The coarse population factor is then $\gtrapprox_\delta\delta^{O(\eta)}(nu)^{1-3\boldsymbol\sigma/2}(\sqrt N\,v)^{\boldsymbol\sigma}$. Testing individual parents gives $Nv\gtrapprox_\delta\delta^{O(\eta)}nu$, so the volume comparison yields
\begin{equation}\label{tubesVolumeBdDensity}
|U|\gtrapprox_\delta\delta^{2\gamma}\lambda_i(\tau_i/\delta)^{\boldsymbol{\omega}+\boldsymbol{\sigma}}\delta^{\boldsymbol{\omega}}nu(n\sqrt u)^{-\boldsymbol{\sigma}}.
\end{equation}

[b0508]
\medskip

[b0509]
\noindent \noindent{\bf Step 2.}
Let $\mathcal{P}_1=\mathcal{P}$. For each $P\in\mathcal{P}_1$, define $Y_1(P) = Y(P)\cap\bigcup_{T\in\tubes_1[T_\rho]}Y_1(T)$, where $T_\rho\in\tubes_\rho$ is the unique $\rho$ tube with $P\in T_\rho$ and $\angle(\dir(P),\dir(T_\rho))\leq 2\rho$. Since $(\tubes_1,Y_1)_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes,Y)_\delta$, by Definition \ref{twoScaleGrainsDecomp} Items  (ii) and (iii) we have that $(\mathcal{P}_1,Y_1)_{a\times b\times c}$ is a $\approx_\delta 1$ refinement of $(\mathcal{P},Y)_{a\times b\times c}$.

[b0510]
Apply Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading) to each shading $Y_1(P),\ P\in\mathcal{P}_1$. This gives us a regular sub-shading $Y_2(P)\subset Y_1(P)$. Let $\mathcal{P}_2\subset\mathcal{P}_1$ be those prisms for which $|Y_2(P)|\geq\delta^{2\eta}|P|$; we have that $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ is a $\gtrsim 1$ refinement of $(\mathcal{P}_1,Y_1)_{a\times b\times c}$.

[b0511]
Let $\mathcal{P}_3=\mathcal{P}_2$. By dyadic pigeonholing, we can select a number $\theta_0\in [\frac{a}{b},1]$ and a $(\log 1/\delta)^{-1}$ refinement $(\mathcal{P}_3,Y_3)_{a\times b\times c}$ of $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ so that for each $x\in\bigcup_{P\in\mathcal{P}_3}Y_3(P)$, we have $\theta(x)\sim\theta_0$, where $\theta(x)$ is as defined in Definition \ref{thetaMinDefn}.

[a01fbb20872ba2314]
If $\theta_0\geq\delta^{-\eps_1}a/b$, choose $P_0$ with $|Y_3(P_0)|\gtrapprox_\delta\delta^{2\eta}|P_0|$, which exists by the retained mass. At every point of $Y_3(P_0)$, one of the two prisms realizing the angular diameter has angle $\gtrsim\theta_0$ to $P_0$. Apply Lemma \ref{OnePrismWithTangentPlanes} with the comparable John box of $P_0$ as base prism, with base shading $Y_3(P_0)$ and the regular shadings $Y_2$ to get density $\gtrapprox_\delta\delta^{8\eta}$ of $\bigcup_PY_2(P)$ in a fixed dilation of $N_R(P_0)$ at $R\sim b\theta_0$. Choose the mesh radius $\tau_i\leq R$ immediately below $R$. A grid of cubes of diameter $\tau_i$ covers this neighborhood with total volume $O(|N_R(P_0)|)$, since all principal dimensions are at least $\tau_i$. One cube therefore has the indicated density. A point of the retained union in that cube centers a ball of radius $\tau_i$ containing the cube. Since $\bigcup_PY_2(P)\subset\bigcup_TY_1(T)$, this gives $\lambda_i\gtrapprox_\delta\delta^{8\eta}$ by the mesh regularization. Now $\tau_i\gtrsim\delta^\gamma R\gtrsim\delta^{1-\eps_1+\gamma}$, so \eqref{tubesVolumeBdDensity} proves (A) for the chosen $\gamma$ and sufficiently small $\eta,\alpha$.

[b0517]
Henceforth we shall suppose that $\theta_0\leq \delta^{-\eps_1}(a/b)$, i.e.
\begin{equation}
\sup_x \sup_{P,P'\in (\mathcal{P}_3)_{Y_3}(x)}\angle\big(\Pi(P),\ \Pi(P')\big) \leq \delta^{-\eps_1}(a/b).
\end{equation}

[b0518]
\medskip

[b0519]
\noindent{\bf Step 3.}
Recall the discussion following Definition \ref{defnPSquare} (the quantity ``$K$'' in that discussion is $\delta^{-\eps_1}$ in this context); after replacing $(\mathcal{P}_3,Y_3)_{a\times b\times c}$ by a $\sim 1$ refinement, which we will denote by $(\mathcal{P}_4,Y_4)_{a\times b\times c}$ (which in turn induces a $\sim 1$ refinement $(\tubes_4,Y_4)_\delta$ of $(\tubes_1,Y_1)_\delta)$, we can find a set $\mathcal{U}$ of pairwise distinct prisms of dimensions $\delta^{-\eps_1}\frac{ac}{b} \times c\times c$ so that the following holds.
\begin{itemize}
	\item[(a)] The sets $\{\mathcal{P}_4\langle U\rangle\colon U\in \mathcal{U}\}$ are a partition  of $\mathcal{P}_4$.
	\item[(b)] The sets $\big\{\bigcup_{P\in\mathcal{P}_4\langle U\rangle }Y_4(P)\colon  U\in\mathcal{U}\big\}$ are disjoint.
\end{itemize}

[b0520]
Each $U\in\mathcal{U}$ is a prism of dimensions $\delta^{-\eps_1}\frac{ac}{b} \times c\times c=\delta^{-\eps_1}\frac{a}{\rho} \times c\times c$. Thus for each $U\in\mathcal{U}$, there is a set $\{Z\}$ of $\lesssim\delta^{-3\eps_1}$ prisms of dimensions comparable to $\frac{a}{\rho}\times c\times c$ with the property that for each $P\in\mathcal{P}_4\langle U\rangle$, there is a prism $Z$ from this collection with $\square(P)\subset Z$ (recall that $\rho = b/c$, and thus $\square(P)$ is a prism of dimensions comparable to $\frac{a}{\rho}\times c\times c$).

[b0521]
Let $Z_U$ be a prism of dimensions comparable to $\frac{a}{\rho}\times c\times c$ that maximizes
\[
\#\{ P\in \mathcal{P}_4\colon \square(P)\subset Z\},
\]
so in particular $\#\mathcal{P}_4\langle Z_U\rangle \gtrsim\delta^{3\eps_1}(\#\mathcal{P}_4\langle U\rangle )$. Let $\mathcal{Z} = \{Z_U\colon U\in\mathcal{U}\}$; let $\mathcal{P}_5=\bigcup_{U\in\mathcal{U}}\mathcal{P}_4\langle Z_U\rangle $; and let $Y_5$ be the restriction of $Y_4$ to $\mathcal{P}_5$. Then $(\mathcal{P}_5,Y_5)_{a\times b\times c}$ is a $\gtrsim\delta^{3\eps_1}$ refinement of $(\mathcal{P}_4,Y_4)_{a\times b\times c}$, and we have the following analogue of Items (a) and (b).

[b0522]
\begin{itemize}
	\item[(a$'$)] The sets $\{\mathcal{P}_4\langle Z\rangle\colon Z\in \mathcal{Z}\}$ become a partition  of $\mathcal{P}_5$.
	\item[(b$'$)] The sets $\big\{\bigcup_{P\in\mathcal{P}_5\langle Z\rangle }Y_5(P)\colon Z\in\mathcal{Z}\big\}$ are disjoint.
\end{itemize}

[b0523]
For each $Z\in\mathcal{Z}$, the sets in $(\mathcal{P}_5\langle Z\rangle)^Z$ are convex sets of dimensions comparable to $\rho\times\rho\times 1$, i.e. the sets are comparable to $\rho$ tubes. To record this useful fact, we will define $(\tilde\tubes_Z, \tilde Y_5)_{\rho} = ((\mathcal{P}_5\langle Z\rangle)^Z,Y_5^Z)_{\rho\times\rho\times 1}$.

[b0524]
After replacing $(\mathcal{P}_5,Y_5)_{a\times b\times c}$ and $\mathcal{Z}$ with $\approx_\delta 1$ refinements, we may suppose that each set $\tilde\tubes_Z$ has approximately the same size (up to a factor of 2) for each $Z\in\mathcal{Z}$, and similarly each set $|\tilde Y_5(\tilde T)|$ has approximately the same size for each $\tilde T\in\tilde\tubes_Z$. Furthermore, we can suppose that each pair  $(\tilde\tubes_Z, \tilde Y_5)_{\rho}$ is $\gtrapprox_\delta \delta^{\eta}$ dense (indeed, recall that $(\mathcal{P},Y)_{a\times b\times c}$ is $\delta^\eta$ dense;  $(\mathcal{P}_4,Y_4)_{a\times b\times c}$  is a $\gtrapprox_{\delta}1$-refinement of $(\mathcal{P},Y)_{a\times b\times c}$; and $(\mathcal{P}_5\langle Z\rangle,Y_5)_{a\times b\times c}$ is a $\approx_\delta 1$ refinement of $(\mathcal{P}_4  \langle Z\rangle,Y_4)_{a\times b\times c}$).

[b0525]
\medskip

[b0526]
\noindent{\bf Step 4.}
For notational convenience, we will fix a prism $Z\in\mathcal{Z}$. In what follows, we will find certain quantities (for example certain scales, multiplicities, etc.), and navigate between different cases depending on the specifics of the arrangement $\tilde\tubes_Z$. However, by pigeonholing the set $\mathcal{Z}$, we may suppose that all quantities described below are the same (up to a factor of 2) for each $Z\in\mathcal{Z}$, and thus the same cases occur for each $Z\in\mathcal{Z}$.

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,

[b0528]
\begin{equation}\label{tubesInW}
\CKT(\tilde\tubes'_Z)\leq m,\quad\textrm{and}\quad \#\tilde\tubes_Z'[W]\approx_\delta m \frac{|W|}{|\tilde T|}\quad\ \textrm{for each}\ W\in\mathcal{W}_Z.
\end{equation}

[b0529]
We first consider the case where
\begin{equation}\label{mSmall}
m\leq\delta^{-\boldsymbol{\zeta}}.
\end{equation}
Our goal is to show that Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} holds.

[b0530]
As described at the beginning of Step 4, we can suppose that \eqref{mSmall} is true for at least half the prisms $Z\in\mathcal{Z}$. Let $\mathcal{P}_6\subset\mathcal{P}_5$ be given by $\mathcal{P}_6=\bigcup_Z \phi_Z^{-1}(\tilde\tubes_Z')$, where the union is taken over those prisms in $\mathcal{Z}$ for which \eqref{mSmall} holds (note that $\mathcal{P}_6\subset\mathcal{P}_5$, since each tube in $\tilde \tubes_Z'\subset \tilde \tubes_Z$ is the image of a prism from $\mathcal{P}_5$ under the map $\phi_Z$). Let $Y_6$ be the restriction of $Y_5$ to $\mathcal{P}_6$.

[b0531]
We have that $(\mathcal{P}_6,Y_6)_{a\times b\times c}$ is a $\gtrapprox_\delta 1$ refinement of $(\mathcal{P}_5,Y_5)$. Undoing the scaling $\phi_Z$,
 we have that for each $P\in\mathcal{P}_6$,
\[
\CKT\big(\mathcal{P}_6\langle 2\square(P)\rangle \big) \lesssim \sup_{Z\in\mathcal{Z}}\CKT(\mathcal{P}_6\langle Z\rangle)\leq m.
\]
We conclude that
\[
\CKT^{\operatorname{loc}}(\mathcal{P}_6)\lesssim m.
\]

[b0532]
Applying a final dyadic pigeonholing, we can select a $\approx_\delta 1$ refinement $(\mathcal{P}',Y')_{a\times b\times c}$ of $(\mathcal{P}_6,Y_6)_{a\times b\times c}$ (this in turn induces a   $\gtrapprox_{\delta} \delta^{3\eps_1}$ refinement $(\tubes',Y')_\delta$ of $(\tubes_4,Y_4)_\delta$) and a set $\tubes_\rho'\subset\tubes_\rho$ so that the following holds: $\tubes_\rho'$ is a balanced partitioning cover of $(\tubes',Y')_\delta$, and $(\mathcal{P}',Y')_{a\times b\times c}$ is a robustly $\approx_\delta \delta^{3\eps_1}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes'_\rho$.

[b0533]
Since $\CKT^{\operatorname{loc}}(\mathcal{P}')\lesssim m$, Conclusion (B), Item (iv) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. $(\mathcal{P}',Y')_{a\times b\times c}$ satisfies Conclusion (B), Item (iii) by construction. $(\tubes',Y')_\delta$ satisfies Conclusion (B), Item (i), provided $\eps_1$ is chosen sufficiently small depending on $\eps$.  Finally, since
\[
\#\big(\tubes'[T_\rho]_{Y'}(x)\big)\gtrapprox_\delta\delta^{3\eps_1} \#(\tubes[T_\rho])_Y(x)\quad\textrm{for every}\ T_\rho\in\tubes_\rho'\ \textrm{and every}\ x\in\bigcup_{T\in\tubes'[T_\rho]}Y'(T),
\]
and since (by hypothesis) $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to $\tubes_\rho$, we conclude that $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta\delta^{-\eta-3 \eps_1}$ relative to $\tubes_\rho'$. We will select $\eta$ and $\eps_1$ sufficiently small so that this quantity is $\leq\delta^{-\eps}$. This verifies Conclusion (B), Item (ii) \footnote{To be precise, we can only ensure that the error is $\leq\delta^{-\eps}$ provided $\delta>0$ is sufficiently small, depending on the implicit constant in the above $\gtrapprox$ notation. However if this fails then Conclusion (A) holds, provided we select $\kappa>0$ sufficiently small.}.

[b0534]
In summary, if \eqref{mSmall} holds, then Conclusion (B) of Lemma \ref{WiderGrainsSmallCKT} is satisfied. Henceforth we will suppose that \eqref{mSmall} fails, i.e.
\begin{equation}\label{mLarge}
m > \delta^{-\boldsymbol{\zeta}}.
\end{equation}

[b0535]
\medskip

[b0536]
\noindent{\bf Step 5.}
In Step 4, we fixed a choice of prism $Z\in\mathcal{Z}$. We will continue to fix this choice of $Z$, and in additional we will fix a choice of $W\in\mathcal{W}_Z$. As in Step 4, we can assume (by dyadic pigeonholing) that all relevant scales, multiplicities, etc.~are approximately the same (up to a factor of 2) for each $Z\in\mathcal{Z}$ and each $W\in\mathcal{W}_Z$).

[b0537]
In the arguments that follow, we will analyze the pairs $(\tilde\tubes'_Z[W],\tilde Y_5)_\rho$ constructed in Step 4. For notational convenience, we will refer to such a pair as $(\tilde\tubes,\tilde Y)_\rho$. Recall that this pair is $\gtrapprox_\delta \delta^{\eta}$ dense; the cardinality of $\tilde\tubes$ is given by \eqref{tubesInW}; and $m$ satisfies \eqref{mLarge}. In particular, we have
\begin{equation}\label{CFCTildeTubes}
\CFC(\tilde\tubes^W)\lessapprox_\delta 1.
\end{equation}

[a36db96158c4a9c7a]
For sufficiently small $\rho$, contract the normalized grains into the central quarter-ball and extend each contracted principal axis about its nearest point to the origin to a unit segment. Its $C\rho$ neighborhood contains the contracted grain. Conflicts between these tubes force their original axes within $O(\rho)$ in angle and transverse position. In these coordinates, the comparable original grains pack at bounded multiplicity by essential distinctness. Keep one conflict color by shaded mass, and shade each resulting tube by its contracted grain shading. Apply Corollary \ref{coveringTubesBroadCor} to these tubes with an auxiliary $\zeta_*\leq\boldsymbol{\zeta}$ so that its broadness exponent $\boldsymbol{\beta}=\boldsymbol{\omega}\zeta_*/100<\min(\boldsymbol{\zeta}\boldsymbol{\sigma},\boldsymbol{\omega})/100$. Use this exponent in Steps 5--11 and keep $\boldsymbol{\zeta}$ in the geometric thresholds. Pull the shadings and the parent cover back by the homothety. Color the pulled-back parents by conflicts when they contain a common grain. Its definite length forces axes within $O(\tau)$ in angle and transverse distance, so the same packing bounds the degree. Retain one color by mass, leaving each surviving group intact. The grains therefore have a partitioning cover. Denote its scale and family by $\tau,\tubes_\tau$. The output is broad with subpower error relative to this cover, and
\begin{equation}\label{boundedOverlapSets}
\sup_x\#\{T_\tau\in\tubes_\tau:x\in\bigcup_{\tilde T\in\tilde\tubes[T_\tau]}\tilde Y(\tilde T)\}
\lessapprox_\delta \tau^{-\boldsymbol{\beta}}.
\end{equation}
Under \eqref{tauNotTooSmall} this is at most $\delta^{-\boldsymbol{\beta}}$ for small $\delta$; in the opposite case the subpower factor is absorbed by the margin in $\delta^{-\boldsymbol{\omega}/2}$. For $\rho$ bounded below by the construction's fixed cutoff, use the bounded ambient ball as a single parent at nominal scale $\tau=1$. The grain family in that parent is broad with constant error because all tested cap radii are at least $\rho$.

[b0539]
We claim that
\begin{equation}\label{tauNotTooSmall}
\tau\geq \rho^{1-\boldsymbol{\omega}/8},
\end{equation}
or else Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds, and we are done. To verify this claim, note that if \eqref{tauNotTooSmall} failed, then the sets $\{\tilde Y(\tilde T)\colon \tilde T\in\tilde\tubes\}$ are $\lesssim \rho^{-\boldsymbol{\omega}/4}\tau^{-\boldsymbol{\beta}}\leq\delta^{-\boldsymbol{\omega}/2}$ overlapping; but this fact, combined with Item (b$'$) from Step 3, gives Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT}.

[b0540]
\medskip

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}

[a10fdb79971aeda14]
Dyadically select common dimensions $\theta\times\tau'\times1$ of the factors by shaded mass at subpower cost. We have $\tau'\leq\tau$ by containment. At each point in a $\tau$ parent the refined incidences belong to a single factor by \eqref{disjointSetsV}, so their directions lie in a radius-$O(\tau')$ cap. Relative broadness before the factoring bounds the refined count by $\lessapprox_\delta(\tau'/\tau)^{\boldsymbol\beta}$ times the original count, since essentially distinct parallel tubes have bounded multiplicity at a point. Integration over the parents and the retained mass give
\begin{equation}\label{tauPrimeSize}
\delta^{\eps_2/\boldsymbol\beta}\tau\lessapprox_\delta\tau'\leq\tau.
\end{equation}

[b0543]
Let $\tilde\tubes'$ be the union of the sets $\tilde\tubes'[T_\tau]$, as $T_\tau$ ranges over the elements of $\tubes_\tau$. Let $\tilde Y'$ be the associated shading on $\tilde\tubes'$ coming from the pairs $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$. Abusing notation, we will rename this pair $(\tilde\tubes,\tilde Y)_\rho$. At this point in the argument, this pair is $\gtrapprox_\delta \delta^{\eta+ \eps_2}\geq \delta^{2\eps_2}$ dense.

[b0544]
\medskip

[b0545]
\noindent{\bf Step 7.}
We first consider the case where the prisms $\mathcal{V}_{T_\tau}$ from Step 6 are almost tubes, in the sense that
\begin{equation}\label{thetaBig}
\theta\geq \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
If \eqref{thetaBig} is true, then each set $\tilde\tubes^V$ consists of prisms of dimensions $\frac{\rho}{\tau'}\times\frac{\rho}{\theta}\times 1$. The pair $(\tilde\tubes^V,\tilde Y^V)_{\rho/\tau'\times  \rho/\theta \times 1}$ is $\gtrapprox_\delta\delta^{2\eps_2}$ dense. Let us suppose for the moment that
\begin{equation}\label{rhoSmallDeltaSqrtEps2}
\rho\leq\delta^{\sqrt \eps_2}.
\end{equation}
If we select $\eps_2$ sufficiently small so that $\eps_2 \leq \frac{1}{2}\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}$, and hence $\frac{8\eps_2\boldsymbol{\beta}}{\sqrt\eps_2 \boldsymbol{\beta}\boldsymbol{\omega}-8\eps_2}\leq \frac{16\sqrt\eps_2}{\boldsymbol{\omega}}$, then by \eqref{tauNotTooSmall} and \eqref{tauPrimeSize}, we have $\delta^{2\eps_2}\geq \big(\frac{\rho}{\tau'}\big)^{\frac{32\sqrt{\eps_2}}{\boldsymbol{\omega}}}$.

[b0546]
Thus if $\eps_2$ is chosen sufficiently small compared to $\eps_3$ and $\boldsymbol{\omega}$, and if \eqref{rhoSmallDeltaSqrtEps2} is true, then we can apply the estimate $\cF(\boldsymbol{\sigma},\boldsymbol{\omega})$ (recall Definition \ref{defnF} and Remark \ref{discussionOfDRemark}, Situation 3) to estimate the volume of each (rescaled) set $(\tilde\tubes^V,\tilde Y^V)_{\rho/\tau'\times \rho/\theta \times 1}$, with $\eps_3$ in place of $\eps$ and $32\sqrt{\eps_2}/\boldsymbol{\omega}$ in place of $\eta$. This gives the estimate
\begin{equation}\label{volumeBoundTV}
\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y^V(\tilde T^V)\Big| \gtrsim \delta^{\eps_3}\Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} \tilde m^{-1} (\#\tilde\tubes[V])|\tilde T^V|\Big(\tilde m^{-3/2} \tilde \ell (\#\tilde\tubes[V])|\tilde T^V|^{1/2}\Big)^{-\boldsymbol{\sigma}},
\end{equation}
where we define
\begin{equation}\label{tildeMTildeLDefn}
\tilde m = \CKT(\tilde\tubes[V])\leq \CKT(\tilde\tubes) \leq  m\quad\textrm{and}\quad \tilde\ell = \FS(\tilde\tubes[V])\lesssim \delta^{-\eps_2}.
\end{equation}
(for the first inequality, we used \eqref{tubesInW}). On the other hand, if \eqref{rhoSmallDeltaSqrtEps2} is false, then \eqref{volumeBoundTV} follows from the fact that the LHS of \eqref{volumeBoundTV} is bounded below by the volume of a single shading $|\tilde Y^V(T^V)|$, and we can select a tube with volume
\begin{equation}\label{volumeOfASingleShading}
|\tilde Y^V(T^V)| \gtrapprox \delta^{2\eps_2}|T^V| = \delta^{2\eps_2}\frac{\rho^2}{\tau'\theta} \geq \delta^{2\eps_2}\rho^2\geq \delta^{3\eps_2}\geq\delta^{\eps_3} .
\end{equation}
Since $\sigma \in (0, 2/3]$, by Remark~\ref{rmk: RHSF} and Remark \ref{discussionOfDRemark}, Situation 3,
\begin{equation}\label{complicatedBdBy1}
\tilde m^{-1}(\#\tilde\tubes[V])|\tilde T^V|\Big(\tilde m^{-3/2} \tilde \ell (\#\tilde\tubes[V])|\tilde T^V|^{1/2}\Big)^{-\boldsymbol{\sigma}}
 \lesssim 1.
\end{equation}

[b0547]
Combining \eqref{volumeOfASingleShading} and \eqref{complicatedBdBy1} establishes \eqref{volumeBoundTV} in the case where \eqref{rhoSmallDeltaSqrtEps2} is false. We conclude that \eqref{volumeBoundTV} holds, independently of whether \eqref{rhoSmallDeltaSqrtEps2} is true or false.

[b0548]
Undoing the scaling $\phi_V$ and substituting the values of $\tilde m$ and $\tilde \ell$ from \eqref{tildeMTildeLDefn}, we have
\begin{equation}\label{boundForTildeTInsideV}
\Big| \bigcup_{\tilde T\in\tilde\tubes[V]}\tilde Y(\tilde T)\Big|
\gtrsim \delta^{2\eps_3} \Big(\frac{\rho}{\theta}\Big)^{\boldsymbol{\omega}} m^{-1}(\#\tilde\tubes[V])|\tilde T|\Big( m^{-3/2} (\#\tilde\tubes[V])\frac{|\tilde T|^{1/2}}{|V|^{1/2}}\Big)^{-\boldsymbol{\sigma}}.
\end{equation}

[a4d377f59997def1c]
Put $p=|\tilde T|$ and $n_V=\#\tilde\tubes[V]$. Testing $V$ in the convex Katz--Tao axiom gives $n_Vp\lesssim m|V|$. Thus the bracket in \eqref{boundForTildeTInsideV} is at most $O(m^{-1/2}\sqrt{|V|/p})$. Since $m>\delta^{-\boldsymbol\zeta}$ and $|V|\lesssim\delta^{-\boldsymbol\zeta/10}\theta^2$ by \eqref{thetaBig}, its negative power contributes at least $\gtrsim\delta^{-9\boldsymbol\zeta\boldsymbol\sigma/20}(\rho/\theta)^{\boldsymbol\sigma}$. Sum \eqref{boundForTildeTInsideV} using disjointness within each $T_\tau$ and overlap at most $\delta^{-\boldsymbol\beta}$ across $T_\tau$. The retained mass in Step 6 and \eqref{tubesInW} give $\sum_V n_Vp\gtrapprox_\delta\delta^{2\eps_2}m|W|$. With $\eps_2$ sufficiently small, the result is
\begin{equation}\label{volumeBdTildeTubesMore}
\Big|\bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big|\gtrapprox_\delta \delta^{2\eps_3+\boldsymbol\beta-\boldsymbol\zeta\boldsymbol\sigma/4}(\rho/\theta)^{\boldsymbol\omega+\boldsymbol\sigma}|W|.
\end{equation}

[b0550]
\medskip

[a4fe0cbb2d8aeb089]
{\bf Step 8.} We use one pullback comparison in both almost-round estimates. Suppose $S\subset W$ has preimage under $\phi_Z$ contained in $\bigcup_TY_1(T)$, and $|S|\gtrapprox_\delta\delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5}(\rho/q)^{\boldsymbol{\omega}+\boldsymbol{\sigma}}|W|$ for $\rho\leq q\leq s$. Take the mesh radius $\tau_i\leq qa/\rho$ immediately below $qa/\rho$. The shortest John axis of $\phi_Z^{-1}W$ is $\gtrsim sa/\rho\gtrsim\tau_i$. Cover that body by cubes of diameter $\tau_i$ in its John coordinates of total volume $O(|\phi_Z^{-1}W|)$. Every cube meeting the preimage of $S$ lies in a radius-$\tau_i$ ball centered on the retained union, hence contains at most $O(\lambda_i\tau_i^3)$ of it. Canceling the Jacobian gives $\lambda_i\gtrsim |S|/|W|$. Since $\tau_i\gtrsim\delta^\gamma qa/\rho$ and $a\geq\delta$, the bracket in \eqref{tubesVolumeBdDensity} is at least $\gtrapprox_\delta\delta^{-\boldsymbol{\zeta}\boldsymbol{\sigma}/5+\gamma(\boldsymbol{\omega}+\boldsymbol{\sigma})}$, proving (A) when $\gamma,\alpha$ are sufficiently small.

[a43f3a2a616341750]
Apply the comparison to \eqref{volumeBdTildeTubesMore} with $q=\theta$. Here $\rho\leq\theta\leq s$, and the inverse images of the shadings are retained grain shadings and hence lie in $\bigcup_TY_1(T)$. The losses $2\eps_3+\boldsymbol{\beta}$ fit within the margin between $\boldsymbol{\zeta}\boldsymbol{\sigma}/4$ and $\boldsymbol{\zeta}\boldsymbol{\sigma}/5$. This completes the case of \eqref{thetaBig}.

[b0555]
\medskip

[b0556]
\noindent{\bf Step 9.}
We shall now return to the start of Step 7, except, instead of assuming \eqref{thetaBig}, we will instead suppose that
\begin{equation}\label{thetaSmall}
\theta< \delta^{\boldsymbol{\zeta}/10} \tau'.
\end{equation}
Informally, \eqref{thetaSmall} says that the prisms $V\in\mathcal{V}_{T_\tau}$ are flat.

[b0557]
Recall that in Steps 4 and 5, we fixed a prism $Z\in\mathcal{Z}$ and a prism $W\in\mathcal{W}_Z$.  In this step, we will fix a $\tau$ tube $T_{\tau}\in \tubes_{\tau}$ and a $\theta\times\tau'\times 1$ prism $V\in\mathcal{V}_{T_{\tau}}$. Define $\tubes^\dag = \tilde\tubes[V]$ and let $Y^\dag$ be the restriction of $\tilde Y$ to $\tubes^\dag$. Thus $(\tubes^\dag,Y^\dag)_{\rho}$ is a set of $\rho$ tubes contained in $V$, and
\begin{equation}\label{goodFSConstant}
\FS( (\tubes^\dag)^V)\lessapprox_\delta \delta^{-\eps_2}.
\end{equation}
After pigeonholing, we may suppose that $(\tubes^\dag,Y^\dag)_{\rho}$ is $\gtrapprox_\delta\delta^{2\eps_2}$ dense.
For each ``stem'' $T^\dag_0 \in \tubes^\dag$, define the ``hairbrush''
\[
\mathcal{H}(T^\dag_0)=\{T^\dag\in\tubes^\dag\colon Y^\dag(T_0^{\dag} )\cap Y^\dag(T^{\dag})\neq\emptyset\}.
\]
We claim that for each tube $T^\dag_0\in\tubes^\dag$, the set
\begin{equation}\label{shadingOfX}
N_{(\tau'/\theta)\rho }(T^\dag_0) \cap \bigcup_{T^{\dag} \in\mathcal{H}(T^\dag_0)}Y^\dag(T^\dag)
\end{equation}
is contained in a rectangular prism of dimensions comparable to $\rho\times (\tau' /\theta)\rho \times 1$; we will call this rectangular prism $X=X(T^{\dag}_0)$. This claim follows from straightforward geometric considerations --- See Figure \ref{boxControllsHairbrushFigure}. Define $Y(X)$ to be the set \eqref{shadingOfX}, so $Y(X)\subset X$.

[b0558]
\begin{figure}[h!]
\centering
\begin{overpic}[scale=0.5]{box_controlls_hairbrush}
 \put (3,72) {$X(T^{\dag}_0)$}
 \put (12,54) {$T^{\dag}_0$}
 \put (73,53) {$V$}
\end{overpic}
\caption{All tubes (red) in this figure intersect the stem tube $T^\dag_0$ (black). Since each tube is contained in the $\theta\times\tau'\times 1$ prism $V$, each tube makes angle $\lesssim \theta/\tau'$ with the plane $\Pi(V)$. Since each red tube intersect $T^\dag_0$, the union of these tubes, intersected with the $(\tau'/\theta)\rho$ neighbourhood of $T^\dag_0$, are contained in the prism $X=X(T^{\dag}_0)$ (green) of dimensions $\frac{\theta}{\tau'}\cdot (\frac{\tau'}{\theta})\rho \times   (\frac{\tau'}{\theta})\rho \times 1=\rho\times  (\frac{\tau'}{\theta})\rho \times 1$.
}
\label{boxControllsHairbrushFigure}
\end{figure}

[b0559]
Next, we claim that if $\eps_2$ is chosen sufficiently small compared to $\eps_3$, then for a $\gtrapprox_\delta 1$ fraction of the tubes $T^\dag_0\in \tubes^{\dag}$ we have
\begin{equation}\label{YXBigShading}
| Y(X)| \gtrapprox_\delta \delta^{\eps_3}|X|,\quad \textrm{where}\ X = X(T^\dag_0).
\end{equation}
The estimate \eqref{YXBigShading} says that the shading $Y(X)$ is $\gtrapprox_\delta \delta^{\eps_3}$ dense. This is a standard Cordoba-type $L^2$ argument. In brief, let $Y^\ddag(T^\dag)\subset Y^\dag(T^\dag),\  T^\dag\in\tubes^\dag$ be a regular shading, in the sense of Definition \ref{regularShading}, with $|Y^\ddag(T^\dag)|\geq \frac{1}{2}|Y^\dag(T^\dag)|$. By pigeonholing, a $\gtrapprox_\delta 1$ fraction of the tubes $T^\dag_0\in \tubes^{\dag}$ satisfy
\begin{equation}\label{stillHighMult}
|\{x\in Y^\dag(T^\dag_0)\colon \# \tubes^\dag_{Y^\ddag}(x) \geq \frac{1}{4} \#\tubes^\dag_{Y^\dag}(x)\}| \gtrapprox_\delta\delta^{2\eps_1}|T^\dag_0|.
\end{equation}
For each point $x$ in the set on the LHS of \eqref{stillHighMult}, we can select a tube $T^\dag\in\tubes^\dag$ with $x\in Y^{\ddag}(T)$ and $\angle(\dir(T^\dag_0),\dir(T^\dag))\gtrapprox_\delta \tau$ (recall that in Step 5, we refined our pair $(\tilde\tubes,\tilde Y)_\rho$ to be broad with error $\lessapprox_\delta 1$ relative to $\tubes_\tau$). We now choose a $\delta/\tau$-separated set of points from the LHS of \eqref{stillHighMult}, and consider the corresponding tubes $\{T^\dag\}$. Since each shading $Y^{\ddag}(T^\dag)$ is regular, we have  that the sum of the volumes of these shadings, restricted to $X$, has volume $\gtrapprox_\delta \delta^{2\eps_1}|X|$:
\[
\sum_{\{T^{\dag}\} } |Y^{\ddag}(T^{\dag})\cap X| \gtrapprox_\delta \delta^{2\eps_1}|X|.
\]
Finally, we use a Cordoba-style $L^2$ argument to show that the corresponding shadings $\{Y^{\ddag}(T)\}$ are almost disjoint inside $X$; this gives \eqref{YXBigShading}.

[b0560]
Abusing notation, we will refine $\tubes^{\dag}$ so that each $T^\dag\in\tubes^\dag$ satisfies \eqref{YXBigShading}. By dyadic pigeonholing and replacing $\tubes^\dag$ by a $\approx_\delta 1$ refinement (abusing notation, we will continue to refer to this set as $\tubes^\dag$), we can select a number $M$ and a set $\mathcal{X}$ of essentially distinct $\rho\times\frac{\tau' \rho}{\theta}\times 1$ prisms of cardinality $\#\mathcal{X}=M^{-1}(\#\tubes^\dag)$, so that
\begin{itemize}
	\item[(a)] For each $X\in\mathcal{X}$, there are $\sim M$ tubes $T^\dag\in\tubes^\dag$ with $T^\dag\subset X$ and $X(T^\dag)$ comparable to $X$. Denote this latter set by $\tubes^\dag_X$.
	\item[(b)] Each set $\tubes^\dag[X],\ X\in\mathcal{X}$ has the same cardinality (up to a factor of 2).
\end{itemize}
Note that $\tubes^\dag_X\subset\tubes^\dag[X]$, but the two sets need not be equal; it could be the case that $\#\tubes^\dag[X]$ is much larger than $\#\mathcal{X}$. In particular, $\tubes^\dag = \bigsqcup_{X\in\mathcal{X}}\tubes^\dag_X$, but $\mathcal{X}$ might not be a partitioning cover of $\tubes^\dag$. For example, there could exist a tube in $\mathbb{T}^{\dag}[X]$ that is contained in a different prism $V'$; such a tube will be also be contained in the set $\mathbb{T}^{\dag}_{X'},$ where $X'$ a prism with orientation compatible with $V'$ (recall Figure \ref{boxControllsHairbrushFigure}). In particular, it is possible that $X$ and $X'$ intersect transversely.

[b0561]
\medskip

[b0562]
\noindent{\bf Step 10.}
In Step 9 we fixed a choice of $\tau$ tube $T_{\tau}\in \tubes_{\tau}$ and a $\theta\times\tau'\times 1$ prism $V\in\mathcal{V}_{T_{\tau}}$. We then constructed a pair $(\mathcal{X},Y)_{\rho\times\frac{\tau'}{\theta}\rho\times 1}$. The set $\mathcal{X}$ depended on the choice of prism $V\in\mathcal{V}_{T_{\tau}}$; we will highlight this dependence by writing $\mathcal{X}_V$. In this step we will analyze the interaction between different collections $\mathcal{X}_V$.

[b0563]
Define $\mathcal{V} = \bigcup_{T_\tau\in\tubes_\tau}\mathcal{V}_{T_\tau}$. Note that $\mathcal{V}$ is a set of $\theta\times\tau'\times 1$ prisms contained in $W$ (the set $W$ was fixed at Step 5). The quantity $M$ from Step 9 depends on the choice of $V$, but after pigeonholing and refining $\mathcal{V}$ we may suppose that this number is the same (up to a factor of 2) for every $V\in\mathcal{V}$.

[b0564]
We will first  consider the case where
\begin{equation}\label{notTooMuchOverlap}
\# \mathbb{T}^{\dag}_X \sim M \leq \delta^{-\boldsymbol{\zeta}/100}\frac{|X|}{|T^\dag|}.
\end{equation}
We will show that Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds.

[b0565]
Recall from Figure \ref{boxControllsHairbrushFigure} that the prisms $X\in\mathcal{X}_V$ and $V$ have compatible orientations, in the sense that $X^V$ is a prism of dimensions comparable to $\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1$. Thus we will refer to the set $(\mathcal{X}_V^V,Y^V)_{\frac{\rho}{\theta}\times \frac{\rho}{\theta}\times 1})$ as $(\tubes_{\frac{\rho}{\theta},V},Y_V)_{\frac{\rho}{\theta}}$.

[b0566]
We claim that
\begin{equation}\label{minOverlappingVs}
		\textrm{the sets}\ \Big\{\ \bigcup_{ X\in \mathcal{X}_V} Y(  X),\ V\in\mathcal{V}\Big\}\quad\textrm{are}\ \leq\delta^{-\boldsymbol{\beta}}\ \textrm{overlapping}.
	\end{equation}
This claim follows from combining \eqref{boundedOverlapSets} and \eqref{disjointSetsV} (and noting that $\tau^{-\boldsymbol{\beta}}\leq \delta^{-\boldsymbol{\beta}}$).

[a6a4c02237ef51177]
Set $r=\rho/\theta$, $v=|X|\sim\rho^2\tau'/\theta$, $p=|\tilde T|\sim\rho^2$, and $k=mv/(Mp)$. Write $n_V=\#\mathcal X_V$. A convex body containing a subcollection of the $X$'s in $\mathcal X_V$ contains $\gtrsim M$ assigned tubes per $X$, with no repetitions by Step 9. The Katz--Tao test on those tubes, after the affine normalization and a fixed contraction of the normalized boxes into the central half-ball, gives $\CKT(\tubes_{r,V})\lesssim k$. Testing $V$ itself gives $Mn_Vp\lesssim m|V|$. Also $\sum_V n_V\gtrapprox_\delta \delta^{2\eps_2}m|W|/(Mp)$, since the assignments retain a subpower fraction of the tubes after Step 6, whose mass and the initial count in \eqref{tubesInW} give the factor $\delta^{2\eps_2}$. Finally, \eqref{notTooMuchOverlap} and \eqref{mLarge} give $k\gtrsim \delta^{-99\boldsymbol{\zeta}/100}$. A slab test containing a contracted box pulls back to a strip of width $O(|S|)$, since the box is in the central half-ball. It counts the $\gtrsim M$ assigned tubes of each such box in the normalization of $V$. The original slab bound in \eqref{goodFSConstant} and the subpower refinement in Step 9 give $\FS(\tubes_{r,V})\lessapprox_\delta\delta^{-2\eps_2}$, since the number of assigned tubes is comparable to $Mn_V$.

[a5348d5d4ef0cb469]
Since $\theta\leq1$, we have $r\geq\delta$. The contracted boxes satisfy $D\lesssim1$ since each tested neighborhood is comparable to a single box and contains boundedly many essentially distinct boxes by packing. For $r\leq\delta^{\eps_4/4}$ apply $\cF(\boldsymbol{\sigma},\boldsymbol{\omega})$ from Proposition \ref{EiffF} to these boxes with loss $\eps_4$, using the density from \eqref{YXBigShading} and taking $\eps_3$ sufficiently small. For $r>\delta^{\eps_4/4}$, one normalized shading has volume $\gtrapprox_\delta\delta^{\eps_3}r^2\gtrsim\delta^{\eps_4}$. This gives the same estimate with loss $\delta^{\eps_4}$, as Remark \ref{rmk: RHSF} bounds the dimensionless expression in $\cF$ since $D\sim1$. In either case insert the bound on the Katz--Tao constant using $-1+3\boldsymbol{\sigma}/2\leq 0$. By the slab bound and $v/|V|\sim r^2$, the resulting bracket is bounded above by
\[
k^{-3/2}\FS(\tubes_{r,V})n_V r
\lessapprox_\delta \delta^{-2\eps_2} k^{-1/2} (|V|/v)r
\sim \delta^{-2\eps_2} k^{-1/2}r^{-1}.
\]
Undoing the normalization and fixed contraction gives a local union volume $\gtrapprox_\delta \delta^{\eps_4+2\eps_2\boldsymbol{\sigma}}r^{\boldsymbol{\omega}+\boldsymbol{\sigma}} k^{\boldsymbol{\sigma}/2}(n_Vv/k)$. Sum over $V$ using \eqref{minOverlappingVs}. The sum of $n_Vv/k$ is $\gtrapprox_\delta\delta^{2\eps_2}|W|$. The power gain from $k$ absorbs these losses, since $\boldsymbol{\beta}<\boldsymbol{\sigma}\boldsymbol{\zeta}/100$ and $\eps_4$ can be chosen sufficiently small. Hence
\begin{equation}\label{tildeTubesLargeVolume}
\Big|\bigcup_{\tilde T\in\tilde\tubes}\tilde Y(\tilde T)\Big|
\gtrapprox_\delta \delta^{-\boldsymbol{\sigma}\boldsymbol{\zeta}/4} r^{\boldsymbol{\omega}+\boldsymbol{\sigma}}|W|.
\end{equation}

[b0574]
\medskip

[a0f338a8c82987e7a]
{\bf Step 11.} Apply the pullback comparison of Step 8 to the union in \eqref{tildeTubesLargeVolume}, again with $q=\theta$. Containment in $W$ gives $\rho\leq\theta\leq s$, and the inverse image consists of retained grain shadings in $\bigcup_TY_1(T)$. Thus Conclusion (A) holds in the case of \eqref{notTooMuchOverlap}.

[b0576]
\medskip

[b0577]
\noindent{\bf Step 12}.
We shall now return to the start of Step 10, except, instead of assuming \eqref{notTooMuchOverlap}, we will instead suppose that
\begin{equation}\label{TooMuchOverlap}
M > \delta^{-\boldsymbol{\zeta}/100}\frac{|X|}{|\tilde T|}.
\end{equation}
We summarize the situation thus far:
\begin{itemize}
	\item We have fixed a choice of $Z\in\mathcal{Z}$ (these are prisms of dimensions $\frac{a}{\rho}\times c\times c$) and $W\in\mathcal{W}_Z$.
	\item We have a set $\tilde\tubes$ of $\rho$ tubes contained in $W$.
	\item We have a set $\mathcal{V}$ of $\theta\times\tau'\times 1$ prisms contained in $W$.
	\item For each $V\in\mathcal{V}$, we have a set $\mathcal{X}_V$ of $\rho\times\frac{\tau'}{\theta}\rho\times 1$ prisms, and a partition $\tilde\tubes[V]=\bigsqcup_{X\in\mathcal{X}_V}(\tilde\tubes[V])_X$.
	\item Each set $(\tilde\tubes[V])_X$ has cardinality roughly $M$, where $M$ satisfies \eqref{TooMuchOverlap}.
	\item We have a shading $\tilde Y$ on $\tilde \tubes$ so that $(\tilde \tubes, \tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense.
\end{itemize}

[b0578]
Let $\mathcal{X} = \bigcup_{V\in\mathcal{V}}\mathcal{X}_V$ (this is a slight abuse of notation, since in Step 9 we defined $\mathcal{X}$ to be a set of the form $\mathcal{X}_V$, where the prism $V$ was fixed in advance). To simplify notation, define $\tilde\tubes_X = (\tilde\tubes[V])_X$, where $V$ is the (unique) prism for which $X\in\mathcal{X}_V$. Since $(\tilde\tubes, \tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense, after a harmless refinement of $\mathcal{X}$ we may suppose that each pair $(\tilde\tubes_X,\tilde Y)_\rho$ is $\gtrapprox_\delta \delta^{2\eps_2}$ dense, where $\tilde Y$ is the restriction of the shading on $\tilde\tubes$ to the set $\tilde\tubes_X$.

[b0579]
Apply Corollary \ref{coveringTubesBroadCor} (finding a broad scale) to each pair $(\tilde\tubes_X,\tilde Y)_\rho$, for each $X\in\mathcal{X}$. This yields a scale $\tilde\rho$ and a $\gtrapprox_\delta 1$ refinement $(\tilde\tubes_X',\tilde Y')_\rho$ that is broad with error $\lessapprox_\delta 1$ with regard to a balanced partitioning cover of $\tilde\rho$ tubes.

[b0580]
After dyadic pigeonholing and refining the set $\mathcal{X}$, we can suppose that the scale $\tilde\rho$ from Corollary \ref{coveringTubesBroadCor} is the same for each prism $X$. We claim that
\begin{equation}\label{tildeRhoBig}
\tilde\rho\gtrapprox_\delta \delta^{-\boldsymbol{\zeta}/200}\rho.
\end{equation}
To verify this claim, observe that for each $X\in\mathcal{X}$, the sets $\{\tilde Y'(\tilde T)\colon \tilde T\in\tilde\tubes_X'\}$ are $\lessapprox_\delta (\tau'/\tilde\rho)^{\boldsymbol{\beta}}(\tilde\rho/\rho)$ overlapping. This is because the tubes from $\tilde\tubes'_X$ whose shadings pass through a common point $x$ must point in directions confined to a $\rho\times \tau'$ region in the unit sphere $S^2\subset \RR^3$ (we identify $S^2$ with the set of directions of tubes in $\RR^3$). Since these tubes are essentially distinct and pass through a common point, they must point in $\rho$ separated directions. Thus at most $\rho/\tilde\rho$ tubes can point in directions confined to a $\rho\times \tilde\rho$ region in $S^2$ (this corresponds to those $\rho$ tubes contained in a single $\tilde\rho$ tube), and at most $(\tau'/\tilde\rho)^{\boldsymbol{\beta}}$ distinct $\tilde\rho$ tubes can contribute to the count. This implies that
\[
\Big|\bigcup_{\tilde T\in\tilde\tubes'_X}\tilde Y'(\tilde T)\Big|
\gtrapprox_\delta
\Big(\frac{\tilde\rho}{\tau'}\Big)^{\boldsymbol{\beta}}\Big(\frac{\rho}{\tilde\rho}\Big)\sum_{\tilde T\in\tilde\tubes'_X}|\tilde Y'(\tilde T)|
\geq \delta^{-\boldsymbol{\zeta}/200}\Big(\frac{\rho}{\tilde\rho}\Big)|X|,
\]
where the second inequality used \eqref{TooMuchOverlap} and $\boldsymbol{\beta}< \boldsymbol{\zeta}/200$. Since the set on the LHS is contained in $X$, we obtain \eqref{tildeRhoBig}, as claimed.

[NEW a0a054abd5f9a8998]
In each $X$, use the groups of tubes assigned to the $\tilde\rho$ parents from the preceding broad cover. Retain groups of density $\gtrapprox_\delta\delta^{2\eps_2}$, preserving a subpower share of the mass. For such a group, enclose the intersection of its parent tube with $X$ in a prism $U$ of dimensions comparable to $\rho\times\tilde\rho\times1$. Its thin axis is normal to the broad plane of $X$, and its long axis $e_1$ is the planar projection of a child direction. The enclosure follows from the slab thickness of $X$ and the radius and length of the parent. Attach the original group to $U$, keeping separate labels if these enclosures coincide, and let $Y(U)$ be the union of its child shadings.

[NEW a5cc677e9da79a762]
Write $n$ for the population of the group and $\mu(x)$ for its shaded multiplicity. Broadness gives $\gtrsim\mu(x)^2$ ordered pairs making angle at least $\gamma\tilde\rho$ at each shaded point, where $\gamma\gtrapprox_\delta1$ is small enough by broadness and $\gamma\tilde\rho\gg\rho$ by \eqref{tildeRhoBig}. Parallel incidences have bounded multiplicity by packing. Each such pair overlaps in volume $O(\rho^3/(\gamma\tilde\rho))$. Thus Cauchy--Schwarz gives $|Y(U)|\gtrapprox_\delta \delta^{4\eps_2}\rho\tilde\rho$, by squaring the incidence mass and dividing by the integrated pair bound.

[NEW aaa487bb1226438d7]
Let $\mathcal Q$ be John boxes enclosing the inverse images under $\phi_Z$, with transported shadings $Y(Q)$ and assigned original grains $\mathcal P_Q$. The inverse map has norm $O(c)$, and each $Q$ contains an assigned grain. Its longest dimension is therefore comparable to $c$, and its shorter dimensions satisfy $\tilde a\gtrsim a$, $\tilde b\gtrsim b$ and $\tilde a\tilde b\sim ac\tilde\rho$ by the determinant. Keep a common dyadic level of these dimensions by mass. If $\tilde a>\delta^{-\eps_3}a$, take the largest density-mesh radius below $\tilde a$. Cubes of that diameter meeting $Q$ have total volume $O(|Q|)$, so some cube has density $\gtrapprox_\delta\delta^{4\eps_2}$ of the surviving fine union. A retained point in the cube centers the ball testing the mesh density. Then \eqref{tubesVolumeBdDensity} gives (A), since the radius is at least $\delta^\gamma\tilde a$ and $\gamma,\eps_2,\eta$ are small compared to $\eps_3$. Hence we may assume
\begin{equation}\label{aPrimeSmall}
\tilde a\leq\delta^{-\eps_3}a.
\end{equation}

[NEW ad078284201b6c7fe]
Put $q=\tilde\rho$ in the normalized coordinates and write $A$ for the linear part of $\phi_Z^{-1}$. Child directions lie within $O(\rho)$ of the plane of $X$. Their planar projections have image lengths $\sim c$ because the original grains have length $\sim c$ and $\|A\|\lesssim c$. For the in-plane unit normal $e_2$ to $e_1$, put $s=|\operatorname{proj}_{(Ae_1)^\perp}Ae_2|$. The enclosure gives $sq\lesssim\tilde b\lesssim c\rho+sq$, by its planar parallelogram and its projection perpendicular to $Ae_1$. The determinant and thickness bounds give $\tilde b/c\geq\delta^{-\boldsymbol\zeta/400}\rho$, hence $sq\sim\tilde b$. The planar area formula gives angular distortion comparable to $s/c$ on the projected directions, since the area factor is $|Ae_1|s$ and the image lengths are $\sim c$. The normal components cost angle $O(\rho)$. Thus a physical cap of radius $h\geq\rho$ tests at most two normalized caps of radius $O(hc/s)$, proving relative broadness at physical radius $\tilde\rho=\tilde b/c$.

[NEW a6a35f0cff6b43707]
Restrict each original grain shading to its retained inverse-image child shading, keeping all associated fine incidences there. The per-grain fine multiplicity from the input decomposition and the retained levels transfers the shaded mass to a $\gtrapprox_\delta\delta^{2\eps_2}$ dense fine refinement $(\tubes',Y')_\delta$. Its shaded union is $\bigcup_QY(Q)$. Each $Y(Q)$ is the union of the retained shadings from $\mathcal P_Q$ and has density $\gtrapprox_\delta\delta^{8\eps_2}$.

[b0589]
The pair $(\mathcal{Q},Y)_{\tilde a\times \tilde b\times c}$ has some of the desired properties from Conclusion (C) of Lemma \ref{WiderGrainsSmallCKT}. Observe that for each $Q\in\mathcal{Q},$ $\dir(Q)$ is defined up to uncertainty $\tilde\rho$. Thus after a refinement of $\mathcal{Q}$ and $\tubes'$, we can find a set of $\tilde\rho$ tubes $\tubes_{\tilde\rho}$ and a partition $\mathcal{Q}=\bigsqcup_{T_{\tilde\rho}\in\tubes_{\tilde\rho}}\mathcal{Q}_{T_{\tilde\rho}}$, so that each $Q\in\mathcal{Q}_{T_{\tilde\rho}}$ is contained in $T_{\tilde\rho}$ and satisfies $\angle(\dir(Q),\dir(T_{\tilde\rho}))\leq\tilde\rho$.

[NEW a6049eac74c71d8b9]
At $x\in Y(Q)$ count the contributing old grains with labels. Their coarse directions have the cap bound just proved. Each has comparably many shaded fine directions, broad on its $\rho$ cap with error $\lessapprox_\delta\delta^{-2\eps_2}$. A test cap of radius $h$ meets only grain directions within $O(\max(h,\rho))$ of its center, and within each eligible grain counts a fraction at most $\lessapprox_\delta\delta^{-2\eps_2}\min(1,(h/\rho)^{\boldsymbol\beta})$. The normalized angular factors multiply to $(h/\tilde\rho)^{\boldsymbol\beta}$. This passes to direction counts because only boundedly many parallel fine tubes meet $x$.

[b0591]
Note that even though the conclusion of Lemma~\ref{broadnessAcrossScales} is a statement about multi-sets, here it is also true in the sense of sets.  Indeed,  Item (ii) of Definition~\ref{twoScaleGrainsDecomp} says that for each point $x\in \bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}}}Y(Q)$, we have that the sets
$\{ \dir (T):  T\in \tubes[T_\rho] \text{ and } x\in Y'(T)\cap Y'(P)\}$ are disjoint, as $P$ ranges over the elements of $\bigcup_{Q\in \mathcal{Q}_{T_{\tilde \rho}} } \mathcal{P}_Q$ that are contained in $T_\rho$.
 In particular, we can construct a set $\tubes_{\tilde\rho}$ of $\tilde\rho$ tubes that covers $\tubes'$, so that $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta \delta^{-2\eps_2}$ relative to  $\tubes_{\tilde{\rho}}$.

[b0592]
\medskip

[b0593]
\noindent{\bf Step 14}.

[b0594]
We would like to show that $(\tubes',Y')_\delta$, $\mathcal{Q}$ and its associated shading $Y$, and $\tilde\tubes$ satisfy Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT}. First, the prisms in $\mathcal{Q}$ might not be essentially distinct. This can be fixed, however, using the same argument as was employed in Step 5 from the proof of Lemma \ref{squareGrainsGetLonger}. In brief, we merge comparable prisms from $\mathcal{Q}$ into a single prism. Denote the resulting set of prisms by $\tilde{\mathcal P}$; these are essentially distinct prisms of dimensions comparable to $\tilde a\times\tilde b\times c$. Let $\tilde Y$ be the shading on the prisms of $\tilde{\mathcal{P}}$ obtained by taking the union of the shadings $Y(Q),\ Q\subset \tilde P$. We define
\[
\mathcal{P}_{\tilde P}=\bigcup_{\substack{Q\in\mathcal{Q}\\ Q\subset\tilde P}}\mathcal{P}_Q.
\]
 Note that if $P\in\mathcal{P}_{\tilde P}$, then $\angle(\dir(P),\dir(\tilde P))\lesssim \tilde b/c =\tilde\rho$. Thus after enlarging $\tilde a$ and $\tilde b$ by a constant factor if needed, we can ensure that if (i): $T\cap P\neq\emptyset$, (ii): $T$ exists $P$ through its long ends, and (iii): $P\in\mathcal{P}_{\tilde P}$, then $T\cap\tilde P\neq\emptyset$ and $T$ exists $\tilde P$ through its long ends.
At this point, the pair $(\tubes',Y')_\delta$ and $(\tilde{\mathcal{P}},\tilde Y)_{\tilde a\times\tilde b\times c}$ satisfy some of the requirements of Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT}. The situation matches the setup at the end of Step 5 in the proof of Lemma \ref{squareGrainsGetLonger}.

[b0595]
We now proceed with the same argument that was used in Steps 6 -- 8 from the proof of Lemma \ref{squareGrainsGetLonger}. We conclude that either Conclusion (A) of Lemma \ref{WiderGrainsSmallCKT} holds (this is the same as Conclusion (A) of Lemma \ref{squareGrainsGetLonger}), or else there is a set $\tubes_{\tilde\rho}$ and a further refinement of $(\tubes',Y')_\delta$ and $(\tilde P,\tilde Y)_{\tilde a\times\tilde b\times c}$ that satisfies Items (i), (ii), and (iii) of Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT} (Items (i), (ii), and (iii) of Conclusion (C) from Lemma \ref{squareGrainsGetLonger}). Note that Item (iv) Conclusion (C) is also satisfied, since $\tilde\rho\geq\delta^{-\boldsymbol{\zeta}/400}\rho$. We conclude that Conclusion (C) from Lemma \ref{WiderGrainsSmallCKT} holds.
\end{proof}


### `broadnessAcrossScales` (Lemma 7.13) after this entry, in full

[b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}

[NEW a7c9e9cb8a78016ab]
Put $\mathcal V=\bigsqcup_u\mathcal V_u$. If a ball of angular radius $r\geq\delta$ centered at $v$ meets a child family, its center $u$ is within distance $r+\rho$ of $v$. By parent broadness and comparability of the child cardinalities, the total child population belonging to such centers is $\lesssim K_1\max(r,\rho)^{\boldsymbol\beta}\#\mathcal V$. Here the doubled radii are harmless by the triangle inequality and the broadness bound; if the radius exceeds one, the trivial cardinality bound suffices. Within each of those child families, the proportion in the ball is $\lesssim K_2\min(1,r/\rho)^{\boldsymbol\beta}$: use the child broadness for $r\leq\rho$, and the trivial bound otherwise. Multiplying gives the conclusion because $\max(r,\rho)\min(1,r/\rho)=r$.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a24b4ab42e972edd3]
Apply Lemma \ref{positiveScaleBootstrap} with $\sigma=1/2$.


## Obligations

### O-patch:WiderGrainsSmallCKT

Is the proof of `WiderGrainsSmallCKT` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:broadnessAcrossScales

Is the proof of `broadnessAcrossScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:weighted-transverse-prisms

Is the proof of the new unit `new:weighted-transverse-prisms` (operation above) a complete and correct proof of its statement?

### O-proof:new:transverse-prism-family

Is the proof of the new unit `new:transverse-prism-family` (operation above) a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

Old text of `OnePrismWithTangentPlanes`:

[REMOVED b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}

New text of `OnePrismWithTangentPlanes`:

[NEW a468fd054756c1ae8]
\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.
Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismsWithTangentPlanes`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `prismsWithTangentPlanes`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0167]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.45]{prisms_fill_out_tube_good}
 \put (90,32) {$P_0$}
 \put (-5,27) {$N_{b\theta}(P_0)$}
\end{overpic}
\caption{The geometry of Lemma \ref{OnePrismWithTangentPlanes}.
For each $x\in Y_0(P_0)$, there is a prism (red) from $\mathcal{P}$ that intersects $P_0$ at $x$ at angle at least $\theta_{\operatorname{min}}$. For clarify, only two such prisms have been drawn. The union of these (red) prisms fills out a large fraction of every $b$-ball centered at a point of $P_0$.}
\label{prismsFillOutTubeFig}
\end{figure}


### O-ref:OnePrismWithTangentPlanes@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

Old text of `nbhdMostlyFull`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `nbhdMostlyFull`:

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2115e96d9597d870 of `new:transverse-prism-family`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:OnePrismWithTangentPlanes@b0494

The kept passage below (block b0494 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0494]
\noindent {\bf Step 8.}
Our final task is to prove the Claim from Step 7. For notational convenience, we will abuse notation and rename the set $(\tilde{\mathcal P}_4,Y_4)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$ as $(\tilde{\mathcal P},Y)_{\tilde a \times  \tilde\rho\tilde c\times\tilde c}$. Informally, the idea is as follows: If the shadings $\{Y(\tilde P)\colon \tilde P\in\tilde{\mathcal{P}}_{T_{\tilde \rho}}\}$ have small overlap, then we can refine these these shadings to be disjoint. On the other hand, if the shadings have large overlap, then since the prisms in $\tilde{\mathcal{P}}_{T_{\tilde \rho}}$ are essentially distinct and all satisfy $\angle(\operatorname{dir}(\tilde P), \dir(T_{\tilde \rho}))\lesssim \tilde \rho$, we have that the prisms in $\tilde{\mathcal{P}}_Y(x)$  (i.e. the prisms passing through a typical point) must have differing tangent planes (i.e. there must exist prisms $\tilde P,\tilde P'\in \tilde{\mathcal{P}}_Y(x)$ for which $\angle(\Pi(\tilde P), \Pi(\tilde P'))$ is large). We then apply Lemma \ref{OnePrismWithTangentPlanes} to show that the thickened neighbourhood of a typical prism in $\tilde{\mathcal P}$ has large intersection with $\bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)$, and this in turn means that the thickened neighbourhood of a typical tube in $\tubes_4$ has large intersection with $\bigcup_{\tubes}Y(T)$. By Corollary \ref{corOfInflateTubesToSlabsLem}, this yields Conclusion (A) of Lemma \ref{squareGrainsGetLonger}. We now turn to the details.


### O-ref:OnePrismWithTangentPlanes@b0498

The kept passage below (block b0498 of `squareGrainsGetLonger`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0498]
From the above discussion, we see that for each $T_{\tilde \rho}\in\tubes_{\tilde \rho}$, each $\tilde P_0\in\tilde{\mathcal{P}}''_{T_{\tilde \rho}}$ and each $x\in Y''( \tilde P_0)$, we have
\[
 \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi(\tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c),
\]
and thus
\[
\inf_{x\in Y''( \tilde P_0)} \sup_{\tilde P\in ((\tilde{\mathcal{P}}'_{T_{\tilde \rho}})_{Y'}(x)) }\angle\big(\Pi(\tilde P_0^{T_{\tilde \rho}}),\Pi( \tilde P^{T_{\tilde \rho}})\big) \gtrsim  \nu^{1/2} \tilde a/(\tilde \rho \tilde c).
\]
But this is precisely the condition we need to apply Lemma \ref{OnePrismWithTangentPlanes} with $\lambda\approx_\delta \delta^{4\eta+4\eps_1}$. Let $\tilde{\mathcal{P}}'''$ be the set of those prisms $\tilde P_0\in\tilde{\mathcal{P}}''$ satisfying $|Y''(\tilde P_0)|\gtrapprox_\delta \delta^{4\eta+4\eps_1}$. Undoing the scaling, we conclude that for each $\tilde P_0\in\mathcal{P}'''$ we have
\begin{equation}\label{nbhdMostlyFullOnePrismApplication}
\Big|N_{\nu^{1/2} \tilde a}(\tilde P_0) \cap \bigcup_{\tilde P\in\tilde{\mathcal{P}}}Y(\tilde P)\Big|
\gtrapprox_\delta \delta^{16\eta+16\eps_1}|N_{\nu^{1/2} \tilde a}(\tilde P_0)|.
\end{equation}


### O-ref:OnePrismWithTangentPlanes@a01fbb20872ba2314

The kept passage below (block a01fbb20872ba2314 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[a01fbb20872ba2314]
If $\theta_0\geq\delta^{-\eps_1}a/b$, choose $P_0$ with $|Y_3(P_0)|\gtrapprox_\delta\delta^{2\eta}|P_0|$, which exists by the retained mass. At every point of $Y_3(P_0)$, one of the two prisms realizing the angular diameter has angle $\gtrsim\theta_0$ to $P_0$. Apply Lemma \ref{OnePrismWithTangentPlanes} with the comparable John box of $P_0$ as base prism, with base shading $Y_3(P_0)$ and the regular shadings $Y_2$ to get density $\gtrapprox_\delta\delta^{8\eta}$ of $\bigcup_PY_2(P)$ in a fixed dilation of $N_R(P_0)$ at $R\sim b\theta_0$. Choose the mesh radius $\tau_i\leq R$ immediately below $R$. A grid of cubes of diameter $\tau_i$ covers this neighborhood with total volume $O(|N_R(P_0)|)$, since all principal dimensions are at least $\tau_i$. One cube therefore has the indicated density. A point of the retained union in that cube centers a ball of radius $\tau_i$ containing the cube. Since $\bigcup_PY_2(P)\subset\bigcup_TY_1(T)$, this gives $\lambda_i\gtrapprox_\delta\delta^{8\eta}$ by the mesh regularization. Now $\tau_i\gtrsim\delta^\gamma R\gtrsim\delta^{1-\eps_1+\gamma}$, so \eqref{tubesVolumeBdDensity} proves (A) for the chosen $\gamma$ and sufficiently small $\eta,\alpha$.


## Text the new blocks refer to

`positiveScaleBootstrap` is defined in block a49a336dbefa59cc5 of `new:positive-scale-bootstrap` (Lemma N3.2), statement:

[a49a336dbefa59cc5]
\label{positiveScaleBootstrap}
For every $0<\sigma\leq 2/3$, the assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold.

`regularShading` is defined in block b0162 of `frame:5.1` (Section 5.1), fixed:

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}

## Statements the kept paragraphs of the patched proofs cite

`squareGrainsGetLonger`, block b0437 of `squareGrainsGetLonger` (Lemma 8.2):

[b0437]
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

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`coveringTubesBroadCor`, block b0347 of `coveringTubesBroadCor` (Corollary 7.10):

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

`EiffF`, block b0184 of `EiffF` (Proposition 5.14):

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

`broadnessAcrossScales`, block b0362 of `broadnessAcrossScales` (Lemma 7.13):

[b0362]
\begin{lem}\label{broadnessAcrossScales}
Let $0<\delta<\rho\leq 1$. Let $\mathcal{U}$ be a set of unit vectors in $\RR^n$. For each $u\in\mathcal{U}$, let $\mathcal{V}_u\subset B(u,\rho)\subset S^{n-1}$ be contained in the disk of radius $\rho$ centered at $u$.
Suppose that $\mathcal{U}$ is broad with error $K_1$ at scales $\geq\rho$, and that each set $\mathcal{V}_u$ is broad with error $K_2$ at scales $\geq\delta$ inside $B(u,\rho)$.
Suppose furthermore that each set $\mathcal{V}_u$ has comparable cardinality (up to a factor of 2).
Then the multi-set $\bigsqcup_{u\in\mathcal{U}}\mathcal{V}_u$ is broad with error $O(K_1K_2)$ at scales $\geq\delta$.
\end{lem}
