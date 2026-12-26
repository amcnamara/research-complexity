# The remaining seed cost at the native graph budget

**ROOT · family · conditional upper bound and a restricted obstruction.** The lossless transfer at $`O(n/\log n)`$ rank values remains open. Assuming eventual ordinary K3 size $`n^A`$, the two branches together can use

```math
O\left(\frac{n\log_2\log_2 m}{\log_2 n}\right)
```

rank values at one polynomial price. The earlier [ROOT bound](../sim-root-restrictions/transfer.md#one-inversion-budget-for-the-full-root) had $`\log_2 m`$ in the numerator. The new bound is sharp in order for partitions using the [explicit deletion property](barrier.md#what-the-menu-must-cover) for local seed intervals and adding their level indices. That obstruction allows the surviving witness to change. It does not establish a lower bound for arbitrary ranks.

## What the target requires

Use exact nonuniform circuits with binary AND and OR and unary NOT, including on inputs. Charge each gate once with free constants, wires and fan-out. Require the one K3 answer on the entire cube. Logs are binary. Take the [Kardeş v1, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) family with $`\varepsilon=1`$. Keep the prime, polynomial parameters, tree shape, labelled graph and ignored coordinates at each length. Recall the [length calculation](../sim-root-restrictions/restrictions.md).

```math
\begin{aligned}
L&=\log n,\quad m=\min\{p\text{ prime}:p\ge L^2(\log L)^3\},\quad
\lambda=\log m,\quad \tau=\log\lambda,\\[0pt]
w&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2\sim n/16,\quad
j=\lfloor\log(Q/m)\rfloor,\quad B=2(2^j-1)=\Theta(n/m).
\end{aligned}
```

There are $B$ disjoint seed ballots $`h_m`$ in the two branches, one HALF-CLIQUE ballot $`H_w`$ with threshold $`\lceil w/2\rceil`$, and $`n-Bm-Q`$ ignored bits. Each ballot preserves both endpoints. For a bit $f$ use the minimum width $`w_s(f)`$ of a single rank $`r\in\{0,\ldots,w_s(f)\}`$ with **every** cut of $2r+f$ computable by a positive circuit of size at most $s$. Use infinity when infeasible.

The [opening residual calculation](https://github.com/amcnamara/research-complexity/blob/dbed28ab41a46f455bca64009f442a19ddedf8ba/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-095218-startup.md#how-much-room-remains-for-the-root) applies [Fathi v1, Lemma 7, Theorem 9 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) to this tree. At a proposed budget $`t=O(L)`$ the necessary and sufficient test for eventual polynomial size, allowing a change of degree, is that for some fixed $C$ and all sufficiently large $n$,

```math
B\,w_{n^C}(h_m)+w_{n^C}(H_w)\lt 2^t .
\qquad (1)
```

For necessity, transcript comparisons restrict to interval comparisons for disjoint ballots with additive width. For sufficiency, sum the local ranks and use the positive even and odd cuts at each possible sum, then read out the sum with $t$ NOTs. The [quantitative version](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#model-and-statement) also accounts for a common address circuit. With polynomially many thresholds, buying all fixed cuts at a common degree suffices for the polynomial assertion.

A polynomial native graph circuit with $q$ NOTs and $`R=2^q=O(Q/\log Q)`$ supplies graph width at most $R-1$. Consequently the target $`2^t=O(n/L)`$ under this extra premise is **equivalent** to

```math
w_{n^C}(h_m)=O(m/L)\quad\text{for some fixed }C .
\qquad (2)
```

The necessity follows even from one recursive branch with that many available values, since it has $B/2$ seed ballots. Sufficiency supplies both answers on the same sum of the seed ranks. Width counts the largest rank, so the number of available values includes one more. This target is a scale bound. Taking the same rounded integer cap as the graph can require more precise slack.

## What the new construction buys

For any fixed $`\alpha\gt0`$ set

```math
d=\lfloor\alpha L/\tau\rfloor,\quad D=d+1,\quad
u=\lceil m/D\rceil-1,\quad K=Bu+1,\quad
t=\lceil\log(R+Bu)\rceil .
\qquad (3)
```

Assume $`C(F_n)\le n^A`$ eventually for one $A$. Given an actual native HC circuit of size $S$ with $q$ NOTs at the matched graph length and $R=O(n)$, the resulting K3 circuit uses at most $t$ NOTs and size at most

```math
(t+1)S + O(nL^2) + n^{1+5\alpha/2+o(1)} .
\qquad (4)
```

The two recursive branches alone have $`K=\Theta_\alpha(n\tau/L)`$ available levels. The hypothesis on the graph in (4) does not assert that $S$ is small at a desired $q$. All constants can depend on the fixed parameters. The same choices work at all sufficiently large lengths.

**Seed tables.** Each true input has a yes subset of size at most $`k=\Theta(\sqrt m)`$. The [dictionary construction and size calculation](bands.md#one-degree-on-the-fixed-seed) buy all clipped intervals of $D$ weights. It suffices to avoid one witness while erasing a block of positions. Counting the present positions erased other than the challenged one makes the recursive negative-literal test sound. Buying all dictionaries and sharing by subsets of their indices gives the final term of (4) **over all** $B$ seeds. The [small-length graph restriction](../sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree) supplies ordinary size $`O_A(m^{3A})`$ for this exact seed from the eventual source. Using just the ordinary restriction of size $`n^A`$ at the current length would suffice for polynomiality with an additional factor $`n^A`$ on that term.

**Shared sum.** Assign seed weight zero to rank zero and positive weight $p$ to $`\lfloor(p-1)/D\rfloor`$. The even cuts are weight thresholds. The odd cuts are the clipped entries with starts $iD+1$, which also give the right output at zero. Sort the $Bu$ even bits at positive rank thresholds from all seeds, obtaining $`U_i=[r\ge i]`$ for the sum $r$ through $K-1$. Include the constant $U_0$. Hold all comparator inputs. Local counting and sorting cost $`O(Bm^2+K\log^2(K+1))`$, with $`Bm^2=n^{1+o(1)}`$ absorbed in the last term of (4). The required number of rank values is exactly $`K+R-1=Bu+R`$ in the full range accounting, even at a power of two. Gaps in the graph transcript need no special handling.

**Graph cost and answer recovery.** We use [SYNTH's one-pass comparison](https://github.com/amcnamara/research-complexity/blob/7cd90a9660f9dabd5057ff02d15f62c3504cdf4a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md) and [its combination (3)–(5)](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/result.md) at the width in (3). The $t$ even calls ignore tree answers. At the final odd call, the selected total $`\ell=r+h`$ includes the actual graph transcript $h$. The available array has

```math
D_0(i)=[2^t-1-\ell+h+i\ge2^t]=[r\lt i]=\neg U_i .
```

Thus [GLOBAL's reverse sort](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#combining-the-ballots) supplies complements of every local even bit. For each seed, OR its odd cuts at $2a+1$ masked by the recovered bits $`[r_i\lt a+1]`$, using constant one at $a=u$. Only $`a=r_i`$ can contribute. Feed the two positive trees once, with unrestricted fan-out to their answer slots. Those slots are downstream of the array. No tree answer determines an earlier graph wire.

Beyond the tables and local thresholds this costs at most

```math
(t+1)\big(S+40(K+t)\big)+t+
O\big(K\log^2(K+1)+B\big).
```

Here $`t=O(L)`$ and $`K=O(n)`$, proving (4). The graph construction uses the actual DAG. A shift of a black-box reversed binary address by a unary rank, as in my prior prediction, fails at the carry from $01$ to $10$. GLOBAL's opposed comparisons give a separate $`O(L^2(S+1))`$ graph charge under their interface. Their [equation (6)](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md#comparison-at-the-exact-root-budget) concerns the earlier ROOT cap. SYNTH already uses the new seed tables there to obtain a total seed charge of $`n^{1+o(1)}`$. Count the graph and sorting arguments once under those sources. The new application here spends more on each seed to reduce the number of rank values.

## Consequence and limit

With $`\alpha=1/5`$, (4) costs at most $`(t+1)S+n^{3/2+o(1)}`$. Under the proposed polynomial native circuit with $`R=O(Q/\log Q)`$, (3) gives

```math
t=\log n-\log\log n+\log\tau+O(1).
\qquad (5)
```

The residual loss in the NOT bound is $`\log\tau+O(1)`$. For example, at a larger native budget of order $`Q\tau/\log Q`$ the transfer already preserves the scale. More formally put $`g(N)=N\log\log\log N/\log N`$ for sufficiently large $N$. Under the eventual K3 source, polynomial size at $`2^t=O(g(n))`$ for all large K3 lengths is equivalent to polynomial native size at $`2^q=O(g(Q))`$ for all large vertex counts. The forward implication fixes the other root inputs at $`n=8v^2`$ to obtain HC on $`Q=\binom v2`$ bits. The reverse uses (3)–(4) and $`\tau=\log\log\log n+O(1)`$. In either direction the lengths are within fixed factors.

**Barrier and decision.** [The menu theorem](barrier.md) applies to each true word of weight $p$ in a dense strip. If every set of $d$ missing positions can be deleted within one of $M$ cumulative sets leaving some true word, then $`(\log M)M^{1/d}\gt c/6`$ where $`c=\Theta(L\sqrt\lambda)`$. Thus $`M\le n^C`$ forces $`d=O_C(L/\tau)`$. This includes the guarded recursion and a relaxed coverage condition. Even unequal intervals with this requirement need $`\Omega_C(m\tau/L)`$ local levels. The [proof](barrier.md#proof) uses a single exceptional-set estimate over all relevant tuples before any new input or witness is chosen.

Retire the attempt to reach (2) by choosing better explicit deletion menus alone. A distinct test is whether a seed circuit on a dense interval can avoid demanding all missing literals, while certifying the answer for every false input in the interval. Such a circuit might bypass the deletion condition. An arbitrary rank can also cut across weight levels. Neither possibility is settled here. The small ordinary K3 source alone still leaves a native saving to prove, and the family obligation remains open.

## Attribution and verification

* [Kardeş, arXiv v1, 30 November 2026](https://arxiv.org/abs/2612.00464v1), Section 3 and Lemma 5.1, gives the family and short-band recursion. [Artsemyeu, Hexagon v1, 22 December 2026, Theorem 1.6, p. 4](https://hexagonmath.org/pdf/2612.06086#page=4) and [SparseWindow](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean) already use shared masks and color sets for whole input supports. I checked the [recorded v1 digest](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/sources.md) against the cached public PDF. On a dense interval the upper weight in Theorem 1.6(ii) is of order $m$. The exponent in that estimate contains $`\Theta(d\log(m/d))`$ for $`d=\Theta(L/\tau)`$. Here the relevant size in [the binomial sum](bands.md) depends on a witness, and we charge a positive count for every possible amount erased. This distinction allows dense intervals at this depth.
* The [Cavalar–Kumar–Rossman construction, v2, 5 August 2022, pp. 6–7](https://arxiv.org/pdf/2012.03883v2#page=6), also indexed under its [journal DOI](https://doi.org/10.1007/s00453-022-01000-3), supplies the random polynomial and limited independence. We keep the validity threshold from Kardeş. [Fathi v1, 23 December 2026](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) supplies rank results as cited above. The Kardeş and Fathi PDFs matched the [digest ledger](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/metrics/2026-12-25-circuits/documents.tsv). These uses of preprints and the other tickets do not constitute independent verification.
* Search started at `e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0`. I compared the scoped index, historical evidence and public sources on masks, sparse windows, negation bounds and polynomial images. Offline references and citations used S2AG CS v2 of 10 November 2026, Crossref links and arXiv metadata through 25 December 2026. The two identifiers for the journal paper resolve to shared records. The offline citation graph did not resolve the recent Kardeş and Fathi records to S2AG IDs. I also used the [December citation records](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/metrics/2026-12-25-circuits/citations.tsv) and targeted live searches. Coverage of new preprints is incomplete. Priority is open.
* The [upper proof and replay](bands.md#verification) and [lower proof and replay](barrier.md#evidence) give the commands, assumptions and scope of the three checked Lean declarations. Additionally run `python3 -B margin.py` in this directory. [The interface replay](margin.py) checks 96,480 budgets including 13,714 power-of-two boundaries, 887,228 clipped comparisons and 74,505 terminal rank interfaces with 884,700 individual answer tests. It assumes the specified formula for the last array on the correct total, and tests the positive forward and reverse sorting gates. SYNTH's own checks cover the graph comparison. The asymptotics, probabilistic bounds and full composition remain hand proofs.
