# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Exact planar concentration and broadness by saturated scales
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 9dd15f11b18f446078293d3c671247d7beb0a0861952e9108ed9d94d64a9d42b (depth 3), 3238 lines, 60 pages
- resulting state: bb475fafcc369343d2c83c562c48ec5e51d3ecb9967d84732442550ef18e9833 (depth 4), 3172 lines, 59 pages
- cut: 66 lines (an entry must cut at least 54, one page)
- obligations: 2

## Operations

### Operation 1: patch `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Apply the unit brush and use fixed normal-velocity and midpoint bins to obtain the exact whole-tube plane.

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


### Operation 2: patch `findingGoodBroadness` (Lemma 7.8)

Submitter's reason (a hint, never evidence): Scan globally saturated cap scales; deleting all eligible caps leaves the earlier count test available in every later cap.

Removed by this operation (4 blocks):

[REMOVED b0342]
\begin{proof}
We will greedily construct a sequence of sets $\mathcal{V}=\mathcal{V}_0\supset\mathcal{V}_1\supset\ldots$ as follows. For each index $i\geq 1$, let $v_i$ be a unit vector and $r_i\in[\delta,1]$ a radius that maximizes the quantity
\begin{equation}\label{maximalityOfVR}
 r_i^{-\boldsymbol{\beta}}(\#\mathcal{V}_{i-1}\cap B(v_i,r_i)).
\end{equation}
Let $\mathcal{W}_i = \mathcal{V}_{i-1}\cap B(v_i,r_i)$ and let $\mathcal{V}_i = \mathcal{V}_{i-1}\backslash B(v_i,\ 100r_i)$. Note that $\#(\mathcal{V}_{i-1}\cap B(v_i,3r_i))\leq 100^{\boldsymbol{\beta}}(\#\mathcal{W}_i)$. Continue this process until $\#\mathcal{V}_i \leq \frac{1}{2}\#\mathcal{V}$.

[REMOVED b0343]
We claim that for each index $i$, each unit vector $v$, and each $r\geq \delta$, we have
\begin{equation}\label{nonConcentratedInsideWi}
\#(\mathcal{W}_i \cap B(v,r)) \leq 100 (r/r_i)^{\boldsymbol{\beta}}(\#\mathcal{W}_i).
\end{equation}
This will give Conclusion (ii). To verify \eqref{nonConcentratedInsideWi}, suppose to the contrary that \eqref{nonConcentratedInsideWi} failed for some pair $(v,r)$, then this would contradict the maximality of $(v_i,r_i)$ in \eqref{maximalityOfVR}.

[REMOVED b0344]
Note as well that since $r_i = 1$ is a valid choice of $r$, we have $\#\mathcal{W}_i\geq r_i^{\boldsymbol{\beta}}(\#\mathcal{V}_{i-1})\geq\frac{1}{2}r_i^{\boldsymbol{\beta}}(\#\mathcal{V})$. Finally, note that if $r_i\leq r_j \leq 2r_i$, then the balls $2B(v_i, r_i)$ and $2B(v_j, r_j)$ must be disjoint. Indeed, we may suppose that both $\mathcal{W}_i$ and $\mathcal{W}_j$ are non-empty. If $i<j$ then we must have $B(v_j,r_j)\cap B(v_i, 100r_i)^c\neq\emptyset$, while if $j<i$ then we must have $B(v_i,r_i)\cap B(v_i, 100r_j)^c\neq\emptyset$. In either case, since $r_i \leq r_j \leq 2r_i$, this means that $2B(v_i,r_i)\cap 2B(v_j,r_j)=\emptyset$.

[REMOVED b0345]
To conclude the proof, use dyadic pigeonholing to select a scale $\rho\in[\delta,1]$ so that $\# \bigcup_{i\colon \rho/2\leq r_i\leq \rho}\mathcal{W}_i\gtrsim(\log 1/\delta)^{-1}(\#\mathcal{V})$. This gives us the collection $\mathcal{B}$ of disjoint balls (it is harmless for us to replace each ball $B(v_i,r_i)$ with $B(v_i,\rho)$; as noted above, the balls remain disjoint).
\end{proof}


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

[NEW a4310e4367e2303e9]
Put $M=\sum_T|Y(T)|$. Select a dyadic multiplicity class retaining a fraction $\gtrsim(1+\log(2/\delta))^{-1}$ of $M$, using the essentially distinct phase count. Each retained point keeps its entire list of incident tubes. Let $\nu$ be the upper endpoint of the class. The original union bound gives $M\lesssim\nu\delta^{1-\eta}(1+\log(2/\delta))$. For $p=c_0\delta^{2\eta}$ with $c_0$ sufficiently small, the retained incidence is at least $p(\#\tubes)\delta^2$ and the union at most $p^{-1}\delta$. Their multiplicity is between $\nu/2$ and $\nu$ and their broadness error at most $p^{-1}$. Apply Lemma \ref{unitPlanarBrush} at $\tau=\delta$. It gives incidence $\gtrsim p^{C_\beta}\nu\delta$ among axes within $O(\delta)$ of a plane on the unit ball, with normal velocities $O(\delta)$.

[NEW a94045d4e3a5cd73e]
Keep a small fixed direction cap and an interval of length $\delta/100$ for the normal velocity, by incidence. Rotate the plane by $O(\delta)$ to contain a representative direction from that class. The cap radius can be taken sufficiently small that all retained velocities along the new unit normal have magnitude at most $\delta/10$: the normal change is $O(\delta)$ and each direction is close to the representative. The signed midpoint offsets from the rotated plane are still $O(\delta)$. Keep one interval of length $\delta/10$ for these offsets and translate the plane to its midpoint. The whole retained unit axes now lie within distance $\delta$ of it. Hence their radius-$\delta$ tubes lie in its $2\delta$ neighborhood. These selections cost fixed factors.

[NEW a8a4c131ce837c305]
Pigeonhole the new shade multiplicity and restrict the shades to its chosen class. The incidence is $\gtrsim p^{C_\beta}\nu\delta/(1+\log(2/\delta))$ and the multiplicity is at most $\nu$, so the union has the required lower volume. The previous bound on $M$ also gives the required incidence relative to $M$, with both losses absorbed by taking $\eta$ sufficiently small compared with $\eps$ and $1/C_\beta$. Assign empty shades to any other tubes contained in the same neighborhood.


### `findingGoodBroadness` (Lemma 7.8) after this entry, in full

[b0341]
\begin{lem}\label{findingGoodBroadness}
Let $\delta>0$ and let $\mathcal{V}$ be a set of vectors in $\RR^n$ pointing in $\delta$-separated directions. Then there exists a scale $\rho\in[\delta,1]$; a set $\mathcal{B}$ of disjoint balls $B\subset S^{n-1}$ of radius $\rho$; and sets $\mathcal{V}_B\subset\mathcal{V}\cap B$ so that the following holds.
\begin{itemize}
\item[(i)] Each set $\mathcal{V}_B$ has cardinality $\gtrsim \rho^{\boldsymbol{\beta}}(\#\mathcal{V})$.
\item[(ii)] $\mathcal{V}_B$ is broad with error $100$ at scales $\geq\delta$ inside $B$.
\item[(iii)] $\bigcup_{\mathcal{B}} \mathcal{V}_B \gtrsim (\log 1/\delta)^{-1}(\#\mathcal{V})$.
\end{itemize}
\end{lem}

[NEW a0ee1dfe225a9461c]
Write $N=\#\mathcal V$, choose $\kappa>0$ with $(1+\kappa)^{2\boldsymbol\beta}<10$, and fix $c=(4C_n)^{-1}$ where $C_n$ radius-one caps cover the sphere. Scan increasing radii from $\delta$ to $(1+\kappa)^{-1}$ with consecutive ratio at most $1+\kappa$. At each radius $r$, call a cap eligible if it contains at least $cNr^{\boldsymbol\beta}$ live labels. Take a maximal $\kappa r$-separated net of eligible centers, enlarge their caps to radius $R=(1+\kappa)r$, and remove their union from the live set. Each eligible cap lies in this union, so at subsequent stages every cap at an earlier radius has count below its threshold.

[NEW a9bde74fcaed683ac]
Use the live labels of each enlarged cap as its output. A test of radius $u<r/(1+\kappa)$ rounds up to an earlier radius at most $(1+\kappa)u$. Its count divided by the output population is therefore at most $(1+\kappa)^{2\boldsymbol\beta}(u/R)^{\boldsymbol\beta}$. For larger $u$ this bound follows from the full output count. The enlarged caps have a bounded conflict degree by center separation. Keep one disjoint color by mass at each radius, retaining a fixed fraction of its removed labels.

[NEW a07ed4d83427d5083]
If at least half the labels survive the scan, one radius-one cap holds at least $N/(2C_n)$ of them. Its small-radius tests round up to a scanned radius and the other tests use the full count, giving the same broadness bound. This also handles $\delta>(1+\kappa)^{-1}$ with no scan. In either case one of the $O_{\boldsymbol\beta}(1+\log(1/\delta))$ output radii retains the required count. Every selected cap has population $\gtrsim R^{\boldsymbol\beta}N$ by eligibility or by the last radius-one choice.


## Obligations

### O-patch:EiContainedInPlane

Is the proof of `EiContainedInPlane` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:findingGoodBroadness

Is the proof of `findingGoodBroadness` printed above under "after this entry, in full" a complete and correct proof of its statement?

## Text the new blocks refer to

`unitPlanarBrush` is defined in block a731dd1792a56d5b6 of `new:unit-planar-brush` (Lemma N1.8), statement:

[a731dd1792a56d5b6]
\label{unitPlanarBrush}
For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.
