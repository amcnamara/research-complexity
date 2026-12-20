# Smoothing the report counts at every scale below the square root

**COINS · j20-coins-symmetry · 20 December 2026.** The [coset criterion](j20-coins-symmetry-residues.md) at `b54c1fcde` holds with **independent bounds**

```math
b_n=o(n),\qquad m=o(\sqrt n).\qquad (1)
```

In particular **all** symmetric perturbations depending on the input counts and joint counts modulo such $m$ have the same optimal asymptotic TV with and without feedback, for arbitrary fixed positive observation and reference channels. The main result below also covers nonperiodic laws. After separation into feasible partitions, the conditional joint counts in the remaining directions have a local smoothness estimate in the original integer lattice. Thus vanishing-scale irregularities in those directions can be erased. What this leaves is the conditional law of the fluctuations on the square-root scale.

## A bound on products of phases

Take independent random words $U,W$ on fixed finite alphabets. Let $W$ have any dependence between letters. For a partition $e$ of its letters assume the largest atom of the **whole class word** has probability at most $`\exp(-a n)`$, for a fixed $`a\gt0`$. The distribution of $U$ is a product of possibly different laws, each with every letter probability at least $`s\gt0`$, conditioned on an event of probability at least $`\exp(-\kappa n)`$. For unit complex numbers $`u_{xz}`$ set

```math
d(z,z')=\max_{x,x'}|u_{xz}\overline{u_{x'z}}-u_{xz'}\overline{u_{x'z'}}| .
```

Suppose columns in different classes have distance at least $`\Delta\gt0`$. There exist $`\kappa,c\gt0`$ and $`C\lt\infty`$ depending only on the alphabets, $a$ and $s$ such that

```math
\left|\mathbb E\prod_{i=1}^n u_{U_i,W_i}\right|\le C\exp(-cn\Delta^2).\qquad (2)
```

This estimate permits the partition and phases to vary with $n$. We need it only for $`\Delta\ge 1/n`$, since the remaining range is trivial with fixed constants.

**Taking many copies on the second side.** Set $`k=\lceil1/\Delta^2\rceil`$ and use $`2k`$ iid copies $`W^j`$. Jensen applied to the conditional mean given $U$ bounds the $`2k`$-th power of the left side by the corresponding absolute moment. Drop the conditioning event of $U$ at a cost $`\exp(\kappa n)`$ before expanding this nonnegative moment. The resulting bound is

```math
\exp(\kappa n)\mathbb E\prod_i H_i,\qquad H_i=\left|\sum_x p_i(x)\prod_{j\le k}u_{x,W_i^j}\prod_{k\lt j\le 2k}\overline{u_{x,W_i^j}}\right|,\qquad (3)
```

with $`p_i`$ the unconditioned product factors. We show exponential decay in $n$ for the expectation, uniformly over $k$.

**A random order of exposure.** Expose sites in one independent uniform random order common to all copies. Consider its first $`l=\lfloor\epsilon n\rfloor`$ steps with fixed $`\epsilon\gt0`$ small. At every prefix in every copy require that the probability of its values given the specified sites under its original word law be at least $`\exp(-an/2)`$. Failure anywhere has probability at most

```math
2k(l+1)|\mathcal Z|^l\exp(-an/2)=\exp(-\Omega(n))
```

as an upper bound for small enough $`\epsilon`$, using $`k\le n^2+1`$. The order is independent, so this is just counting possible prefixes. The exposed letters are the **full** letters. A fixed order could reveal all later classes in early letters.

At a good history, each copy has remaining class-word entropy at least $`an/2`$ in nats by the maximum atom bound divided by the prefix probability. Its sum of remaining one-letter class entropies is at least that large. At a uniformly random next site $i$, each copy therefore has expected class entropy at least $`a/2`$. By compactness on a fixed alphabet there is $`\lambda\gt0`$ such that the mean over the random next site of the probability of different classes in two independent draws from that site's conditional distribution is at least $`\lambda`$ for each copy. For example, entropy at least $`a/4`$ occurs with probability at least $`a/(4\log|\mathcal Z|)`$, and disagreement is bounded below there.

**Phase spread in one step.** Conditional on the history and the next index, the copies are independent. For two input letters $x,x'$ let $`v_{j,xx'}`$ denote one minus the squared modulus of the conditional mean of the unit ratio $`u_{x,W_i^j}\overline{u_{x',W_i^j}}`$. It equals half the expected squared difference on two independent draws from this marginal. Put $`L=|\mathcal X|^2`$. Summing over input pairs pays at least $`\Delta^2/2`$ times the probability of different classes. Consequently

```math
\mathbb E_i \sum_{j,x,x'}v_{j,xx'}\ge k\lambda\Delta^2.
```

For the next step we need a **constant probability** of spread. Use the sum over copies of their class disagreement probabilities, bounded by $`2k`$ and of mean at least $`2k\lambda`$. With probability at least $`\lambda/2`$ this sum is at least $`k\lambda`$. At any such index some pair satisfies $`\sum_j v_{j,xx'}\ge k\lambda\Delta^2/(2L)\ge\lambda/(2L)`$. Its accumulated ratio in (3) thus has conditional mean of modulus at most $`\exp(-\lambda/(4L))`$ by independence, including the conjugated factors. In the expansion of $`H_i^2`$ this gives a loss at least $`s^2(1-\exp(-\lambda/(4L)))`$ from one. Hence the conditional expectation of $`H_i`$, averaging the next index too, is bounded by a constant strictly below one at every good history.

Iterate this estimate on products stopped by discarding failed histories. The discarded contribution is at most the failure probability since $`H_i\le1`$. All factors after the first $l$ can be dropped. Thus $`\mathbb E\prod_i H_i\le C_0 e^{-c_0 n}`$ uniformly. Take $`\kappa=c_0/2`$ and the $`2k`$-th root in (3), using $`k\Delta^2\le5`$. This proves (2).

## Turning correlated observations into independent words

Return to iid $`p(x,y)=\pi(x)A_x(y)\gt0`$ and the model, criterion and notation of [the residue proof](j20-coins-symmetry-residues.md). Here $`\mathcal Z`$ is the report alphabet. Introduce an iid latent word $L^n$ so that conditionally the two words are independent products with all probabilities bounded below. To construct it, take a stochastic matrix from $L$ to $X$ close to the identity, with all entries positive. Multiply the joint matrix $p$ on the left by the inverse of its transpose to obtain the joint matrix of $`(L,Y)`$. The latter has positive entries by continuity and sum one. This is a proof device only.

For two observation words drawn independently given the same latent word, equation (8) of [the two-copy proof](j20-coins-symmetry.md) at `29cc87205` applies since the one-site joint law is positive. Write $`\tau=2/h-1\gt0`$ with $h$ from that inequality. For any disjoint events on the observation word with probabilities $`p_w\le e^{-dn}`$, writing $`p_w(L^n)`$ for their conditional probabilities gives

```math
\mathbb E\sum_w p_w(L^n)^2\le\sum_w p_w^{1+\tau}\le e^{-d\tau n}.\qquad (4)
```

Except with probability at most $`\exp(-d\tau n/2)`$, every such conditional probability is at most $`\exp(-d\tau n/4)`$.

### Separating the patterns by probability

Use the same observation-side retention test as in the residue proof. It discards only vanishing overlap with the target. When the protocol error tends to zero this discards vanishing probability. Work with fixed tapes and a rectangle $`a(X^n)b(Y^n)`$ with retention included in $b$, and the resulting report $`Z^n=z(Y^n)`$. For every partition of report letters consider the probability, under the original observation marginal, of its realized class pattern with $`b=1`$. Let $P$ be the fixed number of partitions. Fix $`d_0\gt0`$ sufficiently small for the feasibility argument following (4) of the residue proof. Choose a finite decreasing list

```math
d_0\gt d_1\gt\cdots\gt d_{P+1}\gt0,\qquad P d_{j+1}\lt \tau d_j/32 .
```

On every record choose the first of the $`P+1`$ intervals $`[d_{j+1},d_j)`$ containing none of the negative log probabilities divided by $n$. Each partition is heavy with pattern probability greater than $`\exp(-d_{j+1}n)`$ or light with probability at most $`\exp(-d_j n)`$. Split $b$ by this choice, the heavy set and all its patterns. Write $c$ for their common refinement, allowing the trivial partition. The word of $c$-classes is fixed by the split. For each $j$ there are at most a constant times $`\exp(Pd_{j+1}n)`$ splits. Infeasible refinements have vanishing mass by the same type argument as before.

For each partition apply (4) to the light patterns with $`b=1`$, before splitting. Union over $j$, partitions and $`2^{o(n)}`$ rectangles. With exponentially small exceptional probability in the latent word all light pattern bounds hold simultaneously. Further split the observation event by the exact report totals. Discard any such event whose conditional probability given the latent word is below $`\exp(-\tau d_j n/8)`$. Their total mass is negligible by the split count, even including polynomially many totals. After conditioning on the surviving event and latent word, the class word of every light partition therefore has maximum atom at most $`\exp(-\tau d_j n/8)`$.

Use the minimum of these positive exponents as the entropy parameter in (2). Condition the input side also on the input-by-class table for this fixed $c$-word and the indicator $a$. Discard input events of conditional probability below $`\exp(-\kappa n)`$ under the latent product. This costs vanishing mass. Indeed, within any one rectangle the observation splits are disjoint. Sum their probabilities first against the bound of polynomially many possible input tables times $`\exp(-\kappa n)`$, then sum over the subexponential number of rectangles. Given the remaining data, input and report words are independent, the input is a conditioned product as required in (2), and the maximum atom bounds for all light class words persist. Averaging tapes preserves the estimates.


## Uniform smoothing within each surviving record

On a surviving record of the conditioning just described, input-by-class counts and report totals are fixed. Use coordinates $D$ on the remaining table by omitting one reference input row and one reference report column **in each class**. Their number is $`q=(|\mathcal X|-1)(|\mathcal Z|-|c|)`$, with $`|c|`$ the number of classes. They determine the remaining integer table with the fixed margins by addition and subtraction, also over every modulus. When there are no coordinates the next assertions about unobserved variation are automatic.

For a frequency $`t\in[-\pi,\pi]^q`$ fill the reference positions by zero and exponentiate with the imaginary unit to form the columns of phases. Set $`M=\|t\|_\infty\gt0`$. Two columns in some common class of $c$ have distance at least $`2M/\pi`$ by comparing a maximal entry to the reference column and row. Connect columns at distance below $`M/(\pi|\mathcal Z|)`$, using $d$ of (2), a pseudometric. The connected components separate that pair by the triangle inequality. The component partition must be light, since every heavy partition is coarser than $c$. Distinct components meet the separation hypothesis in (2). We obtain the uniform bound on the conditional law

```math
|\mathbb E e^{i t^\top D}|\le C\exp(-c_1 n\|t\|_\infty^2).\qquad (5)
```

This statement concerns all surviving records with the same constants, even when the projection, partition and protocol depend on $n$.

**Residues.** At frequencies $`2\pi k/m`$ with shortest representative coordinates, summing (5) over all nonzero $k$ gives $`o(1)`$ for (1), by dominated convergence on the fixed-dimensional integer lattice. Inverting the transform shows conditional TV to uniform modulo $m$ tends to zero, with no factor $`m^q`$ lost. In full table coordinates this is exactly uniform on the coset from the residue proof. Complete the missing mass there as before. Its lower bound $`d_n-o(1)`$ applies under (1), and its $`O(m+\log(n+1))`$ one-way upper bound for the product lift already holds on this range. The two estimates imply the asserted operational equality for periodic densities.

**Local continuity.** Extend integer laws by zero. Inverting (5) and using $`|1-e^{i t^\top h}|\le \|t\|_\infty\|h\|_1`$ gives, for the conditional mass function $f$,

```math
\sup_u |f(u+h)-f(u)|\le C'\|h\|_1 n^{-(q+1)/2}.\qquad (6)
```

For a protocol achieving vanishing TV to a target bounded in density relative to the product, its unconditional counts are tight on the square-root scale about the reference means, by second moments under the product and TV. In any fixed box of radius $`K\sqrt n`$ about the corresponding means there are at most $`O_K(n^{q/2})`$ retained lattice points. Hence resampling $D$ uniformly in its lattice tile of side $`l_n=o(\sqrt n)`$ costs vanishing TV **averaged over records**. Inside the box use (6), and outside charge the two tails using a slightly smaller box for the original law. Then let $K$ grow. The argument also permits formal negative cells off the support, since their resulting mass vanishes. With high probability the central counts are strictly positive and the tiles give valid tables.

The distinction between a residue lift and this resampling is essential. Here a tile has a fixed location on the fluctuation scale. Its location need not be known to Bob and can still carry information about hidden counts. A replacement that reproduces the distribution of the fixed margins and central tiles to vanishing TV, with free common permutation and the same smoothing inside tiles, would suffice. We do not obtain such a replacement for arbitrary adaptive report words.

## An application to transcripts without a bound on turns

The [hidden joint table statement](j20-coins-symmetry.md) (1) also holds for arbitrary rounds with $`2^{o(n)}`$ leaves for each fixed choice of tapes. As there take communication in the standard protocol tree model, with the bound on padded communication or, for a binary tree, its worst depth $`o(n)`$. Under this bound the external information estimate in the proof of (2) there is unchanged, by padding and including the two margins. The central characteristic functions therefore still converge. For the local limit use (2) here directly with $`W=Y^n`$, the observation word itself.

In detail, condition on the latent word and on transcript rectangles including the two margins, fixing tapes. Drop either side of any rectangle whose conditional probability under the corresponding latent product is below $`\exp(-\kappa' n)`$, for a small fixed $`\kappa'\gt0`$. The discarded probability is exponentially small. Every nontrivial partition of observation letters has class-word maximum atom at most $`(1-s')^n`$ before restriction, for a positive lower bound $`s'`$ on the latent observation probabilities. First choose an entropy exponent strictly below $`-\log(1-s')`$ and then choose $`\kappa'`$ small enough to preserve it and meet the conditioning threshold of (2). Singleton alphabets are trivial. For the frequency array with one reference row and column, the component argument proving (5) now uses any nontrivial partition. The additive centering phase depends only on the known margins. Averaging the bounds over records and adding the exponentially small exception gives (3) of that earlier proof. Its inversion and central summation prove the result. This avoids any assumption on the growth of the round count in the application of [Yu, v1, Theorem 2](https://arxiv.org/html/2208.11152v1#S1.Thmtheorem2), which was used only for fixed rounds in the original argument. The comparison at central frequencies still uses [Hadar, Liu, Polyanskiy and Shayevitz, v1, Theorems 4 and 5](https://arxiv.org/pdf/1901.09100v1#page=19).

## Comparison and checks

[Rao and Yehudayoff, v1, Theorem 3](https://arxiv.org/pdf/2201.01374v1#page=3) give local smoothness at distance four for independent uniform subsets of a sign cube with an entropy sum above one bit per coordinate by a fixed amount. This includes the scalar inner product case with a much broader range of first-side restrictions. With fixed binary margins one step in the joint count changes the sign inner product by four. The application here uses products with nonuniform letter probabilities, class entropy only on a coarsening of one side, and simultaneous smoothing in all remaining directions. The high-moment proof supplies these requirements. Earlier local comparisons are in [the residue proof](j20-coins-symmetry-residues.md#what-remains). No priority or independent verification is claimed.

[Python](j20-coins-symmetry-smoothing.py) tests the order of exposure on 7439 prefix sets with all second-half classes disclosed by first-half tags in the fixed order. It evaluates 155 numerical moment inequalities including a global congruence restriction, and computes the unit-shift TV and residue TV exactly for four binomial laws. For $`n=1024`$ the count modulo $`2\sqrt n`$ is still at TV about 0.253 from uniform. [Lean](j20-coins-symmetry-smoothing.lean) verifies the averaged contraction and the sum over retained histories using `propext`, `Classical.choice` and `Quot.sound`. The probability, harmonic analysis and simulation arguments are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-symmetry-smoothing.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-symmetry-smoothing.lean)
```
