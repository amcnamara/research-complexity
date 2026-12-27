# Optimal exponent for fixed local sums on square positives

**ORACLE · [locality](../../../../../../OBLIGATIONS.md) · candidate.** There is **one law chosen before all tests** attaining the requested exponent $`\Omega(H)`$. It works also with shared positions. This improves [the bound from one shifted reciprocal](load.md), which controlled all nonempty parities. For the stronger exponent we control only a range of parity sizes and show why this suffices.

## Statement

Let $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$ and $`B=\Theta(n^4\log_2 n)`$ integral. Let $Y$ be the truth tables on $n$ address bits computable with at most $s$ binary AND and OR, unary NOT and constant gates at unit cost, with free inputs, fanout and output designation. For each $n$ choose the law of $`X\in Y`$ described below. For every fixed $`u\ge1`$, $`0\lt\epsilon\lt1/2`$ and fixed list of at most $B$ real functions $`f_j`$ valued in $`[-1,1]`$ on at most $u$ raw positions each,
```math
 \Pr\!\left[\left|\sum_j f_j(X)\right|\gt\epsilon B\right]
 \le 2^{-\Omega(H)}
 \qquad (6)
```
under the following condition. Give each function a set of private positions within its support, used by no other function. At every setting of its other inputs, its mean over fair independent private bits must be zero. The other positions may be shared arbitrarily, still counting toward the arity. This includes the disjoint problem by taking every position private. A function with no private bit must vanish identically. The conclusion is unconditional in the sampled table law. The list cannot be chosen after observing the sample.

The proof first forces small bias for a product of three random linear tests on powers of the address. We implement a short list of substitute linear tests **once** with shared gates. Independent choices of three wires at a time then cost two ANDs per product. Their sum modulo two has the following property, sufficient for (6). Put
```math
 k=n^2,\qquad t=2^{\lceil(3/4)\log_2 n\rceil},
 \qquad d=\lceil n^{1/16}\rceil,\qquad D=(d+1)t.
```
For every set $S$ of distinct addresses with $`k\le |S|\le t^3`$ we obtain
```math
 \left|\mathbb E(-1)^{\sum_{x\in S} X_x}\right|
 \le 2^{-\Omega(H)} .
 \qquad (7)
```
All asymptotics are for sufficiently large $n$. In particular $`3dt\lt k`$ and $`2ku\le t^3`$ eventually.

## Why three blocks of powers work

Let $K$ be a binary extension of degree $`r=\Theta(n)`$, $`r\ge n`$. Fix a binary basis and represent each address as a different element $x$ of $K$ by padding. For $`i=0,1,2`$ define a vector $`E_i(x)`$ by concatenating the binary expansions of
```math
 1,\ x^{t^i},\ (x^{t^i})^2,\ \ldots,\ (x^{t^i})^{D-1}.
```
Its length is $`m=rD=O(n^{29/16})`$. Each map $`x\mapsto x^{t^i}`$ is injective because $t$ is a power of two. On three binary vector spaces of dimension $m$ consider the trilinear form
```math
 F_S(y_0,y_1,y_2)=\sum_{x\in S}
 \prod_{i=0}^2\langle y_i,E_i(x)\rangle .
 \qquad (8)
```

**Claim.** There is no product of three linear subspaces of codimension at most $d$ each on which (8) vanishes identically.

Suppose there were such subspaces $`W_i`$. Extend scalars to $K$. A basis for each $`W_i`$ still spans the solution space of its defining binary equations over $K$, by row reduction. Vanishing persists by trilinearity on basis triples. In the extended space any polynomial $p$ over $K$ of degree below $D$ gives a vector $`v(p)`$ such that
```math
 \langle v(p),E_i(x)\rangle=p(x^{t^i}).
```
Indeed if the basis is $`\theta_1,\ldots,\theta_r`$, the coordinate indexed by power $a$ and bit $b$ of this vector is $`[z^a]p(z)\cdot\theta_b`$. This is a $K$-linear construction on coefficients.

For each $i$ choose a nonzero $`h_i(z)`$ of degree at most $dt$ so that
```math
 v(z^j h_i(z))\in W_i\otimes_{\mathbb F_2} K
 \qquad (0\le j\lt t).
```
These are at most $dt$ homogeneous linear constraints on $`dt+1`$ coefficients. The degree after any shift is at most $`dt+t-1=D-1`$. The **same** polynomial for a given block works for every shift. Using the three vectors for every triple of shifts yields
```math
 \sum_{x\in S} c_x x^a=0,\qquad
 c_x=\prod_{i=0}^2 h_i(x^{t^i}),\qquad 0\le a\lt t^3 ,
 \qquad (9)
```
because the shifts give exactly the base-$`t`$ digits of $a$. The first $`|S|`$ equations have invertible Vandermonde matrix, so every $`c_x`$ vanishes. Yet each factor vanishes on at most $dt$ addresses by injectivity and the polynomial root bound. Since $`|S|\gt3dt`$, this is impossible. This proves the claim.

It follows that the slice rank of $`F_S`$ exceeds $d$. Indeed in any sum of at most $d$ products of a linear form on one block and a bilinear form on the two others, kill the linear factors in each block. This would give the forbidden product of subspaces.

For independent uniform $`y_i`$, the mean of $`(-1)^{F_S}`$ equals the probability that the contraction in the third variable is identically zero, by averaging that variable. The negative binary logarithm of this probability is the analytic rank. By [Lampert, Discrete Analysis 2025:25, Theorem 1.2](https://arxiv.org/pdf/2404.19704#page=2), the slice rank is at most $`5a+4\log_2(a+1)+29`$ for analytic rank $a$ over the binary field. Thus the mean is at most $`2^{-\Omega(d)}`$. In particular it is below $`\delta=n^{-1/64}`$.

## Producing the test wires

We need a fixed list of binary linear functionals on $m$ bits whose uniform member has sign bias at most $`2\delta`$ on **every** nonzero vector. We describe both the list and its simultaneous evaluation cost.

Use $`Q=2^w`$ the least power of two at least $`m/\delta`$, so $`w=O(\log n)`$. Read the input vector as the binary coefficients of a polynomial $P$ of degree below $m$ over $`\mathbb F_Q`$. Evaluate it at all $Q$ field elements. On each resulting field word apply the same list of $`J=O(\delta^{-2}w)`$ binary linear functionals having absolute sign bias at most $`\delta`$ at each nonzero word. Such a fixed list exists. Sample that many uniform functionals independently. At any particular nonzero word their signs are independent fair signs, with probability at most $`2\exp(-J\delta^2/2)`$ of violating the bound. Union bound over $`Q-1`$ words and fix a successful list, allowing repetitions. If $P$ is nonzero at most $`m-1`$ evaluation points are roots. A uniform pair of evaluation point and inner functional therefore has bias at most $`m/Q+\delta\le 2\delta`$. All output bits are binary linear in the input vector.

Here is a circuit bound for all evaluations, to avoid any random-access assumption. For a binary subspace $V$ of the field let $`L_V(z)=\prod_{v\in V}(z-v)`$.
It is a sum of powers $`z^{2^j}`$ with fixed coefficients. Start with $z$ for the zero space. Adjoining one independent vector $b$ replaces the polynomial by $`L_V(z)^2+L_V(b)L_V(z)`$ by splitting into the two cosets and using additivity. Thus the vanishing polynomial for a coset $`c+V`$ is $`L_V(z)-L_V(c)`$ with at most $`w+2`$ terms.

Split the whole field along a fixed full flag into two cosets at each node. Carry the remainder of $P$ modulo the node's vanishing polynomial, starting with $P$ itself. For each child perform ordinary long division on the parent remainder by the fixed monic child polynomial. Each eliminated coefficient costs $`O(w)`$ field operations by sparsity. At one level the sum of parent degrees of the moduli is $Q$ and there are two children per parent. Over $w$ levels this costs $`O(Qw^2)`$ field operations. At singletons the remainders are the evaluations. Field operations on $w$ bits cost $`O(w^2)`$ paid gates by schoolbook multiplication and fixed linear reduction. Inner products cost $`O(QJw)`$ more gates. Hence the total cost per block is
```math
 O(Qw^4+QJw)=O(n^{119/64}\log^4 n)=o(n^2).
 \qquad (10)
```
The number of entries is $`QJ`$, polynomial in $n$. Choices from this list will be **fixed wire connections** in a realization.

## One circuit per draw

For the large field take the least $`r=2\cdot3^h\ge n`$. As in [the paid calculation for (4)](load.md#every-choice-fits-the-paid-basis), fixed Frobenius powers cost $`O(r)`$ gates, and each field multiplication costs $`O(r\log r\log\log r)`$ gates by [Cantor–Kaltofen, theorem on p. 700](https://kaltofen.math.ncsu.edu/bibliography/91/CaKa91.pdf#page=8) and sparse reduction. Compute the three bases and their successive powers up to $`D-1`$. The total is $`O(n^{29/16}\log n\log\log n)=o(n^2)`$. Apply (10) to each of the three blocks.

Choose one wire independently and uniformly in each block's list. Take their binary product. Over $S$ the parity of this product is (8) on the selected functionals. Replacing the three uniform covectors by these choices, one variable at a time, changes the sign expectation by at most $`6\delta`$. Indeed for each fixing of the other two, the exponent is a binary linear function of that variable. For a zero functional there is no change, otherwise (10)'s list has bias at most $`2\delta`$. Thus a single triple has absolute sign bias at most $`7\delta`$ on $S$.

Take $`p=\lfloor n^2/12\rfloor`$ independent triples with replacement, using the same lists, and XOR the $p$ products. At any fixed $S$ in (7) the mean sign factors over these independent choices. This proves (7) since
```math
 (7\delta)^p \le 2^{-\Omega(n^2\log n)} .
```
Each product costs two ANDs. Each XOR costs at most four paid gates. Including the two shared constants and the preceding circuits, **every** fixing costs at most $`6p+o(n^2)\le n^2`$. There is no sampled gate at evaluation time. For small exceptional $n$ take the zero table. The law uses neither the list of functions nor $u$, $`\epsilon`$ or $B$.

## Why the interval of parities suffices

Write $`Z=\sum_j f_j`$. In the expansion of $`Z^{2k}`$, call a function index a singleton if it occurs once in the tuple. There are two cases.

* If fewer than $k$ singleton indices occur, there are at most $`l=\lfloor 3k/2\rfloor`$ distinct indices. Bound every product by one. With $`l\le B/2`$ eventually, the number of tuples divided by $`B^{2k}`$ is at most
```math
 B^{-2k}\sum_{j=1}^l\binom Bj j^{2k}
 \le l e^l (l/B)^{2k-l}
 =2^{-\Omega(k\log n)} .
```

* If at least $k$ singletons occur, expand the product in binary sign characters on its at most $`2ku`$ positions. Every nonzero coefficient has a support meeting the private set of **each** singleton. Otherwise in its uniform averaging formula, average over that missing private set first. All other factors and the character are independent of those bits and the remaining factor has conditional mean zero. The private sets are disjoint, so each surviving support has size between $k$ and $`2ku\le t^3`$. All coefficients have magnitude at most one. By (7) the absolute mean of this product under the actual law is at most $`2^{2ku}2^{-\Omega(H)}`$.

There are at most $`B^{2k}`$ tuples overall. Divide the moment by $`(\epsilon B)^{2k}`$. Both bounds remain $`2^{-\Omega(H)}`$ since $`k=n^2`$, $u$ and $`\epsilon`$ are fixed, and $`H=2k\log_2 n`$. This proves (6) by Markov's inequality. The same proof covers $`u=o(\log n)`$ and $`\log(1/\epsilon)=o(\log n)`$.

## Sharpness and scope

Gate descriptions give $`|Y|\le 2^{O(H)}`$. In any distribution some single positive table has mass at least $`2^{-O(H)}`$. On any prescribed $B$ distinct positions take individual signs directed toward that table. They are centered, and their sum there is $B$. This proves the order in (6) is optimal. Conversely, (6) bounds the mass agreeing exactly with **any** prescribed pattern even on a structured set of $B$ distinct addresses, and also the mass agreeing on more than $`(1+\epsilon)B/2`$ positions.

For any fixed collection of $`2^{o(H)}`$ lists the same table works simultaneously with probability $`1-2^{-\Omega(H)}`$ by a union bound. Arbitrary selection of the list after the sample remains outside the assertion. Dropping private centering and merely requiring uniform centering of each term in the shared case fails for a common sign repeated $B$ times. No decision circuit lower bound is claimed from (6) alone.
