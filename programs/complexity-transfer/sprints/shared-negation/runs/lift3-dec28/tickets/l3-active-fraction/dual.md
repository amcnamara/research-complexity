# A law against charging only the ordered bank

Use the [positive trials](toll.md#test-class-and-quantifiers) with costs $`c_i\ge1`$ and [convex charge](profiles.md#convex-charges-with-a-physical-budget) $`\Phi`$, including either $`\Phi(t)=1+t`$ or $`\Phi(t)=1+t^2`$ from the initial test. Put $G=16g$. The following explicit adverse law allows **all** test prices, shared preprocessing and errors. Its restriction is on the behavior of the two bits on particular links between required inputs.

## Two directed links suffice

Suppose $`x_i\in X,y_i\in Y`$ for $`1\le i\le n`$. In any proposed trial write $A,B,D=A-B$ without the trial index. Only require

```math
           A(x_i)\le A(y_i),\qquad B(y_i)\le B(x_{i+1}), \qquad (1)
```

with $`B(x_{n+1})=1`$ by convention. These are comparisons of the actual positive bits, **not** comparisons of the raw words. They need not hold for all raw wires or for both bits on the same links. Even complete access to the words in producing the two bits is allowed. Take the recurrence

```math
       z_0=0,\qquad z_i=z_{i-1}+\Phi(Gz_{i-1})/P . \qquad (2)
```

Stop the first time $`z_n\gt 1`$. If that many links exist, no such menu passes [the all-laws price test](profiles.md#convex-charges-with-a-physical-budget), including when different trials are selected for different laws.

Indeed choose slopes $`u_i`$ supporting $`\Phi`$ at $`G z_{i-1}`$, $`\beta_i=\Phi(G z_{i-1})-u_i G z_{i-1}`$, and take

```math
 w_i=\prod_{j=i+1}^n(1+Gu_j/P),\qquad
 \mu(x_i)=\nu(y_i)=w_i/\sum_j w_j .
```

Take distinct positives here, as in the application. Weights on repeated negatives can be added. The intercepts may be negative but

```math
           \sum_i w_i\beta_i=P z_n\gt P
```

by telescoping (2). Meanwhile, writing $`B_i=B(x_i)`$,

```math
 D(x_i)-2D(y_i)\le B(y_i)-B_i\le B_{i+1}-B_i.
```

Multiply by $P$, subtract $`G u_i B_i`$, multiply by $`w_i`$ and sum. Internal coefficients cancel since $`P w_{i-1}=(P+G u_i) w_i`$. The first term has nonpositive coefficient and the terminal payment is $P$. Thus the left side of the test, before normalization, is at most $P$, strictly below $`c\sum_i w_i\beta_i`$ for every $`c\ge1`$. For the quadratic case $`u_i=2Gz_{i-1}`$ the positive mean intercept ensures the slope constraint of [the original formulation](toll.md#test-class-and-quantifiers).

More sharply, omit (1). Every passing trial for these very laws has to satisfy

```math
 \sum_i w_i\big(A(x_i)-A(y_i)+B(y_i)-B_{i+1}-D(y_i)\big)
             \ \ge\ c z_n-1. \qquad (3)
```

This follows from the exact slack in the preceding sum, discarding just the initial nonpositive term. One may use (3) even if the violating links depend on the trial. For example the sum of the weights of both types of violations, counted separately, must be at least $`c z_n-1`$. No unweighted fraction of broken links is asserted.

## Exactness on the ordered demand

Conversely take just a prefix of length $m$ for which $`z_m\le1`$. Assume the menu contains, at unit price, the following ordered one-position trials. Trial $i$ turns on $A$ at $`x_i`$, $B$ at $`y_i`$ and retains both at all later points in the displayed order. Both bits start at zero. Give it probability $`z_i-z_{i-1}`$, and use zero for the remaining mass. Then $`p_{x_i}=z_i-z_{i-1}`$, $`p_{y_i}=0`$, $`q_{x_i}=z_{i-1}`$. Thus (3) of [the common mixture condition](profiles.md#convex-charges-with-a-physical-budget) holds with equality on this promise. This proves the precise threshold for this menu on the ordered demand alone.

For each of $`\Phi(t)=1+t,1+t^2,F(1+4t)`$ with $F$ from [the logarithmic profiles](profiles.md), the first overflowing index has order

```math
             \frac P G\left(1+\int_0^G\frac{dt}{\Phi(t)}\right).
```

Each step of $`G z_i`$ accounts for at most $G/P$ in the integral of the reciprocal, stopping at $G$ for the last step. The integral to one is a positive constant. For the upper estimate count the starts below one, then in each $`[2^j,2^{j+1})`$ up to $G$. There are at most $`1+(P/G)2^j/\Phi(2^j)`$ in the latter. The second term is at most $2P/G$ times the integral on the preceding dyadic interval, and rounding contributes $`O(1+\log_2 G)=o(P/G)`$. In particular $n=o(P)$ for each of these charges whenever $g$ diverges. These orders agree with the level estimates for the different charges. This calculation concerns the law test. The [exact discrete slot recurrence](order.md#a-test-by-disjoint-intervals) has no sampling constants.

## Diffuse weights of an actual large component

Use the [same installed subcube](spread.md#a-hard-product-inside-the-controls) with all small tasks at top, $`C_L`$ at top and $`C_R`$ at bottom. This time take the large task $Q$ as [the signed controller](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/control.md#a-law-that-defeats-global-positive-coverage), with all its weights selected. A fixed data mask on this slice makes the small-task summand in the score constant. Use all its score pairs $`B_j=[s\gt j]`$, $`A_j=B_j\lor([s\ge j]\land\widehat G_j)`$, positive cuts of $s$ and constants as the observed library. All signed answers are those of the actual task on their own scores. Use the positive simulations of [the paid controller](toll.md#supply-trials-by-the-paid-controller) to implement the full library at $`O(P^7)`$ gates. At this degree even separate copies fit beneath $`P^8`$. The trial criterion permits fixing this shared library first, so reading one pair has price one.

If $N$ is the number of permissions of $Q$ and $m$ its number of sockets, choose a fixed coherent row and a fixed socket with $`b_*`$ incident tuple permissions. The difference $`N-b_*-m`$ is linear in $P$ since there are linearly many sockets with multiple tuples and the number of tuples at one is a fixed constant at most the alphabet cubed. For each $`1\le i\le N-b_*-m`$ take

* $`x_i`$ containing the coherent row and any $i-1$ more permissions,
* $`y_i`$ omitting the whole fixed socket, filled elsewhere to weight $m+i$.

The choices can vary independently subject to these constraints. These are actual residual positives and negatives. In particular these changes are internal to the task. They are not a sweep over unused external padding. All **observed vectors** increase along $`x_1,y_1,x_2,y_2,\ldots`$. At a successor score the old pair has both bits one, and within the same score only the upper bit can rise from failure to success. Each success score supplies the ordered one-position trial just used.

The conclusions apply to every positive recombination of **all** these observed pairs, including gates shared across trials. They also apply directly to any trial family with raw access preserving just the two indicated links. There are $`\Theta(P)`$ available links, so (2) rules out passing the test even on a subsequence for any unbounded $g$. Additionally the ordered library forces $`\ell-O(1)`$ NOTs for any signed decision from those observations alone by [the decrease argument](order.md#a-test-by-disjoint-intervals). This last lower bound also holds with extra input wires increasing along the entire chain. No polynomial size assumption is needed for it.

Already [the positive matching witness](tiles.md#a-paid-predicate-on-each-cell) accepts all these $`x_i`$ and rejects all these $`y_i`$, for $O(P)$ gates. It breaks the first links. The [full switched construction on the restriction](tiles.md) covers the $`x_i`$ even with independent data successes, and rejects every member of $V$ at its stated physical cost. Both demonstrate the missing premise for a general lower bound. In the other direction, a successful trial on these particular laws supplies no evidence that all laws admit the same margin.
