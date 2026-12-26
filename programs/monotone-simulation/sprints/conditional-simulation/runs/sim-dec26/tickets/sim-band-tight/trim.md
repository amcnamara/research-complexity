# Trimming a few layers need not lose any runs

Use the [fixed layouts and rank bits](palette.md), the [signed source](endpoints.md#input-and-result) of size $s$ with $M$ occupied runs and the guards $`A\le f\le B`$ on the promised layers $`[P,U]`$. Put $`m=M-1`$, $`p=\lceil\log M\rceil`$. Here use the **increasing** code $c$ given by the $p$ edge bits interpreted as an integer capped at $m$. The code comparisons are ordinary positive binary threshold comparisons on those bits. Assume a full mixed placement exists and take $`1\le h\le\lfloor d/2\rfloor`$.

**Result.** Given positive circuits for $f$ on the first $h$ and last $h$ layers, one signed representation preserves all $M$ runs simultaneously on every mixed block of width $x$ with

```math
d-x\lt h. \qquad (12)
```

The relevant widths and placements are relative to the source window itself. Off-band behavior of each positive circuit is irrelevant. The cost is bounded by (9) plus the two positive sizes. For **any fixed $h$** these band circuits follow from the signed source at a fixed polynomial price by the clipping recurrence in [the weight proof](weight.md#a-circuit-with-the-complete-list). The overhead for them is $`O(n^h(s+n^2+1))`$. No improvement of that exponent is assumed.

## Placing all ranks throughout the two end intervals

Let $r$ be the old rank. On the source promise define three ranks, each in $`[0,m]`$,

```math
r_L=\begin{cases}c&A=1,\\[0pt]0&A=0,\end{cases}\quad
r_C=\begin{cases}m&A=1,\\[0pt]r&A=0,\ B=1,\\[0pt]0&B=0,\end{cases}\quad
r_H=\begin{cases}m&B=1,\\[0pt]c&B=0.\end{cases}
```

These obey $`r_L\le r_C\le r_H`$ pointwise. Use $`r_L`$ through weight $`P+h-1`$, $`r_H`$ starting at $`U-h+1`$, and $`r_C`$ on any middle layers. This is one prescribed rank for the whole source. The inequalities permit a positive combination despite arbitrary off-band outputs.

Write $`F_L,F_H`$ for the two positive answers and $`W_j=[|x|\ge j]`$ for a weight threshold on the source input. For $`1\le t\le2m+1`$ use

```math
\begin{aligned}
L_t&=([t=1]\land F_L)\lor(A\land[2c+1\ge t]),\\[0pt]
C_t&=A\lor(B\land[2r+f\ge t]),\\[0pt]
H_t&=([t\le 2m]\land(B\lor[2c\ge t]))
       \lor([t=2m+1]\land F_H).
\end{aligned}
```

The lower answer computes the score test for $`r_L`$ on its band. Indeed on $`A=0`$ only the first positive threshold can hold. On $`A=1`$ the label is one. Dually $`H_t`$ computes the test for $`r_H`$ on its band. The middle test is correct on **the entire promise**. Use

```math
\left(C_t\land (W_{P+h}\lor L_t)\right)
\ \lor\ \left(W_{U-h+1}\land H_t\right). \qquad (13)
```

In the lower interval $`L_t`$ implies $`C_t`$, so this reduces to $`L_t`$. In the upper interval $`C_t`$ implies $`H_t`$, so this reduces to $`H_t`$. Between them it equals $`C_t`$. In particular one must not simply OR the lower answer into the middle, since a clipped lower answer can be one everywhere above its own band.

Use [the same shared readout](endpoints.md#sharing-the-readout-and-recording-its-actual-not-inputs). Each query type constant is selected by positive ORs of flags. All requests outside the score range are disabled. Each band circuit is computed once. The input of each NOT is the appropriate bit of the prescribed rank. Equations (12) and (1) ensure every first graph weight maps inside the lower interval and every last one inside the upper interval. The graph witnesses at those weights attain all codes with $`A=1`$ and with $`B=0`$ respectively. Thus the new source and every such block attain exactly (3) with $M$ pairs. Every inter-block join drops again. If all mixed weights are tiled by blocks satisfying (12), the actual count is $M$ times the number of blocks. No fixed amount of trimming can guarantee any missing runs uniformly over polynomial-size representations. A different fixed degree is allowed for each fixed amount of trimming.

## Exact condition for this normalization

The construction places **every no** of the lower interval at rank zero and **every yes** of the upper interval at rank $m$. These statements concern the entire K3 promise, including the parts outside the graph placements. Since both labels occur at every rank, the rank equals the number of falls through that key.

Conversely, for any signed representation obeying just these two conditions on its occupied rank, the very first odd score cut computes $f$ on the lower interval and the very last computes $f$ on the upper one. Each cut has positive size at most the size of the representation. Freeze the NOT outputs to the complements of the first address in the selected suffix, fold the frozen entering wires backwards with AND at required ones and OR at required zeros, and use the frozen answer or one according to the required last bit. The first mismatch decides. Empty and full suffixes are constants. This spends at most one gate per removed NOT as in [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). The same argument needs just one of the two conditions to give its respective band.

Thus for a supplied polynomial signed window with polynomial $M$, the two extra requirements together with saturation as above are equivalent at polynomial price to positive end bands, subject to the indicated sizes and full placements. Already **one** growing end band would give the [positive K3 partition implication](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/layers.md#one-circuit-for-both-endpoint-tests) by shifting the ignored positions. Explicitly, on a requested block starting at $a$ use ignored prefix length $`|y|+P-a`$ clipped into the ignored range for a band starting at $P$. Each prefix bit is an increasing threshold on the ignored word $y$. The active length is below the central band and the ignored length exceeds it, so the desired words never encounter clipping. Width $h$ then costs at most $`\lceil n/h\rceil`$ positive blocks at one fixed polynomial degree. Ordinary size alone has not supplied growing $h$ here. The two rank requirements are stronger than merely retaining the keys on selected faces.

## Boundary tests

The strict inequality in (12) is sharp for these formulas. On an auxiliary input use $`f=x_1`$, $`c=x_2`$, $`A=B=f`$ and $`M=2`$. The original list can come from the answer ORed with the contradiction on $`x_2`$ using one NOT. Take interior weights with at least two ones and two zeros available, so all four bit choices occur. Removing the first $h$ weights loses every yes at rank zero. Removing the last $h$ loses every no at rank one. Either change leaves one run. This tests the prescription, leaving other constructions open.

In the other direction, in the nested geometry of [the parent, (7)–(9)](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#the-logarithmic-scale-and-what-survives), a sufficiently large multiple of $`\log n`$ in reserve fits at least one whole matching test at a fixed polynomial degree. Under that separate three-slot matching bound, its zero-flag placement must then lose at least one run relative to the outer interval. The present saturation argument for fixed trims uses **no** matching premise.

[Trim.lean](Trim.lean) verifies the ordering, branch cuts, gluing and trim inequalities with Lean 4.19.0 at trust zero, using only subsets of `propext`, `Classical.choice` and `Quot.sound`. [trim.py](trim.py) checked 25,312 thresholds with arbitrary off-band bits, 2,002 covered placements and 264 failures at the stated boundary. Circuit realization and the implication from the endpoint conditions are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight
python3 -B "$dir/trim.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Trim.lean")
node graph/github_math.cjs "$dir/trim.md"
```
