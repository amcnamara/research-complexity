# From observed pairs to ordered supports after completion

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author upper bound on a family of the [registered inputs](../../../../MODEL.md#the-registered-test). The family allows an arbitrary hidden law at the first test. A second result keeps the **original** cutoff through multiple completions if the starting law admits the specified support proposals.

## Two different prices in the rare-layer test

Use the test with $r$ rare labels, $`s=\lfloor r/(32b)\rfloor`$, $`h=\lfloor s/2\rfloor`$ and $`l=s-h`$. Pick $h$ of the rare labels by any hidden law, add $l$ uniformly without replacement from the remaining rare labels and append $`r-s`$ fixed fillers. For fixed $`b\ge2`$, **the entire family has polynomial price**. There is an explicit change of cutoff. For $`r\ge64b`$ every rare label has frequency at least

```math
 l/(r-h)\ \ge\ s/(2r)\ \ge\ 1/(128b).
```

Use the single support of all positive labels from the pair rows at cutoff $`B=128b`$. It includes the fixed fillers. Its normalized pairs themselves meet the [component conditions](../cc-rational/support.md#a-local-certificate-from-small-cuts) at `e164d7cda9791564bddd32837af59085c47966dd`. This works with no supplied layout, even if some rare labels also have frequency one. Finite smaller cases can use all pure supports. The same argument costs quasipolynomial size for polylogarithmic $b$. The degree constant is large, and a cutoff allowed to scale with inverse density cannot by itself give the full-grid bound.

If the component cutoff must stay at exactly $b$, the claim above does not supply it. The uniform input on the $s$-layer already fails the single-support test there. **Breaking symmetry** via an ordered, pair-balanced list of pure $s$-sets covers that example at $`b=2`$. There is also a genuine limit to one input-independent list. For a deterministic hidden $H$, all fillers and all labels of $H$ have frequency one, forcing each of them into every positive component by the component upper bounds. Only $s$ singleton units remain after the fillers. Thus a component support contains at most $`bs`$ rare labels. A list common to all deterministic halves must have size at least

```math
 \binom rh\big/\binom{bs}h\ \ge\ (r/(bs))^h .
```

No symmetry assumption entered this count. Here the observed singletons identify $H$ and the list can adapt. [The matching test](match.md) at `fc55b97372ff64cdcf65907252e73f900e2b63f1` addresses variation at one fixed singleton profile.

## Keeping the original cutoff through multiple rounds

The following transfer works even if the rare density tends to zero faster than the inverse of every polylogarithm. The paid operation is a list of **entire supports** with simultaneous mass and pair variables. We never require a coupling of proposed pair arrays on overlapping partial projections.

Start with a law on fixed-size subsets of the labels. Allow a round to specify any number of pairwise disjoint regions $`R_i`$ of sizes $`v_i`$. Every current mask has exactly $`h_i`$ labels of $`R_i`$. Add $`l_i`$ labels uniformly from its unused labels in that region, independently between regions given the old mask. Require $`1\le l_i`$, $`0\le h_i\le l_i`$, $`v_i\ge4l_i`$. Labels outside these regions stay put. Regions may be different, overlapping or nested **between** rounds. Final masks have size $r$. Fixed labels can be carried throughout. The chosen layouts, sizes and round count are part of the cost and must be available from the input or specified in the construction.

Suppose the recovered starting moments admit a law that is a mixture on $`p_0`$ proposed supports, with each positive singleton at least $`1/b`$ within its component, and a paid rule supplies those supports. This hypothesis concerns a genuine substitute for the **starting** law. Arbitrary components that merely pass small cuts need not permit the completion. At the final layer, the continuous variables are free to take any values allowed by the lift.

**Recovery.** For a set $S$ of one or two labels, let $`q(S)`$ be the probability of missing $S$. These values are linear combinations of the mass, singleton and pair moments. In one round

```math
 q_{\rm new}(S)=q_{\rm old}(S)\prod_i
 \frac{(v_i-h_i-l_i)_{|S\cap R_i|}}{(v_i-h_i)_{|S\cap R_i|}} .
```

The factors are strictly positive. Condition on missing $S$ before the additions and use ordinary counting. Thus all initial moments are recovered backwards by rational arithmetic. A different starting law with those moments also has the required counts for the first round. Their means and zero variances depend only on these moments. Applying the same observation after matching each successive array proves this for every later round. No unknown triple enters the rule.

**One round.** Use the [pool theorem](pools.md) at `a6184c8e1a8934e23d83df33e5a0959fbb7a9790` in each region. Fix one old component. Draw the pool indices independently of the old mask, using only **pairwise** independence between regions. For each index tuple, take the union of the old support with all chosen pools. Within that tuple, retain the old law and use the theorem's local additions independently given the old mask and the tuple. Labels already in the mask stay. Each label in any selected pool has conditional frequency at least half, and labels outside all selected pools keep their old frequencies. The asserted union is exactly the component support.

For each fixed old mask, any pair reading involves at most two regions. The local laws depend only on the old mask and the chosen pool in their own region. Averaging over the tuple therefore gives exactly the independent completion readings. This establishes a genuine substitute mixture to use at the next round. It allows the full resulting law to change. No choice among the possible old laws is needed by the rule.

**Tuple count.** Write $`p_i`$ for the region list lengths and $`p=\sum_i p_i`$. The tuple law can use at most

```math
 1+\sum_i p_i+\sum_{i\lt j}p_i p_j\le 1+p+p^2
```

tuples, with polynomial generation work. Start with the empty tuple, multiply by one marginal list at a time and compress after each product, using the constant, all individual category indicators and all cross-region indicator products. The new cross moments are products of preserved individual readings. Use the [integral dependence procedure](pools.md#producing-the-list) with these Boolean columns. A common denominator takes one factor per added list and one bounded minor per deletion. The bit lengths add over polynomially many steps. This gives an ordered tuple list of polynomial size even with unboundedly many simultaneous regions.

Use all products of these compressed lists between rounds. With $d$ rounds, each region list polynomial in $`k=3r`$, this costs $`p_0 k^{O(d)}`$ final proposed supports. The constant-degree bound includes the finite fallback in the pool theorem. Polynomially many starting supports with a constant number of rounds cost polynomial size. With a quasipolynomial starting cost and polylogarithmically many rounds the price stays quasipolynomial. A path count alone would miss the product.

## Getting the starting supports

Here are concrete cases including controls where the hidden distribution need not be computed.

* If every positive starting singleton is at least $`1/b`$, use its positive set. More generally if each eligible starting component has a marker present throughout it and absent in other components, use all row neighborhoods with their centers. The marker row recovers exactly its support. This includes the [switch substitute](../cc-rational/support.md#a-concrete-rule-without-a-supplied-layout) at `e164d7cda9791564bddd32837af59085c47966dd` after removing the uniform addition. The pool theorem retains this property of having a known support list even when the addition of new labels destroys every marker. A new marker is unnecessary.
* An arbitrary law on $j$ labels with $j$ bounded can use all $`\binom kj`$ pure supports, appending any known fixed labels. For the [cycle perturbation](../cc-rational/counts.md#a-common-failure-for-the-two-branches) at that revision, the hidden part can be an **arbitrary distribution on edges**. A uniform $s$-layer is obtained by starting from a uniform edge, too. Use all edge seeds and a completion with $`h=2,l=s-2`$ for $`s\ge4`$ in the stated rare regime. Every relabeling works by finding the labels of intermediate frequency, the always present fillers and the absent labels. In this cycle example none of the rare labels is always present. If some are always present for other edge laws, allow layouts for up to two additional always present labels among the fillers when $`s\lt r`$. Before an optional uniform background, the fixed fillers and unused labels give missing pairs. Subtract the minimum pair entry from all pairs to obtain the old layout and use extra pure supports for the uniform part. This uses a polynomial-size ordered design, even at $`b=2`$.
* If the starting law has a low-dimensional affine span, compute the covariance from the recovered pairs. A vector in its null space has zero variance. Every positive mask therefore belongs to the affine space obtained by adding the covariance image to the mean. At rank $j$, choose $j$ independent rows of an image basis. Enumerate the $`2^j`$ binary assignments on these rows, solve the fixed nonsingular system for the remaining coordinates and keep all binary results of the right size. The cases of ties, missing labels and rank zero are included. This takes polynomial cost for $`j=O(\log k)`$ and quasipolynomial for polylogarithmic $j$. This is the singleton-class case of [the earlier rank calculation](../cc-rational/counts.md#group-counts-of-the-hidden-mask). It gives actual pure supports for arbitrary continuous weights.

## One separator for the stated family

Read both unsigned fields of each pair and subtract them before any decisions. Include zero on every cancellation encoding and exclude negative entries. On a positive total normalize by the registered mass. For malformed data the proposal circuit can emit empty supports. Use a fixed cap on each list length, with dummy slots. No layout needs to be trusted for soundness. A union of paid layout lists just supplies more slots.

With field width $w$ and input length $N$, let $C$ be the circuit size including decoding, layout calculation, generation of the starting supports and all unions. The inverse products add $`O(d\log k)`$ bits per miss probability because at most two factors per round differ from one. The initial normalization uses $`O(w+\log k)`$ bits. Rational comparisons, the stated probability products and rank computations all have polynomial bit overhead in these lengths and $k$, using ratios of minors for the rank calculations. For each layout count the region and tuple generation and also $`O(k(d+1))`$ wiring operations per final support. If the parameters depend on the bits, bounded loops can be unrolled and rational division by zero avoided by testing validity first. These constructions have generation and gate cost polynomial in the total listed size, $`k,w,d`$ and the charged cost of supplying any additional layouts.

Use the [homogeneous slot constraints](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd`. For cutoff $B$ and $P$ total proposals the count is

```math
 O\left(N+C+P\left(k^2+\sum_{j=0}^{\min(2B,k)}\binom kj\right)\right).
```

Each wire is forced by the input bits. Each slot has nonnegative pairs summing to its mass times $`\binom r2`$, row-derived singletons on the proposed support between $`1/B`$ and one times its mass, and all cut tests of size through $`2B`$. Include the original homogeneous pair upper bounds. Require zero singleton mass off the support and exact summation to the decoded pairs. A slot mass cap $`\binom k2 2^w`$ suffices for linear activation. Coefficients cost $`O(w+\log(k+B))`$ bits. Constraint generation takes polynomial time in the listed size and bit lengths. Only one set of continuous variables is used for all cuts. By the earlier proof each positive slot has a separate rational certificate with base degrees at most $`4B+2`$ and $`k^{O(B)}`$ expanded size. The loss sums exactly at all words, including ties, keeping the common winner. Every strict violation is excluded. The free gap may go either way. No search for the witnesses or test of an unobserved law is part of the generator.

This gives sound acceptance branches for the entire signed protocol. Coverage beyond their stated families remains open. In particular the original-cutoff transfer requires a starting support rule. The larger-cutoff argument for the first test relies on its density floor.

## Verification

Run `python3 -B rounds.py` with the sprint [controls](../../../../controls.py) present. On three regions with a shared hidden sign, a 36-tuple schedule replaces the full 216 tuples. The two laws have respectively 51 and 53 distinct masks with identical first and second moments. The [script](rounds.py) also checks 90 nested inverse readings, 21,888 floor bounds and 136 cycle inverse readings. The preceding [pool verification](pools.md#coverage) covers the local changes only. The construction and cost here are hand derivations with priority and independent verification open.
