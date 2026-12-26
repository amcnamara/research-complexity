# How many rows may use more than one hole?

[Model](product.md) · [Full cube threshold](threshold.md) · [Exact tests](promise.py)

The cost with one permitted double row is polynomial even when every row loses its within-row sources. More precisely, take $`2n`$ rows, $n$ holes and $k$ designated plain rows as before. Let $`T_1(n,k)`$ require equality on maps and on boards with one two-mark row and every other row single. Then

```math
T_1(n,k)=\Theta(n^{5/2}+k n^2). \qquad (10)
```

**Scope.** The upper bound allows all the functional rows to be arbitrary and allows empty rows throughout. Only the plain rows are limited to at most two marks each and at most one double among them. The lower bound uses the pending [map estimate (8)](../ge-surplus-cube/cube.md) and [arbitrary subset estimate (15)](../ge-surplus-cube/sources.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402`. It holds even if on a board with one double the two chosen holes have to be avoided by all the other rows. Thus all these intermediate promises have the same order, conditional on those lower estimates. Neither the upper bound here nor [the threshold theorem (4)](threshold.md) needs that dependency.

## Cheap exact tests of row excess

Let $`r_i`$ be the mark count of row $i$ and $z$ the number of empty holes. Put $`e_i=(r_i-1)_+`$ and $`e=\sum_{i\ \rm plain}e_i`$. Counting column excess plus empty rows minus **only functional** row excess gives a signed sum of allowed columns equal on every board to

```math
B=n+z+e .
```

Indeed if there are $S$ marks and $u$ empty rows, column excess is $`S-n+z`$ and total row excess is $`S-2n+u`$. The same first-mark rule as in the [upper bound](threshold.md) prices $B$ at $`O(n^3)`$.

Now suppose the plain rows each have at most two marks. Let $`Z_i(A)`$ test absence of marks in row $i$ on a subset $A$ of holes. With $A$ a uniform subset of all holes, on any such row

```math
e_i=2\mathbb E_A (1-Z_i(A))(1-Z_i(A^{\rm c})).
```

A double is separated with probability one half. An empty or single row never contributes. Expanding the right-hand side costs at most eight in **ordinary** literal cubes. This is an exact finite average with rational coefficients and no error. It is only used as a multiplier of existing columns of $B$. No missing source is added.

For $`e\le1`$ we have the pointwise identity

```math
1=B\int_0^1 x^{n-1}x^z(1-(1-x)e)\,dx . \qquad (11)
```

Indeed $`1-(1-x)e=x^e`$ on these two integers. Expand $`x^z`$ in prescribed empty holes as before. At each $x$ the absolute sum of these multipliers is $`(2-x)^n`$. Integrating the expanded coefficients gives the upper bound

```math
O(n^3)\left(I(n,n)+8k\int_0^1 x^{n-1}(2-x)^n(1-x)\,dx\right)
=O(n^{5/2}+kn^2).
```

With $`v=1-x`$ the base integrand is $`(1+v)(1-v^2)^{n-1}\le 2\exp(-(n-1)v^2)`$. The additional $v$ in the second integral gives $`O(1/n)`$. A crude count is $`O(n^3 2^n(1+k2^n))`$ terms of degree at most $`2n^2`$, with $`O(n)`$ bits per unmerged rational coefficient, using the beta integrals for the empty masks and the extra power. The large number of terms is compatible with polynomial mass.

For the reverse bound, restricting to maps gives $`\Omega(n^{5/2})`$ under the parent map estimate. Embed a mixed identity in the functional column family carrying its actual source labels. Use the subset of all pairs on plain rows in parent (15), with $`\epsilon=1/4`$. These sources carry zero charge and their fraction is $`k/(2n)`$. The collision charge $X$ therefore satisfies

```math
\frac{K_0}{\sqrt n}X\ge \frac{k}{8n}\,C,\qquad C\sim\sqrt\pi\,n^{5/2}.
```

The constant $`K_0`$ is independent of the subset size. This proves the other lower bound $`\Omega(k n^2)`$ on the smaller support specified there, giving (10). In particular the one-double lower witness alone cannot establish the full cube separation at $`k=\lfloor n/2\rfloor`$. The failure of (11) is exact on two plain doubles. Writing $u=n+z$, it returns $`1-2/(u(u+1))`$ there because $x^2$ was replaced by $`1-2(1-x)`$.

## Several double rows

For plain rows with at most two marks each and at most $t$ doubles in total, replace the last factor of (11) by

```math
\sum_{\substack{J\subseteq\{\text{plain rows}\}\\[0pt]|J|\le t}}
 (x-1)^{|J|}\prod_{i\in J} e_i .
```

This is the exact product for $`x^e`$ with vanishing terms omitted. At level $j$ the price is at most

```math
O(n^3)\binom{k}{j}8^j\int_0^1 x^{n-1}(2-x)^n(1-x)^j\,dx .
```

For $`j\ge1`$ bound $`v^j\exp(-(n-1)v^2/2)`$ by $`(j/(\mathrm e(n-1)))^{j/2}`$ and integrate the remaining Gaussian. Using $`\binom{k}{j}\le(\mathrm e k/j)^j`$ gives the upper bound for an absolute $D$,

```math
O(n^{5/2})\left(1+\sum_{j=1}^{\min(k,t)}
 \left(\frac{Dk}{\sqrt{nj}}\right)^j\right). \qquad (12)
```

In particular let $`L=k^2/n\gg\log n`$. For $`1\le t=o(L)`$ the logarithm of (12) is $`O(\log n+t\log(\mathrm e+L/t))=o(L)`$. To see this, enlarge $D$ to at least $`\mathrm e`$ and maximize $`j\log(D\sqrt{L/j})`$ at $`j=t`$ for $`t\le L`$. By (4) imposing no bound on the number of doubles already permits a lower bound $`\exp(\Omega(L))`$ with the same two-mark cap. Thus a lower bound of this scale on that capped domain requires allowing $`\Omega(L)`$ simultaneous double rows. The estimate does not assert sufficiency of that many rows.

## Arbitrary mark counts in a fixed number of rows

Suppose instead that at most $t$ plain rows have more than one mark, with no bound on their individual counts. For $`0\lt x\le1`$ put $`D_i(x)=x^{e_i}-1`$. For every plain row,

```math
D_i(x)=\frac{x^{r_i}-1+(1-x)\mathbf1_{r_i\gt0}}x .
```

The event $`r_i\gt0`$ has ordinary mass at most two by subtracting the all-zero row from one. The function $`x^{r_i}`$ has ordinary mass at most one. Independently include each hole with probability $`1-x`$ and test absence of marks in that subset. This expectation is exactly $`x^{r_i}`$. Therefore $`D_i(x)`$ has ordinary mass at most $`4/x`$. Expand $`\prod_i(1+D_i(x))`$ through level $t$, again exact because at most $t$ factors have nonzero corrections. For fixed $t$ and $`n\gt t`$ the integrated mass is at most

```math
O(n^3)\sum_{j=0}^{\min(k,t)}\binom{k}j 4^j I(n-j,n)
=O_t(n^{5/2}(1+k)^t).
```

Use the Gaussian bound from the [threshold calculation](threshold.md) with deficit $j$. All expansions are finite before the last integral and the singularity at zero is integrable because $`j\lt n`$. These bounds apply even when the exceptional rows are unknown to the proof.
