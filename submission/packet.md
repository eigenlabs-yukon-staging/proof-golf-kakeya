# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Translation averaging for simultaneous tube families
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: the paper as published (state 994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c), 4715 lines, 88 pages
- resulting state: 5db7398d66b728fa500218a8f8e6245b7c6a9dba679846f8b29c14edb2572f7c (depth 1), 4621 lines, 86 pages
- cut: 94 lines (an entry must cut at least 54, one page)
- obligations: 1

## Operations

### Operation 1: patch `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Use uniform translations to bound the expected occupancy of each box by summing over individual tubes, and use bounded occupancy per sample for the tail bound. This bypasses the regular covers, occupancy classes and the rigid-motion incidence count.

Removed by this operation (17 blocks):

[REMOVED b0642]
\begin{proof}
$\phantom{1}$\\
{\bf Step 1.}
Define $\tilde\delta = \delta/\rho$. First, we may suppose that $M<\tilde\delta^{-2}$, or else we can define $\mathcal{A}=\{I\}$ (here $I\colon\RR^3\to\RR^3$ is the identity map) and we are done. Similarly, we may suppose $\rho\geq\delta^{1-\eps/2}$, or else we can define $\mathcal{A}$ to be $\big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$ infinitesimally perturbed copies of $I$, and \eqref{favorableCKTBd} follows from the fact that
\[
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq (\#\mathcal{A})\CKT(\tubes_j).
\]

[REMOVED b0643]
Fix an index $j\in[1,\ldots, K]$ and let $\tubes = \tubes_j$. By hypothesis, all of the tubes in $\tubes$ are contained in a common $\rho$ tube, which we will denote by $T_\rho$. Fix numbers $\delta\leq a\leq b\leq 2\rho$, with both $a$ and $b$ of the form $\delta^{\ell \eta}$. Let $\nu\geq 1$ be a power of 2. By hypothesis, $\tubes$ has a balanced partitioning cover $\tubes_a$.

[REMOVED b0644]
Let $\mathcal{W}_{\nu}$ be a maximal set of essentially distinct $a\times b\times 2$ prisms, each of which satisfy $\#\tubes[W]\in  \big[\nu\frac{\#\tubes\phantom{_a}}{\#\tubes_a},\ 2\nu\frac{\#\tubes\phantom{_a}}{\#\tubes_a}\big)$. Note that each $W\in \mathcal{W}_{\nu}$ is contained in $N_{2\rho}(T_\rho)$. Observe that if $W$ is an $a\times b\times 2$ prism and $T\in\tubes[T_a]$ with $T\subset W$, then $T_a\subset 2W$. In particular, since $\tubes_a$ is a balanced partitioning cover of $\tubes$, we have
\[
\#\tubes_a[2W] \geq \nu/2\quad\textrm{for each}\ W\in\mathcal{W}_\nu.
\]

[REMOVED b0645]
Each tube $T_a\in\tubes_a$ is contained in $\lesssim \frac{b}{a}$ essentially distinct $2a\times 2b\times 4$ prisms. Thus by double-counting we have
\begin{equation}\label{estimateOnSizeWNu}
\#\mathcal{W}_\nu \lesssim (\#\tubes_a)\frac{b}{a} \nu^{-1}.
\end{equation}
The above estimate is useful when $\nu$ is not too large. When $\nu\frac{\#\tubes\phantom{_a}}{\#\tubes_a} \geq \CKT(\tubes)(ab)|T|^{-1}$, then $\mathcal{W}_\nu=\emptyset$.

[REMOVED b0646]
\medskip

[REMOVED b0647]
\noindent {\bf Step 2.}
We say two rigid motions $A,A'\in\mathfrak{A}_\rho$ are $\delta$-separated if there exists a point $x\in B(0,1)$ with $|A(x) - A'(x)|\geq\delta$. Let $\mathfrak{A}_{\rho}^\delta$ be a maximal $\delta$-separated subset of $\mathfrak{A}_\rho$; we have $\#\mathfrak{A}^\delta_\rho \sim \tilde\delta^{-6}=\delta^6/\rho^6$.

[REMOVED b0648]
Let
\begin{equation}\label{defnOfN}
N = 2\Big\lceil \frac{\rho^2}{M\delta^2} \Big\rceil,
\end{equation}
and let $A_1,\ldots,A_N$ be chosen uniformly and independently at random from $\mathfrak{A}_\rho^\delta$. We have
\begin{equation}\label{probabilityA1ANLarge}
\mathbb{P}\big( \#\{A_1,\ldots,A_N\}\geq  N/2\big)\geq 3/4,
\end{equation}
where $\#\{A_1,\dots, A_N\}$ denotes the number of distinct rigid motions in the set $\{A_1,\dots, A_N\}$.

[REMOVED b0649]
Fix a $a\times b\times 2$ prism $W_0$. We would like to estimate the probability that
\begin{equation}\label{badW0EstimateHolds}
\#\Big( \bigsqcup_{i=1}^N A_i(\tubes) \Big)[W_0] \geq K_\eps \delta^{-\eps/2}(\log(2+K)) \CKT(\tubes) |W_0||T|^{-1},
\end{equation}
i.e.~we would like to estimate the probability that
\begin{equation}\label{W0Bad}
\sum_{i=1}^N \# \tubes[(A_i^{-1}(W_0))] \geq K_\eps \delta^{-\eps/2}(\log (2+K)) \CKT(\tubes) |W_0||T|^{-1}.
\end{equation}
Note that if \eqref{W0Bad} occurs, then by pigeonholing, there must be some dyadic $\nu$ so that
\begin{equation}\label{badNuAndW0}
\#\big\{ (W,i)\in  (\mathcal{W}_\nu\times\{1,\ldots,N\})\colon  A_i(W)\ \textrm{is contained in }\ 10W_0\big\} \geq Z_\nu,
\end{equation}
where
\begin{equation}\label{ZNu}
Z_\nu  = \big(4\log(1/\delta)\big)^{-1} K_\eps \delta^{-\eps/2}(\log(2+K)) \CKT(\tubes) |W_0||T|^{-1}    \Big( \sup_{W\in \mathcal{W}_\nu} \#\tubes[W] \Big)^{-1}.
\end{equation}
We may suppose that
\begin{equation}\label{boundNyTubesTubesA}
\sup_{W\in \mathcal{W}_\nu}  \#\tubes[W]  \sim \nu \frac{\#\tubes}{\#\tubes_a}  \leq  \CKT(\tubes)(ab)|T|^{-1},
\end{equation}
since otherwise $\mathcal{W}_\nu=\emptyset$, and thus it is impossible for either of Inequality \eqref{badNuAndW0} or \eqref{W0Bad} to be true. Since $|W_0|=2 ab$, we can use \eqref{boundNyTubesTubesA} to bound $Z_\nu$. We conclude that
\[
Z_\nu \geq \big(2\log(1/\delta)\big)^{-1} K_\eps \delta^{-\eps/2}(\log (2+K)).
\]
We will choose the constant $K_\eps$ sufficiently large so that $Z_\nu \geq 2$, and in particular
\begin{equation}\label{ZnuVsNzM1}
Z_\nu - 1 \sim Z_\nu.
\end{equation}
This will be relevant in Step 3 when we apply Chernoff's inequality.

[REMOVED b0650]
\medskip

[REMOVED b0651]
\noindent {\bf Step 3.}
We will estimate the probability that \eqref{badNuAndW0} occurs for a fixed choice of $\nu$ and $W_0$. For two $a\times b\times 2$ prisms $W,W_0$, both of which are contained inside $N_{2\rho}(T_\rho)$ we have that the number of $A\in\mathfrak{A}_\rho^\delta$ for which $A(W)$ is comparable to $W_0$ (or equivalently, $A^{-1}(W_0)$ is comparable to $W$)
is $\lesssim \delta^{-6} a^2 b^2\rho \min \{ a/b, \rho \}.$ We will write this as $\tilde\delta^{-6}\tilde{a}^2 \tilde{b}^2 \min \{ \tilde{a}/(\tilde{b} \rho), 1\} \leq \tilde\delta^{-6}\tilde{a}^2 \tilde{b}^2$, where we define $\tilde{a}=a/\rho$ and $\tilde{b}=b/\rho$.

[REMOVED b0652]
The reason for this numerology is as follows. Without loss of generality, assume $W_0= [0, a]\times [0, b]\times [0,2]$. Then a rigid motion  $A$ is determined  by   $A(v_i)$ with $v_0=(0, 0, 0), v_1=(0, 1, 0), v_2=(0, 0,  1)$.  Since $A\in \mathfrak{A}_{\rho}^{\delta}$, the number of $\delta$-separated choice for $A(v_0)$ is  $\leq \frac{| W\cap B(0, \rho) |}{ \delta^3} \sim \frac{ab\rho}{\delta^3}$. Once $A(v_0)$ is fixed, the number of $\delta$-separated choices for $A(v_2)$ is $\leq \frac{ab}{\delta^2}$.   Once $A(v_0), A(v_2)$ are fixed, the number of $\delta$-separated choices for $A(v_1)$ is $\leq \min \{ \frac{a}{b}, \rho \} \delta^{-1}$.

[REMOVED b0653]
Thus if we define $X_i$ to be the event that there exists $W\in\mathcal{W}_\nu$ such that $A_i(W)$ is comparable to $W_0$, then
\begin{equation}\label{probXi}
\mathbb{P}(X_i)\lesssim \tilde{\delta}^{-6}\tilde a^2 \tilde b^2 \cdot \#\mathfrak{A}_\rho^\delta \cdot  \#\mathcal{W}_\nu \lesssim  \tilde a^2\tilde b^2 (\#\mathcal{W}_\nu).
\end{equation}
Since the prisms in $\mathcal{W}_\nu$ are essentially distinct, there can exist at most $O(1)$ $W\in\mathcal{W}_\nu$ such that $A_i(W)$ is comparable to $W_0$. Thus by linearity of expectation, we have
\begin{equation*}
\begin{split}
\mathbb{E}&\Big( \#\{ (W,i)\in  (\mathcal{W}_\nu\times\{1,\ldots,N\})\colon  A_i(W)\ \textrm{is comparable to}\ W_0\}\Big)\\
& = \mathbb{E}(X_1+\ldots+X_N)\\
&\lesssim   N  \tilde a^2 \tilde b^2  (\#\mathcal{W}_\nu)\\
&\lesssim 2\Big\lceil \frac{\rho^2}{M\delta^2} \Big\rceil  \tilde a^2 \tilde b^2  (\#\mathcal{W}_\nu)
\end{split}
\end{equation*}
On the third line we used \eqref{probXi}; on the fourth line we used \eqref{defnOfN} and  \eqref{estimateOnSizeWNu}.

[REMOVED b0654]
Define $X = X_1+\ldots+X_N$. Recalling \eqref{ZNu} and \eqref{ZnuVsNzM1}, we have
\begin{equation*}
\begin{split}
\gamma:=  \frac{Z_\nu}{\mathbb{E}(X)}
& \gtrsim \log(1/\delta)^{-1} K_\eps \delta^{-\eps/2}(\log (2+K))  \CKT(\tubes) |W_0||T|^{-1} \Big( 2\Big\lceil \frac{\rho^2}{M\delta^2} \Big\rceil  \tilde a^2 \tilde b^2  \sup_{W\in \mathcal{W}_\nu} \#\tubes [W] \cdot  (\#\mathcal{W}_\nu ) \Big)^{-1} \\
&  \gtrsim \log(1/\delta)^{-1} K_\eps \delta^{-\eps/2}(\log (2+K))  \CKT(\tubes) |W_0||T|^{-1} \Big(  2\Big\lceil \frac{\rho^2}{M\delta^2} \Big\rceil  \tilde a^2 \tilde b^2 \frac{b}{a} (\# \tubes) \Big)^{-1}\\
& \gtrsim \log(1/\delta)^{-1} K_\eps \delta^{-\eps/2}(\log (2+K))
\end{split}
\end{equation*}
On the second line we used \eqref{estimateOnSizeWNu} and the inequality  $\#\tubes[W]\sim \nu \frac{\#\tubes}{\tubes_a}$; on the third line we used the fact that $|T|\sim\delta^2$ and the fact that $\tilde a = a/\rho$; and on the final line we used the fact that $\CKT(\tubes)\geq 1$, $\tilde b^2\leq 4$, $|W_0| = 2ab$, and $\#\tubes\leq M$.

[REMOVED b0655]
Hence we can apply the multiplicative Chernoff's inequality to conclude that
\begin{equation*}
		\mathbb{P}(X\geq Z_\nu)
		\leq \Big( \frac{e^{\gamma-1}}{\gamma^\gamma}\Big)^{\mathbb{E}(X)}
		\lesssim e^{-\gamma \mathbb{E}(X)} =  e^{-Z_\nu}
		\lesssim (2+K)^{- (\log 1/\delta)^{-1} K_\eps \delta^{-\eps/2}}
		\lesssim K^{-1} \exp[-K_\eps \delta^{-\eps/3}].
\end{equation*}
For the second inequality, we used the fact that $K_{\eps}$ is sufficiently large, $ \frac{ e^{\gamma-1}}{\gamma^{\gamma} }\leq e^{-\gamma}$ for all $\delta>0$ and $K\geq 1$.

[REMOVED b0656]
\medskip

[REMOVED b0657]
\noindent {\bf Step 4.}
There are $\log(1/\delta)$ choices of $\nu$; at most $a^{-3}b^{-1}\leq\delta^{-4}$ essentially distinct prisms $W_0$; and $\eta^{-2}$ choices of numbers $(a,b)$. Thus the probability that there exists some prism $W\subset N_{2\rho}(T_\rho)$ of dimensions $a\times b\times 2$ for some pair $a \leq b$ of the form $\delta^{\eta \ell}$ for which \eqref{badW0EstimateHolds} holds is $\lesssim \delta^{-6} K^{-1} \exp[-K_\eps \delta^{-\eps/3}].$ We will select $K_\eps$ sufficiently large so that this quantity is at most $(2K)^{-1}$. If no such prism exists, then provided $\eta\leq \eps/4$ we have
\begin{equation}\label{goodCKTBdOnTubes}
\CKT\Big(\bigsqcup_{i=1}^N A_i(\tubes)\Big) \leq K_\eps \delta^{-\eps}(\log(2+K)) \CKT(\tubes).
\end{equation}
Indeed, for every prism $W\subset\RR^3$ of dimensions $a\times b\times 2,$ we can select a prism $W'\subset W$ of dimensions $a'\times b'\times 2$ with $a',b'$ of the form $\delta^{ \ell \eta}$ and $|W'|\leq\delta^{-2\eta}|W|\leq \delta^{-\eps/2}|W|$.

[REMOVED b0658]
In particular, we have that \eqref{goodCKTBdOnTubes} holds with probability at least $1-(2K)^{-1}$. Since there are $K$ sets of tubes $\tubes_1,\ldots,\tubes_K$, we conclude that with probability at least $1/2$, we have that \eqref{goodCKTBdOnTubes} is true for every set $\tubes_1,\ldots,\tubes_K$. Finally, by \eqref{probabilityA1ANLarge}, we have that the probability that $\#\mathcal{A}\geq N/2$ \emph{and} \eqref{goodCKTBdOnTubes} is true for every set $\tubes_1,\ldots,\tubes_K$ is at least $1/4$. We conclude that there exists a choice of $A_1,\ldots,A_N$ and a set $\mathcal{A}\subset\{A_1,\ldots A_N\}$ of cardinality $\Big\lceil \frac{\rho^2}{M\delta^2} \Big\rceil$ so that \eqref{favorableCKTBd} holds.
\end{proof}


### `findingGoodRotationManyFamilies` (Lemma 10.6) after this entry, in full

[b0640]
\begin{lem}\label{findingGoodRotationManyFamilies}
For all $\eps>0$, there exists $\eta>0$ and $K_\eps\geq 1$ so that the following holds for all $0<\delta\leq\rho\leq 1$. Let $K,M\geq 1$ and let $\tubes_1,\ldots,\tubes_K$ be sets of $\delta$ tubes in $B(0,1)\subset\RR^3$, each of cardinality at most $M$. Suppose that the tubes in each set $\tubes_j$ are regular with granularity $\delta^{\eta}$, and furthermore each set $\tubes_j$ is contained in a $\rho$ tube.

Then there exists a set of rigid transformations $\mathcal{A}\subset\mathfrak{A}_\rho$  with $\#\mathcal{A} = \big\lceil \frac{\rho^2}{M \delta^2}\big\rceil$, so that
\begin{equation}\label{favorableCKTBd}
\CKT\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes_j)\Big) \leq K_\eps\delta^{-\eps}(\log(2+K))\CKT(\tubes_j),\quad j = 1,\ldots,K.
\end{equation}
\end{lem}

[NEW a82163365fbc15242]
We use translations alone, and the proof works without the regularity or common $\rho$-tube hypotheses. Write $N=\lceil\rho^2/(M\delta^2)\rceil$. If $N=1$, take the identity. Otherwise $N\leq 2\rho^2/(M\delta^2)$. Choose vectors $v_1,\ldots,v_N$ independently and uniformly in $B(0,\rho)$. Almost surely they are all distinct, and the translations by these vectors belong to $\mathfrak{A}_\rho$.

[NEW a57b4aed467902704]
Fix a nonempty family $\tubes_j$ and an oriented rectangular box $Q$ with side lengths $a\leq b\leq c$ that could contain a translated tube. Write $V=|T|$ for the common volume of a $\delta$-tube and $H=\CKT(\tubes_j)|Q|/V$. Let $X_i$ be the number of tubes from $\tubes_j$ contained in $Q-v_i$. By the definition of $\CKT$, $0\leq X_i\leq H$. For each individual tube to be counted, the translated midpoint of its central segment must lie in $Q$. In coordinates along the axes of $Q$, this restricts the first two components of $v_i$ to intervals of lengths $a$ and $b$. Each fiber of the ball in the third coordinate has length at most $2\rho$. Thus the probability that the tube is counted is $\lesssim ab/\rho^2$. Linearity of expectation gives
\[
\sum_{i=1}^N \mathbb E X_i\lesssim NMab/\rho^2\lesssim ab/\delta^2\lesssim H.
\]
The last inequality uses $V\sim\delta^2$, $c\geq 1/\sqrt{3}$ because $Q$ contains a unit segment, and $\CKT(\tubes_j)\geq1$ by testing on a single tube.

[NEW ad13753c36e0db8b3]
The variables $X_i$ are independent. The inequality $e^x\leq 1+(e-1)x$ for $0\leq x\leq 1$ and $1+y\leq e^y$ imply $\mathbb E\exp(\sum_i X_i/H)\leq e^{C}$ for an absolute constant $C$. Consequently the probability of $\sum_i X_i>L H$ is at most $e^{C-L}$.

[NEW a2b0bef8366b72d0d]
To test all convex sets it suffices to use a finite collection of boxes of cardinality $\leq C_0\delta^{-C_0}$, with $C_0$ absolute. Indeed all translated tubes lie in $B(0,2)$. Intersect a convex test set with this ball, and ignore it if it contains no tube. The bounding box of the outer John ellipsoid of the intersection contains the intersection and has volume at most an absolute constant times its volume, by John's theorem. Closure may be taken to apply that theorem since a convex set containing a tube has nonempty interior and its boundary has zero volume. The box has each side length at least $2\delta$ because it contains a ball of radius $\delta$, and its center and side lengths are bounded by absolute constants. Round its center to a grid of mesh $\delta$ and its orientation to a net in $SO(3)$ of mesh $\delta$ in matrix norm. Such a net with polynomial cardinality follows by partitioning the bounded set of rotation matrices into cubes of side $\delta/10$ in the nine matrix entries and taking one representative in each occupied cube. Over the bounded original box, these changes introduce at most $O(\delta)$ error in each coordinate of the new frame. Enlarge each side by twice that error bound and round it upwards to a multiple of $\delta$. The resulting box contains the original one and has volume at most a constant times that of the original, because every original side was at least $2\delta$. These rounded boxes constitute the claimed collection.

[NEW a23f6b1303a8e07cf]
Choose $L=B(1+\log(1/\delta)+\log(2+K))$ for a sufficiently large absolute constant $B$. The union bound over the collection and the nonempty families gives probability at most $K C_0\delta^{-C_0}e^{C-L}<1$ of any failure among boxes capable of containing a translated tube. Boxes incapable of containing one have zero count. Thus there is a choice of $N$ distinct translations for which every convex test set has count at most a constant times $L\CKT(\tubes_j)$ times its volume divided by $V$, by passing to the enclosing rounded box. Empty families have zero count throughout. Since $1+\log(1/\delta)\lesssim_\eps\delta^{-\eps}$ and $\log(2+K)\geq1$, this gives \eqref{favorableCKTBd}, with any fixed positive granularity exponent $\eta$.


## Obligations

### O-patch:findingGoodRotationManyFamilies

Is the proof of `findingGoodRotationManyFamilies` printed above under "after this entry, in full" a complete and correct proof of its statement?

## Text the new blocks refer to

The new text refers to nothing outside its own unit.
