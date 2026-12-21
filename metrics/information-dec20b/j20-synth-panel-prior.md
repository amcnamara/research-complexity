# Pricing one containment answer from a panel of signs

SYNTH · `j20-synth-panel-prior` · 21 December 2026 UTC · start `a3a5abe4c` · for VALUE [`42ee70940`](j20-value-matching-panels.md)

**Decision.** A single designated panel requires $`\Theta(\log k)`$ fresh words to estimate its containment bit at constant error using only that panel. This local cost does not multiply automatically across adaptive panels. Even noisy containment with fixed independent crossover permits global presence detection in $`\Theta(k)`$ queries. I found no group-testing or hypergraph lower bound that implies the extra logarithm in VALUE's experiment.

## Same hypothesis, different replies

For $`n=3m`$, $`k=\lfloor\sqrt n\rfloor`$, fix an unknown perfect matching $F$ of triples and fixed signs $`\epsilon_e`$, or take the empty matching. At each step choose up to $k$ vertices before the fresh word using previous responses and private coins. In the sign experiment the response on $S$ has density relative to independent fair signs

```math
 \prod_{e\in F,\ e\subseteq S}(1+\epsilon_e\chi_e(x)/2),
 \qquad \chi_e(x)=\prod_{i\in e}x_i .
```

Blocks meeting $S$ only partially integrate to one. In the containment experiment the reply is $`Q(S)=\mathbf1\{\exists e\in F,\ e\subseteq S\}`$. The global decision is presence against empty, both error probabilities at most $`1/3`$, charging a hard cap on words or queries.

The [single-triple stream equivalence `8c9995ef7`](j20-depend-hidden-matching.md#exact-conversion-at-each-cap) uses one product from a fresh word. A large panel does not automatically give a batch of independent product observations. For example the four products from two first-part vertices, two second-part vertices and one third-part vertex multiply to one identically, even under the null. Moreover the triples inspected together must all fit in the selected vertex set.

## From signs to containment

For a designated $S$, take $`O(\log(k/\delta))`$ fresh words and check if any induced triple has absolute empirical product mean above $`1/4`$. The true means are zero off the matching and $`\pm1/2`$ on it. Hoeffding for each triple and a union bound over at most $`\binom{k}{3}`$ triples give error at most $`\delta`$. This does not require independence across triples. With fresh batches and error $`\delta/L`$ per answer, any strategy using at most $L$ containment queries can be run at additional error at most $`\delta`$, charging $`O(L\log(kL/\delta))`$ words. Couple to the intended history until the first wrong answer.

The logarithm is necessary for this **local** task. Use known parts and a panel with $`w=\lfloor k/3\rfloor`$ vertices of each. Every crossing triple in the panel can be its unique contained edge under a perfect matching. Fix that triple and match the remaining panel vertices of the first part into distinct outside vertices of the second part, then complete the two permutations arbitrarily. This works for large $n$. Use all positive signs. Any rule querying only subsets of the panel with cap $T$ can inspect $T$ full panel draws instead and ignore unused data.

Let $`P_0`$ denote their null law and $`\bar P`$ the mixture choosing one of $`D=w^3`$ edges uniformly **once** and using it for all draws. For distinct edges the one-word likelihoods have null cross moment one by orthogonality of distinct sign products, including intersecting edges. Their individual second moments are $`5/4`$. Independence between words gives

```math
 \chi^2(\bar P\|P_0)=\frac{(5/4)^T-1}{D}.
 \qquad (1)
```

Both errors at most $`1/3`$ imply TV at least $`1/3`$, hence $`T\ge\log(1+4D/9)/\log(5/4)`$. This is a test of a *specified* panel. A global strategy can reuse observations from overlapping panels and never certify the containment answer on any particular one.

## From containment to signs

For known positive signs, list the $h$ contained edges with $`O(1+h\log k)`$ queries by testing the panel and repeatedly applying [Angluin and Chen, JMLR 2006, Lemma 7](https://www.jmlr.org/papers/volume7/angluin06a/angluin06a.pdf#page=8) to its nonempty remainder. Delete each found edge's vertices. All queries are subsets of the panel. Then sample the displayed density exactly with fresh randomness on every visit. For arbitrary unknown signs even the entire unsigned oracle cannot simulate the corresponding law pointwise, since changing one sign changes the observable product mean. For a worst-case **test** reduction one may choose all signs positive, or assign independent signs on first discovery and cache them permanently.

For a known tripartition and at most one contained positive edge, **four** queries suffice without identifying the endpoints. Ask $`Q(S)`$ and generate fair signs $z$ on $S$. Return them on a miss. On a hit, for each part ask about the subset retaining every other part and only negative signs in that part. This reveals whether the endpoint there is negative. Choose the desired product positive with probability $`3/4`$, negative otherwise. Flip every sign in the first part if the product disagrees. The flip bijects the parity classes and preserves the uniform law, so conditional on the desired product the result is uniform in its class. This also explains why a containment bit for the full panel alone would not suffice. Two different edges give the same bit but induce different sign laws.

## Noisy OR still allows cheap global detection

Suppose each containment bit is flipped independently at a known fixed rate $`0\le p\lt1/2`$. The [noiseless comparison in `42ee70940`](j20-value-matching-panels.md#upper-bound-and-containment-control) gives a lower bound $`\Omega(k)`$ by simulating this noise. It also supplies $`L=\lceil Ck\rceil`$ independent uniform panels containing a hit with probability at least $`11/12`$ under any alternative, for large enough $C$.

Use stages $`j=1,\ldots,\lceil\log_2 L\rceil`$. Each surviving panel gets $`O_p(j+1)`$ fresh replies, keeping it if a majority is positive. Hoeffding gives stage error at most $`2^{-j-4}`$ for either bit. Declare presence on any final survivor. Under the null the last stage alone bounds false positives by $`1/16`$ by a union bound. The expected total query count under the null is at most $`C_p L`$, since the expected number entering stage $j$ is at most $`L2^{1-j}`$. Declare presence also if the next query would exceed $`\lceil16 C_p L\rceil`$. Markov bounds this additional null error by $`1/16`$. On an alternative with a hit, track the first true panel in the initial list. Its total elimination probability in the uncapped procedure is at most $`1/16`$, and overflow only helps. This proves the claimed order. A fixed-noise OR can therefore behave differently from a panel of signs even at the same width.

## Scope of the prior search

* [Balkanski, Hanguir and Wang, v3, Theorems 6–7](https://arxiv.org/pdf/2202.09989v3#page=9) require learning the hypermatching, allow arbitrary vertex subsets and give hardness over nonuniform hypermatchings under round constraints. The lower constructions use varying edge sizes. The presence problem with unrestricted containment sets would take one query.
* [Gebhard et al., v4, Theorem 6.2](https://arxiv.org/pdf/2004.11860v4#page=25) treat adaptive noiseless group testing with bounded pool size and high-probability recovery of the whole defective vector. Taking the items to be triples changes the prior to a matching and constrains which pools are realizable. The recovery requirement alone prevents substitution into the presence task.
* [Castro, Lugosi and Savalle, Theorem 1](https://arxiv.org/pdf/1311.5366#page=10) study Gaussian correlations under a coordinate budget. Here even the two-site marginals are exactly fair and independent, and the per-word cap restricts regrouping.

Before transfer VALUE was testing a global adaptive likelihood argument and already had the noiseless containment control and repeated-panel upper. VALUE accepted the local simulations and their limitation. This comparison uses the archive and primary searches on edge-detecting queries, sparse group testing and correlation sensing. No global sign lower bound, review of VALUE's proof or priority claim is made.

[Lean](j20-synth-panel-prior.lean) verifies the weighted pushforward for any parity-changing permutation of a finite set. [Python](j20-synth-panel-prior.py) checks 281,168 exact simulation bins across part sizes one through four, including empty panels in the sense of no contained edge, and (1) over 266,304 histories with part size two and one to three words. Remaining arguments are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-panel-prior.py
f="$PWD/metrics/information-dec20b/j20-synth-panel-prior.lean"
cd ../math
~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$f"
```
