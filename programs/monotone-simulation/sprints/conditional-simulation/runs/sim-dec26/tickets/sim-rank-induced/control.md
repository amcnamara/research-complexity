# Filtering the endpoints of the counted edges changes the promise

Take the [constructed graphs](graphs.md) at synchronizations and after steps, with or without a single deletion inside $C$. Include all relabellings and arbitrary earlier choices. On this promise consider one richer observation. An induced edge counts only if **both its endpoints meet a degree threshold**. The [profile](comparisons.md) knows how many common vertices pass the threshold and the total number of edges among all common vertices. It supplies no incidence between those two data.

Write $`d_u`$ for full degree. Call a label high if $`B_u=[d_u\ge s+116d-1]`$ is one. Use closed neighborhoods $`N[i]`$ and let $`J^*_{ij}`$ be the number of edges induced by the high vertices in $`N[i]\cap N[j]`$. Take

```math
\begin{aligned}
A_{ij}&=x_{ij}\land [d_i\ge h-1]\land[d_j\ge h-1]
 \land \left[J^*_{ij}\ge\binom{s+64d}{2}\right],\\[0pt]
R_*&=\left[\sum_{i\lt j} A_{ij}\ge\binom h2\right].
\end{aligned}
\qquad (13)
```

On a present central edge the closed count is the high induced count on ordinary common neighbors, plus $`(B_i+B_j)`$ times the high common population, plus $`B_i B_j`$. Thus (13) needs just the additional filtered count. For comparison even the **open** filtered count distinguishes a fresh main pair from a just-inserted matching pair. The former sees $`S`$ and all $`64d`$ remainder labels high and complete. The latter sees $S$ and the $`64d`$ stationary copies high, with at least $`16d`$ edges missing between copies. Hence attaching the central bit to this extra threshold breaks the direct comparison.

## Exactness on the promise

High vertices are precisely $S$, the remainder, and the stationary common bank. The remainder and stationary degrees are $`s+116d`$ before deletion. The main, helper, matching and variable bank residual degrees are at most $`93d`$, including future positions. Each support sees at most $`64d`$ remainder vertices, $`32d`$ prefix helpers, $`18d`$ cyclic helpers or $`81d+24d`$ bank vertices, according to its kind. These sets of neighbors are separate. All vertices of $S$ are high.

If the original clique is complete, every internal pair of $`S\cup C`$ sees at least the complete high set of $S$ and the remainder in its closed intersection. It passes (13). Conversely an endpoint outside $`S\cup C`$ always precludes a hit.

* A helper misses its remainder group, and the support of the remainder has degree at most $`s+64d\lt h-1`$. The other core supports see no remainder.
* In the outside component the only available high vertices are in $S$ and the stationary bank. Even their whole union is short of the edge threshold by the forbidden matching. Residual isolates and inactive labels fail the degree gate.

These exclusions persist under deletion. Only pairs inside $`S\cup C`$ can contribute. A deleted internal edge reduces their number to at most $`\binom h2-1`$. This proves exactness.

## Price and first failure on the whole cube

The high and endpoint gates use at most $`2v(v-1)^2`$ binary gates for shared positive count tables. For each proposed observed pair and each potential induced edge $uv$, conjoin its bit, $`B_u,B_v`$ and four closed adjacency bits, using the constant one on diagonals. Count the resulting $n$ terms by a prefix table. The complete rank and its cut thus cost at most

```math
2v(v-1)^2+n(6n+2n^2+3)+2n^2
```

binary gates. This supplies one true test of the richer kind at every rank-one yes, implying that cut everywhere. The other cut is constant. Give rank one an always-enabled raw guard named zero and rank zero one named $n$. The representation has two levels on the promise and uses no ordinary-size hypothesis.

On a graph consisting of an isolated $h$-clique and otherwise isolated vertices there is no high label. Rank zero enables only name $`n\gt\binom h2`$ on a yes. Thus even this stronger observation has supplied only a promise construction. A full-cube lower bound with the high induced count would require other examples or another argument.
