# A signed marginal identity inside a sparse support forces exponential mixture size

MIX · i20-mix-support · Parent [positive-face product theorem](i20-mix-order.md), signed `aa92d4144`. This proof drops the positive-face assumption when an obstruction is witnessed entirely inside the support. Every interaction may cross between blocks. The test uses actual site order. A model with large factors subject only to a missing-color condition need not pass the proof below.

## Claim

Let $p$ be a finite distribution on a fixed block of visible sites, $`S=\{x:p(x)\gt0\}`$, and $`k\ge1`$. A site indicator means $`\mathbf1_{\{x_j=a\}}`$. A function of order at most $k$ is a linear combination of constants and products of at most $k$ site indicators. Assume **the restriction $`\log p|_S`$ is not the restriction of any such function**. Equivalently there are two lists $`L_+,L_-`$ of equal length in $S$, with repetitions allowed, having equal multisets on every projection to at most $k$ sites and

```math
 \lambda=\sum_{x\in L_+}\log p(x)-\sum_{x\in L_-}\log p(x)\ne0 .
 \qquad (1)
```

Indeed the matrix evaluating these indicator products on $S$ has integer entries. Its kernel on the word side has a rational basis. Take a witness nonorthogonal to $`\log p`$, clear denominators and split by sign. The constant row gives equal lengths.

For some $`c(p,k)\gt0`$ and every $n$, a normalized product $Q$ of nonnegative factors of at most $k$ visible sites among **all** $n$ blocks, or a limit of such laws, satisfies

```math
 \mathcal A(p^{\otimes n},Q)\le \exp(-cn).
 \qquad (2)
```

Thus any mixture attaining global TV error $`\epsilon\lt1`$ needs $`M\ge (1-\epsilon)^2 e^{2cn}`$ labels, and reverse second moment at most $C$ requires $`M\ge e^{2cn}/C`$, by [the affinity inequalities](i20-mix-order.md#product-lemma). Randomness is free and the only hidden variable is the mixture label.

For example take a ternary pair $`(a,b)`$ with $`b=a`$ or $`b=a+1`$ modulo three and a bit $z$. Write $`\sigma(a,b)=1`$ on equality and $`-1`$ on the other three edges. On these twelve cells set $`p\propto\exp(t(-1)^z\sigma(a,b))`$ for $`t\ne0`$ and assign zero elsewhere. The two signs split the cells into equal lists. Summing the sign over either ternary variable or the bit gives zero for every fixed pair, and $`\lambda=12t`$. There is no positive binary three-site face because the ternary graph has no rectangle. This support is realizable by a single pair factor. Equation (2) still applies for $`k=2`$.

## Constructing a table for repeated Cauchy–Schwarz

An array $w$ assigns a word of $S$ to each row $`u\in\{0,1\}^m`$. For $`0\le j\le m`$ and a fixed suffix $v$ of length $`m-j`$, define a **prefix restriction** to be the column

```math
 u\longmapsto f(w(u_{\le j},v))
```

for any site indicator $f$. In particular a full column keeps all bits and a constant column keeps none. Write $`\chi(u)=(-1)^{|u|}`$. We will construct a finite array with

```math
 \sum_u\chi(u)\prod_{\ell=1}^h F_\ell(u)=0
 \quad(0\le h\le k),\qquad
 D=\sum_u\chi(u)\log p(w(u))\ne0,
 \qquad (3)
```

where each $`F_\ell`$ may be any prefix restriction, independently chosen. The low-order identities apply to the entire linear span by multilinearity.

For $`r=0,\ldots,k`$ construct two nonempty equal-length **lists of arrays** $`B_r^+,B_r^-`$ of depth $`m_r`$, interpreted as uniform distributions over their indexed entries. Require the following.

1. The two list distributions agree on the expectation of any product of at most $k$ fixed leaf indicators $`f(w(u))`$. Their row indices can be different or repeated.
2. For $`r\ge1`$ every individual array satisfies the first identity of (3) through $`h=r`$.
3. The two lists have distinct averages of the signed log sum in (3).

Start with $`m_0=0`$ and the two lists in (1), each word on a one-row array. Suppose the lists at level $`r-1`$ have length $b$. Pad both to length $B$, the next power of two at least $b$, by copies of the same constant array on any word of $S$. This preserves the first two requirements and scales the nonzero difference of averages by $`b/B`$.

Prepend a string $a$ of length $`\log_2(2B)`$ to the inner row $u$, so each parity class of $a$ has $B$ slots. In a plus array place the padded plus list at the even slots, and the padded minus list at the odd slots. Include every independent pair of permutations of the indexed lists. In a minus array exchange the two lists before permuting. This defines $`m_r`$ and the new lists.

**Matching expectations.** In one parity class, first multiply together all tested indicators with the same outer slot. This leaves functions $`H_1,\ldots,H_q`$ on inner arrays at the $q$ distinct tested slots. Their joint expectation is the sum of $`\prod_j H_j(w_{i_j})`$ over ordered distinct list indices, divided by $`B(B-1)\cdots(B-q+1)`$. Expand the distinctness indicator as $`\prod_{j\lt l}(1-\mathbf1_{\{i_j=i_l\}})`$. Every term factors into sums over single list indices of products of some of the $`H_j`$. Each such product uses at most $k$ original leaf indicators, including all repetitions, so each sum matches by induction. The two parity classes are independently shuffled. This proves requirement 1.

**Individual cancellation.** An empty product cancels over the outer parity. For a nonempty product, if any prefix keeps at most the outer bits, that factor is constant in the inner row at each outer slot. For $`r\ge2`$ the remaining at most $`r-1`$ inner prefix restrictions cancel by requirement 2 at the preceding level, including on padded constant arrays. For $`r=1`$ the only factor is then a prefix of the outer bits. A proper prefix cancels over an ignored bit. A full outer prefix cancels by the matching one-leaf expectations of the padded lists. Otherwise every prefix keeps all outer bits and some inner bits. At each fixed inner row, the product is the same test of at most $r$ leaf indicators on the inner array at each slot. Its sum over even slots equals its sum over odd slots by requirement 1 of the preceding level. This proves requirement 2 for every permutation.

**Surviving contrast.** Each new plus array has signed log sum equal to $B$ times the difference of the two padded averages. Each minus array has the opposite value. This proves requirement 3 and gives (3) for any final plus array, with $`m=m_k`$.

## Restricting the doublings without changing the bound

For $`0\le j\le m`$ let $`V_j`$ on the $j$-bit rows be the linear span of constants and of the columns from the constructed array keeping any prefix of length at most $j$, with arbitrary remaining suffix fixed. In particular, duplicating a column in $`V_j`$ unchanged on a new last bit puts it in $`V_{j+1}`$.

Start with a random one-row table sampled from $p$. Given a table $T$ on $j$ bits, write $`C_f(T)`$ for its column of site indicator $f$. Partition tables by the vector of cosets

```math
 \big(C_f(T)+W_j\big)_f,\qquad
 W_j=\{h:\ (u,b)\mapsto b h(u)\text{ lies in }V_{j+1}\}.
```

Draw the partition cell at its actual probability and draw $`T_0,T_1`$ independently from the conditional law in that cell. Stack them using the new last bit $b$. This is a finite operation even though the spaces are described over the reals.

Every column produced belongs to $`V_{j+1}`$ by induction. Its value is $`C_f(T_0)+b(C_f(T_1)-C_f(T_0))`$, a duplicated prefix column plus an allowed difference. Every row remains in $S$ and has marginal $p$ because each copy has the original law. Also every table $`u\mapsto w(u,v)`$ for a fixed suffix $v$ occurs with positive probability at its depth. This holds at depth zero. Both required halves have positive probability by induction and they are in the same cell, since the desired full column and its duplicated first half both belong to $`V_{j+1}`$. The conditional independent draw can therefore select the pair. This proves positive probability $`\rho`$ for $w$ at the final depth. A constant table on a fixed support word has positive probability $`\tau`$ by selecting identical copies at every step.

## Applying the table to the likelihood

Assume $Q$ is positive with positive factors. Use the strip transform $`A(z)`$ from the [earlier proof](i20-mix-order.md#boundary-cancellation) with $`P=p^{\otimes n}`$. At each depth draw the tables independently over blocks. This is the same as conditioning on the entire vector of partition cells before doubling all blocks simultaneously. For each $j$ put

```math
 Z_j=\exp\left(it\sum_{u\in\{0,1\}^j}\chi(u)
       (\log Q(X_u)-\log P(X_u))\right),
```

with $`X_u`$ the global word in row $u$. Thus $`\mathbb E Z_0=A(it)`$. Because the sign reverses on the second half, $`Z_{j+1}`$ is the first copy of $`Z_j`$ times the conjugate of its conditional twin. Consequently $`\mathbb E Z_{j+1}=\mathbb E|\mathbb E[Z_j\mid\text{cells}]|^2\ge|\mathbb E Z_j|^2`$.

At depth $m$ every product of at most $k$ visible indicators, even from unrelated blocks, has zero signed sum by (3) and the common span $`V_m`$. Thus all $`\log Q`$ terms cancel. The remaining target phase factors over blocks. On one block the phase equals $`e^{-itD}`$ on the witness table and one on the constant table. Taking the squared modulus via two independent draws and retaining these two ordered pairs gives

```math
 |A(it)|^{2^m}\le
 \left(1-2\rho\tau(1-\cos(tD))\right)^{n/2}.
```

It follows that $`|A(it)|\le\exp(-n\rho\tau\,2^{-m}(1-\cos(tD)))`$. The [same strip multiplier](i20-mix-order.md#from-phases-to-affinity) gives (2) with

```math
 c=\rho\tau\,2^{-m-1}\left(1-1/\cosh(D/2)\right)\gt0 .
```

Approximate nonnegative factors by positive ones and use continuity for limits. The constants may be extremely small. The construction uses only finite sets determined by the fixed block.

## Boundary of the claim

[Theorem 10 of Rauh, Kahle and Ay, arXiv:0906.5462v2](https://arxiv.org/pdf/0906.5462v2#page=8) tests closure by circuit equations, with constant reference measure here. An internal failed equation is precisely of type (1) after clearing denominators. A failure with exactly one product zero need not give (1). If the support can already be exposed as the maximum set of a function of order at most $k$, absence of (1) gives one law in the closure. Add a large positive multiple of the exposing function to an extension of $`\log p`$ and take a limit. The same argument works on every repetition. Thus the dichotomy holds on all such supports.

For the uniform even parity support on $`k+1`$ bits, the even and odd lists match all proper projections, but the odd list lies entirely outside $S$. The log probability is constant within $S$. This proof gives no obstruction there.

Conditional copying is related to [Braverman and Minzer, 8 December 2026, Sections 3–5](https://mbraverm.princeton.edu/files/general_parallel_repetition_HJ.pdf), which studies simultaneous success of finite games. Here each step uses a linear condition on column differences chosen from an array of shuffled lists. The signed log phase and the order bound on products are needed for the cancellation in (3). No result about game answers is used as a product separation theorem. This is a hand derivation, pending independent review. No priority or class claim changes.
