# A single shared correction can require a quadratic number of new readings

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author obstruction with an exact price and an escape**
[Internal rule](internal.md) at `ab0afd75df93e8a63ed03f87f74486982b46e725` · [Preceding handback](../ir-minority/result.md) at `8be8fb880225435466488cd68ab1913381ec0090`

## 1. Quantifiers

Take any homogeneous graph of size $M$ for $`h_m`$ at all prices, including a minimum. Put $`D=D_m`$, $`k=\lceil2\log_2(m+1)\rceil`$, $`n=m-k`$, $`p=\lfloor n/2\rfloor`$, $`a=D-D_n`$ and $`R=\binom p2-1`$. Use the spanning list $`0,e_1,\ldots,e_p`$ with the first $p$ retained labels called $x$ and another $p$ called $y$. We give an equivalent supplied graph of size

```math
 P=M+N,\qquad N=6a+4D+2R+3 .
```

Select just $`0,e_1`$ from the list, with base coefficient $`-1`$. The conclusions hold throughout sufficiently small relative neighborhoods of the two square prices, hence at generic points of the **new** graph. We allow one specified common preprocessing of the derivative inputs costing one additional comparison. This is an all-price identity proved below.

* At least $`2R`$ comparisons are hit exactly once. After signed substitution **one** missing scalar reading, entering one more comparison and the linear output, suffices to restore the exact child. Its dimension modulo all proposed surviving hinge values and raw inputs is one.
* Let $V$ be their span including the common preprocessing. For **any** graph producing the correct scalar, write $U$ for the span of its comparison readings, raw child coordinates and the common preprocessing, whether or not the latter is used. Then

```math
 \dim((U+V)/V)\ \ge\ R .                                         \qquad (1)
```

No tap in $V$ is required to be preserved. The new graph can change order, inputs, signs and coefficients, use arbitrary earlier helpers, and ignore the old scalar. In particular, if $j$ surviving comparisons now supply readings outside $V$ and $r$ additional comparisons are used, $`j+r\ge R`$. Reassigning a surviving comparison costs no extra slot. There is no assertion $`r\ge R`$ when such changes are allowed.

* Equality in (1) is attainable by correcting the input before its next comparison. For the space $W$ of [internal (2)–(4)](internal.md#2-sum-the-errors-before-requesting-any-signals), $`\dim(W/V)=1`$ but the exact minimum number $e$ of additions outside the evolving joint space is $`R-1`$, with freedom to include the indicated gaps in the library. This is an obstruction to pricing an internal correction by the number or rank of its requested signals, even with full linear reuse and after summing cancellations.

The measured space depends on the supplied representation. The excess $N$ is $`o(M)`$ at a minimum by the [reviewed counting bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. It can exceed the whole loss under investigation. Section 6 charges it and exhibits the local simplification. The claim is about this pair from a spanning list. Other sublists and a true minimum remain open.

## 2. Make two directional inputs agree at zero

Write $`q_j=-(U_{\rm reg}-j x_1)^2`$ in price coordinates for $`j=0,1`$. The completion sets $`F_j`$ consist of all retained words with register equal to $`j x_1`$. For each $j$, a linear projection $`T_j`$ sends a price to its restriction to the completion, extended by zero on auxiliary entries. Concretely substitute $`z_0=jx_1`$ and all higher bits zero, and reduce squares. For a price $w$, $`d=w-T_jw`$ vanishes on that completion. Its $a$ free coordinates are exactly those involving the register. Denote the unique such normal with a unit free coordinate $l$ by $`b_{jl}`$.

Here is an explicit basis of this normal space. Reserve the single $`z_0`$ as last index, write $`\eta=1/(2a)`$, and put

```math
 B_{jl}=q_j+\eta b_{jl}\quad(l\ne{\rm last}),\qquad
 B_{j,\rm last}=q_j-\eta\sum_{l\ne{\rm last}} b_{jl}.
```

Each $`b_{jl}`$ evaluates to a difference of two bits. Thus each basis price is zero on the completion and strictly negative off it, by the unit margin of the square. The last free coordinate is $`-1`$ for every basis price. In $`d=\sum_l\beta_l B_{jl}`$ the sum of the coefficients is therefore $`-w_{z_0}`$, and the other free coordinates give all differences $`\beta_l-\beta_{\rm last}`$. This proves the basis claim and gives a free linear implementation. At $`q_j`$ every coefficient is $`1/a`$.

Compute

```math
 c=2H(\min_l\beta_l),\qquad
 \beta'_l=\beta_l-H(\beta_l)+H(\beta_l-c),\qquad
 \Psi_j(w)=T_jw+\sum_l\beta'_l B_{jl}.
```

This costs exactly $`3a`$ comparisons. If any coefficient is nonpositive, $`c=0`$ and nothing changes. Otherwise the original and modified coefficients are all nonnegative. In either price, on each fixed retained word the completion attains its prescribed score and no other register word does better. Hence $`h_m(\Psi_j(w))=h_m(w)`$ for all $w$.

Near $`q_j`$ all coefficients are positive and smaller than $c$, so $`\Psi_j=T_j`$. Near $`q_{1-j}`$ the map is the identity. Indeed its residual for completion $j$ is positive on a word with $`x_1=1`$ completed according to $`1-j`$, so some coefficient must be negative. Use $`\Psi=\Psi_1\circ\Psi_0`$. On the normal cone near each respective square the center is sent to zero, since the price is zero on the completion containing the all-zero word. The directional input $`Lu=(u,0)`$ is unchanged at both centers and in the base. More strongly, on this direction every coefficient calculation in either stage has zero increment since $`T_jLu=Lu`$. Every internal comparison acting on those coefficients therefore returns zero in the signed combination as well.

## 3. Isolate a genuine maximum on pairs

For now denote the transformed parent price by $w$. Take a reference price $q$ with singles $3$ on the $y$ labels and $`-1`$ elsewhere, pairs $`-2`$ within $y$, one extra pair $`x_2 z_0`$ priced $`-1`$ and all other pairs zero. The winning words have exactly two $y$ labels and no others. Indeed $l$ chosen $y$ labels contribute $`3l-l(l-1)`$, with unique maximizing count two and unit gap. Any outside bit loses at least one. Both preprocessing maps act as the identity on a neighborhood of this price. For each map the sum of basis coefficients at $q$ is one, but $`\beta_{x_2z_0}-\beta_{\rm last}=-1/\eta`$, impossible for nonnegative coefficients. Thus this part of the parent is actually used.

Write $`t=w_{y_1}/3`$, $`\delta=1/(16D)`$, $`v_i=w_i-tq_i`$ for each price coordinate $i$. Compute a margin, a price for the old copy, and two scalar candidates

```math
 \begin{aligned}
 d_*&=H\left(t-16\sum_i\big(H(v_i-\delta t)+H(-v_i-\delta t)\big)\right),\\[0pt]
 w'_i&=H(w_i-4d_*)-H(-w_i-4d_*),\\[0pt]
 F&=h_m(w')-4D d_*,\\[0pt]
 S&=\max_{b\lt c}\big(w_{y_b}+w_{y_c}+w_{y_b y_c}\big).
 \end{aligned}
```

The supplied output is $`S+H(F-S)`$. When $`d_*=0`$ we have $`w'=w`$ and $`F=h_m(w)\ge S`$. Otherwise $`t\gt0`$ and $`\sum_i|v_i|\le D\delta t+t/16=t/8`$. Every score changes by at most this much relative to $`tq`$, so the unit gap at $q$ gives $`S=h_m(w)`$. Each trimmed coordinate changes by at most $`4d_*`$, whence $`F\le h_m(w)`$ by the same score bound. This proves correctness everywhere, with one old copy and arbitrary internal cancellations. Near $q$ all deviations lie strictly in the dead interval, $`d_*=t`$, every $`w'_i=0`$ with strict slack in both hinges, and $`F=-4Dt\lt S`$.

## 4. A pair of controls and the exact mixed input

Prepare $`\alpha=-w^{\rm raw}_{z_0}-w^{\rm raw}_{x_1 z_0}`$ from the original parent price before preprocessing. Use $`A=H(\alpha)`$, $`B=A-\alpha`$, at cost one. Near $`q_0`$ only $A$ is positive and near $`q_1`$ only $B$ is positive. Use any binary tree for $S$, writing each internal maximum of $l,r$ as

```math
 r+H\big(H(l-r+A)-A+B\big)-B .
```

By the [two-control identity](internal.md#4-the-first-changed-branch) every node is the true maximum for every parent price. The total added cost is $`6a`$ for preprocessing, one for controls, $`4D+1`$ for the margin and trimming, $`2R`$ for the tree and one for the last hinge. All linear operations, including the two shares of $S$, are free.

After the retractions, each of the two derivative graphs and the base can pass the following common input into Section 3 instead of $`Lu`$.

```math
 \widetilde L(u)_{\rm ret}=u,\qquad
 \widetilde L(u)_i=-H(u_{y_1}/3)
 \quad\text{on all register singles and } x_2z_0 ,
```

with all other auxiliary prices zero. **Charge one shared comparison.** This local change is made on the child before combining. It is legal because the center of the entire ordinary computation after retraction is zero, either individual controlled tree takes ordinary maxima on every input direction, every completion has score at most its retained score at this new input and register zero attains equality. The controls still receive zero directional increments. The new input is used after the retractions only. Imposing this penalty on the initial directions at the exposing prices would lack the same justification.

All ordinary Section 3 comparisons have zero inputs at the centers apart from the internal controlled tree operations. At each tree node both child values are zero at both centers. The first hinge is strict positive just at the first center, the second just at the second. Thus their physical slots **both take the identity** on their updated inputs in the combined graph. Each maximum returns its left input, so the whole tree returns one fixed leaf $l_0$. All other computations use the displayed common price, and the actual combined output is

```math
 l_0+H(F-l_0).
```

The true output uses $S$ in both positions. Restoring $`S-l_0`$ before the last comparison changes its gap by $`-(S-l_0)`$ and the direct linear contribution by $`S-l_0`$. The comparison is then evaluated afresh at this corrected input, including on the transition and outside the patch. This proves correctness for every price.

In [internal (2)](internal.md#2-sum-the-errors-before-requesting-any-signals) use all proposed surviving hinges at their ideal aggregate gaps, with zero shifts. In the tree the first aggregate hinge value is the true input difference, the second its positive part. Indeed the base and one of the two probes cancel at the first hinge, and all three executions agree at the second. After eliminating both linear slots, the value reaching the root differs from the desired one by exactly the leaf discrepancy. There are no other outgoing uses of the tree. The only nonzero demands are the two opposite readings just computed. All retraction and control hinge values on the child are zero. This checks the cancellations before assessing the price of the correction.

## 5. A lower bound even when the scalar is the only requirement

Use the retained part of $q$ as a child test price. The new input is then exactly $q$. Every generator of $V$ is affine in a neighborhood there. The preprocessing readings vanish, the common penalty is linear, all margin and trimming hinges have fixed branches, the old copy receives zero identically and the last **hinge** is identically zero. The same local observation holds for the uncorrected last hinge. It is important to separate the last hinge from the still missing linear contribution of $S$.

Vary the $R$ pair prices other than the fixed leaf independently, holding all other coordinates fixed. Locally the scalar is

```math
 4+\max(0,u_1,\ldots,u_R)
```

in these increments. Thus $`S-l_0\notin V`$ and $`\dim(W/V)=1`$.

Now take any successful graph and process its comparisons in order. Keep a hinge only when it is independent modulo $V$ and all previously kept hinges. Otherwise replace it **locally** by an affine function and a linear combination of earlier kept hinges, since all functions of $V$ are locally affine. Use one neighborhood common to the finite list. This yields a local realization with exactly $`\dim((U+V)/V)`$ hinges. No generator of $V$ has been assumed available to the original graph for free. The argument relaxes the lower bound by permitting every affine reading in this neighborhood.

Take its directional derivative at the test price on the indicated $R$ coordinates. Strict gates disappear. For the tied hinges collect the raw parts of their derivative gaps into a matrix $`B_*`$. On its kernel every derivative hinge vanishes by induction. The output there is a linear bypass $`b_*`$ and must dominate zero and every coordinate. Applying this also to the opposite vector forces $`b_*`$ and then all coordinates to vanish. Hence the matrix has at least $R$ rows. This proves (1) for arbitrary changes, including discarding every old internal function. The kernel argument also works with biases in the local graph.

Computing the ordinary tree costs exactly $R$ hinges, after which every prescribed surviving hinge and the scalar can be built as in Section 4. This proves sharpness of (1). In the generation rule include the ordinary tree gaps and ordinary surviving gaps. The space generated by this realization is contained in the sum of $V$ and the $R$ new outputs. To avoid extra choices use just that realization as the complete library, or always prefer its ready outside additions. In the latter case every other step stays in its span since $W$ lies in it. Hence $`e\le R-1`$ and the reverse bound follows from (1) and $`\dim(W/V)=1`$. In addition, the minimum cost of making all of $V$ and the scalar available is $`\dim(V/L)+R`$ beyond the common input span $L$, by the dimension lemma. Scalar-only graphs can omit dimensions of $V$.

## 6. Full price and escape

Let $b$ be the number of uniquely hit comparisons in the retractions and control. The control is strict at both centers and only the preprocessing can add such hits, so $`0\le b\le6a`$. The paid corrected graph, retaining all other slots without rank pruning, costs

```math
 M'=M+N-(2R+b)+1+R=M+6a-b+4D+R+4 .
```

This gives no net loss from $M$. Against the supplied graph some savings are real. Against an original minimum the excess must be subtracted. Dropping the retractions on the child and bypassing the entire construction instead allows any ordinary derivative of the original graph. Replacing every double hinge by its exact local identity **before mixing** keeps $R$ ordinary hinges and loses the purported $`2R`$ unique hits. On the resulting copy both probes are tied there. There is no proof forcing these auxiliary structures on a minimum.

Thus one can need a quadratic number of directions outside the original proposed readings even for one transmitted discrepancy. They can be supplied by reusing surviving slots in a redesign. Neither rank alone nor a count of necessary new functions relative to one space settles the net price. No assertion is made for general pairs of lifts.

## Verification

[Simplex.lean](Simplex.lean) checks the two-control identity, three retraction cases, the trimming estimate and the dimension bound from the kernel condition. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. [simplex_check.py](simplex_check.py) uses seven labels with one register bit, enough for these two weights, and six retained labels. It checks 72 exact parent, base, probe and joint executions with a literal support on the small word set for the old copy. There were 24 active parent patches, 24 active child patches, 16 incorrect mixed outputs and zero failures after restoring the missing tree before the last comparison. It counted 161 added parent comparisons and 20 unique hits in this small instance. The general normal construction, all-price arguments, local span reduction, counts and rates are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-internal
python3 -B "$d/simplex_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Simplex.lean")
node graph/github_math.cjs "$d/simplex.md"
```
