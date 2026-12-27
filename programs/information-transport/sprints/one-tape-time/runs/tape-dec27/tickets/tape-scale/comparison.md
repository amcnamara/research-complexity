# How little must the lower bound show?

**Decision for SCALE.** Keep a time bound whose overhead above reading the table beats every fixed power of the threshold, allowing a different schedule for each proposed power. For arbitrarily small fixed rational exponents a common positive gain in the exponent of the input length is sufficient. The gain can even tend to zero. The order of the witnesses matters more than the existence of a limit.

For an exact warning about using an asymptotically equivalent threshold, see [the rounding argument](rounding.md). Even floor versus ceiling changes the decision on all sufficiently large lengths off the divisibility grid at small fixed rational exponents.

This is a test of the [conditional simulation](simulation.md) for the [scale obligation](../../../../../../OBLIGATIONS.md). It gives no lower bound on the decision problem. All comparisons concern deterministic time, a separate pausable one-way input, one blank work tape and a single final answer.

## Exact negation of the cost guarantee

Let $`\mathcal A`$ be any nonempty family of the eligible schedules in the simulation. Write $`N=2^n`$ and $`B_S(n)=\max(2,n,S(n))`$. Thus $`B_S(n)=S(n)`$ eventually. The maximum normalizes finite exceptions in a **time comparison** only. The decision cutoff is always exactly $S(n)$. Include $`n=0`$ by fixing the decision at length one. Let $`\mathcal D(S)`$ contain all uniform machines deciding that language, of any finite control size, and let $`T_M(n)`$ be the worst time on a table of length $N$. A hard YES table suffices.

The simulation under its premise supplies

```math
\exists d\in\mathbb N\quad\forall S\in\mathcal A\quad
\exists M\in\mathcal D(S),\, C,k\in\mathbb N\quad
\forall n\ge k\qquad T_M(n)\le C N B_S(n)^d . \qquad (1)
```

For this cost guarantee alone the weakest contradiction is its exact negation

```math
\forall d\in\mathbb N\quad\exists S\in\mathcal A\quad
\forall M\in\mathcal D(S)\quad\forall C,k\in\mathbb N\quad
\exists n\ge k\qquad T_M(n)>C N B_S(n)^d . \qquad (2)
```

The length and table may depend on all preceding choices. No common hard subsequence, sampler, efficient refuter or eventual lower bound is required. The schedule can depend on $d$, and must work for all its deciders. Even an uncomputable choice of a **fixed rational** for each $d$ is fine. Each resulting schedule must be eligible. Without a common degree, even claimed costs $`N S^{\lceil1/\mu\rceil}`$ at fixed $`S=\lfloor N^\mu\rfloor`$ could coexist with a lower bound $`\Omega_\mu(N^2)`$.

With (2) quantified over **all** degrees one may test only $`C=1`$. In the reverse direction use the test for $`d+1`$ at a length with $`n\ge\max(k,C)`$. The extra factor $`B_S(n)\ge n`$ covers $C$. This shift explains why the same simplification need not work for a particular specified degree.

An equivalent scalar test, with $`\log^+x=\log\max(1,x)`$, is

```math
\sup_{S\in\mathcal A}\ \inf_{M\in\mathcal D(S)}\space
\limsup_{n\to\infty}
\frac{\log^+(T_M(n)/N)}{\log B_S(n)}=+\infty . \qquad (3)
```

Indeed (1) bounds the left side by $d$ since each fixed constant vanishes in that normalization. Conversely, if the left side is finite, choose an integer strictly above it. For each schedule choose a machine with limsup strictly below that integer. Its eventual bound gives (1). No infimum has to be attained. Divergence across schedules in (3) need not occur at any single schedule.

## A single violation per machine

In this time-only model (2) is even equivalent to

```math
\forall d\in\mathbb N\quad\exists S\in\mathcal A\quad
\forall M\in\mathcal D(S)\quad\exists n\qquad
T_M(n)>N B_S(n)^d . \qquad (4)
```

Here is the finite-control argument. For any fixed $M$ and $k$, buffer the first $`2^k`$ symbols in the finite control. If the endmarker arrives earlier, a finite trie gives the exact answer within $`N+1\le2N`$ steps, including the end test. Include malformed short words in the trie. If the buffer fills, the real input head points to the next symbol or the endmarker. Start the original machine on the blank work tape. Feed its input from the buffer until it has advanced past it, keeping the real head stationary during this replay. Then use the real input directly. A simulated step costs one step by a product of finite controls, including when the simulated input pauses. The initial fill and any return of the blank work head to its origin cost at most $`2N`$. This works even if $M$ would have halted without reading the full prefix.

Now assume (1). For each schedule take the above construction with cutoff index $`\max(k,C+2)`$. Short inputs cost at most $`2N\le N B_S(n)^{d+1}`$. On longer inputs

```math
T_M(n)+2N\le (C+2)N B_S(n)^d\le N B_S(n)^{d+1}.
```

The patched machine defeats (4) for the same degree $`d+1`$ across schedules. The other implication follows from (2) with $`C=1`$ and $`k=0`$. The proof uses arbitrarily large **fixed** control for each machine. A predetermined state cap would require a different argument. Also, moving $`\exists n`$ before the machine in (4) fails for positive degrees. Any one prescribed length can be handled by such a trie.

## Comparing actual rates

For a fixed degree $d$, compare a proposed lower scale $`L_S(n)`$ with the upper scale using

```math
\Delta_d(n)=\log_2(L_S(n)/N)-d\log_2 B_S(n) .
```

Suppose every correct $M$ pays at least $`c_M L_S(n)`$ on a set of lengths $`I_M`$, where $`c_M>0`$ is fixed. Unbounded positive $`\Delta_d`$ **on that same set** for each $M$ suffices at this degree. A bounded-above difference means this numerical comparison alone is consistent with the upper estimate. An unbounded oscillation elsewhere is irrelevant. An explicit exclusion of big O already asserts an unbounded ratio and is stronger than equality of exponents in an $`\Omega`$ estimate.

For fixed rational $`0<\mu<1`$ and $`S=\lfloor N^\mu\rfloor`$, eventually $`N^\mu/2\le S\le N^\mu`$. Thus $`\log_2 B_S(n)=\mu n+O(1)`$. For $`L=N^{1+g(\mu)} n^p`$, the difference is $`(g(\mu)-d\mu)n+p\log_2 n+O_d(1)`$. A strict positive gap wins on every infinite set. At equality a positive $p$ wins, a nonpositive $p$ does not. For pure powers or such fixed log corrections, the criterion across all degrees is

```math
\sup_{\mu\ \mathrm{admissible}}\frac{g(\mu)}{\mu}=+\infty .
```

Sufficiency follows by strict comparison for each $d$. If the ratios are bounded, take one integer above their supremum. All the lower scales are then smaller eventually, each at its own fixed exponent. When the gains are bounded, unbounded ratios must occur along exponents approaching zero. There is no need to extrapolate a bound proved only for fixed exponents to a varying exponent.

For fixed rational $`k\ge1`$ and $`S=\lfloor n^k\rfloor`$, the corresponding formula for $`L=N n^{h(k)}(\log_2 n)^p`$ is $`(h(k)-dk)\log_2 n+p\log_2\log_2 n+O_d(1)`$. Thus the ratio to test is $`h(k)/k`$. At a **single** such schedule one needs to escape every fixed polynomial in $n$ in the sense of (2).

| Schedule | Lower scale or exclusion being tested | Surviving comparison |
|---|---|---|
| $`\mu=1/4`$ | $`\Omega(N^{5/4})`$ | Exceeds $`N^{1.01}`$ but already matches $`NS`$ up to constants. |
| $`\mu=1/100`$ | $`\Omega(NS)`$ | Compatible with $`O(N^{1.01})`$. An extra unbounded factor along the hard lengths would exclude that time. |
| $`\mu=1/1000`$ | $`\Omega(NS)`$ | Smaller than $`N^{1.01}`$. Equality with the simulator at $`d=1`$ still allows big O. |
| Arbitrarily small fixed rational $\mu$ | Exclude $`O(N^{1.01})`$ for each | Choose $`d\mu<0.01`$ after $d$. Even $`d\mu=0.01`$ works for a genuine exclusion. |
| $`\mu=2^{-j}`$ for integers $`j\ge1`$ | $`\Omega(N^{1+j2^{-j}}/n^{10})`$ | Choose $`j>d`$. The gain tends to zero but its ratio to $\mu$ is $j$. |
| All fixed $\mu$ | $`\Omega(NS^a n^b)`$ with common constants $`a,b\ge0`$ | Fails for any integer $`d>a`$ because $S$ grows exponentially in $n$. |
| $`S=n^7`$ | $`\Omega(N n^5\log n)`$ | Below $`NS=Nn^7`$. |
| $`S=n^7`$ | $`\Omega(N n^{7d}\log n)`$ for one specified $d$ | Exceeds this degree at equality of the powers of $n$. The next degree survives. |
| $`S=n^7`$ | $`\Omega(N 2^{\sqrt n})`$ | Beats every fixed degree on this one schedule. |
| $`S=n^k`$ for all integers $`k\ge1`$ | $`\Omega_k(N n^{k^2})`$ | Choose $`k>d`$. Each individual gain is polynomial in its own threshold. |

Rows giving sufficient gains are hypothetical tests. In particular the last row distinguishes an unbounded family of polynomial degrees from a common one. A cost $`N S^a n^b`$ with common nonnegative $a,b$ stays below $`N S^{\lceil a+b\rceil}`$ throughout the eventual range $`S\ge n`$. This applies to the guess-and-verify control in [Thistlethwaite’s note, failed extension 2](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md). A lower bound on every accepting path that applies unchanged to that machine cannot meet (2). A deterministic lower bound needs an operation that this guess avoids.

## When a moving threshold is valid

A counterexample to the **inference** from separate schedule estimates is useful. For $`j\ge4`$ let $`S_j(n)=\lfloor2^{n/j}\rfloor`$ and set a test cost $`F_j(n)=N`$ except at $`n=j^2`$, where $`F_j(n)=N^2`$. Every fixed row is eventually linear. At the exceptional pair $`S_j(j^2)=2^j\ge j^2`$ and

```math
\frac{F_j(j^2)}{N S_j(j^2)^d}=2^{j^2-dj}.
```

This diverges for each fixed $d$ along the diagonal. It says nothing adverse about (1) because both the row and the exception change. These are numerical costs, with no assertion about MCSP. Nor can one infer the behavior of a different machine for the single computable schedule $`S(n)=2^{\lfloor\sqrt n\rfloor}`$ from those rows. A lower bound proved **directly** for that schedule on square indices would count.

For the rest of this section take $n\ge1$. Two other comparisons permit genuinely moving pairs. Both use additional uniformity of the [source construction](simulation.md#why-one-degree-works).

### Give the threshold last

Consider the joint input $`x\#\mathrm{bin}(s)`$, with $`|x|=N`$, canonical binary notation, $`n\le s\le N`$ and one final decision. Use the same tape model. Under the same premise a single machine $U$ works for all such pairs with constants $C,d$ independent of both parameters. Copy and count the table before the separator in $`O(N(n+1))`$ time. Read the at most $`n+1`$ bits of $s$ beside the counter and carry both back in $`O(N(n+1))`$ time. The block computation now has both numbers as data. Thus its cost is bounded by $`C N s^d`$ with no schedule construction. The separator can be a fixed additional input symbol. This is a different input convention from (1).

Consequently it suffices for **every** fixed joint decider $U$ and every $d,C,k$ to find **one pair** $`n\ge k,\ n\le s\le 2^n`$ on which some table costs more than $`C N s^d`$. The bad $s$ can depend on the machine and length. It need not be selected by any computable schedule. The prefix computation is independent of $s$. For a joint upper bound of this form the time up to reaching the separator or halting is already bounded by $`C N n^d`$ at all large lengths, by considering the smallest threshold. This is a constraint on one shared computation, with no forced intermediate answer.

To compare the force of this test, a fast joint decider implies (1) as well, with at most one additional degree. A fixed-schedule machine simulates $U$ while carrying a delimited count of consumed input bits beside the **moving** work head on an extra track. Each step changes the count by at most one and moves the head by at most one. Incrementing if needed, shifting the count and returning to its new start take $`O(n+1)`$ steps per simulated step. On the raw endmarker synthesize the separator, construct the chosen threshold once beside that head and carry its $`O(n+1)`$ remaining input bits in the same way. Preserve the simulated work symbols on their own track. The total is

```math
O_S\!\left((n+1)N S(n)^d + N(n+1)+\mathrm{poly}_S(n)\right).
```

Save any early answer and finish counting. Reject malformed lengths and use finite control for the exceptional short lengths, if necessary buffering those prefixes as in (4). On a malformed length the pre-separator simulation is bounded by extending the raw prefix to the next power of two with its smallest admissible threshold. Check length before feeding the separator. This also ensures termination before a malformed suffix could matter. Thus (2) implies the joint exclusion. No converse from a mere family of separate bounds is used.

### Put the threshold in a bounded control

Suppose instead that a lower bound on raw tables holds **at the selected pair** against every machine with at most $N$ states correct at that length. Under the premise, the same fixed simulation can have $s$ installed by a chain of $`O(\log(s+1))`$ states writing its bits on a track after counting. Only the writing chain varies. Its cost is $`O(n+1)`$, with the same constant for all pairs. All other logic, including a constant-factor encoding of work symbols, is fixed. Hence for some absolute constants $K,C,d$ for that simulation, every pair has a slice machine using at most $`K(1+\log_2(s+1))`$ states and time $`C N s^d`$. The state count is at most $N$ for all sufficiently large $n$, uniformly in $s$. Indeed $`K(n+2)\le n^2\le 2^n`$ when $`n\ge\max(4,2K)`$. This comparison needs a lower-bound model containing those deterministic machines.

For example, it would suffice for every integer $`j\ge1`$ to exhibit a pair $`n\ge j,\ n\le s\le N`$ where **each** such $N$-state exact decider takes more than $`N s^j`$ on some table. Take $j$ large enough for the uniform state inclusion, $`j>d`$ and $`j>C`$. This beats the upper bound even if the chosen pairs follow no computable schedule. There is no contradiction with the trie in (4). That trie may use exponentially many states in $N$.

[Khanukov v1.0.1, `Adaptive.uniformBound`](https://github.com/khanukov/mcsp-adaptive-splicing/blob/v1.0.1/Uniform.lean#L37) reports a finite test with that state allowance for $`n\ge8`$ and $`2^{21}n^3\le s\le N/(64n)`$. The [paper, §§1–2](https://github.com/khanukov/mcsp-adaptive-splicing/blob/v1.0.1/paper.tex#L32) uses free input and constant wires, increasing binary addresses and a saturated endmarker. Labeling input wire zero least significant amounts to a permutation of the free input names. The simulator can stay to the right of its origin and use fixed binary blocks with blank code zero. Each simulated step takes boundedly many steps while the input pauses until its optional advance. The deterministic accepting computation is one accepting path in this model. The reported lower scale $`N s\lfloor\log_2 s\rfloor/(2^{28} n^2)`$ is at most $`Ns`$ throughout that range. The [simultaneous splicing claims](https://doi.org/10.5281/zenodo.25138444) at fixed rational exponents also give at most a factor of $S$ over reading, even granting the stronger rank premise for $`\Omega(NS)`$. These comparisons concern the sizes of the **stated guarantees**. The actual times could be larger. Neither external formalization was replayed here.

## Verification and provenance

**Result status.** The quantitative comparison and the rounding claim are candidates for review. The simulation is conditional. The comparisons do not improve any known MCSP time lower bound or resolve a class question. The natural next test for a proposed lower-bound method is to name the first step unavailable to a guessed accepting path and calculate its time charge divided by the full reading cost on one eligible schedule. For a moving pair also exhibit the joint quantifiers or the finite state allowance.

**Prior evidence.** The [program frontier](https://github.com/amcnamara/research-complexity/blob/6a77fd1c472b5dbd5d38664a2181e9cd90818d19/programs/information-transport/FRONTIER.md) already proposes the unbounded ratio test. The [startup report](../../reports/2026-12-27-054544-startup.md) states the strict comparison. The [source analysis](simulation.md#what-comes-from-the-papers) identifies the MMW and CHMY versions. The additional deductions here are the explicit raw-input cost, the equivalent quantifier tests, the two settings for moving thresholds and the [exact rounding test](rounding.md) using an earlier circuit argument. No independent priority finding.

Local lexical and semantic searches included one-tape magnification, threshold exponents, streaming algorithms and constructibility. The historical local shard warned of staleness. Searches in the pinned Lean and CSLib indexes and direct reads of the [CSLib hierarchy](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/Hierarchy.html) informed the comparison. In the local S2AG CS snapshot of 10 November 2026 with arXiv metadata through 25 December, DOI citation queries gave 31 citing records and zero references for MMW, nine citing records and 41 references for CHMY journal, and no resolved STACS corpus ID. I checked the published conference statements, the indexed ECCC pages, public source snapshots and the [program search record](../../../../../../../2026-12-27-uniformity-transport.md). These checks leave coverage gaps, including journal text, preprint aliases and recent citations. None of the splicing lower bounds is a proof dependency.

**Replay from the repository root.** This uses the pinned Lean 4.19.0 and reads the earlier public file from its exact commit. No source from a live working directory of another ticket is imported.

```sh
(
  set -eu
  D=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale
  P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback
  T=$(mktemp -d)
  trap 'rm -f "$T/Exact.lean" "$T/Exact.olean" && rmdir "$T"' EXIT
  git show "4715a565a10821401f82bd710a507757afc1e583:$P/Exact.lean" > "$T/Exact.lean"
  node graph/github_math.cjs "$D/comparison.md" "$D/simulation.md" "$D/rounding.md"
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$D/Scale.lean"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true --root="$T" -o "$T/Exact.olean" "$T/Exact.lean"
  LEAN_PATH="$T" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$D/Rounding.lean"
)
```

**Formal boundary.** [Scale.lean](Scale.lean) checks (1) versus (2), the simplification to one constant, the finite-prefix implication given `patchable`, and the finite moving-pair contradiction given state and time bounds. The machines are abstract types indexing correct deciders. The simulation, construction of the patched control, analytic limit comparisons and cost of installing the threshold are hand proofs. [Rounding.lean](Rounding.lean) checks the conditional arithmetic described in the rounding note. Neither file mechanizes MCSP or the underlying machine or circuit semantics.

| `#print axioms` in namespace `TapeScale` | Dependencies |
|---|---|
| `negation`, `one_hit`, `attainment`, `room` | `propext`, `Classical.choice`, `Quot.sound` |
| `subsequence`, `states_fit`, `moving_pairs`, `monotone_attainment` | `propext`, `Quot.sound` |
| `absorb` | `propext` |
| `rounding_example`, `count_example` | none |
