# When an invertible change of questions saves reads

[Contract and converse](converse.md) · [Frozen comparison](prediction.md)

**Criterion.** A strict saving in the leading term is possible **if and only if some physical bit affects an even number of answers**. Equivalently, some column of the fixed invertible matrix $M$ has even weight. The criterion allows arbitrary overlaps among the columns.

Let $`t_M(\eta)=\lim_{n\to\infty}T_{M,n}(\eta)/(ng)`$ under the contract in the converse. The limit exists for each $`0\lt\eta\le1/20`$. For column $j$ write $`w_j`$ for its weight and define

```math
\beta_j(p)=
\begin{cases}
\binom{w_j}{w_j/2}\,[p(1-p)]^{w_j/2} & w_j\ \text{even},\\[0pt]
0 & w_j\ \text{odd}.
\end{cases}
\qquad (7)
```

Put $`\beta_*=\max_j\beta_j(1/3)`$. With $`B_M`$ the mean block sensitivity defined in the converse, the bounds are

```math
\frac{2 B_M}{g}\log_3(1/\eta)-O_g(1)
\ \le\ t_M(\eta)
\le\ 2(1-\beta_*/g)\log_3(1/\eta)+O_g(1).
\qquad (8)
```

In particular, with all columns odd the price is $`2\log_3(1/\eta)+O_g(1)`$. Otherwise the **limsup** of $`t_M(\eta)/\log_3(1/\eta)`$ is strictly below two. This decides the strict comparison without needing convergence of the ratio for every matrix. With exactly one even column both sides of (8) agree up to a bounded term, as shown below.

## Which groups can omit a measurement?

Choose one column $j$ attaining the maximum in (7) at $`1/3`$. Design a target distribution on **physical reconstruction errors**. Set $`p=1/3-\eta/4`$, and let $`(U,V)`$ be the vector $`M^{-1}F`$ split into the $`g-1`$ other positions and position $j$, where the answer errors $F$ are independent Bernoulli bits of parameter $p$. In $`M(u,v)`$ the bit $v$ occupies position $j$. All these probabilities are positive. For $`v=0,1`$ put

```math
d_v(u)=|M(u,v)|,\qquad
\Pr(U=u,V=v)=p^{d_v(u)}(1-p)^{g-d_v(u)} .
\qquad (9)
```

Call $u$ a tie when $`d_0(u)=d_1(u)`$. Then $`\theta_u=\Pr(V=1\mid U=u)=1/2`$. This equality is precisely what is needed to leave a translated physical bit unobserved. Changing $v$ complements the answers on the column support. A tie occurs exactly when half of that support consists of errors. Its probability under (9) is $`\beta_j(p)`$.

The observer can test for a tie after choosing the reconstruction of the other physical bits. It uses their **estimated** errors relative to that reconstruction. It needs neither the true answer errors nor a pilot read of position $j$.

## Two fixed lists and their costs

Let $`n_u`$ be nonnegative integer counts summing to $n$ within one of $`n\Pr(U=u)`$, obtained by rounding down and distributing the deficit. For nonties let $`k_u=\lfloor n_u\theta_u\rfloor`$. Write $`s=\sum_{u\text{ tied}} n_u=n\beta_j(p)+O_g(1)`$. The following lists are fixed in advance with fixed tie rules. Write $`H_{\mathrm b}`$ for entropy in bits.

**First list.** Measure all $`n(g-1)`$ bits other than the designated position in each group. Given these estimates, select a list entry for their reconstruction such that the sequence of differences modulo two between estimates and entry has exactly $`n_u`$ occurrences of each $u$. Such a list can cover every estimate with index length

```math
q_1\le n(g-1-H_{\mathrm b}(U))+O_g(\log n).
\qquad (10)
```

For one specified estimate a uniform independent entry succeeds with probability

```math
2^{-n(g-1)}\,n!/\prod_u n_u! .
```

Its negative binary log gives the leading term of (10) up to $`O_g(\log n)`$ by the multinomial estimate. If $`g=1`$, the first list is a singleton.

**Second list.** Now the observer knows the sequence of differences $`u_1,\ldots,u_n`$. Omit position $j$ on its $s$ ties. Measure that position in all other groups. Choose a length $n$ binary entry with exactly $`k_u`$ differences from these new estimates among positions of each nontie type $u$. No condition is imposed on the tied positions. A list working for every such pattern and partial estimate has index length

```math
\begin{aligned}
q_2&\le\sum_{u\text{ not tied}} n_u(1-H_2(\theta_u))+O_g(\log n)\\[0pt]
&=n(1-H_{\mathrm b}(V\mid U))+O_g(\log n).
\end{aligned}
\qquad (11)
```

Indeed the hit probability for a uniform binary entry is the product of $`2^{-n_u}\binom{n_u}{k_u}`$ over nonties. Ties contribute zero to the rate because their conditional entropy is one.

For either list the number of requirements is at most $`2^{ng}`$. At hit probability $z$ take $`\lceil(ng+1)/z\rceil`$ independent entries. The probability that any requirement is missed is at most $`2^{ng}\exp(-(ng+1))\lt1`$. Thus the overhead over $`-\log_2 z`$ is only $`O_g(\log n)`$ including integer ceilings. For the multinomial estimate one may use $`\log_2(k!)=k\log_2 k-k\log_2(\exp(1))+O(\log(k+2))`$ with $`0\log_2 0=0`$. All target atom probabilities in (9) are bounded below at fixed $g$ uniformly for the stated slack range, so the roundings affect the entropy terms by $`O_g(1)`$ bits for sufficiently large $n$.

Send only the two indices. Their entries form a physical reconstruction, to which the reader applies $M$. The reader needs no description of the omissions or the sequence of differences. By the chain rule, invertibility and the derivative bound $`H_2'(x)\le2`$ between $p$ and $`1/3`$,

```math
q_1+q_2\le n(g-H_{\mathrm b}(U,V))+O_g(\log n)
=ng(1-H_2(p))+O_g(\log n)
\le \lfloor ng(R+\eta)\rfloor .
\qquad (12)
```

Here $`1-H_2(p)\le R+\eta/2`$, and the last inequality holds for all sufficiently large $n$ at each fixed slack. The lists can be found by finite search under free computation. All variable control is discarded.

## Physical reads and the maximum over histories

Measure a selected bit until the absolute vote gap reaches $`L=\lceil\log_3(64g/\eta)\rceil`$, taking the majority. Before imposing the global cap, the error and mean duration for either bit value are

```math
\epsilon=(1+3^L)^{-1}\le\eta/(64g),\qquad
\mathbb E\tau=2L(1-2\epsilon)\lt 2L .
```

With a fair prior every stopped path gives odds $`3^L`$ for the majority. Symmetry transfers the same error and duration law to either truth. Each fresh block of $`2L`$ potential reads forces stopping if all are correct, so the duration has a finite second moment. Sum the drift $`1/2`$ of the signed vote toward the true bit up to the terminal displacement $`\pm L`$ to obtain the mean.

Exactly $`ng-s`$ bits are selected. Even given the first phase, the fresh durations in the second phase have the same independent laws for each fixed input. Halt the whole process at $`2L(ng-s)`$ reads and use fixed legal indices if another read would be required. For fixed slack, Chebyshev bounds the probability of this event by $`\eta/32`$ for all sufficiently large $n$, uniformly over inputs. No extra bit is needed. Since $`\beta_j(p)=\beta_*+O_g(\eta)`$, this maximum read count proves the upper scale in (8).

## Every word and every question

First consider a uniform input and the uncapped process. In a comparison word use the estimates on measured bits and the true values on omitted bits. The reconstruction error between this comparison word and the two entries has the following expected empirical distribution.

* In nontie cells, the counts for $`(u,1)`$ and $`(u,0)`$ are $`k_u`$ and $`n_u-k_u`$.
* In tied cells, the unobserved bit is fair independently of everything used in selecting the entries. Both expected counts are $`n_u/2`$.

Thus each expected count differs from $n$ times (9) by at most two. For **each** answer coordinate in the group, the expected error at a uniform group is at most $`p+O_g(1/n)`$ on the comparison word. Switching back to truth can change that coordinate only in groups with a measurement error. The expected number of such groups is at most $`ng\epsilon`$, by summing over scheduled measurements before seeing their fresh replies.

For pointwise guarantees translate all physical bits by an independent uniform public binary mask and cyclically shift the groups by an independent uniform public offset. A read is simulated on its original physical position by adding the mask bit to the reply. Use only the transformed replies for the two phases. Invert the shift at decoding and correct the answer by the corresponding coordinate of the transformed mask under $M$. For every fixed input the translated word is uniform independently of the shift. Every fixed group becomes uniform and the coordinate type stays the same. If bounded fair coins are required, approximate the shift law within total variation $`\eta/32`$ by a dyadic distribution.

For large $n$ the count rounding contributes at most $`\eta/32`$. Including timeout and shift rounding, the pointwise error is at most $`p+3\eta/32+g\epsilon\le1/3`$. This is one protocol under both caps.

## Limits and equality cases

At fixed slack all sufficiently large numbers of groups are feasible. Concatenation adds maximum read budgets and fits the joint report cap by the floor inequality. For a variable-length convention use fixed lengths for this argument, or use the [length comparison below](#length-convention). For fixed lengths, tile large instances by any feasible block of $a$ groups leaving a remainder between a feasibility threshold $N$ and $`N+a-1`$. Its cost stays bounded at fixed $a$ and slack. Thus the limsup per bit is at most the normalized optimum for each feasible block size. The infimum over block sizes gives the limit.

If exactly one column has even weight, the other $`g-1`$ singletons always change loss. On a tie for the exceptional column at most $`g-1`$ disjoint changes are possible, since $g$ would require all singletons. Otherwise all $g$ are possible. Hence $`B_M=g-\beta_*`$ and (8) matches up to $`O_g(1)`$. In particular the pair gives $`14/9`$, and a column of weight four gives tie probability $`8/27`$.


## The frozen triple

For $`(a,b,c)\mapsto(a,a\oplus b,b\oplus c)`$ the physical supports are $`\{1,2\},\{2,3\},\{3\}`$. Each size-two column has $`\beta_j(1/3)=4/9`$. Reading the second and third physical positions before deciding whether to read the first gives an upper coefficient $`2(1-4/27)=46/27`$.

All three singletons change loss exactly when all three answer errors are equal. Otherwise at most two disjoint changes are possible. Two always exist. If exactly one adjacent pair of errors agrees, use its physical singleton and the third physical singleton. On either alternating pattern, flipping the first two physical bits together changes the first and third errors, which agree. Use that block and the third physical singleton. Thus $`B_M=2+(2/3)^3+(1/3)^3=7/3`$ and (1) gives a lower coefficient $`14/9`$.

This triple allows a strict saving despite lacking an isolated pair. Adding both separate discounts would predict $`38/27`$, strictly below the lower bound. These two decisions do not require an exact optimum between the bounds.

## Length convention

The specified report can be a fixed-width string with every retained bit charged. Even if a separate convention admits any shorter length as a distinguishable report, there are fewer than $`2^{q+1}`$ strings. To see that this cannot change the limiting optimum, mix copies of any feasible block of $a$ groups under the latter convention with a small fraction of groups using the fixed-width construction at slack $`\eta/2`$. One additional bit per copy encodes the short-report choice as a fixed index. Reserving $`\lceil 2k/\eta\rceil`$ additional groups suffices for $k$ copies, since these groups save at least $k$ bits at rate difference $`g\eta/2`$. At fixed slack this costs only $`O_{g,\eta}(1/a)`$ in normalized reads as $k$ tends to infinity. Taking $a$ to infinity along the liminf of the variable-length optima bounds the fixed-length limit by that liminf. The reverse inequality holds by inclusion.
