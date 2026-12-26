# A loss for all independent-coordinate restrictions

Let $h$ be the physical side and $b$ the common side of the smaller designated seeds. Count vertices per shore. For all sufficiently large $b$ define

```math
L(h,b)=\min\{\log_2 b,\ (\log_2 h)/\log_2 b\}.
```

**Necessary bound.** If a restriction of the $`3h`$ slots gives an AND of $t$ independent $`F_b`$ functions on their whole cubes, then

```math
t b\, L(h,b)=O(h).
\qquad (7)
```

The constants refer to the one fixed sequence. In particular the density $`tb/h`$ vanishes for every $`b\to\infty`$ with $`\log b=o(\log h)`$. In the range $`(\log b)^2=O(\log h)`$ the price per copy is at least order $`b\log b`$. All logs below are binary.

## From branch sets to a small-diameter subgraph

By [the test](test.md) and [the pinning lemma](pins.md), the physical graph contains disjoint minor models of $`D_r`$ with at most one vertex missing from each. Each $`D_r`$ has $`m=6r^2=\Theta(b)`$ vertices, maximum degree at most $`\Delta=27`$ and edge expansion at least $`\alpha=1/96`$. For one model let $w$ be the sum of sizes of its disjoint connected vertex sets. Different models have total cost at most $`2h`$.

We give the pruning step explicitly because a single very large connected set could prevent lifting a model of low average cost. Discard the missing vertex if any and all logical vertices whose sets have more than $`A w/m`$ physical vertices. Fix $A$ large enough that this initial discard has size at most $`\alpha m/(32\Delta)`$ for all large $m$. This follows from the bound $`1+m/A`$. While a nonempty set of at most half the remaining logical vertices has fewer than $`\alpha/4`$ times its size in edges to the rest of the remaining vertices, discard it as well.

The total discard cannot first reach $`m/4`$. At that step its size would be between $`m/4`$ and $`3m/4`$. At most $`\alpha m/32`$ boundary edges could come from the initial discard and fewer than $`3\alpha m/16`$ from the subsequent steps together. This contradicts (4) applied to the smaller side. Thus a core of order $`m'\gt 3m/4`$ and edge expansion at least $`\alpha/4`$ remains. It has diameter $`O(\log m)`$ since balls up to half its order grow by a factor of at least $`1+\alpha/(4\Delta)`$ and any two larger balls intersect.

Let $X$ consist of the core's physical sets, their internal edges and one witnessing physical edge for each logical core edge. This is a connected subgraph with

```math
|V(X)|\le w,\qquad
\mathop{\mathrm{diam}}\nolimits X=O((w/m)\log m).
\qquad (8)
```

Indeed a logical path uses at most the size of each visited physical set in steps, including its outgoing edge. The final set needs no outgoing edge.

## Charging a model

First set aside cores entirely contained in the exceptional vertices from [the partition lemma](local.md). Their **total logical order** including the discarded portions is $`O(h^{5/8})`$, since each core retains more than three quarters of its vertices and all its nonempty physical sets are disjoint across models.

For every other core, if its physical diameter exceeds $`\gamma\log R`$, (8) already gives $`w=\Omega(m\log h/\log m)`$. Here $`R=\lfloor\sqrt{h/C}\rfloor`$ so $`\log R=\Theta(\log h)`$ eventually.

Otherwise apply the partition lemma to $X$ with $`d=\lfloor c_0\log m\rfloor`$ for a sufficiently small absolute $`c_0\gt0`$. Each part then contains at most $`m'/2`$ physical vertices. Choose one representative per logical core vertex in its own connected set. Partition the logical vertices according to the parts of their representatives. Summing core expansion over these parts gives at least $`\alpha m'/8`$ crossing logical edges after dividing by two.

For a logical edge join the two representatives by a simple path inside their sets and the witnessing edge. Every crossing logical edge gives a path using at least one crossing physical edge. Each internal physical edge can be used by at most $`\Delta`$ such paths since only one logical vertex owns it. Each witnessing edge is used only once. Thus

```math
\alpha m'/8\le \Delta K_2 w/d,\qquad w=\Omega(m\log m).
\qquad (9)
```

Combining the two cases and summing over disjoint models proves (7). The set-aside term costs at most $`O(h^{5/8}\log h)=o(h)`$, since $`b\le h`$ by the slot count. The same proof permits unequal sides $`b_i`$ above a fixed onset and at most $h$, giving $`\sum_i b_i L(h,b_i)=O(h)`$.

## Consequences of the quantifiers

Write $`x=h/t`$. When $`x\to\infty`$ and $`\log x=o(\log h)`$, a claim $`b=\Omega(x)`$ along even one such sequence contradicts (7), since $`b\le x`$ and both terms defining $`L(h,b)`$ diverge. This disproves the proposed universal constant density. Taking $`t=\lfloor h/\log h\rfloor`$ already suffices. The test works for all choices of pins, independently of whether the pinned graph is connected. The same proof applies to bounded-congestion path placements with a fixed congestion factor by replacing each physical vertex by a fixed number of clones, supplying all local links and all lifted edges. This only multiplies the fiber size and degree in the local lemma by constants. Use separate clones per interior visit and per endpoint to obtain a minor model.

At $x$ polynomially large in $h$ the second term in $`L(h,b)`$ can stay bounded. No loss at every growing $t$ is inferred. Arbitrary repeated-variable projections, positive preprocessing and general computations of the answer need not induce (2).
