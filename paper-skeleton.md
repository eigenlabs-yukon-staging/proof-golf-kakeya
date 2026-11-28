# The fixed text of the paper

Protected. Every block of the paper that an entry cannot change: definitions, notation, conventions, remarks and the text between results (arXiv 2502.17655, the part that proves Theorem 1.1). Results appear as one-line stubs; their statements and proofs are in `checkers/paper-*.json`, and the review packet prints the ones an entry touches or cites. Figures are left out. Macros: \CC = \mathbb{C}, \CFC = C_{\scriptscriptstyle{F\textrm{-}CW}}, \CKT = C_{\scriptscriptstyle{KT\textrm{-}CW}}, \FS = C_{\scriptscriptstyle{F\textrm{-}SW}}, \QQ = \mathbb{Q}, \RR = \mathbb{R}, \TcE = \tilde{\mathcal{E}}, \ZZ = \mathbb{Z}, \cD = \mathcal{D}, \cE = \mathcal{E}, \cF = \mathcal{F}, \diam = \mathrm{diam}, \dim = \mathrm{dim}\,, \dir = \mathrm{dir}, \dist = \mathrm{dist}, \eps = \varepsilon, \poly = \operatorname{Poly}, \supp = \operatorname{supp}, \tubes = \mathbb{T}.

[b0000]
\section{Introduction}\label{introductionSection}

[b0001]
A Kakeya set is a compact subset of $\RR^n$ that contains a unit line segment pointing in every direction. The Kakeya set conjecture asserts that every Kakeya set in $\RR^n$ has Minkowski and Hausdorff dimension $n$. This conjecture was proved by Davies \cite{Dav71} when $n=2$, and is open in three and higher dimensions. See \cite{KT02,Wol96} for an introduction to the Kakeya conjecture and a survey of historical progress on the problem. See \cite{HRZ22, KLT00, KT02b, KaZa19, KaZa21, Wol95, Za21} for current progress towards the conjecture in three and higher dimensions.

[b0002]
The purpose of this paper is to obtain lower bounds on the volume of unions of $\delta$-tubes (i.e.~the $\delta$ neighbourhoods of unit line segments) in $\RR^3$ that satisfy certain non-clustering conditions. As a consequence, we resolve the Kakeya set conjecture in three dimensions.

[b0004]
Theorem \ref{kakeyaSetThm} is a corollary of the following slightly more technical result.

[b0006]
The Kakeya maximal function conjecture asserts that for each $\eps>0$, Inequality \eqref{maximalFnBdpLamba} is true for $K=3$. The Kakeya maximal function conjecture in $\RR^2$ was proved by Cordoba \cite{Cor77}. While we do not resolve the Kakeya maximal function conjecture in $\RR^3$, the weaker statement given in Theorem \ref{maximalFnBdpThm} is nonetheless sufficient to obtain Theorem \ref{kakeyaSetThm}.

[b0007]
The hypothesis that each $a\times b\times 2$ rectangular prism contains at most $100ab\delta^{-2}$ tubes from $\tubes$ is a type of non-clustering condition. A close variant of this hypothesis was first introduced by Wolff in \cite{Wol95}, and sets of tubes that satisfy this hypothesis are said to satisfy the Wolff axioms.

[result `kakeyaSetThm`: Theorem 1.1, 0 proof blocks]

[result `maximalFnBdpThm`: Theorem 1.2, 0 proof blocks]

[b0008]
\subsection{Theorem \ref{maximalFnBdpThm} and multi-scale analysis}\label{inductionOnScaleSection}

[b0009]
In \cite{WZ22, WZ23}, the authors showed that Theorem \ref{maximalFnBdpThm} is true when the set $\tubes$ has a property called stickiness (see Figure \ref{stickyVsWellSeparated} (left)). Roughly speaking, $\tubes$ is \emph{sticky} if it satisfies the non-clustering condition from Theorem \ref{maximalFnBdpThm}; has cardinality roughly $\delta^{-2}$; and for every intermediate scale $\delta\leq\rho\leq 1$, the tubes in $\tubes$ can be covered by a set of $\rho$ tubes that satisfy the non-clustering condition from Theorem \ref{maximalFnBdpThm} with $\rho$ in place of $\delta$.

[b0010]
Unfortunately, not every set of tubes is sticky --- see Figure \ref{stickyVsWellSeparated} (right) for an example. The arrangement illustrated in Figure \ref{stickyVsWellSeparated} (right) is challenging to analyze, because the $\rho$ tubes intersect with large multiplicity (i.e.~many $\rho$ tubes pass through a typical point), but the arrangement of $\delta$ tubes inside each $\rho$ tube is sparse (i.e.~the union of $\delta$ tubes inside each $\rho$ tube only fill out a small fraction of that $\rho$ tube). To help us analyze this type of arrangement, in Section \ref{unionsConvexSetsSec} we will introduce two variants of the non-clustering hypothesis from Theorem \ref{maximalFnBdpThm}, and two variants of the volume estimate \eqref{maximalFnBdpLamba}.

[b0012]
\subsection{Unions of convex sets, and non-clustering}\label{unionsConvexSetsSec}

[b0013]
In what follows, we say a pair of sets $U,V\subset\RR^n$ are \emph{essentially distinct} if $|U\cap V|\leq\frac{1}{2}\max(|U|,|V|)$. $\tubes$ will denote a set of essentially distinct $\delta$-tubes contained in the unit ball in $\RR^3$, and $|T|$ will denote the volume of a $\delta$-tube, i.e. $|T|$ has size about $\delta^2$.

[b0014]
\begin{defn}\label{KatzTaoAndFrostmanTubesDefn}
Let $\tubes$ be a set of $\delta$-tubes in $\RR^3$. \\
(A) We define $\CKT(\tubes)$ to be the infimum of all $C>0$ such that
\[
\#\{T\in\tubes\colon T\subset W\} \leq C |W| |T|^{-1}\quad\textrm{for all convex sets}\ W\subset\RR^3.
\]
We say that $\tubes$ obeys the Katz-Tao Convex Wolff Axioms with error $\CKT(\tubes)$ .

\medskip

\noindent (B) We define $\FS(\tubes)$ to be the infimum of all $C>0$ such that
\[
\#\{T\in\tubes\colon T\subset W\} \leq C |W| (\#\tubes)\quad\textrm{for all slabs}\ W\subset\RR^3,
\]
where a ``slab'' is the intersection of the unit ball with the thickened neighbourhood of a (hyper) plane.  We say that $\tubes$ obeys the Frostman Slab Wolff Axioms with error $\FS(\tubes)$.
\end{defn}

[b0015]
\begin{rem}$\phantom{1}$\\
(A) A note on etymology. The terms ``Katz-Tao'' and ``Frostman'' refer to different types of non-concentration conditions; they are the analogues of the well-studied non-concentration conditions $|E \cap B|\leq (r/\delta)^2$ and $|E\cap B|\leq r^2|E|$, where $E\subset\RR^n$ is a $\delta$-separated set and $B$ is a ball of radius $r$. An arrangement of tubes arising from a Kakeya set, i.e.~a set of $\delta$-tubes with one tube pointing in each $\delta$-separated direction, obeys both the Katz-Tao Convex Wolff Axiom and Frostman Slab Wolff Axiom with error $\lesssim 1$. The terms ``convex'' and ``slab'' refer to the class of sets for which the non-clustering condition is imposed. The term ``Wolff axioms'' suggests that the above definition is an analogue of the Wolff axioms from \cite{Wol95}.

\medskip
\noindent (B) The above definitions are two special cases of a non-clustering condition (Definition \ref{KatzTaoAndFrostmanTubesDefn}$^\prime$) that will be defined in Section \ref{factorConvexSetsSec}. In Definition \ref{KatzTaoAndFrostmanTubesDefn}$^\prime$, both tubes and convex sets (resp.~slabs) are replaced by more general objects.

\medskip
\noindent (C) If $\tubes$ is non empty, then by taking $W$ to be a $\delta \times 1\times 1$-slab containing a tube of $\tubes$,  we can see $\FS(\tubes)\leq C$ implies  $\#\tubes \geq C^{-1} \delta^{-1}$.
\end{rem}

[b0016]
Next, we introduce two Kakeya-type volume estimates for unions of tubes in $\RR^3$. These are analogues of Inequality \eqref{maximalFnBdpLamba} that are carefully formulated to be amenable to induction on scale. In what follows, we use the notation $(\tubes,Y)_\delta$ to denote a collection $\tubes$ of essentially distinct $\delta$-tubes in $\RR^3$, and a \emph{shading} of these tubes, i.e.~for each $T\in\tubes$, $Y(T)$ is a subset of $T$. For $\lambda>0$, we say $(\tubes,Y)_\delta$ is $\lambda$ \emph{dense} if $\sum_{T\in\tubes}|Y(T)|\geq \lambda\sum_{T\in\tubes}|T|$.

[b0017]
\medskip

[b0018]
\begin{defn}\label{defnCDE}
Let $\sigma, \omega \geq 0$.
\begin{itemize}
\item We say that \emph{Assertion $\cD(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa ,\eta>0$ such that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense and obey the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error at most $\delta^{-\eta}$. Then
\begin{equation}\label{defnCDEqn}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\omega+\eps}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{equation}



\item  We say that \emph{Assertion $\cE(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa,\eta>0$ such that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense. Then
\begin{equation}\label{defnCEEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\omega+\eps}m^{-1}(\#\tubes)|T|\big(m^{-3/2}\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where  $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{itemize}
\end{defn}

[b0019]
\medskip

[b0020]
Let us examine the numerology in the estimates \eqref{defnCDEqn} and \eqref{defnCEEstimate}. First, in the special case $\sigma=\omega$, Assertion $\cD(\sigma,\sigma)$ yields the estimate
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\eps} (\#\tubes)^{-\sigma}\sum_{T\in\tubes}|T|,
\]
i.e.~it says that there are $\lesssim \delta^{-\eps}(\#\tubes)^{\sigma}$ tubes passing through a typical point of the union $\bigcup Y(T)$ (for general $\sigma$ and $\omega$, this quantity is about $\delta^{\sigma-\omega-\eps}(\#\tubes)^{\sigma}$). For $\sigma>0$ small, this means that the tubes in the union $\bigcup Y(T)$ are almost disjoint. In the arguments that follow, it will be helpful to consider situations where $\sigma$ and $\omega$ are not necessarily equal.

[b0021]
The shape of the estimate \eqref{defnCDEqn} is motivated in part by the following consideration. To begin our induction on scale argument, we would like to prove that $\cE(\sigma,0)$ holds for some $\sigma\in(0, 2/3]$. When $\sigma = 1/2$ and $\omega = 0$, Inequality \eqref{defnCDEqn} becomes the estimate
\[
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^{1/2+\eps}(\delta^2\#\tubes)^{1/2}.
\]
This is essentially Wolff's hairbrush bound from \cite{Wol95} (here we make use of the fact that $\tubes$ obeys the Frostman Slab Wolff Axioms with small error; see Appendix \ref{WolffHairbrushSec} for details).

[b0022]
\medskip

[b0023]
Assertion $\cD(\sigma,\omega)$ is a special case of Assertion $\cE(\sigma,\omega)$. We will explain the shape of the final bracketed term of Inequality \eqref{defnCEEstimate}. To understand the term $\ell$, it is helpful to consider the following scenario. Suppose we know that Assertion $\cD(\sigma,\omega)$ is true. Let $\delta < \rho < 1$, and let $\tubes$ be a set of $\delta$ tubes of cardinality $(\rho/\delta)^2$ that are contained inside a common $\rho$ tube, which we will denote by $T_\rho$. Suppose that the tubes in $\tubes$ obey the Katz-Tao Convex Wolff Axioms with error roughly 1. This implies that $\FS(\tubes)\sim\rho^{-1}$.

[b0024]
For $T\in\tubes$ (and hence $T\subset T_\rho$), we will write $T^{T_\rho}$ to denote the image of $T$ under the affine transformation that anisotropically  dilates $T_\rho$ by a factor of $\rho^{-1}$ in its two ``short'' directions, and translates the image to the unit ball. After this rescaling and translation, the tubes in $\tubes$ become $\delta/\rho$ tubes that satisfy the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms, both with error roughly 1. Applying Assertion $\cD(\sigma,\omega)$ to this rescaled collection of tubes, we obtain the volume bound
\[
\Big| \bigcup_{T\in\tubes}T^{T_\rho}\Big| \geq \kappa (\delta/\rho)^{\eps} (\#\tubes)|T^{T_\rho}|\big( (\#\tubes)|T^\rho|^{1/2}\big)^{-\sigma}.
\]
Undoing the anisotropic rescaling and translation (which distorted volumes by a factor of $\rho^2$) and noting that $|T^{T_\rho}|\sim\rho^2|T|$, we can rewrite this as
\[
\Big| \bigcup_{T\in\tubes}T\Big| \gtrsim \kappa \delta^{\eps} (\#\tubes)|T|\big(\ell (\#\tubes)|T|^{1/2}\big)^{-\sigma},\quad\textrm{where}\ \ell = \FS(\tubes) \sim \rho^{-1}.
\]

[b0025]
As a second justification for the term $\ell$, note that for every set $\tubes$ of $\delta$ tubes, we must always have $\FS(\tubes) (\#\tubes)|T|^{1/2}\geq 1$. This is because we can always select a slab $W$ of thickness $|T|^{1/2}$ that contains at least one tube from $\tubes$. This observation also explains the choice to write $|T|^{1/2}$ rather than $\delta$; any convex set $S\subset \RR^3$ of diameter 1 can be contained in a slab of thickness $|S|^{1/2}$. Later in the proof we will consider generalizations of Assertion $\cE(\sigma,\omega)$ in which tubes are replaced by more general families of convex sets.

[b0026]
\medskip

[b0027]
To understand the terms $m^{-1}$ and $m^{-3/2}$ in Inequality \eqref{defnCEEstimate}, it is helpful to consider the following scenario.  Suppose we know that Assertion $\cD(\sigma,\omega)$ is true. Let $\tubes$ be a set of $\delta$ tubes that obey the Frostman Slab Wolff Axioms with error roughly 1, and the Katz-Tao Convex Wolff Axioms with error $m>\!\!>1$. Let $\rho = m^{1/2}\delta$, and suppose that there exists a set $\tubes_\rho$ of $\rho$ tubes, each of which contains $m|T_\rho| |T|^{-1} = m^2$ tubes from $\tubes$. Observe that this is the maximum number of essentially distinct $\delta$ tubes that can fit inside a $\rho$ tube. In particular, the union of the $\delta$ tubes inside each $\rho$ tube fill out essentially all of the $\rho$ tube.
We have $\#\tubes_\rho = m^{-2}(\#\tubes) = m^{-1}(|T|/|T_\rho|)(\#\tubes)$, i.e. $(\#\tubes_\rho)|T_\rho| = m^{-1}(\#\tubes)|T|$. It is straightforward to compute that $\CKT(\tubes_\rho)\lesssim 1$. Applying Assertion $\cD(\sigma,\omega)$ and using the fact that the union of $\delta$ tubes inside each $\rho$ tube fill out most of the $\rho$ tube, we obtain the volume bound
\begin{align*}
	\Big|\bigcup_{T\in \tubes} T \Big| \sim \Big| \bigcup_{T_{\rho}\in \tubes_\rho} T_{\rho}\Big| & \geq  \kappa \rho^{\omega+\eps}  (\#\tubes_\rho) |T_{\rho}| \big( \#\tubes_\rho ) |T_{\rho}|^{1/2}\big)^{-\sigma} \\
	&=  \kappa \rho^{\omega+\eps}  m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma}.
\end{align*}

[b0028]
\subsection{From Assertions $\cD$ and $\cE$ to the Kakeya set conjecture}

[b0029]
Clearly $\cE(\sigma,\omega)\implies \cD(\sigma,\omega)$. In Section \ref{cEIffcDSec}, we will show that the reverse implication also holds:

[b0031]
As mentioned above, our proof uses induction on scale. In brief, if $\cE(\sigma,\omega)$ is true, then we will use this fact at many locations and scales to prove that $\cD(\sigma,\omega')$ is true for some $\omega'<\omega$ (observe that smaller values of $\omega$ are better). The precise statement is as follows.

[b0033]
Propositions \ref{equivDE} and \ref{improvingProp} lead to a self-improving property for $\cE(\sigma,\omega)$ (or equivalently, for $\cD(\sigma,\omega)$). Since the collections of tubes in the definitions of $\cE$ and $\cD$ are essentially distinct and are contained in the unit ball, we always have $\#\tubes\lesssim\delta^{-4}$, and thus we can ``trade'' an improvement in $\omega$ for an improvement in $\sigma$. In particular, Proposition \ref{improvingProp} tells us that $\cE(\sigma,\omega)\implies\cD(\sigma-g(\sigma,\omega)/4,\omega)$.

[b0034]
By applying Propositions \ref{equivDE} and \ref{improvingProp}, we can upgrade an initial estimate $\cD(\sigma,\omega)$ to the improved estimate $\cD(\sigma-g(\sigma,\omega)/4,\omega)$. We can then iterate this process. In order to begin the iteration, we must prove that $\cD(\sigma,\omega)$ is true for some $\omega>0$ and $0\leq\sigma\leq 2/3$. In \cite{Wol95}, Wolff proved that every Kakeya set in $\RR^n$ has Hausdorff dimension at least $\frac{n+2}{2}$. In Appendix \ref{WolffHairbrushSec}, we will use a similar argument to show that $\cD(1/2,0)$ is true:

[b0036]
Beginning with Proposition \ref{WolffHairbrush} and then iterating Propositions \ref{equivDE} and \ref{improvingProp}, we conclude the following.

[b0040]
\noindent The conclusion of Theorem  \ref{cDAndcEAreTrue} can be rephrased as follows

[b0042]
Theorem \ref{maximalFnBdpThm} is now a special case of Corollary \ref{maximalFnCor} --- the hypotheses of Theorem \ref{maximalFnBdpThm} ensure that $\CKT(\tubes)\leq 1000$.

[result `equivDE`: Proposition 1.6, 2 proof blocks]

[result `improvingProp`: Proposition 1.7, 1 proof blocks]

[result `WolffHairbrush`: Proposition 1.8, 2 proof blocks]

[result `cDAndcEAreTrue`: Theorem 1.9, 2 proof blocks]

[result `maximalFnCor`: Corollary 1.10, 0 proof blocks]

[b0043]
\section{Notation}\label{notationSection}

[b0044]
In the arguments that follow, $\delta>0$ will denote a small positive quantity. Overriding the (informal) notation from Sections \ref{introductionSection} and \ref{proofSketchSection}, we write $A(\delta)\lessapprox_\delta B(\delta)$ if for all $\eps>0$, there exists $K_\eps>0$ so that $A(\delta)\leq K_\eps \delta^{-\eps}B(\delta)$. If the role of $\delta$ is apparent from context, we will often write $A\lessapprox B$. For example if $K$ is a constant independent of $\delta$, then $\log(1/\delta)^K\lessapprox 1$. Similarly, $e^{\sqrt{\log 1/\delta}}\lessapprox 1$.

[b0045]
In some sections of the paper, it will ease notation to fix certain variables (for example the values of $\sigma$ and $\omega$ from Definition \ref{defnCDE}). In such cases, we will clearly state which variables are fixed, and use bold font throughout that section to denote these fixed variables, and also to denote quantities that depend only on fixed variables. For example we might define $\boldsymbol{\beta} = \boldsymbol{\sigma\omega/100}$.

[b0046]
\subsection{Convex sets and shadings}

[b0047]
In the introduction, we defined a $\delta$-tube to be the $\delta$ neighbourhood of a unit line segment. There are several other types of convex sets that will make frequent appearances in our arguments. A \emph{prism} is a rectangular prism in $\RR^n$ (usually $\RR^3$); we will denote the dimensions by $a\times b\times c\times\ldots,$ with the convention that $a\leq b\leq c\leq\ldots$. Informally, we say a prism in $\RR^3$ is ``flat'' if it has dimensions $a\times b\times c$ with $a<\!\!<b$, and we say it is ``square'' if $b$ and $c$ have comparable size. Finally, we will sometimes refer to the quantities $a$, $b$, and $c$ respectively as the ``thickness,'' ``width,'' and ``length'' of a prism.

[b0048]
Rather than working with rectangular prisms, it will sometimes be convenient to work with ellipsoids, or more general convex sets. This motivates the following definition, which generalizes the definition of $(\tubes,Y)_\delta$ from the introduction.

[b0049]
\begin{defn}
For $0<a\leq b\leq c$, we write $(\mathcal{P},Y)_{a\times b\times c}$ to denote the following pair: $\mathcal{P}$ is a set of essentially distinct convex subsets of $\RR^3$; for each $P\in\mathcal{P}$, the outer John ellipsoid of $P$ has axes of lengths comparable to $a,b,$ and $c$ respectively. $Y$ is a shading on $\mathcal{P}$, i.e. for each $P\in\mathcal{P}$, we have $Y(P)\subset P$.

For example, we could write $(\tubes,Y)_{\delta}$ as $(\tubes,Y)_{\delta\times\delta\times 1}$. Finally, we say $(\mathcal{P},Y)_{a\times b\times c}$ is $\lambda$ \emph{dense} if $\sum_{P\in\mathcal{P}}|Y(P)|\geq\lambda\sum_{P\in\mathcal{P}}|P|$.
\end{defn}

[b0050]
\begin{defn}
If $(\mathcal{P},Y)_{a\times b\times c}$ is a set of prisms and their associated shading and $x\in\RR^3,$ we define
\[
\mathcal{P}_Y(x)=\{P\in\mathcal{P}\colon x\in Y(P)\}.
\]
Similarly, if $\mathcal{P}$ is a set of prisms (or more generally, convex sets) and no shading is present, then we define $\mathcal{P}(x)=\{P\in\mathcal{P}\colon x\in P\}.$
\end{defn}

[b0051]
\begin{defn}
We say a pair $(\mathcal{P}',Y')_{a\times b\times c}$ is a $t$-refinement of $(\mathcal{P},Y)_{a\times b\times c}$ if $\mathcal{P}'\subset\mathcal{P}$; $Y'(P)\subset Y(P)$ for each $P\in\mathcal{P}'$, and $\sum_{P'\in\mathcal{P}'}|Y'(P')|\geq t \sum_{P\in\mathcal P}|Y(P)|$.  In practice, we will often have $t \approx_\delta 1$, in which case we will call it a $\approx_\delta 1$ refinement.
\end{defn}

[b0052]
\noindent Note that if $(\mathcal{P},Y)_{a\times b\times c}$ is $\lambda$ dense and $(\mathcal{P}',Y')_{a\times b\times c}$ is a $t$-refinement, then $\#\mathcal{P}'\geq \lambda t(\#\mathcal{P})$.

[b0053]
\begin{defn}
If $W\subset\RR^3$ is a convex set whose outer John ellipsoid $E$ has dimensions $a\times b\times c$, we write $\operatorname{dir}(W)\in \operatorname{Gr}(1; \RR^3)$ and $\Pi(W)\in \operatorname{Gr}(2; \RR^3)$ to denote the 1 and 2-dimensional subspaces of $\RR^3$ spanned by the primary and secondary axes of $E$. We have that $\operatorname{dir}(W)$ is meaningfully defined up to accuracy $b/c$, and $\Pi(W)$ is meaningfully defined up to accuracy $a/b$. For example, if $T$ is a $\delta$ tube, then $\dir(T)$ is meaningfully defined up to accuracy $\delta$, while $\Pi(T)$ is only meaningfully defined up to accuracy $1$ (i.e.~$\Pi(T)$ is not a meaningful quantity if $T$ is a $\delta$ tube).
\end{defn}

[b0054]
We will employ the following synecdoche notation: if $\mathcal{P}$ (resp.~$\tubes$, $\mathcal{W}$, etc.) is a collection of convex sets, each of the same volume, then we will use $|P|$ (resp.~$|T|$, $|W|$, etc) to denote the volume of one of these convex sets. In practice, we will abuse notation slightly and continue to employ this notation if the sets in $\mathcal{P}$ have comparable (but not necessarily identical) volume.

[b0055]
\begin{defn}\label{defnPhiW}
Let $W\subset\RR^n$ be a convex set. We define $\phi_W\colon\RR^n\to\RR^n$ to be an affine-linear transformation that maps the outer John ellipsoid of $W$ to the unit ball. For concreteness, if $v_1,\ldots,v_n$ are the axes of the John Ellipsoid, with lengths $\ell_1\leq\ldots\leq \ell_n$, then we select $\phi_W$ so that the $j$-th axis of the John Ellipsoid is mapped to the $x_j$ axis in $\RR^n$. If two more more axes have the same length, then we pick an ordering arbitrarily.

If $U\subset\RR^n$, we define $U^W = \phi_W(U)$. In particular, if $U$ is a convex subset of $W$ then $U^W$ is a convex subset of the unit ball, and $|U^W|\sim |U|/|W|$. This is compatible with our earlier definition of $T^{T_\rho}$ from \eqref{tubesTRhoDefn}.
\end{defn}

[b0056]
\begin{defn}
Let $\mathcal{U}$ be a collection of convex subsets of $\RR^n$ and let $W$ be a convex subset of $\RR^n$. We define
\[
\mathcal{U}[W] = \{U\in\mathcal{U}\colon U\subset W\},
\]
and
\[
\mathcal{U}^W = \{U^W\colon U \in \mathcal{U}[W]\}.
\]

If $Y$ is a shading on $\mathcal{U}$, we will use $Y^W$ to denote the corresponding shading on $\mathcal{U}^W$, i.e.~for each $U^W\in\mathcal{U}^W$, we define $Y^W(U^W)=\phi_W(Y(U))$.
\end{defn}

[b0057]
\begin{rem}
The expression $\mathcal{U}^W $ should not be confused with $\mathcal{U}_W$; the latter notation will be as follows: If $\mathcal{U}$ and $\mathcal{W}$ are sets of convex subsets of $\RR^n$, then $\mathcal{U}_W,\ W\in\mathcal{W}$ will be used to denote a set of subsets of $\mathcal{U}$ that are indexed by the elements of $\mathcal{W}$.
\end{rem}

[b0058]
\subsection{Table of notation}

[b0059]
To aid the reader, we will use certain notation conventions throughout this paper. For example, some symbols (such as $\sigma$ and $\omega$) will be reserved to always have the same meaning. For future reference, we record these notation conventions in the table below

[b0060]
\begin{center}

[b0061]
\begin{longtable}{ | m{2cm} | m{13cm}|  }
 \hline
{\bf Symbol} & {\bf Meaning}  \\
 \hline
 $\delta,\rho,\tau$ & These variables will denote scales. Typically $\delta\leq\rho\leq\tau$. \\
  \hline
 $a,b,c$ & These variables will denote scales; typically the dimensions of a prism.\\
  \hline
 $\theta$ & $\theta$ will denote an angle\\
\hline
$\eps,\eta,\zeta,\alpha$ & These variables will represent (typically small) exponents, i.e.~they will appear in the form $\delta^\eta$, $\rho^\eps$, etc.\\
\hline
$\kappa,K$ & These variables will represent (positive) multiplicative constants, i.e.~ $|\bigcup T|\geq\kappa\delta^{\eps}$ or $\CKT(\tubes)\leq K\delta^{-\eta}$. Typically $\kappa>0$ is small and $K>\!\!>1$ is large.\\
\hline
$\sigma,\omega$ & $\sigma$ and $\omega$ and their variants $\sigma',\tilde\sigma,$ etc.~will always be quantities related to the estimates $\cE(\sigma,\omega)$ and $\cD(\sigma,\omega)$. \\
\hline
 $\boldsymbol{\sigma}$, $\boldsymbol{\omega}$   & In Sections \ref{twoScaleGrainsSec} and \ref{moves123Sec}, we will fix values of $\sigma$ and $\omega$ that are kept constant throughout that section. We use bold symbols to denote these fixed numbers, and all subsequent quantities that depend (only) on them. \\
\hline
$T,P,G,S,\square$ & These variables will denote convex sets. Typically $T$ is a tube, $P$ and $G$ are prisms of dimensions $a\times b\times c$, $S$ is a slab, and $\square$ is a ``box'' of dimensions $a\times c\times c$. We use symbols $\tubes,\mathcal{P},\mathcal{G},\mathcal{S}$ to denote sets of such objects.\\
  \hline
 $\tubes',\tubes_1,\tilde\tubes$ & $\tubes'$ or $\tubes_1$ will denote a subset of $\tubes$. Similarly $\tubes_2$ will denote a subset of $\tubes_1$, etc. $\tilde\tubes$ will denote a new set of tubes that is related to $\tubes$, but not necessarily a subset (for example, $\tilde\tubes$ might consist of the 2-fold dilates of the tubes in $\tubes$).\\
 \hline
 $(\tubes',Y')_\delta$ & $(\tubes',Y')_\delta$ will denote a refinement of $(\tubes,Y)_\delta$. Similarly for $(\tubes_1,Y_1)_\delta$.\\
\hline
\end{longtable}

[b0062]
\end{center}

[b0063]
\section{Wolff Axioms and Factoring Convex Sets}\label{arrangementsConvexSetsSec}

[b0064]
\subsection{Definitions: Wolff axioms and covers}

[b0065]
\begin{defn}\label{defnOfCover}
Let $\mathcal{U},\mathcal{W}$ be collections of convex sets in $\RR^n$.
\begin{itemize}
\item[(A)] We say that $\mathcal{W}$ is a \emph{cover} of $\mathcal{U}$ (or $\mathcal{W}$ \emph{covers} $\mathcal{U}$) if $\bigcup_{W\in \mathcal{W}}\mathcal{U}[W]=\mathcal{U}$. We will denote this by $\mathcal{U} \prec \mathcal{W}$.
\item[(B)] We say that $\mathcal{W}$ is a $K$-\emph{almost partitioning cover} (resp.~partitioning cover) if it is a cover, and furthermore each $U\in\mathcal{U}$ is contained in at most $K$ sets (resp.~1 set) of the form $\mathcal{U}[W]$.
\item[(D)] We say that $\mathcal{W}$ is a $K$-balanced cover (resp.~balanced cover) if it is a cover, and furthermore the numbers $|W|^{-1}\sum_{U\in\mathcal{U}[W]}|U|$ are comparable for all $W\in\mathcal{W}$, up to a multiplicative factor of $K$ (resp.~2).
\end{itemize}
\end{defn}

[b0066]
\noindent The following is a mild generalization of Definition \ref{KatzTaoAndFrostmanTubesDefn}.

[b0067]
\begin{defnConvexPrime}
Let $\mathcal{U}$ and $\mathcal{W}$ be collections of convex subsets of $\RR^n$.\\
(A) We define the \emph{Katz-Tao Wolff constant of $\mathcal{U}$ with respect to $\mathcal{W}$} to be the infimum of all $C>0$ so that
\begin{equation}\label{defnKTWConst}
\sum_{U\in \mathcal{U}[W]}|U| \leq C |W|\quad\textrm{for all}\ W\in\mathcal{W}.
\end{equation}

\medskip

\noindent (B) We define the \emph{Frostman Wolff constant of $\mathcal{U}$ with respect to $\mathcal{W}$} to be the infimum of all $C>0$ so that
\begin{equation}\label{FWConst}
\sum_{U\in \mathcal{U}[W]}|U| \leq C |W|\sum_{U\in\mathcal{U}}|U|\quad\textrm{for all}\ W\in\mathcal{W}.
\end{equation}
\end{defnConvexPrime}

[b0068]
\begin{rem}\label{remarksFollowingConvexWolffDefn}$\phantom{1}$\\
(A) To ease notation, we define $\CKT(\mathcal{U})$ (resp.~$\CFC(\mathcal{U})$) to be the Katz-Tao (resp.~Frostman) Wolff constant of $\mathcal{U}$ associated to the set $\mathcal{W}$ of convex subsets of $\RR^n$. We define $\FS(\mathcal{U})$ to be the Frostman Wolff constant of $\mathcal{U}$ associated to the set $\mathcal{W}$ of slabs in $\RR^n$. Note that these definitions are compatible with those from Definition \ref{KatzTaoAndFrostmanTubesDefn}.

\medskip
\noindent (B) A set $\tubes$ of $\delta$-tubes obeys the Wolff axioms, in the sense of \cite{Wol95} (see Property $(*)$ on p655 and the preceding discussion) if the Katz-Tao Wolff constant of $\tubes$ is small with respect to the set $\mathcal{W}$ consisting of all rectangular prisms of dimensions $10\delta\times \rho\times\ldots\times\rho\times 2$, with $0<\delta\leq\rho\leq 2$.

\medskip
\noindent (C) For some arguments, it will be useful to consider an analogue of the above definitions where the quantity $|W|$ on the RHS of \eqref{defnKTWConst} is replaced by $|W\cap B(0,1)|/|B(0,1)|$, and similarly for \eqref{FWConst}. This leads to a quantity that transforms naturally under affine maps such as $\phi_W$ from Definition \ref{defnPhiW}.

\medskip

\noindent (D) Note that the above definitions continue to make sense if $\mathcal{U}$ is a multiset. This will be useful in Section \ref{factorizationArgSection}.

\medskip
\noindent  (E) If the set $\mathcal{U} \neq \emptyset $ consists of convex sets of the same size, then $\CFC(\mathcal{U})\leq C$ implies that $\#\mathcal{U} \geq C^{-1} |U|^{-1}$. To see this, take $W$ to be a convex set in $\mathcal{U}$. Then the LHS of \eqref{FWConst} equals to $|U|$ while the RHS of $\eqref{FWConst}$ equals to $C|U|^2 (\#\mathcal{U})$.  Roughly speaking, if $\CKT(\mathcal{U})$ is small, then $\mathcal{U}$ is ``sparse'', while if $\CFC(\mathcal{U})$ is small, then $\mathcal{U}$ is ``dense.''

\end{rem}

[b0069]
\medskip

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

[b0071]
\subsection{Factoring Convex Sets}\label{factorConvexSetsSec}

[b0072]
As we have observed in Remark \ref{FrostmanWolffInheritedUpwardsDownwards}, Frostman Wolff constants are inherited upwards, while Katz-Tao Wolff constants are inherited downwards. The following definition will help us exploit this observation when performing multi-scale analysis and induction on scale.

[b0073]
\begin{defn}\label{factoringDefn}
Let $\mathcal{U}$ and $\mathcal{W}$ be collections of convex subsets of $\RR^n$, and let $K>0$. \medskip

\noindent (A) We say that $\mathcal{W}$ \emph{factors} $\mathcal{U}$ \emph{from above with respect to the Katz-Tao (resp.~Frostman) Convex Wolff axioms with error} $K$ if $\mathcal{W}$ covers $\mathcal{U}$, and $\mathcal{W}$ satisfies the Katz-Tao (resp.~Frostman) Convex Wolff axioms with error $K$.

\medskip
\noindent(B) We say that $\mathcal{W}$ \emph{factors} $\mathcal{U}$ \emph{from below with respect to the Katz-Tao (resp.~Frostman) Convex Wolff axioms with error} $K$ if $\mathcal{W}$ covers $\mathcal{U}$, and for each $W\in\mathcal{W}$ the set  $\mathcal{U}^W$ satisfies the Katz-Tao (resp.~Frostman) Convex Wolff axioms with error $K$.

\medskip
\noindent(C) We say that $\mathcal{W}$ \emph{factors} $\mathcal{U}$ \emph{from above (resp.~below) with respect to the Katz-Tao (or Frostman) Slab Wolff axioms with error} $K$ if the natural analogue of (A) (resp.~(B)) holds, where the Convex Wolff axioms are replaced by Slab Wolff axioms.
\end{defn}

[b0074]
\begin{rem}
Definition \ref{factoringDefn} highlights a few special cases of a more general definition: If $\mathcal{U},$ $\mathcal{W},$ and $\mathcal{V}$ are collections of convex subsets of $\RR^n$, we can define what it means for $\mathcal{W}$ to factor $\mathcal{U}$ from above (or below) with respect to the Katz-Tao (or Frostman) Wolff axioms with respect to $\mathcal{V}$. Item (A) and (B) in Definition \ref{factoringDefn} correspond to the special case where $\mathcal{V}$ is the collection of convex sets in $\RR^n$, while Item (C) corresponds to the case where $\mathcal{V}$ is the collection of slabs in $\RR^n$.
\end{rem}

[b0075]
Definition \ref{KatzTaoAndFrostmanTubesDefn}$^\prime$ was carefully formulated to allow the following result, which says that for every collection $\mathcal{U}$ of convex subsets of $\RR^n$, there exists some $\mathcal{W}$ that factors $\mathcal{U}$ from below with respect to the Frostman Convex Wolff axioms, and from above with respect to the Katz-Tao Convex Wolff axioms, both with small error. The precise statement is as follows.

[b0078]
Our proof of Proposition \ref{factoringConvexSetsProp} will use the following ``iterated graph pruning'' lemma, which allows us to prune a bipartite graph and find an induced subgraph for which every vertex has many neighbours.

[b0080]
\noindent Lemma \ref{graphRefinementLemma} is proved via iteratively removing those vertices that have few neighbours. See e.g.~ \cite{DvGo15} for a proof.

[result `factoringConvexSetsProp`: Proposition 4.6, 19 proof blocks]

[result `graphRefinementLemma`: Lemma 4.7, 0 proof blocks]

[b0100]
\subsection{Convex Sets and the Frostman Slab Wolff Axioms}

[b0101]
The goal of this section is to prove that after a refinement, every collection of convex sets can be partitioned into non-interacting pieces, each of which (after an appropriate rescaling) satisfies the Frostman Slab Wolff axioms. The precise statement is as follows.

[b0103]
Proposition \ref{slabWolffFactoring} will rely on the following consequence of Brunn's theorem:

[b0107]
Combining Lemma \ref{ellipsoidLem} with a Cordoba-style $L^2$ argument, we obtain the following.

[b0115]
\medskip
\noindent Proposition \ref{slabWolffFactoring} follows from repeatedly applying Lemma \ref{findingSlabsLem}. We now turn to the details.

[result `slabWolffFactoring`: Proposition 4.8, 5 proof blocks]

[result `ellipsoidLem`: Lemma 4.9, 2 proof blocks]

[result `findingSlabsLem`: Lemma 4.10, 6 proof blocks]

[b0121]
\subsection{The Frostman Slab Wolff Axioms and Covers}\label{frostmanSlabTransitiveUnderCoversSec}

[b0122]
In this section we will state and prove a precise version of Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(C). We first consider the Frostman Slab Wolff Axioms.

[b0132]
Next we consider Remark \ref{FrostmanWolffInheritedUpwardsDownwards}(C) for the Katz-Tao Convex Wolff Axioms. We will restrict attention to the special case where the convex sets in question are tubes.

[result `frostmanSlabTransitiveUnderCovers`: Lemma 4.11, 8 proof blocks]

[result `KTWSubMultiplicativeTubes`: Lemma 4.12, 2 proof blocks]

[b0136]
\section{Factoring tubes into flat prisms}\label{factoringTubesSection}

[b0137]
In this section, we will explore what happens when Proposition \ref{factoringConvexSetsProp} is applied to a set $\tubes$ of $\delta$-tubes. Recall that Proposition \ref{factoringConvexSetsProp} outputs a refinement $\tubes'\subset\tubes$ and a set $\mathcal{W}$ of convex sets. If $\CFC(\tubes)=1$, then $\mathcal{W}=\{B(0,1)\}$. On the other hand, if $\CKT(\tubes)=1$, then $\mathcal{W}=\tubes$. If both $\CKT(\tubes)$ and $\CFC(\tubes)$ are large, then $\mathcal{W}$ will consist of a collection of convex sets, each of which are comparable to a rectangular prism of dimensions $a\times b\times 1,$ for some $\delta\leq a\leq b\leq 1$. The goal of this section is to explore the following theme: if the prisms in $\mathcal{W}$ are flat, in the sense that $a <\!\!<b$, then the union $\bigcup T$ will have larger volume than predicted by the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. The precise statement is as follows.

[b0139]
\noindent Note that \eqref{PropALLbPropConclusionBEstimate} agrees with \eqref{eq: 5.1} when $\CKT(\tubes)= (\#\tubes) |T|$, in which case both $\CFC(\tubes)$ and $\FS(\tubes)$ have size $\sim 1$.

[b0140]
In Section \ref{refinedInductionOnScaleSec} we will need the following mild generalization of Proposition \ref{aLLbProp}(A).

[b0142]
Proposition \ref{aLLbProp}(A) is the special case of Proposition \ref{PropALLbPropGen} where $\rho=\delta$ and $\tubes_\rho=\tubes$.

[b0143]
The main goal of Section \ref{factoringTubesSection} is to prove Propositions \ref{aLLbProp} and \ref{PropALLbPropGen}. A second goal is to introduce two cousins of the estimate $\cE(\sigma,\omega),$ and to show that these three estimates are equivalent. The first estimate is (formally) weaker: it is the special case of the estimate $\cE(\sigma,\omega)$ when $\ell$ has size about 1.

[b0144]
\begin{defn}\label{TCEDefn}
We say that \emph{Assertion $\TcE(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa,\eta>0$ such that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, and suppose $\FS(\tubes)\leq\delta^{-\eta}$. Then
\begin{equation}\label{TCEEstimate}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{\omega+\eps}m^{-1}(\#\tubes)|T|\big(m^{-3/2} (\#\tubes)|T|^{1/2}\big)^{-\sigma},
\end{equation}
where  $m = \CKT(\tubes)$.
\end{defn}

[b0145]
The second estimate is (formally) stronger: it is a generalization of the estimate $\cE(\sigma,\omega)$ where $\delta$-tubes are replaced by congruent convex sets of diameter 1.

[b0146]
\begin{defn}\label{defnF}
We say that \emph{Assertion $\cF(\sigma,\omega)$ is true} if the following holds:\\
For all $\eps>0$, there exists $\kappa,\eta>0$ such that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Then
\begin{equation}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
where
\begin{equation}\label{defnOfD}
m = \CKT(\mathcal{P}),\quad \ell = \FS(\mathcal{P}),\quad\textrm{and}\quad  D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\end{defn}

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

[b0148]
\begin{rem}\label{discussionOfDRemark}
If $\mathcal{P}$ is non-empty, then by selecting $\rho=a$ we see that the quantity $D = D(\mathcal{P})$ from \eqref{defnOfD} is always $\gtrsim 1$. In general, $D$ can be as large as $(b/a)^{1/2}$: when $\rho=b$, it is possible for about $(b/a)^3$ essentially distinct $a\times b\times 1$ prisms to fit inside the $b$ tube $N_b(P)$. If this happens, then the RHS of \eqref{defnOfD} becomes $\frac{ab}{b^2}(b/a)^{3/2}=(b/a)^{1/2}$. However, there are several important situations where we can guarantee that $D$ has size roughly 1. We describe three of these below.
\end{rem}

[b0149]
\noindent {\bf Situation 1.}
If $a=b$, then since the prisms in $\mathcal{P}$ are essentially distinct, we have $\#\mathcal{P}(N_a(P))\sim 1$ and hence $D\sim 1$. In particular, this means that $\cF(\sigma,\omega)\implies \cE(\sigma,\omega)$.

[b0150]
\noindent {\bf Situation 2.}
Suppose that for each $P\in\mathcal{P}$, we have $\CKT(\mathcal{P}[N_b(P)])\leq K,$ for some $K\geq 1$. This means that the Katz-Tao Convex Wolff constant of $\mathcal{P}$ might be large, but if we restrict attention to those prisms $\mathcal{P}'$ contained inside a tube of diameter $b$, then the Katz-Tao Convex Wolff constant of $\mathcal{P}'$ is small (this is the setup for Item (B) of Proposition \ref{aLLbProp}). Then for each $\rho\in[a,b]$ and $P\in\mathcal{P}$ we have
$
\#\mathcal{P}[N_\rho(P)]\lesssim K \frac{\rho\cdot b\cdot 1}{a\cdot b\cdot 1} =K\frac{\rho}{a},
$
and hence $D\lesssim K^{1/2}.$

[b0151]
\medskip

[b0152]
\noindent {\bf Situation 3.}
Let $\tubes$ be a set of essentially distinct $\delta$-tubes contained in a $s\times t\times 2$ prism $W$, with $0<s\leq t\leq 2$. Let $\mathcal{P} = \phi_W(\tubes)$. Then the sets in $\mathcal{P}$ are comparable to rectangular prisms of dimensions $a\times b\times 2$ with $a=\delta/t$ and $b = \delta/s$. Let us estimate the quantity $D=D(\mathcal{P})$ for this arrangement. For each $\rho\in[a,b]$ and each $P\in\mathcal{P}$, $\#\mathcal{P}[N_\rho(P)]$ counts the number of $\delta$-tubes from $\tubes$ contained inside a rectangular box of dimensions roughly $\delta\times (\delta \rho/a)\times 2$. Since the tubes in $\tubes$ are essentially distinct, at most $O\big(\big(\frac{(\delta \rho/a)}{\delta}\big)^2\big)=O\big(\rho^2/a^2\big)$ tubes from $\tubes$ can be contained in such a box, i.e. $D \lesssim \sup_{\rho\in[a,b]} \big(\frac{ab}{\rho b}\big)\big(\frac{\rho}{a}\big) = 1.$

[result `aLLbProp`: Proposition 5.1, 18 proof blocks]

[result `PropALLbPropGen`: Proposition 5.2, 5 proof blocks]

[b0153]
\subsection{A few frequently used Cordoba-type $L^2$ arguments}\label{frequentlyUsedCordoba}

[b0154]
In this section, we will explore several variants of the following argument: To show that a union $\bigcup_{P\in\mathcal{P}}P$ is large, it suffices to show that the quantity $\Vert \sum_{P\in\mathcal{P}}\chi_P\Vert_2^2 = \sum_{P,P'\in\tubes}|P\cap P'|$ is small, and then use Cauchy-Schwartz to conclude that
\[
\Big|\bigcup_{P\in\mathcal{P}}P\Big| \geq \Big(\sum_{P\in\mathcal P}|P|\Big)^2\ \Big/\ \Big\Vert \sum_{P\in\mathcal{P}}\chi_P\Big\Vert_2.
\]
This argument was used by Cordoba \cite{Cor77} to prove the Kakeya maximal function conjecture in $\RR^2$, so we will call this style of argument a ``Cordoba-type $L^2$ argument.''

[b0155]
\subsubsection{A volume estimate for slabs}

[b0156]
In this section we will use a Cordoba-type $L^2$ argument to estimate the volume of a union of slabs. The precise statement is as follows.

[b0159]
\noindent We will highlight a few instances where Lemma \ref{cordobaLem} will be helpful.
\begin{itemize}
	\item $(\mathcal{S},Y)$ is $\delta^{\eta}$ dense, and $\CFC(\mathcal{S})\lessapprox_\delta \delta^{-\eta}$. Then the RHS of \eqref{cordobaEstimate} is $\gtrapprox_\delta \delta^{3\eta}$.
	\item $\mathcal{R}$ is a set of $\delta\times 1$ rectangles inside a $\rho\times 2$ rectangle $W$: we will apply Lemma \ref{cordobaLem} to $\mathcal{R}^W$.
	\item $\tubes$ is a set of $\delta$-tubes inside a $100\delta\times b\times 1$ prism $W$: we will apply Lemma \ref{cordobaLem} to $\tubes^W$.
\end{itemize}

[b0160]
\subsubsection{Tangential vs transverse prism intersection}

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.

[b0162]
\begin{defn}\label{regularShading}
Let $W\subset\RR^n$, let $Y(W)\subset W$ be a shading, and let $\delta>0$. We say that the shading $Y(W)$ is \emph{regular} at scales $\geq\delta$ if for each $x\in Y(W)$ and each $r\in[\delta, 1]$, we have
\begin{equation}\label{regularShadingIneq}
|Y(W)\cap B(x,r)| \geq (100\log(1/\delta))^{-1} |Y(W)|\Big(\frac{|B(x,r)\cap W|}{|W|}\Big).
\end{equation}
If the quantity $\delta$ is apparent from context, then we will omit it and say that $Y(W)$ is regular.
\end{defn}

[b0163]
The next lemma says after a harmless refinement, every shading has a regular subshading. This is Lemma 2.7 from \cite{KWZ}; see also \cite[Lemma 2.3]{WZ23}.

[b0165]
The next result says that if a prism $P_0$ is incident to many prisms that intersect $P_0$ non-tangentially, then the union of these prisms fills out a thickened neighbourhood of $P_0$.

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.

[b0179]
\begin{defn}\label{thetaMinDefn}
Let $(\mathcal{P},Y)_{a\times b\times c}$ be a collection of prisms and their associated shading, and let $x\in\bigcup_{P\in\mathcal{P}}Y(P)$. We define
\[
\theta(x) = \frac{a}{b}+ \sup_{P,P'\in\mathcal{P}_Y(x)}\angle(\Pi(P),\Pi(P')),
\]
where $\mathcal{P}_Y(x) = \{P\in\mathcal{P}\colon x\in Y(P)\}$. We define
\[
\theta_{\operatorname{min}}=\inf \theta(x),
\]
where the infimum is taken over all $x\in\bigcup_{P\in\mathcal{P}}Y(P)$. Note that $\theta_{\operatorname{min}}$ depends on the pair $(\mathcal{P},Y)_{a\times b\times c}$. The choice of $\mathcal{P}$ and $Y$ will be apparent from context.
\end{defn}

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary

[result `cordobaLem`: Lemma 5.7, 1 proof blocks]

[result `everySetHasARegularShadingLem`: Lemma 5.9, 0 proof blocks]

[result `OnePrismWithTangentPlanes`: Lemma 5.10, 9 proof blocks]

[result `prismsWithTangentPlanes`: Corollary 5.13, 0 proof blocks]

[b0182]
\subsection{Assertions $\cF$, $\cE$, and $\TcE$ are equivalent}\label{tubesVsPrismsSubSec}

[b0183]
As noted in Remark \ref{discussionOfDRemark}, Situation 1, we have $\cF(\sigma,\omega)\implies \cE(\sigma,\omega)\implies \TcE(\sigma,\omega)$. In this section we will prove that the reverse implications hold. More precisely, we have the following.

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.

[b0186]
Informally, the argument is as follows. We will begin by describing three Moves, which we will then apply repeatedly. Note that these are \emph{not} the Moves described in Section \ref{twoScaleGrainsDecompIntro} --- those Moves will be described in Sections \ref{twoScaleGrainsSec} and \ref{moves123Sec}.

[b0187]
Since the tangent plane of a prism is constant along the entire prism, this means that the collection of prisms can be partitioned into smaller sub-collections $\mathcal{P}_1,\ldots,\mathcal{P}_N$, where for each index $i$, the normal vector of the tangent plane of each prism in $\mathcal{P}_i$ makes small angle with a fixed unit vector $v_i$. If $\mathcal{P}_i$ and $\mathcal{P}_j$ are two such sub-collections, then the corresponding sets $\bigcup_{P\in\mathcal{P}_i} P$ and $\bigcup_{P\in\mathcal{P}_j} P$ are mostly disjoint. We can cover the prisms in each set $\mathcal{P}_i$ by a set of slabs whose tangent planes have normal vector $v_i$. We then rescale and continue this process inside each slab. This is Move $\#1$.

[b0188]
Next, we can apply Proposition \ref{slabWolffFactoring} (factoring with respect to the Frostman Slab Wolff Axioms) to further break our collection of prisms into sub-collections, each of which satisfy the Frostman Slab Wolff Axioms with small error. This is Move $\#2$.

[b0189]
Finally we apply Lemma \ref{everySetHasARegularShadingLem} (every shading has a regular sub-shading). This is Move $\#3$.

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.

[b0192]
\begin{rem}\label{failureToBeCongrudentAfterRescaling}
Note that even though the prisms in $\mathcal{P}$ (resp.~$\mathcal{W}$) all have the same dimensions, it could happen that the prisms in $\mathcal{P}^W$ have differing dimensions --- see Figure \ref{nonCongruentImagesFig} for an example of this phenomena. Conclusion (C) (which is achieved by pigeonholing) ensures that this does not happen.
\end{rem}

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.

[result `EiffF`: Proposition 5.14, 23 proof blocks]

[result `isolatePrismsBroad`: Lemma 5.15, 1 proof blocks]

[b0219]
\subsection{Proof of Proposition \ref{aLLbProp}: Tubes that factor through flat boxes}

[b0239]
\subsection{Proof of Proposition \ref{PropALLbPropGen}: Factoring at two scales}

[b0245]
\subsection{Tubes organized into  to slabs}

[b0246]
We conclude this section by using the tools developed thus far to prove the following. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Suppose that for each $T\in\tubes$, there is a $\delta \times b\times 1$ slab $S\supset T$ that has large intersection with $\bigcup_{\tubes}Y(T)$. Then provided $\CKT(\tubes)$ is small, $\bigcup_{\tubes}Y(T)$ has larger volume than one would expect from the estimate $\cE(\sigma,\omega)$; the estimate becomes better as $\CKT(\tubes)$ becomes smaller and $b$ becomes larger. The precise statement is as follows.

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.

[result `inflateTubesToSlabsLem`: Lemma 5.17, 2 proof blocks]

[result `corOfInflateTubesToSlabsLem`: Corollary 5.19, 0 proof blocks]

[b0253]
\section{Assertions $\cD$ and $\cE$ are equivalent}\label{cEIffcDSec}

[b0254]
Our goal in this section is to prove Proposition \ref{equivDE}. To do so, we will need a result from \cite{WZ23}, which (informally) says that if a set of $\delta$-tubes satisfies the Frostman Convex Wolff Axioms at many different scales, then the union of these tubes must have large volume. To state the result precisely, we recall Definition 2.12 from \cite{WZ23}.

[b0255]
\begin{defn}\label{convexAtEveryScaleFromAssouadPaper}
Let $K\geq 1,\delta>0$. We say a set $\tubes$ of $\delta$-tubes in $\RR^3$ satisfies the \emph{Frostman Convex Wolff Axioms at every scale with error $K$} if the tubes in $\tubes$ are essentially distinct, and for every $\rho_0\in [\delta,1]$, there exists $\rho\in [\rho_0, K\rho_0)$ and a set of $\rho$-tubes $\tubes_\rho$ that satisfies the following properties.
\begin{itemize}
	\item[(i)] $\tubes_\rho$ is a $K$-balanced partitioning cover of $\tubes$.
	\item[(ii)] For each $T_\rho\in\tubes_\rho$, $\tubes^{T_{\rho}}$ satisfies the Frostman Convex Wolff Axioms with error $K$.
\end{itemize}
\end{defn}

[b0256]
Next we recall Theorem 5.2 from \cite{WZ23}.

[b0258]
When $\eps<\omega$, the conclusion of Theorem \ref{WZThm52} gives a volume estimate that is superior to the volume estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$. However, the hypotheses of Assertion $\cE(\sigma,\omega)$ are weaker. The next result says that for every collection $\tubes$ of tubes that satisfies the Frostman Convex Wolff axioms, at least one of the following must occur:
\begin{itemize}
	\item[(A)] $\tubes$ satisfies the hypothesis of Theorem \ref{WZThm52}. This is good, provided we select $\eps<\omega$.
	\item[(B)] At a suitable scale, $\tubes$ satisfies the Katz-Tao Convex Wolff axioms with error roughly 1. This is good, if we know that $\cD(\sigma,\omega_1)$ is true for some $\omega_1<\omega.$
	\item[(C)] At a suitable scale, $\tubes$ is factored by flat rectangular prisms, and thus satisfies the hypotheses of Proposition \ref{aLLbProp}. This is good, since it gives a stronger volume estimate than $\cE(\sigma,\omega)$.
\end{itemize}
The precise statement is as follows.

[b0260]
\noindent We will defer the proof of Proposition \ref{tubeTricotProp} to Section \ref{tubeTricotProp}.

[b0261]
Using Proposition \ref{tubeTricotProp}, we will prove the following weaker form of Proposition \ref{equivDE}; recall that $\TcE$ is defined in Definition \ref{TCEDefn}.

[b0285]
\noindent We  now use Lemma \ref{weakerPropEquivDE} to prove Proposition \ref{equivDE}.

[b0288]
This concludes the proof of Proposition \ref{equivDE}, except that we must still prove Proposition \ref{tubeTricotProp}. We do this below.

[result `WZThm52`: Theorem 6.2, 0 proof blocks]

[result `tubeTricotProp`: Proposition 6.3, 30 proof blocks]

[result `weakerPropEquivDE`: Lemma 6.4, 22 proof blocks]

[b0289]
\subsection{Proof of Proposition \ref{tubeTricotProp}: A factoring trichotomy}$\phantom{1}$\\

[b0320]
\section{A two-scale grains decomposition for tubes in $\RR^3$}\label{twoScaleGrainsSec}

[b0321]
In \cite{KLT00}, Katz, \L{}aba and Tao proved that every union of $\delta$ tubes in $\RR^3$ coming from the discretization of a (hypothetical) Kakeya set with upper Minkowski dimension $5/2$ can be written as a union of ``grains,'' (i.e.~rectangular prisms) of dimensions roughly $\delta\times\delta^{1/2}\times\delta^{1/2}$. Guth \cite{Gut14} generalized this result and proved that every union of $\delta$ tubes in $\RR^3$ satisfying a certain broadness hypothesis can be written as a union of grains of dimensions roughly $\delta\times t\times t$, where the diameter $t$ is related to the number of tubes in the arrangement and the volume of their union.

[b0322]
The purpose of this section is to prove a structural statement for unions of $\delta$ tubes in $\RR^3$, in the spirit of the Katz-\L{}aba-Tao and Guth results described above. This is Proposition \ref{grainsDecomposition} below. As discussed in the introduction, Proposition \ref{grainsDecomposition} is a key step in the proof of Proposition \ref{improvingProp}---Proposition \ref{grainsDecomposition} helps us find the correct scales and arrangements of convex sets to which we can apply Assertion $\cE(\sigma,\omega)$.

[b0323]
In brief, Proposition \ref{grainsDecomposition} explores what happens when we cover an arrangement of $\delta$-tubes by $\rho$-tubes, apply (a variant of) Guth's grains theorem inside each re-scaled $\rho$-tube, and then analyze how the resulting grains coming from the $\delta$ tubes inside different $\rho$-tubes interact. The specific hypotheses and conclusions of Proposition \ref{grainsDecomposition} are somewhat technical; they were adapted to match the needs of the arguments in Section \ref{refinedInductionOnScaleSec}. In order to state Proposition \ref{grainsDecomposition} we will require a few definitions.

[b0324]
\begin{defn}\label{twoScaleGrainsDecomp}
Let $\lambda>0$, $0<\delta\leq\rho\leq 1$ and $\delta\leq a\leq b\leq c$ with $\rho = b/c$. Let $(\tubes,Y)_\delta$ be a set of $\delta$ tubes and their associated shading, and let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$. We say $(\mathcal{P},Y)_{a\times b\times c}$ is a \emph{robustly $\lambda$-dense two-scale grains decomposition of $(\tubes,Y)_\delta$ with regard to (wrt) $\tubes_\rho$} if the following is true:
\begin{itemize}

\item[(i)] For each $P\in\mathcal{P}$, there is a unique $\tubes_\rho\in\tubes_{\rho}$ satisfying $P\subset T_\rho$ and $\angle(\dir(P),\dir(T_{\rho}))\leq 2\rho$. This induces a partition $\mathcal{P}=\bigsqcup_{\tubes_{\rho}} \mathcal{P}_{T_{\rho}}$.

\item[(ii)] For each $T_{\rho}\in\tubes_\rho$, the sets $\{Y(P)\colon P\in P\in\mathcal{P}_{T_\rho}\}$ are disjoint, and we have
\begin{equation}\label{equalityOfTubesGrains}
\bigcup_{T\in\tubes[T_\rho]}Y(T) = \bigsqcup_{P\in\mathcal{P}_{T_\rho}}Y(P).
\end{equation}

\item[(iii)] The pair $(\mathcal{P},Y)_{a\times b\times c}$ is $\lambda$-dense, and furthermore there exists a number $\mu$ so that for each $T_\rho\in\tubes_\rho$ and each $x\in \eqref{equalityOfTubesGrains}$, we have $\#\tubes[T_\rho]_Y(x)\sim\mu$.


\item[(iv)] For each $T_{\rho}\in\tubes_\rho$ and each pair $T\in\tubes[T_\rho]$ and $P\in\mathcal{P}_{T_\rho}$ with $Y(T)\cap Y(P)\neq\emptyset$, we have that $T$ exits $P$ through the ``long end'' (See Figure \ref{exitLongEndsFig}), and $Y(T)\cap P \subset Y(P)$.
\end{itemize}
\end{defn}

[b0326]
\begin{rem}
Conclusion (iv) implies that $a\geq 2\delta$. Usually we will be interested in the case where $a\sim\delta$, though it will sometimes be useful to consider larger values of $a$.
\end{rem}

[b0327]
\begin{defn}\label{defnPSquare}
Let $P$ be a $a\times b\times c$ prism. Define $\square(P)$ to be the $\frac{ac}{b}\times c\times c$ prism containing $P$ with the same center and normal direction as $P$ (the latter condition means that $\Pi(P) = \Pi(\square(P))$.  Observe that both $\Pi(P)$ and $\Pi(\square(P))$ are defined up to accuracy $a/b$.

Let $\mathcal{P}$ be a set of $a\times b\times c$ prisms, and let $W$ be a convex set. Define
\[
\mathcal{P}\langle W\rangle = \{P\in\mathcal{P}\colon \square(P)\subset W\}.
\]
Note that since $P\subset\square(P)$, we have $\mathcal{P}\langle W\rangle\subset\mathcal{P}[W]$.
\end{defn}

[b0328]
Observe that if $P,P'$ are intersecting $a\times b\times c$ prisms and $\angle(\Pi(P),\Pi(P'))\leq K\frac{a}{b}$ for some $K\geq 1$, then the $K$-fold thickenings (i.e. the prisms of dimensions $\frac{ac}{b}\times c\times c$ with the same center, direction, and tangent plane) of $\square(P)$ and $\square(P')$ are comparable up to factors of $K$. In particular, if $(\mathcal{P},Y)_{a\times b\times c}$ is a pair of prisms and their associated shadings, with $\angle(\Pi(P),\Pi(P'))\leq K\frac{a}{b}$ for all pairs $P,P'\in\mathcal{P}$ for which $Y(P)\cap Y(P')\neq\emptyset$, then we can find a set $\mathcal{W}$ of prisms of dimensions comparable to $K\frac{ac}{b}\times c\times c$ so that each $P\in\mathcal{P}$ is contained in at least 1, and at most $O(1)$ sets of the form $\mathcal{P}\langle W\rangle,\ W\in\mathcal{W}.$ Furthermore, the sets $\big\{\bigcup_{P\in\mathcal{P}\langle W\rangle}Y(P),\ W\in\mathcal{W}\big\}$ are $O(1)$ overlapping.

[b0329]
In our arguments below, we will exploit the above observation when $K\leq\delta^{-\eps}$ for a small $\eps>0$. Since we will analyze each set $\mathcal{P}\langle W\rangle$ individually, we will be interested in the quantity $\CKT(\mathcal{P}\langle W\rangle)$, rather than the (potentially much larger) quantity $\CKT(\mathcal{P})$. Each set $W$ contains at most $100K^{100}$ essentially distinct prisms of the form $\square(P)$, and thus if $K$ is not too large then $\CKT(\mathcal{P}\langle W\rangle)$ is controlled by $\sup_P \CKT(\mathcal{P}\langle 2\square(P)\rangle)$, where $2\square(P)$ denotes the 2-fold dilate of $\square(P)$. This motivates the following definition.

[b0330]
\begin{defn}
Let $\mathcal{P}$ be a set of $a\times b\times c$ prisms. Define
\[
\CKT^{\operatorname{loc}}(\mathcal{P})=\max_{P\in\mathcal{P}}\CKT\big(\mathcal{P}\langle2\square(P)\rangle\big).
\]
\end{defn}

[b0331]
With these definitions, we can now state the main result of Section \ref{twoScaleGrainsSec}.

[b0333]
\noindent An overview for the proof of Proposition \ref{grainsDecomposition} is outlined in Section \ref{twoScaleGrainsDecompIntro}.

[b0334]
\medskip
\noindent{\bf Fixing $\omega$ and $\sigma$}. In our proof of Proposition \ref{grainsDecomposition}, the values of $\omega>0$, $\sigma\in(0,2/3]$ and $\zeta>0$ will never change. Thus to simplify our exposition below, we will fix values of $\boldsymbol{\omega}$, $\boldsymbol{\sigma},$ and $\boldsymbol{\zeta}$, which will remain unchanged throughout Sections \ref{twoScaleGrainsSec} and \ref{moves123Sec}. In particular, some of our definitions (such as Definition \ref{broadnessDefn}, which defines broadness) will depend on these quantities. By fixing them in advance, we can suppress this dependence.

[b0335]
As previewed in Section \ref{twoScaleGrainsDecompIntro}, we will make crucial use Guth's methods to find a grains decomposition inside each re-scaled set $\tubes^{T_\rho}$. In order to apply Guth's techniques, the tubes need to satisfy a ``broadness'' condition. We describe this below.

[result `grainsDecomposition`: Proposition 7.5, 6 proof blocks]

[b0336]
\subsection{Broadness}\label{broadnessSection}

[b0337]
For the definition that follows, we will fix $\boldsymbol{\beta}=\boldsymbol{\omega}\boldsymbol{\zeta}/100.$

[b0338]
\begin{defn}\label{broadnessDefn}
Let $\delta>0$ and $K\geq 1$. We say a multi-set $\mathcal{V}\subset S^{n-1}$ of unit vectors in $\RR^n$ is \emph{broad with error $K$ at scales $\geq\delta$} if for all unit vectors $v_0\in\RR^n$ and all $r\in[\delta,1]$ we have
\[
\# \{v\in\mathcal{V}\colon \angle(v,v_0)\leq r\} \leq K r^{\boldsymbol{\beta}} (\#\mathcal{V}).
\]

More generally, let $\mathcal{V}$ be contained in a disk $D\subset S^{n-1}$ of radius $\rho$. We say $\mathcal{V}$ is broad with error $K$ at scales $\geq\delta$ inside $D$ if for all unit vectors $v_0\in\RR^n$ and all $r\in[\delta,\rho]$ we have
\[
\# \{v\in\mathcal{V}\colon \angle(v,v_0)\leq r\} \leq K (r/\rho)^{\boldsymbol{\beta}} (\#\mathcal{V}).
\]
\end{defn}

[b0339]
\begin{defn}\label{broadnessDefnShading}
Let $(\tubes,Y)_\delta$ be a collection of tubes and their associated shading, and let $\tubes_\rho$ be a cover of $\tubes$.

\begin{itemize}
	\item[(A)] We say that $(\tubes,Y)_\delta$ is \emph{broad with error $K$} if for each $x\in\bigcup_{T\in\tubes}Y(T)$, the set of unit vectors $\{\dir(T)\colon x\in Y(T)\}$ is broad with error $K$ at scales $\geq\delta$.
	\item[(B)] We say that $(\tubes,Y)_\delta$ is \emph{broad with error $K$} relative to the cover $\tubes_\rho$ if for each $T_\rho\in\tubes_\rho$, the set $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ is broad with error $K$.
\end{itemize}
\end{defn}

[b0340]
The next result is a variant of the ``two ends'' reduction. In general, a set $\mathcal{V}$ of unit vectors need not be broad (with small error). However, the next result says that every set of unit vectors is broad when localized inside $\rho$ disks, for some value of $\rho$. The precise statement is as follows.

[b0346]
\begin{rem}
Lemma \ref{findingGoodBroadness} is similar to the standard ``two-ends'' broadness reduction. However, the standard two-ends broadness reduction typically replaces $\mathcal{V}$ by $\mathcal{V}\cap B$ for a \emph{single} $\rho$ ball $B$. The resulting set has cardinality $\gtrsim\rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.  For our applications, this would have introduced an unacceptably large reduction in the cardinality of $\mathcal{V}$.
\end{rem}

[b0351]
The next result says that every pair $(\tubes,Y)_\delta$ of $\delta$ tubes and their associated shading is either broad at \emph{some} scale $\delta<\!\!<\rho<\!\!< 1$, or else the tubes in $(\tubes,Y)_\delta$ are almost disjoint.

[b0359]
We conclude this section with two results on the union of broad sets of vectors. The first is a straightforward result saying that a union of broad sets is broad. We omit the proof.

[b0361]
The second result described how broadness combines across scales.

[result `findingGoodBroadness`: Lemma 7.8, 4 proof blocks]

[result `coveringTubesBroadCor`: Corollary 7.10, 3 proof blocks]

[result `findingBroadScale`: Lemma 7.11, 6 proof blocks]

[result `broadnessUnion`: Lemma 7.12, 0 proof blocks]

[result `broadnessAcrossScales`: Lemma 7.13, 3 proof blocks]

[b0366]
\subsection{Broadness and the Frostman Slab Wolff axioms}

[b0367]
Given a pair $(\tubes,Y)_\delta$, Lemma \ref{findingBroadScale} allows us to find a set $\tubes_\rho$ for which the pairs $(\tubes^{T_\rho},Y^{T_\rho})_{\delta/\rho}$ are broad. The next result says that under suitable hypotheses, $\tubes_\rho$ will factor $\tubes$ with respect to the Frostman Slab Wolff axioms. The precise statement is as follows.

[b0369]
In brief, the proof is as follows. We apply Proposition \ref{slabWolffFactoring} inside each set $\tubes^{T_\rho}$ to cover the tubes in $\tubes[T_\rho]$ by prisms $\mathcal{W}$, with the property that each set $\tubes^W$ satisfies the Frostman Slab Wolff axioms with small error, and the tubes in $\tubes[T_\rho]$ from distinct prisms do not interact (i.e.~their shadings are almost disjoint). Each prism $W$ is contained inside its corresponding $\rho$ tube $T_\rho$. If $W$ is almost as large as $T_\rho$, then $\FS(\tubes^{T_\rho})$ must be almost as small as $\FS(\tubes^{W}),$ which in turn has size about 1. If this happens, then Conclusion (B) holds.

[b0370]
Suppose instead that the prisms are much smaller than $T_\rho$; we will refer to the dimensions of these prisms as $s\times t\times 1$, with $\delta\leq s\leq t$. Since each prism is contained inside a $\rho$ tube, we also have $t\leq\rho$. Thus if the prisms are much smaller than the $\rho$ tubs, then in particular we must have $s<\!\!<\rho$.

[b0371]
Next, we will make use of the assumption that the tubes are broad relative to the cover $\tubes_\rho$ in order to show that $t\sim\rho$. Since $s<\!\!<\rho$, this means that the prisms are flat. Specifically, broadness ensures that a typical pair of tubes passing through a common point $x\in\bigcup_{T\in\tubes[T_\rho]}Y(T)$ make angle roughly $\rho$. Such a pair of tubes is contained in a common prism $W$, from which it follows that $W$ must have ``width'' $\rho$, i.e.~ each prism $W$ has dimensions roughly $s\times \rho\times 1$.

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.

[result `bigVolOrFactorFrostmanSlabLem`: Lemma 7.14, 16 proof blocks]

[b0389]
\subsection{The iteration base case: Guth's grains decomposition}

[b0390]
In our proof sketch from Section \ref{twoScaleGrainsDecompIntro}, we described a single-scale grains decomposition due to Guth. In this section we will state the result precisely.

[b0392]
\begin{rem}\label{remarkLongEndsExitSquareGrain}
Proposition \ref{GuthGrainsProp} says that $(\mathcal{G},Y)_{\delta\times c\times c}$  is a two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$. A two-scale grains decomposition is defined in Definition \ref{twoScaleGrainsDecomp}, and Item (iv) from that definition specifies that if $Y'(T)\cap Y(G)\neq\emptyset$, then $T$ exits $G$ through its long ends, in the sense of Figure \ref{exitLongEndsFig}. Since the grains $(\mathcal{G},Y)_{\delta\times c\times c}$ from Proposition \ref{GuthGrainsProp} are square, the definition is somewhat ambiguous in this setting. However, Proposition \ref{GuthGrainsProp} is only used to prove Corollary \ref{grainsDecompFromBroadCor}. Thus the 1 tube $T_1$ should be thought of as the anisotropic rescaling of a $\rho$ tube $T_\rho$. What is needed is the following: the images of the tubes in $\tubes'$ under the anisotropic scaling sending $T_1$ to $T_\rho$ must exit the images of the grains in $\mathcal{G}$ through their long ends.
\end{rem}

[b0393]
Proposition \ref{GuthGrainsProp} is a variant of Guth's grains decomposition from \cite{Gut14}. Since this precise statement does not appear in \cite{Gut14} (the hypotheses in \cite{Gut14} are stated slightly differently), we will provide a proof in Appendix \ref{guthGrainsDecompAppendix}.

[b0394]
If $(\tubes,Y)_\delta$ is broad relative to a set of $\rho$ tubes $\tubes_\rho$, then we can apply Proposition \ref{GuthGrainsProp} to each re-scaled set $(\tubes^{T_\rho},Y^{T_\rho})_\delta$.

[b0396]
Note that the estimate on the size of $c$ in Corollary \ref{grainsDecompFromBroadCor} omits the term $\mu$ (though this term is used to compensate for the $\delta^{\eps}$ loss in Proposition \ref{GuthGrainsProp}); this is because the weaker estimate  $c\gtrsim \frac{\rho}{\delta}\frac{\#\tubes_\rho}{\#\tubes}$ will be sufficient in the arguments that follow.

[b0397]
Corollary \ref{grainsDecompFromBroadCor} has two important consequences. First, when combined with Lemma \ref{findingBroadScale}, it says that if $(\tubes,Y)_\delta$ is an arrangement for which $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is tight, then $(\tubes,Y)_\delta$ admits a two-scale grains decomposition. In Section \ref{twoScaleGrainsDecompIntro}, we called this the ``Guth grains decomposition'' of $\tubes$.  The precise statement is as follows

[b0399]
\begin{rem}
Note that the Conclusions of Lemma \ref{existsTwoScaleGrainsLem} are labelled (A) and (C), rather than (A) and (B). We chose this convention in order to have parallelism with Conclusions (A), (B), and (C) of Moves \#1, \#2, and \#3 below.
\end{rem}

[b0400]
Lemma \ref{existsTwoScaleGrainsLem} will serve as the starting point for the iterative process described in Section \ref{twoScaleGrainsDecompIntro}. In the following subsections, we will describe the three Moves in this iterative process.

[result `GuthGrainsProp`: Proposition 7.15, 11 proof blocks]

[result `grainsDecompFromBroadCor`: Corollary 7.17, 0 proof blocks]

[result `existsTwoScaleGrainsLem`: Lemma 7.18, 0 proof blocks]

[b0401]
\subsection{Moves \#1, \#2, \#3: Parallel structure}\label{movesParallelStructureSec}

[b0402]
In the following sections, we will describe three Moves, which we will iteratively apply to the two-scale grains decomposition that we obtained from Lemma \ref{existsTwoScaleGrainsLem}. Each of these Moves are expressed as a lemma, and these three lemmas have similar structure. In particular, the three lemmas have the same hypotheses, and have similar conclusions.

[b0403]
\medskip

[b0404]
\noindent\fbox{
    \parbox{\textwidth}{
    {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses}\\
        Suppose that $\cE(\boldsymbol{\sigma},\boldsymbol{\omega})$ is true and let $\eps\in (0, \boldsymbol{\zeta}/2]$. Then there exists $\alpha,\eta,\kappa>0$ so that the following holds for all $0<\delta\leq 1$, $\rho\geq \delta^{1-\boldsymbol{\omega}/100}$, and all $\delta\leq a\leq b\leq c$ with $b/c=\rho$.

[b0405]
Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Let $\tubes_\rho$ be a balanced partitioning cover of $\tubes$, and suppose that $(\tubes,Y)_\delta$ is broad with error $\delta^{-\eta}$ relative to $\tubes_\rho$. Let $(\mathcal{P},Y)_{a \times b\times c}$ be a robustly $\delta^\eta$-dense two-scale grains decomposition of $(\tubes,Y)_\delta$ wrt $\tubes_\rho$.
    }
}

[b0406]
Each of Moves \#1, \#2, and \#3 will have three possible conclusions, which we label (A), (B), and (C). Conclusion (A) is the same for all three moves.\\

[b0407]
\medskip
\noindent\fbox{
    \parbox{\textwidth}{
    \noindent {\bf Common setup for Moves \#1, \#2, \#3: Conclusion (A).}
		\begin{equation}\label{volumeLowerBoundConclusionA}
		\Big| \bigcup_{T\in\tubes}Y(T) \Big| \geq \kappa \delta^{\boldsymbol{\omega}-\alpha}(\#\tubes)|T|\big((\#\tubes)|T|^{1/2}\big)^{-\boldsymbol{\sigma}}.
		\end{equation}
    }
}
In Inequality \eqref{volumeLowerBoundConclusionA}, $\kappa,\alpha>0$ are the quantities from the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses} described above.

[b0408]
\medskip
\noindent Conclusion (B) is not identical for the three Moves, but shares many common elements. We describe these below

[b0409]
\medskip

[b0410]
\noindent\fbox{
    \parbox{\textwidth}{

[b0411]
\noindent {\bf Common setup for Moves \#1, \#2, \#3: Conclusion (B).}

[b0412]
There are $\delta^{\eps}$ refinements $(\tubes',Y')_\delta$ and $(\mathcal{P}',Y')_{a \times b\times c}$  of $(\tubes,Y)_\delta$ and $(\mathcal{P},Y)_{a \times b\times c}$, respectively, and a set $\tubes'_\rho\subset\tubes_\rho$, so that the following holds.
\begin{itemize}
	\item[(i)] $(\tubes',Y')_\delta$ is $\delta^\eps$ dense, $\CKT(\tubes')\leq\delta^{-\eps}$, and $\FS(\tubes')\leq\delta^{-\eps}$.
	\item[(ii)] $\tubes'_\rho$ is a balanced partitioning cover of $\tubes'$, and $(\tubes',Y')_\delta$ is broad with error $\delta^{-\eps}$ relative to $\tubes'_{\rho}$.
	\item[(iii)] $(\mathcal{P}',Y')_{a \times b\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes'_\rho$.
	\item[(iv)] Moves \#1, \#2, \#3 will have additional conclusions specific to that Move.
\end{itemize}
    }
}

[b0413]
\medskip

[b0414]
\noindent Conclusion (C) is not identical for the three Moves, but shares many common elements. We describe these below

[b0415]
\medskip

[b0416]
\noindent\fbox{
    \parbox{\textwidth}{

[b0417]
\noindent   {\bf Common setup for Moves \#1, \#2, \#3: Conclusion (C)}.\\
There exist the following:
\begin{itemize}
	\item Numbers $\tilde\rho$ and $\tilde a\leq\tilde b\leq\tilde c\leq 1$, with $\tilde \rho=\tilde b / \tilde c$.
	\item A $\delta^{\eps}$ refinement $(\tubes',Y')_\delta$ of $(\tubes,Y)_\delta$.
	\item A set $\tubes_{\tilde \rho}$ of $\tilde\rho$ tubes.
	\item A pair $(\tilde{\mathcal{P}},\tilde Y)_{\tilde a \times \tilde b\times \tilde c}$.
	\end{itemize}
These objects have the following properties:
	\begin{itemize}
	\item[(i)] $(\tubes',Y')_\delta$  is $\delta^{\eps}$ dense, $\CKT(\tubes')\leq\delta^{-\eps}$, and $\FS(\tubes')\leq\delta^{-\eps}$.
	\item[(ii)] $\tubes_{\tilde \rho}$ is a balanced partitioning cover of $\tubes'$, and $(\tubes',Y')_\delta$ is broad with error $\delta^{-\eps}$ relative to $\tubes_{\tilde \rho}$.
	\item[(iii)] $(\tilde{\mathcal{P}}, \tilde Y)_{\tilde a \times \tilde b\times \tilde c}$ is a robustly $\delta^\eps$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\tubes_{\tilde \rho}$.
	\item[(iv)] $\delta^{1-\boldsymbol{\omega}/100}\leq \tilde\rho\leq 1$.
	\item[(v)] Moves \#1, \#2, \#3 will have additional conclusions specific to that Move.
	\end{itemize}
    }
}

[b0418]
\begin{rem}\label{outputMatchesInput}
Observe that Items (i), (ii), and (iii) of Conclusion (B) (resp.~Items (i) -- (iv) of Conclusion (C)) say that the output $(\tubes',Y')_\delta$; $\tubes_{\rho}'$; and $(\mathcal{P}', Y')_{\delta \times b\times c}$ (resp.~$\tubes_{\tilde\rho}$ and $ (\tilde{\mathcal{P}},\tilde{Y})_{\tilde a\times \tilde  b\times  \tilde c}$) of Moves \#1, \#2, and \#3 match the ``input'' hypotheses (i.e. the {\bf Common setup for Moves \#1, \#2, \#3: Hypotheses}), except that exponent $\eta$ has been weakened to $\eps$. This will allow us to iteratively apply these Moves many times.
\end{rem}

[b0419]
\subsection{Using Moves \#1, \#2, \#3 to prove Proposition \ref{grainsDecomposition}}

[b0420]
We will state and prove Moves \#1, \#2, and \#3 in Section \ref{moves123Sec}. However, by using the parallel structure described above we can already state the hypotheses and conclusions of these three moves. We do so in the table below.

[b0421]
\begin{center}
\begin{tabular}{ | m{0.9cm} | m{1.9cm} | m{6cm}| m{6cm}| }
 \hline
{\bf Move} & {\bf Lemma} & {\bf Conclusion (B), Item (iv)} & {\bf Conclusion (C), Item (v)} \\
\hline
\#1 & \ref{replaceGrainsWLongerEnsureLargeC} & $c \geq \delta^{\boldsymbol{\zeta}} (\rho/\delta)\ (\#\tubes_\rho / \#\tubes_\delta)$ & $\tilde c\geq \delta^{-\boldsymbol{\zeta}}c$, $\tilde a=\delta,$ and $\tilde\rho=\rho$ \\
\hline
\#2 & \ref{squareGrainsGetLonger}  & $\rho\leq \delta^{\boldsymbol{\omega}/100}$ & $\tilde c\geq \delta^{-\boldsymbol{\omega}/100}c $ \\
\hline
\#3 & \ref{WiderGrainsSmallCKT}  & $\CKT^{\operatorname{loc}}(\mathcal{P}')\leq \delta^{-\boldsymbol{\zeta}}$ & $\tilde\rho\geq \delta^{-\boldsymbol{\zeta}/1000}\rho $ and $\tilde c\geq c$ \\
\hline
\end{tabular}
\end{center}

[b0422]
We will now match the Conclusions of Proposition \ref{grainsDecomposition} to their counterparts from Moves \#1, \#2, \#3.

[b0423]
\begin{itemize}
	\item Conclusion (A) for Moves \#1, \#2, \#3 matches Conclusion (A) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Items (i) and (iii) for Moves \#1, \#2, \#3 matches Conclusion (B), Items (i) and (iii), respectively, of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (ii) for Moves \#1, \#2, \#3, plus Lemma \ref{bigVolOrFactorFrostmanSlabLem} either yields Conclusion (A), or Conclusion (B), Item (ii) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#1 matches Conclusion (B), Item (iv) of Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (iv) for Move \#2, plus the hypothesis $\rho\geq\delta^{1-\boldsymbol{\omega}/100}$, matches Conclusion (B), Item (v) of  Proposition \ref{grainsDecomposition}.
	\item Conclusion (B), Item (v) for Move \#3 matches Conclusion (B), Item (vi) of  Proposition \ref{grainsDecomposition}.
\end{itemize}

[b0430]
\section{Moves \#1, \#2, and \#3}\label{moves123Sec}

[b0431]
\subsection{Move \#1: Replacing grains with longer grains to ensure $c\geq \delta^{\boldsymbol{\zeta}}\frac{\rho}{\delta}(\#\tubes_\rho)/(\#\tubes)$}

[b0432]
Our goal in this section is to state and prove Move \#1, as described in Section \ref{twoScaleGrainsDecompIntro} and Section \ref{movesParallelStructureSec}.

[result `replaceGrainsWLongerEnsureLargeC`: Lemma 8.1, 1 proof blocks]

[b0435]
\subsection{Move \#2: Replacing square grains with longer grains}

[b0436]
In this section we will use geometric arguments in the spirit of Cordoba's proof of the Kakeya maximal function conjecture in $\RR^2$ to show the following: if $(\tubes,Y)_\delta$ has a two-scale grains decomposition consisting of square grains, i.e.~grains of dimensions $a\times b\times c$ with $\rho = b/c> \delta^{\boldsymbol{\omega}/100}$, then either $\bigcup Y(T)$ is large, or else we can construct a new two-scale grains decomposition of $(\tubes,Y)$ with significantly longer grains. The precise statement is as follows.

[result `squareGrainsGetLonger`: Lemma 8.2, 63 proof blocks]

[b0501]
\subsection{Move \#3: Replacing grains with wider grains with small $\CKT^{\operatorname{loc}}$}

[result `WiderGrainsSmallCKT`: Lemma 8.3, 93 proof blocks]

[b0596]
\section{A refined induction-on-scales argument}\label{refinedInductionOnScaleSec}

[b0597]
The goal in this section is to show that if $(\tubes,Y)_\delta$ is a set of $\delta$-tubes, then either $\bigcup_{\tubes}Y(T)$ has larger volume than one would expect from the estimate \eqref{defnCEEstimate} from Assertion $\cE(\sigma,\omega)$, or else there exists a scale $\delta<\!\!<\rho<\!\!<1$ and a set of $\rho$ tubes that factors $\tubes$ above and below with respect to the Katz-Tao Convex Wolff Axioms and Frostman Slab Wolff Axioms. The precise statement is as follows.

[result `refinedInductionOnScaleProp`: Proposition 9.1, 27 proof blocks]

[b0626]
\section{Sticky Kakeya for tubes satisfying the Katz-Tao Convex Wolff Axioms at every Scale}\label{stickyKakeyaEveryScaleSec}

[b0627]
In Section \ref{cEIffcDSec}, we recalled a version of the Sticky Kakeya Theorem that was proved in \cite{WZ23}; this is Theorem \ref{WZThm52}. Theorem \ref{WZThm52} applies to families of tubes that satisfy the Frostman Convex Wolff Axioms at every scale, in the sense of Definition \ref{convexAtEveryScaleFromAssouadPaper}. In this section, we will prove an analogue of Theorem \ref{WZThm52} for sets of tubes that satisfy the \emph{Katz-Tao} Convex Wolff Axioms at every scale.

[b0628]
\begin{defn}\label{KatzTaoConvexWolffAtEveryScaleDefn}
Let $K\geq 1,\delta>0$. We say a set $\tubes$ of essentially distinct $\delta$-tubes satisfies the \emph{Katz-Tao Wolff Axioms at every scale with error $K$} if for every $\rho_0\in [\delta,1]$, there exists $\rho\in [\rho_0,  K \rho_0)$ and a set of $\rho$-tubes $\tubes_\rho$ that satisfies the following properties.
\begin{itemize}
	\item[(i)] $\tubes_\rho$ is a $K$-balanced partitioning cover of $\tubes$.
	\item[(ii)] $\CKT(\tubes_\rho)\leq K$.
\end{itemize}
\end{defn}

[b0630]
In the next section, we will combine Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} with Proposition \ref{refinedInductionOnScaleProp} to prove Proposition \ref{improvingProp}. Theorem \ref{katzTaoEveryScaleStickyKakeyaThm} is proved by combining Theorem \ref{WZThm52} with the following Nikishin-Stein-Pisier Factorization type result.

[b0635]
It remains to prove Proposition \ref{factorizationProp}. We will do so below.

[result `katzTaoEveryScaleStickyKakeyaThm`: Theorem 10.2, 3 proof blocks]

[result `factorizationProp`: Proposition 10.3, 18 proof blocks]

[b0636]
\subsection{Nikishin-Stein-Pisier Factorization and the Convex Wolff Axioms}\label{factorizationArgSection}

[b0637]
We begin with a single-scale version of Proposition \ref{factorizationProp}. We first need the following definition.

[b0638]
\begin{defn}
We say that a set $\tubes$ of $\delta$ tubes is regular with granularity $\tau\in[\delta,1]$ if for every scale $\rho\in[\delta,1]$ of the form $\rho = \delta \tau^{-\ell}$, $\ell\in\mathbb{N}$, we have that $\tubes$ has a balanced partitioning cover by $\rho$ tubes.
\end{defn}

[b0639]
\begin{defn}
For $\rho>0$, we define $\mathfrak{A}_\rho$ to be the set of rigid transformations $A\colon \RR^3\to\RR^3$ that satisfy $|Ax-x|\leq\rho$ for all $x\in B(0,1)$.
\end{defn}

[b0641]
\begin{rem}
Note that for distinct $A,A'\in\mathcal{A}$, the sets $A(\tubes_j)$ and $A'(\tubes_j)$ might contain common tubes, and thus the disjoint union on the LHS of \eqref{favorableCKTBd} should be interpreted as a multiset. By Remark \ref{remarksFollowingConvexWolffDefn}(D), the LHS of \eqref{favorableCKTBd} is well-defined.
\end{rem}

[b0659]
Lemma \ref{findingGoodRotationManyFamilies} has the following consequence.

[b0661]
\begin{rem}
An immediate application of Lemma \ref{findingGoodRotationManyFamilies} yields the slightly weaker statement
\[
\CKT\Big(\Big(\bigsqcup_{A\in\mathcal{A}} A(\tubes[T_\rho])\Big)\Big)  \leq K_\eps\delta^{-\eps}\CKT(\tubes)\quad\textrm{for each}\ T_\rho\in\tubes_\rho,
\]
but \eqref{favorableCKTBdInsideRho} follows from the hypothesis that the tubes in $\tubes_\rho$ are essentially distinct, and hence there are $\lesssim 1$ tubes $T_\rho'\in\tubes_\rho$ for which $\big(\bigsqcup_{\mathcal{A}} A(\tubes[T_\rho'])\big)[T_\rho]$ is non-empty.
\end{rem}

[b0662]
We are now ready to prove Proposition \ref{factorizationProp}.

[result `findingGoodRotationManyFamilies`: Lemma 10.6, 17 proof blocks]

[result `corFactoringSingleScale`: Corollary 10.8, 0 proof blocks]

[b0681]
\section{Multi-scale analysis and the proof of Proposition \ref{improvingProp}}

[b0682]
Our goal in this section is to prove Proposition \ref{improvingProp} by combining Proposition \ref{refinedInductionOnScaleProp} and Theorem \ref{katzTaoEveryScaleStickyKakeyaThm}.

[result `bigVolumeOrFineDivisions`: Lemma 11.1, 14 proof blocks]

[result `bigVolumeOrKatzTaoAllScales`: Lemma 11.2, 3 proof blocks]

[b0703]
\section{A grains decomposition for tubes in $\RR^3$}\label{guthGrainsDecompAppendix}

[b0704]
Our goal in this section is to prove Proposition \ref{GuthGrainsProp}. For the reader's convenience, we reproduce it here. In what follows, recall that broadness is defined in Definition \ref{broadnessDefnShading}. This definition assumes a small parameter $\beta>0,$ which was defined in Section \ref{broadnessSection}. In Section \ref{broadnessSection}, an explicit value of $\beta$ was chosen, which depends on $\omega$ and $\zeta$. In the results below, however, we will allow $\beta$ to be any positive number (though in $\mathbb{R}^n$, we will always have $\beta\in (0, n-1]$), and subsequent quantities (such as $\eta$ and $K_1$) may depend on $\beta$. In particular, the results proved in this section are applicable in Section \ref{twoScaleGrainsSec}.

[b0705]
\begin{GuthGrainsPropRepeat}
Let $\eps>0$. Then there exists $\eta,\kappa>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^\eta$ dense and be broad with error $\delta^{-\eta}$. Suppose that the tubes in $\tubes$ are contained in a common 1 tube $T_1$.

Then there is a $\delta^\eps$ refinement $(\tubes',Y')$ that is $\delta^\eps$ dense and is broad with error $\leq\kappa^{-1}\delta^{-\eps}$, and a number $\mu\geq 1$ so that $\mu\sum \#\tubes'_{Y'}(x)$ for each $x\in \bigcup_{\tubes'} Y'(T)$. In addition, there is a number $c\geq  \kappa \mu  \delta^\eps (\delta\#\tubes)^{-1}$ and a pair $(\mathcal{G},Y)_{\delta\times c\times c}$, so that $(\mathcal{G},Y)_{\delta\times c\times c}$ is a robustly $\delta^{\eps}$-dense two-scale grains decomposition of $(\tubes',Y')_\delta$ wrt $\{T_1\}$ (the latter is a set consisting of a single 1 tube).
\end{GuthGrainsPropRepeat}

[b0706]
To prove Proposition \ref{GuthGrainsProp}, we shall repeatedly apply the Guth-Katz polynomial partitioning theorem \cite{GuKa15} to decompose a (large portion of) $\bigcup_{\tubes} Y(T)$ into a union of thin neighbourhoods of semi-algebraic sets. This idea was first used by Guth \cite{Gut16b, Gut18} in the context of the Fourier restriction problem, and later by Guth and the second author \cite{GuZa18} in the context of the Kakeya problem.

[b0707]
Before stating this result precisely, we will need several definitions. First, recall that a \emph{semi-algebraic set} is a set $S\subset\RR^n$ that is defined by a Boolean combination of polynomial equalities and inequalities.

[b0708]
\begin{defn}
Let $\rho>0$. A \emph{semi-algebraic grain} of thickness $\rho$ is a set of the form
\[
G = N_{\rho}(S),
\]
where $S\subset\RR^3$ is a semi-algebraic set with $\dim(S)\leq 2$. If there exists a non-zero polynomial $Q\colon\RR^3\to\RR$ with $S\subset Z(Q)$, then we say that $G$ is defined by a polynomial of degree at most $\deg(Q)$.
\end{defn}

[b0709]
Next, we recall the following result of Wongkew \cite{Won93}, which allows us to bound the volume of a semi-algebraic grain.

[b0712]
Next, we will need the following grains decomposition result, which is similar to Proposition 3.2 from \cite{GuZa18}.

[b0714]
The above result is essentially Proposition 3.2 from \cite{GuZa18}, except that the result in \cite{GuZa18} does not require that the grains in $\mathcal{G}$ have diameter at most $K_\eps(\#\mathcal{G})^{-1/3}$. Adding this latter property is straightforward --- we simply add additional partitioning planes in the $e_1,e_2,$ and $e_3$ directions at each partitioning step.

[b0715]
Using Proposition \ref{grainsDecompProp}, we have the following structure theorem about arrangements of tubes.

[b0736]
Lemma \ref{grainsDecompBroad} says nothing about the shape of the sets $\{E_i\}$. The next result will help us show that a substantial portion of each set $E_i$ must be contained in the $\delta$ neighbourhood of a plane.   The idea is that since the volume of $E_{i}$ is small, each point $x\in E_i$ is broad, and $E_i\cap T$ is dense for each tube $T\in \tubes_i$,  we can find many ``triangles'' formed by three tubes from $\tubes_i$ that pairwise intersect at distinct points. Since every triple of lines that pairwise intersect at distinct points must be coplanar, this in turn forces a significant subset of  $E_i$ to be planar.

[b0743]
Next, we record the following re-scaled variant of Lemma \ref{EiContainedInPlane}

[b0745]
We are now ready to prove Proposition \ref{GuthGrainsProp}. In brief, we use Lemma \ref{grainsDecompBroad} to cover a substantial portion of $(\tubes,Y)_\delta$ by a union of disjoint sets $\{E_i\}$, and then we use Corollary \ref{LemEiContainedInPlaneRescaled} to trap a substantial portion of each set $E_i$ in a prism $P_i$ of dimensions  comparable to $\delta\times r\times r$, for an appropriately chosen diameter $r$.

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

[result `wonkewCor`: Corollary A.3, 0 proof blocks]

[result `grainsDecompProp`: Proposition A.4, 0 proof blocks]

[result `grainsDecompBroad`: Lemma A.5, 19 proof blocks]

[result `EiContainedInPlane`: Lemma A.6, 5 proof blocks]

[result `LemEiContainedInPlaneRescaled`: Corollary A.7, 0 proof blocks]

[b0757]
\section{Wolff's hairbrush argument and the proof of Proposition \ref{WolffHairbrush}}\label{WolffHairbrushSec}

[b0758]
The goal of this section is to prove Proposition \ref{WolffHairbrush}. We will restate it here in an expanded form.

[b0759]
\begin{PropWolffHairbrushExpanded}
For all $\eps>0$, there exists $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be $\delta^{\eta}$ dense, with $\CKT(\tubes)\leq\delta^{-\eta}$ and $\FS(\tubes)\leq\delta^{-\eta}$. Then
\begin{equation}\label{desiredTubesBd}
\Big|\bigcup_{T\in\tubes}Y(T)\Big|\geq \kappa \delta^{3/2+\eps}(\#\tubes)^{1/2}.
\end{equation}
\end{PropWolffHairbrushExpanded}
