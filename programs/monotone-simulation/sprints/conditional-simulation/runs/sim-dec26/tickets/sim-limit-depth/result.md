# LIMIT handback · depth-three guards on native HALF-CLIQUE

**Candidate decision.** Write $`N=\binom V2`$, $`\ell=\log_2 N`$ and $`\gamma_N`$ for the guaranteed signed advantage $`2\Pr(\text{correct})-1`$. At $`q=\lfloor\ell\rfloor`$ NOTs, the sufficient condition for exact positive bands of growing width is

```math
N\gamma_N/\ell^{5/2}\longrightarrow\infty .
```

At the same cap the [depth-two scale](../sim-limit-crossover/result.md) at `cfe522e7296fa4286cb5f4fd6b0f24b4654a279d` has exponent $`3/2`$. A third guard level costs one further factor $`\ell`$. It is attained at the original graph order with clipped single layers under **ordinary polynomial HC size**. For general positive continuations a smaller read cost can force growth already at bounded normalized advantage.

## Quantifiers and implications

Use labelled graphs at all sufficiently large orders $V$, with clique threshold $`\lceil V/2\rceil`$. At each order a **single finite law**, chosen independently of the input, must supply the advantage on **every** input of weight in $`[N/3,2N/3]`$. Count binary AND and OR, unary NOT including input negations, and all binary expansions. Constants, fan-out and sharing are free. Require at most $q$ NOTs per draw, polynomial mean gate count, and polynomial mean total size of the auxiliary descriptions of all frozen tests. At each possible prefix, even if unreachable, the next NOT input must admit a positive unbounded-fan-in description of depth at most three. The final positive branch may have arbitrary depth. The statements concern nonuniform size.

The following two existence assertions are equivalent.

1. There are such laws satisfying the displayed limit.
2. There are widths $`d_N\to\infty`$ such that **every** interval of $`d_N`$ consecutive input weights admits one polynomial-size positive circuit agreeing with HC throughout that interval. A circuit may depend on the interval.

Each assertion uses one polynomial degree across all orders and choices. The degree may change between assertions. For any fixed $`\alpha\ge0`$, one may instead require the ratio and the width respectively to be $`\Omega(\ell^\alpha)`$. No ordinary-size premise enters the equivalence.

* Forward, [the transfer (7)](transfer.md#one-choice-of-fixed-edges) at `24446049fb5963bbb96b7547cedf122cbc5a15b5` uses the law at $`V=(2v)^{1/\beta}`$ for each desired order $v$. Here $`\beta`$ is a fixed positive reciprocal integer determined by the cost bound. It gives width at least the smaller of $`\binom v2+1`$ and $`1+\lfloor c N\gamma_N/\ell^{5/2}\rfloor`$ for some $`c\gt0`$. Both limit and fixed-power hypotheses give $`\gamma_N\ge1/N`$ eventually, and $`\ell=\Theta(\log v)`$.
* Reverse, [the comparison (12)](construction.md) at `1ccd24d9f70496b969156e1cc9d87f2f09f83129` operates at the given order. For the limit, trim the assumed width to $`D=\min(d_N,\lfloor\ell\rfloor)`$, still tending to infinity. For a fixed power use $`D=\min(d_N,\lceil\ell^\alpha\rceil)`$. Each narrower interval fits inside a supplied one. The construction gives ratio $`\Omega(D)`$ with polynomial worst-case costs. A nested density search uses $`\lfloor\log_2(q^2)\rfloor`$ of the NOTs. It leaves $`\Theta(\ell)`$ fresh tests with slope $`\Theta(\ell^2)`$ at a useful index reached with constant probability on each word.

On the positive weights at a target length $n$, such bands of width $d$ also give an **exact** circuit with at most $`\lceil\log_2\lceil n/d\rceil\rceil`$ NOTs by [the unequal-interval selector](../../../../../../STRATEGY.md#unequal-intervals) at `b7e1b439d93a5d86959be2331202241ed80385f9`. Use a final shorter interval if necessary. The sum of the band sizes and the threshold and inversion costs stay polynomial. Thus growth would give an unbounded saving. The exact implication follows from the fixed positive list in (7), with no random input to that final circuit.

## What the read cost measures

[The restarted tree (1)–(6)](restart.md) at `5597631ca8889a19dd8ab15036c40b7d118fd0a3` first simplifies two levels on common masks. It then switches one adaptive transcript computation. The retention is $`\theta=\Theta(\ell^{-2})`$. The resulting depth exceeds a constant times $q$ with probability $`O(N^{-6})`$ at every allowed bias. This uses the path encoding of [the adaptive estimate (14)](../sim-limit-adaptive/influence.md#switching-along-the-path) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. Only the first two simplifications pay for all the gates together.

For the pinned pool and truncated law of (7), minimize the conditional mean of $`\sqrt{\min(J,q)}`$ over decision trees computing the restricted transcript exactly. Here $J$ is the number of distinct live inputs read. Average these minima over the draw, bias and restriction to get $R$, and set $`F=R/\theta`$. Stop a minimizing tree at $q$ reads if necessary and restart the depth-controlled tree on the original restriction, caching repeated reads. A stopped centered-sum inequality then retains the expectation **outside** the square root in $R$. This gives the signed estimate of order $F$ up to a negligible error. Counting unsigned transcript changes alone would charge up to order $`\ell^3`$.

* For unrestricted branches, (7) allows any width satisfying $`(d-1)F\le c_0 N\gamma_N`$ up to the whole smaller cube when $`\gamma_N\ge1/N`$. The [two-anchor comparison](../sim-limit-raw/anchor.md) and [signed replacements](../sim-limit-raw/bands.md) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d` still apply. The unsigned estimate is used in a term suppressed by a fixed negative power of $V$. If $`\gamma_N=\Omega(\ell^{5/2}/N)`$ and $`R=o(\sqrt q)`$, this already forces growing bands.
* Suppose that for each transcript the output uses only positive combinations of weight cuts and answers exact on at most $D$ consecutive layers, zero below and one above, with $`1\le D\le\ell^c`$ for fixed $c$. Then [the clipped bound (8)](transfer.md#shifted-comparison-for-clipped-answers) gives $`N\gamma_N\le O(DF)+o(1)`$. This permits arbitrary correlation within a draw. At advantage $`\Omega(D\ell^{5/2}/N)`$ it forces **every** exact transcript strategy in this experiment to read $`\Omega(q)`$ live bits with probability bounded below by a positive constant. The constructed comparison attains this scale given width $D$.

**Receiving test.** [SYNTH (18)–(21)](../sim-synth-mixtures/shift.md#a-comparison-of-two-different-weights) at `ac03f2bdf876f238dd30fcc5058c54fda2d82685` applies to the single cap. Use the auxiliary weight $W$ for the yes graph, the provisional **zero** response at $`W+D+1`$ with the weight recomputed on each bit setting, and the heavier no graph at $`W+D+2`$. The restarted read marks are invariant under changing their own bit and equal one at every transcript pivot. The nonpivot cost $`O(D\ell^3/\binom{2v}2)`$ is absorbed in the available slack. The unconditional tail and multiple-position exceptions contribute $`o(1/N)`$ to advantage. The signed estimate permits this shifted response because it is bounded and independent of masks and the chosen vertices. This application uses no conditioning on survival of designated atoms.

## Control and first missing step

Under the additional **sparse matching premise** of [the positive layer cap (6)](../sim-limit-padding/caps.md#putting-the-control-inside-both-targets) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`, even arbitrary continuations satisfy

```math
N\gamma_N=O(1+F\ell)=O(\ell^{7/2}).
```

Indeed take $`v=\lfloor V^\beta/2\rfloor`$ for each source order and cap the width in (7) at a quarter of the smaller input count. A central band of this capped width would be allowed. Its logarithmic ceiling rules out reaching the cap, including the whole-cube case $`F=0`$ at $`\gamma_N\ge1/N`$. Taking floors into account now gives $`N\gamma_N=O(F\ell)`$ in this range. For smaller advantages use $`N\gamma_N\lt1`$. The matching premise enters only this control.

**Next decision.** Independently test the restart against a tree with rare long paths, the two sizes of the live set with the same pins, and the sign at the shifted response. For an improvement under ordinary polynomial size, the first missing step is a law beating the single-layer scale with unrestricted branches, or one attaining it with $`R=o(\sqrt q)`$. The clipped single-layer ceiling and read requirement rule out both routes within that class. Whether bounded normalized advantage alone forces growing bands for general branches is unresolved. No conclusion on K3 or on unconditional ordinary size follows.

## Comparison and coverage

[Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) pass from a circuit with $q$ NOTs to a tree of monotone queries of height $`q+1`$. [Rossman, Lemmas 4.1–4.3](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) supply switching background. [Beiglböck and Siorpaes, Theorem 1.1](https://arxiv.org/pdf/1305.6188#page=1) recall the martingale bounds behind the stopped estimate. Here a direct potential handles actual query counts, and restarting gives both the truncated square-root cost and the tail needed for the marked comparison.

[Cohen, Ganor and Raz, Theorem 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol028-approx-random2014/LIPIcs.APPROX-RANDOM.2014.618/LIPIcs.APPROX-RANDOM.2014.618.pdf#page=7) bound coin distinguishability. [Limaye and coauthors v2, Theorem 3 and Section 6](https://arxiv.org/pdf/1809.04092v2#page=6) give size-efficient monotone coin formulas, with further sample-complexity work by [Srinivasan and Tripathi, STOC 2023](https://doi.org/10.1145/3564246.3585238). The slots here use replacement on a fixed word. The comparison must be calibrated conditional on the earlier answers, at the same original length for every middle-third word. The deductions concern conversion to exact HC bands and a necessary read probability for the clipped method.

Priority remains open. Searches included the program and historical indexes, semantic coin-problem matches, academic titles, references and citations for monotone queries, switching, coin formulas and martingale estimates. Identifiers checked included arXiv 2301.00136, 1809.04092, 1508.07677, 1305.6188 and the published identifiers `10.1007/978-3-030-58150-3_23`, 10.4230/LIPIcs.APPROX-RANDOM.2014.618, 10.1145/3313276.3316339, 10.1137/19M1276467, 10.1145/3564246.3585238, 10.1007/s00037-017-0156-0 and 10.3150/13-BEJ570. The historical index was stale and lexical. Academic coverage included S2AG CS v2 of 2026-11-10, arXiv 316 through 2026-12-25 and Crossref to arXiv July 2026. Reference lists were incomplete. The comparison uses the linked statement versions and only the abstract for the later sample-complexity paper.

**Verification.** Run `python3 -B` on each of [stopped.py](stopped.py), [pool.py](pool.py) and [depth.py](depth.py). All three passed. Replays also passed for [switching](../sim-limit-adaptive/switching.py), [nested searches](../sim-limit-adaptive/nested.py), [collisions](../sim-limit-advantage/groups.py), [anchors](../sim-limit-raw/anchor.py), [marks](../sim-limit-raw/reads.py), [literal replacement](../sim-limit-raw/raw.py) and [shifted weights](../sim-synth-mixtures/shift.py). The three proof notes give the counts and coverage.

[Stopped.lean](Stopped.lean) checks the potential and its induction on finite adaptive Bernoulli trees. [Pool.lean](Pool.lean) checks the local clique, restart and read-fraction inequalities. All nine axiom reports lie within propext, Classical.choice and Quot.sound. I verified the compiled imports before using Lean 4.19.0 directly with the existing package paths in `LEAN_PATH` and `--trust=0 -DwarningAsError=true`, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. No dependency update was needed. The switching argument, probability laws, restrictions, asymptotic estimates and full circuit constructions are hand proofs awaiting independent review.
