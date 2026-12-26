# Comparing one score after a deletion

Use the [split and estimates (1)–(7)](split.md). Let $P$ be the score of one slot, with real quota $b$. Write $E$ for a relabelled witness and $`R'`$ for the shared product background. We want to compare $E$ to every set

```math
N\supseteq R'\cup(E\setminus\{x\}). \qquad (8)
```

The missing vertex $x$ will be chosen later. The deterministic constructions in this file use only the score, quota, density and length.

Two different uses of (2) are needed. A growing scale gives a short list of vertices to check for deletions. A fixed scale tests whether one particular vertex can be omitted at all.

## Growing scales for an exact decomposition

At depth $i$, starting at zero, use (2) with

```math
s_i=D^{2^i}. \qquad (9)
```

Here $`s_i`$ is the scale in that application of the split. Write the current polynomial as

```math
P(X)=a+B(X)+\sum_{v\in A}[v\in X] P_v(X). \qquad (10)
```

Indeed assign each positive residual weight $`w_e-d_e`$ to just one vertex $`v\in A\cap e`$. Put that mass on $`e\setminus\{v\}`$ in $`P_v`$, retaining constants. Omit vertices receiving nothing from the sum and from $A$. Each child has smaller maximum degree as a polynomial and does not involve $v$. Split the children in the same way until reaching constants. Write $Z$ for the union of all the sets $A$ in the tree, and $`\ell(P)=a+\tau M`$ with the portion mass at this node. At a constant use $`M=0`$ and no children.

For a quadratic, the root has at most $`2D`$ children. Each child consists of a constant from a vertex weight and a linear form from pair weights. Its split uses $`D^2`$, so the entire list $Z$ has size $`O(D^3)`$. A pair meeting two root vertices is assigned once. In particular no order comparison of the original vertex coefficients is assumed.

At depth $i$ there are at most $`r^iD^{2^i-1}`$ nodes per slot by the product of the earlier branching bounds. Consequently

```math
|Z|\le K:=\sum_{i=1}^r r^iD^{2^i-1},\qquad
B(E)\le\tau M\le B(R') \quad\text{at every node}. \qquad (11)
```

The size bound $`K=O_r(D^{2^r-1})`$ is deterministic. The comparisons hold simultaneously across $`O(m)`$ slots and a fixed number of rows except with probability $`o(1)`$. For (4) the total error at depth $i$ is $`O_{\rho,r}(D^{2^i-1}/s_i)=O_{\rho,r}(1/D)`$ up to the fixed multiplicative factors. Estimate (6) costs only $`m^{-32}`$ per node. The increase in (9) pays for the growing number of orders, even though their weights may have arbitrary ratios.

### What the levels guarantee

Under (11) every $N$ as in (8) satisfies $`P(N)\ge\ell(P)`$ and

```math
v\in A\cap N\ \Longrightarrow\ P(N)\ge\ell(P)+\ell(P_v).
\qquad (12)
```

This follows from (10), monotonicity of the portions and nonnegativity. If $`x\notin Z`$, then $`P(E)\le P(N)`$. Indeed every present vertex indexing a summand of (10) survives at every node, so induction gives the inequality for each such summand as well as the portion.

Now suppose $`E\cap Z\subseteq\{x\}`$. At the root only $x$ can contribute to the sum in (10). If it contributes, no vertex of its child list can be present, since $`P_x`$ does not involve $x$. Hence

```math
P(E)\le
\begin{cases}
\ell(P)+\ell(P_x)& x\in A,\\[0pt]
\ell(P)&x\notin A.
\end{cases} \qquad (13)
```

Order just the root vertices $`p_1,\ldots,p_l`$ by nonincreasing child level, breaking ties deterministically. For $`x=p_j`$ at rank $`j\ge2`$, a hit of $`R'`$ among the earlier vertices now suffices by (12)–(13). For $`x=p_1`$ the only unresolved case has $`b\le\ell(P)+\ell(P_{p_1})`$. At a higher quota the witness cannot pass under the single-hit assumption.

## A fixed scale for crossing the quota without one point

For any polynomial $Q$ of the form (1) and sufficiently large **fixed** integer $T$, there is a deterministic level $`L_T(Q)`$ and an increasing event $`J_T(Q)`$ on at most $`r^2(T+D)`$ bits from its support, with

```math
\begin{aligned}
\Pr[Q(E)\gt L_T(Q)]&=O_{\rho,r}(1/(mT)),\\[0pt]
\Pr[J_T(Q)]&\ge \rho^{r^2T}(2\tau)^r,\\[0pt]
\Pr[J_T(Q),\ Q(R')\lt L_T(Q)]&\le r m^{-32}.
\end{aligned} \qquad (14)
```

Use (2) at scale $T$. Include the constant and $`\tau M`$ in the level. Require all of $A$ in the background and the test (7) on the portion. Now **set the whole cover to one in the residual**. This replaces each residual edge by $`e\setminus A`$, with its residual weight. Merge equal terms and add constants as needed. The resulting polynomial $`Q^+`$ has maximum degree lower by at least one. For every $X$,

```math
Q(X)\le a+B(X)+Q^+(X),
\qquad A\subseteq X\ \Longrightarrow\ Q(X)=a+B(X)+Q^+(X).
\qquad (15)
```

Continue at the same scale on this one polynomial. Add its level and conjoin its tests. At a constant use the constant itself and the true test. A quadratic thus requires just one additional linear split, even with arbitrarily many residual pairs. In this step a pair on two cover vertices becomes **one constant**.

The at most $r$ applications of (4) imply the first bound of (14), with uniform constant for all fixed $T$ above a fixed lower cutoff. The total number of required cover points is at most $`r^2T`$, and at most $`r^2D`$ more positions occur in (7). All events are increasing in product bits, so their intersection has probability at least the product of their probabilities. This follows for two events by induction on the bits, conditioning on the final bit and using that both conditional probabilities increase with it. Iterate for more events. Equation (15) and the last bound of (7) now give the last line of (14) by a union bound. We never condition the latter bound on test success.

## Protecting at most one position

For a nonempty root list put $`p=p_1`$ and set $`Q(X)=P(X\setminus\{p\})`$, using the **original** polynomial. In particular $Q$ includes all terms avoiding $p$, including any portions assigned during (10). Choose $`T_0`$ large enough for (14). At a fixed integer $`T\ge T_0`$ protect $p$ exactly when

```math
b\le\ell(P)+\ell(P_p),\qquad
\max_{T_0\le s\le T} L_s(Q)\lt b .
\qquad (16)
```

With no root list protect nothing. The maximum over integers makes protection decreasing in $T$ without assuming monotonicity of any split.

**Reserved use.** If $p$ is protected and $`x\ne p`$, a fall from $E$ to $N$ requires $`Q(E)\ge b`$. Indeed if $`p\in E`$ then $`p\in N`$, so (12) pays the quota. For $`p\notin E`$ the entire score is $`Q(E)`$. By (14) the exceptional pass has probability $`O_{\rho,r}(1/(mT))`$ on each row. This use needs (11) but places no restriction on the number of hits in $Z$.

**Local use.** Allow only candidates $x$ different from any protected first vertex. Require

```math
x\in Z\ \Longrightarrow\ E\cap Z\subseteq\{x\}. \qquad (17)
```

Use these increasing tests on $`R'`$.

* At $`x=p_j`$ with $`j\ge2`$ require a hit among the preceding vertices.
* At $`x=p`$ with $`b\le\ell(P)+\ell(P_p)`$, protection failed. Choose a fixed $s$ from (16) with $`L_s(Q)\ge b`$. Use $`J_s(Q)`$ from (14), excluding the lower-tail failure in its last line.
* Otherwise impose no test.

In the second case $`P(N)\ge Q(R')\ge b`$. In all other cases (11)–(13) apply. Thus (8), (11), (17) and these local conditions imply

```math
P(E)\ge b\ \Longrightarrow\ P(N)\ge b. \qquad (18)
```

Every test excludes $x$. The second case reads only positions in the support of $Q$. The first uses distinct earlier vertices. The support size is $`O_{r,T}(D)`$ and at rank $j$ the negative log of the passing probability is at most $`C_T/j^2`$ for a fixed $`C_T`$, since (14) is bounded below for fixed $T$ and $`\sup_{j\ge2}-j^2\ln(1-(1-\rho)^{j-1})\lt\infty`$. These bounds hold for each observer separately.
