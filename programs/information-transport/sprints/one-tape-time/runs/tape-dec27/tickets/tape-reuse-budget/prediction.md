# A cheap accepting history predicts the late choices

**REUSE · candidate.** Use the [hour-four grid](../../reports/2026-12-27-094544-grid.md) at `7d7078d5a8d367c260c9db44b08891918620f642`. Take integers $`k\ge2`$, $`p=k^2`$, $`m=kp`$ and binary logarithms. A word consists of $`1^p0`$, then $`k`$ data blocks, then $`k`$ selector bits $`b_i`$ in order. There is one final answer. The length is $`p+1+6m+k`$. Reject malformed words.

Each block lists five bits $`z_0(v),\ldots,z_4(v)`$ together per vertex $`v=(a,c)`$ in row-major order on $`(\mathbb Z/k\mathbb Z)^2`$, then $`p`$ bits $`y(v)`$ in that order. Put

```math
T_0(a,c)=(a,c),\quad T_{1+j}(a,c)=(a+2c+j,c),\quad
T_{3+j}(a,c)=(a,c+2a+j),\qquad j=0,1 .
```

At selector zero require $`z_j(v)=y(T_jv)`$ for all $`v`$ and ports $`j`$ in $`\{0,1,2\}`$. At one use $`\{0,3,4\}`$. Accept the conjunction across blocks. For the input law draw one uniform independent $`p`$-bit seed $`u_i`$ per block. Set $`y=u_i`$ there and use all five equalities. Call the resulting data $`D(u)`$, with $`u`$ uniform on $`m`$ bits. Every selector vector accepts.

## Machine and conclusion

Use a fixed finite local control, separate read-only input with stays, advances and permanent marker, one two-way work head with unit moves and stays, and a fixed finite alphabet. A transition sees the current symbols and writes only the old work cell. No clock, position oracle or reset. At a binary branch a bit selects one of two local transitions. Count **every** such choice on the path, including any decision whether or when to guess. The need to branch can depend on the current configuration. One available transition costs no bit. There is no access to unconsumed choices. Supply a single arbitrary prepared tape, head and control depending only on the header, before inspecting any data. Each positive has an accepting path. Every accepting path is sound on all words, including mixtures. Soundness at this fixed header and suffix length suffices for the lower bound.

Let $`M`$ count work moves from that cut through halt, including input stalls and all marker work. A path may use at most $`B\le k`$ binary choices, even if some occur after the data. The proof also handles an external path-length limit in **choice bits** with soundness required only inside that limit. We never cap the elapsed time of a mixed path.

Define

```math
F(x)=x\log_2(1+1/x)\quad(x\gt0),\qquad F(0)=0,\qquad
V(k,r)=\sum_{j=0}^{\min(k,r)}\binom{k}{j}.
```

**Theorem.** For each such fixed machine there are constants $`A,c_0\gt0`$ such that for all sufficiently large $`k`$, except on a set of seeds of fraction at most $`2^{-c_0p}`$, the following holds simultaneously for all selectors and all accepting paths. The history through the advance past the last data bit predicts a vector $`\widehat b`$ with

```math
d_H(b,\widehat b)\le A k F\left(\frac{M}{kp^2}\right). \qquad (1)
```

The prediction uses no selector symbol, including the newly exposed one. It is a mathematical function of the history. The machine need never produce it.

For independent uniform selectors and any $`T\ge0`$, therefore,

```math
\Pr_{u,b}[\text{some accepting path has }M\le T]
\le 2^{-c_0p}+2^{B-k}V\left(k,\left\lfloor A k F\left(\frac{T}{kp^2}\right)\right\rfloor\right).
\qquad (2)
```

Take $`B\le(1-\epsilon)k`$ for fixed $`0\lt\epsilon\lt1`$. Pick $`0\lt\delta\lt1/2`$ with $`H_2(\delta)\le\epsilon/2`$, where $`H_2`$ is binary entropy. Choose $`a_\epsilon\gt0`$ small enough depending on the machine that $`A F(a_\epsilon)\le\delta`$. Then the requested mass for $`T=a_\epsilon kp^2`$ is at most $`2^{-c_0p}+2^{-\epsilon k/2}`$. Indeed each term with at most $`\delta k`$ successes in the binary probability expansion has weight per pattern at least $`2^{-kH_2(\delta)}`$ under bias $`\delta`$. The same bound gives $`2^{B-k+o(k)}`$ for $`T=o(kp^2)`$, absorbing the smaller seed exception.

## A record for one whole accepting path

Normalize early acceptance by draining with the work head stationary and no further choices. This preserves the motion and guess counts. Let $`q`$ count the normalized states and let $`g\ge1`$ bits suffice per work symbol. Tile the work tape by intervals of width $`W=\lfloor p/(16g)\rfloor`$, with all $`W`$ offsets from the prepared head. Each move is a crossing at exactly one offset. At a fixed offset let $`C`$ count the crossings through halt.

Record the selector vector and the ordered list of crossings with direction, post-step state, cumulative ordinary input advances from the starting cut and newly exposed symbol, possibly the marker. A crossing ends a visit to its departing tile. Each data position belongs to the tile on the step **advancing past** that position. The lists determine every consumed interval through the final visit, including empty intervals, and every tile entry cell. Label each position provisionally by that tile.

In block $`i`$ color each vertex by its zeroth port's tile. If a tile owns more than $`p/2`$ of these ports, call the block heavy. At the step advancing past its last bundle insert a visit cut, splitting this one tile's label just before the block's $`y`$. Save its contents just after the step, even if the head is elsewhere. Save the post-state, head offset in the current tile, exposed input symbol and placement of the cut among the crossings, marking any tie. One may save the heavy tile's index explicitly. At a crossing tie the last write is included. For all visits, a tile's label now consists of its index and the number of its own splits so far. Other blocks can split the same tile again. No split from another block lies inside the current block.

Save the binary choice string padded to $`B`$ bits, and the cumulative number actually consumed through each visit end, including extra cuts and halt. A choice belongs to the step taking its transition. Counts at coincident boundaries agree. This component will cost only $`O(k\log(k+1))`$ bits when $`C\lt m`$.

## What exact soundness forces

For each block $`i`$ and orientation $`e`$ let $`s_i(e)`$ count the **distinct target seed coordinates** whose $`y`$ occurrence and at least one port checked by $`e`$ have different labels. Use the same provisional colors, cuts and labels for both definitions regardless of the actual $`b_i`$. Put $`t=\sum_i s_i(b_i)`$. Everything determining the two lists of counts on a fixed offset is already present by the last data advance. We use the completed record to bound the count actually selected.

Fix a record and let $`E`$ consist of all seeds realizing it by some accepting path. Independently choose a realizing path per label, using that donor on every visit of its label. Take the data at each position from its advancing label. These choices yield a legal accepting path on the combined data with the fixed selector.

* Each visit sees its own consumed interval and possibly the next exposed symbol. That symbol is fixed by the record or by the terminal marker. This covers arbitrarily many empty visits at one held symbol. Entry state, cursor and work position agree even when durations differ.
* Every tile sees its earlier writes under its donor. A change of donor is permitted exactly at a split on that tile, with common contents saved after the old step. This remains true across the entire computation, including time spent working on other blocks and returning after the marker.
* Each donor consumes the same segment of the padded choice word on the visit. Concatenation uses the recorded actual count, so the mixed path respects any external cap. No common elapsed-time schedule is used.

In every counted coordinate, if two seeds in $`E`$ differed there, choose one for the $`y`$ label and the other for the separated checked port. Complete the choice arbitrarily on all other labels, including every untouched block. The mixed input violates a selected equality and therefore the conjunction. Soundness forbids this. All $`t`$ coordinates are fixed on $`E`$, giving

```math
|E|\le 2^{m-t}. \qquad (3)
```

This uses the actual checked coordinates. Ports ignored by the selector bring no penalty. In particular the argument avoids paying for unconstrained positions in a full catalogue of mixed words. It needs only one completed path at a time.

## A simultaneous seed bound

For every heavy block the zeroth port is checked under both orientations and all its occurrences on the chosen majority tile separate from their $`y`$ copies. Thus $`s_i(0),s_i(1)\gt p/2`$ there. For $`h`$ heavy blocks the total number of snapshot bits is at most $`hgW\le t/8`$.

For $`C\lt m`$ the crossing list alone has at most

```math
(6q)^C\binom{7m+C}{C}
```

possibilities by monotonicity of the cursor since $`6m+k\le7m`$. Its log is at most $`L_M m F(C/m)`$ for a machine constant $`L_M`$ by $`\binom{n}{j}\le(en/j)^j`$ for $`j\gt0`$. For $`C=0`$ this cost is zero. All extra fields except snapshots cost $`O_M(k\log(k+1))`$ bits including the offset, crossing count, selector, split metadata and padded bits. Indeed each split needs $`O_M(\log(m+1))`$ bits besides its contents and occurs in a prescribed block. The sequence of cumulative choice counts has at most $`\binom{C+h+1+k}{k}`$ possibilities since there are at most $`C+h+1`$ visits.

Set $`\theta=1/8192`$. For a sufficiently large machine constant $`L\ge1`$, except on seed mass at most $`2^{-c_0p}`$,

```math
t\le\theta p+L m F(C/m) \qquad (4)
```

simultaneously for every offset, selector and accepting path. For fixed $`C,t`$ violating (4), the log of the union bound from (3) is at most

```math
L_M m F(C/m)+O_M(k\log(k+1))-7t/8 .
```

Take $`L\ge 2L_M`$. The terms $`k\log(k+1)=o(p)`$ and the polynomial number of possible $`C,t`$ are absorbed by the negative multiple of $`p`$. For $`C\ge m`$, (4) holds without exclusion because $`t\le m`$ and $`F(C/m)\ge1`$. This is one estimate for all paths. It charges the cursor log and the entire marker phase once.

## From one record to a prediction

At this offset let $`r_i`$ count bundles in block $`i`$ with any internal change of label. Within a bundle there is no split boundary. An internal change needs a crossing between the old work positions of two advancing steps in that bundle. Those intervals can be taken disjoint across bundles, including the move on the earlier advance. Thus $`\sum_i r_i\le\min(C,m)`$.

For each block,

```math
p\le448\big(s_i(0)+s_i(1)+r_i\big). \qquad (5)
```

This already holds on heavy blocks. Otherwise every color class has size at most $`p/2`$. By the [four-shear variance inequality](../tape-check-order/derivation.md#a-direct-estimate-for-the-four-shears) at `6966ce399a53c9731153b4da869d6fde832e0ff5` there are at least $`p/112`$ differing forward edges, counted with multiplicities. Indeed sum the bound of 28 times the four energies over color indicators. The variances sum to at least $`1/2`$ and each differing edge contributes $`2/p`$ to summed energy. The underlying graph is [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65).

Discard at most $`4r_i`$ edges out of internally changing bundles. For each remaining differing edge to vertex $`w`$, its port and the zeroth port at $`w`$ have different labels. At least one is separated from $`y(w)`$, and both are checked together in the orientation containing the edge. There are at most four incoming forward edges per target. This proves (5), also for composite side lengths.

Sum $`s_i(e)`$ and $`r_i`$ over offsets to obtain $`S_i(e)`$ and $`R_i`$. Predict the minimizing $`e`$ for each $`S_i(e)`$, choosing zero on a tie. At a wrong prediction $`S_i(0)+S_i(1)\le2S_i(b_i)`$. Consequently

```math
Wp\,d_H(b,\widehat b)
\le 448\left(2\sum_i S_i(b_i)+\sum_i R_i\right). \qquad (6)
```

Use (4) on all offsets and $`\min(C,m)\le mF(C/m)`$. The crossing counts sum to $`M`$. The function $`F`$ is increasing and concave by differentiation, so the right side of (6) divided by $`Wp`$ is bounded by

```math
896\theta + 448(2L+1)k F\left(\frac{M}{Wm}\right).
```

Here $`896\theta\lt1/2`$. For a positive integer distance this additive term is absorbed by doubling the other term. Also $`W\ge p/(32g)`$ eventually and $`F(\lambda x)\le\lambda F(x)`$ for $`\lambda\ge1`$. This proves (1). No one offset has been assumed efficient for several different paths.

## Counting adaptive choices

Fix a remaining seed. Once the binary alternatives have a fixed local ordering, a padded string in $`\{0,1\}^B`$ determines at most one history through the last data advance. Supply its bits sequentially only when two transitions are possible. The choice times and the number consumed up to that cut are then forced by the seed and string. Stopping early does not generate extra histories. Ignore strings that never reach the cut. All accepting paths are covered, even when they use different numbers of choices after the cut. There are at most $`2^B`$ predictions. By (1) the cheap selectors lie in the union of their Hamming balls. Counting their volume proves (2).

[Predict.lean](Predict.lean) proves `GridBudget.errorCost` for (6) using (5) summed over offsets, and `GridBudget.predictorCover` for the finite union bound with one history per padded word. Use $`N=Wp`$ in that lemma. With $`r=\lfloor AkF(T/(kp^2))\rfloor`$, the normalized right side of (6) is strictly below $`r+1`$ because it is less than $`1/2+AkF(T/(kp^2))/2`$. Run `python3 -B formal.py` in this directory. Lean 4.19.0 with the pinned sibling mathlib uses `propext`, `Classical.choice` and `Quot.sound`. The tape interpretation, expansion input, probabilities and analytic estimates are hand arguments.

**Scope.** The bound also works with at most $`2^B`$ distinct completable pre-selector histories per seed and otherwise unrestricted local nondeterminism sound on all paths. Then omit the choice fields and use the local choices of each donor. A bound merely on the number of accepting paths **per full input** would not give this pre-selector cap. Neither free nondeterministic timing nor a length-$`B`$ binary string plus an uncharged choice of when to read each bit is included.
