# Bounding the failure probability at a lower erasure rate

Let $U$ have $`r\ge1`$ elements and let $`F:2^U\to[0,1]`$ be decreasing under inclusion. Write $`T_\alpha`$ for the product subset of $U$ retaining each label independently with probability $`\alpha`$. Fix $`0\lt\alpha,\delta\le1`$ and an integer $`h\ge1`$. Suppose that

```math
 \mathbb E F(I\cup T_\alpha)\ge\delta
       \quad\text{for every }I\subseteq U,\quad |I|\lt h.
 \qquad (1)
```

Sampling on the complement of $I$ is equivalent. Define

```math
 L=\lceil\log_2(r+1)\rceil,\qquad
 u=\lceil\log_2(4/\delta)\rceil,\qquad
 n=4(L+u),\qquad \kappa=64n/\alpha .
 \qquad (2)
```

Then for every $`0\le\lambda\le1`$,

```math
 \Pr[F(T_\lambda)\lt \delta/2]\le(\kappa\lambda)^h .
 \qquad (3)
```

Only the *same function* $F$ is required for all challenges. The successes contributing to (1) need have no common event across $I$. In the application the challenges can even have different successful proofs in the signed circuit on different suppressed inputs.

## Extract a short challenge

Call $E$ bad if $`F(E)\lt\delta/2`$. Suppose (3) fails, so $`\kappa\lambda\lt1`$. Write

```math
 a(S)=\Pr[S\subseteq T_\lambda,\ T_\lambda\text{ bad}].
```

Maximize $`\kappa^{|I|}a(I)`$ among subsets $I$. The empty choice gives value greater than $`(\kappa\lambda)^h`$. Since $`a(I)\le\lambda^{|I|}`$, this implies $`|I|\lt h`$. Given a bad sample containing $I$, delete $I$ from the sample and denote the resulting law by $`\mu`$. For every $`J\subseteq U\setminus I`$ maximality gives

```math
 \Pr_{X\sim\mu}[J\subseteq X]=a(I\cup J)/a(I)\le\kappa^{-|J|}.
 \qquad (4)
```

This is the usual spread condition. [Core.lean](Core.lean) checks the size and unnormalised inequality without any assumption about the number or sizes of minimal bad sets.

By the containment estimate below, the random $`T_\alpha`$ contains some member of the support of $`\mu`$ except with probability at most $`\delta/4`$. Whenever it does, $`I\cup T_\alpha`$ contains a bad set, so is bad by monotonicity. Hence its expected value under $F$ is at most $`\delta/2+\delta/4\lt\delta`$, contradicting (1) at this single $I$. The choice of $I$ uses the law at rate $`\lambda`$, before any extra erasures at rate $`\alpha`$.

## Spread containment with small failure probability

Here is a proof for nonuniform weights and sets of varying size. It uses the [minimum fragment of Park and Pham, Section 2, Lemma 2.1](https://arxiv.org/pdf/2203.17207#page=5). The probability scale is classical. Compare [Frankston, Kahn, Narayanan and Park, Theorem 1.6](https://arxiv.org/pdf/1910.13433#page=3) and [Rao, Lemma 4](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/Rao_2020_sunflower.pdf#page=2).

Expose $n$ independent product sets of rate $`b=\alpha/n`$. Their union has independent coordinates of rate $`1-(1-b)^n\le\alpha`$, so can be enlarged to a product set of rate $`\alpha`$. Start with the law (4) as absolute masses on its support, with a size bound $`R=r`$. Maintain the following after each exposure.

* Each remaining set together with all exposed positions contains an initial support member.
* The mass on sets containing $J$ is at most $`\kappa^{-|J|}`$ for all $J$. Use absolute masses throughout, with no renormalisation.

If $`R=0`$ and mass remains, the union already contains an initial member. At a positive $R$ let $W$ be the next random set. For each current set $X$ in the support choose a smallest set

```math
 D=Y\setminus W\subseteq X,\qquad
 Y\text{ in the current support}.
```

Such a choice exists by taking $`Y=X`$. The intended step moves mass from $X$ to $D$ if $`|D|\le R/2`$ and drops it otherwise. The invariants follow by using $Y$ in the first and $`D\subseteq X`$ in the second.

### Expected mass dropped

Given $`Z=W\cup D`$, fix **one** current support member $`Y_0\subseteq Z`$ whenever one exists. For an encoding actually used, $`Y_0\setminus W\subseteq D\subseteq X`$. Minimality forces equality with $D$. Thus $`D\subseteq Y_0`$ and $`W=Z\setminus D`$, as checked in [Fragment.lean](Fragment.lean). The choice of $`Y_0`$ uses just $Z$ and the pre-exposure support.

At $`j=|D|`$ there are at most $`\binom Rj`$ possible fragments for this $Z$. Each fixes $W$, of probability equal to that of $Z$ under the same product law times $`((1-b)/b)^j`$. The possible $X$ have total mass at most $`\kappa^{-j}`$ since they contain $D$. Sum first over fragments and then over $Z$. The expected proposed loss at the current step is at most

```math
 \sum_{j\gt R/2}\binom Rj
       \left(\frac{1-b}{b\kappa}\right)^j
 \le 2^R64^{-R/2}=4^{-R}.
 \qquad (5)
```

### Retry without accumulating too much loss

Perform the intended step only when its loss is at most $`2\cdot4^{-R}`$. On such a step replace $R$ by $`\lfloor R/2\rfloor`$. Otherwise keep the support, weights and $R$ unchanged. Each level contributes loss at most once. The total loss is at most $`\sum_{j\ge1}2\cdot4^{-j}=2/3`$, so some mass always remains.

By (5) each trial succeeds with conditional probability at least half, counting every trial after $`R=0`$ as a success. For the number $K$ of successes after $n$ trials, conditioning one step at a time gives $`\mathbb E 2^{-K}\le (3/4)^n`$. No independence of the success events is needed. After $L$ successes $R$ is zero, and

```math
 \Pr[K\lt L]\le 2^L(3/4)^n\le 2^{-u}\le\delta/4 .
 \qquad (6)
```

This proves containment and hence (3). In particular it costs a logarithm of inverse success, which is essential for applying the bound at one polynomial degree when $`\delta`$ is very small.

[Finite core and fragment checks](spread.py)

### Why rare events cost something

Even for $`h=1`$ the dependence on $`\log(1/\delta)`$ cannot generally disappear. Let $F$ require avoiding a fixed set of size $M$. Then (1) holds with $`\delta=(1-\alpha)^M`$, and failure at rate $`\lambda`$ has probability $`1-(1-\lambda)^M`$. Dividing by $`\lambda`$ and sending it to zero gives $M$, of order $`\ln(1/\delta)/\alpha`$ for $`0\lt\alpha\le1/2`$. This is a check on the general measure estimate only.
