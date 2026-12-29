# How much repetition is enough?

The same estimates interpolate between the two lines of [the main result](cuts.md). In particular allowing just **two children per parent** can change the leading term.

Use the same $n$ parents and $n$ children and the same residual cap. Let $1\le D\le n$ bound the number of times any parent can be used, and let $h$ be any polynomial role budget per direction. Put $H=h+1$ and

```math
\lambda=\max_{1\le d\le D}\max\left\{0,\log_2(n/d)-\frac{\log_2 H}{d}\right\},
\qquad d\text{ integral}.
```

Then the minimum common message on all these inputs, up to additive $O(n)$, is

```math
b=n\lambda+O(n).
\qquad (6)
```

The upper bound leaves one genuine survivor on every table. The lower bound allows arbitrary matching designs and independent randomness with fixed positive success on the law below. It still holds if only the number of unmatched names is constrained.

**Upper bound.** Apply the subset buckets in [the production proof](production.md#repeated-parents). For a parent with $d\gt0$ children the quotient field costs at most

```math
2+\max\left\{0,\log_2\binom nd-\log_2 H\right\}
\le 2+d(\lambda+\log_2 e).
```

Here $e$ is the base of natural logarithms. Charge the unary degree list as before, sum the bounds using total degree $n$, and send any needed local bits. There is no log overhead per variable-length field. The degrees determine all field boundaries.

**Lower bound.** When $\lambda=0$ the nonnegative lower bound suffices. Otherwise choose a maximizing integer $d$. The derivative in the positive range, after multiplying the objective by $\ln 2$, is $(\ln H-d)/d^2$. Thus one may choose $d\le\max(1,\lceil\ln H\rceil)$, which is $O(\log(n+1))$ here. Use $q=\lceil n/d\rceil$ active parents with $d$ children each except for a possible smaller final group. Take their uniform fixed-degree law. In [the class size estimate](cuts.md#counting-the-remaining-tables) replace the maximum active degree by $d$. The total number of tables is at least $n!/d^n$. For success probability at least $\delta\gt0$,

```math
b\ge \log_2(n!)-n\log_2 d-(q-1)\log_2(4H)-dL\log_2 L+\log_2\delta .
```

Here $L=\lceil\log_{3/2}(2R)\rceil$. Since $q-1\le n/d$ and $dL\log_2 L=O(n)$, the right side is at least $n\lambda-O(n)$ for fixed $\delta$. This proves (6).

**Consequences.** If $D$ is fixed and $h=\lceil n^\alpha\rceil$ for fixed $\alpha\ge0$, the coefficient of $n\log_2 n$ is $\max(0,1-\alpha/D)$ up to additive $O(n)$ bits in the message. At $h=n$ the permutation case has a direct zero-address-message construction. For $D=2$ the necessary and sufficient price is already $\tfrac12 n\log_2 n+O(n)$. More generally for fixed $D$, $O(n)$ bits suffice exactly when $h+1=\Omega(n^D)$ as a lower requirement on the available budget. Necessity follows by taking $d=D$, and sufficiency follows from (6). For growing $D$ at least $\lceil\ln H\rceil$, the maximizing degree is of order $1+\ln H$, explaining the iterated logarithm in (1).

These are information costs with full work allowed in the scan. The [physical price](production.md#physical-prices) already has a linear-in-print implementation without local role queries for every $D$.
