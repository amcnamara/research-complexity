# Exact unequal prices on an ordered promise

Use [the same thinned positive trials](toll.md#test-class-and-quantifiers) and [the convex law condition](profiles.md#convex-charges-with-a-physical-budget), with $G=16g$ and $`\Phi\ge1`$. The [earlier explicit dual](dual.md) needs only two kinds of directed links. Here give the veto one more order constraint. In return, different positions can have completely different prices.

## A separate bill for every required position

Take distinct positives $`x_i`$ and negatives $`y_i`$, with an optional last positive lacking a following negative. Suppose every trial satisfies

```math
          A(x_i)\le A(y_i),\qquad
          B(x_i)\le B(y_i)\le B(x_{i+1})
```

whenever the indicated links exist. Call the event $`D(x_i)=1`$, $`D(y_i)=0`$ a win at $i$, using just the hit for an unpaired last positive. A win turns the veto on at $`y_i`$ since the upper is then one. It remains on at all later points. Thus each trial can win at most once regardless of other false hits.

Let $`\pi_i\ge1`$ be a lower bound on the price $c$ of any trial winning there. With $n$ positive positions define

```math
      z_0=0,\qquad \Delta_i=\Phi(Gz_{i-1})/P,\qquad z_i=z_{i-1}+\Delta_i .
```

Stop at the first overflow above one. A necessary condition for the law test is

```math
                           \sum_{i=1}^n\pi_i\Delta_i\le1. \qquad (1)
```

Overflow violates (1) already on that prefix. A missing win defeats the test even at a single position. On the displayed promise alone, (1) is **sufficient** if each position has a trial of price $`\pi_i`$ turning on its upper there and its veto immediately afterwards, with each bit staying off before its turn and on after its turn. The final unpaired position, if used, needs only the upper to turn on. Assume the two signs nonempty.

Indeed in any common mixture let $`r_i`$ be the probability of a win after thinning. The veto probability at $`x_i`$ is at least $`\sum_{j\lt i} r_j`$. The hit probability at $`x_i`$ less twice the hit probability at its following negative is at most $`r_i`$. At an unpaired last positive use any negative. By induction the common mixture condition forces $`r_i\ge\Delta_i`$. In the mixture **before** thinning, probability at least $`\pi_i r_i`$ was used for that win, and these contributions are disjoint. Conversely spend probability $`\pi_i\Delta_i`$ on each stipulated trial before thinning and any remainder on zero. This gives veto probability $`z_{i-1}`$ at $`x_i`$, hit probability $`\Delta_i`$ there and no negative hits. This proves both directions with exactly the stated prices.

## A law that witnesses the failure

As in [the original dual](dual.md#two-directed-links-suffice) choose slope $`u_i`$ and intercept $`\beta_i`$ supporting $`\Phi`$ at $`Gz_{i-1}`$. Work backwards with

```math
             w_i=\pi_i+\sum_{j\gt i} G u_j w_j/P.
```

Use these weights normalized on both signs, assigning the mass of an unpaired last position to any negative on that side. The unnormalized mean intercept is

```math
 \sum_i w_i\beta_i
   =\sum_i w_i(P\Delta_i-G u_i z_{i-1})
   =P\sum_i\pi_i\Delta_i .
```

A trial with no wins has nonpositive weighted left side. A win at $i$ gives at most $`P w_i`$ in hits and incurs at least $`\sum_{j\gt i}G u_j w_j`$ in veto charge. The weighted payoff is therefore at most $`P\pi_i\le Pc`$. When (1) fails this is strictly below the required $`c\sum_i w_i\beta_i`$. This proves the obstruction directly, including arbitrary errors and uneven prices. It is valid inside a larger demand if the three indicated comparisons hold there on this list of points.

## Converse from a signed source and what it costs

Take **any** signed circuit of physical size $s$ deciding the residual exactly, with actual ordered NOT-input integer $p$ and answer $C$. On the attained values of $2p+C$ in the promise, mark the starts and ends of its $n$ positive runs, omitting gaps and all unrequired inputs. Here $`n\le 2^k`$ where $k$ is its number of NOTs. The fixed-proposal comparisons for the first true value and the first following negative, or a zero veto when no such negative exists, give the ordered single-position trials above. Their bits are positive on the full raw cube and the veto is always bounded by the upper since its threshold is higher. Every required word is treated as its own run dictates. The construction works with the sorted code even when it fails to respect any prescribed ordering of the raw weights.

If $n$ is of order at most $`(P/g)(1+\int_0^g dt/\Phi(t))`$ for one of the fixed [profiles](dual.md#exactness-on-the-ordered-demand), reducing $g$ by a sufficiently large constant factor ensures $`z_n\le1`$. Indeed the integral ratio on scaling the upper limit by a fixed constant tends to one for the linear and logarithmic profiles and for the quadratic one, by the same dyadic estimates or the finite limiting integral. The factor $16$ in $G$ only changes a constant. For charges depending on $g$ in other ways one must use the actual recurrence. The unit-price construction therefore gives the all-laws test at that reduced $g$ if the comparisons can be bought together. This is the [earlier ordered-sign conversion](https://github.com/amcnamara/research-complexity/blob/c0fad9df6063989ac94b757b4d8c18414b8bd0ec/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-030129-alignment.md#exact-price-for-a-decoder-on-two-scores) applied to the price test.

Buying copies costs $O(n(s+1))$. All profiles here have $n=o(P)$ at the target, so $`s=O(P^7)`$ suffices to put them into the shared library $`s_0=o(P^8)`$. With a saturated source only $`o(P^9)`$ follows this way. The eighth power then requires actual savings in the union or a different representation. If the comparisons are instead charged separately after preprocessing, use (1) with the **achieved** prices for sufficiency. In particular $`\Delta_i\ge1/P`$ implies $`\sum_i s_i\le PS`$ for such a separately charged list under (1), where $`s_i`$ is the added gate count and $`S=o(P^6)`$ the base price. It can already be purchased directly in that case. The price test also allows diffuse mixtures for which a fixed list of such cuts was never supplied. This converse asserts no fixed-cap equivalence for saturated circuits.
