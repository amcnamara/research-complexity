# One containing region suffices at every vertex

**Confirmed for the assigned implication, with a correction to one displayed identity.** I checked [KERNEL, equation (1) and the inheritance convention](https://github.com/amcnamara/research-complexity/blob/0e31204e9d32d161028aa29e6b99758e558603cc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-boundary/center.md) at `0e31204e9d32d161028aa29e6b99758e558603cc`. The sole pinned file was `center.md`. Its hash matched. The external input is the comparison property of [Black, Hertrich, Kober, Loho and Stargalla, Hexagon v1, 4 December 2026](https://hexagonmath.org/2612.00451v1), used below for the zero function. This is a review under [slack](../../../../../../OBLIGATIONS.md).

For the [fixed common-zero readings](../../../../MODEL.md) with $`r=\lfloor n/12\rfloor\ge3`$ and $`k=3r`$, take all mixtures and all words. There is one auxiliary polytope $L$ per size and a polynomial $p$ independent of the input. Given any nonempty real polytope $Q$ of lift cost $a$ and a nonnegative factorization of $`G_\lambda(x)+T^Q_\lambda(q)`$ of width $b$ on all words and old vertices, put $`R=Q+L`$. Then

```math
 \mathrm{xc}(L)\le p(n),\qquad \mathrm{xc}(R)\le a+p(n),\qquad
 \mathrm{rank}_+\!\left[(c_{vi}(\lambda)+M T^R_\lambda(v))_{\lambda,(v,i)}\right]
 \le b+p(n).
```

Each full winning region gets one basis of $`d=\mathrm{rank}(G)`$ nonnegative word rows. The $`c_{vi}`$ extend its coordinates affinely. Every vertex inherits such a basis from **one** full region containing its entire winning set. Empty sets allow a free choice. One $`M\ge0`$ works simultaneously. In fact the proof chooses it before $Q$. The statement is existential in the choice of containing region. The adverse test below shows why the choice matters.

## The correction and the review test

At [lines 24–25](https://github.com/amcnamara/research-complexity/blob/0e31204e9d32d161028aa29e6b99758e558603cc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-boundary/center.md#L24-L25) of the pin the final factor has the wrong sign on the unit term. For $`s=1,t=0,j=0`$ the product shown gives one and direct substitution gives zero. With $`j=\sum_{i\in A}v_i`$ the identity is

```math
 -u_A(p(x))=t(1-s)+(s-t)j+\binom j2
           =\frac{(j+s-t)(j+s-t-1)}2 .
```

The two factors are consecutive integers, and the zero word has zero loss. The subsequent pair formula agrees with direct substitution. No later step of this implication needs the erroneous product.

Before reading this revision I froze a test for extra copies of the supplied factors at crossing walls, including a boundary vertex with different possible containing cells, invisible tags, a strict loser and changes in the scale of $Q$ alone. Prior exposure included the reviews of mixed cuts, prices, signed rank, bounded patterns, binary arrays, simultaneous ranks, conditional regional redesign, local rank and the shifted coefficient obstruction. I knew the comparison construction, face arguments and shift convention and had seen related snippets and filenames. I independently tested how one old label can change at a tie and how to pay a coefficient by moving a single auxiliary point.

## Why inheritance works and what it costs

Write $w$ for the vector of pair frequencies. All physical readings are linear in $w$ on the mixture simplex because the total of the pairs and each incident sum give the mass and singles up to fixed factors. Work in pair reading coordinates for $L$. Write $`g_x(w)=G_\lambda(x)`$ on actual mixtures, and extend linearly. The construction checked below supplies the following facts for each vertex $l$ of $L$.

* Its strict winning region has interior relative to the simplex. The auxiliary readings of distinct vertices differ.
* There is one basis of nonnegative word rows for this label. Its first coordinate is $`c_0(w)=\alpha_l g_{z_l}(w)`$ for a word $`z_l`$ and $`\alpha_l\gt0`$. Each other coordinate $`c_i(w)=w^\top a_{li}`$ is nonnegative on the **entire** normal cone $`N_l`$ of $l$ in pair space.

### Keeping the same auxiliary winner

Every vertex $v$ of $R$ decomposes as $`q+l`$ with both summands vertices. A linear functional exposing the sum uniquely must expose both summands uniquely. For every mixture,

```math
 T^R_\lambda(v)=T^Q_\lambda(q)+T^L_\lambda(l),\qquad
 K^R_v=K^Q_q\cap K^L_l .
```

The analogous identity holds for any point and decomposition. In any full region there is just one auxiliary winner throughout its interior, since equality of two readings on a full set forces equality on the pair space by spanning. This also accounts for regions defined by nonvertices, by decomposing them into vertices. Give every such region the basis of its auxiliary winner.

Here is a direct perturbation argument for the smaller regions. Fix $`v=q+l`$. Take an interior mixture $y$ strictly exposing $l$ which avoids all equalities of distinct old reading functions. Finitely many proper affine hyperplanes cannot exhaust the available open set. Ignore duplicate old functions in making this choice. If $`K^R_v`$ is empty, the full region at $y$ suffices.

Otherwise take $x$ in the relative interior of $`K^R_v`$. Among the old vertices winning at $x$, take $`q'`$ with highest reading at $y$. On the segment from $x$ toward $y$, for all sufficiently small positive steps, $l$ wins strictly, the old nonwinners at $x$ remain behind, and $`q'`$ beats every other distinct old reading. At such a step the exposed face of the sum is the old exposed face translated by $l$, so $`q'+l`$ is a vertex. The strict inequalities between distinct readings persist on a neighborhood, giving a full winning region even when the old physical winner is nonunique. Its closed region contains $x$. The affine difference of the readings of $q$ and $`q'`$ is nonnegative on $`K^R_v`$ and zero at $x$. If positive anywhere there, continuing the segment from that point just past $x$ within the set gives a negative value. Hence the entire set lies in the full region just chosen. In particular the auxiliary winner is still $l$.

### Paying by one nearby point

Take any finite halfspace description of $L$ in pair space, writing equations as opposite inequalities for this argument only. For a constraint $`h^\top l\le b_h`$ active at $l$, its normal lies in $`N_l`$, so $`h^\top a_{li}\ge0`$. Inactive constraints have strictly positive slack. A single sufficiently large $`M\gt0`$, also at least every $`\alpha_l`$, therefore gives

```math
 l_i=l-a_{li}/M\in L\qquad\text{for every }l,\ i\ge1.
```

Indeed the new slack is $`b_h-h^\top l+h^\top a_{li}/M`$. Take the maximum required bound over the finite list of constraints, vertices and coordinates. Equations stay exact. This description is only an existence argument for the step size. None of its inequalities is added to the lift.

With $`u=T^Q_\lambda(q)`$ and $`t(l')=T^L_\lambda(l')`$, and using the actual old vertex $q$ even when $`q'\ne q`$, the required identities are

```math
 \begin{aligned}
 c_0+M(u+t(l))&=\alpha_l(G_\lambda(z_l)+u)+(M-\alpha_l)u+Mt(l),\\[0pt]
 c_i+M(u+t(l))&=Mu+Mt(l_i)\qquad(i\ge1).
 \end{aligned}
```

The old zero word pays $u$. Both old columns use the same $b$ row functions. The pin's comparison representation gives the same payment by writing a moved point as a convex combination. This step requires positivity on the entire normal cone. Checking only actual winning mixtures would leave the active-normal test unjustified.

To pay all auxiliary deficits, fix one preimage in a lift for each needed point. For each mixture the maximum over the lift is finite and attained, since the image is $L$. Linear programming duality gives one nonnegative vector of inequality multipliers, common to all points for this row. Its pairing with their fixed lift slacks equals the actual deficits. Equation multipliers contribute no slack. This remains valid with unbounded fibers. Concatenating the two row families once pays all columns, including losers. A product lift with addition as image gives the claimed lift cost.

## Checking the fixed auxiliary body

### Pair space and the external input

If edge weights sum to zero on every mask, exchanging any two labels shows that their incident weight differences sum to zero on every $`(r-1)`$-subset of the other labels. Exchanging one more label makes all those differences equal, hence zero. All edge weights are then equal and vanish. Thus the masks span the pair space. Their convex hull $P$ has affine hull $`\sum w_i=\binom r2`$. The uniform mixture projects to a positive multiple of $`e=(1,\ldots,1)`$ in its relative interior.

Index pairs by $i$ or by their two labels. Put $`\ell=r(r-1)`$. By the corrected loss and the incident counts,

```math
 g_x(w)=b_x^\top w/\ell,\qquad
 b_{x,ij}=2t(1-s)+r(s-t)(v_i+v_j)+\ell v_i v_j .
```

Pair words in mode $`(0,0)`$ give all coordinates. Thus $`g:w\mapsto(g_x(w))_x`$ is injective and $`d=\binom k2`$. A full cell has the same ordinary rank by affinity on the mixture simplex. For every nonzero form, $`B_x=b_x^\top e\gt0`$, by the positive weights of all masks at the uniform mixture. We have $`\|b_x\|_1\le n^4`$ by counting pairs and bounding each entry by $`r^2+r+2`$.

I used the external preprint [V4](../../../../../../LITERATURE.md#virtual-formulations) in the form recorded in the [earlier local check](https://github.com/amcnamara/research-complexity/blob/9f1847f9ed55d239d322a771bdcab9d1b8062e2c/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/review.md#exact-geometric-input-and-cost). I checked the relevant statements in the original version. [Lemma 4.3 and (5)](https://hexagonmath.org/pdf/2612.00451v1#page=10) give the finite contracting residuals. [Lemma 8.1, proof](https://hexagonmath.org/pdf/2612.00451v1#page=19) identifies the intermediate residuals of a successful copy. [Lemma 8.3](https://hexagonmath.org/pdf/2612.00451v1#page=20) guarantees such a copy at each input. [Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=21) supplies polynomial size with homogeneous signals. Here the prescribed function is identically zero, so it meets the coefficient and evaluation hypotheses. The intermediate signals must be retained. The final zero output alone would give no subdivision. I use these results as external input and make no claim of an independent proof of the preprint.

More precisely take the size index $`N=12n^2`$, $`d_N=\binom{3n^2}2`$, and the least power of two $`U_N\ge(N+2)^2`$. The preprint's norm bound and reciprocal contraction factor become

```math
 H_0=2d_N U_N\ge2n^8,\qquad C=2(8H_0+1).
```

At each nonzero argument of interest some label supplies a length $s$, positive integers $`q_i`$, integer vectors $`v_i`$ (now directions, distinct from word bits) and retained signals satisfying

```math
 R_0=I_0 y,\quad a_i=\|R_{i-1}\|_\infty,\quad
 R_i=q_iR_{i-1}-a_i v_i,\quad R_s=0,\quad C a_{i+1}\lt a_i\quad(1\le i\le s).
```

Here $`m=d-1`$, $`I_0`$ appends zeros to $m$ coordinates up to $`d_N`$, and $`a_{s+1}=0`$. The discrete labels include bounded-length data and are finite at fixed size.

The comparison body $H$ of cost $`p_0(N)`$ also retains the positive parts of $`Ca_{i+1}-a_i`$ at every round. To check the lift accounting, split each signal into a difference of two convex homogeneous parts, exchanging parts on a negative multiplier. A maximum of two differences is the maximum of the two cross sums less the sum of the negative parts. Sum the convex maximum outputs, including the added comparisons, in the support function. Two lower bounds per such output suffice, since after substitution the bounds are nondecreasing in earlier outputs. The least simultaneous values attain the sum. Duality gives a lift for a support polytope with two nonnegative multipliers per maximum and free equations. The image is bounded since support is finite in all directions. This is polynomial in the indicated size. Where a single point supports throughout a convex cone, every convex summand has zero gap on every segment. Homogeneity then gives linear restrictions of all retained signals, including the norms and positive parts.

### Centering and the dimension after padding

For each index $j$, let $`A_j w=(w_i-w_j)_{i\ne j}`$, and let $`E_j`$ insert zero in position $j$. Use the pin's body in pair reading coordinates,

```math
 L=\mathrm{conv}\{-e_j:1\le j\le d\}+\sum_{j=1}^d (I_0 A_j)^\top H .
```

Negate its entries in the physical label-pair slots, setting all other slots to zero. This embedding gives precisely the intended pair readings. One simplex lift and $d$ comparison lifts cost at most $`d+d p_0(12n^2)`$. For instance take $`p(n)=n^2(1+p_0(12n^2))`$ using a nonnegative polynomial majorant for $`p_0`$. None of these choices uses $Q$.

All points of $L$ have the same reading at $e$. A vector strictly exposing any vertex $l$ stays strictly exposing after centering by its mean. Add a sufficiently small positive multiple of the centered vector to the uniform price. The result is in the relative interior of $P$ and still strictly exposes $l$. The inverse image of a nonempty relatively open subset under the mixture projection has full relative dimension. This establishes the strict-winner property used above.

Fix a decomposition of $l$. Each summand must win everywhere on its normal cone $`N_l`$ since nonnegative summand deficits add to zero. Its simplex part chooses one fixed least coordinate $j$. Consequently $`Y=A_j N_l`$ is nonnegative and has dimension $m$ by surjectivity and full dimension of a vertex normal cone. A fixed preimage in $H$ of the corresponding summand point wins on $`I_0Y`$, even on ties. The other summands need no such sign test.

One label of the external input holds on a linearly spanning subset of the interior of $Y$. Otherwise finitely many proper linear subspaces would cover an open set. Its residual identities extend by linearity to the entire closed cone. Its contractions hold weakly there because the corresponding retained positive parts vanish on the spanning set. Strict contraction is needed only at one successful witness $`y^0`$ from this set.

At this witness a zero residual coordinate stays zero. Indeed the next integer direction at that coordinate has magnitude strictly below one. In particular all padding stays zero. A coordinate attaining the current absolute maximum is eliminated, since the next integer direction there differs from $`\pm q_i`$ by less than one. The same estimate gives $`\|v_i\|_\infty\le q_i`$. Hence $`s\le m`$. Dropping the padding, set $`P_i=\prod_{j\le i}q_j`$, $`P_0=1`$ and $`Z_0=0`$. The residual equations give

```math
 Z_i=v_i+Cq_iZ_{i-1},\qquad
 y=\sum_{i=1}^s\frac{a_i}{P_i}v_i
   =\sum_{i=1}^s\frac{a_i-Ca_{i+1}}{P_i}Z_i \quad(y\in Y).
```

The last equality follows by substitution and cancellation using $`P_i=q_i P_{i-1}`$. The last coefficients are nonnegative. Since $Y$ spans, $`s=m`$ and the $`Z_i`$ form a basis.

### The word rays and their signs

Take an integral linear form $f$ on the unpadded space with $`\|f\|_1\le H_0`$ and $`f(y^0)\ge0`$. At the first nonzero $`f(v_i)`$, the preceding residual evaluates to $`P_{i-1}f(y^0)\ge0`$. A negative integer value would give $`f(R_i)\ge a_i`$, contradicting $`|f(R_i)|\le H_0a_{i+1}\lt a_i`$. Thus $`f(Z_i)\ge1`$ at this first index. At each subsequent index the recurrence gives at least $`(C-H_0)q_i\ge1`$. In the absence of a first index all values are zero.

Obtain an actual price $`w^0`$ by perturbing the uniform price in the centered direction of $`E_j y^0`$. Choose a nonzero word form $`g_z`$ minimizing $`g_z(w^0)/g_z(e)`$ among the finite nonzero forms. For each other nonzero form consider

```math
 f_x=(B_z b_x-B_x b_z)^\top E_j .
```

The difference before restriction annihilates $e$. The minimum ratio implies $`f_x(y^0)\ge0`$. Its integer norm is at most $`2n^8\le H_0`$. The preceding sign argument applies to all these tests. Now define

```math
 c_0(w)=g_z(w)/g_z(e),\qquad
 u_i=E_j Z_i-c_0(E_j Z_i)e,\qquad
 A_jw=\sum_i c_i(w) Z_i .
```

Then $`g_x(u_i)=f_x(Z_i)/(\ell B_z)\ge0`$, and identically zero forms vanish. The distinguished form vanishes on each $`u_i`$. Since $`A_j u_i=Z_i`$, $`A_je=0`$ and $`c_0(e)=1`$, the decomposition $`w=c_0(w)e+\sum_i c_i(w)u_i`$ holds on the full pair space. This gives independent nonnegative word rows $`g(e),g(u_i)`$. Coordinate zero is nonnegative on every actual mixture. The others are nonnegative on $`N_l`$ by the expansion of $Y$. Their linear formulas give the unique affine extensions from any full region carrying label $l$. These are precisely the facts needed in the payment argument. The larger cones only certify signs of linear forms. Every required table row still comes from an actual mixture.

## Independent adverse example

[adjacent.py](adjacent.py) tests two adjacent full chambers and their losing extensions. It uses the actual $`n=36,r=3,k=9,d=36`$ readings. This example isolates the inheritance step. It makes no assertion about bases on the other chambers of the example.

Number labels from zero. Take $e$ and the pair vectors $`P_1,\ldots,P_{35}`$ of the following triples, in the indicated order.

* Take $`\{i,j,8\}`$ for $`0\le i\lt j\lt8`$ except the choice $`(i,j)=(0,1)`$, in lexicographic pair order.
* Append $`\{2,3,i\}`$ for $`i=0,1,4,5,6,7`$, then $`\{2,4,5\},\{3,4,5\}`$.

For the coordinates $`w=c_0 e+\sum_i c_i P_i`$, the marker gives $`c_0=w_{01}`$. The code checks the coordinate inverse on all 36 vectors. Let $`h=c_8-c_9`$ and take 36 segments with readings from zero to $`-f_i/(i+1)`$ for $`(f_1,\ldots,f_{36})=(c_1,\ldots,c_{35},h)`$ in order. The two vertices use the zero endpoints of the first 35 segments and respectively the zero and opposite endpoint of the last. Their cells have $`c_i\ge0`$ for $`i\ge1`$ with $`h\ge0`$ or $`h\le0`$. Replace the two coordinates $`c_8,c_9`$ in these cells respectively by

```math
 \begin{array}{c|c|c}
 \text{chamber}&\text{coordinates}&\text{rays}\\[0pt]
 h\ge0&(h,c_9)&(P_8,P_8+P_9)\\[0pt]
 h\le0&(-h,c_8)&(P_9,P_8+P_9).
 \end{array}
```

These are different bases with nonnegative word values. For $`a_0=(c_1+c_2)/2`$ take the following twelve old scores multiplied by $`\sigma\gt0`$,

```math
 c_1,\ldots,c_7,\quad c_1,\quad a_0,\quad a_0-h,\quad a_0-2h,\quad a_0-1 .
```

The constant reading is available on the simplex. Give each old point a private invisible singleton tag. Every indicated sum is a physical vertex since one can expose its auxiliary endpoint and then favor its old point through the tags. The repeated score tests coincident readings. The last score always loses. The penultimate score can win strictly on the negative side. The score $`a_0-h`$ wins exactly at $`h=0`$ with $`c_1=c_2`$ maximal. For its sum with the zero endpoint, the entire winning set lies in both the full cell of $`c_1`$ on the positive side and that of $`a_0-2h`$ on the negative side.

The same-label prescription works for $`M=37`$. Each segment contributes its two positive and negative parts. Paying its own signed coordinate transfers one unit between the scaled endpoint slacks, possible because $`M/(i+1)\ge1`$. The old joint dictionary uses the 84 mixture weights and eight deficits for the first seven scores and $`a_0-2h`$. All other deficits follow by duplication, averaging or adding the positive constant $`\sigma`$. Every old word column adds its nonnegative pure losses on the first 84 functions. Thus the test checks one concatenation of widths 92 and 72.

The control that switches labels fails. Take the vertex of $`a_0-h`$ paired with the zero endpoint, and a row with $`h\gt0`$ and $`c_1=c_2`$ maximal in that auxiliary chamber. Inheriting from the other full cell produces $`-h+37\sigma h\lt0`$ for $`\sigma=10^{-60}`$. Keeping the original auxiliary label produces $`h+37\sigma h\gt0`$. This isolates a failure of that choice at that fixed shift. It does not rule out larger shifts.

### Verification coverage

The corrected product and the pair readings passed all 172,032 pure word entries. The printed product disagreed in 145,152. The two-chamber test covered 159 mixtures, 15 strict full intersections up to duplicate readings, 56 contacts of the second wall counted across the two labels, and 412,128 shifted entries at $`\sigma=10^{-60},1,10^{60}`$. Reducing the shift to 36 gave 36 failures at winning old scores on rows losing the auxiliary comparison. The switched-label control failed at the smallest scale as predicted.

[SameLabel.lean](SameLabel.lean) checks the corrected product, persistence of a relative-interior tie given continuation of segments, one simultaneous step under the active-normal condition, the moved-point identity, and the combined nonnegative factorization on an arbitrary row set. All five declarations passed Lean at trust zero with warnings as errors. Their only axioms were `propext`, `Classical.choice` and `Quot.sound`. The preprint input, lift accounting, chamber construction, span and perturbation arguments and assembly remain hand-checked.

Replay from the checkout root with project dependencies built.

```sh
set -eo pipefail
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-inherit/adjacent.py
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-inherit/SameLabel.lean"
)
```

## Related results and limits

The [earlier shared-region argument](https://github.com/amcnamara/research-complexity/blob/675d4b589b8aa2aed5d5f0ae347bd8f114321a0a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-shared-regions.md) allowed bases valid only on a vertex's own winning set. Here the common center in pair price space makes every auxiliary vertex strictly reachable, and one containing full region can always be selected with that label. The [earlier coefficient obstruction](https://github.com/amcnamara/research-complexity/blob/de841c0d42041dfa242389fa40c0dfa15dcc0377/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-coeff/review.md) applies on a specified body. Adding $L$ changes its winning sets. Nothing in this review proves that an inexpensive starting joint representation exists, gives the same bound on the unmodified body or verifies the reverse inequality in the pin.

[Hertrich and Loho, Proposition 4.2 and Theorem 4.1, v4, p. 12](https://arxiv.org/pdf/2411.03006v4#page=12) give the comparison for differences of monotone representations. Here retaining the individual comparisons controls every segment inside a closed cone. [Gouveia, Parrilo and Thomas, Theorem 3.3, v2, p. 9](https://arxiv.org/pdf/1111.3164v2#page=9) is the lift and slack factorization comparison for full-dimensional polytopes with proper lifts. The direct duality proof above uses the specified tight support rows and fixed preimages of moved points, and allows lower-dimensional images and unbounded fibers.

I checked semantic matches in the program, historical and public indexes for shared coefficients, normal cones, Minkowski sums and slack factorizations. The historical index warned of staleness. The academic graph covers S2AG CS on November 10, 2026 with citing years from 2020, arXiv 316 through December 29, July 2026 Crossref links and selected later updates. I sampled references and citations for `arXiv:2411.03006`, [its published identifier](https://doi.org/10.1137/25M180130X), `arXiv:1111.3164` and [its published identifier](https://doi.org/10.1287/moor.1120.0575). Some lists were empty and the first DOI lacked an S2AG mapping. The V4 title had no match in the local title search. I checked the Hexagon v1 source and references directly and looked for revisions and corrections. Coverage of editions and citations is incomplete. Priority remains open.

This verdict is limited to the stated structural implication. A change to the retained comparison property or its polynomial size would require revisiting it.
