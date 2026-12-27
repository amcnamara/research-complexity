# Keeping both selector copies live

**Sufficient condition for linear transfer.** Let $A$ be the source table and $B$ a target with the same observations. Let $`m=2^a`$, $`k=\lfloor3a/4\rfloor`$, $`w/a\to\infty`$, $`w\le a^2`$, $`c=a+1+w`$ and $`n=5m+4c`$. Use the [exact decision, observations and movement model](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/correction.md#exact-task) of the parent.

For any source of worst-case movement $T$ in **any** fixed order, the construction below gives movement $`T+O(m)`$ if three instructions can be distinguished locally on the source's accepting words of weight at most five. The instructions say to take a live symbol, supply a zero, or supply the saved payload parity. The test includes sparse positives on **both** changed and unchanged rows. No agreement of instructions on rejecting paths is required.

Two concrete consequences are useful.

1. Suppose that at the first request for each symbol, including the end marker, the work position on these positives depends only on the slot number, and each work cell is used for at most a constant number of such requests per run. Then **every** matching target inherits linear movement from a linear source. The order can interleave the two copies in unrelated permutations. Work between requests and after input may depend on the data.
2. There is also a [condition on the layout alone](#a-layout-condition-without-any-head-schedule). For example it suffices that the payload and both copies of changed rows together form an initial segment. All orders inside this segment and all interleavings of the surviving selectors are allowed. This works for an arbitrary source control with the stated cost.

Both results allow $`\Theta(m)`$ unchanged rows. The [previous whole-decision construction](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/correction.md#a-one-head-evaluator) using records for the unchanged rows needed $`O(m/w)`$ of them. The general linear implication for an unrestricted source remains open here.

## Fixed model

Rows have the $a$ named binary digits, a zero column and $w$ further named columns, distinct up to complement. In logical order the fields are $`I,J,y,K,L`$ of lengths $`2m,2c,m,2c,2m`$. The one-hot fields $I,J$ select a signed row $`(x,\alpha)`$ and a signed column $`(z,\beta)`$, sign zero first in each pair. The fields $K,L$ must be the reversals of $J,I$ respectively. Reject all violations. Otherwise accept for $B$ exactly if
```math
\bigoplus_i y_i = B_z(x)\oplus\alpha\oplus\beta .
```
Keep the cut matrices under coherent end transformations, residuals with the payload pivot labels hidden, payload tables under the same toggle, conditional verdict counts, coordinate recovery bits and named pattern counts through $k$ including digits, complements and doubled rows. The construction uses just part of this information, the named base counts. Layout changes permute input slots for computation only. Observations keep their original meanings.

The source has a fixed deterministic finite control and work alphabet, one pausable one-way input with permanent end marker, one two-way work tape and one head with unit moves. The state, head position and work contents at start are common to every input. Work moves through halt cost one, including during pauses. There is no clock or position query. As usual for a worst-case bound on a prepared decision, require halting and the movement bound on **all finite inputs** under the same preparation, including wrong lengths. Below we identify when just a bound on length $n$ suffices. New tracks share the head. Their number and alphabets are fixed independently of length. The target chooses one permutation and one common preparation before seeing the word.

## The projection

Let $C$ consist of rows on which at least one entry changes and $U$ of the other rows. The following labels are attached conceptually to the slots of the **source** in physical order.

| Label | Physical slot's logical meaning | Input presented to the source |
|---|---|---|
| Live | Both signs and copies of rows in $U$, all column slots | Next remaining input bit |
| Zero | Both signs and copies of rows in $C$, all payload slots except the first logical one | Zero |
| Parity | First logical payload bit | Saved payload parity |

Label the first request for the end marker live as well. Write $`E_p(s)`$ for the word obtained by the table of instructions with parity $p$ and a string $s$ of exactly $`4|U|+4c`$ bits, using the $n$ slot labels. In particular a one in an unmatched row copy is retained at **its own** old physical position.

Use this target permutation.

1. Read all $m$ payload slots and retain their parity $p$.
2. Read the signed $I$ slots for $C$ in canonical order, each followed by its matching $L$ slot. Check equality and at most one hit in $I$ and save the sign of any hit.
3. Leave **all** live slots, in their original joint physical order, as the suffix $s$. Its order is independent of which branch is taken.

If step 2 is all zero, the decision on a correctly sized word is precisely $`A(E_p(s))`$, where $A$ here denotes its full decision. A valid address uses a row in $U$, preserving both signs and the entry, and the synthetic payload has parity $p$. Invalid pairs, empty fields and extra hits remain invalid. In particular no guess about the second copy is made on seeing the first. When $U$ is empty reject this branch.

## The source test

At the first request for a symbol, use the configuration **after** the preceding advance and before seeing the new bit. Include the initial request. A convenient sufficient test is that any two such events on accepting words of weight at most five agree on the label whenever they have the same

* work cell, source state and scanned work symbol,
* value of a fixed finite auxiliary state and local auxiliary symbol.

Auxiliary tracks may be updated during the source transitions by a fixed deterministic rule following exactly the source head, using the old input symbol when visible. They are initialized independently of the word. For example, use just the ordinal of this cell's input request, saturated at a fixed constant. Auxiliary information cannot include the unseen symbol or a free input position. One can take both auxiliary sets to be singletons.

For given auxiliary rules the test compares a finite list. Enumerate the sparse accepting words and their runs. At each cell print the resulting partial map from the finite key to labels on an extra prepared track. A conflict fails this test. Unused entries may default to live. The map takes constant space per cell since all key components except the physical cell belong to fixed finite sets. The head reads its own entry. No cell address is encoded or looked up remotely.

This proves the first consequence above. In its hypothesis the cell and local ordinal alone identify the request number on every relevant positive. The test also permits unbounded visits, different work trajectories and different request numbers at the same key whenever the labels agree.

## Simulation, including bad runs

The preparation contains a separate, untouched copy of the source's initial tape with its origin marked. After steps 1 and 2 sweep back to it, preserving $p$ in the finite control. On a fresh request read the local map and supply the indicated symbol. A live action takes the next real symbol, including the end marker if present. Keep the supplied symbol through any pauses. Once the marker has been supplied keep it forever. Simulate all work moves and writes of the source literally, updating the auxiliary tracks in parallel. Require the real marker before accepting.

Use two rejection tests in finite control.

* Reject on the sixth supplied one, counting a paused symbol once.
* In a stretch with no work move reject if there are more than $`Qg`$ fresh requests before or including the first marker, where $Q$ is the source state count and $g$ its work alphabet size. Reset the count on each work move.

The second test follows from [wrong-length rejection](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#prepared-work-head-movement). In that many requests two pre-read configurations have the same source state and work symbol, with the entire remaining work configuration unchanged. The input segment between them has positive length and contains no marker. Repeating it in the source word would preserve acceptance at a wrong length. This uses only the source machine. The auxiliary state need not repeat.

**Completeness.** For a positive target on the all-zero branch of step 2, $`E_p(s)`$ is an accepting source word of weight four or five. Induction over the simulated requests supplies exactly this word and the marker. The auxiliary evolution matches as well. Neither rejection test fires.

**Soundness.** A simulated acceptance gives an actual accepting source run on the finite string $v$ supplied before the marker. The source forces $`|v|=n`$. The first test forces weight at most five. Thus the local labels, even if selected without any promise on the real input, were correct along this very run. There were exactly $`4|U|+4c`$ real bit requests followed by the real marker, and $`v=E_p(s)`$. In particular a missing final bit cannot turn into an inserted zero. Projection gives the correct target verdict. Requiring labels only on sparse positives known in advance to use $U$ would leave a gap in this argument.

**Halting and movement.** Every finite simulated prefix before the marker is part of a source computation on some finite input, by completing the supplied prefix arbitrarily. Hence it uses at most $T$ moves. An infinite simulation would eventually make no work moves. Infinitely many new symbols would violate the stationary test. With only finitely many new symbols it would contradict source halting on a finite completion, including the case of the permanent marker. Thus every simulation halts, also when bad labels produce a long string of insertions. The simulation itself takes at most $T$ moves. This proof uses the bound on finite inputs of all lengths.

**Length-only variant.** If the movement bound is promised only for length $n$, the same argument works under a stronger schedule condition. Suppose the numbers of **bit** requests at each cell are fixed on the sparse positives, bounded by a constant, and the marker request is identifiable by the cell and local ordinal. Require that marker key to be distinct from every bit key. This holds in consequence 1. Print per-cell bit quotas equal to those counts. They sum to $n$. Reject before an excess, on a premature real marker or on a real bit at the designated marker key. At that key mark the paused head position and sweep the entire prepared quota interval to verify that every quota is exhausted. Return to the mark and supply the permanent marker only upon success. Take the interval to span the origin and all positive request positions, with end flags and zero quota outside. The single extra round trip costs $`O(T+1)`$ and is charged. All simulated prefixes now extend to length $n$, so the variant gives $`O(T+m)`$ moves.

## Checking the same suffix on changed rows

If step 2 finds a signed row, **all** $I,L$ slots in the suffix must be zero. The only other events there are $`4c`$ column slots, in arbitrary order. Handling them as they come avoids sending the column index across a distance of order $m$.

First use the [changed-row evaluator](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/correction.md#a-one-head-evaluator) up to recovery of the row digits. In detail let $G$ be the least power of two at least $a$. There are $G$ regions of $`h=m/G`$ row cells each. Each cell has a flag for membership in $C$. A sweep of all cells counts the payload. A second sweep takes the two checked pairs at each flagged cell. Mark the selected cell. In that region repeatedly halve the marks on preceding cells, including unflagged ones, by keeping each second mark, recording parity each round. A prepared strip of $`\log_2 h`$ places controls the rounds. With the high digits at the header this recovers the lexicographic address for $`O(h\log h)=O(m)`$ moves.

Prepare in each region a short directory of the column events in suffix order, labelled by field, column and sign. Give each event the length of the preceding gap, with a final gap after the last event. Lengths are binary. Each gap consists solely of live row slots. The entries and all local working registers take $`\mathrm{poly}(a)`$ cells.

Here is a concrete way to consume an arbitrary gap of length $d$ in $`O(d+\mathrm{poly}(a))`$ movement. It also works on runs of required zeros much longer than a region.

* Set $`b=\lceil\log_2(n+1)\rceil`$. Beside the directory put **one** reusable strip of $b$ cells and a $b$-bit counter. Prepare the quotient and remainder of each $d$ by $b$ in its entry.
* Copy the quotient to the counter. While it is nonzero walk the strip to its end, reading and requiring a zero per cell, and return. Test and decrement the little-endian counter with sweeps from its low end. End flags bound the scans. A complete repetition costs $`O(b)`$ moves for $b$ bits. No traversal of the directory is made inside this loop.
* For the remainder, a unary field of fewer than $b$ marks per directory entry suffices. Read one required zero per mark. Empty gaps cost only local setup.

All gaps together cost $`O(m+\mathrm{poly}(a))`$. Save each intervening column bit at its directory entry. By scans of the directory check exactly one hit per field and equal signed labels of the two hits. The labels refer to the logical addresses of the mirrored slots, regardless of which copy arrives first. Reject on a length error, failed check or extra bit at the end. There is no need to store a table of all the row positions in the directory.

Finally evaluate the requested column using the [signed correction](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/correction.md#what-the-marginal-counts-force). For data columns use $`D_i=B_i-A_i`$ and $`D_{iz}=B_iB_z-A_iA_z`$ on the selected row. Some $`D_i`$ is nonzero. Return $`D_{iz}`$ if $`D_i=1`$, otherwise $`D_z-D_{iz}`$. For $`z=i`$ the product is the singleton. Digit and zero queries are direct. This works even if column $z$ agrees. Check the returned bit against $p$ and both signs.

For clarity on the movement charge, the parent's named-count inversion stores trits on masks of size at most $`a-k+1`$, tests containment in the selected digits, and undoes the parity twist modulo three. There are $`O(2^{0.812a})`$ possible masks per polynomial. The program for all singletons and pairs plus polynomial-size work areas per term uses $`2^{0.812a}\mathrm{poly}(a)`$ cells. Carry digits and selected names by copying them **between neighboring records**, so each test including the transfer costs a polynomial in $a$. With the directory in each of the $G$ regions the aggregate extra length is still $`o(m)`$. All travel for the layout, initial passes, choice of branch and local work outside the source simulation is $`O(m)`$. End flags control every scan. The construction uses the same physical tape and a fixed number of tracks, with no jump to the selected region or to the source origin.

## A layout condition without any head schedule

Here is a separate sufficient condition that avoids the source test altogether. Suppose a prefix of the old layout consists solely of deleted slots and contains a payload slot. Use that slot as the parity slot, which is allowed since only parity is tested. After this prefix suppose the old order is a whole number of copies of a **fixed** pattern of live and zero labels, containing a live label and starting with one. The all-live pattern is allowed. The positions of individual logical row, column and sign slots inside their classes can vary arbitrarily.

For each of the two values of $p$, prepare the source configuration **just before** its first request following the prescribed prefix. When $U$ is nonempty each prefix has an accepting completion, using a row of $U$ and choosing signs to match $p$. Hence it reaches that request. Put the two work configurations on separate tracks with their respective head positions aligned at the same marked origin. Encode their states in the preparation. These are two fixed alternatives present on every query. No input-dependent preparation or free reset is used.

After steps 1 and 2 on the unchanged branch select the proper track and state. Cycle the finite pattern, supplying the live stream or zero as indicated. A real marker at any live request becomes the permanent source marker. On a positive target the first such marker is exactly at a period boundary. Conversely the source can accept only at length $n$, at which the suffix has completed exactly the prescribed number of periods. This forces exactly the right real length and all the right live bits by projection. The pattern has bounded gaps and the source halts on all lengths. This proves $`T+O(m)`$ without inspecting the head schedule. The changed branch is the same as before.

Thus even a layout with an arbitrarily long deleted prefix and arbitrarily mixed pairs in the retained stream can be used. Neither condition follows just from the sparsity of the accepting queries.
