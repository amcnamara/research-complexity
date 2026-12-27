# Which deletions preserve the cost?

Use $`m=\lceil(\log_2 n)^3\rceil`$, $`M=2^m`$ and $`p=M^{\theta-1}`$ for fixed $`0\lt\theta\lt1`$. Write $`\Delta=pM`$. Use the same sample and random promise as in [the finite criterion](recovery.md) and [the two-sided transfer](sampling.md). This comparison concerns the specified regular family $`R(n)`$ under the hypotheses of [the main calculation](result.md).

## Lower bounds uniform in the erasure pattern

The [recovery criterion](recovery.md) holds with high probability with one event for all post-selected deletions. Even after deleting up to $`M/16`$ inputs of each player and then up to $e$ further pairs, the surviving promise needs at least

```math
\Omega\left(\min\left\{\frac{\Delta}{m^2},\,\frac{M\Delta}{m e}\right\}\right)
\qquad (1)
```

vertices, taking the second term as infinite if $e=0$. Indeed in (4) there $`w\le 3m`$. Its product has both sides of size at least $`7M/8`$. The size of any graph valid on that product exceeds $`S_3=\Omega(M/m)`$ by the full two-address input and the two-sided transfer, so (4) rules out all sizes through its threshold or through $`S_3`$, whichever is smaller. At fixed $`\theta\lt1`$ the former is smaller eventually. All hidden constants in (1) are independent of $e$.

For example, any $`O(m)`$ erasures per row preserve the $`\Omega(\Delta/m^2)`$ bound even if concentrated in a few columns. Any $`n^{O(1)}`$ per row preserve the requested logarithm up to $`O(\log n)`$. The same conclusions hold with the players exchanged. These examples use just the global budget.

Independently thinning the retained pairs at a further rate $v$ gives a fresh Bernoulli law of rate $pv$ marginally. For any fixed positive $v$ the proof applies with the same public sets and $`v\Delta`$ expected degree. More generally $`v=M^{\theta'-\theta}`$ for fixed $`0\lt\theta'\le\theta`$ gives $`\theta'm+O(\log m)`$. This statement about further randomness has different quantifiers from (1).

## A deletion chosen from the decoded values

For the independent uniform side samples used here, an adversary can make the logarithm $`o(m)`$ even after retaining a fraction tending to one at **every** vertex. This works on the same high-probability instance giving (1).

Fix $`t\le2n/15`$ disjoint triples of the regular family before sampling, using [the greedy packing](selection.md). Erase a promised pair exactly when it satisfies all selected clauses. Every surviving pair therefore has at least one false selected occurrence. For a fixed row the chance over a fresh column of missing all $t$ occurrences is at most $`\delta_t=(1-1/27)^t`$, by disjointness and balance. The same holds for a fixed column over a fresh row. In fact the public sets can be fixed before exposing the pair randomness for this example too.

Take disjoint triples in a fixed sequence and use each prefix of length $`1\le t\le m`$ at sufficiently large lengths. At each input, conditional only on that input, the miss indicators across opposite sampled positions are independent with probabilities at most $`\delta_t`$. Thus the probability that **any** prefix at **any** vertex has more than $`2M\delta_t`$ missed partners in the original product is at most

```math
2Mm\exp(-M\delta_m/3).
```

This tends to zero since $`M\delta_m=(52/27)^m`$. Intersect with distinctness and the other sampling tests. Fix such public sets.

Take $`0\lt\eta\le1`$ with $`\delta_t\le\eta/8`$. Each degree before erasure lies between $`\Delta/2`$ and $`2\Delta`$ except with probability at most $`2\exp(-\Delta/8)`$ per vertex. The erased degree at a vertex now has binomial law with mean at most $`2\delta_t\Delta\le\eta\Delta/4`$. Its chance of exceeding $`\eta\Delta/2`$ is at most $`\exp(-\eta\Delta/12)`$ by the Chernoff upper bound with this mean cap. A union bound over $`2M`$ vertices works when $`\eta\Delta/m\to\infty`$. In particular every incident loss fraction, and thus the global loss fraction, is at most $`\eta`$.

On the retained promise, Alice may specify her addresses at the $3t$ variables in one of $`m^{3t}`$ ways. Bob selects a false occurrence among the $t$ candidates, using an arbitrary default if off promise. Binary refinement costs at most

```math
2t\,m^{3t}-1
```

nodes, including every terminal. The graph contains no error on its actual promise. For constant $`\eta`$ a constant $t$ suffices. For any prescribed $`\eta=\eta(n)`$ with $`\log_2(1/\eta)=o(m/\log_2 m)`$, take $`t=\lceil27\ln(8/\eta)\rceil`$. The cost is $`2^{o(m)}`$. For instance $`\eta=2^{-\sqrt m}`$ vanishes faster than any inverse power of $n$. One can also take $`t=\lfloor\theta m/(6\log_2 m)\rfloor`$ and $`\eta=8\delta_t`$ eventually, reducing the leading exponent to at most $`\theta/2`$ with incident loss $`2^{-\Omega_\theta(m/\log m)}`$.

The cheap graph uses the extra erasures in an essential way. In particular its last split is only justified on pairs for which a selected label exists. The obstruction is to preserving the original asymptotic after arbitrary small *fractions* of pairs on these samples. The behavior between the two erasure scales in this note is not determined here.
