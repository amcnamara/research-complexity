# Binary XOR gates reduce the charged mass to the number of first-link switches

**PROOF · mass · candidate.** On the very same lifted chain, allow only acyclic binary XOR gates with constants and charge wrong rows as in [the rules](projection.md). With $`O(n\log n)`$ gates of depth $`O(\log n)`$, the minimum mass becomes $`\Theta(n\log n)`$. This holds for real mass and signed units, and for either charged equations or substitution. The charged upper list has width at most **eleven**. Every term with an original source reads at most **one** helper literal. Every assignment to the helper bits is covered. Lower bounds (1) and (4) in [the projection argument](projection.md) show that the depth order at this per-term budget and the mass order even at unlimited width are sharp. Zero helper tests on original terms would leave the old exponential bound by consistent evaluation.

The independent prediction concerned a first-failure partition and a possible obstruction from inconsistent gates. That partition does fail under charging. The construction below uses a different circuit, exploiting the odd count at the first link. It was developed after reading the reviewed family.

## A sequence of bits on the full cube

Keep $`m,M`$ and the ports of [the pinned generator](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.py#L37-L44) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. Write $`R=512(2m-1)`$ for the number of first-link switch rows. Visit switches one at a time in row order and then visit consecutive **pairs** of final comparisons. There are $`S=(R+1)M/2`$ steps. The final comparisons in each pair use exactly the same target activity or two zeros.

For each nonconstant word (a row of $M$ fresh wire values) introduce gates decoding the lifted pairs by XOR. Also give each word parity names $`P(i)`$ for its first $i$ decoded bits, $`0\le i\le M`$, with $`P(0)=0`$. The initial word of $`2n+1`$ ones and zeros has literal constants for these names. A name can be an alias. Names denote the **actual** assigned bits, even if a gate is wrong.

For a switch row with input and output prefixes $X$ and $Y$, start with the XOR word $`X(M)`$. Each visited input position $i$ toggles $`X(i),X(i+1)`$ and each visited output position $i$ toggles $`Y(i),Y(i+1)`$. Here positions start at zero. Repeated names cancel as a Boolean identity without using any equation. After a whole row the word is exactly $`Y(M)`$. Use the same name to start the next row. For the last round use only the input toggles on the last word. At its end the word is zero.

At each step boundary the word uses at most **five** names. Indeed each row consists of consecutive blocks of length $`2h`$. In the block starting at $b$, switches pair successive positions on one side and corresponding positions in the two halves on the other. This follows recursively from `ports`, including the inverse final row. With the input side consecutive, after $k$ switches of this block the word is

```math
X(M)\oplus X(b+2k)\oplus Y(b+k)\oplus Y(b+h)\oplus Y(b+h+k).
```

For the inverse pattern exchange $X,Y$ in the last four summands. At $`k=0,h`$ the middle duplicates cancel to the required boundary values. The last comparison round uses just $`X(M)\oplus X(2k)`$.

For each boundary store this word using at most four binary XOR gates, using constants or aliases where sufficient. Call the assigned result $`H_j`$ after step $j$. Use the same stored result on both sides of a boundary. Take $`H_0=1`$ and $`H_S=0`$ as constants. Our real identity is the telescope

```math
1=\sum_{j=1}^S (H_{j-1}-H_j). \qquad (5)
```

XOR constructs Boolean values only. Subtraction, coefficients, the sum and the mass are over the integers or reals throughout.

## Pay for one step

Let $e$ be the XOR of the actual lifted input bits decoding the four ports of the switch, including constants. In the comparison round take the two final wire values decoded directly from lifted inputs. The repeated comparison targets would cancel. Insert $`H_{j-1}\oplus e`$ between the two bits in (5).

1. **Original terms.** For $`H_{j-1}-(H_{j-1}\oplus e)`$, enumerate the original local bits and the old boundary bit. In the comparison round include the common target's lifted bits too. Use one signed unit on each assignment with nonzero difference. If $`e=1`$ the switch counts disagree, or one comparison disagrees with its target. Choose such a clause with this lifted pattern and refine by the other assigned bits. Width is at most nine, with at most one helper. No validity assumption on that helper enters this calculation.
2. **Gate terms.** Transform $`H_{j-1}\oplus e`$ to $`H_j`$ by the moves below. A move replaces one gate output by the XOR of its two inputs or conversely, in an XOR context. Equivalently toggle the three names, so even a cancelled occurrence can be used. If the two expressions differ, the specified gate has a wrong row. Fix its inputs, its output and the context. On each assignment with differing values take one signed unit on this cube, with the sign of the old bit minus the new bit. This gives the exact difference even if every other gate is wrong. Unchanged assignments need no terms.

First fold the lifted pairs in $e$ into their decode names. Expand the old boundary name into its word. For each touched position use prefix moves to replace $`P(i)\oplus a_i`$ by $`P(i+1)`$, where $`a_i`$ is the decode name. This toggles $`P(i),P(i+1),a_i`$ regardless of earlier cancellations. The initial constant row uses arithmetic on constants alone. Finally pack the resulting word into the next stored name. The intermediate bit differences cancel on **every** assignment. Charging only the original part would omit some of these differences.

## Prefix gates and cost

For a word $a$ of length $`2h`$ make $`b_i=a_{2i}\oplus a_{2i+1}`$ and recurse on $b$ to get prefixes $Q$. Use

```math
P(2i)=Q(i),\qquad P(2i+1)=Q(i)\oplus a_{2i}.
```

For length one use the bit itself as the full prefix. This takes at most $`2(M-1)`$ gates per row after decoding. The recursive depth increases by at most two per level. At an even position, one defining gate is the prefix move. At an odd position expand the odd prefix, combine the two adjacent bits to $`b_i`$, then use the parent move. The live subexpression uses at most three bits and the local gate together with this subexpression touches at most four distinct bits. For example the first move at an odd position uses the odd prefix, its two defining inputs and the adjacent bit. A parent move carries no extra child context. The sum of move counts on a word of length $`2h`$ is at most $`3h`$ plus the count on length $h$, hence less than $`3M`$.

* Folding the raw pairs touches at most eight input bits, the old boundary bit and one new name in any one move. Subsequent folds only shrink that budget. Expanding or packing a boundary uses at most six names including the gate, plus at most four decoded bits. For prefix moves there are at most five prefix slots and four decoded slots. The active prefix and its decoded slot leave at most seven context bits, even when equal names cancel. At most four more suffice for the local move. Hence width at most eleven.
* The circuit uses at most $`3RM+4S`$ definitions, at most twice that many input incidences, four wrong rows per binary gate at most, and depth at most $`2m+5`$. Each nonconstant row is decoded at most twice in the proof moves and traversed twice for prefixes. Charge $`2RM`$ decode moves, $`6RM`$ prefix moves, at most $`8S`$ boundary moves and $S$ original differences. This is at most $`25S`$ differences. At most $`2^{11}`$ signed units per difference give mass at most $`51200S`$, counting all uses before collection.
* Each term has one source and at most eleven literals. This is $`O(S)`$ total occurrences, $`O(S\log n)`$ indexed bits including definitions and sources, and no large weights. One prefix can be read $`O(M)`$ times, counting all literal appearances, since it participates only in its adjacent rounds, each with $`O(M)`$ moves. We impose no bounded fan-out assumption. In terms of the original indexed length $B$, the minimum mass has order $`\sqrt B`$. The binary description of this proof costs $`O(\sqrt B\log B)`$ bits beyond the original input.

On consistent evaluation every charged difference vanishes except the original terms. No cost-preserving pullback to the original basis follows. In fact (1) forces some original term of this proof to need expansion mass at least $`2^{q/2}/(512S)`$ on the original cube, since at most $`2^9 S`$ original units were used. This witnesses the cost of a **single** helper test in context. Different terms can use different helpers, as (2) requires.

## Reproduction and scope

Run `python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensions/check.py` from the repository root. [The replay](check.py) checks the bytes of `cost.py` and `slice.py` at the pin, matches every original source group to their generator, verifies symbolic adjacency by symmetric difference, and tests every assignment to each local support. It caches equal gate tables after renaming. It also tests (3) on every flag word of lengths one through eight. The finite checks do not establish the large-parameter lower bound.

| $n$ | Networks per link | Steps | Gates | Depth | Maximum width | Original units | All units |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 24 | 158 | 9 | 11 | 4312 | 51104 |
| 2 | 3 | 176 | 1459 | 11 | 11 | 41400 | 634484 |
| 3 | 1 | 160 | 1300 | 13 | 11 | 33560 | 571592 |
| 1 | 512 | 10244 | 81918 | 9 | 11 | 2620632 | 33505252 |

On the last instance the replay checked 209920 differences. Across the four runs it used 145 different local gate tests. This is a hand proof with finite checks, separate from the Lean elimination lemma and the previous independent review.

The result concerns violation certificates on a synthetic network. Every unit keeps a single clause source. A rule that keeps those terms and adds more sources still admits the upper list, but the private-assignment lower bound needs a fresh argument after merging sources. No map from an unrestricted separator on the promised printed descriptions to any of these certificates is given. The [mass obligation](../../../../../../OBLIGATIONS.md) for the forced colour remains open.
