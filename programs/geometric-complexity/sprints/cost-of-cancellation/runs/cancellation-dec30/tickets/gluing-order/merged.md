# A quadratic summary for individually cheap rim requests

COARSE · [Three-disk model](orders.md) · Author proof

What happens when the same comparisons are used at many interfaces? Take an $`n\times n`$ array of rims with $`2n+1`$ independent price inputs. Fix the menu consisting of zero boundary and all $`n^2`$ single-bit changes. In signed affine and binary maximum circuits the following hold even with arbitrary reuse, redesign and finite uniform absolute error over all real inputs.

| Task | Physical binary maxima |
|---|---|
| Any one menu member fixed before computation | $`\Theta(n\log(2n))`$ |
| One shared computation followed by affine readouts for the menu | Between $`n^2+2n+1`$ and $`2n^2+2n`$ |
| One shared computation followed by a separate nonlinear readout for each request | $`O(n\log(2n))`$ shared maxima and at most two more **per requested member** |

The second bound applies even when only one answer is eventually read, if all answers must already be available by affine combinations of the registers. In the third row the last two gates may depend on the externally selected index. Installing them for every request simultaneously costs quadratically many gates. The display itself has $`n^2`$ rims. The separation is in terms of the independent price dimension. It is not a superlinear lower bound in the number of physical rims.

## An additive rank bound despite reuse

Homogenize on rays [as before](orders.md#charging-a-strict-comparison-only-once). Suppose the exact positively homogeneous target on $`\mathbb R^d`$ has a scalar component $f$ with $`f(x)+f(-x)>0`$ for every nonzero $x$. Suppose also that linear combinations of the target outputs yield $k$ odd functions linearly independent modulo linear forms. Then

```math
G\ge d+k. \qquad (1)
```

Replace each maximum by one hinge using $`\max(u,v)=v+\max(u-v,0)`$. Eliminate the linear wires symbolically, obtaining in topological order

```math
g_i(x)=\max\left(0,b_i(x)+\sum_{j\lt i}c_{ij}g_j(x)\right)
```

for linear forms $`b_i`$. Every output is a linear form plus a linear combination of these physical registers. The $`b_i`$ span the full dual space, since otherwise a nonzero common zero and its negative would annihilate every hinge, violating the width assumption on $f$.

Consider the span of the $`g_i`$ modulo linear forms. The operator $`h\mapsto h(x)+h(-x)`$, viewed as a function of $x$, is well defined on this quotient. Its image has dimension at least $d$. Whenever $`b_i`$ increases the rank of the earlier forms, choose $x$ annihilating all of those earlier forms with $`b_i(x)\ne0`$. All earlier symmetrized registers vanish there, while register $i$ has symmetrization $`|b_i(x)|`$. Its image is independent of the earlier images. The kernel contains the $k$ odd classes. Rank-nullity proves (1). No independent-input condition across rims was used.

## Identification with a private third price

Allow arbitrary surjective class maps $`i\mapsto \alpha(i),\beta(i)`$ on the $m$ rims. Feed each rim the prices

```math
a_i=(A_{\alpha(i)}+B_{\beta(i)})/2,\qquad
b_i=(A_{\alpha(i)}-B_{\beta(i)})/2,\qquad c_i=C_i .
```

Let $p,q$ be the respective numbers of classes. All $`d=p+q+m`$ parameters are independent. Writing $`A,B,C`$ for the entries on one rim, substitution in either gluing order gives

```math
h_0=\tfrac12\left(A+\max(|A|,|B|+2C)\right),\qquad
h_1=\tfrac12\left(A+\max(|B|,|A|+2C)\right).
```

This computes the two shared tables of absolute values once with $`p+q`$ maxima. Add one maximum per rim for a fixed request and a second for each varying rim. Even when the two class maps cross, the total is $`d+r`$ for a menu varying in $r$ coordinates.

The price substitution is injective. Each local fixed-request hull is a full-dimensional tetrahedron, so any fixed sum has positive width in every nonzero parameter direction. The difference $`D=h_1-h_0`$ is odd by complementation of triples. The $m$ differences are independent modulo linear forms. Indeed set all $A$ entries to two and $B$ entries to zero. Varying only $`C_i`$ makes its difference equal to $`\min(1,\max(-1,C_i))`$, while the others stay constant. Thus a linear combination that is linear globally has zero coefficient at $i$. For any nonempty menu $S$, differences between its outputs span $`\dim\mathrm{aff}(S)`$ such independent classes, giving a lower bound of $`d+\dim\mathrm{aff}(S)`$. Here $`\mathrm{aff}(S)`$ denotes the affine hull of the binary words over the reals.

In particular the optima are $d$ for a fixed request and $`d+m`$ for just the zero word and its single-bit neighbors, as well as for all words. The independent-block argument alone would have had to duplicate shared parameters.

## Sharing the third price as well

Now set $`m=n^2`$, $`\alpha(i,j)=i`$, $`\beta(i,j)=j`$, and $`C_{ij}=C`$ for every rim. Width remains positive. The $`n^2`$ odd differences are **still** independent modulo linear forms. To isolate $`D_{ij}`$ take the mixed difference between zero and the values $`(A_i,B_j,C)=(4,2,1)`$ with every other input zero. In each variable subtract the zero evaluation from the indicated evaluation. Every other $D$ lacks one of these variables. Every linear form also vanishes under the mixed difference. At $`C=0`$ the difference is zero. At $`C=1`$ the four values at $`(0,0),(4,0),(0,2),(4,2)`$ are $`0,1,-1,1`$, giving mixed difference one. Equation (1) now gives $`G\ge n^2+2n+1`$. The two local maxima per rim and shared absolute values give the upper bound at maximum depth two.

**Redesign for one answer.** Write $`X_i=|A_i|`$, $`Y_j=|B_j|+2C`$. For a list $L$ let $`W(L)=\sum_k(k-1)L_{(k)}`$ using ascending order and one-based ranks. This is the sum of maxima over unordered pairs of positions. Ties may be put in either order. Thus the zero request is exactly

```math
H_0=\tfrac12\left(n\sum_i A_i+W(X\mathbin\Vert Y)-W(X)-W(Y)\right),
```

where the double bar concatenates lists. A single change adds the corresponding $`D_{ij}`$, requiring just two additional maxima from the shared absolute values. This formula preserves values including ties. The displayed implementation uses subtraction. No fractional witness is read from a sorting record.

**Established input.** [Ajtai, Komlós and Szemerédi, Combinatorica 3 (1983), pp. 1–19, opening guarantee](https://doi.org/10.1007/BF02579338) give sorting networks of $`O(n\log n)`$ comparisons and $`O(\log n)`$ depth. Use three networks of lengths $`2n,n,n`$, one maximum per comparator since the smaller value is the sum minus the larger. This supplies the stated size upper bound. [Goemans, pp. 2–4 and Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=2) also uses sorting to encode a permutahedron. The readout here takes a difference of three sorted sums. The elementary bitonic network gives $`O(n\log^2(2n))`$ by recursively sorting halves in opposite orders and merging the bitonic list in logarithmically many parallel comparison stages.

For the reverse bound fix $`C=0`$ and $`B_j=2j-1`$. Permute the even values $`2,\ldots,2n`$ among the $`A_i`$. On an open neighborhood in the $A$ coordinates, the derivative of the sum at row $i$ is $`(n+\#\{j:A_i>B_j\})/2`$. These are $`n!`$ different linear parts. On this slice both requests per rim coincide, so the same count applies to every fixed word. A binary graph with $G$ gates has at most $`2^G`$ linear parts, since a fixed resolution gives just one affine formula. Thus $`G\ge\log_2(n!)`$ even for a prescribed single change.

The shared menu uses linear wiring in its displayed gate bound plus $`O(n^2)`$ affine wires to print all single-change answers by adding differences to one base. For one sorted answer the graph uses $`O(n\log(2n))`$ wires and coefficients of $`O(\log(2n))`$ bits including ranks and halves. Binary additions can be balanced. Integer inputs of $B'$ bits use $`B'+O(\log(2n))`$ bits after doubling and summation, with polynomial bit work. These are fixed-graph bounds with the structured array supplied by its two indices. Printing or checking the whole uncompressed array still takes at least $`n^2`$ records. No uniform generator is needed for the lower bounds or claimed from a circuit size bound.

## Prior work and checks

[Zhang, Saxe and Latham, TMLR 2025, Theorem 1](https://arxiv.org/pdf/2406.12615v3#page=4) identify the linear-plus-even decomposition for two-layer bias-free networks. Equation (1) allows unrestricted depth and counts independent odd directions **after** reserving rank for the even parts of internal signals. The elementary output dimension argument by itself already gives quadratic order on the array. The added rank gives an exact answer on the private-third-price family and an additive improvement on the array. Standard sorting is used only for the cheaper scalar alternative. Priority remains open.

Run `python3 -B merged.py` here. [The test](merged.py) checks 3,645 base values and 32,805 single changes by direct triple enumeration, the mixed differences on a five-by-five array and all 5,040 interleaved slopes for seven rows. Native sorting checks the identity for $W$. It does not verify a sorting network. The general lower bounds are hand proofs.
