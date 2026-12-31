# Forcing the mixed coefficients at every first mask of an exact pair

**DESIGN · [recourse](../../../../../../OBLIGATIONS.md) · author construction.** The high grouping cost of [masks.md](masks.md) at `3a10b90e19c320910981965abd846adec9f95f46` occurs on genuine all-price lifts. At **every first mask**, every optimal dual at a cumulative payload price uses exactly the prescribed coefficients on the new block. A separate argument handles the remaining old terms. With a point base even arbitrary terminal choices, arbitrary preimages and subsequent simultaneous solution of the full zero equations leave the obstruction intact. The point example has expensive positive width.

For any starting pair this is a replacement at total cost $`3a+b+O_\alpha(D)`$, where $`0\lt\alpha\le1`$ is fixed. For general $Q$ we obtain the full grouping cost on a specified family of common preimages and quantify what can be lost for other choices. This is a counterexample to a bound on coefficient appearances on a supplied list. The example uses $`\Theta_\alpha(dm)`$ positions at one stage. It does not rule out using other stages, optimizing the physical presentation, or inferring a bound on the size of a *small* active set.

## 1. Price coordinates and an outer lift

Use the [brief](../../../../SPRINT.md), all $d$ first-mask bits and $m$ payloads with the ordinary first register. Write $`F_{A,p}`$ for the linear price on the $`D=n(n+1)/2`$ output coordinates obtained from $`T(T+1)/2-Ty_p`$ with $`T=A\cdot x-u_1`$ and bit squares linearized. Its true target minimum is zero. Let
```math
                  (\mathcal F z)(A,p)=F_{A,p}\cdot z .
```
Use $`\mathcal W,U,S_A`$ from masks.md, Section 3, with width $F$ for $U$. We have $`\mathcal Fz\in\mathcal W`$. The only interactions between two different blocks of the mask have form $`A_iA_j`$ with coefficient independent of $p$. The other terms involve at most one block. Use the outer lift
```math
                 O=\{z:\mathcal F z=U y,\ y\ge0\}.                    \qquad (7)
```
The vector $y$ denotes lift coordinates here, separate from the payload bits. Keep equations free. It suffices to keep a basis of any finite list of them. We need the following facts from the proof of masks.md.

* The column space of $U$ is $`\mathcal W`$. The columns outside $`S_A`$ are a basis of the kernel of evaluation $`f\mapsto(f(A,p))_{p=1}^m`$ in $`\mathcal W`$.
* In particular **one** column of each four-column cross-block group is in that basis. Its coefficient on its own quadratic monomial is one. No other surviving column supplies that monomial.
* The first $m$ columns of $U$ represent arbitrary constants depending on $p$. In the physical output, putting one unit on the product of the weight-one first register bit with payload $p$ realizes the same constant column. Write $`e_p^0`$ for that direction.

## 2. A common summand reserving space for every target word

Let $`\theta_{i,0},\theta_{i,1}\ge0`$ with $`\theta_{i,0}+\theta_{i,1}=1`$. Put
```math
 B(\theta)(A,p)=\sum_i\theta_{i,1-A_i},\qquad
 Z=\{z\in[-J,J]^D:\mathcal F z=U y + M B(\theta),\ y\ge0\}.         \qquad (8)
```
The parameters $`\theta`$ are existential. The cost is $`z_0=2D+F+2d`$. Choose $M$ sufficiently large as below and then $J$ sufficiently large for the anchors in Section 3 to lie strictly inside the cube.

**Claim.** $`Z+C_n\subseteq O`$. It suffices to decompose
```math
              M|A\triangle V|+F_{A,p}\cdot c
```
in $U$ with nonnegative coefficients for every deterministic endpoint mask $V$ and binary word image $c$. Use any distribution with the marginals $`\theta`$, then convexity for general $c$. All choices can be made on columns once and for all.

For fixed $`V,c`$ the term $`F_{V,p}\cdot c`$ is a nonnegative constant column contribution. The remaining function vanishes at $`A=V`$ for every $p$. In the inactive basis, the coefficient of $`L_{ij}^{V_i V_j}`$ is exactly $`x_i x_j\ge0`$ since this is the common coefficient of $`A_iA_j`$ in the elementary target loss. After subtracting these terms there is one function per block, vanishing at that block's end pattern. On a block with end pattern $v$ its values for $`a\ne v`$ are $`M|a\triangle v|`$ plus a vector independent of $M$. Multiplication by $`H_{B,v}^{-1}`$ gives a strictly positive leading vector by construction. A finite choice of $M$ suffices for all blocks and all words. This proves the claim. It includes every losing cross.

## 3. A cheap set of points detecting the possible facet normals

For singletons $i$ put
```math
     g_i=E_{u_{1,1}}/2+E_{x_i u_{1,0}},\quad e^0=\sum_p e_p^0,\quad
     b_{i,c}=(2c-1)g_i+e^0/2 .
```
The register bits indicated have weights two and one respectively. The direction $`g_i`$ from [REGISTER](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4` has price $`1/2-A_i`$. Thus $`\mathcal F b_{i,c}=[A_i\ne c]`$. Let
```math
 h_{ij}^{ce}= E_{x_i x_j}+(1-2c-e)E_{x_i}+(1-2e-c)E_{x_j}
                    +(c+e+ce)e^0 .
```
Since $`\mathcal F E_{x_i}=A_i`$ we have $`\mathcal F h_{ij}^{ce}=L_{ij}^{ce}`$. Take the following set $K$ of outputs, using $P$ for the number of cross-block pairs.
```math
 z=2M\sum_{i,c}\theta_{i,c} b_{i,c}
            +\sum_{i,j}\sum_{c,e}\eta_{ij,ce} h_{ij}^{ce}.           \qquad (9)
```
Here and below $`(i,j)`$ in these sums runs over the cross-block pairs with $`i\lt j`$. Use the singleton probabilities in (8) and nonnegative pair probabilities with the prescribed two marginals. This costs $`k_0=2d+4P`$. We make no assumption of a joint law for the pairs. There is no need to pay for a vertex list of $K$. At deterministic singletons $V$ write $`z_V`$ for the resulting point. In particular
```math
       F_{A,p}\cdot z_V=2M|A\triangle V|+\sum_{i,j} L_{ij}^{V_i V_j}(A).
```

Every point in (9) lies in $Z$. Reserve $`M B(\theta)`$ in (8). The remaining $`M B(\theta)`$ can be expanded just in the pattern groups of $U$. Average the positive coefficients for block distances with respect to the product of the singleton laws in each block. Separately put $`\eta_{ij,ce}`$ on the indicated quadratic columns. Choose $J$ strictly larger than all coordinate magnitudes on this compact $K$.

At $`z_V`$ the coefficients so obtained are strictly positive on **every column outside $`S_V`$**, including the one cross-block position per pair. They are zero elsewhere. The same holds in (7) by using twice the distance amount there. For any output direction $w$ with $`F_{V,p}\cdot w\ge0`$ for every $p$, subtract these $m$ evaluation values from $`\mathcal F w`$ using the first $m$ columns of $U$. The rest is an arbitrary signed combination of the inactive basis. Thus a small positive multiple of $w$ is feasible from $`z_V`$ in $Z$, keeping the reserve fixed. The same applies in $O$. Conversely, each $`F_{V,p}`$ has its minimum zero there. By the polar cone description of finitely many linear inequalities, the cone of minimizing normals there in either body is exactly
```math
                    \mathop{\rm cone}\{F_{V,p}:1\le p\le m\}.       \qquad (10)
```

If some singleton is random, the used columns in (8) already span **all** of $`\mathcal W`$. Indeed choose one positive-probability pattern per block. This supplies all additive block functions vanishing at the chosen tuple. A block with two possible patterns also supplies, using the second pattern, arbitrary evaluations at the first pattern for all payloads. This fills the missing constants. In each cross-block group at least one positive coefficient supplies its leading monomial, independent of whether the pair choice matches the chosen tuple. Therefore short steps in every direction are possible and the point is interior in $Z$. In particular $Z$ is full dimensional. This is why locally consistent pair probabilities suffice in (9).

## 4. A presentation correct at all prices

Start with arbitrary real lifts of $`Q,R=Q+C_n`$ of sizes $`a,b`$. Add $Z$ to both bodies. Present the negative body $`Q+Z`$ directly at cost $`a+z_0`$. Write $`P_+=R+Z`$ for the positive body. It is full dimensional. By Section 2 it is contained in $`Q+O`$.

Every facet of $`P_+`$ meeting $`Q+K`$ holds on $`Q+O`$. Indeed if the minimizing normal $w$ of this facet wins at $`q+z`$ there, use the decomposition $`q+z+0`$ with $`0\in C_n`$. Each summand wins separately. The point $z$ cannot be interior in $Z$, so (10) implies $w$ is a nonnegative combination of $`F_{V,p}`$ for one $V$. The minimum on $O$ is therefore zero, attained at $`z_V`$, equal to the sum of the minima on $Z$ and $`C_n`$. The minimum on $Q$ is retained in full. In particular we do not sum independent minima on $Q$ at the individual prices of the combination.

All other facets have positive margin on the compact set $`Q+K`$. For some $`\epsilon\gt0`$ we consequently have
```math
 P^+=\mathop{\rm conv}\big(P_+\cup(Q+K+\epsilon[-1,1]^D)\big),
 \qquad P_+=P^+\cap (Q+O).                                        \qquad (11)
```
Use a convex hull formulation in the first block, with the product for $`P_+`$. In the second block use a copy of the negative **old** lift and (7). Equate the outputs. For the convex hull use two nonnegative weights summing to one, homogenize the equations, inequalities and affine projections of each part with its weight, and sum the outputs. At weight zero, any homogeneous feasible direction projects to zero by boundedness of the corresponding projected polytope. Thus unbounded fibers do not change the accounting. Replace inequalities identically tight on the convex hull lift by equations. The positive width is at most
```math
          b+z_0+a+k_0+2D+2+a+F .
```
The total width is at most
```math
           3a+b+2z_0+k_0+2D+2+F=3a+b+O_\alpha(D).                   \qquad (12)
```
This need not preserve the finite cap $`n^3`$. For a starting sequence of benchmark size the resulting cost is still of benchmark order and eventually under the cap. For an arbitrary starting pair use (12). No cheap starting sequence is asserted.

This step adapts [CUT's strict witness construction](../pr-cut/tree.md) at `ccce4970c54d260cbc3976499780eff5c6a56ade`. Here one inexpensive set deals with exponentially many **first** masks, using the common Hessian and the small block size. CUT's prescribed-tree bound has different quantifiers and covers all stages of those trees. Our bodies remain exact on the entire register tree and at every other objective. The forcing statement below concerns the first stage. Dropping the first block of (11) would lose exactness. For example $`-E_{y_1y_2}`$ is unbounded below on $`Q+O`$ since the payload-pair coordinate is invisible to (7), whereas $`P_+`$ is bounded.

## 5. Support and actual coefficients are different claims

Fix any first mask $A$ and any cumulative price in its payload steps. Write $`w=\sum_p\lambda_p F_{A,p}`$ with the actual nonnegative weights, zero for future steps. The minimum on $`P_+`$ is $`\min_Q w`$ since $`z_A`$ and the zero word attain zero on the additions. Let $`\gamma`$ be the vector of dual multipliers on the $F$ nonnegative coordinates in (7), for **any** optimal dual of (11). There are two other blocks, the auxiliary old $Q$ copy and the convex hull lift.

**Strict slack.** Take a minimizer $q$ on $Q$ and use $`q+z_A`$. The output is interior in $`P^+`$ since $`\epsilon\gt0`$. It has a preimage strict on every remaining inequality of the convex hull lift. Indeed average one strict witness per inequality and mix that point with a preimage of an output slightly beyond the desired interior output. This works with unbounded fibers. On the other side use the preimage from Section 3, strict on every slot outside $`S_A`$ of $O$. Nonnegativity now forces the entire convex hull multiplier to vanish, and $`\gamma`$ to vanish outside $`S_A`$. The anchor is used only to test optimal duals, so it need not win a later closing or continuation price.

**Free equations and the values on the support.** There is a feasible preimage in (11) with *all* coordinates of (7) strictly positive. Average the anchor decompositions over every mask. Each pattern position and each cross-block position is positive at some anchor. Add a small positive multiple of $`\sum_p e_p^0`$ to the output of this averaged $Z$ point. This stays in $Z$ by taking the same increment on its constant columns, with the cube bounds still strict. Fix any old $Q$ point and add it, using the zero target word. This gives the claimed common witness.

For every $`v\in\ker U`$ perturb these positive coordinates alone by a small multiple of $v$. This keeps the output and every equation fixed. The optimal dual identity on the two preimages implies $`\gamma\cdot v=0`$. Consequently $`\gamma\cdot y`$ factors as a linear functional on $`U y\in\mathcal W`$. It annihilates $`\mathcal W_A`$ by strict slack and the inactive basis, **including the common Hessian directions**. Thus
```math
          \gamma\cdot y =\sum_p c_p (U y)(A,p)
                    \quad\text{on the whole coordinate space}.       \qquad (13)
```
To identify $`c_p`$, keep the old preimage fixed at the averaged witness and vary the same constant column $p$ together with the output along $`e_p^0`$. Small steps remain in $Z$, hence have preimages in $`P^+`$. The convex hull multipliers are zero. The price change per unit is $`\lambda_p`$, so $`c_p=\lambda_p`$. We have proved
```math
                   \gamma_\ell=\sum_p\lambda_p U_{A,p;\ell}.         \qquad (14)
```
In particular the successive signed differences are exactly $`-U_{A,p;\ell}`$ on these coordinates, and the combined positive support is exactly $`S_A`$ there. This uses all first masks before any path is chosen. For a different formulation the strict witnesses and the kernel argument would have to be proved anew.

**Old duals.** By fixing $`z_A`$ and varying the old preimage over its full feasible set, the remaining old multiplier times its slack vector reads exactly $`d_w^Q(q)`$, the old loss above minimum at price $w$. The old individual coefficients need not be unique. They and the $a$ old positions are kept. There is no assumption on their sizes.

## 6. Terminal choices and a residual price

At each child use any fixed continuation and any negative terminal optimizer in $`Q+Z`$, written $`q_V+z'_V`$ by its product preimage. Both components win the corresponding successive minima. In the positive lift use the output $`q_V+z'_V+c`$ for **each** word $c$, including the matched grid of Section 1 of masks.md. In $`Q+O`$ keep one old preimage of $`q_V`$ for that leaf and take any (7) preimage of $`z'_V+c`$. Use arbitrary preimages on the exact side of (11). Make these choices before any comparisons, the same across every crossing and objective.

Then every old mixed row is zero, although its raw loss may be large. On (7), taking mixed differences of the equations gives the table of masks.md, including the sign in (1). The terms at the matched first mask vanish individually because $`z'_V`$ wins every successive payload there. To see this directly, (8) gives nonnegative elementary readings and $`z_V`$ is a common zero. Thus all $U$ responses are forced by (3) of masks.md. If an affine grouping also uses old positions, project its coefficient vectors to the $U$ positions. They still span all the required coefficient columns there and the functions are unchanged. Hence the full bound (6) applies. The same reasoning works for the abstract simultaneous equations if the old mixed rows are kept at zero.

**Point.** Start at $`Q=\{0\}`$ with no old inequalities and take the genuine positive simplex over all $`2^n`$ words. The construction then works for **every** choice of terminal optimizers, continuations, lifted words and optimal duals. Any simultaneous solution on the same active sets must give (3) on the $U$ slots. The supplied positive simplex is exponential, so this is an unconditional all-price control outside the cheap regime.

**Arbitrary preimages for general $Q$.** An alternative positive preimage could use a word-dependent point of $Q$ in $`Q+O`$. For one data index $i$ let $`L_i\subseteq\mathbb R^m`$ be the span of row $i$ of all old auxiliary mixed response matrices, over all masks. Put $`r_i=\dim L_i`$. Work modulo this space on row $i$. Equations (1) and (14) and the diagonal zeros still hold there with just the $U$ part. The inactive basis gives **exactly** (3) in the quotient. This is also valid for any simultaneous re-solution of the mixed equations, using the $`L_i`$ of that solution.

For each full block failing the indicator test in masks.md Section 4 choose $`v_*,i`$ there. The charge for that block alone is at least
```math
                  (m+1)\left\lfloor\frac{m-r_i}{r_i+1}\right\rfloor . \qquad (15)
```
Indeed at $`v_*`$ the list must supply $`m-r_i`$ independent outputs in the quotient. Select these members. For any $`r_i+1`$ of them, suppose their union of block supports contains at most $m$ positions. Weight the coefficient vectors by the $`c_v`$ from masks.md (5). The weighted vectors remain independent because restriction to pattern $`v_*`$ still gives independent projected outputs and $`c_{v_*}\ne0`$. Their images under the matrix of rows (3) lie in $`L_i`$ by affineness. But this map is injective on at most $m$ positions by the choice of the matrices. This contradicts $`\dim L_i=r_i`$. Grouping the selected members in disjoint batches proves (15). The block charges sum because these slots are distinct. The numbers $`r_i`$ themselves cannot be added as physical costs.

This loss is real. Take $`Q=C_n`$ with simplex preimages and its genuine product with $`C_n`$ on the positive side. Use $`q_V=0`$ and any terminal $`z'_V`$. On the positive side one can instead put the entire word $c$ into the old $Q$ and keep $`z'_V`$ fixed in $O$. The outer mixed responses are now zero. The old simplex includes the singleton-data and unit-payload word coordinates, whose row $i$ differences supply all $m$ coordinate directions, so $`r_i=m`$. Both starting presentations are expensive. This tests the loss of the inference on the new positions. It says nothing about the minimum cost for an arbitrary cheap starting pair.

## 7. Which function test survives?

The supervisor's [response space estimate (2)](../../reports/2026-12-31-143400-response-spaces.md) at `473a023e0ac75430cdec11096241aa13a53b2979` admits a different accounting. **This construction is cheap for that test at the root** on the specified common preimages, and in the point case on all of them. Announce one space spanned by the pattern indicators of all blocks. Its dimension is at most $`1+\sum_B(2^{|B|}-1)=O_\alpha(d)`$. Use the active positions of $U$ as singletons and the identity payload change. All old mixed responses are zero, and (1) supplies the entire payload space. The cost weighted by dimension divided by $d$ is $`O_\alpha(|S_A|)`$ at every child. No analogous uniform statement on later parents is proved. With arbitrary $Q$ preimages, (15) refers only to the affine grouping test. It gives no bound on the dimension of a common scalar function space.

[JOINT's pinning construction](../pr-joint-02/pin.md) at `04fdef1f5e4159443e8f45184201e1e46ea0b3d8` instead changes positions and their payments on the negative side. Our claim concerns a positive list with forced coefficients. It is not invariant under changing the list. For example the $`H_{B,v}`$ could be chosen as identity matrices in the factor construction with the same target and with slack reserves still sufficient. Even on the **same bodies**, replacing the block columns of (7) by the indicator basis preserves the projection in (11) after intersection. In fact the new cone contains the old one and still implies all elementary inequalities needed at the touching facets. The new coordinates can sum all contributions at a given local pattern and payload. With the canonical decompositions and natural multipliers, one affine vector per block and payload then suffices at cost $`O_\alpha(dm)`$ at this parent. To see this, at start $A$ use the coefficient row for that block and payload only. At end $V$ the matched pattern gives zero and every other pattern reads precisely the corresponding data differences in the block. Common quadratic and constant positions have zero mixed readings and can be included as singletons to complete the coefficient spans. Thus charging (6) as a number of inequalities preserved by all redesigns would fail.

The convex hull construction uses the argument of [CUT's reserve test](../pr-cut/reserve.md) at `ad741bb0515dc70bffd16200c2a55e0a8d76ffed`. [Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1) state the Balas formulation for two nonempty polytopes. Section 4 gives the argument with unbounded fibers. The [published version](https://doi.org/10.1007/s10107-018-01358-9) is cited for identification only. In the snapshots listed in masks.md both identifiers returned seven S2AG citations and no references, with no Crossref-to-arXiv links. A partial OpenAlex update of 30 December returned nine citations. Coverage is incomplete and priority open.

**Checks.** [Exposure.lean](Exposure.lean) proves the kernel test from a feasible displacement, the implication from annihilation, the inactive basis condition and constant-column values to coefficient uniqueness, and the two elementary price expansions. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact arithmetic](exposure.py) uses [the same small mixing tables](masks.py) and tests 262,144 crossed readings, all 16 inactive bases including common quadratic columns, and spanning at fractional marginals with 56 positive slots. The latter check uses equal singleton marginals with opposite bits on every cross-block pair. The geometry, rank application, cost, residual and asymptotics are hand arguments. There is no independent review of this construction.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design-02
python3 -B "$d/exposure.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exposure.lean")
node graph/github_math.cjs "$d/exposure.md"
```
