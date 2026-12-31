# Whole signed cones reduce to single apex walls

**Result on the rank test.** The full requirement with the fixed partition is equivalent up to polynomial cost to the following weaker-looking requirement on $`k=b-1`$ bits. For **every** ordinary word and every generic relative interior point of its wall with the apex, some physical maximum must have a nonzero exposed direction. Only the direction matters. There is no prescribed height change, output, activation path or residue.

After polynomial redesign, **one fixed list of $r$ physical maxima can have the same prescribed $r$ lines throughout each sign's entire cone** at generic prices. This holds for full exposed direction spaces, and also for local rows with one global reference convention. The scalar multiples may vary. This answers the common-list test even if a witness must work for all the trees, dense perturbations and reversed spokes at once. It leaves the superpolynomial cost **open**. The smaller wall requirement is itself unrestricted in price and sharing.

## Quantitative statement

Use the [signed face setup](../../reports/shared-face.md) at `324856b5f06d2e90139414ca5830974b421de6bf` and the [paired pyramid](../../reports/anchor.md#a-consequence-even-for-the-balanced-family-alone) at `2de14f5184095ff3a06eb16240f82d47e2ebc864`. Write

```math
 H_m(x)=(1,-p_m(x)),\quad N_m=1+m+\binom m2,\quad b=\lfloor d^{1/3}\rfloor,\quad t=\lfloor d/b\rfloor,\quad r=1+t+\binom t2 .
```

Here $`p_m`$ lists bits and distinct pair products. A price $w$ pairs with $`H_m(x)`$ to give the gap from the apex to $x$. Use $`b\ge4`$ and fix the partition and zero spares. The ordinary words on a signed face satisfy $`2x_{qi}-1=\theta_q\sigma_i`$ with $`\sigma_1=1`$. Let $`W_\sigma`$ be the span of their $`H_d(x)`$. Write $`C_\sigma`$ for the closed cone where exactly those gaps are required to vanish and all gaps must be nonnegative. Extra vanishing is allowed on the boundary. Write $`E_u`$ for the analogous closed cone on $k$ bits with just $`H_k(u)`$ prescribed.

Define $`R(d)`$ to be the minimum gate count for all the signed ranks and $`L(k)`$ for the smaller test. In either case one DAG has raw price inputs, zero, binary maximum and addition. Count physical gates once, including bypassed maxima, with unrestricted sharing, repetition, depth and redesign. Use all physical maximum wires in the test and no output constraint. The following bounds hold.

```math
 L(k)\le O(R(d)+tb^2),\qquad R(d)\le O\big(r(L(k)+d^2)\big).                         \qquad (1)
```

In particular $`\log_2(R(d)+2)\ge c d^\delta`$ for some positive absolute constants at all sufficiently large even $d$ is **equivalent** to $`\log_2(L(k)+2)\ge c' k^\eta`$ for some positive absolute constants at all sufficiently large $k$. For one implication take an even $d$ in $`[(k+1)^3,(k+2)^3)`$, for the other use $`k=\Theta(d^{1/3})`$. Polynomial factors and additive terms are absorbed by reducing the positive constant.

## Two integral linear maps

Identify $u$ with $`\sigma=(1,2u_1-1,\ldots,2u_k-1)`$. For any fixed free signs $`\theta`$, let $`x_\theta(u)`$ be the prescribed large word. Its leading bit in block $q$ is $`a_q=(1+\theta_q)/2`$. The remaining bits are $`u_i`$ for $`a_q=1`$, their complements for $`a_q=0`$. Define $`A_\theta:\mathbb R^{N_k}\to\mathbb R^{N_d}`$ by

```math
                   A_\theta H_k(u)=H_d(x_\theta(u)).
```

Each row exists by expanding a product of at most two literals, using $`u_i^2=u_i`$. At most four terms suffice per row. The columns $`H_m(x)`$ over all words span their ambient space by taking the zero, singleton and pair words.

For any large word $x$, read $`\rho_q(x)_i`$ as the bit indicating agreement of positions $1$ and $`i+1`$ of block $q$. Define $`B:\mathbb R^{N_d}\to\mathbb R^{N_k}`$ by

```math
                    B H_d(x)=\sum_{q=1}^{t} H_k(\rho_q(x)).
```

Agreement of two bits is $`e(a,z)=1-a-z+2az`$. The identity

```math
             e(a,z)e(a,z')=1-a-z-z'+az+az'+zz'
```

follows from $`a^2=a`$. Hence $B$ is integral linear with total absolute coefficient sum $`O(tb^2)`$. It ignores the spares. Since $`e(a,e(a,z))=z`$, every section satisfies

```math
                BA_\theta=tI,\qquad B W_\sigma=\mathbb R H_k(u).                     \qquad (2)
```

The second equality holds because all signed word columns map to the same nonzero vector. In particular

```math
              W_\sigma\cap\mathop{\mathrm{im}} A_\theta
                 =\mathbb R H_d(x_\theta(u)).                                         \qquad (3)
```

Indeed apply $B$ to $`A_\theta z\in W_\sigma`$ to get $`tz\in\mathbb R H_k(u)`$, and use (2). The reverse containment follows from the definition.

Taking transposes on prices gives the exact domains needed for both implications.

1. If $`v\in E_u`$, then $`B^\top v\in C_\sigma`$. Each large gap is a sum of nonnegative small gaps. At an interior point relative to $`E_u`$ this sum vanishes exactly when all the block readings are $u$, regardless of spares. With spares this may be **on the boundary**. A negative singleton price on each spare puts it in the relative interior.
2. If $`w\in\mathop{\mathrm{relint}} C_\sigma`$, then $`A_\theta^\top w\in\mathop{\mathrm{relint}} E_u`$. Among the embedded words only $`x_\theta(u)`$ lies on the given face. Each relative interior of the smaller wall is covered in full. Use $`B^\top v/t`$ and negative spare prices, which do not affect the section.

## Transport at physical cost

Write $`D_G(w)`$ for the sum of the exposed direction spaces of the maximum wires of a graph $G$. Directions here mean the linear span of all differences of maximizing slopes. For a linear map $M$ on slopes, supply prices $`M^\top w`$ to an old graph. At a wire with original slope set $S$, the transformed slopes are $`M S`$ up to a common translation. In fact express each input linear form as a pair of positive sums representing their difference. At a sum add slots. At a maximum on pairs $`(a,b),(c,e)`$ use

```math
                  (\max(a+e,c+b),b+e).
```

The second slot is always **linear**, since these input substitutions are linear. The first slot adds that linear form to the substituted value. Its maximizing slopes are precisely the images of the old maximizing slopes plus the fixed translation. This argument also holds for coincident images, interior terms and arbitrary repeated or reconvergent uses. There is one new physical maximum per old one, with constant overhead per gate and the cost of the input forms. Consequently the sum of exposed directions in this copy is exactly

```math
                         M D_G(M^\top w).                                             \qquad (4)
```

This identity applies to the rank test alone. It makes no correctness claim about an output.

For either test a required inclusion extends from generic relative interior prices to **all** points of the closed cone, by the finite winning-list argument in [the contributor test](contributors.md#exact-quantifiers). At a generic point the inclusion is equality by genericity. For a simple wall, the required line therefore amounts to one nonsingleton exposed maximum face there.

**From all signed ranks to the wall test.** Use $`M=B`$ once. At every $`v\in E_u`$, including prices whose lifts have extra ties, (4) contains $`B W_\sigma=\mathbb R H_k(u)`$. The input cost is $`O(tb^2)`$. In particular the spare-zero lift needs the closed-cone argument. Taking genericity of the lift on faith would leave a gap.

**From the wall test to all signed ranks.** Use $`M=A_\theta`$ on the same supplied smaller witness for the $r$ assignments with at most two positive free signs. The copies see different prices and each copy is charged in full. For every $`w\in C_\sigma`$ each contains the line of $`H_d(x_\theta(u))`$. These $r$ columns form a basis of $`W_\sigma`$. Their leading-bit and leading-pair coordinates with the constant already give an invertible minor by first and second differences. Every other coordinate is quadratic in those leading bits. The cost is $`O(r(L(k)+N_d))`$. This proves (1) without extrapolating from a single patch.

## Fixed witnesses after redesign

Start from any signed-rank witness. Apply the first transformation and then the second. At a generic center **of the resulting graph**, all exposed differences lie in $`W_\sigma`$. Each section contributes its required line and nothing outside the image of $`A_\theta`$ by (4). Equation (3) forces the entire contribution of that copy to equal the one stated line. This handles genericity even when a source price was chosen without reference to the new wires.

For exposed spaces one may collect all maxima of each copy in a sum and compare the sum to itself. Its direction space is the sum of the individual ones, since independently varying a summand in an exposed Minkowski sum gives each difference. Sharing a summand does not affect this face identity. This gives one fixed physical maximum per line. Its local row can be zero.

For actual local rows use [simultaneous mixing](contributors.md#fixed-labels-after-redesign) separately in each section with requested rank one. Compare fixed weighted sums of maxima and their reversed-child twins, with one matrix per section chosen for **all** ternary tables of positive rank. Use the same tie convention at every price. These comparisons create no new exposed directions beyond the span already present, since the twins have the same faces as the original maxima and the two weighted sums are identical as functions. Each designated local row is nonzero at every generic center and lies on its fixed line for that sign. This costs polynomially many further gates. The normalization is existential within the redesign allowance. It does not require every choice of references to give nonzero local rows at the designated labels.

Thus even requiring common directions in a sign's cone cannot force a charge for the number of trees after redesign. **Across signs** the lines still vary at the very same labels. Nothing in (1) bounds the number of such variations by a power of the logarithm of cost.

## What remains

This is a statement about a necessary test. In the [anchor report](../../reports/anchor.md) a contact can require two winning vertices with opposite height parities on the same wire. Here one can double **all raw inputs before any maxima** of a supplied witness, at linear additional input cost. Each exposed face scales by two, all directions are unchanged and all maximum-wire heights are even everywhere. Twice a sum also makes final padding invisible. Even the entire rank test cannot imply a height-parity witness on the supplied graph. This separation supplies no cheap graph satisfying the test.

For a smaller graph with $g$ maxima let $`\mathcal R_j(u,v)`$ be its tied row at maximum $j$ with a fixed coherent convention, zero if strict. The open cost step can be stated on a single family of predecessors. For **all** words $u$, throughout the generic relative interior of $`E_u`$, the table must have at least one nonzero row, all nonzero rows lying on $`\mathbb R H_k(u)`$. A sufficient missing bound is that at most $`2^{(1+\log_2(s+2))^a}`$ words admit this full coverage by one graph of size $s$, for some absolute $a$. It must charge changes of the two child reference slopes through their shared predecessors, even when linear combinations of the same predecessors are sent to all consumers. A small graph covering these entire smaller walls would falsify the proposed exclusion by (1). Restricting to prices from the unit stars does not test this statement. Neither the one-comparison example nor the matching control in [the first test](contributors.md#controls-comparison-and-coverage) gives this bound. No parent minimum-size conclusion or algorithmic transfer follows.

## Attribution and verification

The agreement coordinates are complemented cut coordinates. Compare De Simone, [The cut polytope and the Boolean quadric polytope](https://doi.org/10.1016/0012-365X(90)90056-N), theorem on pp. 71–72, for the basic linear correspondence. The section argument here concerns the simultaneous repetition, the apex, normal cone domains and physical measurements at every price. The [previous checks](contributors.md#controls-comparison-and-coverage) cover signed directions, variable partitions, pair arithmetic and simultaneous choices. The same academic snapshot was searched for cut and Boolean quadric polytope maps, with citations and references under the published DOI and semantic paper search. No separate preprint identifier was resolved for the 1990 paper. Priority and independent review remain open.

[Lean](Section.lean) verifies the two agreement identities, nonnegative block loss, the translated exposed-set and direction-map identities, extension from spanning columns, recovery of the full span, collapse of the rank and the fixed-line intersection. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Identification of the maps with the price restrictions, density and closure, assembly of the physical graph and cost estimates remain written arguments. [Exact replay](sections.py) uses $`d=66`$, $`b=4`$, $`t=16`$, $`k=3`$ and two spares. It checks all 16 block readings, both map identities on the seven coordinate axes for each of 137 sections with spare prices, all 1,096 specified word columns and the common rank-137 minor.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B "$D/sections.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Section.lean")
node graph/github_math.cjs "$D/sections.md"
```
