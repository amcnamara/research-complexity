# Functional cost below the central window

[Mixed board](product.md) · [Parent measure](../ge-surplus-cube/cube.md) · [Parent matrix estimates](../ge-surplus-cube/boxes.md) · [Parent price](../ge-surplus-cube/price.md)

**Additional claim for review.** Take $n$ holes, $`m=2n-b`$ functional rows, $`0\le b\le n^{2/3}`$ and $`d=m-n`$. Uniformly,

```math
T_F(m,n)\sim\frac32 C(m,n),\qquad
C(m,n)=n\binom m2 I(d,n-1). \qquad (13)
```

Here $b$ is the deficit from twice the number of holes. There are no plain rows in (13). This lemma is for determining the leading mixed cost via (2). The order and polynomial threshold in [equation (4)](threshold.md) are independent of this argument.

**Dependencies.** Use the exact signed construction and permanent estimates at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402`, pending independent review. Parent references in this note use the numbering in that ticket. Its conclusion for bounded $`b/\sqrt n`$ alone would not suffice. We detail the changes needed for an unbounded parameter, including the errors that are multiplied by that parameter. We use only the real full-cube cost with all literal refinements.

## Choice of measure

Use parent (3), (9)–(11), with $`a=b/\sqrt{2n}`$, $`L=1+a`$, and cutoff width $W$ fixed independently of $n$ for now. Write $`\Lambda`$ for a possibly changing fixed power of $`\log n`$ in upper bounds. Constants may depend on $W$. Keep the same endpoints

```math
r_0=n/m,\qquad r=r_0-r_0^{3/2}u/\sqrt n,\qquad r_*=\frac{n-2}{n-1}r ,
\qquad |u|\le 2W.
```

Both $`2r`$ and $`2r_*`$ equal $`1+O_W(L/\sqrt n)`$. Let $`\rho`$ be the centered normal density of variance three, $`g=\chi(u/W)\rho(u)`$ with the parent smooth cutoff and $`w_a=g+a g'+(g''-u g')/2`$. Use the same single signed measure on maps and boards with one double row. The map term has density $`w_a`$ against the endpoint measures $`P(u)`$. The zero-total perturbations use the deleted board of $`m-1`$ rows and $`n-2`$ holes, with both special holes absent from its rows. All algebraic identities for these measures hold unchanged.

Put $`F_1=\Pr[\mathrm{Bin}(m-1,1/2)\le n-1]`$ and $`\beta=\binom{m-2}{d-1}/(n^2 2^{m-2})`$. Parent price (1)–(2) gives $`T_F\le(3/2+o(1))C`$ and $`\beta C=F_1/r_0`$. We need peak at most $`(1/2+o(1))\beta`$ and mass at least $`3F_1/2-o(1)`$ up to the fixed cutoff error.

## Sizes of the matrix errors

As in the [matrix estimates](../ge-surplus-cube/boxes.md), the two sizes $`(p,l,R)`$ are $`(n,m,r)`$ and $`(n-2,m-1,r_*)`$. Write $`h=l-p`$, $`r_p=p/l`$, $`\delta_p=h/p`$. For signs $`z_{ic}`$ of the allowed singletons define $`x_i=\mathbb E_c z_{ic}`$, $`V_i=R(1+x_i)=1+b_i`$ and $`H_{ic}=z_{ic}-b_i`$. There are $h$ copies of $V$ and one of each $`H_c`$. Use parent normalized permanents $U$ on all slots, $`B_j`$ omitting a repeated slot and hole $j$, and $D$ omitting two repeated slots. The normalized pinned mass is

```math
Z_j=2R B_j+R^2\left(\frac{h-1}{p}D-\mathbb E_c B_c\right).
```

Write $`R=r_p-r_p^{3/2}w/\sqrt p`$. Still $`w=u+O_W(1/\sqrt n)`$, since the smaller endpoint and its natural center differ at $`u=0`$ by $`O(1/n)`$ and the relative slope change is $`O(1/n)`$. The exact squared row norm in parent (7) gives the uniform bound $`O_W(1)`$ for all brackets and bounded-deletion minors, including the mixed minors in parent (6).

Whenever a bracket reaches $`n^{-4}`$ in modulus, the argument after parent (7) gives throughout the interval

```math
S=\mathbb E_i(x_i-\delta_p)^2=O_W(\log n/n),\qquad
A=\mathbb E_i b_i^2=O_W(\log n/n),\qquad
\mathbb E_i(1-x_i)^2=O_W((L^2+\log n)/n).
```

The last bound is weaker than in the original window. In the column logarithm estimate, for $`\bar b=\mathbb E_i b_i`$ and $`Y_c=\mathbb E_i b_i z_{ic}`$, we now have

```math
|\mathbb E_c Y_c-\bar b|
\le\sqrt{A\mathbb E_i(1-x_i)^2}=O_W(\Lambda L/n).
```

Consequently $`\sum_c Y_c^2\ge p\bar b^2-O_W(\Lambda L/\sqrt n)`$ by Jensen and $`|\bar b|\le\sqrt A`$. The cubic and bounded-deletion errors are unchanged. For $`v=\sqrt{pr_p}\,\mathbb E_i(x_i-\delta_p)`$ one still has $`\sqrt l\,\bar b=v-w+O_W(\sqrt S)`$ and $`|v|=O_W(\sqrt{\log n})`$. Thus the parent column estimate remains

```math
\log |P_{\rm mat}|\le
\frac{u^2-v^2}2-(v-u)^2+o(1).
```

Here $`P_{\rm mat}`$ denotes either $U$ or $`B_j`$ when nonzero. Integrating its absolute value against $g$ costs at most $`1/2+o(1)`$ by the same Gaussian square completion. A bracket below the threshold on the whole interval satisfies this integral bound directly.

For a collision, consider the joint family of $`B_c,D`$ on the large board and all smaller boards obtained by deleting a row and two holes away from the pin. If all are below $`n^{-4}`$ throughout, parent (11) is $`O_W((L+\sqrt n)n^{-4})`$. Otherwise fix one large value. The paired-column proof after parent (4) uses $`S,A`$ and $`h/p\to1`$. It yields $`\sum_c e_c=O_W(\log n)`$ on the original array with majority signs $`\sigma_c`$ and minority fractions $`e_c`$, also when the large bracket was on a smaller board. Restoring a row and two holes costs $`O(1)`$ in this sum and $`O(1/n)`$ in the mean square estimate around $`\delta_p`$.

Write $s$ for the number of negative majority holes, using the letter $s$ in place of the parent's $k$. With $`x_\sigma=1-2s/n`$ and $`y=(b-2s)/\sqrt{2n}`$ we obtain

```math
\mathbb E_i|x_i-x_\sigma|=O_W(\log n/n),\qquad
s=b/2+O_W(\sqrt{n\log n}),\qquad |y|=O_W(\sqrt{\log n}).
```

Indeed the first bound follows by counting minority entries, and the second follows from it and $S$. On any smaller board retain the original signs. Its mean absolute bias difference from $`x_\sigma`$ has the same order.

## Variation and deletion

We claim the following replacements for parent (5)–(6). Use a star for the smaller board with outside row $i$ and holes $`v,t`$ removed. For the last estimate require $`\sigma_v=-1,\sigma_t=1`$, with $`v,t`$ distinct from $j$.

```math
\begin{aligned}
Z_j-B_j,\ Z_j^*-B_j^*&=O_W(\Lambda L/\sqrt n),\\[0pt]
B'_j-(2y-u)B_j&=O_W(\Lambda L/\sqrt n),\\[0pt]
\mathbb E_i B_j^*(i,v,t)+B_j&=O_W(\Lambda(e_v+e_t+L/\sqrt n)).
\end{aligned} \qquad (14)
```

For the first line, replacing $`H_c`$ by $`\sigma_c V`$ costs $`O_W(e_c+\sqrt A)`$ on either size by expansion in that slot. The average sign differs from one by $`O_W(\Lambda L/\sqrt n)`$, as do $`(h-1)/p`$ and $`2R`$. This proves the line.

For the derivative on the original board put $`\lambda=-r'/r`$ and $`b_0=r(1+x_\sigma)-1`$. Direct substitution gives

```math
\lambda=\frac1{\sqrt{2n}}+O_W(L/n),\qquad
b_0=\frac{y-u}{\sqrt{2n}}+O_W(\Lambda L/n),\qquad
\mathbb E_i|b_i-b_0|=O_W(\log n/n).
```

In particular $`b_0=O_W(\Lambda/\sqrt n)`$ even for large $a$. Let $`B_{jc}`$ replace $`H_c`$ in $`B_j`$ by $V$. The negative agreeing rows have $`H_c=-V`$. On positive agreeing rows $`V_i-(1+2b_0)H_{ic}=2(b_i-b_0)+2b_0 b_i`$. The minor bounds give

```math
B_{jc}=\left(\sigma_c+2b_0\mathbf1_{\sigma_c=1}\right)B_j+
O_W(\Lambda(e_c+1/n)).
```

In the derivative $`\lambda(\sum_{c\ne j} B_{jc}-(d-1)B_j)`$, omitting $j$ costs $`O_W(1)`$ and changing $`(n-s)b_0`$ to $`n b_0`$ costs $`O_W(\Lambda L)`$ before multiplication by $`\lambda`$. Therefore the leading multiplier is $`\lambda(b-2s+2n b_0)=2y-u+O_W(\Lambda L/\sqrt n)`$.

For deletion first replace $`H_v,H_t`$ by $`-V,V`$ in $`B_j`$, then expand a repeated slot and replace its assigned value by one. The cost is $`O_W(e_v+e_t+\sqrt A)`$. The resulting brackets have exactly the smaller slot counts, with a minus sign. In a row allowing exactly one of $`v,t`$ the absolute difference in centers equals $`r(1-x_i)/(n-1)`$. Other rows cost $`O_W(1/n)`$ each. The sum of these differences is $`O_W(\Lambda L/\sqrt n+e_v+e_t)`$ by the new bias bound. The parent row-by-row expansion through the mixed minors proves the last line of (14).

## Paying the growing factors

In parent (11) the map term has density of absolute integral $`O_W(L)`$. The first error of (14) therefore costs $`O_W(\Lambda L^2/\sqrt n)`$. For the perturbation, the count of disagreements with the opposite-pair rule in parent (12) stays $`O_W(n^2\log n)`$ since $`s=o(n)`$ and $`\sum_c e_c=O_W(\log n)`$. This includes arbitrary positive literals on the outside rows. Both pin rows must still be singletons since the special row's two holes are unavailable on every other row.

There are $`s(n-s)+O(n)=O_W(\Lambda L n^{3/2})`$ opposite pairs avoiding the pin. Multiply the errors in (14) by $`\gamma(m-2)`$ where $`\gamma=\sqrt2/n^{5/2}`$, then sum over these pairs. Since the sum of $`e_v+e_t`$ is at most $`n\sum_c e_c`$, the full replacement error is $`O_W(\Lambda L^2/\sqrt n)`$. Also

```math
\gamma(m-2)s(n-s)/2=a-y+O_W(\Lambda L^2/\sqrt n).
```

The negative sign from deletion thus removes $`(a-y)g'B_j`$ from the map integrand up to this same integrated error. Integration by parts as in parent (14) leaves

```math
\int g B_j+\frac12\int g'\big((2y-u)B_j-B'_j\big)
+O_W(\Lambda L^2/\sqrt n).
```

All errors are $`o(1)`$ because $`L=O(n^{1/6})`$. The first integral costs at most $`1/2+o(1)`$. The within-row test in parent (9)–(10) uses the ordinary bracket $`U_*`$ with scalar $`\gamma(n-2)(m-1)(m-2)r_0^{3/2}/(4\sqrt n\,r)=1+O_W(L/\sqrt n)`$. Its normalized peak obeys the same bound. Empty rows have mass zero. This proves the required uniform control of all refinements.

## Mass at a moving deficit

For any subsequence with $`a\to\alpha`$ finite the parent mass argument gives $`(3/2)\int g(u)\Phi(2\alpha-u)\,du+o(1)`$ with $`\Phi`$ the standard normal distribution function. The integrations by parts are exact with the fixed cutoff. Also $`F_1\to\Phi(\alpha)`$. On a subsequence with $`a\to+\infty`$, the binomial tail in the mass of $`P(u)`$ differs from one by $`O_W(1/a^2)`$ uniformly, by Chebyshev. Indeed the gap to its threshold is $`b-\sqrt{n r_0}\,u`$ and the variance is $`O(n)`$. This error remains $`o(1)`$ after the $`O_W(L)`$ density cost. The mass equals $`\int w_a+o(1)=(3/2)\int g+o(1)`$ and $`F_1\to1`$.

In both cases the loss relative to $`3F_1/2`$ is at most $`3/2`$ times the variance-three normal tail outside $`[-W,W]`$, up to $`o(1)`$. This uses $`\int\rho(u)\Phi(2\alpha-u)\,du=\Phi(\alpha)`$. Take the limit inferior for fixed $W$ and then let $W$ increase. Since $`F_1`$ is bounded away from zero, $`\beta C=F_1/r_0`$ and $`r_0\to1/2`$, this proves (13). The measure may depend on $`n,m,W`$, never on the tested column.
