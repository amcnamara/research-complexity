# Sequential blocks lower the printed count

**Candidate upper bound.** Write $`L=\log_2 n`$. For every $`n\ge3`$ there is a static identity on all tournaments, with distinct signed unit columns, maximum degree at most $2n$, and support and absolute coefficient mass both equal to a count $M$ satisfying

```math
 \log_2 M=\frac{L^2-L}{2}+O(1).
```

This saves a factor $`\Theta(n)`$ over the [direct insertion construction](../ge-primal/difference.md), allowing higher degree and refined winning stars. It leaves open the second term of the unrestricted **minimum**, and whether this upper bound is achievable in degree $n$. The [review of the earlier recursion](../ge-check-two/review.md) does not cover this result.

## Input and credit

Use the [same one-bit model](six.md). For nonempty $V$ let $`s_i(V)`$ require that $i$ beats all other members, and put $`F(V)=1-\sum_i s_i(V)`$. This deficit equals one exactly when $V$ has no winner. Use the expansion of $F$ at `64201003c662c7d8c5763c77323ca869dd77e937`, equations (6) and (7). That candidate supplies signed units on distinct sets of edges, each containing a directed triangle and using at most $`|V|`$ comparisons. Also, the [first-loss expansion](../ge-primal-intervals/exceptions.md) at `bb39943d5fd7ff5e8eb6d80fc38183e91f7e5e17`, equation (16), already handles the loss of a prospective winner against a block with a known winner. Here the choices are the ordered sequence of blocks, which stars to retain in each occurrence, and a small bias in the split that pays for the full product of the block sizes.

For clarity, the needed input count is $`H_1=H_2=0`$, $`H_3=U_3=2`$, and for $`m=a+b\ge4`$ with $`a=\lceil m/2\rceil`$,

```math
 U_m=aU_{b+1}+bU_{a+1},\qquad
 H_m=H_b+aU_{b+1}+bH_{a+1}.
```

Here $U$ counts the change in $F$ on insertion including the new label, and $H$ counts $F$ itself. To recall the size estimate, follow a largest-count or smallest-count child until below six. At each step the total multiplicity is $m$ or $`m+1`$, and the next size lies between $`m/2-1/2`$ and $`m/2+3/2`$. At depth $h$ it differs from $`z_h=m_{\rm start}/2^h`$ by between $`-1`$ and three, and the terminal sizes are three to five. Hence the factor logarithms differ from $`\log_2 z_h`$ by a summable $`O(1/z_h)`$ over either path. Summing the arithmetic progression gives

```math
 G(m)=2^{((\log_2 m)^2-\log_2 m)/2},\qquad H_m=\Theta(mG(m))\quad(m\to\infty).
```

## Which columns to print

Fix an ordered partition into $k$ nonempty blocks $`V_j`$ of sizes $`a_j`$. Let $`A_j=1-F(V_j)`$ and $`P_j=\prod_{i\le j} A_i`$, with $`P_0=1`$. Use

```math
 1=\sum_{j=1}^k P_{j-1}F(V_j)+P_k.
```

1. In term $j$ use the deficit list in block $j$. Expand each earlier $`A_i`$ by choosing one local star in every possible way. This costs $`H_{a_j}\prod_{i\lt j}a_i`$.
2. In the last product fix a tuple of winners $`r_i\in V_i`$ and attach all those stars. On their set $R$ insert $`1=F(R)+\sum_{x\in R}s_x(R)`$. The first part costs $`H_k`$ per tuple.
3. For the second part fix $`x=r_j`$ and retain its winning comparisons on $R$. The combined guard has $`n-k+k-1=n-1`$ edges. Test the remaining $`n-a_j-k+1`$ comparisons of $x$ in a fixed order. For each possible first loss to $`u\in V_i`$, require that loss and all preceding wins. This forces $`x\to r_i\to u\to x`$. Include one further column with all wins. It contains a full star at $x$, refined by the internal stars of every other block. These alternatives sum to one on the guard.

Every product uses disjoint edge sets from its factors. The first two groups use at most $n$ edges and the last uses at most $`2n-k-a_j`$. The star refinements matter even when the winning vertex happens to win the whole tournament. Another block can lack a winner, in which case its deficit already accounted for the input.

For injectivity, an internal triangle identifies the block of the first group and all preceding stars are read inside their blocks. The last two groups have exactly a star inside each block, identifying even singleton choices. Among the selected roots group two contains a triangle and group three specifies just a winning star. The winner and the possible first loss then recover the last choice. Distinctness within each deficit expansion is the input property above. Hence there is no merging loss. Summing the last count over $j$ yields exactly

```math
 M=\sum_{j=1}^k H_{a_j}\prod_{i\lt j}a_i+
 \left(\prod_{i=1}^k a_i\right)\left(H_k+k(n-k+2)-n\right).
```

The count pays for every repeated use of a block. A signed list specifying every literal and a violation index costs $`O(Mn\log n)`$ bits. The construction iterates over tuples with polynomial work per printed term, skipping zero deficits. There is no shared proof line or extra variable.

## Choosing the block sizes

Starting at $`m=n`$, while $`m\ge16`$ take the next block of size

```math
 a=\lceil m/2\rceil+\left\lfloor m/\lfloor\log_2 m\rfloor\right\rfloor,
 \qquad b=m-a,
```

then continue on $b$. Put the final residue in one block. With $`\ell=\log_2 m`$, the two logarithms are

```math
 \log_2 a=\ell-1+\frac{2}{\ell\ln 2}+O(\ell^{-2}),\qquad
 \log_2 b=\ell-1-\frac{2}{\ell\ln 2}+O(\ell^{-2}).
```

Since $`G(m)/G(m/2)=m/2`$, substitution gives

```math
 \frac{aG(a)}{G(m)}\longrightarrow e^2,\qquad
 \frac{aG(b)}{G(m)}\longrightarrow e^{-2}\lt\frac14 .
```

Thus the first block alone costs $`\Theta(G(n))`$. Above an absolute cutoff $m_0$ each local deficit costs at most a constant times $`G(m)`$ before prefix multiplication. After taking this block, the product of the prefix multiplicity and $G$ of the remaining size contracts by at least a factor four. The total is bounded by a geometric sum, including a final bounded number of steps below the cutoff.

There are $`k=O(L)`$ blocks. If $r$ splits precede the cutoff, the terminal multiplicity is $`O(G(n)4^{-r})`$. Enlarge the fixed cutoff so that $`b\ge m/3`$ above it, hence $`r\ge \log_3(n/m_0)`$. The terminal cost per tuple is $`O(n\log n)`$, since $`H_k=2^{O((\log\log n)^2)}=n^{o(1)}`$ asymptotically. As $`\log_3 4\gt1`$, even the entire terminal charge is $`o(G(n))`$. This proves the claimed count.

## Boundary and replay

[Both directions of every winner cut](../ge-primal-sharing/tree.md) at `b1b2852e8cfa140cb2a1fd9be2b1cb7c3f35c824` assumes a bound on the labels touched within each leaf by each star multiplier, as well as a path condition on triangles. For example, arrange the blocks consecutively on the leaves of a fixed balanced order. At large $n$ the second block contains an entire leaf. Take a terminal winner in the first block and the chosen second winner inside that leaf. The star multiplier then uses **all** labels of that leaf in internal comparisons. Thus that hypothesis can already fail for the natural fixed tree. A restricted lower bound with a positive linear term does not apply in general.

[The generator](chunks.py) checks digests of [difference.py](../ge-primal/difference.py) and [verify.py](../ge-primal/verify.py). Run `python3 -B chunks.py`. For eight splits through 16 labels it checks violations, signs, distinctness, counts and degree, and sums the exact squared residual under uniform bits by testing compatible pairs. The schedule gives 2,102 columns of degree at most 26 at sixteen. [The six-label test](six.md) also checks exhaustive coverage there for the split $`(4,1,1)`$. Counts alone at powers of two are diagnostics.

[Blocks.lean](Blocks.lean) proves the guarded sum formula for both uses, the terminal sum and a finite bound for telescoping charges. For the latter use each prefix-weighted deficit as the charge and a sufficiently large constant times the prefix multiplicity times $G$ as the potential. Lean does not verify the asymptotics, generator or combinatorial hypotheses.
