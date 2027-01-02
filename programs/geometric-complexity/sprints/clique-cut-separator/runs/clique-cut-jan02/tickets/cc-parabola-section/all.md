# Reusing one witness while serving the entire direct table

**Full-table refit.** Start with **any** witness of serving lift size $a$ and product width $b$ for the [unrestricted direct table](../../../../../objective-mixtures/MODEL.md#a-direct-realization-on-the-original-bits) at $`n=24m`$ with $`m=3r+2`$ sufficiently large. Fix the six-type section and the parameters of [the group test](groups.md#statement), with $`3\le h\le m/2`$. There is another full witness at the same $n$ with costs
```math
                   a+O(m^2\log^2(2m)),\qquad b+O(m^2\log^2(2m)).
```
It uses one copy of the original lift and one copy of the original column list in the [contact construction](transfer.md#composing-one-residual-witness-with-comparisons). The following statements concern exactly what those copies see.

* On **all** genuine mixtures in a sufficiently small ball about $Z$, the input to the reused witness depends only on the transversal polynomial $`P=JY`$. This includes all signed literal mixtures at the section scale, of every length, and arbitrary invisible perturbations of the physical pair readings.
* For every grouping in [groups (2)](groups.md#statement) the same input depends only on the residual quadratic $U$ on at most $h$ labels in root order, padded and placed in the **same first positions**. Different physical placements, signs, background weights and decompositions giving identical $U$ have identical terminal readings, including the constant. Even a whole family of different anchors with $`U=0`$ reaches the same $Z$.
* Outside a slightly larger ball the original input passes through unchanged. **All intermediate mixtures are served too.** There is no promise restriction, additional witness for the remaining rows, rounding or fixed assumption on the lift. One can also use the inner construction alone on the entire local table $`L(\mathcal C_m)`$ or $`L(\mathcal T_m)`$, with the same additive cost. On local rows one uses $U$ itself in the first positions on the specified neighborhoods.

At equal terminal inputs choose identical terminal row factors. The original support and all original vertex deficits at those inputs agree. Its full maximizing face occurs in the terminal coordinates of the new support lift. The new physical body can have additional changes of optimizer. It and the new joint factors pay the **original** word losses with the **new** actual deficits at every vertex. The additional comparison slacks can depend on the unreduced input. This gives a concrete way to pay for a continuum of local changes inside one unrestricted witness. It gives no bound on $`a+b`$ itself.

## From a change of readings to a refit

We use [transfer (4)](transfer.md#composing-one-residual-witness-with-comparisons) for a map $`Y\mapsto W`$ given by homogeneous linear forms and positive parts. The same proof applies to the direct reading space. The words are now all physical words, each word loss is a linear functional of the pair array, and the zero word supplies $`\ast`$. Use the entire genuine cone of mask readings, extending the unit table by positive scaling and zero. It suffices to prove two properties.

1. Every genuine $Y$ has genuine $W$.
2. On **arbitrary real** $Y$, nonnegative word losses for $W$ imply nonnegative word losses for $Y$.

There are no imposed guards in this application. A failed check in the map itself will simply suppress the change. If there are $N$ positive parts, the two costs are at most $`a+2N,b+2N`$. For the assertion about maximizing faces, in the support construction take the reverse Lipschitz bounds also over the objectives with each **fixed** original vertex in place of the terminal support. The bounds are finite and work for every original point by convexity. Thus the exact comparison signals minimize the relaxed objective also with any terminal point fixed. For each maximizing terminal point the linear dual with that point fixed attains equality there, giving an optimal lift point. Conversely an optimal dual solution evaluated against the exact signals has to use a maximizing terminal point. This describes the projection of the lifted optimizer set, irrespective of ties or unbounded preimages. The common final positive dilation in the contact proof preserves this description.

## Changing the representative of a polynomial

Here we work in the local signed basis $`1,X_i,X_iX_j`$. A substitution $`\rho`$ links any number of distinct labels $i$ to **kept** labels $`j_i`$ by $`X_i=\sigma_i X_{j_i}`$ with signs $`\sigma_i=\pm1`$. Let $S$ substitute and leave the result in the kept positions, so $`S^2=S`$. Write
```math
                 E=\sum_i (1-\sigma_i X_i X_{j_i}),
```
summing over the links. Then $`SE=0`$. Use either literal cone $`\mathcal K=\mathcal C_m`$ or the pure triple cone $`\mathcal K=\mathcal T_m`$, in the latter case using only even polynomials.

**A signed change inside the cone.** For every coefficient vector $V$ in the appropriate space,
```math
                        2\|V\|_1 E-(I-S)V\ \in\ \mathcal K.            \qquad (1)
```
Indeed put $`x=X_i,y=\sigma_iX_{j_i}`$ and write $`E_i=1-xy`$. For any third sign variable $z$, both $`E_i\pm(x-y)z`$ are four times signed triple indicators, by using signs $`x,-y,\pm z`$. Thus $`E_i`$ is in both cones. With the other factor the target variable itself the two possibilities are zero and $`2E_i`$ up to swapping the signs. For moving a singleton in $`\mathcal C_m`$, use $`E_i\pm(x-y)=(1\pm x)(1\mp y)`$. Move one factor and then the other in any monomial, using at most two such identities and adding the unused nonnegative multiples of the $`E_i`$. This proves $`2E\pm(I-S)e\in\mathcal K`$ for each allowed monomial $e$, including the constant. Take nonnegative multiples by the coefficient magnitudes, with the appropriate sign, and sum. The assertion is independent of the hidden mixture.

Let $`c\gt0`$ be a common scale, $`K=m^2`$, and $`P_0`$ the input of one stage with $`\|P_0\|_1\le Kc`$. For $`0\le u\le c`$ set
```math
 \begin{aligned}
           p&=\min(c,3u,3(c-u)),\qquad z=\min(c,(3u-c)_+),\\[0pt]
           V&=\mathrm{clip}_{[-Kz,Kz]}(P_0),\\[0pt]
           P_u&=P_0+2KpE-(I-S)V .
 \end{aligned}                                                       \qquad (2)
```
Clipping acts separately on every coefficient. At the beginning $`P_u=P_0`$ and at the end $`P_u=SP_0`$. For $`u\le c/3`$ only a nonnegative multiple of $E$ is added. For $`c/3\le u\le2c/3`$, $`p=c`$ and $`\|V\|_1\le \|P_0\|_1\le Kc`$, so (1) applies. For $`u\ge2c/3`$ we have $`SP_0+2KpE`$. The substitutions preserve both literal cones by [the identification calculation](groups.md#paying-for-the-comparisons). Thus throughout, a genuine input stays genuine, and $`SP_u=SP_0`$ holds even for arbitrary inputs. The norm throughout is bounded by $`(3+4m)Kc`$ since substitution cannot increase coefficient norm.

## A continuous choice on all local rows

For a nonzero reading $P$ let $c$ be its constant coefficient in the sign basis. Use $`c_+=\max(c,0)`$ as the flag scale on all inputs. We describe an activity $`v\in[0,c_+]`$ made solely of homogeneous comparisons. It equals $c$ throughout [groups (2)](groups.md#statement) and vanishes unless the grouping is safe to use. It may be further reduced by an external cap in the raw construction below.

Use the computations in [groups](groups.md#paying-for-the-comparisons) with this scale. Include the following scalar slacks.

* Include $`m^2 c-\|P\|_1`$. For each possible edge include $`\max(\gamma c/4-\widehat d_{ij},\widehat d_{ij}-\gamma c/2)`$. If these are positive, the edge flags are exactly discrete, and all selected edges have weight at least $`\gamma c/2`$.
* Include the flags for existence of a nonisolated label, agreement of root indices and opposition of parity on every selected edge, the component count and at least two nontrivial components. These are true at level $`c_+`$ and false at zero once the preceding edge flags are discrete. Include the slacks for the incident magnitudes at the chosen nonisolated label to be at least $`\gamma c/2`$, skipping its diagonal with a true flag. This test precedes reading the signs.
* Include $`\gamma c-\|P-\widehat A\|_1`$, where $`\widehat A`$ is the reconstructed anchor.

Take the positive part of the least slack, multiply by $`16/\gamma`$, and cap at $`c_+`$. On the desired neighborhood each slack is at least $`\gamma c/16`$. Indeed a nonnegative quadratic has each coefficient bounded by $c$ and at most $`1+m+\binom m2\le m^2-1`$ entries for $`m\ge6`$. With $`\xi=\|P-A\|_1`$ the weight errors are at most $`18\xi/m\le3\xi`$, the sign-reading errors at most $`\xi`$, and the reconstruction error at most $`73\xi`$. Here $`\xi\le\gamma c_0/128`$ with $`|c-c_0|\le\xi`$, using the anchor constant $`c_0`$. These estimates give the asserted margins. If the activity is positive on any other input, all discrete choices are valid and the proof of [groups (6)](groups.md#why-a-hidden-grouping-is-visible) gives strict positivity of $P$ on every word outside the returned signed grouping. The activity is zero at the origin.

Use three consecutive stages of (2), feeding the result of one to the next. For stage $`j=1,2,3`$ use $`u_j=\min(c_+,(3v-(j-1)c_+)_+)`$. When $`v\gt0`$, $`c=c_+\gt0`$. At most one stage is strictly intermediate and the preceding complete substitutions can only decrease norm. Inactive stages are identities regardless of their input norm.

1. Substitute every nonroot by its signed copy of the root as in [groups](groups.md#paying-for-the-comparisons). All assignments on the roots are represented on the grouped words. If the stage output is nonnegative, restriction by $S$ and strict positivity away from the grouped words prove nonnegativity of the input.
2. With all surviving labels now at roots, move the ones among positions $`1,\ldots,h`$ to free positions above $h$, in order. There are enough since $`m\ge2h`$ and at most $h$ roots. This is another substitution, with positive orientation. It changes only labels whose destinations are unused in the incoming polynomial.
3. Move every surviving label to its slot in $`1,\ldots,h`$ indexed by **original root order**, again into unused positions.

In either move, every assignment of the previously used labels extends to a word respecting the new links. Hence $`SP_u=SP_0`$ suffices for the sign implication, including during the change. This proves both transfer conditions for the local table, including at intermediate activities. The resulting map is denoted $`U(P,v)`$. It returns $P$ when $`v=0`$, and at full activity only the terminal polynomial in the common positions.

For the comparison count, compute the ordered moves using prefix counts, equality of indices scaled by $`c_+`$ and selection. This takes $`O(m^2)`$ operations even when each pair of positions is tested. The coefficients of $`pE`$ use selection of $p$ by the link and sign flags. For $`SV`$ transport the two coefficient axes by the [sorted-key construction](transport.md#the-remaining-terms) as in [groups](groups.md#paying-for-the-comparisons). Occupied keys are integer multiples of $c$ and the bound on total transported magnitude in one column is $`Kc`$. These tests cost $`O(m^2\log^2(2m))`$ per stage. All selection formulas use clipping by nonnegative flags. In particular if $`v=0`$, $`p=0`$ and $`V=0`$, they produce zero changes even on ill-formed intermediate flags. Zero transported values stay zero under arbitrary comparison keys. Thus the description uses no discontinuous case choice on the original input. On arbitrary active inputs we also have $`\|U(P,v)\|_1\le(3+4m)Kc`$.

## The kernel in physical coordinates

Use the mass $M$, center $Z$, pair coordinates $Y$, transversal map $J$ and section $T$ of [transfer (2)](transfer.md#the-local-price), including the linear basis conversion for the sign convention. Write $`K_R`$ for the real cone of genuine mask readings, with $`R=2m`$. The center has **positive coefficients on a spanning set for $`\ker J`$**.

Here are the details. Each of the six nonfiller pattern types has positive weight with **every** possible filler completion, and the resulting mask readings have zero transversal loss. First use uniform completion. The filler-symmetric space is determined by the mass, the singleton readings on nonfillers and pair readings between them. The nonfiller patterns of sizes zero through two with uniform completion span it, by triangularity in these coordinates. Among these, a marker, two markers, a marker and endpoint or a whole pair already occur at the center. The empty pattern, single endpoints and two endpoints of distinct pairs reduce by the [moment trades](../cc-parabola-overlap/section.md#two-trades-suffice) to the patterns of just zero endpoints of size at most two, modulo the span of center patterns. Those remaining patterns map to a basis under $J$. Thus the symmetric part of the kernel is spanned.

For the other directions, take a pair functional $z$ annihilating **every completion** in the center. Fix two fillers $`x,y`$. Exchanging them at a given nonfiller pattern $A$ gives
```math
        \sum_{i\in A}(z_{ix}-z_{iy})
          +\sum_{f\in B}(z_{fx}-z_{fy})=0
               \quad (|B|=R-|A|-1),
```
where $B$ is any set of other fillers of that size. Varying $B$ with one marker as $A$ shows that $`z_{fx}-z_{fy}`$ is a constant $d$ on the remaining fillers, since there are at least $`R+2`$ fillers. Each marker difference is then $`-(R-2)d`$. Using two markers gives $`2(R-2)d=(R-3)d`$, so $`d=0`$. Using a marker and endpoint gives zero for every endpoint difference as well. The functional is therefore invariant under all filler permutations. It vanishes on the symmetrization of every kernel vector by the preceding paragraph, hence on the vector itself. This proves the span assertion by annihilators.

In particular for some finite $`\beta\gt0`$ depending only on the section,
```math
    \beta Z-(I-TJ)V\in K_R\qquad\text{whenever }\|V\|_1\le1.          \qquad (3)
```
For each signed coordinate vector expand its projected kernel component in the spanning patterns. One common multiple of the center absorbs all negative coefficients in this finite list, and convexity covers the ball. This existence argument needs no basis expansion in the lift.

## Keeping all physical rows

Here is the map on the original pair space. Put $`P=JY`$, $`M_+=\max(M,0)`$ and $`\epsilon=\|Y-MZ\|_1`$. Choose a common $`\delta\gt0`$ small enough for the following properties when $`M\gt0`$ and $`\epsilon\le2\delta M`$.

* Every pair stays positive. Each nontransversal cut loss stays positive. This follows from strictness at $Z$ and finiteness. Thus all words in the other three modes have nonnegative loss by their singleton and pair expressions, including any identically zero ones.
* We have $`\epsilon\le M`$ and $`\|P\|_1\le M`$, since $`JZ=0`$. For every genuine $Y$, $`MZ+T(P)`$ and $`MZ+T(U(P,v))`$ are genuine for every permitted activity above. In fact $`P\in\mathcal C_m`$ for every such $Y$. The norms of both polynomials are bounded by $`(3+4m)K\|J\|\epsilon`$ using the induced norm, and both are in that cone. The [uniform section radius](transfer.md#the-local-price) after the fixed basis change suffices by shrinking $`\delta`$. All these choices precede the original witness.

Use the same transition as in (2), now to erase the kernel component of the physical readings. Put
```math
 \begin{aligned}
  u&=\min(M_+,(2M-\epsilon/\delta)_+),\\[0pt]
  p&=\min(M_+,3u,3(M_+-u)),\qquad z=\min(M_+,(3u-M_+)_+),\\[0pt]
  V&=\mathrm{clip}_{[-z,z]}(Y-MZ),\\[0pt]
  Y'&=Y+\beta pZ-(I-TJ)V .
 \end{aligned}                                                       \qquad (4)
```
Always $`JY'=P`$. For $`u=0`$ this is the identity, even on arbitrary signed arrays. At positive $u$ a genuine input stays genuine. In the first third just add the nonnegative multiple of the center. In the middle third use (3) with $`\|V\|_1\le\epsilon\le M`$ and $`p=M`$. In the last third $`V=Y-MZ`$ and $`Y'=MZ+T(P)+\beta pZ`$, so use the chosen radius. In particular when $`\epsilon\le\delta M`$ with positive mass we have $`Y'=MZ+T(P)`$.

Take the activity computed in the local construction, capped further by $`(2M-2\epsilon/\delta)_+`$. The final reading is
```math
                          W=Y'+T(U(P,v)-P).                          \qquad (5)
```
When $`v=0`$ this leaves $`Y'`$ unchanged. When $`v\gt0`$, necessarily $`M\gt0`$ and $`\epsilon\lt\delta M`$, giving exactly $`MZ+T(U(P,v))`$, genuine on every genuine input. At $`\epsilon\le\delta M/2`$ the external cap is at least $M$ and therefore inactive. On all unit mixtures in that ball the only input to the old block is consequently $`Z+T(U(P,v))`$ with activity determined entirely by $P$. For $P$ on the smaller grouped neighborhoods this is the claimed common placement. The section radii can be chosen so that every boxed direction, including every signed length and their sums, occurs within that ball. At zero mass the genuine zero input stays zero.

Finally on arbitrary real $Y$ assume all direct word losses at $W$ are nonnegative. If $`u=0`$ then also $`v=0`$ and $`W=Y`$. Otherwise the nontransversal words and the other modes are already safe by the radius conditions. On transversals $`JW=U(P,v)`$, so the sign implication for the three local stages certifies $`P\ge0`$ pointwise. This proves the needed implication, including boundary signs. Equations (4) and (5) cost only another $`O(m^2)`$ comparisons. The new witness therefore serves every direct row and vertex with the claimed costs.

## Scope and checks

The construction reuses the whole incoming price and can leave large costs on the unchanged rows. In particular it does not remove the [two-control obstruction](weak.md#adverse-test-on-the-exposed-face). The simultaneous sharing concerns the terminal data and comparison cost. It does not assert that the entire new factorization is constant on fibers or that one original vertex wins along all perturbations. The conditional redesign in [the earlier base-change comparison](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-descent-bases/reuse.md) uses separate lifted blocks for different levels. Here the continuous changes of representatives in the two kernels allow one terminal block and no second full block on the untouched rows. All radii, weights and dilations are nonuniform real constants. No coefficient precision or generation guarantee is used. No restriction on the signed grid, free region or optimized positive shift enters this direct argument.

[Buffer.lean](Buffer.lean) proves the signed single and pair identities and the finite conic absorption rule used in (1). Its three trust-zero reports give only `propext`, `Classical.choice` and `Quot.sound`. [buffer.py](buffer.py) checks that the center masks are tight and finds kernel ranks $`146,265,419`$ at $`m=3,4,5`$ by nonzero integral minors modulo $`101`$. The right inverse $T$ gives the matching dimension upper bound. It also checks 11,200 word values across the three literal stages, including phases inside the coefficient clipping intervals, and the endpoint restrictions. These tests do not prove the general rank argument, the lift comparison or any lower bound. The general claims and resource bounds are author deductions.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-section
python3 -B "$d/buffer.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Buffer.lean")
```
