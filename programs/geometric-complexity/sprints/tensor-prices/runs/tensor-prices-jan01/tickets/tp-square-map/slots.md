# Even an arbitrary function of the common output has a price ceiling

SQUARE · [Boolean transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

The [first obstruction](kernels.md) addresses a fixed real linear map. Here allow **any** common function of the output vector, even without a bound on computing that function. It must have finitely many real output coordinates and preserve squared lengths at all observed words. It receives no extra word index. Input substitutions and compositions are as in [the test](kernels.md#order-of-operations). In particular no constraint is imposed at tuples mixing synthetic and observed inputs.

**Claim.** There are explicit strictly positive sources with one compatible solution working on any tree and with all the following properties.

* On every nonempty subset $A$ of the bits, even after other bits are pinned, the joint row rank before the map is at least $`|A|+1`$. The **whole** span satisfies the observed exterior length equations at once on every cut.
* For every output function, every partition and any choice of $s$ tested blocks, the achievable synthetic dimensions, even for independent bilinear slots, obey

```math
 \prod_{i=1}^{s} q_i\ \le\ 2^s (n+1)^4 .
 \qquad (1)
```

Here $n$ counts the bits of the source. Untested slots may be fixed to arbitrary nontrivially paired combinations. Pins and cuts can be chosen after the map. Thus a common dimension $q$ satisfies $`q\le2(n+1)^{4/s}`$. In particular it cannot be a fixed positive power of $n$ on an unbounded number of blocks. This rules out the proposed superpolynomial comparison on this witness. It allows small-dimensional simultaneous composition.

## One short list of products for every cut

Let $`n=2^k-1`$. Label the bits by the different nonzero elements $a$ of the group $`G=(\mathbb Z/2)^k`$. For a word $x$ let $`h(x)=\sum_a x_a`$ be its ordinary weight and $`g(x)=\sum_a a x_a`$ its group sum. Use

```math
 f(x)=4^{h(x)},\qquad z(x)=2^{h(x)} e_{g(x)}\in\mathbb R^{n+1}.
 \qquad (2)
```

The monotone source is one unary product. Write $`\chi_b(g)=(-1)^{b\cdot g}`$ using the binary dot product. The indicator of $`g(x)=u`$ is the average over $b$ of $`\chi_b(u)\prod_a\chi_b(a)^{x_a}`$. Indeed for a nonzero discrepancy a flip of a differing bit of $b$ reverses the sign. Thus $z$ uses $`n+1`$ products shared across coordinates, computable on every common tree. With $`O((n+1)^2)`$ amplitude edges the separate square bound is $`O((n+1)^5)`$.

At an exterior assignment $d$ a row combination on $A$ evaluates to

```math
 2^{h(d)}\,S_{g(d)}\sum_c\lambda_c 2^{h(c)} e_{g(c)},
```

where $S$ denotes translation of the group basis and pinned bits are included in $d$. Each translation is an isometry. Consequently the full row span has the prescribed exterior ratios and dimension the number of attainable group sums on $A$. The zero word and the single-bit words alone give $`|A|+1`$ distinct sums. This argument holds simultaneously at every choice of pins and cut. High individual ranks do not certify simultaneous composition.

Any common remapping gives a vector table $`v(x)=F(h(x),g(x))`$. Assign arbitrary values at unused pairs. Expand on the group in the same characters. For each character its vector coefficient at $`h=0,\ldots,n`$ is a linear combination of $`b^h`$ for $`b=1,\ldots,n+1`$ by Vandermonde inversion. Thus

```math
 v(x)=\sum_{\ell=1}^{R} c_\ell\prod_a p_{\ell a}(x_a),
 \qquad R=(n+1)^2 .
 \qquad (3)
```

One may use precisely the unary factors $`(b\chi_u(a))^{x_a}`$ indexed by $`(b,u)`$. This list is independent of the remapping, basis, signs, tree, cuts and pins. For the ordinary XOR matrix calculation see [Shi and Zhang, p. 2](https://arxiv.org/pdf/0808.1762#page=2) and [Montanaro and Osborne, proof of Observation 4](https://arxiv.org/pdf/0909.3392#page=8). Here one list works with vector coefficients and an ordinary weight statistic.

Even realizing such a prescribed remapping at the word level costs at most $`O(R(n+p+1))`$ amplitude edges for $p$ output coordinates by computing these products and summing. Explicit squares and links cost $`O(p(R(n+p+1)+1)^2+p)`$. This is a nonuniform existence bound for the resulting table. We do not assume the procedure for choosing the map is inexpensive. Our upper bound on usable dimensions does not charge any cost to the map, so granting additional power to choose it cannot help. In this example the length condition was not needed for (3).

## Fixed-cut count after polarization

More generally suppose the actual vector has (3) just on the tested blocks with $R$ terms, allowing the coefficients to be arbitrary vector functions of **all** remaining words. Regrouping the product within each tested block is exact. After any local linear substitutions, the dependence of a single term on that block is through one scalar linear form, also if the substitutions were first defined on a row quotient. Pinning or linearly contracting any untested inputs merely changes the coefficients.

Polarize as in [the independent slot test](kernels.md#a-vanishing-criterion-for-simultaneous-substitutions). If the target is a product of bilinear forms of ranks $`q_i`$, restrict to dual bases so the matrix with all left slots against all right slots is identity of size $`\prod_i q_i`$, up to a nonzero scalar. If there are untested slots, substitute pairs with nonzero pairing there. Fix two product labels for the two copies of the vector and one orientation of the $s$ tested pairs. The dependence on the left slots is a product of linear forms, and likewise on the right. All swaps on other slots and the output pairing contribute a **scalar** independent of those left and right slots, since the labels have already been fixed. The result on the fixed cut has rank at most one. There are $`2^sR^2`$ choices. This proves (1) and its general version with $`R^2`$ in place of $`(n+1)^4`$. In the real norm test the same identity follows by taking the coefficient linear in both arguments at each site after substituting their sum and dividing by $`2^s`$.

This calculation pays for the two separately chosen product labels. A varying cut that pays just the actual output label in each orientation would give the [external price comparison](kernels.md#crossings-and-the-field-price). The fixed-cut calculation here relies on the extra structure of the designed vector and requires no external theorem. For example take $`s=\lfloor(\log_2 n)^{1/3}/4\rfloor`$ and balanced blocks. Before the map every individual span admits at least $`\lfloor n/s\rfloor`$ dimensions with the required exterior ratios. A proposed simultaneous dimension $`q=\lfloor\sqrt n\rfloor`$ lies in the G379 slot range for large $n$ and violates (1).

## What the test still permits

A map sending the observed vector to the scalar $`2^{h(x)}`$ is entirely legal here. The scalar solution is easy from the source. The quantitative point is that even if an adversary seeks **large** spaces and keeps every output coordinate, no map can force them simultaneously. The same bound for functions of the output is not claimed for a general circuit reading the word again. Such a circuit may distinguish two words giving the same vector. Indeed (3) would fail for arbitrary tables.

[Lean](Slots.lean) checks the count from a matrix factorization through two labels and an orientation, and expansion of a product over orientations. Both reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](slots.py) verifies the 64-product representation of a nonlinear length-preserving map on all 128 words at seven bits, and the dimension count on 14,197 nonempty row choices with pins. The universal factorization and word-level cost bounds rely on the hand proof. Independent review and priority remain open.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map
python3 -B "$ticket/slots.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Slots.lean")
node graph/github_math.cjs "$ticket/slots.md"
```
