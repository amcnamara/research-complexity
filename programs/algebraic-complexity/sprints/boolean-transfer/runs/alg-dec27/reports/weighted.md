# Keeping the shift through a bank of binary affine forms

**Supervisor calculation · shift · candidate.** For a nonconstant predicate on $`N\ge1`$ bits, first compute $`m\ge1`$ arbitrary binary affine bits. On these bits use a DAG of $G$ real affine threshold gates with maximum arity $`M\ge1`$ and depth $d$. Allow reuse at both stages. For ordinary Hamming distance on all accepting rows and rejecting columns, with $J$ the all-ones matrix, I obtain

```math
\mathrm{rank}_+(H_N-\epsilon J) \le O((N+m)\log(2m))+4(m+G), \qquad 0\lt\epsilon\le [M(M+1)!]^{-d}. \qquad (1)
```

The shift interval from the [threshold review](https://github.com/amcnamara/research-complexity/blob/a7d5ede1bc4903c2f753c98421448b65fd7a08c1/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-eight/review.md) survives the entire affine bank. Applying an unweighted comparison directly to the final accepting-by-rejecting product can divide its shift by $m$. Instead keep the individual input charges before adding the reserves in that proof. In particular a threshold of parities with coefficients $`a_j`$ on the parity **bits** and gap $`\delta`$ between the two score classes on all input patterns allows every shift through $`\delta/\sum_j|a_j|`$. This removes the digit product from the sufficient price in the [earlier sign comparison](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/comparison.md). No optimality assertion is needed.

## Weighted affine comparison

For bit $b$ let $`d_b`$ denote its disagreement on an ordered pair. For $m$ affine bits $`b_i`$ and real weights $`\alpha_i\ge0`$ of sum at most one, on **all pairs** the width of

```math
H_N-\sum_i\alpha_i d_{b_i}
```

is $`O((N+m)\log(2m))`$. The constant is independent of the weights. One bit of mass one depending on a changed coordinate precludes increasing the common multiplier above one.

Here is the extension of [SHIFT's endpoint proof](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md). Drop offsets and add one zero mask for any missing probability. Scale all masses by $m$. Split a positive mass $a$ into $`\lceil a\rceil`$ equal copies. The resulting weights $`\beta_i\in(0,1]`$ sum to $m$ and there are at most $`2m`$ copies, since rounding up at most $`m+1`$ positive numbers adds strictly less than $`m+1`$. Each copy keeps its original mask. We retain real weights throughout.

Let $c$ be the parity of columns whose total incident weight exceeds $`m/2`$. Flip these columns in every mask, including the dummy, to get new parities $`p_i`$. Each column now has incident weight at most $`m/2`$. Write $`D=\sum_i\beta_i d_{p_i}`$. The desired matrix scaled by $m$ is

```math
(1-d_c)(m H_N-D)+d_c\big(m(H_N-d_c)+D\big).
```

Each branch indicator uses two products. The second branch uses a prefix XOR and weighted oriented disagreements, costing $`O(N+m)`$ before masking. For the first branch partition the inputs into blocks of at most $m$ bits and compute the light comparison on each block. The sum subtracts a disagreement per block for each mask. Add the weighted slacks for merging these parities to restore the single subtraction. Each binary merge costs four terms since its slack is twice the product of the two child disagreements. The total additional width is at most $`8m(\lceil N/m\rceil-1)`$.

For a block of $`n\le m`$ bits, write $P$ for its binary mask array and $B$ for the diagonal matrix of copy weights. Take $`t=1024`$ independent signings $`S_h`$ of its nonzero entries and put $`G_0=t^{-1}\sum_h S_h^\top B S_h`$. For each real unit vector $v$, a signed row multiplied by $`\sqrt{\beta_i}`$ has dot product $`Z_i`$ with variance

```math
u_i=\beta_i\sum_j P_{ij}v_j^2\le1,\qquad \sum_i u_i\le m/2.
```

These are precisely the two estimates needed in the endpoint proof. To spell out the uniformity, $`\mathbb E\exp(sZ_i)\le\exp(s^2u_i/2)`$ by independence and the hyperbolic cosine bound. Integrate at $`s=\sqrt{2\lambda}`$ times an independent standard Gaussian. The resulting bound on $`\mathbb E\exp(\lambda Z_i^2)`$ is $`(1-2\lambda u_i)^{-1/2}`$ for $`0\lt\lambda\lt1/2`$. Convexity in $`u_i`$ of the logarithm gives the product bound $`(1-2\lambda)^{-tm/4}`$ over the independent rows and copies. At $`\lambda=1/10`$ the probability of $`v^\top G_0v\ge5m/8`$ is at most $`\exp(-tm/256)`$. A maximal $`1/16`$-separated sphere net has at most $`33^n`$ points, so some signing works on it. The norm of the stacked weighted matrix divided by $`\sqrt t`$ is at most $`\sqrt{5m/8}/(1-1/16)`$ by nearest-point approximation. Thus $`G_0\preceq (3m/4)I`$.

The remaining steps of SHIFT's proof apply with the same rounding. For clarity take $`C^\top C=(7m/8)I-G_0`$ with $C$ square and round $`QC`$ entrywise to $U$ for $`Q=32m`$. The residual $`M_0=mI-G_0-U^\top U/Q^2`$ differs entrywise from $`(m/8)I`$ by at most $`\sqrt{mn}/Q+n/(4Q^2)\lt1/8`$ by the column norm bound $`\sqrt m`$ and error $`\sqrt n/(2Q)`$. As $`n\le m`$, its diagonal covers the absolute row sums off the diagonal. The endpoint margin identity costs at most $`4n`$ products for the residual quadratic form in the difference of the two words. For each signed mask add the squared score difference minus its parity disagreement with multiplier $`\beta_i/t`$. Add the squared differences of the integer rows of $U$ with multiplier $`1/Q^2`$. This gives exactly $`mH_n`$ minus the weighted block disagreements. All scores are integral with polynomial range in $m$, so the endpoint folds cost $`O(\log(2m))`$ per row. This proves the bound after summing the blocks and rescaling. Arbitrary real weights can enter factors. No rational precision guarantee is claimed here.

## Charging a shared threshold circuit

For nonexistent wires put the weight equal to zero. Use signed scores with margin at least $`1/2`$ at every gate. This follows by centering and dividing by the gap. Alternatively use the integer realization in the threshold review, with total absolute incoming weight bounded by $`U_*=M(M+1)!`$ per gate. For output $o$ set

```math
q_i=\epsilon[i=o]+\sum_{j\ {\rm gate}} |w_{ji}|q_j
```

in reverse order, where $`w_{ji}`$ is the weight on node $i$ entering gate $j$. The sum of the primary charges is at most $`\epsilon U_*^d`$ by propagating one unit of output mass down at most $d$ levels. Equivalently multiply each equation by $`U_*^{\ell_i}`$ at longest-path level $`\ell_i`$ and cancel the gate terms. For any supplied normalized scores, it suffices that the actual sum is at most one. This gives the one-threshold gap statement.

Write $`\sigma_i=2z_i-1`$ for a trace bit $`z_i`$ and $`S_i`$ for a gate score. At each node use the nonnegative single-trace price

```math
p_i=\sum_{j\ {\rm gate}}\frac{q_j}{2}(|w_{ji}|-w_{ji}\sigma_i\sigma_j) +\begin{cases} q_i(\sigma_i S_i-1/2)&i\text{ a gate},\\[0pt] 0&i\text{ a primary}. \end{cases}
```

On multiplying $`p_i(x)+p_i(y)`$ by $`d_{z_i}`$, the wire cross terms cancel the mixed differences from the gate scores after summing over nodes. This is the [review identity](https://github.com/amcnamara/research-complexity/blob/a7d5ede1bc4903c2f753c98421448b65fd7a08c1/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-eight/review.md#factoring-directly-at-the-requested-shift) with the primary reserves omitted. It gives

```math
\sum_i d_{z_i}(p_i(x)+p_i(y)) =\sum_{i\ {\rm primary}}q_i d_{b_i}-\epsilon d_{z_o}.
```

Each node costs at most four products by orienting the disagreement. Pull back to the actual affine bits, add the weighted comparison with $`\alpha_i=q_i`$ on primaries, and restrict to opposite answers. The output disagreement is then one, proving (1). The hand proof charges the number of products alone.

**Checks and limits.** [Exact controls](weighted.py) cover 16,384 mask, mass and difference choices including a completely missing mass and a highly concentrated one. A three-gate example with a skip connection gives total unit charge 178. All 256 ordered pairs pass the weighted cancellation, including 96 opposite pairs. Run `python3 -B weighted.py` here. The finite tests do not certify the probabilistic signing proof. The weighted extension and its composition lie outside both existing review assignments. The implication gives an upper bound on the rank obstruction, leaving lower bounds for explicit predicates and priority open.
