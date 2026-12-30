# All central prefix tests at the counting scale

**Author claim.** Put $D=n(n+1)/2$ for $n\ge2$. There is a single zonotope $Q$ with $2n$ lift inequalities on the **singles alone** for which the exact paired slacks of $R=C_n+Q$ have a common factorization of width $O(D\log D)$ on every ordered-prefix center. This holds simultaneously over **all nontrivial splits of all sizes**, every order at every selector, and **all** columns $p(x)+q$ for $q\in Q$. It includes one preimage per word for any fixed choices of $q_x$. The width order is optimal for the all-column test. This is a ceiling on that test, with no upper bound asserted on $\mathrm{xc}(R)$.

## Rows

Use the [ordered prefixes](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. Split the labels into $n-m$ selectors and $m$ payloads, both nonempty. Use $P=m^2+1$ on selector singles, $-2P$ on selector pairs, one on payload singles and two on payload pairs. A cross pair from selector $i$ to payload $j$ has weight $-(2a_i(j)-1)$, with $a_i$ any permutation of the positions. If $u$ selectors and $l$ payload bits are on, the score before the cross terms is

```math
 P(1-(u-1)^2)+l^2.
```

The support is $P$. With one selector on the $l$ cheapest cross costs sum to $l^2$. Equality occurs exactly at its prefixes. With any other selector count the score is at most $m^2$. Include positive scalings, and the zero test by continuity.

## A cone for every split together

Use the [price criterion](cone.md) with readings

```math
 a_i=n w_i-\sum_{j=1}^n w_j,\qquad z_i\ge\pm a_i,\qquad z=\sum_i z_i .
```

Here $w_i$ are the singles of the row. The image of the signed unit cube by the transpose of these readings is $H$. The final summand will be $Q=M H$. The cone has the following further variables and constraints.

1. Use scale $\lambda\ge0$ and $0\le s_i\le\lambda$. Require $s_i\le z_i+a_i$ and $\lambda-s_i\le z_i-a_i$. At exact height $z=h_H(w)$ each $s_i$ is zero or $\lambda$. When $\lambda\gt0$ the sign must be strict. The test readings before scaling are $m(P-1)$ and $-(n-m)(P-1)$, so each center passes with its selector indicators times $\lambda$.
2. Write $L=\sum_i(\lambda-s_i)$. Require $0\le t\le(n^2+1)\lambda$ and

```math
 t\ge 2jL-j^2\lambda\qquad(0\le j\le n,\ j\text{ integral}).
```

On a split this forces $t\ge m^2\lambda$. Use $t=P\lambda$ on the given rows.

3. For each label $i$ use an $n$-vector $d_i$ in the $\lambda$-scaled permutahedron of $(1,3,\ldots,2n-1)$. At a tested selector put the $m$ prescribed odd costs at its payload positions and distribute the remaining odd costs over the remaining labels, all times $\lambda$. Nonselectors have arbitrary allowed vectors. These cones cost $O(n^2\log(2n))$ inequalities total by [Goemans, Theorem 3 and the following paragraph](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) using an AKS network, an affine change of coordinates and homogenization. The projected recession cone is zero by boundedness.
4. Impose the following conditional equations by linear inequalities. A selector condition on $i$ has mismatch $\lambda-s_i$, a payload condition has mismatch $s_i$. Bound the absolute difference in each equation by $8(n^2+1)$ times the sum of the specified mismatches. Use both orientations of the cross case.

| Conditions | Equation |
|---|---|
| Selector $i$ | $w_i=t$ |
| Payload $i$ | $w_i=\lambda$ |
| Selector pair | $w_{ij}=-2t$ |
| Payload pair | $w_{ij}=2\lambda$ |
| Selector $i$, payload $j$ | $w_{ij}=-d_{ij}$ |

Every center has the stated witnesses. A false condition contributes at least $\lambda$ in mismatch and all quantities being compared are bounded by $2(n^2+1)\lambda$ in magnitude. At exact height and scale zero all prices and the bound vanish. At positive scale and exact height these equations apply to the selected split. If $u\ne1$, the cross terms are nonpositive and the score is at most $m^2\lambda\le t$. If $u=1$, the sum of the $l$ cross costs is at least $l^2\lambda$ by convexity on permutations, so the score is at most $t$. This verifies the condition on **every** exact-height witness, even those outside the list. The other constraints take $O(D)$ inequalities. Ordinary Farkas now gives one factorization of the claimed width, using [the same scale for every column](cone.md#proof-from-prices-to-factors).

The control concerns real size with arbitrary auxiliaries and equations, exact values, no randomness and no preprocessing that depends on an unknown column. A sorting network with $O(n\log n)$ comparators uses that order of wires in the formulation per selector. The remaining equations and inequalities use $O(D)$ nonzeros if the common sums are shared. Coefficients before scaling have $O(\log(2n))$ bits. Polynomial-bit scale suffices by the generator argument. This does not charge a circuit for evaluating unrestricted support.

## Comparison and limits

The [single-split factorization](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-audit.md) at `09b64bef1871e1a1f9d278a7c80f05f67efc3b2e` already uses the permutahedron. Stacking its bounds over $k$ balanced splits costs $O(kD\log D)$. The [sprint intersection](../../../../SPRINT.md) using [the previous outer sets](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` costs $O(n^2\sum_s(n-m_s))$ and preserves entire faces in open balls with zero summand. Here $2^n-2$ splits fit one bound at the single-split order. The changed resource is the common addition. The present argument at the centers alone does not provide neighborhood agreement or exclude surplus winners in the outer set.

For the lower comparison fix a balanced split. Different order tuples have different sets of winning words. With all $q$ allowed, projecting the zero set of a row onto the words gives exactly its winners for **every** summand. Width $r$ gives at most $2^r$ zero sets, by the subset of active row coefficients. Hence $r\ge(n-m)\log_2(m!)$. Even with one $q_x$ per word our particular $H$ permits the lower comparison by using a single maximizing point for this split, since the readings ignore all orders. For arbitrary $H$ and a prescribed single point per word that last conclusion does not follow.

An adjacent transposition of payload labels $j,k$ in order $i$, with $j$ first, changes the slack by $2y_i(x_j-x_k)$ at unit scale. The added deficit is **identical** across that swap for every fixed column. Thus even preserving every such numerical difference is compatible with the small joint width. When a label changes sides the same factors still apply, although its deficit can change by order $M$.

Finally, the variation of this $Q$ only on singles leaves the pinned pair tests in [the program control](../../../../../../CONTROL.md#a-pinned-variable-repairs-this-failure) available. For those rows the entire summand is invisible. In particular the cheap factorization does not extend by this argument to a cheap exact lift.
