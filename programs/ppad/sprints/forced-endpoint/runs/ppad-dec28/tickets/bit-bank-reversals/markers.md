# Two banks attain logarithmic excess

For the [compact prints](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) and [signed clocks](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md), the optimum worst-case number of witnessed Boolean calls at power-of-two lengths is

```math
q_{\min}=d+\Theta(\log d).
```

This matches the [single-reversal lower bound](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#arbitrary-layouts), which allows arbitrary redesign. The upper bound below improves the [block transfer construction](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/banks.md#transferring-the-implication) from square-root excess to logarithmic excess. Its key property is **bounded delay**. Any incorrect block of data must produce a visible signal within three further rounds whenever the true helper pair has a disjoint neighbor. A signal also eliminates a possible helper pair, so there are only constantly many restarts.

## Exact model

Supply the common colour. Apart from the public source the answers are three tagged endpoints in roles $A,B,C$. Each complete vertex is an injective function of its own private word and public parameters. The three words can be chosen independently. On a clock use the first $`n-1`$ raw digits and reconstruct the last from the supplied parity. Put

```math
a=\begin{cases}n&\text{compact},\\[0pt] n-1&\text{signed clocks},\end{cases}
\qquad L=n^2,\quad d=a-\lfloor\log_2 L\rfloor,\quad D=d+1.
```

Take sufficiently large admissible $n$ so $`2\le D\le a`$. An ideal label applies a Boolean function to one endpoint and returns a bit attained on at least one of the three. Witnesses may change between functions and identical functions agree. The strategy must hit a true full name on every agreeing print for every legal total rule. The budget of $L$ ideal trials includes any outputs. Every physical position inspected in preparation, question formation, execution and decoding counts. The limits are $`2\ell(d-1)`$ different available positions across the shared circuit and $`\ell(d-1)`$ reads per execution. Each raw digit can be read as the parity of its own $\ell$ printed bits. There is no other access to the maps.

## The public grid

The first two digits of $B$ give a row and those of $C$ give a column. The true cell $x$ is among the sixteen pairs. Start with the whole grid as the live set $F$ and remove a cell only on a witnessed impossibility. Two cells are neighbors when they differ in both coordinates. A live cell is active if it has a live neighbor. Call $F$ wide when it uses at least three rows and three columns. Otherwise go directly to [listing](#listing-and-physical-positions).

In a wide set there is an edge and at most one isolated cell. To see existence, take cells in two rows. If their column is the same, a cell in a different column is adjacent to one of them. Two distinct isolated cells would have to agree in a coordinate. If they share a row, any cell outside the row must be in both of their different columns, which is impossible. The column argument is symmetric. Deleting cells can only shrink the active set.

**Any two active cells are at distance at most three.** It suffices to consider two different cells in a common row. Take a neighbor of each. If neither is a common neighbor, these two neighbors lie in the two given columns in opposite order. If they are in different rows, they are adjacent. Otherwise take a cell in a third row. It is a common neighbor or can replace one neighbor so the two are adjacent. Interchange rows and columns for the other case. [Rounds.lean](Rounds.lean) proves this with equality allowed as a step.

## Reserving a signal

A block has $`t=\lceil\log_2(D+2)\rceil`$ bits. The reserved signal, called a marker, is the block of all ones. To encode the first $D$ digits of $A$, split them into $`b=\lceil D/t\rceil`$ blocks, padding the last with zeros. Choose the lexicographically first mask of $t$ bits different from all ones and from the bitwise complements of all $b$ blocks. At most $`b+1\le D+1\lt2^t`$ choices are forbidden. Write the mask itself followed by each data block XORed with the mask.

Arrange this code in rounds of sixteen blocks, padding the last round with all-zero blocks. Its length in rounds is $`M=\lceil(b+1)/16\rceil`$. Use all-zero data for any further rounds. Every block of the code and padding contains a zero. The code is computed inside the $A$ part of a label from its one vertex argument. The controller only sees replies. It can decode any complete received string by using its first block as the mask and truncating after $D$ payload bits.

## One round

While $F$ stays fixed and wide, assign the sixteen slots of every round to active cells, covering them all. For example, list the active cells in order and fill remaining slots with the first. Call the assigned cell the anchor of a slot.

For a given possible $A$ word, let $H$ be a **private** set of excluded cells, initially empty at the beginning of this stretch of rounds. It is reconstructed from the word and previous replies inside a label. The controller never reads $H$. All label functions of a round are determined before that round's replies and use the same incoming $H$.

For a slot anchored at $u$ with encoded block $Z$, make $t$ calls. The three parts of each Boolean function use the tag to give the following values at bit $j$.

| Argument | Value |
| --- | --- |
| $A$ | $`1`$ if $`u\in H`$, otherwise $`Z_j`$ |
| $B$ | $`[\text{row differs from that of }u]`$ |
| $C$ | $`[\text{column differs from that of }u]`$ |

Let $P$ be the block given by the $A$ part and $Y$ the received block. Take the union of the following additions over the round to update $H$. Keep all earlier exclusions.

* If some position has $`P_j=0`$ and $`Y_j=1`$, exclude $u$.
* If some position has $`P_j=1`$ and $`Y_j=0`$, exclude every neighbor of $u$.

The rules may both apply. For the actual $A$ word, **the true cell is never privately excluded**. In the first case the two helper bits would both be zero at $u$, and in the second both would be one at any neighbor. In either case the reported bit would then have no witness. This induction is pointwise and allows even repeated questions to change answers.

The public controller watches for any $Y$ consisting of all ones. Such a marker proves $`x\ne u`$. Either $u$ was already excluded for the actual $A$ word, or $`P=Z`$ contained a zero and the first update now excludes $u$. The controller can thus delete the anchor without knowing the reason for the signal.

## Three rounds of delay suffice

Suppose the true cell is active and the public grid does not change. A quiet round has no marker. Use the actual $A$ word in the following reasoning.

1. If a received block differs from the corresponding **encoded** block, some active cell is privately excluded by the end of that round. If the anchor was already excluded we are done. Otherwise $`P=Z`$ and a mismatch excludes the anchor or all its neighbors, including at least one active neighbor.
2. In each subsequent quiet round, every already excluded active cell $u$ causes all its neighbors to be excluded. Some slot is anchored at $u$. There $P$ is all ones and the received block has a zero.
3. After three further quiet rounds the exclusions would reach $x$ by the distance bound. This contradicts its survival.

Consequently every received round followed by three more quiet rounds of the same stretch agrees with its encoded data. The proof controls arbitrarily many discrepancies in a single history. Neither the number of changes nor their locations need be announced.

## Controller and cost

Maintain $c$ accepted rounds of the code, initially zero. Whenever the true cell is active, these are the correct first $c$ rounds. Start a stretch by clearing the private exclusions, keeping $F$ and beginning at code round $`c+1`$. Send up to $`M-c+3`$ rounds, including three zero rounds at the end for delayed checking.

* If the first marker occurs in the $r$-th round of this stretch, append the first $`\max(0,r-4)`$ received rounds to the accepted prefix. Every appended round has three following quiet rounds before the marker. Delete one marked anchor using a fixed tie rule and restart if the remaining grid is wide.
* If all $`M-c+3`$ rounds are quiet, append the first $`M-c`$ and go to listing.

This preserves the prefix invariant because any true cell active after a deletion was active beforehand. A true cell that becomes isolated never needs to justify later code bits. A marker in the final checking rounds uses the same restart rule. Even at $`r=M-c+3`$ the prefix after a restart has at most $`M-1`$ rounds.

Each marker discards at most four rounds and permanently removes a live cell. There are at most sixteen deletions. A final quiet stretch adds three checking rounds. The sum of accepted rounds is at most $M$, even on early exit to a narrow grid. A shared fixed schedule with unused calls padded by constant functions therefore has length at most

```math
Q=16t(M+4\cdot16+3)
   \le D+1089t
   =d+O(\log d).
```

Here $`16M\le b+16`$ and $`bt\le D+t`$. The constant is only an upper estimate.

## Listing and physical positions

As in the [two-bank layout](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/banks.md#reading-and-listing), wire digits $3$ through $D$ in each of $B,C$. These are two disjoint banks of $`(d-1)\ell`$ physical positions each. No print positions are read before listing.

* When the live grid uses at most two rows, select the $B$ bank and complete each possible row using its two fixed prefix digits and the $`D-2`$ read digits. If there are at most two columns, one can use $C$ instead.
* At a quiet finish on a wide grid, decode the $D$ digits of $A$ and list their completions. If an isolated cell remains, select the $B$ bank and add the completions of its row. For an active true cell the accepted code is exact. For an isolated true cell the second list suffices regardless of what the received code decodes to.

Each prefix uses $D$ independent digits. At most $`2\cdot2^{a-D}=2^{a-d}\le L`$ candidates are needed. Construct the full vertex for each, including tags, the supplied colour, any dependent parity digit and all auxiliary fields. The ideal tests include the output candidate. A deterministic selection of a successful candidate gives a full-name hit.

## One acyclic implementation

Let $m$ be the vertex width and $`N=2m(2\lceil\log_2 m\rceil+4)`$ the physical print length. The construction shares one controller across all response histories. For clarity a generous gate bound suffices.

* Unroll the bounded round schedule. Maintain sixteen public flags, anchors, stretch boundaries, accepted length, the current code index and a buffer of replies. Fixed grid operations have constant cost. Even shifting, truncating and selecting a buffer of $`O(d)`$ bits by enumerating all positions costs $`O(d^2)`$ binary gates per round.
* For each label on an $A$ argument, compute the encoded data by comparing all $`2^t=O(d)`$ masks with the $b$ complemented blocks and all ones. Priority selection and XOR encoding fit $`O(d^2)`$ gates. Replay previous rounds from the current stretch on that same vertex, using earlier public replies, anchors and code indices. Reset at the stretch boundary. One may scan all $`O(d)`$ earlier bit slots using $`O(d)`$ gates for each choice of a code bit, accumulating exclusions separately until each round ends. This costs $`O(d^2)`$ gates per label. All private quantities are recomputed from the **one** vertex given to that label. The helper parts use only their respective two digits. Use fixed outputs on unused tags.
* Wire both physical inputs of each of the $`(d-1)\ell`$ selected read ports and use $`O(d\ell)`$ gates for selection and parities. The controller accesses only the selected input on a path. Eagerly reading both would violate the execution cap. Candidate creation, testing pins and selection cost $`O(Lm)`$ gates and pins, allowing a separate signed tree per candidate.

This gives $`G=O(d^3+dm+d\ell+Lm)`$ gates and pins outside the ideal witnessed and membership primitives, with $`O(G\log(N+G))`$ bits for an indexed layout. It charges setup, code generation, labels and decoding, counting each physical gate once with free fan-out. Any implementation of the primitives by reading printed maps would need to charge those positions as well.
