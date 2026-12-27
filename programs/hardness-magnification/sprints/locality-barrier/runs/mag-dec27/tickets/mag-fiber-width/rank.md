# On successful lists the binary rank is already full

**Density · candidate hand proof.** Take $`m=2^w`$, $`b=2w`$, $`Q=m^2`$, independent uniform words $U$ and the event $D$ of distinct labels. For every nonzero Boolean polynomial $f$ of multilinear degree $`d\lt b`$ over the binary field, for all sufficiently large $w$, an absolute constant $`c\gt0`$ satisfies

```math
\boxed{\quad U(D\cap\{f=1\})\ \ge\ c\,2^{-d}.\quad} \qquad (30)
```

The order is sharp by a single monomial. At degree $b$ the indicator that a specified pair is equal vanishes on $D$. On the full cube a monomial of highest degree $d$ gives a nonzero restriction for every fixing of the other bits. Here a word can have nearly all of its bits variable. For instance, if only one word varies and $`d=b-1`$, its half-alphabet of labels almost surely meets some other word as $w$ grows. We vary several words by a common translation to preserve distinctness.

At a seed with no false acceptance and rejection $`\alpha\le m^{-3}`$ on uniform distinct lists, let $`A\subseteq D`$ denote successful inputs. Every affine relation among the outputs and the input bits on $A$ holds **on all inputs**. Consequently (16) applies even to the dimension of the span of the output functions on $A$ modulo affine functions. This prices shared nonlinear gates even in an implementation required to reproduce the map on $A$ alone.

## A cube with odd parity

It suffices to exhibit, for a uniform list $x$, a family of shifts $`T_z(x)`$ with $`z\in\mathbb F_2^d`$. Each fixed $z$ must preserve the uniform law. With probability bounded below by an absolute constant over $x$, every shifted list must have distinct words and the sum of the $`f(T_z(x))`$ must be odd. Then a uniform independent $z$ witnesses the event in (30) with conditional probability at least $`2^{-d}`$. For an affine parametrization at fixed $x$, parity is the coefficient of the product of all $d$ parameters after Boolean multilinearization. Every other monomial sums to zero.

The constant case follows from $`U(D)\ge1/2`$. Otherwise choose a monomial $M$ of degree $d$ minimizing the maximum number $k$ of its bits in a single word. Thus **every** degree-$d$ monomial of $f$ has a word with at least $k$ bits. The choice is made before drawing $x$.

## When $`k\le w`$

Toggle the $d$ bits of $M$ independently. Each fixed toggle is a bijection and the top coefficient is always one. For each word $j$ touched by $M$, let $`k_j`$ count its bits in $M$. Its set of possible labels is a uniform translate of a fixed subspace of size $`2^{k_j}`$. Two touched words $`i,j`$ have intersecting label sets with probability at most $`2^{k_i+k_j}/Q`$ by the union bound on the difference of their original labels.

Order the positive counts from largest to smallest. The first pair, if present, costs at most $`1/2`$ since $`d\le 2w-1`$. In any further pair one count is at most $`2w/3`$ and the other at most $w$. The total remaining cost is at most $`(2w)^2m^{-1/3}=o(1)`$. The union of the label sets has size at most $`2m+2w\,m^{2/3}\le3m`$ eventually. Conditional on disjointness of the sets, the remaining words are independent uniform. They avoid these labels and each other with probability at least $`(1-4/m)^m`$ by sequential exposure. This gives the required constant.

## When $`k\gt w`$

Let $i$ be the word with $k$ bits in $M$, let $H$ index these bits within a word, and let $V$ be the coordinate subspace supported on $H$. Write $R$ for the other $`t=d-k\le w-2`$ bit positions of $M$, and $J$ for the set of words they touch. In particular $`i\notin J`$. Define a coset and shifts as follows.

- Put $`L=x_i+V`$. For each $`j\notin J`$ set $`\sigma_j=\mathbf1[x_j\in L]`$, so $`\sigma_i=1`$.
- Use $k$ parameters to add a common $`u\in V`$ to every word with $`\sigma_j=1`$. Use $t$ further parameters to toggle the bits of $R$ independently. These two sets of words are disjoint.

For each fixed choice of parameters the map on all lists is an involution. The coset and all membership bits used in the rule survive the shift, and no word of $J$ helps determine the rule. For fixed $x$ the parametrization is affine in the $d$ parameters.

### Which terms can cancel?

A contributing monomial must have degree $d$, and must take all $t$ toggle parameters at the exact positions $R$. Its remaining $k$ factors must each supply a different shift bit. No such bit is supplied on $J$. By minimality of $k$, some word of the monomial has at least $k$ factors. This word lies outside $J$ since $`t\lt k`$. It must therefore supply all $k$ shift bits at positions $H$. For some fixed set $`B\subseteq [m]\setminus(J\cup\{i\})`$ the top coefficient is exactly

```math
1+\sum_{j\in B}\sigma_j\pmod 2.
```

The initial one comes from $M$. Each $j$ in $B$ contributes the monomial obtained by moving the $H$ part of $M$ to $j$, leaving $R$ unchanged. Minimality matters here. Without it, products of membership bits from several words could enter the parity.

### A constant probability of avoiding repetitions and cancellation

Expose the words of $J$. Their sets of possible labels under the toggles have union $S$ of size at most $`2^t\le m/4`$. For nonempty $J$ this follows by merging positive counts using $`2^a+2^b\le2^{a+b}`$ for $`a,b\ge1`$. For empty $J$ the union is empty. The probability of any intersection between two such sets is at most $`w^2 2^t/Q=o(1)`$. Now expose $`x_i`$. The probability that $L$ meets $S$ is at most $`2^k|S|/Q\le1/2`$. Retain disjoint sets and a disjoint coset.

There are $`a=m-1-|J|`$ unexposed words. With probability at least $`(1-(m/4+1)/Q)^m`$ they all avoid $`S\cup\{x_i\}`$. Conditional on that event they are independent uniform on an alphabet of size $`N=Q-|S|-1`$. The membership bits on $B$ are independent with common probability

```math
p=\frac{2^k-1}{N}\le\frac12+O(1/m).
```

For $`B\ne\varnothing`$ their sum is even with probability $`(1+(1-2p)^{|B|})/2\ge1/2-O(1/m)`$, and for empty $B$ it is even surely. Under the same conditioning, the probability that the $a$ labels are distinct is

```math
\prod_{j=0}^{a-1}(1-j/N)
=\exp\left(-a(a-1)/(2N)+O(a^3/N^2)\right)
=e^{-1/2}+o(1).
```

Here $`a=m-O(w)`$ and $`N=m^2-O(m)`$ uniformly. Thus both events hold with probability at least $`e^{-1/2}-1/2-o(1)`$, bounded away from zero. This uses no independence between the two events.

Under these conditions, translating all the words in $L$ together preserves all their inequalities. They stay in $L$, outside $S$, and every untoggled word outside $L$ stays there. The words of $J$ vary in pairwise disjoint sets in $S$, avoided by every other word. Thus the whole cube lies in $D$ and has odd parity. This proves (30).

## Rank on successes and the cost of sharing

Each output is a binary polynomial of degree at most $`r=b-1`$. Sum the indicators of accepting leaves. Each indicator is a product of at most $r$ affine literals. Any binary affine combination of the output bits and input bits still has degree at most $r$. If such a combination vanishes on $A$ then its mass on $D$ is at most $`U(D\setminus A)\le m^{-3}`$, strictly below $`c\,2^{1-b}`$ eventually. Thus it vanishes everywhere. This works simultaneously for all combinations, without a union bound. It also applies if one further deletes any set of $`o(m^{-2})`$ uniform mass from $A$.

In particular the binary affine hull of the pairs $`(x,F(x))`$ for $`x\in A`$ contains **every** pair $`(x,F(x))`$ at this seed. This includes lists with many collisions. The [prefix result](hull.md) permits separate relations on each cell and gives a distributional conclusion there. The global argument here does not condition on a long transcript. A prefix of depth $h$ with $`r+h\lt b`$ could be included by multiplying the relation by its leaf indicator. At the ticket depth that only covers an empty prefix.

Let $`R_A`$ be the dimension of the binary span of the outputs restricted to $A$, modulo all affine input functions restricted to $A$. More precisely take the span of the two families together and quotient by the affine functions. We have just proved $`R_A=R_{\rm all}\le W`$, where $W$ counts distinct nonaffine functions up to complement. Choose $`R_A`$ actual output functions $`f_j`$ as representatives of a basis modulo affine functions. Every output has the form

```math
F_i(x)=\ell_i(x)+\sum_j c_{ij} f_j(x)
```

globally, with $`\ell_i`$ affine. For a fixed attained output $y$, impose the basis values $`f_j=y_j`$ using their own indices, and the equations $`\ell_i=y_i+\sum_j c_{ij}y_j`$ for all $i$. This describes exactly the original fiber. It neither changes the accepted image cap nor requires the decoder to receive additional bits. In the [spectral proof](spectral.md) the joint affine condition costs norm at most one. Only the basis agreements enter the approximate AND. Thus with $`s=\lceil\log_2(4K)\rceil=o(m)`$ for the cap $K$, (16) gives

```math
W\ \ge\ R_A\ =\ \Omega\left(\frac{m^{4/3}}{w^2s^{1/3}}\right).
\qquad (31)
```

Moreover $`|F(A)|\ge R_A+1`$ by affine dimension. The bound on the number of images is much smaller than the ticket's cap.

Take any fixed-seed circuit reproducing these output bits on $A$. Allow free affine gates and arbitrary reuse. The span of the computed functions on $A$ modulo affine functions starts at dimension zero. Each gate producing one bit increases the dimension by at most one, and every affine gate preserves it. Hence the circuit needs at least $`R_A`$ nonlinear gates, even if its values off $A$ are unconstrained. This count treats every shared gate once. For $`K=2^{w^4}`$ the bound is $`\Omega(m^{4/3}/w^{10/3})`$. For direct mapping to the yes side of one exact quadratic MCSP test at polynomial length, it is $`\Omega(m^{4/3}/(w^{8/3}(\log w)^{1/3}))`$ by the [description count](upper.md). The maps still have to obey their original constraints everywhere. The circuit in this comparison only has to agree on successes.

The algebraic extension uses the low degree of the original individual output bits. An arbitrary decoder may apply products of these bits of degree at least $b$ after substitution. Neither (30) nor (31) excludes such a decoder, proves a quadratic width bound or prices a redesigned circuit for the final decision.
