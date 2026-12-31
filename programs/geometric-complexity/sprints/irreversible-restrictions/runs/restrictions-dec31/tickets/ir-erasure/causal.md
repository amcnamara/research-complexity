# How many positive slots must carry new information?

**RECURSE · signed · author deduction.** [Equations (29)–(35)](packing.md#fixed-signed-substitutions-before-grouping) at `46b341d76dc227ce2811c1726ddcb03679f9f7a4` charge local activity after a common cancellation. A consequence is a gate-order test that needs **no bound on the number or density of incoming wires**. Choose any sign subcube of dimension $`v\ge1`$ by fixing $`u-v`$ signs in (27). Within it keep an arbitrary set $T$ of at least three quarters of the signs. Use one actual patch per sign. All functions in the following linear algebra are arrays of rows on $T$ with fixed real coefficients. No test changes the graph used in the derivative.

## A sequential test

Use any prefix and a common set $H$ of its positions. Let $S$ initially be the span of both slots from $H$, of dimension $`h_0\le2|H|`$. Allowing even later members of this set at the start only helps prediction. Process the remaining positions in physical order.

1. Adjoin the unsplit $`f_i`$ to $S$.
2. If $`f_i^+`$ is outside the new span, count this position and adjoin $`f_i^+`$.

Let $q$ be the count and $`h=h_0+q`$. Each counted position must have nonzero positive **and** negative responses somewhere on $T$. Having both signs may still give no credit in this count if earlier responses predict the split. There is no charge yet to the cost of a child.

Equivalently $q$ is the least additional dimension of a common space which, together with the initial slot space, allows every positive response to be written using this space and only **current and earlier unsplit responses**. To see sufficiency, keep the counted responses themselves. Each uncounted response already has the required expansion. For necessity let a common table work. When the sequential scan counts a vector, it must add at least one dimension to the intersection of the running span with the table. Indeed subtract from the requested vector its component already expressible using the free rows, leaving a table vector outside the running span. After the step this table vector is in that span. The intersection cannot shrink. [Causal.lean](Causal.lean) proves both bounds for general revealed subspaces and requests. The formal version permits earlier fulfilled requests in each expansion. Substituting their expansions in order removes them.

Thus there exist a lower triangular $P$, a fixed matrix $D$ and a table $Y$ of $h$ functions such that $`f^+=Pf+DY`$ on $T$. Rows of $H$ use the initial table. In (29) this gives $`R=f-WDY`$. The inverse is valid for every such choice, including negative coefficients. This is where causality matters. Using arbitrary later unsplit rows for free could destroy invertibility and lose raw rank.

## Paid consequence

Let $d$ be the dimension of the raw functions $`B_iT_a`$ on the chosen subcube in the prefix. Restriction to $T$ preserves it since a nonzero affine row cannot vanish on more than half the subcube. In (29)–(31) take any $d$ independent transformed rows, now allowing local positions of $H$ as well. The table has removed their incoming effect. It has not consumed their physical cost. If $`d\ge1`$ and $`h\le d/4`$, one trial deletes at least

```math
        \left\lceil\frac{d r}{8(h+r)}\right\rceil,\qquad
        r=\left\lceil\frac{d}{4(v+1)}\right\rceil.                             \qquad (39)
```

Indeed all dependence on the $v$ free bits is affine in the raw rows, and the same groups in (31) eliminate the table on $T$. Extend it arbitrarily outside $T$. The expected rank with zeros counted there is at least $`r/4`$ per group by the error estimate. There is no outside term $Z$ on $T$. Each rank there is bounded by the number of responding positions of its own group. Choose a maximizing trial in $T$. This is an exact, zero-repair derivative giving the full smaller hull as in (35). For the whole graph $`d\ge uv`$ by injectivity and the free mixed rows. The argument also applies as soon as a prefix reaches comparable dimension.

For $`v=\Theta(u)`$, $`d=\Theta(u^2)`$, the loss in (39) is $`\Omega(u^3/(h+u))`$. With any fixed choice of the subcube and its patch family the guarantee holds even if the best set $T$ for prediction is used. One can make different choices on different subcubes, but use only one in the child. In particular a graph cannot sustain many raw directions, inactive almost everywhere, just by bringing the same small span into all of them with dense coefficients and predicting every other positive slot from unsplit predecessors.

## At a hypothetical counting record

Write $`L=\log_2(2m)`$. If $`G(j)=O(j^2\log(2j))`$ on an unbounded sequence, take the strict record minima of $`G(m)/m^3`$ up to those lengths. The ratios tend to zero. The record lengths go to infinity, with $`M=G(m)=O(m^2 L)`$ since $`\log(2j)/j`$ is eventually decreasing. At such a record take any nonincreasing first cost to a current length $`n=m-O(L)`$, including the option to do nothing. With $`u=\lfloor n/3\rfloor`$, (35) implies **every** strict count at a register patch is at most $`s=O(u L^2)`$, since otherwise one legal exact child contradicts (1).

The parent threshold is $`t_0=\lfloor m/L^3\rfloor`$. Its common set (28) can have size $`O(u^2/L)`$. Using that bound alone in (39), even with no outside contribution, gives only a guarantee of order $`u L`$. But (28) holds for every smaller threshold as well. Use $`t_1=\lfloor m/L^6\rfloor`$, and the **single** set $`H_{t_1}`$ defined on the entire sign cube, of size $`O(u^2/L^4)`$. Intersect it with the prefix when needed. This retains the no-recovery condition at $`t_1`$ and is contained in $`H_{t_0}`$. No rarity conditional on a subcube is assumed.

For every $`v\ge u/2`$, every subcube of dimension $v$, every $T$, every patch family and every prefix with $`d=\Omega(u^2)`$, necessarily

```math
                       q=\Omega(u^2/L^2).                                   \qquad (40)
```

Indeed if $`h\gt d/4`$ this follows already. Otherwise $`s\ge dr/(8(h+r))`$ forces $`h+r=\Omega(u^2/L^2)`$. Subtract $`r=O(u)`$ and $`h_0=O(u^2/L^4)`$. The same proof allows **any** common space of dimension $`o(u^2/L^2)`$ supplied at the start, including additional rows of one's choice. If the space does not include slots of a gate, process that gate normally.

This conclusion is about **different gates having to split** within each large subcube. Their identities may overlap between subcubes. For instance, partition by $p$ bits into $`K=2^p`$ subcubes with $`p\le u/2`$. One can choose a separate $T$ on each. Total memberships of counted gates in these lists must be $`\Omega(Ku^2/L^2)`$. With at most $`O(u^2 L)`$ positions this requires some positions counted in $`\Omega(K/L^3)`$ subcubes. This is a constraint on sharing, never a sum of physical savings.

There is also a weighted constraint on **which** outside slots reach the groups in the original test. Use the smaller common set above in (30) with a diagonal prediction and just its errors on that set as the common table, so $`h\le |H_{t_1}|`$. With $`d=\Omega(u^2)`$ and full signs, (32) requires total rank $`\Omega(u L^4)`$. By (33)–(34), for every zero-one diagonal orientation and the groups built for that orientation,

```math
        \sum_J \mathbb E\rho_J=\Omega(u L^4),\qquad
        \sum_{j\notin H_{t_1}} c_j\Pr[e_j\ne0]=\Omega(u L^4).                 \qquad (41)
```

Here $`\sum_j\Pr[e_j\ne0]\le s`$. Thus even with the rarer orientation used as the error at each gate, its weighted average number of other groups reached must grow at least as $`\Omega(L^2)`$. Merely counting all nonzero wire coefficients would miss the first inequality. Both (40) and (41) are necessary. A failure on one affordable path at every such record suffices to beat counting.

## Challenge on the exact construction

Take [the capped graph](cap.md) at `5fe353446f7a5c89a46419bfb32630f013661ed7`. On a cell fixing the routing prefix, use the entire control set $H$ from (36) at the start of the sequential test, even for controls used later. Consider the whole graph. For every patch choice and $T$ on this cell,

```math
                    u(u-p-1)\le q\le u(u-p).                                 \qquad (42)
```

For a fixed perturbation orthant across that cell the upper endpoint is attained. Here is a direct check. On every patch each $`z_j`$ has fixed nonzero sign because of the initial absolute values and strict interior of the perturbation ball. Let $`\sigma_j(a)`$ be that sign. All control slots are in the span of the constant coordinate rows $`e_j^\top`$ and the rows $`\sigma_j(a)e_j^\top`$. In the initial clips the remaining width exceeds the magnitude of the next perturbation, so both gap signs are fixed. Variations of those widths are signed sums of the preceding perturbation rows. In the tree the widths are constant, and on the unique selected path the payload rows are unchanged. A clip at zero width may split a coordinate by $`\sigma_j`$. At the cap all residual rows and the variation of the cap itself vanish. The positive arguments of the minima are $`l_u\gt0`$ or $`|z_j|\gt0`$, and the new clips again split by at most the coordinate sign. The constant coordinate rows already belong to the initial span, for example by adding the two slots of each gap whose absolute value gives $`|z_j|`$.

The only outside slots with new variation are the selected leaf's mixed products. Their unsplit rows are $`\theta_b e_j^\top`$. Up to the nonzero sign factor their positive slots are

```math
                      \mathbf1_{\theta_b a_i\gt0}\, e_j^\top .
```

For each $j$ the free $`u-p`$ sign indicators are independent modulo constants on $T$ by affine support. Adjoining a single function $`\sigma_j`$ can cost at most one dimension per $j$. For a fixed orthant it costs none. This proves (42). The large split requirement by itself can therefore hold in the adverse graph. Its extra cost and activity remain decisive limitations. In particular (40) was derived only under the cheap record hypothesis, and (42) does not supply that hypothesis.

## Growth and first gap

For any starting cost $M$, use (35) with the integer bound from (39), or with the actual groups and (33). All first steps and complete replacements are charged in $N$. For $`N\le M`$ the following conditions suffice at the indicated records, taking total loss $`k=O(L)`$ in labels.

* For divergence, one large subcube and prefix as in (40) with $`q=o(u^2/L^2)`$ at each putative counting record would contradict (40).
* For $`f(m)=m^3/L^2`$, a common rank including all remaining errors of $`h=O(u L)`$ in (39) gives $`\Omega(m^2/L)`$ deletions. This suffices since $`M=o(m^3/L^2)`$ at the relevant record lows and the required saving is at most $`3kM/m`$. Cubic by the same reasoning would need a sufficient net guarantee such as $`\Omega(m^2 L)`$. A single greedy test of (39) stops at order $`u^2`$.
* More generally with $`d=\Theta(u^2)`$ the condition $`m^4/((h+m)M L)\to\infty`$ would beat $`AkM/m`$ for **each** fixed $`A\ge4`$ at its records. That condition alone cannot cover arbitrarily large polynomial budgets. A way to amplify (33) and (39) is to use many disjoint groups of physical positions with separate fixed signed combinations of their actual response slots giving affine matrices on a common sign family. For a group with generic rank $`r_J`$, (31) gives $`r_J/2`$ in expectation, or $`r_J/4`$ with a quarter group error. At most one slot per position responds per trial. Thus total weighted rank $R$ with unit capacity per gate gives a deletion of at least $`R/4`$. Here $`R m/(M L)\to\infty`$ suffices for unbounded fixed degrees at their respective records. A uniform $`R\ge\delta M`$ for a constant $`\delta\gt0`$ at every large minimum gives fixed fractional loss and then $`2^{\Omega(m/\log m)}`$ by iterating down to half length with fresh groups after each redesign. No independence between different groups' targets is necessary.

**Open.** There is no proof that such a rank packing, low sequential count or low incoming rank must occur on an affordable path. Distinct positions can be rare, genuinely two-sided, and reused across groups and sign cells. The [separate comparison](sharing.md) tests when one actually needs this reuse, including in lifts. Upper bounds on the sequential count may be sought by exhibiting a small common table and causal formulas, without computing optimal weights.

## Verification

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-erasure
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Causal.lean")
node graph/github_math.cjs "$d/causal.md"
```

Both Lean reports list only `propext`, `Classical.choice` and `Quot.sound`. The circuit interpretation, use of (31), estimates and example are hand deductions.
