# Reusing the one-weight answers on K3

**Conditional transfer, including all band starts.** Apply [the menu proof](menu.md#paying-the-circuit) or [its uniform-error version](density.md#which-average-suffices) at old native order $`v=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom v2`$ old input edges. This supplies an input to [BAND's native-to-K3 comparison](https://github.com/amcnamara/research-complexity/blob/7717bdae692ceb49661065853733e85ab517ccb8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md). Here is a direct price using the one-weight answers before taking their band ORs. It needs no grouping of seeds or clipping of offsets.

Use the [fixed K3 convention](../../../../../../../negation-bounds.md) of [Kardeş v1, Theorem 3.2, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at parameter one. Thus $`m_0`$ is the least prime at least $`(\log_2 n)^2(\log_2\log_2 n)^3`$, $`j=\lfloor\log_2(Q/m_0)\rfloor`$. The two depth-$`j-1`$ branches have $`2^j-1`$ seeds each, on disjoint blocks of $`m_0`$ bits. Keep the prescribed seed parameters. The root uses a further native HC block of $Q$ bits with clique threshold $`\lceil v/2\rceil`$. All remaining coordinates are ignored by K3 and counted in the band weight. The only gates above seeds and graph are positive majority gates.

## The supplied interface

For $`r=Q`$, choose the enlarged order $`V=\lceil Q^{8/\epsilon}\rceil`$, $`N=\binom V2`$ and let $`R=\lceil8k(Q+1)N^F\rceil`$ from (8), using maxima over the positive weights when necessary. Write $`T=R(s+1)`$ with $s$ the maximum enlarged entry price in gates. For each $`0\le u\le Q`$ we have one positive circuit $`A_u`$ of size at most $T$ on native graphs. It accepts **every** true graph at weight $u$ and rejects **all** false graphs at weights at most $`u+g`$, with $`g=\lceil\sqrt{\log_2 N}\rceil`$. Use zero for layers without true graphs. In particular

```math
 d_n=1+\lceil\sqrt{\log_2 n}\rceil\le g+1
 \qquad (23)
```

eventually since $`Q\sim n/16`$ and $`N\ge n`$. Using only the advertised native width $`d_Q`$ would sometimes lose a weight. Equation (23) uses the actual reserve in the proof.

## One copy per attainable local weight

Call each seed and the graph a piece. For piece $b$ write $`m_b`$ for its input count and $`k_b`$ for its actual weight. Use [BAND's seed placement](https://github.com/amcnamara/research-complexity/blob/7717bdae692ceb49661065853733e85ab517ccb8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md#small-pieces-of-the-majority-tree) separately per seed. This gives a graph $`G_b`$ on $v$ vertices, with native answer equal to the piece and weight $`C_b+k_b`$ for a fixed integer $`C_b`$. The graph piece itself uses the identity and $`C_b=0`$.

To see the size condition, the [seed definition on page 6](https://arxiv.org/pdf/2612.00464v1#page=6) has a certificate consisting of the polynomial coefficients. The range, evaluations, count of distinct images and presence of all those coordinates can be checked by a circuit of size polynomial in $`m_0`$, even using tables for the individual field operations. Hence the local gate records, free coefficient guesses, one part per seed bit and a singleton anchor fit in $`o(v)`$ vertices. Require consistency and true output. Only the edge from each seed bit's value-one record to the anchor uses that input. The transversal exists precisely for some accepted subword, equivalent to seed acceptance by increasingness. Add joined singletons to $`\lceil v/2\rceil`$ parts and isolate the rest. This is the [record projection](https://github.com/amcnamara/research-complexity/blob/431647dec11bdb30d7b8823c15a903dfa3833dff/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers/review.md#an-independent-restriction) with unrestricted certificate parts. No ordinary decision circuit for the seed is being assumed.

Let $`t_b`$ count all other raw inputs. For a K3 band starting at $a$ use this positive piece output,

```math
 Z_{b,a}=\bigvee_{i=0}^{m_b}
 \big([t_b+i\ge a]\land A_{C_b+i}(G_b)\big).
\qquad (24)
```

On a true piece, the term $`i=k_b`$ passes its threshold and its answer. On a false piece every passing index satisfies
```math
 C_b+k_b\le C_b+a+d_n-1-t_b\le C_b+i+g .
\qquad (25)
```
Thus even a guess $`i\gt k_b`$ is safe. This is where the rejection on all lower weights matters. The soundness is simultaneous, so replacing all piece outputs by (24) and keeping the positive majorities gives the correct K3 bit on the entire band.

## Total charge and matched lengths

Share the circuits $`A_{C_b+i}(G_b)`$ over all starts. There are at most $`\sum_b (m_b+1)\le2n`$ separate placements. Every outside count table is also shared over all starts. [Bitonic sorting](https://github.com/amcnamara/research-complexity/blob/cadc70ac4be213ecc789aabcdf39ca8b27cbf729/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-splice/review.md#recovering-every-seed-at-the-final-address) gives all thresholds for one piece in $`O(n\log^2(n+2))`$ positive gates. Indeed pad to a power of two and sort opposite halves in opposite orders, then merge. In a cyclic interval of ones, opposite-pair maxima and minima make one half constant and the other a cyclic interval of ones, by considering whether the ones cover at most half the positions. This gives a logarithmic number of linear-price merge rounds using binary OR and AND. The number of pieces is $`O(1+n/m_0)`$, so the count tables together cost $`O(n^2)`$. Extreme thresholds are constants. The remaining routing and majorities cost $`O(n)`$ gates per start, even if all starts are built.

Partition the positive weights into bands of width $`d_n`$, truncating the last. K3 rejects zero. Add [the exact selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md#shifting-a-band-without-ignored-coordinates) with $`O(n^2)`$ gates including NOTs. The total bound is

```math
 \text{size}\le 2nT+O(n^2),\qquad
 U(n)=\left\lceil\log_2\left\lceil n/d_n\right\rceil\right\rceil
 \quad\text{NOTs at most}.
\qquad (26)
```

This uses the **additional native HC list at the enlarged orders**, with $`N=\Theta(n^{16/\epsilon})`$ and one polynomial degree. The menu and all labellings are fixed in the paid wiring before evaluation. No additional K3 list is needed. The same expression $`U(n)`$ holds for HC at triangular $n$ directly by (8), there using $`r=n`$.

For both targets the [lower team's hour-five table](https://github.com/amcnamara/research-complexity/blob/fa51ef454ffbce31bdc009339e143f9ae3f11d0e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-145217-hour-05.md#comparable-bounds), retained at [the subsequent alignment](https://github.com/amcnamara/research-complexity/blob/fa51ef454ffbce31bdc009339e143f9ae3f11d0e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-152217-alignment.md), uses $`l=\lfloor\log_2 n\rfloor`$, $`J=l-\lfloor\log_2 l\rfloor`$ and excludes $`J-z(n)`$ NOTs for every diverging positive integer $`z(n)\le J`$ eventually. Its [native review](https://github.com/amcnamara/research-complexity/blob/8e22575e75ffbb2ce5a2713d81f3f647ece2ca20/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md) uses the [three-slot premise](https://github.com/amcnamara/research-complexity/blob/8e22575e75ffbb2ce5a2713d81f3f647ece2ca20/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md). At K3 length $n$, pin the opposed branches to expose the graph of length $`Q\sim n/16`$. With this same convention,

```math
 U(n)-(J-z(n))=\tfrac12\log_2\log_2 n+z(n)+O(1).
\qquad (27)
```

This leaves a growing gap even under the extra menu or density premise. The ordinary-only upper row remains at each fixed saving.

## Verification

[Reuse.lean](Reuse.lean) checks (24)–(25) with unspecified off-layer outputs and the count of paid copies. With [the same pinned command](menu.md#verification) and `Reuse.lean` the only axioms reported were `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B reuse.py` for [the finite checks](reuse.py). At each truth value 268,100 cases passed, including 36,316 tight cutoffs. In 157 of 729 length tests $`d_Q\lt d_n`$ while even using $`Q^2`$ in place of $N$ covered the required width throughout. Projection, gate accounting, limiting comparisons and use of the prior results are hand arguments. This is a use of the published BAND construction and gives no independent review verdict on that ticket.
