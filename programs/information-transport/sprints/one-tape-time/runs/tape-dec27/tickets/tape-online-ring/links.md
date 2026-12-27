# How many submitted words can cross a change of owner?

ONLINE · Candidate lower bound · [Finite incidence lemma](Links.lean) · [Transcript test](visits.py)

## Machine and costs

Fix rational $`0\lt\alpha,\nu\lt1`$. For $`n\ge1`$ the one-way, pausable input has a binary length header, followed by $n$ pairs $`(x_i,z_i)`$ in order from zero, then a permanent marker. For definiteness use ordinary binary with no leading zeros and a delimiter. At fixed length the header is common to all inputs. The pairs are uniform independent bits. Over the binary field the only requested answer is

```math
F=z^{\mathsf T} Mx,\qquad
M_{it}={\bf1}\{i-t=2^j\text{ for some integer }j\ge0\}.
\qquad (1)
```

Use [the previous local model](../tape-online-sparse/replay.md#model) at `6549f53351c246de754a2a2cc4263d57e279dc9e` with the following ring. A fixed finite control reads the current input and one work symbol, may advance the input by one, writes only the old work cell and moves at most one unit on the single initially blank doubly infinite work tape. Private binary choices are allowed. All branches halt. Each positive must have an accepting path and every accepting path must be sound. Ambiguity is unrestricted.

The $`B=\lceil n^\alpha\rceil`$ words start empty, the cursor at slot zero. On a step the extra operation is one of the following.

* Append one bit to the current word.
* Submit the current word, receive a stateless Boolean reply and erase just that word. The reply may affect the step's local update.
* Rotate clockwise by exactly one position modulo $B$.
* Do nothing to the ring.

The words, their lengths and the cursor are invisible. There is no clock, reset or other channel. At each positive length $m$ one of the two replies has a catalogue of $`K_m\le 2^{C m^\nu\log(m+2)}`$ words for fixed $C$. The rare polarity can vary with length. Empty submissions have a fixed answer. All logarithms are binary.

For the indexed comparison one may select any slot for an operation. Charge no travel for selection. Count changes of selected slot from initial slot zero by $S$, even if this cost is waived. The lower argument even allows an auxiliary address register of $`O(\log n)`$ bits with local updates, given in the crossing and stop fields. Each step still has at most one buffer operation. Selection cannot inspect a remote work cell or the invisible words. This comparison does not give random access to the work tape.

Let $T$ be elapsed transitions, $D$ unit work displacements, $R$ rotations on the ring and $L$ total submitted length with repeats. Each of $D,R,L$ is at most $T$. We do not add simultaneous costs. Unsubmitted tails have no length charge in $L$. All their appends count in $T$. The proof of the lower bound uses only finite accepting paths, with soundness also required on paths outside the bounds.

## One input split

Here are the precise inputs from [the rank and geometry proof](../tape-online-sparse/replay.md#rectangles-on-the-input) at the same revision. Silently drain any remaining input without further work moves or ring operations after deciding. The original $T$ ends at the verdict. Write $`g=\max(1,\lceil\log|\Gamma|\rceil)`$ for the work symbol width. For sufficiently large $n$ set

```math
p=\lfloor\log n\rfloor,\quad k=2^{p-1},\quad t=\lceil n/64\rceil,\quad
w=\lfloor n/(256g)\rfloor,\quad c=\lfloor D/w\rfloor,\quad A=1+D/n .
```

Use the departing work cell for every action on a step, including its input consumption. Sort the cells of the first $k$ **pair** consumptions, retaining multiplicities. The header is processed in the path and excluded from these order statistics. Let $a,b$ be entries $t$ and $`k-t+1`$. Every set of $w$ boundaries contains one crossed at most $c$ times since each displacement crosses only one boundary.

* **Wide.** If $`b-a\ge w`$, take such a boundary in $`[a,b)`$ through halt. Each side owns all its visits. There are $`J\le c`$ junctions between visits. Each side consumes at least $t$ of the first $k$ pairs.
* **Narrow.** Otherwise stop after the advance consuming pair $`k-1`$. Choose cheap boundaries in $`[a-w,a)`$ and $`[b,b+w)`$ for this prefix. Cells between them occupy at most $`3w`$ positions. Owner one has the interior prefix visits. Owner two has the exterior prefix visits and the entire suffix as one further visit. End prefix visits at either crossing and the stop, counting a coincidence once. Then $`J\le2c+1`$. Owner one consumes a subset of the first $k$ pairs of size at least $`k-2(t-1)\ge7n/32`$.

Record the case, boundaries, initial region and oriented crossings with new head, state, input cursor and held symbol. In the narrow case record the stop event, strip contents, and the head and state if inside. If outside they are inherited by the suffix owner or fixed by a crossing. At a stop without crossing no suffix symbol has yet been inspected on that last step. Use a fixed rule for ties. An empty last visit is harmless. The recorded input intervals determine the two sets of consumed pairs. Header positions, marker and the ordinary fields ensure compatibility even on visits consuming no pairs. The extra header changes the cursor range by $`O(\log n)`$.

The mixed rank $r$ is the sum of the two off-diagonal binary ranks of $M$ on this partition. In the wide case $`r\ge n/(256\sqrt p)`$, by the [leading dyadic square bound](../tape-online-mask/rank.md#two-ways-to-get-rank) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`. In the narrow case $`r\ge7n/32`$ by pairing first-owner columns with rows shifted by $k$, a unit triangular minor. A positive rectangle on the input split has uniform mass at most $`2^{-r}`$. Taking mixed differences eliminates the two local terms in (1), so the two spans of input differences are orthogonal under the mixed matrix. Their codimensions sum to at least $r$. Each side lies in a translate of its span.

## Visits to slots

Fix one actual path and its $`J+1`$ ordinary visits. In visit $v$ let $`r_v`$ be its number of turns. Record the entering and leaving cursor, including the effect of the last step, and

```math
d_v=\min(B,1+r_v).
```

These determine the set $`S_v`$ of slots encountered, the clockwise interval of $`d_v`$ slots starting at entry. Include the landing even on a final rotation and the current slot even for an empty visit. For a given slot, **all** its actions in the same visit, possibly separated by many complete turns, form one piece. Order the pieces of that slot by visit, with a link from each to its successor. This includes empty pieces stipulated by $`S_v`$. Put $`d(i)=|\{v:i\in S_v\}|`$. Then the total number of links obeys

```math
\begin{aligned}
\Lambda
 &=\sum_{i=0}^{B-1}(d(i)-1)_+
   =\sum_v d_v-\min(B,R+1),\\[0pt]
\Lambda&\le \min\{BJ,\ J+V\},\qquad V=(R+1-B)_+ .
\end{aligned}
\qquad (2)
```

Indeed the cursor encounters exactly $`\min(B,R+1)`$ distinct slots, and $`\sum_v d_v\le J+1+R`$. Also every slot contributes at most $J$ links. Neither the exact turn counts nor a table of all lengths on every handover is needed. In particular the first $`B-1`$ turns only reach fresh slots. The appends that survive from a previous visit at the **same** cursor still matter even with no turns.

For unrestricted indexed access take all $B$ slots at every visit, allowing empty pieces. This gives $`BJ`$ links without describing any index sequence. For few changes one may instead list the changed-to indices by visit, starting from the transferred selection. This identifies encounter sets of total size at most $`J+1+S`$ with at least one distinct slot. The second description has at most $`J+S`$ links and takes $`O((1+J+S)\log n)`$ bits for polynomially many changes. Use it only for $`S\le BJ`$ and the first description otherwise. A fixed flag distinguishes the two codes.

## One charge per distinct submission

For each slot in order, log the [pending fields](../tape-online-sparse/replay.md#one-name-per-spanning-submission) at its links. At the exit of the earlier piece, save one of three alternatives.

| Buffer condition | Fields |
| --- | --- |
| Empty | Empty flag |
| Nonempty but never submitted | Tail flag |
| Nonempty and later submitted | Live flag, current length, final submitted length and actual reply |

For a live link also say if it continues the same submission as the preceding link **of this slot** without any intervening erasure. Erasing and rebuilding identical bits starts a new name. No visit skipped between the linked pieces can have touched this slot. Each maximal chain of live links joined by continuation describes exactly one submission. Its nondecreasing prefix lengths between zero and final length assign consecutive bit intervals to the contributing pieces, including possible empty intervals. Taking unions by owner specifies one partition of that word. The word may cover many crossings while another slot finishes any number of unrelated submissions.

Let $h$ be the number of such names, with lengths $`m_i`$. Each has a distinct first live link and refers to one actual submission, hence

```math
h\le\Lambda,\qquad \sum_{i=1}^h m_i\le L .
\qquad (3)
```

For unrestricted indexed access the same statements use the chosen description's link count. The analysis never identifies distinct calls just because their strings or replies agree.

## Pasting entire visits

Fix a record. For each named submission choose a product of the two owners' word fragments contained in the recorded answer. Retain those accepting paths whose named words belong to the chosen products. Then the product of the two **input projections** of the retained paths consists of positives.

Take any two retained donors. Each owner keeps **one donor for every visit, slot and private choice**. Induct on visits and within them on actual local steps. Ordinary crossing data restore the state, head and held symbol. Writes are to the departing region. Between visits the work contents are therefore those of the same donor, initially blank, except that the narrow suffix inherits its donor's exterior and the recorded interior. The consumed symbols are the owner's own, and any held symbol read without consumption before a crossing is fixed through to the eventual consumer by the crossing fields.

The recorded cursor at entry ensures that following this donor's rotations addresses its actual slots, even with unequal numbers of full turns in different donors. For an untouched slot its contents persist. A first piece starts empty. For every other piece, a pending prefix from outside cannot be read except by the first submission on that slot. If such a submission occurs, all earlier linked intervals and the current appended interval give exactly the recombined named word. Its true answer is the recorded bit by the chosen product. Any later submission on that slot in the same visit sees its donor's own word, as does any call starting from an empty entry. A permanent tail is never submitted. Empty calls are local. Consequently the donor can take the very next transition, including any choice of operation on a different slot that depends on the last reply. This is a chronological induction, with no requirement that names finish in their starting order. All outgoing intervals and the landing cursor are preserved. The same argument uses the selected index for indexed access.

The assembled path accepts, which suffices by soundness. It need not obey any time, movement or turn bound, or select the same record if analyzed afresh. The proof uses no uniqueness of the histories associated with an input fragment.

**Why the cursor matters.** With two slots, write zero to slot zero, turn and write one to slot one. Make an optional turn to land on slot $x$, where $x$ is an earlier input bit. Retain no other trace of $x$. After a common spacer the next owner expects the two one-bit replies in order $`y,1-y`$, turning between submissions, with the oracle returning the submitted bit. Both $`x=y`$ histories have identical words, per-slot replies and encounter sets. Both can return to zero after the check. Mixing opposite donors fails. Slot contents and replies alone do not convey the entry cursor.

## Joint lower tail

Put $`\ell=\log(n+2)`$, $`Z=\max(D,L)`$. Use the following quantity on each path.

```math
H=\min\{BA,\ A+V\},\qquad
V=\begin{cases}
(R+1-B)_+ &\text{ring},\\[0pt]
S &\text{indexed}.
\end{cases}
```

For some constants $`a_0,b_0\gt0`$ depending on the fixed parameters and machine, outside mass $`2^{-b_0 n/\sqrt\ell}`$ of independent pair inputs, every accepting path satisfies

```math
H+H^{1-\nu} L^\nu\ \ge\ a_0 n/\ell^{3/2} .
\qquad (4)
```

For the ring the same bound holds with $`A+\Lambda`$ in place of $H$, with an adjusted constant. The statement holds also conditional on positives, since $M$ has rank $`n-1`$ by its first subdiagonal and the positive probability is $`(1-2^{1-n})/2`$.

**Proof.** It suffices to consider $`D\le n^2`$ and every submitted length at most $`n^{1/\nu}`$ since otherwise (4) follows from $A$ or $`L^\nu`$. We have $`1+J=O(A)`$, $`\Lambda=O(H)`$ by (2) or the indexed choice of descriptions. In the indexed case the number of recorded index changes, if used, is also $`O(H)`$. Every coordinate, cursor and live prefix field costs $`O(\ell)`$ bits. No rotation count larger than $B$ is ever needed in the ring log. The per-slot link order is known from the visit fields. Thus excluding the strip, a self-delimiting record takes at most $`c_1 H\ell`$ bits. For instance use bounded fixed-width fields at known $n$, with counts for variable lists. The narrow strip adds at most $`3wg\le3n/256`$ bits. There is no factor for elapsed time, local call counts, guessed bits or tail lengths.

For any split of a word of length $m$, the rare answer can be covered by singleton rectangles. For the common answer, use each occupied row times its common columns and pool all unoccupied rows into one rectangle. This takes at most $`K_m+1`$ rectangles for either reply, even if rarity flips between calls. The log of the number of tuples of choices for the named words is bounded by

```math
\sum_{i=1}^h\log(K_{m_i}+1)
 \le h+C\log(n^{1/\nu}+2)\, h^{1-\nu}\Big(\sum_i m_i\Big)^\nu
 \le c_2\ell(H+H^{1-\nu}L^\nu)
\qquad (5)
```

by concavity and (3), using zero for an empty list. This estimate is on a single path, irrespective of how many simultaneous words have long prefixes.

Retain records meeting an accepting path violating (4). The record size and the cover size are bounded using **that** path. The other paths in the same record can have different total lengths or rotation counts. For each tuple of rectangles the pasting argument gives a single positive input rectangle containing the retained inputs for that tuple. The rank estimate bounds its mass. Summing over records of the stated size and over the tuples therefore bounds the bad mass by

```math
2^{O(1)+(c_1+c_2)a_0 n/\sqrt\ell}
\left(2^{-n/(256\sqrt p)}+
      2^{3n/256-7n/32}\right).
```

Choose $`(c_1+c_2)a_0\lt1/1024`$. This argument uses a union over input sets, with no union over guessed strings. For the refined ring statement the same proof charges $`1+J+\Lambda`$ fields directly.

### Time and turns

Write

```math
E_0=2-\nu,\qquad
E=1+(1-\alpha)(1-\nu),\qquad
\gamma=1-\nu+\alpha\nu .
```

First, (4) implies on the same inputs

```math
T\ge Z=\Omega\!\left(\frac{n(n/B)^{1-\nu}}{\ell^{3/2}}\right)
=\Omega(n^E/\ell^{3/2}) .
\qquad (6)
```

Indeed for $`Z\le n`$ the left side of (4) is $`O(B+B^{1-\nu}n^\nu)=o(n/\ell^{3/2})`$. Otherwise $`H\le 2BZ/n`$ so that side is $`O((B/n)^{1-\nu}Z)`$. This proves (6) for both models.

If $`V\le A`$, then $`H\le2A`$ and the same calculation gives $`Z=\Omega(n^{E_0}/\ell^{3/2})`$. If $`V\gt A`$, then $`H\le2V`$ and $`V\le T`$ when slot changes take place on steps. Thus (4) gives

```math
T=\Omega\!\left(
   \frac{n^{1/\nu}}{\ell^{3/(2\nu)} V^{(1-\nu)/\nu}}
\right).
\qquad (7)
```

For any $`0\le\rho\le1`$, if $`V\le n^\rho`$, combining both cases with (6) gives

```math
T=\Omega(n^{e(\rho)}/\ell^{3/(2\nu)}),\qquad
e(\rho)=\max\left\{E,\min\left\{E_0,\rho+\frac{1-\rho}{\nu}\right\}\right\}.
\qquad (8)
```

The stronger estimate (6) also applies throughout. The exceptional set works simultaneously for all these cuts on resources. In particular $`R\le B`$ forces the single-word power $`E_0`$. To achieve $`T=O(n^E\ell^d)`$ for a fixed $`d\ge0`$ one needs

```math
V=\Omega\!\left(n^\gamma/\ell^{(3/2+d\nu)/(1-\nu)}\right)
```

by (7), since $`E\lt E_0`$. This is a necessary number of returns on a fast typical acceptance. It does not assume a reset schedule or require outputs along the input.

## Verification scope

[Links.lean](Links.lean) checks `all_slots` and `returning` for arbitrary visit sets satisfying the legal slot, per-visit size and first-encounter hypotheses. It proves both upper bounds in (2) by double counting. The physical facts giving the hypotheses are the cursor argument above. The lemma `two_pass` checks the rotation arithmetic for full batches followed by a nonempty last batch. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. From the repository root with the adjacent library built, use

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-ring/Links.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```

Run `python3 -B visits.py` here. The [finite audit](visits.py) checks 100,842 turn schedules and 3,072 adaptive histories with 33,792 links, 15,360 names and 18,432 empty submissions. It independently decodes the owners of the bits of each word. Of 104,448 ordered donor pairs sharing a record, all 31,616 with common safe labels preserve both donors' actions and replies. This includes 15,808 with unequal turn counts. Ignoring NO alone would miss 15,296 failures, and ignoring YES alone would miss 21,248. The geometry check allows empty visits and repeated turns. The separate two-slot cursor test uses the one-bit reply. The general path induction, rank estimates, counting of records and asymptotic conclusions are hand arguments.
