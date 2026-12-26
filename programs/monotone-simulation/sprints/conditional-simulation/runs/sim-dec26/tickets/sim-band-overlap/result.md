# How much dependence can save an overlapping ballot?

**BAND · sim-band-overlap · [reuse](../../../../../../OBLIGATIONS.md) · candidate**. The disjoint storage bound has a counterpart for overlapping maps. The key resource is how much of the data at **other** pivots determines the choice at a single physical position. This note gives the strongest test here for a rule applied to independent draws. The other tests need less about the joint distribution.

## Decision

Keep [the signed premise and ordered test (1)](order.md#interface-and-independence) of [the parent](https://github.com/amcnamara/research-complexity/blob/52f15469434ce129568fd1548938dc86a1e7d198/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-single-fixed-padding-and-exact-extraction). At the same fixed K3 family assume eventual ordinary size $`n^A`$ and additionally a size $`n^B`$ circuit with $q$ NOTs correct on $d$ consecutive central weights. Seek one positive circuit on a growing smaller window at $`m\ge n^\alpha`$ for fixed $`\alpha\gt0`$. For $`k=2^q=\Theta(n/\log n)`$, even with $`d=\lfloor n/4\rfloor`$, the following are necessary to supply the ordered maps on the test laws.

| Maps and sampling | Necessary cost |
|---|---|
| Raw copies, independent pivot pairs, each map chosen from other pairs | On a positive fraction of the expected varying occurrences, fixing the wire requires information from $`\Omega(m/\log n)`$ future pairs even given the past, and as many past pairs even given the future. |
| [Short certificates](local.md), same sampling | The corresponding threshold is $`\Omega(m^{4/25}/\log n)`$ on a positive fraction weighted by output variance. |
| [Raw copies, bridge couplings only](routing.md#result) | On a different balanced law the **excess** uncertainty of the unlabeled placement given a no image over that given a yes image must average $`\Omega(m)`$ bits. |
| [Only a bit of remembered history](order.md#one-remembered-bit) | On that same raw law the sum of the conditional debits in (3) must be $`\Omega(km)`$ for independent labels within each stage given its map. |

The restrictions concern supplying the maps. Highly dependent hidden assignments and unrestricted positive preprocessing remain open. Neither ordinary size alone nor the signed window premise is proved to imply the desired fixed-degree positive window in this regime. These results also give no obstruction to skipping an easy law by another positive test. All arguments concern exact nonuniform representations in the [common gate model](../../../../../../../negation-bounds.md). No finding of advice or signed circuits is assumed. The parent [cost (2)](order.md#interface-and-independence) would still charge the maps if a construction succeeded.

## Allow each position to consult different pairs

Let $`X_i=(Y_i,Z_i)`$ be independent across stages with prescribed yes and no marginals. The two entries of a pair may be dependent. Condition on independent initial advice. Each $`M_i`$ is a function of all draws except $`X_i`$ and is positive in its pivot word. It preserves both labels on the support. Write $`A_i=M_i(Y_i)`$, $`B_i=M_i(Z_i)`$. Require $`B_i\le A_{i+1}`$ almost surely. Include every enable and ignored position in these $n$ bits.

For a realized context of other pairs, let $`f_{ij}`$ be the Boolean function of the current word at physical position $j$. Define $`c^+_{ij}`$ as the fewest later pair values which, together with all earlier values, fix **this function on the test support** among all completions. The choice of those later indices can depend on the context. Define $`c^-_{ij}`$ symmetrically with directions exchanged. Thus a bounded number of adaptive consultations suffices to upper bound the corresponding cost. A single aggregate of many pairs can have large cost despite having only a one-bit answer. The statement does not lower bound the number of bits of advice or gates needed to read such an aggregate.

Write $`w(f)=\min(\mathrm{Var}(f(Y)),\mathrm{Var}(f(Z)))`$ for the smaller variance on the two fresh labels. Constants get zero. Suppose for every two functions $f,g$ possible at the same stage and position, including $`f=g`$, we have

```math
\left|\mathbb E[f(Y)g(Y)]-\mathbb E[f(Z)g(Z)]\right|\le\eta . \qquad (15)
```

Assume the same for complements of both functions, as holds in both applications below. Then for every nonnegative integer $h$,

```math
\sum_{i,j}\mathbb E\left[
 w(f_{ij})\,[\min(c^+_{ij},c^-_{ij})\le h]\right]
 \le 8(h+1)(n+2kn\eta). \qquad (16)
```

Constant positions may depend on arbitrarily distant pairs. No global menu, fixed overlap graph or limit on the multiplicity of any physical position is used. The choice of direction can differ from wire to wire on the same draw.

## Proof by revealing a subset of pairs

For an $n$-bit random word $V$ and a set $R$ of revealed pair indices put

```math
D(V,R)=\sum_{j=1}^{n}\mathbb E\left[(\mathbb E[V_j\mid X_R])^2\right].
```

It is between zero and $n$. For fixed $R$ an ordered bridge can only increase $D$ since the conditional means are nonnegative and ordered. Enlarging $R$ also only increases $D$. The increase for a bit is the mean squared change of its conditional mean, by expanding the square.

**Changing labels with a fixed reveal set.** We have $`|D(B_i,R)-D(A_i,R)|\le2n\eta`$. For $`i\notin R`$, each conditional mean averages over functions independent of the current pair. The two means therefore differ by at most $`\eta`$ from (15) with $`g=f`$. Their squares differ by at most $`2\eta`$. For $`i\in R`$, square the conditional mean by using two copies with the same revealed pairs and independent unrevealed pairs. The two functions selected at that position may be different. Jointly they are independent of $`X_i`$, which is shared between copies. Averaging over $`X_i`$ uses exactly the product comparison (15). This is where matching individual bit means alone would be insufficient.

**Revealing the current pair.** Choose a set $S$ of delayed indices independently of the pairs. Initially reveal every index outside $S$. Process the stages in order. In stage $i$, first pass from $`A_i`$ to $`B_i`$ at the current reveal set $R$, then reveal $i$ if delayed, then take the bridge. For each fixed $S$ the sum of all increases due to revelations is at most $`n+2kn\eta`$ by the two previous paragraphs. If $i$ was delayed and the revealed values already determine $`f_{ij}`$, the conditional mean for that bit changes from its no-law mean to its realized value. The increase averaged on that cell is exactly its no-law variance. On all other cells the increase is nonnegative.

Delay each index independently with probability $`\theta=1/(2(h+1))`$. For a given context with $`c^+_{ij}\le h`$, fix one witnessing set of later indices before drawing $S$. The probability that $i$ is delayed and none of these witnesses are delayed is at least

```math
\theta(1-h\theta)\ge\frac{1}{4(h+1)}.
```

All earlier pairs have been revealed by this stage. On the stated event the entire cell has a fixed function at this position. Counting only the witnessing contexts in each such cell gives a lower bound, since the variance is the same throughout the cell. Taking expectations bounds the forward sum by $`4(h+1)(n+2kn\eta)`$. For the other direction reverse the stages, taking $`1-B_i`$ first and $`1-A_i`$ second. This preserves bridge order and exchanges the role of the two variances. The complements are analytic only. Adding proves (16).

## Two applications

**Raw maps.** In the smaller K3 root set the recursive children to opposite endpoints at $`v=\lfloor\sqrt{m/8}\rfloor\ge6`$, and use the [common ignored filling](order.md#a-balanced-raw-law-in-the-actual-smaller-target) at one requested central weight. Put $`Q=\binom v2`$, $`b=\lceil v/2\rceil`$. Begin with a disjoint union of cliques of sizes $b$ and $`v-b`$. This is a yes graph. For the no graph delete one edge from each component and join the four endpoints by a matching across components. Neither component now contains a $b$-clique. Every mixed clique has at most two vertices since the cross edges form a matching. The switch preserves the degree of each vertex and the total weight.

Use the uniform relabeling of each of these two graphs for its respective marginal. There is a common edge mean

```math
p=\frac{\binom b2+\binom{v-b}2}{Q}\ \longrightarrow\ 1/2 .
```

There is also a common mean for every product of two edges. For distinct adjacent edges, the number of ordered present pairs is $`\sum_x d_x(d_x-1)`$, where $`d_x`$ is the degree at vertex $x$. For disjoint edges subtract this from the total number of distinct ordered present pairs. Uniform relabeling is transitive within each type. Repeated edges, constants and complements are immediate. Thus $`\eta=0`$ for raw projections, even when different copies select unrelated edge names.

Each fixed map must carry at least $`Q/4`$ distinct graph edges. Otherwise, under a common random relabeling of the displayed switch, fewer than one of the four changed edges would be carried in expectation. Some yes and no word would have identical images, contradicting label preservation. This common relabeling is only for testing a fixed map. It requires no particular coupling of the actual draws. Consequently the total weight on the left of (16) without its indicator is at least $`kQp(1-p)/4`$. If all varying choices have one direction of cost at most $h$, then

```math
h+1\ge\frac{kQp(1-p)}{32n}. \qquad (17)
```

At the scale of the question this is $`\Omega(m/\log n)`$. Taking $`h+1`$ below half the right side shows that at least half of the expected varying occurrences must have both costs greater than $h$. The placement may choose wires for different positions by different rules. Equation (17) also handles a fixed lookahead distance, which bounds the number of later pairs consulted.

**Positive preprocessing.** Use [the encoded control](local.md#an-embedded-test) with $`a=\lfloor m^{1/5}\rfloor`$ and certificate complexity at most $`r=\lfloor a^{1/5}\rfloor`$ on the logical cube. Products of two possible outputs, including complemented choices, have one-certificates of size at most $`2r`$. Therefore the [same DNF estimate](local.md#sensitivity-and-balance) gives $`\eta=2\epsilon`$ in (15). If the outputs depend on at most $r$ fixed logical positions per realized function, matching every $`2r`$-coordinate marginal suffices and $`\eta=0`$.

For each stage the total variance weight is at least $`a(1-\epsilon)/(4r)-n\epsilon`$. This follows from the sensitivity sum in [the proof of (11)](local.md#price-in-the-two-tests), since $`p(1-p)`$ changes by at most the change of $p$. For the fixed support case use that same elementary sum with zero error. Thus (16) implies the necessary scale $`h+1=\Omega(ka/(nr))`$ for covering even half the variance weight. A short certificate for the **value** of the restricted output, counted by $r$, and a short certificate for **which function** is selected from other pairs, counted by $h$, are different hypotheses.

## Limits, provenance and checks

The averaged telescoping test itself only needs the marginal law at a fixed map. An ordered coupling may lack a common independent list of draws with each map a function of the others. Equation (16) uses that stronger representation. It applies also to a rule working on all tuples from a full-support independent law by [restriction](local.md#why-the-sampling-model-matters). If a map may observe its own pair, even the original extraction step can fail. If the no-to-yes order is lost, neither the rank comparison nor the bridge inequality for $D$ is justified. The [controls](order.md#controls-for-the-hypotheses) separate these failures. In particular the parity example can use a distant pair even at one fixed position. Its choice at a middle stage needs all preceding or all following relevant bits when the other side is given, consistent with (16).

For comparison, [GLOBAL at fixed degree vectors](https://github.com/amcnamara/research-complexity/blob/7f01d61be8768e1849c3a9ac2d8af9bce11d7778/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees/fibre.md) uses degree-preserving switches against a reader of a specific circuit. Here the degree counts give agreement of two projections under random relabeling, enabling the conditional square proof for an entire class of placements. See [the extraction precedents](order.md#verification-and-scope) and [scope of the literature checks](local.md#verification-and-comparison). No novelty or independent verification is presumed.

[Reveal.lean](Reveal.lean) proves the square inequality for uniformly weighted subcells and the finite sum bound for a pass, after clearing denominators. Lean 4.19.0 with trust zero reports `propext` and `Quot.sound`. The probabilistic representation, two-copy comparison, graph switch, sampling and asymptotics are hand arguments. [reveal.py](reveal.py) checks all ordered edge moments on the two orbits at six, seven and eight vertices. It also enumerates 65,536 two-stage selections at one position. Each stage uses the other pair to choose a constant, a fair bit or its given opposite rail. Exactly 2,401 rules preserve order on all draws. All 9,604 passes over those rules and the four delayed subsets obey the bound. The maximum scaled gain is 96 of 256. This control isolates the moment calculation, with no label or K3 implementation asserted for these rules.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-overlap
python3 -B "$dir/reveal.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Reveal.lean")
node graph/github_math.cjs "$dir/result.md"
```
