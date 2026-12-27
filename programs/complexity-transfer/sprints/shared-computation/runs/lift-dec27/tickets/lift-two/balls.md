# The leading cover rate for two opposite balls

**Candidate for the gadget obligation.** The supervisor proposed opposite Hamming balls and a protocol in which Alice sends a nearby center. In this example the best *cover* has a smaller leading exponent than that protocol. The worst inputs for the cover use constant tables of just one sign. We determine the cover size within a polynomial factor by the probability of a walk reaching a given level.

## Model and result

Take $`1\le h\lt n/4`$. Alice has $n$ bits $x$, Bob has $n$ arbitrary ordered pairs of bits $y$, and $`z_i=y_i[x_i]`$. Write $`z(x,y)`$ for the decoded word. Each table is constant or mixed. A mixed table produces opposite outputs at the two addresses. Let

```math
U=\{z:|z|\le h-1\},\qquad V=\{z:|z|\ge n-h+1\}.
```

Each set meets every face fixing fewer than $h$ bits, by filling the rest with zeros or ones. Answer zero is legal off $U$, answer one off $V$. Thus each valid rectangle certifies either at least $h$ ones or at least $h$ zeros. Index the certificate by the bit $s$ being counted, so its answer is $`1-s`$.

Let $L$ be the minimum number of rectangles covering **all** input pairs, each certifying one $s$ throughout. Overlap and reuse are unrestricted. Let $G$ be the least number of physical nodes, including sinks, in a rooted binary rectangle DAG. The root covers all inputs and each pair in an internal rectangle belongs to a child. Every such pair reaches a sink, so the distinct sinks are a cover and $`G\ge L`$. The input lengths are $n$ and $`2n`$. All logs are natural.

Take $`h=\lfloor\gamma n\rfloor`$. First send $n$ to infinity at fixed $`0\lt\gamma\lt1/4`$, then $`\gamma`$ down to zero. We prove

```math
\lim_{\gamma\downarrow0}\liminf_{n\to\infty}\frac{\ln L}{\gamma^2 n}
=\lim_{\gamma\downarrow0}\limsup_{n\to\infty}\frac{\ln L}{\gamma^2 n}
=\frac87 . \qquad (1)
```

For $G$ the corresponding lower and upper bounds are $`8/7`$ and $2$. With only mixed tables the cover coefficient is $1$. The result (1) is for these two specified sets. It gives an upper bound on the minimum over all eligible sets.

## A finite characterization

Describe an input by counts $`k_0,k_1,d_0,d_1`$ summing to $n$. Here $`k_s`$ counts constants of value $s$ and $`d_s`$ counts mixed positions decoding to $s$. Set $`k=k_0+k_1`$. For each $s$ form a uniformly interleaved sequence consisting of

* $`d_s`$ independent fair steps in $`\{-1,1\}`$,
* $k$ independent fair steps in $`\{-1,0\}`$.

All signs are independent of the order. Let $`P_s`$ be the probability that some prefix, possibly empty, has sum at least $`a_s=h-k_s`$. Put

```math
P_*=\min_{k_0+k_1+d_0+d_1=n}\max\{P_0,P_1\}.
```

All counts are nonnegative integers. Some bit occurs at least $h$ times, so $`P_*\gt0`$. We claim

```math
\frac{1}{P_*}\le L\le
2(n+1)^2\left\lceil\frac{3n\ln2+1}{P_*}\right\rceil . \qquad (2)
```

### From walks to actual covers

Draw a uniform permutation of the coordinates and an independent uniform center $c$. For every prefix $I$ of that permutation, every integer radius $`0\le r\le n`$, and each $s$, take the following rectangle.

* Alice requires $`\mathrm{dist}(c_I,x_I)\le r`$, where $`\mathrm{dist}`$ is Hamming distance.
* Bob counts all constants of value $s$ anywhere, plus mixed tables in $I$ that produce $s$ at the center. Require this sum to be at least $`h+r`$.

This certifies $s$. At most $r$ counted mixed positions can be lost. For a given input use $`r=\mathrm{dist}(c_I,x_I)`$. In the difference between Bob's count and this distance, each mixed position decoding to $s$ contributes $`+1`$ for a center match and $`-1`$ for a mismatch as it enters the prefix. Each mixed position decoding the other way contributes zero. Each constant contributes a change of zero or $`-1`$, on top of the initial $`k_s`$. Deleting the mixed zero steps gives precisely the walk above. Thus the chance of covering the input for this $s$ is $`P_s`$. The chance for at least one bit is at least $`P_*`$.

Take the stated ceiling number of independent samples. For each of the $`2^{3n}`$ inputs the miss probability is at most $`\exp(-3n\ln2-1)`$. A union bound proves existence of the cover in (2). This construction does not assume a binary DAG for an arbitrary collection of rectangles.

### From arbitrary rectangles to walks

Fix the four counts. Draw a uniform row $x$ and an independent uniform partition into the four specified types with those sizes. For each mixed type there is a unique table producing the specified bit at $`x_i`$. This defines a joint input law, which may correlate the two parties. We prove that **every** rectangle certifying $s$ has probability at most $`P_s`$ under this same law.

We may assume $`a=a_s\gt0`$. Expose the mixed positions decoding to $`1-s`$ and their row bits. Their tables are determined. On the $`m=d_s+k`$ remaining positions the row is uniform and the mask $C$ of size $k$ is independently uniform. For each possible row $x$ there and mask $C$, retain $`(x,C)`$ if some assignment of the prescribed constant signs puts the input in the rectangle. Its conditional probability is at most the fraction of retained pairs.

For any two retained pairs $`(x,C),(x',C')`$, including the same pair twice, cross the first column with the second row. The exposed positions cannot produce $s$. The first column has $`k_s`$ constants producing $s$, and elsewhere produces $s$ exactly where the two rows agree off $C$. Consequently

```math
|\{i\notin C:x_i=x'_i\}|\ge a . \qquad (3)
```

This holds for both orders. The mask on the left is the one from the column. We bound the uniform fraction of any family satisfying (3).

**First compression.** In one position change a zero row bit to one, keeping the mask, whenever the resulting pair is absent. Apply this simultaneously to the family in the chosen position, preserving size. To check (3), two changed rows agree there before and after. If only one changes, an agreement can be lost only against a zero that stayed zero. That stationary pair also had its version with a one in the old family. Compare the old moving pair with this version. At that position they disagree, just as in the new comparison, and neither mask changed. This works with either choice of first mask. Iteration terminates since each nontrivial step increases total row weight.

Now write $S$ for the set of ones and $`T=S\setminus C`$ for the unmasked ones of a member. Raising all common zeros in the second row preserves membership by closure. The remaining agreements off the first mask are precisely the shared ones there. Thus the new family satisfies

```math
|T\cap S'|\ge a \quad\text{for every ordered pair of members}. \qquad (4)
```

**Second compression.** Keep the full four states per coordinate, ordered from low to high as masked zero, unmasked zero, masked one, unmasked one. The top state indicates $T$, and the two highest states indicate $S$. For $`i\lt j`$, if the state at $j$ is higher than that at $i$, swap them unless the swapped member already belongs to the family. Perform the operation simultaneously. It preserves size and the number of masked positions in each member.

Condition (4) is preserved. If both members change, both sets are permuted together. If only one changes, its relevant set either stays unchanged or moves from $j$ to $i$. An intersection can decrease only against a stationary relevant set containing $j$ and missing $i$. Its states are also in strictly increasing order there, so the swapped version of that stationary member was present before. Comparing the two old members obtained by swapping both new words verifies (4). This argument applies to either order of the two sets. Repeat to stability, possible because the sum of position times state rank strictly decreases at each nontrivial step.

**Prefix condition.** For every remaining member there is a prefix $`I=[\ell]`$ with

```math
|S\cap I|+|T\cap I|\ge\ell+a . \qquad (5)
```

Otherwise let $W$ contain all positions outside $T$ and the first $`a-1`$ positions of $T$, with no others. Every prefix contains at least as many elements of $W$ as of $S$, since the number from $W$ is $`\min\{\ell,\ell-|T\cap I|+a-1\}`$. Move the ones of $S$ in order onto the earliest $`|S|`$ elements of $W$. Each one only moves left over zeros, and each such swap is available in the stable family. This gives a member with $`S'\subseteq W`$ contradicting (4) against the original member.

The count on the left in (5) minus $`\ell`$ has increments $`\pm1`$ at unmasked positions and $`0,-1`$ at masked ones. Under the uniform law on the original space these have exactly the walk distribution. The stable family has the original size and is contained in this event. The estimate is also valid for an empty family. Removing the conditioning proves the rectangle bound. At a minimizing choice of counts the union bound gives the lower half of (2).

## Evaluating the leading constant

Suppose both $`k_s\lt h`$, since otherwise some $`P_s=1`$. Write $`c_s=k_s/h`$, $`c=c_0+c_1`$ and $`m_s=d_s+k`$. For $`0\lt\theta\le1`$ put

```math
Q_s(\theta)=\frac{(1-c_s+\theta c/2)^2}{\theta},
\qquad A_s=\min_{0\lt\theta\le1} Q_s(\theta).
```

The cost for a fraction $`\theta`$ of the steps has numerator $`h^2 Q_s(\theta)`$. We give both directions with absolute error constants.

### Bounding the probability from above

For $`m_s\gt0`$ temporarily give each step independent mask probability $`k/m_s`$. The probability of exactly $k$ masks is at least $`1/(m_s+1)`$, since this count is a mode by the ratio of consecutive binomial probabilities, including the deterministic endpoints. Conditioning restores the required law. Each independent increment lies in $`[-1,1]`$ with mean $`-k/(2m_s)`$. The bounded differences estimate at $`\ell=\theta m_s`$ steps gives

```math
P_s\le m_s(m_s+1)\exp\left(-\frac{h^2 A_s}{2m_s}\right). \qquad (6)
```

Indeed the deviation required is $`a_s+\theta k/2`$, and we sum over nonempty prefixes. The estimate uses the elementary bound $`\ln\mathbb E e^{t(X-\mathbb EX)}\le t^2/2`$ for any variable in an interval of length two. The second derivative of this log moment is a variance in a tilted law and hence at most one. Multiplying moments and optimizing the exponential Markov inequality proves the estimate.

Choose

```math
k_0=0,\quad k_1=\lfloor6h/7\rfloor,\quad
d_1=\lfloor3(n-k)/28\rfloor,\quad d_0=n-k-d_1 .
```

As $`n\to\infty`$ at fixed $`\gamma`$, the minimizing fractions for $`s=1,0`$ tend respectively to $`1/3,1`$, with costs $`A_1\to12/49`$ and $`A_0\to100/49`$. Since $`m_s/n=d_s/(n-k)+O(\gamma)`$, both exponents in (6), divided by $`\gamma^2 n`$, tend to $`8/7+O(\gamma)`$. With (2) this proves the lower bound of (1). For mixed tables alone use $`k=0`$, $`d_1=\lfloor n/2\rfloor`$ to get coefficient one.

### Choosing a bit and a prefix

Fix $`\epsilon=1/128`$. We claim that for some $s$ and $`\epsilon\le\theta\le1`$,

```math
d_s\ge\epsilon(n-k),\qquad
\frac{Q_s(\theta)}{d_s/(n-k)}\le\frac{16}{7}. \qquad (7)
```

First minimize the two costs separately over the full interval. Expanding the square gives the minimum at $`\theta=\min\{1,2(1-c_s)/c\}`$, taking one if $`c=0`$. Relabel so $`c_1\ge c_0`$, and write $`w=c_1-c_0`$. Use fraction one for bit zero even if a smaller fraction would be cheaper. This gives $`Q_0(1)=(1+w/2)^2`$.

* If $`3c_1+c_0\le2`$, the other bit also uses one. The sum is $`2+w^2/2\le20/9`$ since $`w\le2/3`$.
* Otherwise $`A_1=2c(1-c_1)=2(2c_0+w)(1-w-c_0)`$. As a quadratic in $`c_0`$ its vertex is $`(2-3w)/4`$. For $`w\le2/3`$ the vertex gives the same sum bound $`2+w^2/2`$. For $`w\ge2/3`$ the maximum over nonnegative $`c_0`$ is at zero. The sum is at most

```math
1+3w-7w^2/4=16/7-7(w-6/7)^2/4 .
```

If the minimizing fraction for bit one is below $`\epsilon`$, using $`\epsilon`$ there costs at most $`\epsilon c^2\le4\epsilon`$. Together with $`Q_0(1)\le9/4`$ this still gives a sum at most $`16/7`$. If both mixed fractions are at least $`\epsilon`$, take the smaller ratio in (7) by weighted averaging. If one fraction is below $`\epsilon`$, use the other bit at $`\theta=1`$. Its ratio is at most $`(9/4)/(1-\epsilon)\lt16/7`$. This proves (7).

### Bounding the probability from below

Use (7) and the prefix of length $`\lfloor\theta m_s\rfloor`$. With probability bounded below by an absolute positive constant it contains

```math
D=\theta d_s+O(\sqrt n)\quad\text{unmasked steps and}\quad
K=\theta k+O(\sqrt n)\quad\text{masked steps}.
```

Indeed the draws without replacement have nonpositive pairwise covariances for the mask indicators and variance of the sum at most $n$. Use Chebyshev, for example with deviation $`2\sqrt n`$. Conditional on this composition, the masked sum is at least $`-K/2`$ with probability at least one half. For the independent unmasked sum require the smallest attainable integer $b$ of its parity with $`b\ge a_s+K/2`$. Then $`b=h(1-c_s+\theta c/2)+O(\sqrt n)`$, and $D$ is bounded below by an absolute multiple of $n$ for large $n$. Thus $`b/D=O(\gamma)+O(n^{-1/2})`$ and this choice is possible for sufficiently small fixed $`\gamma`$ and large $n$.

The probability of that value is at least $`\exp(-D J(b/D))/(D+1)`$, where

```math
J(z)=\frac{(1+z)\ln(1+z)+(1-z)\ln(1-z)}2=z^2/2+O(z^4).
```

Compare the binomial atom with the same one under bias $`(1+b/D)/2`$, where it is a mode. Uniformly in the counts,

```math
-\ln P_s\le
\frac{h^2 Q_s(\theta)}{2d_s}+O(\gamma^4 n)+o(n)
\le\frac87\frac{h^2}{n-k}+O(\gamma^4 n)+o(n).
```

The $`o(n)`$ is taken at fixed $`\gamma`$. Since $`k\lt2h`$, this proves the upper bound of (1) by (2). With only mixed tables one can use the more frequent bit at $`\theta=1`$ for coefficient one. Thus allowing arbitrary masks changes the leading coefficient even for this highly symmetric pair.

## Binary graphs and the one-way comparison

For the supervisor's protocol put $`R=\lfloor n/2\rfloor-h`$. Cover the row cube by balls of radius $R$. If their common density is $b$, independent uniform centers show that $`M=\lceil(n\ln2+1)/b\rceil`$ suffice. Alice uses the first covering center in a fixed list. Bob decodes the center and picks a bit occurring at least $`\lceil n/2\rceil`$ times. Up to $R$ of those occurrences can change, so at least $h$ remain. This works for every table, including mixtures of arbitrary constants and mixed tables.

Prune unused centers. A binary tree on the at most $M$ row classes has at most $`M-1`$ internal row splits. At each class Bob makes at most one binary split into at most two sinks. Each intermediate rectangle is the product of the current row set and all columns until the final Bob split. This gives at most $`4M-1`$ physical nodes. The same binomial atom estimate as above gives

```math
\ln G\le\ln(4M)\le n J(2\gamma)+o(n)=(2\gamma^2+O(\gamma^4))n+o(n).
```

Here the first inequality uses the explicit graph. The estimate gives a quadratic order upper bound throughout $`0\lt\gamma\lt1/4`$, since $`J(z)/z^2`$ stays bounded for $`0\lt z\le1/2`$.

There is also a lower bound for any scheme in which Alice specifies a single row class and Bob must supply one answer valid for that entire class on each column. The row classes may overlap as long as they cover all rows. For **arbitrary** disjoint $`U,V`$ meeting every face fixing fewer than $h$ coordinates, two rows in such a class must agree in at least $h$ positions. Otherwise prescribe any common pattern on the positions of agreement. Take one extension in $U$ and one in $V$. One column can realize both, since at the remaining positions the rows use distinct entries. This forces incompatible answers. For the opposite balls the same argument works whenever the agreement set has size at most $`2h-2`$, by choosing a pattern there with at most $`h-1`$ zeros and at most $`h-1`$ ones. Thus a class needs agreement at least $`2h-1`$ in that example.

For agreement at least $t$, a nonempty class $A$ has density at most $`e^{-t^2/(2n)}`$. Indeed, let $f$ be distance to $A$ and use $`f(\bar x)-f(x)`$ at a uniform row. This variable has mean zero and is at least $t$ on $A$. In the martingale of conditional means from revealing bits, the two values at each branch differ by at most two by coupling the same remaining bits. Iterating the conditional log moment bound used in (6) proves the estimate. Thus the opposite-ball one-way log class count has leading coefficient two. The coefficient in (1) is strictly smaller.

More generally, suppose each row admits a list of at most $r$ active rectangles whose column sets cover Bob's whole space. Group rows by a choice of such a list. Bob can use its first applicable rectangle, giving a one-way scheme. For any such cover of size $L$,

```math
\sum_{j=1}^{\min(r,L)}\binom Lj\ge \exp(h^2/(2n)).
```

In particular $`r\ln(L+1)\ge h^2/(2n)`$ by encoding a padded list. This parameter measures simultaneous coverage for a row. A bound on how many rectangles contain any one pair need not bound the list size. For example, partitioning columns into singletons can require a long list even with pair multiplicity one.

## Comparison and scope

The shifting and walk ideas have a classical precedent in [Frankl, Lee, Siggers and Tokushige, JCTA 128 (2014), Section 2, especially Lemma 2.3](https://www.renyi.hu/~pfrankl/2014-1.pdf#page=6). Here the two sets per member are nested, carry a mask of fixed total size, and must remain paired when shifting. The argument above proves the needed statements directly. [Dahiya et al., arXiv:2611.32837v1, Theorem 1.1](https://arxiv.org/pdf/2611.32837v1#page=1) study randomized communication after choosing a total Boolean disambiguation of Gap Hamming Distance. Our covers allow different valid answers on the same input, and the constant tables are essential in (1).

The full-product [mask inequality](../lift-masks/proof.md) at `55fb30d1931791936b93a5bb50ffe35de5e3cae6` gives the general log lower bound $`4h^3/(27n^2)`$ by summing over terminals. The [adaptive induction barrier](../lift-quadratic/barrier.md) at `016ffb07af87bec2423387d9d7a06f693cccf5f1` limits a uniform local method. In (2) we instead select a correlated input law for both labels and match it by actual rectangles on every table. No conclusion here converts the upper bound of (2) into a binary DAG of the same size. The universal two-label rate remains open.
