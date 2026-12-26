# Cost of ignoring the rows without functionality

[Product restriction](product.md) · [Independent threshold proof](threshold.md) · [Functional estimate](moderate.md)

**Additional conclusion under the cited inputs.** With $`\Phi`$ the standard normal distribution function, for every $`k=o(n^{3/5})`$ the mixed cost satisfies

```math
T(n,k)\sim T_F(2n-k,n)
\sim 3\sqrt\pi\,n^{5/2}\Phi\left(\frac{k}{\sqrt{2n}}\right)
      \exp\left(\frac{k^2}{4n}\right). \qquad (15)
```

In particular ignoring the $k$ plain rows is asymptotically optimal throughout the polynomial range. If $`k^2\sim c n\log n`$ with fixed $`c\gt0`$, the exponent of $n$ is $`5/2+c/4+o(1)`$. More generally for every $`k=o(n)`$,

```math
\log T(n,k)=\frac52\log n+\frac{k^2}{4n}
 +O\left(1+\frac{k^{5/2}}{n^{3/2}}\right). \qquad (16)
```

So when $`\sqrt{n\log n}\ll k\ll n`$ the log cost is asymptotic to $`k^2/(4n)`$.

**Status.** The sharper comparison uses [Tripodo, Theorem 3](https://hexagonmath.org/pdf/2611.01187v1#page=1), a preprint input, and [equation (13)](moderate.md) with the pending parent construction. The coefficient $`1/4`$ in the last sentence also follows from the preprint together with the elementary estimates (7) and the functional upper, without (13). No independent verification of those inputs is claimed. The bound $`n^{3/5}`$ is a sufficiency range for this comparison. We have no converse there.

## A small allocation to the plain block

First assume $`n^{1/3}\le k=o(n)`$. Put $`m=2n-k`$ and

```math
L=\log n+k^2/n,\qquad q=\left\lceil B\sqrt{k L}\right\rceil,\qquad p=n-q .
```

Choose $B$ a sufficiently large absolute constant. Then $`q=o(k)`$, so eventually $`2\le q\lt k`$ and $`0\le k-2q=2p-m`$. Theorem 3 gives $`\log T_P(k,q)\ge\alpha(q^2/k+\log q)`$ with an absolute $`\alpha\gt0`$ in precisely this real, full-cube, plain model. The functional upper in the [threshold proof](threshold.md) gives $`\log T_F(m,n)\le D L`$ for an absolute $D$. Take $`\alpha B^2\gt D`$. The plain block then costs at least $`T_F(m,n)`$.

Setting $q$ entire holes to zero in a functional identity can only decrease the minimum cost. Hence $`T_F(m,p)\le T_F(m,n)`$, so (2)–(3) give

```math
T_F(m,p)\le T(n,k)\le T_F(m,n). \qquad (17)
```

The lower bound uses a single product of two normalized signed tests. By finite duality we may take an optimal plain test even if the external lower result was proved by another argument. Every ordinary refinement on the opposite block remains charged as in (1).

## Price of the removed holes

Set $`F(m,s)=\Pr[\mathrm{Bin}(m-1,1/2)\le s-1]`$. For $`s=p,n`$ the exact half-binomial formula from [the parent price](../ge-surplus-cube/price.md) is

```math
C(m,s)=\frac{ms\, 2^{m-2} F(m,s)}{\binom{m-2}{s-1}} .
```

Both tails are at least $`1/2`$. Consequently

```math
\frac{C(m,p)}{C(m,n)}
=\frac pn\frac{F(m,p)}{F(m,n)}
 \prod_{i=0}^{q-1}\frac{n-k+i}{n-1-i}. \qquad (18)
```

The product has log of magnitude $`O(qk/n)`$, since each factor is $`1+O(k/n)`$. The log tail ratio has magnitude $`O(\min(1,q/\sqrt n))`$ by the largest binomial atom. Moreover

```math
\frac{qk}n=O\left(\frac{k^{3/2}\sqrt{\log n}}n+
                   \frac{k^{5/2}}{n^{3/2}}+\frac kn\right).
```

For $`k=o(n^{3/5})`$ this is $`o(1)`$ and $`q=o(\sqrt n)`$. Equation (13) applies to both endpoints of (17). Indeed when $`k\le n^{2/3}`$ we have $`k-2q\le p^{2/3}`$ by the mean value theorem. Thus (18) gives the first equivalence in (15).

If $`k\le n^{1/3}`$ we can use $`T_F(2n,n)\le T(n,k)\le T_F(m,n)`$ directly by adding the missing sources for the lower bound. The two prices are asymptotically equal by (13) and the calculation below. This includes $`k=0`$.

## Asymptotics and the larger sublinear range

By Stirling's formula, expanding the binary entropy about one half at distance $`k/(2(m-2))`$ gives, for $`k=o(n)`$,

```math
\log\frac{2^{m-2}}{\binom{m-2}{n-1}}
=\frac12\log\left(\frac{\pi(m-2)}2\right)
 +\frac{k^2}{2(m-2)}
 +O\left(\frac1n+\frac{k^2}{n^2}+\frac{k^4}{n^3}\right).
```

The odd terms in the entropy expansion vanish and the fourth derivative is bounded on a fixed neighborhood of one half. The prefactor contributes $`O(k^2/n^2)`$ to the error. Replacing the quadratic term by $`k^2/(4n)`$ costs $`O((k+1)k^2/n^2)`$. Also $`F(m,n)=\Phi(k/\sqrt{2n})+o(1)`$ by the central limit theorem along bounded normalized subsequences and concentration when $`k/\sqrt n\to\infty`$. The errors in the log are $`o(1)`$ for $`k=o(n^{3/5})`$. Substitution in the formula for $C$ proves (15).

For (16) it remains to bound the difference between $`\log T(n,k)`$ and $`\log C(m,n)`$. For $`k\le n^{2/3}`$ the preceding sandwich and (13) bound this difference in magnitude by $`O(1+qk/n)`$ in the range using $q$, and by $`O(1)`$ below it when $`k\le n^{1/3}`$. For $`k\gt n^{2/3}`$ use (7) on $p$ holes and (17). The matching lower bound $`m I(m-p,p)`$ is at least $`2 C(m,p)/(p(m-1))`$ since $`I(m-p,p)\ge I(m-p,p-1)`$. The functional upper is $`O(C(m,n))`$ by [the compatible price](../ge-surplus-cube/price.md). This costs an additional $`O(\log n)`$ in the log comparison, absorbed by $`k^{5/2}/n^{3/2}\ge n^{1/6}`$. For $`k\gg\sqrt{n\log n}`$ the same argument without (13) gives the leading exponential rate directly, because $`q=o(k)`$ and $`\log n=o(k^2/n)`$.

Finally $`qk/n=O(1+k^{5/2}/n^{3/2})`$, by separating the cases $`k^2\le n\log n`$ and $`k^2\gt n\log n`$. The entropy errors including $`O(k^3/n^2)`$ obey that same bound. Together these establish (16).
