# Three calls also control the weight of large parts

The [fixed-depth count proof](slopes.md) freezes one common address set. Here we freeze a different set for each part. A cancellation specific to three calls gives a bound for **arbitrary** numbers of parts, even when most of them are tiny.

Use the same model and notation $`N=2^{u^2}`$, $`\tau=u!/N`$, $`w_b=|b|/V`$, $`g(p)=2p(1-p)`$. Let $m$ denote the number of relabelling orbits. The hypotheses here include ordinary agreement on every invariant table. Put $`c_*=(1+\epsilon)\tau`$. We prove

```math
\sum_b (w_b-c_*)_+=o(1).\qquad (10)
```

In particular the total mass of parts heavier than $`(1+\alpha)\tau`$ tends to zero for each fixed $`\alpha\gt0`$. This is stronger than a support count.

## Two backgrounds with the same output

Use [the reference transcript idea](../logic-path-shared/lower.md#each-rank-can-respond-on-at-most-one-free-orbit) at `a960b41edc1e033ff9b7106d605be5c38185d9e9`. Run one reference rank on zero and pin the at most three orbits it reads to zero. Let $U$ be the other addresses, a union of whole orbits. The reference rank returns the same bit on all tables respecting the pins. On **invariant** tables respecting them, every rank gives this same bit by ordinary agreement. Write $`p_b(f)`$ for the fraction of ranks in part $b$ giving the other bit. All subsequent tables respect the pins. We always have $`D=\sum_b w_b g(p_b)`$.

Let $X$ have independent fair bits on $U$. Define

```math
z_b^2=\mathbb E_X(1-2p_b(X))^2,\qquad
\eta=\epsilon+3\tau+m/N.
```

A free orbit of size $s$ contributes $`(s-1)/(2N)`$ to $`\mathbb E_X\Delta`$. Pins remove at most $`3u!`$ entries. Thus $`\mathbb E_b z_b^2=1-2\mathbb E_X D\le\eta`$, where the expectation over parts uses their weights. In particular $`\mathbb E_b z_b\le\sqrt\eta=o(1)`$ by [the orbit count](../logic-path-shared/cells.md#counting-the-exceptional-cells).

For $`j=0,1`$ let $`h_j`$ be the table constantly $j$ on $U$, zero on the pins. A superscript denotes flipping the entries in a set. For $`x\in U`$ define

```math
p_{jx}=p_b(h_j^{\{x\}}),\qquad
A_x=(p_{0x}+p_{1x})/2,\qquad
B_x=(p_{0x}^2+p_{1x}^2)/2 .
```

Suppress $b$ inside a part. Write $`A(F)=\sum_{x\in F}A_x`$ and similarly for $B$. All terms satisfy $`0\le B_x\le A_x`$. Also $`A(U)\le3`$, since changing a rank's output requires flipping an address queried on its background transcript.

## A complementary cancellation

Fix any $`F\subseteq U`$. Start at $`h_j`$, leave $F$ fixed and flip each address of $`U\setminus F`$ independently with probability $t$. Let $`P_F(t)`$ be the expected fraction differing from the reference, averaged over the two backgrounds, and set $`R(F)=(p_b(h_0^F)+p_b(h_1^F))/2`$. Then

```math
4P_F(1/2)=A(U\setminus F)+R(F). \qquad (11)
```

Indeed $`p_b`$ is a multilinear polynomial of degree at most three in the free bits, by expanding each decision tree into leaves. The constant reference bit is essential to use the same polynomial on the two backgrounds. The only monomials that could contribute degree three in $t$ involve three distinct addresses outside $F$. Their factors after averaging the random flips give $`t^3`$ and $`(1-t)^3`$, whose cubic coefficients cancel. Thus $`P_F`$ is at most quadratic. It starts at zero, has derivative $`A(U\setminus F)`$ at zero and ends at $`R(F)`$ because flipping the complement of $F$ interchanges the backgrounds with $F$ flipped. These three values imply (11).

For a leaf-level check, a reachable nonreference leaf must request both bit values on $U$. Otherwise one background reproduces it. Discard duplicate requests, and let $`a,b'`$ count its free one and zero requests, with $`r,s'`$ of them in $F$ respectively. At half bias its two probabilities sum to $`(\mathbf 1_{r=0}+\mathbf 1_{s'=0})2^{-(a+b'-r-s')}`$. At background zero the derivative is $`\mathbf 1_{r=0}\mathbf 1_{a=1}`$ and the endpoint is $`\mathbf 1_{r=0}\mathbf 1_{s'=b'}`$. At background one interchange zeros with ones. [Replies.lean](Replies.lean) checks the identity for these counts whenever $`a+b'\le3`$. At depth four the leaf requiring two free ones and two free zeros with $`F=\varnothing`$ has positive midpoint, zero derivative and zero endpoint. Thus (11) has a genuine depth restriction.

At half bias the conditional law for background $j$ is the law of $X$ given that all entries of $F$ equal $j$. We can quantify the change in the conditional mean using only pairs in $F$. Expand $`Y=1-2p_b(X)`$ in products of the independent signs $`(-1)^{X_x}`$. These products are orthonormal, so the sum of squared coefficients is $`z_b^2`$. The degree is at most three. Conditioning kills every term having a factor outside $F$, and averaging the two backgrounds kills the odd terms. Thus the change from the unconditioned mean of $Y$ is exactly the sum of coefficients on pairs contained in $F$. By (11) for $F$ and the empty set, $`A(F)-R(F)=4(P_\varnothing(1/2)-P_F(1/2))`$, twice that change. Cauchy–Schwarz gives

```math
\begin{aligned}
A(U)&=4P_\varnothing(1/2)\ge2-2z_b,\\[0pt]
|A(F)-R(F)|&\le2\sqrt{\binom{|F|}{2}}z_b .
\end{aligned}\qquad (12)
```

The bound uses the same $`z_b`$ for every choice of $F$ in the part.

On either background, flipping just $x$ in an orbit of size $s$ gives $`\Delta=2(1-1/s)/N`$. Hence summing $`D/2`$ over the individual flips and averaging backgrounds gives $`\mathbb E_b[A(U)-B(U)]\le1+\epsilon`$. Together with (12) this gives the lower estimate

```math
\mathbb E_b B(U)\ge1-\epsilon-2\sqrt\eta .\qquad (13)
```

## Why a large part cannot supply those squares

Take $`0\lt\theta\lt1`$. Within part $b$ let $H$ be the addresses in $U$ occurring on some branch for more than a $\theta$ fraction of its ranks. A depth-three binary tree has at most seven query nodes. Thus $`|H|\le7/\theta`$. Put $`C_\theta=7\sqrt{2}/\theta`$. Then (12) implies

```math
A(H)\le1+C_\theta z_b,\qquad
B(U\setminus H)\le\theta A(U)\le3\theta . \qquad (14)
```

The second bound holds because at most a $\theta$ fraction of ranks can respond to such a flip. This also bounds the jump in $`p_b`$ under the same flip at **any** table.

Define $`\kappa_b=\sqrt{(1-c_*/w_b)_+}`$. For any table varying within at most one free orbit, $`\Delta\le\tau/2`$, so $`w_b g(p_b)\le D\le c_*/2`$. Equivalently $`|1-2p_b|\ge\kappa_b`$. When $`\kappa_b\gt\theta`$, the response cannot cross from $`p_b\le(1-\kappa_b)/2`$ to $`p_b\ge(1+\kappa_b)/2`$ using flips outside $H$ while staying in this class of tables.

Suppose $`\kappa_b\gt\theta`$. For a free orbit $O$ start at the invariant table $`h_j^O`$, with response zero. Undo the flips on $`O\setminus H`$ one at a time. Every intermediate table varies only on $O$. We reach $`h_j^{H\cap O}`$ still on the lower side. This proves $`R(H\cap O)\le(1-\kappa_b)/2`$. Thus every $`x\in H\cap O`$ on either background satisfies

```math
p_{jx}\le2A_x\le2A(H\cap O)\le1-\kappa_b+2C_\theta z_b .
```

If $`\kappa_b\le\theta`$, use $`p_{jx}\le1`$. In both cases $`p_{jx}\le1-\kappa_b+\theta+2C_\theta z_b`$. Multiply this bound by $`p_{jx}`$ and average. Using $`A(H)\le3`$ for the error terms and (14) for the main term yields

```math
\begin{aligned}
B(U)&\le (1-\kappa_b)A(H)+(\theta+2C_\theta z_b)A(H)+3\theta\\[0pt]
&\le1-\kappa_b+6\theta+7C_\theta z_b .
\end{aligned}
```

Compare with (13) to obtain

```math
\mathbb E_b\kappa_b
\le\epsilon+6\theta+(2+7C_\theta)\sqrt\eta . \qquad (15)
```

Take $`\theta=\eta^{1/4}`$ for all sufficiently large sizes. Since $`0\le\kappa_b\le1`$, the excess mass in (10) equals $`\mathbb E_b\kappa_b^2\le\mathbb E_b\kappa_b=O(\eta^{1/4})=o(1)`$.

## Count and entropy

Write $`q_b=\min(w_b,c_*)`$ and $`Q=\sum_b q_b=1-o(1)`$. The count follows from $`Q\le L c_*`$. Separately the common part $B$ has entropy

```math
H(B)\ge\sum_b q_b\log_2(1/w_b)\ge Q\log_2(Q/c_*).
```

For the second step use $`1/w_b\ge(q_b/w_b)/c_*`$ and Jensen's inequality for $`s\log_2 s`$ with weights $`w_b`$. Thus $`H(B)\ge(1-o(1))\log_2(N/u!)`$ with **no restriction on** $L$. Computing a label has a separate cost from its entropy. Both lower bounds allow arbitrary finite rank supplies.

## Verification

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-third/Replies.lean
```

Lean 4.19.0 checks `leaf` using `propext`, `Classical.choice` and `Quot.sound`. It checks `stay` using `propext` and `Quot.sound`. The latter is the step excluding a jump across the gap, in integer units. For a real positive gap one may first take any rational smaller gap still exceeding the jump, clear denominators and then pass to the limit. The tree reduction, conditioning, weight summation and limiting bounds remain hand arguments.

Run `python3 -B tests.py`. [The finite test](tests.py) uses all 5,040 ranks on seven path vertices in parts of sizes 720, 1,008, 1,728 and 1,584. Two-vertex digraphs have six moving pairs and four singleton orbits. All 4,096 tables on the pairs are tested, with the unused four bits immaterial. Three parts use branch-dependent comparisons including repeated calls. The fourth guarantees both exact zero tests. The example has relative error $`52901/13475`$ and serves only to check identities.

* Equations (11) and (12) and the exact sum of pair coefficients are checked on all 16,384 choices of part and frozen subset among the twelve moving addresses. The gap test checks 51,569 permitted steps for up to forty votes and the boundary where a jump exactly the gap can cross.
* For [the count argument](slopes.md), a shared threshold of $`1/2`$ freezes four addresses. Expansion on all 64 orbit masks gives 52 nonzero cubic coefficients over the four parts. The variance bounds at the midpoint, initial slopes, high coefficients, cut averages and the derivative in (8) are checked exactly. The summed squared residual in (8) is $`2389/80850`$.
