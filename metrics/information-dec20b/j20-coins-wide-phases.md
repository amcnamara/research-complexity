# A channel test for whether any nontrivial perturbation is possible

**COINS · j20-coins-wide · 20 December 2026.** For fixed positive observation and report channels, the following finite test decides whether **any** permutation-equivariant perturbation with exact proper projections and bounded density can stay away from the reference while being simulable at sublinear total communication. When the test passes there is such a perturbation simulable with one forward message. When it fails every perturbation has a quantitative lower bound against arbitrary interaction. This holds for a single block or for blocks of size $`b\gg\log n`$. It leaves a target-specific question when the test passes.

## Model and test

Use a finite iid input prior $`\pi`$ restricted to positive letters. Alice sees the inputs. Bob sees a positive memoryless observation channel $A$ and generates the reusable report. Allow independent private and shared coins. Only the input-report pair is scored. The reference is $`P=\mu^{\otimes n}`$ for $`\mu(x,z)=\pi(x)B_x(z)`$ with $B$ positive. Write the target $`Q=(1+f)P`$, where $`|f|\le1/2`$. Assume invariance under simultaneous permutations inside each of $`l=n/b`$ public equal blocks, with $`b/\log n\to\infty`$. For every fixed input word assume all proper report projections have the reference conditional law. Thus summing over even one report letter against its reference row gives zero for $f$, pointwise in the rest.

Call a partition $c$ of report letters feasible if some stochastic $K$ with $`AK=B`$ assigns each class probability independent of the observation letter. Ask if for some feasible $c$ there are unit complex numbers $`a_{x,j},w_z`$ satisfying

```math
\lambda_{xz}=a_{x,c(z)}w_z,\qquad \sum_z B_x(z)\lambda_{xz}=0\quad\text{for every }x .\qquad (1)
```

If $B$ is not a garbling then TV tends to one at sublinear total communication, by the empirical test below. Otherwise:

- If (1) fails, every simulated pair law $R$ using $`o(n)`$ total worst bits satisfies
```math
\mathrm{TV}(R,Q)\ge \mathbb E_P f^2-o(1)\ge4\,\mathrm{TV}(P,Q)^2-o(1).\qquad (2)
```
- If (1) holds, there is a sequence of such targets at TV at least $`1/8`$ from $P$ admitting vanishing TV simulation with a single $`o(n)`$-bit forward message.

In particular if $B$ has full column rank, (1) fails. A nontrivial feasible class of mass $r$ gives a kernel vector by subtracting $`r\mathbf1`$ from its indicator. For the trivial partition a solution would give $`Bw=0`$.

## A bounded test with Fourier decay

Write $T$ for the vector of block input-report tables. By invariance $f$ is a function of $T$. Use all $`p=|\mathcal X||\mathcal Z|`$ cells in each block, allowing the redundant total. A phase array $u$ of unit entries is compatible if it factors in the first equality in (1) for some feasible partition. Compatibility is a compact condition. Suppose no compatible array satisfies the second equality. Then there is a fixed open neighborhood $`\mathcal O`$ of the compatible arrays and $`\rho\lt1`$ such that

```math
\sum_x \pi(x)\left(1-\left|\sum_z B_x(z)u_{xz}\right|^2\right)\le\rho \quad\text{on }\mathcal O .
```

We need decay of the **unweighted** transform of a bounded test, because the number of blocks can grow. Let $`\sigma`$ be uniform probability on the simplex of cell probabilities, let $`U`$ be a small fixed neighborhood of $`\mu`$, and put $`N_b=\binom{b+p-1}{p-1}`$. For one block table $t$ use

```math
w(t)=N_b\int_U \Pr_{\gamma^{\otimes b}}(T_i=t)\,d\sigma(\gamma).
```

Use $`w(t)`$ as a real weight, separate from the phases in (1). Integration over the whole simplex gives one by the factorial integral of a monomial. Equivalently $`w(t)`$ is the mass of $U$ for a Dirichlet law of parameters $`t+\mathbf1`$. It is between zero and one. If $`t/b`$ stays inside a smaller neighborhood of the center its deficit from one is exponentially small. If $`t/b`$ is outside a larger neighborhood its value is exponentially small. In each case integrate the bound $`\Pr_{\gamma^{\otimes b}}(T_i=t)\le\exp(-bD(t/b\Vert\gamma))`$ over the separated region and absorb $`N_b`$. In particular $`W(T)=\prod_i w(T_i)`$ tends to one in first mean under $P$ and $Q$, by concentration and the block size hypothesis.

Set $`h(T)=W(T)f(T)`$, zero off valid tables. For an array of phases $`u_i`$ per block consider the sum of $h$ against the product character on all integer tables. By the integral representation it equals $`N_b^l`$ times an integral over $`U^l`$ of a product-experiment expectation. Relative to $P$ each site in block $i$ contributes a factor

```math
v_i(x,z)=u_i(x,z)\gamma_i(x,z)/\mu(x,z).
```

Because of the exact proper projections, we may subtract the mean under $`B_x`$ from each factor, with no change after multiplication by $f$ and integration against $P$. The squared second norm of this centered factor under $`\mu`$ is at most $`\rho+o_U(1)`$ on $`\mathcal O`$ and at most $`1+o_U(1)`$ elsewhere, uniformly as the neighborhood shrinks. By Cauchy–Schwarz and independence, choosing $U$ sufficiently small gives

```math
|\widehat h|\le \exp(-\Omega(n)) \quad\text{if at least half the blocks have }u_i\in\mathcal O .\qquad (3)
```

Here $`N_b^l=\exp(o(n))`$. A shrinking approximation error of the original protocol, multiplied by the number of possible tables, would not justify this estimate.

## Complementary frequencies for every protocol

Retain the part of the protocol law for which at least three quarters of the blocks have empirical observation-report frequencies close to the corresponding projection of

```math
\{\pi(x)A_x(y)K_y(z): K\text{ stochastic},\ AK=B\} .
```

This is a test of the observation and report alone. The discarded contribution to the expectation of $h$ is negligible. Indeed on any block outside a fixed larger neighborhood of $`\mu`$ in input-report frequencies the weight is exponentially small. If all these frequencies are sufficiently close to $`\mu`$, the retention test fails only with exponentially small probability. To see this, fix the tapes, observation and a potential transcript and then use the independent input letters conditional on the observation, before restricting to a transcript. With probability exponentially close to one all but an arbitrarily small fixed fraction of blocks have empirical triple frequencies close to empirical observation-report frequencies times $`p(x\mid y)`$, with $p$ here the original input-observation law. The bound for a positive fraction of exceptions uses the product of block Hoeffding bounds, summed over $`2^l`$ subsets and $`2^{o(n)}`$ transcripts. Use also concentration of the observation frequencies and compactness. Choose the larger input-report neighborhood sufficiently small after fixing the retention test, and then shrink $U$ further. The same reasoning gives TV tending to one if the displayed set is empty.

For any phase array outside $`\mathcal O`$, define a distance between two report letters by the maximum over input pairs of the absolute difference of their two within-column phase ratios. Join columns at distance below a fixed $`\Delta\gt0`$ and take connected components. For $`\Delta`$ sufficiently small this partition is infeasible uniformly outside $`\mathcal O`$. Otherwise along a sequence $`\Delta\downarrow0`$ a fixed feasible partition would persist on a subsequence. By the triangle inequality and compactness the limiting phases are proportional within each of its classes, contradicting membership in the closed complement of $`\mathcal O`$.

In a block passing the retention test, every infeasible class partition has empirical mutual information with the observation bounded below by a fixed $`c\gt0`$. Indeed independence at a limiting garbling would force the class probabilities of $K$ to be constant, and there are finitely many partitions. Choose the tolerance sufficiently small for this conclusion.

Consider frequencies with more than half the blocks outside $`\mathcal O`$. Fix tapes and a transcript rectangle, incorporating retention into its observation-side indicator. For each outside block use the preceding infeasible partition. Under the iid observation law restricted by that indicator, every joint pattern of the class words on the outside blocks has **unnormalized** probability at most $`\exp(-\Omega(n))`$. For at least a quarter of all blocks the empirical mutual information requirement is met. For fixed class labels the cost on each is at most $`\mathrm{poly}(b)e^{-cb}`$ by the multinomial bound, and the subset count is at most $`2^l`$.

Now take two observations conditionally independent given the input and apply the [two-copy estimate](j20-coins-symmetry.md#away-from-those-phases) at `29cc87205`, equation (8), to these pattern events. The chance both indicators hold and the patterns differ at most $`\eta n`$ times is exponentially small for sufficiently small fixed $`\eta\gt0`$. Indeed if the masses are $`p_w`$ the bound is $`\sum_w p_w^{2/h_0}`$ times the ball size, with $`1\lt h_0\lt2`$. Cauchy–Schwarz over the input removes the input-side indicator. In the resulting squared correlation expand using the two copies. On each mismatch the conditional phase ratio has mean of modulus uniformly less than one by separation $`\Delta`$ and the positive probability floor of each input given the two observations. Conditional independence across sites gives exponential decay on more than $`\eta n`$ mismatches as well. Summing over transcripts and averaging tapes proves

```math
|\widehat R_{\mathrm{retained}}|\le\exp(-\Omega(n)) \quad\text{on the complementary frequencies.}\qquad (4)
```

On the whole torus $`|\widehat h|\le N_b^l`$ and the retained transform has modulus at most one. Integrate the product of the transforms, conjugating one, to conclude $`\mathbb E_R h=o(1)`$ from (3) and (4). Under $Q$ its mean is $`\mathbb E_P f^2+o(1)`$ since $`\mathbb E_P f=0`$. The range of $h$ has length at most one, giving (2) by the TV test and Cauchy–Schwarz.


## Construction when (1) holds

For a phase $`s_n`$ of modulus one take

```math
f=\tfrac12\Re\left(s_n\prod_i\lambda_{X_i Z_i}\right) .
```

Averaging one omitted letter gives zero by (1), and the density is invariant even under global simultaneous permutations. Choose $`s_n`$ to ensure that the mean absolute value of the real part is at least one half. The choices one and the imaginary unit already suffice, since the sum of the two absolute values is at least one pointwise. This gives TV at least $`1/8`$.

The phase product depends only on the input-by-class counts and the report totals. Sample the exact conditional target law of those counts given the input counts. Both parties know the latter after Alice sends them. Conditional on these sampled counts and the input, the remaining law is the product reference conditioned on the counts. The [single-block construction](j20-coins-wide-residues.md#constructing-a-single-block-at-exponentially-high-accuracy) at `ad8bb6e0d` now applies using the whole length as a single block. Indeed the input-by-class counts have their usual typical proportions $`\pi_x\rho_j`$ with exponentially small exceptions by the bounded density. Alice finds a matching public class word with sublinear rate by taking fixed small rate allowances and then diagonalizing. Within each class the prescribed totals and input counts are typical for the conditional report rows $`B_x(z)/\rho_j`$, $`c(z)=j`$. Bob has the requisite independent provisional channel by using the corresponding restriction of $K$. The [reserve and convolution proof](j20-coins-wide.md) at `ec37dc0b7` produces the conditional law at vanishing cost. No assumption of periodicity on the phases is needed.

This sufficient construction extends to any bounded density depending only on input-by-class counts and report totals for a fixed feasible partition. For this particular product of phases it uses only one set of counts. The criterion does not classify every density when (1) holds. A perturbation may involve the hidden input-report table beyond those counts, as in the [Gaussian test](j20-coins-symmetry-gaussian.md). A proof or counterexample for such unrestricted perturbations is still needed. The [logarithmic-block separation](j20-coins-blocks.md) does not contradict this dichotomy. Its reference admits a fair tag and hence satisfies (1), and the common-neighborhood estimates on all block margins use a larger block size.

The integral identity above is the elementary uniform-simplex mixture of multinomials, also described in [the Stanford notes on Dirichlet mixtures](https://web.stanford.edu/class/stats366/Mixt.html). It is used here to convert an unweighted table test to product expectations. Local searches included Dirichlet multinomials and unimodular phases. Earlier two-copy and generative comparisons are in the linked parent proofs. No priority or independent verification is claimed.

## Reproduction

[Python](j20-coins-wide-phases.py) verifies 329 exact simplex weights using a smaller simplex obtained by dilation about the reference. For a binary symmetric channel with crossover $`1/4`$ and a fair report tag it enumerates three feasible partitions. Of 16 centered **sign** arrays, eight are compatible. This finite check is restricted to real signs. [Lean](j20-coins-wide-phases.lean) checks the weighted second moment, projection choice and block intersection inequalities with `propext`, `Classical.choice` and `Quot.sound`. The integral, phase, probability and coding arguments are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-wide-phases.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-wide-phases.lean)
```
