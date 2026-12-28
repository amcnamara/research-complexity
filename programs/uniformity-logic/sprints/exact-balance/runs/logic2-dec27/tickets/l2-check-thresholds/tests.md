# Cancellation and conflicting replies

Independent controls for [the finite comparison](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md) and [the uniform implication](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md) at the designated revision. The scope is the two claims in the addressed statement. These controls use no table answers.

## A swap inside the iteration range

Take $`n=b=35`$ and $`N=q=2^{35}`$. On the binary cube let $`x(z)`$ be bit zero of $z$. Obtain $y$ by swapping the entries at zero and the vector with just that bit set. A count of the entire population never distinguishes them. The relative distance is $`p=2^{-34}`$. The proposed step takes $`D=2^{32}`$ and $`s=38`$.

Here the count $X$ on the first string admits a separate exact control. In the [sample addresses](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#one-step), bit zero of the shift is $`\ell(C+uE)`$, since the field power of index zero is one. The binary functional $`\ell`$ given by the dot product with one is nonzero. The first $D$ elements $u$ form a binary subspace of dimension $`32`$. As $E$ varies, the functionals $`u\mapsto\ell(uE)`$ on the full field run over the entire binary dual exactly once. Indeed a nonzero difference of multipliers is invertible, so restrictions to that subspace are uniform. Only a fraction $`1/D`$ vanish on it. For every other multiplier, half the samples have each bit value for **every** base and offset. Thus $`X=D/2`$ outside that exceptional fraction.

Let $J$ count samples hitting either of the two swapped entries, with repeats. From the pair bound for this set, $`\mathbb E[J(J-1)]\le1/16+2^{-34}`$. Subtract it from $`\mathbb E J=1/4`$. Even allowing complete overlap of single hits with the exceptional multipliers up to their full capacity, the mass with $`J=1`$ and $`X=D/2`$ is at least

```math
 3/16-2^{-34}-2^{-32}.
```

Each of these hits crosses either $`D/2`$ or $`D/2+1`$. One of the two thresholds separates more than $`1/16`$ of the expanded positions. Some fixed suffix retains at least that fraction by averaging. This tests the orientation and concentration objections on a particular pair. The check uses the pair bound, but bypasses the general tail estimate. No huge field enumeration was performed.

## Two possible populations for one transcript

Fix the same source, block and internal exponent. Imagine two assignments of fractions both consistent with the same replies, allowing the near sets and all errors to differ. Use the [grid and row construction](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#turning-a-row-into-forced-replies) with $`R=q^6`$. In either assignment a column is good when it has at most $`N/q^5`$ near labels. Assume $`q\ge2^{35}`$, which holds eventually. For a column good for both assignments, take any one map. Each assignment has at most $`N/q`$ dirty rows, by the leaf permutations.

On a row clean for both, opposite demanded outputs incur eight forced errors in total between the two assignments for that literal. The union of the dirty rows can be charged in full. If $d$ rows of this map differ, counting replies directly gives

```math
 8d\le 8(2N/q)+2\cdot 8N\,2^{-36}\lt 8N\,2^{-32}.
```

The argument permits new dirty rows and new error locations on every map. The finite assertion then forces fewer than $`N/q`$ differing labels in that column. At most $`2q^5`$ columns fail the joint test, since near intervals for either assignment are disjoint. Thus at most $`3NR/q`$ grid cells can differ. Opposite forced demands at a source length already differ on the middle third of the grid, at least $`R/4`$ cells. Ambiguity on that scale cannot be hidden at more than $`12N/q`$ lengths for this fixed exponent. This is a consistency test. The uniform implication still needs the actual deterministic choice and its running time.

## Reproducible checks

[swaps.py](swaps.py) independently enumerates the four-sample construction at $`m=5`$ using multiplication by power tables. Quotienting by the first shift preserves counts because all base translations are restored. The script covers all $`33{,}554{,}432`$ expanded rows. Of these, $`5{,}656{,}064`$ repeat an address. For the $`31`$ possible nonzero swap offsets and the $`16`$ separating linear masks per offset, both strings have weight $`16`$ out of $`32`$. Between $`345{,}496`$ and $`354{,}832`$ rows hit both changes equally often and cancel. The least of the $`496`$ best threshold distances was $`86803/1048576`$. Here $`Dp=1/4`$ but the starting distance is already above the stopping threshold.

The second test expands widths $`5,25,53`$ with two four-child levels. Across $`352`$ selected suffixes, all $`5632`$ path maps were permutations, even though $`11104`$ output rows repeated addresses. This is a sample of suffixes. The last test enumerates $`4096`$ cases for eight replies, both proposed labels and both dirtiness flags. A four-to-four tie elects zero.

[Crossings.lean](Crossings.lean) verifies six finite lemmas. The first two use the diagonal covariance expansion, energy identity and bias as hypotheses and derive the scaled covariance and ordered-pair bounds. The rest check the row charge, incompatible distances under a common transcript, the majority margin given the minimax charge, and the final factor $`54`$ from per-exponent budgets. The majority lemma uses uniform caps for dirty rows and errors on each map. The actual counts on the separating map alone need not bound the maximum on other maps. All six report only `propext`, `Classical.choice` and `Quot.sound`. The field, probability space, clock implementation and asymptotic reasoning remain hand arguments.

From the checkout root, in the existing Lean 4.19.0 environment, run

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-thresholds
python3 -B "$here/swaps.py"
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
run_lean_check() { "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin; }
run_lean_check < "../$here/Crossings.lean"
```
