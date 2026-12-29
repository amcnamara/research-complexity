# Depth of a support network in a correlation sum

**Confirmed, with a correction to the proof about paths.** For the exact real-input model, the stated finite bound and its polynomial-budget consequence hold. A wire can skip the first layer of maxima. The argument below bounds the number of maxima on every surviving path using the original height of its endpoint.

I checked the [depth statement of `face-transfer`](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.md#L1-L15) at `d89cc794046f4455e8069670c14ac220c6a9e71b`. My prior reviews covered the opening experiment, host and price questions. I knew the surrounding program, summaries and filenames. I do not recall seeing this depth proof or code before the freeze. I froze a test using coordinate comparisons, a squared constraint encoding a weighted sum, ties and the empty row. Before seeing the parent proof I recorded the projected derivative argument. The same construction occurs in the pin, which [credits the supervisor](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.md#L17) and builds on the earlier [directional restriction](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/directions.md). The checks below handle biases directly, use second differences for the comparison test and prove the height bound with arbitrary reuse.

## Claim

Let $`n,B\ge1`$ be integers. Write $`p(x)`$ for the vector of singles and products of unordered distinct pairs of a binary vector, and $`C_n`$ for their convex hull on $n$ bits. Take nonempty real polytopes $Q$ and $R$ in the same space with $`C_n+Q=R`$. Fix one finite acyclic network computing the support function $`h_Q(u)=\max_{q\in Q} u\cdot q`$ on **all** real directions. Allow signed affine combinations, biases, constants, reuse and maxima of any positive finite arity. Let $d$ be the largest number of maximum gates on a path, including paths from constants. Over physical maximum gates of arities $`s_g`$, require $`\sum_g\binom{s_g}{2}\le B`$ with repeated slots counted. Put $`\ell=\lceil\log_2(2nB+1)\rceil`$.

For every lift of $R$ with $b$ inequalities, arbitrary real coefficients, any finite dimension and free equations, including unbounded lifts,

```math
n-d\ell\ge 1 \quad\Longrightarrow\quad b\ge (3/2)^{n-d\ell}.
```

## Removing one layer

Suppose the current identity is $`C_N+S=T`$ with $`N\le n`$ and $`m=N-\ell\ge1`$. Suppose the network for $`h_S`$ still has positive maximum depth. Retain the first $m$ bits $x$ and project onto just their singles and pairs by $`\pi`$. The last $`\ell`$ bits $`y_j`$ will encode an integer.

### A common direction

For each $`w\in\{0,\ldots,2B\}^m`$, expand the score

```math
u(w)\cdot p(x,y)=-\left(\sum_{i=1}^m w_i x_i-\sum_{j=0}^{\ell-1}2^j y_j\right)^2.
```

Replacing bit squares by singles makes this a linear objective. Every $x$ extends to a zero of the square since $`2Bm\le2Bn\le2^\ell-1`$. All other scores are negative. Writing $`F_K(u)`$ for the full maximizing face, this proves $`\pi F_{C_N}(u(w))=C_m`$ for **every** choice of weights. The binary carry need not be affine.

Call a maximum first if it has no maximum ancestor. Its slots are affine functions of the input. For each pair of slots of the same first maximum write their difference as $`c+a\cdot u`$. Keep the comparison if $`\pi a\ne0`$. There are at most $B$ kept comparisons across the graph. On substituting $`u(w)`$ each difference becomes

```math
P(w)=c'+l\cdot w+w^\top M w,\qquad
M_{ii}=-a_i,\quad M_{ij}=M_{ji}=-a_{ij}\quad(i\lt j\le m).
```

All terms involving a discarded coordinate are constant or linear in $w$. The mixed difference $`P(e_i+e_j)-P(e_i)-P(e_j)+P(0)=2M_{ij}`$ also works for $i=j$. Thus no bias or discarded term can make a kept polynomial identically zero.

The product of the kept polynomials is nonzero, with the empty product equal to one. Its degree in each variable is at most $`2B`$. Vanishing on the grid would force every coefficient to vanish by the univariate root bound, applied one variable at a time. Fix a single grid point at which the product is nonzero. Every first maximum now has identical projected slopes among all its winning slots.

### Restrict both sides at this direction

Fix $`u=u(w)`$. In the Minkowski sum, the two nonnegative deficits from the support values must both vanish at any maximizer. Conversely any two maximizing points add to a maximizer. Hence

```math
C_m+\pi F_S(u)=\pi F_T(u).
```

For the right side add the one equation $`u\cdot z=h_T(u)`$ on the old output $z$ of the lift, and project that output by $`\pi`$. Surjectivity onto $T$ supplies every required preimage. The inequality count is unchanged.

For the added summand, restrict the network to $`u+t\pi^\top v`$ for small positive $t$. At each node keep its value at $t=0$ and its slope on that ray. Affine gates apply their linear part to the slopes. A maximum takes the largest slope among **all** slots tied at the best base value. This is exact near zero for each fixed $v$. The inputs are affine there by induction, and the finitely many losing intercepts have strict gaps. The radius may depend on $v$. The retained set of slots depends only on $u$.

Applied to the finitely many vertex forms of $S$, the same rule identifies the output slope as $`h_{\pi F_S(u)}(v)`$. Thus the slope computation works on all real $v$. At each first maximum one fixed winning slot suffices for every $v$ by projected slope equality. Deeper gates still take the maximum over all winning slots. Every old node supplies one slope to all of its consumers. The retained slots only shrink, so the sum of pair counts cannot increase.

### Repair for paths that skip gates

The sentence about all paths in [line 57 of the pin](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.md#L57) fails for $`\max(\max(0,u_1),u_2)`$. The path from $`u_2`$ goes directly to the outer maximum. This is itself a support function, and one can take $`n=13,B=2,d=2`$ so that the finite hypothesis holds.

Give each vertex $z$ its old height $`h(z)`$, the maximum predecessor height plus one for a maximum, plus zero otherwise. The empty predecessor height is zero. Keep collapsed gates as affine identities so all surviving edges are old edges. Every surviving path ending at $z$ has at most

```math
\max(0,h(z)-1)
```

maxima. To see this, induct in topological order. At an affine node, including a collapsed gate, the bound follows by monotonicity from each predecessor. A retained maximum had a maximum ancestor, so $`h(z)\ge2`$. Every predecessor has old height at most $`h(z)-1`$, giving at most $`h(z)-2`$ maxima on arrival. Counting the current one proves the bound. This accounts for every skip wire, shorter path and constant source. The maximum depth decreases by at least one.

## Terminal lift and exact count

Repeat with the projected identity, choosing weights afresh. At most $d$ steps are needed, each with $`m\ge n-d\ell\ge1`$. At depth zero the network is affine. Its value at the origin is zero, so it is linear. Evaluating a support in opposite coordinate directions then forces its polytope to be a point. Undoing a translation gives a lift of $`C_j`$ with at most $b$ inequalities for some $`j\ge n-d\ell`$. This includes initial depth zero.

Here is my check of the empty row and unbounded case in [Kaibel and Weltge, Theorem 1 and Lemmas 1–2](https://arxiv.org/pdf/1307.3543v6#page=3). Their full matrix records singles on the diagonal and duplicates the off-diagonal pairs. This is linearly equivalent to the present coordinates.

Choose a feasible lift $`z_X`$ of each binary generator indexed by a subset $X$ of the $j$ positions. For a nonempty subset $A$, the valid row with coefficients one on singles in $A$, minus two on internal pairs and right side one has slack $`(1-|A\cap X|)^2`$. Average just the chosen lifts with $`|A\cap X|=1`$, a nonempty collection. Call this mean $`z_A^*`$.

If $Y$ is disjoint from $A$, some original lift inequality must be tight at $`z_A^*`$ and slack at $`z_Y`$. Otherwise $`z_A^*+t(z_A^*-z_Y)`$ remains feasible for small positive $t$. All equations and active inequalities stay equalities, and all other inequalities have strict margins. The output would violate the row. Since all individual slacks are nonnegative, equality at the mean forces equality at every chosen lift with a singleton intersection.

For each lift inequality take the rectangle of rows $A$ where the inequality is tight at $`z_A^*`$ and columns $X$ where it is slack at $`z_X`$. Include the empty row in every rectangle. Each column has a slack inequality. Indeed, maximize the first bit if the column's first bit is zero, or its complement otherwise. The same extrapolation from an opposite-bit lift gives a slack inequality. This argument uses $`j\ge1`$, works with unbounded auxiliary variables and costs no extra row in the lift.

These rectangles avoid singleton intersections and cover the $`3^j`$ disjoint pairs. For completeness, each contains at most $`2^j`$ disjoint pairs. In a collection of disjoint pairs whose cross intersections never have size one, delete the last bit and form sets $`D_0,D_1,D_2`$ according as that bit appeared nowhere, on the left or on the right. Both $`D_0\cup D_1`$ and $`D_0\cup D_2`$ retain the cross condition. The sets $`D_1,D_2`$ are disjoint, since a shared pair would have yielded a cross intersection consisting of the last bit alone. Thus the two union sizes sum to at least the original size. Induction from one pair at zero bits gives the claimed bound. Hence

```math
3^j\le b\,2^j,\qquad b\ge(3/2)^j\ge(3/2)^{n-d\ell}.
```

If $`d\ell\ge n`$, then already $`d\ge n/\ell`$. Otherwise $`d\ell\ge n-\log_{3/2}b`$. For polynomially bounded $B$ and $b$, this gives $`d=\Omega(n/\log n)`$ in both cases.

## Adverse cases

[The exact checks](controls.py) test the mechanisms separately.

* For $`n=16`$ compare every single and pair price to zero. Fixing discarded bits alone leaves all retained comparisons tied. A square on three retained bits with weights $`(1,2,3)`$ separates all 136 comparisons.
* For $`n=7,B=4`$ one bit remains after one step. For $`r=0,2,4,6`$ use the four slot differences $`-2(w-r)(w-r-1)`$. These use coefficients $`2,2r+1,2r(r+1)`$ on the retained single, its pair with the lowest register bit and that register single. Only weight eight escapes on the stated grid. This tests grid size for this construction.
* With $`n=24,B=8,d=2`$ take $`a=\max(0,p_0)`$, $`h=p_0-p_1`$, $`b'=\max(0,z,z)`$ for $`z=4p_{15}-p_{16}`$ and $`c=\max(2,-1)`$, indexing single prices from zero. The output $`a+\max(b'+c-2-a,h,h)`$ equals $`\max(0,z,h,h+p_0)`$. The first all-ones weight vector leaves the hidden segment tied but projects it to zero. Both projected slopes at the outer gate are needed for $`\max(0,h)`$. The second step selects either slope by swapping the first two weights. The script checks 125 first and 250 iterated ray evaluations with exact fractions and extends all 64 final words through both registers.
* For one remaining bit, the two inequalities $`x,s\ge0`$, the equation $`x+s=1`$ and one free real coordinate give a lift whose two rectangles cover the empty row as well.

## Verification and scope

All 15 file hashes in the default parent pin matched. The verdict concerns the correlation statement in `projected.md`. It excludes the mixed-instance transfer, unrelated claims in the pinned directory, finite boxes, approximate computation and later revisions.

The pinned [Projected.lean](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/Projected.lean) proves grid avoidance given nonzero polynomials of bounded degree and proves equality of projected winning slots given separation. [Buckets.lean](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/Buckets.lean) includes the disjoint-pair count. The [pinned checks](https://github.com/amcnamara/research-complexity/blob/d89cc794046f4455e8069670c14ac220c6a9e71b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.py) passed, including 160 comparison lists, carries and a collapsed auxiliary segment.

My Lean checks cover the following steps.

* [Walls.lean](Walls.lean) proves the degree, second-difference identity, nonvanishing and existence of common integer weights with the register sum bound for the symmetric matrix model above.
* [Rays.lean](Rays.lean) proves the local ray laws for arbitrary finite signed affine combinations and nonempty finite maxima. `firstRay` obtains a single winning slot valid for every retained direction from visible separation.
* [Heights.lean](Heights.lean) proves the height argument for arbitrary surviving paths given old height labels, retained edges and removal of all first maxima. It checks monotonicity of total comparison cost over fixed physical gates with shrinking arities.

The correspondence between coordinates and polynomials, the global network construction from these local laws, the face and lift operations, the use of the rectangle lemma and the asymptotic statement remain hand proofs. All five Lean files passed at trust zero. `reducedPath` uses `propext` and `Quot.sound`. The remaining printed declarations also use `Classical.choice`.

Replay from the checkout root with Python 3.14, Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` built in the sibling math workspace.

```sh
set -e -o pipefail
C=d89cc794046f4455e8069670c14ac220c6a9e71b
BASE=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets
git show "$C:$BASE/face-transfer/projected.py" | python3 -B -
python3 -B "$BASE/check-depth/controls.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Projected Buckets
  do
    git show "$C:$BASE/face-transfer/$file.lean" |
      "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
  for file in Heights Rays Walls
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$BASE/check-depth/$file.lean"
  done
)
```

## Comparison and open implication

[Kaibel and Weltge](https://doi.org/10.1007/s00454-014-9655-9) give the terminal ordinary lower bound. [Safran, Theorem 1.1 and Section 2](https://arxiv.org/pdf/2601.01417v1#page=5) uses a first-layer restriction preserving a smaller numerical maximum ([COLT 2026](https://proceedings.mlr.press/v336/safran26a.html)). Here a single normal must also retain a complete projected correlation face and restrict the other lift without extra inequalities. [Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) bound virtual extension complexity by four times network complexity in their model ([journal](https://doi.org/10.1137/25M180130X)). [Krishnan and Mossel, Theorem 1.1](https://arxiv.org/pdf/2606.18540v2#page=2) obtain a related depth scale for products with rationally independent outputs on binary inputs. The correlation argument uses exact behavior along real rays.

I searched the program records, cumulative history, semantic paper index and academic graph for correlation faces, Minkowski summands, extension complexity and ReLU depth. I checked citing and referenced works under preprint identifiers and available journal DOIs. The local sources include arXiv release 316 updated through 29 December 2026, the 10 November 2026 CS graph and July 2026 Crossref links to arXiv. The CS subset has abstracts from 2018 and citing papers from 2020. The journal DOI of Hertrich and Loho did not resolve locally, and some older reference lists were empty. Priority remains open.

For obligation `signed` the result constrains a network for the added summand paired with an arbitrary lift of the sum. To exclude unrestricted small pairs by this argument one would still need to obtain an appropriately shallow, polynomial-budget support network from a small formulation for $Q$, or find another operation with the same cost guarantee. Even the [size conversion of Kolman, Koreček and Tiwary, Corollary 1.4](https://arxiv.org/pdf/2612.21167v1#page=5) concerns binary polytopes and leaves the required depth uncontrolled. This review uses no such compilation premise.
