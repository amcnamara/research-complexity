# Outer lifts for objective mixtures

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · candidate · unrestricted verdict open.** All statements use the [direct masks](../../../../MODEL.md) and their common zero-word winner. An outer image must contain **every** sum of a word and a negative vertex, with exact support on the tested cone. Other maximizers are allowed. The cost counts the lift of the added polytope and that of the outer image separately.

## Decision

The strongest construction passes all pure prices and a continuum of mixtures for $`\Theta(D\log D)`$ total inequalities, where $`D=n(n+1)/2`$. Take the convex hull of the [restricted order arrays](blocks.md) across any fixed number of stages with their pure anchor. The same lifts pass **every segment from that hull to every pure mask**, including tied endpoints and all losing columns. [The box transfer](join.md) works more generally from a point-body table of width $`b_0`$ when the singleton means lie in an affine space of dimension $d$. It costs $`O(2^d k)`$ negative inequalities and $`b_0+O(2^d k^2)`$ joint factors for $`k=3\lfloor n/12\rfloor`$.

Two adverse results end these approaches at the stated scope.

* The construction realizes the large [successive changes in active dependencies](flags.md) at counting cost, retaining the leading logarithmic count of the order arrays. Multiplying those flag counts alone cannot raise the order.
* The constructed body uses only singleton means. Adding two arbitrary masks together near one pure anchor already costs $`\Omega(n^3)`$ with any such reading differences, and a linear number can cost $`2^{\Omega(n)}`$. See [the two tests](join.md#3-application-and-first-failure). This rules out the proposed extension of the construction to the full simplex even with a new positive lift.

The first missing step is to pay for simultaneous additions when the negative winner depends on pair frequencies and can change. A lower bound must allow such a redesign, arbitrary hidden dimension, all ties, unbounded fibers and arbitrary signed changes of multipliers preserving the paid table. An upper bound would need one pair on the full convex hull of the pure masks. Only membership in the union of the stated segments was used.

## Evidence

| Proof | Scope and check |
|---|---|
| [Orders](orders.md) · `f3effb935e7cd1b30d4b230afdbd4c7a2c67639f` | Direct $`\Omega(D\log D)`$ joint floor at fixed singleton means. No inherited bound for the smaller test. [Lean](Orders.lean) and [exact cases](orders.py). |
| [Independent blocks](grid.md) · `f158d26149798ca79c0526ac674b76ca22e4c86a` | At polynomial width, $`2^{\Omega(n^2/\log n)}`$ disjoint negative faces arbitrarily near every pure price, even within one strict order of pair frequencies. [Lean](Grid.lean) and [exact cases](grid.py). |
| [One exceptional vertex](outer.md) · `0ecf345819d40e0e27b8e8cfbecd9f173be4bd2f` | The outer cost at fixed $Q$ equals joint width. The minimum polar cost $`\tau`$ satisfies $`B(n)\le2\tau`$ and $`\tau\le B(n)+3`$. Checks the starting comparisons and the distinction between rays, support and full equality. [Lean](Base.lean) and [exact cases](outer.py). |
| [Nested faces](flags.md) · `69ec92a07b346b2de3e70ae309c6d63206fe70d2` | Large successive drops of active facet dependencies over any pure anchor. Simple polytope extensions of this polar require exponential size. [Lean](Flags.lean) and [exact cases](flags.py). |
| [Orders in short blocks](blocks.md) · `c0215547d2eb374eded68467e5f9a26c0a99c3b7` | One point and one outer lift on a convex family of stage prices. [Lean](Blocks.lean) and [exact cases](blocks.py). |
| [Segments to all pure masks](join.md) · `c52b3fae19d48723ab035f634e3e54fc40efc0ea` | One box and one joint dictionary across the entire union, with a failure test under further mixing. [Lean](Tilt.lean) and [exact cases](join.py). |

All six scripts and all 36 printed Lean declarations replayed. The individual notes give commands, exact scopes, external inputs, prior comparisons and limitations. The geometric and asymptotic proofs remain author arguments. Priority and independent review are open. The [fixed-order comparison](outer.md#6-scope-attribution-and-checks) does not change the outcome for the unrestricted sum.
