# Scope of verification

From the checkout root, with the pinned Lean toolchain and the usual sibling mathlib build available, run

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-batches
python3 "$d/replay.py"
python3 "$d/checks.py"
python3 -B "$d/unique.py"
node graph/github_math.cjs "$d"/*.md
```

## Finite arguments in Lean

[replay.py](replay.py) compiles all seven modules into a temporary directory with Lean 4.19.0, trust level zero and warnings as errors. The reported `#print axioms` lists use at most `propext`, `Classical.choice` and `Quot.sound`. There is no extra mathematical axiom. The checks address two parts of the [batch proof](batches.md) and the graph of the [shorter specialization](observations.md).

### From a successful reference input to opposite colours

* [Layers.lean](Layers.lean) gives both vertex maps on arbitrary blocks. `intact_tails` and `broken_tails` classify every mutual-edge tail. `intact_blue` and `broken_red` prove validity, existence of another endpoint and the colour of **every** such endpoint. The hypothesis `cycle` means that from any core index one can reach any specified index by following the given function. A single cyclic permutation has this property. The vertex bit $d$ in [the layout](layers.md) is arbitrary on probes. The tail equation first forces $d=0$ on the input, and the successor also has zero in that position. Both facts are used when substituting the dead wires.
* [Short.lean](Short.lean) proves `valid`, `uniqueBlue` and `uniqueRed` for the one-answer specialization. They verify the source conditions, characterize the tails, determine the unique other endpoint and prove its colour given the intact or broken target equations.
* [Switch.lean](Switch.lean) proves in `probes` that the test simulation works for either requested map at any supplied vertex. `switchLog` proves equality of the three reply lists, with each later list chosen by an arbitrary function of earlier replies. It needs agreement of the changed middle row only through list two. `switchCycle` and `collision` establish the precise effect of the changes and combine this with the two colour theorems.
* [Selection.lean](Selection.lean) proves `fromCounts`. The inputs are an intact reference, exceptions and first-list replacements with the required properties, and the two bounds on confined rows, before and after changing the first table. It chooses the unused addresses and returns the pair with identical replies and opposite promised bits. The cardinal inequalities here are weaker than those established on the good events in the proof. The theorem does not assume that any intermediate table has a promised label.

### One conditional step of the row estimate

[Net.lean](Net.lean) and [Cover.lean](Cover.lean) give a deterministic finite proof of the short list in [the row argument](cells.md). The variable $I$ indexes rows, $Z$ indexes labels, and $m$ in the Lean lemmas is the **mean vector** of retained or zero rows. In this subsection $d$ is a set-size cutoff. Each possible row has squared norm at most $R$.

If $e$ is the sum of the deviations from the mean for a sample so far, the mean of $`(e-m)\cdot(p_i-m)`$ over the rows is zero. Choose a row making this dot product nonpositive. Then

```math
\|e+p_i-m\|_2^2
=\|e\|_2^2+2(e-m)\cdot(p_i-m)+\|p_i\|_2^2-\|m\|_2^2
\le\|e\|_2^2+R.
```

Thus `sample` gives a list of length $k$ with squared error of the sum at most $kR$. By Cauchy–Schwarz, the sample **average** has error at most $`\varepsilon`$ on every set of at most $d$ labels when $`dkR\le(k\varepsilon)^2`$. This condition holds eventually for $`R=n^{-1/2}`$, $`k=\lceil n^{3/4}\rceil`$, $`d=O(n)`$ and $`\varepsilon=a_t/(4r)`$. The sample maximizer over sets of size at most $d$ loses at most $`2\varepsilon`$ in mean score, the conclusion of `catchHeavy`.

`netSize`, `catches` and `count` use a common finite pool $V$ of possible vectors fixed before the batch. They bound the number of realizations with **some** set of mean score at least $`t+2\varepsilon`$ by $`|V|^k`$ times a uniform bound for **each fixed** set at score $t$. The pool may include possibilities from different rows or histories consistent with that fixed batch. In the application take the pool of subcell vectors and zero at one preceding history. At batch $j$ use $`t=a_j/(2r)`$.

[Moment.lean](Moment.lean), `moment`, proves the fixed-set exponential estimate by summing over the product of independent finite row spaces. For scores in $[0,1]$ with bounds $`u_i`$ on their separate means, the fraction with **sum** at least $T$ is at most

```math
\exp\left((e^\lambda-1)\sum_i u_i-\lambda T\right)
\qquad(\lambda\ge0).
```

Use the preceding row masses for $`u_i`$ and multiply the mean threshold by $rn$ to get $`T=a_t n/2`$.

**Remaining hand derivations.** The representation of conditional histories as uniform products, deletion of thin cells, cardinality of the pool, accumulation of the conditional estimates, sign choice, cycle probability, intersection, asymptotic constants, list budgets, public-data conversion and padding are in the written proof. The Lean lemmas do not form an end-to-end formalization of the asymptotic theorem. The upper bound uses the separate [affine proof](../bit-partition/Affine.lean) at `6579feed7ae7e5db0e347673b9cee6129c5e1043`.

## Synthetic checks

[checks.py](checks.py) constructs the literal unary records with one live label in each pair. It classifies all parameter tuples at each indicated size by the cycle promise and enumerates the mutual edges on each included tuple. In the last two rows it enumerates the whole image of $P$ by all assignments to the distinct input wires of $P$. Every tail must lie in this image. The other rows scan every vertex.

| $`(n,\lvert A\rvert,\lvert B\rvert)`$ | Intact blue | Broken red | Outside these two cycle types |
|---|---:|---:|---:|
| $`(1,2,2)`$ | 32 | 32 | 0 |
| $`(2,2,2)`$ | 16 | 64 | 944 |
| $`(2,3,3)`$ | 1,728 | 6,912 | 53,568 |
| $`(3,3,3)`$ | 576 | 5,184 | 1,253,952 |

The last column is excluded by the constructed subfamily. Such a tuple might still satisfy the endpoint promise. A separate three-batch example changes a reply in batch two under the first replacement, then a reply in batch three under the second replacement, and compares the identical final transcripts under the last switch. It scans all vertices for all four stages and for the break at each core row. This tests the chronology and graph equations. It gives no asymptotic estimate. The [one-answer comparison](observations.md#reproduction) reports the separate checks of the shorter layout and the printed records.
