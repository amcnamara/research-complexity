# Repairing the tied example at the same panel weight

**Supervisor transfer confirmed.** Keep the [family and tied examples (1)–(6)](cores.md). The supervisor proposed combining the two-sided marks with [TABLE at 4d0a5e8bb, (11)](https://github.com/amcnamara/research-complexity/blob/4d0a5e8bb8abb3d850b31a21a50f76897f71f363/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/ambiguity.md#matching-upper-controls). The suggested repair works with no ordinary upper hypothesis. Here the set of vertices to which the edge count applies has to be found positively.

## One shared test for every tie in (6)

Keep the core and exterior cuts of [the old test](cores.md#finding-the-core-and-counting-edges). For a core vertex, use the **internal** degree threshold $`k-1`$. Its opposite is the positive test for at least $`a+g+1-(k-1)`$ edges other than incident core links, as in (5). Exterior vertices get the opposite mark. At any passing word through weight $`a+g`$ these marks are disjoint. Let $A$ denote the selected set. For each $`0\le s\le v-k`$ require

```math
 |A|\ge k+s,\qquad
 \#\{\text{opposite}\}\ge v-k-s,\qquad
 |E(A)|\ge\binom{k+s}2-s .
 \qquad (11)
```

Here $`E(A)`$ is the set of present edges inside $A$. OR the branches. Each passing branch below the cap fixes $`|A|=k+s`$ exactly. Pick one endpoint per missing edge inside $A$ and discard their union. It has size at most $s$ even if the missing pairs overlap. The remaining vertices include a $k$-clique. This proves soundness on arbitrary inputs. The two vertex counts and the edge count are shared positive threshold tables. For example unary threshold tables with binary gates cost $`O(v^4)`$ gates for the edge counts and $`O(v^3)`$ for all internal degree tests.

On the tied input (6), the padding and all $`l+s`$ nonisolated panel vertices are selected, since even a vertex missing a partner has core degree $`k+s-2\ge k-1`$ for $`s\ge1`$. All isolated panel vertices have internal degree $`p=k-l\lt k-1-g`$ eventually, so the opposite mark passes at weight $a$. The $s$ missing edges give equality in (11). The case $`s=0`$ is the original clique. **Do not retain the exterior edge count floor for the minimal panel.** It would reject the changed layer. The earlier miss for the supplied separator and this new coverage under redesign are consistent.

## Two further controls at the same excess

For the next two examples take $`s=\lfloor t^\kappa\rfloor`$, $`0\lt\kappa\lt1`$ fixed, and use the exact same $`D_s`$ as in (6). Keep $`l+s`$ active panel vertices. If there are $M$ missing edges among them, put $`M-s`$ edges on the residual panel in a separate bipartite component, with no edges to the active vertices. This works for $`s\le M\le s^2`$, using two sets of $s$ vertices since $`3s\le t-l`$ eventually. Isolate any unused panel vertices. Their internal core degrees are all at most $`p+s\lt k-1-g`$ eventually. The total active and residual edge count is always $`\binom{l+s}2-s=h+D_s`$. Keep all exterior constraints. Thus the same opposite marks work.

### Missing cliques on disjoint sets

Use the two quotas in (11). For a selected vertex $x$ write $`d_x`$ for its degree among the $`n'=k+s`$ selected vertices. Replace the edge count by

```math
 \sum_{x\in A}\left\lfloor\frac{v+1}{n'-d_x}\right\rfloor
 \ \gt\ (k-1)(v+1).
 \qquad (12)
```

In a random order select each vertex preceding all of its nonneighbors. The selected vertices of this process form a clique of expected size $`\sum_{x\in A}1/(n'-d_x)`$. This is [Caro–Wei applied to the complement, Theorem 2.3.2](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec_full.pdf#page=25). The scaled score rounded down has error strictly below $`v+1`$ in total. Thus (12) is sound, and passes whenever the ideal score reaches $k$. Use positive degree thresholds for each unary unit of the rounded contribution, gated by membership in $A$. Saturate at $`v+1`$ for degrees beyond $`n'-1`$, which cannot occur for selected vertices under the quotas and cap. Summing and testing costs $`O(v^4)`$ per $s$ by a unary recurrence.

In particular if the missing graph consists of disjoint complete components, including singletons, each contributes exactly one to the ideal score. For even $s$ take $`s/2`$ disjoint missing triangles, with $`M=3s/2`$. Each costs two deletions. The clique number on the selected vertices is $k$, (11) fails and (12) passes. The selected threshold is valid since $`k+s-3\ge k-1`$.

### Identical labelled degrees and opposite answers

For $`s\ge3`$, on the same $`2s`$ active vertices take the missing graph to be either a cycle of length $`2s`$ or disjoint cycles of lengths $3$ and $`2s-3`$. Keep every other pair identical, with $`M=2s`$. On the cycle vertices the largest independent sets have sizes $s$ and $`s-1`$ respectively. With the other $`k-s`$ selected vertices the clique numbers are $k$ and $`k-1`$. Residual and exterior vertices cannot restore a $k$-clique. Both old inputs have exactly the same weight $a$, labelled degrees, core degrees, marks and selected degrees. Therefore a test seeing only those quantities cannot cover the true member and reject all false words through $`a+g`$. This is a limitation of those observations. The two scores in (11) and (12) both fail on the true input.

For a positive repair require at least $`k-s`$ selected vertices adjacent to all other selected members and require the missing graph on $A$ to be bipartite. Test the former by the opposite marks and positive edges. For the latter, the absence of a missing link for a pair is the OR of its two opposite marks and its edge bit. Diagonal entries always have this absence flag. For absences of walks of length $`i+1`$ take, over intermediate vertices, the AND of the ORs of absence of an $i$-walk and absence of the final link. Forbid closed walks of each odd length through $v$. This costs $`O(v^4)`$ shared gates. Under the quotas this is exactly bipartiteness, since any odd cycle has a simple one of length at most $v$. Keep the universal vertices and the larger side among the rest. At least $k$ vertices remain. This covers the even example and rejects the odd one.

These three additions can be joined by OR and realized using [the same slot decoding](slots.md#soundness-on-arbitrary-upper-inputs). They make no assertion about every subfamily of the changed layer.

## Verification

[Ties.lean](Ties.lean) proves the deletion claim for directed representatives of missing pairs and the rounding inference. Under [the pinned setup](cores.md#verification) with trust zero, only `propext`, `Classical.choice` and `Quot.sound` occur. Run `python3 -B ties.py` for [the finite tests](ties.py) on 202,012 host graphs with cutoffs through order six, 37 cycle pairs and 549 transversal rows. They check all three implications and the rounded sum against the exact score. The masks, distributions and asymptotic circuit accounting are hand arguments.

## A barrier to reduction to the original family by projections

Here is a different use of the [matching ambiguity test (5)–(9)](https://github.com/amcnamara/research-complexity/blob/4d0a5e8bb8abb3d850b31a21a50f76897f71f363/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/ambiguity.md#the-low-law). The decision redesign (11) works. Nevertheless even polynomially many ordinary monotone projections onto $`U_0`$, with the weight and soundness guarantees below, cannot handle this example by transporting the promise. No explicit procedure for extracting a clique from the target is assumed.

Fix $`g\le s=o(l)`$, in particular the same $`s=\lfloor t^\kappa\rfloor`$. Fix the roles and exterior of (6) and $`s-g`$ disjoint missing pairs. Among the remaining $`b=l-s+2g`$ active panel vertices put a uniform missing matching of size $g$. Every resulting true word $X$ at $a$ is contained in a **common** word $Z$ at $`a+g`$, obtained by restoring these $g$ variable pairs. This experiment includes uniform matching at the full $s$ by first randomizing the fixed pairs.

Let $P$ be an increasing map to a possibly different instance of the original family, denoted $`U'_0`$ with primed parameters. Require

* every false old word of weight $`a+g`$ maps to a false graph,
* $`|P(Z)|\le a'+\Delta`$ with $`\Delta\lt k'-1-\lfloor3v'/8\rfloor`$,
* for each fixed target $`k'`$-set, presence of its clique under $P$ on the subwords of $Z$ is given by an OR of at most $B$ positive conjunctions of input edges.

The last condition holds with $`B=1`$ for constants, projections with arbitrary replication, and even conjunctions as coordinates. For any such map
```math
 \Pr[P(X)\in U'_0]\le
 B\binom{k'+b'}{b'}\frac{2^g}{\binom b g},
 \qquad b'=\left\lfloor\frac{2\Delta}{l'-1}\right\rfloor .
 \qquad (13)
```
If $`\Delta\lt l'-1`$ the binomial factor on the right can be replaced by one.

To prove this, suppose there is at least one contact. The graph $`P(Z)`$ extends that graph of $`U'_0`$ by at most $\Delta$ edges. No exterior vertex can attain degree $`k'-1`$. Each newly eligible vertex in the core outside the original unique clique needs at least $`l'-1`$ new incident core edges. The total incidence increase is at most $`2\Delta`$. Thus there are at most the indicated number of possible target cliques, just one if no new vertex is eligible.

Fix any such clique and one of its conjunctions. Intersect all contacting inputs using this conjunction. Their intersection still maps to a graph containing that clique. If the intersection were false, we could refill it to a **false** graph of weight $`a+g`$. Indeed only active pairs may have vanished, at most $`\binom{l+s}2=o(v^2)`$ of them. Use missing edges from exterior vertices to the padding, at most $`\lfloor v/10\rfloor`$ per exterior vertex. As in [the earlier capacity check](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/result.md#the-same-proof-on-the-false-side) there are enough and no exterior vertex can enter a $k$-clique. Monotonicity and upper soundness contradict this refill. Thus the intersection contains one actual source clique.

Such a clique uses all $p$ padding vertices and excludes exactly one endpoint of each missing pair. After the fixed pairs it excludes one fixed $g$-set of the $b$ remaining active vertices. For a uniform variable matching the transversal probability is $`2^g/\binom b g`$ by symmetry, since there are precisely $`2^g`$ transversals of size $g$. Union over terms and possible cliques proves (13).

For polynomially related orders with fixed positive powers in both directions and $`\Delta=o(gl')`$, the binomial cost is $`2^{o(g\log v)}`$. The cap on exterior degrees then holds eventually. Even polynomial $B$ and a polynomial union over maps leave probability $`2^{-\Omega(g\log v)}`$. In particular ordinary projections using each input once and contacting $`U'_0`$ have $`\Delta\le g`$ on this common upper word. Each mapping can have its own parameters with uniform margins. Averaging over any fixed coins does not help.

The restriction to a small number of conjunctions for a target clique matters. For example use the positive circuit (11), and on its output turn on **every edge of a single fixed member** of $`U'_0`$, with all other output edges zero. This increasing map preserves upper falsity, has $`\Delta=0`$ and contacts the family everywhere on the example. Its target clique test necessarily has many different conjunctions by (13). The hit bound therefore limits a genuine class of transfer arguments, while permitting polynomial positive redesign. Equation (13) and the scope example are hand proofs.
