# The promise lower bound used by the orbit test

This is a self-contained weaker instance of the classical approximation method. We need the **colourability** promise for the negative inputs. A lower bound for exact CLIQUE alone need not supply it. Compare [Alon and Boppana, section 3, especially Lemmas 3.4 and 3.7](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=7) and [the published paper](https://doi.org/10.1007/BF02579196). The parameters and proof below suffice here. No novelty is claimed for this bound.

Let $`p=\lfloor u^{1/4}\rfloor`$ and $`l=\lfloor u^{1/16}\rfloor`$. For all sufficiently large $u$, **more than** $`u^{l/8}`$ binary AND or OR gates are needed to accept every graph consisting of a $p$-clique and isolates on $u$ vertices and reject every $(p-1)$-colourable graph. Constants, sharing and unrestricted depth are allowed.

Use positive inputs consisting of a uniform planted $p$-set and just its clique edges. Negative inputs colour vertices independently and uniformly with $p-1$ colours, joining different colours. Approximate each gate by a family of vertex sets denoting the OR of their clique tests. Normalize singletons to the empty set, a constant true test. The empty family denotes false. Edge inputs use two-element sets. Keep sets of size at most $l$. Put

```math
s=\lceil u^{1/8}\rceil,\qquad
D=(l+1)l!\,s^l\le u^{(3/16+o(1))l}.
```

For an OR merge the families. For an AND form all pairwise unions and discard sets larger than $l$. On positive inputs the untrimmed union rule is exact because a nonempty retained test can only pass inside the planted set. On any input a clique on the union implies both component tests. Thus this rule before compression can introduce only losses on positives and cannot introduce gains on negatives. The probability of a loss from truncation at any one gate is at most $`D^2(p/u)^{l+1}`$ by a union bound.

Whenever more than $D$ distinct sets remain, there is a sunflower of $s$ sets with the same pairwise intersection. Indeed a family of more than $`j!(s-1)^j`$ distinct sets of size $j$ contains one. For $j=0$ the premise is impossible. Otherwise take a maximal disjoint subfamily. If its size is below $s$, its union meets every set and has size at most $j(s-1)$. Some element occurs in more than $`(j-1)!(s-1)^{j-1}`$ sets. Remove that element, induct and put it back. Pigeonhole by size to apply this fact.

Replace the sunflower by its common intersection, normalizing a singleton as above. This only enlarges the accepted set. On a negative graph the intersection can pass only when its colours are distinct. Condition on these colours. The disjoint petals are independent, and for each petal the chance that the whole set fails is at most $`\binom l2/(p-1)\lt1/2`$ for large $u$ by a union bound over colour collisions. The chance that compression introduces a false positive is at most $`2^{-s}`$ per step. There are at most $`2D+D^2`$ steps at any gate because each step decreases the family size.

If the circuit had at most $`u^{l/8}`$ gates the total probabilities of losses on positive inputs and gains on negative inputs would each be $o(1)$, since

```math
u^{l/8}D^2(p/u)^{l+1}=o(1),\qquad
u^{l/8}(2D+D^2)2^{-s}=o(1).
```

For the first estimate the leading exponent in base $u$ is at most $`(1/8+3/8-3/4+o(1))l`$. In the second $`s/(l\log u)`$ tends to infinity. These union bounds charge **gates**, since in topological order a first error of the indicated sign requires a local error of that sign. By the positive estimate the output family is nonempty. Any one of its tests accepts a random negative graph with probability at least $`1-\binom l2/(p-1)`$, contradicting the negative estimate.

Two consequences are used in [the main proof](law.md). The bound applies to exact CLIQUE. It also applies to the predicate that **no independent set of size $p$ exists**, since interchanging AND with OR and the two constants computes the dual at identical positive size. No arbitrary input complementation is free in this statement.
