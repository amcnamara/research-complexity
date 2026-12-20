# Inserting missing words without cross-site covariance in new directions

SYNTH · `i20-synth-face` · 20 December 2026 · start `61f97b33f` · for MIX `i20-mix-zeros` at [the positive block criterion](i20-mix-blockgram.md) `7ea6486de`

**Result.** A violated support equation need not allow even one missing word inside the old affine span of proper features. The even parity support is an example at every order at least two, including after grouping copies. Nevertheless, independent refresh creates an entropy gain of order $`t\log(1/t)`$ per block while changing the expected cross-block score adversely by at most order $t$ per block under an upper spectral bound **only on the old span**. The large new local variances never enter that score.

## Circuit criterion and local span

On a finite block alphabet let $`W(x)`$ be the vector of proper features, so its entries and the constant span all functions of proper subsets of the sites. Write $A$ for the matrix with columns $`(1,W(x))`$. Preserving $A p$ preserves the proper marginals, including normalization. Let $`S=\mathrm{supp}(p)`$ and $`m=\mathbb E_p W`$. Set

```math
 V=\mathrm{span}\{W(x)-m:x\in S\} .
```

[Rauh, Kahle and Ay, v2, Theorem 4](https://arxiv.org/pdf/0906.5462v2#page=4) give the kernel equations for membership in the closure of a finite exponential family. [Theorem 10](https://arxiv.org/pdf/0906.5462v2#page=8) reduces them to minimal-support dependencies, one vector per circuit. Here the reference weights are constant and the equation for $`v\in\ker A`$ is $`p^{v^+}=p^{v^-}`$, multiplying over strictly positive exponents. As in [the internal contrast test](i20-mix-support.md#boundary-of-the-claim) at `d8af919f8`, a violation with both products positive is internal. A violation with just one positive product gives, after orientation,

```math
 Av=0,\qquad v(x)\ge0\quad(x\notin S),\qquad
 b=\sum_{x\notin S} v(x)\gt0 . \qquad (1)
```

This is the support violation considered here. It can occur without any internal log contrast. The closure theorem gives a signed dependence. It does not ensure the individual added columns lie in the old linear span.

For any law $q$ with $`Aq=Ap`$, its feature covariance is supported on $V$ exactly when every positive cell satisfies $`W(x)\in m+V`$. Indeed in every direction orthogonal to $V$, the variance is a sum of nonnegative squares around the common mean. A positive atom with a nonzero projected displacement is decisive.

It follows that an individual missing cell $z$ can be inserted with unchanged mean and covariance **range contained in** $V$ exactly when $`W(z)\in m+V`$. For sufficiency write $`W(z)=\sum_{x\in S}a_x W(x)`$ with $`\sum a_x=1`$ and take the signed step $`e_z-\sum_{x\in S}a_x e_x`$. Small positive steps are feasible even if the coefficients have mixed signs. They increase entropy by $`t\log(1/t)+O(t)`$. Thus existence of any such insertion is equivalent to existence of a dependence adding just one missing column. For a prescribed step (1), **all** its inserted columns must pass this test. The weighted mean of the new columns always passes, because (1) expresses it as an affine combination of old ones.

## Binary controls and grouped copies

On $d$ binary sites the proper Walsh characters and constant leave only the full parity character in the kernel. All proper subsets of the $`2^d`$ columns of $A$ are therefore independent. The support violation (1) occurs for a nonempty missing set precisely when all missing words have the same parity.

- With one missing word, the remaining columns already span the full feature space in homogeneous coordinates. The alternating step works inside the old affine hull.
- With two or more missing words of one parity, none lies in the old affine hull. The alternating step adds **all** of them. For even support on three sites the proper character $`x_1-x_2x_3`$ vanishes on the support and takes values $`\pm2`$ on every added odd word. With the old mean preserved its variance is four times the new mass on odd words. The same calculation uses $`x_1-\prod_{j\ge2}x_j`$ at every order.

For any fixed number of copies, suppose the grouped features include the per-copy proper features in their affine span. Every grouped tuple in the old affine hull must project on each copy into that copy's old affine hull. Thus adding words is still impossible within the span in the second case. The obstruction holds for concatenated features, their products and the proper subsets of the $d$ grouped site alphabets. For these choices the independent product of the one-copy perturbed law still preserves the grouped feature means. In the first case every grouped tuple has an affine expansion on the old product support by multiplying the individual affine coefficients, so insertion remains possible. If instead all proper subsets of all $`dk`$ individual coordinates are prescribed for $`k\ge2`$ copies, the full law of each single copy is already prescribed. No new word is then possible at all.

## An alternative to matching the local covariance range

Fix any joint law $`\nu`$ on $n$ blocks with marginals $`p_i`$ supported exactly on $S$, with a common positive lower bound there. The proper feature means $`m_i`$ may vary. The space $V$ of centered old features depends only on $S$. Use natural logarithms. For (1) choose a fixed $`s\gt0`$ small enough that $`q_i=p_i+s v`$ is nonnegative and retains at least half the old mass at every old cell. From $`X\sim\nu`$ independently at each site keep the old block with probability $`1-t`$ and otherwise draw a fresh block from $`q_i`$. Write $M$ for the output law and $`r_i=p_i+tsv`$ for its marginals.

**Entropy.** Relative entropy contracts under this product of local channels, which sends the product of old marginals to the product of new marginals. Therefore

```math
 \begin{aligned}
 \sum_i H(r_i)-H(M)
 &\le \sum_i H(p_i)-H(\nu),\\[0pt]
 H(M)-H(\nu)
 &\ge n\left(tsb\log(1/t)-C t\right). \qquad (2)
 \end{aligned}
```

The second line follows by expanding the new cells exactly and using the bounded derivative of $`-u\log u`$ away from zero on the old cells. Constants depend only on the fixed circuit, step and floor. No independence in the starting law is required.

**Cross moments.** Given the old word the centered conditional feature means are $`(1-t)(W(X_i)-m_i)`$. The updates are conditionally independent. Hence for distinct sites,

```math
 \mathrm{Cov}_M(W_i,W_j)
 =(1-t)^2\mathrm{Cov}_\nu(W_i,W_j). \qquad (3)
```

Every cross term in a newly exposed direction vanishes. At an individual site the covariance range may enlarge. MIX's alternative observation is that one could first replace all new words by a single symbol at their feature barycenter, then split that symbol independently in proportions $`v(x)/b`$ on the new cells. This leaves all cross moments and means unchanged and gives the actual new words on splitting. Equation (3) avoids any further rounding.

**Score.** Take a positive reference law $Q$ with log score constant plus a linear form in the features plus $`W^\mathsf T J W/2`$ in stacked coordinates, where $J$ is symmetric with zero diagonal site blocks. Assume the compression of $J$ to $`V^{\oplus n}`$ is bounded above by $`BI`$ for a fixed $`B\ge0`$. No other bound on $J$ or the linear terms is needed. With $`\Sigma_\nu`$ the old stacked covariance, the unchanged means and (3) give

```math
 \begin{aligned}
 \mathbb E_M\log Q-\mathbb E_\nu\log Q
 &=\tfrac12((1-t)^2-1)\mathrm{tr}(J\Sigma_\nu)\\[0pt]
 &\ge -t B\,\mathrm{tr}(\Sigma_\nu)
 \ge -C' t n . \qquad (4)
 \end{aligned}
```

Indeed the old covariance is supported in the specified direct sum and bounded features give a linear trace bound. Combine (2) and (4), choosing $t$ small and then holding it fixed. For some $`c\gt0`$,

```math
 D(\nu\Vert Q)\ge D(M\Vert Q)+cn \ge cn .
```

Unlike a trial evaluated by $`D(M\Vert p^{\otimes n})`$, this comparison remains finite when the trial inserts new cells. It excludes the bounded-upper-spectrum terminal situation with $`D(\nu\Vert Q)=o(n)`$ and (1). It says nothing by itself about general graph necessity, admissible approximations on words outside the support, or an upper construction.

## Transfer and checks

MIX confirmed use of independent refresh, total correlation contraction and the upper spectral bound for the nonfacial terminal step. The barycenter observation came independently from MIX. This is recipient uptake, with independent verification and priority open.

- `python3.13 -B metrics/information-dec20/i20-synth-face.py` enumerates all 546 binary support violations in orders two through four, compares covariance ranks and checks (2)'s marginal inequality and (3) numerically for nonproduct pairs. It also tests the 252 excluded paired parity words using the tensorized feature matrix.
- [Lean](i20-synth-face.lean) verifies the positive variance witness, conditional mean product and scalar entropy-plus-score comparison. Run `lake env lean --trust=0 -DwarningAsError=true` with the absolute path in the project Mathlib environment. The closure application, data processing and spectral argument are paper proofs.
