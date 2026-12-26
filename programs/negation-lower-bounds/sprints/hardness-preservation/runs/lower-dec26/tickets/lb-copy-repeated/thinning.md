# Either many single uses are possible or almost all groups need two

Use the [local disjunction test](switches.md) with $`m\ge1`$ groups, each with

```math
l=2^{32},\qquad \epsilon=2^{-16},\qquad u=\lceil\epsilon m\rceil .
```

Here $l$ is the number of choices **in each group**. It is a fixed constant. Each name has one or two actual physical edges. Work on the physical graph with all these edges available, retaining the fixed pins from the test. Every physical perfect matching must use at least one edge per group. Otherwise setting the missed group low and all other names high contradicts the Boolean identity. A matching can use both occurrences of a name, several different names, or both.

We prove a dichotomy.

1. One can simultaneously join two different names in each of at least $`u/8`$ groups, as in [the clean path lemma](clean.md), with congestion at most four between left anchors.
2. One can keep two names per group, deleting **both** occurrences of every other name if present, so that every perfect matching has **fewer** than $`\epsilon m`$ groups in which it uses just one physical edge of that group.

The conclusions concern different graphs. In the first one, an auxiliary deletion of just one occurrence is allowed for finding paths. The second graph is an ordinary pinning of names and still realizes the AND of the two-way disjunctions. The second conclusion quantifies over all matchings in this graph, including those mixing the two choices within a group.

## Testing subsets of groups

Fix a subset $S$ of $u$ groups. Let $`\mathcal W_S`$ be the words on $S$ given by matchings with exactly one physical edge from each of these groups. Record its name, without distinguishing occurrences. Ignore how the matching uses the other groups. Retaining one independent uniform occurrence per name in $S$ leaves at least $`2^{-u}|\mathcal W_S|`$ words for some choice, by keeping one witness per word in the expectation. Leave every outside group high.

If any such retained family shatters at least $`u/8`$ pairs, [the parallel-edge argument](clean.md#a-disjoint-path-for-every-shattered-pair) proves the first conclusion. Indeed pin everything outside the shattered groups high among the remaining edges, and within the groups keep only the shattered alternatives. Each selected group still requires one occurrence. All choices of the shattered pairs still have witnesses. The deletion of an occurrence here is a subgraph argument and makes no assertion that the original inputs at two occurrences are independent.

Otherwise (1) of [the shattering count](clean.md#extract-a-product-of-pairs) gives for every $S$

```math
|\mathcal W_S|\le 2^u\cdot 2^u {l\choose2}^{u/8}
\le 4^u l^{u/4}.
\qquad (3a)
```

## Narrowing the choices without separating duplicates

Independently in each group choose a uniform unordered pair of **names** and retain all their occurrences. Any fixed word on $S$ survives as a list of allowed names with probability $`(2/l)^u`$. If some matching of the narrowed graph uses just one physical edge in at least $u$ groups, then on some such $S$ its word was already in $`\mathcal W_S`$ and survived. The probability is at most

```math
{m\choose u}4^u l^{u/4}(2/l)^u
\le\big((e/\epsilon)8 l^{-3/4}\big)^u
=\big(e/32\big)^u\lt1 .
\qquad (3b)
```

Here $`\binom m u\le(em/u)^u`$ follows by bounding the degree-$`u`$ term in $`(1+u/m)^m`$ by $`e^u`$. Thus we can fix the pairs so that fewer than $u$ groups have singleton use in any matching. Since $`u-1\lt\epsilon m`$, this is the second conclusion.

A matching using one edge from **each** of the two remaining names in a group is charged two. It is never called a singleton use. No lower bound on its number of distinct input names beyond one will be needed.
