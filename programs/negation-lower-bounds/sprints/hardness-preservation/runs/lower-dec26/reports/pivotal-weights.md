# Pivotal winners alone force the same order of tested weights

**Supervisor · [family](../../../../../OBLIGATIONS.md) · restricted theorem.** The [all-incidence bound](anchor-price.md) leaves open the effect of keeping only one witness. Even when a mask may change the surviving witness and need work **only on pivotal winners**, the required number of tested weights is still

```math
\Theta_A((k/L)\log_2 m)=\Theta_A(\ell^{5/2}). \qquad (1)
```

The leading constant for this relaxation is open. Use the [fixed seed](anchor-spacing.md#why-all-permitted-masks-are-small) on $m$ positions with $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`m=\Theta(L^2\ell^3)`$, $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log_2 m)`$. Its witnesses are the images of $`1,\ldots,k`$ under polynomials over the prime field of order $m$ of degree below $c$, with at least $`s=\lceil k/2\rceil`$ distinct values. A set wins if it contains any witness. It is pivotal here if it wins but some one-element deletion loses.

Fix $`A\gt0`$. Choose a common set of integer anchors. At each $`2k\le t\le m`$ allow at most $`n^A`$ masks. Require for every pivotal $t$-set $Y$ that **some** listed $W$ leave $`Y\setminus W`$ winning at an anchor weight. Other inputs have no requirements. Choices can depend on all bits, and no bound on deletion of witness positions is imposed. The upper bound follows immediately from [the stronger construction](anchor-price.md#matching-construction). For the lower bound we use only weights between $`m^{2/3}/2`$ and $`m^{3/4}`$.

The [simulation team's proof](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/barrier.md#proof) supplies the idea of a fixed pool and a minimal extension, and tests unions of paid sets. Its menu must cover prescribed **absent** coordinates. Our masks need only lower the number of **present** coordinates to a tested weight. We use a polynomial with nearly the smallest admissible image and repeatedly apply coverage to the surviving input. Only the masks at individual steps are charged.

## Uniform control over short sequences

Fix a power of two $T$ between $`m^{2/3}`$ and $`m^{3/4}`$. Put

```math
C=1024,\qquad g=\left\lfloor\frac{c}{1000(A+1)L}\right\rfloor.
```

Here $g$ tends to infinity. Take all unions $U$ of at most $g$ masks from any of the lists. Padding with the empty set gives at most $`(1+mn^A)^g\le 2^{c/1000}`$ such unions eventually. Call $U$ small when $`|U|\le Cmc/k`$.

There is a pool $R$ of size $T$ such that every witness meets it in fewer than $`12c`$ elements and every small union meets it in fewer than $`4CTc/k`$ elements. Indeed choose $R$ uniformly. The probability any witness violates its bound is at most

```math
m^c\binom{k}{12c}(T/m)^{12c}\le m^{(-2+o(1))c}
```

by $`k/c=O(\log_2 m)`$. For any small union the analogous bound at $`j=\lceil4CTc/k\rceil`$ is $`\binom{|U|}j(T/m)^j\le(e/4)^j`$. Sum over the unions using $`T/k\to\infty`$.

## A witness with almost no disposable evaluations

Choose a fixed positive integer $J$ so large that $`\binom{k}{2}/m\le J/4`$ eventually. Put $`d=\lceil c/2\rceil`$ and take a uniform polynomial $P$ of degree below $d$. Use

```math
x\longmapsto P(x(k-2J+1-x)).
```

This has degree at most $`2(d-1)\lt c`$. The inner quadratic takes exactly $`q=s+J`$ distinct arguments. It pairs the first $`k-2J`$ points by reflection, with a singleton in odd length. The last $`2J`$ points have their partners outside the interval. These exhaust the collisions by factoring the difference and using $`2k\lt m`$. On the $q$ arguments the outputs are $d$-wise independent and uniform. Their expected number of equal pairs is at most $`J/4`$, so with probability at least $`3/4`$ the image is eligible.

For each union that is not small, write $`p=|U|/m`$ and $X$ for the number of the $q$ evaluations landing in it, with multiplicity. Independently retain each hit with probability $`u=c/(100qp)\le1/(50C)`$. The retained indicators are still $d$-wise independent and have expected sum $`c/100`$. Use the [alternating sum estimate](anchor-price.md#lower-bound-without-a-cap) with the largest even truncation order $`b\lt d`$. The chance of no retained hits is at most

```math
e^{-c/100}+\left(\frac{ec}{100(b+1)}\right)^{b+1}\le 2e^{-c/100}.
```

When $`X\le13c`$ the conditional chance of no retained hits is at least $`(1-u)^{13c}\ge e^{-26cu}`$. Hence $`\Pr[X\le13c]\le e^{-c/200}`$ eventually. Summing over all unions costs $`o(1)`$. Fix an eligible image $S$ with more than $`13c`$ evaluations in every large union.

Choose $`V\subseteq S\setminus R`$ minimal by inclusion with $`R\cup V`$ winning. It exists because $S$ itself is a witness. Every witness in this set uses at least $`s-12c`$ positions outside $R$, so $`|V|\ge s-12c`$. Among the $q$ evaluations at most $`q-|V|\le J+12c`$ lie outside $V$, since each member is attained. Thus **every large union hits $V$**. Moreover every winning subset of $`R\cup V`$ must contain all of $V$ by minimality. Each of those positions is pivotal in every such subset.

## Reusing the same pool

Start with one witness $`S'\subseteq R\cup V`$ and add enough pool elements to reach size $T$. Every winning subset must contain $V$, but retaining $V$ alone need not ensure success. Apply the mask guarantee and record the resulting anchor. Choose a witness of the current winner afresh and delete one pool position outside it. Such a position exists while the size exceeds $k$, because every witness inside $`R\cup V`$ contains $V$. Repeat. All retained winners are pivotal, even if their witnesses change.

In any block of at most $g$ steps the union of the actual masks avoids $V$, hence is small. The total loss, including the extra single deletions, is at most $`4CTc/k+g\le5CTc/k`$. This bound holds for every prefix as well. Consequently $`\lfloor k/(20Cc)\rfloor`$ complete blocks can be run while staying above $`T/2`$. Indeed a prefix before any putative first failure still has size at least $`3T/4`$ after accounting for all those blocks. There is always a legal next deletion and the next input is above $`2k`$.

The recorded anchors strictly decrease, even after empty masks. They supply $`\Omega_A(k/L)`$ distinct anchors in $`(T/2,T]`$. There are $`\Theta(\log_2 m)`$ disjoint such intervals. This proves (1).

The result prices explicit masks shared by all pivotal inputs at a weight. It gives no lower bound for general positive circuits, for source formulas operating directly on boundary edges, or for the rank width itself. The proof is by hand. Run `python3 -B pivotal_weights.py` here. The [finite controls](pivotal_weights.py) check 2,499 quadratic image sizes, exact thinning inequalities on 1,331 polynomials and persistence on 14,580 winning restrictions of two-triple examples.
