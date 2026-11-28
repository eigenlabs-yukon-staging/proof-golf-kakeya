# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Integrated hairbrush incidences in the planar concentration lemma
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 0290d795f9862a79a6a137e2e39e8fb6b936bd8c2639ac2da4ea89c798bfa211 (depth 3), 4428 lines, 82 pages
- resulting state: 5305cbeaf165fa7815f0c7a87acd11397288f0abfd1734d8d385296a67b38da1 (depth 4), 4373 lines, 81 pages
- cut: 55 lines (an entry must cut at least 54, one page)
- obligations: 3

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


## Obligations

### O-patch:EiContainedInPlane

Is the proof of `EiContainedInPlane` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:bigVolOrFactorFrostmanSlabLem

Is the proof of `bigVolOrFactorFrostmanSlabLem` printed above under "after this entry, in full" a complete and correct proof of its statement?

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

The new text refers to nothing outside its own unit.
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
