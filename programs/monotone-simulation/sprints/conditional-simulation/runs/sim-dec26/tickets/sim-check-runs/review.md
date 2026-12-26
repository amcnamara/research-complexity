# Counting answer drops before adding the seed ranks

**Confirmed for the assigned statement.** The compressed NOT inputs encode the exact number of drops into or before the current row. The NOT count is optimal on the suffix interface. Under the stated ordinary K3 hypothesis and with the supplied native HALF-CLIQUE circuit, the sum uses $`\lceil\log(M+Bu)\rceil`$ NOTs at the claimed size. In particular $`M+Bu\le 2^q`$ suffices to keep the given graph budget. This leaves open whether one fixed polynomial degree suffices for a growing saving on the graph family.

## Review boundary

I checked [BAND, equations (7)–(11)](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/glue.md) as specialized to the full cube in the [hour two report, equation (1) and its derivation](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-115218-hour-02.md#supervisor-test-using-the-occupied-runs). The original block argument uses positive weights and a zero convention. Here the only block contains **every** input. Its flag is constant one. The construction omits the weight bank and clipping, and the circuit may output one at zero. The verdict covers this specialization, the suffix lower bound and the stated K3 application only. It gives evidence for [partition](../../../../../../OBLIGATIONS.md) and a conditional application to the family.

The [frozen test, exposure and automatic manifest](../../results/sim-check-runs.json) record substantial prior exposure through six earlier reviews, including the rank addition, seed and sorting arguments. I froze the sparse-list, missing-address, raw-input and cost tests before disclosure. I derived the score identity and decoder and wrote the first two Lean checks and the gate replay before seeing the assigned proof. I added the carry proof after comparing the two constructions.

I verified all 11 automatic entries, including the [parent result](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/results/sim-band-local.json), at `f06690c3066698cd0bfc0a2a250d3b5961efda41`. I also read these two files with `git show` at that revision and checked their SHA-256 digests separately. They lie outside the automatic manifest.

| Supplemental file | SHA-256 |
|---|---|
| [2026-12-26-115218-hour-02.md](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-115218-hour-02.md) | `b7d2ab8f985fa3433c7b4bf25edf190f66b0cb02a5c8ebece44e9e90d507fc1c` |
| [run_slack.py](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/run_slack.py) | `c85228332350e7e5cd92c0e5d2be40085c4407d1823361eae8b6f5b4623f823d` |

## One cut for each query

Use exact nonuniform DAGs of unrestricted depth. Each binary AND or OR and each unary NOT, including an input negation, costs one. Constants, wires and fan-out are free. A positive construction uses zero NOTs. Logs are binary.

Fix an order of the $q$ NOTs consistent with the DAG of size $S$. Place their inputs in that order in a word $h$, most significant first. Write the distinct attained pairs as strictly increasing integers $`z_i=2h_i+f_i`$, starting at index zero. Include the pair from the all-zero input, even when another input gives the same pair. Count this pair once. Let $`t_0=0`$ and

```math
t_{i+1}=t_i+[f_i\gt f_{i+1}],\qquad
M=1+t_{\mathrm{last}},\qquad p=\lceil\log M\rceil .
```

A drop crosses a boundary between distinct words, since within one word zero comes first. Thus $`1\le M\le\#\{h_i\}\le 2^q`$. For $`v_i=2t_i+f_i`$, inspecting the four adjacent answer patterns gives

```math
v_{i+1}-v_i=[f_i\ne f_{i+1}].
```

For any integer cutoff $s$, hardwire the first $`z_i`$ with $`v_i\ge s`$ as $`b_s`$, or use the sentinel $`2^{q+1}`$ if none exists. Then $`[v_i\ge s]=[z_i\ge b_s]`$ on every input. This works with gaps, missing answers and either initial or terminal bit. In BAND's even and odd convention, a nonempty positive even query first holds at the zero after a drop. A nonempty odd query first holds at a one. The initial score can already be one.

### Reading a variable cutoff

Supply an enable bit for a real address and the complements of its $`q+1`$ bits. Call the high $q$ complemented bits $`c_1,\ldots,c_q`$ and the low complement $`c_*`$. Retain the $`S-q`$ binary gates once. Replace each NOT output at all its uses by $`c_j`$. Let $`u_j`$ be its incoming wire in this altered evaluation and $g$ the altered answer. Start with $`y=g\lor c_*`$. For $`j=q,\ldots,1`$ update

```math
y\ \gets\ (u_j\land c_j)\lor((u_j\lor c_j)\land y).
```

AND the result with enable. At the first mismatch of the true incoming word with the address, all earlier replacements were correct. Here $`u_j=c_j`$ is the sign of the strict comparison and overwrites any later computation. Each earlier position passes that result through. If there is no mismatch, $`g=f`$ and the low bit decides. The sentinel has enable zero. This gives a positive test at cost $`S-q+4q+2=S+3q+2`$ beyond the control wires. The comparison works pointwise even when the address depends on the input.

### Recovering the prescribed transcript

Use $`P=2^p`$ leaves in order, starting with the root flag one. With $l$ bits left, a node for the interval $`[A,A+2^l)`$ asks the query with cutoff $`s=2(A+2^{l-1})`$. A leaf asks $`s=2A+1`$. Each control column at a level is just the OR of flags whose preselected table entry has that column high. Use zero for an empty OR. The sentinel can use all-zero controls. Only one test circuit is built at that level.

Inductively exactly one flag is high and its interval contains the current $t$. The test returns $`[t\ge A+2^{l-1}]`$, the next bit of $t$. Feed this wire to one NOT. Split every flag by AND with the bit for the right child and with its complement for the left. This proves the invariant for the next level and fixes the **input** of each NOT, high bit first. The leaf has $`A=t`$, so the last query gives $f$. Empty right children never become active. With $`M=1`$ the root is a leaf, including when $`q=0`$.

There are $`2P-1`$ entries over all levels. Charge at most one binary OR per contributing flag in each column, two ANDs per internal node, and the $p$ NOTs. The size bound is

```math
\begin{aligned}
C &\le (p+1)(S+3q+2)+(2P-1)(q+2)+2(P-1)+p\\[0pt]
  &\le (p+1)(S+3q+2)+4M(q+3)+p .
\end{aligned}
```

Here $`P\le 2M`$. Only the selected addresses are advice. All nodes at a depth share the source copy, and each table entry belongs to one depth.

### What forces the lower bound

The suffix columns and constants are nondecreasing on the list. In any decoder process gates in order and maintain the integer $r$ of the NOT inputs so far, initially zero. On adjacent rows it is nondecreasing. Where adjacent ranks agree, every available wire is nondecreasing across that step. AND and OR preserve this. At a NOT with input $x$ replace $r$ by $`2r+x`$. A strict increase persists, an old tie preserves order, and a new tie forces equality of $x$, hence equality of its complement. This proves both invariants.

Every answer drop strictly increases the final rank. At the last row $`M-1\le r\lt 2^k`$ for a decoder with $k$ NOTs, so $`k\ge p`$. Conversely all the queries above are suffixes. On this interface one may OR the flags gated by the corresponding suffix columns at each depth and use the same splits. This attains $p$.

For example $`x_1\lor(x_2\land\neg x_2)`$ realizes all four pairs for one NOT. Its suffix decoder needs one NOT and the raw function is the wire $`x_1`$. No order on the original inputs realizing successive rows was used.

## The K3 application

Use [Kardeş v1, Section 3, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$, fixed admissible seeds and the entire length $n$. Define

```math
\begin{aligned}
L&=\log n,\qquad w=\lfloor\sqrt{n/8}\rfloor,\qquad Q=\binom w2,\\[0pt]
m&=\min\{\text{prime }v\mid v\ge L^2(\log L)^3\},\qquad
j=\lfloor\log(Q/m)\rfloor,\qquad B=2(2^j-1),\\[0pt]
\tau&=\log\log m,\qquad a=\lfloor\alpha L/\tau\rfloor,\qquad D=a+1,\qquad
u=\lceil m/D\rceil-1=\lfloor(m-1)/D\rfloor .
\end{aligned}
```

Fix $`\alpha\gt0`$. All claims below hold for sufficiently large $n$. The two recursive branches have $B$ seed occurrences together, since each branch has $`2^j-1`$ by the binary recursion with a fresh seed at each node. The third root vote is HALF-CLIQUE on all $Q$ labelled edges, with threshold $`\lceil w/2\rceil`$. Leave $`n-Bm-Q`$ positions ignored. Assume ordinary size $`C(F_n)\le n^A`$ eventually for a single fixed $A$. At the matched length take the given graph DAG of size $S$ with $q$ NOTs and $`2^q=O(n)`$. Use its $M,t,p$ from above.

### What is supplied by the seeds

A [seed](https://arxiv.org/pdf/2612.00464v1#page=6) is increasing, rejects zero and has a yes subset of size at most $`k=\Theta(\sqrt m)`$ on each yes input, by taking the certifying polynomial's image. It accepts all ones eventually. Its ordinary size is $`m^{O_A(1)}`$ for the **specified** parameters. Here is the needed [auxiliary-length argument](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md).

Verify the polynomial, the number of distinct images and their presence in a proposed mask, using polynomially many ordinary gates in $m$. Build a multipartite graph of compatible local assignments with parts for gate constraints, mask and witness bits, the output-one constraint and a singleton anchor. The edges from the anchor to high mask choices are the corresponding data bits. Thus a clique meeting all parts certifies an accepted mask contained in the data, equivalent by monotonicity to seed acceptance. For $b$ parts on $V$ vertices, adjoin a clique of $V$ vertices joined to all old vertices and add $`2b`$ isolates. The new threshold at $`v=2(V+b)`$ is $`V+b`$, exactly testing the old $b$-clique. Here $v$ grows with $m$ and is polynomial in it. Set the other two root votes of $`F_{8v^2}`$ to opposite endpoints by constants. The all-length premise now pays $`(8v^2)^A`$ for this graph restriction. Only the endpoint property is needed of the seeds at the auxiliary length.

Use [the simultaneous positive interval bound, (1)](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md), with [its earlier independent check](https://github.com/amcnamara/research-complexity/blob/fe6688bebaf823a245d48492a5da273d60beb975/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-masks/review.md). For interval endpoint difference $a$ it supplies all starts together, exact inside, zero below and one above. The per-seed cost is at most

```math
m^{O_A(1)}\sum_{i=0}^{\min(a,J)}\binom Ji,\qquad
J=\lceil\mathrm e(k+1)\ln(2m)\rceil .
```

Writing $`\lambda=\log m`$, Bertrand's postulate gives $`m=\Theta(L^2\lambda^3)`$ and $`\lambda=\Theta(\log L)`$. Thus $`J=\Theta(L\lambda^{5/2})`$ and eventually $`1\le a\le J/2`$. The binary log of the sum is at most

```math
\log(a+1)+a\log(\mathrm eJ/a)
=\log(a+1)+a\left(\tfrac52\tau+\log\tau+O_\alpha(1)\right)
=(5\alpha/2+o(1))L .
```

Since $`B\le 2Q/m`$ and $m$ is polylogarithmic, all tables plus $`O(Bm^2)`$ gates for positive weight thresholds by prefix counting cost at most $`n^{1+5\alpha/2+o(1)}`$.

For one seed of weight $z$ and answer $y$ take $`s=\lfloor(\max(1,z)-1)/D\rfloor`$. Its even cuts $`E_i=[s\ge i]`$ for $`1\le i\le u`$ test $`z\ge iD+1`$. Its odd cuts $`O_i=[2s+y\ge2i+1]`$ for $`0\le i\le u`$ are the clipped answers for $`[iD+1,(i+1)D]`$ truncated at $m$. This includes zero since $`y=0`$ there. The last interval is nonempty even when $D$ divides $m$.

As in [ROOT's aggregate](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/result.md), sort the $`R=Bu`$ even cuts together, descending, padded with zeros to a power of two when nonempty. The first $R$ outputs are $`U_i=[r\ge i]`$ where $r$ is the sum of the seed ranks. Put $`U_0=1`$. Save every comparator input. [Batcher's odd-even mergesort](https://doi.org/10.1145/1468075.1468121) uses OR and AND for maximum and minimum and costs $`O((R+1)\log^2(R+2))`$. In a merge, the two recursively merged subsequences differ in their numbers of ones by zero, one or two, with the odd subsequence larger or equal. Interleaving leaves at most one adjacent inversion at an even position, fixed by the final layer. This gives logarithmically many linear layers per merge.

### Why padding the run count is unnecessary

Set $`d=\lceil\log(M+R)\rceil`$. We have exactly the two range guarantees

```math
p\le d,\qquad 0\le r+t\le R+M-1\lt 2^d .
```

For example $`M=6`$ and $`R=2`$ fit in three bits, while replacing $M$ by eight would suggest four. Even an altered graph word with $p$ bits fits in a $d$-bit operand. Its **sum** with $r$ may be larger. All comparisons below test integer overflow, including multiple units above the top position.

Here is an independent implementation of [the splice](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md) at the required price. It uses fresh carry rows for each threshold. Fix $`0\le\ell\lt 2^d`$ with the complementary address $`W=2^d-1-\ell`$ supplied. For unary cuts of $`0\le c\le N`$, two $d$-bit words $W,H$ and a fixed $`0\le i\lt 2^d`$, compute

```math
[c+W+H+i\ge2^d].
```

Process columns from low to high. For a bit $b$ add it to the current unary value by replacing each positive-index cut $`A_k`$ with $`A_k\lor(b\land A_{k-1})`$, extending by one position with out-of-range cuts zero and $`A_0=1`$. Do this for the current bits of $W$ and $H$. Prepend one to the row when the fixed offset bit is one. Retain the even-indexed entries, which divides the integer by two rounding down. After $d$ columns the first positive cut tests exactly the displayed inequality. For $`d=0`$ use that cut directly. Each step costs at most $`4N+6`$ gates and leaves capacity at most $`\lfloor(N+3)/2\rfloor`$. Induction gives at most $`8N+18d`$ gates.

In a copy of the compressed graph keep its binary gates, replacing each NOT at position $k$ in descending order, low bit numbered zero. Write $`H_{\gt k}`$ for the already available incoming bits at their true place values, filling lower positions by zeros. Use the positive replacement

```math
z_k=[r+H_{\gt k}+2^k\gt\ell]
   =[r+W+(H_{\gt k}+2^k)\ge 2^d].
```

The parenthesized word consists of the higher bits, one, and trailing zeros, padded above to $d$ bits. The unary input is $U$. No current or future graph bit is needed to generate this wire. Let $H$ be the complete altered incoming word. Consider the earliest replacement unequal to the complement of the incoming bit. Until then the prefix and that incoming bit are truthful.

* If bit and replacement are both one, both $`r+t`$ and $`r+H`$ are at least $`r+H_{\gt k}+2^k\gt\ell`$.
* If they are both zero, both sums are at most $`r+H_{\gt k}+2^k-1\lt\ell`$.

This explains the overriding majority in the pinned argument. It also permits omitting that fold in this pass. Both sums have the same comparison with the cutoff, even if later flags cease to be one-hot. At true equality no wrong replacement can occur and the copied graph gives the correct answer. Prepending one to $U$ supplies the cuts of $`r+1`$. The next overflow test directly computes

```math
[r+1+W+H\ge 2^d]=[r+t\ge\ell].
```

Recover $`r+t`$ high bit first. In each of $d$ calls choose the trial cutoff given by the known prefix, one, and zeros. The comparison returns the next bit. A single NOT on it supplies its complement for all later addresses. All unspecified address bits are constants. A final pass uses the complemented true sum. Thus $`H=t`$ and the graph output is exact. For each $`1\le i\le R`$ compute, with unary value and capacity both zero,

```math
[W+H+i\ge 2^d]=[i\gt r]=\neg U_i .
```

Every offset fits since $`R\lt 2^d`$. Padded sort outputs have known complements. Traverse comparators backwards. Given the complements of $`x\lor y`$ and $`x\land y`$ and the saved operands, obtain

```math
\neg x=\neg(x\lor y)\lor(y\land\neg(x\land y))
```

and symmetrically for $y$. This uses only positive gates. With $`E_{u+1}=0`$, each seed answer equals $`\bigvee_{i=0}^u(O_i\land\neg E_{i+1})`$. Smaller indices are masked, larger indices have zero odd cut and the true index gives the answer. Evaluate both branches and the final majority once. These answers are downstream of every replacement.

### Total price

Here $`p\le q=O(L)`$, $`M\le 2^q=O(n)`$, $`R\le Bm\le2Q=O(n)`$ and $`d=O(L)`$. The compressed graph costs $`C=O((S+1)L+nL)`$. Beyond the seed tables and weight counts, the full cost is at most

```math
\begin{aligned}
 &(d+1)\big(C+p(8R+18d)\big)+d\big(8(R+1)+18d\big)+18Rd+d\\[0pt]
 &\qquad {}+O\big((R+1)\log^2(R+2)+B\big).
\end{aligned}
```

The first term pays for all graph copies and their replacements. The next three pay for the weak comparisons, the final complementary cuts and the NOTs. The last pays for sorting in both directions, $`B(u+1)=R+B`$ local slots and the majority gates. Thus the total size at the given lengths is

```math
O\big((S+1)L^2+nL^2\big)+n^{1+5\alpha/2+o(1)}
\quad\text{with at most}\quad \lceil\log(M+Bu)\rceil\ \text{NOTs}.
```

This requires the ordinary hypothesis at the auxiliary lengths even if the supplied graph circuits exist only at selected lengths. The bound is sufficient. It imposes no necessary run count on other implementations of the same graph function.

## Verification

Run from the repository root with the pinned Lean toolchain.

```sh
set -e
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs
python3 -B "$dir/replay.py"
(
  cd lean
  for file in Chain Read Carry
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$dir/$file.lean"
  done
)
```

* [Chain.lean](Chain.lean) verifies the adjacent identity, the single cut including the empty sentinel, and the lower bound for arbitrary DAGs on suffix columns.
* [Read.lean](Read.lean) verifies an addressed probe for any causal source, selection with one active flag, the exact transcript induction and the geometric table bound. The arithmetic on table entries denotes prewired bits.
* [Carry.lean](Carry.lean) verifies a unary update, the overflow recurrence and its gate envelope, the first-error argument for arbitrary causal evaluation, the range implication, the weak comparison and the complementary cuts at equality.

Lean 4.19.0 passed all three files at trust zero. The 14 printed axiom reports list only `propext`, `Quot.sound` and where needed `Classical.choice`. The reduction of DAG evaluation to a function of prior replacements, physical wiring and total price, the seed estimate and the K3 composition as a whole remain hand arguments.

[Independent gate replay](replay.py) constructs a source for every nonempty subset of possible pairs through $`q=3`$. The input interpreted in binary selects a row, saturating at the last. For each successive code bit OR over rows up to the selected one that have this bit high. Require the earlier NOT outputs for the zero positions in each candidate prefix. Any smaller prefix is blocked at its first difference, and among equal prefixes a high bit can only occur if the selected bit is high. This realizes every list on a full cube, with nested replacements available for the stress test.

All 65,808 sources, 725,944 signed evaluations and 6,197,756 individual query evaluations passed, including the transcript and gate bounds. A further 40 synthetic tree cases passed on 509,992 rows. Five cases used strictly fewer bits than first rounding $M$ up to a power of two. These cases exercise the circuit from seed cuts through the actual sum word, inverse sorting, restored seed answers and root output. Seed ranks and answers vary as test inputs. No search for native HALF-CLIQUE circuits is involved.

I also replayed the pinned [Glue.lean](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/Glue.lean) with [Interval.lean](https://github.com/amcnamara/research-complexity/blob/3d7a447baf23e513efaeadef4132cf9cdee1e655/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-intervals/Interval.lean) as specified by [the build script](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/check-lean.sh). Its three axiom reports passed. [glue.py](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/glue.py) reproduced 43,690 profiles and 6,480 circuits. The supplemental script reproduced 1,365 capacities, 44 strict rounding differences and 63,600 readouts. It supplies the raw transcript and answer directly. The independent replay also constructs and rewires their source.

## Relation to earlier results

[Markov's inversion bound](https://doi.org/10.1145/320941.320945) gives the chain obstruction. [Nunley, Section 11](https://hexagonmath.org/pdf/2612.04373v1#page=18) and [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) give fixed comparisons. Fathi's [Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) gives polynomial rank addition and bisection, and [Section 23](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=31) discusses recovering the bits with gaps. [Beimel and Weinreb, Section 2](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=4) use the even-position halving operation.

The [GLOBAL address sweep](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md), [GLOBAL reverse sort](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md) and [earlier graph comparison review](https://github.com/amcnamara/research-complexity/blob/cadc70ac4be213ecc789aabcdf39ca8b27cbf729/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-splice/review.md) supply quantitative ingredients. The point checked here is the joint price after the full-cube drop compression and the exact sum range when the compressed graph has unused binary codes.

**Priority remains open.** On 26 December 2026 I checked the shared index, wider lexical and semantic results and academic metadata for inversion complexity, transcript comparisons and rank addition. Some local vectors were stale. Coverage included S2AG CS v2 dated 10 November 2026 with citing years from 2020, Crossref links to arXiv through July 2026 and arXiv changes through 25 December. Reference and citation queries included Markov, Batcher, the [conference](https://doi.org/10.1109/CCC.2005.12) and [journal](https://doi.org/10.1016/j.ipl.2005.09.008) carry papers, both Kardeş identifiers and the Fathi version and concept identifiers. Local references were sparse and the recent Kardeş and Fathi records lacked resolved S2AG IDs. I checked the primary texts separately, including the Zenodo version for Fathi and the Hexagon version for Nunley.
