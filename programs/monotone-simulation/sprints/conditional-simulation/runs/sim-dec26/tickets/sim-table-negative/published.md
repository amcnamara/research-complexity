# A second obstruction using a published monotone lower bound

One can remove the sparse matching input from the obstruction to **full** signed sources, with a larger logarithmic loss. This also gives a comparison on the type of seed used by [ROOT](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/pins.md). The auxiliary seed length here is chosen for this test. It is not the fixed K3 parameter or an assumption about the ordinary complexity of that seed.

Write $`L_0=\log_2 N`$, $`l_0=\log_2 L_0`$, and take any $`M\ge N^\alpha`$ physical positions $E$ with $`\alpha\gt0`$ fixed. For any fixed $`C\ge1`$, at all sufficiently large native lengths and any central start $w$, the following two properties cannot coexist for a signed source of size at most $`N^C`$.

* It rejects all no graphs from weight $w$ through $`w+\lceil C_1 L_0^2 l_0^2\rceil`$.
* Every low yes has an actual proof requesting at most $`C_2 M/(L_0^3 l_0^5)`$ distinct negative positions in $E$.

Here $`C_1`$ is sufficiently large and $`C_2\gt0`$ sufficiently small depending only on $C$ and the external constants. In particular full signed sources need $`\Omega_C(M/(L_0^3 l_0^5))`$ requested negatives in $E$ on some low true input. This uses no assumption that such full small sources exist.

## Auxiliary hard bit

Use [Cavalar, Kumar and Rossman, Algorithmica 84 (2022)](https://doi.org/10.1007/s00453-022-01000-3), [v2, Sections 2.2 and 2.7, Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12). For sufficiently large prime $r$, their monotone Harnik–Raz bit on $r$ inputs needs positive size at least $`2^{c_0\sqrt r/\log_2 r}`$ for a fixed $`c_0\gt0`$. It asks for inclusion of the set of values of some polynomial of degree less than $c$ on the first $k$ evaluation points in the prime field, with strictly more than $`k/2`$ distinct values.

For clarity on integers, take $`k=\lfloor\sqrt r\rfloor`$ and round $`k/(18B_0\log r)`$ down to an even $c$, with $`B_0\ge1`$ a sufficiently large constant of their Lemma 2.11 and their logarithm convention. Their analysis suppresses rounding. These choices retain $`(6B_0c\log r)k/r\le1/3`$, $`k/2-c\log_2 r=\Omega(k)`$ and $`c=\Theta(\sqrt r/\log r)`$. Thus the geometric sums in Lemmas 2.17 and 2.18 and the margin in Theorem 2.19 give the same stated order. See also [the earlier seed comparison](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md#the-external-approximation-input). We need only hardness of the entire bit.

The [certificate graph](placement.md#a-separate-pair-of-parts-for-each-input) for this bit has polynomial size in $r$. Use free binary records for coefficients and a Boolean verification circuit for validity, the evaluation values, their $r$ membership flags and the distinct-count test. Each two-argument field operation even fits by its finite table of polynomial size. Put in one part per coefficient bit and gate with compatible local records, require a true validity and count test, and waive index $i$ only when its membership flag is zero. Thus a transversal demands exactly the values of one valid certificate. This encodes existence, with no claim of a small ordinary circuit for the monotone bit.

## Simultaneous charge

By Bertrand's postulate take a prime $`r\in[(A_0 L_0 l_0)^2,2(A_0 L_0 l_0)^2]`$, increasing the fixed $`A_0`$ so the required positive size exceeds $`N^{C+3}`$ eventually. Take $`C_1\ge 2A_0^2`$. The certificate size and $r$ are polylogarithmic in $N$, so [the arbitrary placement bound (8)](eligible.md#packing-hidden-positions-in-an-arbitrary-set) fits and $`B=\Omega(M/r^2)`$.

For every $`0\le a\le k`$ shift the fixed ones to $`w-a`$ and use (7) with $`g=r-a`$. This produces a circuit safe on all false words of the auxiliary bit, accepting all its true words of weight $a$. OR all of them. Every true word contains a true subset of one of those sizes. The OR computes the full hard bit, at cost at most

```math
4(k+1)(r+1)(N^C+2r^2+1)\sum_{j=0}^{h}\binom rj,\qquad
h\le\frac{2C_2 M}{B L_0^3 l_0^5}=O_{A_0}(C_2 L_0/l_0).
\qquad (15)
```

Indeed (2) only uses requests inside the absent data sets, which belong to $E$. Since $`\log_2 r=O(l_0)`$, the sum is at most $`(r+1)^h\le N`$ for sufficiently small fixed $`C_2`$. This contradicts the external lower bound. As in the [matching version](lower.md), all heavier no inputs must be rejected by every copy. Merely supplying a comparator at each separate low weight would not give that property.
