# Which multiplicative prices are attainable?

**Independent review of tp-price at `e179894bd4c3b5b8ba23757f0865c1ac91d1cc38`.** The [record](../../results/tp-check-spectrum.json) preserves the frozen test, exposure and fifteen file hashes. This covers the [square gap](https://github.com/amcnamara/research-complexity/blob/e179894bd4c3b5b8ba23757f0865c1ac91d1cc38/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price/square.md) and the [spectral statements](https://github.com/amcnamara/research-complexity/blob/e179894bd4c3b5b8ba23757f0865c1ac91d1cc38/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price/spectrum.md) below only. I previously checked the opening price identities, contacts and shifted powers and knew the sprint, controls and related spectral work. I froze tests of directed cycles, mixed products, power interpolation and rectangular rank-two maps before opening this proof. After pinning, I developed the ordered square and the [compact averaging proof](compact.md).

| Question | Verdict |
|---|---|
| Positive square matrices at two sites | **Confirmed.** The ratio $`F(X)^2/F(X^{\otimes2})`$ is unbounded. |
| Values at a fixed $X$ | **Confirmed.** Exactly $`[F^0(X),F_\infty(X)]`$. |
| Upper endpoint and calibration | **Confirmed.** For each target one maximizer also equals $F$ on all binary tensors and all stated rank-at-most-two placements. |
| Simultaneous two-site values | **Confirmed.** For each $`0\lt\lambda\le1`$ one function gives $`2/(1+t^{2\lambda})`$ for every $`0\lt t\le1`$. |

Fix the finite sites and cut law throughout. Ignore zero weights. Alphabets are finite and nonempty. Products pair indices at each site, sums tag all sites, and restrictions are products of nonnegative linear maps. There is one common law across cuts. Prices allow nonnegative real weights and exact entrywise comparisons. The argument assumes no bound on precision or time to construct a function.

## 1. An independent positive square

At one cut a cover by dominated nonnegative rank-one atoms of total weight $c$ gives $`F\le c`$ if its sum dominates the table. Normalize the cover to a mixture to see this at every law. In the opposite direction, for a unit diagonal of length $D$, if every atom pays at most $b$ in total there, the uniform diagonal law and Jensen give $`F\ge D/b`$. These two tests suffice.

Use $`D=m^2`$ labels $`(x,i)\in\{0,\ldots,m-1\}^2`$ in lexicographic order with $`m\ge2`$, and $`\delta=D^{-3}`$. Put one on the diagonal. Off the diagonal put $`\delta^{-1}`$ if the row group $x$ exceeds the column group and $`\delta`$ otherwise.

For three labels $`i\lt j\lt k`$ the product of the three diagonal payments of an atom equals the product at $`(i,j),(j,k),(k,i)`$. This is at most $`\delta^2/\delta=\delta`$. At most two diagonal payments exceed $`1/D`$, giving a total at most three. This adapts the [earlier ordered diagonal test](https://github.com/amcnamara/research-complexity/blob/fb22f9049a358b676da1bd8c88b88b99e9ec7176/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/cycles.md) to replicated groups.

For fixed replica indices $i,j$ and fixed integer $s$, take the square indicator on

```math
\{((x,i),(y,j)): x+y=s\}.
```

Each such atom is dominated by the paired square. Changing the first group reverses the order of the second, so both crossed products are one. These $`(2m-1)m^2`$ squares partition the paired diagonal.

Cover every off-diagonal demand in one copy by the constant $`\delta`$ atom and one rectangle of height $`\delta^{-1}`$ for each noninitial group against all earlier groups. Tensor these $m$ atoms with the $D$ individual full rows of the other factor, in both orders. This covers every remaining cell, even if only one factor is off diagonal. Altogether,

```math
F(X)\ge D/3,\qquad F(X^{\otimes2})\le(4m-1)m^2,\qquad
\frac{F(X)^2}{F(X^{\otimes2})}\ge\frac{m^2}{9(4m-1)}\ge\frac{\sqrt D}{36}.
```

I also checked the pinned pentagon proof. Each prefix permits two large-share digits, hence at most $`2^d`$ large entries including the replica restriction. Doubling the word and adding a shift swaps the first unequal difference classes, so every line square is dominated. For $`M=5^d`$ words and $N$ replicas, $`MN^2`$ lines and $`2(M+1)MN`$ further products cover all demands. With $`N=M^2`$ and $`\delta=(MN)^{-2}`$ the certified ratio grows at least as fast as $`(1-o(1))(5/4)^d`$. No zero-pattern limit is involved.

## 2. Lower and upper products

Use the [previously checked price laws](https://github.com/amcnamara/research-complexity/blob/e179894bd4c3b5b8ba23757f0865c1ac91d1cc38/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check/review.md). Both prices are normalized, monotone and additive. The numerical price is submultiplicative and the support price multiplicative. The root limits exist by subadditivity of the logarithms on nonzero tensors. Each nonzero price is at least one and finite by the mixture of single cells. Zero has price zero.

The stronger inequality needed here is

```math
F(X)F^0(Y)\le F(X\otimes Y)\le F(X)F(Y).
```

Here is a dual check. For each cut take an optimal share vector $u$ for a law $P$ on positive entries of $X$, meaning the minimizing mixture divided cellwise by $X$. On the positive mass put $`q_e=P(e)/u_e`$, elsewhere zero. Compactness gives the optimum, and the derivative of expected log share along every feasible segment gives $`q\cdot v\le1`$ for every atom share $v$. For the binary support of $Y$ use a law $Q$, optimum $w$ and analogous test $b$. The same two laws serve every cut.

Project a product atom's support rectangle onto the coordinates of $Y$. The projection is a rectangle in its support, since row and column witnesses combine freely. For each positive cell $f$ in this projection the corresponding slice divided by $`Y_f`$ is an admissible atom on $X$. Its shares cost at most one against $q$. Outside the projection the slice vanishes. The projection costs at most one against $b$, so every product share mixture $z$ has $`(q\otimes b)\cdot z\le1`$. Equivalently, the mean of $`z_{ef}/(u_e w_f)`$ on the positive mass of $`P\otimes Q`$ is at most one. Jensen for negative log gives both losses added, including infinite loss at a missing cell. Weight the cuts and optimize the laws. The upper bound uses product mixtures for the marginals. In particular every binary factor multiplies exactly against arbitrary partners.

## 3. Prescribing all the small matrices

Place $`T_t=\left(\begin{smallmatrix}1&t\\t&1\end{smallmatrix}\right)`$ at two sites and let $a$ be the total weight separating them. For $`0\lt t\le1`$ the required identity is

```math
F(X\otimes T_t)=F(X)\left(\frac{2}{1+t^2}\right)^a .
```

On a separating cut the equal mixture of the outer squares of the two columns has diagonal share $`(1+t^2)/2`$ and off-diagonal share one. Unsplit cuts allow the entire matrix as one atom. This proves the upper bound. For the reverse test take the old law independently of a uniform choice of diagonal cell on the new matrix. At an unsplit cut each of these slices is admissible on $X$.

At a split cut write the diagonal blocks of a product atom as $`A=uc^\top`$, $`B=vd^\top`$ and the crosses as $`C=ud^\top`$, $`D=vc^\top`$. The first two are bounded by $X$ and the crosses by $`tX`$. The two atoms

```math
E=\max(u,tv)\max(c,d/t)^\top,\qquad
H=\max(v,tu)\max(d,c/t)^\top
```

are bounded by $X$ by expanding the maxima. Each dominates both diagonal blocks, and together they dominate $`(C+D)/t`$. Thus $`M=(E+H)/2`$ satisfies $`M\ge A,B`$ and $`t^2M^2\ge CD=AB`$ entrywise. Expand $`(M-A)(M-B)\ge0`$ to get $`A+B\le(1+t^2)M`$, also true where $`M=0`$. The last inequality survives mixing. The dual test $q$ of Section 2 on the old shares therefore charges the mean diagonal share at most $`(1+t^2)/2`$. Jensen gives the added log price, with the same law on every cut.

A rank-two matrix with zero columns discarded has its columns, normalized by sums, on a line in the unit simplex. Keep two observed extremes. They generate the original columns by nonnegative combinations, including zeros. Repeat on the rows of the retained matrix. These selection and reconstruction maps give mutual restriction even with any partner. In the resulting nonsingular square place a positive matching on the diagonal. With a zero cross, the matching entries cannot share a rectangle. Uniform matching demands and the two row atoms give $`F^0=F=2^a`$, so Section 2 applies. With all entries positive choose the larger matching product for the diagonal, scale it to unit entries and balance the crosses by reciprocal diagonal scaling. This gives $`T_t`$ with $`t^2`$ the smaller product divided by the larger. Rank one reduces to the unit. The zero case is automatic.

## 4. Filling the interval without mixing functions

Put $`f=F^0`$, $`g_\lambda(X)=F(X^{[\lambda]})`$ with entrywise powers for $`0\lt\lambda\le1`$ and $`g_0=f`$. Write $`g=g_\lambda`$ for a fixed exponent. Powering commutes with paired products and full tags. Raising each individual atom to an exponent in $`(0,1]`$ increases its shares weakly, and taking support works at zero. Hence $`f\le g\le F`$ and $`f(Z)g(Y)\le g(ZY)\le g(Z)g(Y)`$, using juxtaposition for paired products.

**Local maps.** Entrywise power can fail to commute with summing rows. For $`Y=LX`$ under local maps send an atom $R$ on the powered input to $`(L R^{[1/\lambda]})^{[\lambda]}`$. All three operations preserve the cut rank bound and domination relative to the corresponding table. At positive output $y$, the resulting share is the power mean of order $`1/\lambda`$ of the input shares with weights $`L_{ye}X_e/Y_y`$. It dominates their arithmetic mean. This survives mixing, and Jensen lifts the output law with that one kernel for every cut. Thus $g$ is monotone. The rank-two reduction uses the mutual restrictions on the original inputs. Entrywise powers can change rank.

**One common point.** Use nonzero tensors up to mutual restriction, a commutative monoid with scalar unit. Numbering each finite alphabet gives a set of representatives. Consider all normalized monotone additive functions $h$ satisfying, for all partners,

```math
f(Z)h(Y)\le h(ZY)\le g(Z)h(Y),
\qquad h(ZY)=g(Z)h(Y)\quad\text{if }Z\text{ is binary or a stated matrix}.
```

These are closed linear conditions in $h$. The family contains $g$ by Sections 2–3 applied to powered inputs, with $t$ replaced by $`t^\lambda`$ on positive wires. At exponent zero use support multiplicativity. Evaluation at the unit bounds $h$ between $f$ and $g$, so the family is compact by product compactness and convex. It is stable under $`h(\cdot)\mapsto h(B\,\cdot)/h(B)`$ for every nonzero $B$, by distributivity, preservation of restrictions and the all-partner conditions.

Apply the [compact family lemma](compact.md) at the chosen target. The maximum at each power is $g$ there because $g$ belongs to the family. We obtain one multiplicative member with target value $`\lim_p g(X^{\otimes p})^{1/p}`$ and all prescribed generator values. Extend by zero, since adding a zero block only pads the table. For a zero target use the unit as target and then this extension.

**Endpoints.** At exponent one this proves the claimed simultaneous upper calibration. At two sites the construction gives $`2/(1+t^{2\lambda})`$ for every wire at once. At exponent zero the target value is $`F^0(X)`$. For nonzero $X$ let $`L_X=\max_{e:X_e\gt0}|\log_2 X_e|`$. Changing the exponent by $u$ changes the powered entries by factors between $`2^{-|u|L_X}`$ and $`2^{|u|L_X}`$ on this fixed support. Scale each atom by the lower factor. The log price changes by at most $`2|u|L_X`$ in either direction, and the same estimate holds per copy at every power. The regularized target value is continuous, so it fills the interval. Conversely, powering any permitted function bounds its value by $`F_\infty(X)`$. No continuous choice of functions is needed.

## External premises and attribution

The pinned route invokes **BV, EXTERNAL-PUBLISHED**. I checked [Bugár and Vrana, Annales Henri Poincaré 26 (2025), online 14 September 2024](https://link.springer.com/article/10.1007/s00023-024-01486-3), Proposition 3.15, Definition 3.19, Theorem 3.23 and Corollary 3.24, against [v2 of 9 February 2023, (52)](https://arxiv.org/pdf/2208.14438v2#page=17) and [(73)–(74)](https://arxiv.org/pdf/2208.14438v2#page=23). Their maximum over spectral points between the functionals, agreeing on the designated subsemiring, uses a regularization allowing extra nonzero factors from that subsemiring.

The hypotheses hold here. Including zero, the restriction classes form a semiring. Diagonal tensors compare by integer order by truncation and flattening rank. Every nonzero tensor supplies a unit and a sufficiently large diagonal supplies any tensor by singleton expansion. This gives the Strassen preorder. The lower functional $f$ is spectral and the upper functional $g$ is additive, submultiplicative and satisfies the required lower product inequality. Exact multiplication against arbitrary partners extends from the calibrated generators to their generated subsemiring by distributivity. Consequently $`g(ZX^p)/g(Z)=g(X^p)`$ for every nonzero extra factor there. This checks the application. The independent proof above needs only standard compactness, convexity and elementary limit facts beyond the previously checked price laws. No conjecture or external spectral theorem is required by that proof.

[Chee, Le and Ta, v3, Lemma 4.6](https://arxiv.org/pdf/2308.07187v3#page=15) give the support cover point for matrices. [Fawzi and Parrilo, v1, Section 2](https://arxiv.org/pdf/1404.3240v1#page=5) use an exact atomic decomposition. Here aggregate overpayment is allowed. The pin builds on the [pentagon example discussed by Lovász](https://doi.org/10.1109/TIT.1979.1055985) and the [earlier fixed-law test](https://github.com/amcnamara/research-complexity/blob/4529bbda0f9b89ce95cd552baaf13095d3828b3b/programs/geometric-complexity/sprints/tensor-prices/TRANSFER.md#4-a-numerical-obstruction-at-a-fixed-law). The full square must pay for every law.

Priority remains open. I searched shared records and semantic matches for upper functionals, numerical versus support covers, noisy wires and directed cycles, and checked primary sources and the academic graph. The historical index warned of staleness. Coverage included S2AG CS (10 November 2026), Crossref links (July 2026) and arXiv metadata through 29 December 2026. Preprint and journal citation lookups for BV lacked a resolved S2AG record. I also checked the atomic-gauge identifiers and the pentagon reference. The cited preprint locators for the support and gauge comparisons do not certify equivalence of all editions.

## Verification

All fifteen pinned hashes matched. I replayed [square.py](https://github.com/amcnamara/research-complexity/blob/e179894bd4c3b5b8ba23757f0865c1ac91d1cc38/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price/square.py) at both sizes and [Wire.lean](https://github.com/amcnamara/research-complexity/blob/e179894bd4c3b5b8ba23757f0865c1ac91d1cc38/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price/Wire.lean) on the pinned bytes. The latter checks the scalar maxima inequalities used in Section 3.

[Cycle.lean](Cycle.lean) proves the three-label obstruction and diagonal sum bound. [Averages.lean](Averages.lean) and [Simultaneous.lean](Simultaneous.lean) prove the compact-family result through `SpectralAverage.realize`. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. The tensor family, covers, entropy and interpolation arguments are hand proofs.

[stress.py](stress.py) checked that the entrywise maximum of the constructed atoms equals the whole square on 462,978 cells for $`2\le m\le5`$. It made 312 exact comparisons for the half-power map on rectangular inputs with zeros. It also checked two different wires, $`T_{1/3}\otimes T_{2/3}`$, independently of the maxima argument. For this symmetric table $A$, feasible atom diagonals obey $`d_i\le1`$ and $`d_i d_j\le A_{ij}^2`$, sufficient by taking the outer square of the square roots. Raising small coordinates to $`(\min A)^2`$ preserves feasibility. In log coordinates the sum of diagonal payments is convex on the resulting bounded polytope. Enumerating active bases gave 17 distinct vertices. The uniform diagonal law uses that maximum to certify a lower bound. The matching product cover gives the same price $`162/65`$. Replay from the repository root with the pinned sibling mathlib.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-spectrum
python3 -B "$d/stress.py"
python3 -B - "$d" <<'PY'
from pathlib import Path
import os, subprocess, sys, tempfile
d = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as temp:
    paths = Path('../math/.lake/packages').glob('*/.lake/build/lib/lean')
    os.environ['LEAN_PATH'] = os.pathsep.join([temp] + [str(p.resolve()) for p in paths])
    for name in ['Cycle', 'Averages', 'Simultaneous']:
        subprocess.run([str(Path.home()/'.elan/bin/lean'), '-j2', '--trust=0',
                        '-DwarningAsError=true', '--root='+str(d),
                        '-o', temp+'/'+name+'.olean', str(d/(name+'.lean'))],
                       cwd='lean', check=True)
PY
```

**Decision for slack.** The target may be fixed first and a common multiplier selected afterward. Charging every affordable redesign still requires an actual lower bound on the optimized price for every such redesign. These checks establish no improvement to that minimum and give no verdict on the remaining parent claims.
