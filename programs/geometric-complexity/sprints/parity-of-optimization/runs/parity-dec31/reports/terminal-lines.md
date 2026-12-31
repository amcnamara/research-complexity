# A sharp direction count from the last comparison

**Supervisor result, 31 December 2026.** Assume $`n\ge2`$, $`N=2^n`$ and $`P=C_n+2Q`$ for an arbitrary lattice polytope $Q$. Give each actual vertex of $P$ the label of its unique correlation summand. Count an unoriented line if it is the direction of some edge of $P$ exposed at a price with a unique winning word on $`C_n`$. These **internal lines** are edge directions of $Q$ because the correlation face at that price is a point.

Suppose a final binary maximum represents $P$ and switches strictly between its children across every generic correlation pair wall. Earlier gates may have arbitrary behavior. Then the number $m$ of distinct internal lines satisfies

```math
 m\ge \binom N2-\frac{N^2}{4}=\frac N2\left(\frac N2-1\right).
```

In case of equality the lines must be precisely the directions of pairs within the two classes of a balanced partition of the words. The bound is sharp for the geometric two-color condition proved below. The example does not certify any circuit cost.

[EDGE](../tickets/po-edge/result.md) at `36f62235494ea83b670c2282df818456ce933f81` proposes that the strict switch condition can be imposed at polynomial overhead. **The direction bound does not assume that transformation works.** Even if it does, a large number of directions for the resulting summand need not cost many gates. There is no bound on the supplied summand in the original question.

## A graph on actual vertices

Keep just those edges of $P$ whose endpoint labels differ. The resulting graph is bipartite. Indeed, expose any such edge at a generic price in its relatively open normal cone. Its summand in $`C_n`$ must be the segment between the two labels. The sum face has dimension one and contains their two different contributions. An edge normal cone has dimension $`D-1`$ here, so one can avoid the finitely many exceptional intersections for the graph. The last maximum switches strictly on that wall.

A vertex belongs to at least one child polytope, since the output is the hull of their union. If it belongs to both, every price exposing that vertex gives a tie. Thus both endpoints of this edge have unique, opposite child membership. This assigns a single color to each nonisolated vertex independent of the incident edge. Isolated vertices can be colored arbitrarily.

## Assigning one pair to each internal line

Use the triangle argument in [GLUE](../tickets/po-glue/loops.md) at `40d12e06629791bd3d170fb2f43b9eeea364ee46`, and the [unsplit-face test](../tickets/po-glue/slices.md) at `a3a5a482db943b07882616ae3289764caa3d4c33`. Write $`a_x=p(x)`$. Any three words $`x,y,z`$ form an exposed triangle. Two bits distinguish them. Penalize the fourth pattern and the squares of the differences between each other bit and its affine interpolation on those three patterns. On binary inputs these are available quadratic prices after dropping a constant.

At a generic price exposing this triangle, **some label must split into several vertices** of the exposed face of $P$. Otherwise these three vertices would be a triangle in the bipartite graph. Each label occurs by taking a small displacement strictly favoring it. No other label occurs by support additivity. All exposed differences lie in the difference plane of the triangle, since any equality not forced by the span of its price cone can be avoided.

If $x$ splits, perturb inside the open sector selecting $x$ to move between two representatives. A generic segment between the perturbations crosses an internal edge wall while $x$ wins strictly. Equivalently, traverse the boundary of the two-dimensional exposed sum face inside that sector. Its edge direction has the form

```math
 g=\alpha a_x+\beta a_y+\gamma a_z,\qquad
 \alpha+\beta+\gamma=0,\qquad \beta\gamma\lt0.
```

The sign condition follows by taking the price inner product. Both score losses from $x$ are strictly positive. Thus the support is either the pair $`y,z`$ or the whole triple.

This support depends only on the line. Two such expressions would use at most six words, which are affinely independent. For completeness, nonzero weights annihilating all multilinear monomials through degree $d$ need support at least $`2^{d+1}`$. At degree zero a nonzero sum-zero weighting needs two points. Split on a varying bit and test both literals times monomials of degree at most $`d-1`$ to apply induction to each nonempty part. Use $`d=2`$.

Mark one arbitrary pair from the support of each line used by these triangle tests. The same pair works for every triple using that line. Hence **the unmarked pairs form a triangle-free graph**. This step counts lines only once even across different prices. At a vertex of maximum degree $b$ the neighbors are independent, each with degree at most $`N-b`$. The other $`N-b`$ vertices each have degree at most $b$. Halving the degree sum gives at most $`b(N-b)\le N^2/4`$ unmarked pairs, proving the bound.

Equality requires $`b=N/2`$, every unmarked degree equal to $b$ and every neighbor joined to the entire complementary half. Thus unmarked pairs form a balanced complete bipartite graph. Every counted line must mark a distinct pair. A line supported on a triple could be reassigned to a different pair. This would either duplicate a mark or alter the degrees, both impossible at equality. This proves the asserted rigidity.

For a local consequence write $`m_x`$ for the number of internal lines at word $x$. For any set $U$ of words, the same argument gives $`\sum_{x\in U}m_x\ge\binom{|U|}{3}`$. Each triple in $U$ forces an internal edge at one of its words. At a fixed apex the support determines the other two words, even if the support omits the apex. In particular at most $`(3+\sqrt{1+24t})/2`$ words can have $`m_x\le t`$.

## Sharpness of the geometric test

Partition the words into two equal classes. Take $Q$ to be the Minkowski sum of the segments $`[a_y,a_z]`$ over within-class pairs. All its edge directions are among those pairs, as every summand face on an exposed edge is a point or a parallel segment.

Fix an endpoint order on each segment. Color an actual vertex of $P$ by the class bit of its winning word plus, modulo two, the number of second endpoints selected in its decomposition. The choices are intrinsic to the vertex. Any price exposing it uniquely exposes a unique point of every summand, and every decomposition must use those points. Across a generic wall for $`x,y`$, no segment except the one for that pair can change, by independence of the points defining any two different pairs. For different classes only the class bit changes. For equal classes just the corresponding segment changes. Every edge with different labels therefore joins opposite colors. The lower bound applies and is attained. This is a geometric test of the coloring implication only.

## Verification and remaining scope

[Lean](TerminalLines.lean) proves the complement and line counts given the pair accounting and the impossible two-color requirement on surviving triangles, plus the two color toggles. [Exact replay](terminal_lines.py) enumerates all minimum covers on four and six words and checks the coloring at every top-two swap in all strict orders on four, six and eight words. The embedding, perturbations, rigidity and comparison with the terminal gate are written arguments. The extremal count is Mantel's theorem with its elementary degree proof above. The triangle support and full segment family are from GLUE. The bipartite consequence, application of the triangle cover and balanced subfamily here are supervisor deductions. Independent review and priority are open.

The next missing cost is the simultaneous realization of those **located** internal directions by shared predecessors after removing dispensable even additions. A count for a listed zonotope would assume a representation the model does not charge. The unrestricted size question remains open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 "$r/terminal_lines.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/TerminalLines.lean")
```
