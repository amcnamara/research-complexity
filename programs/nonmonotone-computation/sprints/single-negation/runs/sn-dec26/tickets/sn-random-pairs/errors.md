# Separate errors for the two guard values

The [supervisor comparison](https://github.com/amcnamara/research-complexity/blob/b879df4c788acf8744e16bc2968c4342a49664b2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-26-225846-pair-error.md) gives a law on the four-tag lift and recovers deletion from inverse polynomial improvement. The following refinement retains the two separate errors. It also removes the continuation cost in the upper direction of [equation (7)](converse.md#same-success-parameter-in-both-directions).

Allow error at most $a$ on each low pivot test and $b$ on each high pivot test, with $`a,b\in[0,1]`$. Write $`P(u,v)`$ for minimum cost of a positive predictor with miss probability at most $u$ on original low pivots ($`f=1`$) and false positive probability at most $v$ on original high pivots ($`f=0`$). An error allowance above one imposes no condition. Use either mean throughout or maximum throughout. All laws are chosen before observing any input or tested pair.

## Two predictors suffice on the unmodified source

Let $`Q^{\rm raw}(a,b)`$ refer to four arbitrary positions of the original instance. Then

```math
Q^{\rm raw}(a,b)
\le 20h+96+P(6a,3b)+P(3a,6b).
\qquad (17)
```

Draw two predictors $Y,Z$ for the two indicated budgets, respectively, independently of the permutation. Use the [assignment table](construction.md#four-ways-to-assign-requests) as follows.

| Inputs seen inside the circuit | Row |
|---|---|
| $`Y=0,\ Z=1`$ | Tournament |
| $`Y=1,\ Z=0`$ | Both diagonals bidirectional |
| $`Y=1,\ Z=1`$ | Favor positive |
| $`Y=0,\ Z=0`$ | Favor negative |

The row is explanatory. No case analysis or negated predictor is charged as a free operation. In (2) every positive singleton assignment bit is a constant or $Y$, and every positive double assignment bit a constant or $Z$. Use the eight products with the four designated input bits, increasing the $`20h+88`$ bound by at most eight gates plus the predictors. There is no need for independence between predictors.

At a low pivot a singleton is at risk only if $`Y=0`$, in which case the omission probability over the permutation is $`1/6`$. A double is at risk only if $`Z=0`$, with omission probability $`1/3`$. These give at most $a$ in either case. At a high pivot the negative singleton is at risk only if $`Z=1`$, and the negative double only if $`Y=1`$. These give at most $b$. Here at risk refers to omission of the needed assignment. An insertion at a high pivot or a deletion at a low pivot is already safe.

For $`u+v\ge1`$ the predictor $`P(u,v)`$ can use constants alone. Choose one with probability $`\max(0,1-u)`$. Thus a maximum bound of $`20h+88`$ holds whenever

```math
6a+3b\ge1,\qquad 3a+6b\ge1.
\qquad (18)
```

At $`a=b=1/9`$ the first constant predictor has mean $`1/3`$ and the second $`2/3`$. They may be made complementary **as draws** to recover the two-row endpoint mixture. For perfect low-pivot success $`a=0`$ this gives $`b=1/3`$, and the reversed values work as well.

## Each predictor is necessary on a lift at the same parameters

For $`Q^{\rm lift}(a,b)`$ on [source (6)](converse.md), the tag positions give

```math
Q^{\rm lift}(a,b)\le P(6a,3b)+8,\qquad
P(6a,3b)\le4Q^{\rm lift}(a,b)+45.
\qquad (19)
```

For the reverse inequality use a single random choice between the two thresholds in [the score proof](converse.md#preserving-the-exact-parameter). In (8)–(9) the average of $`12-s`$ on low pivots is at most $`12a`$, and that of $r$ on high pivots is at most $`6b`$. The error probabilities are therefore at most $`6a,3b`$ respectively. No further balancing or amplification is needed.

For the direct inequality choose a uniform cyclic ordering with a distinguished start, numbered $`0,1,2,3`$. Draw $Y$ independently, ignoring the tag bits. With indices modulo four use

```math
T_i =
\begin{cases}
t_{i-1}\lor\big(t_{i+2}\land(t_{i+1}\lor Y)\big)& i=0,1,\\[0pt]
t_{i-1}\lor t_{i+2}& i=2,3 .
\end{cases}
\qquad (20)
```

This costs eight binary gates plus the predictor. With $`Y=0`$ this is the supervisor's tournament rule, and with $`Y=1`$ its rule adding both reverse diagonals. In either case the singleton's present position outputs zero. At a two-tag word every absent position outputs one. At a singleton only a low guard can change, when two absent positions with no incoming arc from the singleton are tested. The tournament misses two of twelve such requests and adding the reverse diagonals misses none. At a two-tag word only a high guard can change, when the two present positions point to one another and are tested. The tournament has no such pair, and the expanded graph has two of six. Uniformity of the numbering gives error at most $`6a/6=a`$ and $`3b/3=b`$.

In particular for $`a=b=\varepsilon`$, a symmetric predictor with success $q$ from (5) can be replaced by zero with probability $`1-1/(2-q)`$ and otherwise left alone. The resulting errors are at most $`6\varepsilon,3\varepsilon`$. This strengthens (7) to $`Q_p\le P_q+8`$ on the lift.

For the other predictor use the dual data source. Dualize a positive circuit by swapping AND with OR and zero with one, leaving inputs as they are. This computes $`F^*(x)=\neg F(\neg x)`$ without new NOT gates. For the source it gives $`f^*(x)=H^*(x,\neg G^*(x))`$. Pivots correspond under input complement and the two guard values exchange. Dualize every drawn predictor back to conclude $`P_f(3a,6b)=P_{f^*}(6a,3b)`$. Thus (19) applied to the lift of the dual data source recovers the second price in (17). This uses **two separate instances of a universal guarantee**. There is no shared-law requirement across guards.

## Boundary of the universal implication

If one inequality in (18) is violated by $`\gamma\gt0`$, use the corresponding lift. On the data pivots the two predictor errors sum to at most $`1-\gamma`$. In particular the gap between the guaranteed acceptance on low pivots and the upper bound on high pivots is at least $`\gamma`$. The midpoint argument of [equation (12)](support.md#inverse-polynomial-excess-with-no-support-restriction), with $`\lceil4(n+2)/\gamma^2\rceil`$ samples, yields exact positive deletion at polynomial cost for inverse polynomial $`\gamma`$ and polynomial mean price. Dualizing back preserves gate counts. Conversely exact deletion supplies perfect vectors. These statements compare achievable costs. They do not assert impossibility outside (18).
