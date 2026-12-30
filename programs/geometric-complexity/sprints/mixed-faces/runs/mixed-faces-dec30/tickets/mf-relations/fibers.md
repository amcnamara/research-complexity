# Subcubic width forces large fibers above tied mixtures

**INTERSECT · arbitrary supports.** [Experiment](../../../../SPRINT.md) · [Relation model](relations.md) at `c291f0ada24169b6576a95f2fcfc0abb88b35727`. No random relabeling, numerical genericity, norm or bit bound is assumed here.

## Statement

Let $`p=m\ge128`$, $`d=m^2`$, and write the number $b$ of lift inequalities as $`b=\eta p d`$. Assume $`0\lt\eta\le 2^{-12}`$. Put

```math
          a=32\eta,\qquad \phi(a)=a\log_2(2e/a).
```

Under [test (2)](relations.md), fix the required section before all choices. With probability at least $`1-2^{-pm/8}`$ over independent uniform sides and words, the lifted winning points span an affine space of dimension at least

```math
              p(m+1)-1 + \frac{pm}{16\phi(a)}.                         \qquad (16)
```

The first term is the exact dimension downstairs. The additional directions already arise from affine dependencies of winning **outputs** whose lifts have nonzero slack combinations. They are independent and invisible to every mixed decoder at every test. At $`b\le Cpm^{3/2}`$ with fixed $C$, the excess is $`\Omega_C(pm^{3/2}/\log m)`$.

This has two consequences for any lift preserving the full prescribed faces.

* With the same probability, (16) holds **simultaneously for every selection of preimages of the winning atoms**, even one chosen after seeing the test. In particular it holds for the dimension of the full lifted winning face.
* At every relative interior point of each such projected face, its fiber in the lift has dimension at least the second term in (16). This remains true inside the convex hull of the chosen winning preimages.

Thus $`O(pm)`$ affine dimension for the lifted winners, even on a fraction greater than $`2^{-pm/8}`$ of tests with a fixed implied constant, forces $`\Omega(pm^2)`$ inequalities. The same necessity follows from $`O(pm)`$ fiber dimension at even one relative interior point for each test in that fraction. At balance this gives cubic order in $m$ under either restriction. The [separate product construction, `6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5` can take its label products and scaled coordinates uniquely on winners, and affinely on each winning face. The restriction does not follow from the experiment.

## A sparse representation of a cube image

Let a matrix on the $`2^m`$ binary words have row rank $r$ and each row be nonzero on at most a fraction $`a\le1/2`$ of words. Suppose a linear map of its columns is the restriction of an affine function whose linear part has rank $`\rho`$. Then

```math
                 \rho\le r\phi(a).                                      \qquad (17)
```

Keep a basis of rows and adjust the map. On a uniform word let $S$ be its nonzero coordinates in this basis. For each fixed $S$ the affine image lies in a subspace of dimension at most $`|S|`$. Its preimage has affine dimension at most $`m-\rho+|S|`$ if nonempty. Pivot coordinates therefore bound the probability of that support by $`2^{|S|-\rho}`$. With $`q(S)=a^{|S|}(1-a)^{r-|S|}`$ we have

```math
        1=\sum_S q(S)\ \ge\ \mathbb E[2^{\rho-|S|}q(S)] .
```

Take logarithms and apply concavity. Since $`\mathbb E|S|\le ar`$ and $`a\le1/2`$, this gives

```math
 \rho\le r\big(a-a\log_2 a-(1-a)\log_2(1-a)\big)\le r\phi(a)
```

by $`-(1-a)\ln(1-a)\le a`$. The row values can be arbitrary reals. The basis reduction uses the **actual numerical columns**.

## One step after any prefix

A prefix consists of fully specified choices at earlier labels. Delete all slots positive somewhere on those selected winning fibers. Retain one initial table of slack columns $`z(j,x,y)`$ throughout. A completion uses only undeleted slots in [the common decoder](relations.md).

When at least half the labels remain, some completion and one remaining label $j$ have the following property. In the available set of that completion the sum, over slots, of the averages $`h_i=(\alpha_i+\beta_i)/2`$ of the two projection densities at $j$ is at most $`\eta d`$. In fact, in a uniform completion write $`s_i`$ for the sum of these averages over the remaining labels before deleting any more slots. For each surviving prefix slot the expected available contribution is at most $`s_i e^{-s_i}\le 1/e`$. The total is at most $`b/e`$ and there are at least $`p/2`$ choices of label. Fix a witnessing completion and label using only the prefix information.

Use this completion's decoder. Put its available slots with $`h_i\gt16\eta`$ into a common space $H$ spanned by their decoding vectors. Its dimension is at most $`d/16`$. On all other available slots, both projection densities are at most $a$. Project the decoded values modulo $H$.

Now expose the **actual** side and word at $j$, independently of that auxiliary completion. For a left choice $x$, as a function of the free right word $y$, the completion's reading has linear part $`u y^\top`$, with $`u=x-q_j`$ or $`u=x`$, by (3). For a right choice the same description holds after transposition. In either case the fixed vector is uniform on a binary cube up to signs. Except with probability at most $`2^{-7m/8}`$, this linear part modulo $H$ has rank at least $`m/2`$. Indeed for every bad vector the slice of $H$ along that vector has dimension greater than $`m/2`$, also counting the zero vector as bad. Independent nonzero vectors give a direct sum of slices in $H$, so the bad vectors have span dimension at most $`m/8`$. Use pivot coordinates again.

In this good case, the remaining light slack rows on that whole fiber have rank at least $`m/(2\phi(a))`$ by (17). Write $`z_j(v)`$ for the **full** column on this fiber with free word $v$. Form the differences

```math
        z_j(v)-z_j(0)-\sum_{i=1}^m v_i\big(z_j(e_i)-z_j(0)\big).         \qquad (18)
```

All displayed outputs are affine in $v$, so these differences map to zero under **every** test decoder, padded by zeros on unavailable slots. On the light coordinates their rank is at least

```math
             \frac{m}{2\phi(a)}-m-1\ \ge\ \frac{m}{4\phi(a)}
```

by dropping at most the $`m+1`$ columns at zero and the units. Here $`a\le1/128`$ gives $`\phi(a)\lt1/8`$. Every earlier winning column is zero on these light coordinates. Hence the new differences supply at least this much additional dimension even modulo **all** earlier winning columns. This proves a conditional increment independent of the exposed side.

## Accumulation and geometry

Expose $`s=\lceil p/2\rceil`$ labels this way, recomputing the witness and the next label from the prefix only. The resulting complete test, filling in any remaining labels uniformly, is uniform since each unrevealed choice stays independent. For any specified subset of steps the probability all fail is at most $`2^{-7m/8}`$ raised to the size of the subset, by conditional expectation. The probability of at least $`s/2`$ failures is at most

```math
                         2^s 2^{-7ms/16}\le2^{-pm/8}.
```

Otherwise at least $`p/4`$ steps supply the independent directions in (18). Each is the image under the slack map's linear part of a difference of lifts with coefficients summing to zero, and that difference projects to zero. Their rank is a lower bound on the dimension in the kernel of the output map along the affine hull of the lifted winners. The projected winning face has dimension $`p(m+1)-1`$ since the selector weights and all scaled free singles identify the mixture coordinates. Rank-nullity gives (16).

Every relative interior point of a finite hull is a convex combination using every generating atom with strictly positive weight. For example, subtract a sufficiently small positive multiple of their barycenter and rescale inside the hull. Apply the same coefficients to the lifts. Small perturbations along any basis of the displayed kernel directions preserve nonnegative coefficients, the unit sum and the projected point. This proves the fiber claim.

For the extra quantifier in the full-face model, use one **maximal support** section to select all completions, deletions and decoder vectors. At each atom average feasible preimages witnessing positivity of each slack that can be positive there. If there are none take any preimage. There are at most $b$ witnesses per atom. Every other preimage has support contained in that chosen support. The [two perturbations](../mf-intersect/sampling.md) give a decoder valid as an affine identity of slacks on the **whole lift**, using only slots vanishing on its entire winning face. Accordingly the same completion's vectors work on any replacement columns. Earlier zero rows stay zero and every light support bound remains true. The good-step event concerns the fixed common space and the exposed word alone. All rank increments therefore hold on the same event for **every** replacement. This last argument specifically uses full face equality. For (2) alone we only assert the result on the section being tested.

## A second consequence for the actual numerical maps

For each label let $`K_j`$ span (18) over all left choices at that label, in the original $b$ coordinates. These are common null directions, regardless of which compatible decoders are chosen. At any label with available cost at most $`\eta d`$ in some test the one-step argument on a fresh left word gives

```math
                         \dim K_j\ge \frac{m}{8a\phi(a)}.              \qquad (19)
```

Indeed project $`K_j`$ to the fixed light coordinates and keep pivot coordinates injective on that projection. At any fixed left word the rank of the projected differences is at most the number of these pivots positive somewhere on its fiber. Each pivot is used with probability at most $a$. Their expected count must be at least $`m/(8\phi(a))`$ from the good event. At least $`(1-1/e)p`$ labels meet this cost condition in some single test by the same average as before.

At width $`b\le Cpm^{3/2}`$ each such label contributes $`\Omega_C(m^2/\log m)`$ common null directions. The sum of their dimensions exceeds the ambient dimension by a factor $`\Omega_C(\sqrt m/\log m)`$. More precisely, start with the zero space and add a label's $`K_j`$ whenever at least half the displayed lower bound would be new dimension. After $`O_C(\sqrt m\log m)`$ labels this procedure stops. Each remaining qualifying label then has at least half the lower bound **in common with the sum** of the selected spaces. No pairwise or all-label intersection is inferred.

The [finite example](finite.md) at `69ec06c0f1828221077c1da736858f02a319be4c` shows why the numerical criterion matters. The present argument applies without foreknowledge of any masks. It permits small width when both the lifted winning faces and the simultaneous null spaces are large enough.
