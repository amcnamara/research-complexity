# Where one deletion changes the threshold

**SYNTH · threshold · candidate, December 26, 2026.** The [Cslib transfer](sources.md) gives adjacent feasible budgets for a nonmonotone bit. With any control pair, only the constant-one seed preserves increasingness. Before padding, its lower budget is $F(N)-2$ for every seed of at least two bits. Here $`F(N)=\lceil\log_2(N+1)\rceil`$ counts **all** input bits, including controls. The formal source audit and two local checks are pinned at [a1e38eed9](https://github.com/amcnamara/research-complexity/blob/a1e38eed9c27260269de507e0e7eb650e12d2786/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-prior/sources.md).

**Receiving decision.** The [supervisor's opening record](https://github.com/amcnamara/research-complexity/blob/5ee54717a120cc6657faf7f47e4fbad1ccb01c01/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-26-161346-startup.md) records SEPARATION's prior prediction and the request for its verdict. On December 26 at 16:47:09 UTC, SEPARATION recorded its decision on [the comparison at a1e38eed9](https://github.com/amcnamara/research-complexity/blob/a1e38eed9c27260269de507e0e7eb650e12d2786/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-prior/sources.md). It accepted the fixed-ratio exclusion for increasing polynomial sources from Kardeş §5 and identified the predicted Cslib mismatch at $100\le110$. The signed history escapes this exclusion because its ratio of input length to transcript count grows quadratically in its seed length.

**Further consequence for SEPARATION.** Apply the [band bound](bands.md) even **before** trying to make the bit increasing. If an ordinary polynomial source still has bounded falls per chain, no hard sequence at budget $r$ can have $`N=O(2^r)`$. An increasing target with a polynomial signed circuit also needs the ratio of distinct negative input variables to $`2^r`$ to diverge along such a sequence. The [receiving argument](https://github.com/amcnamara/research-complexity/blob/e34279c89142ed8efe2902c2b73ab9edcc144afc/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-one-fall/lift.md#L49-L57) separately rules out producing an increasing extension through small auxiliary circuits within the old lower NOT budget, conditional on the history argument. For more expensive encodings the open test is a polynomial-size source and a lower bound against every redesign at the same raw length. The receiving verdict covers the earlier comparison only. Independent review and priority remain open.

## The two sides of a power of two

Use the [same exact gate model](bands.md). A budget is feasible if some finite circuit meets it. Let $`M=2^r`$. The following statements compare different sets of lengths.

| Length | Budget $r$ | Evidence |
|---|---|---|
| $N=4M-1$ | $F(N)-2$ | [Kardeş, Theorem 6.1](https://arxiv.org/pdf/2612.00464v1#page=11) gives an unconditional lower bound at large such lengths in the nonmonotone model. |
| $N=2M$ | $F(N)-2$ | Existence of one NP family feasible at all these lengths with no polynomial bound there is equivalent to $`\mathrm{NP}\not\subseteq\mathrm{P/poly}`$, as shown below. |
| $N=2M-1$ | $F(N)-1$ | [Theorem 6.3](https://arxiv.org/pdf/2612.00464v1#page=13) applies under containment when feasible. Alternation from one on a maximal chain makes this budget infeasible. |

In particular the $F-2$ budget **increases by one** going from $`2^p-1`$ to $`2^p`$. A proof of both feasibility and the stated size lower bound at every sufficiently large length, as suggested by [Kardeş, Theorem 1.4(i)](https://arxiv.org/pdf/2612.00464v1#page=3), would imply noncontainment by the second row. The proof of Theorem 6.1 sets the function to zero away from the first row. This observation limits what follows from that proof. It does not refute the stronger existence claim.

### Conditional upper bound

Assume $`\mathrm{NP}\subseteq\mathrm{P/poly}`$. Fix a positive integer $h$. On lengths with $`N+2\le2M+2h`$, every single-output family of polynomial ordinary size has one polynomial bound at budget $r$ on the lengths where that budget is feasible. We may assume $M=O(N)$, since Fischer's ordinary compiler suffices once $`M\ge N+1`$.

Write $`w=|x|`$ and let $`d_x`$ be the maximum falls on an increasing chain to $x$. Feasibility gives $`d_x\lt M`$ by counting NOT transcripts. Use the rank of Kardeş §6 with an integer shift,

```math
J(x)=\left\lfloor\frac{w+1-f(x)}2\right\rfloor,\qquad
R(x)=\max\{d_x,J(x)-h\},\qquad S(x)=2R(x)+f(x).
```

On a comparable pair the numerator defining $J$ cannot decrease and rises by at least two on a fall. Thus $`d_x\le J(x)`$. Both rank terms increase strictly across falls. Since $`J\le M+h-1`$, we have $`0\le R\lt M`$, $S$ increasing and

```math
w-2h\le S(x)\le w+1.
```

Each cut $`[S\ge t]`$ is confined to weights $`t-1,\ldots,t+2h-1`$, clipped to the cube. For a supplied circuit description, the existence of a chain ending at $x$ with at least a specified number of falls has an NP witness of at most $N+1$ words. Under the assumption, hardwiring the circuit gives polynomial ordinary size for all these predicates with **one** degree bound. They and $f$ give ordinary circuits for all cuts. Apply [Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) to their constant-width intervals and use the [shared search](bands.md#counting-only-the-falls-inside-each-band) with $M$ slots.

At $N=2M$ take $h=1$. The rank from Kardeş §6 still fits because $`\lfloor(2M+1)/2\rfloor=M`$. The earlier [rank controls](https://github.com/amcnamara/research-complexity/blob/890b744de34558230e5fec366c625406c0b73ff5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain/controls.md) distinguish this rank from a circuit transcript. At $N=2M+1$ the same formula with $h=1$ already overflows on the constant zero function at the top, even though that function is cheap. Increasing $h$ to two repairs this case. Growing $h$ incurs a growing degree in this argument.

### Converse with the exact minimum

Suppose $`\mathrm{NP}\not\subseteq\mathrm{P/poly}`$. For $`N\ge2`$ take $r=F(N)-2$ and $`M=2^r`$. Two selector bits leave $N-2$ payload bits. A monotone output $H$ on the payload uses the largest graph order $v$ with $`\binom v2+v\le N-2`$. Take one input per edge and $v$ independent flags. Accept when for some $j$ flag $j$ is on and the graph has a clique of size at least $j$. Ignore leftover bits. Define one output by

```math
\begin{aligned}
f_N(00,x)&=0, & f_N(01,x)&=H(x),\\[0pt]
f_N(11,x)&=1, & f_N(10,x)&=\left[\sum_{i=1}^{2M-2}x_i\equiv0\pmod2\right].
\end{aligned}
```

Set the one-bit case to zero. The parity part fits since $`2M\le N`$. The two middle settings are incomparable. A chain can see at most one of them and cannot fall on entry from zero or exit to one. The parity branch attains exactly $M-1$ falls. By [Markov's theorem](https://doi.org/10.1145/320941.320945) the minimum NOT count is $r$ for every $`N\ge2`$.

The family is in NP. Any graph on $u$ vertices with clique demand $`2\le j\le u`$ embeds on the next power-of-two length accommodating its edges, flags and selectors. This costs $`O(u^2)`$ bits. Isolate extra vertices, select $01$ and set only flag $j$. A polynomial circuit bound even just on the powers of two would give polynomial circuits for [CLIQUE](https://doi.org/10.1007/978-1-4684-2001-2_9) and hence containment. Conversely, under containment the upper bound above applies to all feasible NP families. This proves the equivalence with failure of **any polynomial bound** along powers of two. It gives no eventual stretched-exponential lower bound, and no claim of a polynomial source one gate higher for this witness.

## Dropping the containment assumption near the same lengths

A separate sufficient condition uses only ordinary polynomial circuits for $f$. Let $`N\ge 2M`$ and $`\delta=N-2M+2`$. Take $`0\le k\lt N`$ with $`k=O(\log N)`$. Suppose

```math
\max_{|x|=k}\big(2d_x+f(x)\big)\le k+1-\delta.
```

Use the least score $`2d_x+f(x)`$ up to weight $k$. Above it use the least integer at least $`w-\delta`$ of parity $f(x)$. The lower score is increasing. The upper score lies between $`w-\delta`$ and $`w-\delta+1`$, so it is increasing, fits below $2M$ and starts at or above the lower score. Cuts above $`k+1-\delta`$ need only a single weight layer of $f$. Earlier cuts are one above weight $k$.

For the latter cuts make an ordinary circuit for the lower comparison on weights up to $k$. Write $s$ for the ordinary size of $f$. At most $k$ ones are present. Number them by prefix counts and form all $`2^k`$ subwords obtained by retaining subsets of the numbered ones. Missing positions are harmless zeros. Evaluate $f$ on each. In subset order compute the largest fall count by maximizing over immediate predecessors and adding the fall across the last edge. Every strict chain can be refined without losing falls. Repeated words contribute zero. This uses $`2^k\mathrm{poly}(N,s)`$ ordinary gates. Force one above $k$. The resulting function is increasing on the whole cube.

For $`k\ge1`$, [Artsemyeu's colored band](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L1029-L1040) at $a=0$, $d=k$ multiplies a polynomial in the ordinary cost and $N$ by $`72^k`$. This is polynomial for any fixed logarithmic coefficient. At $k=0$ use the value at zero and an OR. The same shared search gives $r$ NOTs. This is a nonuniform circuit argument. In particular when both $`N-2M`$ and the maximum fall count $d$ are $`O(\log N)`$, choose $`k=2d+\delta`$ eventually. Arbitrary behavior above the cutoff is allowed whenever the displayed prefix condition holds. Even parity throughout the prefix fails it.

## Scope and replay

[Sources and versions](sources.md#verification-and-priority) cover the nearest public statements. The bounded-fall construction and threshold deductions are hand arguments. Independent review and priority are open. No lower bound at the registered [threshold](../../../../../../OBLIGATIONS.md) has been proved.

* [Bands.lean](Bands.lean) checks the seven indicated finite lemmas and reports the imported colored-band theorem. [Boundary.lean](Boundary.lean) checks the chain inequality, rank bound, strictly increasing rank at falls and score window for the full $`N+2\le2M+2h`$ range. Only `propext`, `Classical.choice` and `Quot.sound` occur in the printed axiom sets. The circuit cost analysis, complexity-class implications, parity construction and sparse-prefix application include unformalized steps.
* [check.py](check.py) checked all 2,122 truth-table and consecutive-partition combinations through three bits, including 13,270 cuts, with 1,080,815 binary gate evaluations and 3,800 NOT evaluations across the bit-parallel circuits. At two and four bits exactly 23,766 of 65,552 tables were feasible at $F-2$ and the shifted rank fit exactly those. Further controls tested 44 selector examples, 512 sparse-prefix joins, the three-pair attachment and disjoint bands with incompatible maximizing chains. These finite tests establish no asymptotic lower bound.

Use the upstream pin, environment and `ticket` variable in [the build notes](sources.md#verification-and-priority).

```sh
python3 -B "$ticket/check.py"
lake build CslibFrontier.Computability.Circuit.Boolean.SparseWindow
lake env lean --trust=0 -DwarningAsError=true "$ticket/Bands.lean"
lake env lean --trust=0 -DwarningAsError=true "$ticket/Boundary.lean"
```
