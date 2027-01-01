# Positive rank-three matrices with nearly linear growth on squaring

Take $`M=2^n`$ consecutive integers from zero and split them into equal parts in any order. For $i$ in the first part and $j$ in the second set

```math
 A_{ij}=2M^2(i-j)^2-1,\qquad r=r_+(A).
```

**Consequence.** Except for a fraction $`2^{-\Omega(M)}`$ of the balanced cuts, these positive square integer matrices satisfy

```math
 \mathrm{rank}(A)=3,\qquad
 r=\Theta\left(\sqrt{M/n}\right),\qquad
 r\le r_+(A^{\otimes2})\le O\left(\sqrt{Mn}\right)=O(r\log r). \qquad (45)
```

In particular $`r_+(A^{\otimes2})/r^2=O((\log r)/r)`$. Each entry is below $`2M^4`$, polynomial in the side length. The shift is prescribed independently of the coloring. This is a statement about growing nonnegative rank at fixed ordinary rank. It does not give a bound below $`3r`$ on the square.

The run's [parabola calculation](https://github.com/amcnamara/research-complexity/blob/2c97e9081444a2b8d20db1fb2552dd55402dad00/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-parabola.md) already compares the one-copy widths. Its positions have spacing two. The [prescribed-scale report](https://github.com/amcnamara/research-complexity/blob/a1175091f0043dcb1361d3e95f821fb2dea54787/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-margins.md#the-cost-of-insisting-on-a-larger-shift) gives the unequal addresses and maximum-volume count used here. We include the specialization to check the two neighboring shifts needed on precisely these lists.

## One fixed scale

Write $`Q(i,j)=(i-j)^2`$, $`e=1/(2M^2)`$. The matrices $A$ and $`Q-eJ`$ differ by a positive scalar. Each side has three distinct positions for $`n\ge3`$. The evaluation matrices for $`1,i,i^2`$ and $`1,j,j^2`$ have rank three. The coefficient matrix between them has antidiagonal $`(1,-2,1)`$ and the only other nonzero entry $`-e`$ at the constant pair. Thus the ordinary rank is three.

For the upper bound at $`2e=4^{-n}`$, transport the coloring to the bits by [(42)](line.md). Give the last address $`\lfloor\log_2 n\rfloor`$ bits and divide the rest nearly equally. Its length $c$ as an alphabet satisfies $`n/2\lt c\le n`$, while the first two alphabet sizes $a,b$ are at most $`\sqrt{2M/c}`$. Use the [six lists](../tp-check-threshold/review.md#six-lists-for-three-addresses) with the actual Hamming costs per address. The first list has $a$ indices, the next two have $b$ each, and the last three have $c$ each. Only the last alphabet is used for the reverse fold, so the shift is $`4^{-c}`$. The hybrid evaluation uses one first address and one second address and requires no equality of alphabet sizes. Add one nonnegative constant to reach $`4^{-n}`$. By (43),

```math
 r_+(Q-2eJ)\le a+2b+3c+1+4n=O(\sqrt{M/n}).
```

Adding $`eJ`$ gives the same upper order at $e$.

For the lower bound suppose $`Q-eJ`$ has a list of length $s$, normalized to row vectors $`u_i\in[0,1]^s`$ and column vectors $`v_j\in[0,M^2]^s`$. Divide each nonzero row function by its maximum, multiplying its partner by that maximum. The bound on each partner follows by domination, and unused products can be zero. The linear forms for the rejecting positions,

```math
 u\cdot v_j-(p^2-2pj+j^2-e)
```

on $`(u,1,p,p^2)`$ have a basis of $`t\le s+3`$ members of maximum volume in their span. Each form is a linear combination with coefficients of absolute value at most one by replacing a basis element. Record the $t$ indices and round each corresponding $`v_j`$ down on a mesh of $`e/(4st)`$.

A position $p$ belongs to the first part exactly when there is a $`u\in[0,1]^s`$ making all the recorded forms at most $`e/(4t)`$ in absolute value. Genuine rows meet this by rounding. Such a witness makes the true basis forms at most $`e/(2t)`$ in absolute value, hence all the true forms at most $`e/2`$. For $p$ in the second part its own form is at least $e$. The record therefore determines the cut. For $`s\le M`$ it costs $`O(s^2 n)`$ bits since $`M^2(4st)/e`$ is polynomial in $M$. Padding to $`s=\lfloor c_0\sqrt{M/n}\rfloor`$ with sufficiently small absolute $`c_0\gt0`$ leaves at most $`2^{M/2}`$ records for large $n$. There are at least $`2^M/(M+1)`$ balanced cuts. This proves the claimed exceptional fraction.

## Squaring this same matrix

Use the [common-shift identity (9)](routing.md#what-the-six-lists-pay) for $Q$, with the same $e$ for both copies of the output. The unshifted table costs at most $`2n`$ by (42). Hence

```math
 r_+(A^{\otimes2})
 =r_+\big((Q-eJ)^{\otimes2}\big)
 \le 4n\, r_+(Q-2eJ)+1.
```

Each of the two mixed terms is fully charged. A positive slice gives the lower bound $r$. Since $`\log r=\Theta(n)`$ on the counted cuts this proves (45). No change of the matrix or optimization over positive shifts is required for that conclusion.

For the smaller shift $`e=4^{-L}/2`$, $`L=2^{\lceil n/3\rceil}`$, the same argument uses three balanced addresses padded to $L$ and the unrestricted one-copy lower count transported by (43). It gives $`r=\Theta(M^{1/3})`$ and again $`r_+(A^{\otimes2})=O(r\log r)`$ for $`A=2\cdot4^L Q-J`$ on almost all balanced cuts. Its entries have greater bit length. The first remaining question is whether the logarithm can be avoided uniformly at some common positive shift, as required by (40).
