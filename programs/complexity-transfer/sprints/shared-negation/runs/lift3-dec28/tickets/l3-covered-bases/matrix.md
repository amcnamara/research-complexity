# One middle matrix with a common contraction

Use the [ordered split experiment](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`, with its fixed labelled graph, requests, matching, split trees and first-core singleton charge. On $`P=16v`$ raw ports, require all supersets of coherent rows accepted and all subsets of common two-entry parity columns rejected. Binary AND, OR and unary NOT gates cost one each, including input complements and shared producers. Fan-out, wires, depth, constants and input ports are free. Retain the [induced packing, full fixed-alphabet Index lifting and connected rational Tseitin degree inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) for the lower comparison. The following test of a sufficient upper method uses no new lower input.

## Promise

Take exactly [the middle supplier (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Put $`\ell=\log_2P`$, $`L=\log_2\ell`$, $`M=16P`$, $`h=g`$, $`16\le g\le\ell`$ integral and growing, $`m=M+2g`$. A fixed binary $m$ by $`2M`$ matrix $B$ and marked column $t$ have augmented matrix of full row rank. Every nonzero row combination and every nonzero dependence of its columns has weight greater than $`M/32`$. Every column subset $J$ has rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. On the mask $T$ alone, a positive binary circuit must decide

```math
 [t\in\mathrm{span}(B_T)]\quad\text{for}\quad
 M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le 7g.       \qquad (1)
```

No count, weight, rank, validity, signed bit, contraction or basis of the enabled columns is supplied. Constant choices below just specify restrictions of the masks against which a proposed circuit must work.

## Three parts of a single example

Let $`r=\lfloor P/256\rfloor`$, $`d=\lfloor P/(256g)\rfloor`$ and

```math
 K=M-16r-gd-2g+1 .
```

Use $K$ initial coordinates and $`m-K=16r+gd+4g-1`$ remaining coordinates. Call the latter the bottom. Include $K$ ordinary units on the initial coordinates and always enable them in the tests. For now specify only bottom parts of all other columns and the target. The three parts use disjoint summands of the bottom, with spare rows zero. The target is the sum of the three targets.

**A common set of potential solutions.** Choose an injection $C$ from $r$ binary bits into $`8r`$ binary bits, linear with every two nonzero image words intersecting in support. Independent uniform entries suffice. The probability of a nonzero input mapping to zero is at most $`2^{r-8r}`$. Two distinct nonzero inputs are independent as vectors, so the union bound on disjointness is at most $`2^{2r}(3/4)^{8r}`$, which tends to zero. Take a matrix $A$ with kernel the image of $C$, with $`7r`$ independent rows. In $`15r`$ dimensions use the $`16r`$ columns and target

```math
 (e_i,0),\quad(e_i,A_i)\quad(1\le i\le8r),\qquad
 t_1=(\mathbf1,0).
```

Here and below $`e_i`$ denotes the coordinate unit of the indicated summand. For data $`y\in\mathbb F_2^r`$, take just option $`(Cy)_i`$ at each pair as a solution. For any distinct $`y,z`$, the union of the two supports allows precisely those two solutions. Every solution uses one option per position by the first coordinates, and a third image word would differ from the first and second on disjoint nonempty sets. Thus on that union the nullity is one. Add columns from this part raising rank one by one until rank $`15r`$, possible since all its columns span the summand. Each added coefficient is forced zero in the extended solution, even after all additions by reversing the order. The resulting mask has $`15r+1`$ entries, the same two solutions and nullity one. Basis extension here just proves the existence of adversarial masks and carries no cost assumption about recognizing them.

This uses the [intersecting pair idea](../../reports/2026-12-29-034629-slices.md#realizing-all-pairs-without-changing-the-matrix) at `0905556dbf2bdd22b124f9f161933ffc931a7464`. Extension by rank-increasing columns makes both the enabled count and nullity exact.

**A hyperplane surviving every scan.** In a space $U$ of dimension $r$ take $`16r`$ columns such that every hyperplane has a basis among them. In dimension $`a\ge2`$, $`16a`$ independent uniform draws suffice. For every pair of distinct nonzero functionals $`x,y`$ some column must have values zero and one respectively. The union bound on failure is at most $`2^{2a}(3/4)^{16a}`$. This ensures spanning of each $`\ker x`$ since any smaller span has a second independent annihilator. Take target zero here. Enable a basis of a hyperplane to be chosen later, using $`r-1`$ columns.

**Successive missing directions.** Use $g$ spaces $`V_j`$ of dimension $d$. For each use $`16d`$ earlier columns as in the preceding hyperplane construction. Enable a hyperplane basis in each. Add two private coordinates with units $`f_j,f'_j`$ per space. In a later group of $`3d`$ columns for this space include

```math
 a_{ji}=e_i,\qquad b_{ji}=e_i+f_j,\qquad c_{ji}=e_i+f'_j
 \qquad(1\le i\le d).                                            \qquad (2)
```

Use target $`\sum_{j=1}^g f_j`$. In each later group choose an index $`i_j`$ where the selected nonzero normal $`x_j`$ of the earlier hyperplane takes value one on $`e_{i_j}`$. Enable just $`a_{j i_j},b_{j i_j}`$ for a positive. For a negative change the second of those two to $`c_{j i_j}`$ in any nonempty set of groups. Each pair raises rank by two since the first column leaves the hyperplane and the second introduces a private coordinate. On the positive the pair sums to $`f_j`$, and **every** solution must use both, by first reading $`f_j`$ and then applying $`x_j`$. On a negative at least one required private coordinate is missing. All choices still have the same counts.

## All layers of the test

Include $`g-1`$ always enabled zero-bottom columns, and a further $`g-1`$ optional zero-bottom positions. Use the first $`\Delta`$ of the optional positions for layer $`M+\Delta`$, $`0\le\Delta\lt g`$. The enabled count is
```math
 K+(15r+1)+(r-1)+g(d-1)+2g+(g-1)+\Delta=M+\Delta .
```
After eliminating the initial units, only the first part has a dependence among the selected nonzero bottom columns. Thus full enabled rank is $`M-g`$ and nullity is $`g+\Delta`$. The units accommodate every top part, including that of $t$. On both signs all these masks satisfy (1). The precise top coordinates of a full solution are forced once the other coefficients have been specified.

Order the units, earlier columns and zero-bottom positions first, then the $g$ groups (2) in order and any remaining disabled columns last. Internal order in a group can be arbitrary. Just before group $j$, at a fixed physical cut $`p_j`$, the number enabled is
```math
 w_j=M+\Delta-2(g-j+1).                                         \qquad (3)
```
Thus every one of these is an exact live pair at anchor $`M+\Delta`$ for [the increasing guards (4)](../l3-joined-weights/supplier.md#the-true-sets-for-the-analysis) of `bef9da7ab8d39e91a80e31a690f671b8fd67a8e5`. This is one mask with all those cuts, on either sign. The normal choices can be held fixed across the whole interval.

## Complete the augmented matrix before any proposed choices

Give the nonunit columns just specified and $t$ independent uniform initial $K$ bits. Fill the remaining $`F=M-16r-18gd+1`$ positions by independent full columns, disabled on these restrictions. In particular $`K,F\ge M-P`$ and $`m-K\le P+3g`$ for all large orders. As in [the middle padding](../../reports/2026-12-29-044629-masks.md#uniform-properties-of-a-chosen-matrix), the three global conditions hold simultaneously with positive probability.

1. For each prescribed output pattern on the units and filler, there are at most $`2^{m-K}`$ possible row combinations compatible on the units. For each nonzero one, the probability on the filler is $`2^{-F}`$. There are fewer than $`2^{M/3}`$ patterns of weight at most $`M/32`$ for large $M$, by summing the binomial bound $`(e(2M+1)/i)^i`$ through that weight for positive $i$ and including weight zero. Thus the chance of a short row combination, including zero from any nonzero selection, is at most $`2^{M/3+m-K-F}`$.
2. A short dependence involving any nonunit column has probability $`2^{-K}`$ at most for each selection. The units alone are independent. The union bound is at most $`2^{M/3-K}`$.
3. For any $a$ units and $b$ other columns, after removing their $a$ pivot coordinates the remaining top rectangle is uniform of size $`(K-a)\times b`$. Its chance of rank loss at least $`s=\lceil3\sqrt M\rceil`$ from the smaller dimension is at most $`2^{-s(s-1)}`$. Indeed orient the rectangle so the smaller side is the domain, say of dimension $l$. There are at most $`2^{ls-s(s-1)}`$ possible kernel subspaces of dimension $s$ by counting ordered bases. Each is killed with probability at most $`2^{-ls}`$. For $`l\lt s`$ failure is impossible. Union over at most $`2^{2M+1}`$ subsets, including the target as an option. The resulting rank is at least $`\min(K,a+b)-s`$, sufficient because $`m-K\le P+3g`$.

All three failure estimates tend to zero. Fix a successful matrix **before** the lists, maps and test masks. No global distance claim is made about a contracted minor. This order of choices is important, since all the later tests work even when the circuit designer knows the entire completed matrix.
