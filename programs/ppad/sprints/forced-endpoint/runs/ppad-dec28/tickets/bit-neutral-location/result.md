# Linear cost with one named candidate that may be neutral

TOPOLOGY · [Alternative obligation](../../../../../../OBLIGATIONS.md) · Candidate

**The linear product bound survives naming the only possible mixed box.** A promise of participation permits the earlier one-correction construction. The address alone permits a hard instance with the supplied face in a separate pure box. The lower bound allows redesigns that discard every original component.

[Linear-side construction](pool.md) · [Ordinary printed bits](printed.md) · [Formal steps](Neutral.lean) · [Exposure and checks](evidence.md)

## Model and result

Keep the [signed grid](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/result.md#signed-promise). Use aligned boxes of side $S$ in a $`2tS\times tS`$ rectangle of unit cells with southwest to northeast diagonals. Only the exterior vertices $`(tS-1,0),(tS,0)`$ have labels other than $2$, respectively $0,1$. Full triangles use all three colours and have sign positive for cyclic $012$ counterclockwise and negative for cyclic $102$. Interior binary edges cancel. Box charge equals entrances $01$ minus exits $10$ read counterclockwise on its perimeter. Count the exterior port. Require at most three ports per box, nonzero charge in every box with a full triangle, and one sign among nonzero charges in each half. Only the named box $X$ may have a triple with both signs. It can have a neutral pair instead, with no full triangles. No occupation or presence bit is given.

Decide whether the right signed total $d$ is positive. The left total is $1-d$. At any charged box the half bit (one on the right) XOR the negative-charge indicator gives the answer. The supplied version includes any full face and its box's port parity. The examples use $t=2$, the candidate at the exterior inlet, and a fixed detached pair giving the supply in a separate **pure** box of odd parity.

An output representation gives a finite [source-valid graph](../../../../../../CONTROL.md) with mutual proposals and an initial bit at every answer. A loop has both incidences. Every vertex with exactly one incidence other than the distinguished source is an answer, including on separate components. At a given answer $v$ at most one proposed word $w$ passes a flip test. Every answer must give the decision via

```math
a(v)\mathbin{\oplus}[\exists w\ C(v,w)] .
```

In particular one word may be shared across all corrections. The proof even permits different unique words at different answers. Let $e$ bound the number of **distinct answers** requiring correction per board. It suffices to bound that population on boards where $X$ really is mixed. We use correctness, including unambiguity, also on boards where $X$ is neutral.

Algorithms are deterministic, exact on the promise and may probe adaptively anywhere. Give them arbitrary finite widths, arbitrary computation on replies and advice fixed by size, and no randomness. These are worst-case budgets over both bit values and all promised cases.

| Budget | Observations |
|---|---|
| $u$ | One common setup, including choosing widths and any retained information |
| $q$ | After setup, checking source validity or checking one specified vertex's answer status and reading its initial bit |
| $r$ | Checking one proposed correction after setup, even with that answer's raw transcript available |

For instance at most four proposal pairs plus the bit decoder suffice to test an answer. For a per-output-bit probe budget multiply the proposal cost by twice the vertex width per pair. Width, graph, initial labels and word domains must be determined by the setup and the charged procedures. Every other input-dependent observation is charged where it is used. Endpoints are quantified over, with no charge for finding one.

For vertex-label probes and all sufficiently large allowed sides, with or without the supply,

```math
u+(e+1)q+r=\Omega(S).
```

Thus if $Q$ bounds each complete transcript including setup then $`(e+1)\max(1,Q)=\Omega(S)`$. In particular polynomial probe budgets in the coordinate width require exponentially many corrected answers, even with **one** correction word globally. This closes the [earlier square-root bound](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/cost.md#statement) and strengthens the accounting by keeping the common setup and the verifier outside the population factor.

There is also a [linear bound in individual description bits](printed.md) at infinitely many ordinary printed lengths, with the same separate budgets. It allows a full polynomial-time read. There is no lower bound here against unrestricted polynomial-time reductions.

## The table inequality

Use the [four seam groups](pool.md). They take $`S=\Theta(n)`$ and each label uses a bounded number of table record reads. For the next proof count these records, denoting the resulting budgets by the same letters. We will show

```math
n\lt u+8(e+1)q+2r+4 . \qquad (1)
```

The crucial change is to reserve just $n$ ordinary pairs in $Y$, the right neighbor of $X$. On a baseline all are cycles. If the sole missing outer row $i$ is changed into an exit from $X$, its record also specifies the starting index $s$ in $Y$. An inner permutation test can be placed on **any** subset $D$ containing $s$. Its reverse connector is stored at $s$, and a possible return from inner row $j$ is indexed by $j$ alone. The only changed records are the outer pair at $i$ and the three inner record types at indices in $D$. In particular the inlet does not reveal whether $X$ is occupied. See [the complete port and charge table](pool.md#outer-exit-and-inner-experiment).

Assume the reverse weak inequality to (1).

### Fixing the setup just once

Answer the setup on a baseline, with all top slots empty. For a first request fixing a new outer forward row give it an unused **positive** column. For a previously unassigned positive inverse column give it an unused row. Record the reciprocal information even when only one side was queried. Give only absent connectors, the fixed cycles and zero switches. There are enough positive columns since $`u\le n-4`$. The completed restrictions leave $`m\ge n-u`$ free rows and $m-1$ free ordinary columns. Any permutation from these rows onto those columns plus a missing symbol completes the control. The already matched pairs never change. Every allowed deletion below uses only a free ordinary column.

The empty top with a detached pair is auxiliary and violates coverage. Extend bounded computations arbitrarily on invalid inputs with the same probe limits, mapping invalid proposals to self. Where a partial response on an invalid input cannot be extended by any promised transcript, truncate that behavior arbitrarily. A failed setup on this transcript would also fail on a completed control with an unseen singleton in the top row, a promised input. This justifies fixing the actual setup replies. With no supply omit the top row insertion and use only legal inputs throughout.

### Removing the supply during replay

On any lower configuration consistent with setup, a source failure on the empty top would persist with a fresh top singleton of the required sign after at most $u+q$ observed positions. Hence the graph there is source-valid. Following the unique path out of the source proves existence of another endpoint. Use **any** raw answer on this auxiliary graph. Its status, name and initial bit are preserved when inserting any one or three slots of the indicated sign outside the observed positions. More than $2r+2$ positions remain.

The [empty-top lemma](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/cost.md#removing-the-top-slots-for-the-argument) gives precisely one accepting correction on empty if the raw bit differs from the lower decision, and none if it agrees. Briefly, a spurious acceptance or two acceptances survive on a fresh singleton. If a required acceptance is missing, each fresh singleton has a successful test reading its own slot. At most $r$ other positions are read by each test. Two positions exist whose tests miss one another, by counting unordered pairs. They have different words, since the same deterministic word on their union would have to replay two different transcripts. Both succeed with a third fresh slot added, violating uniqueness on a legal triple. The doubleton needs no promise. The [formal version](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/Budget.lean) uses only these deterministic replay and uniqueness conditions. Without the supply, correctness gives the same conclusion directly.

On every baseline control or deletion all raw answers on the empty top are **blue**. Otherwise a successful flip exists there. Freeze the answer and that flip together with setup. At cost at most $u+q+r$ they miss an outer switch and a top slot. Activating the switch and inserting the appropriate top singleton makes the decision red while preserving a corrected blue answer. This is impossible. For the unsupplied version only the switch is needed.

### Forcing an observation despite a single candidate address

For each free permutation control choose one raw answer on the empty top. We claim that its post-setup test must read the pair at the missing outer row $i$. Suppose it misses that pair. Choose $D$ to exclude every inner index where setup or this test read a forward, inverse or reverse-connector record. Then

```math
\lvert D\rvert\ge n-u-q,\qquad \lvert D\rvert-1\gt 2r .
```

Fix $`s\in D`$. [The placement property](pool.md#what-survives-an-arbitrary-transcript) preserves setup, answer status and raw blue label for **all** inner permutations, deletions and returns on this one placement. Its selection may depend on this chosen answer's observations. No other answer has to be preserved in this comparison.

With an inner control or deletion, $X$ is neutral, $Y$ has charge one and the lower bit is red. An inner return makes $X$ mixed with charge one, $Y$ neutral and the bit blue. The correction tests for this same answer on the empty top therefore have exactly one accepting word on each inner control and deletion, and none on a return. A successful word on a control must read the missing inner forward record, since the return changes just that record.

Use the [one-deletion exchange](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#exchange-among-several-controls). For each ordinary column and permutation compare the original permutation and the one swapping that column with the missing symbol. Deleting the column makes the same inner table in both. A surviving acceptance reads just its own missing row among these two distinguished rows, so only one can survive. For each control at most $r$ ordinary columns can be touched by the chosen acceptance via a forward or inverse read. The swap is bijective for fixed column, so counting both choices and cancelling the number of permutations gives

```math
2(\lvert D\rvert-1)\le (\lvert D\rvert-1)+2r .
```

This contradicts the choice of $D$. Thus the missing outer record really must be read. In particular $`q=0`$ already contradicts the assumption. The rest of the proof takes $`q\ge1`$.

### Forcing many answers to change together

Every empty-top baseline deletion has at most $e$ raw answers. Otherwise freeze $e+1$ of them, all blue. These cost at most $`u+(e+1)q\lt n`$. An unseen outer switch and an unseen top singleton give a legal red instance with one mixed triple at $X$. All $e+1$ surviving vertices must be corrected. Even one word flipping every one of them exceeds the answer budget.

Now take $h=2e+1$ successive ordinary columns in a fixed cyclic order on the free set. We have $`m-1\ge8(e+1)q\ge h`$. For each permutation and each start there are $h+1$ controls, obtained by swapping the missing symbol with one of the chosen columns or leaving it. Deleting the block yields the same table. A chosen test survives whenever its reads after setup touch no ordinary column of the block via either direction. Among the distinguished rows a surviving test reads only its own original missing row. Distinct survivors must therefore be distinct answers on the deletion, by deterministic replay. At most $e$ survive.

For fixed start and swap offset the swap permutes the controls. Count by the control where a test was chosen. At most $q$ ordinary columns are touched, so at most $hq$ starts are lost per offset. Counting every permutation, start and offset and cancelling the permutation count gives

```math
(h+1)(m-1)\le e(m-1)+(h+1)h q .
```

This contradicts $`m-1\ge8(e+1)q`$. The [earlier capacity count](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/Exchange.lean) and [price calculation](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/Budget.lean) apply with $m-1$ free ordinary columns. [The new formal steps](Neutral.lean) check the adaptive placement and the budget inequalities leading to these two exchanges. This proves (1).

Each record cost is at most a constant times the corresponding label budget after simulation. For arbitrary sufficiently large $S$ divisible by $36$, take $`L=S/36`$ tiles and $`n=\lfloor L/160\rfloor`$. The [router](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#from-graphs-to-labels) needs at most $142n+15$ tiles per side before rounding. Use $L$ itself, extending the peripheral legs to the walls with their old slot coordinates and the inlet to the new last column. The same separation of turns holds. This gives the claimed linear order without requiring the board size to be a power of two.

## One oracle for all uniform printers

The label statement has a consequence even with **short oracle circuits**. There is a single Boolean oracle defining a total unary bit problem with the following properties.

* At length $k$ the bit is represented by one of our grids of side $`\Theta(2^k)`$ with the fixed pure supply. The oracle label circuit and its printer have size and time polynomial in $k$. A polynomial-time oracle printer gives a source-valid oracle graph and a globally shared correction word when needed.
* For **every** uniform polynomial-time oracle representation of this bit by a graph and unambiguous corrections, at infinitely many lengths with a mixed triple the number of corrected answers is at least $`2^k/p(k)`$ for some polynomial $p$ depending on the representation. This includes printers with polynomial-size oracle circuits as outputs. No locality assumption on an oracle gate is needed.

Here is the argument, adapting [the earlier unary oracle construction](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#a-single-boolean-oracle). For $`k\ge2`$ take $n=2^k$ and the standard power-of-two tile capacity. Reserve a block of bits with prefix $1^k0$ followed by the fixed-width two coordinates and a one-bit colour selector. Use an injective two-bit code for three colours. Fill one complete board per block, taking unused coordinates and unrelated strings to zero. For smaller lengths use bit zero. A label needs two oracle gates, and the supplied data and header depend only on $k$. The [subset graph](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#two-ways-to-count-answers) before locality conversion uses polynomial-size oracle circuits to give proposals, initial votes and the test matching the single possible mixed triple to the minority port. This gives the first property at every completion by legal boards.

Enumerate polynomially clocked uniform procedures for setup and evaluation, repeating each infinitely often. For a fixed procedure take $P(k)\ge1$ polynomial bounding the number of table probes simulating **each** charged transcript on the block, using the constant label simulation. Include all width, output length and evaluation clocks, so the length of every oracle query is polynomially bounded too. At its stage choose a sufficiently large fresh $k$ whose block is beyond every previously fixed length. Fix the other reachable blocks to valid defaults if still unset. Fix unrelated bits to zero. The only variable answers now come from the selected block.

Use $`e=\lfloor 2^k/(32P(k))\rfloor`$. Then $`3P(k)+8(e+1)P(k)+4\lt2^k`$ for sufficiently large $k$. By (1) some legal choice for this block either defeats correctness or exceeds $e$ corrected answers on an actually mixed input. Fix such a board. Freeze entire blocks through the clock's maximum query length and the selected block, so later choices preserve **all** runs on this length, including every graph vertex and proposed word. Fill skipped blocks by defaults. A representation correct for the final oracle cannot have failed on any of its stages. Its repeated stages therefore give the asserted population bound. Here uniformity excludes oracle-dependent advice. Ordinary circuits with their complete wiring available are addressed separately in [the printed model](printed.md).

## Why the assumptions matter

* There is still only **one successful global word** in the [shared construction](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#two-ways-to-count-answers), when a mixed triple exists. It is the sorted triple of actual positions at $X$. Subset copies label every answer by a named port and use that word exactly on minority votes. The lower bound concerns how many answers need it. It neither forces many words nor assumes that a conversion kept any original triangle or copy.
* With a truthful occupation flag, if $X$ is occupied expose its ports directly and use subset copies elsewhere. At most one answer now needs correction. If it is empty no group is mixed. Exposing a neutral pair as answers without the flag creates opposite votes. The inner family is what defeats trying to infer occupation cheaply from a separate entrance or connector.
* With a guaranteed mixed triple, or with a known positive count in the supplied box including three, a unique sorted list already gives a [single-answer representation](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/inlet.md#what-the-unique-witness-does-and-does-not-pay-for). The separate pure supply in this proof must admit both one and three. A fixed southwest colour independent of the decision is compatible with the construction. If the literal colour of the supplied face is promised to **equal** the decision, one read suffices.
* With the supply, a full $4S$ perimeter scan gives the bit from the net charge and a constant graph with a correct label. This matches the linear order at bounded $e$. Side polynomial in the description length permits this scan. On a succinct board the side may be exponential in the coordinate width. The label-access lower bound places no restriction on inspecting the wiring of a short circuit and makes no assertion that every hard table has a short description.
