# An unrestricted reduction to sublinear rank

DEPEND · Family 442 · j20-depend-cycle-law · after the [spectral comparison](j20-depend-cycle-law-volume.md) `04fadb20a` and [fixed-rank reduction](j20-depend-cycle-law-rank.md) `c360f75fd`. Hand proof with local checks. Independent verification and priority open.

## The reduction

Let $Q$ be a visible quadratic component restricted to legal balanced six-cycle words, as in the [single-component test](j20-depend-cycle-law-rank.md#what-this-resolves-and-what-remains). Let $U$ be the iid reference with probabilities $`p/3`$ on each diagonal and $`(1-p)/3`$ on each shift, with $p$ in a compact interior. Assume $`D(Q\Vert U)=o(n)`$. Write $`\phi`$ for the four centered visible features per site of the parent. Suppose the score on this support is a sum of site terms and $`\phi^\top J\phi/2`$ for an arbitrary symmetric real matrix $J$, with the law positive there.

**With no bound on the strength, precision or graph of $J$**, it admits an exact decomposition

```math
 J=D+L+E,\qquad D\text{ block diagonal by site},\qquad  \mathrm{rank}(L)=o(n),\qquad \|E\|_F^2=o(n). \qquad (1)
```

The three matrices can be taken symmetric. The same holds with pinned sites, apart from arbitrary terms involving the pinned sites, which cost rank $`o(n)`$ when their number is sublinear. Equivalently one can retain the pins through unary penalties. More generally one may impose a fixed number of real affine equations, with arbitrary real coefficients and targets. The conclusion concerns the **given matrix** up to the indicated modifications. An arbitrary presentation of a law on a more restricted support need not satisfy it.

Consequently the full private-menu prediction for [arbitrary interior profiles](j20-depend-cycle-law.md#test-and-finite-upper-bound) is equivalent to the same prediction with only a sublinear number of unrestricted-precision affine measurements used quadratically, arbitrary site terms and a residual of squared Frobenius norm $`o(n)`$. These are allowed together. The rank is the number of scalar measurements in a spectral decomposition of $L$. The residual is retained in full in the score, without claiming it is negligible in TV. For the forward direction this is a subclass. For the other direction, localize a putative violation by the [overlap and pin argument](j20-depend-cycle-law-stein.md#mixtures-and-records). Use positive approximants before localization. All retained laws have the stated small divergence, hence have (1), with uniform vanishing bounds by passing to violating sequences. If their count laws approach the conditional tilt hull, projection and filling unused mass finish the common-menu test. Otherwise take one violating law along a subsequence. Uniformly permuting and then [sampling a subexponential number of permutations](j20-depend-cycle-law-rank.md#what-this-resolves-and-what-remains) makes its count profile into a single request fitted at vanishing error by components still of form (1). Site diagonal terms enter as one-letter functions, quadratic on these one-hot letters. Pins can also be enforced by fields in closure. This contradicts the restricted prediction.

Thus if the unrestricted lattice law fails, already such a single request admits subexponential private messages at vanishing error while the [fixed-rank plus small-volume comparator](j20-depend-cycle-law-rank.md#consequence-for-the-balanced-six-cycle) needs exponentially many at sufficiently small fixed error. The reduction leaves existence of that separation undecided. In the other direction that comparator rules out every counterexample to the prediction with $L$ of bounded rank. Increasing rank with large log spectral tails remains the unknown case.

## Step one. Control every disjoint cut

A matrix is small in measure if for each fixed $`a\gt 0`$ the number of singular values above $a$ is $`o(n)`$, in probability in the random case. Equivalently it is a sum of a term of rank $`o(n)`$ and one of operator norm $`o(1)`$, by choosing a sufficiently slowly vanishing threshold. Sums of boundedly many such matrices, submatrices and multiplication on either side by bounded operators preserve the property.

First extend the law to a positive law on the six-letter product with $`D(Q\Vert U)=o(n)`$. Take the same fields and quadratic, enforcing the margins and any additional fixed affine equations by a negative multiple of the squared errors. Enforce pins by unary penalties. At each finite size the relative entropy converges to the desired one by positivity of $U$ and continuity. Choose the multiplier sufficiently large at each size. This changes the matrix by bounded rank only. In the proof below use $J$ for this extended matrix. We can remove the added rank at the end.

Write $`H=\log(Q/U)`$ and take $`Q_t\propto U e^{tH}`$ for some $`1/2\le t\le1`$ with

```math
 D(Q_t\Vert U)=o(n),\qquad \mathrm{Var}_{Q_t}(H)=o(n). \qquad (2)
```

The derivative of the divergence is $`t\mathrm{Var}_{Q_t}(H)`$, so integration suffices. This time there is no Gaussian split and $t$ need never go to zero.

### Two replicas, followed by a sign split

Sample two independent words with law $`Q_t`$. At each site reveal the unordered pair of letters. Order the two by a fixed convention and use a sign $`s_i`$ to choose the first word's letter. On a tie use a fresh fair dummy sign. The feature vector of the first word is $`b+As`$ where the $i$th column of $A$ consists of the half difference of the two ordered feature vectors on site $i$, zero elsewhere. The other word has features $`b-As`$.

The conditional density of the signs is proportional to $`\exp(t s^\top A^\top J A s)`$. Site fields cancel. Now draw another sign vector independently from this conditional law. Record the partition into sites $P$ of agreement and $R$ of disagreement. After the partition is fixed the signs $`s_P`$ and $`s_R`$ are independent, and each law is invariant under negating all its signs. Indeed the second sign vector equals $s$ on $P$ and $`-s`$ on $R$, cancelling every crossing term in the sum of the two log scores. This is the [agreement split](j20-depend-sharing.md#group-splitting-and-the-central-frequencies) on a different set of signs.

The total expected divergence of these last signs from fair independent signs is $`o(n)`$. Further, the unordered pairs and partition have joint divergence $`o(n)`$ from the reference consisting of independent unordered pairs from $U$ and independent fair agreement bits. To verify this, the first two words have joint deficit $`2D(Q_t\Vert U)`$, unchanged by coding into unordered pairs and signs, with the same added dummies in the reference. Given the pairs, taking two conditionally independent sign draws doubles the conditional deficit. Recoding bijectively by the partition and first signs preserves that new joint deficit. Under the reference all claimed independence properties hold.

For the first word the alternating projection of $H$ under the two independent group negations is precisely

```math
 s_P^\top M s_R,\qquad M=A_P^\top J_{P,R} A_R,
```

where the restrictions on $A$ use both their site rows and sign columns. This projection takes one quarter of the value at the original signs minus the two single negations plus the double negation. It removes all unary and within-group terms. Orthogonality in conditional mean square, or Jensen on the four terms after subtracting the original unconditional mean, now gives

```math
 \mathbb E\,\mathrm{tr}(C_P M C_R M^\top)=o(n) \qquad (3)
```

by (2), where the $C$'s are the conditional sign second moments. We used the independence of the two groups.

On each side all but $`o(n)`$ eigenvalues in expectation are at least $`1/4`$. Couple to fair signs given the pair record and partition by sequential maximal couplings. By Pinsker, the chain rule and Cauchy–Schwarz the expected squared distance is $`o(n)`$. Each unit eigenvector of second moment below $`1/4`$ costs at least $`1/4`$ in expected squared distance by reverse triangle inequality against the reference. Thus projecting $M$ on the two sides off these low spaces discards rank $`o(n)`$ in probability, and the projected squared Frobenius norm is $`o(n)`$ in expectation by (3). This makes $M$ small in measure.

### Removing the random compressions

Couple the pair and partition record itself to its reference with $`o(n)`$ expected site mismatches by the same entropy argument. View $M$ as an $n$-by-$n$ matrix with zeros on omitted rows and columns. A changed site affects only one row and one column, hence costs rank at most two even if its strength is enormous. It follows that the reference compression is small in measure as well.

Fix **any** deterministic disjoint sets $`I,J'`$ of sites. Restrict the reference compression to rows $I$ and columns $`J'`$. It has the form $`V^\top J_{I,J'} W`$ where the columns of $`V,W`$ are independent site vectors, zero with the corresponding masking, otherwise ordered half differences. Take $l$ independent copies of each side. Every one of the $`l^2`$ cross combinations has the same distribution as the original restricted compression because the deterministic sides are disjoint. Thus the matrix using the concatenated columns on both sides is small in measure for fixed $l$.

The differences of six-letter feature vectors span all four coordinates. Each of a fixed spanning set occurs with probability at least a fixed $`c\gt 0`$, including the masking cost. Discard the sites where the $l$ columns do not contain this spanning set. Their expected number is at most $`4n(1-c)^l`$. On every retained site the four coordinates are recovered from the columns by a fixed bounded right inverse on a selected set, padded by zeros. The direct sum of these inverses has bounded norm. This recovers the retained submatrix of $`J_{I,J'}`$. Dropping all uncovered sites costs rank at most four times their number. For any desired relative rank loss take $l$ large enough that the desired bound on dropped sites holds with probability at least one half by Markov. The smallness bound on the concatenated matrix holds with probability tending to one for that fixed $l$. Since the original cut is deterministic this proves

```math
 \sup_{I\cap J'=\varnothing}  \#\{j:\sigma_j(J_{I,J'})\gt a\}=o(n)\quad\text{for every fixed }a\gt 0 . \qquad (4)
```

Indeed choose a sequence of worst cuts if needed. Removing the original penalty rank preserves (4).

## Step two. Complete the diagonal

We prove (4) implies (1) for any real symmetric matrix on sites of dimension at most four, with the same argument for any fixed bound. This step has no probability-model assumptions. Conversely (1) trivially implies (4) by restricting to disjoint cuts.

### Excluding unusually large determinants

Choose $`\lambda=\lambda_n\downarrow0`$ so slowly that the left side of (4) at $`a=\lambda/5`$ is still $`o(n)`$. Among all square submatrices $T$ of size $k$ with disjoint **sites** for the row and column indices, maximize

```math
 |\det T|/\lambda^k .
```

Allow the empty matrix of value one. Let the maximum be $b$. Then $`k=o(n)`$. Indeed for $`k\gt 0`$ let $`l=\lfloor k/2\rfloor`$. The product of the first $l$ singular values is at most the square root of the sum of squares of the minors of order $l$, by Cauchy–Binet in an orthonormal singular basis. Thus this product is at most $`\binom{k}{l} b\lambda^l`$. Dividing the determinant by it yields

```math
 \sigma_{l+1}^{k-l}\ge\lambda^{k-l}/\binom{k}{l},
```

so $`\sigma_{l+1}\ge\lambda/4`$. This forces the bound on $k$ by (4).

Discard the sites meeting these pivot coordinates, costing rank $`O(k)`$ for all rows and columns involved. On the remaining sites subtract the rank at most $k$ matrix obtained from the pivot columns times $`T^{-1}`$ times the pivot rows, with empty product interpreted as zero. The residual $`H_0`$ need not be symmetric. Every disjoint-site minor of $`H_0`$ of order $j$ is bounded in absolute value by $`\lambda^j`$. Indeed adjoining its coordinates to $T$ in the original matrix gives the product of that minor and $`\det T`$ by the Schur determinant identity. The enlarged minor is admissible in the maximization.

### Recovering rows by Gaussian prediction

Use an independent standard Gaussian vector $`X_i`$ on each remaining site and set $`Y=H_0 X+Z`$ with independent standard Gaussian noise. For sites $S$ in the remaining set define

```math
 h(S)=I(X_{S^c};Y_S\mid X_S)  =\tfrac12\log\det(I+B B^\top),\qquad B=(H_0)_{S,S^c}.
```

Every cut gives $`h(S)=o(n)`$ uniformly. Indeed the determinant is the sum of squares of all minors of $B$, including the empty minor. By the residual bound this is at most $`\sum_j\binom{4n}{j}^2\lambda^{2j}\le(1+\lambda)^{8n}`$.

Consider adding a site $i$ outside $S$. Two orders of the chain rule give

```math
 h(S)+d_i=h(S\cup\{i\})+e_i,\qquad  d_i=I(X_{(S\cup\{i\})^c};Y_i\mid X_S,X_i,Y_S),\qquad  e_i=I(X_i;Y_S\mid X_S).
```

Indeed expand $`h(S)`$ first by singling out $`X_i`$, then join the remaining term with $`d_i`$. By independence $`\sum_{i\notin S}e_i\le h(S)`$. Use a uniform permutation of the remaining sites and let $S$ run through its first $s$ prefixes starting with the empty set. Take $`s=o(n)`$ dominating $`1+\max h`$ by a diverging factor. The total expected $`d_i`$ at the next sites is at most $`\max h+s\,\max h/(n-O(k)-s)`$ by telescoping, so at some prefix the average over the remaining choices of $i$ is $`o(1)`$.

Fix this $S$. Given $`X_S,X_i`$ subtract their known contribution in the regressions for $`Y_S,Y_i`$. For $`T_i=(S\cup\{i\})^c`$ write $`B_i=(H_0)_{S,T_i}`$ and $`g_i=(H_0)_{i,T_i}`$. Let $`W_i`$ be the Gaussian linear least squares predictor matrix for the centered $`Y_i`$ from the centered $`Y_S`$. Its error covariance is

```math
 I+W_iW_i^\top+(g_i-W_i B_i)(g_i-W_i B_i)^\top .
```

Its log determinant equals $`2d_i`$, by subtracting the entropy of the independent output noise. In particular $`\|g_i-W_i B_i\|_F^2\le e^{2d_i}-1`$ by expanding the determinant of identity plus a positive semidefinite matrix. Discard $`o(n)`$ sites so that all surviving $`d_i`$ tend uniformly to zero. Discard $S$ too. On surviving rows indexed by $i$ approximate off-site entries by the corresponding columns of $`W_i(H_0)_{S,:}`$. The assembled approximation has rank at most $`4s`$ and total squared off-site error $`o(n)`$. Use a site diagonal correction to make the diagonal exact. Restoring all discarded rows and columns costs only $`o(n)`$ further rank. Adding back the pivot product and symmetrizing the three pieces proves (1).

## Scope and prior work

It matters that the approximation permits an arbitrary diagonal correction. The all-ones matrix minus identity on scalar sites has rank-one disjoint cuts but singular value one with multiplicity at least $`n-1`$. Also a rank-one score can have a measurement with exponentially many values. Counting the real dimensions in (1) is not the same as bounding information in the record to be conditioned on. A possible obstruction to the last step is $`n/\log n`$ orthogonal directions at polynomial strength. Such a matrix can have linear log volume in spite of sublinear rank. This is a failure of that volume estimate alone.

The [fixed-rank proof](j20-depend-cycle-law-rank.md#comparisons) locates the closest classical comparisons on conditional count limits and exact support coverings. Neither controls the spectrum of the competing quadratic. Here we derived a necessary structural restriction for an unrestricted competitor by a variance test using the [sign agreement construction](j20-depend-sharing.md#group-splitting-and-the-central-frequencies). The [spectral proof](j20-depend-cycle-law-volume.md#small-singular-values-on-the-cut) obtained cut control from Gaussian measurements whose information on heating had to be small. The sign argument needs no such bound. The earlier [zero-pattern report test](j20-mix-reports.md#range-entropy-and-a-single-fiber) handles exact affine information and distinct subset sums. It does not turn the rank in (1) into a bound on the number of values.

For the completion step compare the maximum-volume estimate of Goreinov and Tyrtyshnikov stated in [de Hoog and Hegland v2, Theorem 1](https://arxiv.org/pdf/2107.01819v2#page=2). That statement uses a fixed square skeleton of maximum volume among unrestricted minors and gives a maximum-entry error bound of $`(r+1)\sigma_{r+1}`$. We optimize over size with a penalty, forbid common sites, and need aggregate squared error $`o(n)`$ after a sublinear-rank correction. Entrywise $`o(1)`$ alone would permit error $`o(n^2)`$. The Gaussian prediction argument uses simultaneous control of all disjoint minors to make up this difference. No computation or precision bound for finding the required pivot is claimed.

For the common task the same fixed-length private bits and TV conversion apply as in the [packet record](j20-depend-cycle-law.md#test-and-finite-upper-bound). A product of finitely many independent arrays adds the ranks and squared errors for direct sums. Fixing the other outputs restricts the matrices to principal submatrices and adds only fields. Thus the structural class preserves the pinned converse at vanishing error on comparable array lengths. The full equivalence still requires the sharp count statement on the reduced class, or a violating high-entropy law there.

[Lean](j20-depend-cycle-law-cut.lean) checks sign cancellation, the alternating projection, a variance charge, telescoping and discarding at trust zero with standard axioms. [Python with NumPy](j20-depend-cycle-law-cut.py) tests 240 replica masks, 136 residual minors and 576 Gaussian insertions. The entropy argument, cut recovery, matrix completion and mixture reduction are hand proofs. Searches covered disjoint rank, diagonal completion and maximum-volume approximation. Priority and independent verification remain open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-cut.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-cut.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
