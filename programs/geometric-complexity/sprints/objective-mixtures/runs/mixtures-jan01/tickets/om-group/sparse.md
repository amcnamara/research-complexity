# A sparse grouped estimate with the leading gap in the exponent

**GROUP · Author result for [slack](../../../../../../OBLIGATIONS.md).** Let $`1\le h\le m`$, $`q=\lfloor m/h\rfloor`$. Use rows $A$ of size $h$ on $m$ positions and all subset columns $Y$. Let $P$ be nonnegative, with value **one on disjoint pairs**. Draw $A$ uniformly, put each position outside $A$ in $Y$ independently with probability $`1/4`$, and choose $`i\in A`$ uniformly and independently of $Y$ given $A$. Assume

```math
             \mathbb E\,P(A,Y\cup\{i\})\le 1-\epsilon,\qquad 0<\epsilon\le1 .
```

All logs in this note are natural. With no further restriction on the entries,

```math
             \boxed{\ln\mathrm{rank}_+(P)\ \ge\ h\epsilon\left(\ln(q\epsilon/16)-1/8\right).} \qquad (9)
```

The same bound holds on $h$ blocks of $q$ positions when rows choose one position per block and the mean uses this uniform row law. It prices a family of groups with one column per group by replacing the rank on the left by the **sum** of the group widths. Pad row factors by zero outside their group, retaining the common column labels across all groups. Disjoint entries originally constant and positive per row are normalized by dividing that entire row. The usual two levels $`1+\delta_A,\delta_A`$ with $`0\le\delta_A\le\rho-1`$ give $`\epsilon=1/\rho`$. In particular the bound needs no control on intersections of size at least two. The mean condition concerns precisely the displayed law.

For fixed gap and growing $h,q$, the leading constant $`\epsilon`$ in front of $`h\ln q`$ is sharp for this class of nonnegative completions. Choose $`s=\lceil\epsilon h\rceil`$. At entry $`(A,Y)`$ use the fraction of $s$-subsets of $A$ disjoint from $Y$. There is one nonnegative product per $s$-subset of the universe. Disjoint entries equal one and single hits give $`1-s/h`$. One may interpolate the two neighboring sizes for equality. The log width is at most $`\epsilon h\ln q+O_\epsilon(h+\ln q)`$ by the elementary binomial bound. This is a comparison of partial matrices, with no claim to realize these factors as an added body.

## One block

Consider a $q$-by-$`2^q`$ nonnegative table of the form

```math
               P(i,Y)=\sum_z f_z(i)g_z(Y),\qquad P(i,Y)=1\ \ (i\notin Y).
```

The products are nonnegative. First draw a uniform position $i$ and form $R$ by including $i$ and independently including every other position with probability half. Given $R$, the index $i$ is uniform in $R$. Draw $Y$ uniformly from the subsets of the complement. Then $i,Y$ are conditionally independent and the marginal column given $i$ includes each other position independently with probability $`1/4`$. Finally draw $Z=z$ with conditional probability $`f_z(i)g_z(Y)`$.

Write $`I_X=I(i;Z\mid R)`$ and $`I_Y=I(Y;Z\mid R)`$. Their sum is bounded above by $`I(i,Y;Z\mid R)`$ by conditional independence before seeing $Z$. For each triple $`R,i,z`$ with $`i\in R`$ put

```math
 r=|R|,\quad F=\sum_{j\in R} f_z(j),\quad b=\mathbb E_{Y\subseteq R^c}g_z(Y),\quad c=\mathbb E_{Y\subseteq R^c}g_z(Y\cup\{i\}),\quad w=\frac{f_z(i)b}{q2^{q-1}} .
```

Here and below subsets in these means are uniform. The $w$ form the joint probability law of these triples. On its positive support put $`u=f_z(i)/F`$ and $`a=(1-c/b)_+`$. Then

```math
 \mathbb E_w a\ge 1-\mathbb E\, P(i,Y\cup\{i\}),\qquad \mathbb E_w\frac1{ru}\le1,\qquad \mathbb E_w\frac1r=\frac{2^q-1}{q2^{q-1}}\le\frac2q.                    \qquad (10)
```

The first statement sums the positive part of each product's drop. A zero $b$ contributes no positive drop. For the second, $u$ is the posterior probability of $i$ given $`R,Z`$, so the sum cancels $u$ on at most $r$ positions. The third counts the nonempty sets $R$.

### Moving the index to the column

The row information is $`I_X=\mathbb E_w\ln(ru)`$. The column information obeys

```math
                       I_Y\ \ge\ \mathbb E_w\frac{(1-u)a^2}{8u}.       \qquad (11)
```

To prove (11), for each nonempty $S$ used as selector, the bits outside $S$ are independent fair bits under the unconditioned column law given $S$. Subadditivity of conditional entropy given $S,Z$ bounds the information below by the sum of the individual bit informations. Charge the term for bit $i$ at $`S=R\setminus\{i\}`$ to the triple above. Each such bit and selector occurs once per factor, since $`R=S\cup\{i\}`$ is determined. If $S$ is empty the desired charge is zero, since then $`u=1`$.

The joint mass of $`S,z`$ is $`(F-f_z(i))(b+c)/(2q2^{q-1})`$, and at positive mass the posterior probability of bit zero is $`b/(b+c)`$. Binary relative entropy to a fair bit is at least $`2(x-1/2)^2`$ at bias $x$, by second derivative $`1/(x(1-x))\ge4`$ and continuity. For $`0\le c\le b`$ and $`b>0`$, dropping the common denominator $`q2^{q-1}`$, the payment is at least

```math
         (F-f_z(i))\frac{(b-c)^2}{4(b+c)}
           \ge (F-f_z(i))\frac{(b-c)^2}{8b}
           = f_z(i)b\,\frac{(1-u)a^2}{8u}.
```

The equality on the right is used only on positive triples. All ignored contributions are nonnegative. This is where a small conditional row probability makes a large drop expensive.

### A bound linear in the mean gap

For every $`t>0`$ and $`r,u>0`$, $`0\le a\le1`$,

```math
 \ln(ru)+\frac{(1-u)a^2}{8u}\ \ge\ 1-\frac1{ru}+a(\ln t+7/8)-\frac{8t}{r}. \qquad (12)
```

For the fraction $`1-a`$ of the log term use $`\ln(ru)\ge1-1/(ru)`$. For $`a>0`$ apply $`\ln x\le x-1`$ to $`a/(8u)`$ and $`8t/(ra)`$, whose product is $`t/(ru)`$. Multiply the sum by $a$, rearrange and use $`a^2\le a`$. At $`a=0`$ the first inequality suffices. Taking expectations in (12) and using (10) and (11), for $`t\ge1`$ we get

```math
        I(i,Y;Z\mid R)\ge (\ln t+7/8)(1-\mathbb E P(i,Y\cup\{i\}))-16t/q . \qquad (13)
```

Keeping the right side linear allows different gaps in different conditional experiments. No assumption that each of those gaps is positive is necessary.

## Simultaneous blocks

Use the product of the $h$ disjoint experiments with independent selectors. For each full cell draw **one** factor $Z$ from the full nonnegative factorization with the corresponding product weights. Its entropy is at most the log of the width. Conditional on all the selectors, the block observations are independent before revealing $Z$. Thus the sum of their individual mutual informations with $Z$ conditional on all selectors is at most the full conditional mutual information, hence at most that log width.

For the individual information of block $j$, fix the selectors of **the other blocks only**. Average their rows uniformly over their available positions, and their columns uniformly on the complementary positions. These two averages are independent. Each full product therefore gives a product of the two averaged factors on block $j$. It works on every local cell including a single hit, since the other blocks are disjoint. It gives exactly the local joint law with the same seed $Z$ on the disjoint experiment. In particular these local factors do not change when a position is moved between sides of selector $j$. Apply (13), average the other selectors, then sum over $j$. The average of the single-hit entries is exactly the specified mean, since the hit block is uniform and all other positions off the row enter independently with probability $`1/4`$. This gives

```math
        \ln\mathrm{rank}_+(P)\ge h\big((\ln t+7/8)\epsilon-16t/q\big).
```

Use $`t=q\epsilon/16`$ if at least one. Otherwise (9) is nonpositive and holds by nonzero rank.

For all $h$-subsets of $m$ positions, partition a uniform ordering into $h$ blocks of size $q$ and a remainder. Use transversal rows, and average each column over the extra remainder bits drawn independently with probability $`1/4`$. This is a fixed nonnegative map on columns. Averaging the resulting mean over orders gives the required law by symmetry. Some partition has mean no larger. The block bound proves (9).

## Comparison

[Sinha, v1, (1.1) and Theorem 1.3](https://arxiv.org/pdf/1711.10145v1#page=4), [SODA 2018](https://doi.org/10.1137/1.9781611975031.104), uses the pointwise single-hit gap on the lopsided table. The preprint gives a binomial lower bound with lower index an absolute constant times $`\epsilon^8h`$, under a size condition on $`\epsilon^8\log(m/h)`$. Here (9) yields the sharp leading gap for fixed $`\epsilon`$ and both parameters growing, even with only the indicated mean bound. [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) concerns all rows and a uniform shift. The [previous entropy comparison](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/sharp.md), `8a1d6272621f56399a4065160fe4970feead6460`, also works with a mean gap and uses a biased selector law. Its symmetric scaling and rate are different. The present argument uses an entire row symbol and pairs each occurrence with the cost of the corresponding single column bit in a neighboring experiment.

Local history, semantic and academic comparisons for lopsided unique disjointness supplemented [the earlier record](model.md#sources-and-checks) with both Sinha identifiers above. The local history index reported staleness, the preprint had nine incoming S2AG matches and no outgoing S2AG references. Current public searches and the preprint statement were checked. Reconciliation with all later versions and priority are open. No lower bound here produces common translations on its own.

## Verification

[Selector.lean](Selector.lean) verifies the charge in (11) given the binary divergence estimate, the scalar inequality (12) and its finite averaging at the stated parameter from the three bounds (10). Three reports used only `propext`, `Classical.choice` and `Quot.sound`. [Exact tests](test_selector.py) check normalization, the mean gap, inverse estimates and quadratic payments on 20,474 position and factor combinations. They include strictly overlapping factors and zeros, 24 averaged restrictions of a coupled two-block table and the upper construction through twelve blocks. The information argument, conditioning, tensorization, application and prior comparison are by hand. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group
python3 -B "$d/test_selector.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME"/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$d/Selector.lean")
```
