# Two arbitrary masks over the convex hull of order arrays

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author proof.** Fix the number of stages $L$ and the anchor $F$ of [blocks.md](../om-outer/blocks.md). For all sufficiently large $n$, one negative polytope and one outer lift on the [direct simplex](../../../../MODEL.md) cost $`O_L(D\log D)`$ in total for the entire union

```math
 (1-\alpha-\beta)\rho+\alpha e_A+\beta e_B,\qquad
 \alpha,\beta\ge0,\quad \alpha+\beta\le1 .
```

Here $`\rho`$ is any convex combination of the retained stage arrays and $F$, and $A,B$ are arbitrary masks. This is sharp by the direct order count in [blocks, section 1](../om-outer/blocks.md#1-a-large-family-of-orders) on the included stage arrays. The full simplex remains open.

## The obstruction and the new resource

For a word with bits $`s,t,v_i`$ put $`J=\sum_i a_i v_i`$. Its loss at mask $a$ is

```math
 G_a=t(1-s)+(s-t)J+\binom J2
     =\tfrac12(s-t+J)(s-t+J-1)\ge0 ,
```

also for a binary list of any weight. The zero word wins. With $`r=\lfloor n/12\rfloor`$, $`k=3r`$ and $`D=n(n+1)/2`$, every quadratic in the mask bits averaged on the mixture is a linear price reading by the $t$, $`tv_i`$ and $`v_iv_j`$ coordinates.

At arbitrarily small equal additions to $F$, take opposite choices on each of $r$ outside pairs. The singleton means are constant. In mode $`(0,1)`$ select one pin in $F$ and a literal on each of three outside pairs. The loss equals the total added mass times the indicator of agreement up to complementation. A common negative winner thus costs cubic width by the [triple rectangles](../om-kernel/triples.md#four-columns-per-triple). This rules out all singleton-difference bodies, including [the one-addition construction](../om-outer/join.md#3-application-and-first-failure).

We use pair readings within two parts separately. Selector pairs have a small uncertainty. When both additions together are too light to dominate it, the stage losses themselves cover the uncertainty.

## Sufficient conditions

Partition labels into two nonempty sets $N,S$. Group $S$ into disjoint selector pairs. Write $b$ for the number of these pairs touched by the word. Set $`W=2b-1`$ for $`b\ge3`$ in mode $`(0,1)`$, zero otherwise. Split a row into a base subdistribution, mass on $F$, and two additions of total mass $`h=\alpha+\beta`$. Fold any copies of $F$ into its mass. Write $`\xi_i(a)=|a_i-F_i|`$. The following suffice.

* The base loss **minus** $`\gamma W`$ has fixed nonnegative factors of width $`b_0`$, where $`\gamma\ge0`$ may depend on the base.
* Among $P$ fixed lists of linear price readings, one gives all $`x_i=\alpha \xi_i(A)+\beta \xi_i(B)`$ and within-part readings $`p_{ij}`$ of $`\alpha \xi_i(A)\xi_j(A)+\beta \xi_i(B)\xi_j(B)`$, exact in $N$ and with absolute error at most $`\gamma/8`$ in $S$. Take $`p_{ii}=x_i`$.

Then the two lifts together cost $`b_0+O(Pk^2)`$. For the arrays the negative body needs no pair between the parts. We first verify the hypotheses.

**Readings for the arrays.** Let $`\delta_l`$ be the mass of stage $l$, $`\delta=\sum_l\delta_l`$, $`\epsilon=2^{-20}`$, $`\gamma=8\epsilon\delta`$. Use all selectors for $S$. The base consists of the weighted stages. For each stage fix three of its positive position labels. For each possible restriction of both additions to these three coordinates fix a unit vector $z$ orthogonal to both restrictions. The reading

```math
 m\,\mathbb E (z^\top a_{\rm three})^2
```

equals $`\delta_l`$ for the matching choice. Only that stage contributes, with diagonal moment $`I_3/m`$ since it picks one positive position uniformly among $m$. There are at most $`2^{6L}`$ joint choices. Subtract the indicated stage masses times template moments from the observed flipped moments. The anchor contributes zero. Within a stage all singletons and all pairs in $N$ are fixed. For a pair in distinct selectors the probability is half the probability that the two specified literals have equal bits, by reversal. Relative to a fixed retained template each bit can change on at most an $`\epsilon`$ fraction of ordered pairs by the short blocks. Thus the pair error is at most $`\epsilon`$ per unit mass. Pairs within a selector are fixed. The positive position submatrix alone has rank $m$ in a stage.

**Reserved loss.** Use the product of permutation hulls and intervals in [blocks, sections 2–4](../om-outer/blocks.md#2-information-needed-for-the-outer-lift). Its all-word proof applies unchanged when $`W=0`$. For $`b\ge3`$ choose just one selected literal from each touched pair and write $Y$ for their hits. Each triple hits simultaneously with probability at least $`1/128^2=64\epsilon`$ by going from the last common oriented color to the first. Each color class in this triple has at least $`s_0/128`$ members in a group of size $`s_0`$. The actual mode $`(0,1)`$ loss is at least $`(3/b)\binom Y3`$ pointwise since $`J\ge Y`$. At any rank vertex the intervals change each signed pair probability by at most $`4\epsilon`$, with zero net change for a pair involving a double selection. Hence throughout the product the loss per unit mass is at least

```math
 \epsilon\left(32(b-1)(b-2)-4\binom b2\right)
 \ \ge\ 8\epsilon(2b-1).
```

The difference in units of $`\epsilon`$ is $`30(b-3)^2+70(b-3)+12`$. Thus even the reduced affine losses are nonnegative on the product. Duality expresses each as a nonnegative combination of its lift slacks and a constant. At each retained array take a fixed lift and mix those slacks by the actual masses. This gives $`b_0=O_L(D\log D)`$ by [Goemans, Theorem 3 and the stated sorting bound](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4).

## A bounded list of sign choices

For each list of readings include all three values

```math
 u,\quad u+v,\quad 2u-v,\qquad
 u=\max_i x_i,\quad v=\max_i\min(x_i,u-x_i)
```

as trials for $h$. One is correct. If the flipped supports intersect, or only one mask has positive mass, use $u$. Otherwise for $`\alpha\ge\beta\gt0`$ both supports are nonempty, $`u=\alpha`$ and $`v=\min(\beta,\alpha-\beta)`$. Use the last two alternatives to cover both cases.

In a part use the correct trial, assuming $`h\gt0`$. Always use $N$. Use $S$ only when $`h\ge\gamma`$. Put

```math
\begin{aligned}
 R_i&=2x_i-h,\quad d_i=\min(x_i,h-x_i),\quad d=\max_i d_i,\quad
 [y]_c=\max(-c,\min(c,y)),\\[0pt]
 C_{ij}&=4p_{ij}-2x_i-2x_j+h,\qquad
 U_i=R_i-[R_i]_{h-2d},\\[0pt]
 V_i&=\left[\max_j\big(3j d_j+[C_{ij}]_{d_j}\big)-\max_j 3j d_j\right]_{d_i}.
\end{aligned}
```

Here $i,j$ are positive label indices in that part. Include two copies of $`R_i`$ and the two lists $`U_i\pm V_i`$. **Each positive addition can use a distinct list in each used part**, with the sign of its flipped bit (positive for one) and magnitude at least half its weight.

Indeed, take $`\alpha\ge\beta`$. With a single positive addition or identical bits throughout this part, use the copies of $`R_i`$. Otherwise $`d_i=\beta`$ exactly on disagreements, zero elsewhere. The largest disagreeing index $j$ wins both maxima for every $i$, since clipping limits perturbations to $`\beta`$ and the gap is at least $`3\beta`$. On two disagreements the true sign product summed over both additions is $`\pm h`$, with observed error at most $`h/2`$. Thus $`V_i=\pm\beta`$ on disagreements, positive exactly when $A$ has equal flipped bits at $i,j$. It is zero elsewhere. Meanwhile $`U_i`$ vanishes on disagreements and gives the common sign times $`2\beta`$ elsewhere. Assign the two signs according to the bit of $A$ at $j$. If $`\alpha\gt2\beta`$, use $`R_i`$ instead for the heavier addition, with margin at least $`\alpha-\beta`$. This proves the assertion including ties of weights. The pairing of the lists in the two parts can depend on the row.

## One negative polytope, all joint columns

For **every** trial, including wrong ones, take the expressions in both parts, writing minima by negation. For a sign entry $`f_i`$ include a terminal maximum of zero and $`L_i=2k(1-2F_i)f_i`$. This restores actual bits. There are $`O(Pk^2)`$ alternatives in all, including the pair clippings and the maxima over $j$.

Use the [terminal lift](../om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests) with unit terminal masses. Explicitly write the maxima in dependency order as $`H_j=\max_l(u_\lambda(q_{jl})+\sum_{i\lt j} a_{jli}H_i)`$. Include one nonnegative variable $`z_{jl}`$ per alternative, with equations and image

```math
 \sum_l z_{il}=B_i+\sum_{j\gt i,l}a_{jli}z_{jl},
 \qquad q=\sum_{j,l}z_{jl}q_{jl}.
```

In reverse order set $`T_i=\sum_{j\gt i} (1+2T_j)\max_l|a_{jli}|`$ and $`B_i=1+T_i`$. Totals lie in $`[1,1+2T_i]`$ by induction. The lift is thus nonempty and bounded. The image $Q$ is the hull of choices putting each total on one alternative. Indeed choose independently with probabilities given by feasible fractions. Each total depends only on later choices, so expectations reproduce every entry by induction. Fix one such preimage per vertex of $Q$.

The alternative gaps (maximum minus alternative) paired with these fixed columns $z$ give $`\sum_i B_iH_i-u_\lambda(q)`$ by cancellation. This attains zero by choosing maximizers, hence gives precisely the actual deficit. At terminals the two gaps are $`\max(0,L_i)`$ and $`\max(0,-L_i)`$. For an assigned list and mask $a$ of weight $w$ reduce the gap for the **wrong** bit by $`kw`$. It stays nonnegative by the sign bound. No unused gap changes.

Let $y$ replace each assigned bit of $a$ by the corresponding terminal choice of the column, leaving other bits unchanged. For $`e_i=|a_i-y_i|`$, after taking out the weight $w$ we owe

```math
 G_a+k\sum_i e_i
 =G_y+\sum_i(e_i+(s-t)(a_i-y_i)v_i)
 +\sum_{i\lt j}(e_i+e_j+(a_i a_j-y_i y_j)v_iv_j).
```

The brackets are nonnegative by bit differences. There are only $`O(P)`$ combinations of assigned lists for one mask since both parts use the same trial. For each combination, use two true-bit indicators per singleton and four per pair, with the bracket values as column functions, as in [DENSE](../om-dense/segments.md#one-set-of-factors-including-inconsistent-columns). This also works for unassigned bits since their true values are among those indicators. When both parts are assigned $`G_y`$ is a nonnegative column function. Pay the reserved $`\gamma W`$ separately.

**When $`h\lt\gamma`$**, pay $`(\gamma-h)W`$ separately and include $W$ with $`G_y`$ per unit added mass. Only the bits in $S$ remain true row bits. For $`b\le2`$ use indicators of their pattern on the touched pairs, one list per set of at most two pairs, restricted on the column side to that exact set. This takes $`O(k^2)`$ slots since at most four bits matter.

For $`b\ge3`$ let $R$ count the column hits in $N$ and $Y$ count true hits on selected labels in $S$. Expand

```math
 G_y+W=G(R)+W+(R+s-t)Y+\binom Y2 ,
```

where $`G(R)`$ is the mode loss at $R$. Only mode $`(0,1)`$ at $`R=0`$ has a negative coefficient. There the constant and linear terms together are $`2b-Y`$, the number of selected misses plus $`2b`$ minus the number of selected labels in $S$. Thus constants, bit and complement indicators and pair products suffice throughout. Multiplying by the weights and summing gives the claimed cost, including the separate anchor slot. With $`h=0`$ leave all gaps unchanged and pay $`\gamma W`$ directly.

For each row choose any successful representation. The same column matrix works even when representations disagree. With row factors $`c_\lambda`$ take the outer lift

```math
 Z\ge0,\qquad u_\lambda(y)+c_\lambda^\top Z=h_Q(u_\lambda)
```

using a basis including right sides. Each fixed column witnesses its sum of a word point and a vertex of $Q$. Convexity gives containment of $`C_n+Q`$. The zero word and a winning vertex attain the bound. This proves exact support on the union with ties and all losing sums included. Extra optimizers are allowed.

## Comparison and limits

Comparison at `c9e4ddef8ada2220513290f1a20f8a72733c434b`. The [GLUE rank control](../om-glue/patterns.md) and [review of the terminal lift](../om-check-patterns/review.md) allow vanishing weights. Here the rank of the stage moment grows. We use whole within-part pair tables, without assuming that the few projected observations in [GLUE's fiber obstruction](../om-glue/fiber.md#common-projected-moments) suffice. That obstruction uses the full simplex. The present proof requires the two-addition sign choices and a factorization **after** reserving loss. Low-dimensional means alone do not establish these hypotheses. Already three independent additions may span all three probe coordinates.

For the full simplex, support duality on a true sum gives $`B(n)\le V(C_n)`$. There is no reverse inference here. The [fixed-order comparison](../om-outer/outer.md#6-scope-attribution-and-checks) transports the common quadratic reading space with at most one extra factor for the specified padded losses, only for a fixed old order. Neither comparison supplies the lower bound used above. See [Braun et al., Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) for finite nested polyhedra. The bound here is exact over reals, with free equations, no bit bound and no restriction on competing lifts, signed corrections or hidden fibers. Independent review and priority remain open.
