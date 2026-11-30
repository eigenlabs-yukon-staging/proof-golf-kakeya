# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Interior tangent estimates with physical preparation and angular saturation
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state 9dd15f11b18f446078293d3c671247d7beb0a0861952e9108ed9d94d64a9d42b (depth 3), 3238 lines, 60 pages
- resulting state: 49ed1dffd7f5ee87c411a07dda3a6b82bc41e77bf46443f3383837c300908884 (depth 4), 3112 lines, 58 pages
- cut: 126 lines (an entry must cut at least 54, one page)
- obligations: 16

## Operations

### Operation 1: remove `OnePrismWithTangentPlanes` (Lemma 5.10)

Submitter's reason (a hint, never evidence): Replace the multi-stage discrete brush count by local continuous strip averaging.

Removed: the statement below and its 9 proof blocks (82 lines).

[REMOVED b0166]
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


### Operation 2: remove `prismsWithTangentPlanes` (Corollary 5.13)

Submitter's reason (a hint, never evidence): The same geometric theorem provides the family consequence.

Removed: the statement below and its 0 proof blocks (8 lines).

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}


### Operation 3: add `new:interior-tangent-prisms` (Lemma N4.1)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N4.1.

[NEW afcd50f3e0b0d836c]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and a finite family of bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

[NEW a8254442cb91e9bc2]
Put $h=b\theta$. A dyadic class $\gamma$ of $a/b$ plus the greatest incident angle carries a set $E\subset Y_0$ of density $\lambda_0\gtrapprox_a\lambda$. Set $d=c\lambda_0h$, $r=d/\gamma$. For $d<4a$ use $|E|$ since $h/a\lesssim\lambda_0^{-1}$. Otherwise $c$ small ensures $h\gg a$, so the selected partners have angle comparable to $\gamma$. Trim the outer $c_1\lambda_0$ fraction of the reference body about its John center, losing at most half of $E$. Convexity supplies a translated $c_1\lambda_0$ John ellipsoid at every remaining point. Its wide projection contains a disk of radius $\gtrsim c_1\lambda_0 b\gg r$.

[NEW a64c414dea4b72230]
Divide the wide-plane projection into squares of side $r$ and choose a partner at angle comparable to $\gamma$ at each reference point. Within each square retain a fixed angular sector of the tangential normals by mass, so a fixed planar direction $e$ has normal component $\gtrsim\gamma$. Restrict those partner shades to a ball of radius $Cr$ for large fixed $C$ about the square center in the middle plane. The restricted shades have normal excursion $O(a+d)\le h$ from a reference point and lie in the wide projection of $P_0$ by the reference trim. Lifting that projection to $P_0$ costs at most another $O(a)$ in normal distance, so the points belong to $N_h(P_0)$ by the choice of small $c$. At each attachment the ball of radius $r$ contains volume $\gtrsim q^3ar^2$ of the partner: convexity inserts the centered translate of the $q$-scaled John ellipsoid, whose volume inside that ball is bounded below by the product of $\min(r,qa),\min(r,qb),\min(r,q)$. In the rectangular case use an inward box. Regularity gives local mass $\gtrapprox_a q^3\lambda ar^2$. The balls' projections have bounded overlap across the squares.

[NEW af2a3a2079d59a228]
Scale tangential coordinates by $r^{-1}$ and the normal by $d^{-1}$, and put $t=a/d$. The partners are in a bounded ball and strips $|x_e-f(x_{e^\perp})|\le C't$ with bounded affine slopes. By Fubini an $e$-fiber meets the normalized reference set in length $\ell\gtrsim|\widetilde E|/t$, since its transverse projection has area $O(t)$. Integrate the measurably chosen partner shades along that fiber. Two meeting strips attached at distance $s\gg t$ have affine functions differing by $\gtrsim s$ at the fiber and by $O(t)$ somewhere in the ball. The slope difference is $\gtrsim s$, so the overlap is $O(t\min(1,t/s))$ for all pairs. Thus the integrated first moment is $\gtrapprox_a\ell q^3\lambda t$ and the second at most $O(\ell t^2(1+\log(1/t)))$ by integration in $s$. Cauchy--Schwarz gives union $\gtrapprox_a q^6\lambda^2|\widetilde E|/t$. Undo the scaling and sum the squares, obtaining $\gtrapprox_a q^6\lambda^2(d/a)|E|\gtrapprox_a q^6\lambda^4|N_h(P_0)|$.

[NEW ad0a41eb1555f5a96]
Take $Y_0=Y(P_0)$. At each incidence point some partner makes angle at least half the incident angular diameter from $\Pi(P_0)$. Apply Lemma \ref{OnePrismWithTangentPlanes} at $\max(a/b,\min(1,\theta_{\min}/2))$ and use neighborhood inclusion and volume comparability. The initial trim at $q=\Lambda/100$ for individual density at least $\Lambda/2$ costs only $3q|P|$ per label. Affine charts and further shade restrictions preserve the margin. For an entering thickness $a_*>0$ with $a\gtrsim a_*$, if $q,\lambda,\theta_{\min}\gtrsim a_*^{t/100}$ for $t>0$, the full width neighborhood has density $\gtrsim a_*^t$. Indeed, enlarging it to width $b$ costs at most the reciprocal of $\min(1,\theta_{\min})$ in density, and the subpower loss is absorbed in the remaining exponent.


### Operation 4: patch `EiffF` (Proposition 5.14)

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


### Operation 5: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Verify the homothetic margin in the actual physical isolation and its John charts before the kept neighborhood deduction.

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


### Operation 6: patch `findingGoodBroadness` (Lemma 7.8)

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


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[NEW a433a2e0e1fe93aeb]
Only $\TcE\Rightarrow\cF$ needs proof. Fix loss $\eps>0$ and let $\eta_E$ be the $\TcE$ tolerance at loss $\eps/2$ and take $\eta_1\ll\eps\eta_E$. For $a\ge a_0>0$ one average shade suffices by Remark \ref{rmk: RHSF}. For smaller $a$, discard shades below density $a^\eta/2$ and trim at $q=a^\eta/100$ by the concentric $(1-q)$ homothety of each prism. The shell has volume at most $3q|P|$, so the retained density is $\gtrsim a^\eta$, and the margin is affine invariant. Choose $\eta$ below half the input tolerance of Lemma \ref{isolatePrismsBroad} at loss $\eta_1/1000$ and $a_0$ sufficiently small. Apply that lemma, giving $\mathcal P_1,Y_1,\mathcal W$. By (B) their relative slab errors are at most $a^{-\eta_1/1000}$ and by (E) the physical shade unions are disjoint. Use the entering $m,\ell,D$ from \eqref{defnOfD}. Every retained shade $Y_1(P)$ is a restriction of the physical trim of $Y(P)$. Since John centers and their homotheties are affine invariant, its image in the actual isolated family $\mathcal P_1^W$ lies in the $(1-q)$ copy of $P^W$. If $W$ has largest John semiaxis $L_W$, the image of the fixed input ball under $\phi_W$ lies in a strip of width $O(1/L_W)$ containing the entire normalized family. Its relative slab bound gives $L_W\lesssim a^{-\eta_1/1000}$. Consequently $\tilde a\gtrsim a^{1+\eta_1/1000}$, so all subpower losses at the normalized short width can be absorbed at scale $a$. Choose $\eta$ sufficiently smaller than $\eta_1/1000$ so the $q^6$ factor in Corollary \ref{prismsWithTangentPlanes} and the regularity losses fit in the density exponent $\eta_1$ below.

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[NEW a78745ff95a93cc09]
Inside each $W$ take a separated net of the neighborhoods in \eqref{densityOfTildeBNbhd}, at $r=\tilde b$. Assign the prism labels to the dilated net tubes. After fixed contraction, extend their axes to centered unit segments and keep a bounded conflict color by phase packing. Choose one local dyadic load $h_W$, retaining $n_W\sim kh_W\gtrapprox_a\#\mathcal P_1[W]$ labels on $k$ unit tubes of radius comparable to $r$ shaded by the contracted union at density $\gtrsim a^{\eta_1}$.

[NEW a778eda529ea24527]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Clip each pulled-back enclosure to the fixed input ball. This keeps every assigned prism, so the clipped enclosure $\hat P$ has long dimension comparable to one. Its volume is at most $O(vr^2)$. Let $\hat{\mathcal P}$ be this local family, with $a',b'$ denoting the short sides of the enclosure under consideration. The packing below gives
\begin{equation}\label{needToControlPInsideHatP}h_W\lesssim (D|\hat P|/p)^2.\end{equation}

[NEW afee762457faca2cf]
Use $\TcE$ with loss $\eps/2$ if $r\le a^{\eps/5}$; otherwise one shade suffices, since $M\gtrsim kr^2$ and $k\lesssim r^{-4}$ bound the dimensionless tube factor. The normalized bound multiplied by $v$ is $\gtrapprox_a a^{\eps/2+O(\eta_1)}b^\omega v r^{2-\sigma}k^{1-\sigma}M^{3\sigma/2-1}$. Substitute the convex bound and $k\sim n_W/h_W$. The remaining quotient is $(\sqrt v\,vr^2/(n_W\sqrt{h_W}))^\sigma\gtrsim(p/(D\ell N))^\sigma$ by the packing bound and $|\hat P|\lesssim vr^2$, with coefficient $a^{\eps/2+O(\eta_1)}b^\omega m^{3\sigma/2-1}p^{1-3\sigma/2}n_W$. Sum using disjointness and $\sum_Wn_W\gtrapprox_a a^{\eta_1/4+\eta}N$.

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

### O-proof:new:interior-tangent-prisms

Is the proof of the new unit `new:interior-tangent-prisms` (operation above) a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-patch:findingGoodBroadness

Is the proof of `findingGoodBroadness` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

Old text of `OnePrismWithTangentPlanes`:

[REMOVED b0166]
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

New text of `OnePrismWithTangentPlanes`:

[NEW afcd50f3e0b0d836c]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and a finite family of bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

Old text of `prismsWithTangentPlanes`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `prismsWithTangentPlanes`:

[NEW afcd50f3e0b0d836c]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and a finite family of bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0167]
\begin{figure}[h!]
\centering
\begin{overpic}[ scale=0.45]{prisms_fill_out_tube_good}
 \put (90,32) {$P_0$}
 \put (-5,27) {$N_{b\theta}(P_0)$}
\end{overpic}
\caption{The geometry of Lemma \ref{OnePrismWithTangentPlanes}.
For each $x\in Y_0(P_0)$, there is a prism (red) from $\mathcal{P}$ that intersects $P_0$ at $x$ at angle at least $\theta_{\operatorname{min}}$. For clarify, only two such prisms have been drawn. The union of these (red) prisms fills out a large fraction of every $b$-ball centered at a point of $P_0$.}
\label{prismsFillOutTubeFig}
\end{figure}


### O-ref:OnePrismWithTangentPlanes@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

Old text of `nbhdMostlyFull`:

[REMOVED b0181]
\begin{cor}\label{prismsWithTangentPlanes}
Let $0<a\leq b\leq c$, $\lambda>0$. Let $(\mathcal{P},Y)_{a\times b\times c}$ be a set of prisms and their associated shading. Suppose that each shading $Y(P)$ is regular, in the sense of Definition \ref{regularShading}, and satisfies $|Y(P)|\geq\lambda|P|$.
Then for each $P_0\in\mathcal{P}$, we have
\begin{equation}\label{nbhdMostlyFull}
\Big|N_{b \theta_{\operatorname{min}}}(P_0) \cap \bigcup_{P\in\mathcal{P}}Y(P)\Big| \gtrapprox_a \lambda^4|N_{b \theta_{\operatorname{min}}}(P)|.
\end{equation}
\end{cor}

New text of `nbhdMostlyFull`:

[NEW afcd50f3e0b0d836c]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and a finite family of bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:needToControlPInsideHatP@b0218

The kept passage below (block b0218 of `EiffF`) refers to `needToControlPInsideHatP`. That label was defined by text this entry removes and is now defined by the new block a778eda529ea24527 of `EiffF`. Does the passage still hold, read with the new text in place of the old?

Old text of `needToControlPInsideHatP`:

[REMOVED b0216]
\noindent{\bf Step 7.}
We now turn to the final term on the RHS of \eqref{secondEstimateBigcupCalP}. Recall that $\mathcal{P}$ is a collection of prisms of dimensions $a\times b\times 1$, while $\hat{\mathcal{P}}$ is a collection of prisms that all have the same, but unknown, dimensions  $s\tilde b\times t\tilde b\times 1$ --- call these dimensions $a'\times b'\times 1$, with $a\leq a'\leq b'$ and $b'\geq b$. Our desired estimate \eqref{desiredIneqForPropEiffF} will follow from \eqref{secondEstimateBigcupCalP} and the estimate
\begin{equation}\label{needToControlPInsideHatP}
\frac{|P|}{|\hat P|}\Big(\frac{\#\mathcal{P}}{\#\hat{\mathcal{P}}}\Big)^{1/2} \lesssim D = \max_{P\in\mathcal{P}}\sup_{\rho\in[a,b]}\frac{|P|}{|N_\rho(P)|}\big(\#\mathcal{P}[N_{\rho}(P)]\big)^{1/2}.
\end{equation}
\medskip

New text of `needToControlPInsideHatP`:

[NEW a778eda529ea24527]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Clip each pulled-back enclosure to the fixed input ball. This keeps every assigned prism, so the clipped enclosure $\hat P$ has long dimension comparable to one. Its volume is at most $O(vr^2)$. Let $\hat{\mathcal P}$ be this local family, with $a',b'$ denoting the short sides of the enclosure under consideration. The packing below gives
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


### O-ref:OnePrismWithTangentPlanes@a5568cb04506cf326

The kept passage below (block a5568cb04506cf326 of `new:frostman-prism-estimates`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block afcd50f3e0b0d836c of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[a5568cb04506cf326]
Fix $\theta_*=a^t$ with $t>0$ small. If $a'/b'\ge c\theta_*$, a retained shade already has relative density $\gtrsim\Lambda\theta_*$ in its middle-width neighborhood. Otherwise mark as flat those points where the incident planes have angular diameter below $\theta_*$. If nonflat incidence is at least half, retain as references those rectangles whose nonflat part has relative density at least $\Lambda$. This loses at most $\Lambda$ times the total body volume of the node. At every point of a reference shade some incident regularized partner has angle at least $\theta_*/2$ from the reference plane. Keep the full regularized partner shades and apply Lemma \ref{OnePrismWithTangentPlanes} to the rectangles at $\max(a'/b',\theta_*/2)$. By inclusion, the full middle-width neighborhood has shade density $\gtrapprox_a\Lambda^4\theta_*$. These are terminal nodes.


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

`thetaMinDefn` is defined in block b0179 of `frame:5.1` (Section 5.1), fixed:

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
