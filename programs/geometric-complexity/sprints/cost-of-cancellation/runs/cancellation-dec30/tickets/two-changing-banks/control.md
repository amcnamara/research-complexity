# A minimum binary graph with both mixed sums sharp

**TENSOR · signed · adverse control.** The [walk dimensions](cells.md) and both [reference slot charges](crossed.md) can be attained by a graph of quadratic size on an established tractable family. It retains the **entire two-bank index set**. The change is a permutation of coefficient entries across the input and destination axes. That permutation is decisive. We give both the guarantee and the missing test.

## Product choices with shared data

Take $`t=q`$, $`m=bt`$ for a positive integer $b$. In particular $`b=64`$ gives the proportions of [BRIDGE (9)](https://github.com/amcnamara/research-complexity/blob/5c656217e2a859aea5b65923c7c8701a2c3900ef/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data) along a subsequence. Write $`r=s=tm`$, $`d=tq`$, $`e=m^2=br`$, $`s=bd`$. There are $d$ options $`p=(i,j)`$, $e$ data positions $`(v,h)`$ with $`v\in[b],h\in[r]`$, and $s$ marker positions $`(v,p)`$. Fix arbitrary signs $`W_{p,vh}\in\{-1,1\}`$.

Use a binary hull that is a choice among products of boxes. A feasible word is the zero word or has exactly one option $p$ active. Given that option, in each group $v$ independently choose either

* no marker and any subset of the data with $`W_{p,vh}=-1`$, or
* marker $`(v,p)`$ and any subset with $`W_{p,vh}=1`$.

Every unmentioned bit is zero. On all real prices $`x_{vh},u_{vp},Z_p`$ the support is

```math
 \begin{aligned}
 H_{vh}&=[x_{vh}]_+,\qquad B_{vp}=\sum_{h:W_{p,vh}=-1}H_{vh},\\[0pt]
 J_{vp}&=\Big[u_{vp}+\sum_h W_{p,vh}H_{vh}\Big]_+,\qquad
 f=\max\Big\{0,\max_p\Big(Z_p+\sum_v(B_{vp}+J_{vp})\Big)\Big\}.
 \end{aligned}                                                             \qquad (18)
```

Indeed the group contributes the larger of its no-marker and marker values. Every tied option, both group choices at zero gap and all available zero-price bits are retained. Their winning words generate the exposed face. This extends the [earlier option control](https://github.com/amcnamara/research-complexity/blob/9087907f83b202199f596ee833d80ce5690688dc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/order-span/controls.md) by sharing the same data across **all** destinations.

The two banks that are strict on the tests below and a final chain starting at zero together cost $`G=e+s+d`$ physical maxima. Unit signed coefficients, $`O(de+s+d)`$ affine incidences and maximum depth $`d+2`$ suffice. The graph is minimum even for signed redesign in the all-real model. Indeed zero and every option alone are feasible, option plus one marker gives each marker direction, and toggling any available bit in one of its two branches gives each data direction. Hence the dimension is $G$, and the raw rank bound of [the graph proof](crossed.md#charges-that-survive-arbitrary-redesign) applies.

## Strict banks and a tied readout

Flatten $A$ to $`\alpha_h`$ in fixed row order. Relabel the $C$ entries by $`\beta_{v,(i,j)}=C_{j,(v-1)t+i}`$. The data weights $`X_{vh}`$ range over the same open unit box throughout. Set

```math
 x_{vh}=X_{vh}+2(2\alpha_h-1),\qquad
 u_{vp}=(3r+1)(2\beta_{vp}-1),\qquad
 Z_p=-\sum_v(B_{vp}+J_{vp}).
```

Thus the data and marker bits of the comparison record are exactly $`\alpha,\beta`$ (with the specified repetitions). No advice changes the graph. All options tie the baseline, each with its unique best data and markers. Slightly decrease all option prices to get the baseline, or increase the chosen one and decrease the others to get its endpoint. These are true open continuations and the readout chain passes just the chosen hinge, or none at baseline.

The data part of option-minus-baseline differences gives a linear map $`\tilde M`$ whose entries are

```math
 \tilde M_{p,vh}=\alpha_h\big(\mathbf1_{\{W_{p,vh}=-1\}}+
                                               W_{p,vh}\beta_{vp}\big).
                                                                          \qquad (19)
```

Differentiating the crossed baseline-minus-option price difference also gives current minus other map, since the compensating option prices have derivatives $`-\tilde M`$. The offsets in **values** do not claim the correlation penalties in (1).

Every pair of bits $`\alpha_h,\beta_{vp}`$ occurs exactly once. Thus on every alternating walk, the entry vector of the sum of $`\tilde M`$ is a fixed signed permutation of that of $M$. The first term of (19) disappears. The permutation and signs work **on all cells simultaneously**, so all cycle dimensions, all singular values of a table with vectorized cycle sums as rows, and the number of comparison records $`2^{r+s}`$ on these tests are compatible with this small cost. For all signs positive even the undifferenced maps agree up to that entry permutation. Alternatively choose signs of full row rank to get a mixed difference of rank $d$ on flipping both all-zero banks to all ones. For example use a first $d$ by $d$ block of ones with diagonal $`-1`$ for $`d\gt2`$. Its eigenvalues are $`d-2`$ and $`-2`$.

## Exact slot accounting

Consider all four-corner changes across the full array of tests. Let $`e_p`$ denote an output coordinate. Use the slots of [equation (4)](crossed.md) with the baseline and option continuations just described.

* At data gate $vh$ the two forward rows are $`\alpha_h e_{vh}^\top`$ and $`(\alpha_h-1)e_{vh}^\top`$ in input coordinates. Both have zero mixed changes. The incoming backward difference vector has entries $`R_p=\mathbf1_{\{W_{p,vh}=-1\}}+W_{p,vh}\beta_{vp}`$. The two backward rows are $`(1-\alpha_h)R`$ and $`\alpha_h R`$ up to transposition. Either row has mixed changes spanning all $d$ coordinates by varying $`\alpha_h`$ and one marker at a time. At every reference just one forward row is nonzero. This gives $`b_g=d,f_g=0`$, and the raw $Q$ row also has mixed dimension $d$.
* At marker $vp$ the two backward rows are $`(1-\beta_{vp})e_p`$ and $`\beta_{vp}e_p`$. They have zero mixed variation. Its gap derivative has entries $`W_{p,vh}\alpha_h`$ in group $v$ only. Multiplying by $`\beta_{vp}`$ or $`\beta_{vp}-1`$ gives the two forward rows, each with mixed dimension $r$. Just one backward row is nonzero at every reference. This gives $`f_g=r,b_g=0`$.
* In the readout all forward rows vanish on every subbox and the backward responses are constant across settings. Both costs vanish.

Consequently at **every** reference the three full mixed sums (6)–(7) equal $`de=rs`$. For (6) one can eliminate the marker and readout gates, whose raw rows on marker and option prices form a triangular system with unit diagonal. No comparison has been copied to earn this charge.

## The failure is local

In the true allocation the two bits from $`a_i,c_j`$ at a fixed destination $ij$ yield the full $e$ by $e$ diagonal test of [equation (12)](destinations.md). In (19) only the $b$ marker bits associated to this particular option can affect it. Of its $e$ data positions, the selected left row changes only $m$ per group. The local mixed matrix therefore has rank exactly $`bm=e/t`$, since each of those bit pairs affects a different entry with coefficient of magnitude one. There is a factor $t$ shortfall. In the all-positive variant changing one bit of the flattened left bank changes at most $b$ input columns, whereas for a full-row-rank true right bank a left bit change has rank $q$. The entry permutation cannot in general be implemented by fixed changes of input and output bases.

There is a different stress test that preserves the entry allocation on a smaller family. In (18) use one group with $e$ data coordinates and $d$ markers, and all signs positive. Allow the masks to be chosen jointly. Restrict to binary banks of rank at most one $`A=ua^\top,C=vc^\top`$. Index the data mask by the entries of $`ac^\top`$ and the option mask by those of $`uv^\top`$. The same open boxes with offset bound $`3e+1`$ give the **actual** coefficients $`u_i v_j a_h c_k`$ in positions $`(i,j;h,k)`$. Zero and every coordinate matrix unit occur, hence the full mixed span. These banks form only $`2^{O(n)}`$ settings. This example tests the necessity of using many banks together even with the correct axes.

Thus the graph supplies a counterexample to adding the dimensions as if each direction required its own physical maximum. It does not realize the original family with its input and destination axes fixed, or settle the unrestricted signed lower bound.
