# Independent check of grouped payments on vertical crossings

**Confirmed for both hulls, including the full ambient price.** I reviewed [uw-cones-boundary](https://github.com/amcnamara/research-complexity/blob/b452b7108f4386a5ff5a793dfddce98aacde136e/programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/result.md) at `b452b7108f4386a5ff5a793dfddce98aacde136e`. All 21 pinned file hashes matched. This verdict covers [payments.md](https://github.com/amcnamara/research-complexity/blob/b452b7108f4386a5ff5a793dfddce98aacde136e/programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/payments.md) and the geometric and size inputs it needs. I use the [source convention](https://github.com/amcnamara/research-complexity/blob/b452b7108f4386a5ff5a793dfddce98aacde136e/programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/boundary.md) that $H$ is nonempty. An empty body would have no crossings or support certificate.

| Test | Result on the supplied lift |
|---|---|
| Arbitrary admissible $H$ with $b$ inequalities | A horizontal $Z$ of cost $`O(d^4)`$ suffices. The new cost is at most $`b+O(sd^4(b+d^4))`$. |
| Projected positive face of the full tagged sum | Total positive and negative cost is at most $`2^n+O(sd^4(k+d^4))`$. Only $2k$ of the old weight rows can change on the tested edges. |
| Multipliers of the full positive lift at one fixed sufficiently small $`\epsilon\gt0`$ | The selected vectors are scaled by $`\epsilon`$ from a valid choice in the restricted test. Scaling commutes with taking positive parts after grouping. |

In every row, for an unbounded common sequence of $d$ and an absolute $`\gamma\gt0`$, the signed hull and the hull after clipping each block sum at zero have

```math
\mathrm{xc}\ \ge\ 2^{\gamma d^2/\log d}.
```

Fix any integer $`s\ge1`$. The lift is fixed before the partition into blocks of at most $s$ physical inequalities. That partition stays fixed across the crossings. On **each** vertical crossing oriented up from a marked endpoint, select any subsegment of positive rise, any two feasible endpoint preimages and one optimal certificate used at both endpoints. These choices may vary across crossings. All claims are exact over the reals with free equations, affine output and possibly unbounded fibers.

**Exposure and adverse test.** I had reviewed the opening tagged transfer on `uw-check` and seen the opening questions and background on common additions. I had no prior exposure to this parent proof. Before reading it I targeted a sparse dual, arbitrarily short subsegments, blocks combining opposite signs, extra crossings that might enlarge the image, and freedoms in the ambient multipliers. The central issue is whether **one lift fixed before the partition** forces an expensive face even after **all** selected points are included.

## Which crossings can contribute?

Write $`e=b_\varnothing=(1,0)`$ and

```math
U=\{(0,w):w\cdot c(X)\lt 0\text{ for every nonempty } X\}.
```

Adding $Z$ preserves the marked cone condition directly. Fix a decomposition of a marked vertex of $H+Z$ into vertices of the summands. Every maximizing price for the sum vertex maximizes both components. Its $H$ component is marked and its closed cone therefore contains the sum vertex cone and lies in $N$.

Take a price exposing exactly a crossing parallel to $e$. It is in $N$ by the marked endpoint, and has height coefficient zero. Small changes to the tail preserve the edge since they preserve the endpoint tie and all other vertices have strict gaps. If any nonempty $X$ also tied at zero, a small change toward $c(X)$ would violate $N$. Thus the price is in $U$. For a horizontal sum of nonzero segments $`[0,g_j]`$, every segment must have strict sign here. A tie would supply a horizontal direction inside a vertical edge. Let $`\xi_j`$ equal one when $`g_j`$ wins and zero otherwise.

Conversely any strictly realized sign pattern on $U$ has an open patch there. Avoid the finitely many proper hyperplanes of ties between vertices of $H$ with different tails. The winning face then lies on a vertical line. A unique winner would persist when the height price is changed slightly in either direction. It would be marked on the negative side while its cone reaches outside $N$ on the positive side. Hence the face is a nontrivial segment. The strict horizontal winner translates it. Lowering the height price marks the lower endpoint, and raising it certifies that the upper endpoint is unmarked. This proves exact coverage without assuming simplicity, edge adjacency upstairs, or a prescribed choice on any larger tied face.

## What survives a change of dual or endpoints?

Use $J$ segments and $t$ rising copies per segment. Let $h$ be the old affine output height. Each variable ranges from zero to

```math
\ell_{jr}(h)=1/(t+1)+a_{jr}h,\qquad
a_{jr}\gt0\ (1\le r\le t),\qquad a_{j0}=-\sum_{r=1}^t a_{jr}.
```

After a common positive shrinkage, all lengths are strictly positive on the entire old image, even if the fibers are unbounded. For each $j$ they sum to one. Adding $`g_j\sum_r y_{jr}`$ therefore gives exactly the desired Minkowski addition. At a price exposing the crossing alone, **every** preimage anywhere on it has $`y_{jr}=\ell_{jr}(h)\xi_j`$, since otherwise a single interval could improve that price. The bit is fixed along the whole crossing.

Use the fixed measurement price with height and singleton coefficients $-1$ and pair coefficients $-2$. Write $`v_j=z_*\cdot g_j\ne0`$. In a tight certificate, varying only $`y_{jr}`$ over its positive length gives $`\lambda_{\rm upper}-\lambda_{\rm lower}=v_j`$. At a maximizer the slack on the opposite bound is strictly positive, so its multiplier must vanish. Thus the two multipliers are uniquely $`[v_j]_+,[-v_j]_+`$ in that order. This uses no basis choice. Such certificates exist by LP duality since the image is a polytope and the optimum is attained. On any tested subsegment the one paying bound contributes

```math
\frac{\ell_{jr}(h^+)-\ell_{jr}(h^-)}{h^+-h^-}
       \big([v_j]_+-v_j\xi_j\big)=a_{jr}f_j,
\qquad f_j=[v_j]_+-v_j\xi_j\ge0 .
```

The sum over all copies of a generator vanishes. Grouping all of them together would erase this information.

## One choice of slopes before all partitions

Suppose all old rows outside a fixed set of at most $B$ have zero differences on all tested edges. Use $B=b$ for general $H$. Set $`t=s(B+3J)`$. Discard every block meeting that fixed set or either bound of any compensator. At most $B+2J$ blocks are discarded. Each generator has $t$ rising rows with nonzero multiplier and touches at least $B+3J$ blocks with those rows. At least $J$ distinct clean blocks per generator remain. Select a different one for each generator.

Each retained block $D$ reads $`\sum_j M_{Dj} f_j`$, where $`M_{Dj}`$ sums the positive slopes of the paying rows for $j$ in $D$. All entries are nonnegative. Clipping leaves that combination unchanged. Here is my independent check of the simultaneous rank step in [Grouping.lean](Grouping.lean).

1. On the selected square submatrix substitute $`a_{jr}=x_{jr}^2`$. In each column set a single variable from its assigned block to one and the others to zero. The matrix evaluates to the identity, so its determinant polynomial is nonzero. These zero assignments are tests of polynomials only.
2. Take the product of the chosen determinants over **all** partitions and multiply by all variables. There are only finitely many partitions of the fixed physical rows up to names. Over the reals this nonzero polynomial has a nonvanishing evaluation. Its squared variables are all positive and work for every partition.
3. A further common factor $`\tau\gt0`$ multiplies each minor by $`\tau^J`$. Choose it small enough for the length condition. Only the choice of inverse depends on the partition.

Thus a fixed linear map recovers $f$ from either table of grouped payments for each partition. It ignores all discarded blocks, even when their signs vary. For $B=b$, the lift therefore costs $`b+2J(t+1)=b+O(sJ(b+J))`$ inequalities.

## An exact face of either payment hull

I checked the [graph input](https://github.com/amcnamara/research-complexity/blob/b452b7108f4386a5ff5a793dfddce98aacde136e/programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/endpoints.md) directly in payment coordinates. The external premise is [Göös, Jain and Watson, Theorem 1, v1, 24 April 2016, p. 3](https://arxiv.org/pdf/1604.07062v1#page=3) ([published version](https://doi.org/10.1137/16M109884X)). For graphs $G$ of unbounded order $m$, the independent set polytope needs at least $`2^{\alpha m/\log m}`$ facets in a polytope extension for some fixed $`\alpha\gt0`$. I checked the statement and size definition. The theorem itself remains an external published input.

Choose the least $d$ with $`\binom d2\ge m+2`$. For each doubleton $D$, put $`T_D=(0,-c(D))`$. Their pair coordinates witness independence. Any prescribed positive values $`l_D`$ are possible simultaneously on $U$. Set singles to $`-\eta`$ and pairs to $`2\eta-l_D`$ with $`0\lt2\eta\lt\min_D l_D`$. Label distinct vectors $`T_*,T_\circ,T_i`$ for the two special labels and the graph vertices, with values $`a,c_0,u_i`$. Use the horizontal segments ending at

```math
g_i=2T_i-T_*,\qquad g_{ij}=T_*-T_i-T_j-T_\circ\quad(ij\in E(G)).
```

Thus $`J=m+|E(G)|=O(d^4)`$, and $Z$ costs at most $2J$ by ordinary intervals. At $`z_*`$, each doubleton value is four, giving $`v_i=4`$ and $`v_{ij}=-8`$. Once the partition is fixed, read the bits affinely from the retained blocks as

```math
\xi_i=1-f_i/4,\qquad \xi_{ij}=f_{ij}/8.
```

The linear functional $`\sum_{ij\in E(G)} f_{ij}/8`$ is at most $`|E(G)|`$ on **every** selected point. At equality all edge bits are one. Both node bits at an edge cannot be one, since $`2u_i\gt a`$ and $`2u_j\gt a`$ contradict $`a\gt u_i+u_j+c_0`$. Conversely each independent set occurs at equality. Use $`a=8`$, $`c_0=1`$ and $`u_i=5`$ on the set and one elsewhere. Each edge score is at least one and all node signs are strict. The coverage argument supplies a crossing with exactly these bits, regardless of its chosen witness.

A convex combination at equality uses only points at equality with positive weight. Thus the face maps onto exactly the independent set polytope by the node readout. [Face.lean](Face.lean) proves this step from the cap, exclusion and coverage hypotheses. Merely containing one hard subset would leave the lower bound unjustified.

**Cost convention.** Taking this face by an equation and composing with its affine image adds no inequalities. For a lift with $q$ inequalities, map the equation space into the $q$ slack coordinates. Its affine image intersected with the nonnegative orthant is the exact feasible slack set. The output factors affinely through it, since any kernel direction would give an entire feasible line through a feasible point, killed by boundedness of the output. Restrict the sum of slacks by one large upper bound retaining a preimage of each output vertex. This gives a bounded extension with at most $q+1$ facets, using free equations for the output coordinates. For large $d$ one has $`d^2/4\le m\le d^2`$ by minimality. Consequently $`q\ge 2^{\alpha m/\log m}-1\ge 2^{\gamma d^2/\log d}`$ for, say, $`\gamma=\alpha/16`$ after dropping finitely many terms.

## Full tagged sum and ambient certificates

Let $`r=\lfloor\log_2 n\rfloor`$ and $`k=2^r`$. The sequence $`d=n-2r-1`$ tends to infinity and increases by at most one per step, so it attains the required large dimensions. Here is my check of the [earlier tagged projection, Section 2](https://github.com/amcnamara/research-complexity/blob/daed91481a9abedefc45f6af4e24ad3a5c002c0e/programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones/cones.md) and the [return to the full space](https://github.com/amcnamara/research-complexity/blob/b452b7108f4386a5ff5a793dfddce98aacde136e/programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/boundary.md#3-which-costs-survive).

Fix $k$ words $S$ and a pattern $`\beta`$ absent among their top $r+1$ bits. Let $C$ be the cube with that pattern. The price $u$ evaluates on a tagged word $F(x)$ as minus the top-bit distance to $`\beta`$ times the number of primes at which its residue is unused by $S$. The tags for products of bits and indicators make this linear. Two distinct words collide at fewer than $n$ of the primes by the product bound on their difference. Since $`k\le n`$, the $`n^2+1`$ primes separate any outsider from the list at some prime. Thus $u$ exposes exactly $`S\cup C`$.

Likewise each $`w\in S`$ has an indicator unique within $S$. Multiply it by a top-bit mismatch literal where $w$ differs from $`\beta`$. The resulting linear form $`L_w`$ vanishes on $C$ and singles out $w$ on $S$. Let $`A(x)`$ be the height-one base vector of the middle $d$ bits, with the constant supplied by the indicators for one prime. Then

```math
P F(x)=A(x)-\sum_{w\in S} L_w(F(x))A(w)
```

defines a linear projection with $`P(U_n^u)=K`$. The apex has exactly the list, and each base has $k$ low-bit completions on this face. As $`z_*\cdot b_X=-1-|X|^2`$, the perturbed price $`u+\epsilon P^\top z_*`$ selects exactly the list for all sufficiently small positive $`\epsilon`$ by finite vertex gaps.

Differences of face words lie in $`\ker u`$ and their images span the display, using the empty set, singletons and pairs against an apex word. Take a linear right inverse $L$ of $P$ into that kernel. Put $`Q=LZ`$ and $`R=U_n+Q`$. Use ordinary intervals for $Q$. For $R$ use all $`2^n`$ vertex weights and the split intervals in directions $`Lg_j`$, taking $h$ from the **old** output through $P$. Positivity of the lengths must hold even off the face. Their sums remain one, so this presents the whole sum. The first face equation restricts only the old weights, giving $`P(Q^u)=Z`$ and $`P(R^u)=K+Z`$. Only the apex of $K$ is marked and its cone is $N$.

At an exact exposing price in $U$, the old component lies on $`[0,e]`$. Its zero singles exclude every surviving base word with a nonempty middle set. Thus all old rows except the list and the zero-middle completions have **zero slack difference**, regardless of their multipliers. Use $`B=2k`$ in the grouping proof. The total cost, counting both sides, is

```math
2^n+2J(t+1)+2J=2^n+O(sd^4(k+d^4)).
```

For the full price, write $`h_R`$ for the support function. Finite vertex gaps again give

```math
h_R(u+\epsilon P^\top z_*)=h_R(u)+\epsilon h_{K+Z}(z_*).
```

Restrict any full support certificate to the first face equation. Its loss there equals $`\epsilon`$ times the projected loss at $`z_*`$. Dividing all multipliers by this common positive factor gives a valid restricted certificate, with the same two endpoint preimages and the same projected rise. This suffices in one direction. Each full selected hull is a positive scaling of a permitted restricted hull, including after clipping. No extension of arbitrary face certificates is required.

## What I tested

* I replayed the pinned `boundary.py`, `endpoints.py` and `payments.py`. These include 1,092 wall tests, 33,866 graph and label pairs, 720 subsegment checks and 9,496 small partitions. Equal slopes lose rank on 240 of those partitions, so the copy count alone cannot guarantee recovery.
* My [separate finite test](audit.py) uses all 2,048 tagged words at $`n=11`$, with $`k=8`$, $`d=4`$, a four-cycle and $`\epsilon=1/256`$. Heights through $P$ range from $-2$ to $1$. With $`s=3`$ and $`t=120`$, the 3,984 positive-side rows form 1,328 blocks. All 32 potentially varying old or compensating rows are grouped against rising rows of the same generator. Other blocks mix node and edge rows with off-face weights. I changed weight preimages between endpoints and varied restricted certificates by multiples of the face equation between samples. The 256 wall samples give 70 sign patterns and all seven independent sets on the face. Clipping changed the table in all 512 face and ambient tests. Both readouts still agreed exactly. This finite test uses specific slopes for one partition.
* I checked `Boundary.lean`, `Endpoints.lean` and `Payments.lean` from the pin and the two Lean files here. All 18 printed axiom reports used only `propext`, `Classical.choice` and `Quot.sound`. The new formal checks cover matching, simultaneous rank with arbitrary positive rescaling, and the exposed face image given its pointwise conditions. The convex geometry of the crossings, certificate interpretation, tagged construction, asymptotic accounting and application of the external theorem remain hand arguments.

From the repository root, replay the new checks with

```sh
set -eu
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-check-02
python3 -B "$d/audit.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Grouping Face; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
```

## Comparison and limit

[Edmonds, Theorem 1, p. 242](https://nistdigitalarchives.contentdm.oclc.org/digital/api/collection/p16009coll6/id/87846/download) relates matching and rank for distinct indeterminates. The block entries here are sums on disjoint sets of variables, and one evaluation must work across all partitions. [Angulo, Ahmed, Dey and Kaibel, Theorem 18](https://arxiv.org/pdf/1309.2545v2#page=9) concerns the cost of deleting vertices on a facet. The selection here keeps one payment per crossing at a fixed price. The [earlier deletion review](https://github.com/amcnamara/research-complexity/blob/b452b7108f4386a5ff5a793dfddce98aacde136e/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-check-05/review.md) deals with rank after deletion. Grouping before taking positive parts allows cancellations in surviving coordinates.

I compared the program and historical indexes, semantic results and academic citation records for the graph and forbidden-vertex papers under preprint and journal identifiers. Coverage included S2AG computer science (2026-11-10), Crossref (2026-07) and arXiv updates through 2026-12-29. The historical index flagged stale data, outgoing references were incomplete and the conference identifier was unresolved. Priority remains open.

For polynomially bounded $s$, the tagged lower bound exceeds every fixed polynomial in the supplied total cost and $d$ since $`n=d+O(\log d)`$. This rules out a general cheap representation of **these** payment hulls. An ordinary product lift for the same horizontal addition fixes its interval coordinates on the crossing and erases the added differences. The result gives no bound after optimizing the presentation, no bit complexity or stability guarantee, and no lower bound on the original winner problem. The next distinct test is whether a charge survives on projected directions alone after discarding the row and preimage data.
