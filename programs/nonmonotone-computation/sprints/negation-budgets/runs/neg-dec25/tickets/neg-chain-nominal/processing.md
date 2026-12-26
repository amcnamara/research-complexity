# How many edges must the preprocessing see?

## From nominal nullity to one weight interval

Let $`n\ge6`$, $`m=\lfloor n/2\rfloor`$, $`h=n-m`$. Allow an arbitrary monotone map $F$ to $q$ bits on [nominal inputs](projection.md#model) of any span $D$. Assume

* the output weight always lies in a single interval of span $W$ on this promise, and
* the source decision (PM or EVEN) is a function of $F$ alone on the promise.

The decoder may be arbitrary. For example it can decide PM on the output interpreted as an adjacency matrix. We allow positive preprocessing gates with fan-out and sharing, extending the [raw projection model](reverse.md).

Then $`W\ge1`$. Put $`t=\lceil h/W\rceil`$. The following conditions are necessary.

1. If each output is given by a positive disjunctive normal form (DNF), the number of **distinct conjunctions** across all the outputs is at least
```math
(h)_t=h(h-1)\cdots(h-t+1)=h!/(h-t)! .
```
2. If each output depends on at most $L$ input positions, then
```math
q\binom{L}{t}\ \ge\ (h)_t .
```
3. With binary AND and OR gates, some path has at least $`\lceil\log_2 t\rceil`$ AND gates. The second bound also applies with $`L=2^d`$ for total preprocessing depth $d$.

The DNF bound counts a conjunction only once even if used in arbitrarily many outputs. The support bound only needs controlling dependencies on a **fixed** exterior square. The inequalities persist for one fixed $F$ decoded by a randomized procedure whose pointwise success is strictly above one half. Two different answers cannot share the same vector in that case.

### Proof by matching the exterior

Fix a complete block and take its edges alone as $B$. For each permutation $`\pi`$ of the $h$ remaining columns let $`X_\pi`$ add its perfect matching to $B$. Write $`X_\pi-e`$ for deletion of an exterior matching edge. All these graphs have nullity $`(m-1)^2`$. Both decisions pass on $`X_\pi`$ and fail after **any** such deletion.

By monotonicity the number of positions of $F$ changing from $B$ to $`X_\pi`$ is at most $W$. For each exterior edge $e$ in this matching some output drops upon its deletion. Each such output must be among those changed positions. Thus $`W=0`$ is impossible. For each permutation at least one output drops on deletion of any one of a set of at least $t$ different matching edges.

In a positive DNF for this output, **every** conjunction true on $`X_\pi`$ must include those edges. Any fixed conjunction true on such a graph with at least $t$ exterior edges is true on at most $`(h-t)!`$ of the $`h!`$ permutations. Counting covers proves the first inequality.

For the second, the influential edges must be among the positions read by that output. Any one of its at most $`\binom{L}{t}`$ subsets of size $t$ can be part of at most $`(h-t)!`$ exterior matchings. Count over all $q$ positions. For the third, follow one true child at each OR and both children at each AND in a true output computation, duplicating gates when necessary. If every path sees at most $b$ ANDs this gives a certificate with at most $`2^b`$ inputs. All influential edges are required. A full binary computation of depth $d$ similarly uses at most $`2^d`$ distinct inputs.

### Consequence at growing spans

For $`1\le W=O(\log n)`$, $`t=\Omega(n/\log n)`$. The DNF count is $`2^{\Omega(n)}`$. For $`q=n^{O(1)}`$ some output must read $`\Omega(n^2/W)`$ positions. Indeed the geometric mean of the largest $t$ integers up to $h$ is at least $`(h!)^{1/h}\ge h/\mathrm e`$, and $`\binom{L}{t}\le(\mathrm eL/t)^t`$. Therefore

```math
L\ \ge\ \frac{ht}{\mathrm e^2 q^{1/t}} .
```

In this regime binary depth is at least $`2\log_2 n-\log_2 W-O(1)`$. This includes any polynomial-side target. A global circuit of greater depth could satisfy all these conditions. In particular the DNF estimate does not count gates after arbitrary factoring.

The witness test itself explains that limitation. For $`1\le W\le h`$, split the exterior rows into $W$ groups of size at most $t$. For each group take the AND of the row nonemptiness tests on exterior columns. This uses $`O(h^2)`$ gates and at most $ht$ positions per output. The AND of the answers separates every displayed matching from every single-edge deletion. To express the same distinction on the displayed inputs one can also use at most $`W(h)_t`$ conjunctions by listing the injections separately for each group. Neither test certifies a matching on general inputs. The bounds require the decoder to see only $F$, so they cannot be applied to a combiner also seeing the original graph. For many raw queries with such a combiner use the [elimination bound](reverse.md#consequence-for-many-fixed-calls) instead.

## From weight to nullity for EVEN

The [widening proof](even.md) allows more than literal projections in this direction. Each target position may be **any conjunction** of uncomplemented source bits or a constant, including conjunctions shared across positions. Keep the same source range, require the actual target EVEN answer and measure the same nullity span.

Indeed the activated column sets $F$ now preserve intersections, and $`F(X\cup Y)`$ contains $`F(X)\cup F(Y)`$. Apply the rank identity to the two sets $`F(X),F(Y)`$ themselves. Their intersection is the actual image of $`X\cap Y`$. Replacing their union by the possibly larger actual image of $`X\cup Y`$ can only raise nullity. Thus the non-strict and strict inequalities used throughout the proof still hold, giving $`W\ge D+\lfloor D/3\rfloor`$. This conclusion extends to conjunctions activating the columns of a fixed-vector span test. An OR gate can destroy intersection preservation, so this proof supplies no corresponding bound for arbitrary positive preprocessing.
