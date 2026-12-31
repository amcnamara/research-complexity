# How many shared outputs can be treated as free?

**Alignment result · signed.** In the [paired-fields test](paired-fields.md) a quadratic number of physical comparisons still need exponentially many different records when the number of free outputs is **linear** in the input length. Even with $`O(n^{2-\delta})`$ free outputs for any fixed $`0\lt\delta\lt1`$, the required number of records per such comparison is $`2^{\Omega(n^\delta)}`$. One can also discard a separate fixed space of small enough dimension of order $`n^\delta`$ per label. These assertions are for polynomial-size valid graphs. A local example permits two records per comparison at a quadratic budget of free outputs. **The physical size question stays Open.**

## Setup and finite estimate

Use [the published test](paired-fields.md#a-family-with-many-separated-coordinates) at `b1a3839412032648ad18c284c7760fecce47e8f9`. All prices are signed, all intermediate values exact, only coordinate inputs and zero, binary maximum and addition, unlimited sharing and depth, arbitrary lattice residual. A single graph must be valid for every integer price at its length. Count each physical gate once, including each of the $g$ maxima.

Take $m$ selectors and $m$ doubled payload positions. One table $`\sigma\in\{0,1\}^{m\times m}`$ fixes the allowed copy at each selector times payload position. At the indicated generic tie center the projected input slope differences of the physical tied maxima, modulo two, lie in and span $`W_\sigma`$. Its $m$ rows are independent copies of the same binary space $V$ of dimension $`k\ge m/2`$ and minimum nonzero weight at least $`\Delta=\lfloor m/1024\rfloor+1`$. Each nonzero row fixes at least $`\Delta`$ bits of the table. These are **actual** input differences. The integer equations using selector times auxiliary coordinates are essential to their membership.

For each maximum list at most $K$ binary subspaces of dimension at most $d$. A record is covered if subtracting a vector in a common space of dimension at most $h$ puts it in one of its listed spaces. Choose the common space freely after the table, center and references. It can absorb all contributions through any $h$ marked wires, with the same marked wire free on every path. Write $`\rho`$ for the rank of the covered **original** records. For integers $`1\le c\le k`$ and $`0\le h\lt j\le cm`$, a uniform table satisfies

```math
 \Pr\left[\text{some choices give }c\rho\gt (j-1)k\right]
 \ \le\ (gK2^d)^j\,2^{-\Delta\lceil (j-h)/c\rceil}.                      \qquad (1)
```

The earlier argument canceled $h$ directions in $`h+1`$ records, obtaining one nonzero row. The gain here comes from forcing simultaneous nonzeros in many different rows.

**Proof.** On the span of the covered originals choose $`\rho`$ independent coordinate functionals from the measured coordinates. This is possible since all coordinate readings together separate the space. Each row supplies at most $k$. If their counts are $`a_i`$, then

```math
 k \sum_i \min(c,a_i)\ge c\sum_i a_i=c\rho .
```

In the event on the left of (1), take $j$ of those coordinates, with at most $c$ per row. Their readings on the covered originals have rank $j$. Take $j$ actual covered records with invertible readings there. Fix one explanation of each by a listed part and a correction.

Use these $j$ readings as coordinates on the span of the selected records. The correction now gives a linear map from $`\mathbb F_2^j`$ into the common space. Take at most $h$ coordinate unit vectors whose images span that map's image. Its value at the all-ones vector can be canceled by adding a combination of just these units. The resulting vector is still one on at least $`j-h`$ of the readings. In the original space this gives a vector in $`W_\sigma`$ and in the sum of the $j$ listed spaces. At least $`\lceil(j-h)/c\rceil`$ rows are nonzero.

A possible fixed vector in this sum either fails the copy test or specifies at least $`\Delta\lceil(j-h)/c\rceil`$ independent bits of the table. There are at most $`2^{dj}`$ vectors in the sum and $`(gK)^j`$ choices of lists and entries. No additional union over witnesses, common spaces or pivot coordinates is needed. This proves (1).

## Variation after corrections

Take $m$ even, $`j=cm/2`$, $`h\le cm/4`$ and $`l=\lfloor\Delta/(8c)\rfloor\ge1`$. Suppose $`g\le2^l`$. With $`K=2^l`$ and $d=l$, the right side of (1) is at most

```math
             2^{3lj-\Delta j/(2c)}\le 2^{-\Delta m/16}.
```

For any fixed lists, outside this exceptional fraction the covered rank is strictly below $`mk/2`$ for every choice of the common correction. Select one center, one reference resolution, and any allowed common correction per table, together with a correction to each record. Even on any collection of tables of fraction larger than the displayed bound, **more than half of** $`mk`$ **distinct maxima** must each have more than $`2^l`$ distinct nonzero residuals modulo any one fixed space of dimension at most $`l-1`$ chosen for that maximum. Otherwise at every label with few residuals, take the inverse images of their lines in its quotient, or just the kernel if there are none. These are legal lists, chosen once for the entire collection. Every table in it would have at least half of an original basis covered, a contradiction. This reasoning permits fitting all the lists after seeing the collection.

For any fixed linear allowance $`h=O(n)`$, take the largest fitting even $m$ and a sufficiently large constant $c$. For the subquadratic power allowance take $`c=\max(1,\lceil4h/m\rceil)`$. Then $`c=O(n^{1-\delta})`$ and $`l=\Omega(n^\delta)`$ in the latter case. In both regimes $`g\le2^l`$ holds eventually for every polynomial-size graph. This counts variation within each gate and leaves the size question open.

## A boundary test using actual wires

To see a limitation at the quadratic scale, take $m$ divisible by four and use $`m/4`$ checks instead of $`m/2`$. In the [same counting proof](paired-fields.md#a-family-with-many-separated-coordinates) the bound at weight $w$ becomes $`(256e w/m)^w`$. Thus one can take $`\Delta=\lfloor m/4096\rfloor+1`$ and $`k\ge3m/4`$, still using at most $`2m`$ auxiliary bits. Use the [local failure test](paired-fields.md#why-this-still-misses-cost) on one patch per table. Its strict masks make a tied comparison for each selector and basis member, with one nonzero copy coordinate for each occupied bit in that row.

For every selector $i$ and position $a$, denote the two raw selector-product fields by $`p_0,p_1`$. Include one physical sum $`z_{ia}=p_0+p_1`$. Where a raw price $`p_b`$ is the **value being masked** for this pair, use its exact signed expression $`z_{ia}-p_{1-b}`$. Use raw prices in the sign tests. This changes no local difference and costs only polynomial overhead. In a resolved strict mask the signed difference transmits its value with coefficient one on selection, zero otherwise. The other mask terms cancel identically. This holds also for the formal variable replacing the sum output.

At each table choose the majority copy separately in each selector row. Mark just the sums at positions disagreeing with the row majority, at most $`m^2/2`$ wires in all. After stopping there, every selected minority entry reads $`-p_{1-b}`$ in the residual. Modulo two it therefore reads the majority field. The same mark choices work for every basis member together. Each designated label now has at most **two** residual records over all tables, while the original rank is at least $`3m^2/4`$. All mask comparisons are strict on the patches. The test misses entire walls involving a spare bit. It shows why the variation conclusion cannot extend to all quadratic budgets on the sampled data alone. It does not certify anything about a minimum valid graph.

## Limit and verification

For example, a sufficient reopening premise for $`h\le cm/4`$ with $c$ constant would bound the list width after polynomial redesign by $`2^{(1+\log_2(s+2))^a}`$ for an absolute $`a\ge1`$, with $`d\le l`$ and covered original rank at least $`mk/2`$ on even a fixed positive fraction of the tables. Equation (1) would force $`\log_2(s+2)=\Omega(n^{1/a})`$. Here $s$ is original physical size. Showing large costs on a particular presentation cannot defeat a premise allowing redesign. The first missing operation remains a physical upper bound from shared work on all required walls.

Compared with [the slice rank estimate](cut-rank.md), (1) counts descriptions of the actual records and does not require counting ancestors at all. [Lean](ManyRows.lean) checks the cap inequality, cancellation given a spanning coordinate set, spread and exponent arithmetic. [Exact replay](many_rows.py) checks 67,150 cap patterns, 32,768 correction maps and 1,792 residuals under the majority cut. The geometric realization is inherited from paired fields. Basis selection, application of the finite union bound, the physical control and rates retain written steps. No priority, independent verification or class conclusion is claimed.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/many_rows.py"
node graph/github_math.cjs "$r/many-rows.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/ManyRows.lean"
)
```
