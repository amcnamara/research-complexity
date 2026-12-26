# The forced mass has the largest possible order

For a real function $F$ on $N$ bits write $`M_\rho(F)`$ for the minimum of $`\sum_C |a_C|`$ subject to

```math
\left\|F-\sum_C a_C\mathbf1_C\right\|_\infty\le\rho .
```

Here $C$ ranges over coordinate subcubes. A term may fix arbitrary bits to either sign and leave all other bits free. This includes the empty conjunction for the constant one. Coefficients are unrestricted reals. If one omits the empty conjunction, it costs at most two terms to replace it. There are finitely many subcubes and singleton cubes suffice for exact representation.

**Theorem.** Under the [six observations](profile.md#relaxing-the-observations) with $`\epsilon\le1/256`$, every alternative one-NOT law, of any size, has

```math
M_{\gamma/16}(G)\ \ge\ \tfrac{1}{32}\binom{N-1}{\lfloor(N-1)/2\rfloor}.
\qquad (4)
```

Even the six layer means of its acceptance profile suffice. The proof allows errors at most $`\gamma/16`$ in the **layer means alone** of the subcube approximation. In fact any error $`\rho\le1/48`$ there suffices. Conversely every increasing function to $`[0,1]`$ has exact mass at most $`\binom N{\lfloor N/2\rfloor}`$. Thus the order in (4) is $`\Theta(2^N/\sqrt N)`$, including for $`\gamma`$ of order $`\log_2 N/N`$.

## A short test at the requested accuracy

For exact profile preservation there is an elementary way to see the exponential rate. Use the alternating sum over the whole cube. Its absolute value on a subcube is zero unless that subcube is a singleton, when it is one. By Pascal's rule the signed sum on $`H_j`$ is $`(-1)^j\binom{N-1}{j-1}`$. The three thresholds in (2) have the same parity, so their contributions all add in absolute value, giving order $`2^N/\sqrt N`$. Error $`\rho`$ costs at most $`2^N\rho`$, negligible at the requested scale. This already beats any exponent less than one. The following test also works at constant error.

## Concentrating the test near a drop

Put $`n=N-1`$, $`B=\binom n{\lfloor n/2\rfloor}`$ and retain $`m=\lceil N/2\rceil`$. We want a test of the average first differences supported mostly near $m$, whose cost on **every** subcube is at most one. Use $`L=2N+1`$, $`q=6L`$ and $`\zeta=\exp(2\pi i/q)`$. Define for integer $h$

```math
s_h=\left|\frac1L\sum_{a=0}^{L-1}\zeta^{ah}\right|^2,
\qquad
u_j=(-1)^{j-m}s_{j-m}.
```

We have $`0\le s_h\le1`$, $`s_0=1`$ and $`\sum_{j=0}^n |u_j|\le6`$. Indeed summing the expanded square over all $q$ residues leaves only the $L$ diagonal terms, giving $`q/L=6`$. The indices used are distinct modulo $q$.

For any function $F$ define a linear test

```math
D(F)=\sum_{j=0}^n \binom n j u_j(\bar F_{j+1}-\bar F_j).
\qquad (5)
```

It is also the average, over a uniformly chosen coordinate, of the sum over all other words $z$ of $`u_{|z|}`$ times the change of $F$ when that coordinate goes from zero to one. Indeed a random coordinate and uniform $j$-subset of the others give uniform endpoints on levels $`j,j+1`$.

On a subcube indicator this change is zero for a free coordinate. For a fixed coordinate it is a sign times the indicator of a subcube of the remaining bits. If that subcube has $a$ fixed ones and $b$ free bits, its sum of $`u_{|z|}`$ is the average over independent uniform $`A,C`$ in $`\{0,\ldots,L-1\}`$ of

```math
(-\zeta^{A-C})^{a-m}(1-\zeta^{A-C})^b.
```

This follows by expanding the square and summing independently over the free bits. The angle of $`\zeta^{A-C}`$ has absolute value less than $`\pi/3`$, so its distance from one is at most one. Thus $`|D(\mathbf1_C)|\le1`$ for every subcube. Also $`|D(F)-D(G)|\le12\rho B`$ whenever their layer means differ by at most $`\rho`$. The factor two comes from taking a difference of two errors.

At the three drop indices in (3) the signs of $u$ are positive or zero. At $m$ the multiplier is one. The total possible negative contribution outside the three indices is at most $`6\epsilon B`$. Since $`N\ge64`$, $`\binom n m/B\ge16/17`$ by comparing adjacent coefficients. Thus for any approximation $F$ as above,

```math
\begin{aligned}
D(F)/B
&\ge \tfrac{16}{17}d-8\epsilon-12\rho\\[0pt]
&\ge \tfrac{16}{51}-\tfrac1{32}-\tfrac14
\ \gt\ \tfrac1{32}.
\end{aligned}
```

Linearity and the subcube bound give (4). This is a dual certificate independent of the guard circuits, the approximation coefficients and the alternative law.

## Upper bound for all mean guards

First let $F$ be an increasing bit. Query bits in a uniformly random order fixed before reading the word, stopping as soon as the restricted function is constant. The accepting leaves give an exact disjoint subcube sum. For $F$ nonconstant, the expected number of accepting leaves is a linear function of its layer means. Indeed, after $i$ queries a prefix of weight $w$ gives a new accepting leaf on querying a one exactly when the least completion goes from zero output to one. The difference of those two Boolean outputs is the indicator. The next bit being zero cannot raise the least completion. Averaging the order, the two least completions are uniform on levels $`w,w+1`$. Even if the tree would have already stopped, the difference is then zero. Thus the expected count is

```math
\sum_{i=0}^{N-1}\sum_{w=0}^i\binom i w\Delta\bar F_w
=\sum_{w=0}^{N-1}\binom N{w+1}\Delta\bar F_w
\le\binom N{\lfloor N/2\rfloor}.
```

Use an order no worse than the mean. Constants obey the same bound. An increasing function to $`[0,1]`$ is a finite mixture of increasing bits by taking its successive level sets, including the zero function for any unused weight. Combining the exact sums proves the stated upper bound with nonnegative coefficients.
