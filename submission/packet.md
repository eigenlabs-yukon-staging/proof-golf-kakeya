# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Normalize the sticky tree by locally thinned translations
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state c0c18bb779c76bd9dbc80a0b5fd3448e3250870058d3e534fbae0eb559884b8f (depth 4), 4144 lines, 77 pages
- resulting state: 6aed8b18e90b7142fc2d2222c97c5547900107d4b0b6d32f6785d370253ab942 (depth 5), 4062 lines, 76 pages
- cut: 82 lines (an entry must cut at least 54, one page)
- obligations: 9

## Operations

### Operation 1: patch `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2)

Submitter's reason (a hint, never evidence): Use the revised factorization conclusion, in which the constructed tubes and transported shadings already fit in the unit ball.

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


### Operation 2: remove `factorizationProp` (Proposition 10.3)

Submitter's reason (a hint, never evidence): Replace the exact rigid-copy statement by the quantitative translated-copy output used by the sticky theorem.

Removed: the statement below and its 18 proof blocks (102 lines).

[REMOVED b0631]
\begin{prop}\label{factorizationProp}
Let $\eps>0$. Then there exists $K_\eps,\eta>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a non-empty set of $\delta$ tubes inside the unit ball in $\RR^3$ that satisfy the Katz-Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$. Then there exist rigid transformations $A_1,\ldots,A_N,$ $N\leq K_\eps (\#\tubes)^{-1}|T|^{-1}$ so that each set $A_i(\tubes)$ is contained inside $B(0,2)$, and $\bigcup_{i=1}^N A_i(\tubes)$ contains a subset of essentially distinct tubes that satisfies the Frostman Convex Wolff Axioms at every scale with error $K_\eps\delta^{-\eps}$.
\end{prop}


### Operation 3: remove `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Strengthen the translation estimate by dropping unused regularity and taking smaller translations for nesting.

Removed: the statement below and its 5 proof blocks (50 lines).

[REMOVED b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}


### Operation 4: add `new:local-translation-averaging` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Bound translates uniformly for arbitrary child families at a scale, with displacement at most a quarter parent radius.

New lemma, label `findingGoodRotationManyFamilies`, printed as Lemma N5.1.

[NEW a788172e2bae32264]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$. Suppose that each set $\tubes_j$ is contained in a $\rho$ tube.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

[NEW ada830c258970087e]
Let $N=\lceil\rho^2/(M\delta^2)\rceil$ and independently sample $N$ translations uniformly in $B(0,\rho/4)$. They are almost surely distinct. If $N=1$ the identity already suffices. Otherwise $NM\lesssim\rho^2/\delta^2$.

[NEW ae207f69589ffcdd1]
Use test parallelepipeds given by three strip intervals with unit normals forming a matrix whose singular values are comparable to one. If the three interval lengths are $a\leq b\leq c$ and a test can contain a tube, then its volume is comparable to $abc$ and $c\gtrsim1$. Put $H=\CKT(\tubes_j)|Q|/|T|$ for such a test $Q$ and a nonempty family. A single translate contributes between zero and $H$. Its expected count is $O(Mab/\rho^2)$ because for each tube the two narrow strip coordinates of its translated midpoint must be in intervals of lengths $a,b$, and the joint density of these translation coordinates is $O(\rho^{-2})$. The total mean is $O(H)$, and the total variance is $O(H^2)$ since the square of each count is at most $H$ times that count. Bernstein's inequality for independent bounded variables gives probability at most $\exp(-c_1 L)$ that the total exceeds $LH$ for $L$ larger than an absolute constant.

[NEW aae2c95a1ea283143]
All relevant tests are contained in a fixed ball after intersecting arbitrary convex tests with the ball containing the translated tubes. An outer John box encloses the intersection with comparable volume and each side at least $2\delta$. Approximate its three normals independently by a $\delta$-net on the sphere and round the three support intervals outwards to a $\delta$-grid, allowing $O(\delta)$ for the normal errors on the fixed ball. The resulting parallelepiped still encloses the intersected test, its volume increases by at most a fixed factor, and its normals are uniformly well conditioned. There are only $\delta^{-O(1)}$ such tests. Taking $L=C(1+\log(1/\delta)+\log(2+K))$ and using the union bound over the tests and nonempty families gives a choice satisfying every test. Enclosing each convex body by one of these parallelepipeds proves \eqref{favorableCKTBd}, because $1+\log(1/\delta)\lesssim_\eps\delta^{-\eps}$.


### Operation 5: remove `wonkewCor` (Corollary A.3)

Submitter's reason (a hint, never evidence): The earlier spatial-grid proof applies Wongkew's theorem directly to a local ball, so its separate grain-volume corollary is unused.

Removed: the statement below and its 0 proof blocks (7 lines).

[REMOVED b0711]
\begin{cor}\label{wonkewCor}
Let $G\subset\RR^3$ be a semi-algebraic grain of thickness $\rho$ that is defined by a polynomial of degree at most $D$. Then
\[
|G| \lesssim D^3\ \rho\ \operatorname{diam}(G)^2.
\]
\end{cor}


### Operation 6: add `new:locally-thinned-factorization` (Proposition N5.2)

Submitter's reason (a hint, never evidence): Thin the translated siblings independently, yielding quantitative descendant populations directly instead of global pruning and deduplication.

New proposition, label `factorizationProp`, printed as Proposition N5.2.

[NEW ae80a43254b281fbb]
\label{factorizationProp}
For every $\eps>0$ there are $\eta,K>0$ such that the following holds. Suppose that a nonempty collection $\tubes$ of $\delta$ tubes satisfies the Katz--Tao Convex Wolff axioms at every scale with error $\delta^{-\eta}$, and let $\tubes_*\subset\tubes$ have size at least $\frac12\delta^\eta\#\tubes$. There are at most $K\delta^{-\eps}/((\#\tubes)|T|)$ translations and a nonempty collection of $\delta/10$ tubes in the unit ball satisfying the Frostman Convex Wolff axioms at every scale with error $K\delta^{-\eps}$. Each output tube contains the image under the homothety of ratio $1/10$ about the origin of one of the translated tubes from $\tubes_*$.

[NEW ae972e9372a04703e]
Choose $J$ with $2/J<\eps/2$. Write $\eta_0$ for the input exponent and put $\eta=6\eta_0$, with $\eta_0$ sufficiently small depending on $\eps,J$. The fine collection has $\CKT(\tubes)\lesssim\delta^{-5\eta_0}\leq\delta^{-\eta}$ for small $\delta$. Indeed the cover given at $\delta$ has radius at most $\delta^{1-\eta_0}$. Each parent contains $O((\rho/\delta)^4)$ essentially distinct fine tubes by packing two angle and two transverse position coordinates at mesh $c\delta$, with a bounded number of longitudinal intervals. Its local Katz--Tao constant is at most this population. Lemma \ref{KTWSubMultiplicativeTubes} gives the stated bound.

[NEW a287c0608ace583f1]
Use the given covers at scales $\delta^{j/J}$, $1\leq j<J$, and write $\rho_j$ for their actual radii. Put $\rho_0=1$, $\rho_J=\delta$, with a unit tube containing the unit ball as sole root and the input tubes as leaves. The ratios $\rho_j/\rho_{j-1}$ tend to zero for $\eta<1/(2J)$, and their reciprocals are at most $\delta^{-2/J}$.

[NEW a1bf2dfe2c1deb6f7]
Keep only leaves in $\tubes_*$. At each intermediate depth color the old tubes so that within a color their $10\rho_j$ neighborhoods intersect pairwise in diameter less than $1/2$. A longer intersection forces the axes' transverse offsets and angles to be $O(\rho_j)$ apart. All neighbors therefore lie in one convex box of volume $O(\rho_j^2)$, giving degree $O(\delta^{-\eta})$ by the old cover's Katz--Tao bound. Choose one color at each depth to preserve a fraction $\gtrsim\delta^\eta$ of the remaining leaves. A child and parent sharing a retained leaf have the child inside the parent's $O(\rho_j)$ neighborhood, since the child's unit axis is within $O(\rho_j)$ of the common fine axis, including endpoints. The conflict coloring makes this parent unique. This gives a rooted tree of original tubes. Starting from the bottom, retain at each depth a dyadic class of child counts preserving at least a reciprocal logarithmic fraction of the remaining leaves. Each surviving parent at level $j-1$ has branching comparable to $k_j$, with $\prod_j k_j\gtrapprox_\delta\delta^{J\eta}\#\tubes$. The original Katz--Tao bounds applied to the enlarged parents give $k_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$.

[NEW a63d34d0f69e9bfa4]
Apply Lemma \ref{findingGoodRotationManyFamilies} simultaneously to the child families of each level. Each fits in a tube of radius $R_j\sim\rho_{j-1}$, with $R_1=1$ and $R_j\leq 2\rho_{j-1}$ otherwise. Take $M_j$ to be the largest branching at that level. The lemma gives a common set of $A_j=\lceil R_j^2/(M_j\rho_j^2)\rceil$ translations of length at most $R_j/4$. Within each original parent the translated multiset has $\sim A_jk_j$ children and Katz--Tao constant at most $\delta^{-2\eta}$ times a subpower factor, since there are polynomially many parents and the loss in the lemma is $\eta$. For each translated tube define its image to have the same unit direction and length, midpoint divided by $10$, and radius $\delta/10$ at the leaves or $C_0\rho_j$ otherwise, for a sufficiently large fixed $C_0$. Thin each multiset greedily so these images have pairwise intersections of diameter less than $1/2$. A larger intersection requires the original axes and transverse offsets to be $O(\rho_j)$ apart because the midpoint change is a fixed homothety and the directions are preserved. Thus all neighbors of a child lie in one test box of volume $O(\rho_j^2)$ and each choice deletes at most $\lessapprox_\delta \delta^{-2\eta}$ children. The remaining branching lies between $\gtrapprox_\delta \delta^{2\eta}(\rho_{j-1}/\rho_j)^2$ and $\lessapprox_\delta\delta^{-\eta}(\rho_{j-1}/\rho_j)^2$.

[NEW af71804da65380697]
For each retained translated child use the preselected descendants of its original tube with the accumulated shifts. Take the images just defined at every level. The original nesting gives transverse offsets and angles $O(\rho_{j-1})$ and longitudinal endpoint displacement $O(\rho_{j-1})$ between a parent and child after the added shift. Dividing midpoints by $10$ and keeping both unit lengths preserve these bounds. The child image therefore fits in the parent image for large $C_0$, using $\rho_j/\rho_{j-1}=o(1)$. All shifts have total length less than one. Thus the images lie in the unit ball for small $\delta$, and the root may be taken to be a single unit tube covering that ball. Within siblings the images meet pairwise in diameter less than $1/2$, a property preserved by the common accumulated translation divided by $10$. Across branches it follows by containment in the separated ancestors. This makes each level a partitioning cover and the leaves essentially distinct.

[NEW a781cd6f0d83fab6a]
If a convex test body contains an image, its tenfold dilate about the origin contains the original translated tube, because the image contains the contracted original tube. The local Katz--Tao bounds therefore transfer with absolute factors. From level one down, Lemma \ref{KTWSubMultiplicativeTubes} bounds the global constant of the leaves by $\lessapprox_\delta\delta^{-2J\eta}$. Every parent has at least $\gtrapprox_\delta\delta^{2J\eta}(\rho_j/\delta)^2$ leaf descendants, and their counts differ by at most $\lessapprox_\delta\delta^{-3J\eta}$. Dividing the global Katz--Tao bound by the minimum volume-normalized population gives the local Frostman convex bounds with error $\lessapprox_\delta\delta^{-4J\eta}$, including at the root. Consecutive image radii differ by at most a constant times $\delta^{-2/J}$.

[NEW a9a37e86a60baa7e1]
All output tubes contain the fixed contraction of their shifted originals in $\tubes_*$. The total number of translations is at most $\prod_j A_j$. The bound on $k_j$ gives $A_j\lesssim\delta^{-\eta}(\rho_{j-1}/\rho_j)^2/k_j$, so their product is $\lessapprox_\delta\delta^{-2J\eta}/((\#\tubes)|T|)$. The previous descendant and mesh bounds prove the stated every-scale property when $\eta_0$ is sufficiently small. For $\delta$ bounded below, use the identity and the contracted and extended image of a single tube of $\tubes_*$, enlarging $K$ by a constant depending on the lower bound.


### `katzTaoEveryScaleStickyKakeyaThm` (Theorem 10.2) after this entry, in full

[b0629]
\begin{thm}\label{katzTaoEveryScaleStickyKakeyaThm}
For all $\eps>0$, there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $\tubes$ be a set of $\delta$-tubes that satisfy the Katz-Tao Convex Wolff Axioms at every scale with error $\delta^{-\eta}$, and let $Y(T)$ be a $\delta^{\eta}$ dense shading. Then
\begin{equation}\label{katzTaoEveryScaleStickyKakeyaIneq}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa\delta^\eps(\#\tubes)|T|.
\end{equation}
\end{thm}

[NEW a42c429537df95e35]
Choose $\eps_0>0$ smaller than $\eps/4$ and half the error exponent in Theorem \ref{WZThm52} with loss $\eps/2$. Apply Proposition \ref{factorizationProp} with loss $\eps_0$ to the subfamily whose shadings have density at least $\delta^\eta/2$, which has size at least $\delta^\eta\#\tubes/2$. Transport its shadings to the output tubes by the indicated translations and homothety. Their density is $\gtrsim\delta^\eta$. For sufficiently small $\eta$ and $\delta$, Theorem \ref{WZThm52} gives union volume $\gtrsim\delta^{\eps/2}$. Undo the homothety and divide by the number of translations. This gives \eqref{katzTaoEveryScaleStickyKakeyaIneq} since $\eps_0<\eps/4$. Bounded $\delta^{-1}$ follows by using a shading of at least average density and decreasing the constant.


## Obligations

### O-patch:katzTaoEveryScaleStickyKakeyaThm

Is the proof of `katzTaoEveryScaleStickyKakeyaThm` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:local-translation-averaging

Is the proof of the new unit `new:local-translation-averaging` (operation above) a complete and correct proof of its statement?

### O-proof:new:locally-thinned-factorization

Is the proof of the new unit `new:locally-thinned-factorization` (operation above) a complete and correct proof of its statement?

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

The kept passage below (block b0641 of `frame:10.1`) refers to `favorableCKTBd`. That label was defined by text this entry removes and is now defined by the new block a788172e2bae32264 of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a788172e2bae32264]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$. Suppose that each set $\tubes_j$ is contained in a $\rho$ tube.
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

The kept passage below (block b0659 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a788172e2bae32264 of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a788172e2bae32264]
\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,4)\subset\RR^3$, each of cardinality at most $M$. Suppose that each set $\tubes_j$ is contained in a $\rho$ tube.
Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_{\rho/4}$ consisting of translations, with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}

Kept passage:

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.


### O-ref:findingGoodRotationManyFamilies@b0661

The kept passage below (block b0661 of `frame:10.1`) refers to `findingGoodRotationManyFamilies`. That label was defined by text this entry removes and is now defined by the new block a788172e2bae32264 of `new:local-translation-averaging`. Does the passage still hold, read with the new text in place of the old?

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
