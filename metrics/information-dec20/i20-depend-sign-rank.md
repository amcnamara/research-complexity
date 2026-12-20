# Strong rows must concentrate in few singular directions

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Entropy jump](i20-depend-sign.md#a-necessary-information-jump-and-a-squared-interaction-bound) at `bedd24360` and [different affine constraints](i20-depend-sign-slices.md) at `72bb7be25` and `21a718bcf`. Author proof. Independent review and literature priority open. No class obligation changes.

## A necessary spectral condition for unrestricted components

Let $`n=3r`$. Initially the target $P$ on $n$ visible bits need only have a fixed floor $`s\gt 0`$ on both outcomes of every single-bit conditional. The usual triple floor implies this. Let $Q$ mix $K$ positive visible pairwise laws $`Q_j`$ with probabilities $`w_j`$, where $`\log K=o(n)`$. Suppose $`a=1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$. Define the shared law on the actual word and a posterior label by

```math
\mu(x,j)=\frac{\min(P(x),Q(x))}{a}\frac{w_j Q_j(x)}{Q(x)} .
```

Use the zero-diagonal symmetric matrix $`A_j`$ giving full component log odds for one against zero, $`h_{ji}(x)=b_{ji}+(A_j x)_i`$. In particular arbitrary unary terms and arbitrary edge strengths are allowed. If a component is specified as a limit, use sufficiently accurate positive representatives at each dimension, with overlap at least $`a_0/2`$. The conclusions concern the chosen sequence of matrices.

For each label one may choose any real matrix $`L_j`$ with **nonnegative diagonal** and $`\max_j\mathrm{rank}(L_j)=o(n)`$. This includes zero. Set $`R_j=A_j-L_j`$, and let $`t_{ji}`$ be the Euclidean norm of its $i$-th row. For any $`T_n\to\infty`$, form $`B_j`$ by dividing rows of $`R_j`$ with $`t_{ji}\ge T_n`$ by $`t_{ji}`$ and setting the other rows to zero. For every fixed $`\gamma\gt 0`$,

```math
\mathbb E_{\mu_J}\#\{\ell:\sigma_\ell(B_J)\ge\gamma\}=o(n). \qquad (1)
```

Here $`\sigma_\ell`$ denotes singular values. Thus a family where all normalized residuals have a positive fraction of singular values bounded away from zero cannot maintain positive overlap with a subexponential label count. Only components that participate in the overlap are relevant. Merely adding an unrelated component to the proposal is immaterial.

**With vanishing sign drift** and the [full triple assumptions](i20-depend-sign.md#sign-without-the-whole-conditional-row), many rows must actually be retained when $`L_j=0`$. Set $`T_n=(n/(1+\log K))^{1/4}`$. For every fixed $`\epsilon\gt 0`$ there is $`\beta\gt 0`$ such that for all large $n$,

```math
\mu_J\left\{j:\#\{i:t_{ji}\ge T_n\}\lt \beta n\right\}\lt \epsilon .\qquad (2)
```

Consequently almost all of the shared label mass, up to any prescribed fixed loss, needs a positive fraction of strong rows whose normalized squared matrix mass concentrates in few singular directions. Indeed the squared Frobenius norm of $`B_j`$ is the number of retained rows, and singular values below $`\gamma`$ contribute at most $`n\gamma^2`$. One can take $`\gamma`$ tending to zero sufficiently slowly in (1). This leaves the low-rank concentration case open. The two results have different premises.

## Prediction under shared mass

The identities needed for any reveal order are

```math
\mu_X\le P/a,\qquad \mu(x,j)\le w_j Q_j(x)/a,\qquad D(\mu_X\Vert P)+H_\mu(J)\le\log(1/a_0)+\log K=o(n).
```

A predictor sees the label and predicts a bit before revealing it, possibly abstaining. It can use the actual earlier bits, independent randomness, and an additional message of entropy $`o(n)`$, which can also be supplied after an initial set of bits has been revealed. Charge errors and attempts on any desired subset of steps. The expected number of mistakes is at least

```math
s\,\mathbb E(\text{attempts})-o(n). \qquad (3)
```

To justify this, first use the chain rule on the initial observations in a fixed order, or condition on an independently sampled order. On the remaining coordinates compare successive conditional laws under the shared distribution with the corresponding $P$ conditionals given just the actual observed bit assignments. The sum of expected divergences is bounded by $`D(\mu_X\Vert P)`$ plus the conditional mutual information of the side information, since splitting a conditional divergence through its unmarked marginal adds exactly that information. Thus the label and message cost at most their entropies, the message conditionally on the label and initial observations. For the remaining order one may use any permutation chosen from that information. At fixed initial observations and marks it is simply the chain rule for the two distributions on the remaining word. Each $P$ conditional has both probabilities at least $s$ by averaging full conditionals. Pinsker and Cauchy–Schwarz over at most $n$ steps prove (3).

## Estimating the sign at a random position

Suppress $j$ inside calculations. Let $`d_i=L_{ii}`$, let $`R^\circ=R+\mathrm{diag}(d)`$ have zero diagonal, and put

```math
f_i(x)=b_i-d_i/2+(Lx)_i+(R^\circ x)_i=h_i(x)+d_i(x_i-1/2).
```

We first show for every fixed $`\delta\gt 0`$ that

```math
\frac1n\mathbb E_\mu\#\{i:t_{Ji}\ge T_n,\ |f_{Ji}(X)|\gt \delta t_{Ji}\}=o(1). \qquad (4)
```

Independently retain each bit for testing with probability $`p\in(0,1/2)`$, and reveal all others. For each retained row estimate $`(R^\circ x)_i`$ by the sum over revealed bits divided by $`1-p`$. At any fixed word and label, conditional on $i$ retained, this has mean the true value and variance at most $`p t_i^2/(1-p)`$ by independence and the zero diagonal. Thus errors above $`\delta t_i/4`$ in magnitude have probability at most $`16p/((1-p)\delta^2)`$ on strong rows.

One additional message suffices to classify the estimated $`f_i`$, with the **exact** term $`(Lx)_i`$ included, as above $`\delta t_i/2`$, below $`-\delta t_i/2`$ or neither. Indeed conditional on the label, mask and revealed bits, the thresholds are fixed for a point in the image of $L$. At most $`2n`$ affine hyperplanes in dimension $`k=\mathrm{rank}(L)`$ have at most $`\sum_{l=0}^k\binom{2n}{l}`$ open regions, by adding hyperplanes one at a time and bounding the extra regions by those on each new hyperplane. Move each comparison threshold outward infinitesimally if needed, preserving strict comparisons and sending equality to abstention on the finite set of possible inputs. Empty and constant tests can be removed. The logarithm of the region count is $`o(n)`$ uniformly for $`k=o(n)`$ by the binomial bound. Thus an index of a region is a valid message without a precision assumption on coefficients.

Predict the indicated bit on strong rows in the two extreme classes. With small estimation error a wrong prediction would mean $`(2x_i-1) f_i(x)\le-\delta t_i/4`$. By nonnegativity of $`d_i`$, the bit-aligned true log odds are at most this value. Under $`Q_j`$ such an event costs at most $`e^{-\delta T_n/4}`$ per bit, by conditioning on the remaining bits. The domination above transfers this estimate to $`\mu`$ with factor $`1/a_0`$. Conversely every row counted in (4) that was retained and had small estimation error causes an attempt. Therefore, with $`z_n`$ the left side of (4), (3) divided by $`pn`$ gives

```math
s z_n \le (1+s)\frac{16p}{(1-p)\delta^2}+a_0^{-1} e^{-\delta T_n/4}+o(1).
```

First send $n$ to infinity at fixed $p$, then send $p$ to zero. This proves (4).

The normalized diagonal entries $`d_i/t_i`$ also tend to zero in mean square on strong rows, averaged over the shared labels and divided by $n$. In fact they are in $`[0,1]`$. If $`d_i\ge 4\delta t_i`$ but $`|f_i|\le\delta t_i`$, then the actual bit-aligned log odds are at most $`-\delta t_i`$. Use the same conditional error estimate together with (4), and then take $`\delta`$ arbitrarily small.

## Turning residual rank into bit predictions

Take $`\delta_n\to0`$ slowly enough that (4) holds with this sequence. The set of exceptional strong rows there has expected size $`o(n)`$. Its indicator vector costs $`o(n)`$ entropy by subadditivity and concavity of binary entropy. Reveal this vector and $J$ as the side information in (3).

Let $D$ be diagonal with entry $`1/t_i`$ on nonexceptional strong rows and zero elsewhere. Project orthogonally by $`\Pi`$ onto the complement of the image of $`D L`$. For $`M=\Pi D R^\circ`$ and $`v=\Pi D(b-d/2)`$,

```math
\|M X+v\|^2=\|\Pi D f(X)\|^2\le n\delta_n^2 .
```

If (1) fails, on a subsequence with probability bounded away from zero the matrix $`B_J`$ has at least $`\xi n`$ singular values at least $`\gamma`$ for some $`\xi\gt 0`$. This still gives at least $`\xi n/2`$ singular values at least $`\gamma/2`$ for $M$ with probability bounded away from zero. Indeed omitting the exceptional rows and projecting away $`DL`$ cost rank $`o(n)`$ in probability. Adding the normalized diagonal costs squared Frobenius norm $`o(n)`$ in probability. To see the comparison directly, restrict a right singular subspace for the large values to the kernel of the rank perturbation, then intersect it with the subspace where the diagonal perturbation has norm at most $`\gamma/2`$. The second loss of dimension is at most four times the squared Frobenius error divided by $`\gamma^2`$. Markov controls both losses.

At such a label and mask one may greedily select $`\lfloor\xi n/4\rfloor`$ columns of $M$ with successive orthogonal residual lengths at least $`\lambda=\gamma\sqrt{\xi}/4`$. Indeed before each choice the squared Frobenius norm remaining after removing the span of earlier columns is at least $`(\xi n/4)(\gamma/2)^2`$. This follows by intersecting the large right singular subspace with the kernel of the map into the earlier span. Some column thus has residual length at least $`\lambda`$. Use deterministic tie breaking, and let $`u_i`$ be the unit residual direction for a selected column $i$. These directions are orthonormal.

Reveal all nonselected bits first, then the selected ones in **reverse** order. The scalar $`u_i^\top(MX+v)`$ is a known number plus $`X_i`$ times the residual length, since every still-unknown other column is orthogonal to $`u_i`$. Predict the bit giving smaller absolute value, breaking ties arbitrarily. Every mistake contributes at least $`\lambda^2/4`$ to the squared norm. There are at most $`4n\delta_n^2/\lambda^2=o(n)`$ such mistakes. Abstain on labels and masks where the selection was not possible. With probability bounded away from zero there are linearly many attempts, contradicting (3). This proves (1).

## Why strong rows are necessary with sign drift

Use $`L_j=0`$ and the threshold in (2). Suppose along a subsequence the labels with fewer than $`\beta n`$ strong rows receive at least $`\epsilon`$ shared probability. Restrict the original proposal to those labels and normalize its original weights. It retains overlap at least $`\epsilon a_0`$, because the restricted shared submeasure times $a$ is dominated by both laws. Thus the [entropy jump](i20-depend-sign.md#how-long-the-gap-persists) applies with constants depending on $`\epsilon a_0`$ and the fixed target parameters. For some $`m=O(1+\log K)`$ the mean single-triple component entropy rises by at least a fixed $`\delta\gt 0`$ on leaving $m$ triples unobserved rather than one.

In each restricted component the triples containing a strong row comprise at most a $`3\beta`$ fraction. They contribute at most $`3\beta\log8`$. On any other triple the sum of squared cross-block weight bounds in [the sampling estimate](i20-depend-sign.md#estimating-the-log-weights) is at most $`27T_n^2`$ by Cauchy–Schwarz on nine coefficients and summing the three squared row norms. Thus the rise is at most

```math
3\beta\log8+432m T_n^2/r=3\beta\log8+o(1).
```

Choose $`\beta`$ with $`3\beta\log8\lt \delta`$. This proves (2). The entropy jump input uses every-exterior conditional floor and absolute contrast as well as vanishing mean sign drift. It is separate from the spectral argument.

## Falsification tests and scope

The diagonal sign restriction matters. Mix the uniform laws on Hamming count slices with the count probabilities of a uniform word. This gives the uniform law, using $`n+1`$ labels. Approximating each slice by $`\exp(-t(\sum_i x_i-k)^2)`$ at $`t=n^2`$ preserves overlap tending to one, since even the crude outside mass bound $`2^n e^{-t}`$ vanishes. Write $U$ for the all-ones matrix. Here $`A=2t(I-U)`$. The normalized matrix has one singular value $`\sqrt{n-1}`$ and all others $`1/\sqrt{n-1}`$. Subtracting $`-2tU`$ would leave a large diagonal with normalized rank $n$, falsifying (1) if that subtraction were allowed. This control tests the floor-only claim. It does not have high-order contrast.

Conversely a dense full-rank example uses a zero-diagonal sign matrix obtained from a symmetric Hadamard matrix by removing its diagonal. After row normalization all singular values are at least $`(\sqrt n-1)/\sqrt{n-1}`$. For the spectral statement alone one can use any bit length, including powers of two. Even adding a positive background $`n^2(U-I)`$ cannot restore overlap. Subtract $`L=n^2 U`$ and the surviving normalized residual is within vanishing operator norm of $`-I`$. The original row-normalized matrix by itself has only one singular value above a fixed positive threshold for large $n$.

The argument leaves open mixtures of components whose strong interactions do concentrate in few singular directions. In particular (1) is an approximation of the **row-normalized** matrix, with no assertion about unnormalized error, number of exact affine constraints, or a common basis across labels. Counting strict local maxima under the uniform law as in [Spink, Theorem 1.1](https://math.stanford.edu/~hspink/Local_Maxima.pdf#page=2) would not by itself control posterior labels under a dependent target with a conditional floor.

## Verification

[Lean](i20-depend-sign-rank.lean) checks the scalar prediction comparison, diagonal sign, pivot error and summation of mistakes, at trust zero with standard axioms. The order and entropy arguments, hyperplane count, spectral comparison and use of the earlier jump bound are handwritten. [Checks](i20-depend-sign-rank.py) use exact arithmetic for 192 sampling variances, and floating point for 5,120 pivot predictions including 2,560 mistakes and the $`128`$-dimensional spectral controls. From the repository root with NumPy and ENV pointing to a built Mathlib v4.19.0 checkout:
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-rank.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-rank.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
