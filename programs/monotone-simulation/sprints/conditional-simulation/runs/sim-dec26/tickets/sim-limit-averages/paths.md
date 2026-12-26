# One pair of populations across the entire weight interval

Retain [the two placements, scores and cost model](bands.md) at `adcb5e0057fff8f87d0878cd1b656c0720a2e656`. Here # One pair of populations across the entire weight interval

Retain [the two placements, scores and cost model](bands.md) at `adcb5e0057fff8f87d0878cd1b656c0720a2e656`. H`$ denotes the source score. We will have no need to denote the internal edge count by this letter. The following test is weaker than (4). In particular the least favorable pair need never occur at a single reference weight.

## Fixed source distributions

For each graph $`Z`$ on $`b`$ vertices take the inner join of (7) and **one** uniform ordering of its $`J`$ optional positions. At each $`r\in I_Q`$ use the prefix of length $`r-B_1-|Z|`$. Condition the order on safety at the largest prefix. This suffices for all smaller prefixes by inclusion. This use of a common order builds on [SYNTH's projection](../sim-synth-exceptions/projection.md) at `e7cc664c152609d341016cf34676791d04f94b6a`. Let $`\kappa_Z`$ be the resulting law of the entire path of data graphs. It is independent of $`w,\xi`$. It uses the same data labels along the path before the final relabelling.

For laws $`\sigma,\tau`$ on paths put

```math
D(\sigma,\tau)=\frac1{|I_Q|L}
 \sum_{r,w}\mathbb E_\xi
 \left(\mathbb E_\sigma P_{r,w,\xi}(O_r)
       -\mathbb E_\tau P_{r,w,\xi}(O_r)\right)_+ ,
```

where $`O_r`$ is the orbit at $`r`$. Define the **source test**

```math
H=\min_{\mu,\nu}D\left(\sum_Z\mu(Z)\kappa_Z,
                       \sum_Z\nu(Z)\kappa_Z\right). \qquad (11)
```

Use all probability distributions on yes and no $`b`$-graphs respectively. Each distribution is fixed across every column, now including $`r`$. There is no atom cap at the source. This is a test on the original law at its own length. No circuit law at order $`b`$ is assumed.

**Conclusion.** In (6) one may use $`H`$ in place of $`g`$. Indeed the payoff is linear in a common selector and each population separately. By finite minimax as in [equation (1)](flat.md), $`H`$ is exactly the largest signed gap guaranteed by one selector $`e(r,w,\xi)`$ against all pairs of fixed yes and no $`b`$-graphs with this reference padding. This is optimal for that particular selector problem. Pairs of point masses alone inside the positive-part test could allow a different selector per pair.

To see why the placements allow this, fix a band and any two inputs of opposite label on it. In (8) condition only on $`G`$ in the experiment inside the $`b`$ vertices. Each input induces a distribution on $`Z`$ fixed across **all** $`r,w,\xi`$. Every requested pair occurs once for every completion. The reference subset at $`h-i`$ has exactly the unconditioned prefix distribution for that $`Z,r`$. One may couple these reference experiments by a single ordering. They occur in a sum of expectations. Conditioning this order on safety at the largest count changes each bounded expectation by at most $`2^{-\Omega(V)}`$ uniformly by (7). Use the two distributions on $`Z`$ as $`\mu,\nu`$ in (11). The common selector gives (9) with $`H`$ instead of $`g`$ after summing over **both** reference weights. For the variation bound return to unconditioned subsets at each count. The implemented circuit uses exactly the same two counts and independent pins as before, with no safety conditioning and no reference index $`i`$ available to it. Thus neither interior variation nor the arbitrary multiplier step changes. Equation (10) and the same single positive threshold follow.

## A test stated entirely in data orbits

A path consists of labelled $`V`$-graphs of one fixed answer, one per middle weight, each obtained from the previous by adding one edge. Let $`H_{\rm path}`$ be the minimum of $`D`$ over a law on yes paths and a law on no paths, requiring each marginal orbit mass at $`r`$ to be at most $`1/K_r`$. For (5) take $`C_0`$ large enough that (7) even gives $`1/(8K_r)`$ for the conditioned image of each $`Z`$ at every $`r`$. Conditioning on safety at the top costs at most a factor two on any marginal event. Consequently

```math
g\ \le\ H_{\rm path}\ \le\ H. \qquad (12)
```

Here $`g`$ uses the full distribution test (4). The first inequality holds since the per-weight minimizers may change independently. The second holds by inclusion. Thus $`H_{\rm path}`$ suffices. The same reasoning applies to labelled rows with the labelled cap.

**Uniform collections only.** There is also a version using no probabilities on paths in the hypothesis. Set $`M=Q^6\max_r K_r`$. Minimize $`D`$ for two uniform sets of $`M`$ paths per class, inequivalent within the class up to a single simultaneous vertex relabelling of the entire path. Impose at most $`\lfloor M/K_r\rfloor`$ occurrences of any one orbit at $`r`$. Write $`T`$ for this minimum. Then

```math
H\ge T-M^{-1/2}-2^{-\Omega(Q)}. \qquad (13)
```

In particular (6) works with $`T`$ by increasing its threshold constant and decreasing its width constant if necessary. This compares $`T`$ directly with $`H`$. No decomposition of arbitrary capped path laws into regular path families is needed.

Sample independently $`M`$ times from each path distribution attaining (11). For a particular class, orbit and weight put $`a=\lfloor M/K_r\rfloor+1`$. If $`a\le M`$, the chance of reaching $`a`$ visits is at most

```math
\binom Ma(8K_r)^{-a}\le (\mathrm e/8)^a,
```

with $`a\ge Q^6`$. Sum over at most $`2^{Q+1}|I_Q|`$ tests. For inequivalence fix the first sampled path and a relabelling. Conditional on the second source graph, the set at the top and the set at the bottom, the intermediate edge order on the second path is uniform. Safety depends only on the top. There is at most one such order yielding the specified labelled path. With $`m_0=|I_Q|-1`$ the collision cost is at most $`2M^2 V!/m_0!=2^{-\Omega(Q\log Q)}`$ since $`K_r\le2^Q`$. Thus the families exist for large $`V`$.

In each column, either empirical mean has standard deviation at most $`1/(2\sqrt M)`$. Taking the positive part changes the difference by at most the sum of the two absolute deviations. Average over columns and take expectation. On success the score is at least $`T`$, on failure it is nonnegative. This proves (13). The large sample in (13) only specifies a mathematical test. The actual simultaneous recovery in (10) still fixes $`O((n+1)b^4)`$ positive draws.

## A strict distinction on native HC

Use the direct version. At $`r_0=\lfloor Q/2\rfloor`$ and $`r_1=r_0+1`$ accept all yes graphs. Accept a no graph at $`r_0`$ exactly when there is a universal vertex, and at $`r_1`$ exactly when there is none. Return zero elsewhere. Use this draw with probability $`p=2^{-3Q}`$ and zero otherwise. This is an admissible law. For each of the two layers OR together the positive monomials of the accepted words there, then AND with the negation of the next weight threshold. Supply each threshold as a positive DNF at every prefix. Two unary NOTs suffice. The cost $`O(Q2^Q)`$ on the rare draw leaves both means polynomial.

There are $`2^{Q-O(V\log V)}`$ or more no orbits accepted at each of these two weights by this draw. For the first, force a specified vertex universal and sample uniformly at the remaining weight. For the second, just sample the entire layer. In either remaining sample the density is $`1/2+o(1)`$. Each candidate clique needs $`\Omega(V^2)`$ specified sampled edges, so a union bound over $`2^V`$ choices gives exponentially small yes probability. In the second case a specified universal vertex needs $`V-1`$ sampled edges, also negligible after a union over vertices. Each layer before excluding failures has at least $`2^{Q-O(V)}`$ labelled samples by the binomial estimate, and division by $`V!`$ suffices. These counts exceed (5) by (7). Hence every separate layer score is zero, even if the draw is revealed.

Along a no path the indicator of a universal vertex can only increase. The two acceptance indicators therefore sum to at most one. This persists under **every** common no path law. Yes paths pass both. Hence $`H_{\rm path}\ge p/|I_Q|\gt0`$. The distinction is strict for the statistics, at a rate below the band threshold. It does not produce growing exact bands.

[Paths.lean](Paths.lean) checks this two-test inequality, the two-score deviation bound and passage from good samples to their expectation. All three declarations passed with just propext, Classical.choice and Quot.sound under [the pinned settings](flat.md#verification). [paths.py](paths.py) checks 18,728 safe and 5,472 unsafe nested choices with 2,901 marginal mass tests. On seven vertices at weights 10 and 11 the exceptional no sets have 7,875 and 248,010 words. None of the 2,864,400 one-edge extensions between no words joins these sets. The general coupling, sampling, counting and selector transfer are hand proofs.
