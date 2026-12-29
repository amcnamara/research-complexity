# How much can tests of the two scores alone see?

The [low-cost counterexample](mixing.md) dispenses with the accepting layers. Here we keep exact parity and dispense with the small face cap. Even many mixed moments can be nearly independent of the layer, uniformly over the placements. A related limitation applies to all polynomial tests obtained by charging each occurrence of a score its coefficient norm.

## Two exact laws

Write $D(x,y)=1$ on the strictly positive quadrant and $D(x,y)=-1$ on the other three open quadrants. Fix any integer $d\ge1$. There are rational distributions supported respectively on the two answer classes, using **every** signed pair with magnitudes in

```math
 \{u_i=81^i:0\le i\le d\},
```

whose moments of $`x^a y^b`$ agree for **every** $`0\le a,b\le d`$. In particular each common value is at least one. The support uses only odd integers.

Use prior weights $`\lambda_i=9^{-i^2}`$ and the Lagrange polynomials $`L_i(z)=\prod_{h\ne i}(z-u_h)/(u_i-u_h)`$ on these nodes. Put

```math
 c_i=\lambda_i^{-1}\sum_h\lambda_h L_i(-u_h).
```

By interpolation, for every $`0\le a\le d`$,

```math
 \sum_i\lambda_i u_i^a c_i=(-1)^a\sum_i\lambda_i u_i^a.       \qquad (1)
```

Dividing by $`9^{a^2}`$ turns the weights into $`9^{-(i-a)^2}`$. Their off-center sum is at most $`2\sum_{h\ge1}9^{-h}=1/4`$. At an index $a$ maximizing $`|c_a|=C`$, (1) gives $`C\le5/4+C/4`$, so $`C\le5/3`$.

Choose $i,j$ independently according to the normalized prior. Given them, use probabilities

```math
 \Pr[(s,t)\mid i,j]=\frac14\left(1+\frac{s c_j+t c_i+st c_i c_j}3\right),
 \quad s,t\in\{-1,1\},\qquad (x,y)=(s u_i,t u_j).
```

These sum to one. At the four corners of $`[-5/3,5/3]^2`$ the minimum of $`v+w+vw`$ is $`-25/9`$. By separate affinity each probability is at least $`1/54`$.

Tilt this joint law proportionally to $`|x|^a |y|^b`$. Independence of magnitudes under the tilt and (1) give sign means

```math
 \mathbb E s=(-1)^b/3,\qquad \mathbb E t=(-1)^a/3,\qquad
 \mathbb E st=(-1)^{a+b}/3.
```

Thus the cell $`(s,t)=((-1)^b,(-1)^a)`$ has mass one half. For both exponents even this is the only positive cell of $`D(s,t)s^a t^b`$. Otherwise it is the only negative cell. Undoing the tilt proves $`\mathbb E[D(x,y)x^a y^b]=0`$. The case $`a=b=0`$ gives equal class masses. Condition on the two classes to get the required laws $`\mu_+,\mu_-`$.

All cuts in the cumulative probability table take polynomially many bits in $d$. Indeed each interpolation summand uses $O(d)$ differences on $O(d)$ bits and powers of nine with exponents $`O(d^2)`$. There are polynomially many summands even after expanding the products of two interpolation formulas. A common denominator can use the product of their denominators.

## A sharp limitation of multiplying the two norms

This gives an elementary form of a known degree obstruction. [Sherstov, Theorem 1.10](https://arxiv.org/pdf/0910.1862v1#page=10) already implies logarithmic threshold degree for AND of the signs on all odd magnitudes up to $B$. Substitute two disjoint odd-length Boolean sums for $x,y$ to see the lower bound. The upper bound follows from [normalized shifts](tradeoff.md#normalizing-before-multiplying). The explicit full-support laws above suffice here independently of that theorem.

Let $`K\ge B`$ and demand a real polynomial $`P=\sum p_{ab}x^a y^b`$ with $`DP\ge1`$ on **all** odd score pairs of magnitudes at most $B$. Then as $B$ grows,

```math
 \log_2\min_P\sum_{a,b}|p_{ab}|K^{a+b}
 =\Theta((\log_2 B)(\log_2 K)).                            \qquad (2)
```

Use $`d=\lfloor\log_{81}\sqrt B\rfloor`$ and $`B'=81^d\le\sqrt B`$. Integrate $DP$ against the unconditioned law. All terms with both powers at most $d$ vanish. The rest have total degree at least $d+1$, so

```math
 1\le (B'/K)^{d+1}\sum_{a,b}|p_{ab}|K^{a+b}.
```

For the upper bound take one factor for each dyadic scale from one through $`2^{\lfloor\log_2 B\rfloor}`$ on each score in the four-branch formula. Each absolute wrong ratio is at most $1/3$, so multiplying the result by $9/2$ gives unit margin. The norm costs at most $`18(1+K)^{2(1+\lfloor\log_2 B\rfloor)}`$. Restricting to odd multiples of three changes only constants by scaling the inner grid by three and reducing its size accordingly.

For $K=B$ this explains the square in the exponent of the price of composing the tests. A bound using only the universal score range, termwise norm multiplication and a uniform unit margin cannot make this price $`2^{o(\log^2 B)}`$. A proof using the actual joint image on the same sparse input or cancellations between supports could still do better.

## Exact parity on every input with nearly constant layer moments

Fix $`1\le d\le\sqrt n`$ and write $`B=81^d`$. Use the [same restricted layers](mixing.md#statement), writing $`N=\binom rk`$ for the layer size. The letter $B$ here denotes the magnitude bound. There is one polynomial-length advice string defining two odd scores $f,g$ on **all** inputs of size at most $n$ among $`4^n`$ positions such that

* $`D(f(X),g(X))=(-1)^{|X|}`$ exactly, and
* on every restricted layer, for every $`0\le a,b\le d`$, the mean of $`f^a g^b`$ differs from the common moment of the two laws by at most $`O(n^5 B^{a+b}/\sqrt N)`$.

In particular for $`d=\lfloor\sqrt n\rfloor`$ the three means of $f,g,fg$ are positive whenever $`\min(k,r-k)\ge 100\sqrt n`$, since $`N\ge 2^{\min(k,r-k)}`$. For each fixed $`0\lt\delta\lt1/2`$ take $`d=\lfloor c\sqrt n\rfloor`$ with $`2c^2\log_2 81\lt\delta/2`$. On all layers with $`\min(k,r-k)\ge\delta n`$, **all** the claimed moments then have exponentially small absolute errors.

To prove this, label each possible input by a distinct padded sorted list of length $`O(n^2)`$ bits. Give the lists $`p=2n^2`$-wise independent uniform strings of $`n^2`$ bits, using [field interpolation](mixing.md#advice-active-terms-and-geometry) on a bit width sufficient for both names and outputs. Sample the appropriate law according to parity of the list length before padding. Round its cumulative cuts to multiples of $`2^{-n^2}`$ in order. Rounding preserves the answer class and changes the mean of each normalized monomial $`f^a g^b/B^{a+b}`$ by $`O((d+1)^2 2^{-n^2})`$.

Center this normalized monomial by its rounded expectation. Its absolute value is at most two. In the expansion of moment of order $p$ of its layer sum, a tuple with an index occurring once has expectation zero by independence. The remaining tuples use at most $p/2$ indices. Listing their names and the positions assigned to each gives at most $`p^{p+1}N^{p/2}`$ tuples. The centered layer average therefore has $`L_p`$ norm at most $`4p/\sqrt N`$. Markov's inequality at $`n^5/\sqrt N`$ and a union bound over $`(d+1)^2(n+1)^2(2\cdot4^n)^n`$ tests suffice for large $n$. Fix a successful coefficient list. Rounding is negligible since $`N\le2^n`$.

## Charging the example

No randomness or extra input observations are supplied online. For the first board take a word for each $`Y\subseteq U\subseteq X`$, with signed multiplicity

```math
 (-1)^{|U|-|Y|}(f(Y)-1)/2.
```

Test canonical lists, the containment of $Y$ in $U$, membership of the at most $n$ names in $U$, and a copy index. Evaluating the fixed polynomial and comparing with cumulative cuts on the *listed* $Y$ takes polynomially many gates. The sum over supersets of $Y$ vanishes unless $Y=X$, leaving $`(f(X)-1)/2`$. The other board uses $g$. Each uses at most $`(B+1)3^{|X|}/2`$ active words before cancellation. The [two bias pairs](mixing.md#advice-active-terms-and-geometry) give normalized scores $3f,3g$, both geometric promises and a fixed supplied face. Preparation prints two polynomial-size circuits with the fixed advice and the decoder just takes AND.

This realizes parity with an exponential face budget. Even constant ranges can match the three means in the ideal laws. Take $(1,1)$ on the accepting side and $(7,-1),(-1,7),(-5,-5)$ with probabilities $3/8,3/8,1/4$ on the rejecting side. All three means are one. The same layer argument applies, and [boundedly many magnitudes](tradeoff.md#unequal-prices-on-one-restriction) actually force exponential cost in this variant.

The cost qualification matters. On a good cube of dimension $r\ge1$, if both norms are at most $H$, the absolute difference between even and odd averages of $`f^a g^b`$ is at most $`2^{1-r}H^{a+b}`$. Only the full-support coefficient survives their difference. If the product has degree below $r$, it vanishes there exactly. The preceding layer estimates need not meet these stronger identities. Testing the same supports on overlapping cubes remains a separate possibility.
