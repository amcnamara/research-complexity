# Transfer with arbitrary concentration of the first row requests

**Yes under the assigned order.** Write $`m=2^a`$, $`w=a^2`$, $`k=\lfloor a/2\rfloor`$. Let $A$ and $B$ have the same full profile and differ in at most $a$ named data columns. Suppose $A$ has a fixed reader of worst-case movement $`O(m)`$ subject just to the [order condition](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/transfer.md). Then $B$ has a fixed reader in the **very same input layout** of worst-case movement
```math
 O\big(m a^{7/8}(\log a)^{3/2}\big)=o(ma). \qquad (1)
```
This bounds the unrestricted target optimum. It holds for every such source without any constraint on visits, request density, or head direction changes. Both linear circuit cost assumptions may be kept but are unnecessary. The proof uses free common preparation, including several copies of intermediate work tapes. Travel past the copies is charged.

The first one chooses which copy to use. Until it arrives the source has seen only zeros. Partition that single history by the sum of two costs, fresh requests and work moves. Store a full local configuration for the start of each part, including room for the entire rest of the computation. Place the correction records for this part beside the **starting head inside the copy**. This allows expensive transport of a full address only across a short distance, even if every part starts at the same source cell.

## Exact contract

Use the [pinned signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile). The $`c=a+1+w`$ base columns are the row digits, zero and the data, distinct up to complement. The logical fields $`I,J,y,K,L`$ have lengths $`2m,2c,m,2c,2m`$. Each of $I,J$ must be one-hot with signed indices $`(x,\alpha),(z,\beta)`$ and $`K,L`$ must be their respective reverse copies in the order $`J,I`$. The target accepts just when these checks pass and
```math
  \bigoplus_i y_i=B_z(x)\oplus\alpha\oplus\beta .
```
Reject every other finite input, including wrong lengths.

The observations retain the coherent cut identifications, residual information with the pivot label hidden, payload tables, labelled completion counts, recovery bits and named joint patterns through $k$ with the stipulated complements and doubled rows. No observations are changed. The only ones used to get the correction are the named joint base counts including digits.

Physically, all $`4m`$ row slots precede all $`4c`$ column slots, which precede all payload slots. For each signed row the physically first of its two slots is called earlier. In the subsequence of earlier slots the base addresses occur in lexicographic order, two signs per address in either order. This includes a common permutation and complementation of digit positions in the enumeration. Later slots may occur anywhere among the row slots after their mates. The column and payload orders within their parts are arbitrary. Use the corresponding digit coordinates for the proof. Specifying values in those coordinates just specifies named digit values.

The source has finite deterministic control, one pausable one-way input with permanent end marker and one local two-way read-write work head. Work symbols, states and additional tracks are fixed independently of size. Initial tape contents, head location, state and permutation may depend on the decision, common to all inputs. No readout of head position, clock, reset or jump is supplied. Let $`T\le C m`$ bound work moves through halt on every finite word. The target control depends on the source control and uses the same head model. Standard boundary tags on prepared tracks guide all sweeps.

## Local information required

Let $`R=a^{3/4}(\log_2 a)^3`$. We use the [local description lemma and its records](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/local.md), independently of the earlier movement theorem. List the at most $a$ data positions on which the two tables can differ. With $`b=\lceil24\log_2 a\rceil`$ for large $a$, fixing the first $b$ enumeration digits gives a block of
```math
 q=2^{a-b}\le m/a^{24}
```
addresses. Each such block has a description of $`O(qR)`$ cells for the XOR. The lemma is uniform in the fixed digits, with no global dictionary needed by the query. In particular a complete copy of a partially used block is affordable.

For clarity about the interface, each row carries a change flag and, if changed, two center references and lists of differing word positions. A reference specifies the center by digit flips and a side bit. The actual center words and names are present in the block. For a column on the list one can read the two bits and XOR them. Other columns and unchanged rows give zero. These records do not have to supply the common entries of $A$.

A supplied binary row address in the block and a physical column slot suffice. Store the column permutation, list, digit convention and local scratch at each block in polynomial space in $a$. Given a local address, find its ordered record by a moving binary counter. Copy its short lists by marked shuttles, compute center names in scratch, and filter the center list one digit per sweep, retaining matches. Select the requested bit and check the error positions. This also works by marking the row now and supplying the physical column position later. A generous bound is $`O(a^8(q+1))`$ moves in this block. Indeed the record and any one name have length $`O(a^2)`$, a list scan takes $`O(qa^2)`$ sites and the comparisons and copying can use a sweep per bit. Slot names need $`O(\log a)`$ bits among $`4c`$ possibilities. Polynomial local tables of size $`O(a^4)`$ can be searched by repeated local scans. There is only one such block query. The lookup does not use a free random-access memory.

## Placing the copies

Set
```math
 G=\lceil\sqrt{aR}\rceil,\qquad H=\lceil m/G\rceil .
```
Write $`J_*`$ for the last earlier row slot, using zero-based physical indices. There is an accepting source word whose first one is exactly at $`J_*`$. Choose that signed row, any signed column, the required copies and a payload of the right parity. Thus there is a unique source path on zeros **up to the request for** $`J_*`$. Only the preceding slots have supplied zeros.

Consider a request just before a new input symbol is first inspected, including at the input start. Pauses on that symbol do not create new requests. Let $`M_j`$ be the cumulative number of work moves before request $j$ on this path. This convention can use the configuration on first arrival at a new input cell, before any transition using its symbol, with any pending control information in finite state. Define
```math
 t_j=j+M_j,\qquad B_j=\left\lfloor t_j/H\right\rfloor,
 \qquad 0\le j\le J_* .
```
These are preparation data. Group consecutive requests with the same bin number $`B_j`$ and omit empty bins. There are at most $`1+(4m+T)/H=O(G)`$ groups. For the first index $p$ in a group and any $j$ in it,
```math
  (j-p)+(M_j-M_p)=t_j-t_p\lt H . \qquad (2)
```
Consequently the group has at most $H$ requests. A single very long pause can skip many bin numbers. It never needs to be replayed between two requests in the same bin.

For each group, in increasing order, allocate a disjoint interval of $`O(m)`$ cells. Use the following constant number of tracks in it.

1. **Source copy.** At the center mark an origin. Put the state and work head at request $p$ there, using a state tag. Copy the current source work symbols in both directions for distance $T$ from that head, translated to this origin. Also leave margin for the registers. Any continuation used below has at most $T$ further moves on the source track. Nothing outside the copy can affect it.
2. **Request strip.** Beginning at the origin, put one marked cell per request of the group, indicating earlier or later. Give the start index $p$ and the number $e$ of earlier slots strictly before $p$ in binary. These labels cost $`O(H+a)`$ cells. The strip needs only one tag per request.
3. **Corrections.** The earlier slots in a group form a contiguous segment in the earlier subsequence. Their addresses form an interval of at most $H$ rows, even if the group splits a sign pair. Put the complete blocks meeting this interval in order next to the strip on auxiliary tracks. The number of blocks is at most $`2+H/q`$. A group without earlier requests needs none. Their combined length, including block headers, is
```math
 O\big((H+q)R\big)=O(HR).
```

Thus all the strip and directory work can be placed within $`O(HR)`$ of this particular origin. We have $`q\le H`$ and $`HR=O(m\sqrt{R/a}+R)=o(m)`$. The source cells still have unit spacing. The auxiliary data **overlap** the copied configuration on other tracks, so a long address will never have to be moved from an end of a full copy to its center. The preparation specifies all interval ends and start sites including the final group. A snapshot records only the work configuration and finite control. It does not copy the unread input.

## Finding the hit and replaying the short prefix

Start at the first strip. Consume a zero at each request position, walking forward to the next strip when necessary. Keep the input paused while walking between strips. Reject if the marker arrives first, all the strips finish without a one or the first one is in a later slot. These are conclusive faults. A positive must first hit an earlier row slot by $`J_*`$. None of these rejecting cases requires a length promise.

At the first one, leave the input there, mark this request on the strip and stay in its interval for the rest of the computation. Call its index $j$. By a return sweep from the mark to the strip start, count the requests preceding it in this strip and the earlier ones among them. The first number is $`u=j-p`$. Add $e$ to the second number to get the global zero-based rank $d$ among earlier slots. The base address in the enumeration is
```math
  x_{\rm ord}=\lfloor d/2\rfloor .
```
For each address the two signs are consecutive in this subsequence. We do not have to infer the sign from the parity of $d$. The source will read the actual sign slots and check the copies.

Prepare $`j=p+u`$ locally. Mark the matching correction block using the high digits of $`x_{\rm ord}`$ and leave its row address in that block. Restore the work head to the marked origin. This costs $`O(aHR+\mathrm{poly}(a))`$ moves. For example, carry a constant number of binary registers with end flags on auxiliary tracks. Shift the register window by one physical site with a sweep and return, taking $`O(a)`$ unit moves. Incrementing or decrementing a counter of this length, including the return to its low end, costs $`O(a)`$. For block selection use a moving countdown of the block offset, derived by subtracting the first installed block name. The number of blocks is polynomial in $a$ and all arithmetic on these headers can also be done locally with polynomial overhead.

Now run the stored state and work track at $p$ using $u$ fresh **virtual zeros** and pausing the actual input. Stop just before supplying the next symbol. Decrement the mobile counter on each fresh supply, keep the symbol through pauses and move the register window with the simulated head. If $`u=0`$ there is nothing to do. By determinism the source configuration at that next request is exactly the one at $j$. Both runs have the same prefix. Equation (2) charges fewer than $H$ fresh supplies and work moves combined. Stationary steps on a held symbol require no register motion. Thus this replay costs $`O(aH)`$ moves, uniformly for all groups, including a group placed after an expensive pause.

The virtual execution and the consumed real prefix have met at the **same unsupplied slot**. Keep the absolute index modulo a power of two $P$ with $`4c\lt P\le8c`$. The larger registers are no longer needed. One can keep the initial residue unchanged during the replay on a separate track of the moving window. The marked correction block with its saved row has stayed put.

## One live continuation and exact rejection

Run the source from this point on the real suffix with one bit of lookahead. For a fresh input bit, hold it and examine the next symbol before supplying the bit. If the next symbol is the marker, this held bit is the last. No position information besides the actual symbol or marker is read. A held source symbol remains unchanged when the source pauses.

* Until the last bit, feed the actual bits. Keep a count of ones saturated at three, starting with no ones before the held first hit. Maintain the fresh slot index modulo $P$.
* On the third one **strictly before** the last bit, mark the current source work site and pause. On proper selectors there were two row ones and this is the first column one. The residue identifies the exact physical column slot, since the column part starts at $`4m`$ and has length $`4c\lt P`$. Carry the residue to the marked block **in the current copy**, use its prepared column order to find $z$ and compute $`A_z(x)\oplus B_z(x)`$. Return to the saved work site. Keep the result in finite state. A nonexistent column residue or missing third one gives correction zero.
* XOR the correction into the last bit. Supply the marker permanently thereafter. Continue the source through halt. Reject if it halts before the marker is supplied. An accepting source run must observe the marker, since otherwise appending a bit would preserve acceptance at a wrong length.

This is an internal transformation of the input given to the source. On a word of the prescribed length with proper selectors, the third one and the first hit have the claimed meanings, the last bit is in the payload and the XOR gives exactly the target parity test for **both** choices of the signs. This works even if the last physical bit is not the pivot used for comparing profiles. If the source rejects earlier, its observations agree so far with the corrected word, so this cannot discard a target positive.

On a word of the right length with any selector or copy fault, even an arbitrary change of the last bit preserves the fault. On a word of any other length the virtual word still has that wrong length. In particular a short word ending at a purported address bit cannot become a valid word. The simulation up to any early rejection is consistent with a finite source input. This proves soundness without trusting the inferred addresses on malformed inputs.

To bound auxiliary work on excessively long words, reject if more than $`Q g+1`$ fresh bits are supplied without a **simulated** work move during the live continuation, for $Q$ source states and $g$ source work symbols. Count the pre-read source configuration at each fresh bit. With that many supplies, two have identical state and work symbol and the rest of the work tape agrees. Repeating the intervening nonempty input segment in a putative accepting source word would contradict wrong-length rejection. This is a test on the source alone, so the wrapper's lookahead and extra tracks need not repeat. It never excludes an accepting source run. Resetting the guard at the join only allows more supplies.

There are now $`O(m)`$ fresh supplies and source movements in the continuation. The source halts on the finite word supplied if no guard fires. All virtual prefixes before early stopping have finite completions, so the same movement bound applies. The residue register takes $`O(\log a)`$ moves per update or shift. The single column lookup travels only over an interval of length $`O(m)`$, using boundary and site marks, with $`O(\log a)`$ moves per physical site to carry the residue. Its local search costs an additional $`O(a^8(q+1))`$. The source track stays intact during the detour. All these operations use one head, including the return to resume a paused transition.

## Total movement

The search for the first one costs at most a traversal of all $`O(G)`$ copies of length $`O(m)`$. The remaining costs are incurred in one copy. Thus the bound on every finite word is
```math
\begin{aligned}
 O\big(mG+aHR+aH+m\log a+a^8(q+1)+\mathrm{poly}(a)\big)
 &= O\big(m(G+aR/G+\log a)\big)\\[0pt]
 &= O\big(m\sqrt{aR}\big).
\end{aligned}
```
Here $`q\le m/a^{24}`$ and fixed polynomials in $a$ are $`o(m)`$. This gives (1), since $`R/a\to0`$. Finitely many small sizes can use direct finite tables with a larger fixed constant. The copies and flags are a single prepared tape for the entire decision. No preparation depends on the word and no bound on the time to generate the preparation is asserted.

The proof does not distribute the original head's visits. It distributes the starting configurations across the prepared tape, and uses the real input **once** to select a short replay. In particular it does not require moving the complete row address across the copies, obtaining arbitrary entries from a compact query after the row stream or checking legality in an auxiliary machine with its own head.
