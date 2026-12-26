# Which truncation supports an exact finite pairing

SYNTH · cr-cluster-prior · transfer limit for COINS · 26 December 2026 UTC

The assigned [degree truncation](../cr-fixed-contrast/power.md) was published at `c72031b957f1e9ae924bcd2bf02c2dac1724f527`. During this comparison COINS independently published a [finite pairing](../cr-fixed-contrast/pairing.md) at `2b79aaa040d262ea0588748aacb0068efee40896`. It states exact simulation at contrast increment $`2^{-32}`$ with quasipolynomial size. Here are two implications for the prior-art question and a control for the alternative [support cutoff](supports.md). They do not constitute a review of that construction.

## Conditional transfer at the requested contrast

Assume COINS's [coefficient counting with balanced products](../cr-fixed-contrast/pairing.md#truncation-with-complex-exponents), [split average and correction](../cr-fixed-contrast/pairing.md#an-exact-real-pairing), [common-tree compilation](../cr-fixed-contrast/pairing.md#edge-budget) and [local list lemma](../cr-fixed-contrast/local.md#statement). Take $`K=\lceil\log_2(n+1)\rceil`$ as in the pairing. Its two vectors have inner product one and the corrections are sums of exponent-balanced products. This is a way around the [standalone reciprocal obstruction](inverse.md). Neither that obstruction nor [the degree test for scalar totals](scalar.md) applies to the paired formula.

For the analytic input even the weaker [complex bound](supports.md#one-zero-free-bound-for-arbitrary-leaf-laws) from Barvinok suffices. A nonempty connected coefficient of degree $j$ is still a polynomial in the exponent $p$ of degree at most $j$ vanishing at zero. Dividing by $p$ and using maximum modulus gives $`|p|40^j`$ for $`|p|\le1`$. In (17) this substitutes 40 for 32. The remaining factor is $`16\cdot26^{j-1}\le26^j`$. In particular the bound including the scalar coefficient sum of 20 from the correction step is adequate at the assigned $`\delta=2^{-24}`$. Indeed each surviving nonconstant term has $`j\ge K\ge3`$ when $`n\ge4`$, so

```math
 20(40\cdot26)^j\,2^{-24j}\le2^{-12j}.
```

For smaller $n$ use one weighted singleton-product indicator per word and square it, on any one tree. This fixes the only numerical use of the smaller contrast in the coefficient estimate. The finite average concerns polynomials in the exponent, so changing $`\delta`$ leaves its degree and nodes unchanged. In particular the substitution also works directly with COINS's bound $`20\cdot2^{10j}`$ before scaling.

Under those premises this gives exact $P$ at **the same contrast as the assigned approximation**, for arbitrary external leaf slices and internal bonds at most $r$. The cost remains $`(1+r)^{O(1)}2^{O(\log^2(n+1))}`$ total expanded edges including square products and final links. The bottleneck is (20). Multiplying $`O(K)`$ factors, each with boundary dimension $`2^{O(K)}`$, may require separate descriptions of many crossing components. The estimate for a single balanced coefficient does not compress that product of dimensions. In the subsequent [COINS obstruction](../cr-fixed-contrast/slice.md) at `b3f74fc58dd0b35a4a27775d97cf63be99beb36a`, one separated summand of (19) itself requires quasipolynomial size on every tree under the stated construction. Taking this candidate as given, a polynomial route must allow recombination before compiling those summands or change the construction. The original source in that test still has efficient squares.

[Threshold.lean](Threshold.lean) proves the displayed numerical absorption after clearing the denominator, with only `propext` at trust zero. The counting, polynomial average, identities, exact lists and cost are imported premises. A subsequent change to those premises requires revisiting this implication.

## The support cutoff fails a premise of the pairing

Take the same $K$ with $`n\ge4`$. The [Molnár-style cutoff](supports.md#apply-subset-inversion-after-marginalization) can be defined by the same formula for this $K$ and any complex $p$, using positive real restricted values raised to $p$. It cannot simply replace all the degree truncations in the universal positive formula (18), even if one is free to change the number and locations of its fixed nodes.

On the internal path choose exactly $K$ consecutive active sites. At each make the factor on the selected leaf slice equal to $`e^y`$ independently of the two hidden labels, for $`0\lt y\lt\log(1+\delta)`$. Give an unused slice value one, let all other sites be one and use fixed deterministic leaf labels. This is legal also at a path endpoint. Each restricted power factors, and only the term containing all $K$ sites is suppressed. Thus

```math
 C_p=Q(e^{py}),\qquad Q(X)=X^K-(X-1)^K .
```

As in (18), fix the $`4h`$ nonzero constants $`c_\ell`$ in opposite pairs. Consider **any** finite collection of nonzero nodes $`z_j`$ and positive weights $`w_j`$, independent of the source entries. A split summing to one half already excludes a zero node. The identity needed for the direct substitution would imply

```math
 \sum_j w_j\prod_{\ell=1}^{4h} Q(e^{z_j c_\ell y})=1
```

throughout that interval. Expand into exponentials. Choose a real linear functional on the complex plane nonzero at all the $`z_j c_\ell`$. Within node $j$ the maximal projected frequency comes from selecting degree $`K-1`$ on the $`2h`$ positive projections and degree zero on the other $`2h`$. This choice is unique, has strictly positive projection and has coefficient $`K^{2h}((-1)^{K+1})^{2h}=K^{2h}`$. At the overall maximum all contributing coefficients are positive, even if frequencies coincide. A nonzero frequency therefore survives. Distinct exponentials on an interval are linearly independent, by differentiating at an interior point and using the Vandermonde determinant. This disproves the identity.

The quantifier here concerns nodes and positive weights fixed **across input tensors**, precisely the universality in (18). Adaptive choices for each tensor, or a different identity, require a separate argument. The degree truncation avoids this counterexample because it is polynomial in $p$ of uniformly bounded degree on each instance size.

## Inverting the support substitute also fails

For completeness the [comb test](inverse.md#an-all-cuts-specialization) extends to $`C_-`$ with the original $`K=\lceil\log_2(n+1)\rceil+1`$. On a small real neighborhood of zero in the free tensor entries, all restricted $`Z_U`$ are positive. The cleared reciprocal minors are real analytic there. Use the signed blocks from that test, initially with very small site scalars so as to remain inside the neighborhood.

A restriction depends only on which blocks are completely present. Inversion therefore has zero weight on any set with a partial block, by pairing subsets differing in one site of that partial block. Two adjacent complete blocks are suppressed by the support cutoff. On separated complete blocks the retained coefficient factors. The same path recurrence now has activities $`b_j=(1+w_j)^{-1/2}-1`$, where $`w_j`$ is the product of site scalars in a block.

Suppose one of the specified cleared minors vanished identically on that neighborhood. In variable blocks realize $`w_j=2\epsilon c_j(x)`$ with $`c_j(x)`$ the prime product of [the comb](inverse.md), for arbitrarily small positive $`\epsilon`$. For fixed size this is possible with arbitrarily small site scalars by distributing the root of the scale among the sites. At each constant block fix all but one site scalar to small nonzero values and vary the remaining one. The constant-block activities range independently over open intervals. The cleared minor, a polynomial in those activities by the path recurrence, must then vanish for **every** choice of constant-block activities.

In this polynomial only, substitute $`b_0=t/\epsilon^a`$ and the two constant activities per triple equal to $`-1`$. The variable activities are $`-\epsilon c_j(x)+O(\epsilon^2)`$. The diagonal transfer in the comb test gives a limit $`(-1)^a(1+t\prod_j c_j(x))`$. At sufficiently small fixed positive $t$ the limiting cleared minor is nonzero, a contradiction. Hence no individual minor vanishes identically. Their finitely many nonvanishing sets, also intersected with those for the original $B$, are open dense in a small connected neighborhood of zero. Choose a point in their intersection with the strictly positive box, keeping both multipliers positive by continuity. This gives the same exponential inverse and inverse-square lower bounds on **one** legal instance for both cutoffs. The general analytic argument has no independent review.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-cluster-prior
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Threshold.lean")
node graph/github_math.cjs "$ticket/pairing-limit.md"
```
