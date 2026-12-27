# Distinct lists force many accepting outputs

**Confirmed for the deterministic statement.** This review links to `mag-local` and covers only [the launch statement and proof, lines 7–27](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/hardness-magnification/BASELINE.md#L7-L27). I had no known prior exposure. I froze the shared-switch test before seeing the proof and recorded the simultaneous avoidance argument before reading the sprint. The proof below counts both kinds of collision together and charges one endpoint per pair.

Let $w\ge16$, $m=2^w$, $N=2wm$, and $1\le r\le w/2$ be integers. The alphabet of $2w$-bit words has size $`q=m^2`$. Let $D$ consist of ordered lists of $m$ distinct words. The map $F$ has any fixed finite number of output bits. Each bit uses its own fixed set of at most $r$ affine parities of the full input, followed by any Boolean function. An arbitrary decoder determines membership in $D$ exactly from $F$ on every input. Under these hypotheses,

```math
\log_2 |F(D)| \ge \frac{N-2w}{4r2^r}.
```

## Can a shared switch hide every change?

For $r\ge2$ let $S$ indicate that the first $r-1$ bits of word one vanish. Output $`Sx_j`$ for each remaining coordinate $j$. This vector has no nonzero translation period. A change to the switch inputs can deactivate a nonzero vector, and with those inputs fixed every other change is visible when active. Yet one fiber contains every list with the switch off, including both decisions. Appending the input bits restores exact decoding and leaves this difficult prefix intact.

On uniform $D$ the switch is active with probability $`2^{1-r}`$ by symmetry. Flip one remaining bit of word one. Conditional on activation and on that word, the new word avoids the other positions with probability $`(q-m)/(q-1)=m/(m+1)`$. This flip preserves every other gated output. The active pairs survive even at $w=16$ and $r=8$. The general test must handle arbitrary parities and arbitrary shifts.

## Independent count

**Periods.** Work over the binary field. The periods of a bit are shifts preserving it on the whole cube. They form a subspace of codimension at most $r$ since they include the joint kernel of the linear parts of its tests. Scan the bits and keep a bit exactly when intersecting with its period space strictly shrinks the current space, initially the whole cube. Each drop is at most $r$. The final intersection preserves $D$ by exact decoding. A shift preserving $D$ adds the same word everywhere. Otherwise put zero and the nonzero difference of two shift words at those two positions, then fill the remaining positions distinctly. The shifted list has a collision. Common shifts do preserve $D$, so the number $k$ of kept bits satisfies $`k\ge(N-2w)/r`$.

**Count pairs for a kept bit.** Some shift $h$ preserves all earlier kept bits and changes this one somewhere. Fix its test answers there to get a nonempty affine cell $B$ of codimension $`s\le r`$. The two cells $B$ and $B+h$ have opposite constant values, since the answers translate by a fixed vector. Thus all pairs $`(u,u+h)`$ from $B$ are disjoint, even as unordered pairs.

Sample uniformly on $B$ by solving for $s$ pivot bits. All words without pivots are independent uniform words. Expose these words in order, avoiding repetitions both before and after translation. With $j$ previous words, at most $2j$ values are forbidden, whatever the previous successful choices. Write $b$ for the number of these words and $`t_j=2j/q`$. Since $`t_j\le1/4`$ and $`\sum_{j\lt b}t_j\lt1`$, concavity of $`\ln(1-t)`$ above its chord on $`[0,1/4]`$ gives

```math
\prod_{j=0}^{b-1}(1-t_j)
\ge (3/4)^{4\sum_{j=0}^{b-1}t_j}
\gt 81/256.
```

For any pair touching a word with a pivot, either specified collision (original or translated) has probability $1/q$ on the cube and at most $`2^s/q`$ on $B$. Subtract these losses under the original cell law, without conditioning again on earlier success. There are at most $rm$ such pairs. Their total loss is at most

```math
2rm\,2^r/q \le w2^{-w/2}\le 1/16.
```

The last expression in $w$ decreases from $w=16$ since the successive ratio is at most $`17/(16\sqrt{2})\lt1`$. Thus the fraction of $B$ that works exceeds $`81/256-1/16=65/256\gt1/4`$. Each kept bit supplies at least $`|B|/4\ge |D|/(4\cdot 2^r)`$ disjoint pairs in $D$.

**Count smaller children.** Split $D$ successively by the kept bits. Each pair at its level lies in a single prefix and crosses its split. The smaller child contains one endpoint per pair, with either choice at a tie. Hence the sum $C$ of smaller child sizes over the tree is at least $`k|D|/(4\cdot2^r)`$. Reusing points at other levels is allowed.

For a tree of mass $M$ with $L$ occupied leaves, $`C\le M\log_2 L`$. Indeed, count for each point $x$ its visits $`a(x)`$ to smaller children. Its leaf size is at most $`M/2^{a(x)}`$ by successive halving. Summing the reciprocal leaf size over all points and using the arithmetic-geometric mean inequality gives

```math
L \ge \frac1M\sum_x 2^{a(x)} \ge 2^{C/M}.
```

Here $`M=|D|`$ and $`L\le |F(D)|`$ by projection. This proves the claim.

## Audit and verification

The pinned proof also works. Its selected tests need only fix earlier bits under each shift. Their linear span need not recover the input. The single-list product bound uses $`\sum_{j=0}^{m-1}j/(m^2-m)=1/2`$. Its pivot loss is at most $1/32$ by the bound above. The two cell estimates concern events on the same uniformly sampled $B$ via translation. Inclusion-exclusion gives more than $1/8$ since $`e^{-1/2}\ge1-1/2+1/8-1/48=29/48\gt19/32`$. Within each prefix the matched endpoints support the stated binary entropy lower bound. Averaging with the prefix sizes cancels the individual denominators. No independence between cells or uniform density within every prefix is required.

[Splits.lean](Splits.lean) proves `DistinctLists.smaller_child_bound` for the binary tree after suppressing unary nodes. It proves the natural-log inequality $`C\ln 2\le M\ln L`$ by induction with a free scale, specialized to $M/L$. Lean checks this counting step only. The application, periods, collision estimates and pinned entropy proof are hand arguments. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `propext`, `Classical.choice` and `Quot.sound`. The launch control returned 16,328 rational comparisons and 240 toy cells. Replay from the repository root with the local mathlib build.

```sh
file="$PWD/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check/Splits.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file")
git show e6cdacf44cc920e48bc3516375ea41f61ba6613d:programs/hardness-magnification/control.py | python3 -B -
```

**Scope and priority.** [Murray and Williams, Theory of Computing 2017, Definition 1.1 and Theorem 1.3](https://theoryofcomputing.org/articles/v013a004/v013a004.pdf#page=3) limit uniform time per output bit for reductions from PARITY to MCSP. Here a single test can read the whole input. That comparison supplies no premise. The program index and local searches for local reductions and parity juntas were partial (S2AG 2026-11-10, arXiv metadata through 2026-12-25, no references returned for the journal DOI in the local citation query). Priority remains open. The verdict establishes an image constraint only. It gives no cost for implementing the tests or decoder and covers neither adaptive paths nor errors.
