# What a strict comparison can transmit across patches

**RECURSE · signed · author result.** When a response to a price change is carried by slots private to individual queries, earlier gates have to split signals between queries. A gate responding on only one or two queries cannot supply the required increase of the potential below. Sampling several sizes prices these splits by actual strict comparisons at **one** register exposure. This gives a test of feasibility in addition to the matrix span test of [the parent](../ir-recurse/result.md) at `be8ae202d2767d403717fbb980b57bfb49e5ab01`.

## Actual prices and orientations

Use the [sprint model](../../../../SPRINT.md) at a current length $m$. One graph computes the support of all binary singles and unordered pair products on every real price. For finite uniform error, divide the graph on positive dilations by the dilation and take limits through every affine map and maximum. This removes biases and gives the exact homogeneous support. Subtract one slot per physical maximum, collecting all linear wiring, including every direct price input. The gaps satisfy

```math
           g=Bw+A[g]_+,\qquad A\ \text{strictly lower triangular}.             \qquad (1)
```

Use arbitrary signs, depth and shared wires. A binary maximum is counted once. Injectivity of $B$ follows because the output is linear on its kernel and the hull is full dimensional by the empty word, singletons and doubletons.

Choose two disjoint retained banks $x,y$ of $u$ labels each and a register $U$ of $`\ell=\lceil\log_2(2u+1)\rceil`$ other labels. For each sign $`a\in\{-1,1\}^u`$ use the price $`q_a(z)`$ of

```math
       -(u+a\cdot x-U)^2+(u+a\cdot x-U)(z\cdot y),\qquad \|z\|_1\lt1.            \qquad (2)
```

Drop constants and reduce bit squares. Each retained word has a unique maximizing completion with zero discrepancy, since every nonzero integer discrepancy has strictly negative score. Write $`T_a z=q_a(z)-q_a(0)`$. Its mixed block is $`az^\top`$. Before choosing signs, fix a linear decoder $F$ with $`FB`$ reading this mixed price block. Such a decoder exists by injectivity.

Take a finite family $`\mathcal A`$ of $N$ distinct signs. For each choose any open perturbation patch with constant ternary gap signs. Such patches exist by finite piecewise linearity. They can differ between queries. For each $a$ the **whole** $u$-dimensional variation is read on a single patch. Denote the row of coefficients of $z$ in gap $i$ on this patch by $`f_i(a)`$, and split it as

```math
         f_i(a)=f_i^+(a)+f_i^-(a).
```

Put the entire row on the slot matching the actual strict sign. Put zero on both slots of a persistent tie, where the row is zero. A negative gap may have a nonzero row, even though its hinge output is zero. A strict constant gap is charged in the child but contributes no row. Equation (1) gives

```math
 \begin{aligned}
 f_i(a)&=B_iT_a+\sum_{j\lt i}A_{ij} f_j^+(a),\\[0pt]
 B T_a z&=\sum_i \big((e_i-Ae_i) f_i^+(a)z+ e_i f_i^-(a)z\big).
 \end{aligned}                                                               \qquad (3)
```

Applying $F$ gives a representation of $`az^\top`$ by the actual slots. No formal change of signs, mask on a tie or choice of columns after seeing the child direction is used.

**Exact support imposes another check.** Let $`D_a`$ be the span of the chosen columns of *all* strict gates at the price, before applying $F$. If $`Bv\in D_a`$, then $v$ is constant as a functional on the maximizing face. Indeed in the directional circuit at that price, put the expansion coefficients on the strict gap derivatives and zero at every tied gap. This solves the triangular derivative equations by (3) with the fixed strict signs. The solution is unique by forward substitution. Negating $v$ negates this solution, so the two opposite output derivatives sum to zero. Their sum is the width of the face in direction $v$. In particular no nonzero price supported entirely on retained singles and products can be absorbed in this way. This excludes treating any surplus of decoded columns as free price directions.

## The charge

Let $b$ be the rank of the augmented sign vectors $`(1,a)`$ on $`\mathcal A`$. A slot is **private** if its response row is nonzero on exactly one query in this family. For each $a$ let $`\lambda_a`$ be the dimension spanned by its private rows in $`(\mathbb R^u)^*`$. Write $`\bar\lambda=N^{-1}\sum_a\lambda_a`$. This definition uses oriented slots, so one physical gate can have a private row on each side.

Write $`t_i^+,t_i^-`$ for the numbers of nonzero positive-slot and negative-slot responses at gate $i$, and $`t_i=t_i^++t_i^-`$. Let $`J=\{i:t_i\ge3\}`$. For $`N\ge2`$ the following inequalities hold.

```math
 \boxed{\displaystyle
  \sum_{\substack{r=1,2,4,\ldots\\r\le N}}
        \left(\bar\lambda-\frac{2ub}{r}\right)_+
  \ \le\ \frac{12}{N}\sum_{i\in J}\sqrt{t_i^+t_i^-}
  \ \le\ \frac{6}{N}\sum_{i\in J} t_i .}                                     \qquad (4)
```

The last expression is six times the average number of responding positions in $J$. In particular at least one price deletes at least one sixth of the left side from $J$ alone. One can add the average of any other credits on positions **outside** $J$, or deduct the part of a preexisting charge that overlaps $J$. Formula (4) is useful when the private rows span many directions on a large family with small affine dimension.

### Why the charge holds

Fix a sample $`S\subseteq\mathcal A`$ of size $r$. A row is now an array in $`\bigoplus_{a\in S}(\mathbb R^u)^*`$. Start $W$ as the span of all these arrays $`a\mapsto B_i T_a`$. Its dimension is at most $`ub`$ since the price variation depends affinely on $a$. In physical order append the array $`f_i^+`$ to the span at gate $i$. By (3), $`f_i`$ is already in $W$ just before this operation. Thus $`f_i^-`$ also belongs to the new span. Write $`P_a`$ here for the coordinate subspace supported on query $a$. Use the potential

```math
             \Phi(W)=2\dim W-\sum_{a\in S}\dim(W\cap P_a) .                     \qquad (5)
```

It lies between $`\dim W`$ and $`2\dim W`$ since the intersections are in direct sum. At the end $W$ contains all globally private rows on the sample. Its potential is at least $`\sum_{a\in S}\lambda_a`$.

Each append increases the potential by at most two. Without both nonzero signs on the sample it cannot increase the span. If the gate has both signs but responds on only two queries, write the two rows as $x,y$ supported on distinct queries. We have $`x+y\in W`$. Either the span is unchanged, or adjoining $x$ creates **two** new private directions, one in each of the corresponding coordinate intersections. In the latter case both $x$ and $y$ were outside $W$, and both are now inside. The potential again cannot increase. [Split.lean](Split.lean) proves this step for arbitrary real subspaces.

Consequently for each sample

```math
 \sum_{a\in S}\lambda_a
       \le 2ub+2\#\{i\in J:S\text{ sees both nonzero slot responses at }i\}.      \qquad (6)
```

For a uniform sample without replacement, each opposite pair is present with probability $`r(r-1)/(N(N-1))`$. With $`p_i=\sqrt{t_i^+t_i^-}/N`$, the union bound is at most $`\min(1,2r^2p_i^2)`$ for gate $i$. Take expectations, divide by $r$ and retain the positive part of the excess. Sum over powers of two. For $`p_i\gt0`$ the sum of $`2rp_i^2`$ up to $`r\le1/p_i`$ is at most $`4p_i`$. The remaining sum of $`1/r`$ is at most $`2p_i`$. Zero terms need no split. This proves (4), using the arithmetic-geometric mean for the last inequality.

### One child and scope

For the maximizing trial take a point of its actual patch. Feed the transpose of the projection to the retained coordinates into the right derivative at that point. Substitute each strict winner at all consumers and compute one maximum of derivatives at each tie. Losing words stay out for sufficiently small positive steps in each fixed direction, so the output is exactly the smaller support for every real price with this same graph. There is no new maximum. Sampling is only used to prove existence. The circuit is deterministic and no trial's deletions are added to another's.

After a previous exposure or a complete replacement recompute everything, including the decoder, on the new graph. With starting cost $M$, actual residual cost $M'$ including repairs, and $d$ certified new strict gates, the total saving is $`M-M'+d`$. Count all removed labels in [test (2)](../../../../SPRINT.md#the-test-at-a-hard-length).

This argument exploits an ordered split into two slots of one gate. A pair of unrestricted lifts has the face restriction of [the parent](../ir-recurse/register.md#the-same-rule-for-arbitrary-lifts) but no such ordered split has been justified. No new bound on $V$ follows here.

## Verification

[The exact test](split_check.py) routes one perturbation coordinate through all eight three-bit sign patterns. Its inputs are actual readings of (2) with $`u=3`$, including the mixed readings. Every prefix indicator and clamp is a signed affine operation or a hinge. At the chosen point every coordinate of $z$ is $`1/8`$. The three identical channels can share the prefix tests. The script checks one channel, on all 255 nonempty query samples. There are 53 physical gates in that channel, 107 rank increases splitting two responding queries across the samples, and nine increases of (5). None of the two-query splits raises (5). This tests the ordered subgraph, without asserting that it computes the scalar target by itself.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-feasible
python3 -B "$d/split_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Split.lean")
node graph/github_math.cjs "$d/split.md"
```

The Lean axiom report for `StrictSplit.two` contains only `propext`, `Classical.choice` and `Quot.sound`. The use of the split in the whole graph, the sampling inequality and the child proof are hand deductions.
