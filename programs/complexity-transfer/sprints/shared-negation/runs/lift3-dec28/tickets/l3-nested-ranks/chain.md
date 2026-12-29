# The probability of losing a center on an entire mask

**PRIOR · compare · candidate.** The [single-pair lemma](rank.md#statement) gives an upper bound. A lower bound on one selected pair for a specially chosen incoming sequence would leave open two possibilities. An ordinary incoming sequence might work much better. The many prefix tests might be essentially the same event. Here both issues can be resolved **uniformly** for a nested chain.

Let $`W_i`$ be the span of the enabled columns among the first $i$ positions of an $n$-column matrix. Put $`d=\dim W_n=\Theta(n)`$, and $`W_i\subseteq U_i`$ with $`\dim U_i-\dim W_i\le2`$. We use the [two stages](rank.md#statement) with incoming slack $S$ and target slack $s$. Assume

```math
      s\to\infty,\quad n2^{-s}=o(1),\quad s=o(S),\quad S=o(n),
      \qquad 4S\mid N,\quad N\ge d+S .
```

**All-prefix estimate.** For any fixed sequence satisfying $`G_S`$, after mixing, failure of $`G_s`$ with the smaller spaces alone, meaning $`U_i=W_i`$ in the test, has probability

```math
                     (1+o(1))d\,2^{-s}.                                  \qquad (6)
```

With the actual enlarged spaces the failure probability is between $`(1-o(1))d2^{-s}`$ and $`(5+o(1))(n+1)2^{-s}`$. This only asserts the leading constant in (6) for the smaller spaces. Even the lower estimate holds for arbitrary incoming sequences and conditional on any realization of the entire first stage.

On the [specified masks](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), $`n=2M`$, $`M-7g\le d\le M-1`$. Thus this is a two-sided estimate on the actual promise, including conditioning on any coarse sequence that passed. It concerns failure of a rank **certificate**. It need not mean any Boolean output is incorrect.

## Count each new failure once

Discard repeated smaller spaces. They form a complete chain $`V_0\subset\cdots\subset V_d`$ with $`\dim V_j=j`$. Use [the two counts and envelope](rank.md#first-midpoints-and-second-cuts) on each $`V_j`$ with $`\delta=0`$. Let $`H=(1+2^{-S})2^{-s}+2^{-S}`$.

Scan for the first onto failure as $j$ increases. At $`t=j-s\ge1`$ it needs a relation **using row** $t$. Otherwise the preceding rank also failed, since $`V_{j-1}\subseteq V_j`$. For the stage-two block $`(a,b]`$ containing $t$, let $`l=b-a`$. By differencing the exact block interpolation and then averaging over stage one, the expected number of such relations is bounded by

```math
 \begin{aligned}
 \mathbb E(D''_t-D''_{t-1})
   &=\frac{2^{t-1-a}}{2^l-1}\mathbb E(D'_b-D'_a)\\[0pt]
   &\le\frac{2^{t-1-b}}{1-2^{-l}}
             \left((1+2^{-S})2^{b-j}+2^{-S}\right)
    \le\frac{H}{2(1-2^{-2S})}.
 \end{aligned}
```

Both counts in the difference refer to $`V_j`$. For injectivity scan **downward** from $d$. At $d$ allow cost $H$. At a first failure with $`j\lt d`$ and $`t=j+s`$, the same space was injective through $`t+1`$ by inclusion in $`V_{j+1}`$. In the block with $`a\le t\lt b`$ the expected difference $`K''_t-K''_{t+1}`$ is $`2^{b-t-1}\mathbb E(K'_a-K'_b)/(2^l-1)`$. The reversed envelope gives the very same bound. The sum is at most $`H(1+d/(1-2^{-2S}))`$. For the enlarged spaces use (1) directly since they need not form a chain.

## Many different witnesses in the same block

Condition on every first-stage choice. Use all length $`l=4S`$ second-stage blocks $`(a,a+l]`$ with $`a+l\le d`$. They cover $`d-O(S)`$ ranks. In each consider $`2s\le k\le l-2s`$ and the space $`V_{a+k}`$. To pass, the rank must already be $a$ at the left endpoint and $`a+k`$ at the right. If any such requirement fails, the conditional failure probability is one. Otherwise the block values of vectors in $`V_{a+k}`$ killed through $a$ form a space $`B_k`$ of dimension $k$. These spaces are nested. Denote the fresh invertible block action by $Q$.

For each $`2s\le k\lt l-2s`$ use the following witnesses.

* Each $`w\in B_k^\perp\setminus B_{k+1}^\perp`$ with $`Q^{-\mathsf T}w`$ supported through $`k-s`$ forces an onto failure on $`V_{a+k}`$. Indeed those block coefficients annihilate the kernel of the earlier coordinates, so a linear combination of the earlier rows cancels them on the full space.
* Each $`v\in B_{k+1}\setminus B_k`$ with $`Qv`$ zero through $`k+1+s`$ forces an injection failure on $`V_{a+k+1}`$.

The disjoint layers in each direction prevent counting a single vector again and again. By transitivity the expected total for this $k$ is

```math
     \frac{2^{l-k-1}(2^{k-s}-1)+2^k(2^{l-k-1-s}-1)}{2^l-1}
                        =(1+o(1))\,2^{-s}
```

uniformly in this range. All blocks together give $`\mu=(1+o(1))d2^{-s}`$, since $`4s/l=o(1)`$ and the omitted end regions cost $`O(S)=o(d)`$ ranks.

Distinct witnesses in one direction have uniform ordered distinct nonzero images, as any two such binary vectors are independent. The two permitted support sets are nested. If their nonzero sizes are $`p\le q`$ and $`D=2^l-1`$, the joint probability $`p(q-1)/(D(D-1))`$ is at most $`pq/D^2`$. For opposite directions condition on the vector image. The transformed nonzero covector is uniform subject to its prescribed evaluation on this vector. To see transitivity, use the vector as the first member of a basis, and choose the other basis members in the covector kernel when the evaluation is one. For zero evaluation extend the vector to a kernel basis and append a vector of evaluation one. Hence there are at least $`2^{l-1}-1`$ possible covectors, losing a factor at most three against the marginal. Different blocks are independent.

Inclusion-exclusion through pairs gives probability at least $`\mu-3\mu^2/2`$ of a witness. Since $`\mu=o(1)`$ this proves (6) and the lower bound with enlargements. The proof is uniform even when the prefix spans were fixed after seeing the coarse sequence and before the fresh mixing. It does not permit selection after the second mixing.

## Independent finite control

[Witness.lean](Witness.lean) proves the union lower bound from the first and ordered-pair moment hypotheses for arbitrary finite probability weights. It does not formalize transitivity or the rank witnesses.

[flags.py](flags.py) tests the conditional calculation with a full flag in a single block of length $l$. Choose a basis adapted to the flag. Track the first unused pivot row of each successive column of a uniform invertible matrix, reducing modulo earlier columns. With $j$ unused rows, each nonzero quotient vector has the same multiplicity. Choosing unused position $i$ in increasing order has weight $`2^{j-i}`$ on $`1\le i\le j`$. Thus the pivot permutation has weight proportional to $`2^{-\mathrm{inv}}`$, the Mallows law with parameter $`1/2`$. This follows here by counting, without any estimates for permutations.

The rank of the first $t$ coordinates of the first $k$ columns equals the number of their distinct pivots through $t$. Consequently the two slack tests for every dimension are equivalent to every pivot being within $s$ of its column. Count these permutations with integer weights by the set of unused rows, deleting states that have missed a required row. Compare with the two bounds above using the exact endpoint counts. The check also counts all invertible binary matrices of orders one through four directly as a control on the weights. This is a separate enumeration from [the two-stage pair tests](profiles.py).
