# One inequality needs many independent pair readings

MIX · [Recourse](../../../../../../OBLIGATIONS.md) · [Sprint decision](../../../../SPRINT.md) · Author candidate. **Cubic cost open.**

Even arbitrary nonlinear behavior of the lifted columns cannot serve in place of variation in their degree-two coefficients. For a cheap pair, a single physical inequality must have this variation across translations. One can remove a paid part of the slack first. The obstruction survives even if a different approximating space is chosen from a large list at every translation.

## Statement

Use $N=n+1$, $D=\binom N2$, $L=\log_2(2N)$ and sign coordinates as in [the section argument](sections.md#1-measuring-a-subspace-by-block-sums). Write $`\chi(s)=(s_i s_j)_{i\lt j}`$ for the vector of sign pairs. Signs differing by global reversal encode the same word. For a nonnegative function $g$ on words put
```math
  m(g)=\mathbb E_s g(s),\qquad \alpha(g)=\mathbb E_s g(s)\chi(s),\qquad
  v(g)=\alpha(g)/m(g)\quad (m(g)\gt0),
```
with uniform signs. The vector $v(g)$ is the **pair reading** under the law weighted by $g$. Zero functions pay nothing and need no reading.

Use every signed-square price, with loss on words
```math
    H_\sigma(s)=(\sigma^\top s)^2-\epsilon,\qquad
    \sigma\in\{-1,1\}^N,\qquad \epsilon=N\bmod 2.                         \qquad (14)
```
This is an affine loss on the target, with minimum zero. Use minus this loss as score. Either keep every word, or take **one mixture per word** giving points $`c_s`$ for which the affine losses are $`\lambda(H_\sigma(s)+\delta_\sigma)`$ simultaneously, with a common $`\lambda\gt0`$ and $`0\le\delta_\sigma\le N`$. The original words have $\lambda=1$ and zero shifts.

Fix arbitrary lifts of $`Q,R=C_n+Q`$ of costs $a,b$ and a finite generating list $`q_j`$ of $Q$. For each $s,j$ use any preimage of $`c_s+q_j`$ in the lift of $R$, with slacks $`\ell_i(s,j)`$ on the $b$ physical inequalities. This permits mixing prescribed preimages with the word probabilities. As in [the nonlinear test](nonlinear.md#2-a-rank-requirement-for-recourse-across-all-translations), take away any nonnegative part $E$ of nonnegative rank at most $T$ on rows $(i,j)$ against columns $s$. Write
```math
    u_i(s,j)=\ell_i(s,j)-E_i(s,j)\ge0 .
```
One can take $T=0$. Allow any maximizing generator $`j_\sigma`$ of $Q$ at each price and any optimal nonnegative support multipliers $`f_{\sigma i}`$ in the positive lift.

**Claim.** There is an absolute $c\gt0$ such that, for all large $N$, if $`b+T\le N^3`$, the following holds. Fix **any** collection of at most $`\exp(cN/L^2)`$ linear spaces in the pair coordinates, each of dimension at most $`cD/L^2`$. Call a reading far if its Euclidean distance from their union exceeds $1/32$. For all but an $`\exp(-cN/L^2)`$ fraction of signs $\sigma$,
```math
  \sum_{i:\ v(u_i(\cdot,j_\sigma))\ {\rm far}}
       \frac{f_{\sigma i}}{\lambda}\,m(u_i(\cdot,j_\sigma))\ \ge\ N/64.  \qquad (15)
```
The mean total payment including the removed part is at most $2N$. The exceptional set can be taken the same for all choices of the maximizing generators and multipliers once the list and removed factors are fixed.

In particular **some single physical inequality** has pair readings on the chosen winning translations with positive residual payment that cannot be covered even to error $1/32$ by $`\exp(cN/(2L^2))`$ such spaces. Otherwise put all the lists together, absorbing $b\le N^3$ in the gap between the two exponents, and contradict (15). The affine dimension of its unnormalized pair coefficient vectors is at least $`cD/L^2-1`$, since their linear span contains all its readings. This also lower bounds the dimension of their differences from any one base coefficient vector. The statement allows arbitrary larger-degree terms, with no assumption on their joint span.

## Projection of a signed pair vector

For every orthogonal projection $P$ of rank $r$ on pair coordinates and every even integer $q\ge2$,
```math
  \left(\mathbb E_\sigma\|P\chi(\sigma)\|_2^q\right)^{1/q}
      \le C\left(\sqrt r+\sqrt{Nq}\right).                              \qquad (16)
```
All constants in this proof are absolute.

First, for any linear map $A$ between Euclidean spaces and independent uniform signs $\xi$,
```math
  \left(\mathbb E\|A\xi\|_2^q\right)^{1/q}
      \le C_1\left(\|A\|_F+\sqrt q\|A\|_{\rm op}\right).
```
Indeed, conditional on the signs of a standard Gaussian vector, its mean is the sign vector times $`\sqrt{2/\pi}`$. Apply Jensen. For a nonzero $A$, write $M$ for its operator norm and $F$ for its Frobenius norm. The squared Gaussian image norm is distributed as $`\sum_i d_i g_i^2`$ for independent standard Gaussians, with $`0\le d_i\le M^2`$, $`\sum_i d_i=F^2`$. At parameter $`1/(4M^2)`$ its exponential moment is
```math
   \prod_i(1-d_i/(2M^2))^{-1/2}\le \exp(F^2/(2M^2)),
```
by Gaussian integration and $`-\ln(1-x)\le2x`$ for $`0\le x\le1/2`$. The probability of a norm above $`\sqrt2 F+2Mt`$ is at most $`e^{-t^2}`$ for $t\ge0$. Integrating this tail bounds the $q$-norm of the positive excess above $`\sqrt2 F`$ by $`2M((q/2)!)^{1/q}\le2M\sqrt q`$. This proves the linear estimate, including the trivial zero case.

Split the labels independently and fairly into $J$ and $K$. Each unordered pair crosses with probability $1/2$. Thus $`P\chi(\sigma)`$ is twice the split average of
```math
    \sum_{a\in J,\,b\in K}\sigma_a\sigma_b P e_{\{a,b\}} .
```
Use Jensen and bound the $q$-norm for each fixed split. Given the signs on $K$, the linear map on signs on $J$ has columns $`\sum_{b\in K}\sigma_b P e_{\{a,b\}}`$. Its operator norm is at most $`\sqrt{|K|}`$, by disjoint supports before projection. Its Frobenius norm is the Euclidean norm of the image of the signs on $K$ under
```math
   z\ \longmapsto\ \left(\sum_{b\in K}z_b P e_{\{a,b\}}\right)_{a\in J}.
```
This map has operator norm at most $`\sqrt{|J|}`$ by contraction and squared Frobenius norm at most $`\sum_e\|Pe_e\|^2=r`$. Apply the linear estimate conditionally, then the triangle inequality in $L_q$ and the linear estimate again. This proves (16).

## Proof of (15)

At a maximizing generator, support additivity and attained linear programming duality as in [the translation argument](recourse.md#1-a-lower-bound-across-translations-with-arbitrary-recourse) give
```math
 \sum_i (f_{\sigma i}/\lambda)\ell_i(s,j_\sigma)=H_\sigma(s)+\delta_\sigma .
```
If $`E_i(s,j)=\sum_{\ell=1}^T a_{ij\ell}h_\ell(s)`$ with nonnegative factors, the left side is a sum of at most $b+T$ nonnegative payments $g$. These are $`(f_{\sigma i}/\lambda)u_i(s,j_\sigma)`$ and a nonnegative multiple of each $`h_\ell`$. Include the spans of all $`\alpha(h_\ell)`$ in the list of spaces, one line per factor. They cannot supply any far readings in this enlarged list. A lower bound on far residual payments for the enlarged list implies (15). In particular a translation index is never counted as another physical inequality.

Two estimates hold for each price. First,
```math
    \sum_g m(g)\le 2N,\qquad \sum_g\|\alpha(g)\|_2\le C_2 N L .          \qquad (17)
```
The first follows by averaging. For the second, every $g$ is bounded by $2N^2$. Any unit vector on pairs gives a quadratic $Z$ of $L_2$ norm one, and for even $q$ it has $`\|Z\|_q\le q-1`$. For completeness, averaging $`(a\pm b)^q`$ gives at most $`(a^2+(q-1)b^2)^{q/2}`$ by the coefficient inequalities $`\binom q{2j}\le\binom{q/2}j(q-1)^j`$, proved by consecutive ratios. Split a multilinear polynomial as $`a+s_i b`$ on the last sign and use the triangle inequality in $`L_{q/2}`$. Induction bounds the squared $q$-norm by the sum of squared coefficients weighted by $`(q-1)^{\rm degree}`$. Thus Hölder gives
```math
  \|\alpha(g)\|_2\le(q-1)(2N^2)^{1/q}m(g)^{1-1/q}.
```
By concavity the sum is at most $`2N(q-1)(N(b+T))^{1/q}`$. Take $`q=2\lceil 3L\rceil`$ and use $`N(b+T)\le N^4`$ to get (17). This estimate uses the count of payments in one row even if their identities change at every price.

Second, write $`Z_\sigma(s)=\langle\chi(\sigma),\chi(s)\rangle=((\sigma^\top s)^2-N)/2`$. Orthogonality of the pair characters gives
```math
   \sum_g\mathbb E_s[gZ_\sigma]
     =\langle\chi(\sigma),2\chi(\sigma)\rangle=2D\ge 3N^2/4.            \qquad (18)
```

Choose the even integer $q$ by rounding $`4cN/L^2`$ up to an even integer. For each space in the enlarged list, Markov applied to (16) gives projection length at most $`eC(\sqrt r+\sqrt{Nq})`$ except on a fraction $`e^{-q}`$ of the signs $\sigma$. The number of spaces is at most $`\exp(2cN/L^2)`$ for large $N$. Thus except on the stated fraction, **every** projection has length at most $`C_3\sqrt c\, N/L`$. Choose $c$ sufficiently small that this is at most $`N/(8C_2 L)`$. This event depends on the list alone.

Now a covered reading has $`\|(1-P)\alpha(g)\|\le m(g)/32`$ for the projection $P$ onto one of these spaces. For every such payment
```math
    \mathbb E_s[gZ_\sigma]\le
       \frac{N}{8C_2 L}\|\alpha(g)\|_2+\frac{N}{32}m(g).
```
By (17) their sum contributes at most $`N^2/4`$ to (18). Write $Y$ for the sum of the remaining payments. Thus $`\mathbb E_s[YZ_\sigma]\ge N^2/2`$. Since $`0\le Y\le H_\sigma+\delta_\sigma`$, putting $`X=\sigma^\top s`$ gives
```math
    \mathbb E_s[YZ_\sigma^2]\le \mathbb E_s[(X^2+N)^3]/4\le16N^3 .
```
Indeed $`\mathbb E X^6\le15N^3`$ by the fifteen pairings of the six positions, and $`(a+b)^3\le4(a^3+b^3)`$ for nonnegative inputs. Weighted Cauchy–Schwarz now gives $`\mathbb E_s Y\ge N/64`$. This proves (15).

## What the obstruction charges

At $`a+b+T=o(D^{3/2})`$ the hypothesis $`b+T\le N^3`$ holds eventually. Thus (15) applies after every such change of lifts, with no shared factors between $Q$ and $R$. It applies anew to [the padded pair](recourse.md#2-one-preimage-per-mixture-at-a-common-translation) at total at most $`a+2b+T`$ and on any common exposed face projecting to a correlation target of the retained size, using the induced affine hull. It includes all real coefficients and unbounded fibers. It does not require a saving on a face. Using original words already gives an unconditional alternative for every pair.

For example, if one set of mixtures at the stated scale confined the residual pair coefficients of each inequality to at most $`\exp(cN/(2L^2))`$ affine spaces of dimension at most $`cD/L^2-1`$, their linear spans would contradict (15) whenever $`b+T\le N^3`$. This allows new choices of group for each inequality and each translation. In particular no assumption about the higher Fourier parts of the residual differences is necessary. With $`T=o(N^3)`$ this implication would force cubic cost. It gives a separate test from [the local restriction](nonlinear.md#2-a-rank-requirement-for-recourse-across-all-translations), which addresses almost full rank on a much smaller set of labels.

**First missing implication.** To use this for the unrestricted decision one has to force such control, or charge the escaping mass to different physical inequalities. The numerical decomposition into just one payment $`g=H_\sigma`$ passes all the moment tests and has pair reading $`2\chi(\sigma)/(N-\epsilon)`$. The proof itself forces these readings outside every listed union for most signs. This example tests only the payment identity at winning translations. It supplies no lift or pair. Counting the measured directions or the many required groups as distinct physical inequalities would already fail on this numerical test. The other translations must still be enforced simultaneously in a physical charge.

## Checks and comparison

[Mass.lean](Mass.lean) checks the covered contribution and the remaining payment bound given the normalized inputs of (17), (18), the individual projection estimate and the second moment bound. Both declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero with warnings fatal. [Exact tests](mass.py) check the moment and projection identities and the one-payment example on both parities. The tests cover 21,760 choices of signs and splits and 480 rows with shifts zero or $N$ at sizes five through eight. These cases test the identities only. Replay using [the earlier commands](checks.md#checks) with `Mass.lean` and `mass.py`. The same Lean and Mathlib revisions apply. The probability, support and dimension arguments are hand proofs. Independent review open.

[The earlier triple argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-003313-triples.md) at `b712922c76912b4cec0f91cb2c33fa5a62b6f04b` bounds ordinary profile rank on a different test. It also uses a quadratic contrast and an even moment bound. Here the high dimension must appear on the actual pair coefficients of the word functions even after removal of $T$ nonnegative factors. A large list of approximate spaces may be chosen before the sign test. [The earlier projection test](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-rare-spans/projection.md) at `34fd785db83bce02e5008f3dd79dd7ec5a45d19c` assumes support conditions in a local two-word identity.

For the probabilistic background compare [Adamczak, Latała and Meller, Corollary 16, v3](https://arxiv.org/pdf/1811.00353v3#page=9), [published version](https://doi.org/10.1214/19-AIHP1041), on norm bounds for vector-valued quadratic forms. For restrictions of densities in formulation lower bounds compare [Chan, Lee, Raghavendra and Steurer, Section 3.2](https://arxiv.org/pdf/1309.0563#page=15), [journal version](https://doi.org/10.1145/2811255). The sign test above is proved directly and uses neither external theorem. Searches for Fourier coefficients, quadratic profiles, projection and lift translations used [the same snapshots](checks.md#closest-comparisons), including the semantic program index. I checked public preprints and queried the academic graph for references and citations under the preprint and journal identifiers. The graph returned only a Crossref match in each direction for the quadratic form paper and incomplete references for the restrictions paper. No priority claim.
