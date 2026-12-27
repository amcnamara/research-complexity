# Exact controls and formal coverage

## Why the conditioning matters

Take two uniform bits, observe their noisy parity once with reply one and reconstruct both as zero. The posterior masses in binary order are $`(1,3,3,1)/8`$. Under the [tilt in (1)](converse.md#two-uses-of-one-error-vector) the normalizing factor is $`17/32`$ and the mean loss is one. Thus the joint divergence is $`\ln(17/16)`$.

For either bit, given the other truth the conditional error probability is $1/4$ or $3/4$ with equal probability. By the expression in (3) the **sum** of the two mean conditional divergences is $`\ln(35/32)\gt\ln(17/16)`$. Each by itself is at most the joint divergence. This refutes a step that would sum all single-site charges on the same transcript. A random independent set on this one edge gives half of each, as in (4).

## Exact minimax test

Use four bits, one report bit and a cap of five adaptive reads, including repetitions. The fixed pairing is the first two and the last two positions. Every model below permits all four singletons. The error is the optimum over protocols of the maximum over fixed words and late indices, before coins.

| Extra measurements | Optimal error | Optimal error if the centers differ in exactly three positions |
|---|---|---|
| None | $`199/512`$ | $`199/512`$ |
| The two disjoint parities | $`199/512`$ | $`199/512`$ |
| All six parities | $`391/1024`$ | $`395/1024`$ |

The improvement from crossing at this cap is $`7/1024`$. All entries exceed $1/3$ and the report rate is larger than the small-slack rate. This is a finite test of the mechanism, separate from the asymptotic proof.

**Why the enumeration is exhaustive.** Uniform word and index lower bound worst-case error. For this average, fix all coins and couple the four possible reader questions into two answer words. Conversely, random XOR translation and a uniform permutation preserving the pairing make any deterministic average error pointwise. The within-pair and whole-pair swaps act transitively on positions and preserve all three measurement models. All the coins for this four-bit symmetrization can be fair binary coins of fixed length. Shorter paths can be padded.

Translate the first answer word to zero, transforming replies accordingly. Write $C$ for the positions where the second word differs. Both words always answer zero off $C$, contributing error $1/2$ there on average. On $C$ the observer chooses between all zeros and all ones. Equal words give overall error $1/2$, so take the five nonempty orbits represented by binary masks $`1,3,5,7,15`$, with the first position least significant.

For word $x$ let $`g_C(x)=|C|-2|C\cap\{i:x_i=1\}|`$. Use unnormalized integer likelihood weights $`w_x`$, initially all one. At a leaf the gain over guessing, in units of half a mismatch, is $`|\sum_x w_x g_C(x)|`$. At an internal node with $r$ reads left, the recursion for a fixed $C$ is

```math
G_C(w,r)=\max_a\bigl(G_C(w^{a,0},r-1)+G_C(w^{a,1},r-1)\bigr).
```

Here $`w_x^{a,j}`$ multiplies $`w_x`$ by three if the true reply to $a$ is $j$ and by one otherwise. Only the query is maximized at each node. Choose $C$ once at the root, so the reader uses just one bit with no hidden decision tree information. The final error is $`1/2-\max_C G_C({\bf1},5)/(8\cdot16\cdot4^5)`$. The factors divide by twice the number of positions, the number of words, and the common denominator for reply probabilities.

## Replay

Run from the repository root with Python supporting `int.bit_count` and the project's pinned Lean environment.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads
python3 -B "$ticket/control.py"
python3 -B "$ticket/formal.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[The exact check](control.py) uses the standard library. It asserts both exponentiated divergences and all fifteen error values. For the first three masks all three models give $`821/2048`$. The last two masks give the three-position and optimal columns above.

[Lean](PairReads.lean) with [the replay driver](formal.py) checks four statements with warnings as errors. The driver follows the [earlier pin check](https://github.com/amcnamara/research-complexity/blob/4827158fb1d8f321403671c2b91da0a641f6bfad/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-plans/formal.py). It requires Lean 4.19.0 and the sibling `math` checkout with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its manifest dependencies.

* `firstMass` proves the exact sum of a weight over permutations in which its vertex comes first in a specified neighborhood, by exchange and double counting.
* `independentCharge` proves that a budget on every independent set bounds the sum of the individual charges divided by closed neighborhood size. In (4) take the charge to be the conditional mean of $`3^{-|V_i|}`$ at the leaf and the budget to be $`32D(P_z\Vert Q_z)`$.
* `extract` proves the finite weighted implication from the two moment bounds to the mean absolute score. Use $`u=|V_i|\ln3`$, $`y=1+d_i`$, $`A=32\gamma`$ and $`D=1+\bar d`$. Tapes in a bounded finite tree can be grouped by the deterministic observer and reader functions they induce.
* `cut` proves $`b\le s(b+1-s)`$ for the nonempty cuts used by the [block test](construction.md#a-test-for-one-block).

Each `#print axioms` returns only `propext`, `Classical.choice` and `Quot.sound`. The probability model, report inequality, conditional factorizations, signed drift, orientation argument, stopping and coding bounds, limits and interpretation of the enumeration are hand arguments. The computation is separate from the Lean proofs. No independent review is claimed.
