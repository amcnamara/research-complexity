# A sharp witness cost on rows with polynomial joint width

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author adverse test.** Work on the [given centered addition and actual mixtures](radial.md#domain-and-premises). Use the [tilted family](../om-switch-outer/families.md) of SWITCH `0194cabe6` and a rescaled version. For large $r$ put $`t=\lfloor\alpha\sqrt r\rfloor`$ with $`1/20\le\alpha\le1`$, $`N=2r+t`$ and $`p=t/N`$. Choose any $r-t$ core labels $H'$ and number their $N$ outside labels arbitrarily. A mask contains the core and a $t$-set of outsiders, with weight proportional to the sum of the local indices on this $t$-set.

Keep **all actual pair arrays within maximum distance** $`p^2/100`$ of such an array, allowing arbitrary choices of core and numbering. Then

1. On the entire union there is one **polynomial** joint payment with all actual deficits on a common dilation of $L$. The same holds for the normalized columns and on all segments from uniform.
2. At zero shift even the normalized table costs $`\exp(\Omega(\sqrt r))`$.
3. The **interval and explicit weight charge** used in [the capped trace proof](cap.md) can already reach $`\exp(\Omega(\sqrt r\log r))`$ here. This matches the exponent of [the shorter upper bound](chain.md) under this charge. It cannot supply a lower bound of this order on optimized width on these rows. At $`\alpha=1/20`$ the charge remains this large even allowing arbitrary separate lifts of the trace projections as specified below.

Claims 1 and 3 use only the supplied V4 comparison premise. Claim 2 for the normalized table uses occurrence of all extreme profiles as in [the zero-shift proof](radial.md#zero-and-bounded-shifts). The unshifted direct loss lower bound itself needs no such premise.

## Uniform quantitative bounds

On the whole neighborhood we have, for distinct outsiders $i,j$ and core labels $a$,

```math
  0.9p\le p_i\le1.1p,\qquad
  0.9p^2\le w_{ij}\le2p^2,\qquad p_a\ge1-p^2/25 .                    \qquad (59)
```

Indeed the tilt scales the uniform probability of containing $l$ prescribed outside labels for $l=1,2$ by the ratio of conditional to unconditional mean index sum. If $b$ is the sum of the $l$ prescribed indices and $`\bar i=(N+1)/2`$, this ratio is

```math
            1+\frac{N-t}{t(N-l)}\left(\frac b{\bar i}-l\right),
```

within $`l/t`$ of one. The uniform pair probability divided by $`p^2`$ is $`(1-1/t)N/(N-1)`$. An entry perturbation changes a marginal by at most four times its magnitude. These give (59). The least pair value $v$ is at most $`2p^2`$ and the largest is at least $`1-p^2/100`$.

## Distributing a fixed-size word over its selected pairs

Fix a selected core portion $U$ of size at most two. For a selected outside portion $W$ of size $`m\ge2`$ let $`F_U=\mathbb E g(|A\cap U|)`$, $`d_i=p_i-\sum_{a\in U}w_{ia}`$. We have

```math
 \begin{aligned}
  G_{U\cup W}&=\sum_{\{i,j\}\subseteq W}K_{ij},\\[0pt]
        K_{ij}&=w_{ij}-\frac{d_i+d_j}{m-1}+\frac{2F_U}{m(m-1)} .
 \end{aligned}                                                       \qquad (60)
```

Each singleton appears $m-1$ times in the sum. For $`U\ne\varnothing`$ we have $`d_i\le p_i-w_{ia}\le 1-p_a\le p^2/25`$ for any $`a\in U`$, so the terms are nonnegative. For $`U=\varnothing`$ and $`p\le1/16`$ they satisfy, with $`z=mp`$,

```math
       m(m-1)K_{ij}\ge0.9z^2-(2.2+0.9p)z+2
                            \ge0.9z^2-2.3z+2\gt0 .
```

The last quadratic has negative discriminant. This is a simultaneous calculation for all $m$, including the range of small average hit counts.

For the shifted assertion work on the finite vertices of the neighborhoods intersected with the actual price polytope and closed winning cells. At a column $l$ use the top $r-t$ marginals in its fixed single-frequency order as the predicted core. On the row the actual separation in (59) is strict. Thus [cutoff disagreement and subtraction](incidence.md#the-cost-of-changing-label-representatives) cost polynomial width. For each mode $01$ payload let $U,W$ now be its predicted parts. At $`|U|\le2`$, $`|W|\le1`$ the entire word has size at most three and can be paid directly. Otherwise for $`|U|\le2`$ use (60) with the predicted parts. Pay the positive part by one factor per $`U,m,i,j`$. Split the negative part according to the first incorrectly classified label in $`U\cup\{i,j\}`$. By (59)–(60) there must be such a label, so its signed product is paid after adding a multiple of $T$.

With at least three predicted core selections, take any three of them as $B$. The excess $`\sum_{i\in V}p_i-2`$ on the whole payload $V$ is the sum of $`p_i-2/3`$ on $B$ and the remaining marginals. Only a misclassified label can have a negative contribution on $B$. Thus [the deletion identity (36)](thresholds.md#one-dictionary-and-one-scale) pays all these words from smaller ones at the same vertex plus the shared factors for excesses. The three other modes are immediate. Equalize all multiples of $T$, interpolate on the cells and then use [equations (2)–(3)](radial.md#equality-of-orders). This proves claim 1.

## The cost without the shift

Put $`b=\lfloor 1/(10p)\rfloor`$. On $4b-1$ variable labels take every $b$-set as the core's variable part, padding the rest of the core elsewhere. Take mode $01$ words on variable $b$-sets. On disjoint pairs all their labels are outside, giving loss between $`1-1.1bp\ge0.89`$ and $`1+b^2p^2\le1.01`$. On one-hit pairs there is a single selected core label. Its absence costs at most $`p^2/25`$ in probability. The remaining term is at most the expected number of selected outside pairs, since $`g(x+j)\le 1-x+\binom j2`$ at $`x\in\{0,1\}`$. Thus one-hit losses are at most $0.02$.

The [uniform layer estimate of Braun et al., Lemma 4 (5)](https://arxiv.org/pdf/1204.0957v3#page=10) at parameter $`1/2`$ now gives $`\exp(\Omega(b))`$ terms as in [the small-shift proof](radial.md#zero-and-bounded-shifts). The difference between half the disjoint average and the one-hit average exceeds $0.4$ while each summand has magnitude below two on these layers. Here $`b=\Theta(\sqrt r)`$. The column identities giving (4) still hold after restricting rows. This proves claim 2.

## What the cap method pays on the same rows

As in [the SWITCH obstruction](../om-switch-outer/families.md), count any family of accepting leaf intervals, charging at least one per different interval and charging the full list of allowed trace coordinates in each. Reuse of duplicate intervals is free. Allow a different trace size cap and different array on each leaf. It suffices that the intervals cover the outside words of size $`m=\lfloor t\log r\rfloor`$ and satisfy the first-prefix constraints used below. This is the cost convention of the displayed lift. No assertion is made about all lifts of an equivalent projected cone.

On a true exposure, take the successful first step of [equation (50)](cap.md#1-the-contact-test-and-the-digits), and the system for cardinality $m$. Its $`B=b_x^\top e`$ is $`\Theta(r^2m^2)`$ by evaluation at the uniform row. Here $`a_1=\max w-v\ge1/2`$. The low extreme is excluded by (52) and the high extreme is unnecessary. Indeed the lower inequality in (56) gives

```math
            a_1\sigma_1\le q_1 Bv+H a_2 .
```

Take $Q$ as in the cap proof, for example with $`Q-1\gt 4H q_{\max}`$, so $`\sigma_1\lt Q-1`$. There is an accepting bit at $`\sigma_1`$. In the digit equations this bit occurs at the least significant zero. Its intervals cover all required words by the first-removal argument. For any leaf of this bit rescale (51) by $`a_1/q_1`$, writing $Y'$ for the resulting array. Since $E$ inserts a zero at a least pair position and $`Y'\ge0`$, we have

```math
 \begin{aligned}
   Y'&=w-ve+\beta e+\delta,\qquad \|\delta\|_\infty\le2/C,\\[0pt]
   0\le\beta&=\frac{a_1\theta}{q_1B}\le v+2/B .
 \end{aligned}                                                       \qquad (61)
```

Indeed $`\theta\le\sigma_1+1`$, $`a_1\le1`$ and $`H a_2\le a_1`$. Thus the possible **downward** error is $`O(p^2)`$ per entry, while the upward error is only $`O(1/B+1/C)=o(p^2)`$. The smaller bound in the upward direction is convenient for the pair costs.

Let $U$ be the mandatory labels and $D'$ the optional outside labels of a leaf meeting this layer. Suppose $`|U|\lt t/16`$ and $`|D'|\ge7N/8`$. On $Y'$ the sum of the incident frequencies on $D'$ is at least $`3t/4`$ for large $r$, by (59)–(61) since $`Np^2=O(1)`$. The cost of cross pairs to $U$ is at most

```math
              (2+o(1))p^2 N t/16\le t/8 .
```

Also $`F_U(Y')\le9/8`$. Its total-mass term is at most $`1+o(1)`$, its subtracted singleton terms are nonnegative and its internal pairs contribute at most $`(2+o(1))p^2(t/16)^2/2`$. Summing the singleton demands of the trace certificate therefore forces a cap $s$ with

```math
                     3t/4-t/8\le sF_U(Y')\le9s/8,
                       \qquad s\gt t/2 .
```

This charges at least $`\binom{|D'|}{\lfloor t/2\rfloor}=\exp(\Omega(t\log r))`$ listed traces. Otherwise, just as in [the interval count](../om-switch-outer/families.md#three-possible-prices), an interval with at least $`t/16`$ mandatory labels covers fraction at most $`(m/N)^{t/16}`$ of the layer. With fewer and $`|D'|\lt7N/8`$, it covers fraction at most $`(15/16)^m`$. Both are $`\exp(-\Omega(t\log r))`$, proving claim 3 by summing fractions. This explains why the explicit cap charge can be large on an entire neighborhood admitting the simple polynomial payment (60).

## Replacing the list by a separate lift

For $`\alpha=1/20`$ we can also adapt the [separate-polyhedron argument](../om-switch-outer/leaves.md) at `56f4c7f20`. Keep its three hypotheses. On a leaf with optional set $D$ allow any polyhedron in pair space validating the words on its interval. Require it to contain the pair arrays of all laws on at most two masks with $`T\le sG`$ in [the third-hit test](../om-switch-outer/charges.md#extra-mass-pays-for-splitting-an-intersection). At the successful rescaled array $Y'$ require the summed demand bound

```math
          \sum_{i\in E}\left(p_i(Y')-\sum_{a\in U}Y'_{ia}\right)
                       \le sF_U(Y')\qquad (E\subseteq D).
```

The ordinary short trace projection **before** imposing the cap and comparison equations satisfies these requirements by the same block splitting and summation. The separate lift need not use its variables or any chosen representation of that projection.

Use the interval count above. Unless it already gives the claimed cost, we have an interval with small $U$, large $D'$ and $`s\gt t/2`$. Let $`b=k-|U|-|D|`$. At the true row each core label has demand at least $`1-p^2/25-|U|\cdot1.1p`$. By (61) its demand at $Y'$ changes by at most $`(4+|U|)3p^2=o(1)`$, since $`\|Y'-w\|_\infty\le3p^2`$ for large $r$. Thus each contributes at least $`3/4`$. There are at most $2s$ core labels in $D$ by the summed bound and $`F_U(Y')\le9/8`$. Hence

```math
                 r-b\le t+2s\le4s .
```

When $`|U|\le2`$ we need $`r-b\le s`$. This is where controlling the downward error in (61) matters. Write $`p_l^*=\Pr(|A\cap U|=l)`$ at the **actual** law. Then $`F_U(w)=p_0^*\ge15/16`$, $`p_2^*\le2p^2`$. On $D$ the total demand is at least $`(r-b)p_0^*-(r-2)p_2^*`$, since a miss leaves at least $r-b$ selections in $D$, a single hit contributes zero, and a double hit subtracts at most $r-2$. From (61) the change on the left of the summed bound is at most $`18kp^2`$, and that in $`s F_U`$ is at most $`(12+8+1)3kp^2`$ for $`s\le k`$, using the mass, singleton and pair coefficient norms. Therefore

```math
           (r-b-s)p_0^*\le (r-2)p_2^*+81kp^2
                        \le245rp^2\le245/1600\lt p_0^* .
```

This proves the required integer inequality. A smaller fixed multiple of $`\sqrt r`$ suffices for the whole argument while keeping the exponent unchanged.

Now take $r$ test labels inside $D'$. The [two-mask inclusion](../om-switch-outer/leaves.md#one-polyhedron-has-a-large-slack-table) applies verbatim. For clarity, take $`a=\lfloor t/4\rfloor`$ and on those labels prescribe any $a$-set. A mask missing $U$ realizes it with $`m'=\max(a,r-b)`$ hits in $D$ by padding first outside the interval. If $`m'\le s`$ use this mask alone. Otherwise $`|U|\ge3`$, and give a second mask with three hits in $U$ and none on the test labels weight $`4/5`$. There is enough padding since $`2r-|U|\ge r-a`$ and $`2r-|U|\ge r-3`$. This law meets $`T\le sG`$ by $`m'\le4s`$. The choice of one or two masks is common to every row.

All subsets of the test labels adjoined to $U$ now give a table equal to one at disjointness and at most $`4/5`$ on one hit. [Sinha, equation (1.1) and Theorem 1.3](https://arxiv.org/pdf/1711.10145#page=4) gives nonnegative rank $`\exp(\Omega(a\log(r/a)))`$ since the gap is constant and $`r/a`$ tends to infinity. A lift of the leaf polyhedron pays this table by its slacks plus a constant by Farkas' lemma. Hence the larger of the number of different intervals and the largest separate lift cost must be $`\exp(\Omega(\sqrt r\log r))`$. The two-mask tests are internal to the separate projection claim. They add no external price and need not belong to the tilted neighborhood. The lower bound permits arbitrary real lifts of these projections with free equations and unbounded fibers. It does not require a joint lift to contain such projections.

[Tilt.lean](Tilt.lean) checks both signs in (60), the upper offset in (61), the scalar trace debit and the integer threshold for the two-mask argument on Lean 4.19.0 at trust zero with warnings as errors. Its five reports use only `propext`, `Classical.choice` and `Quot.sound`. The geometric comparison, transfer, moment estimates and asymptotic counts are by hand. The [trace arithmetic](../om-switch-outer/families.md#checks) has separate scope. Independent review and priority remain open.
