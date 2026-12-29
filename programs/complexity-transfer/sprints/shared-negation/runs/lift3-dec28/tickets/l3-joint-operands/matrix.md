# One matrix for the actual joint sums

## Scope and the escape

Use the [ordered split comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the graph, constants, requests, trees, matching and singleton charge at the first core vertex before the circuits. At $`P=16v`$ ports accept all supersets of coherent binary edge-address rows and reject all subsets of common two-entry parity table words. Require zero error. Count each physical binary AND, OR and unary NOT once, including shared gates and input complements. Constants, ports, fan-out, wires and depth are free. Keep the [induced packing, fixed-alphabet Index lifting and rational Tseitin degree inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing).

Take **exactly** [the middle test (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Let $`\ell=\log_2P`$, $`L=\log_2\ell`$, $`M=16P`$, $`h=g`$, $`16\le g\le\ell`$ integral and growing, $`m=M+2g`$. The augmented binary matrix $`[B\mid t]`$ has full row rank, $m$ rows, $`2M`$ ordinary columns, every nonzero row combination and nonzero dependence of weight greater than $`M/32`$, and rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ on every column set $J$. A positive binary circuit on the mask $T$ alone must decide both answers to

```math
 t\in\mathrm{span}(B_T),\qquad
 M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g.             \qquad (1)
```

All splits, signed data, bases, contractions and probability laws below are for testing a proposed method. None is supplied as extra inputs.

There is an exact exception to [the earlier separate-operand test](../l3-covered-bases/cover.md#the-individual-request-rule) at `a165a50863f60819da71c8a6f452720e378cfd31`. Take **one** full solution $x$ on a positive. At every prefix $I$, with actual span $`S_I`$ of its enabled columns,

```math
             t+\sum_{i\notin I} B_i x_i
              =\sum_{i\in I} B_i x_i\in S_I .                        \qquad (2)
```

The same holds for a genuine homogeneous correction with mark zero. All of these requests from true expressions are simultaneously in the real prefix span and in its image under any common linear map. Their prefix coefficients already lift them, with zero auxiliary terms. The statement is unchanged by any sequence of basis changes or by skipping zero coefficients. Thus **zero** extra directions suffice for unrestricted semantic membership of the whole sums. On a negative there is no genuine marked expression to start with. This observation supplies no procedure for finding the requests, carrying their real preimages or checking their compatibility.

We test two separate resources. One is the space of corrections needed if a joint request itself must be built from smaller jointly liftable sums. The other is the span of prefix preimages actually available to answer even the completely fused request (2). The second test allows arbitrary charts computed from the entire prefix before the remaining mask is revealed.

## The data matrix

Put $`n=4\lfloor P/1024\rfloor`$, $`r=n/4`$, $`d=\lceil 3\sqrt n\rceil`$. Take a fixed $r$ by $n$ binary matrix $A$ with the following properties.

1. It has rank $r$ and every subset $J$ of its columns has rank at least $`\min(r,|J|)-d`$.
2. Every nonzero linear combination of its rows has weight greater than $`n/100`$.
3. At least a quarter of the subsets $W$ of size $`r-1`$ are independent.

For independent fair entries the loss estimate from [the common completion proof](../l3-covered-bases/matrix.md#complete-the-augmented-matrix-before-any-proposed-choices) bounds failure of the subset-rank condition by $`2^{n-d(d-1)}`$. For each nonzero combination the word is uniform. The number of words of weight at most $`n/100`$ is below $`2^{n/8}`$ for large $n$ by the binomial bound $`(en/i)^i`$ for $`i\gt0`$. Thus the second condition holds except with probability at most $`2^{r+n/8-n}`$, and implies full rank. For a fixed $W$, union over its nonzero coefficient words bounds dependence probability by $`(2^{r-1}-1)2^{-r}\lt1/2`$. The expected independent fraction is above one half, so the third property has probability at least one third. A simultaneous choice exists.

Take $y$ uniform in $`\ker A`$. On any at most $`\lfloor n/100\rfloor`$ positions its bits are independent uniform. Otherwise a nonzero functional on those positions annihilates the projected kernel, contradicting the second condition. Another useful consequence, by subtracting the dimension of the kernel of the restricted sum map on $`\ker A`$, is
```math
 \begin{aligned}
 \dim\{A_J y_J:y\in\ker A\}
 &=\mathrm{rank}(A_J)+\mathrm{rank}(A_{\bar J})-r\\[0pt]
 &\ge \min(|J|,n-|J|,r)-2d .
 \end{aligned}                                                        \qquad (3)
```
Indeed the kernel of this map is the direct sum of the two supported kernels. The sum is uniform on its image. In particular this estimate holds for **every** choice of cut before the random word.

## Realization and demand

Use $`K=M-2n-r+1-g`$ top units, always enabled on our tests. In the bottom take separate $n$-dimensional tag and mate spaces with units $`e_i,f_i`$, the $r$ check coordinates, and $`g-1`$ further independent positions. This fits since $`m-K=2n+r+3g-1`$. For each $i$ use one always enabled mate $`f_i`$ and two optional columns

```math
       f_i+e_i,\quad f_i+e_i+A_i .
```

Here $`A_i`$ is in the check space. The bottom target is $`\sum_i e_i`$. Add $g$ permanent zero-bottom columns. For layer $`M+\Delta`$ enable the first $`\Delta`$ of the last $`g-1`$ independent bottom units, where $`0\le\Delta\lt g`$. Unused bottom coordinates remain zero on the prescribed columns.

Choose $W$ uniformly among the independent sets of size $`r-1`$, independently of $y$. At $`i\in W`$ enable both options. Elsewhere enable just the option indexed by $`y_i`$, numbering them zero and one. All mates, top units and permanent positions are present. Thus
```math
          K+n+(n+r-1)+g+\Delta=M+\Delta .
```

The tag equations force one option per index. The mate equations force every mate, so these two terms cancel their common mate bit. The checks now require the option word to belong to $`\ker A`$. Since $`A_W`$ is injective, this completion is unique, namely $y$. Accordingly the actual joint terms after cancelling the mates are
```math
                  v_i(y)=e_i+y_i A_i,\qquad
                  \sum_i v_i(y)=\sum_i e_i .                         \qquad (4)
```

The optional independent unit coefficients are zero. The full solution allows the $g$ permanent zero-bottom coefficients to vary, with the top coefficients determined uniquely. The only homogeneous directions are these $g$ free choices with the corresponding top adjustment. In particular even changing the solution by an arbitrary genuine correction cannot change a single term of (4).

For a negative flip a singleton outside $W$ whose column is outside $`\mathrm{span}(A_W)`$. Such a column exists by full rank. The difference in the check equations cannot be repaired on $W$. On either sign the restricted rank after removing top units is $`2n+r-1+\Delta`$, by the mate pivots, the tags and the independent differences on $W$. Enabled nullity is exactly $g$ everywhere. These conclusions do not depend on the top coordinates.

## Complete first, then choose any proposed bases

The $`F=M-n+r-g`$ remaining ordinary positions are disabled on the tests. Give them independent full uniform columns, and give all prescribed nonunit columns and the target independent uniform top parts. Indeed $`K+3n+g+(g-1)+F=2M`$, $`K,F\ge M-P`$ and $`m-K\le P+3g`$ eventually. Apply [the three completion estimates](../l3-covered-bases/matrix.md#complete-the-augmented-matrix-before-any-proposed-choices) at `a165a50863f60819da71c8a6f452720e378cfd31`. The row, dependence and subset failure bounds are respectively
```math
     2^{M/3+m-K-F},\qquad 2^{M/3-K},\qquad
     2^{2M+1-\lceil3\sqrt M\rceil(\lceil3\sqrt M\rceil-1)}.
```
All tend to zero. Fix the completion before the menus. In particular the global conditions hold for one and the same augmented matrix at all layers.

The tests below use the projection to tags and checks only. This kills all top units, mates, permanent zero-bottom columns and optional units, so they can be contracted up front, or left anywhere in a physical order. For any order of the original columns, the cut after $k$ **option** positions means after the $k$th of the $`2n`$ positions in the induced order, regardless of which of them are enabled. We may supply the layout and layer for free in lower tests. Only those $`2n`$ mask bits vary at a fixed layer.
