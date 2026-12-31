# Uniformly accurate moves do not force any generic signed rank

There is a stronger failure test than [sampling every bounded integer price](rays.md). Fix $`N\ge2`$ and an integer $`B\ge0`$. Put $`\epsilon=2^{-B}`$. A graph of size $`O(N^2(B+1+\log N)^2)`$ has the following property for its sum $P$ of all maximum-wire polytopes.

Take **any** nonzero real price $w$, any vertex $`p\in P^w`$ and any largest absolute coordinate $r$ of $w$. With $`s=\mathrm{sign}(w_r)`$ and $`f_r`$ the coordinate vector,

```math
 \begin{aligned}
 p-\epsilon s f_r+u&\in P &&(\lVert u\rVert_\infty\le1,\ w\cdot u\le0),\\[0pt]
 p+u&\in P &&(\lVert u\rVert_\infty\le1,\ w\cdot u\le-\epsilon\lVert w\rVert_\infty).
 \end{aligned}                                                                     \qquad (1)
```

The first shift works simultaneously for the entire indicated half of the unit box. In particular the layer of support loss at most $`\epsilon\lVert w\rVert_\infty`$ contains a translate of the full unit box section in $`w^\perp`$, even at a tie. This gives actual displacements of fixed scale, avoiding a vacuous span test on a thin full-dimensional layer.

The graph has only two-coordinate maximum wires, and so still fails every generic signed center for the stated block scale. On the smaller apex problem it fails every generic simple wall of a word of weight at least two. Its parity contribution can be erased by summing the maximum wires and doubling the sum.

## Proof of the uniform statement

Use the [two-coordinate fan](rays.md#pairwise-comparisons) with budget $`D+1`$, where $`D=B+\lceil\log_2 N\rceil`$ and $`\delta=2^{-D}`$. Give each coordinate its own $`\max(0,2Nw_i)`$ in place of the shorter single-coordinate segment. The pair subgraphs use disjoint physical maxima. Each pair contributes a polygon (possibly degenerate) obtained by adding its maximum-wire polytopes. Normalize $w$ so that $`\lVert w\rVert_\infty=1`$.

Fix the pair $`(r,i)`$, $`i\ne r`$. In the chart with first coordinate $s$, the second coordinate $`v=w_i`$ is in $`[-1,1]`$. For either direction $`a\in\{-1,1\}`$ let $`v+a\Delta`$ be the strictly next multiple of $`\delta`$ in that direction. Thus $`0\lt\Delta\le\delta`$. The corresponding price pair is proportional to an integral pair with both coordinates bounded by $`2^{D+1}`$, even at the ends. The exposed face of the pair polygon there is a nontrivial integral segment, by the bounded ray test.

Take the summand $z$ of $p$ on this pair polygon. A vertex of a sum selects vertices on each summand, and these vertices maximize the original price even when it has other maximizers. For every vertex $q$ on the new segment the displacement $`d=q-z`$ satisfies

```math
                       g=w\cdot d\le0,\qquad 0\le g+\Delta a d_i .
```

Hence $`a d_i\ge0`$. At least one endpoint has $`h=a d_i\ge1`$, since the integral endpoints differ in coordinate $i$ (the price on $r$ is nonzero). Moving by $`d/h`$ is feasible on this summand. With $`\lambda_i=-g/h`$ this step equals

```math
                       a f_i-s(a w_i+\lambda_i)f_r,\qquad 0\le\lambda_i\le\delta .
```

For each nonzero $`u_i`$ off the pivot take $`a=\mathrm{sign}(u_i)`$ and use fraction $`|u_i|`$ of this step. Skip a zero coordinate. Write $`L=\sum_{i\ne r}|u_i|\lambda_i`$, so $`0\le L\le N\delta\le\epsilon`$. These changes, on distinct summands, total

```math
                               u-s(w\cdot u+L) f_r .
```

The pivot segment can still move by any multiple of $`s f_r`$ with coefficient in $`[-2N,0]`$. Use the coefficient $`w\cdot u+L-\epsilon`$ for the first line of (1) or $`w\cdot u+L`$ for the second. The bounds follow from $`w\cdot u\ge-N`$ and the respective premises. Undo the normalization. This proof covers either previously chosen endpoint of each original exposed segment. By [the load identity](moves.md#exact-load-accounting) all these displacements respect the actual predecessor loads.

## Consequence for the exact summand test

Use the smaller pyramid notation $`e,C,K`$ from [the move criterion](moves.md). With $`Q=P\cap(P+C-e)`$ and $`B_1=\mathrm{conv}\{\pm f_i\}`$ one has

```math
                   Q+K\ \subseteq\ P+C\ \subseteq\ Q+K+\epsilon B_1 .                \qquad (2)
```

The first inclusion follows from the definition of $Q$. For the second, take a vertex $`p+c`$ of $`P+C`$ and a common exposing price $w$. Put $`p'=p-\epsilon s f_r`$. Equation (1) gives $`p'\in P`$. If $`w\cdot(c-e)\le0`$, it also gives $`p'+c-e\in P`$, so $`p'+c-e\in Q`$. If $`w\cdot(e-c)\le0`$, it gives $`p'+e-c\in P`$, so $`p'\in Q`$. In either case $`p'+c\in Q+K`$. The discrepancy is one of $`\pm\epsilon f_r`$. Convexity proves (2).

Thus the uniform defect of the summand identity is at most $`\epsilon\lVert w\rVert_\infty`$ in support at every price. Exact equality would imply the failed wall test. No integrality of $Q$ in (2) is asserted. No bound with a tolerance depending arbitrarily on the resulting graph size follows. The sequence of graphs at increasing accuracy is not a single graph with zero error. The obstruction to approximation is distinct from the open exact question.

## Checks and scope

This is a consequence of the fan comparison and the exact geometric criterion above. The [folding comparison and literature scope](rays.md#scope-and-replay) apply. Priority and independent review remain open. [Lean](Precision.lean) verifies the endpoint inequalities, loss bound, chord compensation, addition of displacements and pivot budget using at most `propext`, `Classical.choice` and `Quot.sound`. The selection of vertices, grid and summand arguments are written proofs. [Exact replay](precision.py) checks 528 oriented chords, including both orders of the pivot and ties on the grid, and 11,404 common-shift displacements in dimension four.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B "$D/precision.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Precision.lean")
node graph/github_math.cjs "$D/precision.md"
```
