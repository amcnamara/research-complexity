# What scale information can a walk carry?

Fix a graph of maximum degree $`\Delta`$, and fix one packing of induced expanders of edge expansion $h$ for each of $k$ distinct dyadic orders. Write $`\rho`$ for a common positive density lower bound. Consider orders at least two. The [construction](packing.md) permits $`k=\Theta(\log n)`$ at fixed $`h,\rho,\Delta`$.

## The two earlier partitions

In the [interlaced example at `5c9a04ba3`](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/cuts.md#two-interlaced-packings-can-already-expand-globally), a first part fixes $x,t$ and a second part fixes $y,s$. Specifying both leaves at most one point. Thus no nonloop edge of the data graph is internal to both partitions, even though their union expands globally. In particular that example refutes a cheap cut of the union but is compatible with a charge to a fresh edge on each scale.

This stronger charge fails in general. Choose the expanding spanning graphs in the new packing. There are at least $`h\rho n/2`$ edges at each order by the singleton cuts. Write $`r_e`$ for the number of orders using a physical edge $e$. Then

```math
\sum_e r_e \ge h\rho nk/2.
```

All edges with $`r_e\lt h\rho k/(2\Delta)`$ together contribute at most $`h\rho nk/4`$. Since each edge contributes at most $k$, at least $`h\rho n/4`$ distinct edges occur at least $`h\rho k/(2\Delta)`$ times. This counts edges in the retained expanders themselves. The same count applies after thinning to any subsequence of the scales.

## A sharp bound for decoding from one path

Suppose a decoder sees a physical walk with a specified start, may know the host and the packings, and outputs a single scale. A certificate at a particular order is such a walk inside the corresponding part, decoded to that order. Allow pauses. We measure the common maximum length needed so a positive fraction of starting vertices in each part have certificates. The worst case is $`\Theta(\log(k+1))`$ for the growing lists above.

**Upper bound.** Decode to the least order with a part containing the entire walk. From a uniform vertex of the current part $U$, run the stationary walk $`I-\mathcal L_U/(2\Delta)`$, using the unnormalized Laplacian of the expander on that part. For a smaller dyadic order the intersections of its parts with $U$ are disjoint cells of size at most $`|U|/2`$. They need not cover $U$.

For any such cell $Z$, the chance of spending all $`\ell`$ steps in $Z$ is at most

```math
\frac{|Z|}{|U|}\left(1-\frac{h^2}{4\Delta^2}\right)^\ell .
```

Indeed every subset of $Z$ has boundary at least $h$ times its order. The [restricted walk estimate](https://github.com/amcnamara/research-complexity/blob/91a860f1e557f2ba944972185c6f2ebc76a16ef6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-nonabelian/walks.md#a-walk-determines-the-size-up-to-a-constant) follows by applying this inequality to the level sets of the square of a function supported in the cell. Sum over cells, then over smaller orders. Taking $`\ell=\lceil(4\Delta^2/h^2)\ln(4k)\rceil`$ leaves error at most $1/4$. At least three quarters of the starting vertices of every part have a certificate. For orders within a fixed factor, thin to a fixed stride so distinct retained orders differ by at least two, or decode within that factor.

**Lower bound.** If each scale has certificates from at least $`\alpha n`$ starts, the decoder needs at least $`\alpha nk`$ distinct walks. The total number of walks of length at most $`\ell`$ is at most $`n\sum_{i=0}^\ell(\Delta+1)^i`$. This gives the matching lower bound for fixed positive $`\alpha`$ and fixed $`\Delta`$. A decoder with a bounded list of candidate scales changes the count by only that factor.

Thus a logarithmic number of steps in the **number of scales** suffices, and their information capacity is large enough to accommodate all the scales. With $`k=\Theta(\log n)`$ the length is of order $`\log\log n`$. The [earlier obstruction](https://github.com/amcnamara/research-complexity/blob/91a860f1e557f2ba944972185c6f2ebc76a16ef6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-nonabelian/walks.md) obtained an extra charge because its steps had fixed controller supports. In [the new graph](packing.md) the choices restrict a list of moves by linear equations. The free closure under all replacements of a recovered set of axes is absent. A label observed at one step can satisfy many different equations.
