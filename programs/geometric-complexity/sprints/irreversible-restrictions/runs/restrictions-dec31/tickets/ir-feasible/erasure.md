# A paid alternative using short combinations of actual responses

**RECURSE · signed · author result.** A small eigenvalue need not be repaired in the chosen decoding. The comparisons that produced its cancellation may already contain many short readings of price directions. This test charges such readings, including ones recovered by changing the signed sum of predecessor signals on the actual register patches. Failure forces a simultaneous property of the full remaining response table after deleting a small set of positions.

Use [the graph, prices and equations (1)–(3)](split.md) at `19741de0d49ea1d7375ca4373f6fc2e91da8583c`. At each sign $a$ choose one actual open patch, fixed across all the tests below. Keep the decoder $F$ fixed on this graph. Denote the two arrays of response rows at position $i$ by $`f_i^+,f_i^-`$, as functions of $a$ with values in $`(\mathbb R^u)^*`$. All linear combinations of arrays use real scalars fixed **over the entire family of signs**. Either or both slots may enter a combination. At most one is nonzero at a given sign. A persistent tie supplies neither.

## The test

Fix $`0\le d\le u`$ and $`0\le\varepsilon\lt2^{-d}`$. Call a set of positions $J$ sufficient if some linear combination of their arrays agrees with a nonzero vector polynomial of degree at most $d$ on all but an $`\varepsilon`$ fraction of the sign cube. Here nonzero means as a function on the cube, and degree means multilinear degree. In particular an exactly recovered raw affine price row is sufficient at $`d=1`$. The tolerance concerns only this auxiliary test. Every child computes the exact support.

For any nonnegative weights $`\lambda_J`$ on sufficient sets with $`\sum_{J\ni i}\lambda_J\le1`$ at every physical gate, a single exposure deletes at least

```math
              \left\lceil (2^{-d}-\varepsilon)\sum_J\lambda_J\right\rceil .     \qquad (21)
```

Indeed a nonzero scalar component of the polynomial is nonzero on at least a $`2^{-d}`$ fraction. Take one monomial of its maximum degree. Fixing the other coordinates arbitrarily preserves that coefficient, so at least one assignment to the chosen variables gives a nonzero value. This is the elementary cube case of the [Alon–Füredi bound, stated as Theorem 1.1 by Bishnoi, Clark, Potukuchi and Schmitt](https://arxiv.org/pdf/1508.06020v2#page=3) ([journal](https://doi.org/10.1017/S0963548317000566)). At every nonzero agreement the combination uses at least one actual strict gate in $J$. Average the weighted inequalities over one common uniform sign and choose a maximizing trial. The derivative and the net cost rule are exactly those of [the one-child argument](split.md#one-child-and-scope).

This test can recover a raw row through arbitrarily many intermediate cancellations. For example, in normalized wiring the identity

```math
                  B_i T_a=f_i^+(a)+f_i^-(a)-\sum_{j\lt i}A_{ij}f_j^+(a)         \qquad (22)
```

is sufficient when the left side is nonzero. One may replace the last sum by any shorter expression agreeing on the actual patches. No statement about its value on other prices is needed because the expression is used only to **count** strict gates. It is not substituted into the derivative. The derivative uses the original wiring and every strict choice together. Importantly, if an all-price rewrite preserves the old gap functions and their orientations, the old combinations persist regardless of how dense the new wiring is. Refine each old patch to accommodate the new signs. New cost still has to be deducted.

## What a cheap survivor would require

Let $s$ bound the actual strict count over the chosen patches, and let $t$ be a positive integer. Put $`\gamma=2^{-d}-\varepsilon`$. There is one set $H$ of at most $`ts/\gamma`$ positions such that all of the following hold.

1. Outside $H$, **no** at most $t$ positions are sufficient, even using arbitrary signed combinations of both slot arrays and the stated error allowance.
2. After removing $H$ the remaining arrays still span a subspace of the pure mixed functions $`a\mapsto a^\top C`$ of dimension at least $`u^2-2|H|`$, for real $`u\times u`$ matrices $C$.
3. The same $H$ works even if one asks for such a large subspace obtained by **each** valid fixed decoder's own coefficients. The subspace may depend on the decoder. Every nonzero member needs more than $t$ remaining positions under **every** re-expression within those positions, at $`d\ge1`$.

For the first claim take a maximal disjoint family of sufficient sets of size at most $t$. Its union works and its size follows by (21). For the second, (3) supplies the mixed functions through $F$ and their dimension is $`u^2`$, by independence of the signs. Erasing both slots at each member of $H$ can cost at most $`2|H|`$ dimensions. For the third, in the decoder's representation of $`a^\top C`$, require $C$ to be Frobenius-orthogonal to each of the at most $`2|H|`$ decoded columns of $H$. This leaves at least the stated dimension, and invokes no choice of signs after changing coefficients. The dimension deductions are checked in [Erase.lean](Erase.lean).

### A consequence for actual incoming wires

Take $`d\ge1`$. Let $J$ consist of positions outside $H$ whose raw rows $`B_iT_a`$ are linearly independent **as functions**. Suppose for these rows one writes

```math
                 f_i-B_iT=\sum_{k\in U} c_{ik} X_k+\sum_{j\in H} e_{ij} f_j^+ ,
                          \qquad i\in J ,                                     \qquad (23)
```

where each $`X_k`$ is either slot of an unerased position and the coefficients are fixed across signs. Use any such expressions involving at most $t$ unerased **positions** in total including $J$. Then the matrix $`(e_{ij})`$ must have full row rank. In fact the combinations of the erased rows on the right must be independent even modulo the span of the available slots in that same small set of positions. Otherwise a nontrivial combination of (23) recovers a nonzero affine row outside $H$ on at most $t$ positions, contradicting the first claim.

For the actual wiring take $`e_{ij}=A_{ij}`$ and retain the other nonzero terms from (22). Zero responses can be omitted. Thus every such small neighborhood must draw independent contributions from the same exceptional set, even after signed substitutions valid on all chosen patches. The test permits arbitrary depth and fan-out. A graph can avoid it by using many outside parents or genuinely independent erased signals. No argument here prevents those possibilities simultaneously.

## Costs at records and after replacement

Start at length $m$ with $M$ gates, take any first step removing $`O(\log m)`$ labels, and let $N$ include every repair and any complete replacement. Choose $`u=\Theta(m)`$ and the register on this **current** graph. With $k$ the total label loss and $`L=\sum_J\lambda_J`$, the one-child margin against [sprint (2)](../../../../SPRINT.md#the-test-at-a-hard-length) is at least

```math
                   M-N+\lceil\gamma L\rceil-M(1-f(m-k)/f(m)).                 \qquad (24)
```

The first step can be omitted. A later step must recompute the arrays, signs, decoder and packing. No control is presumed to survive an arbitrary change of representation.

* For $`N\le M`$, a disjoint family of sufficient sets covering an $`\eta`$ fraction of current gates with size at most $t$ gives net fraction at least $`\gamma\eta/t`$. Thus $`\gamma\eta m/(t\log m)\to\infty`$ would beat $`Ak/m`$ for every fixed $`A\ge4`$ at the corresponding records. A fixed positive lower bound for $`\gamma\eta/t`$ at every large minimum would give $`2^{\Omega(m/\log m)}`$ by iteration to half length.
* Net certified savings of order at least $`m^2/\log m`$ would suffice at near-cubic record lows tending to zero, and $`m^2\log m`$ at cubic record lows, since the required fraction is at most $`3k/m`$ in both cases.
* If counting-scale minima occurred on a sequence, take strict records of $`G(m)/m^3`$ up to those lengths. They tend to zero and still have $`M=O(m^2\log m)`$ since $`\log m/m`$ is eventually decreasing. With a nonincreasing first cost the final derivative at **every** sign and patch must have $`s=O(m\log^2 m)`$ new strict gates by (24)'s underlying record comparison. Take $`d=1`$, $`\varepsilon=1/4`$ and $`t=\lfloor m/\log^3(2m)\rfloor`$. Then $`|H|=O(m^2/\log m)=o(u^2)`$. For *every* choice of patches there must be a set of this size such that almost all $`u^2`$ mixed dimensions survive, but any at most $t$ positions outside it fail even approximate affine recovery. Ruling this out on one affordable path at each such record would beat counting.

## Adverse tests

In [the actual relay](relay.md) at `a41b0c7cff2c92277c9fd1e21383203eb953d604` every clamp gap has a nonzero affine response, independently of which decoder is used. Its two slots together recover it. So (21) gives at least $`KD`$ strict gates at $`d=1`$ without crediting any old gate, even with the poor decoder. Direct evaluation gives $`2KD`$ clamp deletions. The entire addition costs more than either number. Starting from the original graph and adding these gates produces no new net bound.

At the opposite extreme the terminal rows of [the routing tree](split_check.py) are scalar multiples of point indicators on three signs. On $w$ signs the same binary tree construction gives $`2^w`$ terminal rows, each supported at just one sign, even though their span contains all affine functions. Using only the leaves under this scalar reading, at least $`2^{w-1}`$ positions are needed for any nonzero exact affine function. Equality holds for an indicator of one bit value. The tree itself has earlier comparisons. This is a counterexample to inferring short **terminal** recovery from spanning alone. It makes no claim that the full graph can evade (21).

**Open.** Neither an adequate packing nor a contradiction to the simultaneous erasure requirements is established. Arbitrary lift pairs have no assumed response decomposition into positive and negative gates. See the [separate tight-row proof](lift.md) for $V$.

## Verification

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-feasible
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Erase.lean")
node graph/github_math.cjs "$d/erasure.md"
```

Both Lean reports use only `propext`, `Classical.choice` and `Quot.sound`. The witnesses, packing and growth conditions are hand deductions. To check the leaf example, run this in the ticket directory. The affine functions supported on a given set form the kernel of evaluation on its complement.

```python
from itertools import product
from split_check import extend

signs = list(product((-1, 1), repeat=3))
sizes = []
for mask in range(256):
    basis = {}
    for j, a in enumerate(signs):
        if not (mask >> j) & 1:
            extend(basis, (1, *a))
    if len(basis) < 4:
        sizes.append(mask.bit_count())
assert min(sizes) == 4
```
