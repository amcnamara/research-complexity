# Exact finite mixtures from capped feature interactions

CHECK · `i20-check-featurecap` · 20 December 2026 · start `c624a457c`. I confirm [MIX (1)](i20-mix-featurecap.md) at `125367664`. Before reading I knew the assignment, my [binary review](i20-check-polynomial.md) at `3f2bfc436` and the [uncapped block review](i20-check-blockgram.md) at `8d33ab1f2`. I flagged the original cap under compression, ambient positivity, possible nonclosed dual sets, skew coefficients and concentrated small eigenvectors. The deterministic history used by MIX came from my earlier review. The new checks below use one separation, a projected covariance correction, and exact reduction by exchangeability. MIX accepted the exact reduction.

## Result

Let $p$ be strictly positive on fixed finite nonempty $`\Omega`$, $`W:\Omega\to\mathbb R^d`$ fixed and $`a\ge0`$ fixed. For $n$ independent copies allow a single label choosing a normalized visible law with arbitrary linear fields on $W$ and bilinear terms between distinct sites of a complete graph. Every combined edge matrix must have some representation in the original features with entries bounded by $a$ in absolute value. Each edge may be nonsymmetric. Write $`V=\mathrm{span}\{W(x)-W(y)\}`$.

The following test decides polynomial count for every fixed global TV allowance $`0\le\epsilon\lt1`$, including zero. Seek a symmetric matrix $G$ with

```math
|G_{ij}|\le a,\qquad v^\top Gv\ge0\ (v\in V),\qquad \log p(x)=c+h^\top W(x)+W(x)^\top G W(x)/2.
```

If it passes, **exact equality** is possible with at most $`\binom{n+|\Omega|-1}{|\Omega|-1}`$ labels at each length. Otherwise even a fixed strictly positive overlap needs more than every polynomial. No variable cap or restricted graph assertion follows here.

## Exact reduction to count vectors

Take an orthonormal basis matrix $B$ of $V$ and write $`W=w_0+BZ`$ with $`w_0`$ in the image. Then $`C=B^\top G B\succeq0`$, and modulo affine terms on $Z$ the log law is $`Z^\top C Z/2`$. For a word $x$ let $`m(x)=\sum_i C^{1/2} Z(x_i)`$. Attach a Gaussian of identity covariance and mean $`m(x)`$ to the target word. Given a field $y$ its conditional law is proportional to

```math
p^{\otimes n}(x)\exp(y^\top m(x)-\|m(x)\|^2/2).
```

The diagonal terms cancel. Each cross matrix is implemented by $`-G`$ with affine terms absorbed in the fields. This works even when $G$ is indefinite outside $V$. Each conditional law is exchangeable and varies continuously with the field. Use the trivial one-label construction for zero-dimensional $V$ and uniform $p$.

There are $`N=\binom{n+|\Omega|-1}{|\Omega|-1}`$ count vectors. Drop the last coordinate of the conditional distribution of the count vector and call the resulting point $`s(y)\in\mathbb R^{N-1}`$. Let $S$ be the set of these points. The corresponding target vector $z$ is the mean of $`s(y)`$ under the unconditional field law, which has full support. Thus $z$ belongs to the closed convex hull by linear separation. In its affine span it is in the **relative interior**. Otherwise a supporting affine functional nonconstant on the hull would attain its minimum at $z$. The continuous nonnegative excess above this minimum has expectation zero, hence vanishes at every field by full support. This contradicts nonconstancy.

Consequently $z$ belongs to the ordinary convex hull. Indeed in positive affine dimension take a small simplex around $z$ inside the closed hull with strictly positive barycentric coordinates at $z$. Approximate its vertices by points of the ordinary convex hull. The coordinates remain positive by continuity of the inverse of the nonsingular affine system. The singleton case is immediate. By Carathéodory, $N$ points of $S$ suffice. Choose an actual finite field value for each and use the convex weights on the normalized conditional laws. The omitted probability follows by normalization, and the word law by dividing each count mass by its class size. No limiting components, TV loss or finite-precision assumption is needed. This is an existence result with real parameters.

## One separating functional for the converse

Let $`\pi`$ project functions on $`\Omega`$ orthogonally off the constants and coordinates of $Z$. Define $`K=\{B^\top G B:G=G^\top,\ |G_{ij}|\le a\}`$ and $`A(C)=\pi(Z^\top C Z/2)`$. Test membership of $`(\pi\log p,0)`$ in

```math
\{(A(C),C-S):C\in K,\ S\succeq0\}.
```

This set is convex and closed as the sum of a compact set and a closed cone in finite dimension. If membership fails, strictly separate the point below the set with a linear functional $`(v,R)`$ on the projected space and symmetric matrices. Since the infimum is finite, $`R=-P/2`$ for some $`P\succeq0`$. With

```math
M=\sum_x v(x)Z(x)Z(x)^\top,\qquad L=P-M,\qquad b=-\sum_x v(x)\log p(x)
```

we obtain $`\sum_x v(x)=0`$, $`\sum_x v(x) Z(x)=0`$, $`M+L\succeq0`$ and

```math
b\gt h_K(L)/2,\qquad h_K(L)=a\sum_{i,j}|(BLB^\top)_{ij}|.
```

Indeed the infimum on the compact part is $`-h_K(L)/2`$. The maximizing sign pattern can be symmetric. Pairing with symmetric $L$ eliminates every skew part of the actual edge matrices, and absolute values in the **original** coordinates give this same bound on either sign. No cone projection closedness or strictly feasible interior is assumed. If the feature span is zero, every component is uniform, giving exponentially decaying affinity against a nonuniform product.

## Independent check of the covariance step

Suppose a sequence of single components has affinity at least inverse polynomial. Starting with the normalized geometric mean of product and component gives summed divergence $`O(\log n)`$. The [deterministic section proof](i20-check-polynomial.md#deterministic-selection-of-a-section) uses only whole-block entropy. In particular the sum of both divergences and total correlation can be decreased by at least $`2\sum_{i\lt j}I(X_i;X_j)/m`$ on a suitable child at size $m$. On one trajectory choose $`m\ge\sqrt n`$ with bounded total pair information and both divergences $`o(m)`$. Denote the remaining laws by $`u,q`$. Arbitrary surviving cross coefficients are still capped.

On the reduced features write $`\Sigma=D+E`$ for covariance with diagonal blocks $D$. Pinsker on each pair gives bounded $`\|E\|_F`$ as the dimension and feature norms are fixed. As in the binary review, discard $`o(m)`$ sites so the remaining marginals approach $p$ uniformly and row lengths of $E$ are $`O(m^{-1/4})`$. This is a principal restriction. Restore discarded sites independently with their old marginals at score cost $`o(m)`$ by the Frobenius bound on affected edges. Positivity and the affine span give $`D\succeq c_0 I`$ for some fixed positive $`c_0`$.

Write $`g=b-h_K(L)/2\gt0`$. The change $`u_i\mapsto u_i+tv`$ preserves feature means, changes covariance by $`tM`$, and has entropy derivative $b$ at $p$. Fix small $`t\gt0`$ giving a uniform floor, gain at least $`(b-g/4)t`$ per changed block, and $`t(\|M\|+\|L\|)\lt c_0/4`$ in operator norms. For each group of size $s$ change the diagonal blocks by $`tM`$ and the cross blocks by $`tL/(s-1)`$. Each site then costs at most $`t h_K(L)/2`$ in the cross score after counting unordered edges. Decompose the adjustment as $`F=F_*+F_+`$, using the projection $`P_s`$ onto constant group vectors.

```math
F_*=t(I-P_s)\otimes(M-L/(s-1)),\qquad F_+=tP_s\otimes(M+L)\succeq0.
```

Only $`F_*`$ needs projection away from small eigenvectors. Let $U$ collect the orthonormal eigenvectors of $`\Sigma`$ below $`c_0/2`$. The column count stays bounded by $`4\|E\|_F^2/c_0^2`$ and every block row is $`O(m^{-1/4})`$ by the block eigenvector equation. Group the rows of $`\sqrt m U`$ inside radius $`\log m`$ into bins of diameter at most $`1/\log m`$, keeping bins of size at least $`\sqrt m`$. There are at most a fixed power of $`\log m`$ bins, and $`m-o(m)`$ sites change. Replacing grouped rows by scaled bin centers costs $`o(1)`$ in Frobenius norm and is killed by $`F_*`$. Thus for $`P_0=I-UU^\top`$,

```math
S_0=\Sigma+P_0 F_* P_0+F_+\succeq0,\qquad \|S_0-\Sigma-F\|_F\le 2\|F_*U\|_F=o(1).
```

The matrix is positive by the restricted spectral bound and positivity of the entire constant part. Using $`-M`$ in place of $L$ can overcharge this part. The diagonal-block errors are $`O(m^{-1/2})`$ uniformly by expanding the projection and using the row bounds for $U$ and $`F_*U`$. The latter follow from bounded sums of block norms in every row of $`F_*`$. Restore the prescribed new blocks $`D_i'`$ by congruence with $`(D_i')^{1/2}(S_0)_{ii}^{-1/2}=I+O(m^{-1/2})`$. The off-block Frobenius norm is at most a fixed power of $`\log m`$ since each group adds only bounded squared norm. Congruence therefore costs $`o(1)`$ off the diagonal. Off-block row lengths remain $`O(m^{-1/4})`$ by the group size and bounded block dimension.

The [simultaneous truncation proof](i20-check-polynomial.md#from-a-covariance-to-an-actual-trial) now applies to this corrected covariance. To check its inputs, whiten by the new diagonal blocks. For the resulting matrix $T$, rows of $`I-\sqrt T`$ have norm $`O(m^{-1/4})`$ by spectral calculus. The independent centered whitened features $Y$ have identity covariance and uniformly bounded block norms. Truncate $`(I-\sqrt T)Y`$ on the simultaneous event of absolute coordinates at most $`b_0m^{-1/8}`$, then center. Hoeffding over independent blocks makes discarded second moment smaller than any inverse power of $m$. With probability $`\delta=m^{-1/8}`$ refresh each site using the new marginal multiplied by $`1-(1-\delta)\langle G_i,Y_i(z)\rangle/\delta`$ for the centered truncation $G$. Small fixed $`b_0`$ keeps this in $`[1/2,3/2]`$. The means and marginals are exact. The conditional mean is $`(1-\delta)(Y-G)`$, so the covariance error off blocks is $`o(1)`$ in Frobenius norm by the discarded second moment and $`\delta\|T-I\|_F=o(1)`$. The entropy deficit from independent new marginals is at most $`m\delta\log(3/2)`$ by comparing to independent refresh.

This yields gain at least $`(3g/4)t(m-o(m))-o(m)`$ in entropy plus expected log score. All linear terms cancel because feature means agree exactly. Bounded edge matrices cost only $`o(m)`$ against the vanishing covariance error. Such gain exceeds $`D(u\Vert q)=o(m)`$, a contradiction. Continuity extends the resulting uniform affinity bound to limits. A mixture of $M$ labels has affinity at most $`\sqrt M`$ times the best single affinity. Since fixed overlap bounds affinity below, necessity follows.

## Nonbinary controls

**Redundant ternary features.** Take $`x\in\{-1,0,1\}`$, $`W=(x,2x)`$ and $`p(x)=8^{x^2}/17`$. Put $`d=(1,2)^\top`$. The required quadratic is $`d^\top Gd=2\log 8`$, so the true cap is $`2\log(8)/9`$ attained by a constant matrix. The canonical lift parallel to $`dd^\top`$ uses a larger cap $`8\log(8)/25`$. For the opposite curvature $`p(x)\propto8^{-x^2}`$ no cap suffices. In scalar coordinates $Z=x$ the contrast $`v=(1,-2,1)`$ has $`M=2`$ and $`L=0`$ works for every cap, whereas $`L=-M`$ would charge a positive cost.

There is an explicit rational example at the positive threshold. For $`i,j=-n,\ldots,n`$ solve $`\sum_j 8^{-(i-j)^2}u_j=1`$. The matrix differs from identity by maximum absolute row sum at most $`2\sum_{k\ge1}8^{-k}=2/7`$. Thus $`\|u-\mathbf1\|_\infty\le2/5`$ by the inverse series. With $`s=\sum_i x_i`$ and $`w_j=8^{-j^2}u_j`$,

```math
\sum_j w_j 8^{2js-2\sum_{i\lt k}x_i x_k}=8^{\sum_i x_i^2}.
```

Substitute row $s$ of the linear system. Normalize each summand, weighting by $`w_j`$ times its normalizer divided by $`17^n`$. Every combined interaction has a legal constant matrix of entries $`-2\log(8)/9`$. All $`2n+1`$ mixture weights and word probabilities are rational.

**Ambient positivity changes the price.** Use the count vectors of size-two multisets from $`d\ge3`$ categories, with $`W(x)=x`$ and $`\log p(x)=\|x\|^2`$ modulo affine terms. Their difference span is the zero-sum hyperplane. The values at $`2e_i,2e_j,e_i+e_j`$ force $`G_{ii}+G_{jj}-2G_{ij}=4`$ for every pair. Cap one is necessary and $`2I-\mathbf1\mathbf1^\top`$ attains it on the difference span. Summing all constraints gives $`d\,\mathrm{tr}(G)-\mathbf1^\top G\mathbf1=2d(d-1)`$. Ambient positivity requires cap at least $`2(d-1)/d`$, attained by twice the projection onto that hyperplane.

[Python](i20-check-featurecap.py) verifies all 815 ternary type identities for lengths one through fifteen, and the count scores on 161 letters across three to nine categories, by rational arithmetic. [Lean](i20-check-featurecap.lean) checks reduction to positive weights from ordinary convex hull membership and recovery of word masses from type masses, at trust zero with standard axioms. Parent diagnostics replayed. The interior argument, dual separation, entropy and spectral estimates are hand proofs. No independent priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-featurecap.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-featurecap.lean)
```
