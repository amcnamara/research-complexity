# Why a failing panel need not have a small failing subset

**SYNTH · [slack](../../../../../../OBLIGATIONS.md) · structural countertest · author argument.** In [KERNEL, (2)](../sf-kernel/deficit.md) every two distinct panel rows obstruct a common small shift on a particular full cone. On the **same bodies**, after a paid change of presentation, every set of at most $`\lfloor D^{1/8}\rfloor`$ selector prices admits a single shift with zero loss there, even for the columns of **all** words. The claim holds for every starting pair. The unrestricted cubic decision remains open.

The same change also permits an exact simultaneous tightening for each such set and prevents a profitable redistribution of physical multipliers from a law on that set. This includes changes of the chosen set after both lifts. The fixed data are the bodies, all physical inequalities, all support certificates and the full matrix. The shift and tightening witnesses can change between sets. Nothing here transfers the union of the successful rows to one witness.

## Statement and cost

Use the [sprint](../../../../SPRINT.md) model. Write $`C=C_n`$ for the hull of the singles and pair products $`p(x)`$ of binary words and $`D=n(n+1)/2`$. Take arbitrary real lifts of a nonempty polytope $Q$ and $`R=C+Q`$, with $a,b$ inequalities, free equations, affine outputs and possibly unbounded fibers. All prices have their original supports. Let $`W_0`$ be the set of distinct prices with score $`-(z-\sum_{i\in A}x_i)^2`$ as $z$ and nonempty $A$ range over **all** panels. Thus $`h_C(w)=0`$ on $`W_0`$. Work at sufficiently large sizes. Put

```math
 N=|W_0|,\quad t=\lfloor D^{1/8}\rfloor,\quad
 l=1+\lceil t\log_2 N\rceil,\quad g=1+3Dt^2 l .
```

Because $`|A|\le4\lceil24\log_2 D\rceil`$, we have $`\log_2 N=O(\log^2 D)`$. The following lower-bound stress test costs at most

```math
                  2a+b+D+3+2g .                                             \qquad (10)
```

This stays $`o(D^{3/2})`$ if the starting cost does, since $`g=O(D^{11/8}\log^2 D)`$. An initial coupled padding would replace $`2a+b`$ by at most $`2a+3b`$. The test preserves the supplied bodies and never assumes inexpensive starting lifts.

For the resulting presentation choose one set of optimal support multipliers on $`W_0`$. Complete the two separate blocks with any extra prices, including all required relative facet rows in the affine hulls. Use one feasible preimage per original column across all rows. For every nonempty $`S\subseteq W_0`$ with $`|S|\le t`$ the following hold at once.

* **Physical redistribution.** For every law supported on $S$, every new price receiving a nonnegative allocation of the positive multipliers with the same physical totals lies in the nonnegative cone of $S$. This tests even the weak necessary price identity [in (8)](prices.md#3-general-allocations-on-the-physical-inequalities).
* **Common shift.** The full-matrix offset minimum is zero for this law, allowing signed dual vectors on all challenged prices. One shift reaches zero on all of $S$ and keeps all words. This includes any extra sparse columns of the brief.
* **Reoptimized support.** For every $`q\in Q`$ one choice of preimages for all $`q+p(x)`$, fixed across $S$, permits tightening the positive bounds to the maxima on these choices. The new support at every $`w\in S`$ is exactly $`w\cdot q`$. Each tightening uses the same original lift. There is no claim of simultaneous exactness on the union of different sets.

## 1. One list of tests for all small sets

Let $`d_j`$, $`1\le j\le D`$, be the word images of weights one and two. They are a basis by reading pairs first, then singles. Put $`H_j(w)=-w\cdot d_j`$ on $`W_0`$. The alphabet is $`\{0,1,4\}`$. The selector singleton gives one on each row, so $`\sum_j H_j\ge1`$.

There are $l$ colorings of $`W_0`$ by $`t^2`$ colors such that every $S$ under test has a coloring injective on it. For a fixed set, an independent uniform coloring has collision probability at most $`\binom t2/t^2\lt1/2`$. There are at most $`N^t`$ nonempty sets by allowing repetitions in a list. The union bound gives existence. Fix the colorings once.

Form the $g$ nonnegative columns of $G$ on $`W_0`$ from the following functions, including all colors, basis indices and symbols for each coloring $h$.

```math
 G_{h,c,j,v}(w)={\bf1}_{h(w)=c}{\bf1}_{H_j(w)=v},
 \qquad G_0(w)=\sum_j H_j(w)-1 .                                            \qquad (11)
```

For fixed $h,c$, the sum over $v$ is independent of $j$. For fixed $h,j$, the sum over $c,v$ is one and the sum weighted by $v$ is $`H_j`$.

## 2. A physical test with fixed optimal multipliers

Use [the redundant disjunction](prices.md#3-general-allocations-on-the-physical-inequalities) of $R$ with its subset $`Q+K`$, where $`K=\mathrm{conv}(0,d_1,\ldots,d_D)`$. At weight one for this second piece impose the following lift of $K$, homogenizing the simplex cap by that weight in the disjunction.

```math
 \lambda\ge0,\qquad \sum_j\lambda_j\le1,\qquad
 y=\sum_j\lambda_j d_j,\qquad z'\ge0,\qquad Gz'=\sum_j\lambda_j H_j .
 \qquad (12)
```

This is the same simplex because each $`H_j`$ has the nonnegative coefficient vector from (11) at any one coloring. The additional inequalities are real physical rows. The disjunction including the original negative lift costs $`2a+b+D+3+g`$. The remaining $g$ in (10) pay for Section 3. At zero weight a recession vector has zero output, as in the cited disjunction proof.

For every $`w\in W_0`$, choose optimal multipliers in the two original lifts. In the simplex use row $`G(w,:)`$ on $`z'\ge0`$ and zero on all simplex bounds. This gives the support identity on the whole disjunction. Indeed, at weight $`\alpha`$ on the second piece, the two original blocks contribute the slacks for $`(1-\alpha)h_R(w)`$ and $`\alpha h_Q(w)`$ at their scaled outputs. These support terms sum to $`h_R(w)`$. The remaining slack is $`-w\cdot y=(Gz')(w)`$. Use zero on the two weight bounds and on the inequalities of Section 3. All panel certificates are now fixed.

Let the redistributed price labels be $B$ and write $`p_B`$ for a price. The allocations are nonnegative and conserve each physical total for a law $`\pi`$ on $S$. The simplex bounds and the Section 3 inequalities receive zero. Write $`x_B`$ for the allocations on $`z'\ge0`$. For any feasible (12) at weight one, compare with the zero simplex lift at weight one, holding the other blocks fixed. By the price identity on feasible differences,

```math
              -p_B\cdot y=x_B^\top z'.                                     \qquad (13)
```

The extra variables of Section 3 can move with the output and have zero allocation. Fix a coloring $h$ separating $S$.

**One mass for all coordinates.** For every $B,c$ the quantity $`m_{Bc}=\sum_v x_B(h,c,j,v)`$ is independent of $j$. To see this, set every $`\lambda_j=1/D`$. Use coefficient $`1/D`$ on $`G_0`$ and, for each color $c$, coefficient $`1/D`$ on all symbols of **any one** index $`j(c)`$ in that color, zero elsewhere. This represents $`(\sum_jH_j)/D`$. Changing just $`j(c)`$ gives the same feasible output. Subtract the two instances of (13). This argument uses actual preimages of one point and does not assume the equations give the affine hull.

Each occupied color has a unique support row $`w_c`$. Conservation makes every allocation in that color zero except at $`v=H_j(w_c)`$, separately for each $j$. Empty colors have zero allocation throughout. Now set $`y=d_j`$ in (13) and use the vector with coefficients $v$ on $`(h,c,j,v)`$ and zero elsewhere. It gives

```math
 -p_B\cdot d_j=\sum_{c\ \mathrm{occupied}}m_{Bc}H_j(w_c),
 \qquad p_B=\sum_{c\ \mathrm{occupied}}m_{Bc}w_c .                          \qquad (14)
```

The second equality uses the basis and the common masses. Hence $`h_C(p_B)=0`$. The physical assertion is for these fixed optimal multipliers, without imposing any restriction on the new allocations beyond conservation, nonnegativity and (13).

**Off-panel dual mass.** For any full-matrix split in [MATRIX (3)](../sf-matrix/proof.md), the positive block gives an allocation by linearity on all price rows, with price $`p_B=\sum_w f_B(w)w`$. Its total uses only $S$, even if an individual signed vector has support elsewhere. Thus its objective $`\sum_B p_B\cdot c_B`$ is at most zero. Putting all mass at the origin attains zero. The [reviewed LP duality](../sf-check/review.md) applies verbatim with all word columns, since feasibility uses one translation and the origin is present. The uniform law on $S$ therefore gives an attained shift zero on each of its rows by nonnegativity there. No preimage is chosen per cell.

## 3. A common choice across the requested rows after tightening

This separate test uses the [earlier additive comparison, Section 2](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red/replacement.md) on the same presentation. For any output $y$ write $`H(y)(w)=-w\cdot y`$ on $`W_0`$ and choose a linear map $J$ with $`GJ(y)=H(y)`$ using the basis in (11). Append variables $u$ with $`Gu=H(y)`$ on the **full positive output** and $`u\ge-M\mathbf1`$. A finite $M$ covers $`J(R)`$ by boundedness, so all original outputs remain. Increase it once below. There are $g$ inequalities, independent of the number of sets tested.

Fix $S$ and a separating coloring $h$. In each occupied color take $`w_c`$ as above. In every other nonempty color choose an arbitrary row of that color. Ignore colors with no rows at all. Write $`p(x)=\sum_j a_j(x)d_j`$ and take $`L\ge\max_{x,j}|a_j(x)|`$. On column $`(h,c,j,v)`$ put the common coefficient $`d(h,c,j,v)=L|v-H_j(w_c)|`$, zero on all unused indices. It gives $`Gd=0`$ on $S$.

There is a nonnegative vector $`z_x`$ with $`Gz_x=H(p(x))+Gd`$. For the same indices put

```math
 a_j(x)(v-H_j(w_c))+L|v-H_j(w_c)|
```

and additionally put $`H(p(x))(w_c)`$ on all symbols at one fixed basis index of each color. Use zero elsewhere. The displayed coefficient is nonnegative. On any row in the color, the differences sum to $`H(p(x))(w)-H(p(x))(w_c)`$ before the absolute terms. The additional coefficient restores the constant, proving the identity even at rows of every other panel.

For the column $`q+p(x)`$ keep any preimage in the disjunction at weight zero on the second piece. Use $`u=z_x-d+J(q)`$. This satisfies the new equations. Choose $M$ before testing to cover every such choice, possible by finiteness of the sets and words and compactness of $Q$. For each fixed $S,q$ tighten every inequality to the extrema on these preimages. The tightened bounds imply $`u\ge-d+J(q)`$. Multiplying by $G$ yields $`-w\cdot y\ge-w\cdot q`$ for $`w\in S`$. Equality is attained at the retained origin translated by $q$. The whole set of translated columns remains feasible at once. The argument does not transfer an optimizer from one tightening to another.

## 4. The failed substitution on one pair

Start with any hypothetical sequence of total cost $`s=o(D^{3/2})`$. Apply the [RED test](../sf-red/faces.md) at cost at most $`13s`$, if desired, **before** [KERNEL](../sf-kernel/deficit.md). Its extra vertex obstruction survives the subsequent common addition on the selector restrictions it covers. KERNEL gives a supplied full cone of width at most $`13s+4n^2`$ and, at its scale parameter above three, no two distinct rows of any one panel have unit residual together. This is conditional on those author arguments.

Keep the resulting bodies. Their supplied real lifts cost at most $`13s+4n`$ together by KERNEL's product accounting. Apply (10) to these lifts at total at most

```math
 26s+8n+D+3+2g=o(D^{3/2}).                                               \qquad (15)
```

Use the same facet and panel rows and the same generating list. Every two rows, and indeed every $t$ rows, now admit zero residual as above. This disproves carrying the two-row conclusion to all affordable presentations. It also defeats the assertion that an obstruction for a diffuse law must already give a profitable split on some $t$ rows of **this** presentation. On the hypothetical sequence, the [reviewed mean test](../sf-check/review.md) still forces a violation on every full uniform panel on this very array. It cannot have a sparse **input law**. Sparsity in the number of **output labels** in [the earlier test](prices.md) is different.

An actual pair need not be cheap to see the change. One may start at a point $Q$, retaining the full cost of $C$, and use the KERNEL addition. No subcubic example follows. The countertest applies after arbitrary initial replacements but spends the full extra cost in (10). It does not assert that a cost minimizer permits this expense. A lower proof could use a diffuse obstruction directly or control the price of imposing compatibility on one set large enough to shatter the required labels. Separate choices for small sets provide no such table.

## Evidence and attribution

The input for the two-row comparison is `fd2a8c31f284c40e7c842815fd541ad105558565`, [KERNEL](../sf-kernel/deficit.md). The optional vertex comparison is `12fcbeb6a0e28400ddc758bef0b836baf10aabf8`, [RED](../sf-red/faces.md), with its external polygon count. Only the sparse selector case is used here. [MATRIX](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` has a [scoped review](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`. The general physical test is at `72334fc7699e5816daaaae853f14c071a04ad56e` in [prices.md](prices.md). The earlier additive comparison is at `7c2e007b74a70f8058135b4113bba3b89a36e31e`. It also explains why cross-group entries must be paid. Here one fixed family of colorings handles every small set and (13) constrains every physical allocation.

The coloring argument is elementary perfect hashing. Compare [Alon and Gutner](https://arxiv.org/abs/0805.4300) and the [journal version](https://doi.org/10.1145/1798596.1798607) on balanced families. No balance or efficient generation is used. Program, semantic and academic searches included perfect hash families and simultaneous tightening, with citation records for the above identifiers. The [coverage limitations](prices.md#evidence) apply. Priority and independent verification of this argument remain open.

[SmallSets.lean](SmallSets.lean) checks the nonnegative common masses and coordinate identity in (14) from conservation and equal masses, the coefficient signs, row expansion and zero shift at a representative. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The coloring argument, common feasible points giving the mass identity, geometric and dual steps and size comparisons are hand arguments.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/SmallSets.lean")
node graph/github_math.cjs "$t/small-sets.md"
node --test graph/test_markdown_math.cjs
```
