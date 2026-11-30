# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Exact planar concentration for nonempty families and angular saturation
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 9dd15f11b18f446078293d3c671247d7beb0a0861952e9108ed9d94d64a9d42b (depth 3), 3238 lines, 60 pages
- resulting state: 7bc542b6689fcd5aac48040d54dba16a706236d2bb6e383c80d90798a1cd976d (depth 4), 3176 lines, 59 pages
- cut: 62 lines (an entry must cut at least 54, one page)
- obligations: 3

## Operations

### Operation 1: remove `EiContainedInPlane` (Lemma A.6)

Submitter's reason (a hint, never evidence): Explicitly require the nonempty tube family needed for a positive volume conclusion.

Removed: the statement below and its 5 proof blocks (95 lines).

[REMOVED b0737]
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


### Operation 2: add `new:exact-planar-concentration` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Use the incidence brush with actual planar phase selection and prove every quantitative shade output.

New lemma, label `EiContainedInPlane`, printed as Lemma N4.1.

[NEW a9d7bd5ebf16b3589]
\label{EiContainedInPlane}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be nonempty and $\delta^\eta$ dense and broad with error $\leq \delta^{-\eta}$ (and exponent $\beta$). Suppose that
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

[NEW a4310e4367e2303e9]
Put $M=\sum_T|Y(T)|$. Select a dyadic multiplicity class retaining a fraction $\gtrsim(1+\log(2/\delta))^{-1}$ of $M$, using the essentially distinct phase count. Each retained point keeps its entire list of incident tubes. Let $\nu$ be the upper endpoint of the class. The original union bound gives $M\lesssim\nu\delta^{1-\eta}(1+\log(2/\delta))$. For $p=c_0\delta^{2\eta}$ with $c_0$ sufficiently small, the retained incidence is at least $p(\#\tubes)\delta^2$ and the union at most $p^{-1}\delta$. Their multiplicity is between $\nu/2$ and $\nu$ and their broadness error at most $p^{-1}$. Apply Lemma \ref{unitPlanarBrush} at $\tau=\delta$. It gives incidence $\gtrsim p^{C_\beta}\nu\delta$ among axes within $O(\delta)$ of a plane on the unit ball, with normal velocities $O(\delta)$.

[NEW a94045d4e3a5cd73e]
Keep a small fixed direction cap and an interval of length $\delta/100$ for the normal velocity, by incidence. Rotate the plane by $O(\delta)$ to contain a representative direction from that class. The cap radius can be taken sufficiently small that all retained velocities along the new unit normal have magnitude at most $\delta/10$: the normal change is $O(\delta)$ and each direction is close to the representative. The signed midpoint offsets from the rotated plane are still $O(\delta)$. Keep one interval of length $\delta/10$ for these offsets and translate the plane to its midpoint. The whole retained unit axes now lie within distance $\delta$ of it. Hence their radius-$\delta$ tubes lie in its $2\delta$ neighborhood. These selections cost fixed factors.

[NEW a8a4c131ce837c305]
Pigeonhole the new shade multiplicity and restrict the shades to its chosen class. The incidence is $\gtrsim p^{C_\beta}\nu\delta/(1+\log(2/\delta))$ and the multiplicity is at most $\nu$, so the union has the required lower volume. The previous bound on $M$ also gives the required incidence relative to $M$, with both losses absorbed by taking $\eta$ sufficiently small compared with $\eps$ and $1/C_\beta$. Assign empty shades to any other tubes contained in the same neighborhood.

[NEW ad25f0e900c5721c2]
For a nonempty tube family the density test in Corollary \ref{LemEiContainedInPlaneRescaled} gives positive incidence. In its radius-$r$ local normalization the fine radius is $\delta/r$ and volumes in the normalized coordinates are multiplied by $r^3$ to return to physical space. The incident mass fraction and multiplicity comparison have the same form in either chart, and $r^3(\delta/r)^{1+\eps}\ge\delta^{1+\eps}r^2$.


### Operation 3: patch `findingGoodBroadness` (Lemma 7.8)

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

### O-proof:new:exact-planar-concentration

Is the proof of the new unit `new:exact-planar-concentration` (operation above) a complete and correct proof of its statement?

### O-patch:findingGoodBroadness

Is the proof of `findingGoodBroadness` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:EiContainedInPlane@b0743

The kept passage below (block b0743 of `frame:A`) refers to `EiContainedInPlane`. That label was defined by text this entry removes and is now defined by the new block a9d7bd5ebf16b3589 of `new:exact-planar-concentration`. Does the passage still hold, read with the new text in place of the old?

Old text of `EiContainedInPlane`:

[REMOVED b0737]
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

New text of `EiContainedInPlane`:

[NEW a9d7bd5ebf16b3589]
\label{EiContainedInPlane}
Let $\eps,\beta>0$. Then there exists $\kappa,\eta>0$ so that the following holds.  Let $(\tubes,Y)_\delta$ be nonempty and $\delta^\eta$ dense and broad with error $\leq \delta^{-\eta}$ (and exponent $\beta$). Suppose that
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

Kept passage:

[b0743]
Next, we record the following re-scaled variant of Lemma \ref{EiContainedInPlane}


## Text the new blocks refer to

`LemEiContainedInPlaneRescaled` is defined in block b0744 of `LemEiContainedInPlaneRescaled` (Corollary A.7), statement:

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

`unitPlanarBrush` is defined in block a731dd1792a56d5b6 of `new:unit-planar-brush` (Lemma N1.8), statement:

[a731dd1792a56d5b6]
\label{unitPlanarBrush}
For $0<\tau\le1$, consider $n\ge1$ radius-$\tau$ neighborhoods of segments of length at least one, with all shades in one unit ball. Suppose these shades have incidence at least $pn\tau^2$, multiplicity in $[p\nu,\nu]$ on their union, broadness with exponent $\beta$ and error at most $p^{-1}$, and union $V$ of volume at most $p^{-1}\tau$. For $0<p<1/2$ there is a slab of thickness $O(\tau)$ in which a subfamily has incidence $\gtrsim p^{C_\beta}\nu\tau$ with axes within $O(\tau)$ of its plane on the ball and directions within angle $O(\tau)$ of it.
