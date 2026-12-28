# How wide must the repeated part of a nested stream be?

28 December 2026 · Supervisor deduction · [Realization](../../../../../OBLIGATIONS.md) · Candidate

**Decision.** Retain the [WIDTH lower example](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/splice.md) for separate review. A smaller legal period and a shorter overlap give a larger range of simultaneous readings. I get a matching leading coefficient for the comparison of **two deterministic rectangular arrays by ordered patch counts** used in the proof. This comparison gives sufficient information for the packet argument. The original graph laws need only return the prescribed named balls. A converse for those laws remains open, as does the [general return comparison](return-probes.md).

## Statement for a rectangle

Fix an integer radius $`D\ge 1`$ and a positive integer $k$ of requests. Write
```math
 T=(2D+1)k,\qquad \gamma=\log_6 3 .
```
Use $T$ rows of uncut geometry on a horizontal interval of $w$ columns. Each row carries digits from one through six, a constant multiplier pair and left and right carries in $`\{-1,0,1,2\}`$. Consecutive columns share carries. At every internal vertical transition the rule is
```math
 p u-q v=c_{\rm right}-c_{\rm left},
 \qquad (p,q)\in\{(2,1),(1,3)\},
```
where $u,v$ are the current and following digits. Include an additional binary payload. The last row may continue outside the rectangle.

Fix up to $k$ row centres with their radius $D$ windows inside the height. Count all tuples of horizontal starts, with repetition. Record the entire square windows and the joint order with equalities of the **horizontal indices** of all offsets, including comparisons between different rows. Use common exterior markers at the horizontal edges, distinguishing particular exterior positions. Equivalently use the inside colour and the individual exterior colours in WIDTH and restrict to inside starts. There is no absolute index on the inside. Requiring all the outside starts as well works for the example below.

Let $w_k$ be the least width permitting two arrays differing in payload and agreeing in all these counts. Geometry may differ. For fixed $D$,
```math
 \gamma(T-1)-\log_2 6
 \ \le\ \log_2 w_k
 \ \le\ \gamma T+O_D\big((1+\log(k+1))^2\big).
 \qquad (1)
```
The lower inequality even uses only the support of one aligned observation. The upper one will also match ordered counts with the full column vectors in every horizontal window.

## A repeated boundary and the inverse construction

For $h$ consecutive transitions write $d$ for the number of divisions by three and $a=h-d$ for the number of doublings. A boundary vector consists of the $h$ carries at a vertical boundary. If the vector repeats at distance $`m\gt0`$, sum the equations between those two boundaries. The row totals double or divide exactly. Thus the initial and final totals $x,y$ obey $`2^a x=3^d y`$. Coprimality gives a positive integer $z$ such that
```math
 m\le 3^d z\le 6m,\qquad m\le 2^a z\le 6m .
 \qquad (2)
```
In particular
```math
 6m\ge\max(2^a,3^d)\ge 2^{\gamma h}.
 \qquad (3)
```
For the last step use the weighted geometric mean with weights $\gamma$ and $`1-\gamma=\log_6 2`$. Compare [the earlier phase identity](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md#the-phase-of-a-strip).

Conversely (2) suffices for a periodic rectangle with these counts of multipliers when their order is free. Start with slope $`u_0=3^d z/m`$. Double below three and divide by three above three. At three either transition stays in $`[1,6]`$. The final value must be $`2^a z/m`$ times an integral power of six. If the target is interior this forces equality. If the target is one or six and $`h\gt0`$, the penultimate slope is three. It lies in $`[1,6]`$ and equals half the target times an integral power of six. Choose the correct last transition. This also fixes the number of divisions to $d$. The zero-step case is immediate.

Consequently $m u_i$ is integral at every step, since no prefix spends more than $d$ factors of three. Take horizontal digit differences of $`f_i(j)=\lfloor j u_i\rfloor`$ and boundary carries $`p f_i(j)-q f_{i+1}(j)`$. The digits are legal. The carries are integers strictly between $-p$ and $q$, by the two fractional parts. They vanish at both ends of the period and the equation follows by subtraction. This proves the converse with the literal alphabet.

## Recovering order even if the two geometries differ

Set $h=T-1$. Use the $k$ row centres $`D+i(2D+1)`$ for $`0\le i\lt k`$ and keep only tuples whose horizontal centres coincide. The recorded equalities identify these tuples. Reading just the middle horizontal position from each window gives the complete column including its payload. Hence the two arrays have the same set of full columns.

View a column as an edge from its left carry vector to its right vector on the internal transitions. In each rectangle the columns form a directed walk. If $`6w\lt2^{\gamma h}`$, even the first and last among the $w+1$ successive vectors must be distinct from each other and from all interior vectors by (3). The walk is a simple path. Its edge set with labels determines its first edge by the lack of an incoming predecessor, then each successor by its unique outgoing edge. Thus both arrays coincide. No choice of the same slopes or initial carry vector for the two arrays was assumed. This proves the lower bound in (1). The use of cross-row equality here is part of the comparison of the counts. It is not an extra test inferred for arbitrary graph laws.

## Matching counts and shortening the overlap

Use $T$ transitions, including the step just above the band, from slope one. Double at slopes at most three and divide above three. The slope cannot equal three, since its numerator before reduction is a power of two. Keeping the slope in $`[1,6)`$ gives after $i$ transitions
```math
 u_i=2^i/6^{\lfloor i\log_6 2\rfloor}.
```
Thus
```math
 Q=3^{\lfloor T\log_6 2\rfloor}\le 2^{\gamma T}
 \qquad (4)
```
is a simultaneous horizontal period for all digits and both carries in the band. The multiplier order is free here. The preimage rule of WIDTH extends this choice down to the vertical cut. In particular the scale in (3) is attainable within a factor six for a repeat.

Use [the equal-subsequence pair](https://github.com/amcnamara/research-complexity/blob/f1afbf55d80f15f70402772cbee7da58327084cd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-read/decks.md#equal-scattered-subword-counts) through degree $k$, with length $`\exp(O((1+\log(k+1))^2))`$ and different first bits. For each letter take $`(2g+1)Q`$ columns, $`g=10(D+1)(k+1)^2`$. Put that bit at offset $gQ$ in every row and zeros elsewhere. The whole interval is the inside. Use identical exterior data. This gives the claimed width.

For clarity, [the offset argument](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/splice.md#counting-a-simultaneous-ordered-patch) applies to full column vectors. Decorate each start by its horizontal neighbourhood of radius $`3D(k+1)`$. Apart from the common ends, the resulting word is a fixed substitution of a block for each bit by (4). The ends have common guards, so the exterior colours can be restored by deleting and replacing identical prefixes and suffixes. All ordered subsequence counts through degree $k$ survive. For increasing distinct starts, a condition on the offsets only needs each gap up to $2D$ or the fact that it is larger. Express these tests by lower bounds. Subtract the first failed lower bound by moving the right start's tests to the left with the specified displacement. Impose the displacement as strict lower bound on the next gap if present. This preserves the strict order required before merging. No displacement exceeds $2D$ in one merge, and the total radius used is at most $`D+2D(k-1)`$. The unrestricted counts after merging are sums of the decorated subsequence counts. Taking repetitions, permutations and vertical projections gives all requested counts. This proves (1).

## Transfer to the sampled stream

Use the [fixed sampled parity stream and implementation hypotheses](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/splice.md#a-fixed-table-with-a-forced-rejection). Take $D$ large enough for the full walks, checked edges, ballots and decoding offsets of one induced ball. With $`N=2^r`$ simulated positions, use
```math
 k=\lfloor\alpha r\rfloor,\qquad
 0\lt\alpha\lt\frac{1}{(2D+1)\gamma}.
 \qquad (5)
```
There are two changes to WIDTH.

1. Use exactly $T$ rows of overlap. The union of the requested row intervals uses at most $T$ rows. A component touching both *outside* neighbours through the band needs at least $T+2$. The other way around the cyclic time coordinate is longer than $T$ and the computation has its prescribed cut there. A component spanning just the entire band can choose either word. The radius includes spare rows beyond every walk required by a checked centre. Nothing requires an extra vacant row when no outside neighbour is touched. A graph extension may have a failed update outside the checked patches. The deterministic time probes are outside the varying columns while near this band and are supplied as in WIDTH.
2. Use (4) instead of the larger common period. Take the group lengths in simulated slots. The physical shift is still divisible by $Q$ and preserves the padded slot formatting. By (5) the whole interval uses $`2^{\gamma(2D+1)\alpha r+O_D((1+\log(r+1))^2)}=o(N)`$ slots. This leaves the required head clearance, a choice of the designated sample, and all other samples outside. The same legal prefix and modified continuation therefore have opposite bits at the sampled write and read. The untouched data in the overlap are the only variable letters there.

For the [named restrictions](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/splice.md#returning-named-balls), first project using the parent's choice on every surviving component. Every random row uses the same uniform permutation when restricted. A prescribed injection of $u$ packets into $u$ positions of an interval of size $m$ has probability $`(m-u)!/m!`$, including when one of the named packets is another requested centre. A change of choice after deletion can only concern a component wholly within the band. Its mass for each answer is the sum of these products over starts, with equalities determining compatibility and fixed exterior positions. The counts above make this independent of the choice. Different surviving components use disjoint rows. This handles an actual split after deletion without conditioning on a dropped centre.

Conversely the buffer prefix has at most $`2^{r+O(\log(r+1))}`$ physical columns on this family. Above the coefficient in (5), (1) precludes this particular equality of ordered counts for two different deterministic fillings in that prefix with a distinguished inside interval of that width or smaller. The conclusion concerns this proof step only. The equality case of the coefficient is left open.

The original scheduled graph order has $`\log_2 n=18d_{\rm clock} r+O(\log(r+1))`$ from frame length $`9r+O(\log(r+1))`$ and side of degree $d_{\rm clock}$. Thus (5) still gives a small logarithmic lower bound with prescribed winners, no inventory and the original geometric fields. The deterministic time probes for a measured mismatch are additional to the $k$ names. The frames are easy rejections by sample parity cancellation. There is no general decision consequence or renewal on this evidence.

## Verification and remaining review

[CarryBand.lean](CarryBand.lean) checks the endpoint identity given the row sums, the coprime gap, distinct boundary vectors and reconstruction given column support in both directions. All four declarations passed Lean 4.19.0 at trust zero. The floor construction, asymptotic estimates, ordered counts, physical layout and transfer to graph laws remain hand arguments.

Run `python3 -B carry_band.py` here. [The finite checks](carry_band.py) compare 518 height and width pairs, 6,312 floor fillings including 190 endpoint ties, and 52 path reconstructions. A reduced vertical packet model checks three free triples and 48 one-query deletions, including 28 changes of array and eight component splits. It keeps one distinguished name per selected row even after deletion and identifies the other names up to permutations fixing these names. An exterior position detects an incorrect change of array. This control uses one-column windows. The separate [WIDTH replay](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/controls.py) checked 3,428,699 horizontal tuples per side, 1,985 types and 156 gap lists.

Review the owner's lower example independently of the upper comparisons. For this extension check in particular the outside-neighbour convention and which horizontal equalities the converse needs. The template provenance is given in [WIDTH's source comparison](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/checks.md). The comparison here makes no independent priority claim.
