# Verification of the two charging arguments

These are author checks. The probabilistic proof in [lower.md](lower.md) is self-contained. The Lean files check two combinatorial inferences in that proof with explicit assumptions. They do not formalize the entire lower bound.

## From point overlaps to the moment bound

[Overlap.lean](Overlap.lean) checks the double counting in [the hitting estimate](lower.md#a-hitting-estimate-for-mutually-exclusive-labels). Here is the exact scaling. Use $`h=2t`$ and let the sampling pool be a nonempty list of $N$ terms, sampled with replacement. List multiplicities allow rational weights. We only use uniform sampling in the compression. One can take $L$ divisible by six so all the following scales are natural numbers in both applications.

* The flag `f pre x` is true if the next term shares any evaluation point with the preceding list. The list is stored in reverse arrival order. The flag ignores the order within the list.
* The weight `w pre x` is the factor $`a^{|S_j\cap U_j|}`$ of (6). By multiplication over the tuple this gives $`a^{hd-|\bigcup_j S_j|}`$, independent of order. Here a repeated observation must have **the same label** at a shared point.
* Let $`A=3hd`$ and $`B=2R`$ for this check only. These are parameters `a` and `b` of `charge_moment`, separate from the negative sampling weight. The two local assumptions in the theorem are the unnormalized bounds from (6). In the second multiply the marked sum by $B$ to get at most $`B(3hd/R)N=2AN`$.
* For the natural-valued function `v` take the weight product if every term has a neighbor in the point overlap graph, zero otherwise. The condition `covered` says that at each step the term has an earlier or later neighbor. Thus `dom` and `cov` hold. Use the subtype of permitted terms for the element type so the bounds on prefixes apply to every list of length below $h$.

The proof uses the following way to sum over marked steps. Multiply each weight by $`A+B`$ at a marked step and by $A$ otherwise. The sum over next terms is at most $`4AN`$ at every prefix. By `both` at least one direction has at least $t$ marks. Thus for a covered tuple some direction multiplies the product by at least $`(AB)^t`$. The theorem `two_orders` charges to the sum of the two directions. The lemma `reverse_mass` checks the reversal of the tuple sum on a Cartesian power including multiplicities. The result `charge_moment` is

```math
(AB)^t\sum_{\text{ordered tuples}} v\ \le\ 2(4AN)^{2t}.
```

Divide by $`(AB)^t N^{2t}`$ and apply the factor $`2^{2t}`$ in (5). The bound is exactly $`2(64A/B)^t=2(96hd/R)^{h/2}`$. This proves the same estimate as marking a prescribed half of the steps in the hand proof. Interpolation, cancellation for an isolated term, the subtuple expansion (5), the weight identity and the conditional estimates (6) are hand arguments. Lean 4.19.0 reports only `propext` and `Quot.sound` for `both`, `two_orders`, `reverse_mass` and `charge_moment`.

## The two cofactor tests

[Cofactors.lean](Cofactors.lean) checks the incompatibility at the end of [the one-NOT argument](lower.md#why-the-hard-query-itself-is-no-cheap-one-not-source). Use a joint finite list of trials containing the sparse test $U$, the thin graph $Z$ and a full graph. Use multiplicities to realize the joint law. Here the union is `join` and consistency at points is `ok`.

The theorem `obstruction` assumes the cofactor identity, the positive ordering $`A\le D`$, preservation of $G$ and $F$ under the indicated unions, and rejection on the two graph words. Its `likely` premise requires more than nine tenths of trials to have $`F(U)=1`$ and $`Z\cup U`$ consistent. The union bound $`1-Q^{-k}-2k\rho\gt 9/10`$ supplies this. The last two hypotheses are (10) for the high and low cofactors on the corresponding marginals. The proof checks that the first alternative needed for $D$ and the resulting acceptance of $A$ violate the second comparison. It counts on one joint list and never multiplies probabilities of dependent events. Lean reports `propext`, `Classical.choice` and `Quot.sound`. The distributions, their spread bounds and (10) itself remain hand arguments.

## Exact finite checks

[moments.py](moments.py) computes the fourth central moment by both a direct sum over test words and expansion over all 20,736 ordered tuples of four terms. The pool consists of the twelve assignments of one common label to two of four points with two possible labels. For product sampling without thinning it gives $`7/54`$, and with retention one half it gives $`730/27`$. In each case it checks (5), the two product orders, the overlap count and cancellation on all 384 tuples with an isolated term. Distinct labels at a single point give centered product expectation $`-1`$ for two normalized singleton terms, despite no common observation. This is a control against using ordinary observation disjointness to justify cancellation.

A second test enumerates the nine affine graphs on three field points over three symbols and every thinning mask. It checks exact independence through two distinct points, failure at three and the pair moment after thinning. These small examples check identities. A separate integer and rational calculation checks the parameter inequalities of (9)–(10) for 178 choices with $`L=72,78,\ldots,600`$ and both choices of $`\theta`$. Large exponents are compared symbolically. [The structural tests](application.md#finite-checks) use the actual two-layer relations and mixed tables.
