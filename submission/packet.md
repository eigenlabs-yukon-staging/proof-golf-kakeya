# Review packet: Proof Golf Kakeya

Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.

- entry: Tangent density with its physical preparation and small-error slab inflation
- paper (base): 31c54299484d31d0e6d8ab09fb42114c606dd9440cc55c504bf86ddab46f8202
- builds on: accepted state d890bb090335dd04dcc30b7e8c98f200cfc88d73b0ce50ae79bef08ddf6cad9d (depth 4), 2166 lines, 41 pages
- resulting state: 5d9406a84de00aed2295e97b3f4fdead13f478f1e539f8ef9cd35cee07a4502f (depth 5), 2099 lines, 39 pages
- cut: 67 lines (an entry must cut at least 54, one page)
- obligations: 18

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


### Operation 3: add `new:interior-tangent-prisms` (Lemma N5.1)

Submitter's reason (a hint, never evidence): Prove the stated estimate.

New lemma, label `OnePrismWithTangentPlanes`, printed as Lemma N5.1.

[NEW a2ca5d3c19b79587a]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and the bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

[NEW a8254442cb91e9bc2]
Put $h=b\theta$. A dyadic class $\gamma$ of $a/b$ plus the greatest incident angle carries a set $E\subset Y_0$ of density $\lambda_0\gtrapprox_a\lambda$. Set $d=c\lambda_0h$, $r=d/\gamma$. For $d<4a$ use $|E|$ since $h/a\lesssim\lambda_0^{-1}$. Otherwise $c$ small ensures $h\gg a$, so the selected partners have angle comparable to $\gamma$. Trim the outer $c_1\lambda_0$ fraction of the reference body about its John center, losing at most half of $E$. Convexity supplies a translated $c_1\lambda_0$ John ellipsoid at every remaining point. Its wide projection contains a disk of radius $\gtrsim c_1\lambda_0 b\gg r$.

[NEW a79479e6446226ef6]
Divide the wide-plane projection into squares of side $r$ and choose a partner at angle comparable to $\gamma$ at each reference point. Within each square retain a fixed angular sector of the tangential normals by mass, so a fixed planar direction $e$ has normal component $\gtrsim\gamma$. Restrict those partner shades to a ball of radius $Cr$ for large fixed $C$ about the square center in the middle plane. The restricted shades have normal excursion $O(a+d)\le h$ from a reference point and project into $P_0$, so belong to $N_h(P_0)$ by the choice of small $c$. At each attachment the ball of radius $r$ contains volume $\gtrsim q^3ar^2$ of the partner: convexity supplies a translated John ellipsoid at fraction $q$, and in the rectangular case use an inward box. Regularity gives local mass $\gtrapprox_a q^3\lambda ar^2$. The balls' projections have bounded overlap across the squares.

[NEW af2a3a2079d59a228]
Scale tangential coordinates by $r^{-1}$ and the normal by $d^{-1}$, and put $t=a/d$. The partners are in a bounded ball and strips $|x_e-f(x_{e^\perp})|\le C't$ with bounded affine slopes. By Fubini an $e$-fiber meets the normalized reference set in length $\ell\gtrsim|\widetilde E|/t$, since its transverse projection has area $O(t)$. Integrate the measurably chosen partner shades along that fiber. Two meeting strips attached at distance $s\gg t$ have affine functions differing by $\gtrsim s$ at the fiber and by $O(t)$ somewhere in the ball. The slope difference is $\gtrsim s$, so the overlap is $O(t\min(1,t/s))$ for all pairs. Thus the integrated first moment is $\gtrapprox_a\ell q^3\lambda t$ and the second at most $O(\ell t^2(1+\log(1/t)))$ by integration in $s$. Cauchy--Schwarz gives union $\gtrapprox_a q^6\lambda^2|\widetilde E|/t$. Undo the scaling and sum the squares, obtaining $\gtrapprox_a q^6\lambda^2(d/a)|E|\gtrapprox_a q^6\lambda^4|N_h(P_0)|$.

[NEW ad0a41eb1555f5a96]
Take $Y_0=Y(P_0)$. At each incidence point some partner makes angle at least half the incident angular diameter from $\Pi(P_0)$. Apply Lemma \ref{OnePrismWithTangentPlanes} at $\max(a/b,\min(1,\theta_{\min}/2))$ and use neighborhood inclusion and volume comparability. The initial trim at $q=\Lambda/100$ for individual density at least $\Lambda/2$ costs only $3q|P|$ per label. Affine charts and further shade restrictions preserve the margin. For an entering thickness $a_*>0$ with $a\gtrsim a_*$, if $q,\lambda,\theta_{\min}\gtrsim a_*^{t/100}$ for $t>0$, the full width neighborhood has density $\gtrsim a_*^t$. Indeed, enlarging it to width $b$ costs at most the reciprocal of $\min(1,\theta_{\min})$ in density, and the subpower loss is absorbed in the remaining exponent.


### Operation 4: patch `EiffF` (Proposition 5.14)

Submitter's reason (a hint, never evidence): Verify the new margin for the actual isolated relative family before the retained tangent application, with enough slack for its loss.

Removed by this operation (1 blocks):

[REMOVED ac000fdb7160ff97a]
Only $\TcE\Rightarrow\cF$ needs proof. Fix loss $\eps>0$ and take $\eta_1$ small for $\TcE$ at loss $\eps/4$. For $a\ge a_0>0$ one average shade suffices by Remark \ref{rmk: RHSF}. For smaller $a$, discard shades below density $a^\eta/2$ and trim at $q=a^\eta/100$ by the concentric $(1-q)$ homothety of each prism. The shell has volume at most $3q|P|$, so the retained density is $\gtrsim a^\eta$, and the margin is affine invariant. Choose $\eta$ below half the input tolerance of Lemma \ref{isolatePrismsBroad} at loss $\eta_1/100$ and $a_0$ sufficiently small. Apply that lemma, giving $\mathcal P_1,Y_1,\mathcal W$. By (B) their relative slab errors are at most $a^{-\eta_1/100}$ and by (E) the physical shade unions are disjoint. Use the entering $m,\ell,D$ from \eqref{defnOfD}.


### Operation 5: remove `inflateTubesToSlabsLem` (Lemma 5.17)

Submitter's reason (a hint, never evidence): The retained application uses the original small fine Katz--Tao regime. Use the prism estimate at zero rate and a separate incidence estimate for that regime.

Removed: the statement below and its 2 proof blocks (50 lines).

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}


### Operation 6: add `new:small-kt-slab-inflation` (Lemma N5.2)

Submitter's reason (a hint, never evidence): Estimate the original incidence with the shaded plate by the slab error, so only the zero-rate prism estimate is needed.

New lemma, label `inflateTubesToSlabsLem`, printed as Lemma N5.2.

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

[NEW a1d40d7f17b056548]
From the plates $S(T)$ choose a maximal essentially distinct subset. Any unchosen plate overlaps one of the chosen plates in at least half of its comparable volume, so a fixed John dilation of the chosen plate contains it. Map the inner John ellipsoid of the intersection to the unit ball. Both bodies contain that ball and have bounded volume, so the cone from any point of either body to the central unit disk bounds its distance from the origin. Assign each tube to its plate representative and pad the representatives by this fixed factor. Two padded plates that overlap in half volume have their unpadded plates in a common fixed John chart with volume bounded below. A fixed compact net for convex bodies in that chart bounds the number of conflicting essentially distinct unpadded plates. Keep a conflict color and a dyadic assigned load $h$ by tube count. There are $k$ remaining essentially distinct padded plates, with $kh\gtrapprox_\delta N$. Their shades $S\cap U$ have density $\gtrsim\delta^\eta$. A convex test counting plates counts their disjoint original assignments and therefore their convex Frostman error is $O(m/(kh\delta^2))$. The padded plates are in a fixed ball, so a fixed normalization preserves the estimate up to absolute constants. From $A(0)$ of Theorem~\ref{frostmanZero} and the prism estimate of Lemma~\ref{frostmanPrismEstimates}, $|U|\gtrapprox_\delta\delta^{\eps/2}N\delta^2/m$.

[NEW ab68540ed07eac70e]
Fix an original plate and let $n$ be its normal. Group fine tubes meeting it by dyadic $q\asymp\max(\delta,|\dir(T)\cdot n|)$. Each such whole tube lies in a slab of width $O(q)$ about the plate plane, while its volume inside the original plate is at most $O(\delta^3/q)$ by integrating along its axis. The slab test bounds that group's population by $O(\ell Nq)$. Summation and the shade hypothesis give $\delta^\eta\delta b\lessapprox_\delta\ell N\delta^3$. Consequently $m^{-1}\ell N\sqrt{|T|}\gtrapprox_\delta\delta^{2\eta}(b/\delta)^{1/2}$. Since $b^\omega\le1$, the bound just proved for $|U|$ implies \eqref{betterBoundPlanks} after spending the remaining loss. In the slab comparison of Lemma \ref{bigVolOrFactorFrostmanSlabLem}, the fine Katz--Tao test is at a freely chosen small loss. Choose that input exponent smaller than the present $\eta$ to apply the bound when the local shaded plates are available.


### `EiffF` (Proposition 5.14) after this entry, in full

[b0184]
\begin{prop}\label{EiffF}
Let $0 <\sigma\leq 2/3,\ \omega> 0$. Then $\cF(\sigma,\omega) \Longleftrightarrow \cE(\sigma,\omega) \Longleftrightarrow \TcE(\sigma,\omega)$.
\end{prop}

[NEW a36ba305a5227bb9d]
Only $\TcE\Rightarrow\cF$ needs proof. Fix loss $\eps>0$ and take $\eta_1$ small for $\TcE$ at loss $\eps/4$. For $a\ge a_0>0$ one average shade suffices by Remark \ref{rmk: RHSF}. For smaller $a$, discard shades below density $a^\eta/2$ and trim at $q=a^\eta/100$ by the concentric $(1-q)$ homothety of each prism. The shell has volume at most $3q|P|$, so the retained density is $\gtrsim a^\eta$, and the margin is affine invariant. Choose $\eta$ below half the input tolerance of Lemma \ref{isolatePrismsBroad} at loss $\eta_1/1000$ and $a_0$ sufficiently small. Apply that lemma, giving $\mathcal P_1,Y_1,\mathcal W$. By (B) their relative slab errors are at most $a^{-\eta_1/1000}$ and by (E) the physical shade unions are disjoint. Use the entering $m,\ell,D$ from \eqref{defnOfD}. Every retained shade $Y_1(P)$ is a restriction of the physical trim of $Y(P)$. Since John centers and their homotheties are affine invariant, its image in the actual isolated family $\mathcal P_1^W$ lies in the $(1-q)$ copy of $P^W$. Also $\tilde a\gtrsim a$ in the fixed ball. Choose $\eta$ sufficiently smaller than $\eta_1/1000$ so the $q^6$ factor in Corollary \ref{prismsWithTangentPlanes} and the regularity losses fit in the density exponent $\eta_1$ below.

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have

[b0201]
\begin{equation}\label{densityOfTildeBNbhd}
\Big|N_{\tilde b}(P^W) \cap \bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})\Big| \gtrsim  a^{\eta_1}|N_{\tilde b}(P^W)|.
\end{equation}
In words, \eqref{densityOfTildeBNbhd} says the following: for each $P^W\in \mathcal{P}_1^W$, the set $N_{\tilde b}(P^W)$ is comparable to a $\tilde b$-tube. This $\tilde b$-tube has almost full intersection with the union of shadings $\bigcup_{P^{\prime W}\in\mathcal{P}_1^W}Y_1^W(P^{\prime W})$. See Figure \ref{prismsFillOutTubeFig} for an illustration of this situation.

[a78745ff95a93cc09]
Inside each $W$ take a separated net of the neighborhoods in \eqref{densityOfTildeBNbhd}, at $r=\tilde b$. Assign the prism labels to the dilated net tubes. After fixed contraction, extend their axes to centered unit segments and keep a bounded conflict color by phase packing. Choose one local dyadic load $h_W$, retaining $n_W\sim kh_W\gtrapprox_a\#\mathcal P_1[W]$ labels on $k$ unit tubes of radius comparable to $r$ shaded by the contracted union at density $\gtrsim a^{\eta_1}$.

[aa9aef316e787d378]
Put $v=|W|$, $p=|P|$ and $N=\#\mathcal P$. Inverse tests count the corresponding labels in fixed John dilates, giving $M=\CKT(\tubes_W)\lesssim mvr^2/(h_Wp)$. Strips counting these tubes have width $\gtrsim r$ and comparable capped volume. Pad by $O(r)$ to count the assigned prisms and use (B), losing the retained count fraction, to get $\FS(\tubes_W)\lessapprox_a a^{-2\eta_1}$. Also $n_W\lesssim\ell N\sqrt v$ by a slab containing $W$ of thickness $O(\sqrt v)$. Let $\hat{\mathcal P}$ be the pulled-back enclosures, of sides $a',b',1$ and volume $\sim vr^2$, each containing its assigned load. The packing below gives
\begin{equation}\label{needToControlPInsideHatP}h_W\lesssim (D|\hat P|/p)^2.\end{equation}

[a8a741278ad95513f]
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


## Obligations

### O-proof:new:interior-tangent-prisms

Is the proof of the new unit `new:interior-tangent-prisms` (operation above) a complete and correct proof of its statement?

### O-patch:EiffF

Is the proof of `EiffF` printed above under "after this entry, in full" a complete and correct proof of its statement?

### O-proof:new:small-kt-slab-inflation

Is the proof of the new unit `new:small-kt-slab-inflation` (operation above) a complete and correct proof of its statement?

### O-ref:OnePrismWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a2ca5d3c19b79587a]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and the bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:prismsWithTangentPlanes@b0161

The kept passage below (block b0161 of `frame:5.1`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a2ca5d3c19b79587a]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and the bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

Kept passage:

[b0161]
The next result says that if a collection of $a\times b\times 1$ prisms intersect transversely, in the sense that their tangent planes make large angle at a typical point of intersection, then the union of these prisms fills out a large fraction of a thickened neighbourhood of these prisms. The precise statement is Lemma \ref{OnePrismWithTangentPlanes} and Corollary \ref{prismsWithTangentPlanes} below. Before stating that result, we need a few definitions.


### O-ref:OnePrismWithTangentPlanes@b0167

The kept passage below (block b0167 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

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

The kept passage below (block b0168 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:nbhdMostlyFull@b0168

The kept passage below (block b0168 of `frame:5.1`) refers to `nbhdMostlyFull`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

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

[NEW a2ca5d3c19b79587a]
\label{OnePrismWithTangentPlanes}
\label{prismsWithTangentPlanes}
Let $0<a\le b\le1$ and let $P_0$ and the bodies $P$ have John dimensions comparable to $a,b,1$. Let all shades $Y(P)\subset P$ be regular at scales at least $a$ and have density at least $\lambda$ in $P$. They lie in the $(1-q)$ homothety of $P$ about its John center, $0<q<1$, unless the bodies are rectangular, when take $q=1$. Put $U=\bigcup_PY(P)$ and let $Y_0\subset P_0\cap U$ have measure at least $\lambda|P_0|$. Suppose $a/b\le\theta\le1$ and at every point of $Y_0$ there is a shaded partner making angle at least $\theta-a/b$ from $\Pi(P_0)$. Then
\begin{equation}\label{nbhdMostlyFullOnePrism}\label{nbhdMostlyFull}
|N_{b\theta}(P_0)\cap U|\gtrapprox_a q^6\lambda^4|N_{b\theta}(P_0)|.
\end{equation} For a member $P_0$ one may take $Y_0=Y(P_0)$ and replace $\theta$ in the bound by $\theta_{\min}$ of Definition \ref{thetaMinDefn}. An initial family with shade densities at least $\Lambda/2$ can be prepared with margin $q=\Lambda/100$ before the isolation of Lemma \ref{isolatePrismsBroad}, at fixed-factor loss.

Kept passage:

[b0168]
\begin{rem}
The exponent $\lambda^4$ in \eqref{nbhdMostlyFull} is not important --- the exponent $\lambda^{100}$ would work equally well for our applications of Lemma \ref{OnePrismWithTangentPlanes}.
\end{rem}


### O-ref:OnePrismWithTangentPlanes@b0178

The kept passage below (block b0178 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0178]
In practice, we will often use Lemma \ref{OnePrismWithTangentPlanes} in situations where each prism in $P_0\in \mathcal{P}$ satisfies the hypotheses of the lemma. The following definitions help make that precise.


### O-ref:OnePrismWithTangentPlanes@b0180

The kept passage below (block b0180 of `frame:5.1`) refers to `OnePrismWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `OnePrismWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0180]
Be considering each prism $P_0\in\mathcal{P}$ in turn, Lemma \ref{OnePrismWithTangentPlanes} now has the following corollary


### O-ref:prismsWithTangentPlanes@b0185

The kept passage below (block b0185 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0185]
The goal of Section \ref{tubesVsPrismsSubSec} is to prove Proposition \ref{EiffF}. We begin with several lemmas that describe the structure of arrangements of rectangular prisms. Recall the quantity $\theta_{\operatorname{min}}$ from Definition \ref{thetaMinDefn}. When $\theta_{\operatorname{min}}\sim 1$, then a typical pair of intersecting prisms intersect transversely, and by Corollary \ref{prismsWithTangentPlanes} this means that each prism can be replaced by a thickened neighbourhood that is comparable to an $a$-tube. In the next lemma, we will analyze what happens when $\theta_{\operatorname{min}}$ is small. I.e.~we consider a collection of $a\times b\times 1$ prisms $\mathcal{P}$ that intersect tangentially, in the sense that their tangent planes make small angle at a typical point of intersection.


### O-ref:prismsWithTangentPlanes@b0190

The kept passage below (block b0190 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0190]
We iteratively apply Moves 1, 2, and 3 until our set of prisms $\mathcal{P}$ has been covered by a set $\mathcal{W}$ of convex subsets of $\RR^3$, so that each set $\mathcal{P}^W$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes} with $\theta_{\operatorname{min}}$ about 1, and $\mathcal{P}^W$ satisfies the Frostman Slab Wolff Axioms with error about 1. The precise statement is as follows.


### O-ref:prismsWithTangentPlanes@b0195

The kept passage below (block b0195 of `frame:5.2`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0195]
We are now ready to prove Proposition \ref{EiffF}. The idea is as follows. Given a set $(\mathcal{P},Y)_{a\times b\times 1}$ of prisms, we apply Lemma \ref{isolatePrismsBroad} to cover a refinement of  $\mathcal{P}$ by a collection of convex sets $\mathcal{W}$, and then apply Corollary \ref{prismsWithTangentPlanes} to each collection $\mathcal{P}^W$ --- this gives us a collection of $\tilde b$ tubes associated to $\mathcal{P}^W$, for some $\tilde b\geq b$. The collection of $\tilde b$ tubes satisfies the Frostman Slab Wolff axioms with error $\lessapprox 1$, and satisfies the Katz-Tao Convex Wolff axioms with some error $\tilde m$ that we will analyze later. We now apply the estimate $\TcE(\sigma,\omega)$ to this collection of $\tilde b$ tubes, and then undo the transformation $\phi_W$. Summing the contributions from each $W\in\mathcal{W}$, we obtain an estimate for $\Big|\bigcup Y(P)\Big|$ that becomes better as $\tilde m$ becomes larger. Thus we are faced with the task of estimating the size of $\tilde m$ --- this quantity is closely related to the quantity $D$ from \eqref{defnOfD}. We now turn to the details.


### O-ref:prismsWithTangentPlanes@b0200

The kept passage below (block b0200 of `EiffF`) refers to `prismsWithTangentPlanes`. That label was defined by text this entry removes and is now defined by the new block a2ca5d3c19b79587a of `new:interior-tangent-prisms`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `prismsWithTangentPlanes`: printed under the first obligation for this label.)

Kept passage:

[b0200]
By Conclusion (C) of Lemma \ref{isolatePrismsBroad}, there are numbers $\tilde a \leq\tilde b\leq 1$ with $\tilde b\geq b$ so that for each $W\in\mathcal{W}$ and each $P^W\in\mathcal{P}_1^W$, $P^W$ is comparable to a $\tilde a\times\tilde b\times 1$ prism. Conclusions (A) and (D) of Lemma \ref{isolatePrismsBroad} say that for each $W\in\mathcal{W}$, the pair $(\mathcal{P}_1^W,Y_1^W)_{\tilde a\times \tilde b\times 1}$ satisfies the hypotheses of Corollary \ref{prismsWithTangentPlanes}, and hence we can apply Corollary \ref{prismsWithTangentPlanes} to conclude that for each $P^W\in\mathcal{P}_1^W$ we have


### O-ref:betterBoundPlanks@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `betterBoundPlanks`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `betterBoundPlanks`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `betterBoundPlanks`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0248

The kept passage below (block b0248 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

Old text of `inflateTubesToSlabsLem`:

[REMOVED b0247]
\begin{lem}\label{inflateTubesToSlabsLem}
Let $\omega>0,\sigma\in[0,2/3]$ and suppose $\cE(\sigma,\omega)$ is true. For all $\eps>0$, there exist $\kappa,\eta>0$ so that the following holds for all $\delta>0$. Let $(\tubes,Y)_\delta$ be a set of tubes and their associated shading. Let $b\geq\delta$ and suppose that for each $T\in\tubes$ there exists a $\delta\times b\times 1$ prism $S\supset T$ with $\big|S\cap\bigcup_{T\in\tubes}Y(T)\big| \geq \delta^\eta|S|$. Then
\begin{equation}\label{betterBoundPlanks}
\Big|\bigcup_{T\in\tubes}Y(T)\Big| \geq \kappa \delta^\eps b^{\omega}m^{-1}(\#\tubes)|T|\big(m^{-1}\ell(\#\tubes)|T|^{1/2}\big)^{-\sigma} \Big(\frac{|S|}{|T|}\Big)^{\sigma/2},
\end{equation}
where $m = \CKT(\tubes)$ and $\ell = \FS(\tubes)$.
\end{lem}

New text of `inflateTubesToSlabsLem`:

[NEW ac092be1416e466d8]
\label{inflateTubesToSlabsLem}
Let $\omega>0$ and $0\le\sigma\le2/3$. For each $\eps>0$ take $\eta>0$ sufficiently small. Suppose $(\tubes,Y)_\delta$ has $m=\CKT(\tubes)\le\delta^{-\eta}$, write $\ell=\FS(\tubes)$ and $N=\#\tubes$, and suppose each $T$ lies in a $\delta\times b\times1$ prism $S(T)$ whose intersection with $U=\bigcup_TY(T)$ has relative measure at least $\delta^\eta$, where $\delta\le b\le1$. Then
\begin{equation}\label{betterBoundPlanks}
|U|\gtrsim\delta^\eps b^\omega m^{-1}N|T|
 (m^{-1}\ell N\sqrt{|T|})^{-\sigma}(b/\delta)^{\sigma/2}.
\end{equation}

Kept passage:

[b0248]
\begin{rem}
Note that the exponent of $m$ in \eqref{betterBoundPlanks} is only $m^{\sigma-1}$, rather than the usual estimate $m^{(3/2)\sigma-1}$ from $\cE(\sigma,\omega)$. While this is likely not optimal, in practice we will only apply Lemma \ref{inflateTubesToSlabsLem} with $m$ of size about 1, so the distinction will not be important.
\end{rem}


### O-ref:inflateTubesToSlabsLem@b0251

The kept passage below (block b0251 of `frame:5.5`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0251]
Often, we will use the following weaker version of Lemma \ref{inflateTubesToSlabsLem}.


### O-ref:inflateTubesToSlabsLem@b0372

The kept passage below (block b0372 of `frame:7.2`) refers to `inflateTubesToSlabsLem`. That label was defined by text this entry removes and is now defined by the new block ac092be1416e466d8 of `new:small-kt-slab-inflation`. Does the passage still hold, read with the new text in place of the old?

(Old and new text of `inflateTubesToSlabsLem`: printed under the first obligation for this label.)

Kept passage:

[b0372]
To summarize, at this point in the argument each $\delta$ tube is contained inside a flat prism $W$ of dimensions roughly $s\times \rho \times 1$ with $s<\!\!<\rho$. Furthermore, at a typical point $x\in Y(T)$, there is at least one other tube from $\tubes$ contained inside the same flat prism $W$, and this second tube intersects $T$ at angle roughly $\rho$. Thus the hairbrush of $T$ (i.e. the union of set of tubes intersecting $T$), when restricted to the $\frac{\rho}{s}\delta$ neighbourhood of $T$, fills out a rectangular slab of dimensions roughly $\delta\times \frac{\rho}{s}\delta\times 1$. But this is precisely the setting where Lemma \ref{inflateTubesToSlabsLem} asserts that $\bigcup_{\tubes}Y(T)$ is larger than we would expect from the estimate $\cE(\sigma,\omega)$, and thus Conclusion (A) holds. We now turn to the details.


## Text the new blocks refer to

`bigVolOrFactorFrostmanSlabLem` is defined in block a36f60bfa66e0e098 of `new:direct-volume-comparisons` (Proposition N4.1), statement:

[a36f60bfa66e0e098]
\label{refinedInductionOnScaleProp}
\begin{enumerate}
\item[(i)] \label{replaceGrainsWLongerEnsureLargeC}\label{squareGrainsGetLonger}\label{WiderGrainsSmallCKT}\label{bigVolOrFactorFrostmanSlabLem}
Fix $0\le\boldsymbol\sigma\le2/3$ and $\boldsymbol\omega>0$. For suitable $\eta,\kappa>0$, every $\delta^\eta$-dense tube family with $\CKT(\tubes),\FS(\tubes)\le\delta^{-\eta}$ satisfies \eqref{volumeLowerBoundConclusionA} with $\alpha=\boldsymbol\omega/2$.
Thus each Move satisfies its common (A), (B), (C) disjunction of Section \ref{movesParallelStructureSec}, with its row of the table and $\tilde c\ge c$ and the original stronger $\tilde\rho\ge\delta^{-\boldsymbol\zeta/400}\rho$ in Move 3(C). The slab alternative at loss $\eps>0$ likewise gives (A), or a $\delta^\eps$ refinement factored above and below for the Frostman slab test with error $\delta^{-\eps}$ by a subset of the given balanced $\rho$ cover. In each case (A) holds.
\item[(ii)] \label{weakerPropEquivDE}For $0<\sigma\leq 2/3$ and every $\omega>0$, $\TcE(\sigma,\omega)$ holds.
\item[(iii)] \label{PropALLbPropGen}For $\omega,\eps>0$ and $0<\sigma\le2/3$, take $\eta>0$ sufficiently small for a $\delta^\eta$-dense family $(\tubes,Y)_\delta$. Let $\delta\le a\le b\le1$, $m=\CKT(\tubes)$, $\ell=\FS(\tubes)$, $N=\#\tubes$ $u=|T|$ and $K=\delta^{-\eta}$.
(A) Its shaded union has volume
\begin{equation}\label{eq: 5.1}
\gtrsim \delta^{\omega+\eps}(b/a)^\omega m^{-1}Nu(m^{-3/2}\ell N\sqrt u)^{-\sigma}.
\end{equation}
\label{aLLbProp}For $\delta\le\rho\le a$ and a cover $\tubes_\rho$ factoring the fine tubes below for slabs with error $\ell^\prime$, multiply the bound by $(\ell^\prime)^{-\sigma}$. The identity case is $\rho=\delta$, $\tubes_\rho=\tubes$.
(B) If congruent, essentially distinct prisms $\mathcal W$ of sides comparable to $a,b,1$ form a $K$-balanced, $K$-almost partitioning cover, factor the fine tubes above and below for the convex Frostman test with error $K$, and $\CKT(\mathcal W[N_b(W)])\le K$ for each $W$, then the shaded volume is
\begin{equation}\label{PropALLbPropConclusionBEstimate}
\gtrsim\delta^{\omega+\eps}(b/a)^\omega(\sqrt N u)^\sigma .
\end{equation}
\end{enumerate}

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

`frostmanPrismEstimates` is defined in block aff381d7b56517708 of `new:frostman-prism-estimates` (Lemma N2.3), statement:

[aff381d7b56517708]
\label{frostmanPrismEstimates}
Let $F$ and $\lambda>0$ denote the convex Frostman error and shade density of a nonempty family of $N$ essentially distinct radius-$\delta$ unit tubes in the unit ball. Write $L=1+\log(2/\delta)$. If $m=\CKT(\tubes)$ and $\ell=\FS(\tubes)$, then $m^{-3/2}\ell N\sqrt{|T|}\gtrsim1$. Fixed contraction and centered extension followed by $O(F)$ rigid copies give a distinct family of comparable radius with $\gtrsim \lambda FN/L$ labels, density $\gtrsim\lambda/L$, convex Frostman error $O(L^2/\lambda)$, and shaded union at most $O(F)$ times the original volume. For $s\ge0$ let $A(s)$ mean that for each $\eps>0$, suitable $\eta,\kappa>0$ give volume $\ge\kappa\delta^{s+\eps}$ on $\delta^\eta$-dense tube families with convex Frostman error $\le\delta^{-\eta}$. Under $A(s)$, an $a^\eta$-dense family of bodies with John dimensions $a,b,1$ has shaded volume $\gtrsim a^\eps b^s/F$ at arbitrary convex Frostman error $F$ for suitably small $\eta$.

`frostmanZero` is defined in block a898660775b034c20 of `new:frostman-zero` (Theorem N3.1), statement:

[a898660775b034c20]
\label{frostmanZero}
The convex Frostman estimate $A(0)$ of Lemma \ref{frostmanPrismEstimates} holds. Both $\cE(\sigma,0)$ and $\cD(\sigma,0)$ hold for $0\le\sigma\le2/3$. \label{stickyOutputVolume} For every $\omega>0$ take $\zeta>0$ sufficiently small. From a $\delta^\eta$-dense tube family, discard labels of shade density below $\delta^\eta/2$, with $\eta$ sufficiently small. If the retained family has the centered output (A) of Proposition \ref{tubeTricotProp} at all-scale error at most $d^{-\zeta}$ for model radius $d$, then the entering union has volume $\gtrsim\delta^{\omega/2}$.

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
