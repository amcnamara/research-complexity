# How much support must remain above a single point?

**Candidate for [SLACK](../../../../../../OBLIGATIONS.md).** Keep the quantitative test for a specified pair. Retire the inference that a polynomial lift of the added term must supply even two useful rows on some restriction losing logarithmically many bits. An inexpensive common addition can spoil every such choice while the difference stays fixed.

## What a small positive lift would force

Let $`C_n`$ be the hull of binary singles and unordered pair products, $`C_n+Q=R`$ with any nonempty polytope $Q$, and give $R$ a lift with $b$ inequalities and free equations. For integer $`1\le h\le |A|`$ give singles in $A$ price $2h-1$ and pairs inside $A$ price $-2$, others zero. Write $`w_{A,h}`$ for this row and $`L=\log_2(b+2)`$. The defect of $q\in Q$ is the excess of the support of $Q$ above its score at $q$.

Choose $`1\le h\le n/(256L)`$. For **any** fixed nonempty finite list $\mathcal M$ of points of $Q$, uniform $A$ of size $`\lfloor n/2\rfloor`$ satisfies

```math
\Pr\left\{\min_{q\in\mathcal M}\big(h_Q(w_{A,h})-w_{A,h}\cdot q\big)
       \le\frac{hn}{256L}\right\}
\le |\mathcal M|(n+1)2^{-n(1-H_2(1/8))},
```

where $`H_2`$ is binary entropy in bits. For polynomial $b$ the unit-gap test $h=1$ forces defect $`\Omega(n/\log n)`$ on all but an exponentially small fraction of rows, even for subexponential lists. Taking $`h=\lfloor n/(256L)\rfloor`$ raises the absolute scale to at least order $`n^2/\log^2 n`$. Row coefficients and the slack gap must be priced together. The theorem also applies at the end of a common chain of exact exposed faces and projections with $n$ counting surviving labels. It requires no lift for $Q$.

* [Defect bound](defect.md) fixes one lifted column per word and point, pads only the low-error rows, groups $h$ shattered positions at a time and applies shifted unique disjointness. It gives shattering, exceptional-set, truncated-mean and information bounds. One row with arbitrarily high error cannot hide the rest.
* [Controls](controls.md) realize the same $`hn/\log n`$ scale with a polynomial nonnegative rank **for one table**. That table does not describe all points of a lift. Independent matching switches can contain every target column and change the row support. A joint invertible XOR coordinate change preserves the scores.
* [Finite signed corrections](mixtures.md) give a transfer even if $`h_Q-h_T`$ alone admits a shallow signed approximation for another arbitrary polytope $T$. On a common translated slice with terminal price dimension $d$, scale $P\gt d$ and error $e$, normalized tolerance $D$ transfers from $T$ to $Q$ at $`(PD+2e)/(P-d)`$. The argument uses integer mixtures and preserves simultaneous ties. Actual exposed faces require the separate exact statement. A thin folded polygon has tiny normalized defect on every row and no common maximizer, while still requiring nearly linear maximum depth on the same price box.

## Why small negative lifts do not give the missing premise

[Sampled triples](triples.md) give the sharp obstruction. Fix $`k=O(\log n)`$ and any threshold $D\ge0$ of polynomial bit length. One nonuniform polynomial-size rational addition $Z$ works simultaneously after **every** chain sending $`C_n`$ to $`C_m`$ with $m\ge n-k$, even with real maps chosen last. Take the corresponding image of $Z$, add any other summand and optionally remove supports within the stated line and error budgets. For each remaining point at most **one** row across all pairs $A,h$ has defect at most $D$. The best success probability with a list of $J$ points equals the total mass of the $J$ heaviest rows for **any** row law.

This uses $`O(2^{3k}n^3)`$ sampled triples of words. Their differences supply polygons on which a nonnegative combination of two alleged good prices would have too much curvature for the two endpoint defects to be small. With $p=n$ fold parameter, polynomially many polynomial-size signed removals of maximum depth $`o(n/\log n)`$ meet the line budget. The threshold enters the coefficient bits. Selection uses advice, and testing a particular sample against all real maps remains open.

For deterministic printing, [sparse directions](masks.md) and [the endpoint proof](protection.md) permit at most $`2^{O(n^{1/2+\epsilon})}`$ good rows at a fixed $h$ for any fixed $0\lt\epsilon\lt1/2$, or $`2^{O(n^\epsilon)}`$ for coordinate selectors. The degree of the polynomial lift depends on $\epsilon$ and the deletion cap. A [weighted register](escape.md) actually leaves a smaller block entirely good for that construction. This distinction matters when changing the order of selection and evaluation.

Add either construction to both sides of any identity. The difference is unchanged. On the matching control even the two enlarged lifts are cheap. A redesign could remove the entire common term. The proof gives no cost for that operation in a model allowing arbitrary polynomial lifts as removals. No conclusion about unrestricted virtual formulations follows.

## Attribution, review and decision

* [FACE](../face-transfer/count.md) supplied the fixed-tolerance row padding and shattering argument. The explicit growing-shift estimate uses Braun and Pokutta, Theorem 4.4, with a separate order-only derivation from Braun, Fiorini, Pokutta and Steurer in [the proof](defect.md#proof). [Source coverage](controls.md#checks-and-provenance) records the partial citation index and edition limits. Priority is open.
* Count the [supervisor's register](../../reports/2026-12-29-192116-depth.md), [FACE's sampled lists](../vary-selector/samples.md), [RED's surviving planes](../aligned-addition/planes.md) and [the earlier fold](../deep-summand/depth.md) once each. Here the key change is to test **both endpoints specified after selection**, with one common point and a quantitative amplitude. The independent review of the earlier depth example does not cover these deductions.
* Author checks comprise five exact Python replays and 15 Lean lemmas in [Defect](Defect.lean), [Chord](Chord.lean), [Mixtures](Mixtures.lean) and [Triples](Triples.lean), using only `propext`, `Classical.choice` and `Quot.sound` where needed. Each proof note gives commands and coverage. The lift, counting and geometric arguments as a whole remain human proofs.
* **Next decision for SLACK and BRIDGE.** Test the converse only with a costed restriction on common additions or a representation-independent way to discount them. A useful first falsification test would allow deleting an arbitrary polynomial-lift common factor exactly, then ask for the least achievable defect on a prescribed spread of rows. The sampled example by itself supplies no obstruction after this deletion. For independent review, test the equality-pattern count and endpoint margin first.
