# Even the choice of an optimal cover cannot bound the number of exceptions

Here is an unbounded-weight version of [the tiny-weight test](examples.md#why-tiny-weights-need-a-different-argument). Every optimum has the same rectangles, up to merging repeated copies. One permitted question can be undecided in an actual large record and use all of $`(t+1)^{t-1}`$ distinct rectangles of weight $`t^{1-t}`$ each. Their sum stays below three. This example can coexist with the quadratic report lower bound.

## Every optimum

Take $`t\ge2`$, $`n=t+1`$ and $`X=[n]^t`$. A question $`(j,v)`$ asks under incidence $`x_j\ne v`$. There are $`n^t t(n-1)`$ pairs. In a nonempty complete rectangle let $`s_j`$ be the size of the projection of its supplier side on coordinate $j$. Its area is at most

```math
\left(\prod_j s_j\right)\sum_j(n-s_j)
\le \bar s^{\,t} t(n-\bar s),
\qquad \bar s=t^{-1}\sum_j s_j.
```

The last expression has its unique maximum at $`\bar s=nt/(t+1)=t`$, by differentiation. Equality throughout requires all $`s_j=t`$, the full product of the projections, and every possible question on the other side. Thus the largest rectangles are precisely

```math
R_a=\{x:x_j\ne a_j\text{ for all }j\}\times\{(j,a_j):j\in[t]\},
\qquad a\in[n]^t.
```

Their area is $`t^{t+1}`$. Giving each weight $`t^{1-t}`$ covers each pair to exactly one, since $`t^{t-1}`$ choices of $a$ are possible there. Summing all pair constraints shows optimality with

```math
w=n^t t^{1-t}=t(1+1/t)^t.
```

In any optimum every positive rectangle has maximum area and every pair has coverage exactly one. Otherwise the sum of all covered amounts would exceed total weight times maximum area or fail to cover all the pairs.

To check uniqueness, fix $`(j,v)`$. Write $`g(a_{-j})`$ for the combined weight on $`R_a`$ with $`a_j=v`$, allowing zero. Then for every choice of the other supplier symbols,

```math
\sum_{a_{-j}:\ a_i\ne x_i\ (i\ne j)}g(a_{-j})=1.
```

On functions of one symbol the operation $`f\mapsto(\sum_{a\ne x} f(a))_x`$ is injective. In its kernel every value equals the sum of all values, hence all are equal and zero since $`n\gt1`$. Applying this operation in each coordinate in turn remains injective. Thus the displayed equations have the unique solution $`g\equiv t^{1-t}`$. Each question therefore sees $`n^{t-1}`$ distinct positive left sides, of combined weight $`(1+1/t)^{t-1}\lt\mathrm e`$. The integer count is at least $`\log_2(n^t)`$ by distinct supplier incidence rows, so its ratio to $w$ is unbounded.

## An actual record with a balanced vote

Take the full supplier set. In each coordinate independently give symbol one probability one half and split the rest equally. If a set of questions asks for two different exclusions in one coordinate, no supplier misses all of them. Otherwise a set of $h$ distinct questions is missed with probability at most $`2^{-h}`$, and its union of index sets weighs at most $`\mathrm e h`$. This proves [admissibility](proof.md#1-live-weight) at every price at most $`1/\mathrm e`$. Thus the full set qualifies as a global record in the construction for all sufficiently large $t$.

At one observer value permit only $`(1,1)`$, set $`\beta(x,y)=[x_1=1]`$ and use the identity predicate on the two labels. The required bit is zero. Both labels are retained and the witnessed label set has mass exactly one half. Every allowed approximation of this mass in the vote proof is below the decision threshold, and the opposite frequency is also below that threshold. Thus this question requires repair under the stated vote rule. Listing one field per active rectangle before any compression would be unbounded even at fixed $b$. The actual answer to this test alone is constant.

## One incidence with both phenomena

Take the disjoint union of this product with $`t=d`$ and the [hard and control comparison](examples.md#two-outputs-on-exactly-the-same-domain) with **one** table row, $`n_{\rm table}=2^{8d}`$ and $`b=24d`$. Tag the alphabets by component, require the same component in both promises and use the corresponding rules within each component. The reader sees the tag in its question. Fractional weights add, because any nonempty rectangle must stay within one component. Every optimum restricts to an optimum in each component.

The total weight is at most $`(4+\mathrm e)d\lt7d`$. Thus even at the new first budget the largest first class restricted to the table component has more than $`2^d\gt d`$ possible symbols. Its report still needs $`8d(d+1)`$ bits. Sending that many bits suffices there and covers the constant product test with the same fields. The control report still costs exactly $b$. The product component's weight exceeds $`p/64`$ and its distribution is admissible, so it can be selected as the first global record. This tests the count failure and the true report cost within the same problem. It does not charge the hard lower bound to the small weights.

[The finite replay](forced.py) checks the area maximizers, the exact pair weights, the first record and the distinct masks on small products.
