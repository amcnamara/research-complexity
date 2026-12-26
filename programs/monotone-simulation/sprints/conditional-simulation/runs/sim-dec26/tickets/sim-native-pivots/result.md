# NATIVE · pivotal labels on a single weight

**Candidate for [native](../../../../../../OBLIGATIONS.md). No.** One fixed conjunction of coordinates from the stated vector cannot have the proposed mass. For $`P=\Theta(v^2)`$ fair independent labels, arity $`k=\lceil Cv\rceil`$ at fixed $`C\gt0`$, and one increasing vector with $`|F(x)|=c+2|x|`$ on the full cube, [the entropy proof](entropy.md) gives

```math
\Pr[\text{all requirements high and at least }P/8\text{ present labels pivotal}]
\lt \exp\left(-\frac{P}{4096k}\ln\ln k\right)
=\exp(-\Omega_C(v\ln\ln v)).
```

The constant can also depend on the reservoir size ratio. There are exactly $`2P`$ nonconstant outputs, since the map is increasing and the Hamming weights at the extremes differ by $`2P`$. Repeated coordinates count separately. No constraint on depth, computational size, or incidence per input is needed.

The proof fixes patterns of unusually high probability in a putative large event. This spends part of its log density deficit and lets uniform local expectations control its pivotal count. Comparing product measures at opposite biases gives a lower bound for the mean number of low requirements. Exposing most variables must then spend further deficit, since that loss vanishes on the event. Thinning shrinks every support and the cube dimension together. One budget across all rounds limits the number of pivotal directions removed by the pattern fixes.

## Native consequence

Use the [model at 549e5a48a](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/groups.md#assumptions). Native HALF-CLIQUE takes $`n=\binom v2`$ labelled bits, with threshold $`\lceil v/2\rceil`$, and correspondingly $V,N$ on the physical side. Let $`C_0\gt0`$ be fixed. For each sufficiently large $V$ there are [distributed supports](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/robust.md) with at most $`C_0V^2/(\ln V)^2`$ forbidden links, even of maximum degree $`O(V/(\ln V)^2)`$, on which

```math
V=\Omega(v\ln\ln v). \qquad (9)
```

This holds for any fixed increasing map of arity at most $`Cv`$ per coordinate that obeys the full weight law, places all variables outside the support and preserves the native bit on **all** old graphs at even one weight in the middle third. The map can depend on the support. Neither a shallow description nor short zero certificates are assumed.

### Count the common witnesses

Write $`f=\sqrt{\ln v/\ln\ln v}`$. The [one-weight test](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#leave-a-common-reservoir) applies for $`V\le c_C v f`$ with a sufficiently small positive constant. Indeed it uses $`d=\lfloor\sqrt v\rfloor`$, so $`\ln d/\ln v\to1/2`$. Larger orders already satisfy (9). In that range the test has $`m=\Theta_C(v)`$ slots, $`P=\Theta(v^2)`$ common fillers and $`s=O_C(\sqrt v)`$ deletions. For each word $T$ on the slots, hold the other old inputs fixed and retain these $P$ labels. The restricted vector has the same slope two with a new offset. A physical clique candidate $W$ requires one conjunction of its links from that vector. Constant low requirements make the exceptional family empty.

For clarity, [the earlier necessity (14)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#what-an-unrestricted-one-weight-escape-would-need) charges all choices as follows. For each half-full reservoir, at least fraction $`\theta\ge2^{-14}d^{-1/4}`$ of the $T$ must encounter the pivotal event on some witness after at most $s$ deletions. Otherwise [the dispersed deletions and common top](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#recover-the-same-lists-on-one-layer) supply a simultaneous certificate for every internal test on the good words, and empty patterns on the others violate [the sparse loss bound (6)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/robust.md). There is one witness for all the required tests at a good word. This necessity uses no extra hypothesis on zero certificates.

Average over $T$ to keep one word covering at least that fraction of half-full reservoirs. There are at most $`2^V`$ physical witnesses, at most $`(P+1)^s`$ upward extensions of each exceptional word, and at least $`2^P/(P+1)`$ half-full reservoirs. The maximum over fixed $T,W$ of the probability in (2) must thus be at least $`\theta\,2^{-V}(P+1)^{-s-1}`$. Comparing with (2),

```math
V\ln2+(s+1)\ln(P+1)+\ln(1/\theta)
\gt \frac{P}{4096k}\ln\ln k.
```

The second and third terms together are $`O_C(\sqrt v\ln v)=o(v)`$. This proves (9). Alternatively for linear $V$, even a union bound over all $`2^{m+V}`$ choices and all upward extensions suffices for [condition (13)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#all-choices-together).

The same argument with one test word and zero preliminary deletions removes both certificate conditions from [the two-proxy contradiction](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#two-distinct-proxies-on-one-layer) when $`V=o(v\ln\ln v)`$. Its half-full star reservoir then admits a nonpivotal filler for an accepting witness. Removing that filler pays for deleting the common spoke and adding the two distinct targets on the same layer. This consequence needs no forbidden support.

## Pricing and scope

The [raw placement](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/mapping.md#placement-of-an-arbitrary-residual-vector) gives $`V=O(v f)`$ for every such support. This leaves a gap between $`\ln\ln v`$ and $f$ in the enlargement factor at one weight. The [stronger order on polynomial widths](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/thin.md) continues to apply there. The support obstruction concerns a prescribed placement operation. It supplies no signed circuit and no lower bound against arbitrary redesign.

Retain the hypothetical eventual ordinary size $`n^{A_0}`$. For a conversion additionally assume, for every sufficiently large chosen $`V=\lceil C_3 v f\rceil`$ with $`C_3`$ large enough, one signed circuit of size $`N^{B_0}`$ correct on **all** physical graphs in a central band of $`D\to\infty`$ successive weights. Its negative support, including links of both polarities, must satisfy the same size bound. All exponents are fixed. The raw placement and shifts tie those inputs to constants. A block of $d$ old weights spans $`2d-1`$ physical weights. With binary AND and OR, unary NOT including input inversions, free wires, constants and fan-out, [the ordered selector](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/result.md#exact-cost-of-the-conditional-conversion) gives one exact output with the following budget.

```math
d=\lfloor(D+1)/2\rfloor,\quad M=\lceil n/d\rceil,\quad q=\lceil\log_2 M\rceil,\quad
\#\mathrm{NOT}\le q,
```

```math
\mathrm{size}\le G+MN^{B_0}+2n^2+4(2^q-1)+q+2M+1 .
```

Here $G$ charges the full positive preprocessing DAG once across all blocks when shared, otherwise all distinct gates in their union. The raw choice has $`G=0`$. The other terms pay for the shifted sources, prefix thresholds, the ordered decision tree with one inversion per level, and masked answers including the zero guard. Since $`N=O(n\ln n/\ln\ln n)`$, any fixed $`G=O(n^H)`$ gives size $`O(n^{\max(H,2B_0+2)})`$. The proof of (2) is structural. It provides no implementation cost for arbitrary supplied outputs and no implication from ordinary size to this additional band hypothesis.

## Verification and comparisons

[Checks and reproduction](checks.md) include disjoint sorted blocks, row and column sorts and a tree with almost all outputs depending on the same seed bits. [Pivots.lean](Pivots.lean) proves the two-bias comparison, a sufficient finite condition for the requisite decrease of deficit, and two cumulative estimates. [controls.py](controls.py) checks all conservative three-bit vectors up to output permutation, including repeated positions. The probability proof, iteration and native application remain hand arguments. This is a candidate pending independent review.

* [Paturi, Pudlák and Zane, §2, Lemma 2 and Fact 3](https://cseweb.ucsd.edu/`paturi/myPapers/pubs/PaturiPudlakZane_1999_cjtcs.pdf#page=9) give the earlier coding estimate. A width-$`k`$ positive CNF for the conjunction follows by forbidding all local zero certificates. At $`P/8`$ isolated directions that method gives a fraction at most $`2^{-P/(8k)}`$. Its exponent permits the proposed escape. The additional input here is the simultaneous bound on total changes at **every** word, including opposite product biases and restricted cubes.
* The pattern fixes are related to [Göös, Pitassi and Watson, journal version, Definition 3.1 and Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=7). We keep a single high-density fiber and charge all fixes at the current support scale. The remaining steps use bounded differences, the derivative of a product expectation and independent marking. The estimates needed are derived in [the proof](entropy.md).
* [Mossé, Sha and Tan, §5.2, Corollary 31](https://drops.dagstuhl.de/storage/00lipics/lipics-vol236-sat2022/LIPIcs.SAT.2022.9/LIPIcs.SAT.2022.9.pdf#page=14) address prime implicants. [Gurumukhani et al., v3, Theorem 1.4](https://arxiv.org/pdf/2601.04072#page=4) count minimum-weight solutions at width three. Here many present bits may be nonpivotal, and width grows. The result does not give (2) for an arbitrary width-$`k`$ CNF.

Program, historical and public searches covered pivotal labels, isolated assignments, monotone CNFs, sorted blocks, bounded differences and density restoration. The historical index was stale and the local search lexical. The academic snapshot includes CS citations as of 2026-11-10 with citing years from 2020, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. Reference and citation lookups included preprint and conference identifiers for lifting, the two coding conference papers and the threshold preprint. Journal lookups for lifting and coding did not resolve locally, and the CS record for 2601.04072 uses an earlier title. The linked primary versions control the comparisons. Priority remains open.

**Next decision.** Test whether the loss from fixing high-density patterns can be reduced. The factor $`\exp(2A)`$ in Step 1 leads to the iterated logarithm. The disjoint sorted example gives mass $`\exp(-\Theta(v\ln v))`$. Even an exponent of order $`v\sqrt{\ln v/\ln\ln v}`$ uniformly in the full model would suffice to match the one-weight placement order via (14). An example meeting (2) up to constants would instead limit this use of (14).
