# When one endpoint of a payment may use an arbitrary function

**Supervisor calculation · [slack](../../../../../OBLIGATIONS.md) · candidate.** The [decrease test](../../../MODEL.md#pay-for-one-common-decrease) allows signed products on directed disagreements and a nonnegative remainder. Here is an exact criterion for a restricted way to make those payments. Each signed product can use **an arbitrary function of one word**, choosing either endpoint independently in every term. On the other word it reads a prescribed product of signs. Equal second moments of the prescribed functions already obstruct all these choices if the remainder splits by endpoint. Conversely disjoint moment hulls suffice with linear additional width, independent of the numerical separation of the hulls.

## The test

Use finite nonempty required and forbidden lists $X,Y$ on the [physical signed grid](../../../MODEL.md). Start with raw signs $`s_i(z)=2z_i-1`$ for $`1\le i\le N`$. Use a rooted tree of functions with $m$ edges. The root is $`v_0=1`$. For each edge $`e:p\to a`$ choose a sign $s_i$ and set $`v_a=v_p s_i`$. Allow repetition, arbitrary depth and missing branches. Write $v$ for the column vector of all node functions.

On the rectangle $`s_i(x)=b,\ s_i(y)=-b`$, with $`b=\pm1`$, allow for edge $e$ any table
```math
                   f_{eb}(x)v_p(y)+v_p(x)g_{eb}(y).
```
Use zero elsewhere. Functions can depend on the entire named word, with unrestricted real precision. Let $C$ sum all these tables. The following are equivalent.

1. Some $C$ equals $`1+A(x)+B(y)`$ on all crossings, with $`A,B\ge0`$.
2. The convex hulls of $`v(z)v(z)^\top`$ for $`z\in X`$ and $`z\in Y`$ are disjoint.
3. Some quadratic $`Q(z)=v(z)^\top T v(z)`$ has $`\max_X Q\lt\min_Y Q`$.

In particular, a positive answer gives $`H-\epsilon`$ at nonnegative width at most $`2N+8m+2`$ for some $`\epsilon\gt0`$, where $H$ is raw Hamming distance. Adding the box gives a separator of size at most $`4N+8m+2`$. A negative answer persists even allowing a larger remainder described below.

## Constructing the decrease

The equivalence of 2 and 3 follows by separating two finite convex hulls. Indeed their closest points give a separating normal by taking the derivative of squared distance along each segment from those points into its own hull. Conversely a gap separates every convex combination.

Assume 3. Put $`l=\max_X Q`$, $`u=\min_Y Q`$. To obtain 1 expand $`(Q(y)-Q(x))/(u-l)`$, with leftovers $`(l-Q(x))/(u-l)`$ and $`(Q(y)-u)/(u-l)`$. For the term with node indices $a,c$ use
```math
 v_a(y)v_c(y)-v_a(x)v_c(x)
 =[v_a(y)-v_a(x)]v_c(y)+v_a(x)[v_c(y)-v_c(x)] .
```
In the first difference use the edge identity
```math
 v_a(y)-v_a(x)=v_p(x)(s_i(y)-s_i(x))+s_i(y)(v_p(y)-v_p(x)).
```
Recurse to the root. Every suffix stays on $y$, and the sign difference is constant on each directed mismatch. In the second difference interchange the roles, leaving every suffix on $x$. Sum coefficients for a fixed edge and direction before charging products. This is exactly the prescribed $C$.

Now start from 1. On each directed rectangle subtract $`\epsilon`$ times its terms from its unit Hamming contribution. For a term $`f(x)v_p(y)`$ reserve $`\epsilon t`$ with $`t=\max_X |f|`$. The two products
```math
 \epsilon(t-f(x))(1+v_p(y))/2+\epsilon(t+f(x))(1-v_p(y))/2
```
give the reserved amount minus the desired term. Restrict each to the same rectangle. Use the reversed identity for $g$. One positive $`\epsilon`$ small enough for all finite sums of reserves leaves a nonnegative constant on each rectangle. Add $`\epsilon A,\epsilon B`$ to recover $`H-\epsilon`$. There are two directions and at most four extra products per direction per edge. Use one nonnegative coordinate per product and the affine equations against all forbidden columns as in the [previous return](2027-01-02-local-gram.md#return-to-the-physical-grid). This gives one lift on every name including cancellation and zero. At a forbidden name its own equation has negative right side. The gap is free. No enumeration or precision bound for generating this lift is assumed. The [checked transfer](../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) would still need the full separator and retains the common winner, mixtures, ties and strict losers.

## The signed joint table

Suppose instead that probability weights $P$ on $X$ and $R$ on $Y$ give the same matrix
```math
 M=\sum_x P_x v(x)v(x)^\top=\sum_y R_y v(y)v(y)^\top .
```
Let $J$ invert $M$ on its range and vanish on its kernel. Every vector with positive weight belongs to that range, since each vector in the kernel pairs to zero with all such vectors by the sum of squares. Use the signed table
```math
                  L_{xy}=P_x R_y\,v(x)^\top Jv(y).
```
Multiplication gives $`\sum_y L_{xy}v(y)=P_xv(x)`$ and $`\sum_x L_{xy}v(x)=R_yv(y)`$. The root gives ordinary nonnegative marginals and total one. At fixed $x$ with $`s_i(x)=b`$,
```math
 \sum_{y:s_i(y)=-b}L_{xy}v_p(y)
 = P_x(v_p(x)-b v_a(x))/2=0 .
```
The reverse identity holds at each column. Thus the pairing with every allowed $C$ is zero and that with $`1+A+B`$ is at least one. This proves necessity even with unboundedly many repeated changes. It also permits adding to the remainder any number of nonnegative products with one factor the restriction of a linear combination of the node functions **nonnegative on both lists**. The reproduction identity moves that factor to the other endpoint where its sign is known. General nonnegative products need not have nonnegative pairing against $L$. This is the first missing implication for the unrestricted test.

## Consequences and controls

* With all subsets up to size $d$ in the tree, deleting one coordinate for the parent, the criterion is precisely strict polynomial separation through degree $2d$ in raw signs. Every such monomial splits in two, and repeated signs cancel. On the [literal Walsh section](../tickets/cc-reflect-suffix/walsh.md#the-two-lists) at `0dfe2c484df5e8f4d48c9c524cc83fe36d2d7bc2` fix the context to all ones. The remaining $`h=\lfloor(2r-1)/5\rfloor`$ bits have opposite parity on the two lists. Uniform weights give equal moments when $`2d\lt h`$, by flipping any unused bit. At $`d=\lceil h/2\rceil`$ the product of all $h$ signs gives separation on that section, using a literal occurrence of each free bit. This is a sharp depth test there.
* Even with unlimited depth, on the whole Walsh section each node restricts to a signed character. At most $`1+\binom{m+1}{2}`$ distinct characters occur in the moment matrix. If this is less than $`2^h`$, use the [Fourier subtraction](2027-01-02-local-gram.md#why-the-cheap-parity-list-cannot-use-this-reserve) at `ff2e74ce65c228a99d5a7e01a13c140662e4ee05`. The class sign has every Fourier coefficient of magnitude $`2^{-h}`$. Removing the indicated characters preserves its strict signs, and the two normalized parts now agree on the moments. Thus even a sparse choice of very deep paths requires exponentially many nodes in this model. The [same strings admit a cheap unrestricted payment](../tickets/cc-reflect/cycles.md#a-common-unrestricted-payment-on-these-same-strings).
* The algebra works for any sign list if its weighted disagreements can be paid. Specifically if $`H-\sum_i w_i1_{s_i(x)\ne s_i(y)}`$ already has width $a$ with all $`w_i\gt0`$, start from that table and restore the weighted contributions with the preceding modifications. For $k$ signs the bound becomes $`a+2k+8m+2`$, before the box. Just shrink the reserves to fit each $w_i$. This is the step available to [REFLECT](../tickets/cc-reflect-suffix/decision.md) when changing the observations. Obtaining a short sufficient list of affordable nonlinear signs remains open.

## Scope and replay

The [historical comparison](../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-shrink/review.md) permits arbitrary signed rectangle matrices and a general remainder. The earlier Euclidean calculation concerns the residual of a fixed list. Here the rectangular changes themselves can be redesigned, under the stated restriction on one endpoint per term. The joint table is an elementary finite-dimensional reproducing kernel. I checked the local decrease, literal section and moment arguments and searched the program and historical indexes for related couplings and features. The historical index flagged staleness. The broader academic query failed and a title search for threshold density gave unrelated matches. No external priority or independent verdict is claimed.

[MomentTree.lean](MomentTree.lean) verifies five scalar implications at trust zero with `propext`, `Classical.choice` and `Quot.sound`. [moment_tree.py](moment_tree.py) checks 15,000 conditional cancellations and 5,460 repaired comparisons on parity classes through seven bits, including nonzero lower order terms. The tree expansion, general matrix proof, application to actual grid sections and resource counts are manual.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports
python3 -B "$d/moment_tree.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MomentTree.lean")
```
