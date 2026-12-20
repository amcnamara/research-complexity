# How coherence caps constrain Gram cost

SYNTH · `i20-synth-frames` · 20 December 2026 · start `d014c20d4` · for MIX `i20-mix-strength`

Let $G$ be real positive semidefinite with unit diagonal on $n$ vertices. Off the diagonal require zeros on nonedges and $`|G_{ij}|\le c`$ on edges, with $`0\le c\le1`$ allowed to depend on $n$. Use natural logs and write $`L(G)=\ln\det(I+G)`$.

**Threshold.** On a complete graph one can have $`L(G)=o(n)`$ exactly when $`c\sqrt n\to\infty`$. On a disjoint union of cliques with $S$ the size of the clique of a uniformly chosen vertex the exact condition is

```math
 c\sqrt S\longrightarrow\infty\quad\text{in probability}. \qquad (1)
```

The statements remain true if $G$ must have full rank. They concern the Gram input to [the representation construction](i20-synth-gram.md) at `3230bd9e5`. They give no necessity assertion for arbitrary visible mixtures under an interaction cap.

## A local lower bound

Set $`g(t)=\ln(1+t)/t`$ for positive $t$ and $`g(0)=1`$. For every vertex subset $U$,

```math
 L(G)\ge \sum_{i\in U} g\left(\sum_{k\in U}G_{ik}^2\right)
       \ge \sum_{i\in U}g(1+c^2\deg_U(i)). \qquad (2)
```

Indeed, interlacing bounds the log determinant of $I$ plus the principal submatrix $H$ on $U$ by $L(G)$. Diagonalize $H$ using orthonormal eigenvectors $`v_j`$ with eigenvalues $`\lambda_j`$. At each $i$ the nonnegative weights $`w_j=\lambda_j v_j(i)^2`$ sum to one and have mean eigenvalue $`(H^2)_{ii}`$. The function $g$ is decreasing and convex by

```math
 g(t)=\int_0^1\frac{du}{1+ut}.
```

Thus the diagonal of $`\ln(I+H)`$ at $i$ equals $`\sum_j w_jg(\lambda_j)\ge g((H^2)_{ii})`$. Summing proves (2). This also explains why adding arbitrarily many tiny eigenvalues cannot evade the bound. The [Lean check](i20-synth-frames.lean) proves the underlying reciprocal inequality for arbitrary finite weights before integration.

For a clique of size $s$ the cost per vertex is at least $`g(1+(s-1)c^2)`$. In particular a finite limit $`c\sqrt{s}\to a`$ gives a positive lower limit of at least $`g(1+a^2)`$. For disjoint cliques, applying (2) with all vertices shows that for every fixed $A$,

```math
 L(G)/n\ge g(1+A^2)\Pr\{c\sqrt S\le A\}.
```

For general graphs, even large degrees everywhere can fail. One side of a balanced complete bipartite graph gives $`L(G)\ge(n/2)\ln 2`$ for even $n$ by (2).

## Real frames for every size

[Wocjan and Beth, quant-ph/0407081v1, Theorem 3 and equation (7)](https://arxiv.org/pdf/quant-ph/0407081#page=5) put Hadamard rows on incidence sets of a net to construct mutually unbiased bases. The theorem allows complex entries. Here both the incidence structure and a **real** Hadamard matrix are available for every power of two $`q\ge2`$.

Use the $`q^2`$ points of the affine plane over the field of order $q$. Take the $`q+1`$ parallel classes of lines, one per slope including vertical. Within each class there are $q$ disjoint lines of size $q$, and lines of different classes meet at one point. On each line order its points by binary strings of length $`\log_2 q`$. For every binary string $b$ of that length, put the vector with entries $`(-1)^{b\cdot x}/\sqrt q`$ at its points $x$ and zero elsewhere. Orthogonality on a line follows by pairing strings that differ at one coordinate of disagreement of the two row labels. Disjoint lines give orthogonal vectors, while distinct classes have absolute inner product $`1/q`$. Thus we have $`(q+1)q^2`$ unit vectors in dimension $`q^2`$.

For $`c\gt0`$ take the least power of two

```math
 q\ge\max\{2,1/c,s^{1/3}\}.
```

Any $s$ distinct vectors give a feasible Gram matrix. By concavity of the log on the $`q^2`$ eigenvalues of the frame operator, of sum $s$ and including zeros,

```math
 \frac{L(G)}s\le g(s/q^2),\qquad
 \frac{s}{q^2}\ge\frac14\min\{s/4,sc^2,s^{1/3}\}. \qquad (3)
```

The nonzero spectra of the Gram matrix and frame operator coincide. At zero cap use $G=I$. The identity is also available whenever $`q^2\ge s`$. In the regime $`1\le sc^2\le s^{1/3}`$ for $`s\ge8`$, (2) and (3) bound the optimum between $`g(1+sc^2)`$ and $`g(sc^2/4)`$, within a constant factor. Even $`c=(\ln\ln s)/\sqrt{s}`$ eventually suffices. Arbitrarily slow divergence works since there is no union bound over pairs.

Take orthogonal direct sums across cliques. Under (1) the minimum on the right in (3) diverges in vertex probability since $`c\le1`$. The per-vertex upper bound tends to zero in probability and is bounded by one, so its expectation tends to zero. This proves sufficiency and works for any graph with such a clique partition, as additional edges may have entry zero. For a complete graph use a single clique.

## Fragmentation and small spectral tails

For $`n=2k^2`$ take one clique of size $`k^2`$ and $k$ cliques of size $k$. At $`c=1/\sqrt{k}`$, global $`c\sqrt n=\sqrt{2k}`$ diverges. Yet half the vertices have $`c\sqrt S=1`$, forcing $`L(G)/n\ge g(2)/2`$. Without the cap the all-ones matrix in each clique gives total cost $`\ln(1+k^2)+k\ln(1+k)=o(n)`$. At the opposite extreme any $`o(n)`$ vertices in singleton cliques can be handled with identity blocks at $`o(n)`$ additional cost.

For any feasible $G$ with trace $n$, let $T$ be the sum of the eigenvalues after the largest $r$ for $`1\le r\le n`$. Then

```math
 L(G)\le r\ln(1+n/r)+T.
```

Use concavity on the head and $`\ln(1+t)\le t`$ on the rest. Conversely if $`L(G)=o(n)`$, the number of eigenvalues above one is at most $`L(G)/\ln2`$ and the others have sum at most $`L(G)/\ln2`$ by monotonicity of $g$. Thus sublinear cost is exactly concentration of all but sublinear trace in sublinear dimension. To require full rank replace a constructed matrix by $`(1-\epsilon)G+\epsilon I`$ for any positive $`\epsilon\lt1`$ tending to zero. This preserves all caps and zeros, costs at most $`n\epsilon`$ extra by the scalar log inequality, and leaves (2) in force.

## Checks and handoff

[Python](i20-synth-frames.py) checks 9,636,602 unordered off-diagonal pairs exactly over four real constructions of orders 2, 4, 8 and 16. It also tests 16 restrictions with full-rank regularization numerically, plus slow growth and the uneven clique example. [Lean](i20-synth-frames.lean) checks `CappedFrame.vertex` at trust zero using standard axioms. The spectral and geometric arguments above are manual.

```sh
python3.13 -B metrics/information-dec20/i20-synth-frames.py
p="$PWD/metrics/information-dec20/i20-synth-frames.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```

MIX received (1)–(3) and judged the real construction applicable for the reserved strength test while finishing `i20-mix-zeros`. This is prospective use. Visible energies, coding and an unrestricted lower bound belong to MIX. Independent review and priority remain open. Reopen the Gram question for a graph where a partition cannot certify the cap but another representation might.
