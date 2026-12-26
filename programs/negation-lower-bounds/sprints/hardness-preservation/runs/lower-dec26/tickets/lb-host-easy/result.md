# How close can the branches come to the native witness?

**HOST · candidate for the comparison obligation.** Both constant roots have the same polynomial feasibility test at each NOT budget. Assuming one polynomial bound on ordinary size, both admit exact circuits at

```math
q_{\rm band}=B(n)+\log_2\log_2\log_2 n+O(1),
\qquad
B(n)=\lfloor\log_2 n\rfloor-\lfloor\log_2\lfloor\log_2 n\rfloor\rfloor .
```

The [new method bound](barrier.md) matches this to a bounded additive term for a class of adaptive constructions using simultaneous cofactor signals. It covers changes of signed source, partial erasure, asymmetric choices near a weight and certain local shortcuts. At $`B(n)+O(1)`$ the method already needs a superpolynomial price. **Whether the branches themselves are hard at the native witness remains open.** A general upper construction has no obligation to supply these signals.

## Lengths and premises

All logs below are binary. Use the [fixed family at the previous HOST revision](https://github.com/amcnamara/research-complexity/blob/4cc1215976375bb39b1e872816bf5e0d83751d69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output) and [Kardeş v1, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). Set

```math
\begin{aligned}
L&=\log n,\qquad \ell=\log L,\qquad
m=\min\{p\text{ prime}\mid p\ge L^2\ell^3\},\\[0pt]
w&=\lfloor\sqrt{n/8}\rfloor,\qquad Q=\binom w2,\qquad
j=\lfloor\log(Q/m)\rfloor,\qquad t=2(2^j-1).
\end{aligned}
```

Each occurrence is the same seed $h$ on $m$ bits, using a fixed admissible [Cavalar–Kumar–Rossman choice](https://arxiv.org/pdf/2012.03883v2#page=11) of $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ with $`k/2-c\log m=\Omega(k)`$. It accepts when the input contains the image of $`1,\ldots,k`$ under some polynomial of degree below $c$ over the prime field and that image has at least $`\lceil k/2\rceil`$ distinct values. No choice varies with a circuit. Write $`T_0=h`$ and $`T_{i+1}=\mathrm{Maj}_3(T_i,T_i,h)`$ on disjoint blocks. For $`a\in\{0,1\}`$ replace the graph ballot by $a$. Then

```math
F_0=T_{j-1}(X)\land T_{j-1}(Y),\qquad
F_1=T_{j-1}(X)\lor T_{j-1}(Y).
```

Each branch uses $`m(2^j-1)`$ bits. Keep the $`n-tm`$ ignored bits including the $Q$ original graph slots. Thus $`tm=\Theta(n)`$ and $`tm\le2Q\le n/8`$. The previous [exclusion at the tree depth](../lb-host/family.md#why-the-original-depth-survives-any-independent-root) survives for both.

Charge each binary AND, binary OR and unary NOT, including input negations, once in a nonuniform DAG. Depth and fan-out are unrestricted. Constants and wires are free. One output must be correct on the entire cube. Each branch and each seed can be exposed by fixing its siblings to the appropriate endpoints. Thus ordinary polynomial size of either control in $n$ implies $`C(h)\le n^A`$ eventually at one fixed $A$. Conversely $t$ copies and $`O(t)`$ more positive gates suffice for either control. The same assumption on the full K3 family implies the seed hypothesis as well. There is **no** unconditional ordinary polynomial upper bound asserted here. Even the trivial $`m^c`$ enumeration price has log of order $`L\ell^{3/2}`$.

## Exact polynomial criterion without a method hypothesis

Let $`u_A(n)`$ be the least width of a single nondecreasing integer rank $r$ on the seed, ranging from zero to at most that width, with **each** threshold of $`2r+h`$ computable by a positive binary circuit of size at most $`n^A`$. Put $`u_A=\infty`$ if necessary. Even thresholds test the rank. Odd thresholds give clipped answers. The same exponent applies at all addresses and lengths.

Fix any common length set and $`0\le q=O(L)`$. The following eventual statements on that set are equivalent.

1. Either one of $`F_0,F_1`$ has polynomial size with at most $q$ NOTs.
2. Both do, with a common polynomial bound.
3. For some fixed $A$,

```math
t\,u_A(n)\le 2^q-1. \qquad (1)
```

Here and below big-O overheads allow enlarging a fixed exponent once. The polynomial from one direction need not have precisely the same degree as the polynomial in the converse.

**Necessity.** This is also the quota-vote specialization of [Fathi v1, Lemmas 7–8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). For a circuit of size $s$ use the [GLOBAL comparison](../lb-global/address.md) for the binary rank of the NOT inputs, of positive size at most $`s+3q+1`$ including the address logic. Its initial interval is $`[0,M]`$ for $`M=2^q-1`$. Fix the ignored bits.

* For OR fix the second branch low and take $z$ the maximum rank on first-branch no inputs on that face. Give the first branch $`[0,z]`$. Fix the first branch at an attaining no input. The second branch retains $`[z,M]`$ by monotonicity.
* For AND fix the second branch high and let $p$ be the minimum rank on first-branch yes inputs there. Give the first branch $`[p,M]`$. Fix the first at an attaining yes input and give the second $`[0,p]`$.

On each selected face ranks below the interval force no and those above force yes. Continue by the [GLOBAL majority split](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals). This gives all $t$ seed intervals with total length at most $M$. For $`[l,b]`$ clip to that interval and subtract $l$. Its nontrivial score thresholds are the original thresholds shifted by $2l$, on the specified face. Each has the same polynomial price. The shortest interval proves (1). No disjointness of the original gate lists is presumed.

**Sufficiency and addressing.** Take $`u=u_A`$, $`K=tu`$. Materialize the $u$ positive rank thresholds and $`u+1`$ odd cuts per seed. For a maximum per-cut price $S$ the total charge including readout is

```math
t(2u+1)S+O\big((q+1)^2(t+K+q+1)\big). \qquad (2)
```

This is the graph-free case of [GLOBAL's combination bound](../lb-global/sum.md#combining-the-ballots). Sort the $K$ even outputs to obtain all thresholds of their sum. A binary search to depth $`\lceil\log(K+1)\rceil\le q`$ uses at most one NOT per depth. At each depth OR the split thresholds masked by the one-hot activity flags, complement the common answer once and route both signs. Padding to the next power of two costs $`O(K+1)`$ gates in total. The selected sum supplies complements of the sorted bits by prefix OR on the one-hot leaf flags. Reverse the comparators with the saved forward inputs. Given $`l=x\land y`$ and $`b=x\lor y`$, one recovers $`\neg x=\neg b\lor(y\land\neg l)`$ and symmetrically for $y$. For each seed OR the odd test at $i$ gated by the recovered complement of $`[r\ge i+1]`$, for $`0\le i\le u`$. Only $`i=r`$ can contribute. Apply the given positive trees and the appropriate final AND or OR. No hidden NOT is needed for address selection. For $`K=0`$ the odd test alone gives each answer. This proves (2) and both outputs can even share all but their last gates. We price them individually.

## The two prices at the same length

Take $`D=\lfloor L/\log m\rfloor`$, $`r(X)=\lfloor |X|/D\rfloor`$, $`u=\lfloor m/D\rfloor`$ and

```math
q_{\rm band}=\lceil\log(tu+1)\rceil .
```

The even cuts are ordinary thresholds. Each odd cut is zero below its interval, agrees with $h$ there and is one above. By [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) and [ROOT's local calculation](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/transfer.md#why-both-recursive-inputs-can-use-growing-bands), each costs $`O(m^D(C(h)+m^2))`$. In particular $`m^D\le n`$ and $`t(2u+1)=O(n)`$. Equation (2) gives a common $`O(n^{A+2})`$ bound for $`C(h)\le n^A`$, $`A\ge1`$. The address term alone is $`O(nL^2)`$. Memoizing by cleared sets gives the sharper $`n^{A+3/2+o(1)}`$ total using [GLOBAL (5)–(6)](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md#proof-of-the-transfer), since the binomial sum through $D$ is at most $`n^{1/2+o(1)}`$. The same shared readout serves all the seeds.

The [SYNTH conversion to ambient lengths](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) uses the existing HALF-CLIQUE theorem with $`Q\le n\le32Q`$ eventually. It excludes through $`q_*=B(n)-d(n)`$ for K3 with the actual graph at the root, where $d$ can be any integer loss tending to infinity with nonnegative budget. Its displayed choice is $`d_0=1+\lfloor\log(1+\lfloor\log\lfloor\log n\rfloor\rfloor)\rfloor`$. The loss absorbs constants depending on the excluded size exponent. On these **same** ambient lengths,

```math
\begin{aligned}
D&=\Theta(L/\ell),&
tu&=\Theta(n\ell/L),\\[0pt]
q_{\rm band}-B(n)&=\log\ell+O(1),&
q_{\rm band}-q_*&=\log\ell+d(n)+O(1),\\[0pt]
q_{\rm band}-(B(n)-d_0)&=2\log\ell+O(1),&
q_{\rm band}-j&=\ell+4\log\ell+O(1).
\end{aligned}
```

Thus the cost above the displayed witness is twice the triple logarithm up to a bounded term. No agreement with the native lower budget follows. One needs $`u_A\le\lfloor(2^{q_*}-1)/t\rfloor`$ at one degree for a polynomial upper bound there. For $`d_0`$ the allowance is $`\Theta(m/(L\ell))`$. The weight construction uses a factor $`\Theta(\ell^2)`$ more width.

## What would decide the unrestricted comparison?

1. A polynomial upper bound at $`B(n)+O(1)`$ exists for either control exactly when $`u_A=O(m/L)`$ eventually for some fixed $A$. An upper bound at **some** budget $`B(n)-d(n)`$ with diverging $d$ exists exactly when $`u_A=o(m/L)`$ eventually for some fixed $A$. Use (1) and $`2^{B(n)}=\Theta(n/L)`$. In the converse take $`q=\lceil\log(tu_A+1)\rceil`$.
2. To obtain the **full collection** of native-style exclusions for the branches, the exact target is

```math
\forall A\ \exists \kappa_A\gt0\ \forall n\text{ sufficiently large},
\qquad u_A(n)\ge\kappa_A m/L . \qquad (3)
```

Indeed this beats the allowance for every diverging loss. If (3) fails, then for a fixed $A$ one can choose an increasing subsequence $`n_i`$ on which $`tu_A+1\le2^{B(n_i)-i}`$. Choose $`d(n)=i`$ from $`n_i`$ up to the next selected length. By (2) one common polynomial bound works at those selected lengths. This disproves eventual superpolynomial size for that loss. The argument does not manufacture an eventual upper family out of a subsequence.

3. [The cofactor bound](barrier.md#consequences) proves the stronger width lower bound $`\Omega(m\ell/L)`$ **within the specified method**, matching the construction above. In a rank sum one may even use different methods on other seeds if a fixed positive fraction of the widths still obey this lower bound. With $`tu\le2^q-1`$ and $`q\le B(n)+O(1)`$, a common seed method would require price at least $`2^{\Omega(c)}=n^{\Omega(\sqrt\ell)}`$. This price includes the auxiliary promises in the method. There is no claim that a redesigned circuit with that NOT cap must pay it. In particular, (1) guarantees a small positive comparator from a small circuit. It need not guarantee a weight-ordered face and simultaneous partly erased signals.

**Next decision.** Retire attempts to reach the native scale by relabelling, thinning or sharing that preserve the specified recursion. A distinct test is to bound or construct a price for one scalar seed rank without the materialized cofactor requirement, starting at $`u=O(m/L)`$. Keep the unconditional lower budget for the controls at its prior status. This work does not change the lower budget for the full K3 family.

## Provenance and verification

* The rank equivalence uses [Fathi v1](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9), Lemmas 7–8, Theorem 9 and Proposition 11. The cost and conditional band construction specialize GLOBAL and ROOT as pinned above. [The independent ROOT review](https://github.com/amcnamara/research-complexity/blob/d2c635ef83ac04033ed7e5d921c2be1dfb76f401/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-transfer/review.md) covers the separate transfer for K3 and its graph. It does not review this method lower bound.
* The [local layer proof](layer.md) and [adaptive counting proof](barrier.md) give the new candidate obstruction. They use the pinned estimates of RESIDUAL and COPY and the earlier simultaneous-signal model for a different target. [Dunne's pseudo-complement criterion as stated by Jukna](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html) and [Kardeş v1](https://arxiv.org/abs/2612.00464) supply the substitution precedent. [Krajíček and Oliveira, v3](https://arxiv.org/abs/1704.06241v3) instead use oracle locality measured on positive and negative examples. Here the local tests see specified input positions and weight. No claim of priority or independent verification of the new deductions.
* Starting revision `e2cb00848c107b77aa7779027dfb5d8b8e990921`. December 26 searches included the program index, history, papers and semantic queries on cofactor recursion, pseudo-complements, Harnik–Raz, planting, adaptive probes and local oracles. Some vectors and historical entries were stale. Checked published files directly. The academic graph used S2AG CS v2 of November 10, partial Crossref links of July and arXiv metadata through December 25, all 2026. Preprint and article reference and citation checks covered CKR and the local-oracle comparison. Kardeş and the Fathi record lacked resolved local S2AG links. The [source ledger](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/metrics/2026-12-25-circuits/documents.tsv) and pinned versions above do not exclude later corrections or missing literature.
* [Integer and pivot checks](compare.py) cover seven lengths with $`L=32,64,\ldots,2048`$ doubling, all 7,581 increasing maps from four bits to three ranks and 3,396,288 translated score comparisons for AND and OR. The small controls use two bits per branch. [Transcript checks](layer.py) cover 894 adaptive partitions, 930 stopped cells and 13,234 nonconflicting ratios. [Counting controls](stress.py) and [Lean coverage](barrier.md#verification) are reported separately. Lean 4.19.0 checks selected likelihood and counting inequalities. The probabilistic laws, asymptotics, global circuit construction and application to the seed are hand proofs.

Replay from the repository root.

```sh
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy
for file in "$`p"/*.py; do python3 -B "`$file"; done
(cd lean && for file in "../$`p"/*.lean; do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "`$file"; done)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```
