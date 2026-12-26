# Polynomial compatible squares for products of consecutive-root tables

TIMING · `rep-dec25/cr-multiply` · 26 December 2026 UTC · [simulation and witness](../../../../../../OBLIGATIONS.md) · candidate affirmative answer

**Theorem.** For all positive integers $k$ and every admissible $n$ and graph in [the rank-three construction](../cr-rank-three/gap.md) at `b27044fea40b3f781ea15dd55e58df982d42d57f`, the product of $k$ independent copies of

```math
G=1+8(LD)(LD-1),\qquad L=2^n
```

has a single exact list of compatible real squares of total expanded edge size $`(kn+2)^{O(1)}`$. Even different admissible graphs of the same size are allowed. The construction uses one tree with whole blocks as subtrees. The exponent is absolute but large. This is a structural size statement for Boolean inputs with real target parameters and no efficiency promise for finding them. The result does not settle [Loconte, Mengel and Vergari, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) for general monotone sources.

## Blocks and the tree

Recall [the digit convention](../cr-rank-three/distance.md#the-table) from the same revision. A bipartite graph is the union of 64 matchings on $h$ vertices per side. Each of its $`m=64h`$ edge positions has two private bits and uses the two corresponding vertex bits. For endpoints $`l(i),r(i)`$ put

```math
a_i=x_{l(i)}+u_i,\qquad b_i=y_{r(i)}+v_i,\qquad
d_i=a_i-b_i,\qquad D=\sum_{i=0}^{m-1}8^i d_i .
```

There are $`n=130h`$ bits. In particular $`d_i\in\{-2,-1,0,1,2\}`$. We only use bounded degree and these digit bounds. The expansion property used for the rank lower bound is unnecessary for the upper bound.

Use one group for each vertex and its 64 private bits on that side. Fix any tree on the groups and any tree inside each group. In a block call a function **separable** if it is a product of real tables on the groups. We use polynomial-length linear combinations of such functions. They have polynomial-size smooth signed circuits on the chosen tree. Tabulate each group by a sum of weighted products of literals on at most 65 bits. A missing group uses a full-scope constant one. For simplicity use no sharing across the separable terms. Multiplication of two such terms multiplies their tables pointwise inside each group, before compilation. A function on two groups is also a constant-length sum by expanding one of the two assignments. These observations hold uniformly since the group size is constant.

Here $`U\preceq V`$ means $`V-U`$ has a polynomial-size list of squares whose individual amplitudes are polynomial-length linear combinations of separable functions. Size bounds are in $`kn+2`$. This order permits multiplication by the square of any one such linear combination, as well as addition of polynomially many certificates and nonnegative real scaling. We will only use boundedly many successive multiplications of lists after invoking [the filter lemma](filter.md) at `a0287f771f3359361f872070f809adfaa3ac668d`. In particular $`\preceq`$ is stronger than a numerical inequality on the inputs.

The starting source remains eligible. In [the earlier opposite-parity construction](../cr-rank-three/gap.md#opposite-parity-supplies-the-upper-bounds), the constant and weighted local predicates give a polynomial-size monotone structured block source with polynomial-bit parameters. Joining block outputs by products preserves this. Across a source edge inside a block its output flattening is multiplied on the exterior side by the other blocks and has rank at most three. Between whole blocks the rank is one.

## A difference of two pairs

Put $`x=LD`$. For **any** real function $Z$ on the block, define

```math
\begin{aligned}
A&=\tfrac12\big((2-4x-Z)^2+Z^2(1-4x)^2\big),\\[0pt]
B&=(1-Z+2xZ)^2+(2xZ)^2 .
\end{aligned}
```

Direct expansion gives

```math
A-B=G,\qquad
2(1-Z)^2+12x^2 Z^2-B=(1-Z-2xZ)^2 . \qquad (1)
```

One way to find the two pairs is to apply the following real-linear maps of the complex plane in order.

```math
w\longmapsto \sqrt2(1-2x)w-\bar w,\qquad
z\longmapsto (1+\mathrm i Z)z+(1+\mathrm i)Z\bar z/\sqrt2 .
```

A map $`w\mapsto a w+b\bar w`$ has real determinant $`|a|^2-|b|^2`$ by expansion in the real and imaginary coordinates. The two determinants above are $G$ and one. The composition has coefficients with squared moduli $A$ and $B$.

The freedom in $Z$ is the useful part. At $`D=0`$ take $`Z=1`$ to kill $B$. At other inputs the large scale $L$ allows us to pay for the constant contribution to $B$. We need a small value of $`D^2Z^2`$ with a square certificate. We will never use the exact equality indicator as a circuit.

## Local estimates in the square order

Define

```math
W=\sum_i8^{2i}d_i^2 .
```

We have $`D\preceq W`$ term by term, by the integer digit bound. Also

```math
D^2-\tfrac37 W
=\tfrac47\sum_j8^j d_j^2+
\sum_{i\lt j}8^{i+j}(4d_j^2+2d_i d_j). \qquad (2)
```

Indeed $`\sum_{i\lt j}8^i=(8^j-1)/7`$ at a fixed $j$. Each cross bracket vanishes at $`d_j=0`$ and is nonnegative otherwise by $`|d_i|\le2`$ and $`|d_j|\ge1`$. Taking its square root by tabulation on at most eight input bits gives a constant-length separable sum. Thus $`W\preceq(7/3)D^2`$. It follows for $`L\ge3`$ that $`x^2\preceq G`$. Explicitly,

```math
G-x^2=1+7L^2(D^2-\tfrac37 W)+(3L^2-8L)W+8L(W-D).
```

Use two binary flags $`h_{i,0},h_{i,1}`$ at each position, the exclusive ors of the corresponding bits of $`a_i,b_i`$. Every parity sign on these $`2m`$ flags is a **single separable function**. A sign of an exclusive or factors into the two signs, one from each group. Even with repeated vertices all local signs on a group may be multiplied into one table. Consequently the character certificates of the filter lemma are certificates in the present order.

Let $`\rho\lt1`$ be the positive absolute constant of that lemma, and take a positive integer $t$. In the estimates that follow, costs may initially be polynomial in $`2^t`$. Use the lemma's same $Z$ on all the flags. Since $`h_{i,0}+h_{i,1}\le2d_i^2`$ with a local square slack, the first half of the lemma gives

```math
(1-Z)^2\preceq t\sum_{i,j}h_{i,j}\preceq 2tW\preceq \tfrac{14}3 tD^2 .
```

For the other half use

```math
d_i^2=d_i^2 h_{i,0}+d_i^2(1-h_{i,0})h_{i,1} .
```

This holds because both zero flags imply digit equality. Multiply the two conditional certificates for these flags by $`d_i^2`$ and $`(d_i(1-h_{i,0}))^2`$ respectively and add. This proves $`d_i^2 Z^2\preceq\rho^t d_i^2`$ without selecting a leading disagreement. Now

```math
D^2 Z^2\preceq mW Z^2\preceq m\rho^t W
\preceq \tfrac73 m\rho^t D^2 .
```

The first slack is the sum over $`i\lt j`$ of $`Z^2(8^i d_i-8^j d_j)^2`$. This is why the individual conditional bounds suffice. The proof uses no products of independent conditional certificates.

## Choosing parameters uniformly

Combine (1) with these estimates to obtain

```math
B\preceq \left(\frac{28t}{3L^2}+28m\rho^t\right)x^2 .
```

Set $`R=64k^4`$ as in [the product rule](product.md) at `776178a1a49ddb858ffdd5b81be26f39777dfe18`. Take the least positive integer $t$ such that $`56mR\rho^t\le1`$. Thus $`t=O(\log(kn+2))`$ and all the lists and character sums above have polynomial size in $`kn+2`$. There are two cases.

1. If $`L^2\ge20Rt`$, then $`(R-1)B\preceq x^2\preceq G`$. The two numerical contributions after multiplication by $R$ are bounded by $`7/15`$ and $`1/2`$. Therefore $`A-RB=G-(R-1)B`$ has the required polynomial list. Both pairs making up $A$ and $B$ also use polynomial-length separable sums because $x$ does and $Z$ does. Each product such as $`xZ`$ takes only one distributive expansion inside a block.
2. If $`L^2\lt20Rt`$, then $`2^n=L\lt\sqrt{20Rt}`$ is polynomial in $`kn+2`$. Tabulate the scalar root of $G$ on all $`2^n`$ inputs by literal products on the same block tree. Use the product of these scalar roots and one explicit self-product. Its edge cost is $`O((kn2^n)^2+1)`$, polynomial in this regime. This is an exact branch on the size parameters chosen before any input is observed.

In the first case let $M$ be the largest number of squares in any block's $`A-RB`$ certificate. Let $E$ bound the edges of every constituent, including the four pair entries. Both are polynomial with absolute exponents by the construction. Apply (3) of [the product rule](product.md#distribute-each-derivative-over-blocks), with a single tree on the $k$ block roots. For each interpolation node and choice of the distinguished block use its exceptional list and multiply all other four-entry lists by quaternion composition. Concatenation gives at most $`4k^2(M+2)`$ real outputs. One vector serves all edges, of joint rank at most $`O(k^2(M+2)(E+1))`$ at each edge. Every output uses at most $`O(k(E+1))`$ edges before squaring. With separate copies, all explicit self-products and their final sum use $`O(k^4(M+2)(E+1)^2)`$ edges. The second case likewise has a single joint witness, with rank bounded by its scalar circuit size. This proves the theorem.

## Scope and controls

For the nearby table $`1+8x^2`$, the two real entries of $`1+\mathrm i\sqrt8\,x`$ compose immediately by complex multiplication. For $G$ the quadratic is negative at $`x=1/2`$, so it cannot equal a sum of real polynomial squares as a formal polynomial in $x$. Here we use the digit functions on the Boolean domain. The [signed translation lower bound](../cr-build/labels.md) at `9710b9a50d7d03281abdee22ad5db5d66bb278a7` forces exponentially many occupied outputs when there are as many raw flag choices as factors in that test. It assumes a prescribed coefficient rule on those choices. Here we redesign first within each block and then combine several fixed weighted products. We impose no such rule on the target. The product rule also makes no composition demand on arbitrary vectors of length $M$.

[Lean](Block.lean) checks six identities or inequalities, covering (1), the cross bound, (2) for arbitrary length, the baseline slack and the final decomposition of $`A-RB`$. Its axiom reports at trust zero list `propext`, `Classical.choice` and `Quot.sound`. The representation bounds and assembly are hand proofs awaiting independent verification.

[Python](block.py) uses a smaller four-edge graph with two vertices per side and 12 bits. For this finite test it uses a tensor code over eight symbols, complete mixing, $`\rho=3/4`$ and $`t=49`$ for $`k=3`$. Complete mixing would cost too much in the asymptotic walk expansion. The test checks the arithmetic of grouped slacks for all 4,096 inputs exactly and the change to the tabulation regime at $`k=6`$. It then tabulates the square roots of 14 grouped slacks for this small instance and evaluates all 576 real outputs of the three-block product on 164 inputs at 80-digit precision. Relative discrepancy was below $`10^{-78}`$. This last control tests signs and composition numerically. The exact general construction uses the expanded certificate lists in the proof.

```sh
python3 -B "$T/block.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Block.lean")
node graph/github_math.cjs "$T/block.md"
```
