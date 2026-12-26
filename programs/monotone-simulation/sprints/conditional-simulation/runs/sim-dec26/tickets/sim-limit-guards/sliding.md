# Prescribing the negative draws

Use the [pair model and notation](pairs.md) with $`k=\lceil v/2\rceil`$. A positive band premise at width $`1\le d\le n`$ means that for every interval of at most $d$ weights in $`[0,n]`$ a positive circuit answers HC exactly there, with one polynomial size bound. This is a structural hypothesis. Ordinary polynomial size alone gives it for $d=1$ by replacing each complement at weight $i$ by the threshold for $i$ ones among the other inputs, and computing both polarities of every gate by De Morgan duality.

**Converse.** Given the positive band premise, for every adjacent fraction $`0\le p\le1`$ one gets an input-independent law of polynomial mean size with full-cube pointwise signed advantage $`\Omega(d/n)`$. Every draw is positive or a bare negated AND of two distinct edges. Conditional on a negative draw the pairs have exactly the prescribed mixture of uniform adjacent and uniform disjoint pairs. No unused NOTs are needed. This includes either pure orbit.

## Proof by counting partners

In one orbit, for edge $e$ let $`P_e`$ be all partners in that orbit, $`m=|P_e|`$, and $r$ the number in any $k$-clique containing $e$. They depend only on the orbit.

| Orbit | $m$ | $r$ |
|---|---|---|
| Adjacent | $`2(v-2)`$ | $`2(k-2)`$ |
| Disjoint | $`\binom{v-2}2`$ | $`\binom{k-2}2`$ |

Set $`z^s_e=x_e\land[\sum_{f\in P_e}x_f\ge s]`$, $`1\le s\le m`$. These maps are positive, with $`O(nm^2)`$ gates per map by prefix counting. They only delete edges, and for $`s\le r`$ they keep every edge of every present $k$-clique. Hence $`f(z^s)=f(x)`$ there. Summation over thresholds gives

```math
\sum_{s=1}^m |z^s|=\sum_e\sum_{f\in P_e} x_e x_f. \qquad (4)
```

Take all $nm$ bare negative votes on the right, one per ordered pair, complementing the product. For each $`s\gt r`$ take the $n$ positive bits of $`z^s`$. For $`s\le r`$ take instead the [sliding list](../sim-limit-padding/votes.md#the-literal-criterion-on-a-single-fixed-target) on $`z^s`$. Explicitly for $`0\le i\lt n+d`$ take a positive answer clipped to zero below $`[i-d+1,i]\cap[0,n]`$ and one above, using positive weight tests. At weight $w$ there are $w$ automatic ones and $d$ appearances of the exact answer. Thus the list on each such $s$ has $`|z^s|+df(x)`$ ones.

Equation (4) cancels the transformed weights exactly. The total number of ones is $`nm+rd f(x)`$ among $`2nm+rd`$ votes. Uniform choice gives advantage $`rd/(2nm+rd)`$. This is $`\Omega(d/n)`$ in either orbit since $`r/m`$ tends to $`1/2`$ or $`1/4`$. Each unordered pair occurs twice. To prescribe $p$, weight the two **normalized** laws proportionally to $`p(2+dr/(nm))`$ and $`(1-p)(2+dr/(nm))`$, respectively, using each orbit's own parameters. This undoes the differing conditional normalizations of the negative draws. The advantage is at least the smaller of the two. All gates, including substitutions into band circuits, are polynomial with one common degree.

The same count works for a prescribed orbit of any nonempty AND pattern on at most $b$ vertices for constant $b$. Root one of its edges, require its image to be $e$, and index by all injections of the vertices with this requirement. Use the AND of all edges for each injection in place of the pair product in (4), thresholding the row of products to obtain $`z^s_e`$. For a pattern on $a$ vertices the row size and the safe count are $`2(v-2)_{a-2}`$ and $`2(k-2)_{a-2}`$ with falling factorials. The ratio is bounded below uniformly in $`2\le a\le b`$ for large $v$. Uniform injections give the uniform orbit regardless of automorphisms. Mixtures can again be prescribed. Conversely each such bounded pattern costs only $`\binom b2`$ literal complements by De Morgan, so [literal averaging](../sim-limit-padding/votes.md) gives width $`1+\Omega(\gamma n)`$ up to integer rounding for pointwise advantage $`\gamma`$.

## A sufficient condition without enumerating the orbit

More generally, prescribe a finite distribution over positive guards $g$ together with a uniform distinguished edge $e$ such that $`g(x)\le x_e`$. Suppose for every $k$-clique edge set $K$ and every $`e\in K`$,

```math
\Pr[g(1_K)=1\mid e]\ \ge\ \alpha\gt0.
```

Take $`\alpha`$ constant, with polynomial mean guard size. This suffices for the same reverse implication even if listing the conditional support is expensive.

Independently of the input sample $m$ guards per edge from its conditional law. Use $`m=\lceil 8\ln(4n)/\alpha\rceil`$ and $`r=\lfloor\alpha m/2\rfloor`$. Apply the preceding construction thresholding the rows of sampled guard values, with one bare negative vote per entry. Now the right of (4) is the sum of those entries. The law is the experiment of sampling the table then picking one list position uniformly. Its negative draws have the prescribed law exactly. A draw can pay for the entire table, whose expected cost is $nm$ times the prescribed mean, plus polynomial counting and one band circuit.

For a fixed yes word choose one witnessing $K$ in the proof. By monotonicity and the multiplicative Chernoff lower tail each edge of $K$ misses count $r$ with probability at most $`\exp(-\alpha m/8)`$. With probability at least $`3/4`$ all its edges survive through all the first $r$ thresholds. Every transformed graph is a subgraph, so no words always have exactly $nm$ ones. Yes words have at least $nm$ in every case and at least $`nm+rd`$ on success. Signed advantage is therefore at least $`rd/(2(2nm+rd))`$. This needs pointwise success over the external experiment. It makes no assertion that one small table preserves every witness.

The distinguished-edge condition is sufficient for producing votes. It alone gives no forward conversion from a supplied law with arbitrary internal guards.

## Scope and replay

For the pair orbits, positive bands and guarded laws are thus equivalent up to constants at logarithmic width and at widths tending to infinity, interpreted at all sufficiently large native lengths. In the growing case the corresponding requirement is $`\gamma n\to\infty`$. Combine [the forward direction](pairs.md) with the proof here. With the additional ordinary polynomial size hypothesis on HC this is also equivalent to the corresponding [universal middle band premise](../sim-limit-padding/layers.md#consequences-with-one-size-degree) by the fixed-target transfer at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`. This does not establish any of the growing-width existence hypotheses.

[Sliding.lean](Sliding.lean) checks the finite sum identity, the margin inequality and witness preservation from the two set inclusions in the [pinned Lean environment](pairs.md#checks). Printed axioms are within propext, Classical.choice and Quot.sound. [sliding.py](sliding.py) checks 123,816 partner counts and sums through 13 vertices and 261,456 clipping and margin cases through 32 vertices. It uses prescribed vertex sets, counts and bits only. The structural and concentration arguments are hand proofs.
