# NATIVE · when can a single conjunction have many pivotal labels?

**Candidate for [native](../../../../../../OBLIGATIONS.md). The unrestricted order remains open.** The direct attempt to improve the earlier pattern comparison fails even at a central threshold. A separate argument bounds dispersed pivots without any pattern fixes. Combining it with a prediction from the two changes at a noisy word gives the requested one-weight placement obstruction under a condition on **large** overlaps only.

## The event and the change in scope

Use one fixed increasing vector on $`P=\Theta(k^2)`$ independent fair bits, with essential arity at most $k$ per position and mass $`c+2|x|`$ on the entire cube. There are exactly $`2P`$ nonconstant positions by comparing the extremes. Each insertion changes exactly two. Count repeated outputs separately. One conjunction of any of its positions must be high. Write $`r_h(x)`$ for the number of present bits whose individual deletion breaks a required position $h$. In the event $`\mathcal B`$ at least $`P/8`$ distinct present bits break some requirement. Set

```math
D=\ln(2^P/|\mathcal B|),\qquad R=P/k,\qquad f_k=\sqrt{\ln k/\ln\ln k},
```

with infinite deficit for the empty event. The [previous bound](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md) is $`D=\Omega(R\ln\ln k)`$ without restrictions on overlap. The target is $`\Omega(R f_k)`$. No computational size hypothesis is needed for the following tests.

* **Concentration required in any escape.** If $`D=o(R f_k)`$, then on all but an $`o(1)`$ fraction of $`\mathcal B`$, at least $`P/16`$ distinct present labels break positions with $`r_h(x)\gt k\exp(-f_k)`$. Thus at most $`2R\exp(f_k)`$ positions can account for these labels at a word. Their identities can depend on that word. [The profile (6)](deletions.md) proves more, controlling truncated counts on a geometric sequence of scales. It uses the losses at three product biases and a single chain of entropy increments. At one scale random deletions certify many **distinct** missing requirements unless the pivotal labels are concentrated.
* **Large overlaps.** Let $`a=\lfloor k\exp(-3 f_k)\rfloor`$. For each position of the full vector, collect the required outputs sharing more than $a$ essential inputs with it. If each list can be covered by at most $`\exp(f_k)`$ collections, each reading in total at most $`uk`$ inputs for fixed $`u\ge1`$, then $`D=\Omega_u(R f_k)`$. [The general tradeoff (12)](overlap.md) permits other cutoffs and gives the stronger order $`R\ln k`$ in polynomially separated cases. The proof predicts a broken position from the two changes on inserting its label at a partially resampled input. Reversing the noise at fair bits lets us count all positions in each collection by a single conjunction.
* **Local predictions.** [The adaptive version](prediction.md) charges the expected number of tests that pass on a fair word. It permits each test to inspect a bounded multiple of $k$ input bits adaptively. A second two-stage sorting example separates this condition from a static list cover.
* **Pairs of inputs.** [The triple projection argument (3)](pairs.md) independently gives $`D=\Omega_\varepsilon(R\ln k)`$ if, after excluding up to $`P/64`$ labels from the count, the average maximum number of output positions shared with another retained label is at most $`k^{1/2-\varepsilon}`$ for fixed $`0\lt\varepsilon\lt1/2`$. The target scale also follows if this average is at most $`\sqrt k\exp(-2f_k)`$.
* **Control and obstruction.** For disjoint sorted blocks and for row and column sorts the order $`R\ln k`$ is sharp for the largest possible mass. [Two stages of sorting](overlap.md#two-stages-of-sorting) show why the cover condition cannot be inferred from conservation. That example still has the sharp deficit by the earlier block argument.

### Why the pattern comparison stalls

[The central bands](bands.md) satisfy every projection bound with parameter $A$. They have deficit $`(A-1)R`$, yet the whole required derivative sum is inflated by exactly $`\exp(A)/(2\mathrm e)`$ compared with the fair cube. Each threshold has asymptotically maximal fair influence. At $`A=f_k+O(1)`$ reducing the parameter by any fixed fraction by fixing patterns leaves a vanishing fraction of the original labels, even if additional discards are allowed. [The rare threshold](spike.md) gives the same order of distortion with inverse-polynomial uniform influence.

This refutes a polynomial comparison based just on the projection estimates, acceptance and full conservation. At $`A=f_k+O(1)`$ the band example has few simultaneous pivots on average. At the larger parameter $`A=(\ln k)/2+O(1)`$ the one-rank example has $`P/2`$ pivots on every word. Neither supplies a small-deficit counterexample to the requested order.

## What this implies for native placement

Use [the native model](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/groups.md#assumptions). HALF-CLIQUE reads the $`n=\binom v2`$ labelled links at threshold $`\lceil v/2\rceil`$, with the corresponding $V,N$ on the physical side. Fix a positive constant $`C_0`$. For each sufficiently large $V$ take [the distributed forbidden support](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/robust.md) of at most $`C_0 V^2/(\ln V)^2`$ links. One increasing map of full weight slope two, with each nonconstant output on a distinct eligible link and arity at most $`k=\lceil Cv\rceil`$ for fixed $`C\gt0`$, must preserve the native bit for every old graph at one fixed weight in the middle third. The map may depend on the support.

For $`V\le c_C v f_v`$ at a small enough constant, use the [one-weight necessity (14)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#what-an-unrestricted-one-weight-escape-would-need). Its $`2^{\Theta_C(v)}`$ test words $T$ share the same $`P=\Theta(v^2)`$ free fillers. For fixed $T$ the vector on these fillers keeps the full slope with a changed offset. Each physical witness $W$ specifies one conjunction of links. A constant low link makes its event empty. The necessity averages over $T$ before charging at most $`2^V`$ choices of $W$, at most $`(P+1)^s`$ extensions per exceptional word, and the middle-layer loss $`P+1`$. Thus

```math
\min_{T,W} D_{T,W}
\le V\ln2+(s+1)\ln(P+1)+\ln(1/\theta),
\qquad s=O_C(\sqrt v),\quad
\theta\ge 2^{-14}\lfloor\sqrt v\rfloor^{-1/4}.
```

The last two terms total $`o(v)`$. Consequently a uniform bound $`D_{T,W}=\Omega(R f_k)`$ gives

```math
V=\Omega\left(v\sqrt{\ln v/\ln\ln v}\right).
```

Larger orders already meet this lower bound. It matches [raw placement](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/mapping.md#placement-of-an-arbitrary-residual-vector) in the worst case. Even the stronger pivotal bound in special classes only yields this placement order by this test, owing to the range of its premise.

This conclusion now holds if the above list cover applies to the full map with **all** nonconstant positions eligible as requirements. Restricting to each reservoir and each $W$ can only shrink supports and lists. Any one of three other conditions suffices as well.

* The adaptive prediction hypotheses at the target scale apply uniformly to all the reservoir conjunctions.
* The pair bound holds on each reservoir.
* For every $T,W$, each word in the pivotal event has a fixed positive fraction of the $P$ labels breaking requirements with at most $`k\exp(-f_k)`$ simultaneous pivots. Use [the deletion estimate (7)](deletions.md).

In the full model a putative sequence with $`V=o(v f_v)`$ must yield at least one $T,W$ with the concentration property and failure of the cover at every fixed $u$ eventually. Without a further argument the [general placement lower bound](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/result.md#native-consequence) remains $`\Omega(v\ln\ln v)`$.

### Separate size assumption

The structural obstruction addresses this placement operation. Keep eventual ordinary size $`n^{A_0}`$ as a hypothesis. For the [conditional conversion](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/result.md#exact-cost-of-the-conditional-conversion), additionally assume at each sufficiently large chosen $`V=\lceil C_3 v f_v\rceil`$, $`C_3`$ large enough, a single signed circuit of size $`N^{B_0}`$ correct on **all** physical graphs throughout a central band of $`D_{\rm band}\to\infty`$ consecutive weights. Its entire negative support, including links read in both polarities, must meet the size restriction. All exponents are fixed. Raw placement and shifts tie those links to constants. With binary AND and OR, unary NOT including input inversions, free wires, constants and fan-out, a block of $d$ old weights spans $`2d-1`$ physical weights. One exact output has budget

```math
d=\lfloor(D_{\rm band}+1)/2\rfloor,\quad
M=\lceil n/d\rceil,\quad q=\lceil\log_2 M\rceil,\quad
\#\mathrm{NOT}\le q,
```

```math
\mathrm{size}\le G+MN^{B_0}+2n^2+4(2^q-1)+q+2M+1 .
```

Charge the entire positive preprocessing union $G$, counting shared gates once. Raw wiring has $`G=0`$. The remaining terms pay for every shifted source, prefix thresholds, the ordered tree, inversions and the masked union with a zero guard. For $`G=O(n^H)`$ with fixed $H$, $`N=O(n\ln n/\ln\ln n)`$ gives one polynomial bound $`O(n^{\max\{H,2B_0+2\}})`$. Arbitrary outputs of arity $k$ have no such size guarantee from these proofs, and ordinary size alone does not establish the signed-band premise here.

## Review and decision

[Checks, pinned environment and closest comparisons](checks.md) separate the finite enumerations, seven Lean lemmas, source comparisons and hand proofs. Independent review and priority are pending.

**Next decision.** End the direct attempt to decrease the projection factor using acceptance alone. Test whether conservation forces the local predictions in [the adaptive criterion](prediction.md) even when large sets of outputs share inputs. The first missing implication is that a large pivotal position remains predictable with positive constant probability using sufficiently few passing tests on average. Reading the full noisy word without charging its dependence on $X$ would invalidate the marginal comparison. No uniform prediction result of that kind is proved here.
