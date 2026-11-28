# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Grain estimates
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 2244a75e611c9841b5b9768e9a84490b8dc3218ba62d5de33d3b88e0258259ec (depth 2), 3990 lines, 74 pages
- resulting state: 9976f1a4b1fddcb2bd3e2a00eb2804058d70b808bbed72aa22168f526763f4f3 (depth 3), 3473 lines, 65 pages
- cut: 517 lines (an entry must cut at least 54, one page)
- obligations: 28

## Operations

### Operation 1: patch `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Planar

Removed by this operation (5 blocks):

[REMOVED b0738]
\begin{proof}
First, after dyadic pigeonholing and replacing $(\tubes,Y)_\delta$ by a refinement, we may suppose that there is a number $\mu$ so that $\#\tubes_Y(x)\sim \mu$ for all $x\in\bigcup_{T\in\tubes}Y(T)$; we still have that $(\tubes,Y)_\delta$ is $\gtrapprox_\delta\delta^\eta$ dense, and $(\tubes,Y)_\delta$ is broad with error $\lessapprox_\delta \delta^{-\eta}$. Observe that
\[
\delta^{2+\eta}(\#\tubes) \lessapprox_\delta \sum_{T\in\tubes}|Y(T)| \lesssim \mu\Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq \delta^{1-\eta}\mu,
\]
and thus
\begin{equation}\label{numberOfTubesBound}
\#\tubes \lessapprox_\delta \delta^{-1-2\eta}\mu.
\end{equation}
Define
\begin{equation*}
\begin{split}
\tubes'&=\{T\in\tubes\colon |Y(T)|\geq \delta^{2\eta}|T|\},\\
E & = \{x\in\RR^3\colon \#\tubes'_Y(x) \geq \delta^{2\eta}\mu\},\\
\tubes''&=\{T\in\tubes\colon |Y(T)\cap E| \geq \delta^{4\eta}|T|\}.
\end{split}
\end{equation*}
By double-counting we have $\#\tubes''\geq \delta^{5\eta}(\#\tubes)$.

[REMOVED b0739]
Note that for each $T_0\in\tubes''$ and each $x\in Y(T_0)\cap E$, there are $\geq \frac{1}{2} \delta^{2\eta}\mu$ tubes $T\in\tubes'$ with $Y(T)\cap Y(T_0)\neq\emptyset$ and $\angle(\dir(T),\dir(T_0))\geq\delta^{3\eta/\beta}$; this is because there are $\geq \delta^{2\eta}\mu$ tubes $T\in\tubes'$ with $Y(T)\cap Y(T_0)\neq\emptyset$, and by broadness at most $\geq \frac{1}{2} \delta^{3\eta}\mu$ of the tubes passing through a point $x\in\RR^3$ can satisfy $\angle(\dir(T),v)\leq \delta^{3\eta/\beta}$ for any fixed vector $v$. In particular, for each tube $T_0$ of this type, there are at least $\big(\delta^{3\eta}\mu\big)\big(\delta^{3\eta/\beta} \delta^{-1}\big)$ distinct tubes $T\in\tubes'$ with $T\cap T_0\neq\emptyset$ and $\angle(\dir(T),\dir(T_0))\geq\delta^{3\eta/\beta}$. Since each such $T\in\tubes'$ satisfies $Y(T)\geq  \delta^{2\eta}|T|$ and $|T\cap N_{\delta^{10\eta/\beta}}(T_0)|\leq \frac{1}{2}\delta^{2\eta}|T|$, we conclude that for each tube $T_0$ of the type described above, we have
\[
\sum_{\substack{T\in\tubes'\\ Y(T)\cap Y(T_0)\neq\emptyset\\ \angle(\dir(T),\dir(T_0))\geq\delta^{3\eta/\beta} }}|Y(T)\backslash N_{\delta^{10\eta/\beta}}(T_0)| \gtrsim \big(\delta^{3\eta+3\eta/\beta }\mu\delta^{-1}\big)\big( \delta^{2\eta}|T|\big) \gtrsim \delta^{10\eta/\beta}\delta\mu.
\]
On the other hand,
\[
\Big| \bigcup_{\substack{T\in\tubes'\\ Y(T)\cap Y(T_0)\neq\emptyset\\ \angle(\dir(T),\dir(T_0))\geq\delta^{3\eta/\beta} }} Y(T)\backslash N_{\delta^{10\eta/\beta}}(T_0)\Big| \leq \Big|\bigcup_{T\in\tubes}Y(T)\Big| \leq \delta^{1-\eta},
\]
Thus if we define $F_{T_0}$ to be the set of points $x\in\RR^3\backslash N_{\delta^{10\eta/\beta}}(T_0)$ satisfying
\[
\sum_{\substack{T\in\tubes'\\ Y(T)\cap Y(T_0)\neq\emptyset\\ \angle(\dir(T),\dir(T_0))\geq\delta^{3\eta/\beta} }}\chi_{Y(T)}(x) \geq \delta^{11\eta/\beta}\mu,
\]
then $|F_{T_0}|\geq\delta^{11\eta/\beta+1}$ because $\#\tubes_Y(x)\lesssim \mu$. Since $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$, for each point $x\in F_0$, there are $\gtrsim (\delta^{11\eta/\beta}\mu)^2$ pairs $T,T'\in\tubes'$ satisfying
\begin{equation}\label{goodPairTTPrime}
\begin{split}
& Y(T)\cap Y(T_0)\neq\emptyset,\ Y(T')\cap Y(T_0)\neq\emptyset,\ Y(T)\cap Y(T')\neq\emptyset, \\
& \angle(\dir(T_0),\dir(T))\geq \delta^{3\eta/\beta},\  \angle(\dir(T_0),\dir(T'))\geq \delta^{3\eta/\beta},\ \angle(\dir(T),\dir(T'))\geq \delta^{12\eta/\beta^2},\\
& (T\cap T') \backslash N_{\delta^{10\eta/\beta}}(T_0)\neq\emptyset.
\end{split}
\end{equation}

[REMOVED b0740]
For each such pair, we have $|Y(T)\cap Y(T')|\leq |T\cap T'|\lesssim \delta^{3-12\eta/\beta^2}$. We conclude that for $T_0$ fixed, there are $\gtrsim (\delta^{11\eta/\beta}\mu)^2(|F_{T_0}| / \delta^{3-12\eta/\beta^2}) \gtrsim \delta^{23\eta/\beta^2}\mu^2\delta^{-2}$ distinct pairs $(T,T')$ satisfying \eqref{goodPairTTPrime}. Thus  by \eqref{numberOfTubesBound} there are $\gtrsim \delta^{23\eta/\beta^2}\mu^2\delta^{-2}(\#\tubes'')\gtrapprox_\delta \delta^{24\eta/\beta^2}(\#\tubes')^2(\#\tubes)$ triples $(T_0,T_1,T_2)\in \tubes''\times \tubes'\times \tubes'$ that satisfy \eqref{goodPairTTPrime}.

[REMOVED b0741]
By pigeonholing, we can select a pair $(T,T')$ which is a member of $\gtrapprox_\delta \delta^{24\eta/\beta^2}(\#\tubes)$ such triples. Fix this pair $T,T'$, and let $\tubes_0$ denote the set of tubes $T_0$ so that $(T_0,T',T'')$ satisfies \eqref{goodPairTTPrime}. We have the following:
\begin{itemize}
\item $T$ and $T'$ intersect, and make angle $\gtrsim \delta^{12\eta/\beta^2}$.
\item For each $T_0\in\tubes_0,$ we have that $Y(T_0)$ intersects both $T$ and $T'$, and makes angle $\geq \delta^{3\eta/\beta}$ with $T$ and $T'$.
\item $(T\cap T') \backslash N_{\delta^{10\eta/\beta}}(T_0)\neq\emptyset$.
\end{itemize}
The above items imply that each $T_0\in\tubes_0$ is contained in the $\delta^{1-100\eta/\beta^2}$ neighbourhood of a plane --- this is the plane spanned by the tubes $T$ and $T$ (the latter plane is technically not well defined, but is instead defined up to uncertainty $\frac{\delta}{\angle(\dir(T),\dir(T'))}\leq \delta^{1-11\eta/\beta^2}$). In particular, there is a set of $\lesssim \delta^{200\eta/\beta^2}$ planes $\{\Pi_i\}$ so that each $T_0\in\tubes_0$ is contained in the $2\delta$ neighbourhood of some plane from this collection. By pigeonholing, we can select a plane $\Pi$ so that
\[
\sum_{\substack{T\in\tubes_0 \\ T \subset N_{2\delta}(\Pi)}}|Y(T)|  \gtrapprox_\delta \big(\delta^{200\eta/\beta^2}\big) \big(\delta^{2+2\eta}\big)\big(\delta^{24\eta/\beta^2}(\#\tubes)\big) \gtrapprox_\delta \delta^{300\eta/\beta^2}\sum_{T\in\tubes}|Y(T)|.
\]

[REMOVED b0742]
Define $\tubes'=\{T\in\tubes\colon T\subset N_{2\delta}(\Pi)\}$. By pigeonholing, we can select a number $\mu'$ so that if we define the shading $Y'(T)=\{x\in Y(T)\colon \#\tubes'_Y(x)\sim\mu'\}$, then $(\tubes',Y')_\delta$ is an $\approx_\delta 1$ refinement of $(\tubes',Y)_\delta$. This gives Conclusions (a) with $\mu'$ in place of $\mu$ and (b). Finally, Conclusion (c) follows by a standard Cordoba-type $L^2$ argument (making use of the fact that $(\tubes',Y')_\delta$ is broad with error $\delta^{-400\eta/\beta^2}$ and exponent $\beta$).
\end{proof}


### Operation 2: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Sticky

Removed by this operation (3 blocks):

[REMOVED b0632]
\begin{proof}[Proof of Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} using Proposition \ref{factorizationProp}]
Fix $\eps>0$ and let $\eta=\eta(\eps)>0$ be a small quantity to be determined below. Let  $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, and suppose that $\tubes$ satisfies the Katz-Tao Wolff Axioms at every scale with error $\delta^{-\eta}$. After a harmless refinement we may suppose $|Y(T)|\geq\delta^{2\eta}|T|$ for each $T\in\tubes$.

[REMOVED b0633]
Apply Proposition \ref{factorizationProp} with a small value $\eps_1$ in place of $\eps$. We may do this, provided $\eta$ is selected sufficiently small depending on $\eps_1$. Let $\tilde\tubes \subset \bigcup_{i=1}^N A_i(\tubes)$ be the output from Proposition \ref{factorizationProp}. Note that each $\tilde T\in\tilde\tubes$ is of the form $\tilde T = A_i(T)$ for some index $i$ and some $T\in\tubes$, and hence we can define the shading $\tilde Y(\tilde T) = A_i(Y(T))$; we have $|\tilde Y(\tilde T)| = |Y(T)|\geq\delta^{2\eta}|T|$, and hence $(\tilde T, \tilde Y)_\delta$ is $\delta^{2\eta}$ dense.

[REMOVED b0634]
If $\eps_1$ and $\eta$ are chosen sufficiently small depending on $\eps$, then we can apply Theorem \ref{WZThm52} to conclude that
\[
N\Big|\bigcup_{T\in\tubes}Y(T)\Big| =  \sum_{i=1}^N\Big|\bigcup_{T\in\tubes}A_i(Y(T))\Big|\geq \Big| \bigcup_{i=1}^N \bigcup_{T\in\tubes}A_i(Y(T))\Big| \geq \Big|\bigcup_{\tilde T\in\tilde \tubes}\tilde Y(\tilde T)\Big| \geq \kappa_\eps \delta^{\eps}.
\]
Re-arranging and noting that $N\leq K_{\eps}(\#\tubes)^{-1}|T|^{-1}$, we obtain \eqref{katzTaoEveryScaleStickyKakeyaIneq}, with $\kappa=\kappa_{\eps} K_{\eps}^{-1}$.
\end{proof}


### Operation 3: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Sticky

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 4: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Sticky

Removed: the statement below and its 17 proof blocks (144 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 5: add `new:locally-thinned-factorization` (Proposition N3.1)

Submitter's reason (a hint, never evidence): Sticky

New proposition, label `factorizationProp`, printed as Proposition N3.1.

[NEW ae80a43254b281fbb]
\label{factorizationProp}
For every $\eps>0$ there are $\eta,K>0$ such that the following holds. Suppose that a nonempty collection $\tubes$ of $\delta$ tubes satisfies the Katz--Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$, and let $\tubes_*\subset\tubes$ have size at least $\frac12\delta^\eta\#\tubes$. There are at most $K\delta^{-\eps}/((\#\tubes)|T|)$ translations and a nonempty collection of $\delta/10$ tubes in the unit ball satisfying the Frostman Convex Wolff axioms at every scale with error $K\delta^{-\eps}$. Each output tube contains the image under the homothety of ratio $1/10$ about the origin of one of the translated tubes from $\tubes_*$.

[NEW ae972e9372a04703e]
Choose $J$ with $2/J<\eps/2$. Write $\eta_0$ for the input exponent and put $\eta=6\eta_0$, with $\eta_0$ sufficiently small depending on $\eps,J$. The fine collection has $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\leq\delta^{-\eta}$ for small $\delta$. Indeed the cover given at $\delta$ has radius at most $\delta^{1-\eta_0}$. Each parent contains $O((\rho/\delta)^4)$ essentially distinct fine tubes by packing two angle and two transverse position coordinates at mesh $c\delta$, with a bounded number of longitudinal intervals. Its local Katz--Tao constant is at most this population. Lemma \ref{KTWSubMultiplicativeTubes} gives the stated bound.

[NEW a287c0608ace583f1]
Use the given covers at scales $\delta^{j/J}$, $1\leq j<J$, and write $\rho_j$ for their actual radii. Put $\rho_0=1$, $\rho_J=\delta$, with a unit tube containing the unit ball as sole root and the input tubes as leaves. The ratios $\rho_j/\rho_{j-1}$ tend to zero for $\eta<1/(2J)$, and their reciprocals are at most $\delta^{-2/J}$.

[NEW a70b2a91d2215d74b]
Keep all of $\tubes_*$ as leaves, and keep at each earlier level the tubes containing at least one of these leaves. Link each node to any parent containing one fine leaf that the node contains. Discard nodes with no leaf descendant in the resulting tree. A child of radius $\rho_j$ sharing a fine tube with its parent lies in an $O(\rho_j)$ neighborhood of that fine tube, since both unit axes have endpoints within $O(\rho_j)$ and the child radius is $\rho_j$. Thus the child fits in the parent enlarged in radius by $O(\rho_j)$. From the bottom up select a dyadic level of branching at each depth by the number of retained leaves. The surviving branching at level $j$ is comparable to $k_j$, with $\prod_j k_j\gtrapprox_\delta\#\tubes_*\gtrsim\delta^\eta\#\tubes$. Testing the enlarged parent by the original convex bound gives $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$.

[NEW a8288d52f6d534492]
Apply Lemma \ref{findingGoodRotationManyFamilies} simultaneously to the child families of each level. Use translation radius parameter $R_j=\rho_{j-1}$. Take $M_j$ to be the largest branching at that level. The lemma gives a common set of $A_j=\lceil R_j^2/(M_j\rho_j^2)\rceil$ translations of length at most $R_j/4$. Within each original parent the translated multiset has $\sim A_jk_j$ children and Katz--Tao constant at most $\delta^{-2\eta}$ times a subpower factor, since there are polynomially many parents and the loss in the lemma is $\eta$. For each translated tube define its image to have the same unit direction and length, midpoint divided by $10$, and radius $\delta/10$ at the leaves or $C_0\rho_j$ otherwise, for a sufficiently large fixed $C_0$. Thin each multiset greedily so these images have pairwise intersections of diameter less than $1/2$. A larger intersection requires the original axes and transverse offsets to be $O(\rho_j)$ apart because the midpoint change is a fixed homothety and the directions are preserved. Thus all neighbors of a child lie in one test box of volume $O(\rho_j^2)$ and each choice deletes at most $\lessapprox_\delta \delta^{-2\eta}$ children. The remaining branching lies between $\gtrapprox_\delta \delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$.

[NEW af71804da65380697]
For each retained translated child use the preselected descendants of its original tube with the accumulated shifts. Take the images just defined at every level. The original nesting gives transverse offsets and angles $O(\rho_{j-1})$ and longitudinal endpoint displacement $O(\rho_{j-1})$ between a parent and child after the added shift. Dividing midpoints by $10$ and keeping both unit lengths preserve these bounds. The child image therefore fits in the parent image for large $C_0$, using $\rho_j/\rho_{j-1}=o(1)$. All shifts have total length less than one. Thus the images lie in the unit ball for small $\delta$, and the root may be taken to be a single unit tube covering that ball. Within siblings the images meet pairwise in diameter less than $1/2$, a property preserved by the common accumulated translation divided by $10$. Across branches it follows by containment in the separated ancestors. This makes each level a partitioning cover and the leaves essentially distinct.

[NEW a781cd6f0d83fab6a]
If a convex test body contains an image, its tenfold dilate about the origin contains the original translated tube, because the image contains the contracted original tube. The local Katz--Tao bounds therefore transfer with absolute factors. From level one down, Lemma \ref{KTWSubMultiplicativeTubes} bounds the global constant of the leaves by $\lessapprox_\delta\delta^{-2J\eta}$. Every parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ leaf descendants, and their counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global Katz--Tao bound by the minimum volume-normalized population gives the local Frostman convex bounds with error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. Consecutive image radii differ by at most a constant times $\delta^{-2/J}$.

[NEW aee789bb456e692a4]
All output tubes contain the fixed contraction of their shifted originals in $\tubes_*$. The total number of translations is at most $\prod_j A_j$. The bound on $k_j$ gives $A_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2/k_j$, so their product is $\lessapprox_\delta\delta^{-(J+1)\eta}/((\#\tubes)|T|)$. The previous descendant and mesh bounds prove the stated every-scale property when $\eta_0$ is sufficiently small. For $\delta$ bounded below, use the identity and the contracted and extended image of a single tube of $\tubes_*$, enlarging $K$ by a constant depending on the lower bound.


### Operation 6: add `new:local-translation-averaging` (Lemma N3.2)

Submitter's reason (a hint, never evidence): Sticky

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N3.2.

[NEW af4ab3761e4203c7b]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

[NEW aa9a20b241031c9b6]
Put $N=\lceil\rho^2/(M\delta^2)\rceil$. If $N=1$ use the identity. Otherwise draw $N$ independent uniform translations in $B(0,\rho/4)$, so $NM\le 2\rho^2/\delta^2$. For a box $Q$ of sides $a\le b\le c$ counting a tube, $c\gtrsim1$. With $H=\CKT(\tubes_j)|Q|/|T|$, each translated count $Z_i$ is at most $H$. The midpoint must project into the $a\times b$ face, with projected translation density $O(\rho^{-2})$, giving $\sum_i\mathbb EZ_i\lesssim NMab/\rho^2\lesssim H$. Since $\sum_i\mathbb EZ_i^2\lesssim H^2$, Bernstein gives $\mathbb P(\sum_i Z_i>LH)\lesssim e^{-cL}$.

[NEW a295d2696bf778327]
Intersect convex tests with the fixed ball containing all translates and enclose the intersections in John boxes. Tests counting tubes have all sides $\gtrsim\delta$. Round the frame on a $\delta$-net of $SO(3)$ and the center and enlarged side lengths on $\delta$-grids. This keeps containment and comparable volume; there are $\delta^{-O(1)}$ boxes. A union bound over them and the $K$ families with $L=C(1+\log(1/\delta)+\log(2+K))$ gives \eqref{favorableCKTBd}, since $L\lesssim_\eps\delta^{-\eps}\log(2+K)$.


### Operation 7: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): Guth

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 8: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Guth

Removed by this operation (3 blocks):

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


### Operation 9: remove `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): Guth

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


### Operation 10: add `new:direct-grain-radius` (Lemma N3.3)

Submitter's reason (a hint, never evidence): Guth

New lemma, label `grainsDecompBroad`, printed as Lemma N3.3.

[NEW afae31b439b4e8a62]
\label{grainsDecompBroad}
For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in a ball of radius $r$ and
 \begin{equation}\label{upperLowerBdVolumeEi}
 |E_i|\leq K\delta(\operatorname{diam}E_i)^2 .
 \end{equation}
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.

[NEW ada249569d954cf8d]
Put $U=\bigcup_T Y(T)$, $n=\#\tubes$ and $M=\sum_T|Y(T)|$, so $M\sim\mu|U|$. Choose an auxiliary exponent $0<p<1/10$ with $(6+2/\beta)p<\eps$ and $2p<\beta$, and set $\eta=p$. Then $M\gtrsim\delta^{2+p}n$.

[NEW ae31fba38d05b481f]
Apply Proposition \ref{grainsDecompProp} at loss $p$ to an open enlargement within the ball of excess $<(4K_p)^{-1}\delta^p|U|$, dropping the null boundary. With $H=\#\mathcal G$ and $r=\max(2\delta,H^{-1/3})$, the lower bounds on $|E_G|$ and the excess volume give $|E_G\cap U|\gtrsim\delta^p|U|/H$ for at least half the pieces. The grain thickness gives $\delta\lesssim H^{-1/3}$. Thus $r\sim H^{-1/3}$ and $\delta<r\leq1$ for small $\delta$.

[NEW a029457dd64e03763]
For each original piece put $v_G=|U\cap E_G|$ and let $n_G$ count its incident tubes. At angle $\delta^{2p/\beta}$ the input cap bound is $O(\delta^p\mu)$, so each point of $U\cap E_G$ contributes $\gtrsim\mu^2$ separated pairs, each with overlap $O(\delta^{3-2p/\beta})$. Hence $n_G\gtrsim\mu\delta^{-3/2+p/\beta}\sqrt{v_G}$. Thus $\sum_G\sqrt{v_G}\gtrsim\delta^{p/2}\sqrt{H|U|}$, whereas $\sum_G n_G\lesssim\delta^{-p}n H^{1/3}$. Using $|U|\gtrsim\delta^{2+p}n/\mu$ yields $H^{1/3}\lesssim\delta^{1-(4+2/\beta)p}n/\mu$, proving the radius bound.

[NEW af66629ae26f26284]
Split the pieces by cubes of side $r/100$; each piece meets $O(1)$ cubes. For each tube and cube let $m$ be its total shaded mass in the pieces and $k$ its number of incident parts. Thus $\sum m\gtrsim\delta^p M$, $\sum k\lesssim\delta^{-p}n/r$, and $m\lesssim\delta^2r$. Keep the largest part per tube and cube. Cauchy--Schwarz gives retained mass at least $(\sum m)^2/(\sum km)\gtrsim\delta^{4p}M$. Retain one cube color by mass, with same-color cubes at distance at least $(2A+1)r+4\delta$ using boundedly many colors. The axial projection of the points in any cube fits in a length-$r$ interval inside the unit segment, with its end caps if needed. These sub-tubes are $Ar$-separated and each has one part label.

[NEW a25c193b2e491255f]
Alternately remove points of multiplicity below $c_1\delta^{4p}\mu$ and tube-part incidences below $\delta^{6p}\delta^2r$ by mass until stable. The latter removals are finite, among $O(n/r)$ incidences, and cost $O(\delta^{6p}\delta^2n)$. The removed points are disjoint, so their total cost is at most $c_1\delta^{4p}\mu|U|$. Thus small $c_1$ preserves $\gtrsim\delta^{4p}M$. The surviving point threshold transfers the input broadness, and the incidence threshold gives (d).

[NEW a1f9a5aa38737c799]
For the upper bound in (b), each part has diameter $D\leq 2r$ and lies within $100\delta$ of the zero set of a polynomial of degree at most $K_p$. The relevant zero-set points lie in a ball of radius $D+101\delta$ centered at any point of the part. Theorem \ref{WonkewThm} gives volume $O(\delta D^2)$ if $D\geq\delta$, and the isodiametric bound suffices if $D<\delta$.


### Operation 11: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Guth

Removed by this operation (1 blocks):

[REMOVED b0755]
We have the following:
\begin{itemize}
\item[(i)] $\bigcup_{\tubes}Y_2(T) = \bigsqcup_{G\in\mathcal{G}}Y(G)$.
\item[(ii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of in the sense of Remark \ref{remarkLongEndsExitSquareGrain}.
\item[(iii)] If $Y_2(T)\cap Y(G)\neq\emptyset$, then $Y_2(T)\cap G \subset Y(G)$.
\end{itemize}
Item (iii) follows from the fact that if  $Y_2(T)\cap Y(G_i)\neq\emptyset$  for some $G_i\in\mathcal{G}$ (recall that $G_i$ is a prism associated to a set $E_i$), then there is a length-$r$ sub-tube $T^{(j)}\subset T$ so that $Y_2(T)\cap T^{(j)}\subset E_i\subset Y(G_i)$. Since the sub-tubes $\{T^{(j)}\}$ associated to $T$ are $100r$ separated, and $\operatorname{diam}(G)\leq 10r$, we conclude that $T^{(j)}$ is the only sub-tube from the above collection that intersects $G$.


### Operation 12: patch `GuthGrainsProp` (Proposition 7.15)

Submitter's reason (a hint, never evidence): Guth

Removed by this operation (1 blocks):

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


### Operation 13: add `new:cordoba-slab-overlap` (Lemma N3.4)

Submitter's reason (a hint, never evidence): Cordoba

New lemma, label `cordobaLem`, printed as Lemma N3.4.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ab91d8988b8ebd81a]
Fix $S\subset N_{C\delta}(H)$. The slabs $V$ meeting $S$ lie in a ball $B$ of bounded radius. Those with $|V\cap S|/|V|\geq t>0$ are in $B\cap N_{C_nC\delta/t}(H)$ by Lemma \ref{ellipsoidLem}. The convex test gives total volume $O(m\min(1,\delta/t))$. Integrate in $t\in(0,1]$ to obtain $\sum_V|V\cap S|\lesssim m|S|(1+|\log\delta|)$. Summing this controls the squared $L^2$ norm of $\sum_S1_{Y(S)}$. Cauchy--Schwarz on its support gives \eqref{cordobaEstimate}, since its integral is at least $\lambda\sum_S|S|$.


### Operation 14: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Cordoba

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 15: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): Closure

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


### Operation 16: patch `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): Anchor

Removed by this operation (2 blocks):

[REMOVED b0249]
\begin{proof}
After pigeonholing, we can select a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ and a set $\mathcal{S}$ of essentially distinct $\delta\times b\times 1$ slabs with the following properties:
\begin{itemize}
	\item For each $T\in\tubes_1$ with corresponding slab $S(T)$, there is a slab $S\in\mathcal{S}$ comparable to $S(T)$. We denote this by $T\sim S$
	\item There is an integer $N$ so that each slab in $\mathcal{S}$, there are between $N$ and $2N$ tubes $T\in\tubes_1$ with $T\sim S$.
\end{itemize}
Abusing notation, we will replace each slab in $\mathcal{S}$ with its 10-fold dilate. Then
\begin{itemize}
\item[(i)] $\mathcal{S}$ covers $\tubes_1$,
\item[(ii)] $\#\tubes[S]\geq N$ for each $S\in\mathcal{S}$.
\item[(iii)] $\#\mathcal{S}\sim N^{-1}(\#\tubes_1)$.
\item[(iv)]The shading $Y(S)=S\cap\bigcup_{T\in\tubes}Y(T)$ is $\gtrsim \delta^{\eta}$ dense.
\end{itemize}
From Items (ii) and (iii) we conclude that
\[
\FS(\mathcal{S})\lesssim \FS(\tubes_1)\lessapprox_\delta\delta^{-\eta} \ell,
\]
and
\begin{equation}\label{boundCKTS}
\CKT(\mathcal{S}) \lesssim \CKT(\tubes_1)\frac{\#\mathcal{S}}{\#\tubes_1}\frac{|S|}{|T|}\lessapprox_\delta\delta^{-\eta}m\frac{\#\mathcal{S}}{\#\tubes}\frac{|S|}{|T|}.
\end{equation}
We would like to use Proposition \ref{EiffF} and apply the estimate $\cF(\sigma,\omega)$ to obtain a lower bound for the volume of $\bigcup Y(S)$. Before doing so, we should estimate the quantity $D$ from \eqref{defnOfD}. By  Remark~\ref{discussionOfDRemark}, Situation 2, and \eqref{boundCKTS}, we have

[REMOVED b0250]
\[
D\lesssim \Big( \sup_{S\in \mathcal{S}} \CKT(\mathcal{S}[N_b(S)])\Big)^{1/2}
\lessapprox_{\delta} \Big( \delta^{-\eta} m \frac{\#\mathcal{S}}{\#\tubes} \frac{|S|}{|T|} \Big)^{1/2}.
\]
If $\eta,\kappa>0$ are chosen sufficiently small depending on $\omega,\sigma,$ and $\eps$, then we can apply the estimate $\cF(\sigma,\omega)$ to conclude that
\begin{equation*}
\begin{split}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| &\geq \Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big|\\
& \geq \kappa \delta^{\eps/2} b^{\omega}\CKT(\mathcal{S})^{-1}(\#\mathcal{S})|S|\Big(\CKT(\mathcal{S})^{-3/2}\FS(\mathcal{S})(\#\mathcal{S})|S|^{1/2}\Big)^{-\sigma} D^{-\sigma}\\
& \gtrapprox_\delta \kappa \delta^{\eps/2+2\eta} b^{\omega} m^{-1}(\#\tubes)|T|\Big(m^{-1}\ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma}\Big(m^{1/2} \frac{|S|}{|T|}\frac{(\#\mathcal{S})^{1/2}}{(\#\tubes)^{1/2}} D^{-1}\Big)^{\sigma}\\
& \gtrapprox_\delta \kappa \delta^{\eps/2+2\eta} b^{\omega} m^{-1}(\#\tubes)|T|\Big(m^{-1}\ell(\#\tubes)|T|^{1/2}\Big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2}.\qedhere
\end{split}
\end{equation*}
\end{proof}


### Operation 17: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): Convex Product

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


### Operation 18: add `new:complete-scale-closure` (Theorem N3.5)

Submitter's reason (a hint, never evidence): Closure Main

New theorem, label `cDAndcEAreTrue`, printed as Theorem N3.5.

[NEW a3ce9e3226014d185]
\label{cDAndcEAreTrue}
For every $0\leq\sigma\leq 2/3$, the assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold.

[NEW a6fb37a939482f20b]
For fixed $0<\sigma\leq2/3$ put $n=\#\tubes$, $m=\CKT(\tubes)$. Tubes meeting $T$ at angle at most $s\ge\delta$ lie in a cylinder of volume $O(s^2)$, so there are $O(ms^2/\delta^2)$. Summing the pair overlap $O(\delta^3/s)$ on dyadic angle bins (including the innermost) gives $\sum_{T'}|T\cap T'|\lesssim m\delta$. Cauchy--Schwarz gives union $\gtrsim\delta^{3+2\eta}n/m$. Since $m\le\delta^{-\eta}$ and the one-tube slab test gives $n\delta\gtrsim\delta^\eta$, this proves $\cD(\sigma,1)$.

[NEW ad96e7aec034037a4]
The infimum $w$ of admissible exponents in $[0,1]$ is attained by spending half each requested loss on exponent approximation. If $w>0$, Proposition \ref{equivDE} gives $\cE(\sigma,w)$ and Proposition \ref{improvingProp} strictly improves $w$, a contradiction. Hence $\cD(\sigma,0)$ and, by Proposition \ref{equivDE}, $\cE(\sigma,0)$ hold.

[NEW aa9c653942e50d232]
Obtain $\cD(0,0)$ from $\cD(s,0)$ at loss $\eps/2$ with $0<s\le\min(2/3,\eps/6)$, using $(\#\tubes)|T|^{1/2}\lesssim\delta^{-3}$ by packing. Proposition \ref{equivDE} gives $\cE(0,0)$.


### Operation 19: remove `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Closure Main

Removed: the statement below and its 2 proof blocks (12 lines).

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}


### `EiContainedInPlane` (Lemma A.6) after this entry, in full

[b0737]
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

[NEW a671720a65134918b]
Fix a small $\gamma>0$ and put $\xi=\delta^\gamma$, with $\eta\ll_\beta\gamma$. By incidence mass retain one dyadic multiplicity level $\mu$. Write $U$ for its union, $M$ for its mass and $n=\#\tubes$. Then $M\gtrapprox_\delta\delta^{2+\eta}n$ and $n\lessapprox_\delta\mu\delta^{-1-2\eta}$. Delete tubes with shading below $\delta^{2+2\eta}$. Their loss is $o(M)$, so on a set carrying $\gtrsim M$ of the original incidence mass at least half the tubes through each point survive. Broadness in two antipodal $\xi$-caps excludes $o(\mu)$ near-parallel tubes.

[NEW af7b850bb5954b5a1]
The surviving ordered stem--hair pairs meeting in shade at angle at least $\xi$ have total overlap $\gtrsim\mu M$ and individual overlap $O(\delta^3/\xi)$. Retain each hair shade outside distance $\xi^2$ from its stem. By the angle bound this loses $O(\delta^2(\xi^2+\delta)/\xi)$ shade, less than half its volume. If $h_L$ counts the resulting hairs of stem $L$, then $A=\sum_L\int h_L\gtrapprox_\delta\mu n\xi\delta^{1+3\eta}$. Cauchy--Schwarz gives $\sum_L\int h_L^2\ge A^2/(n|U|)$. Put $\theta=\xi^{2/\beta}$. Hair pairs at acute angle below $\theta$ cost $O(\delta^{-\eta}\theta^\beta\mu A)=o(A^2/(n|U|))$. Other pairs overlap in volume $O(\delta^3/\theta)$, so there are $\gtrapprox_\delta\xi^{O_\beta(1)}n^3$ stem and hair-pair triples, using the bound on $n$.

[NEW af54031f46bec1e04]
Fix a hair pair occurring in that fraction of stems. The plane through one hair axis parallel to the other is within $O(\delta)$ of both. At a common clipped shade point the vectors to the stem contacts have lengths $\gtrsim\xi^2$ and angle $\gtrsim\theta$, since $\delta\ll \xi^2\theta$. The contacts are thus separated by $\gtrsim \xi^2\theta$ and within $O(\delta)$ of the plane. A plane containing the stem axis has normal and offset within $O(\delta/(\xi^2\theta))$ of the reference plane. A mesh of step $c\delta$ in these three coordinates gives $O((\xi^2\theta)^{-3})$ choices placing each such stem within $2\delta$ of its chosen plane.

[NEW a6a92be30a3127b94]
Select a plane and then one shade multiplicity by mass. The retained good stems give mass $m\gtrapprox_\delta\xi^{C_\beta} M$ for some $C_\beta$, proving (a) and (b) for small $\gamma$. Choose $\psi=\xi^{(C_\beta+2)/\beta}$. Near pairs at angle below $\psi$ contribute $O(\delta^{-\eta}\psi^\beta\mu m)=o(m^2/|U|)$ by original broadness and $M\sim\mu|U|$. The other pairs cost $O(n^2\delta^3/\psi)$ in total, so Cauchy--Schwarz gives union $\gtrapprox_\delta\delta^{1+O_\beta(\gamma)}$, proving (c). At bounded-below scales one average shading suffices by packing.


### `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2) after this entry, in full

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

[NEW a73cf4e9d40a870d3]
Choose $e<\eps/4$ below half the tolerance of Theorem \ref{WZThm52} at loss $\eps/2$. Apply Proposition \ref{factorizationProp} at loss $e$ to the tubes of shading density $\ge\delta^\eta/2$, numbering at least $\delta^\eta\#\tubes/2$. The contracted shades have density $\gtrsim\delta^\eta$. The theorem gives union $\gtrsim\delta^{\eps/2}$ for small $\eta,\delta$. Undo the contraction and divide by the translation count. At bounded-below $\delta$, use one shading and packing.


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

[NEW ad62701837f9ca15b]
Use Lemma \ref{grainsDecompBroad} at loss $\eps_1$ and large $A$ to obtain $(\tubes_1,Y_1)_\delta,r,K,E_1,\ldots,E_N$. Set $I_1=\{1,\ldots,N\}$ and $\tubes^{(i)}=\{T\in\tubes_1:|Y_1(T)\cap E_i|>0\}$. The normalized density on each part is $\gtrsim\delta^{\eps_1}$ by the incidence bound, and broadness restricts to each part because the parts partition the shaded union.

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

[NEW ad05033c1cf643de3]
Pigeonhole $\mu_i$ by retained local incidence mass, keeping one dyadic class $I_1'\subset I_1$ with $\mu_i\sim\mu'$. Put $\mathcal G=\{G_i:i\in I_1'\}$ with its index labels, and set $Y_1(G_i)=Y(G_i)=\bigcup_{T\in\tubes^{(i)\prime}}Y^{(i)\prime}(T)$, and shade each $T$ by the union $Y_2(T)$ of its selected local subshadings. The mass bound in Step 2 and dyadic selection give $\gtrapprox_\delta\delta^{\eps_1+\eps_2}$ of the input mass, at multiplicity comparable to $\mu'$ since the parts $E_i$ are disjoint.

[b0754]
Note that for each $G_i\in\mathcal{G}$, we have $Y(G_i)\subset G_i\cap E_i$, and thus the sets $\{Y(G)\colon G\in\mathcal{G}\}$ are disjoint. Furthermore, $|Y_1(G)|\geq\kappa_2\delta^{\eps_2}|G_i|$, and thus $(\mathcal{G},Y)_{\delta\times r\times r}$ is $\kappa_2\delta^{\eps_2}$ dense.

[NEW a32c664903657760e]
Meeting $Y(G_i)$ now certifies an exiting incidence. The other segments miss $G_i$ by $Ar$ separation, so $Y_2(T)\cap G_i\subset Y(G_i)$. Half-volume overlap bounds the normal angle by $O(\delta/r)$ by intersecting the two thickness strips. Conflicting neighbors therefore lie in a fixed dilate, and disjoint dense shadings give degree $O(\delta^{-\eps_2})$. Retain one color and its incidences by mass.

[NEW a7e9dba90e4ffe08d]
Mass retention and the shrinking union give $\delta^{O(\eps_1+\eps_2)}\mu\lessapprox_\delta\mu'\lesssim\mu$. The lower bound transfers the input broadness. The radius estimate from Lemma \ref{grainsDecompBroad} is therefore
\begin{equation}\label{lowerBdOnR}
r\gtrapprox_\delta\delta^{\eps_1}\mu'/(\delta\#\tubes).
\end{equation}

[b0756]
We conclude that $(\mathcal{G}, Y)_{\delta\times r\times r}$ is a robustly $\kappa_2\delta^{\eps_2}$-dense two-scale grains decomposition of $(\tubes_1,Y_2)_\delta$ wrt the single 1-tube $\{T_1\}$. Finally, the desired bound on $r$ is given by \eqref{lowerBdOnR}.
\end{proof}


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a18425f774f28ebb2]
Apply Theorem \ref{cDAndcEAreTrue} with $\sigma=1/2$.


### `inflateTubesToSlabsLem` (Lemma 5.17) after this entry, in full

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

[NEW af2377b3aff66b158]
Write $U=\bigcup_TY(T)$, $n=\#\tubes$ and $u=|T|$. If $b>4$, replace each anchor's middle interval by the width-four interval centered at the origin in that coordinate. This keeps its tube and $U$-intersection. Since $|U\cap S|\lesssim\delta$, density gives $b\lesssim\delta^{-\eta}$. Thus replacing $b$ by $b_0=\min(b,4)$ costs $\delta^{O(\eta)}$. Rename $b_0$ as $b$ and put $w\sim\delta b$. For $\sigma>0$ apply Lemma \ref{occupiedBoxInflation} with $a=\delta$ and loss $\eps/2$, which gives \eqref{betterBoundPlanks} after the clipping loss.

[NEW a9d8b1923f99cf204]
For $\sigma=0$, $m\le n\lesssim\delta^{-4}$ and $\ell\gtrsim1$ give $m^{-3/2}\ell n\sqrt u\gtrsim\delta^3$, so $\cE(0,\omega)$ implies $\cE(s,\omega+3s)$ for $0<s\le2/3$. Apply Lemma \ref{occupiedBoxInflation} at $(s,\omega+3s)$ with loss $\eps/2$. Each positive slab test contains a tube, so $\ell\lesssim\delta^{-2}$, and $nu\lesssim\delta^{-2}$, $w\gtrsim\delta^2$, $m\gtrsim1$, and $b\ge\delta$. The extra factors cost at most $\delta^{8s}$, absorbed by choosing $8s<\eps/2$. Bounded-below $\delta$ follows from one anchor and packing.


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


## Obligations

### O-patch:EiContainedInPlane

Is the proof of `EiContainedInPlane` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:locally-thinned-factorization

Is the proof of the new unit `new:locally-thinned-factorization` (operation above) a complete and correct proof of its statement?

### O-proof:new:local-translation-averaging

Is the proof of the new unit `new:local-translation-averaging` (operation above) a complete and correct proof of its statement?

### O-patch:GuthGrainsProp

Is the proof of `GuthGrainsProp` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:direct-grain-radius

Is the proof of the new unit `new:direct-grain-radius` (operation above) a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:inflateTubesToSlabsLem

Is the proof of `inflateTubesToSlabsLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:complete-scale-closure

Is the proof of the new unit `new:complete-scale-closure` (operation above) a complete and correct proof of its statement?

### O-ref:cDAndcEAreTrue@b0040

The kept passage below (block b0040 of `frame:1.3`) refers to `cDAndcEAreTrue`. That label was defined by text this entry removes and is now defined by the new block a3ce9e3226014d185 of `new:complete-scale-closure`. Does the passage still hold, read with the new text in place of the old?

Old text of `cDAndcEAreTrue`:

[REMOVED b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

New text of `cDAndcEAreTrue`:

[NEW a3ce9e3226014d185]
\label{cDAndcEAreTrue}
For every $0\leq\sigma\leq 2/3$, the assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold.

Kept passage:

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows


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


### O-ref:grainsDecompBroad@b0752

The kept passage below (block b0752 of `GuthGrainsProp`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block afae31b439b4e8a62 of `new:direct-grain-radius`. Does the passage still hold, read with the new text in place of the old?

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

[NEW afae31b439b4e8a62]
\label{grainsDecompBroad}
For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in a ball of radius $r$ and
 \begin{equation}\label{upperLowerBdVolumeEi}
 |E_i|\leq K\delta(\operatorname{diam}E_i)^2 .
 \end{equation}
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.

Kept passage:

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


### O-ref:upperLowerBdVolumeEi@b0752

The kept passage below (block b0752 of `GuthGrainsProp`) refers to `upperLowerBdVolumeEi`. That label was defined by text this entry removes and is now defined by the new block afae31b439b4e8a62 of `new:direct-grain-radius`. Does the passage still hold, read with the new text in place of the old?

Old text of `upperLowerBdVolumeEi`:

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

New text of `upperLowerBdVolumeEi`:

[NEW afae31b439b4e8a62]
\label{grainsDecompBroad}
For $\eps,\beta>0$ and $A\ge100$ there are $K,\eta,\delta_0>0$ as follows for $0<\delta\leq\delta_0$. Let $(\tubes,Y)_\delta$ be nonempty, $\delta^\eta$ dense and broad with error $\delta^{-\eta}$ and exponent $\beta$, with pointwise multiplicity in $[\mu,2\mu)$ on its union. There is a $\delta^\eps$ refinement $(\tubes',Y')_\delta$ and a partition $E_1,\ldots,E_N$ of its shaded union, with a radius $\delta<r\leq1$. The radius satisfies $r\geq K^{-1}\delta^\eps\mu/(\delta\#\tubes)$.
(b) Each $E_i$ lies in a ball of radius $r$ and
 \begin{equation}\label{upperLowerBdVolumeEi}
 |E_i|\leq K\delta(\operatorname{diam}E_i)^2 .
 \end{equation}
 (c) The refinement is broad with error $K\delta^{-\eps}$ and exponent $\beta$.
 (d) Each tube's retained shading lies in length-$r$ sub-tubes of that tube separated by $Ar$, with exactly one part label on the nonempty retained shading of each segment. Each retained tube-part incidence has shading volume at least $K^{-1}\delta^\eps\delta^2r$.

Kept passage:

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


### O-ref:lowerBdOnR@b0756

The kept passage below (block b0756 of `GuthGrainsProp`) refers to `lowerBdOnR`. That label was defined by text this entry removes and is now defined by the new block a7e9dba90e4ffe08d of `GuthGrainsProp`. Does the passage still hold, read with the new text in place of the old?

Old text of `lowerBdOnR`:

[REMOVED b0748]
Apply Lemma \ref{grainsDecompBroad} to $(\tubes,Y)_\delta$ with $\eps_1$ in place of $\eps$ and $\beta$ as above; we can do this, provided we select $\eta>0$ sufficiently small depending on $\eps_1$ and $\beta$. Let $K_1, N$, $(\tubes_1,Y_1)_\delta$, and $E_1,\ldots,E_N$ be the output of that lemma. In particular, $(\tubes_1,Y_1)$ is broad with error $K_1 \delta^{-\eps_1}$. Note that by Item (a), we have
\begin{equation}\label{lowerBdOnR}
r \geq K_1^{-2}\delta^{2\eps_1}(\delta \#\tubes)^{-1}  \mu.
\end{equation}

New text of `lowerBdOnR`:

[NEW a7e9dba90e4ffe08d]
Mass retention and the shrinking union give $\delta^{O(\eps_1+\eps_2)}\mu\lessapprox_\delta\mu'\lesssim\mu$. The lower bound transfers the input broadness. The radius estimate from Lemma \ref{grainsDecompBroad} is therefore
\begin{equation}\label{lowerBdOnR}
r\gtrapprox_\delta\delta^{\eps_1}\mu'/(\delta\#\tubes).
\end{equation}

Kept passage:

[b0756]
We conclude that $(\mathcal{G}, Y)_{\delta\times r\times r}$ is a robustly $\kappa_2\delta^{\eps_2}$-dense two-scale grains decomposition of $(\tubes_1,Y_2)_\delta$ wrt the single 1-tube $\{T_1\}$. Finally, the desired bound on $r$ is given by \eqref{lowerBdOnR}.
\end{proof}


### O-ref:factorizationProp@b0635

The kept passage below (block b0635 of `frame:10`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block ae80a43254b281fbb of `new:locally-thinned-factorization`. Does the passage still hold, read with the new text in place of the old?

Old text of `factorizationProp`:

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}

New text of `factorizationProp`:

[NEW ae80a43254b281fbb]
\label{factorizationProp}
For every $\eps>0$ there are $\eta,K>0$ such that the following holds. Suppose that a nonempty collection $\tubes$ of $\delta$ tubes satisfies the Katz--Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$, and let $\tubes_*\subset\tubes$ have size at least $\frac12\delta^\eta\#\tubes$. There are at most $K\delta^{-\eps}/((\#\tubes)|T|)$ translations and a nonempty collection of $\delta/10$ tubes in the unit ball satisfying the Frostman Convex Wolff axioms at every scale with error $K\delta^{-\eps}$. Each output tube contains the image under the homothety of ratio $1/10$ about the origin of one of the translated tubes from $\tubes_*$.

Kept passage:

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.


### O-ref:factorizationProp@b0637

The kept passage below (block b0637 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block ae80a43254b281fbb of `new:locally-thinned-factorization`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0637]
We begin with a single-scale version of Proposition \ref{factorizationProp}. We first need the following definition.


### O-ref:favorableCKTBd@b0641

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block af4ab3761e4203c7b of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

Old text of `favorableCKTBd`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `favorableCKTBd`:

[NEW af4ab3761e4203c7b]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

Kept passage:

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}


### O-ref:findingGoodRotationManyFamilies@b0659

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block af4ab3761e4203c7b of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

Old text of `findingGoodRotationManyFamilies`:

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

New text of `findingGoodRotationManyFamilies`:

[NEW af4ab3761e4203c7b]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

Kept passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-ref:findingGoodRotationManyFamilies@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block af4ab3761e4203c7b of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `findingGoodRotationManyFamilies`: printed under the first obligation for this label.)

Kept passage:

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}


### O-ref:factorizationProp@b0662

The kept passage below (block b0662 of `frame:10.1`) refers to `factorizationProp`. That label was defined by text this entry removes and is now defined by the new block ae80a43254b281fbb of `new:locally-thinned-factorization`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factorizationProp`: printed under the first obligation for this label.)

Kept passage:

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.


### O-ref:grainsDecompBroad@b0736

The kept passage below (block b0736 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block afae31b439b4e8a62 of `new:direct-grain-radius`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecompBroad`: printed under the first obligation for this label.)

Kept passage:

[b0736]
Lemma \ref{grainsDecompBroad} says nothing about the shape of the sets $\{E_i\}$. The next result will help us show that a substantial portion of each set $E_i$ must be contained in the $\delta$ neighbourhood of a plane.   The idea is that since the volume of $E_{i}$ is small, each point $x\in E_i$ is broad, and $E_i\cap T$ is dense for each tube $T\in \tubes_i$,  we can find many ``triangles'' formed by three tubes from $\tubes_i$ that pairwise intersect at distinct points. Since every triple of lines that pairwise intersect at distinct points must be coplanar, this in turn forces a significant subset of  $E_i$ to be planar.


### O-ref:grainsDecompBroad@b0745

The kept passage below (block b0745 of `frame:A`) refers to `grainsDecompBroad`. That label was defined by text this entry removes and is now defined by the new block afae31b439b4e8a62 of `new:direct-grain-radius`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `grainsDecompBroad`: printed under the first obligation for this label.)

Kept passage:

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.


## Text the new blocks refer to

`KTWSubMultiplicativeTubes` is defined in block b0133 of `KTWSubMultiplicativeTubes` (Lemma 4.12), statement:

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

`WZThm52` is defined in block b0257 of `WZThm52` (Theorem 6.2), statement:

[b0257]
\begin{thm}\label{WZThm52}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Frostman Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{conclusionStickySelfSimThm}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps.
\end{equation}
\end{thm}

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

`ellipsoidLem` is defined in block b0104 of `ellipsoidLem` (Lemma 4.9), statement:

[b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

`equivDE` is defined in block b0030 of `equivDE` (Proposition 1.6), statement:

[b0030]
\begin{prop}\label{equivDE}
Let $0\leq\sigma\leq 2/3,\ \omega\geq 0$. Then $\cE(\sigma,\omega) \Longleftrightarrow \cD(\sigma,\omega).$
\end{prop}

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

`occupiedBoxInflation` is defined in block a74bfe3f256a79cfa of `new:occupied-box-inflation` (Lemma N2.3), statement:

[a74bfe3f256a79cfa]
\label{occupiedBoxInflation}
Suppose $0<\sigma\leq2/3$ and $\cE(\sigma,\omega)$ holds for $\omega>0$. For every $s>0$ and $0<\nu\leq1$ there are $\kappa,\eta>0$ with the following property. Let $\tubes$ be a nonempty family of $\delta$-tubes in the unit ball, $U$ a measurable subset of $B(0,5)$, and $\delta\leq a\leq\delta^\nu$, $a\leq b\leq4$. Suppose each $T$ is enclosed in an $a\times b\times 1$ box up to fixed dimension comparability, of volume comparable to $w=ab$ and with $U$-density at least $\delta^\eta$. Then, with $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $n=\#\tubes$, and $u=|T|$,
\[
|U|\geq\kappa\delta^s b^\omega m^{-1}nu\big(m^{-1}\ell n\sqrt u\big)^{-\sigma}(w/u)^{\sigma/2}.
\]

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
