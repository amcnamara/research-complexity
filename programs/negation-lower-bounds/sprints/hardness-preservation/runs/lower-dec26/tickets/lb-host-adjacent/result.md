# What adjacent comparisons force on the fixed seed

**HOST · family · deterministic candidate.** The common map gives a test that survives full redesign. On a long sequence of faces where the rank is stationary, the lower odd and middle even cuts agree, and the upper odd cut is an AND on many required bits. Any proof of the middle or lower cut and any proof of the remaining level test must jointly retain all these bits, with the precise access rules below. This does **not** yet raise the unrestricted width lower bound. A large AND can have a short circuit.

There is a price consequence for a family of constructions. On the exact seed, give a decoder all the unmasked answers for shorter weight intervals of at most $d$ weights, including the even count comparisons. For the [class of mixed clauses](schedule.md#precise-scope), **every redesigned rank has width $`\Omega(m/(d+1))`$**. This applies in particular to a polynomial OR of conjunctions of clauses, each an OR of raw bits and arbitrary positive computations on the supplied intervals. A branch may use all the raw bits. For $`d=o(\log n)`$ the class cannot produce the target $`O(m/\log n)`$ width. In the range of the existing conditional construction the bound is tight up to constants.

## Same target and accounting

Use [Kardeş v1, §3, equations (3) and (6)](https://arxiv.org/pdf/2612.00464v1#page=6) and the [fixed HOST convention](https://github.com/amcnamara/research-complexity/blob/4cc1215976375bb39b1e872816bf5e0d83751d69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). Logs are binary.

```math
\begin{aligned}
L&=\log n,\qquad \ell=\log L,\qquad
m=\min\{p\text{ prime}\mid p\ge L^2\ell^3\},\\[0pt]
w&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad
j=\lfloor\log(Q/m)\rfloor,\quad t=2(2^j-1).
\end{aligned}
```

The [seed](exchange.md#parameters-and-access) accepts $X$ just when it contains the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the field of order $m$ with at least $`\lceil k/2\rceil`$ distinct values there. Use the prescribed $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ with $`k/2-c\log m\ge\gamma k`$ for fixed $`\gamma\gt0`$. Thus $`m=\Theta(L^2\ell^3)`$, $`k=\Theta(L\ell^{3/2})`$ and $`c=\Theta(L\sqrt\ell)`$. The empty set is false, and the identity polynomial witnesses the full set eventually.

Use $`T_0=h`$, $`T_{a+1}=\mathrm{Maj}_3(T_a,T_a,h)`$ with disjoint ballots. The controls $`F_0,F_1`$ take the AND and OR respectively of two disjoint $`T_{j-1}`$ outputs. They ignore $`n-tm`$ bits, since $`tm=\Theta(n)`$ and $`tm\le 2Q\le n/8`$. Full K3 takes the majority of the two outputs and HALF-CLIQUE on $Q$ separate edge bits with threshold $`\lceil w/2\rceil`$. It ignores $`n-tm-Q`$ bits.

Count binary AND, OR and unary NOT gates once each, including input negations. Constants, wires and fan-out are free. Exact nonuniform circuits may have arbitrary depth and sharing. For one nondecreasing integer map $r$ on the entire seed cube with minimum zero and maximum $u$, use the even and odd cuts

```math
E_i=[r\ge i],\qquad G_i=[2r+h\ge 2i+1],\qquad 0\le i\le u .
```

Even positive comparisons already force monotonicity. Use $`u_A(n)`$ for minimum width at maximum positive price $`n^A`$ per cut, infinite if infeasible. Missing rank values can be removed by relabelling, taking the comparison at the next attained value. The exponent can be enlarged once and must then cover all lengths, addresses and copies. Any supplied signals used in an upper bound need actual implementations at this price.

## Two tests of slow changes

Start with $`z=\lceil L\rceil`$ and $`r(X)=\lfloor |X|/z\rfloor`$. Its evens are counts. Its odds are clipped answers on successive intervals of $z$ weights. A clip is zero below the interval, agrees with the seed inside it and is one above. Deletion clips apply this rule to $`X\setminus W`$. All tests below allow arbitrary positive sharing across addresses. A proof follows both inputs of an AND and one true input of an OR down to the allowed leaves.

1. [One exchange](exchange.md#first-test-on-two-slow-weight-intervals) preserves **all** active shorter clipped inputs after any one of many critical deletions. It defeats even access to the other original comparison answers in both signs on that level. The [ordered variant](adjacent.md#permitting-whole-input-comparisons) allows $`\Theta_A(k\ell/L)`$ selected whole-input orders per proof with an explicit small constant, including nonnegative weighted thresholds, signed signals on selected small supports, and a pool plus exceptions. For every fixed $`\delta\gt0`$, clips of length $`d\le(1-\delta)z`$ cannot supply these slow odds under the proof condition. The proof at `9a71e6464` omitted that an addition can change a signed signal. [The corrected draw](https://github.com/amcnamara/research-complexity/blob/7209ab43ff79c7d27b4b482eb0ad2ce4bfc67c3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/exchange.md#a-set-of-necessary-positions) avoids both declared pools and the paid exceptions.
2. [The moving image test](schedule.md#moving-through-true-words) allows whole conjunctions of mixed clauses in each proof. It assumes no direct support bound within a conjunction. At constant-density initial backgrounds, each false raw clause has a small set of blocking zeros. Guessing hits in those blockers takes few points of a single polynomial image simultaneously for every active conjunction on the schedule. On each step the rank rises or the set of remaining image points shrinks. This also rules out the same slow odds with $`d\le(1-\delta)z`$ in this class.

### What survives arbitrary redesign

For every map of width $u$, the [fixed-face test](adjacent.md#what-the-common-rank-forces) gives at least $`T-u`$ stationary steps in its $T$ steps. On each, $`G_{i-1}=E_i`$ and $`G_i=h`$ is the AND on at least $`k/4`$ required positions, where $i$ is the current rank and $`G_{-1}=E_0=1`$. For ordinary proofs expanded to raw bits, [the joint coverage conclusion (2)](adjacent.md#what-individual-proofs-must-retain) is unconditional. The level test may use every other original comparison answer for free, since they are constant at rank $i$. The proof of $`E_i`$ or $`G_{i-1}`$ has to justify its own data. A direct proof of $`G_i`$ with no comparison exemption needs every required position. This says nothing about disjoint gates or distinct addresses.

The two method bounds both have the form $`u=\Omega(m/D)`$ for $`0\le d\le CL`$, with fixed constants and polynomial lists. Their hypotheses differ.

| Representation at true words of the specified strip | Denominator $D$ |
|---|---|
| [Ordered and signed inputs](adjacent.md#permitting-whole-input-comparisons), middle or lower proof and a level proof | $`d+O(L/\log\ell)`$ |
| [Mixed clauses](schedule.md#precise-scope), deletions of size at most $`m/\ell^\lambda`$ for fixed $`\lambda\gt3/2`$ | $`d+O(L/\log\ell)`$ |
| Same mixed clauses without deletions | $`d+1`$ |

The clause version requires a proof of $`G_i`$ itself, or proofs of $`E_i`$ and the level test. The lower odd may pass at $`i-1`$ on a true exchange and cannot replace the middle cut in this version. If all count and clip inputs are absent, [the clause version fails at any width](schedule.md#moving-through-true-words).

**Distinct weights even without the representation hypothesis.** Fix any polynomial lists in the clause model and any rank. Use its $`T=\lfloor\rho m/D\rfloor`$ steps. When no eligible proof or pair exists and the new positions miss the remaining image, take the full extension anyway. On such a step rank and the potential $`r(X_t)-|K_t|`$ cannot decrease, and weight strictly increases by $D$. Every other step gains at least one in potential. Weight is nondecreasing throughout, even on a same-rank exchange, which gains $`D-1`$ in weight. Thus at least $`T-k-u`$ **different weights** have a true word lacking the required proofs. Here $t$ in $`X_t`$ indexes the schedule. For $`u=O(m/L)`$ and $`d=o(L)`$ this forces failure on $`\Omega(m/D)`$ weights for every fixed choice of the lists. An arbitrary circuit is free to realize those failures using more branch outputs. The obstruction does not give a lower bound for all positive DAGs.

## Control comparison

Use [the exact criterion for both controls](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#exact-polynomial-criterion-without-a-method-hypothesis). For $`0\le q=O(L)`$ on any common length set, eventual polynomial size at $q$ NOTs for **either** control is equivalent to that for both, and to

```math
t\,u_A(n)\le 2^q-1 \quad\text{eventually for some fixed }A. \qquad (1)
```

Specifically a size $s$ design supplies one [positive transcript comparison](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) of size at most $`s+3q+1`$. The top AND or OR split and [GLOBAL interval extraction](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals) provide $t$ local ranks of total span at most $`2^q-1`$. Clipping the rank on the specified face and translating thresholds preserves all the seed comparisons on their whole cubes. We count the spans, without multiplying the source circuit size by the number of faces.

Conversely the $`2u+1`$ potentially nonconstant tests at maximum price $S$ cost at most $`(2u+1)S`$ together. A positive addressed version uses another $`O((u+1)(q+1))`$ gates by [the ordered threshold readout](https://github.com/amcnamara/research-complexity/blob/f046d5022599e4be9c96d8396393bb49a1c7df89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/result.md#addresses-and-the-branch-readout). For $`tu\le 2^q-1`$ the control construction with shared sum readout costs at most

```math
t(2u+1)S+O((q+1)^2(t+tu+q+1)).
```

For one fixed rank there is no separate superpolynomial cost of buying the table. Testing adjacent addresses matters because they must all refer to that same map.

**Consequence with the additional hypotheses.** If a fixed positive fraction of the extracted local ranks admit the indicated representations with common parameters, their spans alone require

```math
2^q-1\ge\Omega(n/D),\qquad q\ge L-\log D-O(1).
```

This also applies to designs summing such ranks directly. Define $`B(n)=\lfloor L\rfloor-\lfloor\log\lfloor L\rfloor\rfloor`$. When $`d=O(L)`$ this gives $`q\ge B(n)-O(1)`$. When $`d=o(L)`$ it excludes $`B(n)+O(1)`$. When $`d=O(L/\log\ell)`$ it gives at least $`B(n)+\log\log\ell-O(1)`$. An arbitrary extraction supplies the comparisons. It need not supply either additional representation, even for one seed.

### Matching the unmasked denominator conditionally

Assume ordinary seed size $`C(h)`$ is polynomial in the ambient $n$ at one fixed degree. Ordinary polynomial size for full K3 would suffice by restriction. For any fixed $`a\gt0`$ take an integer

```math
1\le d\le 1+\lfloor a L/\sigma\rfloor,\qquad \sigma=\log\log m.
```

[ROOT's interval construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) uses interval endpoint difference $`d-1`$ in our notation. With $`J=\lceil\mathrm e(k+1)\ln(2m)\rceil`$, the entire positive table has cost

```math
O\left((m+1)^5(J+1)(C(h)+1)
       \sum_{b=0}^{d-1}\binom Jb\right)
\le (C(h)+1)n^{5a/2+o(1)} .
```

Indeed $`J=O(L\ell^{5/2})`$ and the binomial sum is largest at the upper endpoint. Use rank zero at weight zero and $`\lfloor(|X|-1)/d\rfloor`$ otherwise. Its evens use quadratic-size weight counters. Its odds use the individual unmasked clips starting at $`id+1`$, with zero weight rejected even at the first cut. This is within the mixed-clause model with zero raw branches. It has width $`\lceil m/d\rceil-1`$, matching (up to constants) the lower bound in this model for **every** such $d$. The control budget is $`L-\log d+O(1)`$, using $`q=\lceil\log(tu+1)\rceil`$. At the upper endpoint this is $`B(n)+\log\log\ell+O(1)`$ since $`\sigma=\Theta(\log\ell)`$. No ordinary upper hypothesis was used for the lower bounds.

## Boundary of the result

[The independent review](https://github.com/amcnamara/research-complexity/blob/1ada6ad5914f3d3fba49a4753bcee3c971ec481e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-rise/review.md) confirmed only the first inequality of [the earlier deterministic rise result (1)](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md). For a common nondecreasing rank, odd cuts alone of size at most $`2^e`$, $`4\le e\le c/2`$, force

```math
u\ge\tfrac12\left\lfloor m/(2^{17}e k)\right\rfloor.
```

The review did not require even wires and did not assess the present arguments or control applications. Taking $`e=\max(4,\lceil AL\rceil)`$ gives the existing unrestricted $`u_A=\Omega_A(\ell^{3/2})`$. For both controls this gives the necessary $`q\ge j+\tfrac32\log\ell-O_A(1)`$. These unrestricted conclusions remain unchanged here.

Full K3 separately exposes the graph by fixing one entire child high and the other low. The [graph restriction](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) already excludes polynomial price through $`B(n)-g(n)`$ for every divergent integer loss yielding nonnegative budgets. The controls have no such graph ballot. This ticket makes no randomized or directed-gap extension.

For the [unrestricted comparison (3)](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#what-would-decide-the-unrestricted-comparison), a necessary width of $`\Omega_A(m/L)`$ eventually for **each** fixed $A$ would give all the divergent-loss exclusions for the controls. Failure gives one fixed degree and $`o(m/L)`$ on an increasing subsequence, which need not give an eventual construction. An eventual $`O(m/L)`$ upper at one degree would give $`B(n)+O(1)`$ and could coexist with that lower bound. Both questions remain open.

**Next decision.** Test a further alternating layer of positive gates on the raw side. Allow an AND of many ORs of the current branches, with branch choices varying by clause. The present tree of guesses pays once for a fixed conjunction. In the larger model the false requirement at a partial guess can be an OR of conjunctions, and a small set of zeros blocking one alternative need not block the OR. The concrete test is whether the same image still admits a common deletion for those choices, or whether the extra layer implements a longer interval at polynomial cost. A proof charging every proof tree separately would miss sharing.

## Evidence and scope of verification

The starting revision was `f53bb60ccb5b66f9f7aa965ec8a6ad5c462ded05`. The [exchange](exchange.md), [joint proof test](adjacent.md) and [moving image argument](schedule.md) give the new candidate deductions. For the seed and interpolation tests see [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6) and [Cavalar, Kumar and Rossman v2, Lemma 2.5](https://arxiv.org/pdf/2012.03883v2#page=7). For the earlier score and quota arguments compare [Fathi v1, Lemmas 7–8, Theorem 9 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). The use of blockers at sampled backgrounds is a direct argument with positive terms. Specific differences from ROOT's mask and proof-request arguments, RANK's ordered features and RESIDUAL's earlier-position moves are given at the proof steps.

The [SYNTH alternation criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md), [drift calculation](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/drift.md) and [supervisor's dense-set limit](https://github.com/amcnamara/research-complexity/blob/439c4dd22b9d1de5eecbb79d4493507e3eb307c1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/dense-masks.md) motivated a change of test. The present schedules compare particular proofs on particular words, allowing the next word to depend on both proofs. They do not give common alternating laws against every positive test. No estimate here relies on thinning the earlier independent additions.

December 26 history, lexical, semantic and academic graph searches included polynomial images, monotone restrictions, clipped cuts, ordered certificates and canonical decision trees. The graph covered CS S2AG v2 of November 10, arXiv metadata through December 25 and partial Crossref from July, all 2026. Local vectors were partly stale. Citation and reference checks included the CKR preprint and [published identifier](https://link.springer.com/article/10.1007/s00453-022-01000-3). Kardeş and the Zenodo version of Fathi lacked resolved citation coverage there. The ECCC copy of a related switching argument was unavailable on direct retrieval. The accessible term inspection reference is linked in [the blocker proof](schedule.md#backgrounds-and-small-blocking-sets). Priority and independent review remain open.

Replay from the repository root with the pinned toolchain.

```sh
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent
for file in "$p"/*.py; do python3 -B "$file"; done
(cd lean && for file in "../$p"/*.lean; do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"; done)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

The proof files give the finite counts and Lean coverage separately. The largest axiom list is `propext`, `Classical.choice` and `Quot.sound`. Probability estimates, circuit interpretations and asymptotic comparisons are hand arguments.
