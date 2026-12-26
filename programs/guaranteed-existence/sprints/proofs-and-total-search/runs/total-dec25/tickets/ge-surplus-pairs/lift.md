# The polynomial exponent at the matching threshold

[Model and upper bound](upper.md) · [Elementary lower bound](blocks.md) · [Exact checks](lift.py) · [Row inequality](Row.lean)

For $`m=2n`$ and $b$ omitted disjoint pairs per row as in (1), with natural logarithms,

```math
\log T(n,b)=\tfrac52\log n+4b^2/n+O(1+b^3/n^2). \qquad (13)
```

This is informative for $`b=o(n)`$. In particular the cost is $`\Theta(n^{5/2}\exp(4b^2/n))`$ for $`b=O(n^{2/3})`$, with constants depending on the bound on $`b/n^{2/3}`$. If $`b^2/(n\log n)\to c\lt\infty`$, then $`T(n,b)=n^{5/2+4c+o(1)}`$. For linear $b$ use (7), which gives exponential growth without identifying the rate constant.

The upper half follows from (1) since $`\log(1+b^2/n^{3/2})=O(1+b^3/n^2)`$ by splitting at $`\sqrt n`$. For $`b\ge n/16`$ the lower half follows from $`T\ge1`$ with a large absolute error constant. We prove the lower half for $`0\le b\le n/16`$ by a different measure from (11). It uses **no empty rows**. A row may hold a single mark or both members of one omitted pair, and collisions occur only in unpaired holes.

## A single measure on the full board

Work with $`s=n-2b`$ unpaired holes. Set

```math
d=m-s=n+2b,\qquad
\eta=2b/n,\qquad A=1+\eta,\qquad r=A/2 .
```

For $`b\ge1`$ use $`R=\lfloor(d-2)/b\rfloor`$, so $`R\ge4`$ and $`1/R\le\eta`$. For $`b=0`$ there are no blocks, and throughout take $`1/R=0`$ and the empty product one.

Use one independent copy of the signed table (8) for each pair, with separate local labels. Let $`p\le2b`$ count the distinct nonzero labels **actually used**, adding the counts over blocks. Inject those $p$ labels uniformly into the $m$ rows. On each injected row put exactly the mark or marks specified by that label. Fill the other $`\ell=m-p`$ rows by the signed map measure on the $s$ unpaired holes in [the moving endpoint formula (2)](../ge-surplus-transition/boundary.md). Its defining polynomial, for a function $f$ on these holes with average $`\bar f`$, is

```math
P_{\ell}(f)=(\ell-s)\binom{\ell}{s}
\int_0^{r\bar f}u^{\ell-s-1}\prod_{c=1}^s(f(c)-u)\,du. \qquad (14)
```

After integrating, this is homogeneous of degree $`\ell`$. Evaluate a product of linear forms on different row tests by averaging over all bijections to the rows, extended linearly. The resulting symmetric multilinear form defines the measure by evaluation on singleton indicators, one per row.

Multiply each summand of the construction by

```math
\frac{A^p}{\pi_p\beta_{\ell}},\qquad
\pi_p=\frac{\ell(\ell-1)}{m(m-1)},\qquad
\beta_{\ell}=\frac{\binom{\ell-2}{s-1}}{s^2\,2^{\ell-2}} . \qquad (15)
```

The factor $`\pi_p`$ is the chance that any two fixed rows both remain for the map. This choice is made once, before the column is given. All labels, placements, tests and table choices describe a finite signed sum on ordinary Boolean boards.

## Total mass

Since $`(\ell-s)\binom{\ell}{s}/(\pi_p\beta_{\ell})=s m(m-1)2^{\ell-2}`$, inserting $`f=\mathbf1`$ and summing (9) gives

```math
M=\frac{s m(m-1)}{4}
\int_0^{A/2} (2u)^d(2-2u)^s
  H_R\left(\frac{A}{2u}\right)^b\,\frac{du}{u}. \qquad (16)
```

Here $`d-2b=n`$ ensures integrability at zero, and $`H_R(y)\ge1`$ for $`y\ge1`$. Write $`z=2u-1`$. On $`-\eta-1/\sqrt n\le z\le-\eta`$ and for large $n$, the integration range contains the whole interval and $`|z|\le1/2`$. Taylor's formula gives

```math
\begin{aligned}
d\log(1+z)+s\log(1-z)&=4bz-nz^2+O(n|z|^3),\\[0pt]
b\log H_R\left(\frac{1+\eta}{1+z}\right)
&=8b(\eta-z)+O\left(b(\eta+|z|)^2+b(\eta+|z|)/R\right).
\end{aligned}
```

For the second line use $`H_R(1+w)=1+(8-8/R)(w+w^2)`$ with $`w=(\eta-z)/(1+z)`$. The summed error is $`O(1+b^3/n^2)`$, uniformly since $`1/R\le\eta`$. The main terms sum to $`20b^2/n-n(z+\eta)^2`$. Integrating over just this interval, with $`du/u=dz/(1+z)`$, gives

```math
M\ge n^{5/2}\exp\left(20b^2/n-O(1+b^3/n^2)\right). \qquad (17)
```

## A collision and its extra literals

The only possible sources on the support are collisions at an unpaired hole $j$. Fix the two rows. Each must carry the singleton $j$, so extra literals there either kill the term or have no effect. Write $`N=m-2`$. For each outside row $i$ let $`f_i(S)`$ indicate whether the row with mark set $S$ meets all its literals. Abbreviate $`f_i(\{c\})`$ to $`f_i(c)`$. On unpaired holes set

```math
w_i=\frac1s\sum_{c=1}^s f_i(c)=1-t_i,\qquad
V_i=A w_i,\qquad H_{ic}=2f_i(c)-V_i .
```

For fixed placements avoiding the two pins, evaluate the map on the $`\ell-2`$ unassigned outside rows. Use brackets for the average over bijections from those rows to a list of slots. A slot $V$ returns $`V_i`$ and a slot $`H_c`$ returns $`H_{ic}`$. Define

```math
B_c=\left[V^{d-p-1}\prod_{a\ne c}H_a\right],\qquad
D=\left[V^{d-p-2}\prod_{a=1}^s H_a\right].
```

The collision mass in the map measure alone, divided by $`\beta_{\ell}`$, is

```math
2r B_j+r^2\left(\frac{d-p-1}{s}D-\frac1s\sum_c B_c\right). \qquad (18)
```

For clarity this is [the collision formula (4)](../ge-surplus-transition/boundary.md) with a changed endpoint. Differentiate (14) twice in $`f(j)`$ and divide by $`\ell(\ell-1)`$ to insert the two pins. The fixed-limit integrand is linear in $`f(j)`$, so only endpoint terms remain. With $`V=r\bar f`$, $`G=\prod_c(f(c)-V)`$ and $`G_c`$ omitting factor $c$, the second derivative before the prefactor in (14) is

```math
\frac{2r}{s}V^{d-p-1}G_j+
\frac{r^2}{s^2}\left((d-p-1)V^{d-p-2}G-
V^{d-p-1}\sum_c G_c\right).
```

The slots evaluate on doubled indicators. Dividing by $`2^{\ell-2}`$ for this doubling and restoring the prefactors gives (18).

## Summing the pairs before taking absolute values

Averaging over injections makes the survival factor $`\pi_p`$ cancel in (15). Formula (18) cancels $`\beta_{\ell}`$. To evaluate each bracket with its remaining multiplier $`A^p`$, start with its list for $`p=0`$ and a uniform bijection of **all** $N$ outside rows to those slots. Reserve $b$ disjoint groups of $R$ slots of type $V$, possible since $`bR\le d-2`$ when $`b\gt0`$.

Identify each block's labels with its reserved slots. If a label is used, replace $`V_i`$ in that slot by $`A f_i(S)`$ for its prescribed mark set $S$. If unused leave $`V_i`$ in place. For each fixed pattern this places the occupied labels uniformly without replacement among the outside rows. Conditional on those placements the remaining bijection is uniform on exactly the slots in (18), since $p$ slots of type $V$ were consumed. This proves equality with the original mixture. In particular no independence of the outside row tests is needed.

Fix a bijection temporarily. Divide out $`A^R`$ in each block. Each unused slot gives $`w_i`$ and each used slot gives its test value for the left mark, right mark or both. Denote these three bits by $`\alpha_i,\delta_i,\gamma_i`$. Let $F$ be the sum of the resulting products weighted by $`\nu_R`$, and $`F_1`$ the sum with each weight multiplied also by that block's distinct label count. We claim

```math
|F|\le Q,\qquad |F_1|\le40Q,\qquad
Q=\prod_{i\ \mathrm{in\ block}}(1-t_i+8t_i/R). \qquad (19)
```

Both sides before absolute values are affine separately in the $`w_i`$. Interpolate every positive $`w_i`$ between zero and one, keeping the three bits fixed. Keep original zeros at zero. It suffices to check the vertices. Call a zero fallback at a vertex forced, as it requires that label to be used.

* **None forced.** Whenever the original $`w_i`$ is positive some unpaired singleton passes. A positive literal must then be in an unpaired hole and makes the three pair tests zero. With only negative literals, acceptance of both marks is the product of the two single acceptances. Thus $`\gamma_i=\alpha_i\delta_i`$ in either case. The sum is (10) for the two sets of accepting labels with zero added.
* **One forced.** Write $`\alpha,\delta,\gamma`$ for its bits. The negative part has magnitude $`[2(\alpha+\delta)+(4-8/R)\gamma]/R`$. The positive part is at most $`8(R-1)(\alpha+\delta)/R^2`$ by (8). For $`\alpha+\delta\le1`$ both are bounded by $`8/R`$. Otherwise both single marks pass, so the conjunction also accepts both together. The negative magnitude is then exactly $`8(R-1)/R^2`$ and the positive part is at most twice that. Again the net modulus is at most $`8/R`$.
* **Two forced.** Only two orders of distinct labels remain, of total weight at most $`16/R^2\le(8/R)^2`$. With three or more forced the sum is zero.

For $`F_1`$ the occupancy multiplier is at most two. With no forced label the table's absolute sum is at most $`17`$. With one forced label the absolute sum over contributing entries is at most $`24/R`$ and with two at most $`16/R^2`$. This proves both bounds. Keeping the negative part in the one-forced case is important for the coefficient eight.

The multiplier $`d-p-1`$ in (18) depends on the pattern. Expand it as $`d-1`$ minus the sum of the $b$ block counts. In each subtracted term **one** factor $F$ becomes $`F_1`$. Thus after division by $s$ the price relative to the product of the bounds $Q$ is at most $`(d-1+40b)/s=O(1)`$. No constant greater than one is raised to the power $b$ in this step.

## Bounding all the brackets

After (19) and restoring $`A^R`$, each absolute bracket sum is bounded, up to the preceding constant, by the normalized permanent of a nonnegative matrix. Its entries are $`|H_{ic}|`$ for hole slots, $`V_i`$ for free repeated slots and $`A(1-t_i+8t_i/R)`$ for reserved slots. The permanent divided by $`N!`$ is the average over bijections, so this follows by the triangle inequality **after** summing the table in each block. By [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1) applied to the transpose, this normalized permanent is at most the product of the row root mean squares.

Restore the two deleted slots as unreserved when repeated. For a row with $`t=t_i`$, the sum of squares on the full $m$ slots is

```math
\begin{aligned}
S(t)={}&4s t(1-t)+\left[s(2-A)^2+dA^2\right](1-t)^2\\[0pt]
 &+16b A^2 t(1-t)+64 b A^2 t^2/R.
\end{aligned} \qquad (20)
```

Indeed the hole entries have variance $`4t(1-t)`$ before taking absolute values. The last two terms are the increase for $bR$ reserved slots and are zero if $`b=0`$. Now $`s(2-A)^2+dA^2=m(1+3\eta^2)`$. Consequently

```math
\begin{aligned}
S(t)/m={}&1+3\eta^2+(2\eta+2\eta^2+4\eta^3)t\\[0pt]
 &+\left(-1-2\eta-5\eta^2-4\eta^3+
      16\eta(1+\eta)^2/R\right)t^2\\[0pt]
\le{}&1+3\eta^2+2(\eta+2\eta^2)t-t^2\\[0pt]
\le{}&1+4\eta^2+5\eta^3 .
\end{aligned} \qquad (21)
```

For the quadratic coefficient use $`16\eta(1+\eta)^2/R\le(81/4)\eta^2`$ and $`\eta\le1/8`$. Then complete the square. [The formal inequality](Row.lean) checks (21) from the normalized expression in (20).

The three terms in (18) together therefore give the following uniform bound for the absolute mass of any column $W$ in the constructed measure $`\mu`$,

```math
|\mu(W)|\le O(1)
\left(\frac{m}{N}(1+4\eta^2+5\eta^3)\right)^{N/2}
\le \exp(16b^2/n+O(1+b^3/n^2)). \qquad (22)
```

Here $`(m/N)^{N/2}\le e`$ and $`N/2\le n`$. Dividing (17) by (22) proves (13). In fact (22) tests just the unpaired collision charge. It also gives the lower bound for identities required only on the stated nonempty support. The earlier measure (11) tests just empty rows. The two lower bounds come from different measures, each fixed for all refinements.
