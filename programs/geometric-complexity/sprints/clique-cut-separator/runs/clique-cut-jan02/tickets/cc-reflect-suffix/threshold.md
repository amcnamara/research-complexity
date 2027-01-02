# The inverse square root threshold for a common decrease

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Measure the additive error against the decrease itself. For a list of $u$ nonnegative products and one shift $`\epsilon\gt0`$ allow

```math
 \left|P(x,y)-\big((a(x)-a(y))^2-\epsilon\big)\right|
       \le \frac{\epsilon}{(u+4)^\alpha}.                           \qquad (16)
```

Use the integer positions of [the window test](window.md#statement), either packed or on the original reflected strings. All products are shared. The shift, the list, and its width may depend on the size. Price the actual list against (16) with its own width, even if a larger budget is available. For each fixed real $`\alpha\ge0`$ the following holds.

| Range | On the full promised rectangle |
|---|---|
| $`\alpha\ge 1/2`$ | Polynomial width is equivalent to polynomial exact width at some positive shift. The same holds for quasipolynomial width. |
| $`\alpha\lt 1/2`$ | Polynomial width always suffices, even with the **same list for all unequal words** before any promise is imposed. This works at each prescribed $`0\lt\epsilon\le1`$. |

At and above the threshold one can even demand (16) **only** on the [interior, far and balanced pairs with arbitrary exceptions](interior.md). The equivalences survive. This strengthens the tolerance there to $`\epsilon/\sqrt{u+4}`$. Similarly one can use just the [guaranteed suffix discrepancy](window.md) with the corresponding superlogarithmic or superpolylogarithmic length condition. The implication back to exact width allows the shift to decrease. No lower limit on it is used.

The threshold has a separate unconditional interpretation. If a proposed list must work on *all* distinct pairs in a common set of $M$ positions, nonnegative also on the untested diagonal, then at the endpoint it has $`u+3\ge\sqrt M`$. In particular the cheap construction below cannot be extended to the endpoint by **any** replacement that still works on all distinct pairs. The actual required and forbidden lists are disjoint, so this last lower bound is a control on the method. The exact growth decision for the actual rectangle remains open.

## Repair via a short list of rows

Set $`D_{xy}=(a(x)-a(y))^2`$, $`E=P-(D-\epsilon)`$ and $`h=u+3`$. Even if some entries are completely untested, the ordinary rank $k$ of the whole residual is at most $h$. First consider a full rectangle. For the partial version take a collection of copies as in [the missing strip argument](window.md#a-missing-strip-forced-by-the-other-copies). Require (16) only between **different** copies. Use more than $`m=h^2`$ copies. Factors are nonnegative on their respective lists, so $P$ is defined even in the missing rectangles.

We use a consequence of [Bhaskara, Mahabadi and Vakilian, Lemmas 3.3–3.4](https://arxiv.org/pdf/2310.00175#page=6). There exist $m$ actual residual rows, repetitions allowed, such that every row is a linear combination with coefficient vector $c$ satisfying

```math
 \|c\|_1^2\le \frac{mk}{m-k+1}\le \frac{mh}{m-h+1}
       =h+1-\frac{1}{h^2-h+1}\lt h+1.                             \qquad (17)
```

Here is the argument for the exact constants. For $`k\gt0`$ express the residual rows by vectors $x$ in coordinates in their $k$-dimensional span. Take $m$ vectors $`x_i`$ maximizing the determinant of $`G=\sum_i x_ix_i^\top`$ among the finite multisets. A spanning choice makes it positive. For a row $x$ put

```math
 \lambda=x^\top G^{-1}x,\qquad p_i=x_i^\top G^{-1}x_i,\qquad
 c_i=x_i^\top G^{-1}x.
```

Then $`x=\sum_i c_i x_i`$, $`\sum_i p_i=k`$ and $`\sum_i c_i^2=\lambda`$. Replacing vector $i$ by $x$ gives a determinant ratio $`(1-p_i)(1+\lambda)+c_i^2`$, at most one. Indeed after whitening by $`G^{-1/2}`$ this is the two-column determinant formula for identity plus one outer product minus the other. Summing gives $`(m-k+1)\lambda\le k`$. Cauchy–Schwarz proves (17). For zero rank use zero coefficients. Only the last equality in (17) needs $`m=h^2`$.

On the full rectangle take all columns. In the version with copies, take a copy whose rows were not selected, and use its column list. In either case, at every such column $y$ the selected residual readings $`v_i(y)`$ have absolute value at most $`\eta=\epsilon/\sqrt{h+1}`$. The residual on the desired rectangle is $`\sum_i c_i(x)v_i(y)`$. Put

```math
 \rho=\eta\sqrt{\frac{mh}{m-h+1}}\lt\epsilon .
```

To $P$ add the following nonnegative products,

```math
 \begin{aligned}
 &\left(\rho-\eta\sum_i |c_i(x)|\right)\cdot 1\\[0pt]
 &\quad+\sum_i \left(
 \frac{|c_i(x)|+c_i(x)}2(\eta-v_i(y))
 +\frac{|c_i(x)|-c_i(x)}2(\eta+v_i(y))\right)
 =\rho-E(x,y).
 \end{aligned}
```

The result is $`D-(\epsilon-\rho)`$ exactly at width at most $`u+2h^2+1`$. The strict inequality matters. A zero residual budget for the shift would give a cheap identity on every input and no separation. With tolerance $`\epsilon/(2\sqrt h)`$, taking just $`m=2h`$ gives $`\rho\lt\epsilon`$ and width at most $`u+4h+1`$.

This argument even controls the width of a universal list at the endpoint. Take one copy per position with identical row and column positions. If $`M\gt h^2`$ the correction at an unused tag would produce a negative diagonal value from nonnegative products. Thus $`M\le h^2`$. The original reflection permits $`M=2^L`$ locations, while packing already has $`M=2^{d w}`$ by considering all nonnegative arrays in unsigned width $w$ on $d$ edges. The quantifier over **all** distinct pairs is essential.

## Paying for the full comparison

On the actual full rectangle the repaired list gives an exact optimized payment. Use $`v=u+2h^2+1`$. The [packed comparison](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md) gives $`p\le v+4N`$. The [physical comparison](../../../../MODEL.md#pay-for-one-common-decrease) gives $`p\le v+6N`$, including $`2N`$ cube inequalities. Both take all encodings.

For the window theorem the condition becomes more than $`h^2`$ tags, which holds in the stated growth regimes. For the [exact-tie copies](copies.md#from-entries-to-copies) or the [interior test](interior.md#count-the-untested-pairs), replace (12) by

```math
 h^2(K+2S)\lt K^2 .
```

The same independent set proof gives enough tags. Both counting estimates dominate this change since $`\log(h^2)`$ is still polylogarithmic. The earlier lifts use width $v$ in place of the recovered width there. In the strongest interior test this costs $`v+4N_r+d`$ for packing or $`v+6N_R+O(N_r)+d`$ for the original strings. These are full smaller-grid bounds after the indicated polynomial reindexing, with the entire free gap retained. All cancellations, zero, genuine mixtures, common winner, ties and strict losses then use the [checked grid return](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md). Every exact list passes (16) at the same shift before recovery. This proves both directions at and above the threshold. There is no precision or generator claim for the selected rows of an arbitrary real list.

## A cheap payment below the threshold

Use $L$ fold digits, actual raw bits or the packed complemented Gray digits. Let $H$ be their Hamming distance. Keep the normalized squared distance minus $H$ at width at most $`4L`$ by the fold telescope. For one subset $B$ of positions define $`f_B`$ to be the mismatch of the two parities on that subset. For each partition into $B$ and its complement use

```math
 H-\epsilon(f_B+f_{\bar B}).
```

This is nonnegative on **every** pair, even when $`\epsilon=1`$. The two parts use disjoint bits, so the two fees together are at most $H$. To see the width, process each part separately in increasing order. If $g$ is the current bit mismatch and $`p,p'`$ are the preceding and updated parity mismatches in that part, use

```math
 (1-\epsilon)g+\epsilon(g+p-p')=(1-\epsilon)g+2\epsilon gp.
```

This is nonnegative, and at most four products suffice per bit by grouping on the row bit and its preceding row parity. Summing gives exactly the displayed expression since the initial mismatch of empty parities is zero.

Choose $s$ independent uniform subsets. For a fixed nonempty set of differing bits, a single partition charges either exactly one for an odd number of differences, or zero and two with equal probabilities for an even number. This follows by toggling the membership of any one differing bit. The centered fee is therefore zero or a fair sign. For $`t\gt0`$ its average deviates from zero by more than $t$ with probability at most $`2\exp(-st^2/2)`$, using $`\cosh z\le\exp(z^2/2)`$. The fee depends only on the difference pattern. There are fewer than $`2^L`$ nonempty patterns. Some **one** choice of subsets has error at most $`t=2\sqrt{(L+1)/s}`$ on all of them.

Average the associated lists and add the retained correction. This costs at most $`u_0=4L(s+1)`$ products, with absolute error at most $`\epsilon t`$ on every distinct pair. For any fixed $`0\le\alpha\lt1/2`$ take $`s=\lceil L^a\rceil`$ with $`a\gt(1+2\alpha)/(1-2\alpha)`$. Then $`t(u_0+4)^\alpha\to0`$. This meets (16) at the actual listed width for all sufficiently large sizes. Finite sizes can average over all subsets. The formulas apply to all suffixes simultaneously and allow any optimization of the shift within the global range. In particular they respect every cancellation and zero name in the exact prescribed lists. They supply **approximate** readings only. At a common word the construction gives zero, so extending its guarantee to the diagonal with a positive decrease is impossible.

This is nonuniform. The subset choices have $`sL`$ advice bits. Given them and a rational shift, the extra coefficients have bit lengths polynomial in $`L,\log s`$ and the length of that shift. Computing the prefixes and radii for every listed coefficient at a given input takes polynomial bit work in the advice length, $L$ and shift length by direct summation. The existence argument supplies no deterministic generation bound for the advice.


## Comparison and verification

The row selection calculation uses [Tight Bounds for Volumetric Spanners and Applications, Lemmas 3.3–3.4](https://arxiv.org/pdf/2310.00175#page=6). For random parity testing see [Moore and Russell, introduction](https://arxiv.org/pdf/1205.6218v3#page=1). For the perturbed diagonal control compare [Alon, Section 2](https://web.stanford.edu/class/cs114/readings/JL-Alon.pdf#page=2). The margin is relative to the proposed decrease and the listed width. The application here is the nonnegative repair with strict reserve, including a missing copy, and the routing through complementary sets at every allowed shift. All proof steps needed for these claims are given above.

I checked the primary determinant and parity comparisons and queried the public semantic index and offline academic graph for volumetric spanners, polyhedral approximations of the second-order cone and small bias. See [the earlier coverage limits](context.md#sources-and-verification). Searches by `2310.00175` and its arXiv DOI yielded 32 indexed S2AG references and six indexed S2AG citations. For `1205.6218` and `10.1137/130934490` the cited and citing searches returned no indexed links. I did not verify a separate published edition of the former. No priority or independent verdict.

[Threshold.lean](Threshold.lean) checks the sum of swap inequalities, the coefficient budget, the strict endpoint reserve, the nonnegative sign split and the parity step. All five declarations at trust zero in Lean 4.19.0 report only `propext`, `Classical.choice` and `Quot.sound`. The determinant identity, choice of spanning rows, counting and probabilistic existence remain hand proofs. [threshold.py](threshold.py) checks 788 two-dimensional determinant substitutions, 3,456 signed payments and 86,870 partition cases through eight bits. It includes the maximum shift and small dyadic shifts.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/threshold.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Threshold.lean")
```
