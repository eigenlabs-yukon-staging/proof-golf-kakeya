# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Tangent strip overlap and local prism loads
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 9dd15f11b18f446078293d3c671247d7beb0a0861952e9108ed9d94d64a9d42b (depth 3), 3238 lines, 60 pages
- resulting state: 7ca8d870e2f8615099921f7643e6de597d4781a40490b637798a51d54a7c4140 (depth 4), 3140 lines, 59 pages
- cut: 98 lines (an entry must cut at least 54, one page)
- obligations: 4

## Operations

### Operation 1: patch `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Control the convex upper test through direct tube-strip pair overlap and Cauchy--Schwarz on each tested subfamily.

Removed by this operation (2 blocks):

[REMOVED b0175]
By Fubini, we can find a line segment $L\subset [0,\frac{a}{b\theta}]\times[0,1]\times[0,1]$ pointing in direction $v'$, with $|L\cap\phi_Q(E')|\geq|\phi_Q(E')|$; here the left $|\cdot|$ denotes one-dimensional Lebesgue measure, while the right $|\cdot|$ denotes three-dimensional Lebesgue measure. Let $y_1,\ldots,y_N$, $N\gtrsim \frac{b\theta}{a}|L\cap\phi_Q(E')| \gtrapprox_a \lambda \frac{b\theta}{a}$ be a $\frac{a}{b\theta}$-separated subset of $L\cap\phi_Q(E')$, and let
\[
\mathcal{S} = \big\{\phi_Q\big(P_{y_i}\cap B(x,b')\big)\colon i=1,\ldots,N\big\}.
\]
$\mathcal{S}$ is a set of convex subsets of $\RR^3$, each of which is comparable to a $\frac{a}{b\theta}\times 1\times 1$ slab. Each $S\in\mathcal{S}$ has a $\gtrapprox_a \lambda$-dense shading (the shading is the set $\phi_Q\big(Y(P_{y_i})\cap B(x,b')\big)$), so in particular the pair $(\mathcal{S},Y)_{\frac{a}{b\theta}\times 1\times 1}$ is $\gtrapprox_a\lambda$ dense.

[REMOVED b0176]
We claim that $\CKT(\mathcal{S})\lesssim 1$. To verify this, let $W\subset\RR^3$ be a convex set, and suppose $\#\{S\in\mathcal{S}\colon S\subset W\}=M$. We need to show that
\begin{equation}\label{boundOnM}
M\lesssim |W||S|^{-1}.
\end{equation}
 If $M=0$ there is nothing to prove. If $M=1$, then clearly $|W|\geq|S|$. Suppose instead that $M\geq 2$. Then $|W\cap L|\geq (M-1)\frac{a}{b\theta}\geq\frac{M}{2b\theta}\gtrsim M|S|$, since $W\cap L$ contains at least $M$ points on $L$ that are $\frac{a}{b\theta}$-separated. On the other hand, since $\mathcal{S}[W]$ is non-empty, we know that $W$ contains a $\frac{a}{b\theta}\times 1\times 1$ prism $S\in \mathcal{S}[W]$ whose normal direction makes angle $\leq\frac{1}{50}$ with the direction of $v$ (whose projection to the $(z_2, z_3)$-plane is $v'$, i.e.~the direction of $L$). Since $W$ is convex, $W$ contains the convex hull of $S\cup (W\cap L)$, which has three-dimensional volume $\gtrsim |W\cap L|\gtrsim M|S|$. Thus $|W|\gtrsim M|S|,$ which gives \eqref{boundOnM}.


### Operation 2: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Direct estimate.

Removed by this operation (15 blocks):

[REMOVED b0202]
\medskip
\noindent{\bf Step 2.} As noted above, each set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$ tube. Let $\tubes_W$ be a maximal, essentially distinct subset of $\{N_{\tilde b}(P^W)\colon P^W\in\mathcal{P}_1^W\}$. For each $T\in\tubes_W$, define the shading
\[
Y(T) = T\cap \bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W).
\]
Then \eqref{densityOfTildeBNbhd} says that $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim  a^{\eta_1}$ dense. After pigeonholing and refining  $\mathcal{W}$ and $\tubes_W$ (which induces a refinement on $\mathcal{P}_1^W$), we can ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same (up to a factor of 2) for each $T\in\tubes_W, W\in \mathcal{W}$. Abusing notation, we continue to refer to these refined sets as $\mathcal{W}, \tubes_W$ and $\mathcal{P}_1^W$.

[REMOVED b0203]
At this point, $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, and we still have $\FS(\mathcal{P}_1^W)\lessapprox_a a^{-2\eta_1}.$ Since $\tubes_W$ is a balanced cover of $\mathcal{P}_1^W$, by Remark  \ref{FrostmanWolffInheritedUpwardsDownwards}(A) (i.e.~Frostman Wolff constants are inherited upwards), we have that $\tilde\ell := \max_{W\in\mathcal{W}}\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Finally, define $\tilde m := \max_{W\in\mathcal{W}} \CKT(\tubes_W)$.

[REMOVED b0204]
\medskip
\noindent{\bf Step 3.} At this point, we have covered our set of prisms $\mathcal{P}_1$ by a collection of convex sets $\mathcal{W}$. For each rescaled set $\mathcal{P}_1^W$, we have located a collection of tubes $\tubes_W$, whose shadings are almost full. The relation between the volumes of these objects is as follows:
\begin{equation}\label{relationVolumePWT}
\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big| \sim |W|\Big|\bigcup_{P^W\in\mathcal{P}_1^W}Y_1^W(P^W)\Big| \geq |W|\Big|\bigcup_{T\in\tubes_W}Y(T)\Big|.
\end{equation}

[REMOVED b0205]
Our next task is to estimate the volume of $\bigcup_{\tubes_W}Y(T)$. First we consider the case where $\tilde b \leq a^{\eps/5}$. In this case, $(\tubes_W,Y)_{\tilde b}$ is $\gtrsim {\tilde b}^{5\eta_1/\eps}$ dense, and $\FS(\tubes_W)\lessapprox_a {\tilde b}^{-10\eta_1/\eps}$. If $\eta_1$ is selected sufficiently small depending on $\eta_0$ and $\eps$ (for example, $\eta_1 = \eps\eta_0/20$ will suffice), then we can apply the estimate $\TcE(\sigma,\omega)$ with $\eps/2$ in place of $\eps$ to conclude that
\begin{equation}\label{volumeBdUnionTildeP}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \gtrsim  \tilde b^{\omega+\eps/2}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2}\tilde \ell (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}\\
& \gtrapprox_a a^{\eps/2+2\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\tubes_W)|T|\Big(\tilde m^{-3/2} (\#\tubes_W)|T|^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}
On the other hand, if $\tilde b  \geq a^{\eps/5}$, then the estimate \eqref{volumeBdUnionTildeP} follows from the fact that for every $T\in\tubes_W$ we have
\begin{equation}
\begin{split}
\Big|\bigcup_{T\in\tubes_W}Y(T)\Big| & \geq |Y(T)| \gtrsim a^{\eta_1}{\tilde b}^2\geq a^{\eps/2},
\end{split}
\end{equation}
which is stronger than \eqref{volumeBdUnionTildeP}.

[REMOVED b0206]
\medskip

[REMOVED b0207]
\noindent{\bf Step 4.}
We have estimated the volume of $\bigcup_{\tubes_W}Y(T)$ for each $W\in\mathcal{W}$. Our next task is to combine these estimates in order to estimate the volume of $\bigcup_{P\in\mathcal{P}}Y(P)$.

[REMOVED b0208]
We know that each prism $W\in\mathcal{W}$ has the same dimensions up to a factor of 2; call these dimensions $s\times t\times 1$. Then for each $W\in\mathcal{W}$ and each $T\in \tubes_W$, we have that $\phi_W^{-1}(T)$ is comparable to a rectangular prism of dimensions $s\tilde b\times t\tilde b\times 1$.

[REMOVED b0209]
Let $\hat{\mathcal{P}}_W=\{ \phi_W^{-1}(T)\colon T\in\tubes_W\}$, i.e.~$\hat{\mathcal{P}}_W$ is a set of $s\tilde b\times t\tilde b\times 1$ prisms contained in $W$; $|T|\sim|\hat P|/|W|$; and $\#\hat{\mathcal{P}}_W=\#\tubes_W$. For each $W\in\mathcal{W}$ and each $\hat P =  \phi_W^{-1}(T) \in \hat{\mathcal{P}}_W$, define the natural shading $\hat Y(\hat P) = \phi_W^{-1}(Y(T))$.

[REMOVED b0210]
\eqref{disjointnessOfP1} allows us to combine the (rescaled) volume estimates \eqref{relationVolumePWT} and \eqref{volumeBdUnionTildeP} from each $W\in\mathcal{W}$. Defining $\hat{\mathcal{P}}=\bigsqcup \hat{\mathcal{P}}_W$, we have
\begin{equation}\label{volumeEstimateY2T}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a |W| \sum_{W\in\mathcal{W}}\Big[a^{\eps/2+\eta_1\sigma}b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}}_W)\frac{|\hat P|}{|W|}\Big(\tilde m^{-3/2} (\#\hat{\mathcal{P}}_W)\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\Big].\\
& \approx_a a^{\eps/2+\eta_1\sigma} b^{\omega}\tilde m^{-1}(\#\hat{\mathcal{P}})|\hat P|\Big(\tilde m^{-3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}.
\end{split}
\end{equation}

[REMOVED b0211]
\medskip

[REMOVED b0212]
\noindent{\bf Step 5.} To understand the RHS of \eqref{volumeEstimateY2T} we must estimate $\tilde m$. Recall that in Step 2, we have pigeonholed to ensure that $\#\mathcal{P}_1^W[T]$ is roughly the same for each $T\in\tubes_W,\ W\in\mathcal{W}$. Thus each $\hat P\in\hat{\mathcal{P}}$ satisfies $\#\mathcal{P}_1[\hat P]\approx_a \frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}$. Thus we have
\begin{equation}\label{estimateForTildeM}
\tilde m \lessapprox_a m \frac{|\hat P|}{|P|}\frac{\#\hat{\mathcal{P}}}{\#\mathcal{P}_1}.
\end{equation}
Thus we can estimate the RHS of \eqref{volumeEstimateY2T} as follows.
\begin{equation}\label{secondEstimateBigcupCalP}
\begin{split}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big| & \gtrapprox_a a^{\eps/2+\eta_1\sigma} b^{\omega}m^{-1}(\#\mathcal{P}_1)|P|
\Big( m^{-3/2}\Big(\frac{|P|}{|\hat P|}\frac{\#\mathcal{P}_1}{\#\hat{\mathcal{P}}}\Big)^{3/2} \frac{\#\hat{\mathcal{P}}}{\#\mathcal{W}}\Big(\frac{|\hat P|}{|W|}\Big)^{1/2} \Big)^{-\sigma}\\
&
\gtrapprox_a a^{\eps/2+3\eta_1} b^{\omega}m^{-1}(\#\mathcal{P})|P|
\Big( m^{-3/2} (\#\mathcal{P})|P|^{1/2}\Big)^{-\sigma}\\
&\qquad\qquad\qquad\qquad\qquad\cdot \Big[(\#\mathcal{W})|W|^{1/2}\Big]^{\sigma}\Big[\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2}\Big]^{-\sigma}.
\end{split}
\end{equation}
In the above computation, we used the fact that $\#\mathcal{P}_1\gtrapprox_a\delta^{-\eta_1}(\#\mathcal{P}).$

[REMOVED b0213]
\medskip

[REMOVED b0214]
\noindent{\bf Step 6.}
Compare the RHS of \eqref{secondEstimateBigcupCalP} with \eqref{desiredIneqForPropEiffF}. It remains to analyze the final two terms on the RHS of \eqref{secondEstimateBigcupCalP}. We begin with the penultimate term. Since the sets in $\mathcal{W}$ are convex and have diameter $\sim 1$, each $W\in\mathcal{W}$ is contained in a slab of volume  $O(|W|^{1/2})$. Thus
\[
\#\mathcal{P}_1[W] \lesssim \FS(\mathcal{P})|W|^{1/2}(\#\mathcal{P}).
\]
Since $\#\mathcal{P}_1[W]\approx_a \frac{\#\mathcal{P}_1}{\#\mathcal{W}}\gtrapprox_a a^{\eta_1} \frac{\#\mathcal{P}}{\#\mathcal{W}}$, we conclude that $(\#\mathcal{W})|W|^{1/2}\gtrapprox_a a^{\eta_1} \FS(\mathcal{P})^{-1}=a^{\eta_1}\ell^{-1}$.

[REMOVED b0215]
\medskip

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip


### Operation 3: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Direct estimate.

Removed by this operation (4 blocks):

[REMOVED b0196]
\begin{proof}[Proof of Proposition \ref{EiffF}]
It suffices to prove that $\TcE(\sigma,\omega)\implies \cF(\sigma,\omega)$. Fix $0 <\sigma\leq 2/3,\ \omega> 0$, and suppose $\TcE(\sigma,\omega)$ is true. Fix $\eps>0$. Then there exists $\eta_0>0$ so that the volume estimate \eqref{TCEEstimate} holds for all pairs $(\tubes,Y)_{\delta}$ that are $\delta^{\eta_0}$ dense and satisfy $\FS(\tubes)\leq\delta^{-\eta_0}$.

[REMOVED b0197]
Let $\kappa,\eta>0$ be quantities to be determined below. Let $0<a\leq b\leq 1$ and let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^{\eta}$ dense. Our goal is to prove that
\begin{equation}\label{desiredIneqForPropEiffF}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \kappa a^\eps b^{\omega}m^{-1}(\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}D^{-\sigma},
\end{equation}
with $m,\ell$, and $D$ as defined in \eqref{defnOfD}.

[REMOVED b0198]
\medskip

[REMOVED b0199]
\noindent {\bf Step 1.}
Let $\eta_1$ be a small quantity to be determined later (we will select $\eta_1$ very small compared to $\eta_0$, and $\eta$ very small compared to $\eta_1$). We will choose $\eta>0$ sufficiently small so that we can apply Lemma \ref{isolatePrismsBroad} with $\eta_1/4$ in place of $\eps$ to $(\mathcal{P},Y)_{a\times b \times 1}$. Denote the output of that lemma by $(\mathcal{P}_1,Y_1)_{a\times b\times 1}$ and $\mathcal{W}$. By Conclusion (B) of Lemma \ref{isolatePrismsBroad} we have $\FS(\mathcal{P}_1^{W})\leq a^{-\eta_1/4}$ for each $W\in\mathcal{W}_1$. By Conclusion (E) of Lemma \ref{isolatePrismsBroad}, we have
\begin{equation}\label{disjointnessOfP1}
\Big|\bigcup_{P\in\mathcal{P}}Y(P)\Big|\geq \sum_{W\in\mathcal{W}}\Big|\bigcup_{P\in\mathcal{P}_1[W]}Y_1(P)\Big|.
\end{equation}


### Operation 4: patch `findingGoodBroadness` (Lemma 7.8)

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


### `OnePrismWithTangentPlanes` (Lemma 5.10) after this entry, in full

[b0166]
\begin{lem}\label{OnePrismWithTangentPlanes}
Let $0<a\leq b\leq c$ and let $\lambda>0$. Let $P_0$ be a $a\times b\times c$ prism with shading $Y_0(P_0)$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that $|Y_0(P_0)|\geq\lambda|P_0|$; $|Y(P)|\geq\lambda|P|$ for each $P\in\mathcal{P}$; and each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}.

Let $\theta\in[\frac{a}{b}, 1]$, and suppose that
\[
\theta \leq \theta_{\operatorname{min}}:= \frac{a}{b} + \inf_{x\in Y_0(P_0)} \sup_{P\in \mathcal{P}_Y(x)} \angle\big(\Pi(P_0),\Pi(P)\big).
\]
Then
\begin{equation}\label{nbhdMostlyFullOnePrism}
\Big|N_{b \theta}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta}(P_0)|.
\end{equation}
\end{lem}

[b0169]
\begin{proof}
The argument is similar in spirit to Wolff's hairbrush argument from \cite{Wol95}. After dyadic pigeonholing, we can select a number $\theta_1\in[\theta, 1]$ and a set $Y'_0(P_0)\subset Y_0(P_0)$ with $|Y'_0(P_0)|\gtrapprox_a |Y_0(P_0)|$ so that
\[
\sup_{P\in \mathcal{P}_Y(y)} \angle\big(\Pi(P_0),\Pi(P)\big)\sim\theta_1\quad\textrm{for each}\ y\in Y_0'(P_0).
\]
Applying Lemma \ref{everySetHasARegularShadingLem} (and further refining $Y_0'(P_0)$ by a factor of 2), we may suppose that $Y_0'(P_0)$ is regular.

[b0170]
Let $b'=b\frac{\theta}{\theta_1}$; note that $a\leq b'\leq b$. Divide $P_0$ into sub-prisms of dimensions $a\times b'\times b'$; we have that $\gtrapprox \lambda \frac{|P|}{a (b')^2}$ of these sub-prisms intersect $Y(P)$. Thus to obtain \eqref{nbhdMostlyFull}, it suffices to show that for each $x\in Y'(P_0)$, we have
\begin{equation}\label{localizedNBThetaNbhdBd}
\Big|N_{b \theta}\big(P_0 \cap B(x,b')\big) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^3 (b \theta)(b')^2.
\end{equation}

[b0171]
Fix a choice of $x\in Y'(P_0)$. Our goal is to show that \eqref{localizedNBThetaNbhdBd} holds for this choice of $x$. Let $E = Y'(P_0)\cap B(x,b')$. Since the shading $Y'(P_0)$ is regular, we have $|E|\gtrapprox_a \lambda a(b')^2$. For each $y\in E$, let $P_y\in\mathcal{P}_Y(y)$ be a prism with $\angle(\Pi(P_0),\Pi(P))\sim\theta_1$.

[b0172]
$B(x,b')\cap \bigcup_{y\in E}P_y$ is contained in a prism of dimensions comparable to $b\theta \times b'\times b'$ that is concentric with the $a\times b'\times b'$ prism $B(x,b')\cap P$; denote this $b\theta\times b'\times b'$ prism by $Q$. Then $\phi_Q(B(x,b')\cap P)$ is comparable to a prism of dimensions $\frac{a}{b\theta}\times 1\times 1$. For notational convenience, we will select coordinates so that this prism is given by $\tilde P = [0, \frac{a}{b\theta}]\times[0,1]\times[0,1]$.

[b0173]
For each $y\in E$, we have that $\phi_Q(B(x,b')\cap P_y)$ is comparable to a $\frac{a}{b\theta}\times 1\times 1$ prism, and each such prism intersects the $(z_2,z_3)$-plane with angle $\sim 1$, i.e.~the projection of the normal vector $v_y$ of this prism to the $(z_2,z_3)$ plane has magnitude $\gtrsim 1$.
Since the shading of each $P_y\in\mathcal{P}$ is regular, we have that $\phi_Q \big(Y(P_y)\cap B(x,b')\big)$ is a subset of the prism $\phi_Q \big(P_y\cap B(x,b')\big)$ that has density $\gtrapprox_a\lambda$.

[b0174]
After pigeonholing, we can select a set $E'\subset E$ with $|E'|\gtrsim|E|$, so that for each $y\in E'$, $\phi_Q\big(P_y\cap B(x,b')\big)$ is comparable to a $\frac{a}{b\theta}\times 1\times 1$ prism whose normal vector $v_y$ makes angle $\leq 1/100$ with some fixed unit vector $v$, and the projection of $v$ to the $(z_2,z_3)$ plane has magnitude $\gtrsim 1$. Let $v'$ be the projection of $v$ to the $(z_2,z_3)$ plane.

[NEW a7a3bc03423da1c3c]
Put $t=a/(b\theta)$. The projection of $\phi_Q(E')$ perpendicular to $v'$ has area $O(t)$ whereas $|\phi_Q(E')|\gtrapprox_a\lambda t$. Fubini gives a fiber $L$ in direction $v'$ on which the intersection has length $\gtrapprox_a\lambda$. Take a maximal $t$-separated subset $\{z_i\}$ of this intersection, so $N\gtrapprox_a\lambda/t$. For each $i$, set $y_i=\phi_Q^{-1}(z_i)$, $S_i=\phi_Q(P_{y_i}\cap B(x,b'))$ and $Y(S_i)=\phi_Q(Y(P_{y_i})\cap B(x,b'))$. Use the multiset $\mathcal S$ of these shaded slabs. By the preceding local bounds these sets have volume comparable to $t$ and their shades have density $\gtrapprox_a\lambda$.

[NEW a38319d78d4e5d0b7]
Each $S_i$ is contained in a strip $|s-f_i(z)|\le Ct$ with $s$ along $L$ and affine $f_i$ in the two remaining coordinates. Restrict the strips to the common bounded region of the slabs. Their slopes are bounded by the fixed normal sector. At the transverse coordinate of $L$ the two strip functions differ by at least $|z_i-z_j|-O(t)$. Thus, if the strips meet in the bounded region and $|z_i-z_j|\gg t$, their slope difference has magnitude $\gtrsim |z_i-z_j|$. Their overlap has volume $O(t\min(1,t/|z_i-z_j|))$ by integrating in the direction of that slope difference. Consequently any $M$ of the slabs have second moment $O(Mt\log(2/t))$ by the $t$-separation. Their union has volume $\gtrsim Mt/\log(2/t)$ by Cauchy--Schwarz. Applied to the slabs contained in any convex test this gives $\CKT(\mathcal S)\lessapprox_a1$.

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


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[NEW ac000fdb7160ff97a]
Only $\TcE\Rightarrow\cF$ needs proof. Fix loss $\eps>0$ and take $\eta_1$ small for $\TcE$ at loss $\eps/4$. For $a\ge a_0>0$ one average shade suffices by Remark \ref{rmk: RHSF}. For smaller $a$, discard shades below density $a^\eta/2$ and trim at $q=a^\eta/100$ by the concentric $(1-q)$ homothety of each prism. The shell has volume at most $3q|P|$, so the retained density is $\gtrsim a^\eta$, and the margin is affine invariant. Choose $\eta$ below half the input tolerance of Lemma \ref{isolatePrismsBroad} at loss $\eta_1/100$ and $a_0$ sufficiently small. Apply that lemma, giving $\mathcal P_1,Y_1,\mathcal W$. By (B) their relative slab errors are at most $a^{-\eta_1/100}$ and by (E) the physical shade unions are disjoint. Use the entering $m,\ell,D$ from \eqref{defnOfD}.

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[NEW a78745ff95a93cc09]
Inside each $W$ take a separated net of the neighborhoods in \eqref{densityOfTildeBNbhd}, at $r=\tilde b$. Assign the prism labels to the dilated net tubes. After fixed contraction, extend their axes to centered unit segments and keep a bounded conflict color by phase packing. Choose one local dyadic load $h_W$, retaining $n_W\sim kh_W\gtrapprox_a\#\mathcal P_1[W]$ labels on $k$ unit tubes of radius comparable to $r$ shaded by the contracted union at density $\gtrsim a^{\eta_1}$.

[NEW aa9aef316e787d378]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Let $\hat{\mathcal P}$ be the pulled-back enclosures, of sides $a',b',1$ and volume $\sim vr^2$, each containing its assigned load. The packing below gives
\begin{equation}\label{needToControlPInsideHatP}h_W\lesssim (D|\hat P|/p)^2.\end{equation}

[NEW a8a741278ad95513f]
Use $\TcE$ with loss $\eps/2$ if $r\le a^{\eps/5}$; otherwise one shade suffices, since $M\gtrsim kr^2$ and $k\lesssim r^{-4}$ bound the dimensionless tube factor. The normalized bound multiplied by $v$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega v r^{2-\sigma}k^{1-\sigma}M^{3\sigma/2-1}$. Substitute the convex bound and $k\sim n_W/h_W$. The remaining quotient is $(\sqrt v\,|\hat P|/(n_W\sqrt{h_W}))^\sigma\gtrsim(p/(D\ell N))^\sigma$, with coefficient $a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}p^{1-3\sigma/2}n_W$. Sum using disjointness and $\sum_Wn_W\gtrapprox_a a^{\eta_1/4+\eta}N$.

[b0217]
Fix $\hat P\in\hat{\mathcal P}$. Let $\mathcal{P}^\dag$ be a maximal set of essentially distinct $\min(a',b)\times b\times 1$ prisms contained in $\hat P$, so that each $P\in\mathcal{P}[\hat P]$ is contained in at least one $P^\dag\in\mathcal{P}^\dag$. We claim that
\begin{equation}\label{cardPDag}
\#\mathcal{P}^\dag \sim (|\hat P|/|P^\dag|)^2.
\end{equation}
Indeed, when $a'\leq b$, the RHS of \eqref{cardPDag} is $(b'/b)^2$ and the numerology comes from the fact that a $b'\times 1$ rectangle can be filled with about $(b'/b)^2$ essentially distinct $b\times 1$ rectangles. When $a'\geq b$ the RHS of \eqref{cardPDag} is $(a'b'/b^2)^2$, and the numerology comes from the fact that a $a'\times b'\times 1$ prism can be filled with about $(b'/a')^2$ essentially distinct $a'\times a'\times 1$ tubes, and each of these tubes can be filled with about $(a'/b)^4$ essentially distinct $b\times b\times 1$ tubes.

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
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

### O-patch:OnePrismWithTangentPlanes

Is the proof of `OnePrismWithTangentPlanes` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:findingGoodBroadness

Is the proof of `findingGoodBroadness` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block aa9aef316e787d378 of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW aa9aef316e787d378]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Let $\hat{\mathcal P}$ be the pulled-back enclosures, of sides $a',b',1$ and volume $\sim vr^2$, each containing its assigned load. The packing below gives
\begin{equation}\label{needToControlPInsideHatP}h_W\lesssim (D|\hat P|/p)^2.\end{equation}

Kept passage:

[b0218]
By the definition of $D$, we have
$
D\geq  \frac{|P|}{|P^{\dag}|}\big(\#\mathcal{P}[P^{\dag}]\big)^{1/2},
$
i.e. $\#\mathcal{P}[P^{\dag}] \leq \big(D \frac{|P^{\dag}|}{|P|}\big)^2.$
Thus by \eqref{cardPDag},
\[
\#\mathcal{P}[\hat P]\lesssim\Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \#\mathcal{P}[P^{\dag}] \lesssim  \Big(\frac{|\hat P|}{|P^\dag|}\Big)^2 \Big(D \frac{|P^{\dag}|}{|P|}\Big)^2,
\]
which is \eqref{needToControlPInsideHatP}.
\end{proof}


## Text the new blocks refer to

`defnOfD` is defined in block b0146 of `frame:5` (Section 5), fixed:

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

`isolatePrismsBroad` is defined in block b0191 of `isolatePrismsBroad` (Lemma 5.15), statement:

[b0191]
\begin{lem}\label{isolatePrismsBroad}
For all $\eps>0$, there exists $\eta,c>0$ so that the following holds for all $0<a\leq b\leq 1$. Let $(\mathcal{P},Y)_{a\times b\times 1}$ be $a^\eta$ dense. Then there exists a refinement $(\mathcal{P}',Y')_{a\times b\times 1}$ with $\sum_{P'\in\mathcal{P}'}|Y'(P')|\gtrapprox_a a^\eps\sum_{P\in\mathcal{P}}|P|$ and cover $\mathcal{W}$ of $\mathcal{P}'$ by congruent convex sets, such that the following holds.
\begin{itemize}
	\item[(A)] The shading $Y'$ is regular, in the sense of Definition \ref{regularShading}.
	\item[(B)] $\mathcal{W}$ is a $\approx_a 1$ balanced cover of $\mathcal{P}'$, and factors $\mathcal{P}'$ from below with respect to the Frostman Slab Wolff axioms, with error $a^{-\eps}$.
	\item[(C)] All of the convex sets in $\bigcup_{W\in\mathcal{W}}\mathcal{P}^{\prime W}$ have the same dimensions up to a multiplicative factor of 2, i.e.~each one is comparable (after a suitable rigid transformation) to a common convex set $\tilde P$ (see Remark \ref{failureToBeCongrudentAfterRescaling} below).
	\item[(D)] For each $W\in\mathcal{W}$, the sets $\mathcal{P}^{\prime W}$ and their associated shading satisfy $\theta_{\operatorname{min}}\geq a^\eps$, in the sense of Definition \ref{thetaMinDefn}.
	\item[(E)] The sets $\bigcup_{P'\in\mathcal{P}'[W]}Y'(P)$, $W\in\mathcal{W}$ are pairwise disjoint.
\end{itemize}
\end{lem}

`rmk: RHSF` is defined in block b0147 of `frame:5` (Section 5), fixed:

[b0147]
\begin{rem} \label{rmk: RHSF}
	When $\sigma \in (0, 2/3]$, the term
	\[
	m^{-1} (\#\mathcal P)|P|(m^{-3/2}\ell (\#\mathcal{P})|P|^{1/2})^{-\sigma}  D^{-\sigma}
	\]
	is always at most $1$. To see this,  since  $\#\mathcal{P} \leq m |P|^{-1}$  and $\sigma \in (0,  2/3]$, it remains to show that $ ((\#\mathcal{P}) |P| )^{1/2} l^{-1} |P|^{1/2} \leq D $.  This is true because  $  \#\mathcal{P}\leq  \#\mathcal{P}[N_b(P)] \cdot b^{-4} \leq D^2 b^{-2} a^{-2},$ and $\ell \geq 1$.
\end{rem}

## Statements the kept paragraphs of the patched proofs cite

`everySetHasARegularShadingLem`, block b0164 of `everySetHasARegularShadingLem` (Lemma 5.9):

[b0164]
\begin{lem}\label{everySetHasARegularShadingLem}
Let $W\subset\RR^n$ and let $Y(W)$ be a shading. Then there is a regular shading $Y'(W)\subset Y(W)$ with $|Y'(W)|\geq\frac{1}{2}|Y(W)|$.
\end{lem}

`nbhdMostlyFull`, block b0181 of `prismsWithTangentPlanes` (Corollary 5.13):

[b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}
