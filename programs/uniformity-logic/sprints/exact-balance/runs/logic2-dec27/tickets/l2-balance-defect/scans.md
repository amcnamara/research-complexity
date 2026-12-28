# How many bits a connected observation can see

Fix the [sole-isolate model](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) at the **original** [universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). Use [these particular frames and intended moves](grid.md#an-impossible-prescribed-stream). The compiler constants $c,W$ and $`R=10c(W+5)`$ are fixed throughout. Write $`d=6+C_0\ge7`$ for the exponent with the positive cost constant of the fixed unary routine. For each fixed integer $`C\ge1`$ use

```math
 s=S(j)=2j+4+(j+2)^d,\quad n=2cs^2,\quad k=\min(n,C(j+1)),\quad
 b=6974+a,\quad H=2^a,\quad j+1=JH.
```

All estimates below apply for sufficiently large $a$. We will have $`q\to\infty`$ and $`q=O(b)`$ in the grid. Thus $`w=\lfloor(H-4)/(3q^2)\rfloor\ge1`$. These are parameters of the **prescribed stream**, with no change in any physical transition, port or radius.

## From a bit string to one square

Use the [physical block construction](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#locality-at-a-physical-tick). Here are the details needed for this stream. On *every* full edge assignment specify a letter at every column and row. Use the actual sign, carry, digit and boundary fields of the [modular square](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). Keep the outer guess, unary conversion, frame checks, allocation, initial test and timer genuine. Side $s$ gives exactly $`s-1`$ transitions under the [joint ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#exact-outer-times).

* At boundaries of simulated moves prescribe the canonical physical configurations with the intended state, head marks, buffers, step count, reset registers and clean scratch. Each populated slot has fixed contents or encodes one specified edge variable. Its index does not depend on the variable's value.
* In a move include the required incident bits, if any, and **all three** scanned simulated symbols, including idle tapes. Call this set of at most six edge variables $Z$. Every legal pattern on $Z$ gives the specified indexed instruction by [the table](grid.md#the-actual-table). Run just that block of physical transitions from its prescribed configuration. The selected record passes every comparison, including reads and left exits. The simulation traverses the entire list even after selection, compares payload only at head marks and copies into the other buffer. Unmarked symbols copy without accumulation. Cleaning, counter update, swap and the deadline and acceptance checks give exactly the next prescribed configuration. This assertion is local to a single move.
* The loop boundaries, movement directions, selection scan lengths and physical positions at block end are fixed for these moves. The paths of the physical heads use field markers and the prescribed simulated head routing. Neither the data bits nor selection among records with those same actions changes the duration. The common physical tag in **every** column includes the joint instruction with the reads at all physical heads. Even a pass which ignores a symbol in its control can reveal that symbol. We account for these reads below.
* Every star can be satisfied on its own. Use the resulting fixed block length also on patterns violating it. For those patterns keep the prescribed configurations at the boundaries and put defaults in the intervening computation fields and outgoing tag at the start. Use letters of the product alphabet with the unchanged geometric fields. Include the star among the dependencies of each source row in that block. A failed check simply affects the vote in the graph formed from these letters.
* After the last Read, all occupied bit slots have been erased, even on the intended configurations with earlier errors. The old buffer, selected record and temporary registers are cleared by the scans. Finish sees three blanks. Hence there is **no variable data**, including at idle heads, in the prescribed hold. Hold success to the final relay and put the accepting stop on the last row. The total of the prescribed lengths fits the timer by the uniform pass bounds of the [scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), which count the same passes even if one uses a different legal pattern in each block.

For a boundary update the arriving instruction determines the next configuration. The outgoing tag there is checked against that configuration. No rule can require two conflicting choices for its fields when the stars of both blocks hold. Head positions stay inside the square since the prescribed paths concatenate and have unit speed. This verifies the physical history rule on every scope whose involved stars hold, including initialization, state transfer and the final stop.

Use [the fixed slots](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#pushing-the-laws-forward), with the corner tail shortened and name one isolated. The result for any assignment is a single graph of order $n$, with the row comparisons. Let $`\mu`$ be the signed experiment of [the copy lemma](copies.md#inputs) with the signed extension from [the grid](grid.md#a-signed-extension-with-controlled-weights). The goal in this section is to establish its two missing hypotheses.

## Duration of the variable part

Let $I$ contain the rows during simulated moves, including their endpoint configurations. Outside this interval there is no dependence on the edge bits. Its length is $`O(j^5)`$. The potentially longer deterministic preparation does not enter this bound.

In detail, write $`P=b+H+2`$ as in the scans. Use their coarse $`O(P^3)`$ upper bound per full pass. For a **fixed** three-tape description with 127 rows, a record has only a constant number of fields of width $`O(b+2)`$. The number of passes per move is polynomial in $`b+2`$. This follows from the list scan, record resets, constant passes per record bit and per simulated tape, head-mark pass, full cleaning and tally update. Slot offsets advance together, with no loop of full-layout scans indexed by all $P$ slots during a move. See the [cost table](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#uniform-simulation-cost) and [actual markers](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#a-bound-on-actual-markers). Thus at most $H$ moves use $`O(HP^3(b+2)^r)=O(j^5)`$ rows for a fixed $r$. This uses the specified pass structure. Just knowing the sixth-power time bound would lose a power here.

Each full move also takes at least a constant times $Hb$ ticks. The two buffers are swept to copy and erase a configuration of three tapes with $P$ slots of field width $`b+1`$, on a fixed number of one-sided tapes. This lower bound includes dummy moves. Consequently even $`(2R+1)k=O_C(JH)`$ consecutive rows have length smaller than one full move eventually, since $J$ is fixed and $b$ grows. Such an interval meets source rows of at most two moves. The same is true on the circle, as the complementary interval to $I$ is longer than this span. Assign boundary rows to their outgoing block, or the hold at the end.

## A window of columns and ticks

Use the [groups of intersecting patches](copies.md#inputs). For some effective integer $`D_0\ge1`$ independent of $a,q,w,C$, an active group of $t$ centres uses at most

```math
 D_0\left(1+\frac{t}{wb}\right) \qquad (1)
```

edge variables to determine **all letters** in its patches. An inactive group uses none.

To prove (1), enclose the projections of the group in two circular intervals of length at most $`D=(2R+1)t`$. Split at cuts if needed. Include $Z$ for each of the at most two blocks, hence also the choice to use defaults. Fix these values temporarily. Control, selected scratch, simulated writes at marked slots and comparisons now introduce no new variable. The only remaining dependencies are individual payload bits in the buffers, reads at physical heads and temporary copies. The following count includes old data still visible part way through erasure.

1. In either buffer a window of $D$ columns sees variable data only at slots carrying a designated edge bit. Each tape has such slots at spacing $w$ in slot index, with only a subset still populated. They occupy fields of width $`b+1`$ separated start to start by at least $`w(b+1)`$. Even allowing a whole field to encode its bit, there are at most $`2+D/(w(b+1))`$ such fields per contiguous window per tape. The old and new copies have the same slot indexing. A temporary unchanged copy in the new buffer uses the same index in the old one. The head-mark lookahead accesses marks, which are fixed.
2. During $D$ ticks, every physical head reads a window of diameter at most $D$ by unit speed. Apply the same field count there, including every idle read. Enlarge by a fixed number of positions and ticks for the bounded delay of copying. At block boundaries the temporary registers have been reset. While one record bit can persist throughout many scans, it is already determined by $Z$. No unmarked symbol is stored long term elsewhere or combined into a running flag. Thus repeatedly observing the indexed joint tag in distant columns is covered by these head windows.
3. Sum over both buffers, tapes, split windows, heads and blocks. Take the union over the at most $`2^6`$ local patterns per block, so the dependency set is chosen without seeing their values. These are fixed factors. Substituting $D$ gives (1). In particular $`D_0`$ can be obtained by counting these finite windows, multiplying their constant and linear bounds by the number of patterns and adding the costs of the stars. No uniform bound over all implementations of a complete test is used.

## Applying the two bounds

For any two fixed slots, (1) gives a bounded number of edge variables, eventually at most $`h=\lfloor 2q/3\rfloor`$. The signed marginal on that set is a genuine distribution, satisfying all the included star equations. For a cell test the patches include the required rule walks and the dependencies of every involved block. The rules above therefore pass almost surely in that marginal. By the compiler, every genuine tail slot votes, and no off-tail nonisolate can vote. Single and pair moments are those of the deterministic winning slots and the isolate, totalling $`cs^2-1+1=n/2`$. Thus $`Q(\mu)=0`$ before uniform naming and also afterwards. This does not claim any globally legal assignment of bits.

Now take

```math
 q=\left\lfloor\frac{b}{128D_0 C J}\right\rfloor,\qquad
 p=\left\lfloor\frac{q}{4D_0}\right\rfloor,\qquad
 T=\lfloor\sqrt j\rfloor .
```

For large $a$ these are positive and $`w\ge H/(8q^2)`$, by the formula for $w$ and $`H/q^2\to\infty`$. For a fixed placement with fewer than $p$ active groups, sum (1) and use the bound of $k$ centres in total. The number of variables used is at most

```math
 D_0p+\frac{D_0k}{wb}\le\frac q4+\frac{8D_0CJq^2}{b}
 \le\frac q4+\frac q{16}\le h . \qquad (2)
```

The event that this placement realizes the **specified** answer depends only on these variables. The centres and all mentioned names have fixed slots. Construct each induced ball within its patch and check equality, including absence of extra reached vertices and the exact boundary edges. A slot reached outside the proposed list means failure, regardless of which unused name it would receive. Conversely every required slot must be reached. Root comparisons use the prescribed row numbers. Neither placements nor group membership depend on letters. Thus the event is a test on the genuine marginal in (2), and its signed weight is nonnegative.

Enlarge $I$ by $`(2R+1)k`$ rows on both sides to obtain $U$ of length $`u=O_C(j^5)`$. The deletion length $`l=Tu+1`$ obeys

```math
 l+1+2k(l+2R)=O_C(j^{13/2})\le s,
```

since $`d\ge7`$. Both hypotheses of the [copy lemma](copies.md#lemma) now hold. With $G$ as in [the signed extension](grid.md#a-signed-extension-with-controlled-weights), the resulting laws $`\rho`$ have

```math
 0\lt Q(\rho)\le 2Gn^2/T^p.
```

For completeness, eventually $`p\ge b/(2048D_0^2 CJ)`$ by rounding each of $q,p$ down by at most a factor two, and $`\log_2 T\ge b/3`$. Hence $`p\log_2 T\ge b^2/(6144D_0^2 CJ)`$. The numerator costs $`\log_2(2Gn^2)=O_C(b\log_2 b)`$, eventually at most half this last lower bound. Since $`\log_2 n\le4db`$ eventually, one effective choice in

```math
 Q(\rho)\le 2^{-\gamma_C(\log_2 n)^2}
 \quad\text{is}\quad
 \gamma_C=\frac{1}{196608d^2 D_0^2 CJ}.
```

All constants come from the fixed machine, the compiler and the selected level multiplier. In particular, even the very large fixed frame prefix affects only constants and the onset of the estimate. [Band.lean](Band.lean) checks the arithmetic in the field count and (2). [bands.py](bands.py) tests the spacing and the large-parameter inequalities at separate scales.
