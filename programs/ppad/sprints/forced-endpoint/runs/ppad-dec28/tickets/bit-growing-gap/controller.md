# A shared circuit with short marker blocks

In the [same model as the lower bound](switches.md#model-and-earlier-inputs), the optimal excess is

```math
q_{\min}-d=\Theta\big(g\log_2(d/g)\big)
\quad\text{for}\quad 2\le g=o(d).
```

The upper bound uses a single fixed encoding of the first word. It divides that word into $g$ pieces so the reserved signal needs only $`O(\log(d/g))`$ bits. A public deletion can cost that much again. The [regrouping bound](groups.md) limits the number of such charges, and a certificate on the underlying pairs of fine prefixes keeps previously accepted data valid.

## Setup and code

Supply the common colour. Let $A,B,C$ be the three answer roles, each word having $a$ independent digits. Set $`L=n^2`$, $`d=a-\lfloor\log_2 L\rfloor`$, $`D=d+1`$ and $`p=D-g`$. Use large enough power-of-two lengths that $`2\le g\le d`$ and $`D\le a`$. The [two prints](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#experiment-and-budgets) permit distinct tags and arbitrary independent private words. In the clock case a label can read the first $`a=n-1`$ raw digits on its vertex and the remaining raw digit is recovered from parity in the decoder.

The $g$-digit prefixes of $B,C$ give one fine pair. Keep the [small representation of live pairs](groups.md#representation), with its preparation and termination rules. Except at the early exit for a short projection, the prepared grid has three row and three column groups. Each active cell has a neighbor in a different row and column. Any isolated cell represents a single fine pair.

Encode the first $D$ private digits of $A$ in the following fixed order. Write

```math
r=\lceil D/g\rceil,\qquad
t=\lceil\log_2(r+2)\rceil,\qquad
b=\lceil r/t\rceil,\qquad
M=\lceil g(b+1)/9\rceil .
```

Pad with zeros to $`gr`$ digits and use $g$ consecutive pieces of length $r$. For each piece separately pad to $b$ blocks of $t$ bits. Choose the first $t$-bit mask in lexicographic order different from all ones and from the complements of the $b$ blocks. There is a choice because $`b+1\le r+1\lt2^t`$. Emit the mask and then the $b$ blocks XORed with it. Decoding each piece reverses this operation and removes padding.

Group the output in $M$ rounds of nine blocks each, adding all-zero blocks to the last round as necessary. Later rounds contain only zero blocks. Every encoded block has a zero. A received block of all ones is a **marker**. The encoding is internal to labels on a vertex of role $A$. The controller never inspects that vertex to form a question. The encoding is independent of the group lists, deletion times and earlier responses.

## Within a fixed prepared grid

Use the [delayed check](https://github.com/amcnamara/research-complexity/blob/b942456b7f5e53f4c54a26a6d33f74b72ee49ddb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bank-reversals/markers.md#one-round) with nine slots in place of sixteen. In every round, assign one slot to each active cell and give the remaining slots to the first active cell in a fixed order. Call the assigned cell the anchor. Such a cell exists since each axis uses three groups. The [distance proof](https://github.com/amcnamara/research-complexity/blob/b942456b7f5e53f4c54a26a6d33f74b72ee49ddb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bank-reversals/markers.md#the-public-grid) needs only three groups per axis, and [the verified delay lemma](https://github.com/amcnamara/research-complexity/blob/b942456b7f5e53f4c54a26a6d33f74b72ee49ddb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bank-reversals/Rounds.lean) allows any set of slots covering all active cells.

A stretch consists of consecutive data and checking rounds on this same grid, up to a marker or a quiet completion. Given a particular word in $A$, reconstruct a set $H$ of privately excluded group cells from earlier rounds of the stretch. Start it empty. Use one witnessed Boolean call per bit of a block, selecting the function part by the tag of its argument.

* On $A$ the proposed block $P$ is the encoded block for that position, replaced by all ones if the anchor is in $H$.
* On $B$ use the bit that says its prefix belongs to a row group different from the anchor's row group. Use the corresponding column test on $C$. A prefix outside the current projections can have a fixed default. The true pair always remains in the relation.

Let $Y$ be the received block at anchor $u$. For each bit where $P$ gives zero and $Y$ gives one, add $u$ to $H$. For each bit where $P$ gives one and $Y$ gives zero, add all live neighbors of $u$. Accumulate additions over the nine slots and apply them only after the round. This is a calculation on the word argument and previous public replies inside each later label. It is never an extra observation by the controller.

For the genuine first word, the private exclusions never include the true cell. At an anchor both helpers give zero, and at its neighbors both give one. Thus an exclusion of the truth would contradict the witness condition at that bit. On a marker the anchor is already excluded or a zero in its encoded block now excludes it. A marker therefore authorizes public deletion of the **whole anchor rectangle**.

If a round differs from its encoding, some active cell has been excluded by its end. In each following quiet round every already excluded active cell sends all ones in its slot and the received block has a zero. Thus all its neighbors become excluded. Active cells are at distance at most three. If the true cell is active, an incorrect round followed by three quiet rounds is impossible. This argument even permits witnesses to change on repeated functions.

## Deletions, resets and completion

Maintain an accepted prefix of $c$ rounds, initially empty. At each prepared grid, start with code round $`c+1`$ and an empty private set. Use at most $`M-c+3`$ rounds in this stretch.

* On the first marker, in round $j$ of the stretch, append only the first $`\max(0,j-4)`$ received rounds. Each appended round has three following quiet rounds within this very grid. Delete the first marked anchor in slot order, trim the projections, discard the unchecked suffix of this stretch, clear the stretch counters and repeat preparation. No private exclusion is reused.
* When the stretch is quiet throughout, append the first $`M-c`$ rounds. The three trailing rounds have certified the end of the code for an active true cell. Finish on this grid.

At every restart, a true fine pair with a disjoint fine neighbor justifies the entire accepted string. This follows by induction using [preservation under regrouping](groups.md#what-is-preserved) for each append. Intermediate repartitioning does not commit data. An earlier exception cannot become active by regrouping because the represented relation can only shrink and the exception was a singleton product. Conversely, every group cell active on the final prepared grid contains only active fine pairs. Thus at a quiet completion the decoded $D$ digits are exact whenever the final true cell is active. Even a marker in the last checking round leaves $`c\le M-1`$ after the update.

Use two physically wired banks for raw digits $`g+1,\ldots,D`$ in the two helpers. Select at most one bank. Each of its $p$ digits is obtained by the parity of its own $\ell$ printed positions.

* At an early exit, choose the bank with at most two possible fine prefixes. For each such prefix list all completions of that prefix and the read digits.
* At a quiet completion list the completions of the $D$ decoded digits in $A$. If an isolated cell remains, also read the $B$ bank and list completions of that cell's unique row prefix with these digits. This covers an isolated truth even when the decoded data are wrong.

Each listed prefix together with any selected reads fixes $D$ independent digits. Construct the full vertex with tag, supplied colour and all remaining fields for every candidate. The number of ideal trials including the output candidate is at most $`2\cdot 2^{a-D}=L`$. Select the first successful candidate. All print probes occur at listing, so the physical union is $`2\ell p`$ and a path uses at most $`\ell p`$ reads.

## Fixed schedule

Count a step of $`9t`$ calls for each round. A public deletion discards at most four rounds including the marker round. All accepted rounds together number at most $M$. At most three quiet checking rounds are added on the final stretch. Deletion, trimming and resetting are local updates at the end of a marker round. To keep one fixed layout, even use a step of $`9t`$ ignored constant calls per ordinary split or center operation. The [corrected operation count](groups.md#counting-all-regroupings) gives at most $`2200g`$ deletions and $`240g`$ other grouping steps. Therefore a schedule padded to

```math
Q=9t(M+9040g+3)
  =d+O\big(g\log_2(d/g)\big)
```

suffices. Indeed $`9tM\le gr+(2g+8)t`$, $`gr\lt D+g`$, and $`t=O(\log(d/g))`$ in the stated regime. The extra cost is sublinear, even when $g$ approaches $d$ with $`d/g\to\infty`$ arbitrarily slowly.

## Physical implementation and storage

Let $m$ be the vertex width and $`N=2m(2\lceil\log_2 m\rceil+4)`$ the length of the complete print. Use binary gates with free fan-out, counting input pins and storage copies in the unrolling. No input-dependent preprocessing or access to a previous label's private workspace is free.

1. **Representing groups.** Keep the live flags and six group sizes with $`g+1`$ bits per size. Record $`O(g)`$ operations, including deletions and trimming, with $`O(g)`$ bits each. Starting with the lexicographic rank of the prefix on a helper vertex, replay the instructions to obtain its group and rank. A split compares with a recorded boundary and subtracts an offset for the second part. A concatenation adds the earlier list lengths. A deletion can map a removed list to an absent flag. For the final lists invert the same instructions on surviving indices and ranks. These operations take $`O(g^2)`$ gates per replay or inversion. No table of $`2^g`$ names is stored.
2. **Public state.** Besides the $`O(g^2)`$ instruction bits, keep $`O(d)`$ bits for the accepted string, current stretch replies, counters, anchors and control. Previous accepted positions stay fixed. A marker moves the length pointer, starts a new stretch with empty buffers and deletes one cell. Conditional copying, clearing, shifting by an indexed length and updating the grid fit $`O(d^2+g^2)`$ gates per step, even by testing all possible buffer positions. The schedule has $`O(d)`$ steps and $`O(d)`$ calls. All unrolled state copies cost $`O(d(d+g^2))`$ bits or wires.
3. **Question circuits.** For each private argument in $A$, compare the $`2^t=O(r)`$ potential masks with the $b$ complements in each piece, select the first available mask and compute the encoded bits. This takes $`O(gr^2)=O(d^2)`$ gates, including mask selection. Recompute the private exclusions from the public stretch replies on this same argument, scanning at most $`O(d)`$ past bit slots with $`O(d)`$ gates each for indexed code selection. The grid is fixed within this replay. Only the current and pending exclusion flags are needed to accumulate one round. The $B,C$ parts replay the group instructions. Including tag tests, defaults, earlier-reply pins and the vertex input, each question costs $`O(d^2+g^2+m)`$ gates and pins.
4. **Reads and output.** Wire both inputs to each of $`p\ell`$ selected read ports. Use $`O(d\ell)`$ gates and pins for selectors and parity and at most $`O(d\ell)`$ temporary bits for the reads. Only the selected input is inspected. Eager evaluation of both banks would exceed the path cap. Decode the pieces, recover at most two helper prefixes as needed and construct all trial names. Even separate signed-clock trees, trial pins, result bits, storage for all names and first-success selection fit $`O(Lm+d^2)`$ ordinary gates and bits.

One acyclic controller for the length and gap thus uses $`G=O(d^3+dm+d\ell+Lm)`$ gates, pins and storage copies with an indexed layout of $`O(G\log(N+G))`$ bits, outside the ideal calls and trials. It uses one circuit per scheduled operation across all histories. If the primitives themselves inspect the maps, their input dependencies would have to be charged and this physical access claim would need a new justification.
