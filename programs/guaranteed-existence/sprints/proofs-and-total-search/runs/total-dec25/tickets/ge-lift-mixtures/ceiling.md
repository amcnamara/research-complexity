# The best leading bound from a fixed wordwise score

LIFT · [model and ordering transfer](transfer.md) · candidate proof

Write $`b_j=2^{-j}\binom j{\lfloor j/2\rfloor}`$. The assigned target has $`m=4^{n-1}`$ words per cell, cell masses $`(9,3,3,1)/16`$, and largest atom $`h=9/(16m)`$. The error is $`\epsilon=1/100`$ in whole-law TV.

## The claim is about certificates

For a real score $`F(u)=\sum_z f_z(u_z)`$ on subprobabilities, assume $`f_z(0)=0`$ and scalar subadditivity on nonnegative arguments summing to at most one. Allow arbitrary dependence on $z$ and $n$. Require a finite $`B\gt0`$ with $`F(wq)\le B`$ for **every** weight in $`[0,1]`$ and every normalized visible quadratic component, including limits. Define

```math
R(F,B)=\inf_{\mathrm{TV}(Q,P)\le\epsilon}\frac{F(Q)}B,
\qquad S_n=\sup_{F,B} R(F,B). \qquad (4)
```

Here $Q$ runs over probability laws. The direction is fixed before taking the infimum. A mixture with error at most $`\epsilon`$ has $`K\ge R(F,B)`$ by subadditivity and the per-label charge. Any uniform TV error estimate for this score gives at most (4). A price $`B+Dw`$ and a subsequent subtraction of $D$ from the target guarantee also fit by subtracting $`D\sum_z u_z`$ from the score. Arbitrary signed vectors after separate transformations per word are covered when the resulting scalar satisfies these hypotheses.

For $`n\ge3`$,

```math
\frac7{150 b_n^2}\le S_n\le
\frac7{150 b_n^2}+\frac1{b_n}+\frac1{2 b_{2n}}+\frac1{m b_n^2}.
\qquad (5)
```

In particular $`b_n^2 S_n\to 7/150`$. The receiving certificate [in (3)](transfer.md#what-restores-a-linear-certificate) attains the leading constant. **This bounds the power of the test.** It gives no corresponding upper bound on the minimum feasible $K$. Nonseparable transformations, scores chosen after seeing $Q$, and arguments using restrictions on which nearby laws are realizable with few labels are outside (4).

## Six pair tests and one cell test

Divide every score by its price so $`B=1`$. For cell $i$ write $`A_i(v)=\sum_{z\in i} f_z(v)`$. Use indices $`0,1,2,3`$ for $`++,+-,-+,--`$.

A shifted central slice on $j$ specified sites fixes the count of negative signs after coordinatewise multiplication by a chosen sign vector to $`\lfloor j/2\rfloor`$. The negative squared deviation of this count, times a strength tending to infinity, realizes the uniform law on the slice in closure. It is a quadratic. Independent penalties on disjoint blocks can be added. In particular, a slice on **all** $`2n`$ sites uses cross interactions.

Let $U$ be a support of this kind inside a cell or pair of cells $E$. If $`v|U|\le1`$, then $`v\mathbf1_U`$ is a normalized label with weight $`v|U|`$. Take a uniform sign translation preserving $E$ setwise. The translations act transitively on $E$ because it is a coset of a subgroup under sign multiplication. Each word in $E$ is included with probability $`|U|/|E|`$. The expected charge gives

```math
\frac{|U|}{|E|}\sum_{i\subseteq E}A_i(v)\le1. \qquad (6)
```

Here the sum ranges over cells. The averaging is over inequalities for individual labels, with no additional sampling resource.

* Inside cell zero take a shifted central slice in each block, giving inclusion $`4b_n^2`$ and $`A_0(h)\le 1/(4b_n^2)`$.
* For cells differing in one product, fix the common product by a shifted central slice in that block, leaving the other block free. Their sum at any common height $`0\le v\le h`$ is at most $`L=1/(2b_n)`$.
* For cells differing in both products, fix their common $`XY`$ by a single shifted central slice on all sites. Their sum at the same heights is at most $`J=1/(2b_{2n})`$.

All weights are legal. The largest are $`(9/4)b_n^2`$, $`(9/4)b_n`$ and $`(9/4)b_{2n}`$ respectively, at most one since $`b_j\le3/8`$ for $`j\ge3`$. Uniformity of the shifts also works when a fixed unshifted slice hits the two cells unequally.

There is a useful second consequence if the charge is **absolute**. Even dropping subadditivity, (6) holds in absolute value. In a triangle of three cells, twice any one score is the sum of its two incident pair sums minus the opposite pair sum. Each triangle uses two prices $L$ and one $J$. Evaluating separately at the four target heights gives $`|F(P)|\le4L+2J`$. This square-root ceiling needs only a wordwise formula and an absolute charge. With subadditivity, [the stronger constant obstruction](transfer.md#obstruction-even-with-nonlinear-word-scores) applies.

## The loss allowed by TV

Return to one-sided charges. Write $`a=A_0(h)`$. Subadditivity gives $`A_0(h/d)\ge a/d`$ for integers $`d\ge1`$. Thus

```math
\begin{aligned}
 A_1(h/3),\, A_2(h/3)&\le L-a/3,\\[0pt]
 A_3(h/9)&\le J-a/9,\\[0pt]
 A_1(h)&\le L-a .
\end{aligned} \qquad (7)
```

A uniform change of all heavy atoms would require control of the score at the new height. Instead set $`j=\lfloor\epsilon/(2h)\rfloor`$ and $`s=j/m`$. Uniformly choose $`2j`$ distinct heavy words and delete their entire mass. Raise $`3j`$ distinct uniformly chosen words in cell one from $`h/3`$ to $h$. Both sets exist since $`0\le s\le2/225`$. Each resulting law has total mass one and TV distance $`2jh\le\epsilon`$. This construction is independent of the score. It only tests a claimed uniform lower guarantee.

The infimum is at most the expectation. By (7),

```math
\begin{aligned}
R(F,1)&\le(1-2s)a+(1-3s)A_1(h/3)+3s A_1(h)+A_2(h/3)+A_3(h/9)\\[0pt]
 &\le(2/9-4s)a+2L+J\\[0pt]
 &\le(1/18-s)/b_n^2+2L+J .
\end{aligned} \qquad (8)
```

The coefficient of $a$ stays positive, even if $a$ itself is negative. Since $`0\le2/225-s\lt1/m`$, (8) proves the upper bound in (5). Both multiplicities in the deletion test matter. Retaining the full heavy-cell score would miss the TV correction at leading order.

## The product-parity prediction

Take $`n\ge3`$ as above. The sign $`Z=XY`$ tests a union of two cells. Its symmetric clip $`G(u)=\sum_z Z(z)\min(u_z,h)`$ has exact absolute price $`h\binom{2n}n=(9/4)b_{2n}`$.

For completeness, on $`2n-1`$ signs, orient any quadratic threshold toward parity. Perturb its constant so there are no ties and the strict positive set is unchanged. If fewer than $`\sum_{k=0}^{n-2}\binom{2n-1}k`$ signs of the polynomial disagree with parity, a nonzero multilinear polynomial of degree at most $`n-2`$ vanishes at all these disagreements by dimension. Its square times the threshold polynomial has degree at most $`2n-2`$, hence zero correlation with parity by character orthogonality. The correlation is strictly positive by construction, a contradiction. This is the single-parity argument of [Aspnes, Beigel, Furst and Rudich](https://doi.org/10.1007/BF01215346). Counting correct words and reversing orientation bounds the absolute sum of parity on the positive set by $`\binom{2n-1}{n-1}`$. Fixing one sign gives twice this bound on $`2n`$ signs. Integrate the positive sets of $`wq_z\gt t`$ for $`0\lt t\lt h`$ and pass to limits. For $`w\gt0`$ the log of a finite label gives the needed quadratic thresholds, and zero contributes zero. The joint shifted central slice with sign $`Z=1`$ at height $h$ attains the bound. Its price exceeds the conjectured tensor price by the diverging factor $`b_{2n}/b_n^2`$.

The symmetric clip fails subadditivity on negative words. Keeping the full negative penalty instead gives a score at most $G$ with the same sharp **upper** price, now subadditive and one-Lipschitz per atom. At $P$ it equals $`1/4`$, and moving $`\epsilon`$ from positive to negative words loses exactly $`2\epsilon`$. This certifies $`K\ge23/(225 b_{2n})`$. Thus the original square-root prediction is realized after correcting composition. The mixed slice falsifies a linear gain by merely multiplying parity signs. The two-block proof needs the intersection of the positive cells for the two individual parities.
