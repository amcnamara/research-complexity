# Reusing one shared NOT at successive increasing outputs

A consequence of the [decoder obstruction](decode.md#general-composition-bound) is an order-sharp price for **repeating** the decoder operation. Charge one stage whenever a decoder produces an answer which another decoder reads. Measure stages by the maximum number of decoder blocks along a dependency path, counting the output block. Ordinary gate depths inside the blocks remain unrestricted. Every bit passed from one block to another is required to be increasing on all raw inputs. This requirement is crucial.

## A scale where the board itself fits

Fix the original source exponent two and $`p=d=\lfloor\log_2\log_2 N\rfloor`$. Choose one of these pairs.

* $`L=\lfloor\log_2 N\rfloor`$, $`n=L^{32}`$, $`k=L^2`$. The board has $`L^{64}=o(N)`$ inputs and $`k=n^{1/16}`$. Its larger side compared with $`L^{16}`$ leaves enough room in the size inequality for a growing number of stages.
* $`n=N`$, $`k=\lfloor n^{1/16}\rfloor`$. This gives the usual polynomial size measure in the board side with all $`n^2`$ raw bits available to the decoder.

Use polynomial total size in $`nN`$. Allow an optional parallel layer of arbitrarily many polynomially bounded source calls of the [original type](decode.md#statement-in-the-requested-model) before the decoder stages, with positive preprocessing. It does not count toward the decoder stages. Permit raw edges at any stage and arbitrary sharing. The last output should accept all superboards of permutations and reject all subboards of the specified negatives. A total increasing separator in particular must do this.

**Claim.** For any integer $b$ positive, even varying with length, the necessary and sufficient order of the number $H$ of decoder stages at $b$ NOTs per block is

```math
H=\Theta(1+(\log_2 n)/b).                                            \qquad (21)
```

In particular $`b=1`$ requires logarithmically many stages even after the auxiliary layer. For the upper bound one can compute matching exactly. The lower bound also holds for pointwise success $`2/3`$ by a finite input-independent law with the indicated budgets and increasing interblock outputs in each draw. If $`b=0`$, arbitrary positive composition collapses to the original positive decoder, which fails.

## A path must carry many distinct comparisons

For a fixed draw define

```math
\ell=\max_{\text{paths}}\sum_{B\text{ on path}}\log_2 R_B
```

using actual attained word counts at decoder blocks only, omitting the optional sources. The count is over all raw boards within that draw. In the randomized case take a further maximum over the support. We show $`\ell\gt(\log_2 n)/1000`$ eventually.

Within each draw, if $`R_B=1`$ then the inputs to every NOT in $B$ are constant on the board cube. Freezing their outputs gives a positive circuit with the same answer at every actual input. This transformation preserves all other actual words. Absorb these positive blocks into their consumers, retaining the final block even if positive. To do this with polynomial size, for each retained block take **one copy of the entire positive part needed by that block**, stopped at raw edges and other retained outputs. Share within this copy, without expanding any reconvergent path. With $S$ as in (11) the charge after absorption is $`O(S^2)`$. Paths through the remaining blocks lift to old dependency paths by inserting only blocks of word count one. All nonfinal decoder blocks that remain contribute at least one to the log sum.

Suppose $`\ell\le(\log_2 n)/1000`$. In (17) one can use common bounds

```math
D\le\lceil\ell\rceil+1,\qquad
R\le 2^{\lceil\ell\rceil},\qquad
P\le 2^{3\lceil\ell\rceil+2p+2}.
```

Indeed each nonfinal decoder contributes $`2+\log_2 R_B\le3\log_2 R_B`$ to the log product. An optional initial source contributes at most $`2p+2`$. Taking separate maxima for the final and preceding charges costs at most $`4\lceil\ell\rceil+2p+4`$ in the log of $`4RP`$. This is below $`(19/50)\log_2 n`$ on both scales. We have $`2p\le(\log_2 n)/16`$ on the first and $`2p=o(\log n)`$ on the second.

For the size condition we have

```math
10^{-7-5D} k\ \ge\ 10^{-17} k n^{-(\log_2 10)/200}.
```

On the first scale the right side grows as a positive constant times $`L^{2-(32/200)\log_2 10}`$, with exponent greater than one. It dominates $`\log_n S=O(L/\log_2 L)`$ even after absorption. On the second scale it grows as a positive power of $n$, dominating $`O(1)`$. Both inequalities of (17) hold, contradicting recovery. This proves the lower bound on $`\ell`$. Since $`\ell\le Hb`$ and $`H\ge1`$, it gives the lower direction of (21).

## An increasing answer at every boundary

Put $`m=n^2`$ and let $F$ be perfect matching on the board. For an interval of weights $`[u,v]`$ define its clip to be zero below $u$, equal to $F$ inside, and one above $v$. Every clip is a total increasing bit. Use [the single-weight implementation](first.md#the-promise-changes-at-one) to compute singleton clips positively in polynomial size, adjoining the lower and upper thresholds to enforce the exterior values.

Group the $`m+1`$ singleton intervals consecutively into groups of at most $`2^b`$. Merge a group into the clip on its union. Repeat until there is one interval. Within a group, compare the raw weight with starts of later child intervals by balanced bisection, choosing the first child below the union and the last child above. Feed each depth's active comparison to one shared NOT as in [the raw upper control](decode.md#specialization-and-upper-control). The resulting flags select the appropriate child. Inside the union that child agrees with $F$. Outside, the selected endpoint clip gives the required constant. Thus every wire crossing a block boundary carries a total increasing clip, though the comparison flags inside need not be increasing.

A group of $g$ children costs at most $`\lceil\log_2 g\rceil\le b`$ NOTs. In particular at two children with threshold $T$ for entering the second, $`(C_1\land\neg T)\lor(C_2\land T)`$ suffices. All thresholds are positive count tests. Fold singleton computations into the first merge. Use at most $`\lceil(\log_2(m+1))/b\rceil`$ levels with only polynomially many intervals, actual children and binary gates. One can cap the grouping arity at $`m+1`$ even for much larger $b$. No optional auxiliary is necessary. This achieves (21).

On the first scale the distinct raw input count is $m$, with the same edges available throughout. All the unpadded work takes $`\mathrm{poly}(m)=N^{o(1)}`$ gates. The final matching bit is essential in every edge, so conjoining $`N-m`$ fresh variables at the end uses exactly $`N-m`$ binary gates and no extra NOTs, yielding one total increasing $N$-input bit within the quadratic **size** bound. If an individual clip is to be supplied as an essential $N$-input function of the board, discard its irrelevant positions, then conjoin fresh inputs as in [the input accounting](decode.md#input-size-and-interpretation). Fix them to one at use. This statement about padding does not make the implementation below that clip free. The merge construction pays for all stages. In particular one NOT per block does not mean one NOT in the assembled circuit.

The increase in available operations from the single-decoder model is explicit. Later decoders now receive earlier increasing **answers** with their own local NOT counts, even when the entire earlier cone would exceed the original per-source cap. The stage result concerns exactly that repetition.
