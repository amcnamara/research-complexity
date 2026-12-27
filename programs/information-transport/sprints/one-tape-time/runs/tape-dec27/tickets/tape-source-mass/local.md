# An accepting subcube near a typical fast donor

**SOURCE · one-tape-time · tape-dec27 · source.** A low-cost part of a space-time partition suffices to exceed the whole YES catalogue. Its input coordinates can be specified using a first bit and a short list of changes. This lets one count accepted NO words **near the reference word** in a family of sets fixed before the machine's coins. Only the density of acceptance on the subcube is asserted.

## Finite claim

Use [Khanukov v1.0.1, sections 2–4 and the row construction](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L57-L127). The machine has a pausable forward input with permanent end marker, a blank semi-infinite binary work tape with unit moves and reflection by staying at zero, and a local transition relation. A visit to a final state accepts. Let $A$ be the set accepted at length $N$. Suppose every member of $A$ has an accepting path of at most $L$ steps. A clock can enforce this hypothesis. There is no time condition on other paths. Let $Y$ be any catalogue with $`|Y|\le 2^H`$. Allow $`A\setminus Y`$ to be large.

Let a uniform seed give $`X\in\{0,1\}^N`$. For every fixed set meeting at most $K$ aligned rows of $P$ positions each, every projection is uniform. Retain seed multiplicity. Choose positive integers $n,b,k$ with $`P\le n`$, $`2k\le KP`$ and $P$ positive. Put $`T=L+N`$ and $`W=3n`$. Require the number of control states, $`T+1`$, $`N+1`$, $b$ and three to be at most $`2^W`$. For an integer $`d\ge0`$ choose any integer budget $B$ satisfying

```math
U=\lfloor T/b\rfloor,\quad V=\lfloor N/k\rfloor,\quad
6W+d+2(11W+d)(U+V)+2(W+b)V\le B,\quad B+H\lt N .
\qquad (1)
```

Define the following two allowances.

```math
C=\left\lfloor\frac{B(H+k)}{N-B}\right\rfloor,\qquad
t=\left\lfloor\frac{C}{15n}\right\rfloor .
\qquad (2)
```

Use all coordinate sets $J$ with at most $t$ changes of membership between consecutive input positions. This library $`\mathcal J`$ has size at most $`2(N+1)^t`$. Write $`Z(x,J)`$ for the words equal to $x$ outside $J$.

**Local conclusion.** Except on seed mass at most $`2^{-d}`$, every seed whose word $x$ belongs to $A$ has some $`J\in\mathcal J`$ with

```math
|Z(x,J)\cap(A\setminus Y)|\ \ge\ 2^{|J|-C-1} .
\qquad (3)
```

The exception is measured on the original source. The mask witnessing (3) can depend on the path or schedule. The library cannot. No assumption of a uniform projection on the whole mask is required.

## Why a partial splice suffices

1. **Keep the original denominator.** Suppose the fast seeds violating (3) have mass greater than $`2^{-d}`$. Restrict to just those seeds and select one fast path per seed. Pad each by draining the input after acceptance to total time $T$. For each path choose an offset of regions of $b$ work cells with at most $U$ crossings. The color is the region and the number of complete groups of $k$ inputs consumed **in that region** so far. For a reference path the sets $`J_z`$ of positions consumed by color $z$ partition the input, with sizes $`j_z\le k`$. A color need not occupy an interval.
2. **Use the published local records.** A color with $u$ task switches and $v$ changes of regional ownership has record price $`m=3W+5Wu+(W+b)v`$. Charge $`c_z=m+3W+d`$ when nonempty and zero otherwise. The sum is at most $B$ by [total_cost](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Finite.lean#L10-L43). If $`m\lt j_z`$, [cheapRows](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Grid.lean#L93-L109) gives at most $K$ rows. Among the restricted seeds the number realizing any specified projection there is at most the original seed count times $`2^{-j_z}`$.
3. **Count projections once.** For each record let $`D_z`$ be the distinct projections realized by matching restricted seeds. A failure of $`|D_z|2^{c_z}\ge2^{j_z}`$ implies $`m\lt j_z`$ since the reference projection is present. Each failing record has original mass at most $`2^{-m-3W-d}`$. There are at most $`2^m`$ codes for each color and price, at most $N$ candidate prices and at most $`(T+1)(N+1)`$ colors. By [choose_good](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Counting.lean#L64-L116), a restricted reference satisfying all the inequalities exists. This argument permits colliding seeds, many accepting paths and different donors with the same projection.
4. **Select colors.** For a subfamily write $j,c$ for its total size and total charge. Start with all colors, so $`j\ge H+1+c`$ and $`Nc\le Bj`$. While $`j\gt H+k+c`$, delete a color with $`N c_z\ge B j_z`$ if available. Otherwise delete any color, since every remainder still has the required ratio. Each deletion preserves both inequalities because $`j_z\le k`$. At termination $`(N-B)c\le B(H+k)`$, hence $`c\le C`$. Discard selected empty colors. They cost zero, and their switches will not be used.
5. **Freeze the complement.** Set $J$ to the union of the selected positions. Independently choose one projection from each selected $`D_z`$ and retain the reference elsewhere. The [splice theorem](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Machine.lean#L190-L280) accepts every resulting word. The positions are disjoint, giving at least $`2^{j-c}\ge2^{H+1}`$ distinct accepted words in $`Z(x,J)`$. Removing all of $Y$ leaves at least half, proving (3).
6. **Pay for adaptivity.** Suppose consecutive positions $i$ and $`i+1`$ are consumed at steps $s$ and $r$ and membership changes. Somewhere from $s$ through $`r-1`$ a selected nonempty color must start or stop being active. The cursor just after that switch is $`i+1`$, even if it remained still for many steps. Distinct changes therefore use distinct ports. Each such port costs $`5W=15n`$, so there are at most $t$ changes. Record the initial bit and a list of change positions padded to $t$ by the unused value $N$. This proves the library bound and contradicts the absence of a witness among the restricted seeds.

### Timing and the current input symbol

The [record](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Encoding.lean#L81-L96) includes the offset, switch and snapshot counts, absolute step indices, the state, head, cursor and **current input symbol after each switch**, and the regional contents after each ownership change. Agreement fixes color activity on the common time axis and its entire ownership history. Unequal original accepting lengths are harmless after padding. Matching untimed endpoints alone would allow different visit durations and misalign the random steps. Internal moves and the times of individual consumptions can differ even with matching records.

At a switch, the outgoing and incoming donors agree with the reference on the new front. A backward induction starting at the end marker verifies the symbol read at each step. An advance uses the copied bit. A pause uses the next read, and crossing a task boundary on that pause uses the recorded symbol as well as the cursor. See [readWeave](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Machine.lean#L219-L247). The work snapshots supply the corresponding agreement for tape cells. The first final state in the resulting padded run gives an original acceptance by the clocked machine.

## Formal coverage and replay

* [Trim.lean](Trim.lean) proves the deletion argument. [Partial.lean](Partial.lean) proves the restricted product and catalogue subtraction using the published splice.
* [Changes.lean](Changes.lean) proves the change count and library size. [LocalMass.lean](LocalMass.lean) discards empty colors and proves (3) as `Transport.rowMass`, with the hypotheses of (1) and the original row marginal bound. It uses the upstream modules unchanged.
* Use Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and [the pinned release](https://github.com/khanukov/mcsp-adaptive-splicing/tree/0e8c140844593eb0e6e868521a9842d5d59e494f). Follow the [dependency replay](../tape-source/source.md#replay) through `RowTail`. Copy the local modules to a scratch directory, put that directory first on `LEAN_PATH` with the built upstream and dependencies, and run there

```sh
for module in Trim Partial Changes LocalMass
do
  lean -t0 -j2 -DwarningAsError=true -o "$module.olean" "$module.lean" || exit 1
done
```

All local declarations queried with `#print axioms` report only `propext`, `Classical.choice` and `Quot.sound`. The result is a deduction from the external preprint's local records and lemmas. Independent review and priority remain open.
