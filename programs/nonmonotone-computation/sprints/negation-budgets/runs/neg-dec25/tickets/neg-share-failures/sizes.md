# Explicit thresholds and the size of the whole circuit law

These checks address the size quantifiers in [the main result](result.md). There is no need for a limit exchange with the choice of circuit or the support of its mixing law.

## One numerical instantiation of (9)

For every $`n\ge10^{72}`$ the main theorem holds with $`c=10^{-5}`$ and $`c'=1`$. These choices illustrate the inequalities and are deliberately loose.

Set $`r=\lfloor 10^{-5}n^{1/9}\rfloor`$, $`R=2400(r+1)`$, $`L=3`$, $`\rho=1/200`$. Then $`r\ge1000`$, $`t=2r+1\le3r`$, and

```math
m=6(1+R+R^2)\le18(4800r)^2\le 5\cdot10^8 r^2
\le\frac1{20}n^{2/9}.
```

In particular $`8m\le n`$. In [the persistence estimate (4)](persistence.md),

* the first term is at most $`24(5\cdot10^8)^4 10^{-45}\lt 1/200`$,
* the second term is at most $`2\cdot16\cdot2^{1-16}\lt 1/200`$, since both larger sizes exceed 16,
* the third is $`1/200`$,
* and $`u\le2r+69+6\ln r\le3r`$, so the last is at most $`18/2400`$.

Thus $`\delta\lt 1/40`$. If $`a(D)\le n^{7/3}`$, the probability of hitting any expensive label is at most

```math
\frac{\binom m3}{\binom n3}n^{7/3}
\le(m/n)^3 n^{7/3}\le 20^{-3}\lt 1/40.
```

Consequently (9) applies. The counts are integer, so exceeding $r$ means exceeding $`10^{-5} n^{1/9}`$. In particular the inputs on which the circuit is allowed to fail do not determine which cones are counted. We count structural gates in the circuit as drawn.

## Polynomially many DAGs suffice for the matching lower construction

The prescribed model permits any finite input-independent law. The [conjunction construction](weights.md) also works, up to a constant in success, if one charges the **sum** of the sizes of all DAGs in a table and asks for a uniform random table index.

Use $`N=\binom n2`$ and the same $B$ as in the construction. Take $M$ the least power of two at least $`8\cdot864 B(N+1)`$. Sample $M$ independent complete DAGs from the law, retaining repetitions. For any one orientation, the number $Y$ of successful entries has mean $`\mu=Mp`$ with $`p\ge1/(864B)`$. Directly,

```math
\Pr[Y\lt \mu/2]\le 2^{\mu/2}\mathbb E 2^{-Y}
=2^{\mu/2}(1-p/2)^M
\le\exp\big(-(1-\ln 2)\mu/2\big)\le e^{-\mu/8}.
```

Since $`\mu\ge8(N+1)`$, union bounding over $`2^N`$ orientations costs less than one. There exists a **single** table giving success at least $`1/(1728 B)`$ everywhere. Its total gate count is $`O(n^6 B)`$, counting entries separately. Its index uses $`\log_2 M=O(\log n)`$ fair bits. This is nonuniform existence. The index chooses a circuit externally. No claim is made about the special-gate cost of a multiplexer reading the index as additional primary inputs.

All asserted flags in this smaller law are still valid. The mean multiplicity calculation for the stacked example in (10) concerns the original law. The sampling argument here preserves the success guarantee.
