# One input pair and the role of redesign

Here is an adverse test for [the identification criterion](pairs.md). One disjoint pair already suffices for an exponential cost if the replacement must retain the guard. A single gate change to that guard restores the width and preserves the entire answer.

## A genuine forced miss before and after the repair

Take the identity instance $`w=4,t=1`$ of [price (17)–(19)](../cr-common-wire/price.md) at `d0df0b59d09178c47b79b656cfde1475f31d56b6` on $17$ inputs $x$. Write its guard as $g$, continuation as $`H(x,z)`$, answer as $f$ and frozen high cofactor as $D$. The two size-two choices each have six prime rows and four prime columns. At their product there is just one query, inequality. Every product of membership probes contains a diagonal pair. Thus a single query misses and the miss is forced at width four. There are both low and high pivotal main supports.

On the graph ports with occupancy $P$ and conflict $Q$ as in [the two-bank construction](pairs.md), add independent bits $`a,b`$, and use one physical gate $`J=Q b`$. Form the new circuit

```math
z=\neg(g(x)\lor J),\qquad
F=P a\, H(x,z\lor J). \qquad (25)
```

Since $`(\neg(g\lor J))\lor J=(\neg g)\lor J`$, the full answer is $`Pa(f(x)\lor J D(x))`$. It is increasing before and after identifying $`b=a`$. Both wires of the pair are read only once before identification. The guard and entire source cost $`O(N)`$ on the bounded-degree graphs. A positive redesign costs $`O(N)`$ as well by the fixed-size positive circuit for $f$. Both settings of the complemented wire are necessary in (25) on independent orientations using the original pivots.

The frozen high producer, folding $`1\lor J`$, is $`PaD(x)`$. Before identification its supports never use $b$. Its language is the old one regardless of the orientation selected by the occupancy proof. Thus the new factors have one row each up to duplicates, the old matrices just duplicate contexts, and the old width-four choice with one forced miss works.

After identification every support contains $a$ and the guard on these supports is $`g(x)\lor Q`$. First consider a perfect matching on $`N=2j`$ vertices with an occupancy subtree for the first endpoint of each edge and another for the second endpoints. At the first subtree the matrix contains the disjointness test for two subsets of $`[j]`$, by fixing the exterior $x$-proof to a low one and varying the other endpoints. Each row $S$ has the private entry $`[j]\setminus S`$ against every strictly smaller row and likewise for columns. The other $x$-proofs give only duplicates or empty columns. Hence there are $`2^j`$ prime rows and columns there.

For the stronger statement take the [degree-four graphs](price.md) with $`\sigma\ge N/80`$. Retain the new guard but allow **any** positive producer with the default support rule agreeing with $F$ below the guard. At every maximal independent orientation, take a fixed low pivotal $x$ and set $`a=1`$. This input is true with guard zero. Any enabled proof has low true support, so it uses $a$ and the whole orientation. Group the [balanced incidences](lift.md#applying-the-proof-cut) by rectangle and by whether $a$ occurs inside. Every splice contains $a$ and is low. Thus it is conflict-free. The cut argument gives $`2R\ge(17/16)^{N/80}`$ for the sum of rectangle counts. This lower bound allows arbitrary repetition and any number of missed joins. It even suffices to cover the indicated true inputs with proofs whose supports are true and have low guard.

**Changing the guard.** Delete the OR with $J$ at the input of the NOT. Keep $`z\lor J`$ in the continuation. The same identity proves equality on every input. Now the default language is again the original one, so width four and the single forced miss return, with one fewer binary gate. This refutes a fixed-guard proof of identification stability. It does not refute stability with full redesign. [Checks](onepair.py) recompute the profiles for the matchings on four, six and eight vertices and compare the entire count lists before identification and after the guard change.

## Exactly one versus at most one

Equations (12) and (22) constrain reductions even when an actual miss is required. For a converse based on the existence of positive circuits, allowing zero misses avoids a degeneracy. For example, let the entire answer be the AND of all raw inputs. Every accepted support must be the full set. If even one is accepted, its guard is low at the top and therefore constantly low. Otherwise all the matrices are empty. In either case all grid tests pass. Thus a literal obligation to output an actual missed query for **every** function on its given inputs is impossible. This observation alone says little about difficult inputs.

In fact if a nonconstant increasing answer $h$ on $m$ bits has a true word omitting $17$ positions $I$, an available positive implementation can be padded with one forced miss at width four, without changing the input set. Let $M$ be the conjunction of all bits outside $I$. Then $`M\le h`$ by order. On the $17$ positions use the high producer $D$ and guard $g$ of the identity instance just used. Give the new circuit the form

```math
h_{\mathrm{pos}}\lor\big(M D\land\neg g\big).
```

Here $`h_{\mathrm{pos}}`$ is the OR over all $`S\subseteq I`$ of the monomial on $S$ times a separate copy of the positive circuit for $h$ with $I$ set to the indicator of $S$. This equals $h$ by monotonicity, including equality by choosing the actual pattern. The cost is $`O(2^{17}(B_0(h)+17)+m)`$, including the fixed instance. Keep the indicated OR in the supplied DAG. In each such branch all proof supports have the same pattern on $I$. Internal choices on other labels have no effect on the guard. Above the branches there are only ORs up to the output and a single outside context per OR, so width one suffices there. The added $`M D`$ branch keeps the identity matrices, as $M$ contributes no labels in $I$. It forces the one miss at the stipulated cap. This deliberately redundant branch gives a syntactic converse only.

If no true word omits $17$ positions, enumerating all true words and ORing their monomials already costs $`O((m+1)^{17})`$. Constants are free. Thus the distinction cannot hide a superpolynomial positive cost on the exceptional functions.
