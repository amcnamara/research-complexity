# A strict gate can be absent from every selected path and still fail a slot fix

**Confirmed separately and together.** For any finite collection of finite lists, one equivalent graph of size at most $`5G+2n-1`$ satisfies (i) at **all** centers and (ii) for **each individual** failing fix on **each** requested list. This is a statement about a supplied representation. There is no conclusion about minimum graphs or the savings from a simultaneous deletion.

This CHECK is linked to `ir-redesign` solely for the [historical proof, (25)–(26) and the path and fixing arguments](https://github.com/amcnamara/research-complexity/blob/a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) at `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0`. No verdict on the new parent work or the historical applications. Before seeing the source I froze opposite losing slots, persistent ties, intersecting hyperplanes and signed errors after fan-out as tests. No prior exposure beyond the statement and required instructions. I use the pinned construction and give a separate proof of the common scale by continuity of ray slopes.

## Identity and cost

Share $`r=e\min_i |w_i|`$ on the singles, with $`e\gt0`$. Negating inputs and output implements a minimum with one maximum. Absolute values and their minimum therefore cost $`2n-1`$ maxima, including when $n=1$. For an old gate with incoming readings $`a_1,a_2`$ after earlier replacements, set $`m=\max(a_1,a_2)`$. Allocate one fresh physical gate $p$ with exactly those ordered inputs as its designated counterpart. Use four additional gates to supply every former consumer with $y$.

```math
 v_i=\max(a_i,p-r),\qquad z=\max(v_1,v_2),\qquad y=\min(z,p+r).
```

Here $m$ abbreviates a value, with no extra gate. Whether $p$ computes $m$ or is fixed to a slot, $`p\le m`$, hence $`z=m`$. Normally $`y=m`$. Forward induction gives identity at every real price, with each group built once even at fan-out. Linear wires, including all bypasses, stay homogeneous. For $G=0$ the graph can stay unchanged.

## (i) All incident open cells

Fix a center $q$ and a consistent selection on one such cell. Arbitrarily close to $q$ in the cell one can avoid all single-coordinate hyperplanes, even when several contain $q$. At those points $`r\gt0`$. Within any visited group the cap strictly reads $z$. Whichever $`v_i`$ is selected has value $m$, so it strictly reads $`a_i`$ because $`p-r\lt m`$. This applies to both choices when the maximum defining $z$ ties throughout the cell. No selected edge enters $p$ or the radius circuit.

At $q$, $`r=0`$ makes both $`v_i`$ equal to $m$, so the cap and $z$ tie. Each visited $`a_i`$ attained $m$ along the approaching points. Continuity gives $`a_i(q)=m(q)`$, so that visited $`v_i`$ also ties. Continuing along every nonzero linear input proves the claim by backward induction. No cancellation of paths is needed. A choice available only on the zero hyperplane could instead enter $p$ through the cap.

## (ii) One scale for all the required failures

Suppose the old fix to slot $j$ fails on every open neighborhood of a listed set. Some center $q$ in that list admits no neighborhood of agreement, since otherwise the union of the neighborhoods would suffice. An empty list makes no demand. Write $`D_e`$ for the output after the counterpart fix minus the original unmodified scalar. Temporarily allow $e=0$. At the fixed group,

```math
 y=a_j+\min(m-a_j,r).
```

All other groups remain identities on their incoming data. Thus $`D_0`$ is exactly the old discrepancy at all prices. The pinned error estimate follows too. The local deviation from the old fix lies in $`[0,r]`$. Propagate a bound of one there and zero at unchanged inputs, using absolute weighted sums at linear nodes and the larger bound at maxima. This gives a finite output multiplier even at signed reconvergence.

For an independent argument, take a ray $`q+td`$ with $`D_0(q+td)\ne0`$ for all sufficiently small $`t\gt0`$. If the discrepancy at $q$ is nonzero, continuity suffices. Otherwise resolve all maxima of the two old graphs by weak inequalities. Finitely many closed convex polyhedral regions cover the space, with linear discrepancy on each. One contains discrepant points tending to $q$ and hence $q$ itself. Take $d$ from $q$ to one such point. Linearity along the segment proves the assertion even if the region meets other regions in ties.

Along this ray $`r=et\min_{i:q_i=0}|d_i|`$ for sufficiently small positive $t$, with indices restricted to singles. Nonzero singles stay bounded away from zero. Each wire has exact form $`a+t s(e)`$ for small positive $t$ at each fixed $e$, with constant base $a$ and continuous slope function $s$. This holds at the inputs and radius, and linear combinations preserve it. A comparison of different bases keeps the larger base and its slope for sufficiently short rays. Equal bases take the maximum of the continuous slopes. The allowable ray length may depend on $e$.

Apply this to the signed discrepancy. A nonzero base suffices for any fixed scale. For zero base, $`s(0)\ne0`$, hence $`s(e)\ne0`$ for every sufficiently small positive scale. Either way there are discrepant points arbitrarily near $q$. Intersect these scale conditions for the finitely many failing list, gate and ordered slot triples. Any positive scale in the intersection works for all of them and for (i), which used only positivity. This selects one graph before any fix. It places no bound on coefficient precision.

## Attempts to falsify the claims

* At $`(x,y)=(0,1),(0,-1)`$ the losing slots of $`\max(x,y)`$ are opposite. The fixed cap reproduces each loss exactly there. Removing the cap would erase **both** failures because $`z=m`$ even after a fix.
* With pair price $b$, take $`p=\max(x,0)`$, $`u=\max(b,0)`$, $`h=\max(p,p+u)`$ and output $`2p-3\max(h,0)`$. Near $`(0,1,-1)`$, the comparison at $h$ ties persistently and $`r=e|x|`$. Both fixes at $p$ agree at the center. Fixing to $x$ on $`x=-t`$ gives signed error $`-2t\max(0,1-e)`$. Fixing to zero on $`x=t`$ gives $`t\max(0,1-e)`$. For $`e\ge1`$ both failures disappear on a whole neighborhood. A positive scale alone would prove too little.

[Exact replay](check.py) uses lexicographic pairs of base and slope and takes the union at every tie. Across 504 graph and ray combinations with positive radius off the center, 420 originally reached a strict gate and zero did after replacement. At $`e=1/16`$ all 612 center errors and 280 slope-only errors retained their signs. These are counts with multiplicity. Sampled rays can lie on extra walls, so these checks supplement the open-cell proof.

[Lean](Rays.lean) proves `exactRay`, `preserve` and `commonScale` for wires generated by linear ray inputs, a scaled radius with the stated ray behavior, scaling, addition and maximum. Negation gives minimum. The proof starts from ray witnesses. Region extraction, interpreting the graph, the gate count and path tracing remain hand proofs. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for all three declarations. Replay from the repository root with the adjacent Mathlib cache.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-check
python3 -B "$d/check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Rays.lean")
```

## Attribution and boundary

The historical source supplies the construction. [Chen, Goodfellow and Shlens, Net2Net v4, section 2.4](https://arxiv.org/pdf/1511.05641v4#page=5) insert an identity layer under an activation condition. Identity alone carries no guarantee about every incident selection or the effect of ordered fixes. [Golovnev, Hirsch, Knop and Kulikov, ECCC TR16-119, Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) bound the loss under bounded input substitutions for a Boolean composition with a stable inner function. Here a slot intervention acts inside a real graph. No such stable block decomposition is assumed, and exposing a face restricts optimizing labels while prices are the inputs.

I checked program matches for slot fixing, semantic matches for gradient masking and function preservation, and the offline academic index for Net2Net and gate elimination. Coverage includes S2AG CS of 10 November 2026, arXiv updates through 29 December and July Crossref links. Citation checks used arXiv 1511.05641, its DOI and the [MFCS edition](https://doi.org/10.4230/LIPIcs.MFCS.2016.46). The local historical index flagged staleness, reference coverage was incomplete and the citation leads were only sampled. Priority remains open.

The whole replacement can be stripped back to the old graph. A deletion argument still needs a saving after paying for redesign on a minimum graph, with one child valid at all prices. This review gives no rate improvement and no implication for arbitrary lifts.
