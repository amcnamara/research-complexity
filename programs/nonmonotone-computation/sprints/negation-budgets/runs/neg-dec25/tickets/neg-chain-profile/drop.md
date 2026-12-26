# Two adjacent layer observations

At the requested small error, the following test needs just one downward change. Retain $`m=\lceil N/2\rceil`$, $`n=N-1`$ and $`B=\binom n{\lfloor n/2\rfloor}`$. Write

```math
a_N=\bar P_m-\bar P_{m+1},\qquad
b_N=\binom n m/B\longrightarrow1 .
```

Here $`\bar P`$ is the acceptance profile averaged on each weight. For any one-NOT law and $`\rho\ge0`$ we have

```math
M_\rho(G)\ge B\left((b_N+1/2)a_N-1/2\right)-2^{n+1}\rho. \qquad (6)
```

In particular if $`\liminf a_N\gt1/3`$ and $`\rho=o(1/\sqrt N)`$ the necessary mass has the largest possible order $`\Theta(2^N/\sqrt N)`$. For the [three-draw law](profile.md) at $`\gamma=\Theta(\log_2 N/N)`$ these observations are $1$ and $`(1+\gamma)/2`$. They can each change by any fixed error less than $`1/12`$ and the result still holds. No conditions at all on other words are needed for (6).

One observed layer mean cannot do this on the same target. If it is a no layer with prescribed acceptance $`v\le d`$, use $v$ mass of constant one and the rest majority. If it is a yes layer with $`v\ge1-d`$, use $`1-v`$ mass of constant zero and the rest majority. This keeps at least the promised advantage with zero guard. One can achieve the exact minimum advantage by mixing both constants with majority, prescribing acceptance $d$ on the unobserved no side or $`1-d`$ on the unobserved yes side.

## Proof by a cube root of unity

Use [the average first difference (5)](mass.md#concentrating-the-test-near-a-drop) with

```math
u_j=\cos(2\pi(j-m)/3)
=\begin{cases}1&j\equiv m\pmod3,\\[0pt]-1/2&\text{otherwise}.\end{cases}
```

For $`\omega=\exp(2\pi i/3)`$ each remaining subcube with $r$ fixed ones and $s$ free bits gives the real part of $`\omega^{r-m}(1+\omega)^s`$. Its modulus is at most one since $`|1+\omega|=1`$. Thus the test still costs at most one per original conjunction of any width or sign. A layer error at most $`\rho`$ changes the test by at most $`2\rho\sum_j\binom n j=2^{n+1}\rho`$.

We have $`\Delta\bar G_m\ge a_N`$ from the monotonicity of $`G+P`$. All other increments are nonnegative with sum at most $`1-\Delta\bar G_m`$. Their worst contribution is bounded below by $`-B(1-\Delta\bar G_m)/2`$. This proves (6). The subcube sums can also be checked without complex numbers. Twice the weights repeat $`2,-1,-1`$. Summing two consecutive entries gives the negative of the entry two positions ahead, so each free position just shifts and negates that sequence.

## Equality at one third

If $`\liminf a_N\ge1/3`$ and $`\rho=o(1/\sqrt N)`$ then

```math
\lim_{N\to\infty}N^{-1}\log_2 M_\rho(G)=1. \qquad (7)
```

Fix an arbitrarily small constant $`h\gt0`$. In the same test average the phase $`2\pi/3+t`$ for $t$ uniform in $`[-h,h]`$. Each term now costs at most $`(1+h)^n`$, by the triangle inequality and $`|\exp(it)-1|\le|t|`$. The new weights are

```math
u_j=\cos(2\pi(j-m)/3)\,\frac{\sin(h(j-m))}{h(j-m)}
```

with value one at $m$. Every other weight is at least $`-c_h`$ for some $`c_h\lt1/2`$ independent of $N$. Indeed if the cosine is one, the second factor can only be negative for absolute argument at least $`\pi`$ and is then at least $`-1/\pi`$. Otherwise the cosine is $`-1/2`$ and the supremum of $`\sin z/z`$ on $`|z|\ge h`$ is strictly less than one, by continuity, strict inequality and decay.

The previous estimate therefore gives

```math
(1+h)^n M_\rho(G)/B
\ge (b_N+c_h)a_N-c_h-o(1).
```

The right side has positive lower limit at least $`(1-2c_h)/3`$. Taking $N$ large for each fixed $h$ gives lower exponential rate at least $`1-\log_2(1+h)`$. Let $h$ decrease to zero. The singleton upper bound suffices for the other direction.

[The redesign](redesign.md) shows that the strict inequality in the order bound and the weak inequality in the exponent bound are both sharp for a single central decline.
