# How many decoder NOTs does Hall recovery need?

**Candidate for reuse.** At the prescribed quadratic source bound the answer depends on which boards must be handled. For correctness on the two test layers, the minimum number of decoder NOTs is **one**. For a total increasing separator the minimum is $`\Theta(\log n)`$, where $n$ is the board side, even with polynomially many increasing auxiliary answers of the permitted kind. In particular the obstruction persists if the decoder gets the same $`2p`$ NOTs as each auxiliary. The proof allows unrestricted gate depth, reuse and direct access to every edge. When the decoder operation is repeated with increasing answers at the boundaries, [the number of successive stages](stages.md) is $`\Theta(1+(\log_2 n)/b)`$ with at most $b$ NOTs per block on the two stated scales, for $`b\ge1`$.

## Statement in the requested model

Use $`n^2`$ independent board bits and $`k\to\infty`$, $`k\le n^{1/16}`$, $`\log(nN)=o(k\log n)`$. This is the regime of [the earlier Hall recovery test](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/schedule.md#recovering-the-hall-layers) in which the [reviewed lower bound](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) exceeds every polynomial in $`nN`$. No bounded-degree host hardness is assumed. Take

```math
L=\lfloor\log_2 N\rfloor,\qquad
p=d=\lfloor\log_2 L\rfloor,\qquad K=2^p.
```

A source computes one total increasing bit essential in its $N$ variables, at most $`N^2`$ ordinary binary AND, binary OR and unary NOT gates and at most $`2p`$ NOTs, including input negations. Inputs, wires and constants are free. We grant the decoder polynomially many such source outputs, each with its own polynomial positive preprocessing of the raw board, and all raw edges. Polynomial means in $`nN`$. Maps, copies and source choices may differ and share gates. In fact an auxiliary need only be a total increasing bit of the board with an exact polynomial-size implementation at this NOT budget. It can be a constant after restriction. The decoder can be any polynomial-size circuit on these signals, counting its own $b$ NOT gates separately.

Let $`H(U,V)`$ be the full board except that the $k$ rows in $U$ have only the $`k-1`$ columns in $V$ available. Separate the requirements as follows.

| Required answers | Decoder NOTs |
|---|---|
| Accept every permutation and reject every $`H(U,V)`$ | Exactly one suffices and zero fails. |
| Close just one of these two test layers under its corresponding direction of inclusion | Again exactly one. The two constructions differ. |
| Accept all boards containing a permutation **and** reject all subboards of any $`H(U,V)`$ | Necessarily $`b+2p+4\gt (19/50)\log_2 n`$. |
| Compute a total increasing bit separating those two layers | Same necessary inequality. At most $`\lceil\log_2(n^2+1)\rceil`$ suffice. |

The [first comparisons](first.md) give the upper bounds on the first two lines. Zero is excluded there by the positive comparison proved below. The last line implies both closures in the third line. The lower bounds also hold under a finite input-independent law with both budgets imposed per draw and pointwise success at least $`2/3`$ on the required inputs. Every auxiliary **in each draw** must still be increasing on the full board. The decoder's computed bit need not itself be increasing per draw. For the final line the accuracy requirement is with respect to one total increasing target everywhere.

## General composition bound

Use the [block definitions and size hypothesis (10)–(11)](induction.md#circuits-and-the-charge). Every nonfinal block passes a total increasing bit to later blocks. Within any one block arbitrary nonmonotone intermediates and fan-out are allowed. Write $D$ for the maximum number of nonfinal blocks on a dependency path. Let $R$ bound the final block's number of attained NOT-input words, and $P$ bound the maximum of one and the charges of the blocks directly feeding it. Use common bounds $D,S,R,P$ over the draws in the pointwise version. In particular the following are sufficient to rule out recovery of both closures.

```math
S\le n^{10^{-6-5D}k/10},\qquad 4RP\le n^{19/50}.                   \qquad (17)
```

For an exact circuit, $`4RP`$ can be taken to be the maximum over paths ending at the output of the product of four times each block's attained word count. Size counts the descriptions across **all** blocks. For a randomized circuit the common bounds on the final block and its suppliers allow one panel experiment independent of the draw.

First, if the entire decoder is positive, apply [the induction with its conclusion (14)](induction.md#induction-statement) at $`j=D`$, $`m=r=n`$ and $`h=k`$. The extra inputs have charge at most $P$. Here $`D=O(\log n)`$ since the used path products include a factor of at least four per block. A positive decoder cannot have mean acceptance difference even $`1/3`$ on the original two layers. This proves the zero-NOT lower bounds.

For a general final block put

```math
t=4R,\qquad s=s_0P,\qquad s_0=\lceil n^{33/64}\rceil.
```

Use integer upper bounds $R,P$. We have $`ts=o(n^{9/10})`$ by (17). On the original board fix $t$ disjoint panels of $s$ rows in advance. Start complete and expose a uniform injection on each successive panel into the still free columns, independently of the draw conditional on the history. Keep only the assigned edge on each exposed row and keep later rows complete only into remaining columns. Each actual board contains a permutation.

At a fixed history and draw take [the odd comparison](first.md#freezing-only-the-decoder) of the **final block alone** at its current rank. Keep all rows except this panel fixed for the comparison. The result is a positive decoder reading the raw panel and the same restricted increasing bits. Each input block retains its charge under the restriction. After $i$ assignments the side is $`m=n-is\ge n/2+D n^{91/100}`$ eventually. Use (13) with $`r=s`$, $`h=k`$ and $`j=D`$. All row, height and shape conditions hold. In particular the inner proof works on the remaining columns, even after arbitrary earlier injections.

For the injection test, the actual next board further deletes some edges of later rows. When the final rank stays fixed and the next answer is correct, positivity therefore forces the comparison to accept the injection test. On a negative of this panel the tested board lies below the current board and is a subboard of an original $`H(U,V)`$ with $U$ inside this panel. If the comparison accepts, the draw must answer one there. These are exactly the two places that use the two closures.

By (14) the mean probability of a strict fall at each step exceeds $`2/3-1/3-1/12=1/4`$. Histories and the boards requiring accuracy did not depend on the draw. Only the comparison circuit depends on the realized rank. Since each decreasing history has fewer than $R$ strict falls, the expected number cannot exceed $`R-1`$. Summing over $`t=4R`$ steps contradicts this. The same proof applies to deterministic exact correctness.

## Specialization and upper control

Take one layer of auxiliary blocks, so $`D=1`$, $`P=4\cdot2^{2p}`$ and $`R=2^b`$. Every polynomial size fits (17) eventually. The path condition becomes $`b+2p+4\le(19/50)\log_2 n`$, proving the necessary inequality. Moreover

```math
p\le \log_2(k\log_2 n)\le (1/16)\log_2 n+\log_2\log_2 n
```

eventually. Hence $`b\gt(51/200-o(1))\log_2 n`$. Even $`b=4p`$ remains excluded eventually since $`6/16\lt19/50`$. At fixed height the same obstruction permits **two** successive auxiliary levels and a final decoder, all with $`2p`$ NOTs per block, since $`6p+6\le (19/50)\log_2 n`$ eventually. Ordinary gate depths have no such restriction. For growing block height retain the explicit size loss in (17).

For the upper bound ignore the auxiliary bits. The standard polynomial circuit for bipartite matching suffices with unrestricted inversions. Even $`\lceil\log_2(n^2+1)\rceil`$ NOTs suffice. Use a positive counting table on all cells and binary search for the weight. At each depth of the search select the split comparison by the active interval flags using positive gates and invert that selected comparison once for all branches. The flags for the next intervals are the old ones conjoined with the appropriate sign. At a leaf of weight $w$ the positive threshold $`[\sum_{j\ne e} x_j\ge w]`$ supplies the missing sign of each cell $e$. OR over leaves with their flags. An ordinary polynomial circuit carrying both signs now uses positive gates only. All counting, flag and dual-rail operations are polynomial in $n$. Perfect matching is increasing and satisfies both closures. Thus the decoder threshold is logarithmic in the board side in this model.

## Input size and interpretation

For example take $`k=L`$, $`n=L^{16}`$. The board uses $`L^{32}=o(N)`$ distinct inputs and $`k\log n/\log N\to\infty`$. If an increasing ballot on this board must be embedded in one $N$-bit source, restrict irrelevant inputs first. For a nonconstant ballot with $j$ essential variables conjoin $`N-j`$ fresh inputs, charging $`N-j`$ binary gates and no NOTs. Setting the fresh bits to one recovers the ballot. Old witnesses survive and each fresh input matters on the old all-ones setting. Matching itself uses every cell since deleting it from a permutation through it destroys matching. At this scale the raw upper control with padding fits $`N^2`$ gates eventually but uses a larger NOT allowance. At general $n$ a board may have more than $N$ inputs. It is the decoder's board, with each source receiving only its $N$ supplied values.

The [actual ordinary circuit charge](composition.md) and the product in (17) have different roles. The latter gives a **necessary condition for Hall recovery**, without simulating the computation at that number of NOTs. Nonmonotone intermediate signals crossing an alleged increasing boundary need to be charged to the larger circuit containing them. No conclusion on arbitrary rewrites of all increasing functions or the all-length Hall-only deletion gap follows. The proof controls the proposed recovery even under arbitrary redesign within the listed resources. The [checks and comparisons](checks.md) record formal coverage and what remains for independent review.
