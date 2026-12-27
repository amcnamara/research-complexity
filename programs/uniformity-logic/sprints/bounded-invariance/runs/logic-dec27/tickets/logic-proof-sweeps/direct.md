# Exact compilation into sweeping producers

**Candidate result.** Write $`L(m)=\lceil\log_2(m+2)\rceil`$ and

```math
 g(m)=\left\lceil ((m+2)L(m))^{1/4}\right\rceil.
```

The worst-case length for exact simulation of $C$ by $W$ has order $`2^{\Theta(g(m))}`$ in the sense below. In particular even a noncomputable choice of polynomial-length proofs cannot work in general. The unrestricted translation question has a different target quantifier.

## Model

Use the [original definitions](../logic-proof-cubic/compiler.md#precise-costs) at `0680d819f24d71937e4f461a48c2f61a5ae88648`. A full proof is empty, $0x$ for the fixed padded truth-table surjection, or $1x$ for the custom producer at $`m=|x|`$. The empty proof gives $`\tau=\neg((X_0)\land(\neg X_0))`$. On the custom branch keep one immutable marked proof with positions zero through $m+1$, a separate read-only binary length track, $`q=a(m+2)^h`$ steps and $`w=kL(m)^2`$ visited cells per work tape including origins. Append at most one bit per step without readback. Require the fixed negated flat CNF, nonempty clause list and clauses, canonical indices $`0\le j\lt q`$ and running maximum $H$ with $`H\lt j+w`$ at each occurrence. Count final moves and allow a last-step halt. A fault, timeout, invalid description, malformed string or bound violation discards the entire custom output to $`\tau`$. All positive coefficients and exponents are fixed in the description.

- In $C$, allow $`bL(m)`$ total crossings at each proof cut including marker cuts.
- In $W$, start on the left marker and allow at most $`bL(m)`$ sweeps, initially rightward. Stays are allowed. Changes of direction are allowed only at endmarkers. Count both directions, including a final partial traversal. Stays without any movement cost at most one sweep.

Every legal sweeping run meets the crossing bound. When viewing a $W$ description as a $C$ candidate enforce the extra original rules explicitly, tracking direction, endpoints and sweep count and using stationary discard if needed. A larger fixed clock and constants cover the checks. The assertion here concerns a target itself subject to the sweeping rules. Each sound producer gives exactly tautologies overall by the fixed branch.

## Lower bound with many independent intervals

Let $d$ range over sufficiently large powers of two. Use

```math
 t=2^d,\qquad r=d,\qquad n=(tr)^3,\qquad m=tn.
```

All are powers of two. Here $`L(m)=4d+3\log_2 d+1`$ and $`g(m)=\Theta(tr)`$. Divide $x$ into $t$ consecutive independent labels $`x_j`$ of $n$ bits. Define a template with $tr$ consecutive pairs of groups, one pair for each interval $j$ and repetition $l$ in lexicographic order. Let $J,D,I$ be disjoint binary index variables of the exact widths for $t,r,n$ possibilities and $Z$ one bit. For arbitrary two $n$-bit words $u,v$ in this pair print inside the negation

```math
 \begin{aligned}
 (J\ne j)\lor(D\ne l)\lor(I\ne i)\lor [Z=u_i] &\qquad\text{in increasing }i,\\[0pt]
 (J\ne j)\lor(D\ne l)\lor(I\ne i)\lor [Z=1-v_i] &\qquad\text{in decreasing }i.
 \end{aligned}
```

Expand index mismatches into the corresponding literal disjunctions. Finish with $m$ tautological clauses on consecutive fresh variables in increasing order. A result in this template is a tautology iff the two labels agree **within each pair**. Indeed the chosen indices activate exactly the two corresponding constraints on $Z$. No equality between repetitions is needed for this test. The tail forces at least $`2^m`$ padding bits via the [common branch](../logic-proof/sparse.md#source-and-costs).

One fixed sound $C$ source prints the diagonal choice $`u=v=x_j`$ for every pair, and $`\tau`$ at all other lengths. The parameters can be recognized from length by bounded arithmetic. On each interval scan forward then backward $r$ times, staying on the current bit as needed to print. End each backward read at the first data cell of that interval. Cross it once more going forward to the next interval. An internal cut costs at most $`2r+1\le L(m)`$ and an inter-interval cut at most one. Logarithmic work, polynomial time and the squared name bound suffice. Local reversals here can even be scheduled from length alone. For a data-dependent variant silently return left across the interval and back right once more when its final bit is one. The internal cost is then at most $`2r+3\le L(m)`$ for the lengths under consideration. There are $`2^m`$ distinct diagonal outputs, all different from $`\tau`$.

### One monotone pair

Fix any globally sound $W$ target $E$ and a total length bound $`m\le s\lt2^m`$ with $`b_E L(s)\lt tr`$. For each reachable diagonal output choose one such short proof. All chosen proofs are successful custom proofs. Associate to each group pair the interval of steps from its first printed bit through its last, inclusive of internal silent steps. These intervals are disjoint. Fewer than $tr$ sweeps leave at least one interval with no change of effective direction inside it. A stationary interval works too. Select one such pair.

Use a configuration containing control, time, work and visited extents, length and proof head positions, cost counters including the sweep phase, output length, streaming syntax and name tests. Also run a deterministic monitor for the entire template with **arbitrary** labels per half. It checks the exact indexed clauses, delimiters, tail and end condition while allowing either sign of the indicated $Z$ literal. Its state including partial tokens costs $`O(L(m)+L(s))`$ bits. No emitted prefix is readable. Total configuration size is $`O_E(L(s)^2)`$.

Immediately after the last bit of the first group of the selected pair, let $p$ be the current proof position. Record the following.

1. Proof length, pair and direction, the first, middle and last step boundaries of the pair, final time, configurations at the start and middle and symbol at $p$.
2. For the cut just to the right of $p$, every crossing in the entire run, with time, direction and full post-step configuration. At the right marker use the empty exterior cut.

There are at most $`b_E L(s)`$ records of the second kind. With fixed-width fields and padding this costs at most $`c_E L(s)^3`$ bits for a constant depending only on $E$.

### Why the record determines the selected label

Suppose two such records agree. Use the first proof through $p$ inclusive and the second strictly to its right. A step reads its departure symbol. Split the trajectory into excursions on the two sides of the cut. The common chronological crossings give equal post-step configurations at every switch. Hence the mixed run follows the left proof on the left and the right proof on the right, starting at their common initial state. In particular, the monitor accepts, the clock is unchanged and the phases including final movement are legal. The host cannot discard the output.

For a rightward pair, the first group uses only positions at most $p$, so it is intact from the first proof. The post-emission state at the middle is common. From there through the second group the second run uses only positions at least $p$. The single shared bit at $p$ makes its entire continuation through this group identical, even over a long pause at the middle. For a leftward pair the first group comes from the right proof and the second from the left. Here the recorded start configuration matters if that first group pauses at $p$. Starting there, induction through positions at least $p$ gives that first group from the right proof. If both groups are stationary the same argument applies.

The distinguished groups still have the designated positions in the template because the monitor state at the pair boundaries is shared or inherited, including inside partial tokens. Two different selected labels would therefore release a false formula from a sound target. [Splice.lean](Splice.lean) checks the mixing of arbitrary deterministic steps at a fixed cut and agreement along a suffix using the shared endpoint.

Append to the record the $t-1$ source labels other than the selected one. This is injective by the preceding argument. At most

```math
 2^{m-n+c_E L(s)^3}
```

source words have such short proofs. Choose $`s=\lfloor 2^{\epsilon_E tr}\rfloor`$ with $`\epsilon_E\gt0`$ small enough. For all large indicated lengths the sweep inequality holds and $`c_E L(s)^3\le n/2`$. Except for a fraction at most $`2^{-n/2}`$, the source words require more than $s$ bits in $E$. This establishes the lower bound even with arbitrary rearrangement of the supplied proof.

## Matching upper bound at every source length

For every fixed $C$ source $A$ there is a $W$ producer whose custom outputs are genuine source outputs or $`\tau`$. The proof map is computable in time polynomial in the **expanded** length. It preserves every full proof, including a late fallback, and fixes the empty and common branches. At custom length $m$ put $`g=g(m)`$ and use

```math
 N(m)=2^{Dg}+m
```

custom bits with a sufficiently large fixed integer $D$. This is strictly increasing. The binary length track suffices to recover $m$ before moving, trying candidates through $N$ and comparing exponents with the bit length before forming powers. Reject untyped lengths. All arithmetic may saturate above the available bounds. We have $`L(N)\ge Dg`$ and $`L(m)^3=O(g^2)`$. In fact the latter estimate follows from $`L(m)^5=O(m+2)`$. Increase constants to handle small lengths including zero.

Partition the $m+2$ marked positions into consecutive blocks of at most $`g^3`$ cells, all full except possibly the last. Count the starting block and each arrival across a block boundary, even one on the terminal move. There are at most

```math
 V=1+bL(m)\left(\left\lceil\frac{m+2}{g^3}\right\rceil-1\right)\le 1+bg
```

such block visits on any successful run. An interval between entries can contain arbitrarily many local reversals subject to the original per-cut cap.

### Certificate and validation

Use a format bit for direct fallback versus ordinary certification. In the latter case reserve a header with terminal time and cell. Then for each block in spatial order put two fields.

1. Give one symbol per cell and the [spatial crossing lists](../logic-proof-onesided/guards.md#from-the-walk-test-to-crossings) of the original proof walk. Both incident lists may be copied at each cell, with adjacent copies checked equal. Each crossing gives its direction and the time of the step moving across the cut. Require strictly increasing times at each cut and at most $`bL(m)`$ records including returns. Force markers. Include the post-step state specified below. No emitted prefix is stored.
2. Give a chronological stream with one slot for each of the $q$ source step numbers. A slot is absent or contains the departure position and symbol for this step **in this block**. Require canonical fields and check position membership. The intended stream lists just the steps of this block at their true times.

These lengths are polynomial in $m+1$. Pad with zeros to $N$, choosing $D$ to dominate the layout and all sweeps. A supplied successful proof gives the certificate by actual simulation and sorting. For a failed original computation write the direct fallback format. The writer runs the whole original host, including crossing counts, before choosing the format.

Use the following complete forward scans, with a full return between them. No external bit is printed during validation.

- **Walk.** In one forward scan check the format, padding and adjacent lists, ignoring the substance of the chronological streams. At each cell merge the incident events by time, inserting the unique initial arrival at zero and virtual final departure just after the terminal time. Require no ties, empty exterior lists and alternating arrival and departure pairs. As in the [walk proof](../logic-proof-onesided/guards.md#from-the-walk-test-to-crossings), following earlier predecessors precludes any detached component. There is one legally charged walk with stays between the stated moves. This alone does **not** prove the step streams follow that walk.
- **Symbols.** For each of $g$ consecutive slices of $`g^2`$ positions within a block use one sweep over **all** blocks. At each block keep just the authoritative bits in that slice from its first field. Check every present entry of the second field addressed to the slice, including repeated readings after changes of direction. Clear the space for the next block. Every present record now carries the true symbol of its stated position. Duplicate entries from other blocks cannot stand for this position. This costs $`O(g^2)`$ work cells per tape. Storing a counter per position of an entire slice is unnecessary.

### Connecting the walk to the chronological computation

A further comparison is essential. A valid walk in isolation need not coincide with the walk of the simulated machine. For example a false declaration of stationarity could undercharge an actual final return. Use the following implementation of the comparison within the same asymptotic budgets.

Each crossing record in the first field includes the full deterministic post-step configuration, including work prefixes and positions, control, elapsed time, proof and length positions, output parser and name maximum. Include all original charges except the crossing table itself. Check this information in the walk sweep. From each arrival simulate on the fixed cell symbol until the paired departure. Require just the indicated final movement, compare its full post-state and check every original limit. On the terminal visit there may be zero further steps. Require a legal halt at the stated time, complete syntax and no earlier fault. This is the [chronological local test](../logic-proof-logcross/logcross.md#from-a-crossing-limit-to-inspection) without any assignment. The enriched list has $`O_A(L(m)^3)`$ bits, still $`O_A(g^2)`$, and incident lists are reused. Its unique walk is now the actual legal computation on the authoritative word. A rejected original computation need not have such a certificate.

In one more dry simulation, spend one forward sweep per block visit, followed by a return when another sweep is due. Keep the full current source configuration and time. Go to the indicated block, skip slots before the current time, and simulate from the first due step. Require a present entry at each used step with the exact current departure position. Use its certified symbol. Remain in this stream while the proof head stays inside the block, including all local turns. Stop simulating for this scan after the step that enters another block. Carry the new state to the next scan, starting wherever the simulated proof now lies. If the machine halts, finish validation. Stop with fallback if no legal halt occurs within $V$ visits or at the declared time. Since all used symbols are authentic, induction on the time proves the simulated path is exactly the previously checked deterministic run. Unused slots are immaterial. A move into a fresh block on the halting step is already charged, with no new input read needed.

Repeat the successful simulation to emit the actual output chronologically. No guessed prefix is released on rejection. All scans can proceed to the marker before reversing, and on rejection the machine may halt stationary after printing $`\tau`$. There are at most

```math
 2(1+g+2V)-1\le (4b+2)g+5
```

sweeps including the returns. This bound is enforced even on malformed words by the explicit visit counter. The clock covers the scans of the entire padded word, copying, original simulations and syntax, in polynomial time per fixed producer at length $N$. Enlarge all outer constants for legal names and fallback. The work and sweep bounds hold intrinsically. Taking $D$ large even allows coefficient one in the sweep rule.

This proves the upper bound. It also explains why spatial sorting can certify the computation in a sweep while still failing to deliver the output in that sweep. The length expansion pays for the additional ordered block visits and the independent check against the one supplied word.
