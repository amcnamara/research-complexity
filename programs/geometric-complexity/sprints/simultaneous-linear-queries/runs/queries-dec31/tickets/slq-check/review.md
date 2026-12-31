# One price pays for every output

**Signed graph — confirmed.** For every $n$ with $`u=\lfloor n/5\rfloor\ge128`$, the minimum number of physical binary maxima satisfies $`G(n)\ge bT(u)`$. This includes uniform bounded absolute error over the entire real price space.

**Fixed pair of lifts — confirmed separately.** The minimum total inequality count satisfies $`V(n)\ge bT(u)`$ with arbitrary real affine projections, free equations and possibly unbounded fibers. No estimate of the size of an individual optimizing fiber is needed.

Here $`r=\lceil5\log_2 u\rceil`$ and $`b=\lfloor n/(2r)\rfloor`$. The local parent is `slq-transfer`. I checked only (A) in the [registered pre-launch note](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/simultaneous-linear-queries/TRANSFER.md) at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2` using `git show`. SHA-256 matched the pin. I had no prior exposure to these proofs or the program state. I froze the mixed readings, sharing, lineality, ties and rounding tests before opening the brief and evidence. This verdict excludes later parent work, the growth conjecture for $T$ and priority.

## The adverse example and the quantifiers

Store $`p+q`$ and $`p-q`$ for two arbitrary reals. Either coordinate alone needs both readings. Their joint cost is still two. Even the individual projections of a single diagonal atom can be nonzero in both blocks. Thus we need an actual simultaneous list and an actual decrease in cost. Neither summing individual minima nor counting how often a reading is visible will do.

For the current length $m$, write $`M=H(m)`$ and $`N=H(m-r)`$, where $H$ is one of the two minima. Both minima exist by integer costs and the finite vertex constructions (use a point for the added polytope). Suppose $`2M\le u^3`$. The following pointwise certificate suffices. Fix up to $`u^3`$ real $`u\times u`$ matrices $`D_i`$ before either input. For each $`a\in\{0,\ldots,u^4-1\}^u`$ and each $`\|v\|_1\lt1`$, find a set $S$ allowed to depend on both such that

```math
 av^\top\in L_S=\mathrm{span}\{D_i:i\in S\},\qquad N+|S|\le M. \qquad (1)
```

I checked the quantifier change in [lines 27–49](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/simultaneous-linear-queries/TRANSFER.md#L27-L49) independently. For fixed $D,a$, each inverse image

```math
 U_S=\{z\in\mathbb R^u:az^\top\in L_S\}
```

is linear. Choose $v$ outside the union of all proper $`U_S`$. This is possible since there are finitely many lists and the field is infinite. For example, for each proper subspace choose a nonzero linear functional vanishing on it. Their product is a nonzero polynomial and cannot vanish everywhere. Scale by $`1/(1+\|v\|_1)`$ to enter the allowed ball. Every list realizing this one price now spans $`E_a=\{az^\top:z\in\mathbb R^u\}`$. This works even if signs or tight rows switch arbitrarily. For $`a=0`$ there are no bad lists.

Consequently the fixed dictionary answers every query. For a query of maximum minimum cost, its realized list costs at least $`T(u)`$ by definition of the minimum over dictionaries, padding by zeros if needed. Thus $`N+T(u)\le M`$. The list works for every output and every data matrix by pairing the span identities with that matrix. No data or readings enter its choice.

The pinned open-patch argument also passes. A finite sequence of affine comparisons can be stabilized on a nonempty open subset of the ball by shrinking away from each nonidentical zero hyperplane in turn. Keep identical ties. Earlier fixed gate signs make the next gap affine there. For polytopes compare all projected vertices within each body. Differences on the patch span the parameter space. The independent test uses only (1) at a single point.

## Prices and label budget

Use $`m=n-jr`$ for $`0\le j\lt b`$. Even after the last step $`n-br\ge n/2`$. For $`k=\lfloor\log_2 u\rfloor\ge7`$, we have $`r\le5(k+1)\le2^{k-1}\le u/2`$, since the middle inequality holds at seven and the right side doubles each step. Hence $`2u+r\le n/2`$. Also $`2b\le n/r\le u`$ since $`n\le5u+4`$ and $`r\ge35`$. At $`n=640,645,648`$ the respective pairs $`(r,b)`$ are $`(35,9),(36,8),(36,9)`$. Monotonicity of the step count would be unsafe.

In the binary hull $`C_m`$ of singles and distinct unordered products, use two disjoint banks $x,y$ of $u$ bits and an unsigned $r$-bit register $U$. Reduce bit squares in the score

```math
 w\cdot p=-d^2+d\,v^\top y,\qquad d=a^\top x-U,
```

where $p$ is the displayed word. All terms are available. In particular the mixed price block $`Xw=av^\top`$ has no baseline term or factor of two. The integer $`a^\top x`$ lies between zero and $`u(u^4-1)\lt 2^r`$. Each retained word has exactly one extension scoring zero. For $`d\ne0`$ the score is at most $`-|d|(|d|-\|v\|_1)\lt0`$. Unused labels and zero weights cause no loss. Projecting the whole winning face by $P$ onto **all** remaining singles and pairs gives $`C_{m-r}`$.

## Signed graph

For each fixed price $w$, evaluate at $`\lambda w`$, divide every signal by $`\lambda\gt0`$ and let $`\lambda\to\infty`$. Induction using continuity gives one graph with all biases removed. The exact support is positively homogeneous and a uniform absolute error bound becomes zero in the limit. This also handles a constant output offset or a biased internal comparison that becomes a tie. On a bounded price domain the argument would fail.

By topological substitution write each maximum as its first slot plus the positive part of its second minus first. With all skips and reconvergences included, the gaps satisfy $`g=Bw+A[g]_+`$ for strictly lower triangular $A$. If $`Bw=0`$, all gaps vanish along the whole line, so even with a signed output skip the answer there is linear. This makes the width of $`C_m`$ in direction $w$ zero. A price constant on the zero, singleton and doubleton words vanishes, so $B$ is injective. Fix a linear left inverse $J$.

Store $`XJe_i`$ and $`XJ(e_i-Ae_i)`$ per gate. For our price,

```math
 av^\top=XJ\big(g-A[g]_+\big)
 =\sum_{g_i\lt0}g_i XJe_i+\sum_{g_i\gt0}g_i XJ(e_i-Ae_i).
```

Use precisely one indexed slot per strict physical comparison. A tie contributes nothing. Take the right derivative at this price along $`P^\top q`$. A strict maximum forwards its winner's derivative, a tied one computes one maximum of the derivatives. Linear nodes retain their signed coefficients. Every derivative is reused by all consumers. For each fixed $q$, the finitely many losing words remain losers for sufficiently small positive steps, so the derivative is the support of the projected winning face at $q$. Step sizes can vary with $q$ while the graph stays fixed. This proves (1) for $G$.

## Fixed pair of lifts

Write $`R=C_m+Q`$. For a lift of $R$, let $F$ be the direction space of its affine hull and $`\pi`$ the projection's linear part on $F$. The image spans all directions because $R$ contains a translate of $`C_m`$. For each mixed coordinate $(i,j)$, choose once a vector $`f_{ij}\in F`$ projecting to its unit direction. Store for every positive-lift inequality with normal $`c_\ell`$ the matrix of its evaluations on those vectors. This realizes a left inverse in [the pinned lift proof](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/simultaneous-linear-queries/TRANSFER.md#L43-L49) after mixed extraction, simply ignoring the other component. The pair still pays for both descriptions.

Take the entire preimage within the lift of the exposed face of $R$. Let $S$ be the rows tight throughout it. For every other row take a preimage point with positive slack in that row. Their average is strict on all such rows, or take any winning point if there are none. Every direction in $F$ annihilated by the rows of $S$ is feasible there in both signs for sufficiently small steps. The pulled objective must vanish on this kernel. Equivalently it factors through the map evaluating those rows, and extending this functional from the image gives a linear combination of them. Evaluating on $`f_{ij}`$ recovers $`(av^\top)_{ij}`$ simultaneously. Free equations already vanish on $F$. No selected vertex or bounded preimage enters this proof.

Impose winning value by one free equation in each lift at this common price. Replace every inequality in $S$ by equality, which retains exactly the positive winning preimage. The maximizing face of $R$ is the sum of the two maximizing faces since their two nonnegative support deficits add to zero exactly at joint optima. Composing both projections with $P$ therefore gives a pair for the entire child hull. Even if $Q$ ties everywhere, the child has saved at least $`|S|`$ rows in total. This proves (1) for $V$.

## Iteration and scope

The coordinate basis gives $`T(u)\le u^2`$. If $`2H(n)\gt u^3`$, already $`bT(u)\le bu^2\le u^3/2\lt H(n)`$. Otherwise (1) applies successively. For each $`j\le b`$ induction gives

```math
 H(n-jr)+jT(u)\le H(n).
```

This keeps the next dictionary under the cap. Each stage can use its own minimum and its own hard query. One child at each stage suffices, and nonnegativity at the last stage proves each stated inequality.

The missing input is a lower bound for the unrestricted simultaneous query problem. Since $`b=\Theta(n/\log n)`$, the proposed $`\Omega(u^2)`$, $`\Omega(u^2/\log u)`$ and $`\Omega(u^{3/2})`$ premises would respectively give $`\Omega(n^3/\log n)`$, $`\Omega(n^3/\log^2 n)`$ and $`\Omega(n^{5/2}/\log n)`$ in each model. None of those premises is established here. A fast arbitrary dictionary alone gives no graph or lift construction.

## Checks and reproducibility

[Selection.lean](Selection.lean) proves `decisive` for the actual grid and cubic dictionary by the finite union argument, including the strict ball via `shrink`. From (1) and the min-max lower-bound property `queryBound`, `dropCost` proves the single step. Given (1) at every eligible length, $`2b\le u`$ and $`T(u)\le u^2`$, `chain` proves the numerical result in both budget regimes. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all four. The model realizations of (1), semantics of the minima and parameter estimates are hand proofs.

[stress.py](stress.py) checks the mixed-reading example and all 4,361 lengths from 640 through 5,000 with integer rounding. Its small construction uses two bits per bank, weights zero through three, three register bits and one spare bit. This tests the mechanism outside the asymptotic regime. It checks 80 price tables (20,480 word scores) and five child directions per table, hence 400 checks in each model.

* The circuit folds the scores by successive maxima. At every comparison both slots receive a signed multiple of the same physical hinge plus a linear bypass, subtracted afterward. The test verifies the derivative, tie count and column expansion. Negative columns take mixed finite differences of word indicators. Positive columns are suffix sums since each later gap subtracts every previous positive gap in the fold. The shared hinge cancels in the fold and gets zero extraction columns. Inserting a unit bias in this hinge and adding three to the final output gives an explicit bounded-error version by the same cancellation. Its recession is the tested homogeneous graph.
* The lift example adds a box translated along the second $y$ coordinate, with a permanent tie along the first $y$ coordinate and a switching mixed direction. The positive lift uses simplex weights on the words. Append a free real coordinate to each lift, ignored by the projections, so neither has a vertex. The code evaluates the projected corners and the tight simplex rows (224 excluded words). It checks both two and four optimizing box corners and the difference of child supports. The free lines drop out algebraically.

Replay from the repository root with the adjacent Mathlib cache.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Selection.lean"
)
node graph/github_math.cjs "$d/review.md"
```

## Attribution and limits

RECURSE already gives the [integer exposure (12)](https://github.com/amcnamara/research-complexity/blob/be8ae202d2767d403717fbb980b57bfb49e5ab01/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/path.md#L23-L32), [columns (5) and arbitrary lifts](https://github.com/amcnamara/research-complexity/blob/be8ae202d2767d403717fbb980b57bfb49e5ab01/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/register.md) and [sign iteration (19)](https://github.com/amcnamara/research-complexity/blob/be8ae202d2767d403717fbb980b57bfb49e5ab01/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md#L7-L30). The pinned argument combines the integer alphabet and the fixed cubic storage split. The [earlier zero-pin review](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-check-pins/review.md) covers directional deletion on prescribed zero pins. It does not certify these weighted prices.

[Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) give $`\mathrm{vxc}(P)\le4\,\mathrm{nnc}(P)`$ in their model. Transferring a bound through that factor would lose the claimed constant. Here the two arguments charge the original positions directly. [Natarajan Ramamoorthy and Rashtchian, v1, Theorem 2](https://arxiv.org/pdf/1910.11921v1#page=7) concern binary rank-one rigidity and systematic scalar queries. [Clifford, Grønlund and Larsen, v1, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8) treat simultaneous outputs over finite fields with finite-bit cells. [Garg et al., CCC 2026, abstract](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2026.41) target systematic storage and extra bits for approximate matrix powering. None supplies the missing joint bound under arbitrary real encoding. These are comparisons only.

I searched the program and historical indexes for deletion, strict gates, price columns and correlation polytopes, and the academic and semantic indexes for virtual extension complexity and matrix-vector storage. Coverage included S2AG CS of 10 November 2026, arXiv updates through 29 December and July Crossref links. I sampled references and citations by preprint and available publication identifiers. The historical local index reported staleness, the ITCS DOI lacked a resolved S2AG match and citation coverage is partial. I checked the linked primary statements, without auditing every edition. Priority remains open.
