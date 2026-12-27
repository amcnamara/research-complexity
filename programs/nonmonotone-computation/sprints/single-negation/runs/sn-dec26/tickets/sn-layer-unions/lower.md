# Union evaluation can require exponential positive size in a power of the layer length

**Candidate counterexample.** For infinitely many $m$ there is a relation $K$ on two full layers of $k$-subsets of $`[m]`$ with all of the following properties.

* At each fixed argument, acceptance is the OR of membership in a set of positions of the other argument.
* A Boolean circuit of size $`s=O(m^4)`$ classifies individual pairs. Even the total union answer has an ordinary circuit of this size.

For independent, arbitrary $X$ and $Y$ put

```math
F(X,Y)=[\exists p\subseteq X,\ q\subseteq Y:\ |p|=|q|=k,\ K(p,q)=1].
```

The minimum size of a positive circuit for this increasing bit satisfies

```math
S_0(F)\ \ge\ 2^{\Omega(m^{1/8}/\sqrt{\log m})}. \qquad (1)
```

The examples can have $`m=2k`$. A second parameter choice gives examples, also available at $`m=2k`$, with

```math
S_1(F)\ \ge\ 2^{\Omega(m^{1/12}/\sqrt{\log m})}. \qquad (2)
```

The two estimates use different layer families before padding. All gates count once, including input negations and all gates producing a complemented bit. Only binary AND, binary OR and unary NOT are allowed, with constants, wires, arbitrary fan-out and unrestricted depth. The lower bounds apply to arbitrary nonuniform DAGs. In particular (1) rules out any one polynomial in $`m+s`$ for the requested positive evaluation. Neither estimate compares a cheap one-NOT circuit for an increasing bit with its positive redesign.

## Two full layers of observations

Take $`n=2^L`$ for large integers $L$, a field of size $`Q=2n`$, and split its evaluation points into two disjoint domains of size $n$. On each side there are $`m=nQ`$ distinct positions, one per possible observation $`(u,a)`$ of value $a$ at point $u$ on that side. A set of observations is **consistent at points** if it assigns at most one value per point. For $`2\le k\le n`$ set

```math
K(p,q)=0 \quad\Longleftrightarrow\quad
p\cup q\text{ lies on the graph of a polynomial of degree less than }k. \qquad (3)
```

Each side ranges over **all** sets of $k$ observations, including sets that repeat a point with different values. If $q$ repeats a point, its left acceptance slice is the entire layer, realized by the OR of all positions. Otherwise $q$ fixes a unique polynomial by interpolation. The rejecting left sets are exactly all $k$-subsets of its left graph. Acceptance is the OR over positions off that graph. The argument in the other direction is identical. The rejecting rectangles given by entire graphs have unions of size $n$ on each side. Two distinct polynomials may agree on as many as $`k-1`$ points, although no $k$-set identifies both.

If either side has size below $k$, the union answer is zero. Otherwise it is zero exactly when the whole pair lies on a common graph. To prove the converse to the immediate implication, suppose every contained pair rejects. Fix one pair. Holding its right member fixed forces all left positions onto the same graph, since each position participates in a contained left member. Holding the original left member fixed does the same on the right. This proves the characterization on the full cube.

For ordinary size, use prefix thresholds at all positions and ranks to extract the first $k$ present observations on the left, when available. Equality to a rank uses a threshold and a complemented next threshold. Use presence bits and those rank bits to OR the selected points and values into one-hot field registers. Reject the common-graph test on repeated points among these observations. Otherwise interpolate by the Lagrange formula and compare every present observation with its evaluation. A fixed binary field operation on one-hot registers costs $`O(Q^2)`$ gates by one product per input pair followed by disjoint output lists. Define inverses arbitrarily at zero and detect bad denominators separately. Interpolation uses at most $`O(nk^2)`$ field operations for all points. The rank and routing work costs at most $`O(m^2 k)`$ gates even with independent lists, and the comparisons and final thresholds fit in $`O(m^4)`$ total. This counts NOTs. On a pair of layer members the same circuit computes $K$.

**Central layers.** Append $`b=m-2k`$ free filler positions per side and use $`m'=m+b`$, $`k'=k+b`$. Every layer member still has at least $k$ original observations. Apply (3) after ignoring the fillers. If the fixed member does not lie on a graph, its entire opposite layer accepts. Otherwise it determines a unique graph, and its rejecting sublayer uses exactly the graph positions and all fillers as its ground set. Thus both slice conditions survive and $`m'=2k'`$. The same algorithm checks the original observations after testing the new side sizes. Setting all fillers high recovers $F$ by the characterization above. This is a constant restriction and $`m'\le 2m`$.

## A hitting estimate for mutually exclusive labels

We prove the needed approximation estimate directly. Inputs have at most one present label per point under the following negative test $`N_\rho`$. Draw a uniformly random polynomial of degree less than $k$ by its $k$ independent uniform coefficients. Independently keep each evaluation point with probability $`0\lt\rho\le1`$, including its single observed label when kept. These words always reject $F$. On at most $k$ distinct points the values are uniform and independent, since evaluation there is a surjective linear map by interpolation. The observation indicators at the **same** point are mutually exclusive. Treating them as independent would give an invalid hitting argument.

Put $`a=Q/\rho`$ and $`\beta=aR`$ with $`R\ge1`$. Consider a probability law on sets $S$ of $d$ observations, each consistent at points. Assume it is $`\beta`$-spread, meaning $`\Pr[T\subseteq S]\le\beta^{-|T|}`$ for every fixed set $T$. Let $h$ be positive and even, $`1\le d`$, $`hd\le k`$ and $`hd/R\le 1/2`$. Then

```math
\Pr_{Z\sim N_\rho}[\text{no }S\text{ in the support lies in }Z]
\ \le\ 2(96hd/R)^{h/2}. \qquad (4)
```

Indeed write $`I_S(Z)=a^d[S\subseteq Z]`$ and $`D(Z)=\mathbb E_S I_S(Z)`$. Each term has mean one. On a miss $`(D-1)^h=1`$. Expand the expectation of this nonnegative power by drawing $h$ independent terms $`S_1,\ldots,S_h`$. For each tuple the inner expression is

```math
\mathbb E_Z\prod_{j=1}^h (I_{S_j}(Z)-1).
```

If one term shares **no evaluation point** with any other term then this expression vanishes by independence on the at most $`hd`$ points used. For all remaining tuples its absolute value is at most

```math
2^h a^{hd-|\bigcup_j S_j|}. \qquad (5)
```

Here the union counts distinct **observations**, including conflicting labels as distinct. In the expansion over subtuples a conflict makes the corresponding product expectation zero. A compatible subtuple with index set $A$ contributes in absolute value $`a^{d|A|-|\bigcup_{j\in A}S_j|}`$, by the sampling law. Adding terms can only increase the exponent. This proves (5).

For a specified order put $`U_j=\bigcup_{\ell\lt j} S_\ell`$ and $`W_j=a^{|S_j\cap U_j|}`$. Let $`E_j`$ say that $`S_j`$ and $`U_j`$ share at least one point, irrespective of label. The product of the $`W_j`$ is exactly the power of $a$ in (5) in **either** order. In a tuple without an isolated term, each index has an earlier or a later neighbor. Thus in forward or in reverse order at least $`h/2`$ of the events $`E_j`$ occur.

Conditional on all earlier choices we have

```math
\begin{aligned}
\Pr(E_j\mid U_j)&\le |U_j|Q/\beta\le hd/R,\\[0pt]
\mathbb E[W_j\mid U_j]
&=\sum_{T\subseteq U_j}(a-1)^{|T|}\Pr[T\subseteq S_j]
 \le (1+1/R)^{|U_j|}\le 1+2hd/R\le2,\\[0pt]
\mathbb E[W_j [E_j]\mid U_j]&\le\Pr(E_j\mid U_j)+\mathbb E[W_j-1\mid U_j]\le3hd/R .
\end{aligned} \qquad (6)
```

The first line unions over at most $Q$ possible labels per earlier point. The second uses $`\exp(u)\le 1+2u`$ on $`[0,1/2]`$. Choose one order and $`h/2`$ required overlap indices. Bounding the last factor conditionally and working backwards gives at most $`(6hd/R)^{h/2}`$ for the expected weight product with these requirements. There are two orders and at most $`2^h`$ choices of indices. Multiplying by $`2^h`$ from (5) proves (4). This proof uses only low-order point independence even after thinning.

## A separator estimate for shared gates

Use integers $`r\ge1`$ and even $`h\ge2`$ with $`2rh\le k`$, and assume $`2rh/R\le1/2`$. Write

```math
\epsilon=2(192rh/R)^{h/2}.
```

Let $P$ be any random input, and $V$ the event that it is consistent at points. We need only

```math
\Pr[T\subseteq P,\ V]\le\alpha^{|T|}
\quad\text{for every consistent }T\text{ of size at most }2r.
\qquad \gamma=\alpha\beta\le 1/32 . \qquad (7)
```

For every positive circuit $C$ of $g$ binary gates at least one of these conclusions holds.

```math
\begin{aligned}
\Pr[C(N_\rho)=1]&\ge 1-4g\beta^{2r}\epsilon,\\[0pt]
\Pr[C(P)=1,\ V]&\le \frac{\gamma}{1-\gamma}
                   +g\frac{\gamma^{r+1}}{1-\gamma}.
\end{aligned} \qquad (8)
```

**Construction.** Approximate each physical wire by a disjunction of terms of size at most $r$, with at most $`\beta^j`$ distinct terms of each size $j$. Inputs and constants have exact representations, including the empty term for one. At an OR take the union of the lists. At an AND take all unions of two terms. Remove duplicates and terms inconsistent at points. This last removal costs nothing on $V$ or on negative tests. The preliminary list has width at most $`2r`$ and at most $`4\beta^{2r}`$ terms, since each incoming list has at most $`2\beta^r`$ for $`\beta\ge2`$.

Whenever the family $`\mathcal A`$ at some size $j$ has more than $`\beta^j`$ terms, take a set $D$ maximizing

```math
\beta^{|D|}|\mathcal A_D|,\qquad
\mathcal A_D=\{S\in\mathcal A:D\subseteq S\}.
```

The maximum exceeds $`\beta^j`$ by considering the empty set, so $`|D|\lt j`$ and $`|\mathcal A_D|\gt1`$. For uniform $`S\in\mathcal A_D`$, the residual $`S\setminus D`$ is $`\beta`$-spread by comparing $D$ with $`D\cup T`$ for each disjoint $T$. Replace all of $`\mathcal A_D`$ by $D$. This can only increase acceptance. Extra acceptance on $`N_\rho`$ requires $D$ present and **every** residual missed, so (4) bounds its probability by $`\epsilon`$, with no conditioning on $D$. Each replacement reduces the number of terms. Repeat until all sizes meet their bounds.

Only **after** these compressions drop terms of sizes $`r+1`$ through $`2r`$. On $P$ together with $V$ the probability of lost acceptance is at most $`\sum_{j=r+1}^{2r}\gamma^j`$ by (7). This order avoids paying for the entire Cartesian product of the two incoming lists at the small end of the dropped range.

**Accounting.** All choices are fixed for the circuit before sampling. Absent local increases on negative tests, the approximations are bounded above by the exact gates by monotonicity. Absent local drops on a consistent positive test they are bounded below by the exact gates. This induction needs one error budget per physical gate, regardless of repeated uses of its wire. Union bound the errors. If the final list contains the empty term, the first line of (8) follows. Otherwise its probability of acceptance together with $V$ is at most $`\sum_{j=1}^r\gamma^j`$, giving the second line. The lists are analytical devices only.

## Parameters and the positive lower bound

Write $`R=n^\theta`$ and choose

```math
r=\left\lfloor\frac{\sqrt R}{256\sqrt L}\right\rfloor,\qquad
h=8rL,\qquad k=2rh=16r^2 L\le R/4096 . \qquad (9)
```

For both parameter choices below $`r\to\infty`$, $`\beta\le n^2`$ for large $n$ and $`192rh/R\le 96/4096\lt1/32`$. Thus $`\epsilon\le 2n^{-20r}`$. With $`g\le 2^{4r}`$ and (7), (8) implies

```math
\Pr[C(N_\rho)=1]\ge 9/10
\quad\text{or}\quad
\Pr[C(P)=1,\ V]\le 1/10 \qquad (10)
```

for large enough $n$. Indeed the negative error is at most $`8\cdot2^{4r}n^{-16r}`$ and the second right side of (8) is at most $`(1+2^{-r})/31`$.

Draw $U$ by picking $k$ distinct points uniformly on each side independently, then giving each of the $`2k`$ points an independent uniform label. This is consistent at points. For every prescribed consistent $T$ the probability that it is contained in $U$ is at most $`(k/(nQ))^{|T|}`$ by sampling without replacement on each side. The left labels prescribe a unique polynomial. All right labels agree with it with probability $`Q^{-k}`$. Hence $`\Pr[F(U)=1]=1-Q^{-k}`$.

Take $`\theta=1/2`$, $`\rho=1`$, $`P=U`$. Then $`\beta=QR`$ and $`\gamma=kR/n\le1/4096`$. A positive circuit for $F$ rejects every full graph and accepts almost every $U$, contrary to (10) if it has at most $`2^{4r}`$ gates. Equation (9) and $`m=2n^2`$ give (1).

## Why the hard query itself is no cheap one-NOT source

Now take $`\theta=1/3`$ in (9), and $`\rho=1/(64R)`$. Suppose $`F=H(x,\neg G(x))`$ has at most $`2^{4r}`$ gates in total, with $x$ denoting both input words. Use a dummy zero guard for a positive source. Put $`D=H(x,1)`$, $`A=H(x,0)`$. Both are positive circuits within that same bound, and $`A\le F\le D`$.

**First comparison.** Use $`P=U`$ and the thinned negative $`Z=N_\rho`$. Here $`\beta=QR/\rho=128n^{5/3}`$ and $`\gamma=kR/(n\rho)=64k/R\le1/64`$. Since $D$ accepts almost every $U$, (10) gives $`\Pr[D(Z)=1]\ge9/10`$. We have $`F(Z)=0`$ always. Thus $`G(Z)=1`$ with probability at least $`9/10`$.

**Second comparison.** Form $`P=Z\cup U`$ with independent draws and compare it against the full negative law $`N_1`$. On $`G(Z)=1`$ and $`F(U)=1`$, positivity of $G$ and monotonicity of $F$ force $`A(P)=F(P)=1`$. The chance of any point overlap is at most $`2k\rho`$. Consequently

```math
\Pr[A(P)=1,\ V]\ge9/10-Q^{-k}-2k\rho\gt 4/5.
```

For consistent $T$ of size at most $`2r\le k`$, union bound over the assignments of its observations to the two independent draws. The part assigned to $Z$ has containment probability $`(\rho/Q)^{|T_Z|}`$ by point independence. The part assigned to $U$ has the previous spread bound. Their binomial sum is at most $`((\rho+k/n)/Q)^{|T|}`$. Thus for the second use of (10), $`\beta=QR`$ and $`\gamma=R(\rho+k/n)\le1/32`$. The low cofactor $A$ would have to accept most full graphs, contradicting $`A\le F`$. This proves (2).

The application of (10) to the two cofactors does not decompose a circuit into separately paid copies. Each cofactor of the single purported small DAG would itself be small. This argument uses exactly one guard. The bounds concern the independent union function. The single-output source discussed separately can have a different total output and a much cheaper redesign.

## Method and status

This is a hand proof for independent review. The gate argument follows Razborov approximation, in particular the spread versus sunflower comparison of [Cavalar, Borém Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, Theorem 3.3 and Section 4.2](https://arxiv.org/pdf/2512.19515v1#page=19). Compare the maximization in [Sheshadri, Corollary 3](https://arxiv.org/pdf/2608.07611v2#page=6) and the bounded independence hypothesis there. Here an arbitrarily small negative error is impossible for the family of singleton observations all naming the **same** point with different labels after thinning. What makes (4) useful is spread on individual observations at scale $`QR/\rho`$ and the ability to charge overlap of points separately from duplication of observations. Equations (4)–(10) are proved here without invoking an external lower bound. Priority of the result is open.
