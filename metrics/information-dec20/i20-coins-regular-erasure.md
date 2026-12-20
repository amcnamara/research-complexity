# An erasure test for gaps from exact blocks

**COINS · i20-coins-regular · 20 December 2026.** Exact target probabilities constrain even very rare observation patterns. This is one candidate mechanism for a gap from the [exact-block region](i20-coins-regular-tests.md) at `1ee749ecd`. We test it on product erasure experiments, where exact target tails can demand recovery under a much sparser observation than is typical. For a class of posteriors containing all affine codes there is **no gap at any seed budget**. The proof is a relative entropy bound on the law of the reported blank set. A finite star example rules out one way to extend that bound. No general converse outside the stated class is claimed.

## The test and result

Let the state alphabet have size $`d\ge2`$. Bob observes each input letter except for an independent blank of probability $`q\in(0,1)`$. The report target is the same experiment with independent blank probability $`b\in[0,q)`$. Use [the one-way timing](i20-coins-conversion.md) at `e42652db9`. Alice has the input only, uses private randomness and an independent shared seed, and sends one fixed-length message. Before any questions, Bob produces a reusable report using the observation and independent private randomness. Only the worst-input report TV after averaging observations and coins must vanish. Rates $`R,S`$ count message and seed bits per site. This test allows arbitrary experiments without the advance-event promise.

Write $J$ for the message and seed. For the converse assume that under uniform i.i.d. inputs, for every used value $j$, the law of $`X^n\mid J=j`$ is **quasi-uniform**. This means every coordinate projection, including the whole word, is uniform on its support. The supports may vary with $j$. Uniform laws on affine spaces over finite fields have this property, as do their products.

Use binary entropy $h$ and $`L=\log_2 d`$. The exact operational region with that posterior restriction consists of the pairs for which some $`0\le a\le b/q`$ works in

```math
p=\frac{b-aq}{1-a},\qquad R\ge(1-a)qL,\qquad R+S\ge (1-a)qL+h(b)-ah(q)-(1-a)h(p). \qquad (1)
```

In particular all such rates admit exact **one-letter** auxiliaries without any posterior restriction imposed on the auxiliary. Independently mark a position with probability $`1-a`$. Give the auxiliary the mark and the input on marked sites. On unmarked sites report the observation. At a mark report the input with a fresh blank of probability $p$. The target is exact. For any prior the first information of [formula (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) is at most $`(1-a)qL`$ and the conditional report information is exactly the remaining term in the sum bound.

**Why rare patterns matter.** At any fixed input and auxiliary, for observation blank set $A$ let $`R_x(A)`$ be the sites that can vary among compatible inputs agreeing off $A$. An exact valid decoder must blank all these positions. If the output blank set is $M$, exact target probabilities thus give

```math
\Pr(|R_x(A)|\ge m\mid x)\le\Pr(\mathrm{Bin}(n,b)\ge m)
```

after averaging the auxiliary and observations at input $x$. The right side can be exponentially small in $n$. Vanishing TV alone gives an additive error potentially much larger than this. Our converse below avoids using this tail comparison.

## A product estimate

In this section logs are natural. Let $`\mu_u`$ be the law of a subset formed by independent inclusions of probability $u$. Suppose a function $f$ on subsets satisfies $`f(\varnothing)=0`$, is nondecreasing and supermodular, and has increments at most one. Supermodularity means the increment of adding a site can only increase as other sites are included. For $`0\lt p\lt q\lt1`$, put $`\lambda=\ln(q(1-p)/(p(1-q)))`$. Then

```math
\ln\mathbb E_{\mu_p}e^{\lambda f}\le \frac{\mathbb E_{\mu_q} f}{q}\ln\frac{1-p}{1-q}. \qquad (2)
```

To prove this, interpolate by $`s\in[0,\lambda]`$ with $`u/(1-u)=e^{-s}q/(1-q)`$. Set

```math
F(s)=\ln\mathbb E_{\mu_u} e^{s f},\qquad \nu_s(A)=e^{s f(A)-F(s)}\mu_u(A).
```

Differentiation gives $`F'(s)=\mathbb E_{\nu_s}f+nu-\mathbb E_{\nu_s}|A|`$. Condition on all sites except $i$. Let $`c_i\in[0,1]`$ be the corresponding increment of $f$ and $v$ the conditional inclusion probability under $`\nu_s`$. Its odds are the odds for $u$ times $`e^{s c_i}`$, so $`v\le q`$. The chord bound for the concave function $`c\mapsto1-e^{-s c}`$ gives

```math
v-u=v(1-u)(1-e^{-s c_i})\ge v c_i(1-u/q).
```

Supermodularity gives $`\sum_{i\in A}c_i\ge f(A)`$ by adding sites one at a time. Hence the excess expected set size over $`nu`$ is at least $`(1-u/q)\mathbb E_{\nu_s} f`$. Also $`\nu_s`$ is stochastically dominated by $`\mu_q`$, since even after conditioning on just a prefix each inclusion probability is at most $q$. Use common uniforms to couple the sites successively. Thus

```math
F'(s)\le (u/q)\mathbb E_{\nu_s} f\le (u/q)\mathbb E_{\mu_q} f.
```

Integrate from zero, using $`u=d\ln(1-u)/ds`$, to get (2). Consequently for any law of $M$ with $`\mathbb E f(M)\ge \mathbb E_{\mu_q}f-e`$, the variational bound on relative entropy gives, returning to bits,

```math
D(\mathcal L(M)\Vert\mu_p)\ge \frac{\mathbb E_{\mu_q} f}{q}D(q\Vert p)-\frac{\lambda e}{\ln 2}. \qquad (3)
```

The last divergence on the right is between Bernoulli laws.

## From fiber sizes to entropy

For each $j$ use the function

```math
f_j(A)=H(X^n\mid X_{A^c},J=j)/L.
```

It satisfies the hypotheses by submodularity of joint entropy. In the affine case this is the dimension of the kernel of projection off $A$, the nullity function for the parity-check columns. In the general quasi-uniform case each nonempty fiber over the coordinates outside $A$ has exactly $`d^{f_j(A)}`$ elements. Indeed the full word and the projection are both uniform on their supports. Each conditional single-letter law within such a fiber is also uniform on its support by the projection property applied with that letter added.

Given the observation and $J$, a varying input coordinate therefore has every atom at most one half. If the report fails to blank all varying positions, the first such position in a fixed order gives a wrong reported value with conditional probability at least one half. This holds also after conditioning on the report because the decoder uses only the observation, $J$ and independent coins. With maximum row error $`\epsilon`$, the probability of any wrong value is at most $`\epsilon`$. Except on an event of probability at most $`2\epsilon`$, the whole fiber agrees off $M$. Hence $`f_J(M)\ge f_J(A)`$ there by comparing fiber sizes.

Set $`a_n=H(X^n\mid J,Y^n)/(nqL)\in[0,1]`$. Apply (3) given $`X^n,J`$ with $`f_J`$ and average. The mean of $`f_J(A)`$ is $`nqa_n`$, and the total mean loss is at most $`2n\epsilon`$ because every function lies between zero and $n$. For each fixed $`p\in(0,q)`$ we get

```math
\frac1n D(P_{M\mid X^n,J}\Vert\mu_p\mid P_{X^n,J})\ge a_n D(q\Vert p)-o(1). \qquad (4)
```

The expected blank fraction tends to $b$. Expand the divergence and use the fact that given the input and blanks the report is known except on a vanishing-probability event. This gives

```math
n^{-1}H(Z^n\mid X^n,J)\le h(p)+(b-p)h'(p)-a_nD(q\Vert p)+o(1).
```

Take any subsequence with $`a_n\to a`$. Nonnegative entropy and then $`p\downarrow0`$ imply $`a\le b/q`$. At $`p=(b-aq)/(1-a)`$ the upper bound becomes $`ah(q)+(1-a)h(p)`$, by taking a limit from above when the chosen $p$ is zero. This order of limits uses no uniform error bound in $p$.

Finally $`I(X^n;J\mid Y^n)=nqL(1-a_n)`$ is bounded by the message length. Its sum with $`I(Z^n;J\mid X^n)`$ is bounded by the two budgets together, since $J$ is generated without the observation. The report error gives $`H(Z^n\mid X^n)=nh(b)+o(n)`$. This proves (1).

## Achieving the rates with the same posterior restriction

The one-letter auxiliary gives the claimed exact region inclusion. To see that **actual** codes in the restricted class attain (1), generate a fixed list of independent mark vectors, each coordinate marked independently with probability $`1-a`$. The table index is uniform and independent of the state. The ideal output blank law given a vector uses independent probabilities $p$ on marked positions and $q$ elsewhere. Write $`B_0=h(b)-ah(q)-(1-a)h(p)`$. Using $`nB_0+o(n)`$ index bits suffices to approach $`\mu_b`$ in expected TV.

Indeed the ideal log likelihood ratio to $`\mu_b`$ is a sum of independent terms with mean $`nB_0`$ and bounded variance per term on the sampled support. Truncate at $`nB_0+n^{3/4}`$, losing vanishing expected mass. With $`\lceil nB_0+2n^{3/4}\rceil`$ bits the variance of the averaged truncated density at any target atom is at most $`2^{-n^{3/4}}`$, since its mean is at most one. This proves the assertion by Cauchy-Schwarz, including degenerate sampled supports. This is the second-moment method in [Cuff, v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16). Use the seed up to the required number of bits, and transmit any deficit as independent private bits.

For each table separately store fixed linear measurements on its marked letters. Factor the input alphabet as a product of fields of prime orders, repeating factors when needed. In each field take $`\lceil n(1-a)q+2n^{3/4}\rceil`$ rows of independent uniform coefficients. Send the vector of measurements in each field, charging the log of each range rounded upward. Bob knows the marked letters already revealed. The number still missing exceeds $`n(1-a)q+n^{3/4}`$ with vanishing probability averaged over tables and masks. Otherwise the chance of a nontrivial kernel on these columns is at most the field size to the power $`-n^{3/4}`$ by a union bound over nonzero vectors. Recover the marked letters when uniquely determined and implement the ideal decoder. The joint expected TV loss from the table approximation and rank failures tends to zero. Both bounds are independent of the input, so one fixed design works at every input. No design index needs to be transmitted.

Under the uniform prior and given $J$, the table is fixed and the state is uniform on a product of affine spaces. The advertised posterior property holds even on tables with deficient rank. The total communication is at most $`(1-a)qL+(B_0-S)_++o(1)`$ per site, as claimed.

## Nonlinear obstruction to a stronger argument

With a general posterior support, fix a supported word $x$. Take the family of differences to other supported words, recording just the sets of differing coordinates. Then $`R_x(A)`$ is the union of all those sets contained in $A$. It need not encode fiber size as a supermodular function. One tempting replacement for (3) would be

```math
D(\mathcal L(M)\Vert\mu_p)\ \ge\ \frac{\mathbb E_{\mu_q}|R_x(A)|}{q}D(q\Vert p) \quad\text{whenever }M\supseteq R_x(A). \qquad (5)
```

This is **false**. Use four positions, the last a center, and differences consisting of the center paired with any one other site. At the all-zero input the support may be the zero word and these three binary pair indicators. The required set is $A$ when it contains the center and at least one leaf, and empty otherwise.

Use $`q=9/10,p=3/5`$. Tilt $`\mu_p`$ by the factors $`81/16,27/32,313/1528`$ when the required set of the sampled mask has size four, three, or at most two respectively. This is a probability law. On each mask with nonempty required set, its mass is at least the corresponding $`\mu_q`$ mass. Therefore it is possible to keep those $A$ exactly, and draw the residual mask law on the remaining events with empty requirement. This couples $`M\supseteq R_x(A)`$. Yet the divergence to $`\mu_p`$ is strictly less than $`(3699/1000)D(q\Vert p)`$, the claimed bound. The exact integer comparison is in the checks.

A weaker sufficient test for the **exact validity** argument replaces the numerator of (5) by

```math
\int_0^q \mathbb E_{\mu_t}|R_x(A)|\,\frac{dt}{t}.
```

Indeed after averaging over $x$ at fixed $j$ this upper bounds $`\mathbb E_{\mu_q}f_j(A)`$ for arbitrary posteriors. Differentiate the multilinear average of $`f_j`$ at density $t$. Each marginal increment is the entropy of the added hidden input letter given all still visible ones, normalized by $L$. It is bounded by the chance that the letter can vary in that fiber. Summing gives at most $`\mathbb E|R_x(A)|/t`$ averaged over $x$. Integration yields the bound. The star does not refute this weaker test. Approximate validity would also require accounting for extremely small conditional atom masses. This note settles neither extension.

## Checks

[Python](i20-coins-regular-erasure.py) enumerates the 307 quasi-uniform supports on four binary sites, checking 17,152 fibers, 67 distinct profiles and 201 rational moment comparisons. For the star it verifies the mass and coupling and compares the two divergences after exponentiating 10,000 times their values in natural units. [Lean](i20-coins-regular-erasure.lean) checks `ErasureArea.increment`, `differential` and `split` using `propext`, `Classical.choice` and `Quot.sound`. The interpolation, entropy and coding arguments are handwritten and await independent verification. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-erasure.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-erasure.lean)
```
