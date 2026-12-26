# What reuse at length N / log N requires

**NATIVE candidate.** An array can supply the requested number of comparisons using the same physical positions many times, with exact shared interior laws, **if** middle tests respect a specified counting game. A polynomial positive test on the very same laws has drop **one** at every change of controls, even under arbitrary vertex relabellings. Thus this wiring fails the full experiment. For unrestricted wiring there is a lower bound on the amount of reuse and an equivalent formulation by a single rank. Whether the unrestricted gain assertion implies logarithmic matching bands remains open.

## The full criterion

Use [the preceding experiment](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md) on HALF-CLIQUE at $`N=\binom V2`$ native edge bits. Put $`R=\log_2 N`$, $`K=\lfloor N/R\rfloor`$, $`s=\lfloor N^A\rfloor`$, $`\epsilon=N^{-J}`$. A forward pair $`P_i,Q_i`$ mixes yes and no laws with **one common index distribution**. At each index the graph is the same positive projection of subcubic bipartite perfect matching on the full cube of essential flags. Use the maximum earlier minus later expectation over binary AND and OR circuits of size at most $s$, with free wires, constants and fan-out and unlimited depth, sharing and redesign. Require this drop at most $`\epsilon`$ within each forward component and between $`Q_i,P_{i+1}`$ on the actual native marginals. All comparisons sharing a law use it unchanged.

For eventual statements at some fixed $`A\gt0,J\ge1`$, allowing changes of constants, these are equivalent.

1. At exactly $K$ pairs the expected native weight gain $`D_K=\mathbb E|Q_K|-\mathbb E|P_1|`$ is always at least $`\gamma KR`$ for some $`\gamma\gt0`$.
2. There is no such list of $K$ pairs. Equivalently there is a ceiling of order $`N/R`$ on list length.
3. One increasing rank on the whole native cube has $`O(N/R)`$ values, polynomial positive cuts and on **each projection at each level** a polynomial positive circuit agreeing with HALF-CLIQUE there. The rank must be common to all projections. The level circuits may differ.

[Changing scale](scale.md) proves the equivalence with length exclusion, even using lists confined to a narrow central weight interval. It packs independent copies of entire shorter lists with all slots and high pins counted. [Two minimax arguments](rank.md) prove the rank characterization. The first separates feasible pairs across consecutive links. The second supplies a local test for every projected level. Conversely (25) forces a one-level shift on each forward comparison. One may take $`J=1`$ and exactly $K$ available values at a suitable degree.

## A quantitative lower bound without extra assumptions

Let $F$ be the expected total number of **variable occurrences** over the $K$ pairs, counting repeats. Put $`g=(D_K+2KN\epsilon)/N`$. For every fixed $`B\ge8`$ at sufficiently high fixed polynomial price, $`\epsilon\le1/N`$ implies
```math
g\gt0,\qquad F/N\ \ge\ g\,2^{BKR/(gN)-2} .
```
For example mean gain $`O(\sqrt R)`$ requires average use $`2^{\Omega_B(\sqrt R)}`$ per physical position. [Equations (14)–(20)](entropy.md) also charge the entropy over times of increase on each wire, including every control. Their proof uses weighted masks on the active flags and only the wire consequences at the middle. Arbitrarily dispersed increases can still fit those inequalities.

Three further exclusions use different hypotheses.

* [The pool bound](pool.md) excludes any shared $`O(K)`$ positions together with an arbitrary bounded-use remainder, even in mixtures, and allows additional predictable flags. [The reference test](both.md) includes the corrected zero-radius branch. At a failing reference use the OR of its low positions. At a passing reference use the AND of its high positions. The projection $`x_1`$ at the zero reference disproves the earlier constant-zero line.
* [Repeated visits](visits.md) exclude a positive fraction of stages on panels of total size $`O(N)`$ with only logarithmic variation of their yes means and at most logarithmic exterior cost. A bounded menu of mixed yes biases per wire also fails.
* [Later marginal comparisons](product.md) and [the resulting exclusion](slots.md) cover narrow yes weights with separate later uses, even allowing bounded repetitions of whole blocks. The one-sided product condition there is extra. The [published ordered-pivot comparison](https://github.com/amcnamara/research-complexity/blob/f21ca43e2cebfdfd13b02edc1e61a321bffb279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-overlap/result.md) does not supply it. Equal-weight resets of opposite signs cannot even have pointwise ordered couplings.

## Reusing actual native data

Starting from any matching laws at weights $`a,a+d`$ on $m$ essential flags, [the device](controls.md) and [the array](routing.md) take $`M=m^4`$, $`V=2048M`$. Each of the $`M^2`$ data edges serves as a flag $`\Theta(m/\log m)`$ times in expectation at length $K$. The old disjoint demand $`K(m+1)`$ would exceed $N$ by an unbounded factor. The other $`N-M^2`$ pins have a fixed total number of ones, including all changing controls. For sufficiently small $`d\le c\log_2 m`$ the array has capacity and gives $`D_K=Kd`$. Every forward component preserves the source gap at the same absolute price. Inverse errors and prices stay polynomial in $m$. A hard source pair with sublogarithmic $d$ is a **premise** for a low-gain hard example.

At a reset, the entire data array can be coupled equal and the two controlled graphs are equivalent with $`\lfloor V/16384000\rfloor`$ pairs of bijective pebbles. Relabel uniformly for equality also on all tests whose means over relabelling agree on equivalent graphs. [The game comparison](game.md) proves that the gain assertion with just these middle tests is equivalent to logarithmic matching bands. Nevertheless [the actual positive test](relabel.md) finds the wrong sign with certainty at the reset. Its ordinary part uses a polynomial family of independent sets containing the hidden parts, forced equalities, parity consistency and a fractional matching bound. Total native weight then supplies the negative inputs positively on the common layer. This closes the proposed route through this game equivalence alone.

## Which rank would settle the question?

Logarithmic bands mean one polynomial positive DAG on any interval of $`\lfloor c\log_2 m\rfloor`$ consecutive matching weights for some fixed $`c\gt0`$. They are equivalent to each of the following restrictions on the **existence** of ranks in 3.

* [Weight alone](rank.md#when-the-common-rank-only-uses-weight) determines the rank.
* On game-equivalent graphs the means of the rank over vertex permutations differ by at most $`O(V^{1-\delta})`$ for some fixed $`\delta\gt0`$. [Batching](game.md#many-forward-pairs-between-control-changes) gives $`q=m^{p-4}`$ hard steps between resets at $`V=2048m^p`$ for any fixed integer $`p\gt4`$.
* For a suitable fixed $p$ and encoding family, the [average range test (34)](sweep.md) holds for logarithmic widths. It charges each index once across both signs on a sweep of all array edges, adapting [the degree argument](https://github.com/amcnamara/research-complexity/blob/c7f41f6e189f457f70f0576a3a6a701c4ef1c274/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/degree-sweep.md). Each start now pays for $q$ forward comparisons. The converse follows from the weight rank.

The [two controls](contrast.md) and [positive rank modification (37)](lift.md) distinguish the degree and game hypotheses. If valid unrestricted ranks exist, some such ranks can violate even (34) on the indicated arrays while keeping **all** their level tests. Hence the next decision is whether one can select a suitable rank from unrestricted existence. A proof that every rank automatically has the required stability would fail. A concrete alternative is to control the actual directed losses in (33) after choosing the rank, allowing large unused ranges elsewhere.

[Proof dependencies, comparison limits, executable checks and attribution](verification.md) are recorded separately. The Lean checks cover stated intermediate lemmas. The main equivalences and circuit constructions remain hand arguments.
