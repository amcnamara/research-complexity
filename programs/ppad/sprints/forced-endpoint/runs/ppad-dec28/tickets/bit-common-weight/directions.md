# A common weight from short changes of the row word

Use [the selectable family, history, cut and common-weight convention](reduction.md#prints-and-admissible-choices). Unlike a bound obtained from ternary rank alone, the following bound counts actual images of the **Boolean** row cube. It holds at arbitrary physical cost and after any change to the trits within the model.

On opposite $k$-sets of data sites let $`B_1,\ldots,B_\ell`$ be the mixed coefficient matrices of the frozen trits. These are the coefficients on a row bit times a column bit over $`\mathbb F_3`$, **after** all cancellations. They are unaffected by the subsequent mask pins, since every trit has degree at most two. Use the path order on both sets. Permuting either list just reindexes the test below.

For any independent list $`d_1,\ldots,d_s\in\mathbb F_3^k`$ let

```math
w_i=|\mathrm{supp}(d_i)|,\qquad
b_i=\dim\mathrm{span}\{d_i^\top B_j:1\le j\le\ell\},\qquad
P=\sum_{i=1}^s-\log_2\left(1-2^{-w_i-1}3^{-b_i}\right).
```

The supports can overlap arbitrarily. At the maximum-mask product there is one weight for which

```math
L(Q)\le 3^\ell 2^{k-P},\qquad
\log_2 D\ge P-(4+\log_2 3)\ell .
\qquad (3)
```

The second inequality applies to **every** binary filling on the chosen product, taking $D$ to bound its rank. The same test applies with the two sides exchanged. It suffices that one of the tests succeeds. In particular, if $`s=\Omega(r)`$ and both $`w_i,b_i`$ are bounded constants, then at $`t=o(r)`$ the common-weight saving and the required bond are exponential in $r$. This holds for **any** fixed number of dense, arbitrary trits by using the entire coordinate basis, with a constant depending on their count. Additional trits can grow in number as long as the indicated spans stay small.

## Loss under one quotient

Let a linear map send the entire Boolean row cube to a finite set $T$ in a ternary vector space. Suppose the image $v$ of a direction $d$ of weight $w$ is nonzero. We now quotient by the line of $v$. Let $S$ be the old images of words whose entries are fixed to zero on the positive coordinates of $d$ and one on its negative coordinates. Then $`S+v\subseteq T`$, and $T$ is covered by at most $`2^w`$ translates of $S$. Thus $`|S|\ge 2^{-w}|T|`$.

Every fiber of the quotient meeting $S$ has size at least two inside $T$. A fiber of size $a$ loses $`a-1`$ points, which is at least half the number of its points in $S$. Summing gives

```math
|\mathrm{image\ after\ quotient}|
 \le (1-2^{-w-1})|T|.
```

[Cube.lean](Cube.lean) verifies this finite counting step as `cubeStep` given the translates and nonzero killed direction. Iterate starting with the identity and any sublist of the $`d_i`$. Independence keeps each new direction nonzero in the successive quotients. There is no need to isolate coordinates untouched by previous steps. This is a statement about the **full cube**. A sparse subset of reached labels might have no neighboring points along the directions at all. We will use the full image count as an upper bound before restricting it.

## One choice before summing the ranks

Write $`B_\lambda=\sum_j\lambda_j B_j`$. Choose a random ternary $`k\times k`$ matrix $Z$ by assigning $`d_i^\top Z`$ independently and uniformly in the corresponding spans in the definition of $`b_i`$. Extend the independent list to a basis and put zero on the other basis vectors. For any fixed frequency $`\lambda`$, the events

```math
d_i^\top(B_\lambda-Z)=0
```

are independent with probabilities $`3^{-b_i}`$. The same $Z$ will be used at every frequency. The weight on the diagonal labels is

```math
G(x,y)=\omega^{-x^\top Z(y-x)} .
```

It has unit diagonal. After removing nonzero row and column scalings, the weighted frequency has entries $`\omega^{x^\top(B_\lambda-Z)y}`$. Its actual rank is bounded by the number of distinct images of Boolean words under $`x\mapsto x^\top(B_\lambda-Z)`$. This map factors through the quotient by all the directions killed at this frequency. Consequently its expected image size is at most

```math
2^k\prod_i\left(1-2^{-w_i-1}3^{-b_i}\right)=2^{k-P}.
```

Sum the expectations. One fixed $Z$ achieves at most that expected sum. This argument does not optimize different weights separately, and it imposes no independence across frequencies. The [mask support bound](../bit-linear-bank/price.md#what-the-print-permits-us-to-pin) at `6117baad0c91dedea147bdefa071f52f1bb01af0` gives $`K\ge 2^{k-4\ell}`$ with the other bits pinned. Equations (1) of [the reduction](reduction.md#three-ranks-on-the-same-labels) now give (3).

## A necessary condition after redesign

Suppose some sequence does have polynomial bond. For every allowed cut and pair of opposite sets in the history of the all-zero parameter input, every fixed positive $w$ and nonnegative $b$, the span of all directions of weight at most $w$ and image dimension at most $b$ then has dimension at most

```math
\frac{(4+\log_2 3)t+\log_2 D}
 {-\log_2(1-2^{-w-1}3^{-b})}
 =O_{w,b}(t+\log r).
```

Indeed take a basis from among those directions. For a scheme evading even a superpolynomial weight saving along a subsequence, the analogous estimate holds there with the log of its polynomial saving bound in place of $`\log_2 D`$. In particular almost every individual site on a linear-size block must yield an unbounded number of independent mixed rows, in the sense that for each fixed bound only $`o(r)`$ exceptions are possible. The same holds for independent short changes involving several sites. Looking at individual sites alone loses this last test.

For instance suppose the trits are obtained by free linear mixing of a bank of $`O(r)`$ products and the total number of nonzero data coefficients across both operands of those products is $`O(r)`$. At a balanced cut choose $`k=\lfloor r/3\rfloor`$. Each row's dimension is at most the number of incidences of its site, because a product contributes one fixed mixed row with a response-dependent scalar. By averaging, linearly many coordinate directions have bounded image dimension. Hence no such representation succeeds at polynomial bond with $`t=o(r)`$, even if the other sides of the products are highly reused. In fact just the incidence bound on the chosen side suffices.

Incidence after expanding a linear form can be much larger than physical wire count. The dimension test itself uses the actual mixed coefficients, independently of the chosen expansion. It is preserved by changing the implementation of the same trits, and has to be met anew by any alternative list. It is not by itself a wire bound for general-depth circuits.

### Robustness to a common exceptional subspace

One can measure the $`b_i`$ modulo any fixed subspace $E$ of the space of column covectors, of dimension $a$. Charge an additional $`a\log_2 3`$ on the right as a loss in (3), replacing $P$ there by $`P-a\log_2 3`$. Indeed choose the center on quotient covectors as above and lift it arbitrarily. A projected row image can have at most $`3^a`$ distinct full images. Thus a common sublinear-dimensional error space does not affect the exponential conclusion for linearly many bounded changes. This includes losses from dense shared linear summaries seen across the entire list.

The Lean axiom report for `cubeStep` lists only `propext`, `Classical.choice` and `Quot.sound`. The direction choice, factorization, expectation and resource consequences are hand proofs. Replay with [the same toolchain](reduction.md#the-change-in-asymptotic-target).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Cube.lean")
```
