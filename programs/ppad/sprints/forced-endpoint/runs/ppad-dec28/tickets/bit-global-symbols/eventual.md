# Eventual exact equality for bounded ordinary density

**Theorem.** Fix $n\ge3$. Assume the normalized ordinary covering numbers $`c_j=C_n(j)/\rho^j`$, $`\rho=n/(n-1)`$, have finite limit $c$. This holds for $n=3$ by the [graph construction](limit.md#ternary-specialization-and-proof-status). Then there is $`k_0(n)`$ such that for every $`k\ge k_0(n)`$, every $p\ge0$, and $r=k+p$, the [adaptive cost](adaptive.md#the-finite-game-at-any-length) satisfies

```math
A_n(r,p)=C_n(k).
```

Thus for three symbols only finitely many residual lengths could show any improvement, even by a single candidate. This proof gives no explicit cutoff. Its hypothesis for other alphabets is separate from the [unconditional limiting comparison](limit.md).

## Setting up a stronger contradiction

Put $`\alpha=\log n/\log\rho`$, $`\gamma=1/\rho`$, and $`E=c^{-\alpha}\gt0`$. For a list of $m$ words in any dimension use $`s=|X(P)|`$, the number of [whole boxes it covers](capacity.md#a-necessary-covering-by-lists), and write $`e=s/m^\alpha`$. We use two facts proved in the [limit argument](limit.md#how-efficiently-can-a-list-cover-whole-boxes):

* $`s\le m^\alpha`$, with $`e\le E+o(1)`$ uniformly over dimensions as $m$ tends to infinity.
* For lists on $k$ positions, $`s\le n^k m/C_n(k)`$ by random replacement in an optimal ordinary cover. This also holds if the number of varying positions is **at most** $k$. Delete the constant positions, then append constant positions to reach dimension $k$, preserving $s$ at each step.

Suppose along some sequence $`k\to\infty`$ the following stronger bound fails for $`1\le m\lt C_n(k)`$:

```math
s\le \frac{n^k}{C_n(k)}m.
```

Choose a counterexample of least $m$ for each such $k$. Strip the constant positions. There are $`d\ge k+1`$ remaining. The power bound gives $`m^{\alpha-1}\gt n^k/C_n(k)\ge\rho^{k(\alpha-1)}/c`$, so $m$ grows. Also

```math
E+o(1)\ge e\gt c_k^{-\alpha}\left(\frac{C_n(k)}m\right)^{\alpha-1}\ge E.
```

In particular $`m/C_n(k)\to1`$ and $`e\to E`$.

For any position let $h$ be the largest digit count and $b$ the second largest. Write $a=m-h$, so $`b\ge a/(n-1)`$. In the [section inequality](capacity.md#counting-in-any-dimension) use the power bound for the $n-1$ small sections and minimality of $m$ for the last. This gives

```math
\frac{n^k}{C_n(k)}m\lt s\le(n-1)a^\alpha+\frac{n^k}{C_n(k)}(m-b).
```

Hence $`(a/m)^{\alpha-1}\gt E/(n-1)^2`$. This excludes almost constant positions. It is why we used the stronger linear bound.

## One step preserving all other positions

Consider any list with no constant positions, $`e\ge E`$, $m$ large, and $`x=(m-h)/m\ge\epsilon`$ at **every** position. Here $`\epsilon\gt0`$ is fixed, small enough to include the preceding lists and smaller than $`(1-1/(n-1))/2`$. The estimates below are uniform in all such lists.

First every digit frequency in every position is $`1/n+o(1)`$. Indeed, splitting in any position leaves at least $`\epsilon m`$ rows on each deletion, so the same section bound gives

```math
E\le e\le(E+o(1))\Phi_\alpha(x),
\qquad \Phi_\alpha(x)=(n-1)x^\alpha+(1-x/(n-1))^\alpha.
```

This strictly convex function is strictly below one on $`(0,\gamma)`$ and equals one at $`\gamma`$. Thus $`x=\gamma-o(1)`$ uniformly, which bounds all frequencies by summing them. Every deletion now retains $`(\gamma+o(1))m`$ rows. Each other position has at most $`(1/n+o(1))m`$ occurrences of any digit even before deleting rows. Hence its new maximum frequency is at most $`1/(n-1)+o(1)\lt1-\epsilon`$. All other positions remain varying. This uses $n\ge3$.

Choose a position having the smallest fraction $f$ of witnesses on full lines. Among the $n$ lists obtained by dropping one digit's rows and projecting off this position, choose the one of greatest efficiency $e'$. Use $`\Delta=\gamma-x`$ for this position. There is a constant $K$ depending only on $n$ and $`\epsilon`$ such that

```math
0\le\Delta+(1-f)\le K\log(e'/e).
```

Indeed, $`e\le e'\Phi_\alpha(x)`$, and the chord from $`\epsilon`$ to $`\gamma`$ gives $`1-\Phi_\alpha(x)\ge b_n\Delta`$ for some $`b_n\gt0`$. Thus $`\Delta\le\log(e'/e)/b_n`$. Every deletion retains at most $`(\gamma+(n-1)\Delta)m`$ rows. The [full-line count](fibres.md#the-count-with-a-strict-shortfall) over all digits gives

```math
1+(n-2)(1-f)\le\frac{e'}e n(\gamma+(n-1)\Delta)^\alpha.
```

Take logarithms. Use $`\log(1+(n-2)t)\ge t\log(n-1)`$ on $`[0,1]`$ and $`n\gamma^\alpha=1`$. This proves the bound. In particular $`e'\ge e`$.

## Iteration

Start with a least counterexample, indexed by step zero. Repeat the preceding step $`T=\lfloor k/2\rfloor`$ times. Each step is available. Indeed, fix any $`\tau`$ with $`\gamma^2\lt\tau\lt\gamma`$. For all sufficiently large list sizes the estimates ensure at least a fraction $`\tau`$ survives. Even $`\tau^T m_0`$ tends to infinity, since $`m_0\sim c\rho^k`$. The lower efficiency bound and the exclusion of almost constant positions pass to the child.

Telescoping gives

```math
\sum_{i=0}^{T-1}(\Delta_i+1-f_i)\le K\log(e_T/e_0)=o(1),
```

since both efficiencies approach $E$. Also $`m_{i+1}\le m_i(\gamma+(n-1)\Delta_i)`$. Bounding the product of the correction factors by the exponential of their summed deviations gives, uniformly over these steps,

```math
m_i\le(1+o(1))c\rho^{k-i},\qquad
s_i=e_i m_i^\alpha\le(1+o(1))n^{k-i}.
```

But $`d_i=d_0-i\ge k+1-i`$ positions remain. The conditional entropy inequality applied to the least full position gives

```math
1-f_i\ge 1-\frac{\log_n s_i}{d_i}
\ge \frac{1-o(1)}{k+1-i}.
```

The sum over even the first half of the steps stays bounded away from zero, a contradiction. This proves the stronger bound for all sufficiently large $k$. It precludes $`s\ge n^k`$ for a short list, so the [fixed-witness necessity](Boxes.lean) and the local upper bound give the theorem.

The iteration and limit estimates are hand arguments. They do not assume numerical values of any ordinary covering numbers. The convergence of the efficiencies used in the telescoping step needs $`E\gt0`$. No result about the time cost of using a printed input follows.
