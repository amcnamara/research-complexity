# A sharp test where every optimum uses many small weights

The following example puts small weights directly in the questions used for the lower bound. It also tests the improvement over [a restriction on how many bits may depend on the first message](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/limits.md).

## Incidence

Take $`t\ge1`$ and even $`h,n\ge4`$. A supplier has $t$ pairs $`(i_u,s_u)\in[h]\times[n]`$. A question $`(u,i,v)`$ is incident when $`i_u=i`$ and $`s_u\ne v`$. An observer has a row and an arbitrary binary table $`V\in\{0,1\}^h`$. The observer promise just matches the two rows. Return $`V_i`$, or in the control return $`V_1`$. The two separate optima are zero and one. Indeed, on the hard task send $`V_{i_u}`$ on the second cut, and on the control send $`V_1`$. Both outputs take both values at a fixed question.

Write $`c=4(1-1/n)`$. The fractional weight is exactly

```math
w=cth .
```

Within each row and index use all balanced cuts $B$ on $`[n]`$. Take suppliers with that index and symbol in $B$, and questions there with $`v\notin B`$. Weight each by $`1/\binom{n-2}{n/2-1}`$. Every incidence has coverage one. This uses the [balanced cut calculation](https://github.com/amcnamara/research-complexity/blob/115caae95dbd48b5d676391df0170df2cd2e6ace/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weighted-votes/examples.md#why-tiny-weights-need-a-different-argument).

For the converse normalize area by the total supplier count. A nonempty rectangle touching $r$ rows of questions can use only one index in each of them. Let $`d_j`$ be the fraction of the $n$ symbols appearing in its supplier projection in such row $j$. The normalized area is at most

```math
nh^{-r}\left(\prod_{j=1}^r d_j\right)\sum_{j=1}^r (1-d_j).
```

For $`r\ge2`$ this is strictly below $`n/(4h)`$. Indeed each summand after multiplication by the product is at most $`1/4`$ and $`r\lt h^{r-1}`$. At $`r=1`$ equality requires a balanced cut with all allowed suppliers and questions included. Total normalized incidence area is $`t(n-1)`$. Summing the pair constraints proves the formula and forces every positive rectangle in any optimum to be a full balanced cut at one row and index. It also forces exact coverage on every pair.

## No optimum avoids tiny weights

At one row and index let $`a_B`$ be the aggregate optimal weight on cut $B$, and $`u_B\in\{-1,1\}^n`$ its sign vector, positive on $B$. For each symbol $s$, summing coverage over its $`n-1`$ permitted exclusions shows that the weight of cuts containing it is $`2(n-1)/n`$. Total weight is $c$, and any two different symbols are separated in each direction to weight one. Thus

```math
\sum_B a_B u_B u_B^{\mathsf T}=4I-\frac{4}{n}\mathbf 1\mathbf 1^{\mathsf T}.
```

Testing on $`u_B`$ gives $`a_B n^2\le4n`$. Every weight, even after merging repetitions, is at most $`4/n`$. Each question sees weight $`c/2`$ on at least $`(n-1)/2`$ distinct rectangle sides.

Every supplier has a distinct incidence row, so an integer cover needs $`m\ge t\log_2(hn)`$ rectangles by counting subsets of rectangle right sides. With $`n=2^{h^2}`$ we get $`m/w\to\infty`$. Nevertheless, if a first message reveals the bin of each index in two equal bins, the reader can use the within-bin offset of its own index. It needs no symbol information.

## Exact optimum under every first map

Set $`t=\lfloor(ch)^3\rfloor`$. Then $`t\le(cth)^{3/4}\lt t+1`$ by writing the middle term as $`t^{3/4}((ch)^3)^{1/4}`$. Thus the actual budget is $`p=t`$. The bin scheme sends the $`h/2`$ bits in the selected bin on the requested row.

For any first map, restrict to suppliers with all $`s_u=1`$ and consider only questions with $`v=2`$. A largest class on this restriction has at least $`(h/2)^t`$ suppliers. Its projection on some row therefore has at least $`h/2`$ distinct indices. Fix the class and that row. All assignments to those indices give different reports, since any disagreement has a common legal question. Hence the optimum is exactly $`h/2=\Theta(w^{1/4})`$, with every control bit included. The easy output costs exactly one. The use of ordinary indexing in the restriction is intentional. The lower bound itself requires no claim about the cost of a tiny term in isolation.

## Equal size measures

Instead use an ordinary row symbol from $`\{0,1,\ldots,h\}`$ with zero admitting no question on that row. Questions $`(u,i)`$ require $`i_u=i\in[h]`$. Every one of the $th$ questions has a supplier admitting it alone, with zeros elsewhere. These pairs are a triangular list and no rectangle can cover two of them. One rectangle per question suffices. Thus triangular length, fractional weight and integer count are **all** $th$. Now $`t=h^3`$ gives $`p=t`$. The same projection and bin arguments give exactly $`h/2`$ and one, with dummy symbols assigned either bin.

## What the integer calculations would lose

For the balanced cut cover under uniform suppliers each left side has probability $`1/(2h)`$. This law maximizes the weighted logarithm in [the sample construction](integer.md). In fact every supplier sees weight $`tc/2`$, so the weighted derivative toward every point vanishes. Concavity gives optimality. At $`k=32w/p=32ch`$, each reciprocal cost is the constant $`1/(16c)`$.

Paying this cost once per index meeting a single question can therefore be exponentially too expensive in $h$. Weighting it by $`a_B`$ and using independent retention with probability $`\exp(-a_B/(16c))`$ keeps almost all the weight. To see the separate failure of the expected-cost estimate, let $h$ grow with $`t=h`$, $`n=2^{h^2}`$ and the actual $`p=\lfloor w^{3/4}\rfloor`$. Then $`2h/k=\Theta(\sqrt h)`$ diverges, but its product with the largest individual weight tends to zero. Expected retained cost divided by $w$ diverges. These are defects of two estimates. Neither proves that an arbitrary shared decoder costs more than the proposed order.
