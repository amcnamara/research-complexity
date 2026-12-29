# Restricted queries joined by formulas and shared gates

**GUARD · reuse · candidate.** This extends (12)–(13) of [the query comparison](queries.md) by using a published formula bound. The elementary OR and AND case remains valid independently. Only an approximate degree estimate is used. The physical model is still the original binary basis.

## More general receivers

Fix any exterior pattern in (9), or one of the substituted calculations in (14). Put $`B_0=b/8^q`$ with (5). Call a leaf a Boolean threshold of polynomially many signals each missing one of the $q$ blocks, as in [the global vote](queries.md#one-global-vote-on-all-the-local-answers). All raw inputs may be used in every leaf. Arbitrary binary functions of a group missing one block, even using all other bits, are permitted as individual signals. An input or a constant alone qualifies. All size and count parameters here are polynomial in $M$.

Allow a deterministic binary decision tree of height at most $h'$. Each decision may compute an arbitrary AND, OR, NOT **formula** over these leaves, including repeated use of the same leaf. Given a fixed transcript, the formula at its next node is fixed. The representation may change with the transcript. A common family of omitted blocks need only exist along a path, and may differ between paths. Each decision can use unrestricted support overall, with all of its global interactions paid in the next bound.

For a node $i$ let $`S_i`$ be the total number of leaf occurrences, $`v_i`$ the number of distinct input signals to the formula, counting each threshold leaf as one Boolean input, and $`G_i`$ the number of formula gates with unbounded fan-in AND and OR allowed in this description. Remove constants or trivial gates as needed. Define the path budget

```math
    D_*=\max_{\rm paths}\sum_{i\text{ on path}}
          \left(1+\min\{v_i,\sqrt{S_i},\sqrt{v_i}(G_i+1)^{1/4}\}\right).
```

If

```math
                     D_*\,\log^2 M=o(B_0),                         \qquad (21)
```

the contribution to either absolute change of expectation in (9) or (16) is smaller than any fixed inverse power. One can take $`h'\le D_*`$ by ignoring unreachable surplus levels. The same estimate applies to randomized selections by averaging, when conditioned on the randomness the criterion applies uniformly.

For the approximate degree input use [the read-many formula theorem, Theorem 2](https://arxiv.org/pdf/1112.0548#page=5). It supplies constant-error query cost bounded by an absolute multiple of the minimum displayed above. Its second term uses [the formula evaluation bound of Reichardt](https://arxiv.org/pdf/1005.1601). Independent repetitions followed by majority reduce error to $`M^{-H}/(h'+1)`$ at a factor $`O_H(\log M)`$ for any fixed $`H\gt0`$. The [polynomial method, Beals et al., Lemma 4.2](https://arxiv.org/pdf/quant-ph/9802049#page=5) represents acceptance probability by a real multilinear polynomial of degree at most twice the number of queries. In detail, one query multiplies amplitudes by entries affine in the queried bits, intermediate fixed maps preserve degree and squaring to obtain probabilities doubles degree. The polynomial is in $`[0,1]`$ at **all** Boolean arguments. This is a mathematical approximation of each decision, without putting a quantum operation in a circuit.

For a multilinear polynomial of degree $e$ taking values in $`[0,1]`$ on $v$ input bits, inclusion-exclusion on the subcube of a monomial of size $j$ bounds its coefficient by $`2^j`$. Its total absolute coefficient sum is at most $`\sum_{j\le e}2^j\binom vj\le (2v+2)^{e+1}`$. Use this also for the other answer. Substitute the Fourier expansion of the corresponding thresholds. Along any one path their omitted-block factors group as in (11). Multiplying these approximations and summing over accepting paths gives a representation with

```math
                      W\le 2^{h'+O_H(D_* \log^2 M)}.
```

The approximation error does **not** multiply by the number of paths. For each input the polynomial and its complement give consistent probabilities for the two answers. The expanded function is exactly the acceptance probability of that randomized traversal. Before the first wrong edge it follows the true transcript. Summing error on that single path gives at most $`M^{-H}`$. This argument needs either genuine decision functions at each node or extensions valid on its prefix, always with complementary answer probabilities. If the factor groupings differ by path, the node probabilities are still the same functions. Apply (11) and then choose $H$ larger than the desired exponent. This proves (21).

## Charging reuse

Take a receiver with $h$ designated intermediate bits. Expose them in topological order and finish with one final bit. Between those exposures, with the preceding bits fixed, assume the computations are formulas of the preceding kind. A designated bit may be used **arbitrarily many times** later and a threshold leaf may have shared input producers. If along every transcript the total number of formula leaf occurrences between exposures is at most $S$, then

```math
                    D_*\le h+1+\sqrt{(h+1)S}                     \qquad (22)
```

by Cauchy–Schwarz. For instance split a binary DAG at every internal shared gate outside the threshold leaves. Regard the split outputs as already fixed when used later. Each remaining gate then occurs in at most one of the intervening formula trees, so the total number of formula leaves is at most the number of binary gates in those trees plus the number of trees, including each split gate at its first computation. Repeated edges count as uses, and any uncut sharing must be included in the formula sizes if unfolded. This is a statement about a specified representation. It charges no extra physical gates to the original circuit.

For $`0\lt\epsilon\lt1`$, take the logarithmic number of blocks and their sizes from [the price comparison](queries.md#what-the-price-excludes). Whenever $`(h+1)(S+h+1)\le M^{2-\epsilon}`$, (22) meets (21). This includes formulas of arbitrary depth on $`M^{2-\epsilon}`$ threshold leaves up to the displayed endpoint convention. In the same range one may instead use the third term of $`D_*`$ when the formula has very many repetitions of few distinct leaves. Both (9) and the short-interval substitutions in (16) still include every raw bypass. For a single clipped test, at $`s/\delta^2\le M^3g^2`$, even a receiver satisfying

```math
       \frac{s}{S+h+1}\ \ge\space
                 \frac{(h+1)M^{1+\epsilon}}{1+r}
```

cannot work in this class. Indeed (10) implies $`(h+1)(S+h+1)\le O(M^{2-\epsilon}g^2)`$, covered by using the preceding statement with $`\epsilon/2`$ and its block count. A need for many inexpensive interactions or an input to a vote which depends on all the block groups is a real way to leave this class. The estimate does not convert the leaf count into a lower bound for arbitrary shared raw circuits.
