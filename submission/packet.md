# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Local volumes
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 682f04ff045287e80eeb9d3c38cc4e3838cd67beb45d2f9b734fdc833705c4c4 (depth 2), 4001 lines, 75 pages
- resulting state: 4f074da47f18686e13e29de52ced17f4ffa340b3e381b789a651136d23de694f (depth 3), 3719 lines, 69 pages
- cut: 282 lines (an entry must cut at least 54, one page)
- obligations: 28

## Operations

### Operation 1: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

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


### Operation 2: remove `prismsWithTangentPlanes` (Corollary 5.13)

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


### Operation 3: add `new:transverse-prism-family` (Corollary N3.1)

Submitter's reason (a hint, never evidence): Count overlaps

New corollary, label `prismsWithTangentPlanes`, printed as Corollary N3.1.

[NEW a2115e96d9597d870]
\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c\leq 1000$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P_0)|.
\end{equation}

[NEW a59bf5e15ba28251f]
For each shaded point of $P_0$, one member of the pair attaining the angular diameter makes angle at least half that diameter with $P_0$. Thus Lemma \ref{OnePrismWithTangentPlanes} applies with $\theta=\max(a/b,\min(1,\theta_{\operatorname{min}}/3))$. Its neighborhood is contained in the one in the claim and has comparable volume.


### Operation 4: add `new:weighted-transverse-prisms` (Lemma N3.2)

Submitter's reason (a hint, never evidence): Count overlaps

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N3.2.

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


### Operation 5: add `new:positive-scale-bootstrap` (Lemma N3.3)

Submitter's reason (a hint, never evidence): Improve the rate

New lemma, label `positiveScaleBootstrap`, printed as Lemma N3.3.

[NEW a49a336dbefa59cc5]
\label{positiveScaleBootstrap}
For every $0<\sigma\leq 2/3$, the assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold.

[NEW adc2b08fbf3105ece]
Fix $0<\sigma\leq 2/3$. We first prove $\cD(\sigma,1)$. For an input with density $\delta^\eta$ and both constants at most $\delta^{-\eta}$, put $n=\#\tubes$ and $m=\CKT(\tubes)$. Fix $T\in\tubes$. Tubes meeting $T$ at acute axis angle at most $s$, for $s\geq\delta$, lie in a single cylinder of length $O(1)$ and radius $O(s)$ around its axis, so their number is $O(ms^2/\delta^2)$. At dyadic angles comparable to $s$ each overlap has volume $O(\delta^3/s)$, and the innermost bin $s=\delta$ has the same bound by tube volume. Summing gives $\sum_{T'}|T\cap T'|\lesssim m\delta$. Cauchy--Schwarz applied to the shaded multiplicity gives union volume $\gtrsim \delta^{3+2\eta}n/m\gtrsim\delta^{3+3\eta}n$. A slab of volume $O(\delta)$ containing one tube gives $n\delta\gtrsim\delta^\eta$. Hence the preceding union bound proves $\cD(\sigma,1)$ by taking $(3+\sigma)\eta\leq\eps$.

[NEW a58445e397016a028]
Let $w$ be the infimum of $\omega\in[0,1]$ for which $\cD(\sigma,\omega)$ holds. Then $\cD(\sigma,w)$ holds: for each $\eps>0$ use an exponent within $\eps/2$ of the infimum and apply its estimate with loss $\eps/2$. If $w>0$, Proposition \ref{equivDE} gives $\cE(\sigma,w)$, and Proposition \ref{improvingProp} gives $\cD(\sigma,w')$ for some $0\leq w'<w$, decreasing the positive improvement if necessary. This contradicts the infimum. Thus $\cD(\sigma,0)$ and, by Proposition \ref{equivDE}, $\cE(\sigma,0)$ hold for every positive $\sigma\leq2/3$.


### Operation 6: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Remove unused corollary

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 7: patch `WolffHairbrush` (Proposition 1.8)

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


### Operation 8: patch `coveringTubesBroadCor` (Corollary 7.10)

Submitter's reason (a hint, never evidence): Select caps

Removed by this operation (1 blocks):

[REMOVED b0348]
\begin{proof}
Using dyadic pigeonholing, we can select a number $\mu\geq 1$ and a $(\log 1/\delta)^{-1}$ refinement $(\tubes,Y_1)_\delta$ of $(\tubes,Y)$ with the property that $\#\{T\in\tubes\colon x\in Y_1(T)\}\sim\mu$ for each $x\in\bigcup_{T\in\tubes}Y_1(T)$. Apply Lemma \ref{findingGoodBroadness} to each point $x\in \bigcup Y_1(T)$. We obtain a scale $\rho_x\in[\delta,1]$, and a set of disjoint $\rho_x$ balls $\mathcal{B}_x$ (each ball in $\mathcal{B}_x$ is a subset of $S^2$). After further dyadic pigeonholing we can select the following:
\begin{itemize}
	\item A common scale $\rho$;
	\item Multiplicities $\nu \geq 1$ and $N\lesssim\rho^{-\boldsymbol{\beta}}$;
	\item A set $\mathcal{B}$ of $\rho$ balls (each ball in $\mathcal{B}$ is a subset of $S^2$), whose $100\rho$ neighbourhoods are disjoint;
	\item A $\gtrsim (\log 1/\delta)^{-1}$ refinement $(\tubes,Y_2)_\delta$ of $(\tubes,Y_1)_\delta$.
\end{itemize}
We can select the above numbers and sets so that the following property holds: for each $x\in \bigcup_{\tubes} Y_2(T)$, the set of unit vectors $\{\dir(T)\colon x\in Y_2(T)\}\subset S^2$ can be covered by a union of $N$ balls from $\mathcal{B}$, and for each such ball, we have that the set $B\cap \{\dir(T)\colon x\in Y_2(T)\}$ has cardinality $\nu$ and is broad with error $O(1)$ inside $B$.


### Operation 9: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Prune low density

Removed by this operation (2 blocks):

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


### Operation 10: patch `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Use one grain census.

Removed by this operation (19 blocks):

[REMOVED b0717]
\begin{proof}
$\phantom{1}$\\
\noindent {\bf Step 1.}
Let $\eps_1$ be a small quantity to be chosen below.  Let $\tubes_1 = \{T\in\tubes\colon |Y(T)|\geq \frac{1}{2}\delta^{\eta}|T|\}$, and let $Y_1$ be the restriction of $Y$ to $\tubes_1$. Then $(\tubes_1,Y_1)_\delta$ is a $(1/2)$-refinement of $(\tubes,Y)_\delta$. Apply Proposition \ref{grainsDecompProp} to $E = \bigcup_{T\in\tubes_1}Y_1(T)$ with $\eps_1$ in place of $\eps$, and let $\mathcal{G}$ and $\{E_G\colon G\in\mathcal{G}\}$ be the output of that Proposition.

[REMOVED b0718]
For each $T\in\tubes_1$, there are at most $K_{\eps_1}\delta^{-\eps_1}(\#\mathcal{G})^{1/3}$ grains $G\in\mathcal{G}$ for which $T\cap E_G\neq\emptyset$. Define the set of ``significant'' grains
\[
\mathcal{G}_{T, \operatorname{sig}}=\big\{G\in\mathcal{G}\colon |T\cap E_G| \geq (\frac{1}{2}|Y_1(T)|)\big(K_{\eps_1}\delta^{-\eps_1}(\#\mathcal{G})^{1/3}\big)^{-1}\big\}.
\]
Then
\[
\Big| Y_1(T) \cap \bigsqcup_{G\in \mathcal{G}_{T, \operatorname{sig}}} E_G\Big| \geq \frac{1}{2}|Y_1(T)|.
\]

[REMOVED b0719]
Each set $Y_1(T)\cap E_G$ is contained in a sub-tube of length $\diam(T\cap E_G)$, and we have
\[
\delta^{\eta+\eps_1}K_{\eps_1}^{-1}(\#\mathcal{G})^{-1/3} \lesssim \diam(T\cap E_G)\leq K_{\eps_1}(\#\mathcal{G})^{-1/3}.
\]
The first inequality follows from the volume bound $|T\cap E_G|\gtrsim \delta^{\eta+\eps_1}|T|K_{\eps_1}^{-1} (\#\mathcal{G})^{-1/3}$, while the second follows from the diameter bound on $G$ coming from Proposition \ref{grainsDecompProp}.

[REMOVED b0720]
Define \begin{equation} \label{eq: rA5}
	 r = \kappa \delta^{\eta+\eps_1}K_{\eps_1}^{-1}(\#\mathcal{G})^{-1/3},
	\end{equation}  where $\kappa\sim 1$ is chosen so that each set $T\cap E_G$ has diameter at least $r$. Then for each grain $G\in\mathcal{G}_{T, \operatorname{sig}}$, we can choose a sub-tube $T_G\subset T$ of length $r$, so that
\begin{equation}\label{bigVolumeBdInsideTG}
|T_G\cap E_G| \gtrsim \delta^{\eta+\eps_1}K_{\eps_1}^{-2}|T\cap E_G| \gtrsim
\delta^{2\eta+2\eps_1}K_{\eps_1}^{-3}|T|(\#\mathcal{G})^{-1/3} \gtrsim \delta^{\eta + \eps_1}K_{\eps_1}^{-2} r|T|.
\end{equation}
Furthermore, we can choose these sub-tubes so that every pair of sub-tubes in the set $\{T_G\colon G\in \mathcal{G}_{T, \operatorname{sig}}\}$ either coincide or are interior-disjoint.

[REMOVED b0721]
Since the sets $\{E_G\}$ are disjoint, the volume bound \eqref{bigVolumeBdInsideTG} says that for each tube $T$, at most $\delta^{-\eta - \eps_1}K_{\eps_1}^{2}$ tubes from the set $\{T_G  \colon G\in \mathcal{G}_{T, \operatorname{sig}}\}$ can pairwise coincide (the sets $T_G$ are sub-tubes of $T$, as described previously). Thus for each $T\in\tubes_1$, we can select a set $Y_2(T)\subset Y_1(T)$ with the following properties:
\begin{itemize}
	\item
	\[
	|Y_2(T)|\gtrsim \delta^{2\eta+2\eps_1}K_{\eps_1}^{-4}|Y_1(T)|.
	\]
	(This follows from the first inequality in \eqref{bigVolumeBdInsideTG}, plus the fact that at most $\delta^{\eta + \eps_1}K_{\eps_1}^{-2}$ can coincide).
	\item There is a set $\{T^{(j)}\}$ of sub-tubes of $T$, each of length $r$. These tubes are $100r$ separated. Each of these sub-tubes $T^{(j)}$ intersects $Y_2(T)$, and for each sub-tube $T^{(j)}$ there is exactly one $G\in\mathcal{G}$ for which $Y_2(T)\cap T^{(j)}\cap E_G\neq\emptyset$.
\end{itemize}

[REMOVED b0722]
\medskip

[REMOVED b0723]
\noindent {\bf Step 2.}
In Step 1 we processed the tubes. In this step, we will process the grains in $\mathcal{G}$. Fix a grain $G$. Cover $G$ by boundedly overlapping balls $\{B_i\}$ of radius $2r$ (recall that $r$ was defined in Step 1).
We will select a $100r$-separated subset of $\{B_i\}$ (after re-indexing, we will denote this set by $\{B_i\}_{i=1}^M$ for some $M=M(G)\geq 1$) so that
\begin{equation}\label{sufficientMassPreservedInsideSmallerBalls}
\sum_{i=1}^M \sum_{T\in\tubes_1}|Y_2(T)\cap E_G\cap  B_i| \gtrsim \sum_{T\in\tubes_1}|Y_2(T)\cap E_G|.
\end{equation}
Since the balls are $100r$-separated, each sub-tube $T^{(j)}$ of length $r$ intersects at most one ball. Thus for each $T\in\tubes_1$ and each sub-tube $T^{(j)}$, there is at most one ball $B_i$ from the above collection for which $Y_2(T)\cap T^{(j)}\cap E_G \cap B_i\neq\emptyset$.

[REMOVED b0724]
We perform the above operation for each $G\in\mathcal{G}$. Let $\mathcal{G}'$ be the union of sets $\{B_i\cap G\colon i = 1,\ldots, M(G)\}$, as $G$ ranges over the grains in $\mathcal{G}$. For each $G'\in\mathcal{G}'$, define $E_{G'} = G'\cap E_G$, where $G\in\mathcal{G}$ is the (unique) grain that gave rise to $G'$. We have that the sets $\{E_{G'}\colon G'\in\mathcal{G}\}$ are disjoint.

[REMOVED b0725]
Define $Y_3(T) = Y_2(T)\cap \bigcup_{G'\in\mathcal{G}'}E_{G'}$. By \eqref{sufficientMassPreservedInsideSmallerBalls} we have that $(\tubes_1,Y_3)_\delta$ is a $\gtrsim 1$ refinement of $(\tubes_1,Y_2)_{\delta}$, which in turn is a $\gtrsim  \delta^{2\eta+2\eps_1}K_{\eps_1}^{-4}$ refinement of $(\tubes,Y)_\delta$. Furthermore, for each $T\in\tubes_1$ it is still the case that there is a set of $100r$-separated sub-tubes $\{T^{(j)}\}$, each of which has length $r$ and intersects $Y_3(T)$  (indeed, any sub-tubes $T^{(j)}$ from the previous collection that fail to intersect $Y_3(T)$ can be discarded), so that for each sub-tube $T^{(j)}$, there is exactly one $G'\in\mathcal{G}'$ with $T^{(j)}\cap E_{G'}\neq\emptyset$.

[REMOVED b0726]
\medskip

[REMOVED b0727]
\noindent {\bf Step 3.}
Let $\mu'\leq\mu$ and let $(\tubes_1,Y_4)_\delta$ be a $\gtrapprox_\delta1$ refinement  (we use $\gtrapprox_\delta$ to absorb the $K_{\eps_1}^{-4}$ factor) of $(\tubes_1,Y_3)_\delta$ with the property that $\#(\tubes_1)_{Y_4}(x)\sim\mu'$ for each $x\in\bigcup_{T\in\tubes_1}Y_4(T)$. Since $(\tubes_1,Y_4)_\delta$ is a $\approx_\delta \delta^{2\eta+2\eps_1}$ refinement of $(\tubes,Y)_\delta$, we have \begin{equation} \label{eq: mu'A5}
	\mu'\gtrapprox_\delta \delta^{2\eta+2\eps_1} \mu,
	\end{equation}  and hence $(\tubes_1,Y_4)_\delta$ is broad with error $\lessapprox_\delta \delta^{-3\eta-2\eps_1}$ and exponent $\beta$. We will select $\eta$ and $\eps_1$  sufficiently small, and $K$ sufficiently large so that $(\tubes_1,Y_4)_\delta$ is broad with error $\leq K\delta^{-\eps}$, and $\mu' \geq K^{-1}\delta^{\eps}\mu$ (c.f.~Conclusion (c) from Proposition \ref{grainsDecompBroad}).

[REMOVED b0728]
For each $G'\in\mathcal{G}'$, define $E'_{G'}=E_{G'}\cap\bigcup_{T\in\tubes_1}Y_4(T)$. After dyadic pigeonholing, we can select a set $\mathcal{G}''\subset\mathcal{G}'$ so that $|E'_{G'}|$ is the same (up to a factor of 2) for each $G'\in\mathcal{G}''$. For each $T\in\tubes_1$, define $Y_5(T) = Y_4(T)\cap\bigcup_{G''\in\mathcal{G}''}E'_{G''}$.

[REMOVED b0729]
Define $N = \#\mathcal{G}''$. Abusing notation, we will enumerate the elements of $\{E'_{G''}\colon G''\in\mathcal{G}''\}$ as $E_1,\ldots,E_N$.  Since $\#\tubes_Y(x)\sim \mu$ and   $K_{\eps_1}^{-1} \delta^{\eps_1} \frac{|E|}{\#\mathcal{G}} \leq |E_G|\leq K_{\eps_1} \delta^{-\eps_1} \frac{|E|}{\#\mathcal{G}}$ for each $G\in \mathcal{G}$ (the latter is true since $\mathcal{G}$ was the output of Proposition~\ref{grainsDecompProp}), we have
\begin{equation}\label{eq: lowerbdN}
\#\mathcal{G}\geq 	N=\#\mathcal{G}''\gtrapprox_{\delta} \delta^{2\eps_1} \#\mathcal{G}.
	\end{equation}

[REMOVED b0730]
Define $\tubes'=\tubes_1$ and $Y'(T) = Y_5(T)$. This choice of $(\tubes',Y')_\delta$ satisfies Conclusion (c) from Proposition \ref{grainsDecompBroad}.

[REMOVED b0731]
We have
\[
\bigcup_{T\in\tubes'}Y'(T) = \bigsqcup_{i=1}^N E_i,
\]
and if the constant $K=K(\eps_1)$ (recall that $\eps_1$ depends on $\eps$) is chosen sufficiently large, then for for each index $i=1,\ldots,N$ we have
\[
N^{-1}\Big|\bigcup_{T\in\tubes}Y(T)\Big|\lessapprox_\delta N^{-1}\Big|\bigcup_{T\in\tubes'}Y'(T)\Big| \lesssim |E_i| \leq K \delta (\operatorname{diam}(E_i))^2,
\]
where the final inequality is Corollary \ref{wonkewCor}. Thus we have established Conclusion (b) from Proposition \ref{grainsDecompBroad}. Recall that for each $T\in\tubes'$, we have a set $\{T^{(j)}\}$ of tube-segments, each of which has length $r$. These segments are $100r$-separated. Discarding segments if necessary, we may suppose that each tube segment $T^{(j)}$ intersects $Y'(T)$. It is still the case that for each surviving tube segments, there is exactly one index $i$ so that $Y'(T)\cap T^{(j)}\cap E_i\neq\emptyset$. This establishes Conclusions (d.i) and (d.ii).

[REMOVED b0732]
\medskip

[REMOVED b0733]
\noindent {\bf Step 4.}
It remains to establish Conclusion (a) from Proposition \ref{grainsDecompBroad}. We begin with Conclusion (a.i), i.e.~we must show that $N$ satisfies Inequality \eqref{boundOnN}.  In Step 3 we established Conclusion (d.ii). Combining this with \eqref{eq: rA5} and  \eqref{eq: lowerbdN}, we conclude that for each $T\in\tubes$, there are  $\lessapprox_{\delta}  \delta^{-2\eps_1}N^{1/3}$ indices $i$ for which $Y'(T)\cap E_i\neq\emptyset$. Thus by pigeonholing, there is an index $i$ so that
\[
\{\#T\in\tubes\colon Y'(T)\cap E_i\neq\emptyset\} \lessapprox_{\delta}  \delta^{-2\eps_1}N^{-2/3}(\#\tubes).
\]
Fix this index $i$, and denote the above set by $\tubes_i$.  We have
\begin{equation}\label{estimateNuMeasure}
\nu\big( \{(x,T,T')\in E_i \times \tubes_i^2\colon x \in Y'(T)\cap Y'(T'),\ \angle(\operatorname{dir}(T),\operatorname{dir}(T))\gtrapprox_\delta \delta^{ ( 3\eta+2\eps_1)/\beta}\big\} \lessapprox_{\delta}  \delta^{3-(3\eta+2\eps_1)/\beta}(\#\tubes_i)^2,
\end{equation}
where $\nu$ denotes the product of Lebesgue measure on $E_i$ with counting measure on $\tubes_i^2$. The above inequality is justified by the observation that for each pair $T,T'\in\tubes_i$ with $\angle(\operatorname{dir}(T),\operatorname{dir}(T'))\geq \delta^{( 3\eta+2\eps_1)/\beta}$, we have $|T\cap T'|\lesssim \delta^{3-( 3\eta+2\eps_1)/\beta}$.

[REMOVED b0734]
On the other hand, we have $|E_i| \gtrapprox_\delta  \delta^{\eps_1}N^{-1}\big(\mu^{-1}\delta^2(\#\tubes)\big)$, and since $(\tubes',Y')_\delta$ is broad with error $\lessapprox_\delta \delta^{-( 3\eta+2\eps_1)}$, we have that for each $x\in E_i$ there are $\gtrsim (\mu')^2$ pairs $T,T'\in\tubes_i$ so that $(x,T,T')$ is in the above set. We conclude that by \eqref{eq: mu'A5},
\begin{equation*}
\begin{split}
\mu\delta^{2+ 6\eta+4\eps_1}N^{-1}(\#\tubes) &\lessapprox_\delta  (\mu')^2 \cdot\Big( \delta^{4\eta+2\eps_1}N^{-1}\mu'^{-1}\delta^2(\#\tubes)\Big) \lesssim \textrm{LHS}\ \eqref{estimateNuMeasure}\\
& \lesssim \textrm{RHS}\ \eqref{estimateNuMeasure} = \delta^{-(3\eta+2\eps_1)/\beta+3} (\#\tubes_i)^2 \lesssim K_{\eps_1}^2 \delta^{-(3\eta+2\eps_1)/\beta -4\eps_1+3}N^{-4/3}(\#\tubes)^2.
\end{split}
\end{equation*}
Re-arranging, we have
\[
N^{1/3} \lessapprox_\delta K_{\eps_1}^2 \mu^{-1}\delta^{-(3\eta+2\eps_1)/\beta - 6\eta- 8\eps_1+1}(\#\tubes).
\]
The claimed bound on $N$ now follows by selecting $3\eta+2\eps_1<\eps \beta/20$, and choosing $K$ appropriately.

[REMOVED b0735]
Finally,  Conclusion (a.ii) follows from the definition of $r$ and \eqref{eq: lowerbdN}.
\end{proof}


### Operation 11: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Take the limit

Removed by this operation (2 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.

[REMOVED b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


### Operation 12: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Use local counts

Removed by this operation (6 blocks):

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


### Operation 13: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Take the least admissible rate.

Removed by this operation (4 blocks):

[REMOVED b0263]
\begin{proof}
Let $\alpha = \alpha(\sigma, \omega,t)>0$ be a small number to be specified below. Let $\eta,\kappa>0$ be small numbers that depend on $\omega,\omega',$ and $\sigma$. Our goal is to prove that if $(\tubes,Y)_{\delta}$ is $\delta^{\eta}$ dense with $\FS(\tubes)\leq\delta^{-\eta}$, then
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_{T\in\tubes}\Big|\geq \kappa\delta^{\omega'-\alpha}m^{-1}(\#\tubes)|T|\Big( m^{-3/2} (\#\tubes)|T|^{1/2} \Big)^{-\sigma},
\end{equation}
with $m = \CKT(\tubes)$. Note that the estimate \eqref{desiredOmegaOmegaPrimeVolumeBd} is slightly stronger than the desired estimate $\TcE(\sigma, \omega'-\alpha)$, since there is no additional $\delta^{\eps}$ loss; this stronger estimate is possible since $\omega'-\omega>0$, which gives us a bit of ``wiggle room.''

[REMOVED b0264]
\medskip

[REMOVED b0265]
\noindent{\bf Step 1.}
Without loss of generality we may suppose that $|Y(T)|\geq \delta^{\eta}|T|$ for each $T\in\tubes$. Let $\zeta_i=\zeta_i(\sigma, \omega,t)$, $i=1,\ldots,5$ be small quantities to be chosen below; we will have $\zeta_{i+1}$ very small compared to $\zeta_i$, and $\eta$ very small compared to $\zeta_5$.

[REMOVED b0266]
We first consider the case where there exists a subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$, and $\CFC(\tubes')\leq\delta^{-\zeta_4}$ (this assumption will remain until Step 4, where we will consider the case where no such subset exists). Abusing notation slightly, we will continue to use $\tubes$ to refer to this subset. In particular, we have that
\begin{equation}\label{lotsOfTubes}
\#\tubes \gtrapprox_\delta \delta^{\eta+\zeta_4}m|T|^{-1},\quad\textrm{and}\quad \CFC(\tubes)\leq\delta^{-\zeta_4}.
\end{equation}


### Operation 14: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Use balance

Removed by this operation (4 blocks):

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


### Operation 15: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Integrate densities

Removed by this operation (5 blocks):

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


### Operation 16: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Use local counts

Removed by this operation (5 blocks):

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


### Operation 17: patch `weakerPropEquivDE` (Lemma 6.4)

Submitter's reason (a hint, never evidence): Use aspect gain

Removed by this operation (2 blocks):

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


### Operation 18: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Use local counts

Removed by this operation (2 blocks):

[REMOVED b0215]
\medskip

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a24b4ab42e972edd3]
Apply Lemma \ref{positiveScaleBootstrap} with $\sigma=1/2$.


### `coveringTubesBroadCor` (Corollary 7.10) after this entry, in full

[b0347]
\begin{cor}\label{coveringTubesBroadCor}
Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their corresponding shading. Then there exists a $\gtrapprox_\delta 1$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$; a scale $\rho\in[\delta,1]$; and a balanced partitioning cover $\tubes_\rho$ of $(\tubes',Y')$, so that the following holds:
\begin{itemize}
	\item[(i)] Each point $x\in\RR^3$ is contained $\lessapprox_\delta \rho^{-\boldsymbol{\beta}}$ sets of the form $\bigcup_{\tubes'[T_\rho]}Y'(T)$, $T_\rho\in\tubes_\rho$.
	\item[(ii)] $\tubes'$ is broad with error $\approx_\delta 1$ relative to the cover $\tubes_\rho$.
\end{itemize}
\end{cor}

[NEW afb936bc620020e63]
At each point keep one tube per direction, at bounded cost by packing transverse centers at spacing $\delta$ and longitudinal centers at spacing one. Write $m(x)$ for the remaining count. Fix a maximal $r/10$-separated angular net for each dyadic $r$ between $\delta$ and one, including the endpoints, and use the radius-$r$ caps about its centers. At each point maximize the remaining count of a net cap times $r^{-\boldsymbol\beta}$, retain the directions in that cap, and delete all remaining directions within $1000r$ of its center. Continue while at least half the directions remain. The deleted set is covered by a bounded number of radius-$r$ net caps, so the maximizing property retains a fixed fraction of its count. Radius-one caps show each selected cap has count $\gtrsim r^{\boldsymbol\beta}m(x)$.

[NEW ae1308d19bfe1e8ef]
For each selected cap, any test cap of radius $s\in[\delta,r]$ is covered by a bounded number of net caps at a radius comparable to $s$. Maximality at the selection step gives count $O((s/r)^{\boldsymbol\beta})$ times the retained count, proving broadness of its directions. Use fixed tie orders. Pigeonhole in incidence mass to a common radius $\rho$ and a common dyadic count level, then retain exactly $\nu$ directions per selected cap in that level, at constant cost. Within each point the selected caps of that radius were separated by the deletions. Color the global $\rho$-net by conflicts at distance $300\rho$ and retain the color of greatest incidence mass. The color has disjoint $100\rho$ neighborhoods and gives the required set $\mathcal B$.

[NEW aa9f93a3a10f6427d]
Keep the surviving incidences as $Y_2$. At each point there are $O(\rho^{-\boldsymbol\beta})$ surviving caps, each with $\nu$ broad directions.

[b0349]
After refining $\tubes$ by a factor of $\approx_{\delta} 1$, we obtain a new pair $(\tubes_2,Y_2)_\delta$ that is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, and a set $\tubes_\rho$ of $\rho$ tubes with the property that $\tubes_\rho$ is a balanced partitioning cover of $\tubes_2$, and furthermore the family of convex sets $\{3T_\rho\colon T_\rho\in\tubes_\rho\}$ is a partitioning cover of $\tubes_2$. This means that for each $T_\rho\in\tubes_\rho$, $\tubes_2[T_\rho]=\tubes_2[3T_\rho]$.

[b0350]
For each $T\in\tubes_2$ with $T\subset T_\rho\in\tubes_\rho$, define
\[
Y_3(T) = \{x\in Y_2(T)\colon \#\{ T'\in\tubes_2[T_\rho]\colon x\in Y_2(T')\} \geq \kappa_0 \nu\}.
\]
Since $(\tubes_2,Y_2)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes,Y_2)_\delta$, if $\kappa_0>0$ is chosen sufficiently small (depending on the implicit constant mentioned previously), then $(\tubes_2,Y_3)_\delta$ is a $\approx_{\delta} 1$ refinement of $(\tubes_2,Y_2)_\delta$. Furthermore, for each point $x\in\bigcup_{T\in\tubes[3T_\rho]}Y_3(T) = \bigcup_{T\in\tubes[T_\rho]}Y_3(T)$, we have that the set of unit vectors $\{\dir(T)\colon T\in\tubes_2[3T_\rho]=\tubes_2[T_\rho],\ x\in Y_3(T)\}$ is broad inside $B(\dir(T_\rho), 2\rho)$ with error $O(1)$, in the sense of Definition \ref{broadnessDefn}.
We conclude that the pair $(\tubes_2,Y_3)_\delta$ and $\{3T_\rho, T_\rho\in\tubes_\rho\}$ satisfy the conclusions of Corollary \ref{coveringTubesBroadCor} (with $3\rho$ in place of $\rho$).
\end{proof}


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

[b0747]
After dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a $\sim(\log 1/\delta)^{-1}$ refinement, we may suppose there exists a number $\mu\geq 1$ so that $\#\tubes_Y(x)\in[\mu,2\mu)$ for every $x\in\bigcup_{T\in\tubes}Y(T)$; we still have that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$.

[b0748]
Apply Lemma \ref{grainsDecompBroad} to $(\tubes,Y)_\delta$ with $\eps_1$ in place of $\eps$ and $\beta$ as above; we can do this, provided we select $\eta>0$ sufficiently small depending on $\eps_1$ and $\beta$. Let $K_1, N$, $(\tubes_1,Y_1)_\delta$, and $E_1,\ldots,E_N$ be the output of that lemma. In particular, $(\tubes_1,Y_1)$ is broad with error $K_1 \delta^{-\eps_1}$. Note that by Item (a), we have
\begin{equation}\label{lowerBdOnR}
r \geq K_1^{-2}\delta^{2\eps_1}(\delta \#\tubes)^{-1}  \mu.
\end{equation}

[NEW a79cad37a994db185]
For each $i$ put $\tubes^{(i)}=\{T\in\tubes_1:Y_1(T)\cap E_i\ne\emptyset\}$. Keep the indices $I_1$ for which the local incidence mass is at least $\delta^{2\eps_1}\delta^2 r\,\#\tubes^{(i)}$. By the separated segments in Item (d) of Lemma \ref{grainsDecompBroad}, $\sum_i\#\tubes^{(i)}\lesssim r^{-1}\#\tubes$. Hence the discarded mass is $\lesssim\delta^{2\eps_1}\delta^2\#\tubes$, which is less than half the $Y_1$ mass when $\eta<\eps_1/2$ and $\delta_0$ is small. The restriction to a retained $E_i$ preserves the broadness bound at each of its points, since it retains all incidences there.

[b0751]
\medskip

[b0752]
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

[b0753]
After dyadic pigeonholing, we can select a number $\mu'$ and a set of indices $I_1'\subset I_1$ so that $\mu_i\sim\mu'$ for each $i\in I_1'$. We will choose $\mu'$ in such a way that if we define  $\mathcal{G} = \{G_i\colon i\in I_1'\}$, define the shading
\[
Y(G_i) = \bigcup_{T\in \tubes^{(i)\prime}} Y^{(i)\prime}(T),
\]
and define the shading
\[
Y_2(T)=Y_1(T) \cap \bigcup_G Y(G),
\]
where the union is taken over those $G\in\mathcal{G}$ for which $T\in \tubes^{(i)\prime}$, then $(\tubes_1,Y_2)_\delta$ is a $\gtrapprox_\delta\delta^{\eps_2}$ refinement of $(\tubes_1,Y_1)_\delta$, and thus a $\gtrapprox_{\delta}\delta^{\eps_1+\eps_2}$ refinement of $(\tubes,Y)_\delta$.

[b0754]
Note that for each $G_i\in\mathcal{G}$, we have $Y(G_i)\subset G_i\cap E_i$, and thus the sets $\{Y(G)\colon G\in\mathcal{G}\}$ are disjoint. Furthermore, $|Y_1(G)|\geq\kappa_2\delta^{\eps_2}|G_i|$, and thus $(\mathcal{G},Y)_{\delta\times r\times r}$ is $\kappa_2\delta^{\eps_2}$ dense.

[b0755]
We have the following:
\begin{itemize}
\item[(i)] $\bigcup_{\tubes}Y_2(T) = \bigsqcup_{G\in\mathcal{G}}Y(G)$.
\item[(ii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
\item[(iii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $Y_2(T)\cap G \subset Y(G)$.
\end{itemize}
Item (iii) follows from the fact that if  $Y_2(T)\cap Y(G_i)\neq\emptyset$  for some $G_i\in\mathcal{G}$ (recall that $G_i$ is a prism associated to a set $E_i$), then there is a length-$r$ sub-tube $T^{(j)}\subset T$ so that $Y_2(T)\cap T^{(j)}\subset E_i\subset Y(G_i)$. Since the sub-tubes $\{T^{(j)}\}$ associated to $T$ are $100r$ separated, and $\operatorname{diam}(G)\leq 10r$, we conclude that $T^{(j)}$ is the only sub-tube from the above collection that intersects $G$.

[b0756]
We conclude that $(\mathcal{G}, Y)_{\delta\times r\times r}$ is a robustly $\kappa_2\delta^{\eps_2}$-dense two-scale grains decomposition of $(\tubes_1,Y_2)_\delta$ wrt the single 1-tube $\{T_1\}$. Finally, the desired bound on $r$ is given by \eqref{lowerBdOnR}.
\end{proof}


### `grainsDecompBroad` (Lemma A.5) after this entry, in full

[b0716]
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

[NEW a257e9ceb42a4c431]
Put $U=\bigcup_T Y(T)$, $n=\#\tubes$ and $M=\sum_T|Y(T)|$, so $\mu|U|\leq M\leq 2\mu|U|$ and $M\gtrsim\delta^{2+\eta}n$. Choose an auxiliary exponent $0<p<1/10$ with $3(18+8/\beta)p<\eps$ and $8p<\beta$, and take $\eta\leq p$. Constants below may depend on $p,\beta$. For $\delta$ bounded below take $N=r=1$, $E_1=U$, and keep all original shadings, discarding empty-shaded tubes: the unit tube itself is its one segment, and the diameter and volume conclusions follow from $U\subset B(0,1)$ and the isodiametric bound. We work at sufficiently small $\delta$.

[NEW ad72999e2aa75780c]
Apply Proposition \ref{grainsDecompProp} with exponent $p$ to an open superset of $U$ in the unit ball with excess volume below $(4K_p)^{-1}\delta^p|U|$. Ignore the boundary of the ball. With $H=\#\mathcal G$ and $r=\max(2\delta,H^{-1/3})$, the pieces $E_G$ capture volume $\gtrsim\delta^p|U|$, each has volume $O(\delta^{-p}|U|/H)$, and each tube meets $O(\delta^{-p}/r)$ pieces. The grain thickness gives $\delta\lesssim H^{-1/3}$. Thus $r\sim H^{-1/3}$ and $\delta<r\leq1$ for small $\delta$.

[NEW a4f1890d9f223d06d]
Tile space by cubes of side $r/100$ and split the pieces by the cubes. Each piece meets $O(1)$ cubes, so each tube still meets $O(\delta^{-p}/r)$ parts. Discard tube-part incidences of volume less than $c\delta^{2+\eta+2p}r$. The count bounds the loss by $O(c\delta^{2+\eta+p}n)$, below half the captured mass for small $c$. In each cube a tube contributes $O(\delta^2r)$ volume, so at most $O(\delta^{-\eta-2p})$ parts compete. Keep the largest per tube and cube, and then one cube color by shaded mass, with same-color cubes at distance at least $201r+4\delta$ using a bounded number of colors. The mass retained is $\gtrsim\delta^{4p}M$. Axial projections of the shaded points in any cube fit into an interval of length $r$ within the unit segment, using end caps if needed. Thus the covering sub-tubes are $100r$-separated and each carries one part label.

[NEW a8532c3e4f68e4c09]
Discard points of multiplicity below $c_1\delta^{4p}\mu$, losing at most half the retained mass for small $c_1$. Pigeonhole the part volumes into one dyadic class. There are $O(H)=O(\delta^{-3})$ parts, so those below $\delta^5|U|$ are negligible and the remaining losses are logarithmic. For the selected nonempty parts $E_1,\ldots,E_N$ the total volume is $\gtrsim\delta^{5p}|U|$, each has volume at least a constant times $\delta^{5p}|U|/N$, and the mass is $\gtrsim\delta^{9p}M$. Comparison with the input multiplicity gives broadness with error $O(\delta^{-5p})$. Omit empty segments; the cube choices give (d).

[NEW a624f7730c8b12920]
For the upper bound in (b), each part has diameter $D\leq 2r$ and lies within $100\delta$ of the zero set of a polynomial of degree at most $K_p$. The relevant zero-set points lie in a ball of radius $D+101\delta$ centered at any point of the part. Theorem \ref{WonkewThm} gives volume $O(\delta D^2)$ if $D\geq\delta$, and the isodiametric bound suffices if $D<\delta$. Also every part has volume $\lesssim\delta^{-p}|U|/H$, so $N\gtrsim\delta^{6p}H$ and $r\gtrsim\delta^{2p}N^{-1/3}$.

[NEW aad40471c85468ef2]
Each tube meets at most $O(r^{-1})$ parts in its surviving shading. Hence some part $E_i$ receives incidences from at most $O(n/(rN))$ tubes. At every point in that part the angular cap estimate, applied to the two antipodal caps of radius $\delta^{8p/\beta}$, guarantees $\gtrsim\delta^{8p}\mu^2$ ordered pairs at acute axis angle at least $\delta^{8p/\beta}$. Each such pair overlaps in volume $O(\delta^{3-8p/\beta})$. Integrating over $E_i$ and using $|U|\gtrsim\delta^{2+p}n/\mu$ yields
\[
\delta^{14p+2}\mu n/N\lesssim \delta^{3-8p/\beta}(n/(rN))^2.
\]
With the lower bound on $r$, this implies $N^{1/3}\lesssim\delta^{1-(18+8/\beta)p}n/\mu$. The choice of $p$ gives all the desired exponents, after increasing $K$ and taking $\delta$ sufficiently small for the mass refinement.


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW a8471cd6aa26eb1fc]
For nonempty families let $n=\#\tubes$. Essential distinctness gives $n\lesssim\delta^{-4}$, and $\FS(\tubes)\lesssim\delta^{-2}$ since a slab containing any tube has volume at least $|T|$. Also $\CKT(\tubes)\geq1$ by the test on an individual tube. Thus the factor raised to $-\sigma$ in either assertion has base $O(\delta^{-5})$. By Lemma \ref{positiveScaleBootstrap}, both assertions hold at every positive $\sigma$ with $\omega=0$. For any $\eps>0$ choose $0<\sigma\leq\min(2/3,\eps/10)$ and apply both positive-$\sigma$ estimates with loss $\eps/2$. This gives $\cD(0,0)$ and $\cE(0,0)$.


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[b0196]
\begin{proof}[Proof of Proposition \ref{EiffF}]
It suffices to prove that $\TcE(\sigma,\omega)\implies \cF(\sigma,\omega)$. Fix $0 <\sigma\leq 2/3,\ \omega> 0$, and suppose $\TcE(\sigma,\omega)$ is true. Fix $\eps>0$. Then there exists $\eta_0>0$ so that the volume estimate \eqref{TCEEstimate} holds for all pairs $(\tubes,Y)_{\delta}$ that are $\delta^{\eta_0}$ dense and satisfy $\FS(\tubes)\leq\delta^{-\eta_0}$.

[b0197]
Let $\kappa,\eta>0$ be quantities to be determined below. Let $0<a\leq b\leq 1$ and let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Our goal is to prove that
\begin{equation}\label{desiredIneqForPropEiffF}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
with $m,\ell$, and $D$ as defined in \eqref{defnOfD}.

[b0198]
\medskip

[b0199]
\noindent {\bf Step 1.}
Let $\eta_1$ be a small quantity to be determined later (we will select $\eta_1$ very small compared to $\eta_0$, and $\eta$ very small compared to $\eta_1$). We will choose $\eta>0$ sufficiently small so that we can apply Lemma \ref{isolatePrismsBroad} with $\eta_1/4$ in place of $\eps$ to $(\mathcal{P},Y)_{a\times b \times 1}$. Denote the output of that lemma by $(\mathcal{P}_1,Y_1)_{a\times b\times 1}$ and $\mathcal{W}$. By Conclusion (B) of Lemma \ref{isolatePrismsBroad} we have $\FS(\mathcal{P}_1^{W})\leq a^{-\eta_1/4}$ for each $W\in\mathcal{W}_1$. By Conclusion (E) of Lemma \ref{isolatePrismsBroad}, we have
\begin{equation}\label{disjointnessOfP1}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \sum_{W\in\mathcal{W}}\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big|.
\end{equation}

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[NEW a4f53e346ba765d64]
In each normalized $W$, take a maximal separated tube net from \eqref{densityOfTildeBNbhd}, enlarge it by a fixed factor, and assign each prism to a containing tube. Contract by a fixed factor and extend each contracted axis about its nearest point to the origin to a unit segment, giving tubes of radius comparable to $\tilde b$ in the unit ball. Each tube still contains its contracted assigned prisms and shading. Color conflicting extended tubes by packing the original net at angular and transverse spacing $\tilde b$ and longitudinal spacing one. One color retains a constant share by population. Keep a dyadic level of assigned populations in this parent, at subpower cost. Write $\tubes_W$ for these tubes, $h_W$ for the population of each up to a factor of two, and $n_W\sim h_W\#\tubes_W$ for their total assigned population. Shade the tubes by intersection with the contracted local shaded union. Equation \eqref{densityOfTildeBNbhd} gives density $\gtrsim a^{\eta_1}$.

[NEW a9c3b5077aee6519d]
Pulling back slab tests, whose capped widths are $O(|S|)$ when a unit tube is counted, and using assigned balance gives $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Similarly every convex test, pulled back from the normalization of $W$, counts disjoint assigned prisms, giving $\CKT(\tubes_W)\lesssim m |W||T|/(h_W|P|)$ for a coarse tube $T\in\tubes_W$. If $\tilde b\leq a^{\eps/5}$, the density and slab bounds meet the hypotheses of $\TcE(\sigma,\omega)$ with loss $\eps/2$ by taking $\eta_1$ sufficiently small. Its dimensionless factor $\CKT(\tubes_W)^{3\sigma/2-1}(\#\tubes_W)^{1-\sigma}|T|^{1-\sigma/2}$ is bounded above by a constant: use $\CKT(\tubes_W)\gtrsim\max(1,(\#\tubes_W)|T|)$ and $\#\tubes_W\lesssim |T|^{-2}$. Hence for $\tilde b>a^{\eps/5}$ one tube's shading gives the same lower bound with loss $a^{\eps/2+O(\eta_1)}$ and scale factor $b^\omega$.

[b0208]
We know that each prism $W\in\mathcal{W}$ has the same dimensions up to a factor of 2; call these dimensions $s\times t\times 1$. Then for each $W\in\mathcal{W}$ and each $T\in \tubes_W$, we have that $\phi_W^{-1}(T)$ is comparable to a rectangular prism of dimensions $s\tilde b\times t\tilde b\times 1$.

[NEW a1e85c11a3271c253]
Undo both normalizations and take John boxes $\hat{\mathcal P}$ of longest side $\sim1$ by the preceding dimensions. Each box contains its assigned prisms, so its shorter dimensions $a',b'$ satisfy $a'\gtrsim a$ and $b'\gtrsim b$. Also $|\hat P|\sim |W||T|$. Put $N=\#\mathcal P$, $J=\#\mathcal W$ and $L=\min_{W,\hat P}|\hat P|/(|P|\sqrt{h_W})$, with the minimum over boxes in their assigned parent.

[NEW a88e416535692516d]
Substituting the convex bound with $3\sigma/2-1\leq0$ and undoing both normalizations, the contribution of $W$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-\sigma/2}n_W(|W|^{1/2}L/n_W)^\sigma$. Here $n_W\leq\#\mathcal P_1[W]\lessapprox_a N/J$ by the original balance. Summing the disjoint contributions, with $\sum_W n_W\gtrapprox_a a^{\eta_1}N$, gives
\begin{equation}\label{secondEstimateBigcupCalP}
\Big|\bigcup_PY(P)\Big|\gtrapprox_a
a^{\eps/2+O(\eta_1)} b^\omega m^{-1}N|P|(m^{-3/2}N|P|^{1/2})^{-\sigma}
[J|W|^{1/2}]^\sigma L^\sigma .
\end{equation}

[b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.

[NEW af85b0ccabd57bf31]
The contained population calculation below proves
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2
\end{equation}
for every box in $W$. Thus $L\gtrsim D^{-1}$, and the preceding slab estimate gives \eqref{desiredIneqForPropEiffF} for sufficiently small $\eta_1$.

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


### `weakerPropEquivDE` (Lemma 6.4) after this entry, in full

[b0262]
\begin{lem}\label{weakerPropEquivDE}
Let $0<\sigma\leq 2/3$. For all $\omega,t>0$, there exists $\alpha>0$ so that the following holds for all $\omega'\geq \omega+t$.  Suppose $\cD(\sigma,\omega)$ and $\cE(\sigma,\omega')$ are true. Then $\TcE(\sigma, \omega'-\alpha)$ is true.
\end{lem}

[NEW aba16876bc986e776]
By monotonicity and the arbitrary-loss convention, it suffices to consider the least $\omega'\geq\omega+t$ for which $\cE(\sigma,\omega')$ holds. This exponent is determined by $\sigma,\omega,t$, and the same improvement then applies at any larger rate. Fix a nonempty $\delta^{\eta/3}$ dense input with slab constant at most $\delta^{-\eta/3}$. Put $N=\#\tubes$ and $m=\CKT(\tubes)$ for this input. It suffices to prove
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_T Y(T)\Big|\gtrsim\delta^{\omega'-\alpha} m^{-1}N|T|(m^{-3/2}N|T|^{1/2})^{-\sigma}.
\end{equation}
The factor apart from the scale power is $(m^{-1}N|T|)^{1-3\sigma/2}(\sqrt N|T|)^\sigma$. The first base is $O(1)$ by the unit-ball test and the second is $O(1)$ by essential distinctness. Thus an available lower bound in terms of $(\sqrt n|T|)^\sigma$ dominates this factor up to the loss from replacing $N$ by a comparable or refined population $n$. Keep the tubes with shading density at least $\delta^{\eta/3}/2$. Their number is $\gtrsim\delta^{\eta/3}N$, so their slab constant is $O(\delta^{-2\eta/3})\leq\delta^{-\eta}$ for small $\delta$. Choose successive small exponents $\zeta_1,\ldots,\zeta_5$ and then $\eta$. If a subset of relative size at least $\delta^\eta$ has Frostman convex constant at most $\delta^{-\zeta_4}$, restrict to it for the trichotomy.

[b0267]
If $\zeta_4$ and $\eta$ are chosen sufficiently small compared to $\zeta_1,\zeta_2,\zeta_3$, then we can apply Proposition \ref{tubeTricotProp} to $(\tubes,Y)_{\delta}$, with $\zeta_1,\zeta_2,\zeta_3$ as specified above. We will select $\zeta_1=\zeta_1(\omega)$ and $\eta$ sufficiently small so that if Conclusion (A) of Proposition \ref{tubeTricotProp} holds, then we can use Theorem \ref{WZThm52} to conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega},
\]
and hence \eqref{desiredOmegaOmegaPrimeVolumeBd} holds provided we choose $\alpha(\omega,t)\leq t$. Henceforth we shall assume that Conclusion (A) of Proposition \ref{tubeTricotProp} does \emph{not} hold.

[b0268]
\medskip

[NEW af24c7f8d9c190588]
We use the following volume comparison in the two cases involving tube covers. Take equal-radius parent tubes $P$, each with a local shaded family of thinner tubes contained in it and of density at least $\delta^{O(\eta)}$ on average. Tile space by cubes of side the parent radius $r$. For each parent take a dyadic level of the density of its child union on these cubes that preserves a reciprocal logarithmic fraction of its incidence mass, and restrict its child shadings to that level. There are polynomially many cubes and child tubes, so levels below $\delta^C$ contribute negligible mass for large fixed $C$. If the selected density is $\lambda_P$, the local retained union has volume $\lesssim\lambda_P|P|$ because $O(r^{-1})$ cubes meet $P$. Shade $P$ by its intersections with radius-$r$ balls centered at one retained point of each selected cube. This is $\gtrapprox_\delta\delta^{O(\eta)}$ dense: each selected cube contains at most $O(r|T|)$ shading per child, so the retained mass requires $\gtrapprox_\delta\delta^{O(\eta)}r^{-1}$ cubes, whose balls have bounded overlap and intersect $P$ in volume $\gtrsim r^3$ each. At each point in the parent shading the full child union has density $\gtrsim\lambda_P$ in a ball of radius $O(r)$. Integrating and using Fubini gives a lower bound for the child union by the parent shading union volume times $\inf_P\lambda_P$. Thus at each transition we may multiply by the least local retained child union volume in parent coordinates. Applying this from fine to coarse allows later restrictions of parent shadings without changing the previous comparison.

[NEW a06fc16e68e4bd0f6]
For a normalized family of $d$ tubes of $\gtrapprox_\delta\delta^{O(\eta)}$ dense shading and $\CFC\lessapprox_\delta\delta^{-a}$, write $n$ for its population and $v$ for its tube volume. Both $\CKT\lessapprox_\delta\delta^{-a}nv$ and $\FS\lessapprox_\delta\delta^{-a}$. The former may be substituted into $\cE$ since $-1+3\sigma/2\leq0$. For any fixed loss $L>0$, this gives a normalized union lower bound $\gtrapprox_\delta\delta^{L+a}d^{\omega'}(\sqrt n\,v)^\sigma$. Apply $\cE$ with loss $L$ for $d\leq\delta^{L/4}$ and $\eta$ sufficiently small. For larger $d$ the same estimate follows from one shading, since $d^2>\delta^{L/2}$ and $\sqrt n\,v\lesssim1$ by tube packing.

[NEW a2b6781b87ccad848]
In trichotomy case (B) perform the volume comparison at the scales $\tau$ and $\rho$. At the outer and inner transitions use the preceding estimate with $\omega'$ and $a=\zeta_2$ at both transitions. At the middle ratio $d=\tau/\rho\leq\delta^{\zeta_1/5}$ the population satisfies $nv\gtrsim\delta^{\zeta_2}$ and the convex Katz--Tao constant is $\lesssim\delta^{-\zeta_2}$, giving a Frostman slab constant $\lesssim\delta^{-2\zeta_2}$. Apply $\cD(\sigma,\omega)$ with loss $L$ and $\zeta_2$ sufficiently small. Its resulting factor $nv(n\sqrt v)^{-\sigma}$ is $(\sqrt n\,v)^\sigma(nv)^{1-3\sigma/2}$, so this middle baseline costs at most a further $\delta^{\zeta_2}$.

[NEW a2c53455a5e5ec7a4]
Balance makes the product of the three populations comparable up to subpower factors to $\#\tubes$ after refinement; the three normalized tube volumes multiply to $|T|$ up to constants. The scale factors multiply to $\delta^{\omega'}(\rho/\tau)^{\omega'-\omega}\geq\delta^{\omega'-\zeta_1 t/5}$. Thus the union is $\gtrapprox_\delta\delta^{\omega'-\zeta_1t/5+3L+3\zeta_2}((\#\tubes)^{1/2}|T|)^\sigma$. Population refinements here cost at most $\delta^{O(\eta)}$ beyond subpower factors. The strict gain persists when $L,\zeta_2$ are small compared to $\zeta_1t$.

[b0274]
\medskip

[NEW a4ae6b73099a38e52]
In case (C) apply Proposition \ref{aLLbProp}(B) with loss $\zeta_2\omega/200$, taking $\zeta_3$ and $\eta$ sufficiently small. The aspect condition gives an improvement in the scale exponent of at least $\zeta_2\omega/200$. Its population factor is $((\#\tubes)^{1/2}|T|)^\sigma$ for the retained family. The comparison with \eqref{desiredOmegaOmegaPrimeVolumeBd} in the preceding case applies here with the same $\delta^{O(\eta)}$ population loss.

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

[b0280]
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

[NEW affe51df53c7eb594]
For the almost-round factors choose a fresh loss $L>0$ small compared to $\zeta_4t$, then perform the volume comparison above at radius $b$, using the fine families of the retained factors assigned to the parents. Select a dyadic population level of parents by the mass of their assigned families. The shadings on retained fine tubes are still individually dense, so the comparison gives dense shadings on the parents. The bounds of Step 4, together with $b\leq\delta^{\zeta_4/3}$, allow $\cD(\sigma,\omega)$ on the parent family with loss $L$ when $\zeta_5,\eta$ are sufficiently small. Apply the local estimate from the preceding comparison to the fine families at $d=\delta/b$ and $a=O(\zeta_5)$.

[NEW aba1e1dd94f62fe0f]
Write $n_P$ for the fine population in one parent and $v=|T|/|T_b|$ for the normalized volume. The original convex Katz--Tao test gives $n_Pv\leq m$. Therefore $(\sqrt{n_P}\,v)^\sigma$ dominates $m^{-1}n_Pv(m^{-3/2}n_P\sqrt v)^{-\sigma}$, since their ratio in the reverse order is $(n_Pv/m)^{1-3\sigma/2}$. Multiply by the parent estimate. The retained assigned populations give $n_P\#\tubes_b\gtrapprox_\delta\delta^{O(\zeta_5+\eta)}N$, and the volume ratios cancel. The scale factor is $\delta^{\omega'}b^{\omega-\omega'}\geq\delta^{\omega'-\zeta_4t/3}$. Losses in this case are at most $\delta^{2L+O(\zeta_5+\eta)}$ up to subpower factors, including the population discarded at Step 4. Taking $L,\zeta_5,\eta$ sufficiently small relative to $\zeta_4t$ gives \eqref{desiredOmegaOmegaPrimeVolumeBd} with positive $\alpha$. For $delta$ bounded below one average shading suffices on decreasing the constant, since the dimensionless right-hand factor is bounded by the tube count estimate and the unit-ball test.


## Obligations

### O-proof:new:transverse-prism-family

Is the proof of the new unit `new:transverse-prism-family` (operation above) a complete and correct proof of its statement?

### O-proof:new:weighted-transverse-prisms

Is the proof of the new unit `new:weighted-transverse-prisms` (operation above) a complete and correct proof of its statement?

### O-proof:new:positive-scale-bootstrap

Is the proof of the new unit `new:positive-scale-bootstrap` (operation above) a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:coveringTubesBroadCor

Is the proof of `coveringTubesBroadCor` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecompBroad

Is the proof of `grainsDecompBroad` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:weakerPropEquivDE

Is the proof of `weakerPropEquivDE` printed above under "after this entry, in full" a complete and correct proof of its statement?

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


### O-ref:secondEstimateBigcupCalP@b0214

The kept passage below (block b0214 of `EiffF`) refers to `secondEstimateBigcupCalP`. That label was defined by text this entry removes and is now defined by the new block a88e416535692516d of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `secondEstimateBigcupCalP`:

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

New text of `secondEstimateBigcupCalP`:

[NEW a88e416535692516d]
Substituting the convex bound with $3\sigma/2-1\leq0$ and undoing both normalizations, the contribution of $W$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}|P|^{1-\sigma/2}n_W(|W|^{1/2}L/n_W)^\sigma$. Here $n_W\leq\#\mathcal P_1[W]\lessapprox_a N/J$ by the original balance. Summing the disjoint contributions, with $\sum_W n_W\gtrapprox_a a^{\eta_1}N$, gives
\begin{equation}\label{secondEstimateBigcupCalP}
\Big|\bigcup_PY(P)\Big|\gtrapprox_a
a^{\eps/2+O(\eta_1)} b^\omega m^{-1}N|P|(m^{-3/2}N|P|^{1/2})^{-\sigma}
[J|W|^{1/2}]^\sigma L^\sigma .
\end{equation}

Kept passage:

[b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block af85b0ccabd57bf31 of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW af85b0ccabd57bf31]
The contained population calculation below proves
\begin{equation}\label{needToControlPInsideHatP}
h_W\lesssim (D|\hat P|/|P|)^2
\end{equation}
for every box in $W$. Thus $L\gtrsim D^{-1}$, and the preceding slab estimate gives \eqref{desiredIneqForPropEiffF} for sufficiently small $\eta_1$.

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


### O-ref:desiredOmegaOmegaPrimeVolumeBd@b0267

The kept passage below (block b0267 of `weakerPropEquivDE`) refers to `desiredOmegaOmegaPrimeVolumeBd`. That label was defined by text this entry removes and is now defined by the new block aba16876bc986e776 of `weakerPropEquivDE`. Does the passage still hold, read with the new text in place of the old?

Old text of `desiredOmegaOmegaPrimeVolumeBd`:

[REMOVED b0263]
\begin{proof}
Let $\alpha = \alpha(\sigma, \omega,t)>0$ be a small number to be specified below. Let $\eta,\kappa>0$ be small numbers that depend on $\omega,\omega',$ and $\sigma$. Our goal is to prove that if $(\tubes,Y)_{\delta}$ is $\delta^{\eta}$ dense with $\FS(\tubes)\leq\delta^{-\eta}$, then
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_{T\in\tubes}\Big|\geq \kappa\delta^{\omega'-\alpha}m^{-1}(\#\tubes)|T|\Big( m^{-3/2} (\#\tubes)|T|^{1/2} \Big)^{-\sigma},
\end{equation}
with $m = \CKT(\tubes)$. Note that the estimate \eqref{desiredOmegaOmegaPrimeVolumeBd} is slightly stronger than the desired estimate $\TcE(\sigma, \omega'-\alpha)$, since there is no additional $\delta^{\eps}$ loss; this stronger estimate is possible since $\omega'-\omega>0$, which gives us a bit of ``wiggle room.''

New text of `desiredOmegaOmegaPrimeVolumeBd`:

[NEW aba16876bc986e776]
By monotonicity and the arbitrary-loss convention, it suffices to consider the least $\omega'\geq\omega+t$ for which $\cE(\sigma,\omega')$ holds. This exponent is determined by $\sigma,\omega,t$, and the same improvement then applies at any larger rate. Fix a nonempty $\delta^{\eta/3}$ dense input with slab constant at most $\delta^{-\eta/3}$. Put $N=\#\tubes$ and $m=\CKT(\tubes)$ for this input. It suffices to prove
\begin{equation}\label{desiredOmegaOmegaPrimeVolumeBd}
\Big|\bigcup_T Y(T)\Big|\gtrsim\delta^{\omega'-\alpha} m^{-1}N|T|(m^{-3/2}N|T|^{1/2})^{-\sigma}.
\end{equation}
The factor apart from the scale power is $(m^{-1}N|T|)^{1-3\sigma/2}(\sqrt N|T|)^\sigma$. The first base is $O(1)$ by the unit-ball test and the second is $O(1)$ by essential distinctness. Thus an available lower bound in terms of $(\sqrt n|T|)^\sigma$ dominates this factor up to the loss from replacing $N$ by a comparable or refined population $n$. Keep the tubes with shading density at least $\delta^{\eta/3}/2$. Their number is $\gtrsim\delta^{\eta/3}N$, so their slab constant is $O(\delta^{-2\eta/3})\leq\delta^{-\eta}$ for small $\delta$. Choose successive small exponents $\zeta_1,\ldots,\zeta_5$ and then $\eta$. If a subset of relative size at least $\delta^\eta$ has Frostman convex constant at most $\delta^{-\zeta_4}$, restrict to it for the trichotomy.

Kept passage:

[b0267]
If $\zeta_4$ and $\eta$ are chosen sufficiently small compared to $\zeta_1,\zeta_2,\zeta_3$, then we can apply Proposition \ref{tubeTricotProp} to $(\tubes,Y)_{\delta}$, with $\zeta_1,\zeta_2,\zeta_3$ as specified above. We will select $\zeta_1=\zeta_1(\omega)$ and $\eta$ sufficiently small so that if Conclusion (A) of Proposition \ref{tubeTricotProp} holds, then we can use Theorem \ref{WZThm52} to conclude that
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \gtrsim \delta^{\omega},
\]
and hence \eqref{desiredOmegaOmegaPrimeVolumeBd} holds provided we choose $\alpha(\omega,t)\leq t$. Henceforth we shall assume that Conclusion (A) of Proposition \ref{tubeTricotProp} does \emph{not} hold.


### O-ref:desiredOmegaOmegaPrimeVolumeBd@b0279

The kept passage below (block b0279 of `weakerPropEquivDE`) refers to `desiredOmegaOmegaPrimeVolumeBd`. That label was defined by text this entry removes and is now defined by the new block aba16876bc986e776 of `weakerPropEquivDE`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `desiredOmegaOmegaPrimeVolumeBd`: printed under the first obligation for this label.)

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


### O-ref:OnePrismWithTangentPlanes@b0513

The kept passage below (block b0513 of `WiderGrainsSmallCKT`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a468fd054756c1ae8 of `new:weighted-transverse-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0513]
\[
\frac{a}{b} + \sup_{P\in\mathcal{P}_2}\angle(\Pi(P_0),\Pi(P))\gtrsim \theta_0.
\]
We have $|Y_3(P_0)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; each $P\in\mathcal{P}_2$ satisfies $|Y_2(P)|\geq \frac{1}{100}\delta^{2\eta}|P_0|$; and $Y_2(P)$ is regular. Thus we can apply Lemma \ref{OnePrismWithTangentPlanes} (with $Y_3(P_0)$ in place of $Y_0(P_0)$ and $(\mathcal{P}_2,Y_2)_{a\times b\times c}$ in place of $(\mathcal{P},Y)_{a\times b\times c}$) to conclude that
\begin{equation}\label{thickenedNeighbourhoodDense}
\Big|N_{b \theta_0}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_\delta \delta^{8\eta} |N_{b \theta}(P_0)|.
\end{equation}


## Text the new blocks refer to

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

`aLLbProp` is defined in block b0138 of `aLLbProp` (Proposition 5.1), statement:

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

`equivDE` is defined in block b0030 of `equivDE` (Proposition 1.6), statement:

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

`grainsDecompBroad` is defined in block b0716 of `grainsDecompBroad` (Lemma A.5), statement:

[b0716]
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

`improvingProp` is defined in block b0032 of `improvingProp` (Proposition 1.7), statement:

[b0032]
\begin{prop}\label{improvingProp}
There exists a function $g\colon [0,2/3]\times(0,1]\to(0,1]$ so that the following is true. Let $0\leq\sigma\leq 2/3,\ \omega>0$. Then $\cE(\sigma,\omega)\implies \cD(\sigma,\omega-g(\sigma,\omega))$.
\end{prop}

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

`LemEiContainedInPlaneRescaled`, block b0744 of `LemEiContainedInPlaneRescaled` (Corollary A.7):

[b0744]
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

`isolatePrismsBroad`, block b0191 of `isolatePrismsBroad` (Lemma 5.15):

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

`WZThm52`, block b0257 of `WZThm52` (Theorem 6.2):

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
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
