# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Convex factoring with disjoint assigned incidences
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 5db7398d66b728fa500218a8f8e6245b7c6a9dba679846f8b29c14edb2572f7c (depth 1), 4621 lines, 86 pages
- resulting state: 2e956d6d3227d80c95d255767c8b38a15dd90acc09c8fd61e106af917e1a72c5 (depth 2), 4528 lines, 84 pages
- cut: 93 lines (an entry must cut at least 54, one page)
- obligations: 12

## Operations

### Operation 1: remove `factoringConvexSetsProp` (Proposition 4.6)

Submitter's reason (a hint, never evidence): Replace the construction with a density stabilization by successive large subfamilies and use random isolation and prune a graph of assigned edges. Preserve the original constant in dimension three, the dimension of every application.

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


### Operation 2: add `new:assigned-convex-factoring` (Proposition N2.1)

Submitter's reason (a hint, never evidence): Disjoint assignments control all packing tests directly. Random isolation yields a genuine partition, and the graph step uses just one edge per input body. For other dimensions the displayed constant also accounts for the full range of ellipsoid shapes.

New proposition, label `factoringConvexSetsProp`, printed as Proposition N2.1.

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

[NEW a93df0ac8ebfc576c]
Henceforth $N\geq2$. Put $D=\exp(2\sqrt{\log(2N)})$. Starting with $\mathcal U$, replace the current family by any subfamily of at least half its size whose Katz--Tao constant is less than $D^{-1}$ times the current constant, as long as such a choice exists. Since the constant starts at most $N$ and is at least one for a nonempty family, the process uses at most $\log N/\log D$ replacements. Thus its final family $\mathcal V$ has size at least $N2^{-\log N/\log D}$. Write $m=\CKT(\mathcal V)$. Every subfamily of $\mathcal V$ of size at least $\#\mathcal V/2$ has Katz--Tao constant at least $m/D$.

[NEW aed95a6ba48df73f5]
While at least half of $\mathcal V$ remains, choose a convex set maximizing the Katz--Tao ratio for the remaining family, and assign to it all remaining members that it contains. Remove the assigned members from the remaining family. The maximizing set can be taken to be the closed convex hull of the members it contains. The possible closed hulls form a finite family. Passing to such a hull preserves containment and can only decrease the test volume, since the boundary of a full-dimensional convex set has measure zero. The chosen sets lie in the closed unit ball and the disjoint assigned families together have size at least $\#\mathcal V/2$.

[NEW a6eb827293a156257]
For each chosen set, dilate its inscribed John ellipsoid about its center by the factor $n$. The resulting ellipsoid contains the chosen set by John's theorem and has volume at most $n^n$ times that of the set. Its semiaxes lie between $\delta$ and $n$, since it contains a ball of radius $\delta$ and the inscribed ellipsoid lies in $B^n$. Classify the sorted semiaxes into dyadic intervals starting at $\delta$. There are at most $P=(1+\lceil\log_2(n/\delta)\rceil)^n$ classes, so one class accounts for at least $\#\mathcal V/(2P)$ assigned members. Enclose the ellipsoids of this class in boxes, taking half-side lengths equal to the upper endpoints of the corresponding dyadic intervals. This increases volume by a factor at most $4^n/|B^n|$. Let $w$ be the common volume of these boxes and put $A=(4n)^nD/|B^n|$. Each chosen hull has at least $m/(Dv)$ times its volume in assigned members, by the stabilized lower bound for the remaining family. Thus each box has at least $mw/(Av)$ assigned members. If boxes coincide, merge their disjoint assigned families. Denote the collection of distinct boxes by $\mathcal W_0$ and the union of their assigned families by $\mathcal V_0$. Each box contains at most $mw/v$ members of $\mathcal V$, so the total number of incidences between $\mathcal V_0$ and $\mathcal W_0$ is at most $A\#\mathcal V_0$.

[NEW ab918280dbbbf7602]
Delete each member of $\mathcal V_0$ contained in more than $2A$ boxes. At least half of $\mathcal V_0$ remains. Sample the boxes in $\mathcal W_0$ independently with probability $p=1/(4A)$, and retain a remaining member if its assigned box is sampled and no other sampled box contains it. Given that its assigned box is sampled, the union bound gives probability at least $1-2Ap=1/2$ that no other sampled box contains it. If $R$ and $S$ denote the numbers of retained members and sampled boxes, respectively, then $\mathbb E R\geq p\#\mathcal V_0/4$ and $\mathbb E S=p\#\mathcal W_0$. With $h=mw/(8Av)$, the inequality $\#\mathcal V_0\geq 8h\#\mathcal W_0$ gives $\mathbb E(R-hS)\geq p\#\mathcal V_0/8$. Fix a realization with at least that value, so $R\geq p\#\mathcal V_0/8$ and $R/S\geq h$. Form the bipartite graph with these members and sampled boxes, with one assigned edge per member. Lemma \ref{graphRefinementLemma} retains at least $R/2$ edges and every retained box has degree at least $R/(4S)\geq h/4$. Let $\mathcal W$ be the retained boxes and let $\mathcal U'$ be the endpoints of the retained edges on the member side.

[NEW af26e8c0e8a172af6]
The sampling rule gives a partitioning cover and each $W\in\mathcal W$ contains between $mw/(32Av)$ and $mw/v$ members of $\mathcal U'$. These bounds give the required balance and \eqref{lotsOfUinW}, since $\CKT(\mathcal U')\leq m$. For any convex test set $V$, the surviving assigned families for $W\subset V$ are disjoint and contained in $V$. Their combined size is at most $m|V|/v$, so $\#\mathcal W[V]\leq 32A|V|/w$. Also for each $W$ and each convex $V\subset W$, $\#\mathcal U'[V]\leq m|V|/v\leq 32A(|V|/w)\#\mathcal U'[W]$. Intersecting any convex test set with $W$ first and applying $\phi_W$ shows that $\CFC((\mathcal U')^W)\leq 32A/|W^W|\leq 32A n^n/|B^n|$ by John's theorem.

[NEW a3a37c78d46422997]
Finally $\#\mathcal U'\geq N2^{-\log N/\log D}/(128AP)$. It suffices that $K$ dominate $32A\max(1,n^n/|B^n|)$ and $128AP2^{\log N/\log D}$. For $n\ne3$ this follows from $|B^n|\geq(2/\sqrt n)^n$ by inscribing a cube and $2^{\log N/\log D}\leq D$. For $n=3$, $|B^3|>1$ and thus $A\leq 1728D$. With $L=\log(\delta^{-1}N)\geq\log 2$ we have $\log D\leq 2\sqrt L+2$ and $P\leq64(1+L)^3$. Both bounds are at most $128\cdot1728\cdot64\exp(4+10\sqrt L)\leq100^3\exp(100\sqrt L)$, using $\log(1+L)\leq2\sqrt L$.


## Obligations

### O-proof:new:assigned-convex-factoring

Is the proof of the new unit `new:assigned-convex-factoring` (operation above) a complete and correct proof of its statement?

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


### O-ref:factoringConvexSetsProp@b0527

The kept passage below (block b0527 of `WiderGrainsSmallCKT`) refers to `factoringConvexSetsProp`. That label was defined by text this entry removes and is now defined by the new block a2f91e824c32cd24d of `new:assigned-convex-factoring`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `factoringConvexSetsProp`: printed under the first obligation for this label.)

Kept passage:

[b0527]
Apply Proposition \ref{factoringConvexSetsProp} (factoring convex sets) to $\tilde\tubes_Z$. We obtain a number $m\geq 1$; a $\approx_\delta 1$ refinement $\tilde\tubes_Z'$ of $\tilde\tubes_Z$, and a partitioning cover $\mathcal{W}_Z$ of $\tilde\tubes_Z'$ consisting of congruent prisms; we shall denote the dimensions of these prisms by $s\times t\times 1$ (since each prism contains at least one tube, we know that the longest dimension is $\sim 1$). We have that $\mathcal{W}_Z$ factors $\tilde\tubes_Z'$ from below with respect to the Frostman Convex Wolff Axioms, and from above with respect to the Katz-Tao Convex Wolff Axioms, both with error $\lessapprox_\delta 1$. Finally,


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

`graphRefinementLemma` is defined in block b0079 of `graphRefinementLemma` (Lemma 4.7), statement:

[b0079]
\begin{lem}\label{graphRefinementLemma}
Let $G = (A\sqcup B, E)$ be a bipartite graph. Then there is a sub-graph $G'=(A'\sqcup B', E')$ so that $\#E'\geq \#E/2$; each vertex in $A'$ has degree at least $\frac{\#E}{4\#A}$; and each vertex in $B'$ has degree at least $\frac{\#E}{4\#B}$.
\end{lem}
