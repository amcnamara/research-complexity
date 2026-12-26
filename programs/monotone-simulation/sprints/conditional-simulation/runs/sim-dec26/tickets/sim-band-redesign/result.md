# Redesign from a supplied sublinear signed order

**BAND · sim-band-redesign · [partition and family](../../../../../../OBLIGATIONS.md) · candidate**

**Decision.** Whether the signed premise alone guarantees the requested redesign remains open. In the near-linear regime a supplied order can still require $`\Theta(2^q)`$ runs after discarding a constant fraction of the actual pivot mass. A different route compares how much information about a placement is needed to predict ranks at two random endpoints. The signed premise alone gives an explicit code for every pair law. Beating its leading coefficient by any fixed amount under the conditions of [the sharp test (47)](rate.md#what-would-suffice-for-the-redesign) would give the redesign with **one run per layer**. The final circuit is exact. All tests are fixed before drawing the pair tuple.

## Assumption and questions

Use [the fixed K3 model and price](mass.md#one-source-and-many-possible-tests). Assume one globally exact signed circuit of polynomial size at every sufficiently large length $n$, with $`P=2^q=o(n)`$ for its number $q$ of paid NOTs. Fix **any** topological order of them. Let $M$ count actual runs of the ordered distinct keys formed by the NOT inputs and the answer. Thus $`M\le P`$. All sizes are nonuniform with binary AND and OR, unary NOT including input inversions, and free constants, wires and reuse. A positive circuit uses no NOTs.

In the requested redesign a new circuit may have a different order and degree. On one pair of opposed branch words leave the whole graph and all ignored bits free. At $h$ distinct middle-third total weights separately count the runs $`k_w`$ on that cylinder. Write $`R=\sum_w(k_w-1)`$. The goal is $`h/M\to\infty`$ and $`1+R/h\le n^{1-\delta}`$ for some fixed $`\delta\gt0`$, now measured for the new circuit. If $`P\le n^{1-\delta}`$ already, take all those weights. Passing to a sublist cannot increase the number of runs. The difficult case here is $`P=n^{1-o(1)}`$.

## What an arbitrary order can force

Starting only with the given signed source, [the filled construction (27)–(32)](filled.md) produces another globally exact polynomial circuit with $`q+O(1)`$ NOTs. Use its actual order in the difficult case. In a programmed placement there are $`H=\Theta(n/p^3)`$ cells of $`p=m+1`$ roles for an $m$-bit ballot. Both $p$ and $H$ can grow as powers. One role enables the word. Each program chooses which positions to read. Unused positions are free.

For **every** program, opposed pair, central layer and law on ordered ballot yes/no pairs, a uniform current cell and a uniform spare count put both signs at each of $`(1-o(1))P`$ addresses. Each sign puts at least $`(1-o(1))/P`$ mass at each. A common list still needs at least $`(\epsilon-o(1))P`$ runs after omitting total probability up to $`1-\epsilon`$ on the two signs. In particular the actual global count is $`\Theta(P)`$ and every full cylinder layer also has $`\Theta(P)`$ runs. The ratio requirement holds on the whole middle third. The power bound on the average fails.

One can weaken the sharing requirement considerably.

* [Separate lists by cell (34)](filled.md#separate-lists-and-the-cost-at-the-endpoints) still require at least $`(2-o(1))H\log_2 p`$ bits of information for an increasing prediction of range $`o(n)`$ with vanishing omission and endpoint costs. This includes an unrestricted increasing positive remainder under whole-array domination. With only one-sided endpoint agreement, (34) prices the decrease of the extra term.
* [Lists chosen even after filling (35)](filled.md#even-lists-chosen-after-filling-can-cost-information) require $`\Omega(H\log p)`$ bits when paying maximum multiplicities of negative suffix predicates on the array and the stated error and coupling conditions hold. The bound applies to unrelated positive counters on a law defeating small positive tests. It allows multiple different suffix choices per trial. Replacing a suffix by an arbitrary predicate that agrees only at this filling can escape the proof.
* [The other construction (16)–(18)](noise.md) reverses lighter yes pivots and forces nearly full program dependence on active blocks for uniform rank preservation. For that construction [one swap (24)–(26)](swap.md) has matching leading information cost $`H\log_2(n/W)`$ at near-linear sublinear predictor range $W$ with vanishing error. On the same point law a fresh classifier needs zero information and even a single extra term can pay the endpoint cost.

The examples exhibit bad orders for a function already having the assumed signed circuits. Their auxiliary counters can be removed cheaply. No lower bound for unrestricted redesign follows.

## A different sufficient test, and its converse

Under the signed premise, the following statements are equivalent, with a fixed polynomial bound for each statement across lengths, starts and laws.

1. The requested family of redesigned orders exists.
2. At every sufficiently large graph order $u$, native HALF-CLIQUE, denoted $`\mathrm{HC}_u`$, has positive answers on a growing number of consecutive edge weights at **every** start. The width is common to the starts at a given $u$.
3. The random experiment below is feasible at every sufficiently large $u$ and every start of some growing width, **for every pair law**. Choices may change with the law.
4. The experiment in 3 is feasible with $E$ exactly the given rank on the placed program, $`A=E+F_\Sigma`$, and $B$ a nonnegative multiple of at most one positive predicate. In this direction one can even take the predictor identically zero.

Here is the precise experiment for 3. Set $`m=\binom u2`$, $`p=m+1`$ and fix a nonnegative integer $D_0$. Take
```math
a=p^{D_0},\quad b=ap^3,\quad n=p^{E_0},\quad
v=\lfloor\sqrt{n/8}\rfloor,\quad
J=\lfloor v/32\rfloor\lfloor v/(32b)\rfloor,\quad H=\lfloor J/a\rfloor .
\qquad (36)
```
For $`g=\mathrm{HC}_u`$, fixing opposed inputs at K3 length $`8u^2`$ supplies an ordinary circuit of size $`t=O(p^c)`$ for some fixed $c$. Fix an integer $`E_0\gt 2\max(D_0+3,c)`$. Then $`32b\le v`$ and $`4(2m+4t+2)\le v`$ eventually. [The array (7)](array.md) and [block setup](cover.md#setup) give $`H=\Theta(n/(a^2p^3))`$, $`aH(b-p)=\Theta(n)`$. The signed source in 4 is at length $n$, with fixed opposed inputs and ignored bits low. The examples above use $`D_0=0`$.

Use exactly [the distribution and errors (19)](information.md#experiment). In brief, independent uniformly programmed cells are grouped in $H$ blocks. A finite description $V$ drawn conditionally on the program $`\Sigma`$ chooses a single increasing integer predictor $`U_V`$ on the whole array. At a uniform block, earlier cells are disabled at their actual enables and later ones are empty. Reserve the enable positions of an independent conditional copy of the current block given the description and prefix. After the prescribed random filling choose the positive counters $`A,E,B`$ and a real offset. Only then draw the independent pairs. $`A-E`$ predicts the pivots. The predictor is compared with $`E+B`$ plus the offset at the two endpoints. The loss $e$ charges four times the average sum of the two sign errors and the two one-sided endpoint failures at tolerance $`a/8`$. Collisions with the reserve have zero loss and are charged in the information bound.

Require ranges $`[0,L]`$ for the counters and $`[0,W]`$ for the predictor. All upper cuts must have positive size at most $s$. Use $`s,L\le n^{B_0}`$ for a fixed integer exponent $`B_0\ge1`$. Require uniform bounds for width $`\ell=\ell(u)\to\infty`$, truncated at the last weight,
```math
\ell W=o(n),\qquad I(\Sigma;V)=O(H),\qquad e\le 1-\epsilon
\quad\text{for some fixed }\epsilon\gt0. \qquad (37)
```
The information is in bits and does not bound the number of tests chosen outside the description. Conditions (36)–(37) make no positive-band assumption. A constant answer covers a one-label interval.

### From predictions to one exact circuit

Use $`\eta=n^{-2}`$ in [the information bound (20)–(23)](information.md#information-inequality). Then $`a\eta=o(1)`$ and
```math
z=\frac{2}{p^2}+\frac{4\ell W}{aH(b-p)}+\frac{4W}{n^2}=o(1).
```
If the positive price below failed, one law would force
$`I(\Sigma;V)/H\ge(1-a\eta-e)\log_2(1/z)-1`$,
contradicting (37). More generally the same argument allows $`I(\Sigma;V)/H\le(1-e-\epsilon)\log_2(1/z)`$. The proof uses a joint coupling of all four counter values, then a comparison that resamples just the measured block independently. The conditional reserve makes the comparison costs telescope. Marginal bounds for four separate tests alone would not suffice.

[Deterministic rounding (3)](mass.md#a-sufficient-condition-with-losses) makes the positive answer correct simultaneously on **all** inputs of the band. The price per start is at most
```math
T s_*+T(T-1),\quad
T=8pn^4,\quad
s_*=(L+1)^3(W+1)(4s+4).
\qquad (38)
```
This is $`O(n^{4B_0+6})`$. The counted tests include the comparisons used to recover a joint coupling. No description search, real coefficient oracle, random advice on the input or averaging error remains in the circuit. This proves 3 implies 2.

### From native answers to a new global order

For a desired K3 length $N$ choose $`u=\lfloor\sqrt{N/8}\rfloor`$. Then $`p=\Theta(N)`$ and (38) costs $`T_0=O(N^{E_0(4B_0+6)})`$. The [indexed native answer and majority lift (5)–(8)](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md) use $`S=(m+1)T_0+O(N^2)`$ gates for the indexed graph answer and $`b_*=O(\sqrt N\,\mathrm{polylog}(N))`$ pieces. Each positive K3 answer costs $`O(b_*(S+N\log^2(N+2)))`$. This uses small verifiers for the seed pieces. It covers the other two branches as well as the exposed graph. Take $`\ell\le p`$, so the width fits the central window there.

Partition **including zero** into $`K_N=\lceil(N+1)/\ell\rceil`$ intervals. Give each weight the zero-based interval address $j$. Its even comparisons are weight thresholds. For the odd comparison at interval $i$, accept above that interval or within it when its positive answer accepts, using the lower weight guard. By [the binary readout](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/redesign.md#setting-the-ends-before-preserving-keys) the NOT inputs are the address bits. All words in each layer have one address. Thus $`k_w=1`$, $`R=0`$, $`M\le K_N=o(N)`$ and $`h/M\to\infty`$ taking the entire middle third. The complete price is
```math
O\left(K_N b_*(S+N\log^2(N+2))+N^2\right)
```
including $`\lceil\log_2 K_N\rceil`$ NOTs. This bounds all starts and lengths at one degree. The construction makes no claim of matching the given $q$ or a separate [integer budget at that degree](https://github.com/amcnamara/research-complexity/blob/2dd3882e2c2cb1bb9445ba48af6a63b011f073f8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/budgets.md#test-for-band). This proves 2 implies 1 also when the native price is just some polynomial.

### Returning to the supplied order

For 1 implies 2 use [the separate layer transfer (27)](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/result.md#one-degree-and-all-large-lengths). With $`k=\lceil 1+R/h\rceil`$ and $`j=4k`$, take width $`\min(p,\lfloor h/(2M)\rfloor)`$. The positive surplus divided by $`j(h+R)`$ is at least $`1/(4k)`$. Use a source length $`u^F`$ for fixed integer $`F\gt 2/\delta`$ to fit the disjoint placements. This invocation uses all large lengths. It does not identify the two graph dimensions in a single finite implication.

For 2 implies 4 take $E$ to be the rank of **any given source order** restricted to the program and take $`A=E+F_\Sigma`$. Even and odd cuts cost at most the supplied circuit size each. Use the positive answer on just the first current cell's word, ignoring its enable. Multiply it by $`M-1`$ to obtain $B$. Its nonconstant cuts cost one copy each. This term is $`M-1`$ at the start and zero at the end. Use constant $V$, $`U_V=0`$ and offset $`-(M-1)`$. Then $`E+B-(M-1)`$ is nonnegative at the start and nonpositive at the end. Every prediction is correct before allowing any errors. Thus $`W=0`$, $`I=0`$, $`e=0`$. Step 4 directly implies 3. This converse explains why excluding **all** small negative corrections for arbitrary orders is as strong as excluding the positive bands.

## How much can an endpoint prediction save?

For the filled order take one cell per block, a growing $`\ell=p^{o(1)}`$ and $`P=n^{1-o(1)}=o(n)`$. The lower bound in (34) charged decreases of the extra term $B$. [The sharp comparison (39)–(47)](rate.md) allows **arbitrary new corrections** with polynomial positive cuts and charges only the sum of the omitted pivot probabilities and the two one-sided endpoint errors. The predictor range can be as large as $n$. Normalize information by $`H\log_2 p`$.

At allowed loss $`e\in[0,1)`$, set $`r=3-2\sqrt2`$. One can always attain leading coefficient $`3-\sqrt e`$ for $`e\le r^2`$, and $`(1-e)/(2r)`$ thereafter. Report one position per cell, sometimes a data position in place of the enable, without naming the role. At data probability $t$, both this report and the independent posterior copy need to use data roles for an error to occur. The loss is at most $`t^2`$ at coefficient $`3-t`$. Mixing with silence gives the second part of the curve. If collisions must be rare, [reporting bins within buckets](rate.md#requiring-collisions-to-be-rare) instead gives coefficient $`3(1-e)`$.

Each of these leading coefficients is necessary under a law defeating small positive tests at the stated gap. The comparison first couples $U$ and $B$ jointly and then charges probable enable positions separately from probable data positions. Thus a **fixed improvement** over the appropriate coefficient, uniformly at every start and every law with one polynomial bound, suffices for an exact positive band. This is also necessary at family scale by the zero-information converse above. Without an assumed hard law the matching lower bound is shown on one same-weight swap with $`B=0`$. Allowing a fresh correction on that point law can remove the entire charge.

## Alignment, attribution and remaining decision

[The per-layer mass test (2)–(6)](mass.md) also works on the simpler staged embedding. One discarded example costs one vote. The best score prediction with the conservative end charge has exactly the deficiency of forward transport with capacity $`1/j`$ across each gap. This captures both omitted mass and the ordering of the retained scores. It does not permit freely changing the order of the suffixes.

The [supervisor's alignment (1)–(3)](https://github.com/amcnamara/research-complexity/blob/c07c3999b31f7ecac6821f1ed1a402f3d9f4bd44/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-172218-alignment.md) removes a nesting assumption. On the staged embedding the losses are $`j(\ell-1)C_A+(j-1)C_E`$ and the ordinary end charge. On the programmed array every data word is legal. [The class test (9)–(15)](cover.md) can therefore charge the common maximum negative multiplicities just once and dispense with the shifts. The positive sums need no common order. In (35) even maximum multiplicities across fillings of the same program have a price. The [hour-eight estimate](https://github.com/amcnamara/research-complexity/blob/cd903bc313005e0f04fed9c24720b74d6f6834fd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-175218-hour-08.md#removing-the-endpoint-loss-on-a-single-weight) needs control-independent observations of at most one edge per cell. The supplied negative comparisons use enables and many positions per cell. The [later nested placement](https://github.com/amcnamara/research-complexity/blob/d9bda8b2c47c00dc441012c81903c51e635cb31d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-182218-alignment.md#a-sufficient-condition-using-sparse-negative-terms) uses a bound on pairs in the supports of the negative terms. We have no such support estimate for these comparisons. Neither improvement was charged here.

The first missing implication from $`P=n^{1-o(1)}=o(n)`$ is an improvement in (47) for **every** pair law. The source gives a code at the boundary. A new correction on sampled endpoints can beat it on easy laws. The proof does not force that improvement on the worst law or construct a hard law against arbitrary new tests. The more general classifiers of (37) still need a predictor with bounded information per block. The implication from ordinary polynomial size alone remains open.

The comparisons use [Kardeş v1, (6)](https://arxiv.org/pdf/2612.00464v1#page=7), [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), [Lemma 12 and Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) and [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30). The earlier list and product arguments do not by themselves give the conditional reserve comparison. [The earlier native array sweep](https://github.com/amcnamara/research-complexity/blob/62a87587e96b1345cb5171e85f50133eaaa6bf69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/sweep.md) uses a range over related controls. Here the independent programming across rows allows the information calculation, and actual K3 orders populate the tested score intervals. The [previous counterexamples from bands](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/result.md#what-the-older-arguments-give) required positive answers to start with. The examples here require only the ticket's signed premise.

Comparison included the shared index on local ranks, product laws, positive gaps and rank changes, the primary texts and the [prior citation check](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/result.md#remaining-decision-and-attribution). Historical vectors were stale. The local academic snapshot had arXiv through December 25, partial S2AG CS coverage from November 10 and Crossref to arXiv through July 2026. Neither the search nor the algebra checks establish priority. Independent proof review remains open.

## Replay

[Scales.lean](Scales.lean) checks the comparison with a strict information slack, the two endpoints in the converse, address cuts, absence of layer falls and the earlier surplus arithmetic. [scales.py](scales.py) checked 2,096 legal dimension and price choices, including 2,015 with $`z\lt1`$ in the sampled schedule, 457 fits for (27), 883,066 comparison pairs, 89,439 layer counts and 568,820 arbitrary endpoint pairs. The eight linked notes specify their own checks. Lean 4.19.0 at trust zero reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The general embeddings, distributional and information comparisons, extraction and asymptotic implications are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
for f in Loss Array Cover Noise Information Swap Filled Scales Rate
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/$f.lean")
done
for f in loss array cover noise information swap filled scales rate
do
  python3 -B "$dir/$f.py"
done
for f in mass array cover noise information swap filled result rate
do
  node graph/github_math.cjs "$dir/$f.md"
done
```
