# How many rooted competitors fit in one search?

Use [the integer partition calculation](pool.md#a-minimum-over-partitions), in particular (1) and (2). The bank can be fixed before any input arrives. Ties, absent slots and multiple roots in one component are allowed.

## A mass condition for unbounded competition

For a given word let $D$ be a set of at most $k$ components maximizing the sum of their $`z_C`$. Suppose **some** such set contains a component with $`e_C=1`$ and, for $`h=|D|`$, satisfies

```math
                   h!\prod_{C\in D}\frac{s_C}{N}\ \ge\ P^{-\beta}.
                   \qquad (3)
```

A zero-score failure can be included if fewer than $k$ components have positive score. A competitor tied with the failure can be omitted. Choose once and for all $`M=\lceil 3P^{1+\beta}\rceil`$ tuples with independently uniform possible roots. On this word, the first $h$ slots of a trial meet all of $D$ with probability given by the left side of (3). The $`h!`$ orderings are disjoint since these components are distinct. Other slots cannot improve on the optimum and cannot hurt. For a fixed witness set per word the probability of missing it is at most $`\exp(-3P)`$. There are at most $`2^P`$ raw words, even for a graph derived from logical permissions by the raw normalization. Thus a single deterministic bank hits all required sets. This is an existence argument for nonuniform circuits. No sampled failure is charged to the error tolerance.

By (1), on every word satisfying (3) this bank has a maximizing tuple which earns the premium. All feasible words pass. Taking $`0\lt\kappa\le 1/4`$, $`k\le\kappa\ell`$, $`0\le\beta\le2`$, the physical size with the pair and final answer is

```math
 O\left(P^{5+\beta+\kappa}+P^{3+\beta+\kappa\log_2 3}\right)
 \subseteq O(P^{29/4}).
```

More generally any fixed cap exponent strictly above both displayed exponents and $`7/2`$ suffices. No exponent depends on $w$. At eight this is $`o(P^8/L)`$. One bank at $`w=\lfloor\sqrt{\ell}\rfloor`$ or $`w=\lfloor\ell\rfloor`$ respectively achieves the upper midpoint or endpoint on this class at every sufficiently large order. For example, if each winner has at least $`\delta N/h`$ nodes for fixed $`\delta\gt0`$, the left side of (3) is at least $`(\delta/e)^h`$ by the factorial bound. One can take $`k=\Theta(\ell)`$ with sufficiently small coefficient. With masses at least $`N/(h\ell^a)`$ for fixed $`a\gt0`$, one can still take $`k=\Theta(\ell/L)`$. These are sufficient conditions. When many competitors are small, the required simultaneous hits can be much rarer.

One can include a fixed number of banks, including enumeration of all triples for the [original three-root criterion](../../reports/2026-12-29-043129-hour-five.md#three-component-scores-with-one-selector), with the same bounds. For growing $k$, including every power of two through $`\ell/4`$ at one width costs an extra factor $`O(1+L)`$ in size and at most $`\log_2(1+L)+O(1)`$ extra NOTs. This gives a smaller unbounded saving $`L-\log_2(1+L)-O(1)`$ at the largest width. Holding $k$ fixed and enumerating all tuples has price $`O(P^{4+k})`$, covered with slack only at cap exponents strictly above $`4+k`$ by this estimate.

## Absorb any number in a positive union

There is a separate deterministic application. Let $H$ be **any** union of components computed positively in absences, at cost $`O(P^3)`$. Use one slot for all of $H$ and one for a varying single root. All $N$ choices together cost $`O(P^5)`$. For a root in $H$ or an absent root, the baseline is exactly $`f_0(H)`$, using the notation $`f_h`$ also for a union. For a root in $`C\not\subseteq H`$ it is $`f_0(H)+z_C`$, since a merged block cannot cost less. The premium version costs at least one more in that last case if $`e_C=1`$, by the spare unit in *both* budgets of the block containing $C$. Thus it suffices that a desired component lie outside $H$ and all strictly larger scores lie inside. This absorbs even a large excess or size imbalance within $H$. Only the usual comparison of two maxima is used.

For example place a mark for every true flag $`[r_a\ge j]`$, $`j\ge3`$, rooted at all the incident nodes of $a$. Take $H$ to be all components where two different marks have intersecting radius-$`w-1`$ neighborhoods in the equation graph. Reachability in the component and bounded-radius reachability are positive. With bounded degree and $`w\le\ell`$, the claimed cubic price follows by propagating all starts and testing all pairs of marks against all nodes. Outside $H$, if $`s_C\ge w`$, each mark occupies at least $w$ nodes by connectedness, so $`s_C\ge w c_C`$. An uncovered failed component with disjoint neighborhoods faces no competition from any component with $`s_C\lt w c_C`$ and positive score. The argument permits further competitors in $H$ as well. It leaves an important difficulty when **other sparse components also have high score**.

The partition argument does not compute the sum over an arbitrary unknown partition of the entire equation graph at this price. In particular a single slot naming all nodes gives the minimum of two totals, which can greatly exceed the sum of the minima. This is the first failure of that particular simplification.
