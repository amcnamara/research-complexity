# A radius that vanishes on every short exposing cone

**REDESIGN · [signed](../../../../../../OBLIGATIONS.md) · author control.** One change of graph hides every strict comparison from every incident open path on all the prices in the [brief](../../../../SPRINT.md), including dense ones. Yet one simultaneous substitution saves over four fifths of the supplied cost. Thus absence of strict paths, even with the individual fixing guarantee below, cannot certify a small net loss.

## The historical test

I used [the bypass](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) and [its pruning](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) at `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0`. Here is the reproduction with the precise condition on the radius isolated.

Take a homogeneous signed graph with $M$ physical binary maxima, allowing arbitrary real linear maps, fan-out and skips. If one starts with bounded uniform error on the whole price space, first evaluate on a positive dilation, divide every wire by the dilation and send it to infinity. Induction drops every bias and recovers the exact support. Use one shared nonnegative homogeneous piecewise linear radius $r$, zero at the test prices and positive on a dense open set. At each old maximum make five maxima, charging a minimum by negation.

```math
p=\max(a,b),\quad v_a=\max(a,p-r),\quad v_b=\max(b,p-r),\quad
z=\max(v_a,v_b),\quad z'=\min(z,p+r).
```

Feed $`z'`$ to all old consumers. Even after lowering $p$ to either slot, $`z=\max(a,b)`$ and $`p\le z'\le p+r`$. In particular the intact group is exact. In each incident full-dimensional open cell of constant comparisons take points with $`r\gt0`$ tending to the test price. The cap reads $z$ strictly, and either branch selected by $z$ reads its own old slot strictly. At the limit the cap and $z$ tie, and so does any visited branch by continuity of its winning slot. Induct backwards at shared gates. Every path through nonzero linear inputs and selected slots avoids every strict comparison at the center, including the radius calculation. This includes either resolution of persistent open ties.

Scaling $r$ by any positive $`\epsilon`$ preserves this. A single fix at $p$ reproduces the old fixed value within $`L\epsilon r`$ at the output. The suffix has finite Lipschitz constant $L$ in that reading by induction using absolute coefficients and maxima. For a finite list, failure of neighborhood agreement gives a failing center or a fixed incident ray of absolute error $`c\tau`$, $`c\gt0`$, for every sufficiently small positive step $`\tau`$. Indeed near each center the two finite piecewise linear functions equal their center readings plus their directional derivatives. The radius is zero at the center and grows by at most a constant times $`\tau`$ on the ray. Thus one sufficiently small positive $`\epsilon`$ preserves all such failures at the designated $p$ gates for any prescribed finite collection of finite lists. No uniform margin is asserted over an infinite family. The old radius was the minimum absolute single price. Its zero set need not contain the price of a register penalty with all weights positive.

## A common radius for arbitrary projections

Let $`1\le k\le K`$, $`m\ge 3K+2`$. Fix disjoint blocks $A,B$ of $`K+1,2K+1`$ labels once. A face mapping onto $`C_{m-k}`$ has at least $`2^{m-K}`$ winning words, since each of the distinct projected vertices needs its own preimage vertex. This is the only hypothesis on the face. Fix the outside labels to obtain density at least $`2^{-K}`$ in the rectangle of words on $A$ and $B$.

There are $`R=2^{K+1}`$ rows and $`S=2^{2K+1}`$ columns, with at least $`2S`$ entries occupied. A column with $d$ winners accounts for $`\binom d2\ge d-1`$ row pairs. Summing gives at least $`S\gt\binom R2`$, so two columns share two rows. This is the elementary common-neighbor count of the [Zarankiewicz problem](https://doi.org/10.4064/cm-3-1-50-57). Subtract the four equal winning scores with alternating signs. Only the cross terms survive. For nonzero ternary row and column differences $u,v$ we get $`u^\top q_{AB}v=0`$.

Use all nonzero ternary vectors of the indicated lengths modulo overall sign separately in each factor. The radius and number of forms are

```math
r(w)=\min_{u,v}|u^\top w_{AB}v|,\qquad
N=\frac{(3^{K+1}-1)(3^{2K+1}-1)}4 .
```

Each linear form is nonzero on the ambient space, so the positivity set is open dense. The price can be chosen after this graph and the projection need not forget coordinates. For $`K=O(\log m)`$ the added radius has polynomial cost $`2N-1`$, with no claim of a constant factor in $M$. This proof also applies on boundaries of the eligible cones.

## One child and its bill

Differentiate at such a price $q$ in the directions $`P^\top u`$ for the given map $P$ onto the whole smaller hull. At each strict gate take the winning derivative. At a tie use the maximum of derivatives. A losing vertex stays behind for sufficiently small positive steps along each ray, so the single resulting graph computes $`h_{m-k}(u)`$ for all $u$, including ties.

In every group fix the tied cap to $z$. Where the old slots tie, fix both branches to their own old slots and retain $z$. Where the old slots differ, fix the tied $z$ to its old winner's branch and that tied branch to its own old slot. No radius reading or designated $p$ survives in the resulting paths. In particular the count of originally strict suppliers to the surviving tied gaps is zero, even after any more slot fixes. The graph is the old derivative by forward induction. If $s$ old gates were strict, the supplied size, child size and net loss are

```math
W=5M+2N-1,\qquad M'\le M-s,\qquad W-M'\ge 4M+2N-1+s.
```

There are no paid repairs. The fraction exceeds $`4/5`$ for this graph at one price. Against the original $M$ only $s$ is guaranteed. A minimum cannot contain this entire removable wrapper. This defeats a path-based necessity test but leaves the minimum-size test (2) open.

## Replay

From the repository root, the historical controls replayed with the pinned bytes.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources
python3 -B "$d/bypass.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Bypass.lean")
```

The matching fixture tested 30,000 paths. Originally 28,480 reached a strict comparison, then zero did. All six individual fixes failed somewhere. The four local Lean identities `keep`, `agree`, `bypass` and `afterFix` used only `propext`, `Classical.choice` and `Quot.sound`. The rectangle, graph induction, path limits and pruning are hand arguments. This reproduction makes no independent review or priority claim.
