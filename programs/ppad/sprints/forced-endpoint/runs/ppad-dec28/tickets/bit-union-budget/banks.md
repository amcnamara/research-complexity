# Two banks attain the optimal leading call count

**The minimum union ratio is two.** Use the [compact prints](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) or [signed clocks](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md) with the common colour supplied. Each execution may inspect at most $`\ell d-1`$ printed bits. We need to hit one true name using at most $`L=n^2`$ ideal membership attempts including any outputs. With $`q=d+o(d)`$ witnessed Boolean calls the minimum asymptotic ratio of available print positions $R$ to $`\ell d`$ is

```math
\inf\ \limsup_{n\to\infty}\frac{R}{\ell d}=2.
```

In fact the lower bound is on the limit inferior of every such family. The construction uses precisely two fixed sets of $`(d-1)\ell`$ input positions, one per readable role. Each path reads at most one set. Its call count is $`d+O(\sqrt d)`$. This improves the [previous two-bank upper bound](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/adaptive.md#a-single-physical-implementation) of $`2d+7`$ while matching the leading coefficient of the three-bank construction.

## Model

Apply [the printed access rules](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/thresholds.md#parameters-and-access). There are exactly three tagged answers $A,B,C$ besides the source, which has a fixed internal first successor. At either supplied colour the private coordinate strings in the three roles are independent arbitrary words of length

```math
a=\begin{cases} n&\text{compact},\\[0pt] n-1&\text{signed clocks},\end{cases}
\qquad d=a-\lfloor\log_2 L\rfloor.
```

In the clock case take the first $`n-1`$ raw digits and infer the last one from parity. The entire vertex in each role is determined by that word and public data. Use sufficiently large admissible $n$ so $`d\ge1`$ and $`d+1\le a`$. The upper bound needs only these size conditions.

A call applies one Boolean function to a single answer vertex. The response is witnessed at some answer and the witness may change every time, with identical functions answered consistently. The functions can inspect the tag, hence prescribe a different test in each role. They see no other private data. Every dependency on the printed maps in setup, question formation and decoding is charged. All strategies must succeed deterministically on every agreeing print and every legal total reply rule. For the lower bound allow unlimited computation and interleaving. The union counts each physical print position once over the entire strategy, including across mutually exclusive branches.

## Lower bound for arbitrary subsets

Every variable bit of either printed map belongs to just one address suffix, whose $\ell$ bits encode a raw digit by parity. All other positions are fixed. Even two equal numerical addresses use separate positions. In role $i$ let $`h_i`$ be the number of entire variable suffixes present in the union, capped at $`d-1`$. This allows redundant suffixes and even ones that are never completed along any path. It follows that

```math
\ell\sum_i h_i\le R.
```

To simulate a read tree, answer the first $`\ell-1`$ distinct positions in a suffix by zero and request its true digit only at the last position. Previously seen bits are cached. Unfinished suffixes can be completed at the end to either parity. There are at most $`d-1`$ completed suffixes on any execution and at most $`h_i`$ in role $i$. Thus fragmentation, sharing and the times of the reads are harmless in the [role-cap argument](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/count.md#an-adaptive-bound-when-the-division-of-reads-is-limited).

For completeness give role $i$ the capacity to answer $`d-1-h_i`$ fresh labels. Maintain one pool of words per role. Start with every word and answer a direct digit or a fresh assigned label by the larger half of its pool, keeping that half. A repeat takes its prior value and no capacity. An assigned label is evaluated on the full vertex of that role. Reject all attempts provisionally. If the total capacity suffices for $q$, every role still has at least $`2^{a-d+1}\gt L`$ words. Choose an untried word from each pool. Every label retains its designated witness. The same print and an extension to a legal total rule realize all the failures, also at every earlier prefix. Therefore

```math
q\ge 3d-2-\sum_i h_i,\qquad
R\ge\ell(3d-2-q).
```

For the specified rate this gives the claimed lower bound. It assumes no advance choice of the most-read role. Separately, [two-hit counting](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/count.md#latent-triple) gives $`q\ge d+1`$ under the path cap even with unrestricted union.

## Sixteen possible prefix pairs

Take the first two private digits in $B$ and $C$ as a row and a column, each with four values. The actual pair $x$ lies in a set $F$ of live cells. Initially $F$ contains all sixteen cells. Delete a cell only when a reply proves it impossible. Conservative retention of extra cells is allowed.

Join cells when they differ in **both** coordinates. If $F$ occupies at most two rows, the role-$`B`$ prefix is one of at most two strings. The corresponding statement holds for columns and $C$. In either case go directly to the final reads.

Otherwise call $F$ wide. The following facts hold.

1. There is an edge. Starting with any cell, choose another in a different row. If necessary a third cell in a column distinct from both gives an edge with one of them.
2. The component of **any** edge contains all live cells except possibly one isolated cell. Indeed let the ends be $`(i,j),(k,l)`$. Any cell outside must meet both ends in a coordinate, hence must be $`(i,l)`$ or $`(k,j)`$. A live cell in a third row belongs to the component since it differs in column from at least one end. It is adjacent to at least one of the two possible outside cells. At most one can remain outside.
3. As cells are deleted, any cell still incident with an edge was incident with one earlier. An isolated cell can never join an edge.

For each nonisolated live cell maintain the same implication. **If that cell is true, the role-$`A`$ word starts with the recorded string.** Initially the string is empty. By the third fact, deleting cells preserves everything already recorded even if the component changes.

## Obtaining a block of information on one cell

Let $`D=d+1`$ and $`t=\lceil\sqrt D\rceil`$. Seek the next block of at most $t$ digits, taking only those still needed for a total of $D$. Denote its actual value on the role-$`A`$ vertex by $`z_1,\ldots,z_s`$.

Choose an edge $`p,p'`$ of the wide live set. On a role-$`B`$ vertex output the indicator that its row differs from that of $p$. On a role-$`C`$ vertex use the analogous column test. At $p$ both bits are zero. At $`p'`$ both are one. Keep those functions for $s$ calls.

Use the [earlier pair simulation](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/adaptive.md#simulating-a-pair-of-roles-with-an-exception). With previous replies $`y_1,\ldots,y_{j-1}`$, the role-$`A`$ function in call $j$ returns $`z_j`$ if the previous digits matched. Otherwise it returns the past response at the **first** mismatch. If a mismatch occurs, its reply must have come from $B$ or $C$. After that, every possible reply belongs to the same two fixed values. Hence the last reply belongs to those values unless $`z=y`$ throughout the block.

If $`y_s=1`$, set the root to $p$. If $`y_s=0`$, set it to $`p'`$. In either case truth of the root implies that the whole block equals $y$. Call this equality $P$. It is a test on the role-$`A`$ vertex alone.

## Transferring the implication

Start a spanning tree traversal of the root component. A marked cell $u$ has the new implication $`x=u\Rightarrow P`$. For a tree edge from a marked parent $u$ to an unmarked child $v$, ask one label giving

```math
A:\ [\neg P],\qquad B:\ [\text{row differs from that of }u],\qquad
C:\ [\text{column differs from that of }u].
```

* A one rules out $u$. If it were true all three values would be zero. Delete $u$ permanently, discard just this tentative block, and restart on the reduced set.
* A zero marks $v$. If $v$ is true the row and column tests both give one, so the zero implies $P$.

After a complete traversal append $y$ to the recorded string. The component fact proves the invariant for the larger string. No rule identifying the witness is used. Every inference in the construction holds even if repeated questions are allowed to change their answers.

A failed traversal removes a live cell. There are at most sixteen such rounds. At most $`\lceil D/t\rceil`$ completed rounds suffice, and each traversal uses at most fifteen extra labels. Thus a fixed schedule of

```math
Q=(\lceil D/t\rceil+16)(t+15)=d+O(\sqrt d)
```

slots suffices, including padding. The longer the blocks, the more calls a deletion can waste. Short blocks pay for more traversals. The displayed choice keeps both costs sublinear.

## Reading and listing

Use the suffix positions for digits $3$ through $`d+1`$ inclusive in roles $B$ and $C$ as the two banks. A selected bank reveals $`d-1`$ digits by $`(d-1)\ell`$ reads. Each specified two-digit prefix in the chosen role allows $`2^{a-D}`$ completions.

* If at most two rows or at most two columns remain, choose the corresponding bank and complete each live prefix there.
* Otherwise the set is wide and all $D$ digits of $A$ have been recorded conditionally. List their completions in $A$. If there is an isolated cell, choose the $B$ bank and add the completions of that cell's row. If the actual cell is nonisolated the first list contains the truth. If it is isolated the second does.

There are at most $`2\cdot 2^{a-D}=2^{a-d}\le L`$ candidates including the case of equality at powers of two. Compute the complete vertex of every candidate, with the appropriate tag, supplied colour, and reconstructed helper fields. Use only the allowed ideal trials. This gives

```math
r_{\rm used}\le(d-1)\ell\le\ell d-1,\qquad R=2(d-1)\ell .
```

## One shared layout

One acyclic implementation suffices with the stated label and membership primitives. Let $m$ be the vertex width and $`N=2m(2\lceil\log_2 m\rceil+4)`$ the binary print length. Unroll only the bounded round schedule. Use fixed choices of edge and tree order computed from the sixteen live flags, the root and the marked set. These have constant size independent of $n$. Maintain the block number by a one-hot register and store accepted digits in $`O(d)`$ status bits per round. Pad unused slots with constant functions. A new question is a Boolean circuit on one vertex with parameters from the earlier replies. Selection of the current digit block in $A$ takes $`O(d)`$ binary gates by selecting each offset among $`\lceil D/t\rceil`$ possibilities. A prefix scan or a block comparison uses $`O(t)`$ more. Including the vertex pins and tag tests this costs $`O(m)`$ per question and $`O(Qm)`$ overall, including the control updates. This unrolling shares the circuit for a given slot across all histories.

One shared selector drives $`(d-1)\ell`$ two-input choices between corresponding positions, with $`O(d\ell)`$ binary gates and $`(d-1)(\ell-1)`$ XORs for the parities. Each conditional access reads just its selected position. The fixed input union charges **both** wires at every choice. An eager evaluation of both input banks would exceed the path budget. The layout implements the path bound with selected reads, and its price as ordinary multiplexing includes the full union.

The list, including all signed-clock fields, fits $`O(Lm)`$ gates and pins by computing each completion separately. One may duplicate a listed candidate to fill unused slots. Allow $L$ ideal membership tests with $m$ input pins each and $`O(Lm)`$ gates for choosing a hit. This charges all data selection with free fan-out and counts each physical gate once. With $`G=Qm+d\ell+Lm`$, the indexed description costs $`O(G\log(N+G))`$ bits outside the two primitives. There is no free evaluation of either printed map. If membership were implemented by actually reading those maps the added positions would have to be charged.

## Controls

Removing the execution cap makes the minimum union exactly $`\ell d`$ for sufficiently large $n$ at the same allowed call rate. One bank of $d$ complete suffixes suffices without any calls, by listing at most $L$ completions. If $`R\lt\ell d`$, cache all repeats. Each path would then meet the removed cap, so the lower bound would require $`R\ge(2-o(1))\ell d`$, a contradiction. If an exact number of slots is requested, constant queries can fill them.

The signed-clock control needs only the supplied parity and $a$ independent coordinates. The lower bound uses a majority cut on each actual raw digit, including a possible read of the dependent parity coordinate. Both the parity digit and every helper depend on a single role. The upper bound uses only the independent coordinates. No projection of an endpoint is treated as a verified name without listing and testing.
