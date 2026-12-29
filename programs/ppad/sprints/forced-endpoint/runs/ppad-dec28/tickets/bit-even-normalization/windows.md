# A window with two ways to supply the same affine columns

Use the [first link of the switched chain](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/cost.py#L8-L57) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. Write $`m=\lceil\log_2(8n)\rceil`$, $`M=2^m`$ and $`S=512(2m-1)M/2`$. Each of the 512 copies permutes $M$ positions by rows of switches in directions $`0,\ldots,m-1,m-2,\ldots,0`$. We use the [position labels](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. At a switch in direction $j$, labels on each side are the same two positions differing just in bit $j$. The initial word has $`2n+1`$ ones. The final comparison targets consist of two consecutive copies of each of $`2n`$ activity bits, then zeros. We work on raw bits, realized by the lift $`x\mapsto(0,x)`$.

## Placement and property

For a power of two $N$ let

```math
P=32N,\quad d=\log_2 P,\quad h=12+d+1,\quad
B=2^h=2^{18}N,\quad
a=\lfloor m/h\rfloor,\quad b=\lfloor n/B\rfloor .
\qquad (1)
```

Assume $`n\ge B`$. In the increasing sweep of the **second** copy take $a$ disjoint consecutive slabs of $h$ rows. In each slab fix the other label bits in $b$ distinct ways, giving $b$ disjoint windows, each on $B$ positions. A window's sites are the raw outputs of these $h$ rows on its positions. The $`ab`$ sets of sites are disjoint. Choose just one slab for a substitution.

We give one arrangement with a choice of **any one** active window $i$ of the slab. It uses the first two main links of a logical chain of parameter $N$, with words of length $`8N`$. Let $X$ denote its raw assignment, let $u$ be its $`2N`$ first activities, and let $v$ be its $`2N`$ second activities. Each inactive window $j$ instead takes a free binary word $`t_j`$ of length $`2N`$. All physical first-link sites admit the following description.

* In each window designate the exit lane's outputs at the last data row and the row just after it as exterior sites. Call the remaining window sites interior. All sites outside these windows are also exterior.
* Every exterior value is a constant or one bit, possibly complemented, of the words $`t_1,\ldots,t_b`$, setting $`t_i=v`$. The **linear parts** of these affine functions are identical for every choice of active window. The additive constants can change.
* Inactive interiors are constant. Each active interior site uses only one raw logical site, its complement, or a constant.
* Whenever the logical switches preserve counts, every physical first-link comparison is correct. The only possible nonzero physical changes are at designated switches of the active window. Each has integer change $`\widehat Y_\ell(p)-Y_\ell(p)`$ for an actual and target bit in logical link $`\ell=1,2`$ at position $p$. A complete failure there fixes that logical comparison mismatch, including its direction. The second link is used twice with the **same** logical variables.

This construction restricts assignments for a lower bound. In particular, the $`t_j`$ are choices of input values, not extra registers available to the identity.

## Active window

Read its directions in order as 12 low tag bits, $d$ data bits and one high tag bit. A lane fixes both tags and has $P$ positions. Use the [fold through alternating lanes](../bit-even-violations/fold.md#a-path-through-1025-groups-of-positions) at `b769f6445c7f50a804bccb5646451211723359c2`, with 2048 copies and two internal changes of word. Here are the details.

Take $`g_j=j\mathbin{\mathrm{xor}}\lfloor j/2\rfloor`$ and $`p_j=j\bmod2`$ for $`0\le j\le2048`$. These 12-bit labels $`g_j`$ are distinct and consecutive labels differ at one bit by the binary carry rule. For $`0\le j\lt2048`$ use lane $`(g_j,p_j)`$ upward, then $`(g_j,1-p_j)`$ downward. Join them at the high-tag switch for each data position. At the bottom join the returning lane to lane $`(g_{j+1},p_{j+1})`$ at their differing low-tag bit. Finish upward on the straight exit lane $`(g_{2048},0)`$. Each lane has at most one bottom join, so on intervening tag rows values may go straight independently. Unused lanes carry zeros.

Use a logical bit on every upward segment and its complement on the downward segment. Read the data directions upward in increasing order, then downward skipping the first direction on descent. Each excursion gives one full Beneš copy on $P$ positions. A smaller copy on an aligned power-of-two block is obtained by going straight on extra directions and keeping just the desired increasing sequence and its shorter reverse. Several disjoint aligned blocks of the same size can run in parallel. On descent a switch has the complemented logical outputs below and complemented inputs above, preserving integer equality.

At a top join the inputs are complementary. Use outputs zero and one. At a bottom join use inputs zero and one. For a returning logical bit $x$ and next upward bit $y$ put the two outputs at $`1-x,y`$. Hence the physical change is

```math
1-((1-x)+y)=x-y .
\qquad (2)
```

Normally $`y=x`$. At two specified turns we set $y$ to the intended bit even when $x$ differs. Carry the constants through unused tag directions. At the high-tag switch of the exit lane go straight. There are $`A=2048P`$ constant ones on each face for the joins, apart from the lower input word and upper exit word.

Use the copies, numbered from one, as follows.

1. Copies 1 through 512 use one aligned block of $`8N`$ positions for logical link one, starting with $`2N+1`$ ones. Carry $`2N`$ extra ones elsewhere and pad by zeros. After copy 512 use (2) to replace the routed block by its target, two copies of every $`u_j`$ and padding.
2. Copy 513 implements a fixed permutation into two aligned $`8N`$ blocks. Each gets $N$ ones and one occurrence of each first activity, then zeros. This uses exactly both occurrences of each $`u_j`$ and all extra ones.
3. Copies 514 through 1025 implement logical link two in both blocks. Copy the same raw logical values into both. After copy 1025 replace each routed block by its target using (2). Each $`v_j`$ now appears four times.
4. Copy 1026 places these four occurrences, indexing $`0\le j\lt2N`$, at

```math
2j,\quad 2j+1,\quad P/2+2j,\quad P/2+2j+1 .
\qquad (3)
```

Go straight for the remaining copies and through the exit lane. Other data positions in the exit word are zero. The first and last words consequently have $`4N+1`$ ones and $`4\sum_j v_j`$ ones, respectively. The equality of column patterns below uses these four copies. There are at most $`24N`$ possible mismatch locations. Each is a bottom switch with inputs zero and one and the two outputs of (2). A forbidden pattern there determines both logical comparison values.

## Inactive windows

Give the upper face the same join constants and zeros as above. In the four positions (3) put

```math
t_{j},\quad t_{j},\quad 1-t_{j},\quad 1-t_{j}
\qquad (4)
```

where $`t_j`$ here denotes bit $j$ of this inactive window's word. Generate these values at the last data row of the exit lane. Each pair of positions differing by $`P/2`$ is one switch, so use fixed inputs one and zero. Go straight at all other switches, also on the other lanes with the prescribed constant words. The lower face is constant, with $`A+4N`$ ones. Every switch preserves its count. The only variable sites in this window start at the designated exterior row. At (3) and (4) the four linear parts coincide over $`\mathbb F_2`$. Their integer sums differ.

## Fit all windows at once

Supply $`A+4N`$ ones per window at the lower face, plus one for the active window. Put the remaining $`H=2n-b(A+4N)`$ ones on bypass positions going straight. Here $H$ is even and nonnegative by $`bB\le n`$ and $`A+4N\le B`$, and there is room since $`M-bB\ge7n`$. The initial total is exactly $`2n+1`$ for every active choice. A fixed permutation of the initial constants in the first physical copy supplies this lower face. This permutation may depend on the active index. It never carries a variable.

In the upper words, each of the two consecutive pairs in (3) or (4) goes to the two comparisons of one physical activity. Use this allocation independently of which window is active. There are $`4Nb`$ such activities. The remaining ones $`bA+H`$ use $`(bA+H)/2`$ further constant-one activities. In total these require $`n+2Nb\le2n`$ activities. Set all others to zero. The constant zeros also fill all padding. A **single fixed** permutation in the third physical copy routes all upper positions to their assigned comparisons, independent of the values and active index. Use straight wiring on other unused rows. The required permutations exist by the [fixed-switch routing argument](https://github.com/amcnamara/research-complexity/blob/225ec90248080657951072f4737a76a0d2d15358/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.md#fixed-switches).

This proves the stated property, including equality of the exterior columns all the way to the physical activity sites. All other physical raw sites outside the first link and its targets may be fixed arbitrarily. We will use only identities whose failure sources are in the first link.
