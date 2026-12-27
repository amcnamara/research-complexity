# A common product for polynomially many prescribed lists

**RANDOM · saving · candidate.** The simultaneous bound holds. We reduce the number of relevant lists to two on each of polynomially many products. The reduction shares the expensive sampled gates across centers. Only the final circuit is evaluated on a raw input. The sample of hard inputs, directed graph and colorings serve to specify its gates.

## Statement

Use exact nonuniform circuits with one output on $m$ raw bits. Count each binary AND or OR and each unary NOT, including input negations, once. Inputs, constants, wires, fan-out and depth are free. A positive circuit uses no NOT. For a nonconstant total increasing bit $h$, take $Y$ to be the minimal winners and $Z$ the maximal losers. Let $`M=S_0(h)`$ and $`s=S_1(h)`$ be the minimum sizes with zero and at most one NOT. Set $`a=s+1`$ and $`d=m+1`$.

Take $`t\ge1`$ prescribed lists of positive tests on those same raw bits with nonnegative weights. For each list define

```math
\begin{aligned}
T_i &= \sum_j w_{ij}(a+S_0(P_{ij})),\\[0pt]
g_i(y,z)&=\sum_j w_{ij}(P_{ij}(y)-P_{ij}(z))\ge1,\\[0pt]
B_i(y,z)&=\sum_j w_{ij}(1-P_{ij}(y))P_{ij}(z).
\end{aligned}
```

Each gap is required on every pair in $`Y\times Z`$. For $`b\ge1`$ call a product $`U\times V\subseteq Y\times Z`$ eligible if **every** pair on it satisfies $`B_i\gt b g_i`$ for **every** $i$. Its price is the minimum number of positive gates needed just to accept $U$ and reject $V$, using arbitrary new circuits on the original inputs. Let $R$ be the maximum price over nonempty eligible products, zero if there is none. Put $`P=(1+b)\sum_i T_i+R`$.

**Theorem.** With an absolute implied constant,

```math
M\le O(d^{26}t^6)P.
\qquad (6)
```

In particular $`t\le m`$ gives a fixed polynomial in $m$. On the two complete extremal sets a positive separator is exact everywhere by monotonicity. The proof also works on arbitrary nonempty sets of winners and losers, with any $`a\ge1`$, taking $M$ to mean their minimum positive separator price. That assertion by itself makes no claim about how to extend beyond the two sets.

We may suppose $`(1+b)\sum_i T_i\lt 2^m`$. Otherwise the direct size $`2(2^m-1)`$ bound suffices, obtained by recursively ORing a low cofactor with the high cofactor AND the selected variable. A monotone completion is available in the promise version too.

## Two existing ingredients

**Only two lists at a time.** The [one-list price proof](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/proof.md#claim) gives $`A((1+b)T_i+R_i)`$ on any product, for $`A=C d^4\ge1`$ using its elementary sorting version. Here $`R_i`$ tests just that list for eligibility. The argument needs only $`a\ge1`$ to charge the mass. Apply the same result to the second list on each product in the first maximum, using the original weights. Thus if on a product $`U\times V`$ one specifies a set $I$ of at most two indices such that

```math
\forall (y,z)\in U\times V,\qquad (\exists i\le t:\ B_i\le b g_i)\ \Longrightarrow\ (\exists i\in I:\ B_i\le b g_i),
\qquad (7)
```

the price of separating $U$ and $V$ is $`O(d^8 P)`$. Indeed the last maximum in the two applications is at most $R$. With no indices (7) means every pair is eligible, and one separator suffices. This is the constant-length part of [the previous iteration (15)](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/result.md#a-common-product-for-several-prescribed-solutions). We will use no iteration growing with $t$.

**A small hard set.** For $`1\le k\le 2^{m+1}`$ integral, there are absolute constants $`c_0,c_1\ge1`$ such that

```math
M\gt c_0 d(k+d)
\quad\Longrightarrow\quad
\exists S\subseteq Y\cup Z,\quad |S|\le c_1 d k,\quad M(S)\gt k.
\qquad (8)
```

Here $`M(S)`$ is the minimum positive price for the prescribed labels on $S$. We use the anti-checker argument of [Lipton and Young, Theorem 6](https://arxiv.org/pdf/cs/0205035#page=4) with a gate count and positive majority. If for each input distribution a positive circuit of size at most $k$ had error at most one quarter, finite minimax would give a distribution of such circuits with this error on every input. Majority of $`32d+1`$ independent draws would suffice for exactness with positive probability. Indeed the error per point is at most $`e^{-4d}`$ by Hoeffding and there are at most $`2^m`$ points. Insertion sorting on the outputs costs $`O(d^2)`$ gates. This contradicts the premise for sufficiently large $`c_0`$.

For the resulting adverse input distribution, take $`\lfloor c_1 d k\rfloor`$ independent samples. There are at most

```math
(k+1)(m+k+2)\left(2(m+k+2)^2\right)^k=\exp(O(dk))
```

circuit descriptions by gate order. Each has probability at most $`(3/4)^{\lfloor c_1 d k\rfloor}`$ of getting all samples right. A union bound for large enough $`c_1`$ proves (8), after deleting duplicates. Thus it suffices to refute a small hard set. Directly repairing exceptional points on the entire cube could be too expensive.

## Removing large outgoing neighborhoods

On a set as in (8) form a simple directed graph across the two labels. Put an edge exactly for each pair failing eligibility, that is, with $`B_i\le b g_i`$ for at least one list. Label the edge by one such $i$. Direct it from the smaller midpoint offset $`\delta`$ in **that list** to the larger, breaking ties by a fixed order. All the offsets can be taken on the original sets. Only one edge is used per pair.

For every list prepare the wires of [the shared circuit lemma](neighbors.md). Total preparation costs $`O((1+b)d^3\sum_i T_i)`$. For **any** vertex $p$, an additional $`c_2 t d^3`$ gates suffice for one correction including its attachment, for an absolute $`c_2\ge1`$.

* At a losing $p$, OR the neighborhood outputs over the lists. This accepts all its outgoing neighbors and rejects all losers. Attach this correction by OR.
* At a winning $p$, AND the outputs over the lists. This rejects all its outgoing neighbors and accepts all winners. Attach it by AND.

An output may repair more points of the same label. It can never damage a correct opposite label. The cost $`c_2 t d^3`$ does not include another copy of the sorted wires.

Put

```math
D=\left\lceil 4c_1 c_2\, t d^4\right\rceil.
```

While some vertex has more than $D$ outgoing neighbors in the remaining graph, remove those neighbors and reserve one correction at that vertex. Use the induced graph after each removal. The number of reserved corrections is at most $`c_1 d k/D`$, so their total cost outside the shared preparation is at most $`k/4`$. They will be attached once, **after** the remaining points are handled. The residual out-degree is at most $D$. Incoming degree may be arbitrarily large.

## Handling small out-degree with two lists

Color each remaining vertex independently and uniformly in $`C_*=16D^2`$ colors. A point is good when its outgoing neighbors have pairwise distinct colors. By a union bound on collisions each point fails with probability at most $`1/32`$. Take $`2d+1`$ independent colorings. We may fix them so every point is good in a strict majority. Indeed for one point and $`l=2d+1`$ trials the chance of at least half failures is at most $`2^l(1/32)^{l/2}\lt 2^{-l}`$, and again there are at most $`2^m`$ points.

Fix one coloring. We need correctness just at its good points. For each ordered pair of colors $`\alpha,\beta`$ consider the good winners of color $`\alpha`$ and the good losers of color $`\beta`$.

1. Group the winners by the label $i$ of their unique outgoing edge toward color $`\beta`$ if present, using $`i=0`$ for absence.
2. Group the losers by the label $j$ of their unique outgoing edge toward color $`\alpha`$ if present, using $`j=0`$ for absence.
3. On each resulting product every pair that fails eligibility has an edge directed one way or the other. Its label is therefore $i$ or $j$, and that label is nonzero. This proves (7) with just the nonzero indices in $`\{i,j\}`$.

The group of a vertex may depend on the **opposite color**. First combine the product separators inside each fixed color pair. For each winner group AND over loser groups, then OR over winner groups. This accepts all good winners of that color and rejects all good losers of the opposite color. Use zero if the winner side is empty and one if just the loser side is empty. Now for each winner color AND over loser colors, then OR over winner colors. This second stage handles all good points. It does not require a global grouping independent of the other color.

Take positive majority of the $`2d+1`$ coloring outputs. This restores all remaining labels even against arbitrary errors at nongood points. Attach all reserved corrections once. Every removed point is restored by some correction, and no subsequent one can undo a right answer. No membership test for the hard set, a color, a group or an exceptional set occurs in the circuit.

## Total price and contradiction

Each coloring uses at most $`C_*^2(t+1)^2`$ products, each costing $`O(d^8P)`$ including binary joins up to a constant factor. The final majority costs $`O(d^2)`$ gates. Counting the preparation once, and using $`D=O(td^4)`$, we get a positive circuit on the original inputs correct on the hard set at cost

```math
\begin{aligned}
&k/4+O\left((1+b)d^3\sum_i T_i + d^2+dD^4(t+1)^2d^8P\right)\\[0pt]
&\hspace{15mm}\le k/4+O(d^{25}t^6 P).
\end{aligned}
\qquad (9)
```

All coefficients outside $`k/4`$ are absolute. In particular no part of the coloring cost multiplies the reserved corrections.

If $`M\le4c_0d^2`$, (6) is immediate since $`P\ge1`$. Otherwise take $`k=\lfloor M/(2c_0 d)\rfloor`$. Then $`M/(4c_0d)\le k\le 2^{m+1}`$ and (8) applies. The cost in (9) must exceed $k$, whence $`k\le O(d^{25}t^6 P)`$ and (6) follows. The proof is nonuniform. The majority argument in (8) is what converts a circuit bound on small labelled sets into a bound for the whole prescribed domain.

In particular this argument permits a new positive circuit at each use of a restricted separator, and shares all sampled gates needed for the extra one-sided corrections. It never changes the lists after choosing a product. The proof needs neither independence among lists nor any lower bound on atom weights.
