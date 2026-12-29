# One mask defeats the whole family of outer projections

**GUARD · reuse · candidate.** The answer is negative for the clean outer event in the [block scan](../l3-common-laws/blocks.md#parameters-and-random-choices) at `0c3d11cfeba262dadb159f21d327160a1b84e977` and [step 1 of the joint scan](../l3-joint-operands/blocks.md) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe`. The obstruction uses the shorter **onto** requirement. In particular it applies without any need to find a common kernel support for the longer injectivity requirement.

## Statement and quantifiers

Keep [exactly (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Put $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`n=2M`$, integral $`16\le g\le\ell`$ diverging, $`h=g`$, $`m=M+2g`$. Work over the binary field. Impose full row rank on $`[B\mid t]`$, weight above $`M/32`$ for each nonzero row combination and each nonzero dependence, and rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ on every column subset $J$. On the $n$ raw permission bits require both signs of

```math
 [t\in\mathrm{span}(B_T)]\quad\text{for}\quad
 M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g.             \qquad (1)
```

In an order of the columns, let $`W_i`$ be the enabled span at cut $i$ and $`r_i`$ its dimension. An outer trial is a list of linear forms $C$ fixed before the mask. Its clean event requires at every cut

```math
 \begin{aligned}
   C_{[\max(0,r_i-s)]}&\text{ onto on } W_i,\\[0pt]
   C_{[r_i+s]}&\text{ injective on } W_i+\langle t,B_{i+1}\rangle ,
 \end{aligned}                                                       \qquad (2)
```

with next column omitted at the end. Subscripts take initial rows and $s$ denotes the surplus. We use a separate symbol for supplier size. Sufficiently many rows, including any padding used by the scan, are available. The outer lists need have no independence or structure.

**Main consequence.** Let $`s=\Theta(\sqrt n)`$. At every sufficiently large order there is one legal matrix and fixed mark such that every family of $`o(n/s)`$ outer trials, chosen with knowledge of the entire matrix, mark and promise, fails (2) in **all trials simultaneously** on some required mask of each sign. Each such mask fails at the same terminal cut and even at every one of the last $s$ cuts, irrespective of the orders used. This holds even if orders differ by trial or are selected after the mask. The same matrix also obstructs all sufficiently small constant multiples of $`n/s`$. Random lists fixed simultaneously on all words give the matching upper scale. Replacing only the number of outer trials therefore cannot save a power or even an unbounded factor under this certificate requirement.

In fact one can prescribe **any** smaller middle problem before constructing the large matrix. Every such bad family then misses an entire copy of its promised domain under one restriction by constants. The restriction is chosen after all projections but is the same for all words and both signs of the smaller problem. Its order parameter is within a fixed constant factor and for (2) its width loses just nine. This last property distinguishes the obstruction from a large number of easy exceptions.

## A simultaneous deficit of several rows

The next calculation quantifies tolerance for errors in (2). Let a failed onto test mean a rank deficit at least $k$, with $`k=1`$ for (2). Assume $`1\le k\le g`$ in the terminal construction. A separate interior construction below permits $`1\le k\le\sqrt n`$. All displayed ranges are for sufficiently large orders.

Set

```math
 P_0=16\lfloor v/256\rfloor,\qquad M_0=16P_0,\qquad
 d=\lfloor P/(64k)\rfloor .
```

Thus $`P/512\le P_0\le P/256`$ eventually. For terminal tests put $`b=\max(9,\lceil k/3\rceil)`$, $`l=0`$. For the interior construction put $`b=9`$, $`l=k`$. In both cases $`g_0=g-b`$ diverges, $`16\le g_0\le\log_2 P_0`$ eventually, and $`k-l\le3b`$. Write $`m_0=M_0+2g_0`$. Fix a binary matrix $`[B_0\mid t_0]`$ for the smaller instance on $`2M_0`$ ordinary inputs and $`m_0`$ rows. We may even use arbitrary entries at these dimensions, subject only to the stipulated weight and nullity window for the smaller masks. The two-sign control below justifies nonvacuity.

Choose $k$ disjoint bottom summands $`U_j`$ each of dimension $d$, beside the $`m_0`$ coordinates of the smaller matrix. Use

```math
 K=M-M_0-b-k(d-1)-l
```

top coordinates. The dimension used is $`K+kd+m_0=M+2g_0-b+k-l\le m`$. Pad unused bottom coordinates with zeros on the specified part of the construction. Use the following ordinary columns.

1. Include $K$ top units. Always enable them.
2. In each $`U_j`$ put $`16d`$ bottom vectors such that every hyperplane has a basis among them. For every nonzero binary normal $`x_j`$ fix one such basis of $`\ker x_j`$, always with $`d-1`$ positions. The chosen positions determine the normal since the field is binary. Other bottom components vanish.
3. Include the $`2M_0`$ ordinary columns and the separate mark from the smaller instance in their own bottom coordinates. Preserve its ordinary mask. Add $b$ enabled zero-bottom columns.
4. In the interior variant only, reserve $d$ further columns per block with the individual coordinate units in that block as bottom parts. At the chosen cut these are all still to come. Enable precisely one per block on which $`x_j`$ has value one.

The basis lists are the strong blocking sets used in [the earlier common contraction](../l3-covered-bases/matrix.md#three-parts-of-a-single-example). Indeed take $`16d`$ independent fair vectors. Failure to provide values zero and one for some ordered pair of distinct nonzero functionals costs at most $`2^{2d}(3/4)^{16d}\lt1`$. This pair test implies that the columns killed by any nonzero functional span its kernel, by extending a second independent annihilator if they do not.

Give every specified nonunit column and the mark independent uniform top parts. Fill the remaining

```math
       J_*=2M-K-16kd-2M_0-b-ld
```

ordinary positions by independent uniform full columns, disabled on these restrictions. The expression $`ld`$ counts the reserved columns. In the terminal variant the order is arbitrary. In the interior variant put all reserved positions after one fixed cut and all other positions before it.

## Verification of the large matrix

The bounds $`M_0\le P/16`$, $`kd\le P/64`$, $`b=O(g)`$ and $`k\le\sqrt n`$ give $`K,J_*\ge M-P`$ and $`m-K\le P+3g`$. The following simultaneous tests include the mark.

* There are fewer than $`2^{M/3}`$ patterns of weight through $`M/32`$ on $`2M+1`$ coordinates, by the binomial bound $`\binom Nj\le(eN/j)^j`$ for positive $j$. A short nonempty sum of columns cannot vanish using only units. Otherwise at least one uniform top part costs $`2^{-K}`$ for the sum to vanish. The failure bound is $`2^{M/3-K}`$.
* A prescribed row pattern on the units fixes the first $K$ functional coordinates. For each nonzero functional the prescribed pattern on the filler has probability $`2^{-J_*}`$. Thus any short row word, including a zero from a nonzero combination, costs at most $`2^{M/3+m-K-J_*}`$.
* Given a column subset containing $u$ units and $w$ other columns, eliminate the unit pivots. Its remaining top rectangle is uniform of size $`(K-u)\times w`$. A rank loss of at least $`z=\lceil3\sqrt M\rceil`$ from the smaller dimension costs at most $`4\cdot2^{-z^2}`$. To see this, transpose if needed so the shorter axis has size $a$. A specified $z$-space on that side is killed with probability at most $`2^{-az}`$ and there are at most $`4\cdot2^{z(a-z)}`$ such spaces by counting bases. For $`a\lt z`$ loss is impossible. Summing over at most $`2^{2M+1}`$ subsets gives rank at least $`\min(K,u+w)-z`$ everywhere except with vanishing probability. The bound on $`m-K`$ gives the stipulated third property.

Fix a successful matrix **now**. The proof permits looking at all its top coordinates and even the entire decomposition before choosing projections.

## One common restriction with both answers

For each tuple of nonzero normals choose the indicated hyperplane bases, the fixed permissions and, in the interior case, the reserved units. Leave all smaller input bits free. For a smaller promised mask of size $y$ and nullity $z$ the enabled count and rank at the chosen cut are respectively

```math
    w=M-M_0-l+y,\qquad
    r=M-M_0-b-l+y-z.                                                  \qquad (3)
```

In fact the units absorb any top corrections and the bottom summands are disjoint. At the end add $l$ to both numbers. Each added column in the interior case supplies exactly its block's missing direction. Thus the full weight is in $`[M,M+g)`$, the final nullity is $`b+z\in[g,7g]`$, the cut rank satisfies $`r\ge M-7g-l`$, and membership for the original mark equals membership for the smaller mark. Off-promise behavior never enters this implication. All lifts are constants and unmodified positive inputs. A restriction to one tuple therefore preserves **the full smaller promise**, with no input-dependent advice.

## Simultaneous choice after seeing the maps

Consider any subfamily $I$ of trials. Allow individual surpluses $`s_i`$ and nonnegative integer allowances $`a_i`$ for the number of positions before the chosen cut. For the interior version stay in the prescribed order through that cut. Put

```math
    e_i=M-7g-l-s_i-a_i,\qquad
    H_I=\sum_{i\in I}(m-e_i)=\sum_{i\in I}(s_i+a_i+9g+l).
                                                                         \qquad (4)
```

Suppose $`H_I\lt d`$, which in particular makes every $`e_i\ge k`$. Read the first $`e_i`$ forms of each trial. Extend their row space, if necessary, to an $`e_i`$-dimensional subspace $`D_i`$ of the full dual. This operation is solely for the upper bound on actual rank. It handles dependent rows. A loss for the larger row space forces at least the same loss for the original list of that length.

On each $`U_j^*`$, embedded in the full dual by zero elsewhere, consider the joint linear map to the direct sum of the quotients by $`D_i`$ for $`i\in I`$. The target has dimension $`H_I`$. Its kernel has dimension at least $`d-H_I`$. Choose any nonzero $`x_j`$ in that kernel. All $k$ extended normals are independent because their supports are disjoint. **Every** $`D_i`$ contains all of them. For the associated restriction all enabled columns up to the chosen cut are annihilated by all $k$ normals, including the free smaller bits. The mark is also killed.

Consequently the first $`e_i`$ rows have rank at most $`e_i-k`$ on the chosen span and on every subspace of it. In the last $`a_i`$ positions before the cut, rank is at least $`r-a_i`$ since each removed position costs at most one. Thus the shorter test reads at least $`e_i`$ rows. Each further row can raise rank by at most one. At **each** of these cuts, including the chosen cut, that trial's deficit is at least $k$. This proves the assertion simultaneously for all selected trials, all smaller promised masks and their two signs. For the terminal construction even choosing any subset of the enabled positions of rank at least $`M-7g-a_i`$ preserves the argument. There is no union over orders.

When the first $`e_i`$ forms are independent in the interior case, each $`x_j`$ is an actual combination of them. The $k$ selected suffix columns have the identity evaluation matrix on these combinations. Their images are independent modulo the projected cut span. Thus the missing directions can be real future increments. The argument makes no requirement that a correct decision must separately reconstruct them.

## Size of the exceptional set

Different normals give distinct masks since each selected block basis determines its normal. There are at least

```math
                  (2^{d-H_I}-1)^k                                    \qquad (5)
```

disjoint restrictions on which **all** trials in $I$ miss the indicated rank target. In particular, under the uniform choice of a tuple, the probability of missing an entire embedded problem is at least

```math
     \left(\frac{2^{d-H_I}-1}{2^d-1}\right)^k
                \ge 2^{-kH_I}(1-2^{H_I-d})^k.                        \qquad (6)
```

For equal surplus $`s=\Theta(\sqrt n)`$, $`a_i=s`$ and $`k=1`$, taking $I$ to be all $`F=o(n/s)`$ trials gives $`H_I=o(n)`$ and $`d=\Theta(n)`$. This proves the main consequence with $`2^{\Omega(n)}`$ disjoint copies. For a strict majority it is enough to take any $`\lceil F/2\rceil`$ trials. For weighted votes take any subfamily with at least half the total weight. Any predeclared menu whose entries can be selected after the mask is seen is obstructed in its entirety under the corresponding sum in (4). Sharing the same row space at the same length need only be charged once.

The one-row dimension argument is closely related to [the terminal hyperplane test](../l3-covered-bases/terminal.md#no-onto-terminal-choice) at `8afacc50c32848d7028d1e4e207f1528a80c3e32` and [the version test](../l3-shared-amplification/pressure.md#predetermined-representatives-of-every-outer-trial) at `29430da2b56417c05437786e7d5366bf33cabd8d`. Those suffice for a basic terminal counterexample after changing the row budget. Here one tuple preserves an arbitrary smaller problem, defeats the shorter **outer** ranks through many cuts, and quantifies several losses and the fraction of exceptions. This is a limitation on the certificate in (2). Whether a specific circuit gives the wrong bit on any such mask requires a further argument.

## Nonvacuity and interpretation

For concreteness one can use a smaller matrix satisfying all three hypotheses with both signs at the **same** size and nullity on **every** layer. In a top space of dimension $`K_0=M_0-g_0-1`$ enable all its units. Give $`2g_0-1`$ columns zero bottom part, and add two more columns whose bottoms are two different units in a fresh summand. The mark has bottom equal to the first such unit. Complete with independent top parts on the nonunits and mark, and independent full filler, just as above. Here $`m_0-K_0=3g_0+1`$, and the filler length is $`M_0-g_0`$, so all three bounds hold with positive probability. Enable $`g_0+\Delta`$ of the zero-bottom columns for $`0\le\Delta\lt g_0`$ and either extra column. The rank is $`M_0-g_0`$, the size $`M_0+\Delta`$, the nullity $`g_0+\Delta`$, and the chosen column controls the sign. In the outer instance we can also add up to $b$ optional zero-bottom columns, exchanging that many disabled filler positions. This changes the filler bound by just $b$. Taking $`\min(\Delta',g_0-1)`$ for the inner displacement and the remaining displacement from those optional positions gives every outer layer $`0\le\Delta'\lt g`$ at rank $`M-g`$ and nullity $`g+\Delta'`$ for both signs. All choices of normals still work together, for a fixed bank.

On this last control **alone** the permission for the first extra column is the correct positive decision, even on the closures generated by this control. Thus failure of (2) is consistent with a zero-gate correct answer. The general embedded instance in (3) is not assumed to have that simple form. A circuit paying separately to cover the exceptions must be correct on a copy of whatever smaller problem was installed. In particular the pointwise count in (5) is not a lower bound of one gate per exception.

[Family.lean](Family.lean) checks the joint constraint dimension, existence of a surviving normal, rank loss under extra rows and restriction of the span, linear postprocessing, rank displacement and the arithmetic of (3). [family.py](family.py) checks all 24,025 ordered pairs of three-dimensional row spaces in five dimensions. There are 17,360 pairs with just one common nonzero normal. It also checks 1,085 dependent-row cases, 34,720 possible appended rows, 1,715 instances with two simultaneous losses, 1,344 small positive and negative lifts and 1,536 scaling checks. In four dimensions three disjoint two-dimensional row spaces allow at most one failed shorter test for each hyperplane. Completing each list to a full basis gives injectivity on the entire space. This finite boundary control shows why the inequality on the joint codimension matters.
