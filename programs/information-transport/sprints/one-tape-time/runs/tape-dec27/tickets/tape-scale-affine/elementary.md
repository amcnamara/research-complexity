# An elementary version suffices for the proposed bill

Here is a way to check the [fixed-length conclusion](movement.md) about $`N^{2\mu-\epsilon}`$ independently of the external linear bound on bilinear rank. Even $`O(N^{2\mu})`$ works for the original tests. Use a **different** YES law with the same translation as [law.md](law.md) and fewer polynomial coefficients.

Keep $`U,b,L`$ from (2). Replace the coefficient count by

```math
q=\left\lfloor\sqrt{\mu U/(2^{18} n)}\right\rfloor,\qquad J=q^2=\Theta(S/n).
```

At each indexed row argument $`x`$ take the value of the polynomial with these $`J`$ independent field coefficients. Interpolation on any $`J`$ distinct arguments gives the same uniformity up to this new row count. Keep $`b=2^{\lceil\log n\rceil}`$, sufficient for all row indices.

Use [the matrix argument](../tape-scale-stream/travel.md#source-parameters-and-gate-cost) at `f8d6801feb03ac658231f08659784d708477d615`. Write the polynomial as

```math
\sum_{i\lt q}(x^q)^i\sum_{j'\lt q} a_{ij'} x^{j'}.
```

Use the $`b^2`$ pairs of binary basis coordinates as product terms. For each pair form a fixed $`q`$ by $`q`$ matrix of the corresponding first coordinate of each coefficient, applied to the vector of corresponding second coordinates of the powers. The resulting bits, multiplied by the fixed basis products and added, give all the inner sums. For each matrix split the input into groups of width at most $`u=\lfloor(\log q)/2\rfloor`$. Prepare all subset XORs of each group, then sum one per group per row. At four gates per XOR the matrix cost is at most

```math
4 b^2\lceil q/u\rceil(2^u+q)
\le 16 b^2 q^2/u
\le U/128
```

eventually, since $`u/n\to\mu/4`$, $`b\le2n`$ and $`q^2\le\mu U/(2^{18} n)`$. Ordinary basis multiplication, powers, recombination, Horner evaluation and lane selection cost $`O(qb^3+b^2)=o(U)`$ altogether. The independent shift and final selector still fit, including optionally [the larger shift](lengths.md#one-enlarged-source). Thus this version requires only elementary field and circuit estimates.

The atom and pattern bounds are unchanged. In (7)–(10) one now has

```math
K_0,W,d_0=\Theta(S),\qquad
P_*=O(N/S),\qquad
V_*=O(1+D/S+N/S).
```

On $`D\lt cNS/n`$ the number of named queries is still $`O(N)`$. The coloring proof applies with the same $`k,m`$. As $`F=O(n)`$, the total movement term is now $`O(nD/S)`$, below a sufficiently small fraction of $`L`$ for small $`c`$. Deficiency costs at most $`2^{-\Omega(S)}`$, and $`S/(sn)\to\infty`$ at the stated powers. For the option of extra unrestricted calls use $`E\le c'S/(sn)`$ since that term is now $`O(snNE/S)`$. Hence

```math
\Pr[\text{all calls match and }D\lt cNS/n]\le2^{-\Omega(sn)} .
```

This loses one logarithm in movement. The ratio $`NS/(n N^{2\mu})=\Theta(N^{\sigma/2}/n)`$ diverges for every fixed degree. The requested exclusion follows already from this estimate. The same substitution in [the adaptive length proof](lengths.md) gives (12) with $`Y/n`$ in place of $`Y`$, since the sum of long thresholds then costs at most $`2cS/n`$ before multiplication by $`O(nP_*)`$.
