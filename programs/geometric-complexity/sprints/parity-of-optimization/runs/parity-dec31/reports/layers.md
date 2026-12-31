# Distinct predecessors on one trace, and how they overlap

**Supervisor finding on [signed reuse](../../../../../OBLIGATIONS.md).** At one price, a polynomial-size parity graph requires order $`n^2`$ tied comparisons in a basis. They split into order $n$ groups of order $n$ each. Within **each group**, every comparison can be allotted order $n$ distinct, strictly resolved earlier maxima on the same trace, with no repeats inside the group. After stopping at $h$ arbitrarily marked wires, the same conclusion holds after discarding fewer than $`2h`$ comparisons per group for $`h\gt0`$. The total number of allotted uses for small linear $h$ is at least order $`n^3`$.

Counting these uses as physical maxima fails a local test. **Only order $`n^2`$ maxima suffice for the simultaneous requirements on this slice.** The example misses whole required walls. The unrestricted size question stays Open.

## One price and three readings of earlier work

Use a single graph of $s$ binary addition and maximum gates, with $g$ maxima, on the $`N=n(n+1)/2`$ prices and zero. Count gates once with arbitrary reuse, depth, repetition and redesign. Require exact intermediates and output parity on every signed integer price, with no bound on the even lattice summand.

Use the [paired fields](paired-fields.md#a-family-with-many-separated-coordinates) of revision `b1a3839412032648ad18c284c7760fecce47e8f9`. Take the largest even $m$ with $`5m+2\le n`$. Reserve two spares. Choose one admissible generic center per copy table $`\sigma\in\{0,1\}^{m\times m}`$ as there. Only selector singles, selector by payload and selector by auxiliary prices vary in the slice. For the centers use the perturbations by the normals in (2) of that note. The empty word is a strict winner upon lowering all selector singles slightly.

Resolve ties coherently. The binary record of a tied comparison is the difference of its input slopes on the selector by payload fields, reduced modulo two. The [integer equations and spanning argument](paired-fields.md#why-the-binary-conditions-survive-projection) give the following facts for **every** resolution.

* All records belong to $`W_\sigma`$, and together they span it. In each of $m$ rows this space has an independent copy of a fixed binary space $V$ of dimension $`k\ge m/2`$. Each coordinate sits on the copy selected by the corresponding table bit. Every nonzero row fixes at least $`\Delta=\lfloor m/1024\rfloor+1`$ of these bits.
* Sum the two copies in each position. Use any fixed $k$ coordinates that identify a member of $V$. For each of these coordinates, reading it in all rows defines a fixed linear projection to $m$ bits, independent of the table.

Call $j$ tied comparisons **separated** if their records are independent after one such projection. In fact the test below permits any fixed projection reading one linear functional per row. No union over projections is needed.

Every basis of $mk$ records splits into $k$ groups of $m$ separated comparisons. Form the square invertible matrix whose columns are the basis records read by the $k$ projections stacked in order. Expand its determinant by row blocks of size $m$. At least one partition of the columns has all $k$ corresponding square minors nonzero. Every subset of each group is separated. The partition can depend on the resolution.

From the two inputs of each selected comparison, stop at any of $h$ marked wires, even at a starting input. A different path can still reach work behind a mark. Define the following measurements.

1. **Resolved trace.** Take both inputs at additions and the chosen input at maxima. Count the distinct unmarked maxima visited in the union.
2. **Strict part of that trace.** Count only visited maxima strict at the center. Here tied slots are resolved by one independent fair bit per physical maximum, shared on all uses.
3. **Variation within one winner.** Take both inputs at all gates, with the same stopping rule. Let $Y$ be the open region of the slice where the empty word strictly wins. Across its full-dimensional common linearity cells, each wire has a function giving its binary slope on the measured fields. Take its class modulo constant functions as one column. Count the rank of the visited maximum columns modulo the marked columns. Here use references from **any one** cell of $Y$ incident to the center. Ties throughout an open cell have identical measured slopes, since the corresponding coordinates vary freely there.

For the third measurement, differences from any one cell give an equivalent matrix of columns. This convention handles coincident walls on the restricted slice. The rank is taken over the binary field, using one coefficient per physical column across all cells and fields.

## Finite estimate

For $`0\le h\lt j\le m`$, the probability on a uniform table that **some** separated selection, mark set and allowed reference have measurement at most $d$ is at most

```math
          2^d g^j(s+N+2)^h 2^{-\Delta(j-h)} .                          \qquad (1)
```

In the second case the probability includes the fair bits and the selection may depend on them, with those bits supplying the one reference. The first and third bounds permit choosing the reference adversarially within their stated domains.

**What the fixed part reveals.** Suppose at fixed names the $j$ records as a linear map on $`\mathbb F_2^j`$ have the form

```math
                        P+ZR .
```

Here $P,R$ are fixed, $R$ has $h$ target coordinates and $Z$ may vary. Take $`U=P(\ker R)`$. At any successful table this space lies in $`W_\sigma`$. Since some row-by-row projection is injective on the $j$ records, it has rank at least $`j-h`$ on $U$. Consequently $U$ is nonzero on at least $`j-h`$ distinct rows. This conclusion only uses the support of the **fixed** space $U$, regardless of which projection works.

In every such row take one vector of $U$ nonzero there. Its occupied copies prescribe at least $`\Delta`$ table bits. The rows use disjoint positions. Every successful table must agree on all these bits, giving the last factor in (1). This uses [elimination of marked values](cut-rank.md#decoding-with-free-marked-columns) with the minimum weight property. There is no loss for recording individual projections, bases or orders.

**Resolved trace.** List the $j$ comparison names and up to $h$ marked wire names, padding unused entries by a blank. Inspect both starting inputs in fixed order and visit each unmarked wire only once. At the first visit to a maximum consume a bit specifying the chosen slot. Up to $d$ visits require at most $d$ bits, padding to exactly $d$. This fixes all linear expressions with marks treated as formal inputs. Their actual slopes give $Z$. The preceding estimate and a union bound give (1).

**Strict trace.** As in the [two-string test](pivot-cuts.md#why-a-charged-bit-is-a-physical-comparison), sample a second independent fair string. On success choose one witnessing list of comparisons and marks using the table and first string. The second string agrees with the genuine winners at all visited strict maxima with probability at least $`2^{-d}`$. Form a combined string from the first at tied maxima and the second elsewhere. For each table the combined string is uniform, so it is independent of the table. Upon agreement it reproduces the trace up to the marks. For a fixed combined string and names the same formal substitution gives fixed $P,R$. Apply the support estimate and divide by $`2^{-d}`$. No location list for strict maxima is required.

**Variation.** For fixed names traverse both slots everywhere up to the marks. Retain unmarked maxima in topological order exactly when their columns increase the rank modulo the marks and the previously retained columns. The retained set is fixed by the names and $Y$. At rank at most $d$, record one choice bit per retained maximum on the reference cell. On all cells with this bit string every visited slope is a fixed vector plus a fixed linear combination of the marked slopes. Indeed an input is constant, an addition combines expressions and a retained maximum uses its indicated slot. At a dependent maximum subtract the indicated combination of earlier retained and marked slopes. The remainder is constant on the whole region by the definition of a column. Even a later mark can be used as a formal input. Thus there are at most $`2^d`$ pairs $P,R$ and (1) follows.

## Simultaneous allotments

Write $`a=\lfloor\Delta/8\rfloor`$. Suppose $`a\ge 4`$ and $`s+N+2\le 2^a`$, eventually true for every polynomial size. For $`2h\le j`$, (1) with $`d=aj`$ is at most $`2^{-aj}`$. Summing over all $j,h$ in this range and the three measurements gives at most

```math
                 3\sum_{j\ge1}(j+1)2^{-aj}\le 12\,2^{-a}.
```

Thus there is a single center where the first and third measurements exceed $`aj`$ simultaneously for all their references and the second is at most $`aj`$ with probability at most $`12\,2^{-a}`$ over tie choices. Indeed minimize the sum of the two failure indicators and the conditional failure probability. Fix one successful fair resolution. It need not itself be a limiting cell. All three comparisons of cost use the same center, with separate permitted references and partitions.

For each measurement and its partition, fix a group and any $h$ marks. Write $`f(B)`$ for the count or rank of the union of predecessors for the comparisons in $B$ after the stops. Every nonempty subset of size at least $2h$ has $`f(B)\gt a|B|`$. If some subset has positive deficit $`a|B|-f(B)`$, remove one of largest deficit. Otherwise remove nothing. The removed set has size strictly less than $2h$ when $`h\gt0`$, and is empty for $h=0$. Every remaining subset $D$ satisfies $`f(D)\ge a|D|`$, by subadditivity on the union of $D$ with the removed set and maximality of the deficit.

Consequently one can allocate $a$ distinct earlier maxima per remaining comparison, with no repetition in that group. In the rank case all allocated columns are independent modulo marks. To see this, for the counting cases give each available physical maximum its own formal basis vector. For rank use the actual columns in the quotient. Repeat each request $a$ times. Every sublist has union of rank at least its length. Induct on the number of requests. If a nonempty proper sublist attains equality, serve it first and quotient by its span. The rank condition survives for every remaining sublist by adjoining the tight one. If all proper nonempty inequalities are strict, take any nonzero vector for the first request and quotient by it. Every remaining rank drops by at most one. The singleton case is immediate.

For $`h\le m/4`$, the total allocation is at least $`akm/2`$ across the $k$ groups. This counts uses at one center. The same earlier maximum can serve different groups.

## A shared control on the same slice

It is possible to reach the quadratic scale of **physical maxima** for these tests while missing whole walls. Use the first spare single $`t=-1`$. For each selector by payload price $p$ keep two physical maxima, shared across all basis members,

```math
                \max(5p+2t,0),\qquad \max(4p+2t,0).
```

Near the template their difference is $p$ for an allowed copy and zero for a forbidden copy, since $p$ is initially one or zero respectively. All these comparisons are strict. For each selector and a fixed basis member $x$ in its row, include both differences for every occupied position, one for each copy. Add the selector single, the selector by auxiliary fields for a fixed legal auxiliary choice, and $`|x|t`$. The last term is exactly the fixed remainder of the word score on this slice. Indeed at the template the word ties zero and the selected selector by payload prices sum to $`|x|`$ while all other varying fields of that word are zero. Put all positive terms in one slot and all terms being subtracted in the other. Compare the slots. Only raw inputs, zero, additions and binary maxima are used.

On an open patch of the slice about each center this gap is the word score. At the center these $mk$ comparisons tie with precisely the required projected basis. All other maxima are strict. Thus the hypotheses used in the counting argument hold on these patches. There are $`4m^2+mk`$ maxima and $`O(m^3)`$ additions even with separate sums. All comparisons can feed a doubled sum. The second spare price is never read, so every generic wall requiring that component is missed. This is a failure test for the **local predecessor charge**. It supplies neither a parity graph nor full relative neighborhoods outside the chosen slice.

A cost argument through these allotments needs to control reuse by the same physical predecessors across groups and beyond the sampled faces. Even forbidding all reuse between groups would give only a cubic charge here. A sufficient reopening would instead derive, for every size $s$ valid graph after polynomial redesign, a table-by-table choice of $j$ separated comparisons and $`2h\le j`$ marks with resolved count at most $`j(1+\log_2(s+2))^b`$ for an absolute $`b\ge1`$. The first measurement would exclude $`\log_2(s+2)=o(n^{1/b})`$ on unbounded lengths, since the redesigned size still meets the displayed size threshold. This premise is unproved. A low count must use the full geometry in justifying the redesign. The control defeats the inference from the slice alone.

## Attribution and replay

This combines [strict trace counting](pivot-cuts.md) at `cafed82d20efa546b252eb9988c7e8fd0aaddd82`, [rank after cuts](cut-rank.md) at `39e710669038f5df34c6bd2abe4effc979309b6e` and [many rows](many-rows.md) at `e7be004d51b2d7ecf98dab5b3d245d13b7501d81`. The determinant expansion and independent representative argument are standard. The rule of one group per projection limits the disjointness conclusion. There is no independent verdict, priority claim, class conclusion or exclusion for general affine circuits.

[Lean](Layers.lean) checks the projected dimension after stopping, count of fixed coordinates, deficit removal, exponent margin and strict field identity. [Exact replay](layers.py) checks all 20,160 invertible binary matrices of order four, 26,784 complementary block choices, 214,272 port tests and 4,096 neighborhood tables. On the two-selector six-position example, 4,096 tables give 32,768 tied records and 72 visits to just 48 earlier maxima per table. The price realization, partition, counting and representative arguments retain written steps. The finite examples test the identities without requiring the asymptotic size threshold.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/layers.py"
node graph/github_math.cjs "$r/layers.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/Layers.lean"
)
```
