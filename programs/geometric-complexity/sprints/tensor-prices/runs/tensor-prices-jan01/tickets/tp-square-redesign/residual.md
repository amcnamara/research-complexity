# Paying for the unresolved factors once

SQUARE · [transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

The first solution can have an arbitrary common tree, including a full interleaving. We give a polynomial redesign with a bound for each original factor and a joint bound for the remaining ones. The joint **output** charge is independent of the lengths of all the new correction lists. The strongest numerical bound for a large number of remaining factors uses an external premise.

## One vector for all tests

Write $`f=\prod_{i=1}^k f_i`$ on disjoint nonempty Boolean blocks, with every $`f_i`$ strictly positive. Use the given indecomposable factors throughout. Suppose $`f=\|z\|^2`$ with real compatible cost $S$ under the [compiled edge convention](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md#edges-and-sharing). Put $`N=n+S+S_0+2`$ for $n$ bits and monotone source cost $`S_0`$. These are nonuniform representation bounds with arbitrary reals. The division into blocks, the chosen certificates and all pins used to design a vector precede the analyst's test.

For the test, pick one real linear map of the outputs preserving every observed squared length. Extend the resulting vector table multilinearly on the free vector spaces of block words. Choose any linear input substitutions and require squared norm $`c\prod_i\|y_i\|^2`$ on all synthetic tuples, with $`c\gt0`$ and $`y_i\in\mathbb R^{q_i}`$. An untested factor can use $`q_i=1`$. Any row-space substitution has a lift to the free spaces as in [the precise test](https://github.com/amcnamara/research-complexity/blob/1304eb80ae711d28e13fec8c75d2f72d2370dd2e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map/kernels.md#order-of-operations). The bounds below even allow all linear maps without charging their cost or using their length condition once the synthetic identity is assumed. In particular they include all paid exact maps, any output signs and changes of basis. There is no demand on tuples mixing actual and synthetic inputs.

Use three disjoint sets of indices covering the $k$ factors.

* On $P$, take ordinary exact square lists of lengths $`d_i`$. Pinning, compression and small-block tabulation are sufficient sources of such lists.
* On $C$, use the [reserve certificate](reserve.md#hypothesis) with feature counts $`d_i`$, long lists of length at most $M$ and reserve $R$ meeting (2) there for $`|C|`$ factors. If there is only one such factor, one may move it to the remaining set.
* On the remaining set $B$, take **one** list of length $r$ obtained from the supplied vector by fixing all other blocks. Divide by the square root of the product of those fixed factor values. One can compress this list as described below. Use $`r=1`$ and a unit scalar when $B$ is empty.

Suppose $`d=\max(\{1\}\cup\{d_i:i\in P\cup C\})=O(\log N)`$ and the certificates have polynomial scalar sizes and list lengths on a common tree per block. Then **one polynomial-cost vector** guarantees all of the following at once.

1. $`q_i\le d_i`$ for every $`i\in P`$.
2. $`q_i\le d_i`$ on $C$ with at most one exception.
3. After fixing arbitrary nonzero synthetic inputs on the other factors, the norm formula on $B$ has image span at most $r$, with $`r\le S+1`$. In particular all $`q_i\le r`$ there. The same image bound holds for any subset of $B$ after more such fixings.

The vector may regroup the tree. Every original factor remains available for testing, including each individual factor of $B$. These are no restrictions on the analyst's simultaneous substitutions. We never use a different representation for different tested sets.

### What pinning buys

Fixing bits preserves a common tree on the remaining variables. Evaluate the fixed scopes, absorb constant children into linear weights and suppress unary nodes. Equal-scope sums stay smooth. One can copy every original amplitude separately for a total of $`O((S+1)^2)`$ edges since there are at most $`S+1`$ outputs and each costs $`O(S+1)`$ before squaring. Any fixed linear map back to at most $`S+1`$ outputs fits the same order of magnitude. This applies to an individual site and to $B$ jointly.

For a pinned list $u$, let $p$ be the dimension spanned by the matrices $`u(x)u(x)^\top`$ over its observed inputs. There is always an exact linear compression with $`a(a+1)/2\le p`$ outputs $a$. Work in the current output span. If the symmetric dimension is bigger than $p$, a nonzero symmetric $H$ vanishes as a quadratic form at every observation. Change its sign so its largest eigenvalue $`\lambda`$ is positive. Factor $`I-H/\lambda`$ as a new positive semidefinite Gram, losing rank. The projector span cannot increase under the map. Repeat and charge only the final composed matrix. This is the [real correlation criterion](https://people.wm.edu/~cklixx/corr.pdf#page=2) applied in the direction of compression. No synthetic length identities are required of these design steps.

Independently, any block of at most $`L=\lfloor c_0\log_2 N\rfloor`$ bits for a chosen fixed $`c_0\gt0`$ has a scalar root by tabulation using $`O((L+1)2^L)`$ edges on any local tree. Taking **all** such blocks in $P$ at dimension one and retaining the rest jointly in $B$ gives the unconditional count

```math
 \#\{i:q_i\ge2\}\le \left\lfloor\frac{n}{L+1}\right\rfloor .
 \qquad (1)
```

This bound can be vacuous for products of large blocks. In general one can add to $P$ every block meeting the logarithmic width test, choose $C$ with available certificates, and bound the number of dimensions above $d$ by $`|B|+\mathbf1_{C\ne\varnothing}`$. A factor in $P$ needs no approximation to a root. In particular for any number of factors with logarithmic compressed pinned lengths, **all** $`q_i`$ can be capped by these lengths without taking their product.

### The register starts with the unresolved list

Take $D$ as in [the register construction](reserve.md#circuit-and-obstruction), put $`W=D\lceil r/D\rceil\lt r+D`$ and let $`J=1+|C|\lceil |C|/2\rceil M`$. First form the joint pinned amplitudes on $B$ and include zero coordinates up to $W$. For each product of (3) in [the reserve identity](reserve.md#exact-threshold), including each scalar choice at the exceptional site, start with this very same vector. When $C$ is empty just take one version. On $P$ and the ordinary sites of $C$, apply the scaled orthogonal matrix of each list, repeated in equal diagonal blocks of order $D$. At the exceptional site multiply by its scalar. The factors act in one fixed order. Each version's squared norm is the residual squared length times the product of its local squared lengths. Concatenate all versions with the prescribed coefficient scalings. The result is $f$ exactly. If all sites are residual no extra join is needed.

A single tree combines the induced residual tree with a chain of the other blocks, each having its own fixed internal tree. For a maximum local scalar edge cost $E$, the following bounds allow real coefficients and charge all uses, even separately rebuilding each self-product. Write $A$ for an upper bound on the amplitude edges for one version.

```math
 \begin{aligned}
 \text{outputs}&\le JW,\qquad
 A=O\big((S+1)^2+kd(E+d+W+1)\big),\\[0pt]
 \text{joint width}&\le O(J(A+W)),\qquad
 \text{compiled cost}\le O(JW(A+1)^2).
 \end{aligned}
 \qquad (2)
```

Each register row uses at most $d$ disjoint-scope products with the preceding state, one per signed permutation. This gives the $`kdW`$ charge. Summing the gates available at a given scope bounds the joint width. In particular, without corrections the output count is strictly below $`r+D`$ even when the naive list is exponentially longer. If attempting to absorb a larger pinned length $d$ by this route, the first uncontrolled multiplier is $`D=2^{1+\lfloor(d-1)/2\rfloor}`$ for $`d\ge2`$. Another missing input can be the short local decomposition with a polynomial long list. Neither is guaranteed by bare pinning at an arbitrary factor.

To see the three guarantees, the $P$ dependence factors everywhere through the corresponding ordinary coordinates. Two killed feature vectors on $C$ annihilate every product since only one list per term can be exceptional. Apply rank-nullity on the synthetic input spaces. Finally, after arbitrary substitutions outside $B$ and fixing those inputs, the entire stack of registers and the analyst's readout are **one linear map of the same $r$ coordinates**, including for synthetic inputs by multilinearity. Its rank cannot exceed $r$. This last map need not preserve the observed residual norms. The proof never uses that assertion.

## Numerical limits on the residual sites

The following tests apply simultaneously to every subset of $B$. In the worst case take $B$ to be all original factors. The rank $r$ then belongs to the first solution after compression, and a change of output basis gives a compatible vector on its original tree. One can also split any coordinate into two copies scaled by $`1/\sqrt2`$ to obtain a distinct representation at the same span. The numerical test alone **already applies to the original vector**. Its use in the redesign is to retain that price on $B$ after adding potentially many more outputs for the other factors.

**An unconditional two-site limit.** If two residual sites have dimensions $a$ and $b$, we obtain a real bilinear formula of type $`[a,b,r]`$ by fixing all the other synthetic inputs and padding the image by zeros. The [earlier real rectangular bound (2)](https://github.com/amcnamara/research-complexity/blob/9c79bbde58e6ae68cf9070860b9518946ee1fc87/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/defect.md#a-rank-bound-for-a-single-step) with defect zero gives

```math
 b\ge16\ln r+5
 \quad\Longrightarrow\quad
 a\lt r\left(1-\frac{1}{384(1+\ln r)}\right).
 \qquad (3)
```

The formula has the required full-space property on those two synthetic sites by the hypothesis itself. The cited rank calculation is a prior internal hand proof. No quadratic density of observed words or claim about intermediate states is used.

**External premise for the remaining numerical tests.** Assume [E379, Theorem 1.1, 24 November 2026 edition](../../../../SOURCES.md#euclidean-prices), EXTERNAL-PREPRINT, over the real field. The price is additive on tensor products, monotone under local maps, and a wire of dimension $Q$ has price its Euclidean length times $`\log_2 Q`$. At a fixed configuration of mean width $W$ the price of a sum of $p$ alternatives is bounded by the largest of their prices plus $`W\log_2 p`$, by restriction from a tagged direct sum. Here and below the price itself is the width-scaled logarithm. We rely on no complex upper formula.

Use the proof in [Sra, 25 November 2026, Theorem 3.2 and Corollary 3.3](https://hexagonmath.org/pdf/2611.01066v1#page=5), EXTERNAL-PREPRINT conditional on E379 for this direction. The [previous application](https://github.com/amcnamara/research-complexity/blob/4948551ca0b389828869b660a573cf6a57ca6baa/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-paired-chain/profile.md#quantitative-implication-under-euclidean-prices) charged formal auxiliary inputs. Here we fix selected synthetic arguments in a real composition **after** the readout and charge the surviving span. For any $s$ remaining sites with $`a_i=\log_2 q_i`$, put $`A_0=\sum_i a_i`$, $`L_0=(\sum_i a_i^2)^{1/2}`$ and $`W_s=\sqrt{2\pi}\,\mathbb E\max_{i\le s}|g_i|`$ for independent standard normal variables. The finite corollary gives

```math
 \ell=\log_2 r\ \ge
 \max\left\{\max_i a_i,\ L_0-\sqrt{A_0 W_s(s-1)}\right\}.
 \qquad (4)
```

The hypothesis is a formal polynomial identity. On the chosen inputs the vector is real multilinear. Equality for every real synthetic tuple implies the polynomial identity, and using coordinates in the image span makes the number of squares at most $r$. Lengths only on Boolean words would not justify (4).

### A sharper finite test using the exact lengths

If $s$ sites have $`q_i\ge Q\ge2`$, restrict each to dimension $Q$. Write $`b=\log_2 Q`$, $`\lambda=1/\sqrt s`$ and $`\rho=\ell/(sb)`$. For $`s\ge2`$ and $`\rho\lt\lambda`$ one must have

```math
 2sb\left(1-\lambda\rho-\sqrt{(1-\lambda^2)(1-\rho^2)}\right)
 \le W_s(s-1).
 \qquad (5)
```

This keeps Sra's exact spoke length before the estimate in (3.4). Polarize the squared norm independently at all sites. The $s$ identity wires result from $`2^{s-1}`$ orientations, identifying simultaneous reversal, of a two-copy pairing across one transversal cut. Each orientation has cut rank at most $r$ from its common output index. This also fits the [G379 comparison](../../../../SOURCES.md#euclidean-prices) with $`2s`$ slots, $s$ crossed pairs and at most $`2^{2s}`$ terms in its large-alphabet range $`2s\le(\log_2 Q)^{1/3}`$. The direct use of E379 here has no such slot cap.

Put opposite wire terminals at $`\pm e_i`$. For each orientation $`\epsilon`$ put its two supply sites at $`\pm t\lambda\sum_i\epsilon_i e_i`$ for $`0\lt t\le\lambda`$. These sites stay in the terminal convex hull, so the width stays $`W_s`$. Each supply distributes the indices on its side by a linear map on the rank label. The $`2s`$ spokes of dimension $Q$ each have length $`\sqrt{1-2\lambda t+t^2}`$ and the rank wire has length $`2t`$. Comparing the sum to the target gives

```math
 2sb\left(1-\sqrt{1-2\lambda t+t^2}-\rho t\right)\le W_s(s-1).
```

The maximum on this interval occurs at $`t=\lambda-\rho\sqrt{(1-\lambda^2)/(1-\rho^2)}`$ by differentiation. Substitution gives (5). For example at $`s=2,b=30,\ell=32`$, equation (4) gives only $`\ell\ge30`$. At $`t=1/4`$ the exact necessary inequality fails since

```math
 120\left(1-\sqrt{17/16-\sqrt2/4}\right)-16\gt 2\sqrt2=W_2 .
```

This is a comparison of finite inequalities, with no claim of a new asymptotic exponent.

### Counting large original factors

For $`r\ge2`$ and a proposed common dimension $Q$, define $`s_*=\lfloor4\ell^2/b^2\rfloor+1`$. If

```math
 4W_{s_*}(s_*-1)\le b,
 \qquad (6)
```

then at most $`s_*-1`$ residual sites can have dimension at least $Q$. Indeed, apply (4) to exactly $`s_*`$ such sites after restriction. The penalty is at most half of $`\sqrt{s_*}\,b`$, a contradiction. Thus for **every** product covered by the assignment and $`Q\gt d`$, this one redesign gives

```math
 \#\{i:q_i\ge Q\}
 \le \mathbf1_{C\ne\varnothing}+
       \min\{|B|,\lfloor4\ell^2/b^2\rfloor\}.
 \qquad (7)
```

When $`r=1`$ the residual contribution is zero at all $`Q\ge2`$. For a sufficient asymptotic threshold, $`W_s\le\sqrt{4\pi\ln(2s)}`$ by the Gaussian exponential moment bound. Hence (6) holds when $`b\ge C_0\ell^{2/3}(\ln(2+\ell))^{1/6}`$ for a sufficiently large absolute constant $`C_0`$. In fact whenever $`b/\big(\ell^{2/3}(\ln(2+\ell))^{1/6}\big)\to\infty`$, the penalty in (4) is little-oh of the leading term on every subset up to size $`s_*`$. The residual term then admits $`(1+o(1))\ell^2/b^2`$ as an upper bound.

In particular at $`Q=\lceil N^\epsilon\rceil`$ for fixed $`\epsilon\gt0`$ and large $N$, at most $`\lfloor\epsilon^{-2}\rfloor`$ residual sites reach that dimension. Apply (4) at the next integer, using $`r\le N`$ and $`b\ge\epsilon\log_2 N`$. With $C$ empty there is no extra site. This last bound already holds without any local certificates. A threshold logarithmic in the budget on **all** sites would be stronger, and remains unresolved here.

[Lean](Residual.lean) checks the slice dimension inequality, the strict register padding bound, the inversion used in (6), and the exact numerical separation given the three square-root relations. Reports use only `propext`, `Classical.choice` and `Quot.sound`. The register assembly, circuit charges and general comparison are by hand. Neither the external price theorem nor the full comparison has been independently checked here.
