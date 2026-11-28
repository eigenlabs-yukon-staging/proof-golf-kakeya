# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Integrated planar concentration, one spatial grid, and a positive-exponent bootstrap
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 0290d795f9862a79a6a137e2e39e8fb6b936bd8c2639ac2da4ea89c798bfa211 (depth 3), 4428 lines, 82 pages
- resulting state: 28441131833b07f90b810e4b421f707fc69f6ece67edb000f2120b8794b97da7 (depth 4), 4258 lines, 79 pages
- cut: 170 lines (an entry must cut at least 54, one page)
- obligations: 7

## Operations

### Operation 1: patch `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Integrate weighted stem-hair contacts globally and use Cauchy–Schwarz with an angular cutoff to count separated pairs without selecting an intermediate high multiplicity set per stem.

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


### Operation 2: patch `bigVolOrFactorFrostmanSlabLem` (Lemma 7.14)

Submitter's reason (a hint, never evidence): Integrate the original cap bound over all retained points, rather than build and apply a second pointwise broadness estimate at a selected point. Use the input loss hierarchy to retain slack in the flatness exponent.

Removed by this operation (3 blocks):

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


### Operation 3: patch `grainsDecompBroad` (Lemma A.5)

Submitter's reason (a hint, never evidence): A colored spatial grid simultaneously supplies separated tube segments and small-diameter pieces. Keeping winning labels in each tube-cube replaces independent tube segment and grain ball selections; a single multiplicity cutoff suffices for the final transverse count.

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


### Operation 4: patch `cDAndcEAreTrue` (Theorem 1.9)

Submitter's reason (a hint, never evidence): Start with an elementary overlap estimate at scale exponent one, run the improvement at fixed positive multiplicity exponent, and then pass to zero multiplicity exponent using crude uniform bounds.

Removed by this operation (2 blocks):

[REMOVED b0038]
\begin{proof}
Fix $\omega>0$. By Proposition \ref{WolffHairbrush}, we have that $\cD(1/2,0)$ and hence $\cD(1/2,\omega)$ is true. If $\cD(\sigma,\omega)$ is true for some $\sigma\in[0,2/3]$, then so is $\cD(\sigma',\omega)$ for all $\sigma'\in[\sigma,2/3]$. Using Propositions \ref{equivDE} and \ref{improvingProp}, we conclude that the set $\{\sigma\in[0,2/3]\colon \cD(\sigma,\omega)\ \textrm{is true}\}$ is relatively open in the metric space $[0,2/3]$. On the other hand, it is straightforward to verify from Definition \ref{defnCDE} that this set is also relatively closed in $[0,2/3]$. We conclude that $\cD(\sigma,\omega)$ is true for all $\sigma\in[0,2/3]$, so in particular $\cD(0,\omega)$ is true.

[REMOVED b0039]
A similar argument shows that $\cD(0,0)$ is true; we have shown that $\cD(0,\omega)$ is true for every $\omega>0$. On the other hand, the set $\{\omega\geq 0\colon \cD(0,\omega)\ \textrm{is true}\}$ is relatively closed in the metric space $[0,\infty)$. We conclude that $\cD(0,0)$ is true. By Proposition \ref{equivDE} we have that $\cE(0,0)$ is true.
\end{proof}


### Operation 5: patch `WolffHairbrush` (Proposition 1.8)

Submitter's reason (a hint, never evidence): The named estimate is the corresponding positive-exponent instance of the scale bootstrap, eliminating the separate hairbrush proof.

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


### Operation 6: add `new:positive-scale-bootstrap` (Lemma N4.1)

Submitter's reason (a hint, never evidence): One scale bootstrap at positive multiplicity exponent supplies both the named starting estimate and the endpoint theorem, while the improvement itself is invoked only at positive exponents.

New lemma, label `positiveScaleBootstrap`, printed as Lemma N4.1.

[NEW a49a336dbefa59cc5]
\label{positiveScaleBootstrap}
For every $0<\sigma\leq 2/3$, the assertions $\cD(\sigma,0)$ and $\cE(\sigma,0)$ hold.

[NEW adc2b08fbf3105ece]
Fix $0<\sigma\leq 2/3$. We first prove $\cD(\sigma,1)$. For an input with density $\delta^\eta$ and both constants at most $\delta^{-\eta}$, put $n=\#\tubes$ and $m=\CKT(\tubes)$. Fix $T\in\tubes$. Tubes meeting $T$ at acute axis angle at most $s$, for $s\geq\delta$, lie in a single cylinder of length $O(1)$ and radius $O(s)$ around its axis, so their number is $O(ms^2/\delta^2)$. At dyadic angles comparable to $s$ each overlap has volume $O(\delta^3/s)$, and the innermost bin $s=\delta$ has the same bound by tube volume. Summing gives $\sum_{T'}|T\cap T'|\lesssim m\delta$. Cauchy--Schwarz applied to the shaded multiplicity gives union volume $\gtrsim \delta^{3+2\eta}n/m\gtrsim\delta^{3+3\eta}n$. A slab of volume $O(\delta)$ containing one tube gives $n\delta\gtrsim\delta^\eta$. Hence the preceding union bound proves $\cD(\sigma,1)$ by taking $(3+\sigma)\eta\leq\eps$.

[NEW a58445e397016a028]
Let $w$ be the infimum of $\omega\in[0,1]$ for which $\cD(\sigma,\omega)$ holds. Then $\cD(\sigma,w)$ holds: for each $\eps>0$ use an exponent within $\eps/2$ of the infimum and apply its estimate with loss $\eps/2$. If $w>0$, Proposition \ref{equivDE} gives $\cE(\sigma,w)$, and Proposition \ref{improvingProp} gives $\cD(\sigma,w')$ for some $0\leq w'<w$, decreasing the positive improvement if necessary. This contradicts the infimum. Thus $\cD(\sigma,0)$ and, by Proposition \ref{equivDE}, $\cE(\sigma,0)$ hold for every positive $\sigma\leq2/3$.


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

[NEW a457a37bcf5ec5604]
Restrict the shadings to a dyadic multiplicity level with multiplicity between $\mu$ and $2\mu$ and retaining at least a reciprocal logarithmic fraction of the shaded mass. Write $U$ for its union and $n$ for the original tube count. Thus the retained mass is $\gtrapprox_\delta\delta^{2+\eta}n$, and $n\lessapprox_\delta\delta^{-1-2\eta}\mu$ since $|U|\le\delta^{1-\eta}$. Discarding from the following hair counts tubes whose retained shading has volume less than $\delta^{2+2\eta}$ removes at most half the mass for small $\delta$.

[NEW ae0cb7cd985949a0f]
Set $s=\delta^{4\eta/\beta}$ and $q=s\delta^{4\eta}$. Use acute axis angles and both antipodal caps. A hair of a tube $L$ is a tube $T$ of retained shading volume at least $\delta^{2+2\eta}$ whose retained shading meets that of $L$ at angle at least $s$. At every shaded point of such a $T$, broadness excludes at most $O(\delta^{-\eta}s^\beta\mu)$ of the tubes there from this angle condition. Consequently the sum over directed hair incidences $(L,T)$ of the volumes of the two retained shadings' intersections is $\gtrapprox_\delta\mu\delta^{2+\eta}n$. For each $L$ this sum is at most $2\mu|L|\lesssim\mu\delta^2$, so for at least $\delta^{2\eta}n$ choices of $L$ it is at least $\mu\delta^{2+2\eta}$, after decreasing the smallness threshold on $\delta$.

[NEW a4bc87165e376ccae]
Fix such an $L$. An intersection with an individual hair has volume $O(\delta^3/s)$, hence there are $\gtrsim \mu s\delta^{-1+2\eta}$ hairs. The intersection of each hair with $N_q(L)$ has volume $O(\delta^2(q+\delta)/s)$, which is at most half its retained shading volume for small $\eta$ and $\delta$. Let $h$ count the retained hair shadings outside $N_q(L)$. Then $A=\int h\gtrsim\mu s\delta^{1+4\eta}$. If $\theta=\delta^{(10+8/\beta)\eta/\beta}$, the integral counting ordered hair pairs meeting there at angle less than $\theta$ is $O(\delta^{-\eta}\theta^\beta\mu A)$ by broadness. This is at most half of $A^2/|U|$ for small $\delta$. Cauchy–Schwarz therefore counts at least $cA^2/|U|$ integrated separated pairs, and each contributes at most $C\delta^3/\theta$. Using the bound on $n$, there are $\gtrapprox_\delta n^2 s^2\theta\delta^{13\eta}$ distinct ordered pairs for each selected $L$.

[NEW a5a0aefe4a5f5cde9]
Some fixed pair $(T,T')$ therefore has at least $\gtrapprox_\delta s^2\theta\delta^{15\eta}n$ such stems $L$. Fix a point $x$ in the two hair shadings outside $N_q(L)$ for each valid stem. The plane through the centerline of $T$ parallel to the direction of $T'$ is fixed and lies within $O(\delta)$ of both hair centerlines, since the tubes meet. Each stem has two points within $O(\delta)$ of this plane, at contacts with the two hair tubes. Choose $\eta$ small so $q\theta\gg\delta$. The contacts are separated by at least $c q\theta$: the vectors from $x$ to the contacts have lengths $\gtrsim q$ and are parallel to the hair directions up to angle $O(\delta/q)$, so the sine of the angle between them is bounded by a constant times their separation divided by $q$. Thus each whole stem belongs to an $O(\delta/(q\theta))$ neighborhood of the fixed plane. Discretize two normal coordinates and the signed offset about this plane at mesh $c\delta$. For each stem choose the plane through its axis closest in normal direction to the fixed normal. Its normal and offset are within $O(\delta/(q\theta))$ of those of the fixed plane, so a grid of $O((q\theta)^{-3})$ planes suffices to put each stem into a $2\delta$ neighborhood of one of them.

[NEW ad7f84fa538999158]
Each selected stem had retained shading volume at least $\delta^{2+2\eta}/2$, by its integrated hair incidence lower bound and the cap $2\mu$. Thus for one plane the retained mass is at least $\delta^{C_\beta\eta} n\delta^2$ for a constant depending only on $\beta$. Restrict its tubes to a dyadic multiplicity level retaining a reciprocal logarithmic fraction of that mass, giving (a) and (b). For (c), write $m$ for the retained mass at this second level. Applying Cauchy–Schwarz there, near pairs at angle less than $\delta^{D_\beta\eta}$ contribute at most $O(\delta^{-\eta+D_\beta\eta\beta}\mu m)$; for large enough $D_\beta$ this is at most $m^2/(2|U|)$ since $\mu|U|\lesssim n\delta^2$. Far pairs contribute at most $O(n^2\delta^{3-D_\beta\eta})$. The new union therefore has volume at least $c\delta^{1+(2C_\beta+D_\beta)\eta}$, after absorbing the logarithmic loss into $C_\beta$. All powers lost are less than $\eps$ if $\eta$ is small enough, yielding the claimed lower bounds. For $\delta$ bounded away from zero one tube with at least average shading gives both lower bounds with a smaller $\kappa$, since the tube count is bounded at such scales.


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

[b0374]
By pigeonholing and replacing $\tubes_\rho$ by a subset $\tubes_{\rho,1}$, we can find a $\approx_\delta 1$ refinement $(\tubes_1,Y_1)_\delta$ of $(\tubes,Y)_\delta$ so that $\tubes_{\rho,1}$ is a balanced cover of $\tubes_1$, and furthermore each set $(\tubes_1^{T_\rho},Y^\rho)_{\delta/\rho}$ is $\gtrapprox_\delta\delta^{\eta}\gtrapprox_\rho\rho^{10\eta/\eps}$ dense.

[b0375]
Let $\eps_1=\eps{\boldsymbol{\beta}}/1600$. Apply Proposition \ref{slabWolffFactoring} with $\eps_1$ in place of $\eps$ to each set $\tubes_1^{T_\rho}$; this gives us a collection of convex sets $\mathcal{W}_{T_\rho}$ that factors  a $(\delta/\rho)^{\eps_1}$-fraction of $\tubes_1^{T_\rho}$  (abusing notation, we continue to use $\tubes_1^{T_\rho}$ to denote this $(\delta/\rho)^{\eps_1}$-fraction) from below with respect to the Frostman Slab Wolff axioms with error $(\delta/\rho)^{-\eps_1}\leq \delta^{-\eps_1}$.  We may do this, provided $\eta>0$ is selected sufficiently small depending on $\eps$ and $\eps_1$.

[b0376]
After further pigeonholing (which induces a further $\approx_\delta 1$ refinement $(\tubes_2,Y_2)_\delta$ of $(\tubes_1,Y_1)$ and replaces $\tubes_{\rho,1}$ by a subset $\tubes_{\rho,2}$), we may suppose that the convex sets in $\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$ all have common dimensions (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$; call these dimensions $s\times t\times 1$. We may also suppose that the value of $\FS(\tubes_2^{T_\rho})$ is the same (up to a factor of 2) for all $T_\rho\in\tubes_{\rho,2}$, and that the mass $\sum_{T\in\tubes[T_\rho]}|Y_2(T)| $ is the same (up to a factor of 2) for each $T_\rho\in\tubes_{\rho,2}$.

[b0377]
Let $\mathcal{W} = \bigcup_{T_\rho\in\tubes_\rho}\phi_{T_\rho}^{-1}(\mathcal{W}_{T_\rho})$. To summarize, the situation is as follows:
\begin{itemize}
\item[(i)] We have $\sum_{T\in\tubes_2[T_\rho]}|Y_2(T)|\gtrapprox_\delta \delta^{\eps_1}\sum_{T\in\tubes[T_\rho]}|Y(T)|$ for each $T_\rho\in\tubes_{\rho,2}$.
\item[(ii)] We have a collection $\mathcal{W}$ of convex sets of dimensions $s\times t\times 1$, with $\tubes_2 \prec \mathcal{W} \prec \tubes_\rho$.
\item[(iii)] For each $T_\rho\in\tubes_{\rho,2}$, the sets $\bigcup_{\tubes_2[W]}Y_2(T),\ W\in\mathcal{W}[T_\rho]$ are disjoint.
\item[(iv)] For each $W\in\mathcal{W}$, we have $\FS(\tubes_2^W)\leq\delta^{-\eps_1}.$
\end{itemize}

[b0378]
By Items (ii) and (iv), for each $T_\rho\in\tubes_\rho$ we have
\begin{equation}\label{crudeEstimateFSTubes2TRho}
\FS(\tubes_2^{T_\rho})\leq \Big(\sup_{W\in\mathcal{W}[T_\rho]}\FS(\tubes_2^W)\Big)\Big(\frac{|T_\rho|}{|W|}\Big)^{100} \leq \delta^{-\eps/2}\Big(\frac{|T_\rho|}{|W|}\Big)^{100}.
\end{equation}
The last term in the above inequality is an (intentionally) crude estimate for the number of essentially distinct $s\times t\times 1$ prisms that can fit inside a $\rho$-tube.

[b0379]
If $\Big(\frac{|T_\rho|}{|W|}\Big)^{100}\leq \delta^{-\eps/2}$, then Conclusion (B) holds with $(\tubes',Y')_{\delta} = (\tubes_2,Y_2)$ and $\tubes_\rho = \tubes_{\rho,2}$ and we are done.

[b0380]
\medskip

[b0381]
\noindent{\bf Step 2.}
We shall suppose henceforth that
\begin{equation}\label{WSignificantlySmallerTRho}
|W|\leq \delta^{\eps/200}|T_\rho|.
\end{equation}
Our goal is to prove the \eqref{conclusionBigVolumeInFactorFrostmanSlab} holds for an appropriate choice of $\alpha$.

[NEW a728b4218b717c83d]
Fix a retained $T_\rho$. By the per-parent factoring construction and Item (iii), the retained tubes shaded at a point belong to one prism of dimensions $s\times t\times1$. Their axes make angle $O(t)$ with its long axis. Normalizing $T_\rho$ takes the cap to radius $Ct/\rho\geq\delta/\rho$, since $t\gtrsim\delta$ and the transverse coordinates are scaled by $\sim\rho^{-1}$. Broadness therefore bounds the retained pointwise multiplicity by $\lesssim\delta^{-\eta}(t/\rho)^{\boldsymbol\beta}$ times the original multiplicity, with the trivial bound when $t/\rho$ is comparable to one. Integrate and use the mass lower bound in Item (i) to obtain
\[
t\gtrapprox_\delta \rho\,\delta^{(\eps_1+\eta)/\boldsymbol\beta}.
\]

[NEW a912a840120d84168]
By \eqref{WSignificantlySmallerTRho} and the preceding estimate, choosing $\eta\leq\eps_1/2$ gives
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta \delta^{\eps/200}(\rho/t)^2
\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}
\leq\delta^{\eps/400}
\end{equation}
for sufficiently small $\delta$, since $\eps_1=\eps\boldsymbol\beta/1600$. For $\delta$ bounded below decrease $\kappa$ in (A), since $\#\tubes\lesssim\delta^{-2-\eta}$ by the unit-ball test and one shading has volume at least $\delta^\eta|T|$.

[b0385]
\medskip

[b0386]
\noindent{\bf Step 3.}
Apply Lemma \ref{everySetHasARegularShadingLem} to replace each shading $Y_2(T),\ T\in\tubes_2$ with a regular sub-shading $Y_3(T)\subset Y_2(T)$. Define $\tubes_3=\tubes_2$. We say a point $x\in\bigcup_{T\in\tubes}Y(T)$ has \emph{survived} if
\[
\#\{T\in\tubes_3\colon x\in Y_3(T)\}\geq \kappa_0\delta^{2\eps_1} \#\{T\in\tubes\colon x\in Y(T)\}.
\]
Let $Y_4(T)\subset Y_3(T)$ consist of surviving points and let $\tubes_4=\tubes_3$; we will choose the constant $\kappa_0$ sufficiently small so that $(\tubes_4,Y_4)_{\delta}$ is a $\gtrapprox_\delta\delta^{\eps_1}$ refinement of $(\tubes_3,Y_3)$.

[b0387]
Observe that if the point $x$ has survived, then there is a unique prism $W\in\mathcal{W}$ with $x\in \bigcup_{T\in\tubes_3[W]}Y(T)$, and at least two tubes $T,T'\in \tubes_3[W]$ with $x\in Y_3(T),\ x\in Y_3(T')$ with $\angle(\dir(T),\dir(T'))\gtrapprox_\delta \delta^{\frac{2\eps_1}{\boldsymbol{\beta}}}\rho$.

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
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

[NEW aa41bedeb8c026d6a]
Put $U=\bigcup_T Y(T)$, $n=\#\tubes$ and $M=\sum_T|Y(T)|$, so $\mu|U|\leq M\leq 2\mu|U|$ and $M\gtrsim\delta^{2+\eta}n$. Choose an auxiliary exponent $0<p<1/10$ with $3(25+8/\beta)p<\eps$ and $8p<\beta$, and take $\eta\leq p$. Constants below may depend on $p,\beta$. For $\delta$ bounded below take $N=r=1$, $E_1=U$, and keep all original shadings, discarding empty-shaded tubes: the unit tube itself is its one segment, and the diameter and volume conclusions follow from $U\subset B(0,1)$ and the isodiametric bound. We work at sufficiently small $\delta$.

[NEW a79aea98ca81822b1]
Apply Proposition \ref{grainsDecompProp} with exponent $p$ to an open superset of $U$ in the unit ball having excess volume less than $(4K_p)^{-1}\delta^p|U|$, ignoring the boundary of the ball in the shadings. The pieces $E_G$ then cover a subset of $U$ of volume $\gtrsim\delta^p|U|$, each has volume $\lesssim\delta^{-p}|U|/H$, and each tube meets at most $K_p\delta^{-p}H^{1/3}$ pieces, where $H=\#\mathcal G$. Put $R=H^{-1/3}$ and $r=\max(100\delta,\delta^pR)$. Since every nonempty grain contains a ball of radius $100\delta$ and has diameter at most $K_pR$, we have $r\lesssim R$. Discard tube-piece incidences with volume $|Y(T)\cap E_G|<c\delta^{2+\eta+2p}R$; the tube-piece count bounds the total loss by $cK_p\delta^{2+\eta+p}n$, less than half the captured mass for small $c$.

[NEW afc1ee1fb49b5a531]
Partition space into cubes of side $r/100$. For each surviving tube-piece incidence keep its portion in the cube where it has largest volume. The tube meets only $O(1+R/r)$ cubes on a piece of diameter $O(R)$: its axis there runs through an interval of length $O(R)$ and the axis neighborhood has radius $\delta\leq r/100$. Each chosen portion thus has volume at least $c'\delta^{2+\eta+2p}r$, and this step retains a fraction $\gtrsim r/R\geq\delta^p$ up to a constant. For each tube and cube retain only the largest of these portions. At most $O(\delta^{-\eta-2p})$ compete, by disjointness of the pieces and the bound $O(\delta^2r)$ on the tube volume in the cube. In total this retains mass $\gtrsim\delta^{5p}M$. Color the cubes by coordinate residue classes so that cubes in one class are at distance greater than $200r$, and keep the class with greatest shaded mass. For each tube the remaining occupied cubes meet disjoint length-$r$ sub-tubes of that tube, separated by $100r$: the axial projections of points in a cube have length at most $\sqrt{3}r/100$, and the covering axial interval of length $r$ may be taken inside the original axis segment, using the sub-tube end caps at the endpoints. Each such cube carries just one grain label on that tube.

[NEW afda692d09a8e56ac]
Discard points at which the new multiplicity is less than $c''\delta^{5p}\mu$. This costs at most half the mass for small $c''$, and the remaining union has volume $\gtrsim\delta^{5p}|U|$. Partition that union by cube and original piece $E_G$. There are $O(Hr^{-3})=O(\delta^{-6})$ parts. Discard parts of volume below $\delta^{12}|U|$ and restrict to one dyadic range of part volumes retaining at least a reciprocal logarithmic fraction of the remaining measure. Label the nonempty parts $E_1,\ldots,E_N$ and keep all surviving incidences there. Their total volume is $\gtrsim\delta^{6p}|U|$, each has volume $\gtrsim\delta^{6p}|U|/N$, and the final mass is $\gtrsim\delta^{11p}M$. The pointwise multiplicity lower bound implies broadness with error $O(\delta^{-6p})$ by comparison with the input multiplicity. The cube and label choices give (d), after discarding empty segments.

[NEW a12a76d58b66253ca]
For the upper bound in (b), each part has diameter $D\leq 2r$ and lies within $100\delta$ of the zero set of a polynomial of degree at most $K_p$. The relevant zero-set points lie in a ball of radius $D+101\delta$ centered at any point of the part. Theorem \ref{WonkewThm} gives volume $O(\delta D^2)$ if $D\geq\delta$, and the isodiametric bound suffices if $D<\delta$. Also every part has volume $\lesssim\delta^{-p}|U|/H$, so $N\gtrsim\delta^{7p}H$ and $r\gtrsim\delta^{4p}N^{-1/3}$.

[NEW a0d3059b959944d73]
Each tube meets at most $O(r^{-1})$ parts in its surviving shading. Hence some part $E_i$ receives incidences from at most $O(n/(rN))$ tubes. At every point in that part the angular cap estimate, applied to the two antipodal caps of radius $\delta^{8p/\beta}$, guarantees $\gtrsim\delta^{10p}\mu^2$ ordered pairs at acute axis angle at least $\delta^{8p/\beta}$. Each such pair overlaps in volume $O(\delta^{3-8p/\beta})$. Integrating over $E_i$ and using $|U|\gtrsim\delta^{2+p}n/\mu$ yields
\[
\delta^{17p+2}\mu n/N\lesssim \delta^{3-8p/\beta}(n/(rN))^2.
\]
With the lower bound on $r$, this implies $N^{1/3}\lesssim\delta^{1-(25+8/\beta)p}n/\mu$. The choice of $p$ gives all the desired exponents, after increasing $K$ and taking $\delta$ sufficiently small for the mass refinement.


### `cDAndcEAreTrue` (Theorem 1.9) after this entry, in full

[b0037]
\begin{thm}\label{cDAndcEAreTrue}
The statements $\cD(0,0)$ and $\cE(0,0)$ are true.
\end{thm}

[NEW a8471cd6aa26eb1fc]
For nonempty families let $n=\#\tubes$. Essential distinctness gives $n\lesssim\delta^{-4}$, and $\FS(\tubes)\lesssim\delta^{-2}$ since a slab containing any tube has volume at least $|T|$. Also $\CKT(\tubes)\geq1$ by the test on an individual tube. Thus the factor raised to $-\sigma$ in either assertion has base $O(\delta^{-5})$. By Lemma \ref{positiveScaleBootstrap}, both assertions hold at every positive $\sigma$ with $\omega=0$. For any $\eps>0$ choose $0<\sigma\leq\min(2/3,\eps/10)$ and apply both positive-$\sigma$ estimates with loss $\eps/2$. This gives $\cD(0,0)$ and $\cE(0,0)$.


### `WolffHairbrush` (Proposition 1.8) after this entry, in full

[b0035]
\begin{prop}\label{WolffHairbrush}
$\cD(1/2,0)$ is true.
\end{prop}

[NEW a24b4ab42e972edd3]
Apply Lemma \ref{positiveScaleBootstrap} with $\sigma=1/2$.


## Obligations

### O-patch:EiContainedInPlane

Is the proof of `EiContainedInPlane` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:grainsDecompBroad

Is the proof of `grainsDecompBroad` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:cDAndcEAreTrue

Is the proof of `cDAndcEAreTrue` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:WolffHairbrush

Is the proof of `WolffHairbrush` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:positive-scale-bootstrap

Is the proof of the new unit `new:positive-scale-bootstrap` (operation above) a complete and correct proof of its statement?

### O-ref:boundSvsT@b0388

The kept passage below (block b0388 of `bigVolOrFactorFrostmanSlabLem`) refers to `boundSvsT`. That label was defined by text this entry removes and is now defined by the new block a912a840120d84168 of `bigVolOrFactorFrostmanSlabLem`. Does the passage still hold, read with the new text in place of the old?

Old text of `boundSvsT`:

[REMOVED b0384]
Comparing \eqref{WSignificantlySmallerTRho} and \eqref{tAlmostAsBigRho}, we see that the prisms in $\mathcal{W}$ must be flat, i.e.
\begin{equation}\label{boundSvsT}
s \sim t^{-1}|W| \lesssim t^{-1} \delta^{\eps/200}\rho^2 \lessapprox_\delta \delta^{\frac{\eps}{200}-\frac{4\eps_1}{\boldsymbol{\beta}}}t \leq \delta^{\frac{\eps}{400}}t.
\end{equation}

New text of `boundSvsT`:

[NEW a912a840120d84168]
By \eqref{WSignificantlySmallerTRho} and the preceding estimate, choosing $\eta\leq\eps_1/2$ gives
\begin{equation}\label{boundSvsT}
s/t\lessapprox_\delta \delta^{\eps/200}(\rho/t)^2
\lessapprox_\delta\delta^{\eps/200-3\eps_1/\boldsymbol\beta}
\leq\delta^{\eps/400}
\end{equation}
for sufficiently small $\delta$, since $\eps_1=\eps\boldsymbol\beta/1600$. For $\delta$ bounded below decrease $\kappa$ in (A), since $\#\tubes\lesssim\delta^{-2-\eta}$ by the unit-ball test and one shading has volume at least $\delta^\eta|T|$.

Kept passage:

[b0388]
For each $T\in\tubes_4$, let $S(T)\supset T$ be the $\delta\times \frac{t}{s}\delta \times 1$ prism with coaxial line $T$, and plane parallel to $\Pi(W)$, where $W\in\mathcal{W}$ is the unique prism covering $T$. Recall that by \eqref{boundSvsT}, we have $\frac{t}{s}\delta\geq \delta^{1-\frac{\eps}{400}}.$
A Cordoba style $L^2$ argument (see i.e.~Lemma \ref{cordobaLem} and its proof for an example of a similar argument) shows that for each $T\in\tubes_4$,
\[
\Big|S(T)\cap\bigcup_{T\in\tubes_3}Y_3(T)\Big|\gtrapprox_\delta \delta^{4\eps_1}\frac{|Y_4(T)|}{|T|}|S|.
\]
Let $b = \frac{t}{s}\delta\geq \delta^{1-\eps/400}$. Applying Lemma \ref{inflateTubesToSlabsLem}, we obtain Conclusion (A) for $\alpha = \eps {\boldsymbol{\omega}}/500$, provided we select $\eta>0$ sufficiently small.
\end{proof}


## Text the new blocks refer to

`WonkewThm` is defined in block b0710 of `WonkewThm` (Theorem A.2), statement:

[b0710]
\begin{thm}\label{WonkewThm}
Let $Z=Z(Q)\subset\RR^n$ be an algebraic variety of dimension $d$. Let $B\subset\RR^n$ be a ball of radius $r$. Then there exists a constant $K$ depending only on $n$ so that for all $0<\rho\leq r$,
\[
|N_{\rho}(Z\cap B)|\leq K (\deg Q)^n \rho^{n-d}r^d.
\]
\end{thm}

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

## Statements the kept paragraphs of the patched proofs cite

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`inflateTubesToSlabsLem`, block b0247 of `inflateTubesToSlabsLem` (Lemma 5.17):

[b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}
