# What real lists force on sparse exceptional pairs

**RANDOM · [saving](../../../../../../OBLIGATIONS.md) · candidate.** I get an exponent of $`6/5`$ under either of two additional conditions. For arbitrary prescribed lists I get a necessary condition on a distribution of exceptional pairs. The [previous unconditional exponent](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/power.md#the-price-inequality-for-actual-lists) remains $`4/3`$. No counterexample in the total model follows from the matching experiment.

## Exact problem and quantifiers

Fix a nonconstant increasing bit $h$ on $m$ raw inputs. Use one exact output with unrestricted nonuniform redesign, depth and fan-out. Count binary AND and OR and unary NOT, including input complements, at unit cost. Inputs, constants and wires are free. Write $`S_j`$ for minimum size with at most $j$ NOTs, $`M=S_0(h)`$, $`a=1+S_1(h)`$, $`d=m+1`$.

Prescribe $`t\ge1`$ lists of positive tests with nonnegative weights. Require weighted winner-minus-loser gap $`g_i\ge1`$ for each list on **every** minimal winner and maximal loser pair. Let $`B_i`$ be its weight accepting the loser alone. At $`b\ge1`$ call a pair exceptional when some list has $`B_i\le b g_i`$. Use

```math
T=(1+b)\sum_{i,j}w_{ij}(a+S_0(P_{ij})),\qquad X=(T+R)/a .
```

Here $R$ is the maximum minimum positive separator price on a product without exceptional pairs, with zero for no nonempty product. Every list must have strict reversal everywhere in the **same** product. Its separator can use any original inputs and new gates. A lower bound on $R$ can choose the product after seeing the lists. [Restriction to pivotal extrema](pivotal.md#comparing-both-product-prices) loses at most $`a-1`$ in either positive price. Wrapping arbitrary pivotal lists back to the full problem at most doubles $T$ and preserves the pivotal product price exactly.

## Two routes below four thirds

Under either test below,

```math
M\le\mathrm{poly}(d)\sqrt t\,(T+R),\qquad M/a\le\mathrm{poly}(d)X^{6/5}.
```

Both permit working on just [the sparse residual graph](sampling.md#it-suffices-to-check-sparse-residual-incidences) of a small hard set after the earlier grouping and deletions. All distributions and circuit descriptions are fixed before evaluation.

1. **[Predicting one neighbor](sampling.md#a-condition-on-the-remaining-graph).** A random map $v$ sends each loser above some winner, and from a winner of degree $e$ reaches a word below some neighbor with probability at least $`\min(1,e/K)`$ for $`K\le\mathrm{poly}(d)t`$. Producing $`\overline{v(x)}`$ by positive gates has mean price $`P\le\mathrm{poly}(d)(T+R)`$. Then $`M\le\mathrm{poly}(d)(T+P+R+1+\sqrt{K(T+P)(R+1)})`$. Apply all lists to a sampled map, repair covered winners once and buy product separators for the remaining low degree. [A separate charge per list](signals.md#a-finer-charge-with-common-wires) can even give exponent one.
2. **[Ranking the residual pairs](coupling.md#a-sufficient-condition-and-a-necessary-obstruction).** Put $`q=\lceil t^{1/6}\rceil`$. Consider every distribution on exceptional edges whose conditional atoms have mass at most $`1/q`$ in both directions. For each such distribution suppose some positive test of price at most $`\mathrm{poly}(d)(T+R)`$ has positive mean winner-minus-loser gap $G$ with $`G^2\ge D/(\mathrm{poly}(d)t^{1/6})`$, where $D$ is its disagreement probability on **that coupling**. Sample a positive score ordering enough pairs. The unordered pairs can be oriented with outdegree below $q$. Two applications of bounded-degree separation per score level suffice. The [more general calculation](coupling.md#price-of-ranking-the-exceptional-pairs) also charges imperfect predictions.

The step requiring actual lists is [the two-word comparison (2)](signals.md#why-real-lists-allow-this-substitution). It accepts all exceptional pairs and rejects **every reversed pair**. A wire ordering a matching can fail the latter test. Degree estimates, matching counts and ordering of just the forward edges do not supply that guarantee.

## What must go wrong in a negative example

If the $`6/5`$ bound fails by more than every length polynomial, [one distribution (25)–(32)](coupling.md#testing-actual-lists-on-that-law) on the remaining edges must have all the following properties along a subsequence.

* Its conditional probabilities are at most $`1/q`$ both ways. Each individual list can witness only $`O(d^4/q)`$ of the mass after grouping.
* It satisfies the simultaneous inequality $`(M+1)G_+^2\le\mathrm{poly}(d)(S_0(P)+q^2(R+1))D`$ for every positive test $P$, using disagreement under this same law.
* The actual comparison accepts with probability one. Independent draws from the very same marginals have comparison acceptance smaller than $`t^{-1/6}`$ times every inverse length polynomial. Equation (29) gives a corresponding bound for maps allowed to make errors on losers.

The first missing implication is that real lists of low total price cannot sustain this behavior, or a construction doing so with small $R$. The simultaneous inequality alone gives no procedure to predict a neighbor. Describing an exceptional graph can itself be cheap. [Choices among ties](ties.md) on the retained antichain can be made at arbitrarily small additional weighted price.

## Comparison at both budgets

On [one tagged promise](diagonal.md#the-two-budgets-and-the-remaining-product), charge the actual one-NOT source of the total extension. Write $`M_0,a_0`$ for the original positive price and source charge, within constant factors of the new prices. For $`\theta=1/8,1/4`$ use $r$ of order $`(M_0/a_0)^\theta`$, $`t=2kr`$ with $k$ tag positions and reference price $`r\sqrt{a_0M_0}`$ up to length factors.

At a selectable subproblem of positive size of order $E$, require $c$ disjoint groups of lists each to cover a matching of complementary inputs at matched tags. The cost up to length factors is $`t\sqrt{a_0M_0}+cE`$. A single group may cover arbitrarily many matchings. At $`E=M_0`$ even one matching exceeds both budgets. At $`E=r\sqrt{a_0M_0}`$ a single changed list can carry the whole union at the reference budget. Its exact construction leaves an eligible product of price of order $`M_0`$ elsewhere on the same promise. [The block argument (15)–(16)](blocks.md#the-two-earlier-price-scales) also preserves an expensive product for more general scattered incidences with cheap maps inside each block.

The earlier abstract complete blocks leave only cheap products. These matching calculations use **prescribed subsets** of extrema and retain the source charge. They do not give a full-cube unit-gap construction. The diverging sequence needs the dense matching theorem through the earlier interval argument and only asserts a superpolynomial ratio of sizes.

[Sources, checks and replay](checks.md) separate the hand arguments, formal statements, bounded tests and priority question.
