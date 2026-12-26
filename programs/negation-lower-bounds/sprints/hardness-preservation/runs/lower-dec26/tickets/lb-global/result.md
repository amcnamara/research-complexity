# When does a lower bound for K3 force one for its root?

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** Fix the [K3 benchmark](../../../../../../../negation-bounds.md) with one exact output, binary AND and OR, unary NOT including on inputs, free constants, wires and fan-out. Every gate in a nonuniform DAG counts once. Depth and redesign are unrestricted. Let $`C_q(f)`$ be the minimum total size with at most $q$ NOTs. Let $`F_n`$ be K3 and $`H_w`$ its actual HALF-CLIQUE ballot on $`Q=\binom w2`$ edge inputs, where $`w=\lfloor\sqrt{n/8}\rfloor`$. All logarithms are binary.

## Reverse transfer

Write $`L=\log n`$, $`\sigma=n\log L/L`$. On **any** set of sufficiently large lengths with $`q=O(\log n)`$ and $`2^q\ge\eta\sigma`$ for some fixed $`\eta\gt0`$, we obtain

```math
C_q(H_w)\le C_q(F_n)
\le \big(C_{q-1}(H_w)+1\big)\,n^{1+1/(4\eta)+o(1)} .
\qquad (1)
```

Thus if K3 at $q$ beats every fixed power on those lengths, its graph ballot at $q-1$ must also beat every fixed power, at the corresponding triangular lengths and budgets. If a triangular length repeats, the statement is per matched pair. The two length measures are within constant factors. The first inequality is the usual restriction setting the two branches to opposite endpoints. The second is the reverse implication on **size** with one additional NOT for K3.

There is a finer statement when ordinary HC size is polynomial at **all** large vertex counts. If $`2^q/\sigma\to\infty`$, then on the matched lengths

```math
C_q(F_n)\le C_{q-1}(H_w)\,n^{o(1)} .
\qquad (2)
```

In particular, a common fixed upper size power at $q-1$ for the root on **all** large ambient lengths transfers with only a vanishing exponent loss in this range. That hypothesis gives the required ordinary HC sizes by taking $`n=8w^2`$. A thin set of lengths by itself does not give those smaller family members. Equation (1) needs no such closure.

**Decision.** The known lower comparison is unchanged by this ticket. A stronger K3 lower bound in the range of (1) would require hardness for the graph at one fewer NOT. There is no further superpolynomial cost solely from fitting the local computations into a common circuit once their widths add up correctly. Below this range the first missing estimate is the **width at polynomial positive cost of one actual seed**, together with the remaining width of the root.

## What one circuit enforces

1. [Addressed thresholds](address.md). In a circuit of size $s$, read the $q$ NOT inputs as an integer $R$, retaining gaps. One positive circuit of size at most $s+3q+1$ computes every threshold of $2R+F$ with the complemented threshold bits as inputs. A single sweep suffices even for adaptive NOT inputs. Conversely $q+1$ copies and $q$ NOTs suffice to realize any such joint test as a circuit for the answer with that transcript. This is a condition on a choice made **before** seeing restrictions.
2. [EVEN control](bands.md). At the published two-rank weight bands with $p$ retained NOTs, any polynomial point history allowed by the cited strategy admits both cheap and expensive joint completions. For the expensive choice a single evaluator costs a factor $`\Theta(2^p)`$ more than the maximum separate cost. This comparison uses the even cuts on every EVEN host, and the full score on the cycle control. For a hard host the cheap alternative only guarantees the prescribed rank and the observed answers. An expensive prescribed rank alone cannot rule out a cheap output circuit.
3. [One tree, two local prices](sum.md). Suppose $t$ is the number of seed ballots and $`M=2^q-1`$. A single K3 circuit supplies intervals of the **same** numerical rank. It implies widths $u,v$ for the identical seed and graph, respectively, with $`tu+v\le M`$. A width $u$ means a rank from zero through $u$ and positive comparisons of twice that rank plus the answer. The restricted tests can share one selectable gate list. Conversely any local choices satisfying the width inequality at polynomial price suffice at polynomial size for $`q=O(\log n)`$. The quantitative construction uses at most $`(q+1)(1+\lceil\log(v+1)\rceil)`$ copies of the graph comparison, even if $v$ is nearly linear. Seed cuts and their sorting network are reused. It needs no fixed continuation, hidden branch selectors or exposed auxiliary outputs.

## Proof of the transfer

**Local seed size.** Write $m$ for the least prime at least $`L^2(\log L)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$ and $`t=2(2^j-1)`$. These are the [Theorem 3.2 parameters, with the integer in equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). In particular

```math
tm\le 2Q\le n/8,\qquad tm=\Theta(n),\qquad
\log m=(2+o(1))\log L.
\qquad (3)
```

The exact fixed seed $`h_m`$ has ordinary size $g$ at most $`s=C_{q-1}(H_w)`$ even if that bound is known at this one length only. To see this, use the [published ROOT restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree) for the given seed. Its compatibility graph has polynomially many vertices in $m$. The seed's coefficient witnesses and image checks are represented by a polynomial-size Boolean verifier. A clique selects consistent local gate assignments, the accepted output and input choices, with one anchor edge per asserted input controlling inclusion in the supplied word. Padding gives an even vertex count $`w'=\mathrm{poly}(m)`$ and threshold $w'/2$. No claim of efficient discovery of witnesses is involved.

For clarity about lengths, $`w'\lt w`$ eventually. Add $`\lceil w/2\rceil-w'/2`$ mutually joined vertices adjacent to the old graph and leave the remaining new vertices isolated. The required clique exists exactly when the old threshold was met. This fixes all new edge bits to constants. Thus a circuit on the actual root restricts to one on the actual seed with no gate increase. Under the stronger hypothesis for (2) the ordinary circuit at $w'$ itself gives $`g=m^{O(1)}`$. Neither step changes the admissible seed choices.

**Using a specified amount of spare width.** More generally, suppose the graph has a joint comparison of size $A$ for rank at most $v$ and put $`\Delta=M-v`$. Take

```math
D=\left\lfloor\frac{m}{\lfloor\Delta/t\rfloor+1}\right\rfloor+1,\qquad
r_i(x_i)=\left\lfloor |x_i|/D\right\rfloor,\qquad u=\lfloor m/D\rfloor .
\qquad (4)
```

This is the smallest positive integer thickness for which $`t\lfloor m/D\rfloor\le\Delta`$. Indeed the inequality is equivalent to $`m\lt D(\lfloor\Delta/t\rfloor+1)`$. The band of weight zero counts. For $`\Delta\gt0`$, (3) gives $`D\le1+n/(8\Delta)`$.

The even cuts for a seed are weight thresholds. The odd cut at $2a+1$ equals the seed on $`aD\le |x_i|\lt(a+1)D`$, zero below and one above. Apply [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) to the interval truncated at $m$. We need the price with identical subcomputations shared. Produce both signs at each gate of the ordinary seed circuit by positive gates on the two input polarities, at most doubling its size. For an interval $[a,b]$ replace the negative literal at position $i$ by the clipped seed with that position cleared and one fewer layer $[a,b-1]$, or by the weight threshold at $a$ on all other bits when $a=b$. On an accepted word of the interval, clearing any zero preserves acceptance, so the substitutes dominate the actual negative literals. On a rejected word there, clearing any one preserves rejection and drops weight below $b$, so they are bounded above by the actual literals. Monotonicity in those wires gives the correct answer in both cases. Clip outside the interval by two weight thresholds. The recursion has depth at most $D$. Each node costs $`O(g+m^2)`$ gates with a shared weight table and one substitute per distinct literal. At the last layer compute all prefix and suffix weight thresholds once. For each omitted position OR over the $a+1$ splits of $a$ between the prefix and suffix, taking the AND of the two corresponding thresholds. The tables and all splits together cost $`O(m^2)`$.

Use the [cleared-set count in the EVEN control](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md#a-genuine-retained-upper-bound-for-the-control). Keep all $m$ positions and ground the ones already cleared. For each starting interval, at a given depth the same set of cleared coordinates gives identical remaining bounds and identical data wires, in every order. Repeating a coordinate just advances the depth. Use one node per such pair of depth and set. There are at most $`(m+1)U_m(D)`$ nodes per interval, where

```math
U_m(D)=\sum_{i=0}^{\min(m,D)}\binom mi .
```

This works through $D=m+1$ and for the last truncated band. The [combination bound (3)](sum.md#model-and-statement) only uses fixed seed cuts. Charge each of the $`t(2u+1)=O(n)`$ tests separately. For **any** positive thickness with $`K=tu\le\Delta`$, using $`K\le tm`$ gives

```math
C_q(F_n)\le O\big((q+1)^2(A+n+q+1)\big)+
O\big(n\,m^{O(1)}U_m(D)(g+1)\big).
\qquad (5)
```

For fixed $`\lambda\gt0`$ suppose $`D\le r=\lceil 1+\lambda L/\log L\rceil`$. Eventually $`r\lt m/2`$, so

```math
U_m(D)\le(r+1)(\mathrm e m/r)^r,\qquad
\log(m/r)=(1+o(1))\log L .
```

Here $`\mathrm e`$ is Euler's number. Thus $`m^{O(1)}U_m(D)\le n^{\lambda+o(1)}`$. With $`\Delta\ge\delta\sigma`$ for fixed $`\delta\gt0`$, take $`\lambda=1/(8\delta)`$ by (3) and (4). If $`\Delta/\sigma\to\infty`$ then every fixed positive $`\lambda`$ eventually works, giving a factor $`n^{o(1)}`$.

**One integer step.** A graph circuit of size $s$ at $q-1$ NOTs gives $`A\le s+O(q+1)`$ with $`v=2^{q-1}-1`$ by the [address lemma](address.md), padding the rank by one leading zero. Then $`\Delta=2^{q-1}`$. Take $`\delta=\eta/2`$ and $`g\le s`$ in (5) to get (1). Under (2)'s stronger premise the seed contribution is $`n^{1+o(1)}`$. For any edge, take a graph consisting of a threshold-sized clique through that edge and isolated vertices. Deleting the edge changes the answer, so every edge is relevant. Connectivity of the output cone with fan-in at most two forces at least $Q-1$ binary gates, so $`s=\Omega(n)`$. This absorbs that contribution and proves (2).

## Comparison at the exact ROOT budget

Assume ordinary polynomial K3 size on all large lengths as in the [ROOT transfer (2)](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/transfer.md#one-inversion-budget-for-the-full-root). By restriction at $`n=8w^2`$ this supplies the ordinary HC premise used for (2) here. Take a graph circuit of size $S$ with $p$ NOTs and $`2^p=O(n)`$. Define

```math
D_0=\lfloor L/\log m\rfloor,\quad B_0=\lceil tm/D_0\rceil,\quad
q_*=\lceil\log(2^p+B_0-1)\rceil .
```

The cited transfer gives $`O(n^3+2^p(S+1))`$ gates. At **the same integer cap**, we get

```math
C_{q_*}(F_n)\le O\big((\log n)^2(S+1)\big)+n^{3/2+o(1)} .
\qquad (6)
```

Indeed take $`D=D_0+1`$ in (5). Then $`K=t\lfloor m/(D_0+1)\rfloor\lt tm/D_0\le B_0`$. With $`v=2^p-1`$ this gives $`K+v\le B_0+2^p-2\le 2^{q_*}-1`$, including the case of no rounding slack. The graph comparison costs $`A\le S+O(q_*+1)`$. We have $`g=m^{O(1)}`$ and $`D=(1/2+o(1))L/\log L`$. Apply the cleared-set estimate with every fixed $`\lambda\gt1/2`$ to get (6). Two savings enter separately. The graph comparison avoids buying a copy per graph rank, and repeated clearings need one copy per set and depth. This sharpens the gate estimate while leaving the qualitative equivalence in ROOT unchanged.

**First failure.** If $`\Delta=o(\sigma)`$ then (4) has $`D=\omega(L/\log L)`$, since $`D\gt mt/(\Delta+t)`$, $`tm=\Theta(n)`$ and $`t=o(\sigma)`$. The estimate from Lemma 5.1 no longer guarantees polynomial price. Even the literal table keeping one slot for every set of cleared positions through depth $D-1$ has superpolynomially many slots. For each fixed $`c\gt0`$ take $`k=\lceil cL/\log L\rceil`$. Eventually $`k\lt D`$ and $`\binom mk\ge(m/k)^k\ge n^{c-o(1)}`$. This limits the table count only. It gives no lower bound on a circuit free to avoid or identify those entries. In particular the [matching-based common budget comparison](https://github.com/amcnamara/research-complexity/blob/533d860dced24293b086eba38cea5f084440c972/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md) lies below this reverse-transfer range. Its external lower bound is not an input here.

## Verification and credit

* The [primary Kardeş preprint](https://arxiv.org/abs/2612.00464) is v1, dated 27 November and posted 30 November 2026. Lemma 5.1 is the external band estimate used above. [Fathi v1](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), working paper dated 23 December 2026, already supplies individual cuts, additive quota width and polynomial rank summation in Lemmas 7–8, Theorem 9 and Proposition 11. The qualitative width comparison follows by iteration. The [simulation supervisor’s independent application](https://github.com/amcnamara/research-complexity/blob/dbed28ab41a46f455bca64009f442a19ddedf8ba/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-095218-startup.md#how-much-room-remains-for-the-root) also gives that equivalence and its rounding consequences. That report appeared after the quantitative comparison was queued. Count the shared qualitative step once. The addressed size accounting, sharp fixed-rank control, opposed comparisons and reverse K3 transfer are the deductions tested here. The [published ROOT return](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/result.md) supplies the seed restriction and independently obtains transfer at the same capacity scale. The comparison (6) uses its exact cap and the earlier EVEN table count. No additional credit is claimed for those inputs.
* Starting revision `12d06029a8b742afed3039fd75b90b930d2a3ca0`. On 26 December I searched the program and historical indexes, public text and Lean declarations, including transcript cuts, variable thresholds, shared rank and monotone queries. Some semantic collections were stale. The offline graph covered S2AG CS v2 dated 10 November 2026 with citing years from 2020, Crossref to arXiv through July 2026 and arXiv changes through 25 December. I checked references and citations under the Kardeş and Fathi identifiers and selected related preprints and proceedings. Recent local IDs were unresolved or inconsistent, including a mismatched Sheshadri title. Live OpenAlex records [for Kardeş](https://api.openalex.org/works/W7242030351) and [for Fathi](https://api.openalex.org/works/W7254190665) had five and zero citing records respectively. I checked the three primary PDFs used across the notes against the [digest ledger](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/metrics/2026-12-25-circuits/documents.tsv). Search and proof work were interleaved. Priority is unresolved.
* Run `python3 -B slack.py` in this directory. [Arithmetic replay](slack.py) checks 238,260 small width triples and 55 K3 length and budget pairs plus 35 exact ROOT budget matches with $`32\le\log n\le2048`$. From the repository root run the command below. [Slack.lean](Slack.lean) checks minimal positive thickness, feasibility, the exact one-bit allocation and the strict integer width bound in (6). Its four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Together with [Sweep](address.md#verification) and [Sum](sum.md#attribution-and-verification) this gives 12 checked declarations on Lean 4.19.0. The circuit transformations, asymptotics and counting arguments have hand proofs and finite controls. No independent review or end-to-end formalization is claimed.

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/Slack.lean)
```

**Next decision.** Retain the joint test for size-sensitive transfers. Park arguments asking only for an expensive choice of rank or a cost of assembling independently feasible ballots beyond every polynomial. Reopen at spare width $`\Theta(n/\log n)`$ for a proof controlling the seed cuts with a common polynomial exponent, or for a lower bound on the minimum combined width over all choices. This return does not change the proof register's standing or claim a class separation.
