# Positive bands from separately counted layers of one signed order

**BAND · sim-band-interior · [partition](../../../../../../OBLIGATIONS.md) · candidate**

**Decision.** Yes for a family at one polynomial degree. If $h$ distinct central layers on **one common opposed cylinder** have bounded average run count after separate recounting, and $`h/M\to\infty`$ for the global run count $M$, then every start has a growing positive band, for both native HALF-CLIQUE and K3. The source must be polynomial size and available at every sufficiently large length. At a single length, the positive conclusion uses a smaller graph order. At two runs the smaller graph can retain a constant fraction of the vertices. On the **original** graph the direct conclusion uses at most one NOT. Ordinary polynomial K3 size alone has not furnished the required order.

## Finite answer

Use [Kardeş v1 (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$, $`v=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom v2`$. Use exact nonuniform binary AND and OR, unary NOT including negated literals, free constants, wires and fan-out, and arbitrary depth. Fix one globally exact signed circuit of size $s$ with one order of the NOTs. A run in its ordered distinct keys ends at a fall of the answer, or at the end of the list. Fix the branch words to opposing votes, leaving every labelled graph and every ignored filling free. Count $`k_w`$ runs **separately** at each selected middle-third weight $w$. Write $`R=\sum_w(k_w-1)`$.

For $`k_w\le2`$ or just $`R\le h`$, let $`u\ge2`$, $`160u\le v`$, $`N=\binom u2`$. Every interval of $`1\le\ell\le N+1`$ consecutive edge weights of $`\mathrm{HC}_u`$ has a positive answer if

```math
(2\ell-1)(M-1)\lt h. \qquad (26)
```

Thus for $`M\ge2`$ the guaranteed width from this test, capped at $`N+1`$, is $`\lfloor\lceil h/(M-1)\rceil/2\rfloor`$. A zero bound is vacuous. For $`M=1`$ there is no width restriction beyond fitting the target. On $`\mathrm{HC}_v`$ itself, $`2(\ell-1)(M-1)\lt h`$ gives at most one NOT on each such band, by [the signed estimate (5)](order.md#a-signed-answer-at-the-original-graph-order).

The more precise answer uses $`\Delta\le M-1`$, the smaller of the two worst rank increases on a fixed ignored prefix chain, taking the worst graph for each label separately. For $j$ copies at $`80\lceil\sqrt j\rceil u\le v`$, set

```math
\Gamma=jh-R-(j\ell-1)\Delta,\qquad
\gamma=\frac{\Gamma}{j(h+R)}. \qquad (27)
```

Whenever $`\Gamma\gt0`$, $`T=\lceil8(N+1)/\gamma^2\rceil`$ gives price $`Ts+T(T-1)`$ or $`O(Ts+T\log^2(T+2))`$ for an exact positive answer. Pins are fixed in each test. The result is pointwise on the entire requested band. A shorter or truncated interval follows by containment. Formula (26) takes $`j=2`$. With average at most a fixed $k$ and any $`0\lt\epsilon\lt1`$, a constant $`j\gt(k-1)/\epsilon`$ permits any fitting $`\ell`$ with $`\ell\Delta\le(1-\epsilon)h`$.

## Why the interior keys suffice

1. [Old and new ranks (1)–(5)](order.md). Record the first zero of each drop and the first yes of each run on the selected layer, by **global** rank. Two lists of positive suffix comparisons then count the local rank and the local rank plus the answer. At fixed answer each count moves by at most one per unit change of global rank. Shifting ignored prefixes by $a$ across all the distinct weights costs at most $a$ times the entire rank increase for that graph.
2. [Separate comparisons (6)–(11)](transfer.md). Enable the copies successively. To compare one stage's no with the next stage's yes, move one ignored bit on just one side. They now have identical data, identical ignored prefixes, and one added edge. For the actual test choose a constant ignored prefix using the requested interval endpoint and the **other** words only. Summing the comparisons leaves end loss $R$, pivot losses $`j(\ell-1)\Delta`$ and transition losses $`(j-1)\Delta`$. The positive surplus in (27) gives a gap for some test under every law on pairs. Rounding gives a single exact positive circuit.
3. [Placement (12)–(13)](placement.md). Two membership parts per vertex carry a row and a column. Their cross edge carries one graph bit of exactly one cell. An exact count of selected vertices makes disabled copies harmless. This avoids an ordinary-size assumption on the smaller graph and fits $`N=\Theta(Q/j)`$ at maximal $u$ when $`v/\sqrt j`$ grows. Disjoint data already require $`jN+j-1\le Q`$.
4. [Overlap (15)–(21)](drift.md). A large jump can be charged at most $`k_w`$ in its layer, and affects only nearby anchors. This gives a second test for sparse layers. Under the **separate** [sparse matching lower bound](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#external-inputs), bounded average runs at size $`n^B`$ force $`h/M=O_B(\log n)`$. For every fixed ignored order some graph of each label has $`\Omega_{B,k}(h/\log n)`$ **distinct** rank changes along its ignored chain. This limits the possible source, without supplying it.

## One degree and all large lengths

The following are equivalent, each at a single polynomial degree independent of lengths and starts.

* At every sufficiently large K3 length, one positive answer covers a growing interval of consecutive middle-third layers.
* At every sufficiently large length a globally exact signed K3 order as above has $`h/M\to\infty`$ and $`1+R/h\le n^{1-\delta}`$ for some fixed $`0\lt\delta\le1`$ on one common opposed cylinder.
* At every sufficiently large length such an order has $`M=o(n)`$ and exactly two runs on **every** middle-third layer on every opposed cylinder. One may additionally require the failure of joint grouping (22) for some growing $`d\le\log_2^2 n`$.

**From the second to the first.** Write $`k=\lceil1+R/h\rceil`$ and use $`j=4k`$. For
```math
g=\min(N+1,\lfloor h/(2M)\rfloor)
```
formula (27) has $`\gamma\ge1/(4k)`$ whenever $`g\ge1`$. Indeed $`R\le(k-1)h`$ and $`(4kg-1)\Delta\le2kh`$. Thus $`T\le128(N+1)k^2`$. The same estimates hold for any integral upper bound $k$ on the average.

For each desired graph order $u$ choose the source length as follows.

* For fixed $k$ take $`n=8(80\lceil\sqrt j\rceil u)^2`$. This gives $`n=\Theta_k(N)`$. All ratios in the width formula are evaluated at **this** source length.
* Under the stated power bound, $`j\le8n^{1-\delta}`$. Take $`n=u^E`$ with a fixed integer $`E\gt2/\delta`$. Then $`80\lceil\sqrt j\rceil u=o(\sqrt n)`$, as required.

This gives every start of $`\mathrm{HC}_u`$ at one polynomial degree in $N$, with growing width. For a desired K3 length $b$, take $`u=\lfloor\sqrt{b/8}\rfloor`$ and use the same schedule. Apply [the native selection and majority lift (5)–(8)](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md). The target root has precisely this order. The width fits the middle third eventually, since $`g\le N+1`$. This conversion uses small **verification** circuits for the seed pieces and the positive graph answers. It requires no separate decision-size assumption on the seeds. A subsequence of sources alone gives the finite implications, without all-length coverage.

**Budget.** If the native answer costs $`T_0`$, the native selector uses $`K_N=\lceil N/g\rceil`$ slots and costs $`O(K_N T_0+N^2)`$. For K3 the indexed circuit costs $`S=(N+1)T_0+O(b^2)`$. With $`b_*=O(\sqrt b\,\mathrm{polylog}(b))`$ pieces, [the selector](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/profile.md#cost-model-and-exact-selector) gives
```math
K_b=\lceil b/g\rceil,\qquad
O(K_b b_* S+K_b b_*+b_* b\log^2(b+2)+b^2) \quad\text{gates}.
```
Use $`\lceil\log_2 K_N\rceil`$ and $`\lceil\log_2 K_b\rceil`$ NOTs respectively. Zero is handled separately. For example at bounded average and $`s\le n^B`$ with integral $`B\ge1`$, the native price per start is $`O_k(N^{B+1})`$. Degrees $`B+3`$ and $`B+4`$ eventually cover the entire native and K3 selectors. These are growing additive savings. Meeting a specified smaller integer budget would still require [the actual slot comparison](https://github.com/amcnamara/research-complexity/blob/2dd3882e2c2cb1bb9445ba48af6a63b011f073f8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/budgets.md#test-for-band) at the resulting total degree, using $N$ edge bits at the target root.

**From the first to the third.** Use [the same-length lift](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md#native-selection) to get every K3 start and truncate to a growing $`d\le\log_2^2 n`$. [The second construction (22)–(25)](spread.md) gives the required source with $`M=\Theta(n/d)`$. The third assertion directly implies the second by selecting the whole middle third.

## What the older arguments give

| Input to the argument | Width and dimension | Limitation |
|---|---|---|
| [Endpoint reuse (16)](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/reuse.md) | At least $`\lceil h/M\rceil`$ at the original $v$ for one direction, at the price of one layer list | Requires first coverage or last coverage on each counted layer in that direction |
| [Local window (1)](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md) and [grouping (14)–(16)](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/groups.md#finite-grouping-bound) | For $s'$ selected layers and $K$ joint runs, width up to $`\lfloor s'/K\rfloor`$ on a fitting smaller ballot. For ordinary size $t$ and $m$ inputs the vertex test is $`4t+2(m+1)+2+2\sqrt{K(m+1)}\le v/2`$ | The cap applies to the union. Necessarily $`Km\le Q`$ for those disjoint ballots |
| Separate recounts here | At two runs, (26) on $`u\le v/160`$. More generally (27) or [the overlap test](drift.md) | Needs the same global order and common cylinder. Different cuts at each layer are allowed |

[The first construction](cycle.md) retains a reversed pair even under vertex and ignored permutations. [The second](spread.md) forces $`K=2s'`$ or $`K=\Omega(n/d^2)`$ on **every** nonempty union, even with one ignored filling at a fixed graph weight. Thus all groups with $`s'\ge K`$ have arity $`O(d^2)`$ under that joint extraction. This is a failure of keeping those keys. The examples start from positive bands for growing $d$ and give no function lower bound.

## Remaining decision and attribution

The new sufficient condition puts a power bound only on the **average separate count**. The global count can be nearly linear. The first missing implication from the ordinary source is a single exact order with the required ratio and local counts, or a direct growing positive band. A sublinear global count by itself does not give the local power bound by the subsequence inequality. The [reviewed selected-layer transfer](https://github.com/amcnamara/research-complexity/blob/431647dec11bdb30d7b8823c15a903dfa3833dff/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers/review.md#equivalence-at-both-scales) explains the strength of the positive conclusion. A distinct next test is whether an order already saving a growing number of NOTs can be changed, at one degree, to meet the separate count condition. The direct merger fails even when an effective redesign exists.

Sources include [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), [Lemma 12, Theorem 13 and the separation argument](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12), and [Sheshadri v2, Theorem 17 and Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=30). The changes here are the shifted comparisons of different recounts, the native membership placement, the control on distinct rank changes and the two exact circuit examples. Related [degree variation work](https://github.com/amcnamara/research-complexity/blob/c7f41f6e189f457f70f0576a3a6a701c4ef1c274/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/degree-sweep.md) uses degree multisets of native graphs along a different chain. Here the comparison changes ignored inputs at a fixed graph.

Comparison used the project index on local runs, rank variation, ignored bits and enabled copies. Historical vectors reported stale data. The academic snapshot had partial S2AG CS coverage from November 10, arXiv through December 25 and Crossref to arXiv through July 2026. Offline citation results were incomplete, including a title mismatch for Sheshadri. OpenAlex on December 26 reported five citing records for [Kardeş](https://openalex.org/W7242030351), two for [Sheshadri](https://openalex.org/W7202160021) and zero for [Fathi](https://openalex.org/W7254190665). The first two lists include Fathi. No priority claim or independent verification of this ticket follows.

## Replay and verification scope

[Scales.lean](Scales.lean) checks the two-copy inequality, the general surplus estimate and the offset span constraint from (25). [scales.py](scales.py) checked 48,000 integer widths including 847 tight next-width failures, and 2,160 dimension and price cases. The other six notes state the exact parts checked by their respective Lean and Python files. Lean 4.19.0 at trust zero reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The circuit embeddings, extraction of one deterministic circuit, asymptotic scheduling and interpretation of the probes are hand proofs. Independent review is open.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
for f in Order Transfer Placement Drift Cycle Spread Scales
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/$f.lean")
done
for f in order transfer placement drift cycle spread scales
do
  python3 -B "$dir/$f.py"
done
for f in order transfer placement drift cycle spread result
do
  node graph/github_math.cjs "$dir/$f.md"
done
```
