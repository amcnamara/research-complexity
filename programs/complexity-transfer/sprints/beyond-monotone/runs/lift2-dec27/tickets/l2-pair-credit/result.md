# What two circuits can share at a fixed size cap

**HOST · compare · candidate deduction.** Yes, the earlier [mixed comparison](https://github.com/amcnamara/research-complexity/blob/405f76f37e1019129044825247b9306123d0d5e4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md) can be composed to give both outputs with $`k+1`$ NOTs and $`O((s+P)(1+k)^2)`$ physical gates. This needs an additional argument. The classical inversion formula already gives the NOT count. The strongest general size construction located in the [external sources](sources.md) spends the full input inversion budget, which can exceed the allowance here. I found no explicit external theorem giving the requested size throughout this range. Priority is open.

**Decision for reuse.** Use the construction when there is room for the stated copying costs. The [two-stream construction](https://github.com/amcnamara/research-complexity/blob/376173076427d400927457c27e42f0d2fa67efbf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/comparison.md) in this run also gives this conclusion for arbitrary circuits. Its shifted comparison at one above the sum recovers the first transcript and obtains the second by subtraction and replay. In [our calculation](compose.md) the terminal inner comparison at the exact sum simultaneously replays the second circuit. Both use a prefix of reliable complementary wires to produce the next supply. This is overlapping candidate evidence, without an independent CHECK verdict.

## Exact budget

Fix any allowed four-regular family once, with any of its labellings and the same singleton charge across all budgets. There are $v$ vertices and $P=16v$ Boolean ports. For every pair of deterministic circuits of total physical size $s$ on those same ports, each using at most $`k\le\lceil\log_2 P\rceil`$ unary NOTs, a single circuit returns both bits on **every** input. The size including all binary AND, OR and unary NOT gates, even at inputs, is bounded by

```math
 80(s+P)(k+1)^2.
```

Inputs, constants, wires, fan-out and depth are free. There is no randomness or advice about the input. Gate copies in distinct traversals are charged separately, fan-out within each traversal is shared. Each cone has at most $s$ binary gates even with overlap. See [equation (1)](compose.md#statement-with-a-physical-price) for the asymmetric price. Since $`2^{P-1}\ge P`$ by induction, $`k+1\le P`$ as used in the estimate. For $`k\le1`$ simply retain the original gates, since $`2k\le k+1`$. The proof also applies to any other common Boolean input cube of the specified dimension.

For comparison, [joint blocking, equation (4)](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md) with two streams and one block has the right NOT count and size $`O(2^k s+4^k)`$. At $`k=\log_2 P-1`$ for a power of two this estimate becomes $`O(Ps+P^2)`$. The [mixed result, equation (1)](https://github.com/amcnamara/research-complexity/blob/405f76f37e1019129044825247b9306123d0d5e4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md) is cheaper when one side already supplies its monotone cuts and decisions. Its statement gives no cheap such list for an arbitrary second circuit. The step that removes this hypothesis is to query a cut through a fresh traversal of the second circuit at a threshold computed from earlier outer wires. All later wrong supplies are masked after the first forcing pair. The final equality case certifies both sets of supplies.

## Adverse tests

**Count and tightness.** Write $`N=2^k`$ and $`b(m)=\lceil\log_2(m+1)\rceil`$. Count each increasing-chain step with at least one falling output once. By [Fischer's system formula](sources.md#systems-and-size), each individual output has at most $`N-1`$ such drops. Their union has size at most $`\min(P,2N-2)`$. Thus the pair needs at most $`\min(b(P),k+1)`$ NOTs, without any accompanying size estimate.

When $`1\le k`$ and $`N\le P`$, use parity on the first $N$ ports and its complement as the two outputs. Along the chain flipping those bits one by one, they drop on alternating steps. Each has exactly $`N/2`$ maximum drops, since the weight is nondecreasing from zero to at most $N$ and distinct drops of one polarity must be separated by a rise. Together they drop on all $N$ steps. The individual inversion counts are $`b(N/2)=k`$ and the joint count is $`b(N)=k+1`$. These examples also have small individual circuits. Make the weight thresholds by a monotone prefix count, then express each accepted weight $`j\lt N`$ by $`[w\ge j]\land\neg[w\ge j+1]`$. Include $`[w\ge N]`$ if accepted. Each output inverts just $`N/2`$ thresholds with one inverter on that many wires. This costs $`O(N^2)`$ gates including the threshold table and inverter. This test concerns arbitrary functions on the ports. It asserts no lower bound for the separator promise.

**Just below the logarithm.** At $`P=2^m`$ and $`k=m-1`$, the pair allowance is $m$ but inverting all inputs needs $`m+1`$ NOTs. The parity test with $`N=P/2`$ actually needs $m$. For $`2^m\lt P\lt 2^{m+1}`$, at $`k=\lceil\log_2 P\rceil-1=m`$ full inversion fits exactly. The first smaller budget $`k=m-1`$ again misses by one. In general full inversion fits precisely when $`P\le 2^{k+1}-1`$. This is an obstruction to using that construction, with no lower bound on the size of a different implementation.

**Literal cap.** For $`s\le P^8`$, the new general estimate is $`O(P^8\log^2 P)`$, hence at most $`P^{8+\delta}`$ eventually for each fixed $`\delta\gt0`$. At $`s=P^8`$ even the full input method's $`2s+O(P\log P)`$ estimate does not certify the original cap. The direct comparison does certify $`P^8`$ whenever

```math
 80(s+P)(k+1)^2+1\le P^8.
```

The spare gate permits a final AND or OR if needed. For example $`s\le P^8/(160(k+1)^2)`$ suffices eventually, as does any fixed exponent saving $`s\le P^{8-\delta}`$. If there is little slack, test the cone sizes in (1) or the actual circuit. No impossibility follows from an upper estimate exceeding the cap. The remaining question for literal reuse is whether the two **given** computations and their combination fit after accounting for all copies. This alone constructs no new separator and proves no growing NOT saving for the full promise.

## Verification

The proof of the circuit simulation is by hand. [Price.lean](Price.lean) proves the first-forcing-pair comparison and complementary supplies at equality assuming correct boundary information while earlier pairs are opposite. It also verifies the displayed factor 80 from (1). Both `#print axioms` lists are `[propext, Classical.choice, Quot.sound]`. It leaves the realization of the prefix conditions by gates, the inner arithmetic, the search, the translation of physical counts to (1) and the source comparison outside Lean.

[check.py](check.py) uses packed truth tables to test literal binary gates, including both adder rails and possible corruptions of later producer bits. For $`k=1,\ldots,5`$ it tests 74,896 triples of transcripts and targets, including targets zero and $`2^{k+1}-1`$, plus 1,364 complete searches with exact replay of every supply. It also checks the numerical cap example for powers of two with exponents 4 through 30. The tested circuit templates realize all transcript pairs but only particular dependencies on wrong supplies. These are finite diagnostics.

Replay from the checkout root with Lean 4.19.0 and the local Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-pair-credit
python3 -B "$ticket/check.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/Price.lean"
)
```
