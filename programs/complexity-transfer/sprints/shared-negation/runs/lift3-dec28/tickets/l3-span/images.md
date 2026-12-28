# How many dimensions can a shared span test discard?

**Candidate for `compare`.** On the [fixed ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), polynomially many linear images of the common enabled span must retain all but $`O(\log P)`$ dimensions in at least one image. This holds with adaptive choice, correlated public randomness, the entire image subspace free at each step and an arbitrary final decision. Conversely $`2^t`$ images dropping $t$ dimensions suffice, with a separate cost for testing the images. Thus the logarithmic scale is tight for **dimension versus number of observations**. It gives no new NOT bound.

## The observations

Keep the graph, orders, matching and singleton charge fixed before the circuit as in the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Write $`P=16v`$ and let $`h\gt0`$ be a uniform lower bound on edge expansion, measured per vertex of the smaller shore. Only the supplied graph properties enter. In fact any connected simple four-regular graph with that expansion and odd total charge works.

Use $`V=\mathbb F_2^{V(G)}\oplus\mathbb F_2^{E(G)}`$ of dimension $D=3v$. For the port with address tuple $a$ at vertex $w$ and for the target take

```math
 A_{w,a}=e_w+\sum_{e\ni w}a_e e_e,\qquad \tau=\sum_w e_w.
```

The columns span $V$ by zero tuples and single changes. Write $S$ for the span of the enabled columns. Every superset of a coherent address assignment spans $`\tau`$ by summing its selected columns. The test $`\tau\in S`$ rejects precisely the downward closure of common Bob tables. Indeed a separating form has vertex coefficients $b$ of odd sum and edge coefficients $s$, with $`b_w=\sum_{e\ni w}s_e a_e`$ on every enabled tuple. For charge $c$ choose offsets $p$ with incidence sums $b+c$, possible by eliminating leaves on a spanning tree since the sum is even. Use $`p_e+s_e j`$ for table entry $j$. Conversely each pair of entries is affine and gives these equations. This is the [Lift2 affine description](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#exact-total-output-at-each-not-budget).

An observation chooses any linear map $`\pi`$ on $V$ and returns $`\pi S`$. The observer knows the matrix, graph, total enabled weight and all preceding answers. No individual mask bits or other information about the input are supplied. Random choices are independent of the input except through these observations. A fixed circuit can instead take any Boolean functions of the individual images as its only mask-dependent interface besides the weight, then combine these bits freely. This permits projected rank, nullity, target membership, multiple correlated receiver answers on the same image, and arbitrary computations of the answers.

## A bound on the full-image path

Fix $`3v\le w_0\le 8v`$. Choose one positive of this weight spanning $V$ by taking the zero tuples, one single change per edge and padding. For each realization of the coins let $`\pi_1,\ldots,\pi_L`$ be the finite sequence of observations **on that positive**, with ranks $`r_i`$. If worst-case decision error is at most $`\epsilon\lt1/2`$ then

```math
 1-2\epsilon \ \le\ \mathbb E\sum_{i=1}^L q^{D-r_i},
 \qquad q=1-\frac{h^2}{2(h^2+64)}\lt1. \qquad (1)
```

For exact circuits take $`\epsilon=0`$. For $L$ observations of ranks at most $D-t$ this requires $`L\ge(1-2\epsilon)q^{-t}`$. In particular, even a single weight can obstruct this mode of compression. An $s$-gate binary AND/OR and unary NOT implementation exposing individual image-dependent bits has at most $s+P+2$ distinct signals including inputs and constants. Choose one image for each such bit, eliminating repeated occurrences. The number of images needed for this static interface is at most that signal count. At $`s\le P^8`$ exactness forces some image of rank at least

```math
 3v-\frac{\log_2(P^8+P+2)}{\log_2(1/q)} .
```

This charges no shared gate twice. It assumes the stated factorization of the decision. Combining several images inside one bit without paying or exposing their observations is outside that application.

### A law of legal negatives

Take a uniform spanning tree $T$. Set $`s_e=1`$ on its edges and choose independent fair bits off it. Independently choose $b$ uniformly of odd sum. Write $f=(b,s)$ for the resulting normal. Enable all ports annihilated by $f$. There are eight per vertex since the support of $s$ is connected and spanning. The enabled span equals $`\ker f`$. At each vertex, vanishing on all its tuples forces a second normal locally to be zero or to agree with $f$, by the local affine hyperplane equation. The choices agree across active edges and hence everywhere. The annihilator has dimension one. Keep any basis of this span and pad with the same allowed ports up to $`w_0`$. These are legal negatives of that weight.

Their image differs from the positive image under $`\pi`$ exactly when $`f\in(\ker\pi)^\perp`$. Indeed a kernel vector where $f$ is one lets us adjust every preimage into the hyperplane. Otherwise $f$ factors nontrivially through the image. Consequently it suffices to bound the mass on each linear space of dimension $r$ in the dual.

### Controlling simultaneous equations on the normal

Here are details of the tree estimate so that no independence assumption on tree edges is needed. Orient edges arbitrarily and take the reduced real incidence matrix $B$ with one vertex row removed. Put $`L_0=BB^\top`$. For any edge subset $J$ and its submatrix $`B_J`$,

```math
 \mathbb E\,2^{|T\cap J|}
 =\frac{\det(L_0+B_J B_J^\top)}{\det L_0}
 =\det(I+B_J^\top L_0^{-1} B_J)
 \le \prod_{e\in J}(1+\lambda_e),
 \qquad \lambda_e=B_e^\top L_0^{-1}B_e .
```

Cauchy–Binet with edge weights two on $J$ gives the first identity. Square maximal incidence minors have determinant of absolute value one on trees by leaf elimination, zero otherwise by a cycle. The second identity exchanges the factors in a determinant of identity plus a product. The inequality is Hadamard's on a positive definite matrix. This uses the classical transfer-impedance principle, compare [Burton and Pemantle, Theorem 4.2](https://arxiv.org/pdf/math/0404048v1#page=16).

For each edge $e=xy$, $`\lambda_e`$ is the supremum of the squared difference of a real potential at $x,y$ divided by total squared edge differences, over nonconstant potentials. Apply Cauchy–Schwarz in the $`L_0`$ inner product with equality at $`L_0^{-1}B_e`$, fixing the omitted potential to zero. Removing $e$ leaves expansion at least $h/2$ since every nontrivial cut has positive even size. Subtract a median from the potential. For either nonnegative part $u$ (positive part or magnitude of negative part), integrating cut sizes over levels of $`u^2`$ in the remaining graph gives

```math
 \frac h2 \sum_z u_z^2 \ \le\space
 \sum_{ij\ne e}|u_i^2-u_j^2|
 \ \le\ \sqrt{\sum_{ij\ne e}(u_i-u_j)^2}\sqrt{8\sum_z u_z^2}.
```

Each level has size at most half the vertices, each remaining degree at most four. Sum the resulting two squared-norm bounds. The energies of the two parts sum to at most the original energy off $e$. The squared difference across $e$ is at most twice the squared norm of the centered potential, hence at most $`64/h^2`$ times the energy off $e$. This proves $`\lambda_e\le64/(h^2+64)`$.

Now eliminate the last vertex bit by odd parity. A linear space of dimension $r$ either misses this affine slice or cuts out a system of codimension $D-r$ within it. Choose $D-r$ pivot positions and let $J$ consist of the edge pivots. Conditional on $T$ and on the nonpivots, each pivot outside the tree is a fresh fair bit, including all vertex pivots. There is at most one allowed pivot string. The probability is at most

```math
 2^{-(D-r)}\,\mathbb E\,2^{|J\cap T|}
 \le 2^{-(D-r)}(2q)^{|J|}\le q^{D-r}.
```

Couple the positive and a sampled negative by the same coins. Until an image differs they have the same path, including every choice of map. The union bound on the positive path gives the right side of (1). Both decisions are correct together with probability at least $`1-2\epsilon`$, requiring different paths or answers. This proves (1) without requiring the various maps or their successes to be independent.

## What the bound leaves possible

**Matching scale in the observation model.** For any $`0\le t\lt D`$ extend $`\tau`$ by $t$ independent vectors $`u_i`$. For each binary string $a$ of length $t$ take the quotient by the span of the $`u_i-a_i\tau`$. AND the $`2^t`$ projected target-membership answers. Each has rank $D-t$. Membership survives all quotients. For a missing target choose any separating normal $f$ with $`f(\tau)=1`$. For $`a_i=f(u_i)`$ the whole quotient kernel lies inside $`\ker f`$, forcing rejection. This works on the entire cube. The same proof works for any binary matrix and nonzero target. A single uniform string detects a hyperplane missing the target with probability exactly $`2^{-t}`$. For arbitrary negative spans this is a lower bound. Enumerating all strings is already deterministic and avoids an extra union bound.

If the tests have total physical cost $U$ before the final conjunction, the answer costs at most $`U+2^t-1`$ gates and no additional NOT. A direct monotone implementation for rank $r=D-t$ checks each of the $`2^{r-1}`$ forms taking one on the projected target. OR the enabled bits with evaluation one, then AND these clauses. With free constants and wires this uses at most $`P2^{r-1}-1`$ gates per test and $`P2^{D-1}-1`$ overall. That exponential **upper** estimate supplies no cheap implementation. The observation theorem constrains dimension even when combining the receiver outputs is free.

**Fresh labels.** There is also an obstruction for an AND of arbitrary binary target-membership tests, each sound on every positive. A test of dimension $r$ can give each port any fixed list of vectors that are all enabled by its bit. A constant-true test can be discarded. The following quantitative restrictions concern tests with nonzero target. Always-on columns may be included.

* On the original promise such a test rejects at most $`2^{r-1}`$ distinct untrimmed negatives above. In fact any two of these negatives have a **positive union**. For distinct slope supports use a vertex incident to an edge present in the second support and absent in the first, exchanging their order if necessary. Require the second equation there and the first everywhere else. Deleting one equation of the connected first incidence system leaves independent rows, and the new edge supplies a fresh pivot. Thus these local choices have a common address assignment. With identical slopes but different right sides, switch at one differing vertex. The new right sides have even sum and the system is consistent. For a rejected negative a dual witness takes one on the test target and vanishes on all enabled vectors. The same witness cannot cover two negatives since it would cover their union. There are at most $`2^{r-1}`$ such witnesses. Even just the slopes containing one fixed spanning tree and all odd right sides give $`2^{v+1}2^{v-1}=2^{2v}`$ negatives. Hence $`\sum_i 2^{r_i-1}\ge2^{2v}`$. This also applies to a final decision on these bits that accepts the all-pass vector.
* With **one vector per port per test**, if each test must pass **every** mask with $`\tau\in S`$, the stronger bound (1) applies to this conjunction, even with fresh labels. A witness on an untrimmed negative evaluates to zero at every included port and one on every other port. Indeed adding any excluded column to the original hyperplane gives full span. The evaluation word is therefore exactly $fA$. All possible such words in one test lie in a subspace of dimension at most $r$. Since the map $`f\mapsto fA`$ is injective, its preimage has dimension at most $r$. Apply the same probability bound. For multiple labels the vector of evaluations on one excluded port need only be nonzero. The first bullet still applies.

**Physical escape.** The [reviewed split construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) supplies a correct decision for every sufficiently large order at $`O(P^6)`$ physical gates and at most $`\lceil\log_2 P\rceil-16`$ NOTs. It uses local affine lists, a shared rank selector and a width-four recursion. The same review's local completion adds at most $434v$ binary gates for the total target bit with no new NOT. Both fit $`P^8`$ eventually. This precludes inferring a general size obstruction from the failure of polynomially many low-dimensional observations. All other answers remain free for the original separator.

## Coverage

The [earlier scalar obstruction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/scores.md) allows linear raw input weights and high-rank flags but restricts the final sum. Here the full-image argument allows nonlinear and adaptive readout, restricts dimension and withholds raw coordinates. The fresh-label counting argument changes the hypotheses again. These conclusions are hand deductions with priority open.

Run `python3 -B "$d/host.py"` with `d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-span` from the checkout root. On the complete five-vertex graph the test checks the tree moment on all 1,024 pivot subsets of 125 trees, 36,880 equation replacements, 11,648 legal hyperplanes, and 168 fixed-seed kernel comparisons with exact probabilities. Its moment bound uses the actual edge marginals, giving base $7/10$. This small graph tests the argument only.

[Images.lean](Images.lean) checks the image equality criterion, uniqueness of the shift bits given the normal, the forced values on selected identities given the extension condition, and a finite weighted cover inequality given individual bounds. Use the pinned Lean 4.19.0 toolchain and built sibling Mathlib.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-span
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Images.lean")
```

Axiom reports use only `propext`, `Quot.sound` and, for the last two, `Classical.choice`. The distribution, tree estimate, adaptive coupling, label counts and circuit bounds remain hand proofs.
