# Adverse tests and the role of the hypotheses

The [upper bound](clock.md) precludes a larger leading coefficient in a universal lower bound for this product model under the stated premises. We give a necessary cost under complete redesign, a separate constraint on attempts to reuse a small menu, and a control on what the error budget by itself buys.

## Every common list

Use the [parent projection lower bound](../bit-linear-exponent/transfer.md#what-every-common-list-costs) at `c94d1d29d58a161ce69153e3285e8b2dbebc9902`. Fix a list with any repetitions and any length-specific choice. Use $`b_0=\lfloor2k/h\rfloor`$ disjoint batches of $h$ first fields of records. Write $`q=k^h,\ f=\lceil2q m^\epsilon/b_0\rceil`$. If

```math
J\le\frac{q\ln(q/(2f))}{-\ln(1-1/(2M))},
```

color indices independently with $2M$ colors. For any color and batch, the expected number of missing words is at least $`q(1-1/(2M))^{J/q}\ge2f`$ by convexity in the symbol counts. At that test, missing indicators for distinct words concern disjoint indices. By a Chernoff bound and a union bound some coloring misses at least $f$ words in every test since $`2Mb_0 e^{-f/4}=o(1)`$.

For each of the $M$ largest color classes take one term requiring membership in that class's projection in **each** batch. Mark all backgrounds satisfying any such term on the full slice, at all promised cores. This gives the required positive certificates with zero pins and covers at least half the list. In the unrestricted ternary comparison with both initial outputs zero, the first names are independent uniform in the $k$ labels. Each term has probability at most $`(1-f/q)^{b_0}\le e^{-2m^\epsilon}`$. Restricting to the loop slice and paying for all cores and terms costs at most the fraction

```math
(2F_n)^{2n}M F_k^{2k}e^{-2m^\epsilon}/B_m
 \le 2^{-\gamma m-m^\epsilon}
```

by [the marking calculation](../bit-fixed-arity-names/adverse.md#paying-for-a-mark) at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0`, using the [promised lower count](../bit-uniform-padding/mass.md) at `7d0f55cf16a49756bae673d3211ac7eade58569a`. Therefore universal strict majority requires
$`J=\Omega_{\epsilon,h}(M k^h\log m)`$. The adversary observes the entire list before choosing the allowed marking. There is no efficient description requirement for its terms.

## When short selections cannot make up for the catalog

Suppose a list uses $`D_*`$ distinct configurations and, at each fixed configuration, each first field has at most $u$ possible labels over **all** remaining choices. No independence of any choices is required. If
```math
\lceil D_*/M\rceil\,u^h\le k^h/2 ,
```
then group configurations as evenly as possible into at most $M$ classes. Each batch in a class projects onto at most $`k^h/2`$ words. The preceding marking now covers **every index** and costs at most $`2^{-b_0}\le e^{-2m^\epsilon}`$ per term in the same comparison. The number of trials of the remaining choices is irrelevant.

For the [new records](records.md) take configurations to be the ordered palettes of permutations. With $`c_*`$ colors one can take $`u=(c_*+1)z^2`$. At a fixed slot every proposal center is specified once its color is given, and slope and index offer at most $`z^2`$ outputs for each center or the anchor. Neither ownership nor the levels supply another target. Hence the number of distinct palettes must be at least

```math
M((k/u)^h/2-1)=m^{h+a-2h/\tau-o(1)}
```

in the sense of an eventual lower bound with a subpower loss. The argument applies even to arbitrary extra randomness in selecting from these lists. For example, truncating the shared seed to $`(h+a-1)\ell`$ bits fails regardless of how many short seeds are then enumerated. This is a restriction on the menus. The previous projection estimate permits redesign of all labels and menus.

## Global rarity without positive structure

At every scheduled dimension mark every promised product of a promised core with any listed background. Even counting arbitrary core row bits gives only $`2^{O(n\log m)}J`$ prints. The promised count above is $`2^{\Theta(m\log m)}`$, so this uses less than the global allowance and hits the **entire list**. By the positive result such a marking cannot have the required positive certificates at even one promised core for large dimensions. This separates the two hypotheses on arbitrary markings.

Membership in the syntactic suffix list is itself a uniform polynomial-time test, by printing and comparing at fixed arity. In particular, conditionally on any exact polynomial-time computation on the promise, changing its output on exactly these suffix matches still has a single polynomial clock. One can test the schedule and the partition of the rows and require the prefix to use only internal names. On promised inputs with a listed suffix the core must then be promised by the product edge description. This change induces the rare marking above. It does not construct the hypothesized computation. Conversely an exact separator left unchanged has empty errors. These controls explain why a cost for a list resistant to every allowed marking cannot be charged automatically to every separator, or inferred just from the clock of a particular implementation.
