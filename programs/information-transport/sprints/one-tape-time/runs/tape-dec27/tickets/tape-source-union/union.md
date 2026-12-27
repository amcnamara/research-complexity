# From individual affine tests to overlapping unions

## Setting

Use the [order and gate count](../tape-source-orbit/orbit.md) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1` and the [span](../tape-source-span/span.md) and [flat estimate](../tape-source-span/affine.md#one-distribution-of-positive-inputs) at `c644e0ab1f7266d22e5181a8f7d9df495210424e`. Write

```math
n=2^p\ge64,\quad N=2^n,\quad S=2^{21}n^3,\quad
d=n-p,\quad M=2^d,\quad K=2^{15}n(p+15).
```

The high $d$ address bits give the binary row $u$ and the low $p$ bits select its lane in the fixed power basis of $`F=\mathbb F_{2^n}`$. For every ordered binary basis $v$ of the subspace on the first $d$ coordinates and every field polynomial $P$ of degree below $K$, the donor rows are $`P(L_v(u))`$, where $`L_v(u)=\sum_i v_i u_i`$. The full catalogue $Y$ at size at most $S$ charges the input transformation, polynomial and selector in binary AND, OR and unary NOT gates with free reuse, inputs, constants and output choice. The linked count places every donor in $Y$ and gives $`|Y|\le2^H`$ with $`f=3p+21`$ and $`H=(2f+6)S+f+2`$.

For $`1\le t\le\lfloor\log_2 K\rfloor`$ put $`m=n\sum_{i=0}^t\binom di`$ and require $`m\ge2H`$. We use the following two laws.

* $D$ gives the donor $`a(1+L_v^{2^t-1})`$ for independent uniform $v$ and $`a\in F`$.
* $Q$ is uniform on the binary space $`V_t`$ of all field row tables of multilinear degree at most $t$, of binary dimension $m$.

Every binary affine test $A$ satisfies $`|D(A)-Q(A)|\le\delta=4(2^t-1)/M`$. This also holds for every intersection of such tests, even inconsistent ones. Indeed nonconstant parities on $`V_t`$ have absolute bias at most $`\delta`$ under $D$, and each equation multiplies the indicator by half of one plus a signed parity. Also $`Q(Y)\le\eta=2^{H-m}`$. The preceding span result proves the estimates and allows $`t=\min(\lfloor\log_2 K\rfloor,\lfloor d/2\rfloor)`$ throughout. Eventually $`t=3`$ suffices here.

## Overlap estimate

One input-independent schedule law covers every donor with probability at least $`\alpha`$. Each schedule accepts by the deadline on exactly a union of at most $`B\ge1`$ affine sets in the entire word space. There is one $`x\notin Y`$ with

```math
\Pr[\text{accept }x]\ge
\alpha-\frac{2+\delta\,9^k}{1+k^2/B}-\eta
\qquad (k=1,2,\ldots).
\qquad (1)
```

Fix one schedule. Pad with empty events and let $`h=\sum_{i=1}^B 1_{A_i}`$, $`z=h/B`$, $`E=\{h>0\}`$. A successful choice of branch may depend arbitrarily on the input. We use the indicator of $E$ itself. The estimate on single flats cannot simply be applied to a branch chosen this way.

Use the [Chebyshev approximation of AND](https://people.cs.georgetown.edu/jthaler/DualPolys.pdf#page=6) with an affine change of variable. Write $`T_0(y)=1`$, $`T_1(y)=y`$, $`T_{j+2}(y)=2yT_{j+1}(y)-T_j(y)`$. Set $`c=1+1/B`$, $`R=T_k(c)`$ and $`W=T_k(c-2z)`$. On a hit, $`-1\lt c-2z\lt1`$, so $`|W|\le1`$ by the cosine identity. On a miss, $`W=R\ge1+k^2/B`$. Indeed each increment $`T_{j+1}(c)-T_j(c)`$ is at least $`(2j+1)/B`$ by the recurrence and induction starting at $`1/B`$. Thus

```math
|W-R(1-1_E)|\le1_E.
```

As a polynomial in $z$, $W$ has coefficient absolute sum at most $`9^k`$. The first two sums are at most $`1,4`$ and each subsequent one is at most eight times the last plus the penultimate. Each $`z^j`$ averages indicators of $j$-fold intersections sampled with replacement. Hence $`|\mathbb E_D W-\mathbb E_Q W|\le\delta\,9^k`$. In particular

```math
R|D(E)-Q(E)|\le D(E)+Q(E)+\delta\,9^k\le2+\delta\,9^k.
```

Average over the schedule law, merging equal events to give a finite law. Write $`q(x)`$ for its acceptance probability. Then $`\alpha\le\mathbb E_D q\le\mathbb E_Q q+(2+\delta\,9^k)/(1+k^2/B)`$. At most $`\eta`$ of the $Q$ mean can come from the full catalogue. The conditional mean on $`V_t\setminus Y`$ proves (1), and a single word attains at least that mean. The outside distribution works for every law, though the attaining word can depend on the law.

## Finite constants

For $`\alpha=1/2`$ this gives strictly above $`1/3`$ for

* $`B\le n^2/1024`$ throughout, using $`k=n/8`$.
* $`B\le n^2/256`$ for $`n\ge256`$, using $`k=n/4`$.

In both cases $`1+k^2/B\ge17`$, $`\eta\le2^{-H}\lt1/100`$ and $`\delta9^k\lt1/4`$. For the last estimate use $`4K9^k/M=2^{17}n^2(p+15)9^k/2^n`$. It is below $`1/4`$ at each stated starting length and decreases under doubling, since the ratio is below $`8\cdot 2^{-n/5}`$ by $`9^5\lt2^{16}`$. For $`B=o(n^2)`$ the loss tends to zero. The law putting equal mass on the full and empty events shows the leading half is best possible.

At $`B=n^3`$, choosing $`k=O(n)`$ makes $`k^2/B=o(1)`$, while $k$ of order $`\sqrt B`$ loses the bias budget. This diagnoses the displayed estimate. It does not decide whether another argument forces a fixed outside word at that size.
