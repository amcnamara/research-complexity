# The price of choosing a cover after the law

**SUPPORT · circuit · candidate hand theorems.** For all sufficiently large admissible orders let $`2\le b(P)=P^{o(1)}`$. Use the [exact mixed paired experiment](cover.md#the-two-orders-of-choice) at $`P=16v`$, $`g=\lceil\lg\lg P\rceil`$, with $`\lg=\log_2`$. Size is $`O(P^\sigma)`$ and paired advantage is $`\Omega(P^{-\eta})`$, with fixed nonnegative exponents. The law may depend on the matrix.

**The law-dependent hypothesis is unconditional.** Two balanced blocks and a single complemented input outside each block give $`(\sigma,\eta)=(0,1)`$. Under a cover fixed before the law, every inverse polynomial advantage requires $`\Omega(P^2/\lg P)`$ gates in the worst case. This rules out exchanging the quantifiers with vanishing losses in the two exponents. It does not refute a conversion with arbitrary polynomial overhead. Such an implication is equivalent to an unconditional positive answer to the original [fully monotone weak-test question](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#exact-equivalence-and-one-sided-weak-testing), which remains open.

## Exact exponents below quadratic size

For $`0\le\sigma\lt2`$, allowing a cover of at most $`b(P)`$ blocks **after** seeing the law, the achievable exponents are precisely

```math
 \eta\ \ge\ \max(1-\sigma/2,1/2). \qquad (1)
```

* [Two signed thresholds](threshold.md) on opposite halves give the upper construction with sample size $`s=\lfloor P^{\min(\sigma,1)}\rfloor`$. The gates for both tests together fit the bound. At the left endpoint [two complements](cover.md#two-coordinates-suffice) already suffice.
* Use [the diffuse law](matrix.md) and [the incidence estimates](incidence.md). The matrix has $`N=P+g`$ auxiliary positions. Any cover has a block containing $`j\ge N/b(P)`$ of them. Its test has fewer than $`cm^2/\lg m`$ gates eventually, where $`m=P/4`$. Its advantage is at most $`O(2^g g/\sqrt j)+2^{-\Omega(P)}=P^{-1/2+o(1)}`$ as an upper estimate. Thus $`\eta\ge1/2`$.
* For $`\sigma\lt1`$, at most $`O(P^\sigma)`$ auxiliary variables reach the output even with both signs free. Indeed a connected ancestor graph with $G$ binary and $U$ unary gates has at most $`2G+U`$ edges, hence at most $`G+1`$ source vertices. The small-observation estimate gives advantage at most $`O(gP^{\sigma/2-1})+2^{-\Omega(P)}`$, forcing $`\eta\ge1-\sigma/2`$.

Consequently the smallest combined exponent $`\sigma+2\eta`$ is two, even allowing $`\sigma\ge2`$. The example proving the lower bounds has [an exact fully monotone readout](matrix.md#exact-gates-on-these-same-laws) at $`O(P^2/\lg P)`$ on the indicated laws. It cannot rule out a transformation preserving just the **combined** exponent. It does show that such a transformation at combined exponent two would have to reach essentially quadratic size and subpolynomial inverse advantage.

## How many covers must be available?

Suppose a list of $R$ covers is posted after the matrix but before the law. Each has at most $b$ blocks. After seeing the law, choose one cover, with tests allowed to depend on the law. Even allowing different tests for every block, a subquadratic exponent and inverse polynomial advantage require

```math
 (g-1)b^R\ge P+g. \qquad (2)
```

Indeed take the fixed matrix of [the selectable gap construction](matrix.md). Label each auxiliary position by one block containing it in each cover, choosing arbitrarily when they overlap. If (2) fails, some $g$ positions have the same label in all covers. Choose the single law placing the gap precisely there. Whatever cover is then selected, the corresponding block test is monotone on all these positions. The bound is $`2^{-m/16}`$ even for $`cm^2/\lg m`$ gates. This gives the stated worst-case gate lower bound whenever (2) fails, in particular for one predetermined cover and for fully monotone tests.

Conversely $`(g-1)b^R\ge q`$ suffices with just two complements, by [the digit partitions](cover.md#a-small-predetermined-list-still-suffices). Since $`q=6P+5g+6`$, the minimum number of covers for **some** inverse polynomial advantage at subquadratic exponent is $`\log_b(P/(g-1))+O(1)`$. These bounds concern a choice made before drawing the word. They do not supply a selector circuit for an unknown law.

At a different scale, when $`b^R=P^{o(1)}`$ one can convert a hypothesis with such a list to the earlier fixed-cover criterion. Fix the common refinement by the same labels on **all** positions. For each law the successful cover supplies a mixed test for each cell by using the test of the containing block. This works for every law on the fixed refinement. Hence [routing](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/routing.md#orders-and-first-missing-implication) preserves both exponents up to vanishing losses at all large orders. This remains useful for hypotheses outside the range of (1). For unconstrained choices after the law, [randomly placing the smaller input first](cover.md#random-placement-before-the-cover) can leave exponentially little whole-copy mass while both tests win on split copies.

## What reaches the host

Keep [the ordered whole-link family and singleton charge](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/transfer.md#one-family-before-budgets) fixed once at each sufficiently large order $v$, with $`P=16v`$, before choosing any budget. This uses the same earlier-end ownership of whole link interiors, consecutive prescribed labels, ordered requests and charge only at the first core vertex. Accept every superset of an Alice word and reject every subset of a Bob word over the full product. Other answers are arbitrary. Require zero final error. Count each physical binary AND, OR and unary NOT, including input complements, once with free wires, constants, input variables, depth and fan-out.

Let $`K_a(P)`$ be the least number of NOTs at total size $`P^a`$. The [finite price and amplification](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/transfer.md#weak-test-through-to-zero-final-error) apply **if fully monotone** tests are obtained for every law and matrix. At exponents $`\sigma',\eta'`$ the exact host size is at most

```math
 O(P^3+P^{2+\sigma'+2\eta'}(\lg P)^6),\qquad
 K_a(P)\le \lceil\lg P\rceil-\lfloor\lg(g+1)\rfloor
```

for every fixed $`a\gt\max(3,2+\sigma'+2\eta')`$. The strict inequality $`\sigma'+2\eta'\lt6`$ would therefore suffice at cap eight, including vanishing losses from the common-refinement case. Inserting (1) directly would use signed tests in a step requiring monotonicity on **all** positions. The two-complement example shows exactly where the size-preserving inference fails. The separate [exact sparse-matrix comparison](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/transfer.md#the-sparse-price-and-the-supervisors-histogram-test) is unchanged.

The [checked lower bound](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication) retains simultaneous induced packing, fixed-alphabet Index lifting to rational polynomial calculus and the connected rational Tseitin degree bound. It gives $`K_a(P)\ge\lg P-\lg\lg P-O_a(1)`$. The [ordered upper comparison](https://github.com/amcnamara/research-complexity/blob/bc46dd502386253e31b5fd769f95f5da3387b2df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md) gives $`K_8(P)\le\lceil\lg P\rceil-11`$. This work changes neither host bound. A stronger question is whether the fixed-cover condition can be achieved at a quadratic or larger exponent below six with the required advantage. For law-specific covers, even requiring constant advantage forces essentially quadratic size on the diffuse law.

See [provenance and replay](checks.md) for primary comparisons and the boundary of formal verification.
