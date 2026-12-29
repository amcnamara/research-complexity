# Projection of a uniformly ordered cycle

This is the estimate used to check [the intermediate accuracies](transition.md). The norm of a signed measure on a finite set is the sum of the absolute values of its atom weights. We use complex weights temporarily to bound coefficients. The test in the main argument is real.

## Sampling scheme and claim

Let $n$ be a large power of four and $`a=256`$. Use a list of $an$ live names and $an$ dead names with low bits in $`X=\mathbb F_2^{1+\log_2(an)}`$. Use [the split in the order test](order.md) at list length $an$. All nonconstant characters have mean of magnitude at most $`1/\sqrt{an}`$ on either list.

Partition the live names into $n$ slots of $a$ names each. A draw from slot $j$ takes a uniform name in the slot with probability $`1-p`$ and a uniform name on the **entire dead list** with probability $p$. Denote its character means by $`f_\lambda(j)`$. In particular $`f_0(j)=1`$.

Take a fixed bijection from $n$ positions to the $n$ slots. Choose a uniform single cycle on the positions. At each position draw independently from the slot corresponding to its **successor** in the cycle. Write $P$ for the law on $`X^n`$. Only the names drawn are retained in this law.

For $`T\subset X\setminus\{0\}`$ with $`|T|\le n^{1/10}`$, take complex $`z_\lambda`$ of modulus at most two for $`\lambda\in T`$, and $`0\le w\le1/2`$. Apply to the character integrals of $P$ the product over all coordinates of the following multiplier,

```math
 m(0)=1,\qquad m(\lambda)=z_\lambda\quad(\lambda\in T),\qquad
 m(\lambda)=w\quad(\lambda\ne0,\ \lambda\notin T).
```

**Claim.** A single partition of the live names works for all these parameters, all bijections and all $`0\le p\le1`$. The measure obtained by inversion has norm at most

```math
 \exp\big(O(n^{11/20}+n^{1/10}\log n)\big).
 \qquad (1)
```

It is essential here that $w$ damps the frequencies outside the small alphabet. We do not select the positions having these frequencies.

## Choosing the slots once

Write $`g_\lambda(j)`$ for the mean on just the live slot and $`h_\lambda`$ for the mean on all dead names. There is a partition with

```math
 \left|\frac1n\sum_j g_\lambda(j)g_\nu(j)-
 \frac{[\lambda=\nu]}a\right|\le 2n^{-1/4}
 \qquad(\lambda,\nu\ne0).
\qquad (2)
```

Indeed use a uniform permutation of the live names in groups of $a$. In the expectation the identical draw contributes $`1/a`$ times the mean of $`\chi_{\lambda+\nu}`$. The distinct draws have pair mean of magnitude at most $`2/(an-1)`$, by subtracting the diagonal from the product of the two sums. Thus the bias is $`O(n^{-1/2})`$. Transposing two names changes the displayed average by at most $4/n$. Expose the permutation in order. The conditional expectations for any two possible next choices can be coupled by swapping the choices, so each martingale increment has magnitude at most $4/n$. A centered variable in $[-b,b]$ has exponential moment at $t$ at most $`\cosh(bt)\le e^{b^2t^2/2}`$ by convexity and the series. Iteration for the $an$ draws and the exponential Markov bound give a two-sided failure probability at most $`2\exp(-\sqrt n/(32a))`$ for deviation $`n^{-1/4}`$. Sum over fewer than $`(2an)^2`$ pairs. Existence suffices for the test.

Put $`d=1+|T|`$. For any complex numbers $`y_\lambda`$ with $`|y_\lambda|\le5`$ form

```math
 v_j=\big(1,(y_\lambda f_\lambda(j))_{\lambda\in T}\big)
 \in\mathbb C^d,\qquad f_\lambda(j)=(1-p)g_\lambda(j)+p h_\lambda .
```

The nonconstant coordinates have empirical second moment matrix of operator norm at most $`25(1/a+2d n^{-1/4}+d/(an))\lt1`$ for large $n$. To see this, test against a unit vector, apply convexity of the squared modulus to the mixture, use the row sums from (2) on the live part and Cauchy on the dead part. The vector of empirical means of these coordinates has norm at most $`5\sqrt{d/(an)}`$ by the two list biases. Hence

```math
 \|v_j\|\le5\sqrt d,\qquad
 \frac1n\sum_j |\langle u,v_j\rangle|^2
 \le(1+5\sqrt{d/(an)})\|u\|^2
 \quad(u\in\mathbb C^d).
\qquad (3)
```

## A symmetric tensor bound

For a subset $R$ of $l$ slots let $`S_R`$ denote the tensor product of their $v_j$ averaged over all permutations of its factors, with the empty product equal to one. Use the Euclidean norm of the list of tensor entries. For $R$ a uniform subset of size $l$ we have

```math
 \mathbb E_R\|S_R\|^2
 \le \binom{l+d-1}{d-1}(1+5\sqrt{d/(an)})^l .
 \qquad (4)
```

For a direct proof let $Z$ have independent complex coordinates with uniform phases and independent mean-one exponential squared moduli. Then

```math
 l!\,\|S_R\|^2=\mathbb E_Z\prod_{j\in R}|\langle Z,v_j\rangle|^2 .
```

In the expansion of the squared modulus, phases require identical multiplicities in the two words of coordinate choices. A multiplicity $k$ contributes $k!$ by integration of the exponential density, counting the matchings between those occurrences. Thus the expectation sums the inner products of the original tensor with its $l!$ permutations, as claimed. For fixed $Z$, the average of the product over distinct slots is at most the average of the individual squared moduli raised to power $l$. This elementary symmetric mean inequality follows by replacing the largest and smallest nonnegative entries by their common average. The elementary symmetric sum cannot decrease, since only the product of the two can increase with their sum fixed. Repetition converges to the constant list by the drop in the sum of squares. Now apply (3) and expand $`\mathbb E\|Z\|^{2l}=l!\binom{l+d-1}{d-1}`$ by the multinomial formula. This proves (4).

## Conditioning a single cycle

Independently retain each position with probability $`1-w`$. On unretained positions leave all frequencies intact. On retained positions keep the constant and apply only the frequencies $`\lambda\in T`$ with factors $`y_\lambda=(z_\lambda-w)/(1-w)`$, setting all other nonconstant frequencies to zero. Then $`|y_\lambda|\le5`$, and averaging these operations gives exactly the required multiplier.

Suppose $b$ positions are retained. For $b=0$ the conditional norm is one. Otherwise expose the actual successors at the unretained positions and their drawn names. The assigned edges have no cycle, since at least one edge is missing from the single cycle. They form $b$ paths, counting isolated vertices, each ending at a retained position. The free targets are precisely the starts of these paths. The completion joins ends to starts according to a uniform single cycle of the $b$ paths. The exposed names give no further conditioning because their successors have already been fixed.

Let $J$ be the slots corresponding to the free targets. Index the paths so their starts correspond to $`j_1,\ldots,j_b`$. The array of retained character integrals after the operation is, up to permuting its factors,

```math
 U_J=\frac1{(b-1)!}\sum_{\theta\ \text{one cycle}}
 \bigotimes_{i=1}^b v_{j_{\theta(i)}} .
```

The norm of the corresponding measure is at most $`\|U_J\|`$. Indeed, its density with respect to the uniform measure has these Fourier coefficients and zeros elsewhere, so use Cauchy and Parseval. Conditional only on the number $b$, the set $J$ is a uniform $b$-subset of all slots. For each fixed underlying cycle, taking the successors of a uniform subset gives a uniform subset. Conditioning in the preceding paragraph did not change this marginal once we average over the exposed data.

## Removing the single-cycle constraint

For a permutation $`\theta`$ of $b$ indices we have

```math
 [\theta\ \text{one cycle}]
 =\sum_{\substack{I\subseteq\{2,\ldots,b\}\\[0pt]\theta(I)=I}}
    (-1)^{|I|}\,\mathrm{sgn}(\theta|_I).
```

Each cycle avoiding the distinguished index can be taken or omitted independently, with multiplier $-1$ when taken. This proves the identity also at $b=1$. For fixed $I$ of size $t$, the two independent permutation sums give an alternating average on $I$ and a symmetric average on its complement. The alternating average vanishes for $t\gt d$ by linear dependence and has norm at most $`(5\sqrt d)^t`$ otherwise. The normalization factor is $`t!(b-t)!/(b-1)!=b/\binom{b}{t}`$. By the triangle inequality, allowing every subset of slots of size $t$ for the bound,

```math
 \|U_J\|\le
 b\sum_{t=0}^{\min(d,b-1)}
 \frac{(5\sqrt d)^t}{\binom{b}{t}}
 \sum_{\substack{I'\subseteq J\\[0pt]|I'|=t}}\|S_{J\setminus I'}\| .
```

For a uniform $J$ the average of the inner sum divided by the binomial coefficient is exactly the uniform average over $`b-t`$ slots. Apply (4) and Cauchy. The factors involving dimension contribute $`\exp(O(d\log(n+1)))`$, and the second moment factor contributes $`\exp(O(\sqrt{dn}))`$. Since $`d\le1+n^{1/10}`$, this proves (1) after averaging all conditionings. The argument uses the uniform average over retained positions, even though no covariance hypothesis is required on an individual retained subset.
