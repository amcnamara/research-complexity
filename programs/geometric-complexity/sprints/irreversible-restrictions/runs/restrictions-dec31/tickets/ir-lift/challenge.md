# If little is deleted, how often must the test fail?

Use the join and the surviving slack change $`e(A,B)`$ in [the path argument](deletion.md) at `f1c522bfeba055cef172ae590a237e35b29e8dad`. The first test below allows arbitrary spikes with small mean and incomplete sets of rows. The second gives an unconditional alternative in terms of the negative body. Both concern the same arbitrary pair and all fibers. Neither improves the unrestricted rate.

## One price, incomplete rows and average errors

Take $s$ a positive multiple of four. At any reached node choose a remaining block and one price deleting it. Fix one set of preimages per column as in (4) of the path argument. For each row $A$ of size $`s/4`$ test whether one choice of multipliers achieves both of these bounds.

* Include each position outside $A$ independently in $B$ with probability $`1/3`$ and no positions in $A$. Require $`\mathbb E|e(A,B)|\le1/128`$.
* Use the same law and include also one uniformly chosen member of $A$. Require $`\mathbb E|e(A,B)|\le1/128`$ under this second law.

If a fraction $`\gamma`$ of that layer passes, the number $t$ of **new** positive tight rows at that one price satisfies

```math
 t\ \ge\ \frac{127\gamma}{128(s+1)}\exp(s/11).                    \qquad (8)
```

This conclusion is uniform in the lift and in the chosen preimages. For example if the entire positive budget is at most $`m^b`$ and $`s\ge11(b+c)\ln m`$ for fixed $`b,c\gt0`$ with $`s=O(\log m)`$, then at any such test and for any choices of common columns, at most an $`O(m^{-c}\log m)`$ fraction can pass. The successful rows can change with the columns and the price. One cannot select preimages independently per entry.

**Proof.** Put $`\mu`$ on disjoint pairs by drawing each coordinate $`00,10,01`$ with probabilities $`1/2,1/4,1/4`$. Let $`\nu`$ instead force one uniform coordinate to $11$, using $`\mu`$ on the others. The marginal density of a row $A$ under $`\nu`$ relative to $`\mu`$ is $`4|A|/s`$. It is one on the chosen layer. Conditioned on $A$ the two column laws above result. Write $`u(A)`$ for the indicator of the successful rows in that layer and $`p_0=\mathbb E_\mu u=\mathbb E_\nu u`$. The layer is a mode of the $`\mathrm{Bin}(s,1/4)`$ law by the ratio of consecutive probabilities, hence $`p_0\ge\gamma/(s+1)`$. Assume $`p_0\gt0`$.

Take the $t$ nonnegative products in the first term of (4), setting row factors to zero outside the successful set. Write $M$ here for **their total entry**, and $`v=\mathbb E_\mu M`$. With $`\eta=1/128`$,

```math
 \mathbb E_\mu|M-u|\le\eta p_0,\qquad
 \mathbb E_\nu M\le\eta p_0,\qquad
 (1-\eta)p_0\le v\le (1+\eta)p_0 .
```

In particular $`t\ge1`$. We give the subcase of the [variable-height information argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/bound.md) needed here directly. Use the same four-entry estimate as for (6) in the path argument. Apply the one-coordinate averaging successively, choosing with equal probability which side to average and fixing the opposite bit at zero. At every step the entries are still products within each slot. In expectation the gain in entropy summed over the steps is at least

```math
 \frac18\sum_{i=1}^s\mathbb E_{\mu_{-i}}
       \left[M_{10}+M_{01}-M_{00}-M_{11}\right] .                  \qquad (9)
```

Subscripts specify coordinate $i$ and $`\mu_{-i}`$ uses the original law elsewhere. Indeed the lower bound on the gain is linear in the four masses. For earlier averaged coordinates, averaging over the choices gives precisely the original disjoint law. Intersections beyond one are never sampled.

Replacing the first three masses inside the brackets by $u$ would give, before the factor $`1/8`$, $`4\mathbb E_\mu(|A|u)=sp_0`$ in total since $`u_{01}=u_{00}`$. The replacement costs at most $`4s\mathbb E_\mu|M-u|`$ because each of the three patterns has probability at least $`1/4`$. The last mass costs exactly $`s\mathbb E_\nu M`$. Thus (9) is at least $`(1-5\eta)sp_0/8`$.

For a nonnegative vector of total mass $M$, entropy is at least $`-M\ln M`$. On disjoint pairs, $`M\le4^s v`$ by the minimum atom probability. For $`M\gt1`$,

```math
 M\ln M\le (M-1)(1+\ln M)\le 3s |M-u|.
```

Hence mean initial entropy is at least $`-3s\eta p_0`$. The expected final vector has mass $v$. Concavity and the uniform entropy bound give mean final entropy at most $`v\ln(t/v)`$. Combining gives $`v\ln(t/v)\ge (1-29\eta)sp_0/8`$. Now $`(1-29\eta)/(8(1+\eta))=33/344\gt1/11`$, proving (8). This uses no bound on the largest entry imposed from outside.

At a given price there is no search over groups in (8). If such a price with $`\gamma\ge m^{-\beta}`$ is available for each of the $p$ successive blocks, add just those new losses. For the degree test take $s$ rounded up to a multiple of four from $`11((A-2+\beta)\ln m+3\ln\ln m)`$ and choose $p$ as in (7). Then the total is $`\Omega(m^{A-1}\ln m)`$. For near cubic use $`11((1+\beta)\ln m+\ln\ln m)`$, obtaining $`\Omega(m^2/\ln m)`$. Whether enough rows can pass on a minimum pair remains open.

## Either a large loss or many distinct negative faces

Return to arbitrary $`s\ge1`$. Fix the join exposure and any order of the $p$ blocks. For block $j$ take the price space spanned by its separate readings $`r x_{j,0},r x_{j,i},z_i x_{j,h}`$ for singles and pairs, also including $`z_i x_{j,0},z_i x_{j,i}`$ and both orders of the distinct cross readings so that (3) is literally in the space. All are zero on every other target block and the base.

Form a finite tree. At each node for each test (3), including the empty label, perturb the price in this space so that

1. the entire current block loses strictly,
2. the projection of the current negative face onto the reading coordinates has a unique maximizing vertex,
3. the full negative preimage of that vertex lies in the original test's negative maximizing face.

Subtract a sufficiently small positive multiple of the block's constant reading and then perturb by a still smaller generic vector in the space. Finitely many projected vertices ensure the three requirements. Group tests by the selected projected vertex. Keep just one perturbation in each group to continue down the tree. Distinct children have disjoint negative faces, and descendants remain disjoint. Let $N$ be the number of leaves. In particular $N$ is at most the number of vertices of the original $Q$, by choosing a vertex in each nonempty terminal face. No lifted vertex is required.

Let $T$ be the maximum total number of **new positive** forced rows on one path, excluding the initial join exposure. Then

```math
 T\ \ge\ p(3/2)^s N^{-1/p}.                                      \qquad (10)
```

For proof, in a group all the tests have zero surviving contribution in (4), since the chosen negative face maximizes them all. If the actual child removes $t$ positive rows, their $t$ nonnegative products cover the disjoint pairs in that group by rectangles avoiding one hit. By [Kaibel and Weltge, proof of Theorem 1, pp. 3–4](https://arxiv.org/pdf/1307.3543v6#page=3), each rectangle contains at most $`2^s`$ disjoint pairs. This is external input [C1](../../../../../../LITERATURE.md#virtual-formulations). Give the tests probability $`2^{s-|A|}/3^s`$. A group then has probability at most $`t/(3/2)^s`$. Sample at successive nodes with these conditional probabilities. A leaf with losses $`t_1,\ldots,t_p`$ has probability at most

```math
 \frac{\prod_j t_j}{(3/2)^{sp}}\le
 \left(\frac{T}{p(3/2)^s}\right)^p
```

by the arithmetic-geometric mean inequality. Leaf probabilities sum to one, giving (10). The proof treats repeated rows on separate paths only as part of a probability upper bound. The single path achieving $T$ pays for the final child. Also, if $U$ bounds the total negative deletion count through the terminal face including the initial exposure, then

```math
 N\le\sum_{h=0}^{\min(a,U)}\binom ah.
```

Indeed a lifted terminal face is determined by the original inequalities tight throughout it. Choose a point strict on every remaining row as in the path argument. If a point satisfying the recorded equalities were feasible but suboptimal, moving the strict point slightly away from it would improve the exposing objective while remaining feasible. Distinct negative image faces therefore require distinct recorded sets.

As an example, suppose $`M\le m^b`$ for fixed $`b\ge2`$. If $`s=\lceil(b+1)\log_{3/2} m\rceil`$ and $p$ is as in (7), then $`N\ge(pm)^p=2^{\Omega(m)}`$ from $`T\le M`$. This necessity applies after any redesign satisfying that budget. But the segment addition in the path argument forces the **maximum** $`N=2^{sp}`$ for the prescribed join at cost only $`2ps`$ per term. The signs on the segments are strict for each current test, and all later segments stay tied. In that example (10) alone gives less than one per step while (5) holds with one group. It therefore matters whether an argument sees variation of the actual surviving slacks. A redesign can remove those specific segments. No bound on a minimizing pair follows from that example.

The proof of (10) uses the disjoint-pair weighting from the [earlier edge test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) at `4f624b09212a9096fa5e796b7b4e0aad9e159965`. There the entire positive width is charged in each projected test. The difference here is the consecutive charge of newly tight rows while the same full smaller problem remains. For (8) the earlier information estimate is at `4508d253cdbcad025c179c64da823afbc0fe6a4b`. Neither the entropy method nor the rectangle price is a priority claim. These two extensions of the test are hand proofs.
