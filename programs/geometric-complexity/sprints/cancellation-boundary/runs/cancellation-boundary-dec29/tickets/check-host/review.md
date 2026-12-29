# Independent check of the common marked space

**Confirmed for the simultaneous readings in the question.** For each even $`n\ge4`$ one score-independent closed hyperbolic integral homology three-sphere suffices. The $`13\binom n2`$ disjoint simple edge loops have bounded combinatorial length. Every binary assignment occurs with all its specified XORs at once, and no connected five-sheeted cover gives a different kind of vector.

The default `one-host` pin at `eca5e7aa56541d42eb81ceb28dd0161524b70ca7` contains [routing.md](https://github.com/amcnamara/research-complexity/blob/eca5e7aa56541d42eb81ceb28dd0161524b70ca7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/routing.md) and [host.py](https://github.com/amcnamara/research-complexity/blob/eca5e7aa56541d42eb81ceb28dd0161524b70ca7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/host.py). I checked both digests. I had seen the proposed grid and program context during `check-boundary`. I froze that exposure and my tests before opening these files. The independent checks use a second ordering on the measured graph itself, an action calculation in local frames and a direct proof about sets of readings after filling.

## From the statement to the two geometric inputs

In each row interleave prefixes and directed bits. The row is the square of the path on these $2n-1$ vertices. Add the reciprocal matching to get the requested simple graph $G$. In particular the count of marks is

```math
n(2n-1)+n(4n-5)+\binom n2=13\binom n2.
```

The [independent ordering](ordering.md) works with $H=G$, degree five and earlier paths of length seven. It also gives a test for overly short paths on that graph. The pinned construction uses a larger host $H$ to reduce the maximum earlier length to four. I checked the following details of that construction.

* Its $`n^2`$ grid vertices are additional to the $n(2n-1)$ measured vertices. They have no cap readings. Horizontal rows joined by column one form a tree. The spokes add leaves, including distinct initial and first prefixes. Cell $(1,2)$ has the two initial prefixes of rows one and two, four other leaves and three grid neighbors. Other cells have at most four ordinary leaves, four grid neighbors and one extra initial prefix only in the first row, where there are at most three neighbors. Each measured vertex has one spoke and degree at most five inside $G$. The exact host maximum is nine.
* A vertical inserted in column $`j\gt1`$ uses an earlier vertical in column $j-1$ and two horizontal edges. At measurement insertion, both spokes and the entire grid are available. The only two-step cell change in row $i$ goes from $(i-1,i)$ via $(i,i)$ to $(i,i+1)$. It occurs once in each internal row. The endpoint rows have no such change.
* There are $n(n-2)$ gaps with three edges crossing each gap, including the prefix-to-prefix edge. Thus $3(n-2)$ measurement detours have length four and $3(n-1)(n-2)$ have length three. The remaining $`(3n^2+n)/2`$ have length two. Each spoke carries one tree tube and at most five detours. Grid edges carry at most three gap crossings from a single row. A horizontal also carries at most two square paths and one tree tube. A vertical also carries its own tree tube or pivot and at most one later square path. Each measurement edge carries its pivot and two separate marking arcs. An internal directed bit of degree five saturates its spoke. The maximum load is six.

This supplies the exact hypotheses of the [ordered-host construction](https://github.com/amcnamara/research-complexity/blob/2e5b175566e938b4b69abae7ea8fb992f900951a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops/routing.md) and its [earlier review](https://github.com/amcnamara/research-complexity/blob/2a9097e08b82d3d3de73ddb2f8b922aea2abc38a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md). Use its simplicial output with the [graph-preserving replacement](https://github.com/amcnamara/research-complexity/blob/16cd85328599ac402bc801c2a307602262507ed1/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops/transfer.md) and [replacement review](https://github.com/amcnamara/research-complexity/blob/17eaa83e6cf7de47538d2b19d5140864fed4e50d/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-hyperbolic/review.md). I checked the original arguments and the hypotheses used below. Both reviews precede this assignment.

## Can the two connectors disagree?

In the ordered-host construction a pivot sphere meets its own surgery component once and only later components besides it. The marking strands stay in the space. They add no punctures. Descending induction in the punctured-sphere relations makes all meridians trivial in the link exterior. Restoring the tubes therefore induces an isomorphism of fundamental groups. Filling along the chosen sections kills the graph generators in ascending order, since each relation compares its pivot to an earlier path. Removing the reserved tree ball still leaves a simply connected piece by van Kampen along the boundary sphere.

After joining the two ports at each end within its small disk, the two routes now agree relative to endpoints. They can both be calculated through the original tree ball in the product of a punctured sphere with a circle. Transport in that product identifies the circle fibers. Thus the two ends of a mark use the same change of frame $t$ and its inverse, even with many marks at one bit. If $`l_u,l_v`$ denote local longitude images, the pair word is conjugate to

```math
l_u\, t\, l_v^{-1} t^{-1}.
```

The group seen by the marks is that of the product with the caps and terminal filling, since both exchanged pieces are simply connected with sphere boundary. In abelianization the cap longitudes vanish, the surface boundary relation kills the final boundary $c$, and the filling $`m c^{15}=1`$ kills the common fiber $m$ and hence every cap meridian. The gluing tree adds no remaining homology generator. Orientation and duality give an integral homology sphere.

Every permutation representation has even image since the sign factors through abelianization. In a transitive action $m$ cannot be trivial since the cap meridians normally generate their knot groups and the remaining surface boundary would then also die. The even cycle types and $`m=c^{-15}`$ force $m$ to be a double transposition. Use the [torus-knot peripheral convention of Cornwell, section 5.1](https://arxiv.org/pdf/1303.4943v5#page=14) for the cap.

```math
h=a^3=b^5,\qquad m=a^{-1}b^2,\qquad l=h m^{-15}.
```

The element $h$ commutes with $m$. Its centralizer constraint puts $h$ in the Klein four group centralizing $m$ in $`A_5`$. If $`h\ne1`$, then $a,b$ centralize that double transposition, hence have order dividing two. This gives $a=b=h=m$ and $l=1$. If $h=1$ then $l=m$. Consequently with a single transport the pair moves four sheets exactly when the singleton bits differ. Adding one extra fiber turn on the return would reverse the reading even though that turn centralizes the fiber.

Conversely take $m=(12)(34)$ in common coordinates. Use $a=b=m$ for zero, and $`a=um,b=u^3`$ for one, with $u=(12345)$ acting after $m$ in $um$. Then $um$ is a three-cycle, $`b^2=u`$, and the active cap is transitive. The surface relation makes $c$ the inverse product of cap boundaries. These images are powers of $m$ and insensitive to longitude orientation. The final filling requires odd total parity. The single unmarked cap enforces that parity for **every** assignment and makes even the all-zero measured assignment transitive. The common boundary data glue by van Kampen. Unmeasured routing sites carry no choices that alter these equations.

## Can hyperbolization add new vectors?

Set $q=60$. Every cycle length on five letters divides sixty. For one common exterior group $X$ and elements $`\mu,\lambda`$, a representation $`\rho:X\to S_5`$ satisfies

```math
\rho(\mu\lambda^{60})=\rho(\mu).
```

Representations of either filled group are precisely the exterior representations killing the corresponding relator. Both quotient maps are onto, so transitivity is equivalent before and after factorization. The same exterior representation evaluates **every** old marked word in both fillings. This argument works at the level of tuples indexed by all the loops, even without invoking the degree-one comparison map. Conjugating an entire based loop to change its access path leaves the support size unchanged.

The application needs more than this identity. I checked three geometric conditions in the stated replacement.

1. The two figure-eight $1/60$ fillings used for padding have trivial integral first homology. They admit only the trivial five-letter action by comparison with meridional filling to the three-sphere. Taking the two connected sums inside an old tetrahedron thus gives no new action images and preserves the graph. These summands are hyperbolic by [the figure-eight structure](https://arxiv.org/pdf/2002.12652v1#page=90) and [Lackenby and Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1), since the slope distance from the exceptional meridian is sixty. Both summands have nontrivial group. The padded space is reducible.
2. Use the spanning-tree switches of the pinned transfer. They splice distinct circuits of dual disks into one knot. The tangle and cores lie off the old graph, so fixed based graph paths give common exterior words. [Myers, Lemma 5.1 and proof of Theorem 6.1](https://artefacts-discovery.researcher.life/full_text/DA-2/8f/8f67b9d0d8cb3d49a7b16c597e1d4993/full_text/5dbbcba778895c376a91077cc30dfce6.pdf#page=13) use the second subdivision and require the paired strings to give a single curve. The resulting simple knot exterior is hyperbolic as in Theorem 6.2 and Corollary 6.3 there. It has just one boundary torus. In this homology sphere a spanning surface compressed in the exterior gives an incompressible surface with one essential boundary curve. Boundary irreducibility excludes a disk, and the single essential boundary excludes a boundary-parallel surface. Meridional filling recovers the reducible padded space, so the same distance theorem applies to this specified second filling.
3. Use the [preferred correction](https://github.com/amcnamara/research-complexity/blob/16cd85328599ac402bc801c2a307602262507ed1/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops/framing.md) and [rotating disk](https://github.com/amcnamara/research-complexity/blob/16cd85328599ac402bc801c2a307602262507ed1/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops/cap.md). If a provisional parallel represents $`k[\mu]`$ in exterior homology, subtracting $`k\mu`$ makes the preferred longitude zero there. The new slope then kills exactly $`[\mu]`$, preserving integral homology. Omitting that correction would still pass the permutation test but could impose $`(1+60k)[\mu]=0`$ and leave torsion.

It follows that the simultaneous raw count sets agree. Division by four gives exactly the binary vector set in the question. For any score all ties at the level of these vectors agree by set equality. This gives no count of covers realizing a vector.

## Size and uniformity

Both ordered graphs have $`O(n^2)`$ vertices and edges and constant degree, path length and passage bounds. The local surgery uses bounded templates per block, including the rooted product pieces, cap holes and the two connector arcs per measured edge. Long basing paths only enter the proof. Mesh refinement is local at the seams and every mark uses boundedly many blocks. This produces a simplicial input with a uniform star bound $B$.

For this fixed $B$ the second subdivision, dual disks and tangle replacements cost a constant per tetrahedron. The integral correction is distributed by bounded local intersections per knot interval, so no single annulus must carry the total twist. For $r$ intervals the rotating disk has $60$ sectors of $r$ triangles with bounded incidence even at its center. Its boundary map in preferred longitude and meridian order has columns $(60,1)$ and $(1,0)$. Its overlays and collars cost a bounded number of pieces per interval. The replacement therefore keeps the uniform star bound up to a constant and subdivides each old edge only boundedly. In particular it preserves embedding, simplicity and mutual disjointness.

The host lists use $`O(n^2)`$ entries generated directly from unary $n$. The fixed templates and rational overlays in the cited arguments take deterministic polynomial bit time with no input from any score or chosen action. The resulting $T$ tetrahedra satisfy

```math
39\binom n2\le 4T,\qquad T=O(n^2).
```

The first inequality counts three distinct vertices per disjoint simplicial loop. The simplex and loop lists therefore need only $`O(n^2\log n)`$ bits with explicit global indices.

## Checks and scope

Run from the checkout root. Lean uses the repository toolchain and the built sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host
python3 -B "$d/routes.py"
python3 -B "$d/actions.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Readings.lean"
)
```

* [Routing replay](routes.py) checks the pinned printer output and the second ordering at seven sizes. The pinned self-test also reproduced its six counts and rejected five defective inputs.
* [Action tests](actions.py) enumerate all $`60^2`$ even cap pairs. For each of the fifteen nontrivial possible meridians the table gives one inactive and eight active choices. Fourteen test patterns per meridian at each of $n=4,6,22$ used independently changed vertex frames, including both constant assignments and parity padding. All $469{,}560$ pair readings agreed. An extra fiber turn on the return changed every one. This tests the representation formulas on the graph, without constructing a triangulation.
* [Lean 4.19.0](Readings.lean) proves `exponent`, `viaExterior` and `sameVectors` for raw support counts, with a single transitive action for a whole tuple. Each `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound`. The quotient presentations, common marked words, PL constructions, hyperbolicity, cap realization and cost estimates are mathematical inputs outside Lean.

**Prior work.** The two earlier project constructions supply the geometric results. [Gilmer, Proposition 2.8](https://arxiv.org/pdf/math/0612282#page=6) already relates weak congruence to exponent quotients. Here the common exterior additionally identifies which words give the readings. [Kegel and collaborators, v2, Proposition 3.5](https://arxiv.org/pdf/2402.04839v2#page=10) bound topological volume via Myers and a triangulation of an exterior. The present comparison needs control after a prescribed closed filling and on each old edge.

I searched the program and historical records, semantic literature index and offline academic graph for ordered hosts, marked monodromy, triangulations and hyperbolic knot complements. I checked the primary statements above and available citation directions under the preprint and journal identifiers, including [Myers](https://doi.org/10.1090/S0002-9947-1982-0664030-0), [Cornwell](https://doi.org/10.1112/jtopol/jtu016), [Lackenby and Meyerhoff](https://doi.org/10.1007/s00222-012-0395-2), [Gilmer](https://doi.org/10.2140/agt.2007.7.1767) and [Kegel and collaborators](https://doi.org/10.1016/j.exmath.2026.125782). The snapshots were arXiv 316 updated through 29 December 2026, S2AG CS of 10 November 2026 and Crossref to arXiv of July 2026, with selected citation updates. Several topology records lack S2AG links. Journal and preprint editions were not exhaustively compared. Priority remains open.

**Decision.** Use the shared reading set for subsequent face checks. Review the affine inverses on every retained coordinate separately. This verdict covers the existence and size argument for the host, excluding later parent files, metric lengths, cover uniqueness, cancellation and lower bounds. The pinned printer generates the combinatorial input. I did not implement the PL mesh generator.
