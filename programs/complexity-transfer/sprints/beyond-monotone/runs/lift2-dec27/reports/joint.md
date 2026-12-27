# When both sides may edit their rows

**Supervisor candidate, 27 December 2026.** At alignment I compared the results through `c2d2ded6b`, including [ESCAPE's two separate thresholds](../tickets/l2-escape/radii.md), [the spacing argument](../tickets/l2-escape/spacing.md) and [CHECK's independent AND restriction](../tickets/l2-check-circuit/descent.md). The [subsequent handback](../tickets/l2-escape/bounds.md) includes the easy strict gap between three and four. Here both edit limits vary together. This is a hand argument conditional on the source and minor results below. No independent verdict or priority claim.

Fix a simple $d$-regular graph of order $v$ with fixed $`d\ge4`$, positive constant edge expansion and any odd total charge. Use the [two-address vertex ports](../../../CONTROL.md), $`P=2^d v`$. A row here means the set of enabled tuples at one vertex. Accept a word containing the tuples of a single global Alice assignment, with at most $i$ additions per row. Reject any word obtained by deleting at most $j$ tuples per row from a single Bob image. Count physical binary AND, OR and unary NOT gates, including negated inputs and producers. Reuse, wires, inputs, constants and depth are free. The nonnegative allowances are uniform. Put

```math
p=\min(2^d,1+i),\qquad h=2^{d-1},\qquad r=\max(1,h-j).
```

Alice has at most $p$ tuples per row. Every nonempty Bob row has at least $r$, since a raw row is empty, full or an affine half. **The hard region is exactly**

```math
p\ge3,\qquad r\le h/2,\qquad p\gt r.
```

Outside this region one NOT suffices at polynomial size, unconditionally. Inside, every separator with at most $k$ NOTs costs $`2^{\Omega(v/(2^k\log_2 v))}`$ gates when the ratio exceeds a fixed threshold. In particular one arbitrary NOT still has exponential cost in $`v/\log_2 v`$. Constants depend on the degree, expansion and fixed external inputs. The classification is about one NOT. At zero NOTs all these promises have the same monotone minimum by closure.

For $`d=4`$ and $`P=16v`$ the first hard allowances are as follows. Each line holds for every sufficiently large host, including the common single-charge control.

| Deletions per Bob row | First hard number of additions per Alice row |
|---|---|
| $0$ through $3$ | None |
| $4$ | $4$ |
| $5$ | $3$ |
| $6$ or more | $2$ |

## A tie costs only one NOT

For $`p\le2`$ use [ESCAPE's pair test](../tickets/l2-escape/radii.md#one-extra-tuple-in-every-alice-row). For $`r\gt h/2`$ a nonempty Bob row spans at least an affine hyperplane, so [the component test](../tickets/l2-escape/bob.md) applies. Both use at most one NOT. It remains to handle $`p\le r`$.

Let $T$ be the [total span extension](../../../../shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md#a-specified-total-extension). It is one on every allowed positive, zero on every allowed negative, and has a polynomial unrestricted circuit. On words with exactly $p$ bits in each row, a bit's complement equals the positive threshold for at least $p$ **other** bits in that row. Simulate each gate with both polarities by De Morgan's laws, interchanging wires at NOTs. This yields a monotone $D$ agreeing with the complement of $T$ on this slice, with arbitrary values elsewhere. Costs are at most twice the binary gates plus $`O_d(v)`$ for the threshold inputs.

Let $`L_a`$ test that every row has at least $a$ bits and $`H_a`$ that some row does. Use

```math
L_1\ \land\ \neg\big(L_p\land(H_{p+1}\lor D)\big).
```

A positive with a smaller row passes. Otherwise every positive row has size $p$ and $`D=0`$. A negative with an empty row fails. All other negatives have every row of size at least $p$. One larger row suffices to reject, and on a tie $`D=1`$. All these tests except the single displayed NOT are monotone. This also explains why the two separate thresholds cannot simply be intersected.

## A projection with only one varying port per input test

Fix parameters in the hard region. I construct a fixed substitution of constants and positive input variables into the host. Every projected row, on **every** input, will have between $r$ and $`\max(3,r+1)\le p`$ tuples. The negative witness will use a nonzero mask at **every** vertex, including unused vertices. Both facts are needed for the simultaneous allowances.

Use $m$ independent source blocks. In each take the cubic, connected, two-cycle and matching source on $t$ vertices in [HOST's calculation](../tickets/l2-host/proof.md#two-cycles-give-sources-at-all-required-scales) before the optional subdivision. For all sufficiently large multiples of six it has middle-shore boundary $`\Omega(t)`$. Give each copy a single charge and the fixed external alphabet $q$. Its ports are local address triples in $`[q]^3`$. A positive source contains a coherent assignment and a negative is covered by one table assignment. A monotone separator even just on the raw images has size $`2^{\Omega(t)}`$. Indeed its gate rectangles give at most $`2s+1`$ physical nodes for $s$ binary gates and every differing port decodes to a violated vertex. Use [McGuire's fixed Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L8-L16) and [rational Tseitin degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L70-L75) under the exact [full-product conventions](../tickets/l2-host/proof.md#source-theorem-and-its-price). These are external statements at the December 26 release, not rebuilt here.

### Keep a small set of positive witnesses

For each source port introduce a binary coefficient $u$. Permit zero always and one only if the port is enabled. Within each copy require the following equations over the binary field.

1. At every vertex the sum of its coefficients is one.
2. At every edge and every address the sums at its two ends using that address agree.

A positive copy has a solution choosing one tuple per vertex. A negative copy has **no** solution. For each enabled tuple the sum of the addressed Bob cells equals its vertex charge. Multiply by the coefficient and sum. The second equations cancel each table cell twice, and the first give odd total charge. Disabled coefficients are zero. Thus one negative copy suffices to make the full system inconsistent, independently of all other inputs.

Make each sum by a binary tree, with the two endpoint trees linked by equality and vertex totals pinned to one. Connect occurrences of each coefficient by a tree of equalities. Keep the coefficient input test at its own unary vertex. The result is a simple subcubic graph of size $`O_q(mt)`$ counting vertices and edges. Each coefficient feeds only four sums and its own test. Use fresh internal nodes for each tree, subdividing any parallel edges by equality if needed. On the positive choices at most one leaf in each sum tree is selected. Thus a sum with parent bit first needs only $`000,110,101`$ for those witnesses. The fourth parity tuple $`011`$ can be dropped **after** taking the linear consequences for negatives. An equality needs only the two constant patterns.

### Force every negative witness to have half-full rows

Apply [ESCAPE's triangle replacement](../tickets/l2-escape/radii.md#why-four-deletions-suffice-on-the-prism) at each three-way equality. Each of its three new vertices, called taps, imposes equality on its two cycle edges and its external edge. Route the resulting graph with all degree-three centers at distance at least three in the host, using [the candidate paths and local lemma](../tickets/l2-escape/spacing.md#keeping-the-degree-three-centers-apart). This costs only a fixed factor in the minor budget of [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3). Equality at path interiors carries the wire. Put $F$ equal to the unused edges with neither endpoint a tap. At every nontap add the single equation of even parity on its incident $F$ bits. Each nontap has at least one such bit. A degree-three center is separated from all taps and has at least one spare edge. A vertex using at most two edges has at least two spares and at most one tap neighbor. This includes **every unused vertex**. Taps ignore spare bits. Positive witnesses extend by zero on all unused edges.

Before any trimming the local equations have codimension at most two and are locally consistent on every input. A tap imposes two equalities. Elsewhere at most one original equation and the extra parity equation use disjoint bits. Each row therefore has at least $`2^{d-2}=h/2`$ tuples.

For a negative input take a sum of the original equations with zero left side and right side one, before replacing the equalities. Such a sum exists since the right side is outside the column space. At each vertex collect its local contribution. Each edge coefficient agrees at both ends. For each replaced equality the three external coefficients have even sum. If all are zero, put coefficient one on the whole triangle. Otherwise put zero on the edge joining the two active ends and one on the others. Each tap now has two active incidences, giving a valid equality consequence. Copy coefficients down each path. Add the extra parity at every nontap. This puts coefficient one on both ends of each edge of $F$, with no change to right sides. All other unused edges have coefficient zero.

Thus the equations witnessed on the host are $`s\cdot a=b_w`$ locally, with shared edge coefficients, odd sum of the $`b_w`$ and no zero local mask. By [the incidence correction](../tickets/l2-escape/bob.md#when-does-a-word-have-a-bob-cover), write $`b_w`$ plus the host charge as the sum of offsets incident to $w$. This is possible by connectivity and even total. Each table entry is its edge offset plus the edge coefficient times the address. The resulting Bob image has exactly $h$ tuples in each row and contains every tuple allowed by the untrimmed local equations.

### Trim without inspecting the source assignment

At a fixed row reserve the patterns needed by positive witnesses with all unused bits zero. There are at most three, including the sum case above. An unused vertex only needs the zero tuple. Pad this set with arbitrary fixed admissible tuples until it has at least $r$ elements, stopping immediately if it already does. This works since $`r\le h/2`$.

At a variable unary test, first retain exactly $r$ tuples from the zero-bit case, including the all-zero tuple. They are always available. Add just the tuple with tested bit one and all spare bits zero, gated by the source port. This is the only varying port at that test. It is available in the untrimmed row exactly when enabled.

This defines one projection on the entire cube. If all blocks are positive, the retained tuples contain a coherent host assignment and their count is at most $p$ per row. If any block is negative the projected rows remain subsets of the certified halves. At most $`h-r\le j`$ deletions per row suffice. The witnesses can depend on the source word but the wiring cannot.

## Physical cost and limits

Choose $`m=2^k`$ and the largest multiple of six $t$ below $`c v/(m\log_2 v)`$ for a small fixed $`c\gt0`$. The routed guest fits, and above threshold $`t=\Theta(v/(m\log_2 v))`$. Composing with the substitution adds no gates. Apply [CHECK's descending restriction](../tickets/l2-check-circuit/descent.md#a-decreasing-sequence-of-positive-restrictions) to the source blocks. A positive replacement in each fresh block can strictly decrease the ordered NOT-input word fewer than $m$ times. At the first block where the word stays fixed for all positives, substitute the saved NOT outputs. Conjoin the cut producers whose saved input was one. A first mismatch on a negative is a fall, so a test rejects it. Matching words give the true circuit output. The tests cost at most one binary gate per removed NOT. This produces a monotone source separator of size at most the original gate count, proving the lower bound. No correctness outside the edited promises was used.

The same construction works with the path count $Q$ of [the layer calculation](layers.md) in place of $`2^k`$. The saved source inputs are comparable and their projections are comparable, so the change bound applies before the cut. The upper bound on the number of NOTs for fixed NOT depth in that calculation also transfers by inclusion of the promises. This does not classify all intermediate sizes or cubic hosts.

**Checks and attribution.** [Finite replay](joint.py) tests 7,392 local mask and trimming cases in degrees four through eight, all 627,232 bit positions in nonempty four-regular rows up to half size, and 512 cases of the final guard. It also checks why a zero mask on a trimmed four-port row could violate the four-deletion budget. The projection and asymptotics are hand arguments. The underlying source, routing, guard circuits, rank cut and separate edit thresholds are credited above. The combined test keeps only a fixed small positive witness set and pads it while preserving a half-sized negative cover. This uses both restrictions on the same projected inputs. A search for negation-limited span and vertex-separation results did not settle priority.
