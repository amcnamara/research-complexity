# Where each accepting run has to return

**MOTION · candidate for [update](../../../../../../OBLIGATIONS.md).** On the [six endings](source.md) the prefix can be copied in one pass. If the machine makes only linearly many work moves before seeing the ending, it has to come back near almost every designated input advance. Within a **constant distance** of the old head position there must be a surviving change at the cut, an actual later edit on each accepting continuation and $`\Omega(S\log S)`$ later crossings per nearby edge. The movement can be allocated to individual input advances without reusing a transition. The full statement permits a larger prefix budget at a price in distance.

## Statement

Use [source.md](https://github.com/amcnamara/research-complexity/blob/c216646319f3b6fdeccea1786e9c13e46acf5b53/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/source.md) at the indicated revision. For $`N=2^n`$, $`L=\lceil\log_2 S\rceil`$, take integral $`256n\lceil\log_2 n\rceil\le S`$ and $`SL=o(N)`$. Binary AND and OR, unary NOT, free inputs, fan-out and output, either convention for constants. The input is the full table in increasing address order. Draw the uniform seed $U$ before running the machine, with the source fixed before choosing the machine. Keep multiplicities. The two prefixes $`p_{\beta}(U)`$ for $`\beta\in\{0,1\}`$ end just before 126 remaining bits. Six fixed suffixes give three YES and three NO in each row, with opposite answers across rows. Only the three YES continuations of each row will be charged. The designated advances consume the $`N/4`$ positions of the first half of the high selector's one-slice. These are the $B$ chunks of length $`128t`$ in the source.

Fix an exact deterministic decider for **all** words, with finite control, a fixed finite alphabet, one work head on the integer line and a separate pausable read-only forward input with permanent marker. A step sees the two scanned symbols, may write only at the work head, moves it at most one and advances the input by zero or one. No reset, clock, coordinate signal, advice channel, support feedback or other storage. The target starts blank without length advice. The proof even grants an arbitrary initial tape, head and state depending only on $`(n,S)`$ for free. There is one decision through halt. Normalize early decisions by draining without work moves or changes and make the final verdict a stationary action.

The cut is just after $`N-126`$ advances, before inspecting the next bit. Write $P$ for work moves through the cut, $V$ for the span of all work positions through the cut including both endpoints, and set

```math
A=1+\lfloor P/N\rfloor,\qquad
k=\lfloor(SL/(2^{20}n))^{1/3}\rfloor .
```

Fix $`0\lt\varepsilon\lt1/2`$. There are positive constants depending only on the machine and $`\varepsilon`$ such that for all sufficiently large $n$, outside seed mass $`2^{-\Omega_{M,\varepsilon}(SL)}`$, the following holds in **each row** with $`P\le cNk`$. No conditioning on that cost is taken. There is one grid of blocks of $`R=DA`$ consecutive work cells for a fixed integer $`D\ge2`$. For at least $`(1-\varepsilon)N/4`$ designated advances the block containing the work head **on departure from that input position** has all these properties.

1. Some cell still differs from its initial symbol at the cut.
2. On **every** one of the three accepting continuations, a cell in the block changes after the cut. Restoration still counts. Every internal edge and both bounding edges are crossed $`\Omega_{M,\varepsilon}(SL/A)`$ times on each such run, including any holds and work after the input ends.
3. At most $`C_0R`$ prefix advances occurred on the block, counting even undesignated positions, for a fixed integer $`C_0`$.

These are joint statements about **the same blocks**, with no claim that the changed sites within a block coincide. A crossing is a unit work move, regardless of writes. The repeated crossings force a scan of the old symbols before their first possible replacement. They need not repeatedly read the same value or use it in a particular encoding.

There are $`\Omega(N/A)`$ such disjoint blocks. A block supplies $`R-1`$ internal edges per accepting continuation. Using only those edges, one can assign $`\Omega(SL/A)`$ distinct later moves to **each** qualifying advance on that run, since $`(R-1)/(C_0R)\ge 1/(2C_0)`$. Just order the moves and divide among the advances. Every assigned move is within $R$ of the corresponding old head position. No transition serves two advances. Neither edits nor the costs of different runs are added. For $`P=O(N)`$ this already forces $`\Omega(NS\log S)`$ post-cut movement per accepting run. A separate aggregate bound below retains that movement order up to the full stated prefix cap.

## A way to count arbitrarily scattered blocks

All logarithms below are binary. The main test is whether a selected collection of blocks can host many of the designated advances yet cost very little to describe for **one** future. Selection can depend on the entire history. We will apply the test to a different collection for each failure, always against the same original denominator.

Put $`\alpha=\varepsilon/10`$. Call a subset of the physical positions of one chunk substantial if it has at least $`\alpha(128t)/4`$ entries. It then sees at least $`\alpha t/4`$ distinct seed coordinates, since each repeats 128 times. Define

```math
m=\lfloor\alpha k/64\rfloor,\qquad H=\lfloor\alpha mt/8\rfloor=\Theta_\varepsilon(SL).
```

Any $m$ distinct chunks with a substantial subset in each see at least $H$ coordinates together. By the pair intersection bound in [the source](source.md#a-projection-source), the union has size at least

```math
m\alpha t/4-\binom{m}{2}5t/k\ \ge\ H .
```

Thus we may keep **fragments** of chunks. In particular it will be harmless to split a chunk many times between neighboring blocks.

Let $`g\ge1`$ bits encode a work symbol. Make larger tiles of width $`W=R\lfloor H/(64gR)\rfloor`$ aligned to the block grid. Here $D$ is fixed before taking $n$ large. We have $`H=\Theta_\varepsilon(nk^3)`$, $`A\le 1+k`$ for $`c\le1`$, and eventually $`H/(128g)\le W\le H/(64g)`$. Use coordinates relative to the initial head. Choose a common shift with

```math
W C+R J\le 2P ,
\qquad (1)
```

where $C$ counts prefix crossings between tiles and $J$ those between blocks, including tile crossings. This follows by averaging the same shift modulo $W$. Use only tiles meeting $V$, at most $`(P+1)/W+2`$. Keeping whole tiles is allowed since their untouched initial cells are common. A chunk with advances in more than one tile needs a tile crossing between the old heads at its first and last advances. These time intervals are disjoint. Choose $c$ sufficiently small that $`C\le\alpha B/4`$ by (1), using $`B=N/(512t)`$ and $`H/t=\Theta_\varepsilon(k)`$.

A **mask** selects any subset of whole blocks on these tiles. Suppose at least $`\alpha N/4`$ designated advances are on selected blocks. Discard the split chunks. There are at least $`\alpha B/2`$ intact chunks with a substantial selected subset, since the discarded fraction is at most $`\alpha/4`$ and all insubstantial chunks together lose at most another $`\alpha/4`$ of the total. Sort those intact chunks by tile and then by input position. Make $G$ groups of $m$ and a possible remainder. There are constants independent of $D$ with

```math
GH\ge c_\alpha N,\qquad G=O_\alpha(N/H).
\qquad (2)
```

Indeed $`B/m\to\infty`$ and $`BH/m=\Theta_\alpha(N)`$.

### What a group records

In a tile shared by successive groups mark the last advance of the earlier group's last counted chunk there. Include a possible remainder when marking. At most $G$ marks divide each affected tile's history into portions. Give each full group its portions including every visit in them. Unused tiles and remainders stay with the reference. Within a portion **only departures on selected blocks will be substituted**. The mask is constant in time, including at marks.

Use one designated accepting suffix and one rule for handling the cut, specified below. Each group has a prefix-free record.

* Give the rule, prefix row, suffix, widths, shift, cut state and work position, and the list of owned portions with tile indices and first and last flags. Send the $`W/R`$ mask bits in each listed tile. At a mark send the full tile snapshot immediately after the marked advance to both incident portions if owned. A simultaneous crossing writes only the departing cell.
* Split prefix visits at tile crossings, marks and the cut. Give each portion's visits in order with entry and exit controls, positions, input cursors, exposed letters and flags. The pre-read cut can use the prescribed suffix's first letter. Visits start on the tile and include the departing transition. There are at most $`C+G+1`$ visits in all. A mere landing just at the cut writes nothing at the destination. Ordinary headers, indices and counts cost $`O_M(n)`$ per group, portion or visit since $`P\le N^2`$ eventually. The number of stays need never be given.
* Within each recorded visit include **all** crossings between blocks, even those between unselected blocks. At each give direction, arriving control and exposed symbol, and the number of input advances since the preceding crossing in this visit or its start. Entry position and directions fix the visited blocks and the landing positions. The old and new cursors determine the consumed intervals. Use a terminating flag and a self-delimiting code of length $`O(1+\log(1+u))`$ for a gap of $u$ advances, for example the binary length of $`1+u`$ in unary followed by its digits. If the last step leaves the tile, its fields may be repeated in the visit header. Endpoints at a mark or the cut are already specified.
* In the last portion of a tile, when owned, include its selected blocks' contribution to the chosen cut rule. Write $Q$ for the total number of bits for that rule, apart from $`O_M(n)`$ headers per listed portion. We allow one fixed extra header per participating tile.

Reading all fields with counts first or terminated lists makes this a code for a **single** group. Let $`l_i`$ denote the lengths on a reference run. The description bound is

```math
\sum_i l_i\le F_M\left((n+W/R)(C+G+1)
 + J\log(2+N/J)\right)+2gWG+Q .
\qquad (3)
```

The $J$ term is zero for $`J=0`$. The gaps are on disjoint pieces of the prefix with total at most $N$, giving (3) by concavity. In particular one does not transmit an $n$-bit cursor at each small block crossing. The factor $`F_M`$ may cover the fixed suffix length. For fixed $D$ and large $n$, the ordinary header term with $n$ is $`O_{M,\alpha}(nAN/H)=o(N)`$. The mask term is $`O_{M,\alpha}(N/D)`$. Since $`J\le2N/D`$, the gap term is $`O_M(N\log(2+D)/D)`$. The constants in these estimates can be taken independent of $D$.

### What can be exchanged

Fix the machine, its common initialization, length and threshold. For a possible group record $a$, form $`\mathcal P_a`$ from patterns of the **selected** advances in that group's portions across occurrences of this record. Range over all source runs in scope, grids, masks and valid cut rules. The record fixes those positions by its visit endpoints, crossing gaps, directions and mask. Each pattern specifies at least $H$ distinct seed bits because it includes the chosen fragments. A record may have many witnesses with different behavior elsewhere.

Choose any reference run. For each of its full groups independently, take one donor realizing any pattern from its record's set. Replay the reference in order, using that donor's segments within selected blocks of the group's portions. Other segments come from the reference. At the first visit, the selected blocks start on the common tape or a matched snapshot. Later visits to those blocks in this portion keep exactly the donor's previous changes. No step in the other blocks writes them. At a mark, the outgoing symbols in all selected blocks are restored to the matched snapshot, even if the marked transition was unselected. Unselected cells have stayed with the reference throughout.

On any change of supplier, entry position and control agree, as do the cursor and the symbol then exposed. Take each consumed range from its own supplier. If a segment tested a letter that it did not consume, the exposed letter fields carry agreement through all subsequent empty ranges up to the consuming segment. The last prefix advance cannot inspect the suffix. Crossing writes remain on the old cell. Thus the cut has the reference head and state, and each tile's selected blocks have either the reference contents or the joint contents of the donor of its last portion. Nothing about the step counts within segments must match.

Each cut rule below ensures a legal accepting continuation for **these** contents with the fixed suffix. Distinct pattern choices yield distinct words by disjointness of the selected advances. These words may be outside the source. Full-domain soundness and the log catalogue bound $Z$ in [source.md](source.md#reaching-the-exact-threshold) give

```math
\sum_i\log|\mathcal P_{a_i}|\le Z .
\qquad (4)
```

For each fixed $a$ the probability that some such occurrence exists is at most $`|\mathcal P_a|2^{-H}`$, by the partial projection bound on its fixed positions. In particular, if $`\log|\mathcal P_a|\lt H-l_a-\lfloor H/8\rfloor`$, that probability is at most $`2^{-l_a-\lfloor H/8\rfloor}`$. Summing the prefix-code weights gives one exception of mass at most $`2^{-\lfloor H/8\rfloor}`$, simultaneously for both rows, grids and masks. No independence among records or conditioning on trajectories has been used.

On every remaining run, (3) and (4), with $`2gW\le H/32`$, imply

```math
\frac34 GH\le Z+o(N)+O_{M,\alpha}\big(N\log(2+D)/D\big)+Q .
\qquad (5)
```

Since $`Z=o(N)`$, choose $D$ sufficiently large and use (2). There is a constant $`\delta\gt0`$ depending only on $`\alpha`$ such that **every mask receiving at least $`\alpha N/4`$ designated advances must have $`Q\ge\delta N`$** under any valid rule below. We can increase the fixed $D$ further while retaining the same $`\delta`$.

## Four ways to select blocks

Apply the following tests on the same grid. Each uses one suffix at a time. A rule for a tile with no selected blocks is empty.

**No cut change.** Select all blocks on which every symbol at the cut equals its initial symbol. The shared initial tape gives identical contents on every selected block at the cut, so the reference continuation works. The extra cost is zero.

**Too many advances.** Select blocks with more than $`C_0R`$ prefix advances. Their total length is at most $`N/C_0`$. Sending the exact cut contents costs at most $`gN/C_0`$ and again restores the reference. Choose $`C_0\gt 2g/\delta`$.

**No subsequent edit.** Fix any one of the three accepting suffixes. Select blocks where no work symbol changes on this continuation, from the cut through halt. If the cut head is inside one such block give its exact cut contents, costing at most $gR$ once. For every other selected block give its table of responses from either side. Augment the finite state by the suffix cursor, including the marker. From each entering state use the cut symbols and follow the local machine up to exit, acceptance, rejection, first actual change or infinite internal motion. Give the type and, at an exit, the side and new augmented state. The table takes $`O_M(1)`$ bits independent of $R$ because the suffix has fixed length.

On the reference continuation each actual entry into these blocks exits or halts without an edit. A matched table on substituted contents supplies exactly that outcome. Exit on either side lands on the corresponding adjacent cell, and the augmented state handles all holds. The contents stay unchanged, so this works on every return with no time bound. All other cells run the reference computation. This uses the finite gap method of [PREFIX](https://github.com/amcnamara/research-complexity/blob/2314ea47bf190742ada296cf53fb3d2025854276/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix/result.md#how-much-must-each-part-of-the-tape-explain) on scattered blocks instead of a whole tile. Since the relevant tiles have total length at most $`P+1+2W`$, the price is

```math
Q\le gR+O_M((P+1+2W)/R)=O_M(N/D)+o(N).
```

Increase $D$ once so this is less than $`\delta N`$ for all large lengths.

**A rarely crossed edge.** Fix one accepting suffix again. Mark each edge traversed fewer than $`\eta H/A`$ times after the cut, for a small constant $`\eta\gt0`$. In each relevant tile include both bounding edges when looking for marks. If there is a mark, let $i,j$ be the first and last marked edges in spatial order. Select all blocks meeting the cells strictly between these edges or incident to either edge. This covers every block incident to any marked edge. If $`i=j`$ the interior is empty.

In each selected tile, send the exact cut contents of the selected cells outside the interior, at most $`2R`$ cells. Give the two edge indices and an ordered list of all subsequent interior visits. There are at most $`1+2\eta H/A`$ visits. At entry give side and augmented state, and at exit give side and new augmented state or a terminal flag and verdict. Use a terminating flag per list. If the initial head is inside, its position is in the cut header. Each crossing writes only its departing cell, including when two such interiors abut. The interior starts with one donor's joint cut contents whenever substituted. Replay that donor's own visits there in sequence, interleaving reference segments and any other substituted interiors at the matched entries and exits. This preserves the fixed suffix and verdict. Unbounded motion outside the tiles is immaterial. The same reasoning permits using the reference everywhere when no selected last portion was exchanged.

There are $`O_{M,\alpha}(AN/H)`$ participating tiles. The two indices per tile fit the ordinary headers. Thus

```math
Q\le O_{M,\alpha}\left(\frac{AN}{H}(R+1+\eta H/A)\right)
 = O_{M,\alpha}(\eta N)+o(N)
```

because $`A=O(k)`$ and $`R=DA`$. Choose $`\eta`$ sufficiently small. The bound now excludes this mask from reaching $`\alpha N/4`$ designated advances as well.

There are eight masks, the first two once and the other two for each of the three endings. Their union covers at most a fraction $`8\alpha\lt\varepsilon`$. Every advance outside the union satisfies all three properties in the statement. This use of the **same prefix history, blocks and advance positions** is where determinism matters. The argument would also work for any fixed number of accepting continuations of bounded length by shrinking $`\alpha`$ and using their actual lengths in the finite control cost.

## Aggregate cost on the previously visited span

There is a useful companion bound when $A$ grows. For each charged continuation individually, let $`c_e`$ be the number of subsequent crossings of edge $e$. Then on the stated good seeds under the prefix cap,

```math
\sum_{e\text{ internal to } V}\min\{H,c_e\}=\Omega_{M,\varepsilon}(NH).
\qquad (6)
```

For this test take **all blocks** as the mask. Include the following cut rule and grids in the prefix code above using a fixed tag. Average the sum of the three quantities $`WC, RJ`$ and $W$ times the sum of $`\min\{H,c_e\}`$ on tile boundaries internal to $V$, each **normalized separately** by its average over shifts. Omit zero-average quantities. Some shift makes each quantity at most three times its average. The averages are $P$, $P$ and the left side of (6). The proof above works with 3 replacing 2 in (1) by decreasing $c$ and increasing $D$ at the outset.

Send exact cut symbols on the at most two extreme tiles. On each other tile either send its exact symbols or use its two bounding edges as the visit boundaries, whichever is cheaper. There are no fringes. If either count exceeds $H$, the raw cost is at most $H$. Otherwise the two crossing counts pay for the visit list plus constant overhead. Each edge contributes to at most two lists. Therefore, writing $X$ for the left side of (6),

```math
\delta N\le Q\le 2gW+O_{M,\alpha}(AN/H+X/W).
```

This gives (6) since $`W=\Theta_{M,\varepsilon}(H)=o(N)`$. Its shift can depend on the continuation. This is a separate lower bound on one run, with no addition to the block charge or across shifts. The aggregate estimate follows the [supervisor's clipped crossing calculation](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) with the projection parameters of this ticket.

## Controls and decision

**Copy and defer.** Writing one symbol per cell and advancing both heads costs $`N-126`$ work moves before the cut. The theorem then forces repeated motion and edits nearby even if all verification waits for the marker. A single return scan can read the whole copy. It crosses each of its internal edges only once, and any fixed number of such scans fails as well, even if followed by arbitrarily expensive work outside the old span. The estimates allow recoding or duplication anywhere.

**Expensive prefix.** The hypothesis on $P$ matters. Given the length and threshold, a decider can compute the verdicts on all $`2^{126}`$ endings while holding the last prefix symbol, and keep that fixed-size vector in finite control. It can then read the ending without moving the work head. For example at each fixed rational exponent, enumeration of all gate descriptions and all addresses for each ending, using a saved copy and counters, takes at most $`2^{126+O(SL)}`$ times a fixed polynomial in $N$ on one work tape. Each address test can use polynomially many scans of polynomial-length registers. This comparison grants the length before the cut for free as permitted by the strengthened lower model. A free nonuniform trie also removes the finite-control price.

**A checked guess separates the locations.** At $`S=n^2`$ or any fixed rational exponent, a fixed machine from blank can guess one bit. If it guesses one, copy to the right and keep all work in the nonnegative half-line. Otherwise use the reflected layout in the nonpositive half-line. Mark the origin on a separate track. The bit predicts whether the last 126 bits equal one of the three listed suffixes for pairs containing index 1. Keep a fixed-length rolling buffer, reject a wrong guess at the marker, and on a match decide the actual MCSP instance by unrestricted exact verification on that half-line. No length is supplied. Count the input after copying and compute the threshold there, using integer roots for the fixed rational power. The same enumeration bound as above suffices on valid lengths. Short words use a fixed default prediction and the same exact check with the actual length.

This machine is sound on every branch and has a correct guess on every YES word. Copying costs one move per prefix bit plus constant setup on either branch. In each row there are accepting endings requiring **opposite** guesses. The corresponding accepting paths have disjoint work edges and share at most the origin as a changed site. There is no common collection of charged sites for those paths. In a deterministic run the entire pre-read history is common even to the rejecting alternatives. The proof takes away all the bad masks on that one history. It makes **no** assertion of expensive rejection. A single-continuation movement argument still works for accepting paths with local guesses by choosing one witness per seed and recording possible unedited gap outcomes as a finite relation. It cannot furnish the common-location conclusion or a deterministic time separation.

**Decision.** This is a physical locality result conditional on prefix motion. It neither adds the prefix and suffix lower alternatives as if both held universally nor identifies the preceding bit as the reason for the full expense. On the twelve-entry promise a fixed buffer suffices. The cost comes from correct behavior on mixed words as well. The direct unconditional time consequence is only $`\Omega(Nk)`$, since an expensive prefix may avoid the later bill. At $`S=\lfloor N^\mu\rfloor`$, $k$ is of order $`N^{\mu/3}`$ for fixed $`0\lt\mu\lt1`$. Even the conditional $`NSL`$ scale has additional exponent only $`\mu+o(1)`$. The [endpoint](../../../../../../STATE.md) stays open. A stronger time route must cover machines doing the expensive work before this cut and beat the guessed-verification scale. No novelty or independent review verdict is claimed.
