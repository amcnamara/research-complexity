# Many common gates and high rank on the same segment

ADVERSARY · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author consequence of [the single path test](paths.md) at `9cbd81c137b24889981069e0e4bd7083b73a942f`.

Write $D=D_n$. Fix the tie center $c$ from the local test, any two opposite fixing centers and the strict sets $`S_0,S_1`$ of their physical comparisons. Mark any set $B$ of gates. Suppose

```math
 M\le n^{A+o(1)},\qquad A\ge 2,\qquad |B|\le\lambda D,\qquad
 0\lt\eta,\qquad \lambda+(A-1)\eta\lt 1.
```

The following applies, in particular, to $`B=S_0\cup S_1`$ when the size condition holds. It can also exclude any further designated comparisons that fit the same budget. Fix any sufficiently small neighborhood of $c$. There is an ordered list of $T$ genuine prices there, all with the same scalar value and the same unique winning word, with

```math
 \log_2 T\ \ge\ \big(1-\lambda-(A-1)\eta-o(1)\big)D\log_2 n. \qquad (15)
```

For **every** earlier and later pair, the gates outside $B$ with strictly opposite signs have rank greater than $`\eta D`$ on the earlier execution. This is rank on the slice of [the local test](paths.md#local-test-with-free-pair-prices). All counted gates tie at $c$. Every segment between listed prices stays on the strict winning side.

Moreover if $`M\le C D\log_2 n`$ for a constant $C$, a single such pair has $`\Omega_{C,\lambda,\eta}(D\log n)`$ strict oppositions outside $B$, taking $A=2$. For instance if the fixing sets have size $`o(D)`$ one can demand rank $`(1-\varepsilon)D`$ and this many changed common gates on the very same segment, for every fixed $`0\lt\varepsilon\lt1`$. This conditional statement does not presume a graph of that cost exists.

## Proof

Keep one generic inward probe for each bin table as in [the counting rule](paths.md#a-counting-rule-for-actual-changes). Choose it inside a comparison cell incident to its boundary price, so its resolution extends to that price. Permanent zero rows can always choose the slot required by the reference. In particular **any** one of these probes can serve as the common start in (10).

Choose a first probe and discard all tables with reversal rank at most $`\lfloor\eta D\rfloor`$ modulo the span of the start rows in $B$. The free space is chosen afresh for this start and remains the same for all its tests. The removed tables include the selected one. By (11) and (12) their log count is at most

```math
  \big(\lambda+(A-1)\eta+o(1)\big)D\log_2 n.
```

Repeat on the remaining tables. There were $`2^{(1-o(1))D\log_2 n}`$ to start. This gives (15) and the directed rank bound, since rank modulo the discarded span is no greater than rank of the remaining reversed rows. Take the same sufficiently small scaling for every price as in the path result.

Let $j$ be the largest opposition count outside $B$ on a listed pair. By [Alon, Theorem 1.1(ii) and Proposition 1.2](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2),

```math
 T\ \le\ \sum_{l=0}^j 2^l\binom Ml. \qquad (16)
```

Indeed each coordinate contributes a complete bipartite graph between the prices with positive and negative signs there. Every pair is covered at least once by its rank, and at most $j$ times. Equivalently apply $`\prod_{r=1}^j(1-s/r)`$ entrywise to the opposition count matrix $s$. This gives the identity. A product of the opposition indicators for $l$ distinct coordinates has rank at most $`2^l`$ by summing the orientations, and repeats reduce by idempotence. This proves (16) even with arbitrary ties. For $`M\le C D\log_2 n`$, a count $`j=o(D\log n)`$ would give log right side at most $`j\log_2(2eM/j)=o(D\log n)`$ when $`1\le j\le M`$, contradicting (15).

## Comparison

The [earlier sign separation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/reversals.md#why-ties-cannot-explain-the-separation) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` uses (16). The [visible chain argument, Section 6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `afe712a79fcef49b23a46c522943143dcc62852c` already forces many negative ancestors and gives a large pair at counting cost on an edge wall. The [overlap argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/path-overlap/paths.md) at `d595ed4ce80757cff5f9c23e3901fcc1180b1510` charges supplier paths when tied marks overlap at two restrictions. Here the bin tables give a large set with high reversal rank on **every forward pair** after exemptions. Both points are strictly inside one winner's cell and the local scalar is constant. No charge of separate paths or restriction to negative ancestors is made. This is a hand derivation. The rank test uses [the formal grid lemma](Grid.lean), while (15) and (16) have no formal or independent review here.

The same [offline academic snapshot](wall.md#evidence) found Alon's chapter as `doi:10.1007/978-1-4614-7254-4_2`, with 14 S2AG citations and no references. No preprint ID resolved by title. I checked the theorem and proposition in the author's PDF linked above. Priority beyond these comparisons is open.
