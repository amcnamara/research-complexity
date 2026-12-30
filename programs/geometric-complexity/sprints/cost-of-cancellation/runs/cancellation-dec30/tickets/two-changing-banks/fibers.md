# Exact counts with one bank free

**TENSOR · signed · product weight comparison.** The [walk bound](cells.md) grants arbitrary additive processing on **both** banks. Here one bank still has that privilege. The maximum cell size is exactly the same as when even a constant costs a direction. This yields a sharper entropy threshold in the direct comparison of gradients.

## Three costs, one extremal count

Write $`a,c`$ for the flattened banks of bit lengths $`r,s`$. For any nonempty set $`\mathcal S`$ of pairs consider the table $`T(a,c)=ac^\top`$, a vectorization and rearrangement of [the required matrix](crossed.md). Use any of these costs.

1. Dimension of the linear span of the table entries, treating each matrix as a vector.
2. Affine dimension of that set of matrices.
3. Minimum linear span dimension after subtracting **any** function of the left bank alone, or the analogous cost for the right bank alone.

For integer $`0\le h\le rs`$, the maximum cardinality among sets of cost at most $h$ for **each** of those conventions is

```math
 L_{r,s}(h)= 2^s+\max_{s\ge k_1\ge\cdots\ge k_r\ge0,\ \sum_i k_i\le h}
                              \sum_{i=1}^r 2^{i-1+k_i},                    \qquad (28)
```

where the $`k_i`$ are integers. When $`r\le s`$,

```math
     L_{r,s}(h)\ \le\ 2^r+(2^s-1)2^{h/s},                                  \qquad (29)
```

with equality whenever $s$ divides $h$. Both conclusions are for real spans of actual binary data.

### Upper bound

Grant any left-only subtraction. Its minimum cost is the dimension of the span of all $`a(c-c')^\top`$ within a single left fiber, taken together over all fibers. Every such difference survives, and one can subtract one reference per fiber. For a left word $a$ with nonempty fiber let its weight be the affine dimension of its right words. A fiber of weight $w$ contains at most $`2^w`$ words, by projecting onto a set of independent coordinates.

Greedily take nonzero left words independent of those already chosen, in decreasing order of weight. Write $`k_i`$ for the successive weights and pad by zeros to length $r$. The difference spaces for these left words form a direct sum by independence on the left, so $`\sum_i k_i\le h`$. Group every nonzero left word present by the first time it enters the chosen span. Its weight is at most the corresponding $`k_i`$. The cumulative number entering by step $i$ is at most $`2^i-1`$, by coordinate projection again. Thus if $`n_i`$ is the number entering at that step,

```math
         \sum_i n_i 2^{k_i}\le\sum_i 2^{i-1}2^{k_i}.
```

Indeed the right side saturates each prefix capacity and the multipliers are nonincreasing. The zero word contributes at most $`2^s`$. This proves the upper bound in (28), including for the two other, stronger costs.

### Attainment and symmetry

For a chosen partition allow the first $`k_i`$ right coordinates in left row $i$. Keep every pair of words whose product of supports uses only these allowed entries. If the last nonzero position of $a$ is $i$, there are exactly $`2^{k_i}`$ choices of $c$. The zero left word admits every right word. Every matrix is supported on the allowed entries, and zero and all allowed units occur. In particular the linear span has dimension $`\sum_i k_i`$. All the units are also within-fiber differences on **either** side. Transposing the allowed diagram gives the same count with the roles exchanged. Thus $`L_{r,s}(h)=L_{s,r}(h)`$ and the right-only claim follows.

### The continuous envelope

Relax to real $`k_i`$. A maximum occurs at an extreme point by convexity and has total $h$ by monotonicity. Besides an initial block of entries equal to $s$ and trailing zeros, there can be at most one constant block of strictly intermediate values. Two such blocks of different values would permit a small perturbation in either direction preserving the sum. Let there be $u$ initial entries equal to $s$ and $v$ further entries equal to $x$. For no middle block take $`v=x=0`$. Then $`h=us+vx`$, and the objective including the initial $`2^s`$ in (28) equals

```math
             2^r+2^u\big((2^s-1)+(2^v-1)(2^x-1)\big).
```

For $`v,x\le s`$ one has $`(2^v-1)(2^x-1)\le(2^s-1)(2^{vx/s}-1)`$. For positive $x$ use the increasing ratio $`(2^z-1)/(2^{zx/s}-1)`$ at $`z=v,s`$. Its logarithmic derivative has the required sign since $`t/(1-\exp(-t))`$ increases for positive $t$. The zero cases are immediate. This gives (29), with equality for whole rows.

## Use on the same graph

At $`r\le s`$ set $`b=r+s-\log_2|\mathcal S|`$. By (29), if $`b\le s-1`$ then $`h\ge s(r-b-1)`$, since the $`2^r`$ term absorbs at most half of the set. In a partition by any joint record of entropy $H$ bits, the average cost is at least $`s(r-H-1)_+`$, using also nonnegativity. This price holds even if **which** single bank is free changes per cell.

Apply this to either pairing at a reference within the cell in [equation (4)](crossed.md). Drop labels with constant ternary signs there. Charge each remaining physical maximum the span dimension of its whole summand after subtracting any function of the designated free bank. The sum is at least this cell's one-bank cost by linearity, hence satisfies the stated expectation bound. The terms need not be computed by any fixed map of the free bank. Per-label subtractions can differ but must use the same free side in that cell. There is no elimination of the other raw columns under this convention. If both sides get free subtractions use [the walk test](cells.md) instead.

## Comparison

For the linear convention, deleting positions outside a dimension-$h$ span is the support problem for a subcode of codimension $h$ in the evaluation code of all bilinear forms on this grid. More precisely a span of dimension $h$ has annihilator of dimension $`rs-h`$, and its common zeros on the grid are the retained positions. The component evaluation codes admit nested optimal zero sets by coordinate projection and subcubes. This is the product weight setting of [Wei and Yang](https://doi.org/10.1109/18.259662), [Schaathun](https://doi.org/10.1109/18.887876) and [Schaathun and Willems](https://doi.org/10.1016/S0166-218X%2802%2900449-3). We treat the partition count as classical in form. The proof here covers real coefficients, affine fibers and arbitrary subtraction on one side directly. The two-sided test has a different quotient. Priority for the stated extensions is open.
