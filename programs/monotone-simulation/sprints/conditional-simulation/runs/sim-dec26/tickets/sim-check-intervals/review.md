# One shared negation per level selects unequal weight intervals

**Confirmed** for [the historical statement, lines 7–9](https://github.com/amcnamara/research-complexity/blob/14590c8342504b7ee1ac2ccf5f7bdab340196f1c/programs/monotone-simulation/STRATEGY.md#L7-L9) under the stated assumptions. This review of `partition` is linked to `sim-band-profile` and covers only the pinned file. The new BAND work is outside the verdict. Before the freeze I knew the general ideas of inversion complexity and threshold circuits and had no exposure to this proof or its verdict. The review record preserves the test, source revision and digest.

For $`n\ge 1`$, take any partition with $`1=a_0\lt a_1\lt\cdots\lt a_K=n+1`$. Each monotone $`H_i`$ of size $`s_i`$ uses the same original inputs and agrees with the increasing Boolean target $f$ throughout weights $`[a_i,a_{i+1})`$. Assume $`f(0^n)=0`$. One exact nonuniform circuit on the entire cube has the following bounds, with unrestricted depth, binary AND and OR, unary NOT, free constants, wires and fan-out, and every gate counted once.

```math
\text{size}\ \le\ \sum_{i=0}^{K-1}s_i+n(n+1)+5K-4,\qquad
\#\mathrm{NOT}\ \le\ \lceil\log_2 K\rceil .
```

Since $`K\le n`$, the overhead is at most $`n^2+6n-4`$ for every partition. This verifies the cost of combining supplied witnesses. The next question is whether the target admits a partition with sufficiently few intervals and polynomial total witness size at a fixed exponent. This check supplies no such family or uniform procedure.

## Independent construction

Treat all interval answers as free data bits $`d_i`$ until the last step. At positive weight $`w=|x|`$, let $r$ be the interval index, starting at zero. At zero set $`r=0`$ and disable the output with $`L=[w\ge1]`$. For every internal cut $`0\lt j\lt K`$ the wire $`[r\ge j]=[w\ge a_j]`$ works even at zero.

Compute all thresholds once. Start with $`T_0=1`$ and higher entries zero. On input bit number $t$, update $`j=t,t-1,\ldots,1`$ by $`T_j\gets T_j\lor(x_t\land T_{j-1})`$. The new entry tests whether the first $t$ bits contain at least $j$ ones. Either the previous prefix already met the threshold or the new bit supplies the last unit. The circuit uses $`2\sum_{t=1}^n t=n(n+1)`$ binary gates.

**Decode the rank.** For $`K=1`$ the only mask is $L$. Otherwise put $`m=\lfloor K/2\rfloor`$ and $`q=\lceil K/2\rceil`$. Recursively build the $q$ parent masks $`P_j=L\land[\lfloor r/2\rfloor=j]`$ using the even cuts. Each full pair first emits its right child. All full pairs then share the same NOT.

```math
R_j=P_j\land[r\ge 2j+1],\qquad
Z=\neg\bigvee_{0\le j\lt m} R_j,\qquad
M_{2j}=P_j\land Z,\quad M_{2j+1}=R_j .
```

Indeed $`R_j`$ is high exactly on live rank $`2j+1`$. Only the active parent can contribute, so on that parent $Z$ tests the low bit for zero. When $K$ is odd, carry $`M_{2m}=P_m`$ unchanged. It covers the last singleton and costs no gate. When $L$ is false every parent and child is false. This proves the mask invariant through every level, including all truncated levels. On live inputs the successive NOT outputs encode the complemented digits of $r$ from most to least significant.

There are $m$ right ANDs, $`m-1`$ ORs, one NOT and $m$ left ANDs. With $`q+m=K`$ the total mask cost is $`3(q-1)+3m=3(K-1)`$. If $`K\le 2^h`$ and $`K\ge2`$, then $`q\le2^{h-1}`$, so the recursion uses at most $h$ NOTs. Take the least such $h$. Computing $`\bigvee_i(M_i\land d_i)`$ adds $`2K-1`$ binary gates. Connect each $`d_i`$ to one copy of $`H_i`$. Exactly one correct answer is exposed at positive weight and no answer at zero, independently of all off-interval behavior. The construction uses monotonicity of the supplied circuits for the NOT count. It never needs monotonicity of $f$ itself.

## Adverse checks and limits

* **Zero.** With one input and one band, $`f(x)=x`$ permits $`H_0=1`$. Omitting $L$ gives a wrong output at zero. Charging a separate negation for zero would already miss the budget here.
* **Inactive tests.** On four singleton bands take $`f=[w\ge1]`$ and every answer constant one. At weight three, the upper pair is active with its left child required. If the shared NOT sees the raw comparison $`[w\ge2]`$ from the inactive lower pair, it disables that left child. Gating the right tests before the OR prevents this failure.
* **Selector cost.** For any circuit with $p$ NOTs, their input bits in topological order form a nondecreasing lexicographic code along an increasing input chain. At the first changed bit, earlier NOT outputs are fixed, so the change can only be upward. With equal codes every wire is nondecreasing. A drop of any retained output thus forces a strict code increase. Along the chain that turns on input bits in order, the mask vector drops in one coordinate at each of the $`K-1`$ internal boundaries. Thus $`K\le2^p`$ for explicit masks.
* The same bound holds for **one output with independent data**. At the start of band $i$, set exactly the data bits through index $i$ high. Move up to the next band's first weight keeping data fixed. The selected bit falls from one to zero. Raise the next data bit and repeat. This gives $`K-1`$ drops on one increasing chain. After substituting the particular witnesses, that chain need not be available. For instance, the increasing OR target itself needs no NOTs for any partition. No lower bound on a redesigned circuit for $f$ follows.

## Evidence and attribution

[Interval.lean](Interval.lean) uses a store of available Boolean predicates and rules for single gates and sequencing. A rule adds only the output of the charged gate. Equal predicates can reuse a wire. `Interval.select` proves the selector cost. `Interval.intervals` starts with only constants and input wires, composes the supplied circuits, builds all thresholds, locates the rank and proves the full bound for any $h$ with $`K\le 2^h`$. Instantiate its domain with the Boolean cube and its bit predicates with coordinate projections. `Interval.dropBound` proves the chain bound given the successive drops. The two chain instantiations above and the identification of the least $h$ are by hand. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all three declarations.

[replay.py](replay.py) builds a separate gate list, checks arity, wire order, gate totals and NOT counts, and evaluates packed truth tables against a direct boundary lookup. All 511 partitions for $`1\le n\le9`$ passed on 8,062,156 joint assignments of the original bits and all independent data bits. Checks include each mask and complemented digit, nonpowers of two such as three and five, and weight zero with every answer high. The executable and Lean development are separate checks. Replay from the repository root with the pinned Lean toolchain.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-intervals
python3 -B "$dir/replay.py"
(cd lean && lean "../$dir/Interval.lean")
```

The pinned proof also works directly. [Fischer, Frankfurt lectures, April 1996 revision, Theorem 4.5, p. 21](https://cpsc.yale.edu/sites/default/files/files/tr1104.pdf) gives polynomial simultaneous inversion on $`K-1`$ arbitrary inputs with this NOT budget. Feed it the internal thresholds $`T_{a_1},\ldots,T_{a_{K-1}}`$, skipping inversion at $`K=1`$. Then $`T_{a_i}\land\neg T_{a_{i+1}}`$ selects precisely band $i$. The last upper mask is constant one, and all lower masks vanish at zero. The chain comparison is the lower-bound direction of [Markov's theorem](https://doi.org/10.1145/320941.320945), also given in Fischer's Theorem 4.1. Neither theorem is needed by the independent construction.

[Kardeş v1, 30 November 2026, section 5, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) already combines bounded-width blocks by shared inversion. Its local circuits vanish below the block. Here the lower masks allow unconstrained answers there. The [central interval comparison](https://github.com/amcnamara/research-complexity/blob/14590c8342504b7ee1ac2ccf5f7bdab340196f1c/metrics/2026-12-25-circuits/central-bands.md) uses both masks. Its [earlier review](https://github.com/amcnamara/research-complexity/blob/6daf13496888901b8adc74453c460763d0e28755/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check/review.md) builds a complementary count by appending wires. The present check directly splits pairs for arbitrary boundaries.

**Priority remains open.** The scoped and semantic searches and citation checks used partial coverage, including arXiv metadata through 25 December 2026, S2AG CS of 10 November and July Crossref matches. Some older vectors were stale and the Kardeş preprint had no resolved S2AG identifier. The review makes no novelty claim.
