# Moderate deviations hidden inside one component

[The forest estimate](forest.md) requires a tail for $Y$, the independence number on the components containing cycles plus a correction for the totals left to the detached forest. Here is a separate obstruction to supplying that tail from a moderate deviation principle for component counts. All statements concern the original simple random graph with missing edges treated as present, and $`x=\sqrt{s_0L}`$ as in [the shift test](shift.md).

## Observation and conclusion

Disclose jointly all the following data.

* Give every component's vertex labels and edge count, including all isolated vertices. Hence the entire size and excess lists are known.
* Give every labelled degree, the entire labelled 2-core, and the entire graph outside a largest component. Use a fixed tie rule. The 2-core is what remains after repeatedly pruning vertices of degree below two.

At each fixed count $`|s-s_0|\le3x`$, or at the specified binomial bias, the following holds for either the independence number $W$ or the score $Y$. For each fixed $`t\gt0`$ there is a constant $`C_t`$ such that **every** real predictor $f$ of the observation satisfies

```math
\Pr\big[|W-f|\ge t x\big]\ \ge\ e^{-C_t L}
\qquad (1)
```

eventually, and likewise for $Y$. The lower bound also holds conditionally for a set of observations of probability tending to one, adjusting the constant. At fixed count the expected conditional variance of either statistic is at least a constant times $w$. Thus even this enlarged observation cannot furnish an exponentially equivalent replacement at speed $L$, which would require the negative log error divided by $L$ to diverge at each positive tolerance.

Moreover, for a set of observations of probability tending to one, **both** rejection and acceptance have conditional probability at least $`e^{-C L}`$ for an absolute $C$. This does not say that the constant is smaller than one quarter. It precludes determining the event with superexponentially small error at this speed. A one-sided comparison with a sufficiently good finite constant could still work.

## A hidden bit preserving every labelled degree

An attached tree on six ordered labels $`(r,a,b,c,d,e)`$ has one external edge from $r$ to a fixed outside vertex. Consider two possible internal edge sets

```math
T_0=\{ra,rb,rc,ad,be\},
\qquad
T_1=\{ra,rc,rd,ab,be\}.
```

Both have the same labelled degree vector $`(3,2,2,1,1,1)`$ before the attachment. Both are pruned entirely in the 2-core calculation, and the name of the outside neighbor never changes.

The first has a perfect matching $`rc,ad,be`$, so its independence number is three, attained by $`\{c,d,e\}`$. The second has the disjoint edges $`ra,be`$, so the upper bound is four, attained by $`\{a,c,d,e\}`$. Both attaining sets avoid $r$. Thus either choice adds its full value to **any** exterior optimum, even when the outside neighbor is selected. Many choices add independently in the deterministic identity, including when multiple roots attach to one vertex.

## Linearly many independent choices

At fixed count partition vertices in label order into $A$ of size $`a=\lfloor 9w/10\rfloor`$ and its complement $B$. Reveal the induced graph on $A$. With probability tending to one the following hold simultaneously.

1. Its number of edges is $`(0.81+o(1))s`$. This follows by the hypergeometric variance bound. In particular it exceeds $`0.94w`$ by [the degree margin](forest.md#1-slope-at-the-actual-center). There remain $`\Theta(w)`$ edges to place.
2. Some component $J$ in $A$ has more than $`w/2`$ vertices. To see this, expose in a uniform order on $A$ a binomial graph at probability $`2/a`$ first, using an independent binomial count of mean $`a-1`$. With high probability this count fits the revealed count. The giant fraction of the binomial graph tends to the positive solution $`\xi`$ of $`1-\xi=e^{-2\xi}`$, which exceeds $`3/5`$ by substitution. Use, for example, [Puhalskii, v1, Theorem 2.2(2)](https://arxiv.org/pdf/math/0402183v1#page=9) at that **fixed** parameter. The component can only grow. Conditional on the revealed count the order coupling produces the required uniform law on $A$.

Let $M$ count six-subsets of $B$ having, in increasing order, one of the two displayed internal trees, with just one external edge going from the first vertex to a vertex of $J$. Conditional on a good graph on $A$, the remaining edges are uniform without replacement. For one proposed six-set and one target in $J$, a given pattern needs six specified edges present and all other edges incident with the six-set absent. The sampling population is $`\Theta(w^2)`$, there are $`\Theta(w)`$ draws, and the specification forbids $`O(w)`$ other edges. Thus the probability is at least $`c w^{-6}`$ for an absolute positive $c$. Indeed the six-edge inclusion ratio has that order, and conditional on inclusion each further draw avoids all forbidden edges with probability at least $`1-O(1/w)`$ given earlier avoidance. Summing over targets and six-sets gives $`\mathbb E[M\mid G[A]]\ge c' w`$.

Each counted set is an entire component in the graph induced on $B$. A single internal edge change joins, splits, or modifies at most a constant number of such components. A change of a crossing edge affects only one component. So an exchange changes $M$ by an absolute constant. Bounded differences for the remaining uniform sample, as in the [fixed-count argument](forest.md#4-why-the-window-is-enough), show $`M\ge\eta w`$ with probability tending to one for a fixed $`\eta\gt0`$.

Reveal the identities of all these sets, and every edge except their internal patterns. Call the resulting data $D$. Each independent switch preserves the partition of $B$ into components, the identities qualifying, the total edge count, all crossings and the graph on $A$. Therefore the fiber has exactly $`2^M`$ equiprobable configurations. The full component containing $J$ is the unique giant. It contains a cycle with high probability by the [large-tree bound](forest.md#4-why-the-window-is-enough). This fact itself is invariant under all switches. Every listed observation is now fixed by $D$. On failure of the size or cycle conditions we can reveal everything.

On the good data there are deterministic offsets $`c_D,c'_D`$ such that

```math
(W,Y)\mid D\ \stackrel{\rm law}{=}\ (c_D+Z,c'_D+Z),
\qquad Z\sim{\rm Bin}(M,1/2).
\qquad (2)
```

For $Y$ only the independence number inside that giant varies. In particular no attached shape changes the totals of the detached forest. All constants above are uniform through the count window. For the shifted product law first reveal $S$ and condition on it. The window has probability tending to one by [the binomial cost](shift.md#fixed-count-criterion).

## A quantitative error

Given $D$, take the two binomial points at distance $`\lceil t x\rceil+1`$ on opposite sides of the rounded center. For large $w$ these are interior since $`M\ge\eta w`$. Each has mass at least $`\exp(-C_t L)`$ by Stirling, since $`x^2/M=O(L)`$ and $`\ln M=o(L)`$. At least one point misses any single forecast by $`t x`$ or more. This proves (1) for each good $D$. For the variance claim use the conditional variance $`M/4`$ in (2) and then the law of total variance.

To handle the sign relative to $k$, the conditional mean $`c_D+M/2`$ lies within $`5x`$ of $k$ with probability tending to one. At fixed count this follows from $`|m_s-k|\le3x+1`$ and $`\mathrm{Var}(\mathbb E[W\mid D])\le\mathrm{Var}(W)=O(w)`$, using the bounded-difference argument. The binomial case follows by conditioning on $S$. Taking the two points just used with $`t=6`$ reaches both sides, including the strict loser threshold. Passing from good $D$ to the coarser observation costs at most a factor two on a set of probability tending to one. Indeed the conditional probability of good $D$ given the observation is at least one half there, by averaging the failure probability.

[Pendant.lean](Pendant.lean) checks degree equality at all six labels, feasibility and optimality for either status of the outside neighbor and the two-endpoint forecast inequality. The four declarations passed with at most `propext`, `Classical.choice` and `Quot.sound` at trust zero. Existence of linearly many choices, the law of the conditional fiber and the moderate-deviation comparison are hand arguments. Run from this directory with [the pinned setup](shift.md#checks).

```sh
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Pendant.lean")
```
