# Formal coverage and replay

The [Lean file](SquareReads.lean) checks the following finite steps in the [repair and cycle argument](construction.md). The [exact controls](experiments.md) are separate.

* `repairCount` bounds the number of distinct replacements by eight times the number of edges with at least one preassigned mistake. Each processed face has a witness among those edges, each witness touches at most two faces, and each face refreshes at most four edges. The number of such edges is bounded by the count $D$ of mistaken votes, even if both votes on some edge are wrong.
* `splitHits` takes a walk between cell centers. It shows that the parity of left crossings XOR the parity of right crossings is determined by the sides of the horizontal line on which its endpoints lie. A closed walk makes these two parities equal.
* `localCrossing` assumes the walk closes, each step has horizontal displacement at most one and the parity to the left of the site is odd. For a walk of length $`\ell`$ and column $c$, it produces a crossing step starting in some column $i$ with $`1\le c-i\le\ell`$. Cell coordinates are zero-based. Center coordinates are half a unit larger on both axes. For actual nearest neighbors a crossing step is vertical and its two endpoints are then determined by its column and the row of the site.
* `perLength` uses a code with one of $`\ell`$ offsets and $`\ell`$ directions, each with four choices. Each possible code contributes at most $`p^\ell`$. The sum is at most $`\ell(4p)^\ell`$.
* `loopCost` sums that bound from length four to any finite cutoff, obtaining $`10(4p)^4`$ for $`0\le4p\le1/2`$. It telescopes with $`R_j=(2j+10)(4p)^{j+4}`$. The actual grid has finitely many edges, so this finite version suffices for (6).

To instantiate the code bound, start with the selected crossing edge directed upward, use its offset minus one as the first index and record all directions including the first. Given the target site, a code specifies at most one walk. Give invalid codes mass zero. For a valid simple cycle, use the probability that all its crossed light votes are initially wrong. Distinct edges have independent initial votes, giving the hypothesis with $`p=\delta`$. Duplicate descriptions of one cycle are harmless in the union bound.

**Scope.** This interpretation of the code, integration from the anchor, the even-subgraph decomposition into simple cycles, the reduction from a wrong answer to an odd crossing, independence, stopped vote and truncation calculations, coding, converse and limits are hand arguments. The [earlier independent review](https://github.com/amcnamara/research-complexity/blob/6e69ab489b01c6b5da2140875fac32b3af37e198/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-reads/review.md) concerns the unrestricted-pair limit. Independent checking of the square is pending.

Run from the repository root with the sibling `math` checkout and built manifest dependencies.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads
python3 -B "$ticket/control.py"
python3 -B "$ticket/formal.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The [driver](formal.py) adapts the [spaced line replay](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/formal.py). It checks the project and sibling toolchains, the Mathlib pin `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the manifest dependency revisions. Lean 4.19.0 with warnings as errors passes. `#print axioms` reports `propext` for `splitHits`, `propext` and `Quot.sound` for `localCrossing`, and those two plus `Classical.choice` for `repairCount`, `perLength` and `loopCost`.
