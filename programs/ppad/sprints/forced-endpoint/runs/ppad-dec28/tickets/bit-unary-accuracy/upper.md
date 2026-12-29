# A uniform truncation on all unary prints

Use the [unary forced bit](../../../../../../CONTROL.md) with the [fixed-width names](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/upper.md). For $m$ vertex bits the two explicit maps have total length $`N=2mw`$, with $`w=3+\lceil\log_2(m+1)\rceil`$. For $`0\le\eta\le1/3`$ write

```math
L=\min\{m,\ln(1/\eta)\},\qquad L=m\ \text{at }\eta=0 .
```

One real approximant has pointwise error at most $`\eta`$ on **all** strings relative to a particular Boolean completion. It takes values in $[0,1]$. It uses only literal products on the printed bits, with paid absolute mass at most

```math
\exp\!\big(O(\sqrt{m L}\log(m+1))\big).
\qquad (1)
```

This gives the same upper bound with [arbitrary affine systems](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/face.md) and an uncharged constant. All constants in (1) are uniform in the error. No randomized evaluation or helpers are used.

## Two counts suffice

Decode invalid records separately as zero. Set $`u=S(0), v=S(u), z=S(v)`$. For $c$ the first bit write

```math
I=[P(v)=u],\qquad J=[P(z)=v],\qquad
F=c(u)+I(c(v)-c(u))+IJ(c(u\oplus v)-c(v)).
```

This is the [three-step formula](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md). If $I=0$ then $u$ is a sink on source-valid inputs. If $I=1$ and $J=0$ then $v$ is a sink. When both tests pass, $u,v$ are distinct internal vertices since $`P(u)=0,P(v)=u\ne0`$. Unary outputs are constants, copies or complemented copies. The two sets of mutual heads and mutual tails are each closed under threefold XOR as fixed sets of affine compositions. Thus combining the tails $`0,u,v`$ makes $`u\oplus v`$ a nonzero tail. It cannot be a head, since combining it with the heads $u,v$ would make zero a head. These endpoints give the required bit on the promise. The expression $F$ is Boolean everywhere.

Each test $I,J$ checks whether a count $k$ of coordinate disagreements is zero. Computing one summand of either count follows a bounded number of unary record addresses, even with adaptive reads. A transcript of complete record values is a literal product or inconsistent, and the number of transcripts is $`2^{O(w)}=m^{O(1)}`$ for $`m\ge2`$. This also applies to each colour in the formula. Paid absolute mass is subadditive and submultiplicative, because products of cubes stay cubes or vanish. Each of these counts and colours therefore costs at most a fixed polynomial in $m$.

## A polynomial for the count

For $`\eta\gt0`$ take $`l=\lceil\ln(10/\eta)\rceil`$. When $`l\ge m`$ or $`\eta=0`$ use the exact product of the $m$ agreement tests. This costs $`m^{O(m)}`$, within (1) since then $`L=\Omega(m)`$ for large $m$. Otherwise put

```math
\begin{aligned}
B(k)&=\prod_{i=1}^{l}(1-k/i),\\[0pt]
Q_a(k)&=\frac{T_{d_a}(1+(a-k)/m)}{T_{d_a}(1+a/m)},\qquad
 d_a=\lceil6l\sqrt{m/a}\rceil,\\[0pt]
A(k)&=B(k)\prod_{a=l,2l,4l,\ldots,\ a\le m} Q_a(k).
\end{aligned}
```

The Chebyshev polynomial $T_d$ satisfies $`T_d(\cos t)=\cos(dt)`$ and $`T_d(\cosh t)=\cosh(dt)`$ by the same recurrence. Each filter has magnitude at most one for $`0\le k\le m`$, by monotonicity above one and the cosine bound below. When $`k\ge a`$ its numerator has magnitude at most one and its denominator is at least $`e^{6l}/2`$. Indeed $`\cosh x\le1+x^2`$ on $[0,1]$ by its series, so $`\mathop{\mathrm{arcosh}}\nolimits(1+a/m)\ge\sqrt{a/m}`$. This gives $`|Q_a(k)|\le e^{-5l}`$ there.

At zero $A$ is one. It vanishes at the first $l$ positive integers. At integers $`l\lt k\le m`$, put $`j=\lfloor\log_2(k/l)\rfloor`$. At least $`j+1`$ filters give the stronger bound. Since $`|B(k)|=\binom{k-1}{l}\le(ek/l)^l`$,

```math
|A(k)|\le\exp\big(l(1+(j+1)\ln 2-5(j+1))\big)
\le e^{-l}\le\eta/10 .
```

The total degree $`l+\sum_a d_a`$ is $`O(\sqrt{ml})`$ by geometric summation. To charge coefficients, each argument of $T_d$ and each linear factor of $B$ has mass at most $`H=m^{O(1)}\ge1`$. The recurrence $`T_{d+1}=2xT_d-T_{d-1}`$ gives mass at most $`(2H+1)^d`$ by induction. Denominators are at least one. This proves the required mass bound for either truncated test.

## One completion, both sides

With $`\delta=\eta/10`$, replacing $I,J$ by the approximating tests changes their product by at most $`(2+\delta)\delta`$. The two colour differences in $F$ have magnitude at most one. The substitute $G$ therefore differs from $F$ by at most $`(3+\delta)\delta\le\eta/2`$. Use $`(G+\eta/2)/(1+\eta)`$ for the range guarantee. Its error remains at most $`\eta`$, and its mass obeys (1). We can also leave the substitute unchanged if only promised values are charged.

The small-error order for the degree of OR is classical. Compare [Buhrman, Cleve, de Wolf and Zalka, Theorem 1 and polynomial consequences](https://arxiv.org/pdf/cs/9904019#page=1) and [de Wolf, v1 Theorem 1](https://arxiv.org/pdf/0802.1816v1#page=2). The direct calculation here includes the charge for all print transcripts and for absolute coefficients after substitution.
