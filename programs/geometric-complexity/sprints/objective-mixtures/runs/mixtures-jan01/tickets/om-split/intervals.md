# One linear-size space can supply all the opposed cuts

**SPLIT · adverse result for [the marked cut bound](cuts.md) at `79c4132cc10d976fa0da8ae0cf31d9fb11b946eb`.** There is one fixed negative polytope $`Q_0`$ with $`O(D)`$ inequalities in the direct mixture model. At exponentially many anchors with pairwise disjoint winning faces, its **negative table alone** forces the marked width products for every ordered pair. This holds after changing the lift or refactoring this table, including enlarging its admissible direction space. A single subspace of slack changes of dimension $`O(D)`$ suffices simultaneously. Thus even pairwise disjoint charges in opposite directions need not add over the pairs.

There is also a full-column use. Add $`Q_0`$ to **any given** physical mixture table. On both sides the same cuts can be witnessed by the new block alone for $`O(D)`$ extra inequalities per side. This preserves the input table's cost up to that additive term. It does not supply an inexpensive input table. The proof below uses only the stated mixtures with the all-zero target winner.

## Mask layout and polynomial lengths

Use the labels, sizes, code sets and padding in [the anchor definition](cuts.md#anchors-and-a-common-set-of-tests-between-each-pair). In particular $m$ is a multiple of eight, $`R=\lfloor m/32\rfloor`$, the $`H_g`$ have size $`m/2`$, and $`|H_h\setminus H_g|\ge m/8`$ for distinct indices. Use the following parameters for all sufficiently large $n$.

```math
 s=\lfloor R/2\rfloor,\qquad v=2s^2,\qquad p=\lfloor v/128\rfloor,\qquad
 a_0=2(m/2)^2,\qquad N=2m^2 .
```

Here $`v,p,N=\Theta(D)`$. Index $N$ consecutive integer nodes by $`b=(i,j,t)`$ in lexicographic order, with $`i,j\in[m]`$, $`t=0,1`$, and write $`z_b`$ for their indices starting at one. Let $P$ be a real polynomial of degree strictly less than $`a_0+p`$. Write $`x_b=P(z_b)`$. The body has coordinates and inequalities

```math
 \sum_b x_b=1,\qquad 0\le y_b\le x_b,\qquad
 q_{l_i^0 d_j^t}=y_b,\qquad q_{l_i^1 d_j^t}=x_b-y_b .                 \qquad (7)
```

Other moment coordinates vanish. These are linear equations in the coefficients of $P$, the $y$ and the output, with $`2N`$ inequalities. The image is compact, since the displayed nonnegative slots sum to one and the polynomial evaluations form a closed linear space. A constant polynomial of value $`1/N`$ is feasible. The slots are distinct unordered pair coordinates. A mask pays exactly the sum of the included slots as **minus** its price reading. For general mixtures the true support need not be zero. The negative table on every vertex has width at most $`2N`$ by the lift's fixed slacks and support duality, using the actual support. In particular no independence of interval lengths has been assumed.

At a main or side anchor $g$ of [the previous note](cuts.md), use strictly positive probabilities for every mask in that anchor simplex. Write

```math
                B_g=\{(i,j,t):i,j\in H_g,\ t=0,1\}.
```

All half-slots at $`B_g`$ have positive coefficients in the loss and all others have zero coefficients. The two halves of a single node can each be priced alone by taking a marker and just the corresponding two labels before padding. A side mask reads zero. The support is zero and the entire winning face is given by $`x_b=0`$ on $`B_g`$. To verify feasibility take

```math
                 P_g(z)=\prod_{b\in B_g}(z-z_b).
```

The roots come in consecutive pairs. Each paired factor is positive at every other integer node. Normalize by the sum of the evaluations. This gives strict positivity everywhere outside $`B_g`$, so the normalized face of polynomials has dimension $`p-1`$ by division by $`P_g`$. Indeed all polynomials vanishing there are $`P_g`$ times a polynomial of degree less than $p$, and the normalization is one nonzero equation. There is no common winner for distinct $g,h$ because their union of roots has size at least $`a_0+v`$. The zero polynomial violates normalization. In particular a strictly intermediate mixture of these two anchors has a strict support loss relative to averaging, even though either anchor alone has support zero.

## The marked tests see many endpoint choices

For $`g\ne h`$ choose $s$ indices in $`H_h\setminus H_g`$ and take the $v$ nodes $C$ with both first indices in this set. In the designated $`3R`$ labels use their $`4s`$ left and right labels, together with $`3R-4s`$ of the inert $`e_i`$ in $`F_h\setminus F_g`$. There are enough since $`m/8\ge4R`$. Choose the marker in $`P_h\setminus P_g`$. For each node in $C$ either half can be read in isolation by using its two labels and $`R-2`$ of the inert ones, plus the marker and padding. These are among the designated tests in (6).

For any $`\sigma\in\{0,1\}^{C}`$ move a sufficiently small positive distance from $g$ toward an average of the $v$ masks selecting one half each. Select the first half for zero and the second for one. The resulting mixture $`u_\sigma`$ has support zero. Its winning face keeps all of $`B_g`$ at zero and sets

```math
                          y_b=\sigma_b x_b\qquad(b\in C).
```

Every polynomial on the old winning face is still feasible by choosing endpoints. Hence on the direction space of the new face the readings $`(y_b)_{b\in C}`$ belong to

```math
 W_\sigma=\{\mathrm{diag}(\sigma)X f:f\in\mathbb R^p\},
 \qquad X_{bj}=P_g(z_b)z_b^{j-1},\quad 1\le j\le p .                  \qquad (8)
```

Any $p$ rows are independent by the polynomial root bound and $`P_g(z_b)\ne0`$ there. For $`|\sigma|\ge p`$ ones the rank on actual differences is exactly $`p-1`$, using the normalized polynomial face. The same rank is attained by the winning vertex differences since those vertices span that face.

## Why redesign of the negative factors does not remove the test

Use any finite factorization of all $`T_\lambda(q)`$ on all vertices of (7) and any admissible $L$ as in [the cut hypotheses](cuts.md#exact-hypotheses-and-width). Choose the anchors generically as there, after the representation and before choosing multiplier supports. There is no positive width premise here. Genericity is needed only for the support at $h$ to determine its designated readings. At $g$ and $`u_\sigma`$ the required tightness follows directly from (7). Let $`I_*`$ be the union of supports of **all** negative columns, and $`I_u`$ the union on winners at $u$.

For the difference span, the individual slot readings of a direction agree with differences in the corresponding physical coordinates. Here is why the linear constraints on those readings survive **any** admissible enlargement on $`L_{I_*}`$.

Take the list of all pure masks reading exactly one half-slot as above, including all isolated tests used at the anchors and endpoints. Every half-slot occurs. A pure row's evaluation by the negative multipliers on a column is precisely the slot, because its minimum is zero. Indeed one may set its endpoint without changing any lengths. Let $M$ list these measurements on the physical vertices, one row per mask with repeats allowed. Write $K$ for the space of weights on those rows with constant total measurement on the vertices.

* $K$ contains a strictly positive weight vector. Give each distinct slot total weight one, split equally among its occurrences. The sum is one on every vertex.
* Normalize any nonzero **nonnegative** member of $K$ to a probability distribution. Every column has zero deficit at that mixture. By nonnegativity the multiplier vanishes on $`I_*`$. Affinity on $L$ implies that the same weighted sum of the individual readings vanishes on $`L_{I_*}`$.
* The positive vector lets us shift any signed member of $K$ into the nonnegative orthant and subtract the shift. Thus all the individual readings of any $`w\in L_{I_*}`$ together lie in $`K^\perp`$, exactly the span of the column differences of $M$. This follows by taking the annihilator of those differences twice.

In particular repeated measurements agree and the sums of the two half readings form polynomial evaluations with total zero. For $`w\in L_{I_{u_\sigma}}`$, the readings on both halves of $`B_g`$ and on the selected halves of $C$ vanish. Every vertex winning there has zero entry at each such pure row, so its support is annihilated separately by each multiplier. Therefore the first-half readings on $C$ belong to (8) on the **whole** shortened space.

For the ordered pair, put $`E=E_{gh}`$ as in (4). The designated readings on $`L_{I_g}`$ factor through the projection to $E$ by [the generic-support argument](cuts.md#why-an-unmarked-direction-is-free-of-readings). This uses only the masks at $h$. Write $Y$ for the resulting linear map to the $v$ first-half readings on $C$. Then

```math
 U_\sigma=\pi_E(L_{I_{u_\sigma}}),\qquad
 Y(U_\sigma)\subseteq W_\sigma,\qquad
 \dim Y(U_\sigma)=p-1\quad\text{if }|\sigma|\ge p.                    \qquad (9)
```

For equality, the lower bound uses actual column differences. For the upper bound the physical difference constraint also imposes total zero on the normalized polynomial changes.

## A partition cannot localize this change

For any partition of $E$ into at most $`D^2+1`$ parts of size at most $`\lfloor v/32\rfloor`$, form for each part $J$ the space $T$ of outputs of $Y$ supported at the input in $J$. This has dimension at most $`v/32`$ and precedes the choice of endpoints.

For any such $T$, count the masks for which $`W_\sigma\cap T\ne0`$ by the [interval recording argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md#2-two-ways-of-avoiding-prescribed-spaces) at `a4ac09f91123b776256b82e65c977517b6daade1`, here **without** the coefficient vector among the measured outputs. Restrict the equations $`y_b=\sigma_b(Xf)_b`$ to $`(f,y)\in\mathbb R^p\times T`$. Record indices and bits for a basis of their rows, of size at most $`p+\dim T\le v/16`$. The record determines the kernel, so for each bad record fix a solution with $`y\ne0`$ in that kernel. For this nonzero $f$ at most $`p-1`$ evaluations vanish, leaving at most that many bits ambiguous. There are at most

```math
     2^{p-1}\sum_{i\le v/16}\binom vi 2^i
        \le 2^{p-1}16^{v/16}(9/8)^v\lt 2^{v/2}
```

bad masks per part. The last strict inequality uses $`(9/8)^5\lt2`$ and $`p\le v/128`$. The masks with fewer than $p$ ones also number less than $`2^{v/2}`$ by the same bound. Since $`v=\Theta(D)`$, a union bound gives one remaining choice. By (9), every one-part move in $`U_\sigma`$ then maps to zero, while the whole rank is $`p-1`$. Thus

```math
                         \kappa(U_\sigma,\mathcal B)\ge p-1 .
```

This forces $`|E|w_{gh}=\Omega(D^2)`$ by the tree pruning in [the marked test](cuts.md#rank-on-a-further-face) for $`|E|\le D^2`$. For larger $E$ the same conclusion follows for polynomial size by the same union bound. Even with unboundedly many finite marks, $`w(L_{I_g})`$ is positive. Otherwise this shortened space is a coordinate space. Restrict to the winning columns of $g$ and rows from a fixed small step toward mixtures of the isolated endpoint tests. On varying indices the individual coefficients are affine because their coordinate axes belong to the shortened space. At the uniform mixture of the tests a minimizing column has zero on every varying index with positive coefficient there. All remaining varying indices have identically zero coefficient by affinity and nonnegativity. The other indices are constant across these columns. Thus one column minimizes at all tests. This would force both halves zero throughout $C$ in addition to $`B_g`$, contradicting the root count. Hence the product with $`w(L_{I_g})`$ in (4) holds without a size cap.

The natural lift has only $`2N=O(D)`$ rows. It realizes all these tests with **one** space of changes of dimension at most $`N+a_0+p-1`$, the interval changes plus normalized polynomial changes. At $h$ take the elementary nonnegative coefficients given by the two inclusion probabilities per node. In this representation the marked sets consist exactly of both halves on $`B_h\setminus B_g`$. Each physical coordinate can recur for many pairs. The subspaces need not literally coincide. It is their ambient paid space that is shared.

## Keeping the entire positive table

For any supplied $Q$ and factors as in (1) of [the model](../../../../MODEL.md), use $`\widehat Q=Q+Q_0`$. Its lift costs at most $`\mathrm{xc}(Q)+2N`$ by taking a product. At every vertex of the sum keep the component vertices $`q,q_0`$ and concatenate the old positive column at $`(x,q)`$ with the $`2N`$ slacks at $`q_0`$. Concatenate the old multipliers with supporting multipliers of (7), using the elementary ones at the anchors. This gives exactly

```math
      S_{\widehat Q}(\lambda,x,q+q_0)=S_Q(\lambda,x,q)+T^0_\lambda(q_0)
```

throughout the mixture simplex. It works for all words and all vertices, with all ties and losses, even at mixtures having strict support subtraction. It adds at most $`2N`$ positive factors. The same concatenation works on the negative side.

Every vertex of a polytope sum has a unique component pair, since equality of a convex combination to a vertex forces every summand of that combination to agree. In detail, for two decompositions cross the components. Their two crossed sums average to the vertex, so both equal it, forcing agreement. A nonvertex component could also be split, contradicting extremality. At any tested mixture the winning face is the sum of the two winning faces. Every vertex of the control face occurs as a component of some vertex of that sum face. Indeed its relatively open set of strictly exposing functionals in the ambient dual avoids the finitely many tie hyperplanes of the other face at some point. This is a face-incidence fact, with no added prices in the tested table.

Consequently at each tested mixture the control block has exactly the same visible winning-coordinate set as before. The all-zero word suffices on the positive side. Take the direct sum of the old admissible space with the control slack space, which satisfies the affine and quadratic reading requirements. On the control leaves the shortened and projected spaces are unchanged. Restricting any tree to these leaves can only reduce its cut charges. Hence this block alone witnesses all opposed cut requirements on both sides. Incompatible control faces remain incompatible because any common winning vertex of the sum would have common winning components. For the lower-bound setting the original $Q$ is arbitrary. The fixed-body redesign statement above concerns $`T^0`$ itself. It does not require an optimal representation of a different body to contain this block.

Unlike the historical interval comparison, this uses no external virtual-complexity premise or change of target prices. It tests exactly the *cost inference* from the new opposed cuts. It gives no upper bound of counting order for $B$. To improve the unrestricted bound one still needs a reason that the same inequalities **cannot** be reused over many pairs while supplying the target-dependent losses, or a charge invariant under removal of this common addition.

## Verification

[Intervals.lean](Intervals.lean) checks signed span from the positive relation after rescaling repeated rows, positivity for a pair of consecutive roots and the bit ambiguity given the root count. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` or a subset. [Exact checks](intervals.py) on a small main-mask fixture with four indices, two disjoint halves, eight visible nodes and three free coefficients tested 86,016 target losses, 32 isolated half-slot masks, 1,536 normalized polynomial points and 438 full affine ranks. The side masks are omitted in this fixture. Another 770 integer inequalities test the two counting estimates. The general geometric and counting arguments are by hand. Independent verification and priority remain open.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-split
python3 -B "$T/intervals.py"
node graph/github_math.cjs "$T/intervals.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Intervals.lean"
)
```
