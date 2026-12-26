# One cutoff for all the exceptional cells

I checked [hierarchy (3)–(8)](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/hierarchy.md) and [matched (1)–(2)](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/matched.md) by minimizing a single function of the cell totals. This gives a common comparison mass across targets and controls the sum of the comparison masses after squaring. For the product step I round each matched contribution independently.

Write $`G=\mathbb F_2^m`$, $`m\gt s\ge1`$, $`p=2^s`$ and $`h=p/2`$. First allow any finite nonnegative weight $f$ on words assigned to cells of $G$, and let $`f_i`$ be its cell totals. Include unattainable cells with mass zero. Define

```math
\begin{aligned}
u(f)&=\min_{S\subset G,\ |S|\lt p}\frac{\sum_{i\notin S} f_i}{p-|S|},\\[0pt]
A_c(f,t)&=\sum_{x\text{ in }c}\min(f(x),t),\\[0pt]
D(f)&=\sup_{c\in G,\ t\gt0}\frac{A_c(f,t)-u(f)}{t}.
\end{aligned}
```

This cost is nonnegative by taking $t$ to infinity. It is at most the largest cell cardinality. The minimum of the linear forms defining $u$ is superadditive, so $`u(f+g)\ge u(f)+u(g)`$ for weights on the same cells.

## Why the cutoff gives exactly the requested comparison

Fix any minimizing $S$ and write $`u=u(f)`$. Outside $S$, all masses are at most $u$. Otherwise adding a heavier cell would reduce the average, and with denominator one no single summand can exceed the whole sum. Inside $S$, every mass is at least $u$ by the reverse deletion test. Remove ties from $S$ without changing the minimum. Then

```math
S=\{i:f_i\gt u\},\qquad \sum_i\min(f_i,u)=pu .
```

For any target $c$ and allowed exceptions $T$, taking $`S'=\{c\}\cup T`$ shows the comparison in the question is at least $u$. If $`f_c\gt u`$, it equals $u$ for $`T=S\setminus\{c\}`$. If $`f_c\le u`$, that target has no positive excess. Thus $D$ is exactly the supremum of the question's signed tests divided by their caps. In particular the denominator is still $`p-1-|T|`$ when entire blocks are empty.

A weight with every cell at most its total divided by $p$ will be called balanced. Such a weight has cutoff equal to its total divided by $p$, by testing the empty deletion and bounding every deleted summand. Cap the cell totals of $f$ at $u$ by removing largest atoms first within each heavy cell. Write $`\alpha_x`$ for the fraction removed at word $x$. The remainder has total $`pu`$ and is balanced. Only cells in $S$ have removals. At the weight $t$ of the last removed positive atom in cell $i$,

```math
\min(f(x),t)=(1-\alpha_x)f(x)+\alpha_x t,\qquad
\sum_{x\text{ in }i}\alpha_x=\frac{A_i(f,t)-u}{t}\le D(f).
```

The identity holds with arbitrary splitting of ties, including full removal at $`u=0`$.

## A product with repeated differences

For weights $f,g$ on disjoint sites, classify word pairs by **adding** their cells. I obtain

```math
D(fg)\le hD(f)D(g). \qquad (1)
```

Take removal fractions $`\alpha_x,\beta_y`$ as above. Write $`Z(x,y)=\alpha_x\beta_y f(x)g(y)`$ and $`H=fg-Z`$. The term $H$ is the sum of the first balanced remainder times all of $g$, and the removed part of $f$ times the second balanced remainder. Each product is balanced because each fixed word in the other factor translates cell indices. Thus $`H_c\le u(H)`$.

At cap $t$ use $`\min(v,t)\le(1-r)v+r\min(v,t)`$ for $`0\le r\le1`$, with $`r=\alpha_x\beta_y`$ and $`v=f(x)g(y)`$. The part beyond $`H_c`$ is bounded by a sum of contributions $`w_i`$ from matches between removed cells $i$ of $f$ and $`c+i`$ of $g$. Denote the corresponding removed masses by $`a_i,b_i`$. There are at most $`p-1`$ matches and

```math
0\le w_i\le\min(a_i b_i,L),\qquad L=tD(f)D(g).
```

Indeed the cap term uses the product of the two sums of removed fractions. If $`L=0`$ all contributions vanish. Also if $`Z_c\le u(Z)`$, their sum is at most $`Z_c`$. In either case (1) follows using superadditivity.

Otherwise choose the minimizing deletion for $Z$, which contains $c$, and translate it by $c$ to a set $F$ containing zero. Put $`\ell=p-|F|`$. All ordered cross products with $`i+j\notin F`$ land outside that deletion, so

```math
C=\sum_{i+j\notin F}a_i b_j\le\ell\,u(Z),
```

where both indices run over matches. Distinct ordered pairs count separately.

For any subset $U$ of the matches with $`k=|U|`$, there are at least $`2\ell(k-h)`$ ordered pairs in $`U^2`$ with sum outside $F$. For $`k\le h`$ this is immediate. Otherwise apply [Huczynska, Rakhmonov and Yip, v1, Theorem 1.5 (1.2)](https://arxiv.org/pdf/2609.07855v1#page=3) to the three sets $`U,U,F`$. Replacing each by its binary initial segment can only increase the excluded count. These segments lie in the subgroup of size $p$. Each of the $`\ell`$ remaining sums there has at least $`2k-p`$ ordered representations by intersection with a translate.

I checked the special rearrangement directly. For a nonzero direction use the hyperplane with its highest affected bit zero as representatives of the two-element cosets. In each set move every singleton to the representative. For any compatible triple of cosets the representatives sum to zero. A full fiber leaves the count equal to the product of the other two sizes, and three singleton fibers now give one solution. Empty or incompatible triples give zero. This argument counts triples even if some coordinates coincide. A missing smaller point and a present larger one give a direction strictly decreasing the total binary value. Iteration ends at the three initial segments.

Now include match $i$ independently with probability $`w_i/L`$. Diagonal pairs are absent since $`0\in F`$. The expected surviving count is therefore $`\sum_{i+j\notin F}w_iw_j/L^2`$. On any surviving unordered pair,

```math
a_i b_j+a_j b_i
\ge2\sqrt{a_i b_i a_j b_j}
\ge2\sqrt{w_iw_j}\ge2w_iw_j/L .
```

Taking the expected count lower bound and multiplying by $L$ gives $`2\ell(\sum_iw_i-hL)\le C`$. This proves

```math
A_c(fg,t)\le u(H)+hL+u(Z)/2\le u(fg)+hL,
```

as required. The random subset is only a counting device. It supplies no randomness to the representation. For a stress case take seven matches indexed by $`0,\ldots,6`$ and exclude those same seven differences. The only surviving difference is seven, with six ordered representations. Counting distinct values would violate the needed bound.

## Squaring without changing exceptions across cuts

For block lengths $`\mathbf r=(r_1,\ldots,r_m)`$ put $`N=\sum_i r_i`$. Let $`R(\mathbf r)`$ be the supremum of $D$ over all exponentials of real quadratics on the signs, including a constant term. Write $E$ for a set of positions even in every block and $`x^E`$ for the sign flip there. Put $`f_E(x)=f(x)f(x^E)`$. Each ordered pair in the same cell occurs once. Consequently

```math
\sum_E (f_E)_i=f_i^2,\qquad
A_c(f,t)^2\le\sum_E A_c(f_E,t^2),
```

the latter because the product of clipped weights is bounded by the clipped product.

Here a minimum lets us square without choosing new exceptions for each disagreement pattern. Fix the **one** minimizing set $S$ for $f$. Using it as a candidate in each minimum gives

```math
\sum_E u(f_E)
\le\frac{\sum_{i\notin S}f_i^2}{p-|S|}
\le u(f)\frac{\sum_{i\notin S} f_i}{p-|S|}
=u(f)^2 .
\qquad (2)
```

For $`A_c(f,t)\ge u(f)`$ the squared excess is at most the difference of squares and hence at most $`t^2\sum_E D(f_E)`$. This also explains why the pinned proof can enlarge a particular ignored set **before** expansion. In its notation, deleting a mass above $`b/\ell`$ reduces the comparison average, and there is no such mass at $`\ell=1`$. Once every surviving mass is at most the new average, the same sum-of-squares estimate applies to that one set.

For $`f=\exp(q)`$, the sum $`q(x)+q(x^E)`$ cancels every interaction crossing the cut. A field on $E$ cancels, the other fields double, and same-side pair terms double. Thus $`f_E`$ factors into two eligible weights. Block parities of the factors add to the original cell vector. This is the two-copy energy calculation, compare [Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7). Here it is an identity for arbitrary couplings and supplies no extra observed word. With $`d_i`$ the number of flipped positions in block $i$, taking the supremum gives by (1)

```math
R(\mathbf r)^2\le h\sum_E R(\mathbf d)R(\mathbf r-\mathbf d). \qquad (3)
```

## The two ends of the induction

Let $`B_r=\binom r{\lfloor r/2\rfloor}`$, $`B(\mathbf r)=\prod_i B_{r_i}`$ and $`H(N)=\max(1,N-1)^{(s-1)/2}`$. The [central subset identity](https://github.com/amcnamara/research-complexity/blob/6c8cbb8285bd7143e23ab6545c28192e712507d1/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/product.md#counting-the-cuts-and-closing-the-induction) gives

```math
\sum_E B(\mathbf d)B(\mathbf r-\mathbf d)=B(\mathbf r)^2 .
```

In each block two central subsets differ on an even set. For a specified difference choose half its elements for the first subset and a common central subset of its complement. This counts the pair once even for odd block length. The sum runs over actual sets of positions.

For $`N\ge5`$ and $`j=|E|`$ we have $`hH(j)H(N-j)\le H(N)^2`$. For two nonempty parts put $`a=\max(1,j-1)`$ and $`b=\max(1,N-j-1)`$. Then $`2\sqrt{ab}\le a+b\le N-1`$. With an empty part use $`2\sqrt{N-1}\le N-1`$. Raise to $`s-1`$, using $`h=2^{s-1}`$. For $s=1$ the scale inequality is equality for every size.

The zero-site case costs at most one. For $`s\ge2`$ and $`1\le N\le4`$, the largest attainable cell has size equal to the product of $`2^{r_i-1}`$ over nonempty blocks. The ratio to $`B(\mathbf r)`$ is one unless a block has length three or four, when it is $`4/3\le H(N)`$.

In all remaining cases abbreviate $`M(\mathbf r)=B(\mathbf r)H(N)`$. Suppose the ratio $`\lambda=R(\mathbf r)/M(\mathbf r)`$ exceeds one, with smaller totals already bounded by their corresponding $M$. For each term in (3) at most one side has size $N$ because $`N\gt0`$. Even the empty cut and the full cut when present thus cost at most **one** factor $`\lambda`$. Neither requires that doubling the score preserve the original weight. By the scale and central identities,

```math
\lambda^2 M(\mathbf r)^2
\le\lambda h\sum_E M(\mathbf d)M(\mathbf r-\mathbf d)
\le\lambda M(\mathbf r)^2,
```

a contradiction. This proves the requested signed inequality for every $`c,T,t`$, including zero block lengths.

## One visible list

For equal lengths $`n\ge1`$ every cell has $`2^{mn-m}`$ words. Let the target mass of cell $c$ be $`\rho`$, so each of its words has probability $`t=2^{m-mn}\rho`$. Write $`Q=\sum_{j=1}^K f^{(j)}`$ with the label probability included in each component. The constant term absorbs positive scaling. For each fixed cap and cell the inequality passes to zero weights and component limits by continuity of the finitely many sums and minima.

For whole-word TV at most $`\epsilon`$, the overlap on $c$ is at least $`\rho-\epsilon`$, by summing positive deficits there. Using subadditivity of clipping and superadditivity of $u$,

```math
\begin{aligned}
\rho-\epsilon
&\le A_c(Q,t)\le \sum_j A_c(f^{(j)},t)\\[0pt]
&\le Kt B_n^m H(mn)+u(Q)\\[0pt]
&\le Kt B_n^m H(mn)+\frac{1-\rho+\epsilon}{p-1}.
\end{aligned}
```

The last inequality uses the deletion $`\{c\}`$ and $`Q(c)\ge\rho-\epsilon`$. Both TV uses concern the same deficit. With $`b_n=2^{-n}B_n`$ this gives

```math
K\ge \frac{p\rho-1-p\epsilon}{(p-1)2^m\rho\, b_n^m H(mn)} .
```

Only the strict inequality $`\rho\gt1/p+\epsilon`$ is needed to make this finite bound positive. A uniform asymptotic constant needs a uniform margin, as holds for [the six-block target](six.md). No component is conditioned on a measured cell or required to keep a prescribed graph.
