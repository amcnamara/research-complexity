# Grouping zeros between the four live hits

**Transfer criterion for a supplied source.** Keep the [signed decision and full profile](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md#fixed-model). Write $`m=2^a`$, $`w/a\to\infty`$, $`w\le a^2`$, $`k=\lfloor3a/4\rfloor`$, $`c=a+1+w`$ and $`n=5m+4c`$. Let $A,B$ be matching tables. Call the rows with a difference anywhere $C$, the identical rows $U$, and put $`u=|U|`$.

For a source of movement $T$, a sufficient condition for movement $`T+O(m)`$ is a local rule that balances the **five gaps** in each compatible sparse accepting run and excludes incompatible positives, as specified below. The real and simulated counts can disagree during a gap by $`\Theta(m)`$. The head can carry out useful checks while the virtual input is paused. There is also an exact test for the more general conversions below that need only preserve the answer. The tests concern a fixed proposed rule and preparation, with no search cost charged in common preparation.

This includes both earlier transfer conditions and works for sources violating both, even the [quadratic example](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md). Strictness concerns the given implementation and order. Whether every linear source transfers, allowing replacement by any implementation, remains open here.

## Boundary of the subproblem

Logical fields $`I,J,y,K,L`$ have lengths $`2m,2c,m,2c,2m`$. Require one hit per front selector $I,J$ and the exact reversals in $L,K$ respectively. The signed row and column are $`(x,\alpha),(z,\beta)`$ with sign zero first. Require the parity $p$ of $y$ to equal $`B_z(x)\oplus\alpha\oplus\beta`$. All other words, including wrong lengths, reject. Keep all named pattern counts through $k$ on the digits, zero and $w$ data columns including complements and doubled rows. Keep the coherent end transformations, hidden pivot labels, residuals, payload tables, conditional counts and coordinate recovery observations. The order for execution need not be the order for these observations.

Use one deterministic finite control, one local unit-move work head, a fixed alphabet, one pausable one-way input with permanent marker and arbitrary common preparation per decision. Count work motion through halt on **all finite words** under that preparation. The source's bound $T$ includes wrong lengths. The fixed source and fixed extra procedures are the same across sizes. There is no clock or position readout.

Keep the parent's first two parts of the target layout. First read $y$ and save $p$. Then read the signed row slots of $C$ in order, each paired with its matching mirror. Check these copies and at most one signed hit. Leave the $`L_0=4u+4c`$ slots of both copies of the rows in $U$ and both column selectors in one fixed order $`\pi`$ for **both branches and both parities**.

* If a row was hit, every remaining row slot must be zero. The [changed-row procedure](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md#checking-the-same-suffix-on-changed-rows) works for any such $`\pi`$. Its directory needs only the $`4c`$ column events and the intervening zero lengths. Its quotient strip checks a run of $d$ zeros in $`O(d+\mathrm{poly}(a))`$ moves. The signed correction from named counts supplies even a shared entry on the changed row. All replicated programs, sweeps, signs, copies and the final marker fit $`O(m)`$ movement.
* Otherwise $A$ and $B$ agree on every permitted row. If $`u=0`$, reject. For $`u>0`$, let $`P_p(\pi)`$ be the set of accepting real suffixes. Each contains exactly four ones. Each pair $`(x,z)\in U\times[c]`$ permits exactly two of the four sign pairs. Thus
```math
|P_p(\pi)|=2uc. \qquad (1)
```
These sets specify the entire remaining task, including all rejection requirements.

## How the source is fed

A fixed rule follows the source with finite extra state and a fixed number of tracks at the same work head. It can read its own prepared cell when the source head is there. The source's work contents, symbols and state evolve exactly as on the virtual word. The rule can use $p$. Apart from the operations below, it has no access to the real suffix.

* Before seeing a fresh virtual symbol, **take** the next real bit or permanent marker, or **insert** a fixed bit chosen from the current local information. A take of a bit advances the real input immediately. Store the virtual symbol through any pauses. After a virtual marker the source sees it permanently.
* Before a request or during a source transition, **check** a bounded number of real zeros. Each consumes one real zero without forwarding it. A one or premature marker rejects. A successful check carries no information other than success. No checks occur after the virtual marker. A rule may also reject outright.
* Optionally, before such a step, make a bounded number of straight excursions to a marked endpoint and back, suspending the source. Mark the departure cell, walk on an auxiliary track in a specified direction and check a bounded number of zeros per visited mark. Return to the departure mark and resume there. Use a fixed budget per edge for these extra traversals on a prepared interval of $`O(m)`$ cells, zero outside it. One can keep the two directional budgets at the corresponding departure cells. Refuse an attempt beyond budget. This implements the cost cap with finite symbols, including on malformed runs. The tests below include the budget checks. Ordinary source moves have no such restriction.

Only a source acceptance after a real marker can accept. Reject on a sixth virtual one. Also reject if a stationary stretch of the source work head sees more than $`Qg`$ fresh virtual requests through the first marker, where $Q$ counts source states and $g$ its work symbols. Count **source** moves for the resets, ignoring auxiliary trips. By the [stationary repetition argument](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md#simulation-including-bad-runs), two equal pre-read states and scanned symbols would permit repetition of a positive-length input segment, accepting a longer source word. Thus no accepting source run is lost to this test.

Every finite simulated prefix is consistent with some finite source input. This bounds source movement by $T$ even before correctness of the rule has been established. Infinite simulation would eventually be stationary in source moves. Infinitely many requests trigger the stationary test. Finitely many would contradict source halting on a finite completion. The extra procedures always finish or reject, so this accounts for all paths. A sweep to the source origin from the initial checks costs $`O(m)`$ on separate tracks aligned there. The total is $`T+O(m)`$.

As in the [prefix construction](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md#a-layout-condition-without-any-head-schedule), one can start after a prescribed initial virtual bit string depending only on $p$. Both source configurations, taken just before the next fresh request, must be available on fixed tracks in advance. Count any ones in that prefix, restrict the tests to its extensions, and start the stationary counter afresh. No query-dependent work contents or jump are required.

## Recover the real input from the accepting trace

For each $p$ enumerate the source positives $v$ with at most five ones in the actual physical source order. This includes rows in $C$ and arbitrary positions of the potential payload one. They number $`2mc(1+m)`$ before a prefix restriction, since the parity fixes one sign given the other and the payload has weight at most one. Execute the rule on each complete source trace as follows.

1. For every check append a zero to a list.
2. For a take append the actual virtual bit. For an insertion require agreement with the virtual bit and append nothing.
3. At the virtual marker require a take. End the list there. Discard a trace on any failure, including a budget violation or explicit rejection.

Write $`R_p(v)`$ for the resulting list or $`\bot`$ for failure. These tests are finite. In particular they need no enumeration of erroneous real streams of unbounded length.

**Inverse property.** A completed acceptance with virtual word $v$ is possible precisely on $`s=R_p(v)\ne\bot`$. Indeed a successful step fixes the real bits it consumed. Conversely, on the reconstructed list, induction over the actions reproduces the same successes, auxiliary state and source configuration. The last take sees the real marker, forcing the exact length. This induction needs the rule to decide on a take before examining its result. It also needs the checks to reject every unequal bit. Determinism gives disjoint nonempty inverse images for different virtual words.

**Decision test.** For each parity require that every surviving list lies in $`P_p(\pi)`$ and that exactly $`2uc`$ traces survive. These conditions are necessary and sufficient for the specified conversion. The inverse property and (1) prove both directions. In particular, one can change which source positive witnesses a target positive. No rejecting source path can yield an acceptance, even when its zero checks were poorly timed.

**Finding a common permutation.** The following equivalent test avoids guessing the order of the remaining slots. Combine the lists of both parities, retaining the parity as a color.

1. Require length $`L_0`$ and weight four, with neither repetitions nor a support of both colors. Group positions with identical sets of incident supports. Require every group to have size two and every support to be the union of two groups.
2. Regard the groups as vertices and the supports as colored edges. Require the underlying complete bipartite graph with side sizes $`2u,2c`$. Require side bijections with the signed rows of $U$ and the signed columns under which the edge colors are $`A_z(x)\oplus\alpha\oplus\beta`$. Try either orientation when the sizes coincide.

For necessity, the two copies of a signed selector occur together. Any two different vertices have distinct incident edge sets because both sides have at least two vertices. Across both parities every edge occurs exactly once. Conversely the two positions in a group can be assigned to the two copies in either order. The side bijections then give a single layout realizing exactly the required positive sets. The color comparison retains the table constraint. Bipartite shape alone would be insufficient. The finite comparison is in preparation, with the chosen permutation fixed for every input.

## Five equations for preserving the source word

Here is a more direct test when the suffix is in the old relative order. In the [original projection](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md#the-projection), leave the slots of $U$ and all column slots live, insert zeros for the rows in $C$ and set the synthetic payload to zero except for $p$ at one fixed pivot. Call $v$ compatible if it has those inserted values. Let $`s_v`$ be the restriction of a compatible $v$ to the live slots. On a positive this has four ones. Here any prepared prefix must be part of the prescribed insertions.

For any string with four ones write $`g_j`$ for the number of zeros after exactly $j$ ones, with $`0\le j\le4`$. This includes the first and last gaps, which may be empty. Start with a rule specifying takes, insertions and possible times for zero checks. Fix its choices on each trace independently of how many successful checks are placed at those times. Let $`b_v`$ consist just of the taken bits. Index the possible checks by their local keys $e$, including the scanned cell, finite control and local symbols. One key must have the same number $`d_e`$ of checks at all its visits. These integers have a common constant bound and fit on a prepared auxiliary track. During an excursion a visited cell can supply a key of its own.

For each $p$ use the following requirements.

* Every incompatible sparse positive fails and every compatible one survives the virtual tests. Failure includes an inconsistent insertion. Require exactly four ones in $`b_v`$ on the surviving traces.
* Let $`V_{v,j,e}`$ count occurrences of key $e$ after $j$ taken ones and before the next such one or the marker. The same local assignments, using $p$ as part of the key if needed, must satisfy
```math
\sum_e V_{v,j,e}d_e=g_j(s_v)-g_j(b_v)
\qquad (0\le j\le4). \qquad (2)
```

There is no counter for (2) at execution time. It is an offline condition on the actual work trajectories. Every check adds one zero to its own gap without changing the taken ones. Hence (2) holds precisely when the full inverse list equals $`s_v`$. Equality of the five lengths gives equality of words by concatenating the gaps with one intervening one. Together with exclusion of the other positives this is necessary and sufficient for equality of the **accepting pairs** $`(s,v)`$ with the original projection, under the fixed choices just stated.

For example, if two gaps have identical counts $`V_{v,j,e}`$ for every available key but demand unequal right sides, this choice of checks fails. More generally any linear dependence on the left must hold on the right. If there are too few visits for the required number of zeros at the chosen constant bound, one must change the available events or the rule. None of these failures is a lower bound for unrestricted decisions.

**Endpoints and timing.** A useful sufficient case is a locally recognizable source phase that admits only zeros on a compatible positive, with no pivot one in it. The simulator supplies zeros until the source exits the phase. The number of live slots there may be witnessed by marks traversed during the phase or during the preceding work after the last taken one. Check a zero per mark. If placed in that same gap, these checks supply its contribution to (2). The source's transitions determine the virtual endpoint and the marked walk determines the real endpoint. One need not know the numerical index of either endpoint in finite control. The exclusion test is still needed on sparse positives outside the intended phase.

**Earlier cases.** Literal local labels give (2) with no additional checks and with every incompatible sparse positive blocked by an insertion mismatch. A deleted prefix with a payload slot followed by repetitions of a fixed pattern starting with a live slot uses the two prepared starts and a finite phase. Again the counts match with no additional checks. The example with a narrow countdown shows why this inclusion is strict for supplied sources.
