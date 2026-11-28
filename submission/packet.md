# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Convex factoring by descending test densities
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: the paper as published (state 994ac66da28ada2e8656c8a733613acdb32c965ed64e4a8514c28940366ac32c), 4715 lines, 88 pages
- resulting state: 0ec559d8662253dea1ea85a3712f71f51427ab89501001a04cd8382fad8cb9f9 (depth 1), 4373 lines, 81 pages
- cut: 342 lines (an entry must cut at least 54, one page)
- obligations: 34

## Operations

### Operation 1: patch `findingGoodRotationManyFamilies` (Lemma 10.6)

Submitter's reason (a hint, never evidence): Use uniform translations to bound the expected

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


### Operation 2: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Replace the construction with a density stabilization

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


### Operation 3: add `new:assigned-convex-factoring` (Proposition N1.1)

Submitter's reason (a hint, never evidence): Pigeonhole the densities of successive maximal tests and use the upper bound for their common suffix.

New proposition, label `factoringConvexSetsProp`, printed as Proposition N1.1.

[NEW a2f91e824c32cd24d]
\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. Let $N=\#\mathcal U$ and $K=(1000n^3)^n(1+\lceil\log_2(n/\delta)\rceil)^n\exp(10\sqrt{\log(2N)})$ if $n\ne3$, and $K=100^3\exp(100\sqrt{\log(\delta^{-1}N)})$ if $n=3$. In particular, for any fixed $n$, $K\lessapprox_\delta 1$ if $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^n$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate}

[NEW a9552a56780a60f58]
Write $B^n$ for the unit ball, $N=\#\mathcal U$, and $v=|U|$ for $U\in\mathcal U$. If $\CFC(\mathcal U)=1$, take $\mathcal U'=\mathcal U$ and $\mathcal W=\{B^n\}$. This one-element cover is balanced and partitioning and has Katz--Tao constant one. Normalizing $B^n$ preserves the Frostman constant, and $\CKT(\mathcal U)\leq Nv$ by the Frostman inequality, so the incidence lower bound follows from $|B^n|\leq 2^n\leq K$. If $\CKT(\mathcal U)=1$, take $\mathcal U'=\mathcal W=\mathcal U$. Each $U$ contains exactly one family member, since two members in $U$ would give Katz--Tao ratio at least two. The cover meets the incidence bound and is balanced. The normalized Frostman constants are $|U^U|^{-1}\leq n^n/|B^n|\leq K$, by John's theorem applied to the closure of $U$ and the inscribed cube in $B^n$. Taking the closure preserves volume and the enclosing John ellipsoid.

[NEW af5676f41b041f1aa]
While any members remain, maximize their Katz--Tao ratio over convex test sets and delete all members in a maximizing set, assigning them to that set. A maximizer exists among the finite collection of closed convex hulls of subfamilies. The ratios decrease along this process and lie in $[1,N]$. Enclose each maximizing set in the box of its dilated John ellipsoid, rounding the sorted semiaxes up to the dyadic grid starting at $\delta$. This enlarges volume by at most $C=(4n)^n/|B^n|$, and there are at most $P=(1+\lceil\log_2(n/\delta)\rceil)^n$ box dimensions. Jointly pigeonhole the box dimensions and the dyadic ratio level $[m,2m)$, retaining at least $N/(LP)$ assigned members, where $L=1+\lfloor\log_2 N\rfloor$. The suffix starting with the first selected step has Katz--Tao constant at most $2m$. Every selected box of common volume $w$ contains at least $mw/(Cv)$ of its originally assigned members and at most $2mw/v$ members of that suffix.

[NEW a596e9fd7e69cb8e0]
Merge coincident boxes and denote the retained assigned family by $\mathcal V_0$. With $A=2C$, the box incidence sum is at most $A\#\mathcal V_0$, so at least half the members belong to at most $2A$ boxes. Sample each box independently with probability $p=1/(4A)$. Retain a member of degree at most $2A$ only if its assigned box is sampled and no other sampled box contains it, giving probability at least $p/2$. With $R$ retained members, $S$ sampled boxes, and $H=mw/(8Cv)$, we have $\mathbb E(R-HS)\geq p\#\mathcal V_0/8$. Fix a realization attaining this bound. Apply Lemma \ref{graphRefinementLemma} to the graph with one assigned edge per retained member. It keeps at least $R/2$ members, each surviving box having at least $h=H/4$ of them.

[NEW a16204d6202e28d89]
Each surviving box contains between $h$ and $2mw/v$ of the remaining members $\mathcal U^{\prime}$, and no member belongs to a second surviving box. This gives balance and \eqref{lotsOfUinW} since $\CKT(\mathcal U^{\prime})\leq 2m$. A convex test set containing some boxes contains their disjoint assigned populations, so $\#\mathcal W[Q]\leq64C|Q|/w$. Likewise $\#\mathcal U^{\prime}[Q]\leq2m|Q|/v$ for any convex $Q\subset W$, giving the normalized Frostman bound $64Cn^n/|B^n|$ by John comparability. We have $\#\mathcal U^{\prime}\geq N/(128CLP)$. The specified $K$ dominates these errors and the reciprocal retained proportion: use $|B^n|\geq (2/\sqrt n)^n$ and $L\leq e^{4\sqrt{\log(2N)}}$ for $n\ne3$. For $n=3$ use $C\leq1728$, $P\leq64(1+\log(\delta^{-1}N))^3$ and $L\lesssim 1+\log(\delta^{-1}N)$.


### Operation 4: add `new:integrated-slab-containment` (Lemma N1.2)

Submitter's reason (a hint, never evidence): Disjoint normal projections of homothetic images give

New lemma, label `integratedSlabOverlap`, printed as Lemma N1.2.

[NEW ac8ca9745bed76c52]
\label{integratedSlabOverlap}
Let $H$ be a hyperplane in $\RR^n$, let $s>0$, and let $\mathcal V$ be a finite family of bounded convex bodies of positive volume with nonnegative weights $w_V$. Either take $a_V=|V\cap N_s(H)|/|V|$, or take coefficients $a_V\in[0,1]$ such that $a_V\geq t>0$ implies $V\subset N_{Cs/t}(H)$ for some fixed $C\geq1$. \label{ellipsoidLem} The overlap coefficients satisfy this containment with $C=C_n$. Suppose that $\sum_{V\subset N_u(H)}w_V\leq D u$ for every $u\geq s$, and write $M=\sum_V w_V$. If $M>0$, then
\[
\sum_{V\in\mathcal V}w_Va_V\lesssim_{n,C} Ds\big(1+\log_+(M/(Ds))\big),
\]
where $\log_+(x)=\max(0,\log x)$ for $x>0$. In the overlap case the implicit constant depends only on $n$. The sum is zero when $M=0$.

[NEW a37aaa43c62eb3eec]
For overlap coefficients let $P=V\cap N_s(H)$ have positive volume and take $x\in V$ at distance $d>8s$ from $H$. The homothetic images $(1-4js/d)P+(4js/d)x$, for integers $0\leq j\leq d/(8s)$, lie in $V$, have disjoint normal intervals up to endpoints, and each has volume at least $2^{-n}|P|$. Thus $d/s\lesssim_n |V|/|P|$, which proves the containment with a dimensional $C$.

[NEW a16893281dcf2cd4b]
When $M>0$ we have $D>0$ since a sufficiently wide strip contains the bounded family. The total weight with $a_V\geq t$ is at most $CDs/t$ for $0<t\leq1$, by containment. The desired sum is the integral of this superlevel weight on $[0,1]$. Bound the integrand by $\min(M,CDs/t)$ and split the integral at $\min(1,Ds/M)$.


### Operation 5: patch `frostmanSlabTransitiveUnderCovers` (Lemma 4.11)

Submitter's reason (a hint, never evidence): Direct overlap integration concentrates the

Removed by this operation (8 blocks):

[REMOVED b0124]
\begin{proof}
First, to simplify notation we may suppose wlog that $W = B(0,1)$; indeed, both the hypotheses and conclusion of Lemma \ref{frostmanSlabTransitiveUnderCovers} remain unchanged if we replace $W$ by $W^W$ (the latter is comparable to $B(0,1)$); replace $\mathcal{U}$ by $\mathcal{U}^W$; and replace $\mathcal{V}$ by $\mathcal{V}^W$. In particular, each set in $\mathcal{U}$ now has diameter $\geq 1/100$.

[REMOVED b0125]
Fix a truncated, thickened hyperplane $S=N_s(H)\cap B(0,1),$ with $\mathcal{U}[S]\neq\emptyset$ (so in particular $s\geq |U|/K_n$, where $K_n$ is a constant depending only on the dimension $n$). We may suppose that $s\leq 2,$ since otherwise we can replace $N_s(H)$ by a hyperplane of the form $N_2(H')$, which has the same intersection with $B(0,1)$.

[REMOVED b0126]
Since $\mathcal{U}\prec\mathcal{V}$, we have
\begin{equation}\label{boundCalUWS}
\mathcal{U}[S] = \bigcup_{V\in\mathcal{V}}\mathcal{U}[V \cap S]= \bigcup_{t\ \textrm{dyadic}}\bigcup_{\substack{V\in\mathcal{V} \\ |V\cap S|\sim t|V|}}\mathcal{U}[V \cap S],
\end{equation}
where the first union ranges over dyadic values of $t$ between $|U||B(0,1)|^{-1}$ and $1$ (this range is sufficient, since if $|V\cap S|< |U||B(0,1)|^{-1}|V| < |U|$, then $\mathcal{U}[V\cap S]=\emptyset$). Observe that there are $\lesssim \log(2+|U|^{-1})$ dyadic values of $t$ in this range.

[REMOVED b0127]
Since $\mathcal{U}[S]\neq\emptyset$ and each element of $\mathcal{U}$ has diameter $\geq 1/100$, we have $\diam(S\cap B(0,1))\geq 1/100$, and hence
\begin{equation}\label{linearGrowthInTheta}
|N_{s/t}(H)\cap B(0,1)|\sim s/t \sim t^{-1}|S|\quad\textrm{for all}\ t\in [s,1].
\end{equation}

[REMOVED b0128]
Next, let $V\in\mathcal{V}$ with $|V\cap S|\sim t|V|$. This means that $|(V\cap S)^V|\sim t$. We have

[REMOVED b0129]
\begin{equation}\label{numberOfUInsideVThetaIntersection}
\begin{split}
\#\mathcal{U}[V\cap S]
&=\#\{U\in\mathcal{U}\colon U\subset V\cap S\} \\
&=\#\{U\in\mathcal{U}[V]\colon U\subset V\cap S\} \\
&=\#\{U^V\in\mathcal{U}^V\colon U^V \subset (V\cap S)^V\} \\
& \leq \FS(\mathcal{U}^V)|(V\cap S)^V| (\#\mathcal{U}[V])\\
& \lesssim t  \Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(K \frac{\#\mathcal{U}}{\#\mathcal{V}}\Big).
\end{split}
\end{equation}

[REMOVED b0130]
On the other hand, by Lemma \ref{ellipsoidLem} we have
\begin{equation}\label{controlNumberVWithThetaIntersection}
\begin{split}
\#\{V\in\mathcal{V}\colon |V\cap S|\sim t|V|\} & \leq \#\{V\in\mathcal{V}\colon V\subset N_{K_n s/t}(H) \}\\
&\lesssim \FS(\mathcal{V})|B(0,1)\cap N_{K_n s/t}(H)|(\#\mathcal{V})\\
& \lesssim t^{-1}\FS(\mathcal{V})|S|(\#\mathcal{V}),
\end{split}
\end{equation}
where the final inequality used \eqref{linearGrowthInTheta}.

[REMOVED b0131]
Using \eqref{numberOfUInsideVThetaIntersection} and \eqref{controlNumberVWithThetaIntersection} to control the cardinality of the union \eqref{boundCalUWS}, we conclude that
\begin{equation*}
\begin{split}
\#\mathcal{U}[S] &\lesssim \sum_{t\ \textrm{dyadic}}\Big( t^{-1}\FS(\mathcal{V})|S|(\#\mathcal{V})\Big)\Big( t  \big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\big)\big(K \frac{\#\mathcal{U}}{\#\mathcal{V}}\big)\Big)\\
&\lesssim K_1 |S| (\#\mathcal{U}),\quad K_1 = \log(2+ |U|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V})\Big).
\qedhere
\end{split}
\end{equation*}
\end{proof}


### Operation 6: patch `broadnessAcrossScales` (Lemma 7.13)

Submitter's reason (a hint, never evidence): Multiply a bound on the total populations of eligible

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


### Operation 7: remove `cordobaLem` (Lemma 5.7)

Submitter's reason (a hint, never evidence): Use the integrated overlap lemma and a log loss valid

Removed: the statement below and its 1 proof blocks (30 lines).

[REMOVED b0157]
\begin{lem}\label{cordobaLem}
Let $\delta,\lambda>0$. Let $\mathcal{S}$ be a collection of $\delta\times 1\times\ldots\times 1$ slabs (\emph{n.b.~these slabs need not be essentially distinct}), and let $Y$ be a $\lambda$-dense shading on $\mathcal{S}$. Let $m = \CKT(\mathcal{S})$. Then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal{S}}Y(S)\Big| \gtrsim |\log\delta|^{-1}m^{-1}\lambda^2(\#\mathcal{S})|S|.
\end{equation}
\end{lem}


### Operation 8: add `new:cordoba-slab-overlap` (Lemma N1.3)

Submitter's reason (a hint, never evidence): Reuse the overlap integral and bound all slabs

New lemma, label `cordobaLem`, printed as Lemma N1.3.

[NEW a78ee87fdd71f324f]
\label{cordobaLem}
Let $0<\delta\leq1$ and $\lambda>0$. Let $\mathcal S$ be a nonempty collection of convex bodies in $\RR^n$ comparable to $\delta\times 1\times\cdots\times 1$ slabs, allowing repetitions. If $Y$ is a $\lambda$-dense shading on $\mathcal S$ and $m=\CKT(\mathcal S)$, then
\begin{equation}\label{cordobaEstimate}
\Big|\bigcup_{S\in\mathcal S}Y(S)\Big|\gtrsim (1+|\log\delta|)^{-1}m^{-1}\lambda^2\sum_{S\in\mathcal S}|S|.
\end{equation}

[NEW ac51569274eb560ca]
Fix $S$ and enclose it in an infinite slab $I=N_{C\delta}(H)$ with $C$ fixed by comparability. Restrict to the slabs $V$ meeting $S$, all lying in a fixed ball of radius $O_n(1)$ centered at a point of $S$. Assign weights $w_V=|V|$. The Katz--Tao condition on that ball gives total weight $\lesssim_n m$, and on its intersection with $N_u(H)$ gives weight $\lesssim_n mu$ for the slabs contained in $N_u(H)$. Apply Lemma \ref{integratedSlabOverlap} with overlap coefficients to obtain $\sum_V |S\cap V|\lesssim m|S|(1+|\log\delta|)$. Sum this bound over $S$ to control the squared $L^2$ norm of $\sum_S\chi_{Y(S)}$. Its $L^1$ norm is at least $\lambda\sum_S|S|$, so Cauchy--Schwarz on the support gives \eqref{cordobaEstimate}.


### Operation 9: remove `ellipsoidLem` (Lemma 4.9)

Submitter's reason (a hint, never evidence): The geometric criterion for overlap coefficients is

Removed: the statement below and its 2 proof blocks (9 lines).

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}


### Operation 10: remove `findingSlabsLem` (Lemma 4.10)

Submitter's reason (a hint, never evidence): Introduce a local split with isolation against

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


### Operation 11: add `new:isolated-slab-selection` (Lemma N1.4)

Submitter's reason (a hint, never evidence): Apply the integrated overlap bound once per split and

New lemma, label `findingSlabsLem`, printed as Lemma N1.4.

[NEW ab43313bdd5dbda8c]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of closed convex bodies in $B(0,1)\subset\RR^n$, of volumes at least $v>0$, with shadings of density at least $\lambda>0$. Fix $A\geq10$ and write $L=1+\log(2+\#\mathcal U/v)$. There exist slabs $N_{s_i}(H_i)$, $0<s_i\leq1$, and disjoint nonempty groups $\mathcal U_i$ of members contained in their respective slabs, with refined shadings of density at least $\lambda/2$. The shadings from distinct groups have disjoint unions, and each retained body belongs to no other output slab enlarged to $N_{As_i}(H_i)$. The total retained volume is $\gtrsim_{n,A}\lambda L^{-2}\sum_U|U|$. Let $E_i$ have center the projection of $0$ onto $H_i$ and semiaxes $4s_i$ normal to $H_i$ and $4$ in the other directions. Then $E_i$ contains its group and $\FS(\mathcal U_i^{E_i})\lesssim_n s_i^{-1}$. In the normalization by $E_i$, the fraction of the group volume contributed by members contained in any infinite slab of half-width $u$ is $\lesssim_n u/s_i$.

[NEW a8de21c627568b402]
In the current family choose a slab $S_i=N_{s_i}(H_i)$, $0<s_i\leq1$, with ratio $q_i=s_i^{-1}\sum_{U\subset S_i}|U|$ at least half the supremum. Slabs thicker than one cannot improve the supremum because the centered slab of half-width one contains the whole family. Assign the contained members to $S_i$ with their current shadings. Delete $S_i$ from the other shadings and remove any body with remaining density less than $\lambda/2$. Continue until none remain.

[NEW aa3749afb04c03649]
Apply Lemma \ref{integratedSlabOverlap} to current bodies with weights $|U|$, overlap coefficients and strip bound $2q_i u$. Since $s_iq_i\geq v$, the volume clipped is $\lesssim_n Ls_iq_i$. Every original body contributes at least $(\lambda/2)|U|$ before removal, including its full volume if assigned. Thus the sum of assigned volumes is $\gtrsim_n\lambda L^{-1}\sum_U|U|$. Assigned shading unions from different steps are disjoint since every later shading avoids the earlier slabs.

[NEW a0674802a83f47a2d]
Pigeonhole a dyadic range for $q_i$ with assigned volume $M\gtrsim_n\lambda L^{-2}\sum_U|U|$. There are $O_n(L)$ ranges since $q_i\geq v$, $s_i\gtrsim_n v$ and the total volume is at most $|B(0,1)|\#\mathcal U$. All members assigned in the chosen range are present at the first step of that range, whose ratio is at most $2q_i$ at each chosen $i$. Therefore the assigned bodies contained in $N_{As_i}(H_i)$ have total volume at most $4Aq_i s_i$.

[NEW ad177bcbc34d08eeb]
Sample the slabs independently with probability $p=1/(8A)$. Keep a body if its assigned slab is sampled and no other sampled enlarged slab contains it. For a body in $d$ enlarged slabs the retention probability is at least $p(1-pd)$ by the union bound. The weighted incidence bound $\sum_U |U|d\leq 4AM$ gives expected retained volume at least $pM/2$. Subtract one quarter of the original assigned volume of sampled slabs. Choose a realization with difference at least $pM/4$, then discard sampled slabs retaining less than a quarter of their assigned volume. At least $pM/4$ remains, with each group retaining at least $q_i s_i/4$ and satisfying the stated disjointness and density.

[NEW a8d4515b8dd1fcfb3]
The inverse image under $\phi_{E_i}$ of a strip of half-width $u$ has half-width at most $4u$ and captures at most $8q_i u$ in physical volume. Divide by the group volume lower bound to obtain the relative strip estimate, since the affine Jacobian cancels. All assigned bodies lie in the central half of the normalized ball, since their normal and tangential distances from the center of $E_i$ are at most $s_i$ and one, respectively. Clip the normal interval of a Frostman test to $[-1,1]$ so $u\leq1$. If the test contains a member, it meets the central half of the ball and its volume is $\gtrsim_n u$ by slicing along the longer side of the interval from a point in that half. The relative strip estimate gives the asserted Frostman constant.


### Operation 12: remove `slabWolffFactoring` (Proposition 4.8)

Submitter's reason (a hint, never evidence): Use affine ellipsoid descents and isolation to get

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


### Operation 13: add `new:isolated-slab-factoring` (Proposition N1.5)

Submitter's reason (a hint, never evidence): Compose the new local splits along a bounded-depth

New proposition, label `slabWolffFactoring`, printed as Proposition N1.5.

[NEW a7bcf467c1a14c7bc]
\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a nonempty finite collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.
Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $C_n\delta^{-\eps}$, where $C_n$ depends only on $n$ and $C_3=1$.
	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.
	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log(2+\#\mathcal{U}))^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate} If every input body has diameter at least $1/100$, each cover body may be chosen as the closed convex hull of its assigned members.

[NEW a101b3ff5c7b3a6b8]
For $n=3$ and $\delta\geq\delta_0>0$, use compactness in the Hausdorff metric of the convex bodies in the closed unit ball containing a radius-$\delta_0$ ball. This family admits a finite cover by neighborhoods of representatives $U_0$ so small that, for any group in a neighborhood, each member normalized by the group's closed convex hull contains the central ball of radius $1/4$. Indeed the hull and members converge to $U_0$ as the neighborhood shrinks, and the outer John ellipsoid varies continuously for convex bodies with interior. In the limiting normalization $U_0^{U_0}$ contains the central ball of radius $1/3$ by John's theorem. Retain a class of maximal total volume with original shadings and its hull as sole cover. A unit-ball slab containing the central ball of radius $1/4$ has volume greater than one, giving the exact three-dimensional error bound on this fixed scale range.

[NEW af9c5f9346d99df95]
Start with ambient ellipsoid $B(0,1)$. At each node apply Lemma \ref{findingSlabsLem} to its assigned family in normalized coordinates with density $\lambda_j=2^{-j}\delta^\eta$ at depth $j$, taking the inverse images of the output ellipsoids as children. A child is terminal if $s_i\geq 2^{-1}4^{-n}\delta^{\eps/2}$, giving Frostman slab constant $\lesssim_n\delta^{-\eps/2}$. Each nonterminal child has physical volume at most $\tfrac12\delta^{\eps/2}$ times its parent's. Since every node contains an original body of volume at least $|B(0,1)|\delta^n$, there are at most $J=\lceil 2n/\eps\rceil+2$ levels.

[NEW a305e47b80acf21d8]
Each normalized child has center of norm at most two and semiaxes at most four. By composing these affine maps, in any child's normalized coordinates its descendants lie within radius $10^J$. Fix $A=4\cdot10^J$ throughout. Each descendant then lies in the enlarged slab of its ancestor at that ancestor's sibling split. The isolation in Lemma \ref{findingSlabsLem} gives a partitioning cover by the terminal ellipsoids: for two different paths, use their first split. At that same split the assigned shading unions are disjoint, so terminal shading unions are disjoint.

[NEW a1824e442fcb1c0fa]
For inputs of diameter at least $1/100$, replace each terminal ellipsoid by the closed hull of its assigned members, preserving the partition. In a hull normalization, a test slab of half-width $u\leq1$ containing a member has volume $\gtrsim_n u$. Indeed the hull lies in the original unit ball, so the member has normalized diameter $\gtrsim_n1$ and the midpoint of two separated points lies a fixed distance inside the ball. Slicing along the normal through this midpoint proves the volume bound. In terminal ellipsoid coordinates the hull has an outer John ellipsoid of bounded semiaxes, so the strip pulls back to half-width $O_n(u)$ there. The relative strip bound of Lemma \ref{findingSlabsLem} proves the same Frostman bound for the hulls. For $n=3$ choose $\delta_0$ small enough that the bound $\lesssim_n\delta^{-\eps/2}$ is at most $\delta^{-\eps}$ for $\delta<\delta_0$.

[NEW ac052cf0cb050026e]
Node volumes are at most $4^{nJ}|B(0,1)|$, hence member volumes in local coordinates are $\gtrsim_{n,J}\delta^n$. Each level retains a fraction $\gtrsim_{n,J}\delta^\eta(1+\log(\delta^{-1}\#\mathcal U))^{-2}$ of the assigned volume and the leaf shading density is at least $2^{-J}\delta^\eta$. Multiplication gives terminal shading mass $\gtrsim_{n,J}\delta^{(J+1)\eta}(1+\log(\delta^{-1}\#\mathcal U))^{-2J}\sum_U|U|$, since stopped branches have no further loss. Take $(J+1)\eta\leq\eps/2$ and absorb $(1+\log(\delta^{-1}))^{2J}$ by a constant times $\delta^{-\eps/2}$, leaving the cardinality logarithm with exponent $K=2J$.


### Operation 14: patch `KTWSubMultiplicativeTubes` (Lemma 4.12)

Submitter's reason (a hint, never evidence): The convolution of two convex indicators gives an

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


### Operation 15: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Use isolated slabs directly, so their intermediate width follows from the two uncompressed directions.

Removed by this operation (14 blocks):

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

[REMOVED b0378]
By Items (ii) and (iv), for each $T_\rho\in\tubes_\rho$ we have
\begin{equation}\label{crudeEstimateFSTubes2TRho}
\FS(\tubes_2^{T_\rho})\leq \Big(\sup_{W\in\mathcal{W}[T_\rho]}\FS(\tubes_2^W)\Big)\Big(\frac{|T_\rho|}{|W|}\Big)^{100} \leq \delta^{-\eps/2}\Big(\frac{|T_\rho|}{|W|}\Big)^{100}.
\end{equation}
The last term in the above inequality is an (intentionally) crude estimate for the number of essentially distinct $s\times t\times 1$ prisms that can fit inside a $\rho$-tube.

[REMOVED b0379]
If $\Big(\frac{|T_\rho|}{|W|}\Big)^{100}\leq \delta^{-\eps/2}$, then Conclusion (B) holds with $(\tubes',Y')_{\delta} = (\tubes_2,Y_2)$ and $\tubes_\rho = \tubes_{\rho,2}$ and we are done.

[REMOVED b0380]
\medskip

[REMOVED b0381]
\noindent{\bf Step 2.}
We shall suppose henceforth that
\begin{equation}\label{WSignificantlySmallerTRho}
|W|\leq \delta^{\eps/200}|T_\rho|.
\end{equation}
Our goal is to prove the \eqref{conclusionBigVolumeInFactorFrostmanSlab} holds for an appropriate choice of $\alpha$.

[REMOVED b0382]
Each prism in $\mathcal{W}$ has dimensions $s\times t\times 1$, with $t\leq\rho$. We claim the reverse inequality is almost true. Specifically, we have
\begin{equation}\label{tAlmostAsBigRho}
t\gtrapprox_\delta \delta^{\frac{2\eps_1}{{\boldsymbol{\beta}}}}\rho.
\end{equation}
Recall from Definition \ref{broadnessDefnShading} that for each $T_\rho\in\tubes_{\rho,2}$ and each $x\in\bigcup_{T\in\tubes[T_\rho]}Y(T)$, we have
\begin{equation}\label{angularNonConcentration}
\#\{ T\in\tubes[T_\rho] \colon x\in Y(T),\ \angle(v,\dir(T))\leq r\}\leq \delta^{-\eta} (\frac{r}{\rho})^{\boldsymbol{\beta}} \#\{ T\in\tubes[T_\rho] \colon x\in Y(T)\},\quad v\in S^2,\ r\geq\delta.
\end{equation}
By Item (i) above, there exists at least one point $x\in\RR^3$ for which
\begin{equation}
\label{pointNotMuchLost}
\#\{T\in\tubes_2[T_\rho]\colon x\in Y_2(T)\}\gtrapprox_\delta \delta^{\eps_1} \#\{T\in\tubes[T_\rho]\colon x\in Y(T)\}>0,
\end{equation}
and hence for this choice of $x$ we have
\begin{equation}\label{angularNonConcentrationInsideT2}
\#\{ T\in\tubes_2[T_\rho] \colon x\in Y_2(T),\ \angle(v,\dir(T))\leq r\}\leq \delta^{-\eta-\eps_1} (\frac{r}{\rho})^{\boldsymbol{\beta}} \#\{ T\in\tubes_2[T_\rho] \colon x\in Y_2(T)\},\quad v\in S^2,\ r\geq\delta.
\end{equation}

[REMOVED b0383]
On the other hand, by Item (iii) above, the tubes $\{T\in\tubes_2[T_\rho]\colon x\in Y_2(T)\}$ are all contained in a common prism $W\in \mathcal{W}$, and thus must all make angle $\leq 2t$ with the direction $v$ of this prism. Selecting $r=2t$ in \eqref{angularNonConcentrationInsideT2} and comparing with  (iii),
 we obtain \eqref{tAlmostAsBigRho} (provided we select $\eta\leq\eps_1$).

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}

[REMOVED b0385]
\medskip

[REMOVED b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[REMOVED b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.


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


### `frostmanSlabTransitiveUnderCovers` (Lemma 4.11) after this entry, in full

[b0123]
\begin{lem}\label{frostmanSlabTransitiveUnderCovers}
Let $W\subset \RR^n$ be a convex set and let $\mathcal{U}$ and $\mathcal{V}$ be collections of convex subsets of $W$, with $\mathcal{U}\prec\mathcal{V}$ and $\#\mathcal{U}[V]\leq K(\#\mathcal{U})/(\#\mathcal{V})$ for each $V\in\mathcal{V}$. Suppose that each set in $\mathcal{U}$ has the same volume, and similarly for $\mathcal{V}$. Finally, suppose that each set in $\mathcal{U}^W$ has diameter $\geq 1/100$.

Then
\begin{equation}\label{boundFSCalUW}
\FS(\mathcal{U}^W)\lesssim \log(2+ |U^W|^{-1}) K\Big(\sup_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\Big)\Big(\FS(\mathcal{V}^W)\Big).
\end{equation}
\end{lem}

[NEW af807caf1e3a580df]
Apply $\phi_W$ and write the resulting families as $\mathcal U,\mathcal V$ within the unit ball. The local constants inside each $V$ change at most by an absolute dimensional factor: normalizing an affine image of a convex body by its outer ellipsoid agrees with the original normalization up to an orthogonal transformation. Set $F=\sup_V\FS(\mathcal U^V)$ and $G=\FS(\mathcal V)$.

[NEW a923f2c80c2afbf0c]
Let $I=N_s(H)$ and $S=I\cap B(0,1)$ contain a member of $\mathcal U$. We may take $s\leq 2$ by replacing the interval on the normal axis by its intersection with $[-1,1]$. Then $|S|\gtrsim_n s$. Indeed two points of $S$ at distance at least $1/200$ have a midpoint of norm at most $1-c$ for an absolute $c>0$. A ball of radius $c$ about that midpoint lies in $B(0,1)$, and at least a one-sided length $\min(s,c/2)$ of its normal coordinates lies in $I$, where its cross-sectional areas are bounded below by a dimensional constant. Also $s\gtrsim_n |U|$ since $S$ contains $U$.

[NEW a62d31bd3e92d3aa2]
For each $V$ that meets $I$, let $d_V$ be its width in the unit normal direction to $H$ and put $a_V=\min(1,s/d_V)$; set $a_V=0$ otherwise. In the normalization of $V$, the image strip has half-width $s/|L_V^{\mathsf T}e|$, where $e$ is the unit normal and $L_V$ is the linear part of $\phi_V^{-1}$. Since the normalized $V$ lies in the unit ball, $d_V\leq 2|L_V^{\mathsf T}e|$. The normalized strip intersected with the unit ball therefore has volume $\lesssim_n a_V$. The number of members of $\mathcal U$ contained in $V\cap I$ is thus $\lesssim_n F a_V K\#\mathcal U/\#\mathcal V$.

[NEW ab2b13784453ba61b]
If $a_V\geq t>0$, then $V$ meets $I$ and has width at most $s/t$, so $V\subset N_{2s/t}(H)$. The Frostman axiom for $\mathcal V$ bounds the number contained in $N_u(H)$ by $\lesssim_n Gu\#\mathcal V$. Apply Lemma \ref{integratedSlabOverlap} with all weights one to sum the coefficients. Since $G\geq |B(0,1)|^{-1}$ and $s\gtrsim_n|U|$, the resulting sum is $\lesssim_n Gs\#\mathcal V\log(2+|U|^{-1})$. Summing the local tube counts over $V$ covers every $U$ contained in $S$. Using $s\lesssim_n |S|$ proves \eqref{boundFSCalUW}.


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


### `KTWSubMultiplicativeTubes` (Lemma 4.12) after this entry, in full

[b0133]
\begin{lem}\label{KTWSubMultiplicativeTubes}
Let $0<\delta\leq \rho \leq 1$. Let $\tubes$ be a multiset of $\delta$-tubes and let $\tubes_\rho$ be a cover of $\tubes$. Then
\begin{equation}\label{CKTTubesBd}
\CKT(\tubes)\lesssim  \Big(\sup_{T_\rho\in\tubes_\rho}\CKT(\tubes^{T_\rho})\Big)\Big(\CKT(\tubes_\rho)\Big).
\end{equation}
\end{lem}

[NEW a75f055722638f731]
Test on a bounded convex $W$ containing a $\delta$-tube and let $B$ be the radius-$4\rho$ ball about the origin. For any translate $z+B$, the convolution $1_W*1_B$ is at least $2^{-3}|W\cap(z+B)|$ on $(z+W+B)/2$. Indeed, for $x\in W$ and $y\in B$ the points $(x+q)/2$, $q\in W\cap(z+B)$, lie in $W$, and their differences from $(z+x+y)/2$ lie in $B$. Integration gives
\[
|W\cap(z+B)|\,|W+B|\leq 2^6 |W|\,|B|.
\]

[NEW abae3ec305eface4e]
Let $m=\CKT(\tubes_\rho)$ and $k=\sup_{T_\rho}\CKT(\tubes^{T_\rho})$. If a parent $T_\rho$ contains a tube in $W$, its unit axis is within $3\rho$ of that tube's axis: choose points within $\rho$ of the two small-tube endpoints on the parent axis and use convexity between these points. The two unused ends have total length at most $2\rho$. Thus $T_\rho\subset W+B$. Cover each parent by $O(\rho^{-1})$ translates of $B$. The convolution bound gives $|T_\rho\cap W|\lesssim \rho^2|W|/|W+B|$. The local Katz--Tao axiom, using affine invariance, bounds the number of small tubes in each such intersection by $k|T_\rho\cap W|/|T|$. The global axiom counts at most $m|W+B|/|T_\rho|$ parents in $W+B$. Multiplying and using $|T_\rho|\sim\rho^2$ proves \eqref{CKTTubesBd}. An unbounded convex test containing a tube has infinite volume.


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

[b0373]
\begin{proof}[Proof of Lemma \ref{bigVolOrFactorFrostmanSlabLem}]
$\phantom{1}$\\
\noindent{\bf Step 1.}
We may suppose that $\rho\leq\delta^{\eps/10}$, or else Conclusion (B) follows by selecting a single $\rho$-tube that contains at least $\rho^4(\#\tubes)$ tubes from $\tubes$. We may also suppose that $\rho \geq \delta^{\eps/10}$, or else Conclusion (B) holds trivially by taking $\tubes'=\tubes$ and $\tubes_\rho'=\tubes_\rho$.

[NEW a13ffdba62a29e102]
For $\delta$ bounded below, (A) follows from one dense tube and bounded population. At small $\delta$ the following argument applies throughout $[\delta,1]$ for $\rho$. Take a fixed large $D$ and join two parents if their concentric $D$-dilates have intersection of diameter at least one. Such a pair has directions and transverse centers within $O_D(\rho)$, and its longitudinal centers are in a bounded interval, so essential distinctness bounds the degree. Color this graph. One color retains a constant fraction of the shaded mass and partitions its fine tubes. Discard parents whose shading has density below $c\delta^\eta$, and in the remaining parents discard fine shadings of density below $c\delta^\eta/2$, with $c$ small enough to retain a fixed share of the mass.

[NEW a529f43527f625f3e]
In the normalization of each parent apply Lemma \ref{findingSlabsLem} with $\lambda=c\delta^\eta/2$ and a fixed $A\geq10$. The tubes have volume comparable to $(\delta/\rho)^2$, so the logarithmic loss is subpower. The assigned groups have disjoint shaded unions in each parent, retain subpower times $\delta^{2\eta}$ of its input tube volume in shaded mass, and have shadings of density at least $\lambda/2$. Pigeonhole the slab half-widths to a common dyadic scale $s_0$, preserving subpower mass globally. In what follows $W$ is the inverse normalization of the ellipsoid $E_i$ in that lemma for an assigned group. In physical coordinates its axes are comparable to the common dimensions $s\times t\times1$, with $s=s_0\rho$ and $t=\rho$. Indeed, the two uncompressed axes of $E_i$ give a two-dimensional subspace stretched by at least $c\rho$ under the inverse parent map, while the second singular value of the product is $O(\rho)$. Containment of a unit segment gives a long axis comparable to one, and the determinant gives the short axis comparable to $s$. Each $W$ lies inside the $D$-dilate of its parent. No retained tube lies in two such factors: between parents this follows from the coloring, and within one parent from the exclusion of other enlarged strips in the lemma.

[NEW aa68bfc292a5cc7e2]
If $s_0\geq\delta^{\eps/5}$, then a slab test $S$ counting a tube in the normalized parent contains a segment of length $\gtrsim1$, so its capped strip width is $O(|S|)$ by the midpoint inside the unit ball. Under normalization by $E_i$ this becomes a strip of width $O(|S|/s_0)$, and the infinite-strip bound in Lemma \ref{findingSlabsLem} gives relative count $O(|S|/s_0^2)$ in its assigned group. Sum over the disjoint groups. Pigeonhole parent populations for a balanced cover. The total fine population retained is at least $\gtrapprox_\delta\delta^{3\eta}\#\tubes$, so the balanced cover inherits the global slab bound by Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(A). This gives (B).

[NEW a3ef910f002c18f0e]
Otherwise let $\eps_1=\eps\boldsymbol{\beta}/1600$. In this case \begin{equation}\label{boundSvsT}s/t\lesssim s_0\leq\delta^{\eps/400}.\end{equation} Write $\mathcal W$ for the retained physical ellipsoids. Regularize the retained fine shadings at constant mass cost as in Lemma \ref{everySetHasARegularShadingLem}, calling the result $Y_3$ on $\tubes_3$. Then discard in each parent points where the retained positive count is less than $\delta^{4\eta}$ times the original count, obtaining $Y_4$ on $\tubes_4=\tubes_3$. The loss is $o(1)$ of the retained global incidence mass, since the mass after the slab selection was $\gtrapprox_\delta\delta^{3\eta}$ of the original. At a surviving point the incident tubes in a parent belong to a common assigned ellipsoid. The original relative broadness and bounded parallel multiplicity imply that any cap of radius $\delta^{6\eta/\boldsymbol{\beta}}\rho$ counts $O(\delta^{5\eta})$ times the original population there. This cap radius exceeds $\delta$ for small $\delta$, since $s\gtrsim\delta$ and $s_0<\delta^{\eps/5}$. Thus every surviving direction has a second at distance $\gtrsim\delta^{2\eps_1/\boldsymbol{\beta}}\rho$ for $6\eta<2\eps_1$.

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


## Obligations

### O-patch:findingGoodRotationManyFamilies

Is the proof of `findingGoodRotationManyFamilies` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:assigned-convex-factoring

Is the proof of the new unit `new:assigned-convex-factoring` (operation above) a complete and correct proof of its statement?

### O-proof:new:integrated-slab-containment

Is the proof of the new unit `new:integrated-slab-containment` (operation above) a complete and correct proof of its statement?

### O-patch:frostmanSlabTransitiveUnderCovers

Is the proof of `frostmanSlabTransitiveUnderCovers` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:broadnessAcrossScales

Is the proof of `broadnessAcrossScales` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:cordoba-slab-overlap

Is the proof of the new unit `new:cordoba-slab-overlap` (operation above) a complete and correct proof of its statement?

### O-proof:new:isolated-slab-selection

Is the proof of the new unit `new:isolated-slab-selection` (operation above) a complete and correct proof of its statement?

### O-proof:new:isolated-slab-factoring

Is the proof of the new unit `new:isolated-slab-factoring` (operation above) a complete and correct proof of its statement?

### O-patch:KTWSubMultiplicativeTubes

Is the proof of `KTWSubMultiplicativeTubes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:factoringConvexSetsProp@b0077

The kept passage below (block b0077 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a2f91e824c32cd24d]
\label{factoringConvexSetsProp}
Let $\mathcal{U}$ be a nonempty finite set of congruent convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. Let $N=\#\mathcal U$ and $K=(1000n^3)^n(1+\lceil\log_2(n/\delta)\rceil)^n\exp(10\sqrt{\log(2N)})$ if $n\ne3$, and $K=100^3\exp(100\sqrt{\log(\delta^{-1}N)})$ if $n=3$. In particular, for any fixed $n$, $K\lessapprox_\delta 1$ if $N\leq\delta^{-100}$.
Then there exists a set $\mathcal{W}$ of congruent convex subsets of $\RR^n$ and a set $\mathcal{U}'\subset\mathcal{U}$ with the following properties:
\begin{enumerate}[i)]
	\item $\# \mathcal{U}' \geq K^{-1}(\#\mathcal{U})$.
	\item $\mathcal{W}$ is a $K$-balanced partitioning cover of $\mathcal{U}'$, and
	\begin{equation}\label{lotsOfUinW}
		\#\mathcal{U}'[W]\geq K^{-1}\CKT(\mathcal{U}')|W||U|^{-1}\quad\textrm{for each}\ W\in\mathcal{W}.
	\end{equation}
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from above respecting the Katz-Tao Convex Wolff Axioms with error $K$.
	\item $\mathcal{W}$ factors $\mathcal{U}'$ from below respecting the Frostman Convex Wolff Axioms with error $K$.
\end{enumerate}

Kept passage:

[b0077]
\begin{figure}
\includegraphics[width=.42\linewidth]{factorization_L.pdf}\hfill
\includegraphics[width=.42\linewidth]{factorization_R.pdf}
\caption{Left: $\mathcal{U}$ is a set of tubes (red) that cluster into rectangular prisms. Right: Proposition \ref{factoringConvexSetsProp} locates these prisms (black). The tubes in $\mathcal{U}\backslash \mathcal{U}'$ have been X-ed out. }
\label{factoringInsideBoxesFig}
\end{figure}


### O-ref:factoringConvexSetsProp@b0078

The kept passage below (block b0078 of `frame:4.2`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.


### O-ref:slabWolffFactoring@b0103

The kept passage below (block b0103 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a7bcf467c1a14c7bc]
\label{slabWolffFactoring}
For all $n\geq 2,\eps>0$, there exists $\eta>0$ and $\kappa,K>0$ so that the following holds for all $\delta>0$. Let $\mathcal{U}$ be a nonempty finite collection of closed convex subsets of the unit ball in $\RR^n$, each of which contains a ball of radius $\delta$. For each $U\in\mathcal{U}$, let $Y(U)\subset U$ be a shading with $|Y(U)|\geq\delta^{\eta}|U|$.
Then there exists a set $\mathcal{U}'\subset \mathcal{U}$; sets $Y'(U')\subset Y(U'),\ U'\in\mathcal{U}'$; and a set $\mathcal{W}$ of closed convex subsets of $\RR^n$ with the following properties:
\begin{enumerate}[i)]
	\item $\mathcal{W}$ factors $\mathcal{U'}$ from below with respect to the Frostman Slab Wolff axioms with error $C_n\delta^{-\eps}$, where $C_n$ depends only on $n$ and $C_3=1$.
	\item The sets $\mathcal{U}'[W],$ $W\in\mathcal{W}$ do not interact, in the sense that the sets $\big\{ \bigcup_{U'\in\mathcal{U}'[W]}Y'(U'),\ W\in\mathcal{W}\big\}$ are disjoint.
	\item The subset $\mathcal{U}'$ and the refined shading $Y'$ preserve most of the mass of the original collection $(\mathcal{U},Y)$, in the sense that
	\begin{equation}\label{deltaEpsFractionMassPreserved}
		\sum_{U'\in\mathcal{U}'}|Y'(U')| \geq \kappa \delta^{\eps}(\log(2+\#\mathcal{U}))^{-K} \sum_{U\in\mathcal{U}}|U|.
	\end{equation}
\end{enumerate} If every input body has diameter at least $1/100$, each cover body may be chosen as the closed convex hull of its assigned members.

Kept passage:

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:


### O-ref:ellipsoidLem@b0107

The kept passage below (block b0107 of `frame:4.3`) refers to `ellipsoidLem`. That label was defined by text this entry removes and is now defined by the new block ac8ca9745bed76c52 of `new:integrated-slab-containment`. Does the passage still hold, read with the new text in place of the old?

Old text of `ellipsoidLem`:

[REMOVED b0104]
\begin{lem}\label{ellipsoidLem}
Let $U\subset\RR^n$ be a convex set, let $H\subset\RR^n$ be a hyperplane, and let $s>0$, $t\in(0,1]$. Suppose that $|U\cap N_s(H)|= t |U|$. Then $U\subset N_{K_n s/t}(H)$, where $K_n$ depends only on $n$.
\end{lem}

New text of `ellipsoidLem`:

[NEW ac8ca9745bed76c52]
\label{integratedSlabOverlap}
Let $H$ be a hyperplane in $\RR^n$, let $s>0$, and let $\mathcal V$ be a finite family of bounded convex bodies of positive volume with nonnegative weights $w_V$. Either take $a_V=|V\cap N_s(H)|/|V|$, or take coefficients $a_V\in[0,1]$ such that $a_V\geq t>0$ implies $V\subset N_{Cs/t}(H)$ for some fixed $C\geq1$. \label{ellipsoidLem} The overlap coefficients satisfy this containment with $C=C_n$. Suppose that $\sum_{V\subset N_u(H)}w_V\leq D u$ for every $u\geq s$, and write $M=\sum_V w_V$. If $M>0$, then
\[
\sum_{V\in\mathcal V}w_Va_V\lesssim_{n,C} Ds\big(1+\log_+(M/(Ds))\big),
\]
where $\log_+(x)=\max(0,\log x)$ for $x>0$. In the overlap case the implicit constant depends only on $n$. The sum is zero when $M=0$.

Kept passage:

[b0107]
Combining Lemma \ref{ellipsoidLem} with a Cordoba-style $L^2$ argument, we obtain the following.


### O-ref:findingSlabsLem@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `findingSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ab43313bdd5dbda8c of `new:isolated-slab-selection`. Does the passage still hold, read with the new text in place of the old?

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

[NEW ab43313bdd5dbda8c]
\label{findingSlabsLem}
Let $\mathcal U$ be a finite nonempty family of closed convex bodies in $B(0,1)\subset\RR^n$, of volumes at least $v>0$, with shadings of density at least $\lambda>0$. Fix $A\geq10$ and write $L=1+\log(2+\#\mathcal U/v)$. There exist slabs $N_{s_i}(H_i)$, $0<s_i\leq1$, and disjoint nonempty groups $\mathcal U_i$ of members contained in their respective slabs, with refined shadings of density at least $\lambda/2$. The shadings from distinct groups have disjoint unions, and each retained body belongs to no other output slab enlarged to $N_{As_i}(H_i)$. The total retained volume is $\gtrsim_{n,A}\lambda L^{-2}\sum_U|U|$. Let $E_i$ have center the projection of $0$ onto $H_i$ and semiaxes $4s_i$ normal to $H_i$ and $4$ in the other directions. Then $E_i$ contains its group and $\FS(\mathcal U_i^{E_i})\lesssim_n s_i^{-1}$. In the normalization by $E_i$, the fraction of the group volume contributed by members contained in any infinite slab of half-width $u$ is $\lesssim_n u/s_i$.

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:slabWolffFactoring@b0115

The kept passage below (block b0115 of `frame:4.3`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.


### O-ref:factoringConvexSetsProp@b0137

The kept passage below (block b0137 of `frame:5`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.


### O-ref:factoringConvexSetsProp@b0138

The kept passage below (block b0138 of `aLLbProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0188 of `frame:5.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.


### O-ref:factoringConvexSetsProp@b0291

The kept passage below (block b0291 of `tubeTricotProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0291]
Next we apply  Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_{\delta_i}}$; the output of Proposition \ref{factoringConvexSetsProp} is a $\approx 1$ refinement of $\tubes^{T_{\delta_i}}$ (this induces a $\approx 1$ refinement of $\tubes$ and all sets $\tubes_{\delta_j}$ for $j>i$; observe that \eqref{cardTubesTDeltaI} remains true after this refinement; to simplify notation, we still use $\tubes_{\delta_i}$ and $\tubes$ to denote these refinement) and a set $\mathcal{W}$ of convex subsets of $\RR^3$.  If $|W|\geq\delta^{\zeta_1/2}$, then $\CFC(\tubes^{T_{\delta_i}})\leq\delta^{-\zeta_1/2}$. In this case, we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 1}. If $|W|<\delta^{\zeta_1/2}$, then we say we say $\tubes^{T_{\delta_i}}$ is of \emph{Type 2}.


### O-ref:factoringConvexSetsProp@b0295

The kept passage below (block b0295 of `tubeTricotProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0295]
\noindent{\bf Step 2.}
Suppose that $\tubes$ fails some stage $i\geq 1$. After pigeonholing and replacing $\tubes_{\delta_i}$ and $\tubes$ by a $\approx_\delta 1$ refinement, we may suppose that there exists $\delta\leq a\leq b\leq 1$ so that for each $T_{\delta_i}\in\tubes_{\delta_i}$, the output of Proposition \ref{factoringConvexSetsProp} applied to $\tubes^{T_{\delta_i}}$ consists of a set $\mathcal{W}_{T_{\delta_i}}$ of $\frac{a}{\delta_i}\times \frac{b}{\delta_i}\times 1$ prisms that forms a $\approx_\delta 1$ balanced cover of $\tubes^{T_{\delta_i}}$, and factors $\tubes^{T_{\delta_i}}$ from above (resp.~below) with respect to the Katz-Tao Convex Wolff Axioms (resp.~Frostman Convex Wolff Axioms) with error $\lessapprox_\delta 1$.


### O-ref:factoringConvexSetsProp@b0313

The kept passage below (block b0313 of `tubeTricotProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0313]
We will verify this claim as follows. Suppose that \eqref{goodFrostmanBoundTauInsideRho} fails.
Applying Proposition \ref{factoringConvexSetsProp} to each set $\tubes^{T_\rho}$ and then undoing the scaling $\phi_{T_\rho}$, we obtain a refinement of $\tubes[T_\rho]$ (abusing notation, we will continue to call this set $\tubes[T_\rho]$), and a set $\mathcal{U}_{T_\rho}$ of $s\times t\times 1$ prisms contained in $T_\rho$ (so in particular $t\leq\rho$) that factors $\tubes[T_\rho]$ from below with respect to the Frostman Convex Wolff axioms with error $\lessapprox_\delta 1$ and each $T\in \tubes[T_{\rho}]$ is contained in $\lessapprox_{\delta} 1$ sets $U\in \mathcal{U}_{T_{\rho}}$.


### O-ref:factoringConvexSetsProp@b0315

The kept passage below (block b0315 of `tubeTricotProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0315]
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


### O-ref:factoringConvexSetsProp@b0278

The kept passage below (block b0278 of `weakerPropEquivDE`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0278]
\noindent{\bf Step 4.}
It remains to consider the case where every subset $\tubes'\subset\tubes$ with $\#\tubes'\geq \delta^{\eta}(\#\tubes)$ satisfies $\CFC(\tubes')>\delta^{-\zeta_4}$. Apply Proposition \ref{factoringConvexSetsProp} (factoring a collection of convex sets) to $\tubes$, and denote the output by $\tubes'$ and $\mathcal{W}$. Then Item ii) of Proposition~\ref{factoringConvexSetsProp} implies $\#\tubes[W]\approx_{\delta} \CKT(\tubes') \frac{|W|}{|T|}$. Since $\#\tubes'\geq\delta^{\eta}(\#\tubes)$, we have $\CFC(\tubes')>\delta^{-\zeta_4}$. We also have $\CFC(\tubes^{\prime W})\lessapprox_\delta 1$ for each $W\in\mathcal{W}$, from which it follows that $|W|\lessapprox_\delta \delta^{\zeta_4}$ (recall that the sets $W\in\mathcal{W}$ are congruent, and thus they all have identical volume).


### O-ref:slabWolffFactoring@b0369

The kept passage below (block b0369 of `frame:7.2`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.


### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block a3ef910f002c18f0e of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}

New text of `boundSvsT`:

[NEW a3ef910f002c18f0e]
Otherwise let $\eps_1=\eps\boldsymbol{\beta}/1600$. In this case \begin{equation}\label{boundSvsT}s/t\lesssim s_0\leq\delta^{\eps/400}.\end{equation} Write $\mathcal W$ for the retained physical ellipsoids. Regularize the retained fine shadings at constant mass cost as in Lemma \ref{everySetHasARegularShadingLem}, calling the result $Y_3$ on $\tubes_3$. Then discard in each parent points where the retained positive count is less than $\delta^{4\eta}$ times the original count, obtaining $Y_4$ on $\tubes_4=\tubes_3$. The loss is $o(1)$ of the retained global incidence mass, since the mass after the slab selection was $\gtrapprox_\delta\delta^{3\eta}$ of the original. At a surviving point the incident tubes in a parent belong to a common assigned ellipsoid. The original relative broadness and bounded parallel multiplicity imply that any cap of radius $\delta^{6\eta/\boldsymbol{\beta}}\rho$ counts $O(\delta^{5\eta})$ times the original population there. This cap radius exceeds $\delta$ for small $\delta$, since $s\gtrsim\delta$ and $s_0<\delta^{\eps/5}$. Thus every surviving direction has a second at distance $\gtrsim\delta^{2\eps_1/\boldsymbol{\beta}}\rho$ for $6\eta<2\eps_1$.

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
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


### O-ref:factoringConvexSetsProp@b0527

The kept passage below (block b0527 of `WiderGrainsSmallCKT`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,


### O-ref:slabWolffFactoring@b0541

The kept passage below (block b0541 of `WiderGrainsSmallCKT`) refers to `slabWolffFactoring`. That label was defined by text this entry removes and is now defined by the new block a7bcf467c1a14c7bc of `new:isolated-slab-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `slabWolffFactoring`: printed under the first obligation for this label.)

Kept passage:

[b0541]
\noindent{\bf Step 6.}
We would like to apply the estimate $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$  to each set $(\tilde\tubes^{T_\tau},\tilde Y^{T_\tau})_{\rho/\tau}$. However, we do not currently have a good estimate for $\FS(\tilde\tubes^{T_\tau})$. To fix this problem, apply Proposition \ref{slabWolffFactoring} (factoring convex sets with respect to the Frostman Slab Wolff Axioms) to each set $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, with $\eps_2$ in place of $\eps$. We can do so, provided $\eps_1$ and $\eta$ is selected sufficiently small compared to $\eps_2$. This gives us a $\gtrapprox_\delta \delta^{\eps_2}$ refinement $(\tilde\tubes'[T_\tau], \tilde Y')_\rho$ of $(\tilde\tubes[T_\tau],\tilde Y)_\rho$, and a family of convex subsets of $T_\tau$, which we denote by $\mathcal{V}_{T_\tau}$, that factors $\tilde\tubes'[T_\tau]$ from below with respect to the Frostman Slab Wolff Axioms with error $\delta^{-\eps_2}$. In addition,
\begin{equation}\label{disjointSetsV}
\textrm{the sets}\ \bigcup_{\tilde T\in\tilde\tubes'[V]}\tilde Y'(\tilde T), \quad V \in\mathcal{V}_{T_\tau}\quad \textrm{are disjoint}.
\end{equation}


### O-ref:factoringConvexSetsProp@b0602

The kept passage below (block b0602 of `refinedInductionOnScaleProp`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0602]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tubes_\rho$. We obtain a $\approx_\rho 1$ refinement of $\tubes_\rho$, which in turn induces a $\approx_\rho 1$ refinement of $(\tubes_1,Y_1)_\delta$ (abusing notation, we will continue to refer to these objects as $\tubes_\rho$ and $(\tubes_1,Y_1)_\delta$) and a collection $\mathcal{Z}$ of congruent convex sets that factors $\tubes_\rho$ from above with respect to the Katz-Tao Convex Wolff Axioms and from below with respect to the Frostman Convex Wolff Axioms, both with error $\lessapprox_\rho 1$. Furthermore,
	\begin{equation}\label{lotsOfUinWAppliedToTRho}
		\#\tubes_\rho[Z]\gtrapprox_\rho \CKT(\tubes_\rho)|Z||T_\rho|^{-1}\quad\textrm{for each}\ Z\in\mathcal{Z}.
	\end{equation}


## Text the new blocks refer to

`FrostmanWolffInheritedUpwardsDownwards` is defined in block b0070 of `frame:4.1` (Section 4.1), fixed:

[b0070]
\begin{rem}\label{FrostmanWolffInheritedUpwardsDownwards}$\phantom{1}$\\
(A) The Frostman Wolff constant is ``inherited upwards'' by covers. More precisely, if $\mathcal{U}$ and $\mathcal{W}$ are collections of convex subsets of $\RR^n$, and if $\mathcal{W}$ is a $K$-balanced cover of $\mathcal{U}$, then
\begin{equation}\label{FrostmanWolffInheritedUpwardsEqn}
\CFC(\mathcal{W})\lesssim K \CFC(\mathcal{U})\quad\textrm{and}\quad \FS(\mathcal{W})\lesssim K \FS(\mathcal{U}).
\end{equation}

\medskip
\noindent (B)
The Katz-Tao Wolff constant is ``inherited downwards'' by covers. More precisely, if $\mathcal{U}$ is a collection of convex subsets of $\RR^n$, and if $W$ is a convex subset of $\RR^n$, then
\begin{equation}
\CKT(\mathcal{U}^W) = \CKT(\mathcal{U}[W]) \leq \CKT(\mathcal{U}).
\end{equation}

\medskip
\noindent (C) The Frostman Slab Wolff Constant is ``sub-multiplicative'' with respect to covers. More precisely, if $\mathcal{U}\prec\mathcal{V}$ are collections of convex subsets of a convex set $W\subset \RR^n$, then in some situations we have that $\FS(\mathcal{U}^W)$ is controlled by $\max_{V\in\mathcal{V}}\FS(\mathcal{U}^V)\FS(\mathcal{V}^W)$. In certain special cases, the same is true for the Katz-Tao Convex Wolff Constant.  See Section \ref{frostmanSlabTransitiveUnderCoversSec} for a precise statement.
\end{rem}

`everySetHasARegularShadingLem` is defined in block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9), statement:

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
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
