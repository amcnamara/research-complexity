# A positive factor can create rare moments

The [mixed moment test](tilts.md) has a stronger form in which the analyst can remove many positive factors. This matters even for inexpensive boards passing the [three-mean test](mixing.md). We show precisely how a common increase with the count can create enormous raw ratios. Throughout, the observation protocol is [unchanged](tradeoff.md#from-observations-to-a-fixed-cube).

## A stronger necessary condition

On a fixed good cube let $`A_1,A_2`$ be any strictly positive real functions, with multilinear coefficient norms. If $`A_i\ge1`$ and $`\|A_i\|\le e^D`$ then the conclusion of [the concentration bound](tilts.md#statement) applies to $`A_1 f,A_2 g`$ with $L$ replaced by $L+D$. Indeed the proof used only the two strict signs, the unit lower bound on magnitudes and the coefficient norms. Each new norm is at most $`He^D`$. This is an analytic test on the restricted cube. Neither correction need be printable.

For example, one may subtract an arbitrary affine trend from each log magnitude at cost at most twice the sum of the absolute linear coefficients in that trend. Constants disappear from every norm ratio. For a trend with linear coefficients $`\lambda_i`$, multiply by

```math
 A(X)=\prod_{\lambda_i\ge0}(1+(e^{\lambda_i}-1)(1-X_i))
       \prod_{\lambda_i\lt0}(1+(e^{-\lambda_i}-1)X_i).
```

Here $X_i$ is the free membership bit. This has minimum one and equals a constant times $`\exp(-\sum_i \lambda_i X_i)`$. The norm of a factor in the first product is $`2e^{\lambda_i}-1\le e^{2\lambda_i}`$. The second type costs $`e^{-\lambda_i}`$.

Consequently, it is enough to find one good linear-dimensional restriction and **one pair** of corrections with $D=O(L)$ on which the required mixed fourth-to-first norm ratios stay at most $`\exp(O(L))`$. This would imply $`L=\Omega(n^{3/5})`$. The correction may depend on that restriction. A proof of such a correction for arbitrary low-cost parity scores is missing.

## A control that passes the uncorrected tests

Start with the rejecting scores $f,g$ of [the simultaneous construction](mixing.md#the-two-polynomials) at $`j=\lceil\log_2^2 n\rceil`$. They have magnitude at least one and at most $`\exp(O(\log^3 n))`$. We will multiply both by a positive odd integer $W(X)$ with a polynomial-length description, maintaining **all** rejecting signs and the positive means on all claimed layers. The resulting boards have $`\exp(O(\sqrt n))`$ full faces on every placement. For

```math
 d=\lceil\sqrt n\rceil,\qquad \ell=\lceil\log_2 d\rceil,\qquad
 \eta=2^{-\ell},
```

we obtain the simultaneous relative estimate

```math
 W(X)=2^{d+1}(1+\eta)^{|X|}(1+O(n^{-8})),\qquad |X|\le n.    \qquad (1)
```

**Consequence.** Fix any constants $`0\lt\delta\lt1/2`$, $`0\lt\alpha\le\beta`$. On every dimension $`b\ge\delta n`$ restriction with arbitrary fixed ones, and *every* product law with free probabilities in $`[\delta,1-\delta]`$, set

```math
 Y=|W f|^a |W g|^c,\qquad a,c\ge0,\qquad
 \alpha\sqrt n\le a+c\le\beta\sqrt n .
```

Then $`\ln(\|Y\|_4/\|Y\|_1)=\Omega(n)`$. After subtracting $`|X|\ln(1+\eta)`$ from each log magnitude, the same log ratio is at most $`O(\sqrt n\log^3 n)=o(n)`$. This correction has $`D=O(\sqrt n)`$. These are precisely the orders of powers and corrections relevant to testing $`L=\Theta(\sqrt n)`$ on linear-dimensional cubes.

Indeed up to a constant independent of $X$, (1) compares $Y$ within factors $`\exp(\pm O(\sqrt n\log^3 n))`$ to $`\exp(t|X|)`$, where $`t=(a+c)\ln(1+\eta)`$ is bounded below by a positive constant. The ratio of second moment to squared mean of this last quantity factors over the free bits. A bit of bias $p$ contributes

```math
 \frac{1-p+p e^{2t}}{(1-p+p e^t)^2}
 =1+\frac{p(1-p)(e^t-1)^2}{(1-p+p e^t)^2}
 \ge1+\delta(1-\delta)(1-e^{-t})^2 .
```

Take the product, a square root and use the fourth norm at least the second. The sublinear log errors cannot offset the linear gain. After correction the comparison is to the constant one.

Thus neither low activity nor the simultaneous three positive means on rejecting layers prevent exponential raw ratios in every tested direction. The correction exposes this particular example. Its answers still reject **everywhere**. It does not have the parity signs needed in the concentration theorem.

## Printing the common factor

Give each possible subset of size $`0\le k\le8d`$ a list of $`2^d`$ copies. Independently select each copy with probability $`\eta^k`$ and count the selected copies entirely contained in $X$. Denote this unsigned count by $R$. Its expectation is

```math
 \mu_X=2^d\sum_{k=0}^{8d}\binom{|X|}{k}\eta^k .
```

This is at least $`2^d`$. It differs from $`2^d(1+\eta)^{|X|}`$ by relative error exponentially small in $d$. Indeed $`n\eta\le d`$, and for $`k\gt8d`$ each summand inside the sum is at most $`(e d/k)^k\le(e/8)^k`$ by the binomial bound.

Only $`p=2n^2`$-wise independent selections are needed. In the centered moment of order $p$ a singleton index gives zero. A centered Bernoulli variable of mean before centering $r$ has absolute moment at most $r$ at every integer order at least two. For each partition of the positions into at most $p/2$ blocks of equal indices, sum the product of their means over distinct indices. This is at most $`\mu_X^{p/2}`$ by dropping distinctness. There are at most $`p^p`$ partitions, so

```math
 \Pr[|R-\mu_X|\gt n^{-8}\mu_X]\le(p n^8/\sqrt{\mu_X})^p.
```

Summing over at most $`(n+1)(4^n)^n`$ choices of $X$ gives a vanishing bound. Use the [same interpolation scheme](mixing.md#advice-active-terms-and-geometry) with unique padded list and copy names, selecting when the first $`\ell k`$ output bits vanish. Names, the field description and $p$ coefficients have polynomial total length. Fix a successful list for all placements. Then $`W=2R+1`$ satisfies (1). This is a nonuniform construction.

On every claimed layer the common main term in (1) is constant. The original normalized scores $`f/V^4,g/V^4`$ have bounded second moments there by the eight moment estimates in [the simultaneous proof](mixing.md#a-single-sign-table-works-for-all-placements). Hence the mean absolute values of both and their product are bounded by Cauchy–Schwarz. Their signed means tend uniformly to strictly positive constants. Multiplication by $W$ or $`W^2`$, followed by division by the appropriate constant main term or its square, changes these means by $`O(n^{-8})`$. This proves the sign claims on the layers.

Finally, for $`f=2P_++1`$ the new signed word sum is $`(W f-1)/2=P_+ + R + 2R P_+`$, and likewise for $g$. Use separate tagged terms for every listed copy, testing membership and the selection predicate. The cost is at most $`82V^8+R+164R V^8=\exp(O(\sqrt n))`$ active signed units per score. A word needs at most $`8d+8j`$ probes. The [same layout](mixing.md#advice-active-terms-and-geometry) gives both boards, a fixed supplied face on each and normalized magnitudes multiplied by three. The two explicit prints, setup and AND decoder remain polynomial size. The common positive factor can be computed with shared physical gates. Every active pair is charged even when it cancels.
