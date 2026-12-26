# Several exact presentations on the same inputs

Use the [three-copy model](pair.md). Write $`s=S_1(h)`$ and $`M=S_0(h)`$ for the exact minimum sizes of a nonconstant total increasing bit $h$. By a presentation we mean a DAG for $h$ with one NOT. Opening that gate leaves one positive input port for its output. In a pivotal word the two possible values at this port give different outputs.

[RANDOM (9)](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#two-prices) identifies $`D_1`$ within constant factors of the infimum of $`(s+u+1)/\epsilon`$ over **all** eligible laws and improvements. Keeping the original charge, take the product pair of (2) and set $`K_m=K(m+1)^3`$. For a test of size $c$,

```math
(q-r)_+\le\sqrt{\frac{K_m(1+c)}{M+1}}
\le(s+1+c)\sqrt{\frac{K_m}{(s+1)(M+1)}}.
```

The second inequality uses $`s+1+c\ge\max(s+1,c+1)`$. Averaging any feasible weights against this pair thus gives

```math
D_1\ge\sqrt{(s+1)(M+1)/K_m}. \qquad (10)
```

The square-root dependence is already implicit in inverse-square sampling. Here the product witness retains information about the source. Consider any exact one-NOT presentation $`h=H(x,\neg G(x))`$ of size $a$. Its two frozen positive tests bracket $h$. The lower one rejects all losers and the upper one accepts all winners. Hence each has score equal to its directed gap. At a winner outside the pivotal set the lower one accepts, and at a loser outside it the upper one rejects. For this one pair, chosen before any presentation, the sum of these two exceptional probabilities is at most $`2K_m(a+1)/(M+1)`$. One may average over any input-independent law of exact presentations at its actual mean cost.

**A common pivotal set.** The [one-source restriction](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#pivotal-restrictions-and-a-dual-obstruction) also works for a whole list with a gate budget. Choose exact presentations $`H_i(x,\neg G_i(x))`$ using one NOT each, of sizes $`a_i`$. Put $`B=\sum_i(a_i-1)`$. On each word the map $`t\mapsto H_i(x,t)`$ is the identity when pivotal and is otherwise constant $`h(x)`$. Compose these maps around one positive test $P$, using the same raw word throughout. This agrees with $P$ on the intersection of the pivotal sets and is exactly $h$ everywhere else. Each substitution deletes a NOT and plugs in one wire, preserving all fan-out. The added price is at most $B$, irrespective of the order. [Pivots.lean](Pivots.lean) proves the pointwise identities for arbitrary finite lists.

If $`B\lt M`$, both labels must occur in the intersection, since otherwise a constant would extend to a circuit of cost at most $B$. The positive optimum on the intersection alone is at least $`M-B`$. In (2) one may run the proof using just these two classes and their minimum separator price. The same minterm upper bound holds by using $h$. This gives a product pair supported entirely there at price denominator $`M-B+1`$ in (2) and (2a). **Every listed guard is simultaneously zero on its winners and one on its losers.** In particular when $`B\le M/2`$ this retains the bounds within a factor two. This second pair may depend on the list. Extending each test with the list costs $B$ each time, so a large list cannot be charged as a single source for free.

## How much the restricted price can change

Fix a list with $`B\lt M`$ as above. Write $`D_\rho^\cap`$ for the minimum with the **same** test prices $`s+1+S_0(P)`$ and all positive circuits on raw inputs, requiring the pair inequalities only on the common pivotal set. For every $`\rho\ge1`$,

```math
D_\rho^\cap\le D_\rho \le
 \left(1+\frac{B}{s+1}\right)D_\rho^\cap. \qquad (11)
```

Restriction gives the first inequality. Compose each test of an optimal restricted solution with the list. To check a pair outside the common set, replace any endpoint outside by an arbitrary endpoint of the same label inside, using the same replacement for all tests. Returning to the original pair under the extended tests can only increase the winner bit and decrease the loser bit. The three payoffs $`-\rho,0,1`$ are ordered accordingly. The extension preserves feasibility and adds at most $B$ times the total weight. Each unit of weight already paid at least $`s+1`$.

Thus for a list at total replacement cost $`B\le p(m)(s+1)`$, the full and restricted ratios $`D_2/D_1`$ agree within a factor $`1+p(m)`$ in both directions. The simultaneous hard pair above only needs $`B\le M/2`$ to keep a constant in its estimate. The latter budget alone could be much larger. In particular an argument using several exact presentations must specify which of these two prices it uses.

## A test for an alleged failure at unit penalty

Write $`K_m=K(m+1)^3`$ as in (2). Choose the product pair on the common pivotal inputs after fixing a list at $`B\le M/2`$. Let a weighted family of tests satisfy the unit penalty inequality there. For each test put $`g=q-r`$, $`d=\min(q+r,2-q-r)`$ and let $w$ denote its weight. Let $T$ be the total charged price. Then
```math
\sum w g\ge1,\quad
\sum w b\le \frac{K_m T}{M-B+1},\quad
\sum w d\ge\frac{M-B+1}{K_mT},\qquad b=\frac{(g_+)^2}{d}. \qquad (12)
```
Use zero for a zero denominator. The last inequality is Cauchy–Schwarz. On tests with $`g\ge\alpha d`$, for $`\alpha\gt0`$, one has $`\alpha g\le b`$. Setting $`\alpha=2K_mT/(M-B+1)`$ shows that the tests with
```math
0\lt g\lt\frac{2K_mT}{M-B+1}\,d
```
must supply at least half a unit of weighted forward gap. This is simultaneous for all eligible families on this pair. When $`M/T`$ is superpolynomial, no choice of such a family avoids a substantial contribution from very small *relative* gaps, even after restricting to the common pivotal words. The same calculation does not force the existence of these families. In particular it does not establish a gap for the charged minima.

[The checks](check.py) replay the three structural identities in Lean 4.19.0. Their axiom reports use at most `propext` and `Quot.sound`. The cost of physical substitution and the distributional estimates are hand arguments.
