# Strict thresholds on two triples

SYNTH · `cr-clipping` · `reuse` · candidate lemma. A dense quadratic can change the order of a block's scores with every assignment of the other block. The argument below tests the same threshold along diagonals as well as rows and columns.

## A sharp case with arbitrary interactions

On the sign cube, prescribe the parity (product of signs) in each disjoint block. Write $C$ for the resulting cell and $S$ for the strict positive set of **one** real polynomial of degree at most two. Include its constant in the polynomial. Let $`B_r=\binom r{\lfloor r/2\rfloor}`$. Then

```math
 |C\cap S|-|S\setminus C|\le\prod_i B_{r_i} \qquad (1)
```

when at most two blocks have size above two, and those blocks have size at most four. Interactions between any pair of spins are allowed. The statement includes ties. It tests the threshold strengthening of [the exponential estimate (11)](../cr-two-marks/product.md) at `6c8cbb8285bd7143e23ab6545c28192e712507d1`. No use of that estimate is needed here.

First take two triples. Flip one spin in either block as needed so that $C$ asks for two positive parities. Index the four positive-parity triples by $`v_i`$. The other four are $`-v_i`$. An **error** is a word in $`C\mathbin{\triangle} S`$. For each $`(i,j)`$ let $`e_{ij}`$ count all errors among $`(\pm v_i,\pm v_j)`$ with signs chosen independently. Since $`|C|=16`$, we need at least seven errors.

* Each row contains an error. With $`v_i`$ fixed the other triple would otherwise be classified perfectly by parity. The sum of a quadratic over its four positive-parity words equals its sum over the other four, by orthogonality. Perfect classification requires one sum positive and the other nonpositive. Fixing $`v_j`$ instead gives the column test.
* For every permutation $`\pi`$ of four letters there is also an error in some $`(i,\pi(i))`$. To see this, the coordinate permutations and sign flips of product one on a triple give $`6\cdot4=24`$ linear maps permuting the four $`v_i`$. The action is faithful since these vectors span three-space. Hence one such map $T$ realizes $`\pi`$. Restrict to $`(x,Tx)`$. It tests a single parity on three variables by a quadratic. Its four desired words are paired with their negatives. Sum equality again forces an error.

### The counting step

More generally, if a nonnegative integer grid on $m$ rows and $m$ columns has positive sum on each row, column and permutation, then its entry sum is at least $`2m-1`$. Indeed the zero entries admit no perfect matching. By Hall's theorem some $a$ rows have fewer than $a$ zero neighbors. Hence they meet $b$ columns in a positive rectangle with $`a+b\ge m+1`$. The remaining rows and columns force an entry sum of at least

```math
 ab+\max(m-a,m-b)\ge 2m-1 .
```

Take $`a\le b`$ by transposition. For $`a=1`$, we have $`b=m`$. Otherwise $`(a-1)(b-2)\ge0`$, so $`ab-a\ge a+b-2\ge m-1`$. With $`m=4`$ the seven forced errors give $`16-7=9=B_3^2`$.

For a block of size four, fix one spin and sum the two bounds, using $`B_4=2B_3`$. For a block of size at most two, sum only over assignments satisfying that parity, discarding nonpositive contributions on the others. There are $`B_r`$ such assignments for a feasible parity, including $`r=0`$. A single remaining triple uses just the row argument. With no remaining spins use the trivial bound one. An infeasible cell is immediate. Conversely one can select the tuple of central count levels by taking one half minus the sum of squared deviations of the negative-spin counts from their central integers. Flips carry the equality case to any feasible cell.

## What the test adds

The [additive argument](../cr-two-marks/rectangles.md) at `b978965310f3d4b8bc0d87c4259f49ec73f77d01` uses a common ordering of prefixes. The [convex count argument](../cr-two-marks/counts.md) at `332d02e3e0857b3c96ee097344009e6690e6cab2` already covers the rotated strips in the first test. The diagonal proof permits both dense interactions and scores depending on individual words. Row and column tests alone would permit just four errors on the grid diagonal. A permutation avoiding it shows the extra constraint. The step using all permutations fails already for five spins per side. There are $`2^4\,5!=1920`$ even signed coordinate permutations but $`16!`$ permutations of the positive-parity words. Even the same grid bound with $`m=16`$ would give only 31 of the 156 errors required.

The single-triple identity is the simplest orthogonality case of [Aspnes, Beigel, Furst and Rudich, author text, Lemma 2.3 and Theorem 3.1](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf). The joint count here is a deduction. The earlier prediction of a violation by an oblique strip missed the already published convex control. The initial numerical test of two triples used linear feasibility after symmetry reduction. The following replacements are exact.

## Checks

* [triples.py](triples.py) checks the 24 bijections and the restriction identity on every monomial through degree two. It finds no grid cover with at most six positions and 496 with seven. It also replays the preliminary strip calculation over all four cells, equal lengths 3 through 14 and nonnegative coprime coefficients at most one above the length. Tied scores stay together.
* [Hall.lean](Hall.lean) proves `GridErrors.grid` for every finite index type using Mathlib's Hall theorem. The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The reduction of quadratic thresholds to the grid and the extensions by restrictions are hand proofs.

From the repository root with Lean 4.19.0 and adjacent Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
d=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-clipping
python3 -B -W error "$d/triples.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Hall.lean")
```
