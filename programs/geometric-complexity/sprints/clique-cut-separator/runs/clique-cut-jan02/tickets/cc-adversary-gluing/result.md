# Disjoint changes at one forbidden decoding

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · 2 January 2027 UTC · author candidates on the [registered promise](../../../../MODEL.md#the-registered-test).

**The full price remains open.** The raw cancellation can be forced on an entire embedded copy of the source table. The remaining test compares two feasible preimages, and an inexpensive reading defeats the specific average obtained from disjoint singleton copies. There are also regimes where a common lift prevents **every** proposed signed combination with the specified support.

## Strongest transfer

[The forced cube](fiber.md) at `0c41f04af194431422005ee5fdd2b1a5ade0c447` combines [the fixed interaction table](../cc-adversary-canonical/carrier.md) with [the ordered slack construction](../cc-adversary-canonical/fields.md). Use $N$ source bits, $b\ge2$ disjoint groups and $`q\ge200(N+b+1)`$. At polynomial enlargement for polynomial parameters, **any** lift of at most $`2^{q/400}`$ inequalities containing the auxiliary genuine comparisons must admit
```math
            J(u)+\sum_{j=1}^b t_j v_j
       \quad (u\in[0,1]^N,\quad t\in[0,1]^b,\quad\sum_j t_j\ge1)
```
for a single literal embedding $J$ selected after the lift. This holds for almost every tested selection. Each nonzero $`v_j`$ uses a separate group of raw fields and decodes to zero. The **same** directions work for all source words and all nonempty subsets. The embedding retains every genuine mixture, all signed names including cancellations and zero, forbidden words and the free gap, with the original winner, ties and strict losses. All added comparisons together cost only additive linear width in the larger bit length beyond the scaled source payment, including cross pairs at every admissible shift. The embedded parts have one fixed quadratic component.

Write $`F=J(u)+\sum_j v_j`$ and $`M=J(u)+\sum_j v_j/b`$. Fix any lift preimage of $F$. For the actual slack vector $p$ the condition
```math
                        b\,p(\widehat M)\ge p(\widehat F)
```
at **some** preimage of $M$ is necessary and sufficient to admit $J(u)$. Extrapolate by subtracting the far point from $b$ times the near one, then divide by $b-1$. At the average of the explicitly constructed singleton preimages this can fail on one observation, the positive part of the marked digit sum minus one. A true separator must fail that comparison **for every choice** at a forbidden $u$. Equation (17) gives the exact deficit at any positive decrease. Forcing a suitable different preimage or paying to prevent it is the unresolved step. The proof never assumes that a fractional point must be rejected merely because of its decoding.

## What sharing and arbitrary redesign change

* [Whole tables through the same column](shared.md) at `01af462d706a2cd1c5bfd2878d1ef47f34e1580b` make every group alone capable of supporting the full source table after the others are fixed. One source payment still pays for every crossing with only linear extra width in the varying positions, at all corresponding shifts. For arbitrary common observations, (8) bounds the **price** of columns on which the simultaneous signed tests often fail. It yields exact combinations if the source price exceeds that bound. This conditional converse already uses local exact witnesses.
* [Adaptive covers](pieces.md) at `d493f42dc39ab9b440cd9c13ca7ae4f737f3eb6b` allow any $h$ overlapping classes per forbidden column chosen after the observations. If within each class no signed affine combination reaches the column with the $s$ common observations nonnegative, the optimized price on a full cover is at most
```math
           \binom{s+h}h-1+4N\binom{N+s+h-1}{h-1}+2N .
```
Hence a constant number of such classes preserves the polynomial decision. Equation (13) strengthens the simultaneous test to every coloring of one small support per group. A punctured cube on a single edge gives an exact degree versus class-count control.
* [Overlapping edge groups](interlock.md) at `509e7aee3bbf22dba56b9ef95c10f324fdba0a88` give a unit decrease on the covered incidences and an escape against arbitrary signed weights on unlimited genuine neighbors, even with arbitrary feasible copies. This uses a common library of conditional comparisons, bounded local overlap for polynomial cost and no opposing signs on copies changing the same bit. The library can change which records are used per column. No efficient generation of the conditional minima is assumed.
* [Sparse interference](copies.md) at `cdee11f65830e26b4994d61d4637e242dae9e9cb` gives a uniform polynomial lift of the entire cube against any prescribed polynomial bound on opposite-sign genuine contributors per changed bit. It forces a quantitative distance and allows all preimages. The signed triangle control reaches the forbidden bits before refinement. Choosing the bound from the **enlarged** number of readings would be circular.

These support restrictions differ. The auxiliary rows of the forced cube can turn on many marker groups at once, and the ordered comparison can involve exponentially many neighbors and patterns. The smaller protections do not cover every possible gluing on the unrestricted grid. No independent cost per slice, fixed numerical margin or universal property of a specified feature family was imposed on a putative full separator.

## Verification and next review

Primary sources, graph searches and their coverage limits are recorded separately in the five notes. The proposed first independent check is (14)–(19), especially the simultaneous choice across source and subset contexts and the block-local bit differences in (19). Next test whether any argument for (15) survives arbitrary choices of the far preimage and the marked-digit control. A direction for the remaining investigation is to compare all attainable slack vectors at the near point with the upward closure of the scaled far slacks, retaining their common affine equations.

All five Python checks and the sprint controls passed. The five Lean files give 30 explicit axiom reports, using only `propext`, `Classical.choice` and `Quot.sound` or no axioms. These cover the arithmetic, orientation and finite linear identities identified in each note. The construction of the sections, rank and price counts, sampling, Farkas implications and asymptotic arguments remain hand proofs. No independent verdict or priority claim is made.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary-gluing
python3 -B programs/geometric-complexity/sprints/clique-cut-separator/controls.py
for f in "$d"/*.py; do python3 -B "$f"; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in "../$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
  done
)
```
