# Adding contributions at their own scales

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · a centered transfer.** Work on the [direct simplex with its fixed known zero winner and exact centered addition](radial.md#domain-and-premises). Only the stated V4 premise for the existing zero-function comparisons is used. The [adjacent cap method](cap.md) prices the missing scalar by successive lower estimates. A different test suffices if a collection of cones specified by prefix data can contain the **actual** row. This test will give a [stronger low incidence bound](span.md). It allows the first positive scale divided by the last to be arbitrarily large.

## The test

Use a finite union of polytopes of actual rows. As in the [contact criterion](../om-dual-losers/contact.md#1-an-exact-contact-condition) split into least-pair charts $j$ and write $`z_0=I_0 A_j w`$ on a true row. Include all the comparison epigraph inequalities of $L$. For each copy and each length $h$ of that chart use (50) and the [rescalings and error allowances](cap.md#4-one-homogeneous-lift-across-scales). Call a prefix on true signals *clean* if it has no contraction violation, endpoint bits at all positive scales and valid integer data there. Use zero local variables after a clean termination. The endpoint identities through a clean live prefix hold even if some subsequent step fails. A live terminal prefix has $`a_h\gt0`$, $`a_{h+1}=0`$.

Suppose at each length $i$ the binary data through $i$ specify a homogeneous polyhedral cone $K_i$ in pair coordinates, possibly also depending on chart and copy. Assume the following.

1. On every clean live prefix the cone has nonnegative readings on all the direct words.
2. At **every clean live terminal prefix on a required actual row**, the cone at that length contains that row.
3. At unit scale the cone lifts use $p$ inequalities, allowing coefficients affine in the supplied bits or additional forced bits. Count the additional bit constraints and bit products as well. We require a polyhedral description valid at binary data. Only the finitely many witnesses used below need fit chosen real bounds.

Then a single dilation of $L$ has joint width $`k^{O(1)}(1+p)`$ on the specified rows. All words, vertices and losing deficits are paid. The same order holds for the normalized price and for the segments from uniform by [equations (2)–(3)](radial.md#equality-of-orders).

## One sum for each possible termination

For each copy and $h$ require
```math
             y=\lambda e+\sum_{i=1}^h y_i,\qquad
             \lambda\ge0,\quad y_i\in K_i,\qquad
             \|(y_i,\text{lift variables at }i)\|_\infty\le M a_i .    \qquad (68)
```
Each $K_i$ in this display has its **own** data through $i$ rescaled to $a_i$, including its own local auxiliary bits. Interpret (68) as the conic equations for the model at that scale. With all local variables zero the local system is feasible at zero scale. At a positive scale and clean data the bounded product inequalities [as for (56)](cap.md#4-one-homogeneous-lift-across-scales) impose the true products. These use $M a_i$ for both signs after translating the interval. In particular the displayed bound does **not** constrain the sum to be small at the last scale.

Use the same original nonnegative error variables and validity flags as in that proof. Put
```math
           L_h^*=D_h^*+a_{h+1}.
```
Allow $`K L_h^*`$ on every inequality of (68), both ways for equalities, including the local auxiliary and product constraints. Leave the comparison epigraph, original flags, rescalings and allowance definitions themselves unrelaxed. This costs only polynomially many additional copies. The uniform term needs no data since its direct readings are nonnegative.

**Completeness.** Take vertices of all the closed cell, chart and row-polytope intersections. Use true signals and maximal allowed errors on the original bits. If $`L_h^*=0`$, the scales decrease by at least the contraction factor and all the positive scales through $h$ are clean. If there are none, the input differences vanish, so use just the uniform term. Otherwise let $i$ be the last positive index through $h$. Then $`a_{i+1}=0`$, even if $i=h$. Property 2 permits $`y_i=w`$ there and zero at every other index with zero uniform term. Take preimages of zero for all those other cones. The zero output at a positive scale may still use nonzero local bits.

There are finitely many such choices at fixed $k$. Choose $M$ after the witnesses so that every local variable fits the displayed bounds, dividing by its own positive scale where necessary. Zero scales cost nothing. For $`L_h^*\gt0`$ set the additional variables to zero and take $K$ large enough to absorb every resulting violation divided by the positive allowance on this finite list. Interpolate whole lifted preimages on the closed intersections. This proves exact inclusion of the required graph, with no positive lower bound on scales on the continuum.

**Soundness.** At graph contact impose nonnegative pair coordinates and the least-pair chart inequalities. If all pairs agree the signs follow immediately. Otherwise take a successful copy with its last positive index $h$. Every preimage has $`L_h^*=0`$ there, and every local scale through $h$ is positive. Now (68) is exact. All summands have nonnegative direct readings by property 1, proving the sign at this contact. This argument makes no assumption on what a comparison copy does after its last live step.

The [contact test](../om-dual-losers/contact.md#1-an-exact-contact-condition) gives one common dilation by the finite generator argument, followed by the same dual slacks on the actual rows. Equalize the chart dilations using the original deficit functions. No choice of a minimizing word enters (68).

## Scope

The [DUAL terminal test](../om-dual-losers/terminal.md) supplies a related use of $`a_{h+1}`$ in an allowance on the uncentered body. Its unit-scale representatives can be tested without equating a variable at scale $a_h$ to the full row. Here the full row includes an unknown uniform component. If $a_h=0$ after an earlier clean termination, a demand that a bounded vector at scale $a_h$ equal the row could be false. The sum in (68) handles exactly this case. This is a sufficient condition using projections and coefficients only in the proof of a width bound. It adds no price rows. Independent review and priority are open.
