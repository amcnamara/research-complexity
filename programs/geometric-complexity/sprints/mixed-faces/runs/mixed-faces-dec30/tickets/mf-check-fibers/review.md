# Dimension inside every choice of winning preimages

**Confirmed for the full-face model.** This CHECK concerns [the bound (16) and its two geometric consequences](https://github.com/amcnamara/research-complexity/blob/e99c5c0e7f032c51412f8de35670a33bd8e1228f/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-relations/fibers.md) of `mf-relations` at `e99c5c0e7f032c51412f8de35670a33bd8e1228f` and the positive-fraction question. The [review record](../../results/mf-check-fibers.json) includes the exact assignment, test, exposure and pin. The verdict excludes the abstract single-section version, (19), generic repairs and the other results in the pinned directory.

**Stronger conclusion from the check.** For one fixed body and lift, draw just the words uniformly and independently. Except on a fraction at most $`2^{-pm/8}`$, **every** assignment of sides works. Even if the sides and then the preimages are chosen using all the words, both excesses in the question are at least $2h$. This includes all relative interior points at once.

I had checked the banks, stability, slots, paid cells, sharp sampling and motion questions in this session. I knew the support, rank and prefix methods and the danger of changing preimages. I froze the test before reading this proof. I tried to choose affine sections after seeing the test, including incompatible choices at atoms shared by two tests. My count encodes a bad word tuple by the positions of low ranks and short indices into lists determined by earlier choices. I sum ranks of the lift columns directly and move individual chords through the target fiber.

## Model and the base dimension

Take $`p=m\ge128`$. In the hull $P$ of binary triples $`(s,X,Y)`$ retain the singles, distinct selector pairs, selector times bank entries and cross-bank products only. Test a side and word $`(B_j,q_j)`$ at each label using the multilinear form of

```math
 \left(\sum_j s_j-1\right)^2+
 \sum_{j,c}s_j\big(q_{jc}+(1-2q_{jc})(B_j)_c\big).
```

Its minimum is zero. The winning atoms at label $j$ have $`s=e_j`$, fixed bank $`B_j=q_j`$ and free bank $`v\in\{0,1\}^m`$. A polytope $`K\supseteq P`$ must have exactly the same entire minimizing face $F$ for each test. Fix any real lift $Q$ of $K$ with affine projection $`\pi`$, free equations and $b$ inequalities. Allow unbounded fibers. Put

```math
 d=m^2,\quad 0\lt\eta=\frac b{pd}\le2^{-12},\quad a=32\eta,\quad
 \phi(a)=a\log_2(2\mathrm e/a),\quad h=\frac{pm}{16\phi(a)}.
```

At each label every output on its winners is affine in $v$. The selector and its products with the free bank recover $`(1,v)`$ there and vanish at every other label. Thus the homogeneous output rank is exactly $`p(m+1)`$. Write $`D_F=p(m+1)-1`$ for the affine dimension. Intersecting $F$ with $`s_j=1`$ recovers which bank is constant and its word. Hence distinct tests give distinct faces.

## A reading valid for conflicting choices

Write $`r_i`$ for the actual affine slacks on the solution space of the equations. At an atom with only selector $j$ active $`(j,x,y)`$ record row $i$ if **some** preimage has $`r_i\gt0`$. At each label let $`\alpha_{ij},\beta_{ij}`$ be the fractions of left and right words in the two projections of this set of pairs for row $i$. These records depend only on $Q$ and $`\pi`$.

For a test $t$ with sides $`C_j`$ and words $`w_j`$, let $`I(t)`$ be the rows never recorded at any winner. For each other row, pick one winning preimage witnessing positivity. Their average is feasible and optimal, with precisely $`I(t)`$ tight. If there are no such rows use any winning preimage.

Apply the [two-sided direction argument](https://github.com/amcnamara/research-complexity/blob/e88d46b42c17f94dfaf95b866ca3c144477e4e36/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-banks/review.md#one-simultaneous-reading-for-all-pairs) there. Consider the matrix of affine output readings

```math
 A_{ce}=X_cY_e-\sum_{j:C_j=X}w_{jc}s_jY_e-\sum_{j:C_j=Y}w_{je}s_jX_c .
```

Each product denotes its retained coordinate. The matrix vanishes on the winning atoms and thus on all of $F$. A direction in the equation space killing the tight linear parts allows small moves of both signs by finiteness. Optimality keeps both moves optimal. **Full face equality** makes the matrix vanish there. The linear part of the pullback therefore kills the common kernel and factors through the tight linear parts. Extend the factor linearly to all tight coordinates. At the average both sides vanish, giving fixed matrices $`M_i(t)`$ with

```math
 A(\pi u)=\sum_{i\in I(t)} M_i(t)r_i(u)
```

on the whole equation space. In particular the same identity works at every preimage of every losing atom. Fix one such representation per test. Minimizing the right value alone does not justify vanishing along the segment.

## A short list before exposing the next word

After any prefix of actual choices with at least $`p/2`$ labels remaining, temporarily complete it uniformly and independently. Call row $i$ heavy at $j$ if $`\max(\alpha_{ij},\beta_{ij})\gt a`$. If heavy at $l$ remaining labels, its chance of belonging to $`I(t)`$ is at most $`(1-a/2)^l`$, since one of the two sides hits its recorded set with probability above $a$. Thus its expected number of heavy incidences while available is at most $`l\exp(-al/2)\le2/(\mathrm e a)`$. Average over labels and completions. Some completion $t$ and remaining label $j$ have at most

```math
 \frac{4b}{\mathrm e ap}=\frac{d}{8\mathrm e}\lt\frac d{16}
```

heavy rows in $`I(t)`$ at $j$. Choose the pair deterministically from the prefix. Let $H$ span their matrices. The other available rows are light at $j$ and zero on all earlier winners for every choice of preimages.

Fix either actual side at $j$ and vary the actual fixed word $q$. On these atoms the auxiliary reading is $`(x-w_j)y^\top`$ or $`x(y-w_j)^\top`$. After transposing the reading and $H$ together if the actual side is right, the linear part in the free word is $`uv^\top`$, with $`u=q-w_j`$ for matching sides and $`u=q`$ otherwise. The translation is fixed within this side. Call the word bad if that linear map modulo $H$ has rank below $`m/2`$.

For each bad vector the space of $v$ with $`uv^\top\in H`$ has dimension greater than $`m/2`$. For independent nonzero vectors their matrix images in $H$ add directly, by applying a dual functional to isolate each vector. Thus the bad vectors span dimension at most $`\lfloor m/8\rfloor`$, including a possible zero. Independent coordinate restrictions on this span determine all the others, and each coordinate takes at most two values. This gives at most $`2^{\lfloor m/8\rfloor}`$ bad words per side. The list is fixed without any selected lifts.

## Rank for any later selection

On a word outside the bad list take **any** one lift for each of the $`2^m`$ free words. The matrix of light available slacks has a linear image equal to the reading modulo $H$, affine in $v$ of linear rank $`\rho\ge m/2`$. Each row is nonzero on at most an $a$ fraction, by the projection on the **free** bank. Retain a numerical row basis of size $r$. Expressing all rows in this basis preserves the reading.

For a uniform free word let $S$ be its support within the retained rows. Conditional on a particular support $T$, the image belongs to a fixed subspace of dimension at most $`|T|`$. Its inverse image under the affine reading map, if nonempty, is a flat of dimension at most $`m-\rho+|T|`$. Pivot coordinates give $`\Pr(S=T)\le 2^{|T|-\rho}`$. Also $`\mathbb E|S|\le ar`$. For $`0\lt t\lt1`$ convexity and the binomial expansion now give

```math
 t^{ar}\le \mathbb E\, t^{|S|}\le 2^{-\rho}\sum_T(2t)^{|T|}
 =2^{-\rho}(1+2t)^r.
```

Take $`t=a/2`$ and use $`\ln(1+a)\le a`$. We obtain $`\rho\le r\phi(a)`$, hence $`r\ge m/(2\phi(a))`$. No union bound over real preimages is involved.

Proceed for $`s=\lceil p/2\rceil`$ steps with the deterministic choice at each prefix. Before the last step there are still at least $`p/2`$ labels. Let $g$ be the number of good steps. Homogenize the chosen lifts by adjoining a constant coordinate. Process good labels in their reveal order. The linear maps giving their light slacks kill every earlier group, so each such group adds at least its observed rank to the span. Indeed the span already built lies in the kernel and the new image has that rank. Append every other label, using its selector and scaled free entries to add at least $`m+1`$ each. For the hull $G$ of the chosen points,

```math
 \dim G-D_F \ \ge\ g\left(\frac{m}{2\phi(a)}-m-1\right)
 \ \ge\ g\,\frac{3m}{8\phi(a)} .
```

Here and below dimensions of sets are affine. On $`0\lt a\le1/128`$ the function is increasing and $`\phi(1/128)=(8+\log_2\mathrm e)/128\lt1/12`$. Hence $`m+1\le3m/2\le m/(8\phi(a))`$. If $`g\ge p/3`$ the excess is at least $`pm/(8\phi(a))=2h`$.

## Counting exceptional word tuples

Suppose some side assignment gives $`g\lt p/3`$. Choose one such assignment for each exceptional tuple. It has $`f=s-g\gt p/6`$ failures. Record the sides in label order, the failure flags in reveal order, and the words in reveal order followed by the unexposed words in label order. Each failure costs only $`\lfloor m/8\rfloor`$ bits, its index in the sorted bad list. All other words cost $m$ bits each. Inductively the prefix already determines the next label and auxiliary test, hence the appropriate list for the recorded side. The flags determine the lengths. Thus every tuple can be recovered with no charge for the adaptive order.

For any fixed sides and flags the word part has length at most $`pm-7mp/48`$. Summing over at most $`2^{p+s}`$ schedules, the exceptional count is bounded by

```math
 2^{pm+p+s-7mp/48}\ \le\ 2^{7pm/8}
```

because $`p+s\le2p\le pm/64`$. Divide by $`2^{pm}`$. The estimate holds for uniform independent words alone and therefore for the assigned joint experiment.

## Directions inside the hull and the separate asymptotic question

Let $L$ denote the linear part of $`\pi`$ and write $`V(G)`$ for the span of differences. We have $`\pi(G)=F`$. For every $`z\in\mathrm{relint}(F)`$,

```math
 V(G\cap\pi^{-1}(z))=V(G)\cap\ker L .
```

Inclusion to the right follows by subtraction. Every vector in $`V(G)`$ is a positive multiple of a single difference $`x-y`$ in $G$. Reverse negative terms and combine by convexity, using equal points for zero. For a kernel direction $`\pi x=\pi y`$. Extend the segment from $`\pi x`$ through $z$ slightly inside $F$ to get $`z=t\pi x+(1-t)\pi u`$ for $`u\in G`$ and $`0\lt t\le1`$. Take $t=1$ if the points coincide. Mixing $x$ and $y$ separately with $u$ using these weights produces a difference $`t(x-y)`$ in the specified fiber. This proves equality. Rank-nullity gives dimension $`\dim G-D_F\ge2h`$ in the chosen hull and at least as much in the full fiber. Boundary fibers in a chosen hull can be singletons at winning atoms.

**Yes to the separate question.** Suppose that, uniformly for growing $`p=m`$, a fixed positive fraction of distinct faces each have some relative interior point with full fiber dimension at most $`Cpm`$, for fixed $`C\gt0`$. Eventually that fraction exceeds the exceptional probability. Face injectivity gives an overlap with the good event. In the small-width regime this implies $`\phi(32\eta)\ge1/(8C)`$, bounding $`\eta`$ away from zero since $`\phi(a)\to0`$ at zero. Larger widths already have $`\eta\gt2^{-12}`$. This proves $`b=\Omega(pm^2)`$. The same reasoning suffices if the small dimension holds inside just one selected hull per such face.

There is no assumption of existence throughout the parameter range. The projection onto the $`m^2`$ cross entries contains zero and every matrix unit. The common kernel of all slack linear parts on the equation space maps to zero because $K$ is bounded. Thus $`b\ge m^2`$, already excluding $`p\lt4096`$ under the width cap.

**Remaining decision for `faces`.** The full-face hypothesis gives no upper bound on arbitrary lift fibers, which can even be enlarged by free coordinates. One next test for a putative subcubic family is whether a constant-factor increase in inequalities permits a replacement with a selection of affine dimension $`O(pm)`$ on a positive fraction of faces. Removing lineality alone gives no such dimension estimate. The distinction between the full fiber and a selected hull matters even for the small examples below. The unrestricted cubic price and transfer to changing optimizers after cancellation remain open.

## Cross-check of the pinned route

The author's maximal section realizes every possible support by averaging finitely many witnesses separately at each atom. Its available rows are exactly $`I(t)`$. Vanishing on winning atoms suffices for the two-sided argument. This supplies identities on all preimages, even if a lifted optimal point over a mixture uses additional slack coordinates. To obtain the author's more restrictive representation using only rows tight on the entire lifted optimal face, take the average over witnesses of positivity anywhere on that face. Every retained row is still in $`I(t)`$. The fixed list event thus survives changing the chosen points.

I checked the original constants too. With the mean of the two projection densities at each label, the sum $x$ over remaining labels charges at most $`x\exp(-x)\le1/\mathrm e`$ in expectation per row. Division by the remaining count gives a witness of cost at most $`2\eta d/\mathrm e\le\eta d`$. Threshold $`16\eta`$ leaves at most $`d/16`$ heavy rows and bounds each light density by $`32\eta`$. In (17) the support cap applies to a numerical basis. The author's product law sums to one, and the log step uses $`a\le1/2`$ in the correct direction. Subtracting the affine interpolants in (18) loses at most $`m+1`$ ranks, leaving $`m/(4\phi(a))`$ or more on fresh coordinates. The conditional failure cap holds at every prefix, so the author's tail $`2^{s-7ms/16}\le2^{-pm/8}`$ and $`p/4`$ successful steps suffice for $h$. Positive coefficients on all generators permit the stated two-sided perturbations at any relative interior point.

## Verification scope

Strict Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound` for the declarations below.

* [Lists.lean](Lists.lean) proves `badList` from the dimension budget, coordinate alternatives and quotient ranks. It includes the pivot count and direct-sum argument.
* [Codes.lean](Codes.lean) proves `exceptionCount` with up to $`2p`$ bits for the sides and flags, given the list index bounds, recovery from equal prefixes and the failure count. It rounds the final exponent down.
* [Rows.lean](Rows.lean) proves `triangular` for ordered subspaces and maps zero on preceding groups, and `directions` for a nonempty convex set with the segment extension condition. One may pad the maps with zero coordinates for a common codomain.
* The pinned [Fibers.lean](https://github.com/amcnamara/research-complexity/blob/e99c5c0e7f032c51412f8de35670a33bd8e1228f/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-relations/Fibers.lean) replayed successfully (`sparse` and `missed`). The former assumes the support cap and mean. The latter concerns another estimate. The pinned `replay.py` passed, including five examples of the residual rank in (18).

The geometric instantiation, averaging, generating function estimate, application of the coding lemma and asymptotic argument are by hand. There is no end-to-end formalization.

[stress.py](stress.py) enumerates 256 tests for two labels with three bits per bank. Duplicate every atom in a simplex extension and add a free line. At each label choose a different copy depending on the fixed bank. All 128 one-selector atoms receive conflicting choices across tests. Exact positive perturbations in the chosen hull give eight independent directions above a nonuniform interior mixture on each face. In the control $P$ times a free space an affine selection gives zero. These examples are outside the small-width regime. The script also checks signed sparse matrices, both orientations of a nine-bit quotient with a non-coordinate exceptional line, all 4096 records of a small adaptive experiment and integer bounds for $`128\le p=m\le4096`$.

Replay from the root with the sibling Mathlib build. The last two commands read the author files at the pin.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-fibers
src=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-relations
rev=e99c5c0e7f032c51412f8de35670a33bd8e1228f
python3 -B "$d/stress.py"
check_lean() (
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$@"
)
for file in Lists Codes Rows
do
  check_lean "../$d/$file.lean" || exit 1
done
git show "$rev:$src/Fibers.lean" | check_lean --stdin
git show "$rev:$src/replay.py" | python3 -B -
```

## Comparison and priority

[Grande, Padrol and Sanyal, v2, Lemma 2.1 and Corollary 2.2](https://arxiv.org/pdf/1601.02416v2#page=4) charge the codimension of a face in a lower bound on extension size. [Pashkovich and Weltge, v1, Theorems 2.2 and 3.1](https://arxiv.org/pdf/1404.2752v1#page=4) force vertices projecting to nonvertices for minimum extensions of certain heptagons and products. Here the excess already occurs in the convex hull of any selected preimages of the specified winners. No hidden vertex is asserted.

[Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) compare sandwich complexity with nonnegative rank. Containment between the binary hull and the test halfspaces alone would permit extra minimizers. [Rothvoß, v1, Theorems 3–4](https://arxiv.org/pdf/1105.0036v1#page=6) encodes binary hulls using small formulations. Here the lift is fixed and we encode only exceptional test words. None of the external results is a premise.

I searched the program and historical indexes for fiber dimension and sparse rank, and used academic, semantic and external searches for dimension, auxiliary variables, faces and hidden vertices in extensions. I sampled references and citations under the linked arXiv identifiers and the respective publication DOIs `10.1007/s00454-017-9925-4`, `10.1016/j.orl.2015.01.004`, `10.1287/moor.2014.0694` and `10.1007/s10107-012-0574-3`. Coverage included arXiv through 29 December 2026, the 10 November 2026 S2AG CS snapshot with citing years from 2020, July 2026 Crossref links and selected 30 December updates. Several reference lists were empty. Journal differences and recent citations remain incompletely covered. **Priority is open.**
