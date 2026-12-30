# All tags with small ranks in a serial order

**Adverse example for the signed test.** Keep the edge, the modes and every array of the [chain construction, Sections 2–3 and 5](../../reports/2026-12-30-100827-visible-chains.md) at `afe712a79fcef49b23a46c522943143dcc62852c`. We project a fixed subface before giving the prices. The projection is one-to-one on its vertices, preserves the score of every array on every one of those vertices, and retains all selector–anchor and selector–item observations simultaneously. Products outside the projection are missing as independent directions. This change of target matters.

There is one exact all-real signed graph for this projected support with $`G=\Theta(D\log n)`$ physical binary maxima. On the single endpoint wall its actual split satisfies

```math
 \log_2\#\{T_w\}\ge D\log_2 n-O_A(D\log\log n),\qquad
 (1-o(1))D\le\mathrm{rank}\,P_G\le\max_k\mathrm{rank}\,P_k\le D.
```

The upper bound uses a particular order and holds for **every** compatible choice fixed once on **all** visible columns, even with all boundary prices as rows. The lower bounds already hold using just one suitably chosen row per array. Thus optimizing the order and choices gives leading constant one for the peak divided by $D$. The example uses [the signed equations and payment identity (2)](cuts.md) throughout.

## 1. One projection before any prices

Write the join of the two endpoints and the entire base in the chart of the chain construction. The bits of the first two positions distinguish the two endpoints, with both zero in the base. For these bits $`s,t'`$, tails $`a,c'`$ of the endpoints and map $`\phi`$ of tail singles and products, use base readings $`\phi(z')-s\phi(a)-t'\phi(c')`$ on a tail $`z'`$. Use height $`1-s-t'`$ for constants on the base. These vanish at the endpoints. The recoding and join apply to any prescribed edge.

Take the exposed mode face there. The selector and payload flags, unique counts and unused bits are imposed exactly as in Section 3 of the chain construction. In mode $`\alpha=(r,i,s')`$ an earlier block $r$ has its single selected data bit $i$ set and a later block $`s'`$ is the payload. Each of the $h$ chains in the payload has $p$ anchors $`U_a`$ and $q$ items $`Y_j`$. Further minimize the sum of

```math
 b_{s'}U_b-U_a U_b\qquad(a\lt b)
```

over all blocks, chains and pairs of anchors within a chain, with $`b_{s'}`$ the payload flag of that block. In the payload this forbids a skipped predecessor. In a selector the product of distinct data bits is zero. All terms are nonnegative on the mode face, and they vanish on the endpoints using the base chart. Hence there is a single exposed subface $S$ on which every payload chain has a prefix of anchors, of arbitrary length, and arbitrary item bits. Successive exposures combine by finite strict gaps.

Project $S$ to $K$ keeping the endpoint indicators and the following base readings, writing $`d_i`$ for the selected label's data coordinate in block $r$.

* Keep $`\chi_\alpha=d_i b_{s'}`$ for each mode.
* For each mode and payload chain $c$ keep $`R_{\alpha ca}=d_i U_a`$ and $`T_{\alpha cj}=d_i Y_j`$.
* For each possible payload block and chain keep **one** sum $`Z_{s'c}=\sum_{a,j}U_aY_j`$, shared across selectors.

The first two groups can be nonzero only in their own mode since the two active blocks are ordered. The last reads prefix length times item count in a payload and is zero elsewhere. The binary readings alone distinguish every word, since all count bits are then fixed. Each image is a vertex by those binary readings. The map is affine on the ambient display. No affine inverse on the entire vertex list is assumed.

Use the same parameters as Section 5, with binary logarithms, fixed $`A\ge1`$, $`\ell=\lceil\log n\rceil`$, $`B=\ell`$ blocks, $`g=\lceil\log_{3/2}(n^A+2)\rceil`$, $`h=\ell g(g+1)/2`$ and

```math
 z=\left\lfloor\frac{n-2-B(2+\lceil\log(n+1)\rceil)}{Bh}\right\rfloor,\quad
 p=\lfloor z/\ell\rfloor,\quad q=z-p,\quad m=hz,\quad M=\binom B2 m.
```

There are $M$ modes. The number $d$ of chart prices satisfies

```math
 d=2+M(1+hz)+(B-1)h,\quad Mhq=(1-O_A(1/\log n))D,\quad
 D-d=\Omega(D/\log n).
```

Indeed $`Bm=n-O_A(\log^4 n)`$ and $`Mhz=(1-1/B)(Bm)^2/2`$. Also $`\log p=\log n-O_A(\log\log n)`$.

## 2. The scalar and the original tests

Give the endpoints prices $`e_0,e_1`$. Give the base readings prices $`\sigma_\alpha,r_{\alpha ca},x_{\alpha cj},\mu_{s'c}`$ respectively. The support is $`\max(E,F)`$ where $`E=\max(e_0,e_1)`$ and

```math
 F=\max_\alpha\left\{\sigma_\alpha+\sum_c
      \max_{0\le t\le p}\left(\sum_{a\le t}r_{\alpha ca}+A_{\alpha c}(t)\right)\right\},
 \qquad A_{\alpha c}(t)=\sum_j[x_{\alpha cj}+t\mu_{s'c}]_+ .           \qquad (10)
```

This is the independent cardinality calculation for each length, valid for both signs of the shared coefficient. In each mode and chain independently take tags $`\lambda_j\in[p]`$, put $`x_j=1-2\lambda_j`$, $`\mu=2`$ and set

```math
 r_a=A(a-1)-A(a),\qquad \sigma_\alpha=-\sum_c A_{\alpha c}(0),
 \qquad e_0=e_1=0.                                                     \qquad (11)
```

Here all $`A(0)=0`$. On every word of $S$ this is exactly (4) of the chain construction since the skipped-predecessor penalty vanishes. All lengths and modes tie and the unique item values at length $t$ are $`Y_j=\mathbf1\{t\ge\lambda_j\}`$. Keep (11) while varying item prices inside their open gaps $`-\mu\lambda_j\lt x_j\lt-\mu(\lambda_j-1)`$, with $`\mu\gt0`$. The winning words stay the same. Different arrays give distinct base faces since the first length at which an item enters recovers its tag.

These scores can also be tested in the original ambient price space. Write $`\pi:S\to K`$ for the projection and expose $S$ by $`\omega`$. For any chart price $`\gamma`$ use $`\omega+\epsilon\pi^*\gamma`$ with small positive $`\epsilon`$, using the transpose of the linear part. On $S$ the price agrees up to scaling and translation, and outside words of the original hull lose strictly. To place the **control** on the same ambient edge choose an affine section on $`\mathrm{aff}\,K`$ into $`\mathrm{aff}\,S`$ by lifting an affine basis containing both endpoints. It fixes the endpoints in this identification. The support of the section image of $K$ uses (10) after an affine change of scores and a linear output translation. One can normalize $`e_0=0`$ by subtracting a common price from the endpoints and all mode offsets. These are the only redundant price shifts up to scale of the constant function. Indeed single item changes at length zero determine the item coefficients of a constant score, consecutive lengths with empty items determine the anchor coefficients, and an item at length one then determines each aggregate coefficient. The remaining coefficients all equal the constant. The graph below uses offsets only in differences of alternative scores, so this normalization leaves all comparison gaps unchanged.

In particular the tests near $`\omega`$ realize the chart rows up to positive row scalings. Open wall perturbations realize the chart columns as well. The affine section need not take other projected vertices back to their original words. Arbitrary ambient perturbations that separate omitted products on the original hull can change the problem.

## 3. One graph, including all ties

Here is an implementation of (10) on real prices. Sort the $q$ item prices and $`p+1`$ markers $`\theta_t=-t\mu`$ together by a fixed comparison network. Write $`L=p+q+1`$ and $`g(u)=\sum_v[v-u]_+`$ over **all** keys with multiplicity. At each sorted key this value is an affine suffix sum minus a multiple of the key. Recover these values at the original labels by traversing the comparisons in reverse.

With incoming keys $`a,b`$ the ascending comparator computes $`H=[a-b]_+`$ once and outputs $`a-H,b+H`$. Let $`A'\ge B'`$ be the values of $g$ returned on its lower and upper outputs. Set

```math
 R'=[A'-B'-LH]_+,\qquad (g(a),g(b))=(B'+R',A'-R').                  \qquad (12)
```

Indeed $g$ is decreasing in the weak sense and $L$-Lipschitz. When $`a\le b`$ the correction equals the difference and when $`a\ge b`$ it is zero. This includes equality. See [the local Lean lemma](Payments.lean) and [the earlier routing construction](../permutation-masks/local.md) at `02bf5c3436730c40963a637714a421576c5ece83`. Subtract from $`g(\theta_t)`$ the contribution of all markers,

```math
 \frac{t(t+1)}2[\mu]_+ + \frac{(p-t)(p-t+1)}2[-\mu]_+ .
```

What remains is exactly $`A(t)`$. Take running maxima over lengths and then modes, using affine additions for chain sums. The [Ajtai–Komlós–Szemerédi size bound](https://link.springer.com/article/10.1007/BF02579338) gives $`O(z\log z)`$ physical hinges per chain, including the return pass. Thus $`G=O(Mhz\log z)=O(D\log n)`$. This count uses actual labels even if values are reused many times. The calculation is deterministic and exact. No restriction on affine coefficients or depth is needed.

Use the final orientation $`F+[E-F]_+`$ with $`E=e_0+[e_1-e_0]_+`$. Compute the endpoint gate separately. Write $`F=P_F-N_F`$ as in [Section 1 of the cut proof](cuts.md#1-the-graph-and-the-loads), with direct linear output $`l_F`$ in $`P_F`$. The negative part of the final hinge is $`P_F-l_F`$ because the endpoint hinge enters positively. Consequently the actual negative support is

```math
 h_Q=P_F+N_F-l_F=F+2N_F-l_F .                                        \qquad (13)
```

This is an identity of the split, including all its shared dependencies. In particular the negative support is independent of endpoint prices. Every negative vertex is visible by setting the endpoints tied sufficiently high, then scaling toward the join. We can use **all** of them simultaneously.

## 4. Trace recovery and the optimized peak

By (13) the base polytope of (10) is a summand of $Q$ up to translation. Equal exposed faces of a Minkowski sum force equal faces of each summand. Indeed sums of any maximizing pair must still maximize at the other price, so each part must, and the argument reverses. All negative vertices are present in the column list. Thus the traces for the $`p^{Mhq}`$ arrays are distinct, even on the canonical prices (11).

At generic prices in the relative interior exposing each base face, its difference span equals the difference span of the negative trace. Inclusion into the negative span follows from the summand. For the reverse inclusion avoid the finitely many proper price hyperplanes of negative vertex differences outside the base span. This is possible arbitrarily close to (11) in the base cone, and the two endpoint scores can be tied at the common optimum. On this span each $`T_{\alpha cj}=R_{\alpha c\lambda_j}`$, and the joint anchor map has full rank $`Mhp`$ since one can change a single length by one with all other chains fixed. This preserves the simultaneous readings of [the joint direction test](../../reports/2026-12-30-103827-trace-directions.md#1-joint-rank-across-modes).

The number of target faces alone forces $`G=\Omega(D\log n)`$ even after redesign for this scalar. For each of at most $`2^G`$ branch resolutions its compatibility cone uses at most $G$ linear inequalities. On that cone the output is linear and every target vertex gap is nonnegative and linear. Hence the target face is fixed on the relative interior of each cone face. A face is determined by at most $d$ independent active rows. Thus $`p^{Mhq}\le2^G\sum_{i\le d}\binom Gi`$, giving even $`G\ge D\log n-O_A(D\log\log n)`$ by the binomial estimate at counting size. A bounded absolute error on all real inputs allows the same zero-bias limit as in the cut proof. This face count concerns target faces. Which traces the negative split displays can depend on the design.

Use the order completing one mode at a time and one chain at a time, then the endpoints and last hinge. Across any cut, the dependence of future signed comparisons on past hinges factors through the running maximum over completed modes, one partial sum for the current mode, at most one unfinished chain's hinges and a constant number of scalar results. Raw prices bypass these signals freely. This factorization refers to the matrix of **direct** coefficients after expanding affine nodes, with future hinges treated as separate variables. Thus $`\mathrm{rank}\, C_{J,I}\le O(z\log z)+O(1)`$. By (2) every partial rank is at most $`d+1+O(z\log z)\le D`$ for large $n$, uniformly in the compatible column choices and the row list.

For the converse, differences of negative vertices span every pure item coordinate by (13). Change one item at length zero in the base with everything else fixed, which leaves even the aggregate unchanged. Thus differences of final payment columns span the raw item price columns. Their rank is $`Mhq`$ on (11), since changing one tag from one to two changes just that item price among the item prices. A sufficiently small generic perturbation preserves this minor. This proves the stated optimized peak. No sum of dependent crossing ranks has been used as work.

## 5. Small exact cases

Run `python3 -B "$d/split.py"` and `python3 -B "$d/panels.py"` with `d` the directory of this note. [The split check](split.py) expands the two monotone arms and both external loads, tests (1) and (2) at every step and checks the final signed readout. A persistent tie in the base $`\max([x]_+,[y]_+)`$ gives different partial payments with identical final slack in two physical orders, using four fixed policies and 600 streams.

[The chain check](panels.py) uses insertion comparisons for small instances. It checks 2,187 grid prices including ties and both signs, then enumerates all visible columns on one chain. For nonzero shared price the markers have one of two strict orders. Interleave all labeled items arbitrarily. For distinct keys the positive difference of returned values at two ordered keys lies between one and $`L-1`$ times the key gap, so every reverse sign is determined. Independent anchor increments realize any sequence of strict running record bits for the lengths. Raise both endpoints above every length. These cells cover a dense subset of the open wall and thus every uniquely exposed projection. The remaining endpoint tie is unloaded in the negative expression. Deduplicate by exact projected slope and keep one load vector per column. A single basis of the augmented first loads $`(1,b)`$ preserves every partial rank by (2).

| Anchors and items | Gates | Visible | Traces | Load dimension | Peak and final | Perturbed peak and final |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Two each | 25 | 160 | 4 | 22 | 4, 4 | 4, 4 |
| Three each | 48 | 3,360 | 27 | 43 | 10, 6 | 13, 7 |

Perturb each item price by $`(j+1)/100003`$ for zero-based $j$ and retune (11), clearing denominators. Coincident prices separate while adjacent prefixes still tie. The code checks the exact winning words and, on perturbed rows, full anchor rank and the copied item coordinates on each trace. Finite peak values are for the tested order and policy. The asymptotic guarantee comes from the proof.
