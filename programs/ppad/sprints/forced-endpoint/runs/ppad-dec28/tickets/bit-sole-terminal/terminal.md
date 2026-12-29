# A single physical prefix on constant-red rows suffices

**Result for sharing.** Suppose the source path can have any length and there is exactly one other endpoint. The worst minimum deletion cost on *every* easy-colour subfamily is polynomial if and only if the colour itself has polynomial circuits on the **whole** one-terminal domain. In fact only prefix $11$ on the rows with constant red answer needs to be priced. This holds at each fixed locality, with the same vertex width on both sides.

The proof uses the freedom to change a circuit completely on rows outside its domain. On a blue row, even an arbitrary red word supplied by several different completions fails the red endpoint test. On a red row, uniqueness forces those same outputs to be bits of the *same* endpoint. The [witness characterization](#which-unique-witnesses-suffice) below describes the resulting hypothesis without referring to circuits for prefixes.

## Domains and prices

Use the [forced-bit conventions](../../../../../../CONTROL.md) at `63340d947d06dfd1431412b5d22b70798451631e`. A genuine edge $u$ to $v$ requires $S(u)=v$ and $P(v)=u$. For $`s=0^m`$ require $P(s)=s$, $`S(s)\ne s`$ and $P(S(s))=s$. A vertex with exactly one incident direction is an endpoint. The source has no incoming edge. Its path must end, since a first repetition would violate this or give a vertex two predecessors. When there is only one endpoint besides $s$, it must be this sink $z$. All other components are cycles, loops or isolates.

Write $U$ for all these rows and $R$ for the slice $`z_1=1`$. At fixed $K$ a row prints all coordinates of both maps with at most $K$ named inputs each, in [the earlier fixed-width format](../bit-prefix-loss/blocks.md#exact-layout). Include the width header, arities, padded one-based names of $`w=\lceil\log_2(m+1)\rceil`$ bits each and $`2^K`$ entries per table. Thus $`N=\Theta_K(m\log(m+1))`$. Every bit is available. Mixed rows, multiple answers and malformed printouts are outside $U$.

On $`D\subseteq U`$, a vertex prefix $u$ starting with $1$ names the predicate that $z$ starts with $u$. Use the physical order. For a set $T$ of nodes, $`C_D(T)`$ is the least count of binary AND, binary OR and unary NOT gates in one DAG for those outputs, exact on $D$, with free constants, input bits, wires and fan-out. There is no error, randomness or other free computation. Each minimum permits a different completion and fresh design. Use $`C_D(u)`$ for one node.

A frontier is any set of incomparable nodes at one or two consecutive depths. Write $`\Delta_k(D)`$ for the maximum, over frontiers of size $k+1$, of

```math
\min_{u\in T}\big(C_D(T)-C_D(T\setminus\{u\})\big).
```

Also allow the variant $`\Lambda_k(D)`$ using just one depth and sizes $k+1$ through $2k$. Empty maxima are zero. Use $`k\ge1`$. Define

```math
F=C_U(1), \qquad A=C_R(11), \qquad H_D=\max_u C_D(u).
```

Take $`m\ge2`$. At width one the only possible terminal is red and there are no nontrivial groups. Write $`B=O_K(m\log^3(m+1))`$ for an upper budget large enough for the operations priced below.

## Two inequalities using all the printed bits

```math
F\le (m-1)A+B,\qquad
H_D\le mF+B\quad(D\subseteq U). \qquad (1)
```

**From red rows.** For each position $`i\ge2`$, put coordinate $i$ second by a fixed permutation fixing the first. Apply the same permutation to the map outputs and every input name, obtaining conjugated proposals. This preserves locality, source, all mutual edges and the one-terminal promise. It preserves $R$. Use a copy of an optimal $11$ circuit on each such transformed printout. Denote the resulting columns by $`a_i`$. On $R$, they agree with $`z_i`$, since the first bit is already one. On $`U\setminus R`$ there is no constraint on them.

In the original description, take the exclusive OR of the two whole-word comparisons

```math
P(S(v))=v,\qquad S(P(v))=v,
\qquad v=(1,a_2,\ldots,a_m).
```

This column is one on $R$. It is zero on every other row of $U$, since there is no red endpoint there, regardless of how the copies were completed. The comparison costs are included in $B$. This proves the first bound. In particular the new circuit need not decide membership in $R$ before using the copies.

**From the full colour.** Now put each coordinate first in turn. This preserves $U$, since uniqueness implies agreement under *every* such permutation, even one that changes the colour. Copies of the full colour circuit give the individual bits of the same word $z$. Comparing its initial segment to any one fixed prefix takes at most $2m$ extra gates. This proves the second bound. The argument uses only price upper bounds on a common domain. It never subtracts two inequalities obtained by restricting rows.

**Why uniqueness matters.** In a three-bit example take just $`000\to100`$ and $`101\to110`$, with unused proposals at self. All answers are red. Their coordinatewise existential bits give $111$, which is a loop. Thus the first proof can fail even without any mixed colours.

## From one price to many losses

For either $`Z_k=\Delta_k`$ or $`Z_k=\Lambda_k`$,

```math
Z_k(D)\le H_D,\qquad
A\le kB+k(m-2)(1+Z_k(R)). \qquad (2)
```

The first inequality appends a separate copy of a missing output. For the second, descend **inside** $11$ on $R$ in the [earlier proof of (1)](../bit-prefix-loss/loss.md#the-price-being-tested) at `cd3362dfd8f3aa0e51d9c825aef004f4fd431cce`. The height is $m-2$. Each split costs at most one OR in reverse. With at most $k$ demands per level, split one at a time and discard a cheapest deletion whenever size $k+1$ is reached. At most $k$ parents are split per level. A discard may even remove an unprocessed parent. For the one-depth variant, split all demands before deleting down to $k$, taking at most $k$ deletions. Every step compares two fresh optima. The final at most $k$ fixed-vertex tests cost at most $kB$. This also proves the adjacent-depth version when the tested groups must contain deepest siblings.

Consequently the following size hypotheses, measured in the full $N$, are equivalent.

1. The colour has polynomial-size circuits on $U$.
2. For every family $`D\subseteq U`$ with polynomial-size colour circuits, the minimum deletion loss is polynomially bounded on all polynomial-size physical frontiers.
3. On the single family $R$, either statistic in (2) is polynomially bounded for even **one** positive polynomially bounded $k=k(N)$.
4. Just $A$ is polynomially bounded.

Indeed (1) and (2) imply the chain from 1 to 2, from 3 to 4 and from 4 to 1. The root on $R$ is constant one, giving 2 to 3. In fact 1 bounds every individual deletion cost on every subfamily, with no size requirement on the frontier. Conversely if 1 fails, for every polynomially bounded positive $k$ and every exponent there are arbitrarily large widths where a group inside $11$ on $R$ has **every** deletion above that power of $N$. This follows from the same descent restricted to that subtree. The proof names no such group efficiently. On the whole domain the analogous equivalence also follows by descending from the root on $U$ itself.

This is a universal statement about subfamilies. A particular subfamily need not be closed under the permutations and can have much smaller prices. The [four-row control](../bit-prefix-loss/evidence.md#adding-a-promised-row) shows why inclusion alone cannot transfer deletion losses.

## Shared gates for positions and lookups

The simple cost of renaming a single printout by swapping two coordinates is $`O_K(mw)`$ using binary equality tests on names. The following sharper accounting shares computation across **all** positions. In each use of (1), the entire family of renamed printouts costs $`O_K(mw^2)`$ gates. This is the cost of producing wires, independent of the later copies of the optimal circuit.

Number positions from one and reserve code zero for padding. Let $a$ be the target slot, either $1$ or $2$. For slot two exclude position one from the requested positions. Put $`d=\lfloor\log_2(m+1)\rfloor`$ and $`b=2^d-1`$. Handle $m=2$ by identity or swap. Otherwise $`b\ge3`$.

* Use the identity for positions up to $b$. The remaining at most $b$ positions can be covered by at most two batches of size at most $b-a+1$. For each batch fix **one** preliminary permutation exchanging its indices with distinct low positions in $`[a,b]`$. It fixes zero, and fixes position one for $a=2$. All three possible preliminary rewritings of any input name cost $O(w)$ total by interval comparisons and addition or subtraction of a fixed offset, taking consecutive batches and low positions.
* The position of interest now has code $`x\in[a,b]`$. On the low block from zero through $b$, swap its highest set bit position with the bit position of the one in the binary code of $a$. Then add the latter bit modulo two into just the other positions where the swapped $x$ has ones. This sends $x$ to $a$ by two invertible linear maps on the $d$ bits. For slot two the pivot and target bit positions are above the units bit, so code one stays fixed. All high codes are left unchanged.
* On a preliminary name each output bit in the low block is one input bit or the XOR of two. For each output position, the exceptional choice of a moved bit is either the old target bit or a pivot bit. More explicitly, off the swapped positions the only options are the original bit and its XOR with any pivot. At the pivot position the options are the old target bit and its XOR with that pivot. At the target position the output is the pivot itself. Thus there are $`O(w^2)`$ possibilities **summed over output positions**. Select against the unchanged high-code bit by the common low-block test for each possibility. Reuse these gates over all requested permutations.

Move rows by free rewiring and keep the ordered arguments and truth values together. This uses $`O_K(m)`$ printed name fields. Padded zeros stay zero. No vertex labels inside a prefix are regrouped. The permutations occur in the comparison circuits on descriptions.

**Lookup count.** For a variable vertex, a round of evaluation needs $`O_K(m)`$ indexed bit reads. Form a data record per vertex bit and one request per name. Include a zero data record at address zero. Sort on address with data before requests. A scan carries the latest data bit to its requests. Undo the compare-exchange switches in reverse using their stored direction bits to return the answers to their slots. No fan-out is charged twice. At fixed $K$ the local table lookups then have constant gate cost per output. A constant number of rounds suffices for the comparisons in (1).

For completeness, [Batcher's odd-even merge](https://doi.org/10.1145/1468075.1468121) uses $`O(m\log^2(m+1))`$ comparators to sort these records, padding to a power of two with largest keys. Merge two sorted equal halves recursively on odd and even positions, interleave the results and compare adjacent positions starting at the second. The base merges two singletons. For any threshold, the two sorted halves have initial runs of small keys. The odd subsequences together have zero, one or two more small keys than the even ones, so interleaving needs at most the indicated adjacent correction. This proves the merge on every threshold. Each merge level costs linear size, hence a merge costs $`O(m\log(m+1))`$ and sorting adds one logarithmic factor. Each comparator on $O(w)$ bits, including steering, uses $O(w)$ Boolean gates. This proves the stated $B$ bound including comparisons and all auxiliary logic.

## Which unique witnesses suffice?

Consider a promise on inputs $x$ and a polynomial-time verification predicate on words of polynomial length, with exactly one accepting word $t$ on each promised input. Allow a polynomial-time Boolean label of that word and the input. We may specify the witness format including padding and auxiliary cells. Require $`t\ne0`$. Impose this extra condition on the presentation.

> On promised inputs the **rejected words** are in bijection with the **nonzero words** of the same length, and both directions of that correspondence are given by polynomial-time maps.

Both maps have bounded running time everywhere, with no correctness requirement outside the promise. They may use the input. In the forward map $f$ use zero as the value at the accepted word, by the verification test. In the reverse map $g$ set $g(0)=0$. The bijection only concerns the remaining entries. Existence of an abstract finite bijection would say nothing here.

**Equivalent hypothesis for each fixed $`K\ge2`$.** Every such promise bit has polynomial-size nonuniform circuits on its promised inputs.

* Given $U$, use the nonzero endpoint predicate as verifier. The accepted word is the sink. Map each word with an outgoing edge to its head, each isolate to itself, and the sink to zero. In reverse use the predecessor for a word with an incoming edge and self otherwise. The maps respect the stated bijection because all nonzero nonisolates have an incoming edge and every nonsink nonisolate has an outgoing edge. Both maps and the first-bit label are polynomial-time on the printout. Thus the witness hypothesis implies item 1.
* Conversely take any such presentation. In circuit notation put $S=f$ and $P=g$. Then $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. The outgoing identity holds exactly away from $t$, the incoming one exactly away from zero. In particular **there is no extra source**. The finite graph may have arbitrary cycles. For fixed input length specialize the polynomial-time maps and label to Boolean circuits with $x$ hardwired. If $r$ counts width and gates, the [reviewed compilation](../bit-agreement/two.md) at `b986bfa61e7b6d0555982b68efde59e1a41b0185` gives two-input tables of width $O(r)$, preserving the one answer and its label as colour. See [the independent review](../bit-check-two/review.md) at `63340d947d06dfd1431412b5d22b70798451631e`. Add zero padding for larger fixed $K$. The full printout costs $`O_K(r\log(r+1))`$ bits. The printer is polynomial-time, hence costs polynomial-size circuits including every wire name. If width depends on $x$, select among polynomially many padded layouts, charging every circuit and the selector. No test of the promise is required. Item 1 gives the claimed polynomial bound.

There is also a direct image with a **constant** root and the desired physical prefix. At the unrestricted circuit stage use canonical vertices $`(d(u),u)`$ with $d(0)=0$ and $d(u)$ the given label otherwise. Send both proposals between canonical copies of the old words, and use self proposals on all noncanonical copies. The embedding fixes zero and preserves every mutual incidence there. Compile with constant label one for the eligible answers. The compiler's distinct original input field still contains the old coordinates by its [projection guarantee](../bit-agreement/two.md#colour-costs-and-publication-scope). Move the displayed $d$ coordinate second, keeping the new colour first. The sole answer has prefix $11$ exactly for the yes label, on the same polynomial budget.

Thus the matched characterization concerns witnesses with an efficiently specified pairing. For unrestricted unique verification the easy direction remains. A polynomial circuit bound for every two-sided unambiguous promise decision implies the deletion bound, since the same terminal certifies a prefix or its complement. The proof here does not remove the pairing condition in reverse. For locality one all prefixes already have an unconditional polynomial bound by the [signed equality test](../bit-prefix-loss/loss.md#locality-one).

## Verification

[Terminal.lean](Terminal.lean) checks the red-column identity and both directions of the pairing argument. The latter uses the source and sink orientations and balance elsewhere. The finite path proof giving those hypotheses, the circuit counts, the deletion inequalities and the label compilation are separate hand arguments or linked dependencies. On Lean 4.19.0 the axiom report uses `propext` and `Quot.sound` for `redCheck`, and only `propext` for `ofPairing` and `toPairing`.

[positions.py](positions.py) checks 19,445 name permutations including zero padding, all 65,536 pairs of maps on two-bit words and four three-bit relabelling fixtures with longer paths, cycles, agreement and mixed endpoints. Of the 3,072 source-valid pairs, 2,736 have one other endpoint, 1,824 of those red. The normalization fills 4,656 isolates across the one-terminal cases. These tests do not estimate optimal gate counts.

```sh
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sole-terminal"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/Terminal.lean")
python3 -B -Werror "$T/positions.py"
node graph/github_math.cjs "$T/terminal.md"
```

This is a candidate structural comparison. It gives no unconditional lower bound for the unique colour or for the larger agreement promise.
