# Pairwise mixtures leave an independent normal fluctuation

MIX · `j20-mix-fluctuation` · Start `b74d8ac71`. Builds on [the band estimate](j20-mix-band.md) at `34f0bd078` and the [exact-level check](j20-check-level.md) at `d193427f9`. Handwritten derivation with partial Lean and finite checks. Independent review and priority open.

## Exact family of limits

For $n$ disjoint pairs of signs define

```math
 A_n=n^{-1/2}\sum_i x_i,\qquad B_n=n^{-1/2}\sum_i y_i,\qquad Z_n=n^{-1/2}\sum_i x_i y_i.
```

Let $`\mathcal U`$ be uniform on the $2n$ signs. Draw a single hidden label and sample the entire visible word from its pairwise Gibbs law. Different labels may use any quadratic score on all the signs, arbitrary fields, strengths and couplings, and limits. No other sites are hidden. We charge the number $M$ of labels. Training, precision, sampling and randomness are free.

Under mixtures $`Q_n`$ with $`D(Q_n\Vert\mathcal U)+\log M=o(n)`$, the possible weak limits of $`Z_n`$ are **exactly** all laws of $`C+G`$ with standard normal $G$ independent of an arbitrary real $C$. More generally the possible joint weak limits of $`(A_n,B_n,Z_n)`$ are precisely

```math
 (A,B,C+G),\qquad G\sim N(0,1)\ \text{independent of }(A,B,C). \qquad (1)
```

Here $`(A,B,C)`$ can have any probability law. The necessity proof even works with the label entropy in nats in place of $`\log M`$. The statement applies along convergent subsequences and does not assume tightness of the two linear summaries for the scalar conclusion.

The [band argument](j20-mix-band.md#the-normal-comparison) coupled a **difference** of two statistics to a normal plus a shift. A difference of independent copies exposes only the squared modulus of a characteristic function. The proof below retains the first word through successive conditional splits. It produces a normal term in that word itself.

## Repeated conditional draws

Reveal the label first. For each current conditional law $q$, take a fresh second word drawn independently from $q$. Reveal only its coordinatewise agreement mask with the first word. Keep the first word. In signs, with first word $x$ and mask $z$, the new conditional law is proportional to $`q(x)q(zx)`$, where multiplication is coordinatewise. Each pair coefficient is multiplied by $`1+z_i z_j`$ and each field by $`1+z_i`$. Thus the two groups are independent and each has a pairwise law. For limits take positive approximations on every positive mask. The conditional mass depends continuously on the input law there, and marginals give the limiting pairwise factors.

After $k$ rounds the groups are indexed by the $`2^k`$ possible per-site mask histories. The conditional law factors across them. At each round the fresh word uses the **current** conditional product. Drawing again from the original component could restore interactions across an earlier split. This sampling is auxiliary to the analysis and leaves the first word law unchanged.

Let $`d_i`$ be the expected conditional divergence of the first word from $`\mathcal U`$ after $i$ masks and the initial label. Let $`e_i`$ be the expected divergence of the next mask from uniform conditional on the history through round $i$. By the entropy chain rule, $`d_0\le D(Q_n\Vert\mathcal U)+H(\mathrm{label})=o(n)`$. Two independent conditional words have twice the deficit. The map to mask and first word is bijective and sends independent uniforms to independent uniforms. Consequently

```math
 d_{i+1}+e_i=2d_i,\qquad d_k+\sum_{i=0}^{k-1} e_i\le 2^k d_0 . \qquad (2)
```

Choose $`g=2^k\to\infty`$ sufficiently slowly that $`g(d_0+\log(2n+1))=o(n)`$. Against a reference with the same initial label and independent fair masks, the entire label and mask history has divergence $`\sum_{i\lt k}e_i=o(n)`$. Under that reference the number $I$ of matched pairs internal to a single group, summed over the groups, has law $`\mathrm{Bin}(n,1/g)`$. For every fixed $`\eta\gt0`$, the probability of $`I\ge\eta n`$ is eventually exponentially small by Hoeffding. Binary data processing gives $`I/n\to0`$ in probability under the actual history.

In each group now reveal the sum of the $x$ signs, the sum of the $y$ signs and the sum of the products on internal pairs. These records cost at most $`3g\log(2n+1)=o(n)`$ entropy and preserve independence across groups. The expected conditional deficit remains $`o(n)`$. From here the group laws need no Gibbs property. In particular we keep the internal sum as a shift, since $`I=o_p(n)`$ alone would not make that sum negligible on the $`\sqrt n`$ scale.

## The terms between different groups

On each group separately use [the record lemma (4)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs). It reveals rounded projections in directions of variance above 64, costs at most the group's divergence from uniform, and leaves every conditional covariance of operator norm at most 64. Divergences add across the conditional product. Write $R$ for all the records so far, $S$ for the original sign vector and $`m=\mathbb E[S\mid R]`$. We have

```math
 d=\mathbb E D(\mathcal L(S\mid R)\Vert\mathcal U)=o(n),\qquad \mathbb E\|m\|^2\le 2d,\qquad \|\mathrm{Cov}(S\mid R)\|_{\mathrm{op}}\le64 . \qquad (3)
```

The mean bound uses Pinsker for individual signs and entropy subadditivity. Independently within each group given $R$, couple $S$ to fair signs $U$ by successive aligned draws as in [the matrix coupling (5)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs). In the full coordinate sequence ordered by groups, conditional sign means $`a_i`$ given the past and $R$ have $`\sum_i\mathbb E a_i^2\le2d`$. Mismatch probability is $`|a_i|/2`$ conditionally. In particular

```math
 \mathbb E\|S-U\|^2\le 2\sqrt{2n\cdot 2d}=o(n),\qquad \mathbb E\|\varepsilon\|^2=o(n),\qquad \varepsilon=S-m-U . \qquad (4)
```

The second estimate is conditional centering. Given $R$, the coupled groups are independent and $U$ is uniform on the full cube.

Orient every crossed matching edge $`(i,j)`$ from the earlier to the later group in a fixed order. With $`V=S-m`$, expand

```math
 S_iS_j=m_i m_j+U_i U_j + m_i V_j+V_i m_j +\varepsilon_i V_j+U_i\varepsilon_j . \qquad (5)
```

The sum of the linear terms has conditional variance at most $`64\|m\|^2`$ by (3) and the disjoint matching. For the sum of $`\varepsilon_i V_j`$, collect terms with the same two groups. Distinct group pairs are uncorrelated given $R$, even if one group is shared, since an unshared group enters linearly and is centered and independent. For a given group pair, first fix the earlier group. The remaining conditional second moment is at most 64 times the sum of squared $`\varepsilon_i`$ on its incident earlier endpoints by the later covariance bound. Each endpoint occurs at most once in total. Thus the unconditional second moment of the sum is at most $`64\mathbb E\|\varepsilon\|^2`$. For the sum of $`U_i\varepsilon_j`$ instead fix the later group and use unit covariance on the earlier group, giving at most $`\mathbb E\|\varepsilon\|^2`$. All three second moments are $`o(n)`$, uniformly for the growing number of groups.

Write $`C_n`$ for the internal product sum plus the crossed sum of $`m_i m_j`$, all divided by $`\sqrt n`$. It is determined by $R$, as are $`A_n,B_n`$. Equations (3)–(5) give

```math
 Z_n=C_n+G_n+o_{L^2}(1),\qquad G_n=n^{-1/2}\sum_{(i,j)\ \mathrm{crossed}} U_i U_j . \qquad (6)
```

Conditional on $R$ these products are independent fair signs on disjoint pairs. The conditional characteristic function is $`\cos(t/\sqrt n)^{n-I}`$, tending to $`e^{-t^2/2}`$ in probability and in mean absolute difference. Therefore it factors asymptotically against every bounded record test, including characters of $`(A_n,B_n,C_n)`$. Tightness of $`Z_n`$ implies tightness of $`C_n`$ by (6). Extract a convergent subsequence of shifts, jointly with the other summaries when tight. The characteristic function identity proves (1), with the same reasoning using $`C_n`$ alone in the scalar case.

## Realization

Under $`\mathcal U`$ the three summaries converge jointly to independent standard normals by the multivariate central limit theorem, since one sign pair gives three centered coordinates with identity covariance. For any fixed $`(a,b,c)`$ and $`t\gt0`$, use the visible pairwise log score

```math
 -t\big((A_n-a)^2+(B_n-b)^2\big)+c Z_n .
```

The tilt has bounded second moment uniformly in $n$ since $`\mathbb E_{\mathcal U}e^{2c Z_n}\le e^{2c^2}`$. Its normalizer converges to a positive limit. Hence the new law has bounded divergence by the second moment of the normalized density, and its summaries converge to the tilted Gaussian law. The first two coordinates have variances $`1/(1+2t)`$ and means $`2t(a,b)/(1+2t)`$. The last coordinate has law $`c+G`$ independently. Letting $t$ grow gives the desired fixed location. Finite mixtures follow by convexity of divergence. Approximate an arbitrary joint shift law by finitely supported laws in weak topology, taking $t$ sufficiently large at each stage. Diagonalize in $n$, increasing the stage only when the weak error and $`(D+\log M)/n`$ are below its vanishing tolerance for all later sizes with that fixed construction. This proves sufficiency.

## A consequence for bounded potentials at the fluctuation scale

Let $`f\ge0`$ be Borel measurable, bounded and continuous except on a set of standard three-dimensional Gaussian measure zero, with positive Gaussian integral. Tilt the uniform cube by $`f(A_n,B_n,Z_n)`$ and normalize. Then the following dichotomy holds.

* If $f$ agrees almost everywhere under the Gaussian law with a function of its first two inputs, at most $`(n+1)^2`$ labels suffice for vanishing whole-word TV.
* Otherwise there is a fixed positive TV tolerance for which exponentially many labels are necessary.

For sufficiency use $`f_0(a,b)=\mathbb E f(a,b,G)`$ with the same bounded measurable representative. By Fubini and dominated convergence, $`f_0`$ is continuous at almost every Gaussian $`(a,b)`$, since almost every vertical section there consists almost everywhere of continuity points of $f$. Therefore the uniform expectation of $`|f-f_0|`$ on the summaries tends to zero by the joint CLT. The normalized tilt by $`f_0`$ is exactly a mixture over the two linear sums, whose fibers are realized in the pairwise closure by negative squared affine penalties. Positive finite approximations are also available.

For necessity suppose there is a subsequence with vanishing TV error and $`\log M=o(n)`$. The target density relative to uniform is bounded for all large $n$. The approximating laws have deficit $`o(n)`$ by entropy continuity on $`4^n`$ words, with loss at most binary entropy of the error plus the error times $`n\log4`$. The limiting summary law is the standard Gaussian triple tilted by $f$. Its third marginal has bounded density ratio to the standard normal. By (1) that ratio must equal $`\mathbb E e^{zC-C^2/2}`$ almost everywhere. Any positive mass in $`[\delta,L]`$ with $`0\lt\delta\lt L`$ makes this unbounded on the positive tail, and mass at negative locations gives the same contradiction on the negative tail. Thus $`C=0`$ almost surely. Independence in (1) then forces $f$ to agree almost everywhere with a function of the first two inputs. If the fixed-tolerance exponential conclusion failed, selecting error and normalized log count both tending to zero on increasing sizes would give exactly the excluded subsequence.

For example, $`f(a,b,z)=1+\tfrac12\tanh(a)\tanh(z)`$ leaves the separate $`A_n`$ and $`Z_n`$ marginals unchanged even at finite $n$, since the $`x_i`$ and $`x_i y_i`$ vectors are independent under uniform. The limiting dependence alone forces exponential count. A band $`|K-n/4|\le\gamma\sqrt n`$ for the binary intersection count corresponds to $`|a+b+z|\le4\gamma`$. Every fixed $`0\lt\gamma\lt\infty`$ therefore has an exponential obstruction at some positive tolerance depending on $`\gamma`$. This does not settle the threshold at a prescribed error such as $`1/10`$.

## Evidence and limits

The archive search covered Gaussian convolution, visible pairwise masks and sign statistics. [Houdayer, section 2.1, v3](https://arxiv.org/pdf/cond-mat/0101116v3#page=2) uses two-replica overlap domains for an energy-preserving move. [The earlier split](../information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask) gives independence for one mask. The [Rao–Yehudayoff Theorem 2 comparison](https://homes.cs.washington.edu/~anuprao/pubs/GapHam.pdf#page=2) in [the band proof](j20-mix-band.md#a-separate-transfer-for-the-intersection-count) bounds point probabilities in most directions. That conclusion does not provide the phase or the independent shift representation (1). Repeated conditional masks with (2), recording internal sums before the covariance partition, and summing the crossed errors in (5) give the required step here. No assumption of a Gaussian hidden variable is used.

[Lean](j20-mix-fluctuation.lean) verifies the cumulative budget given the entropy recursion, the edge sum cancellation at one split, and (5) for a single edge. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound` on all three declarations. Entropy, conditioning, coupling and the limit arguments remain handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-fluctuation.py`. The [finite checks](j20-mix-fluctuation.py) visit 4,369 nodes each for uniform and dense four-sign models and 225 nodes for a dense law restricted to the zero-sum slice. They verify the group products and recovery of the initial law exactly through three rounds, and check entropy recursion numerically. A wrong second draw from the original component violates independence on a positive mask. The bounded example keeps both individual marginals while its mixed hyperbolic tangent moment exceeds $`0.07`$ at the four tested sizes.
