# One connected five-sheeted class per binary vector

**Author result.** For every $n\ge0$ the [standalone printer](family.py) gives one closed hyperbolic integral homology sphere by preferred $1/15$ surgery, with $2401n+970$ literal crossings. It prints $n+\binom n2$ two-letter marks independent of the score. On connected five-sheeted covers modulo isomorphism over the base, put $d(g)=(5-\mathrm{tr}(g))/4$ where the trace counts fixed sheets. Then the map

```math
  [\rho]\ \longmapsto\ \big(d(\rho(L_i))\big)_{i=1}^n
```

is a bijection to the binary cube. If the vector is $a$, then on **that same cover** the remaining words give

```math
    \frac{a_i+a_j-d(\rho(L_i L_j^{-1}))}{2}=a_i a_j\qquad(1\le i\lt j\le n).
```

This gives the full correlation hull, with one cover per vertex and exactly the maximizing vectors for every score, including ties. The output uses $O(n^2\log(n+2))$ bits asymptotically. Linear crossing order is necessary in this knot model, and two signed meridian letters are individually minimal for these varying trace readings.

## Why uniqueness holds

[One insertion](block.md) takes two through strands, adds a third input with a prescribed return, and permits two values there exactly when the through labels multiply to order five. Both choices restore the labels. The extra multiplier on the second path cancels against the change of writhe in a knot traversal.

[The construction](construction.md) applies this to one generating $T(3,5)$ triple. The active triples form one free relabeling orbit. The two choices are the same commuting pair throughout the braid. The slope excludes the entirely constant case. Even the zero vector keeps the generating triple, so every vector has $120$ labeled actions forming one orbit. Comparing a new top label with the reference or another new label suffices. The hyperbolic replacement preserves the entire set of filled actions via their top tuples.

[The obstruction](obstruction.md) shows why taking more copies of a fixed knot is insufficient. For $r\ge3$ identical factors with meridians amalgamated, the number of connected classes after $1/15$ filling is never a power of two, regardless of the marks. Two copies can work, and a mixed three-factor example has exactly $8192$ classes. The original torus-sum exponents $8^{w-1}$ remain intact.

## Evidence and remaining check

* [Commands and coverage](checks.md) include the [kernel-checked local tables](Return.lean), [signed plat replay](verify.py) and [obstruction tests](boundary.py). For the two-bit test all $50625$ fixed-first candidates were tried. The $32$ filled tuples split into the four expected orbits under relabelings fixing that first meridian.
* [Earlier results and primary sources](prior.md) distinguish the prior counting, longitude and geometric statements from this construction. Prescribing the number alone has a published precedent. Priority of this precise realization remains open.
* The [fiber](../check-fibers/review.md), [planted](../check-planted/review.md), [period](../check-period/review.md) and [geometry](../check-filling/review.md) reviews cover their own pinned statements. The last addresses the rectangular version. The new repeated braid and the exact linear output await independent review. The word lengths here are presentation costs. No geometric locality or complexity separation follows.

A useful independent test would reconstruct the return along the second moving strand for three insertions with different choices, starting directly from the signed plat. Check why the raw multiplier can be trivial while the preferred longitude is the meridian, and test the zero vector against a putative second orbit. A failure of either implication would reopen the uniqueness claim. The diagram size should be audited separately against the linear replacement.
