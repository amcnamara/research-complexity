# A preselected sparse family of selector inequalities

**Refinement of [the nested test](nested.md)** at `50c16ad30218e840aa3b4c73d6766ccc5272db9e`. A quadratic number of extra linear conditions in a lift of the **incident gradient test** suffices to force rank $`\Omega(b^2/\log\log b)`$ on the original tied gates at counting cost. Slightly more, still $`o(b^2\log b)`$, forces rank $`(1-o(1))b^2`$. This prices the additional **checks on a gradient**. It does not give a comparably small support graph. These checks strengthen the individual pair implications.

## One list for every partial permutation

Use groups of at most $s$ selectors, taking $`a=\lceil b/s\rceil`$ groups. On **each** side, allocate $`\ell`$ disjoint prefix labels per group, meaning $`p=a\ell`$ prefix labels in total on that side. The other $q=b-p$ are targets. Require $`\ell\ge2`$, $`q\ge4`$. For a prefix label $k$ with assigned selector group $`I_k`$ and any same-side target $j$ require

```math
g_{kj}\ \le\ \sum_{i\notin I_k} g_{ik}+\sum_{i\in I_k}\min(g_{ik},g_{ij}).              \qquad (1)
```

The entire list is fixed **before** the primary matching and the graph. The stronger all-selector bound in [the nested test](nested.md#a-linear-strengthening-and-a-counterexample) implies (1). Each minimum can be replaced by an auxiliary variable bounded above by both entries when prescribing a linear lift of these checks. There are $`2pq`$ final inequalities and $`4bq\ell`$ upper bounds on the auxiliaries. Alternatively check a given gradient with $`2bq\ell`$ binary minima and affine operations. The outside sum can be shared for each $k$. Expanding the minima gives at most $`2pq\,2^s`$ inequalities in the raw coordinates. In all cases exactly the same additional restrictions on the gradients are imposed.

On any primary test face retain actual winning words as in the parent. Freeze every selector matched to a left prefix label, at most $p$ of them. Reserve three of the other selectors as dummies. For a frozen or dummy row put every target before every prefix on both sides. In all remaining rows use the following order on each side.

* The local $`\ell`$ prefix labels have a fixed order. A variable target follows any chosen number from one to $`\ell`$ of those labels and comes before all nonlocal prefix labels. A matched left target is fixed before all prefix labels.
* Sorting targets with the same length in any fixed order realizes these comparisons. The two families of choices are independent.

Thus for each pair $k,j$ only a subset of $`I_k`$ can put $k$ before $j$. Condition (1) makes each secondary price term nonpositive, exactly as required in [the construction](nested.md#second-prices-on-both-sides). An active left match is either absent or a target placed first. Its singleton therefore works while testing the right, and it has already been included when testing a variable left target. A dummy admits every subset of targets on the right while keeping its left match. To obtain a pure left pair column, choose a dummy matching neither label. At most two are excluded. Keep the whole right side and the required left match and vary the two bits. Frozen rows need no demanded columns.

The number of variable cells $N$ satisfies

```math
2(b-p-3)q-q\le N\le 2bq .
```

The fixed core of the proof is unchanged. There are $`h=2pq`$ prefix-to-target weights. At each cell the $`\ell`$ possible payload readings are distinct. The span of all primary differences still contains the embedding used in the [active span proof](nested.md#active-span). In particular a frozen selector need not give a secondary winner to justify that primary span. The count of arrays admitting correction rank at most $r$ on some patch with some compatible continuations is at most

```math
\ell^r\sum_{l=0}^{h+r}\binom{2|T|}{l}.                                      \qquad (2)
```

Here $T$ is the set of primary ties, and the rank uses the same fixed arbitrary section throughout the secondary tests. The total number of arrays is $`\ell^N`$.

## Two prices for the extra hypothesis

Use base-two logarithms in this section. Let $`L=\log_2 b`$ and $`s=\lceil\kappa L\rceil`$ for any fixed $`\kappa\gt0`$. The expanded raw lists are polynomial in $b$. In both cases below $`p=o(b)`$ and $`N=(2-o(1))b^2`$.

**Linear in the display dimension.** Take $`\ell=2`$. The checks cost $`O(b^2)`$ and $`h/N=(2/\kappa+o(1))/L`$. On a constant fraction of arrays the hypothesis $`r\le C N/L`$, with fixed $`C\ge0`$, forces

```math
|T|\ \ge\ b^{2+1/(2/\kappa+C)-o(1)} .                                   \qquad (3)
```

Indeed if $`|T|\le b^{2+\delta}`$, the sum in (2) has log at most $`((2/\kappa+C)\delta+o(1))N`$ by the binomial bound at $`h+\lfloor C N/L\rfloor`$. The remaining factor costs $`o(N)`$ bits. Compare with $N$ bits of choices. In particular $`\kappa=4`$ and $`C=1/2`$ give the cubic exponent conditionally.

If $`G=O(b^2 L)`$, put $`r=\lfloor c N/\log_2 L\rfloor`$ for fixed $`0\lt c\lt1`$. The sum has log at most $`(c+o(1))N`$ since $`h=o(N/\log_2 L)`$ and the log of the ratio of the list size to the allowed subset size is at most $`\log_2 L+O(\log_2\log_2 L)`$. The exceptional fraction is exponentially small in $N$. Thus typical arrays force rank at least $`(1-o(1))N/\log_2 L`$.

**Below counting cost.** Take $`\ell=\lfloor L/\log_2 L\rfloor`$. The checks now cost $`O(b^2 L/\log_2 L)`$, while $`h=o(N)`$ and $`\log_2\ell=(1-o(1))\log_2 L`$. If $`r\le\alpha N`$ on a constant fraction for fixed $`0\lt\alpha\lt1`$, then

```math
|T|\ \ge\ b^2 L^{(1-\alpha)/\alpha-o(1)} .                             \qquad (4)
```

For $`|T|\le b^2 L^\delta`$ the log of (2) is at most $`(\alpha+\alpha\delta+o(1))N\log_2 L`$. Compare with $`N\log_2\ell`$. In particular at $`G=O(b^2 L)`$ a rank below half of $N$ by any fixed fraction is exceptional with probability $`2^{-\Omega(N\log L)}`$. Both estimates allow arbitrary sharing, and neither bounds rank from above in the unrestricted model.

## Replay

[Sparse.lean](Sparse.lean) proves the implication for any subset of the assigned group and the existence of a dummy outside two forbidden choices. Both report `propext`, `Classical.choice` and `Quot.sound`. [sparse.py](sparse.py) checks two fixed groups on eight labels with two prefix labels per group. It checks all local active row types in 3,840 increments and all possible frozen sets and dummy matching types in 71,394 pair tests. The product of choices across distinct active rows follows from independence of the row orders. The span transfer and asymptotic comparisons are hand arguments.
