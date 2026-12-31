# One line meets exponentially many required walls at the same comparison

**Supervisor counterexample to a counting step, 31 December 2026.** Take $n=k+1$ bits with $k\ge1$. There is a graph $G$ using only prices, zero, binary addition and binary maximum with at most $6k$ gates. Along **one affine line** of prices it has $2^k$ changes of slope. These occur at actual edges of the correlation polytope. On an open patch of each wall the final comparison alone ties, with the exact primitive gradient difference for that edge. All $2^k$ differences are distinct modulo two. Even a complete redesign for this particular function needs its $k+1$ physical maxima. This last statement counts maxima alone.

The test asks whether ordering the comparisons on one line and insisting on correct wall locations and normals would prevent reuse. It does not. The graph is a control, with no claim of correct answers on all cones. In a valid graph, even padding makes the same gate eligible under the earliest-reached rule, while its total contribution to parity cancels.

## The line

Call the low bit $u$ and the tag $b$ of length $k$. Give $u$ price $T$ and the mixed terms $u b_i$ prices $z_i$. Write $w_i=2^{k-i}$ and $j=\sum_i b_i w_i$. Set $z_i=-w_i$. Choose the remaining prices so the tag score is $2j(2T-j)$. Explicitly the single prices are $4Tw_i-2w_i^2$ and the pair prices are $-4w_iw_l$ for $i\lt l$. These prices vary affinely with $T$.

At $T=j$ both low bits for tag $b$ tie. Every other tag of value $j+d$ has relative score $-2d^2-ud\lt0$ for nonzero integral $d$. Thus this point is in the relative interior of the edge normal cone. In a neighborhood only that pair can win. Its score difference is

```math
E_b=T+\sum_i b_i z_i.
```

## One comparison at all these locations

The control ignores tag-only prices. Form suffix sums $Z_i=\sum_{l=i}^k z_l$. Start with $L_0=T$ and $R_0=0$. Use

```math
L_i=L_{i-1}+R_{i-1},\qquad
R_i=\max(R_{i-1}+R_{i-1},L_{i-1}+L_{i-1}+Z_i),\qquad
G=\max(L_k,R_k).
```

The suffixes cost $k-1$ additions, the stages at most five gates apiece and the output one. In the proof only, let $f_i=L_i-R_i$. Then

```math
f_i=\min(f_{i-1},-Z_i-f_{i-1}).
```

Allow the mixed prices to vary, writing $w_i=-z_i$ afresh. Strict separation $w_i\gt\sum_{l\gt i} w_l$ persists locally. Start with $T=\sum_i b_i w_i+e$ where $2\lvert e\rvert$ is smaller than every separation gap. At a step the current quantity is a subset sum of the remaining weights plus an error of magnitude $\lvert e\rvert$. If the leading weight is absent, twice this quantity is strictly below the remaining total. The first argument wins and the tail stays unchanged. If present, twice the quantity is strictly above the total. The second wins, complementing every remaining bit and reversing the error. This induction proves that all internal tests are strict and that $f_k=\pm e$ with a sign fixed by the tag. It works on a full neighborhood, so the final difference is locally $\pm E_b$. The exposed segment is primitive since the coefficient of $T$ has magnitude one. Its orientation toward increasing $T$ gives the gradient of $E_b$.

Along the line, the slopes of both wires at stage $i$ lie in $[0,2^i]$ by induction. The convex output has already used its entire slope range in the $2^k$ unit jumps. There can be no other bends. The $2^k+1$ different slopes require at least $k+1$ physical binary maxima because fixing all winners in one acyclic graph with $m$ maxima permits at most $2^m$ linear outputs. This argument allows complete sharing and redesign. It gives no minimality assertion for the total number of gates.

## Consequence for the proposed charge

For **any** valid $F$, the graph $F+(G+G)$ remains valid at every signed integer price. In a topological order placing $G$ first, the same final maximum of $G$ is reached and earliest odd on each of the patches above. Generic prices can be taken within each patch to avoid all additional accidental ties in $F$. Even one generic small perturbation of the line preserves the finite list of transverse intersections, since all margins at a fixed length are strict. A gate count based solely on that assigned first occurrence therefore needs a new premise. No such assignment can be charged twice just because it was traversed on two paths.

There are two boundaries. Doubling makes the added jump even at the output. And these patches cover only one set of low-bit edges, with no guarantee elsewhere on those walls. For instance, at $T=0$ with all mixed prices zero and only one positive tag single of price one, $G=0$ and the target is one. A reopening test should require a surviving contribution across complete cones, or bound the cost of the varying child faces even when an eligible maximum is free to concentrate many changes. The result neither excludes all choices of gate assignments nor bounds $S(n)$.

## Checks and overlap

* [OrderedWalls.lean](OrderedWalls.lean) proves the wire identity, strict induction for arbitrary lists of separated integer weights with bounded error, and the tag-dependent unit sign. Real neighborhoods, the price embedding, width and graph accounting are proved above. Lean 4.19.0 reports only propositional extensionality, choice and quotient soundness. From the repository's Lean directory run `lean ../programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports/OrderedWalls.lean`.
* [Exact replay](ordered_walls.py) checks all 2,046 centers at lengths $1\le k\le10$ with integer coefficient vectors, both child slopes, every internal strict comparison and the competing-tag deficit. Run `python3 ordered_walls.py` in this directory.
* Iterated folds are prior work. [Telgarsky, 2016, Lemma 3.8](https://proceedings.mlr.press/v49/telgarsky16.pdf#page=8) multiplies triangle counts. The [earlier chain](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/path-overlap/chain.md) at `31334b76b48a81bc975402d7b1da71891239b2e1` folds a two-price parabola with signed affine operations. The [matching image](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/slope-cover-control/construction.md) uses independent slopes. The [concentration argument](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/concentration.md) starts with a supplied convex signed graph and changes its representation. Here the suffix prices retain the full primitive mixed normals on one actual line in a positive graph with optimal maximum count for the control itself. This is a supervisor derivation without independent review or priority determination.
