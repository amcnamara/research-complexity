# The dimension deficit can be bounded using width alone

**Confirmed** for the rank question in [DESCENT, finite alternative, first case](https://github.com/amcnamara/research-complexity/blob/ab5e9809d14d79fbc5b38b1864cd241adcded81f/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent/descent.md#finite-alternative). I used the four files in `om-descent` at `ab5e9809d14d79fbc5b38b1864cd241adcded81f`. The result record gives their hashes. One explicit, deliberately loose constant is $`C=2^{146}`$.

## Claim and scope

Take integers $`d,b\ge1`$, all masks $`J\subseteq[d]`$, their entire probability simplex, all words $`Y\subseteq[d]`$ and a fixed nonempty finite set $Z$. Write $`g(j)=(j-1)(j-2)/2`$. Assume that

```math
\alpha\sum_J\lambda_J g(\lvert J\cap Y\rvert)+T_\lambda(z)
   =c_\lambda^\top f(Y,z),\qquad \min_{z\in Z}T_\lambda(z)=0
```

for every mixture and pair, with one $`\alpha\gt0`$ and nonnegative real factors of length $b$. The column vectors are fixed, including at ties and losses. Only differences of offsets have to be affine in the mixture. Write a difference divided by $`\alpha`$ at point masses as

```math
q(J)=c-\sum_{i\in J} l_i+\sum_{i\lt j,\ i,j\in J} B_{ij}.
```

This degree bound is a hypothesis. Set $`l_0=B_{0i}=0`$ for the virtual bit zero and $`B_{ii}=l_i`$, with symmetric indexing. For $`y_{ij}=c-2l_i-2l_j+4B_{ij}`$ on $`0\le i\lt j\le d`$, the claim is

```math
\binom{d+1}{2}-\dim\mathrm{span}\{y(z,z'):z,z'\in Z\}
 \le C\log_2^8(2b)\big(\log_2\log_2(4b)\big)^2 .
```

The comparisons are exact. Rows may be chosen separately for each mixture. No bound on the magnitude of a signed reading, the number of offsets, their bit complexity or the regularity of the factors enters. The random choices below only prove existence of one fixed test. The bound still permits the differences to have full dimension. This review covers neither the projected diameter alternative nor a transfer to arbitrary formulations or generators.

**Prior exposure.** I had reviewed the two earlier mixture questions on width products and examples with fixed prices. I knew the model, sprint context, earlier ambient-size loss, signed coordinates, sparse tests, paired stars, mixed faces, symmetric selection and rectangle arguments. I had seen search snippets on order bounds. I had not read the proof of this specific claim when I froze my test. The freeze targeted equations concentrated on a star or spread over many pairs, identification of bits, loss of the constant, changing minimizers and the small-width regime. I use a separate duality argument for uniform correction and test identities on the full space of tied quadratics.

## Keeping the missing equations

Suppose the deficit is at least the positive integer $h$. Fix $`t\ge1`$ integral and write $`m=2+t(t+1)`$. I will derive

```math
2b+2\binom m2+1\ \ge\ 2^{t/10}
\quad\text{if}\quad
h\ge 2^{16},\qquad
\sqrt h\ge 2^{13}m^2\left\lceil\log_2\frac{512(2h+1)}{\sqrt h}\right\rceil .
\qquad (1)
```

Take $h$ independent equations on the edges annihilating all $y$. Mark the endpoints of $h$ independent columns of the equation matrix. Keep those labels. If there are others, keep just one extra anchor, choosing zero when available. Every omitted label will copy this anchor. Zero is always retained and the number $N$ retained is at most $`2h+1`$.

For differences that respect identification, the old edge vector has the form $`L y'+c v`$. Here $`y'`$ is on retained edges, $L$ copies their coordinates and has zero rows for collapsed edges, and $v$ indicates precisely the collapsed edges. We will enforce this identity by ties. After composition with $L$, each marked column is unchanged because no marked edge touches the spare anchor. If all labels are marked the map is the identity. Thus we can orthonormalize the composed rows to get a matrix $R$ with $h$ rows **before** choosing the test words.

There is a reason to keep $c$. The kernel of the original coordinate map to $y$ consists exactly of $`l_i=c/2`$ and $`B_{ij}=c/4`$ for distinct positive labels, with $c$ free. Also, collapsed edges carry $c$. I only use $`R y'=0`$ on linear combinations of tied differences with $`c=0`$.

## Checking the quantitative selection

I checked [EXTRACT, sections 2–4](https://github.com/amcnamara/research-complexity/blob/fb0fdad00aa0b92ede98557f007aeae788981285/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selection.md#2-a-sign-word-with-many-useful-readings) at the operator level. For the columns $`R_{ij}`$ we need signs $`\sigma`$ with $`\sigma_0=1`$, a Euclidean contraction $K$, and $m$ nonzero labels $I$. Set

```math
u_{ij}=\sigma_i\sigma_j K R_{ij},\qquad
v_i=\sum_{j\ne i}u_{ij},\qquad
V=(v_i)_{i\in I},\qquad U=(u_{ij})_{i\lt j,\ i,j\in I}.
```

The sum for each $`v_i`$ includes all other retained labels. We need $`V^\dagger V=\mathrm{Id}`$ and $`\|V^\dagger U\|_{\infty\to 2}\le 1/(8\sqrt m)`$. The following verifies the constants and simultaneity.

**Spectral estimate.** Expand the rows of $R$ into symmetric zero-diagonal matrices $`A_a`$. They are Frobenius orthogonal with squared norms two. Set $`G=\sum_a A_a^2`$, of trace $`2h`$. Project by $P$ to eigenvalues at most $`4\sqrt h`$. The complementary space has dimension $`k\le\sqrt h/2`$. The block on that space in both indices has total squared norm at most $`2k^2`$ by Bessel on a space of dimension $`k^2`$. The two mixed blocks have equal squared norm. Hence $`\mathrm{tr}(PG)\ge h-k^2\ge3h/4`$.

For independent uniform signs take the matrix $S$ with rows $`(A_a\sigma)^\top`$ and $`B=SPS^\top`$. Then $`\mathbb E\,\mathrm{tr}(B)=\mathrm{tr}(PG)`$. For $`X=A_a P A_b`$, distinct unordered sign products are orthogonal, giving

```math
\mathbb E(\sigma^\top X\sigma)^2=(\mathrm{tr}X)^2+\sum_{i\lt j}(X_{ij}+X_{ji})^2
\le(\mathrm{tr}X)^2+2\|X\|_F^2 .
```

Sum over both indices. Bessel against $`A_b/\sqrt2`$ bounds the first sum by $`2\,\mathrm{tr}(PG)`$, and cyclicity gives $`2\,\mathrm{tr}(PGPG)`$ for the second. Thus $`\mathbb E\,\mathrm{tr}(B^2)\le20h^{3/2}`$. Put $`M=16\sqrt h`$. Each ordered eigenvalue of $`SS^\top`$ dominates its counterpart for $B$. Since $`\min(x,M)\ge x-x^2/(4M)`$ for $`x\ge0`$, the expected trace after capping is at least $`3h/4-5h/16=7h/16`$. Fix signs attaining at least $`3h/8`$, reversing all signs if needed. Let $K$ multiply each eigenspace of $`SS^\top`$ above $M$ by $`\sqrt{M/x}`$ for eigenvalue $x$, leaving the rest unchanged. The signed columns of $`KS`$ are the required sums. We have

```math
\sum_i\|v_i\|_2^2\ge3h/8,\qquad
\sum_i v_i v_i^\top\preceq M\,\mathrm{Id},\qquad
\sum_{i\lt j}u_{ij}u_{ij}^\top\preceq\mathrm{Id}.
```

The last inequality uses orthonormal rows and contraction. The projection $P$ was used only for the trace estimate, so the labels remain actual columns.

**One sample.** Write $`J_0=\lceil\log_2(512N/\sqrt h)\rceil`$. Dropping label zero loses at most $`M\le h/8`$. Dropping squared lengths at most $`M/2^{J_0}`$ loses at most $`h/32`$. One of the $`J_0`$ bands $`(s,2s]`$ therefore has total at least $`h/(8J_0)`$. If its size is $p$, then $`R_0=sp\ge h/(16J_0)`$. By (1) this is at least both $`32m^2 M`$ and $`8192m^4`$, so $`p\ge m`$.

Choose $I$ uniformly among the subsets of size $m$ in that band. Let $H$ be the sum of squares off the diagonal of $`V^\top V/s`$. Let $`B_1,B_2`$ sum the squared entries of $`V^\top U/s`$ according as the row label belongs to the edge or does not. For a fixed band label, the sums of squared inner products of its $`v_i`$ with all vertex and all edge vectors are at most $`2sM`$ and $`2s`$ respectively. Survival of two or three specified labels costs at most $`(m/p)^2`$ or $`(m/p)^3`$. Thus

```math
\mathbb E H\le\frac{2m^2M}{R_0},\qquad
\mathbb E B_1\le\frac{2m^2}{R_0},\qquad
\mathbb E B_2\le\frac{2m^3M}{R_0^2}.
```

The last estimate uses $`s\le M`$. The expected value of $`H+256m^2 B_1+256m^3 B_2`$ is at most $`1/16+1/16+1/512\lt1/4`$. Take one sample with sum at most $`1/4`$. The normalized Gram matrix has diagonal at least one and off-diagonal operator norm at most $`1/2`$. Its inverse has norm at most two. Cauchy–Schwarz on the incident and other entries in each row gives

```math
\|V^\top U/s\|_{\infty\to2}\le\sqrt{mB_1}+m\sqrt{B_2}
\le\frac1{16\sqrt m},\qquad
\|V^\dagger U\|_{\infty\to2}\le\frac1{8\sqrt m}.
\qquad (2)
```

This is the estimate used below. The conclusion of the original selection lemma for bounded pair readings alone would leave a gap.

## What the ties force

Use the $m$ selected labels for two bits $`p,p'`$ fixed to one, the $t$ logical bits and their complements, and all $`\binom t2`$ products of distinct logical bits and their complements. Every remaining retained label is fixed to the bit with sign $`\sigma_i`$ in the convention $`1-2x`$. Copy the anchor on all omitted labels. This specifies one old word $`W(Y)`$ for each $`Y\subseteq[t]`$, common to all rows.

Call a mask tight if it hits every such word once or twice. There are tight masks, including the singleton pin. Choose a positive probability average $`\omega`$ of all tight masks off the zero sets of the pairwise differences that do not vanish identically on this simplex. These are finitely many proper affine sections. If $`Z_0`$ is the set of minimizers there, every difference between its members vanishes on each tight mask by affinity. Let $X$ be the real span of these normalized differences as quadratics. All the following equalities hold linearly on $X$.

* A fixed one $p$ gives $`l_p=c`$ by its singleton and $`B_{pi}=l_i`$ by pairs. For a fixed zero $i$, the triple with both pins gives $`l_i=0`$. A triple with one pin and any other nonpin $j$ then gives $`B_{ij}=0`$.
* For opposite variable labels $`i,\bar i`$, their pair and that pair with a pin imply $`l_i+l_{\bar i}=c`$ and $`B_{i\bar i}=0`$. Their triple with $j$ gives $`B_{ij}+B_{\bar i j}=l_j`$, with the same formula at the two endpoints by the diagonal convention. Variable copies share an opposite, so each copy has the entire original row and single. Together with the fixed-bit identities this proves $`y=L y'+cv`$, including copies of zero.
* If $z$ stores the product of logical bits $i,j$, the tight masks $`\{p,z,\bar i\},\{p,z,\bar j\}`$ give $`B_{z\bar i}=B_{z\bar j}=0`$. Hence $`B_{i\bar z}=l_i-l_z`$ and $`B_{j\bar z}=l_j-l_z`$. The mask $`\{i,j,\bar z\}`$ always has one or two hits. Its zero reading now gives $`B_{ij}=l_z`$.

The target evaluations obey these identities too, with $`c=1`$ and singles and pairs equal to bits and their products. We apply the original equations to tied differences only. Target evaluations can violate them.

## A uniform correction from the kernel of the constant

For each retained label use the indicator of flipping away from the prescribed sign. On a quadratic reading let $`D_i=l_i`$ for positive sign and $`D_i=c-l_i`$ for negative sign. Let $`F_{ij}`$ read the product of the flip indicators, expanding complements linearly. For example complementing only $i$ gives $`l_j-B_{ij}`$. Outside $I$ the flips and pairs involving them vanish. Write $D$ and $F$ for the single and pair vectors on $I$.

For $`x\in X_0=X\cap\ker c`$, expand each retained edge as $`\sigma_i\sigma_j(c-2D_i-2D_j+4F_{ij})`$. By the copy equations and (2),

```math
0=K R y'=-2 V D(x)+4 U F(x),\qquad
\|D(x)\|_2\le\frac{1}{4\sqrt m}\|F(x)\|_\infty .
```

For $`A\subseteq[t]`$ use the mask of the positive logical labels in $A$. Its reading $`q_A`$ on $`X_0`$ is a linear combination of $D$ with coefficients of absolute value one on the selected logical bits and their stored products, zero elsewhere. Each occurs at most once. Hence on this **entire subspace**

```math
|q_A(x)|\le\frac14\|F(x)\|_\infty .
\qquad (3)
```

For an independent check of the quantifiers, define a functional on $`F(X_0)`$ by $`F(x)\mapsto q_A(x)`$. Equation (3) on differences proves it well-defined. Extend by real Hahn–Banach to the full coordinate space with sup-norm operator bound $`1/4`$. Evaluate on the coordinate basis to get the coefficients $`\beta_A`$ and test on their signs to bound the one-norm. The residual vanishes on the kernel of $c$ in $X$, hence factors through $c$, even if $c$ vanishes identically on $X$. Thus a **single** choice per row satisfies

```math
q_A(x)=a_A c(x)+\beta_A^\top F(x)\quad(x\in X),\qquad \|\beta_A\|_1\le 1/4.
\qquad (4)
```

[Dual.lean](Dual.lean) proves the step from (3) to (4). The pinned proof gets coefficients directly by multiplying the single coefficients by $`2V^\dagger U`$. Both approaches allow arbitrarily large signed inputs. An estimate only on actual pairs with zero constant would fail to control linear combinations whose constants cancel.

## Testing the concentration and switching objections

**Star or matching.** For independent equations supported on a single star, take $m$ independent nonzero leaf columns, avoiding label zero. There are at least $`h-1`$ available. Fix the center and all unused labels to zero. On $`X_0`$ the selected edges read $`-2l_i`$ and all other star edges vanish. Independence forces those singles to vanish, so the primary mask readings vanish on $`X_0`$ even if pair readings survive. This includes the star centered at zero. For equations supported on a matching, use one nonzero endpoint per chosen independent edge and fix the mates and all other bits to zero. The same calculation applies. Disjoint pivot edges need not exist in general.

**Spread across all pairs.** In a separate test take as equation columns $`e_i+e_j`$ in $`\mathbb R^N`$ and all signs positive. Here use the equations directly, before orthonormalization. With $`N\gt m\ge3`$, the internal pair columns span the coordinate space on $I$, while $`v_i=(N-2)e_i+\mathbf{1}`$. Thus all $`m-1`$ independent differences of these vertex columns already lie in the pair span. One cannot simply project away the pair terms. Yet an outside row of $`VD=2UF`$ gives $`\sum_i D_i=0`$. The inside rows then give

```math
\|D\|_2\le\frac{2\sqrt m(m-1)}{N-2}\|F\|_\infty .
```

For $`N-2\ge8m(m-1)`$ this suffices. The test illustrates why a small coefficient norm can work in the presence of a large intersection.

**A forced change of winner.** Take two distinct logical words differing on a bit. Let $r$ be the difference of their actual target losses at scale one, and set the two offsets to $`\max(r,0)`$ and $`\max(-r,0)`$. Their difference is affine with quadratic point-mass values. The table is admissible with one factor per column using unit column vectors. Both offsets vanish on the tight mixture. Moving any positive distance toward the singleton bit or toward its singleton complement gives opposite strict winners. Thus an uncorrected perturbation need not preserve one minimizing column. The next step accounts for that freedom.

## Realizing the correction and counting factors

For each flip pair choose positive combinations of masks with readings $`F_{ij}`$ and $`c-F_{ij}`$ on $X$. On targets the same combinations read a Boolean function $`H_{ij}(Y)`$ and its complement. Each combination has mass at most two.

* Distinct nonopposite variable literals $u,v$ use $`\{p,u,v\}`$ for the product. Its complement uses the sum of $`\{u\}`$ and $`\{p,u,\bar v\}`$, reading $`c-l_u+B_{u\bar v}=c-B_{uv}`$.
* A single literal $u$ uses $`\{\bar u\}`$ and $`\{u\}`$. Constants use the empty mask for $c$ and $`\{p\}`$ for zero. These choices cover pins, repetitions and opposites.

To the unit mask for $A$ add the product combination for each negative coefficient in (4) and the complementary combination for each positive one, with weight the absolute coefficient. The mass is at most $`1+2/4=3/2`$. Fill to exactly $`3/2`$ with the zero-reading mask $`\{p\}`$ and normalize to a distribution $`\nu_A`$. The unnormalized reading on $X$ is $`k_A c`$ with $`k_A=a_A+\sum_{ij}\max(\beta_{A,ij},0)`$.

Use rows $`\lambda_A=(1-\epsilon)\omega+\epsilon\nu_A`$. A single sufficiently small $`0\lt\epsilon\le1`$ keeps all outside columns strictly above a fixed member of $`Z_0`$ by finitely many strict gaps and affine differences. For each row divide the entries by $`\alpha\epsilon/(3/2)`$. Within $`Z_0`$ the resulting offset differences are exactly $`k_A c`$. The values of $`T_{\delta_{\varnothing}}(z)/\alpha`$ have differences $c$. Fix once a minimum and a maximum of these values over $`Z_0`$. Choose the former if $`k_A\ge0`$ and the latter otherwise. This is an actual minimizing column even with ties, so its offset is zero by hypothesis. No individual offset was interpolated.

For each $Y$ take the two fixed original columns at $`W(Y)`$ and these extrema, using two copies of the $b$ factors. Activate only the chosen copy in each scaled row. The resulting matrix is

```math
g(\lvert A\cap Y\rvert)
+\sum_{\beta_{A,ij}\lt0}|\beta_{A,ij}|H_{ij}(Y)
+\sum_{\beta_{A,ij}\gt0}\beta_{A,ij}(1-H_{ij}(Y)).
```

Add each missing complement at the same weight using two new column functions per pair. With the all-ones function add $`1/4-\|\beta_A\|_1\ge0`$. These extra factors enter only the rank comparison. We now have the full nonnegative matrix $`g(\lvert A\cap Y\rvert)+1/4`$, including the empty row. Its disjoint and one-hit levels are $`5/4`$ and $`1/4`$. [Braun and Pokutta, ECCC TR13-056 revision 5, Theorem 4.4, page 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) allows arbitrary nonnegative entries elsewhere and gives nonnegative rank at least $`2^{t/(8\rho)}`$ with $`\rho=5/4`$. Comparing with the total factor count proves (1).

## An explicit choice for all widths

Write $`u=\log_2(2b)\ge1`$. Take

```math
t=512\lceil u\rceil,\qquad L_*=\log_2(2t),\qquad
h=\left\lceil2^{56}t^8 L_*^2\right\rceil .
```

Here $`m\le2t^2`$. The ceiling of the logarithm in (1) is at most $`12+\tfrac12\log_2 h\le64L_*`$. The right side of the size condition is therefore at most $`2^{21}t^4 L_*`$, while $`\sqrt h\ge2^{28}t^4 L_*`$. But

```math
2b+2\binom m2+1\le 2^{t/512}+4t^4
\le 2^{t/512}+2^{t/12}\lt2^{t/10}.
```

Indeed $`t/12-2-4\log_2 t`$ is positive and increasing from $`t=512`$, and $`1+t/12\lt t/10`$ there and thereafter. Thus the deficit is below $h$, trivially so if $`h\gt\binom{d+1}{2}`$. Since $`t\le1024u`$ and $`L_*\le12\log_2(u+1)`$, we have $`h\le 2^{146}u^8(\log_2(u+1))^2`$. This also covers $`b=1`$.

## Reproduction and boundaries

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-rank
python3 -B "$d/masks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Dual.lean"
)
```

* [masks.py](masks.py) performs rational row reduction for $`t=2,3`$ on all quadratics annihilating tight masks of size up to three. It tests two copies of each possible selected or virtual anchor, with extra fixed bits. The 24 layouts gave 5,743 tight masks, 732 collapsed pairs, 6,468 oriented flip pairs and 312 star checks. Omitting triples in the control loses the product identities. This tests the identities independently of any positivity assumption on the differences.
* Lean 4.19.0 at trust zero checked `RankCheck.scalar`, `coordinates` and `uniform`. The three printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.
* I also replayed the pinned `check.py` and `Descent.lean` from Git. The former passed 100 direct cases, 16,400 pyramid entries and 320 corrected entries with 189 tight masks and eight unguarded switches. The latter checked the six local lemmas on product readings, complement masks, cancellation, mass, two columns and completion with the same axiom lists. The selection estimates, general realization of labels, generic choice, perturbation and asymptotic parameters are hand checks. The shifted rank theorem is an external input.

**Comparison.** [Mixed cuts, (3)](https://github.com/amcnamara/research-complexity/blob/37eca07c921aacacf8b7458c253a48b0ae2c019b/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md#simultaneous-statement) allowed a loss proportional to the selected cube size times a width logarithm in its negative reading estimate. The present numerical implication removes the cube size from the loss once the full mixture table is available. [EXTRACT's stronger orientation argument](https://github.com/amcnamara/research-complexity/blob/86e6345adaa72ef9607c703d3154ba84b74c1f48/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/orientation.md) tightens combinations in a lift. That operation is absent from the hypotheses here. The [earlier entropy check](https://github.com/amcnamara/research-complexity/blob/b68593cc3391d01059190648b0045c729fdae37e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md) supplies a separate comparison for grouped slacks.

**Priority remains open.** I compared program and semantic search results on mixed faces, signed dimensions and rank selection with academic searches for nonnegative rank, common information and shifted unique disjointness. Coverage included the 10 November 2026 S2AG CS snapshot, arXiv 316 with updates through 29 December, July 2026 Crossref links and selected updates. Reference and citation coverage was partial for the [journal article](https://doi.org/10.1007/s00453-016-0132-0). The [FOCS paper](https://ieee-focs.org/FOCS-2013-Papers/5135a688.pdf) was available externally, but its DOI `10.1109/FOCS.2013.79` did not resolve locally and I found no corresponding arXiv identifier. I used the 23 June 2016 ECCC revision for the exact theorem. I have not assumed identical numbering or guarantees across editions.

**Remaining decision for faces.** The rank implication is usable whenever the stated table survives restriction. It leaves the near-full-rank case open. A separate test would need to charge the cost of maintaining those many independent differences across restrictions, accounting for any reuse of the same factors.
