# What one saturated line forces for nonlinear slacks

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** The number of inequalities that must contribute at the all-ones opposite word has a sharp degree dependence. With degree at most $`k\ge1`$ on the changed line, the order is

```math
                         \Theta(1+m/k^2).
```

This counts the union needed across the corner prices at a line, with one section for all tests. It permits arbitrary, independently chosen nonnegative certificates at each price. At degree $`\lceil\sqrt m\rceil`$ **one** contributing inequality at equality already suffices, while the other inequalities handle the remaining words. We give an actual lift implementing all the prices together. The bound concerns incidences on one line. The total width is a separate question.

## 1. The test on a line

Use the [common experiment](../../../../SPRINT.md#the-common-experiment) on the one-selector piece. A label $j$ has weight $`\lambda_j`$, the weights sum to one, and the selector pair coordinates vanish. The selector-bank coordinates lie between zero and the corresponding weight and sum over labels to the bank singles. The mixed matrix is $Z$. A test $T$ specifies one bank and one word at each label. Let $L$ sum the scaled Hamming mismatches and let $A$ be $Z$ minus the sum over labels of prescribed bits times the opposite scaled means, in the appropriate order. For each sign matrix $H$ the required inequality is

```math
                     S_{T,H}=mL+\langle H,A\rangle\ge0 .                  \qquad (1)
```

All together these are exactly $`\|A\|_1\le mL`$. The body contains all one-selector atoms. At loss zero the prescribed bank is fixed at every positive label, (1) forces all readings and independent free bits at each label realize the point. This gives the complete winning faces. The radius is maximal even on atoms by changing one prescribed bit facing an all-one word.

Allow any real lift with free equations, affine output and possibly unbounded fibers. Fix **any** choice of one preimage per atom before all tests. For each $(T,H)$, choose any expression for (1) as a nonnegative combination of inequality slacks on the lift. Such expressions exist by LP duality since the optimum is zero. No common rule is assumed. All used slacks vanish on the entire lifted winning face.

Fix $T$, one label and one prescribed line, taking a row for definiteness. Consider atoms at this label differing in just this one prescribed bit. Write $`y=\mathbf1-z`$ for the opposite word, $z$ binary. Absorb the sign of the changed bit into the row of $H$. Write $R$ for its positive positions after that change of sign. The signs on **every other entry** are free. On these atoms

```math
                 S_R(z)=\sum_{b\notin R}z_b+\sum_{b\in R}(2-z_b)
                       =|z|+2|R|-2\sum_{b\in R}z_b .                   \qquad (2)
```

Here $`|z|`$ counts ones. The saturated atom is $z=0$ and the cancelling row is $`R=\varnothing`$. A change of the signs outside this row still gives equality there. The transposed test is identical.

For each $b$ take just one price with $`R=\{b\}`$, with arbitrary signs elsewhere. Call $I$ the union of slacks used with positive coefficient at those $m$ prices and having **positive value at the saturated atom**. Enlarging this union to all prices is allowed. For $`i\in I`$, let $`k_i`$ be the degree of the unique multilinear polynomial on the $m$-cube giving that slack on the chosen changed-line atom lifts as a function of $z$.

**Theorem.** For every such choice,

```math
                         \sum_{i\in I} k_i^2\ge m/576 .                    \qquad (3)
```

For each integer $`k\ge1`$ there is a single lift and section with degree at most $k$ on every changed line, and actual certificates for all (1), such that even the union over all prices at a fixed test and line uses at most $`\lceil m/(k^2+1)\rceil`$ positive slacks at saturation. In particular (3) gives the right order for this count. The set of all available inequalities, even unused ones, can be larger.

## 2. A weighted drop estimate

Normalize each such slack to a function $`f_i`$ with $`f_i(0)=1`$. At the singleton price $b$ the value of (2) at zero is two. Divide each contribution there by two, obtaining weights $`\alpha_{bi}\ge0`$ summing to one over $i$. At all other words the omitted slacks make nonnegative contributions. Thus

```math
             \sum_i\alpha_{bi} f_i(z)\le 1+|z|/2-z_b .                   \qquad (4)
```

At $`z=e_b`$ the right side is $1/2$. Since the functions are nonnegative, at least $1/3$ of the weight is on slots satisfying $`f_i(e_b)\le3/4`$. For each $i$ let $`s_i`$ count the positions satisfying this last condition, and let $`a_i=\max_b\alpha_{bi}`$. Then

```math
             m/3\le\sum_i s_i a_i,\qquad
             0\le a_i f_i(z)\le 1+|z|/2.                                \qquad (5)
```

Fix a slot with $`s=s_i\gt0`$, write $`a=a_i`$, $`f=f_i`$, $`k=k_i\ge1`$. On its $s$ positions independently take a deletion with probability $t$ and keep all other $z$ bits zero. Set

```math
              P(t)=a\,\mathbb E f(z),\qquad
              Q(t)=\frac{P(t)-a}{st}.
```

Taking expectations monomial by monomial shows that $P$ has degree at most $k$. Since $P(0)=a$, $Q$ extends to a polynomial of degree at most $k-1$. The first derivative of $P$ at zero sums the changes at the $s$ single deletions, giving $`Q(0)\le-a/4`$. Pointwise $`-|z|\le af(z)-a\le3|z|/2`$ by (5) and $`0\le a\le1`$, distinguishing the zero word. Thus $`-1\le Q\le3/2`$ on $[0,1]$.

For $`s\ge8`$, positivity of $P(8/s)$ gives $`Q(8/s)\ge-a/8`$. By the univariate Markov inequality on $[0,1]$, $`\sup|Q'|\le3(k-1)^2`$. Consequently

```math
                   a/8\le 3(k-1)^2(8/s),\qquad as\le 192k^2.
```

For $`s\lt8`$ the last bound is immediate. Summing in (5) proves (3). The weighted estimate matters because a factor can concentrate its decrease on many positions by having very small weight at every singleton price.

## 3. Matching factors and a common lift

Partition the opposite bank into blocks of at most $`k^2+1`$ positions. On a block of size $s$ let $h$ count deleted positions. For $s=1$ put $f(h)=1-h$. Otherwise use the Chebyshev polynomial $`T_k`$ of the first kind and set

```math
             f(h)=
             \frac{1+T_k((s+1-2h)/(s-1))}
                  {1+T_k((s+1)/(s-1))}.
```

This has degree at most $k$, takes value one at zero and lies in $[0,1/2]$ for integers $`1\le h\le s`$. Indeed the cosine identity bounds the numerator by two and below by zero on those inputs. For $`w\ge0`$ the recurrence gives $`T_k(1+w)\ge1+k^2w`$. The first difference at index one is $w$, and each next difference adds $`2wT_i(1+w)\ge2w`$. This gives denominator at least four. Powers of binary coordinates can be reduced without increasing degree.

Use one function $f$ per block and two functions per position of that block,

```math
                             z_b,\qquad 2(1-f)-z_b .
```

Both position functions are nonnegative and vanish at the zero word. For a cancelling sign take the first. For a positive sign take the second plus $2f$. This gives (2) on **every** word, with just the block factor positive at zero for a nonempty choice of positive signs within the block.

To implement the calculation for all atoms and prices, install these functions separately for each label, each bank as prescribed side, each line, and each of the two possible actual bits on that line. Multiply each function on atoms by the indicator of its label and actual bit. A price uses only its specified orientation at each label and the actual bit opposite to its prescription. Adding the expressions for every mismatch gives (1) on all atoms even for multiple changed lines. These are the same column factors for every choice of words, orientations and signs. On any changed-line restriction even the factors for the other orientation have degree at most $k$, since their opposite input is fixed there and the indicator of their actual bit has degree one.

Introduce one nonnegative variable for every installed factor and impose as free equations all identities (1) with the indicated coefficients, using the affine left sides in the displayed coordinates. Impose the usual marginal equations and bounds, and one may add the four pooled product bounds as well. The fixed factor values give true atom preimages. All fractional feasible points satisfy every price by nonnegativity, with the same certificates on the whole lift. The output is bounded by the marginal bounds and (1). This costs

```math
         4pm(2m+\lceil m/(k^2+1)\rceil)+O(pm+m^2)
```

inequalities. Only the block terms in the appropriate orientation contribute at a saturated changed-line atom. This proves the upper claim. It is an example for the incidence count and **does not improve the total upper bound**.

## 4. Verification and provenance

* The comparison is [the earlier signed-line argument, §2](../mf-active-radius/alternating.md#2-lower-bound-with-only-the-section-assumption) at `7f718b6a82164196a57b568b62f7411722897731`. There the number of helpful positions per active affine restriction could be truncated at two. Here arbitrary nonlinear functions incur a squared degree in the weighted bound. This is a count at one line. Even summing (3) would require controlling reuse across lines and labels.
* The polynomial input is the classical Markov inequality, as in [Nisan and Szegedy, 1994, Theorem 3.4, p. 308](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=8). Compare their symmetrization and Boolean approximation arguments in §3. The present functions have a growing envelope in the deletion count. We use a divided difference of a Bernoulli average and the maxima of the individual price weights. The construction of a lift from the table is the elementary nonnegative factorization direction of [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). Only the displayed direct argument is needed for that direction.
* Program, semantic and academic searches used polynomial approximation of OR, symmetric Boolean functions and nonnegative slack factorizations. References and citations were checked for [Nisan and Szegedy](https://doi.org/10.1007/BF01263419), arXiv 1204.0957 and [its journal DOI](https://doi.org/10.1287/moor.2014.0694). Snapshots include arXiv 316 through 29 December 2026, S2AG CS dated 10 November, July Crossref links and selected OpenAlex updates dated 30 December. Older references and journal changes have incomplete coverage. Priority open.
* [Exact replay](degree.py) checks 13,649 rational block values and vanishing higher differences through degree ten, and 349,520 sign and word pairs for $`1\le m\le8`$, $`1\le k\le4`$. [Lean](Degree.lean) checks the mass and quotient inequalities, the derivative implication, summation, Chebyshev difference step and residual identity. Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The derivative argument, lift construction and general reductions are hand proofs. No independent review.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-endpoint
python3 -B "$d/degree.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Degree.lean")
```
