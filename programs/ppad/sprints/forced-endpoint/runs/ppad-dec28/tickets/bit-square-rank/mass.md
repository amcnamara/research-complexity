# How many differences need complicated blocks?

This is a necessary condition on **arbitrary** opposite block witnesses over four elements on the [constructed square banks](offsets.md). There is no certificate or symmetry assumption here. On the full reached diagonal set at $`k\ge r/4`$, suppose a block filling has rank divided by block size $`D=2^{o(r)}`$. Then for $`2^{k-o(r)}`$ different XOR differences in the middle half of the distance range, its **block ranks** along that difference require exponential coefficient mass even in a sum of arbitrary fixed-degree binary phases. This holds also for a small error measured only on pairs of reached diagonals. The statement is conditional on that cheap filling existing.

## A count independent of the field

Let $R$ have identity diagonal blocks of size $b$ on $K$ labels, with $`D=\mathrm{rank}(R)/b`$. Put $`m_{xy}=\mathrm{rank}(R(x,y))/b`$. Then

```math
\sum_{x\ne y}m_{xy}\ge K^2/(4D)-D .
\qquad (18)
```

Indeed for any subset $U$,

```math
|U|\le D+\sum_{x\ne y\in U}m_{xy},
```

by subtracting the off-diagonal blocks individually on the principal restriction to $U$. If $`D\le K/2`$, take $U$ by retaining each label independently with probability $`2D/K`$. Expectation gives even $`K^2/(4D)`$ on the right of (18). Otherwise (18) is automatic. Restricting first to any set of rows and the corresponding columns gives the same statement there with the original upper bound $D$. For example, at most $`4D(T+1)`$ rows can have off-diagonal mass below $T$, by applying the stronger estimate when the subset has at least $`2D`$ rows.

Use the full diagonal set $`X_0`$ from [the three-list test](offsets.md#three-sets-of-answers-at-a-fixed-difference). For a difference $z$ write $`S_z=\{x:x,x\oplus z\in X_0\}`$, $`m_z(x)=m_{x,x\oplus z}`$ there and

```math
\mu_z=2^{-k}\sum_{x\in S_z}m_z(x).
```

When $`D=2^{o(r)}`$ and $`K=2^{k-o(r)}`$, (18) gives total off-diagonal mass $`2^{2k-o(r)}`$. Differences of weight outside $`[k/4,3k/4]`$ can contribute at most $`2^{(1+H_2(1/4))k+1}`$, where $`H_2`$ is binary entropy. Thus on $`2^{k-o(r)}`$ middle differences $`\mu_z\ge 2^{-o(r)}`$. For precision, write $W$ for the sum of $`\mu_z`$ on the middle differences. At least $`W/2`$ of them have $`\mu_z\ge W/2^{k+1}`$, since every value is at most one.

## A price for any expansion on one such difference

Write $`p=3^{-s}`$ and $`A_z(x)=[Q(x,x\oplus z)=0]`$. Take any complex coefficients and binary polynomials of degree at most $d$, with

```math
f(x)=\sum_i c_i(-1)^{P_i(x)},\qquad
  2^{-k}\sum_{x\in S_z}|f(x)-m_z(x)|\le p\mu_z/2 .
```

There is **no** approximation requirement outside $`S_z`$. For the opposite test, the exact rank profile obeys $`m_z A_z=0`$ on this domain. It follows that

```math
\frac{p\mu_z}{2}\le
\left|\mathbb E_x [x\in S_z]\,(A_z(x)-p) f(x)\right|
\le \exp\left(-\frac{k}{256\cdot4^d}\right)\sum_i|c_i| .
\qquad (19)
```

For the last step expand the two diagonal indicators and the centered third indicator by ternary characters. Every surviving frequency has nonzero third component, and the sum of the absolute coefficients is at most one. For each such frequency there is a mixed minor of order at least $`k/32`$. Apply [the correlation bound (8)](bias.md). For the support test replace $p$ on the left and in the error tolerance by $`1-p`$, since $`m_z A_z=m_z`$ instead. The same single-difference estimate applies without a lower bound on $`\mu_z`$.

In the opposite case at the differences counted above, for each fixed $d$ the coefficient sum must be $`2^{\Omega(r)}`$. For a binary scalar this applies to the zero-one entry itself. For blocks the normalized rank is unchanged by any invertible local basis changes. Even the support indicator can be used in place of the rank fraction, since it is pointwise larger and still vanishes at all prescribed zeros.

This proves a requirement on many actual restrictions of any proposed small filling. The cost in (19) is a sum of absolute complex coefficients. A small number of shared binary gates need not have a small expansion in that dictionary. Even the proof of the much stronger [complex rank bound](scaling.md) uses a change of field not justified for the four-element block rank.
