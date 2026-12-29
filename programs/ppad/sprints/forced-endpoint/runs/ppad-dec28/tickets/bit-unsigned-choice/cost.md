# Predicate size, query counts and the uniform clock

Use the [two passes](choice.md) with deterministic tie breaking. All word, code and wire lengths are charged, including every bit at an oracle gate. Let $L$ include the original printed predicate, arity $m$ and public input. Assume $`m\ge1`$. A call to the given pick algorithm here means one invocation at one proposed member. It need not correspond to a single oracle access.

## Direct counts

For a visible set of size four, fixing the probed visible name leaves one possible hidden name. We can include it alone with the probe or also add one of the three other visible names. That gives $`4\cdot4=16`$ comparisons. With two visible names, fixing the probe permits three pairs and six triples containing some hidden name, giving $`2\cdot9=18`$ comparisons. A comparison uses $m$ pick calls and at most two candidate tests. No calibration calls are needed.

| Computation | Pick calls made directly | Candidate checks by $G$ outside the pick calls |
|---|---:|---:|
| One supplied prefix, including the possible full-length check | $`16m^2`$ | $32m+1$ |
| One role and one mask, including the empty-prefix pass | $`16m^2+18m^3`$ | $`32m+1+36m^2`$ |
| One proposed member on the size-three promise with cap enforced everywhere | $`12m(16m^2+18m^3)`$ | $`12m(32m+1+36m^2)`$ |

The last row allows three observations, two roles and $2m$ masks at each observation. In addition, check the given word once. One may recheck every retained edge endpoint on the original predicate once more for at most $12m$ further checks. A member may see many successes on a dense input. Exploration can stop on a fourth distinct reached word. The counts already include failures, duplicate discoveries and every guess of both prefix lengths.

The nested computation is also charged. One evaluation of the outer printed predicate, at a proposed auxiliary word, needs at most two supplied-prefix passes, hence at most $`32m^2`$ inner pick calls and $64m+2$ checks by $G$ in those passes. Allow a further three checks for validating full fields and both verified extensions. Only one tag is presented for evaluation. For a direct circuit layout, share the two extension computations between the tags that need them. The inner predicate uses no such pass and at most one evaluation of $G$. A primitive might inspect the whole description or evaluate its circuit repeatedly. We therefore price the time on the actual expanded input, without assuming any particular use of the description.

## Time including printing

Write $T$ for a fixed nondecreasing polynomial bounding the primitive on **all** valid codes of the given length including all setup, computation and oracle traffic. We may increase it to dominate its argument. A fixed dominating polynomial may be built into the transformation. The hypothesis supplies one algorithm and clock for all printed predicates with the same oracle, including descriptions with calls compiled into their gates.

Here are deliberately generous bounds. Constants denoted by $C$ may be increased to cover the fixed encodings. Let $A=L+m+2$ and take

```math
\begin{aligned}
B_0 &= C A^3,\\[0pt]
U &= C(m+1)^2\big(B_0^2+T(B_0)\big),\\[0pt]
B_1 &= C(A+U+2)^6 .
\end{aligned}
```

1. Building the masked predicate uses one copy of the original and equality, inequality and bit tests on the $m$ wires. An inner switching predicate uses this mask, explicit name and tag comparisons, fixed coordinate reads and Boolean gates. Including the proposed auxiliary word of width $2m+3$, indexed wires, constants and headers, $`B_0`$ bits cover the input to an inner pick. Setup, copying, renumbering, writing the query and direct membership checks take at most $`O(B_0^2)`$ steps each by scanning the description.
2. The first row of the table bounds a supplied-prefix run by $U$ steps including the result and all rechecks. This bound holds for **every** prefix. Two copies and the local checks evaluate the outer predicate in $O(A+U)$ steps. The inputs passed to the compiled copy include the variable prefix read from that candidate's fields. There is no exponential list of possible prefixes.
3. A deterministic oracle computation of $s$ steps can be printed uniformly with $`O((s+1)^6)`$ bits and polynomial printing time, here bounded by the square of that length bound. For example, unroll the tape configurations one step per layer with explicit head flags. There are $O(s+1)$ relevant cells per tape. For a variable-length oracle call, place one gate for each possible length up to $s$, wiring all those inputs and selecting the answer for the actual length. Unused outputs have no effect. Even scanning across all possible positions and lengths per layer uses at most $`O((s+1)^4)`$ gates and references over the computation, before the logarithmic cost of wire names. This uses the ordinary shared Boolean oracle model and pays for writing all query bits. Thus $`B_1`$ suffices for the expanded outer predicate and proposed word. The compiled computation calls only the primitive on the smaller, direct predicates.

Including setup from scratch, the whole decision at a proposed member is bounded by

```math
O\left((m+1)^4\big(B_1^2+T(B_1)\big)\right).
```

In particular, a computation on an outer code pays $`T(B_1)`$ even when the only semantic fact the proof needs is one forced bit. All raw queries and their written lengths fit this clock. If the primitive uses [square-padded block addresses](https://github.com/amcnamara/research-complexity/blob/71b65a854ff34f9147bac7cc334655149b933218/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-small-tags/coupling.md), a verifier description of length $d$ including its unary clock costs $`(d+2)^2`$ address bits. For each level $d$ is polynomial in the corresponding printed length, and writing those bits is included in $T$. The outer and inner levels never call the final choice test. No answer table or preprocessing is given free.

## Common pairs

In the [printed graph convention](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/printed.md), the word is an actual ordered pair of vertices. Test nonzero addresses, exactly one mutuality identity per side, and label equality. Keep the two verified labels and the product of endpoint signs. This costs constantly many copies of the supplied maps and linearly many extra gates in the port widths. For total size $g$ in gates, input bits and references including oracle wires, allow $`O(g\log(g+2))`$ printed bits and quadratic time in that bit length to set up these tests. Include this cost in $L$ and setup above. No auxiliary computation histories are part of the word.

A positive bit selects a genuine pair and hence its verified common label. With no common pair every proposal fails. The cap and rechecks apply on arbitrary mixed inputs, with no constraint on the mixed total. If old unit signs must also be retained in a signed list, put the old sign $v$ in slot zero and add $`\lvert s-v\rvert`$ unit copies of the sign of $s-v$ for a bit $s$, omitting zero difference. Three canonical slots suffice before cancellation and every copy reports that same label. A selected negative old pair has a positive net of one even though its first copy is negative. A negative unique pair needs three under retention, as in [the explicit examples for both labels](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/three.md). The unsigned test itself needs only the proposed word. It makes no assignment of graph edges to these copies.
