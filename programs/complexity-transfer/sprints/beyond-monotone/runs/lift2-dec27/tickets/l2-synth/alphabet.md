# The public edge-disagreement construction also works at fixed range

**For HOST, comparison obligation.** The [December 24 discussion](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) by ChihweiLHBird routes a disagreement of two locally legal vertex assignments. The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#L68) distinguishes this from parity search with one bit per edge. The two sources can be connected before any embedding. Here is a direct transfer and a matching order of alphabet cost for fixed decoding. The two alphabet inequalities are unconditional.

Let $H$ be a connected simple cubic graph on $t$ vertices, with public vertex charges of odd total. In each relation take the full Cartesian product and require exact correctness.

* $`E_q`$ gives Alice a $q$-way selector on each edge and Bob a table of $q$ bits there. Return any vertex where the selected bits have the wrong parity.
* $`V_M`$ gives Alice an $M$-way selector on each vertex and Bob $M$ locally legal triples there. Each triple has the prescribed parity, hence four choices. Return any edge with unequal selected endpoint bits. The XOR of the mismatch bits equals the odd sum of the charges.

For positive integer $q$, minimize $M$ over separate deterministic maps on the two sides from $`E_q`$ to $`V_M`$ and a fixed source vertex for each edge output. Every possible mismatch on a mapped pair must decode correctly. Even when the maps can read their entire private inputs, the minimum satisfies

```math
q^2/6 \le M_{\min}\le q^2.
```

This is an alphabet cost for this intermediate problem. No lower bound on the number of states follows from the left inequality.

## Send the error to a distinct edge

Choose an incident edge $`e(v)`$ at each vertex, with all choices distinct. Take a cycle, go around it in one direction, and at each remaining vertex choose a step toward it along a shortest path. List the other two edges as $a,b$. Alice supplies the address pair on $a,b$. On **each** such pair Bob forms the triple

```math
(u,w,c_v+u+w)
```

in order $`a,b,e(v)`$, using the two addressed table entries and addition modulo two. This always meets the charge $`c_v`$. Only the designated incidence may change. The opposite endpoint of $`e(v)`$ keeps its original bit. Consequently the mismatch there is exactly the old defect at $v$. An unchosen edge never disagrees. Map those impossible outputs arbitrarily. If both endpoints chose the same edge, a unique defect at either endpoint could give precisely that disagreement, defeating fixed decoding.

Take row and column preimages at every rectangle and relabel every sink. The root stays full, a union cover pulls back to a union cover, and the new name works throughout its rectangle even when it is larger than the incoming histories. This preserves every node and depth, including at shared descendants. Empty preimages cause no restriction. Thus minimum rectangle-DAG sizes satisfy $`D(E_q)\le D(V_{q^2})`$. The target has $`t\lceil\log_2 M\rceil`$ and $2Mt$ private bits. Correlation among mapped selectors is harmless because the target permits the whole product.

In the other direction, subdivide every edge of $H$ once with charge zero. On each half-edge use the address at its original endpoint and that incidence's bit from each triple. Old vertices are always correct. Wrong new vertices are exactly the mismatched edges. Thus $`D(V_M(H))\le D(E_M(\mathrm{subdiv}(H)))`$, also by fixed labels. This direction changes the graph.

## Why the vertex alphabet has to grow quadratically

The lower bound allows any target of the indicated disagreement form with fewer than $2t$ edges and a guaranteed disagreement. Each source vertex can be the sole defect. Indeed the difference of the charge and its singleton has even weight, so pair the differing vertices and sum paths modulo two. Use the resulting edge values as constant tables. Therefore each source vertex must have an output edge assigned to it. Some $v$ has just one, say $f$, since $`3t/2\lt 2t`$.

Plant the sole defect at this $v$ by constant tables. Fix all source selectors except the three at $v$. For every remaining row $`r=(r_1,r_2,r_3)\in[q]^3`$, the endpoints of $f$ must disagree. Flip a single table cell $x$ in block $`h\in\{1,2,3\}`$ of this star. If $`r_h=x`$, the defect moves to the neighbor, so $f$ cannot disagree. Otherwise $v$ remains the sole defect and $f$ must still disagree.

For each possible selector $i$ at the first endpoint let $`U_{i,h}(x)`$ be the change in that endpoint's bit of $f$ between the two Bob columns. Define $`W_{j,h}(x)`$ at the second endpoint likewise. Alice's two indices $i,j$ depend on $r$ alone. The preceding tests give, simultaneously for every $h,x$,

```math
U_{i,h}(x)+W_{j,h}(x)=[x=r_h].
```

This is a two-summand representation of three unit vectors. Linear preprocessing was never assumed. Compare [Dvir, Golovnev and Weinstein, section 4.3, Lemma 2](https://golovnev.org/papers/ds.pdf#page=9) on the sumset formulation of linear data structures. The specific conversion from arbitrary private maps uses the planted changes above.

For a test triple $s$, put $`a_h=U_{i,h}(s_h)`$, $`b_h=W_{j,h}(s_h)`$ and $`d_h=a_h+b_h`$. Over $`\mathbb F_2`$,

```math
[r=s]=d_1d_2d_3
=\sum_{(h,k,l)\ \mathrm{cyclic}}(a_h a_k+b_h b_k)d_l .
```

Each pure term occurs three times, each mixed term once. Hence the $`q^3`$ distinct unit functions of $s$ lie in the span of at most $6Mq$ functions. Choose one endpoint, one index there, one cyclic pair of blocks, and one value of the remaining coordinate for the indicator. This proves the lower bound. Equivalently contract those functions against an arbitrary binary tensor on triples. The $6Mq$ resulting bits recover every one of its $`q^3`$ entries.

The pigeonhole step needs fewer than $2t$ possible labels. An answer containing the local transcript, a decoder that can query the pair, or a much larger target need not have that property. [The earlier three-axis argument](https://github.com/amcnamara/research-complexity/blob/ec4d86b958f829a220c7e4a0c2721aa4cbae71b4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-gadget/switch.md#L64) instead counts target clauses. The public discussion's projection argument prices the next map out of the disagreement game.

## Consequence and tests

In the public comparison construction each edge uses $`M^2`$ address pairs. At $`M=q^2`$ a cubic source therefore costs $`O(tq^4)`$ vertices plus edges. A fixed $q$ suffices for the same asymptotic host exponent as the direct $`O(tq^3)`$ tuple route, conditional on the fixed degree and minor theorems. This bypasses the growing range in the public notes. It gives no priority claim or independent CHECK of the host routing.

Run `python3 -B redirect.py` here. At $q=2$ the [replay](redirect.py) checks all 2,097,152 pairs including all eight odd charges on the complete graph on four vertices. It checks 192, 972 and 28,812 planted changes for $q=2,3,7$ respectively. Choosing the same edge twice gives the same disagreement with disjoint sole-defect answers.

[Alphabet.lean](Alphabet.lean) checks `redirect`, the local parity identity, `change`, the two-column test, and `recover` and `quadratic`, the entire contraction and counting implication given the unit-vector representations. The graph, existence of a uniquely assigned label and interpretation of those column tests remain hand arguments. The Lean 4.19.0 replay with trust zero reported only `propext`, `Classical.choice` and `Quot.sound` across the four declarations. From the repository root run

```sh
set -eu
d="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-synth"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -j 2 --trust=0 -DwarningAsError=true --root="$d" "$d/Alphabet.lean"
```
