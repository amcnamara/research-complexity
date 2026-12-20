# Local certificates for overlapping higher-order interactions

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Fixed orientations](i20-depend-orientation.md) at `dbcc5b19e`, [independent check](i20-check-orientation.md) at `08ed8bf3b` · [Typical-exterior counterexample](i20-depend-typical.md) at `9b94cee65`. This is an author derivation with partial formal checks. Priority and independent verification of this extension are open. Class obligations are unchanged.

## What survives dependence

A local certificate specifies outside sites whose values force the **orientation, gap and floor** of a conditional table. The rest of the table may still depend on all other variables. If linearly many distinct higher-order interactions have short certificates on target mass above the desired TV error, any mixture of lower-order visible laws attaining that error needs exponentially many components. The interactions can overlap. Neither the target nor the individual competitors need a degree bound.

The [MIX product argument](i20-mix-order.md) supplies the needed premise at every fixed order $`d\ge2`$ on finite alphabets. The proof below separates that input from the transfer to interacting targets. For binary triples the earlier [family 442 result](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md) suffices independently. The [coordinator theorem](i20-reveal.md) covers a different regime with influence bounds on both sides.

### Setting and product premise

All $n$ sites are visible, with at most $q$ letters each. The target $P$ is positive. Each competitor component is given by arbitrary factors on at most $`d-1`$ sites, for fixed $`d\ge2`$. All cross interactions of this order are allowed, with no strength or degree restrictions. A competitor $Q$ mixes $K$ such laws. The component label is its only hidden variable. Zero-factor laws with positive partition function and limits of positive components are allowed. No description or running-time cost is imposed.

For a set $B$ of $d$ sites choose two distinct ordered letters at each site. The resulting signed array $`\sigma`$ on joint words equals $`(-1)^{|u|}`$ at the face word indexed by $`u\in\{0,1\}^d`$ and zero elsewhere. Swapping a pair reverses the sign. Write $`p_B(\cdot\mid z)`$ for the full conditional given the exterior. A witness at exterior $z$ means that for the chosen $`\sigma`$,

```math
\min_v p_B(v\mid z)\ge s,\qquad \sum_v \sigma(v)\log p_B(v\mid z)\ge g, \qquad s,g\gt 0. \qquad (1)
```

The minimum is over all cells. Any lower-order law has zero alternating log sum on a positive row. We use the following product premise at constants $`s/2,g/2`$.

> For every product of $m$ independent $d$-site blocks, each with floor $`s/2`$ and a signed face contrast at least $`g/2`$, its affinity to any one visible order-at-most-$`d-1`$ law is at most $`C_*e^{-c_*m}`$. The constants $`C_*\ge1,c_*\gt 0`$ are uniform over the rows and chosen faces.

### Product input from MIX

We apply the [MIX strip argument](i20-mix-order.md) in the following form. Independent verification is pending. Put $`D=2^d`$ and $`s_0=s/2`$. For a product $U$ and positive component $R$, let $`\Delta_i\ge g/2`$ denote the oriented contrasts. On $`0\le\Re z\le1`$ set

```math
A(z)=\sum_x U(x)^{1-z}R(x)^z,\qquad J(z)=\frac{s_0}{D}\sum_i\left(1-z-\frac{\sinh((1-z)\Delta_i)}{\sinh\Delta_i}\right).
```

Hölder gives $`|A|\le1`$. On the left boundary use the expectation under $U$ of $`\exp(it(\log R-\log U))`$. Independently in each block use a uniform face word with probability $`D s_0`$ and otherwise a residual word from the remaining masses after subtracting $`s_0`$ on the face and normalizing. If the residual is empty that branch is absent. Condition on the mask and residual words. The phase still uses the **original** $`\log U`$. Group free bits into $d$ independent uniform strings by position within their face, one site of each color per active block.

Each local factor of $R$ contributes a phase omitting at least one entire color. The normalizing constant contributes only a constant phase. Assign it to one such color. In that color's Cauchy–Schwarz step, first average over the color, remove its assigned modulus-one factor outside the inner average and square using Cauchy–Schwarz over the remaining variables. Expanding introduces an independent second string of that color and conjugates the second copy. Iterating over colors removes all competitor phases. The absolute conditional average raised to power $D$ is at most the expected alternating product of the $U$ phases on the resulting box. It factors over active blocks. In block $i$ the alternating sum vanishes unless the two bits of every color differ, an event of probability $`1/D`$. Then it equals $`\pm\Delta_i`$ equiprobably. The resulting factor is $`1-(1-\cos(t\Delta_i))/D`$. Take the root of order $D$, use $`(1-y)^{1/D}\le 1-y/D`$ and average over independent activations. Hence

```math
|A(it)|\le\exp\left(-\frac{s_0}{D}\sum_i(1-\cos(t\Delta_i))\right).
```

On the left boundary $`\Re J`$ cancels this exponent and on the right it vanishes. The function $J$ is bounded on the strip for each finite instance. Apply the maximum modulus principle to $`A(z)\exp(J(z)+\epsilon(z^2-1))`$ on increasingly tall rectangles. The vertical edges have modulus at most one, and the extra factor gives decay on the horizontal edges. Let $`\epsilon\downarrow0`$ at $`z=1/2`$. This gives

```math
\mathcal A(U,R)\le\exp\left(-\frac{s_0}{2D}\sum_i\left(1-\frac1{\cosh(\Delta_i/2)}\right)\right).
```

In particular $`C_*=1`$ and $`c_*=(s_0/(2D))(1-1/\cosh(g/4))`$ work. Continuity extends the inequality to limits, including factors with zeros by approximating each factor with positive ones. This verifies the product premise in the stated scope.

For the order bound $`d-1`$, selected blocks can be recolored after every restriction and each surviving competitor factor still misses a color. The wider MIX scope allowing high arity factors that omit a color requires a **common** coloring compatible with the tested supports. One sufficient version fixes a coloring of all sites in advance, counts only supports having one site of each color, and requires each competitor factor to miss a color of this coloring. The same restriction proof then applies. Recoloring arbitrary high arity factors separately at each cell is not justified.

### The certificate and the bound

A certificate at word $x$ for support $B$ consists of a subset $`H\subseteq B^c`$ and a signed face $`\sigma`$ such that (1) holds with that same face at **every** exterior agreeing with $`x_H`$. Let $`h_B(x)`$ be the minimum cardinality of $H$, infinite if there is no certificate. These numbers are defined by the target alone. Count distinct supports, even if one admits many faces or certificates.

For any free-site probability $`0\lt p\lt 1`$, put

```math
Z_p(x)=\sum_{|B|=d}p^d(1-p)^{h_B(x)},\qquad (1-p)^\infty=0 .
```

There are $`C\ge1,c\gt 0`$ depending only on $`q,d,s,g`$ and its constants, such that

```math
\boxed{\displaystyle \sum_x\sqrt{P(x)Q(x)}\,\exp(c Z_p(x))\le C\sqrt K.} \qquad (2)
```

This includes cases where the locations and signs depend on $x$. It yields two distinct conclusions.

* If $`P(Z_p\ge m)=\theta`$ then
```math
\mathrm{TV}(P,Q)\ge\theta-C\sqrt K\,e^{-cm}.
```
Indeed $`1-\mathrm{TV}=\sum_x\min(P,Q)`$ and the overlap on the indicated event is at most its restricted affinity. Thus at TV at most $`\epsilon\lt \theta`$ one needs $`\log K\ge 2cm+2\log((\theta-\epsilon)/C)`$. Taking $`p=1/2`$, at least $`a n`$ supports certified by at most $h$ outside sites give $`m=a n\,2^{-(d+h)}`$. For fixed $`a,h`$ and fixed positive margin $`\theta-\epsilon`$ the required count is exponential.
* By Jensen applied to $`\mathbb E_P \exp(c Z_p-\tfrac12\log(P/Q))`$,
```math
\log\sum_x P(x)^2/Q(x)\ge D(P\Vert Q)\ge 2c\,\mathbb E_P Z_p-\log K-2\log C .
```
A missing target atom gives infinite divergence. Thus an expectation condition alone is useful for these costs. The phase example below explains the different threshold for TV.

## From products to dependent disjoint blocks

We record the exact conditional reduction used for (2). Suppose all sites are partitioned into $r$ blocks of size $d$, and each block has one witness (1) working for **every** exterior. The joint law can still have arbitrary cross-block dependence. The [fixed-orientation proof](i20-depend-orientation.md) and its [separate audit](i20-check-orientation.md) treat binary triples. Here are the details allowing any of the signed faces above.

First compare to one positive component $R$. Write $`\mathcal A`$ for affinity and let $`\mu`$ be the normalized geometric mean of $`P,R`$. Then $`D(\mu\Vert P)+D(\mu\Vert R)=-2\log\mathcal A(P,R)`$. Assume for contradiction that this sum is at most $`\eta\beta r/2`$, where $`\eta\gt 0`$ will be small and $`\beta\gt 0`$ is chosen in terms of it.

For uniform $m$-sets $S$ of blocks put $`a_m=\mathbb E_S H_\mu(X_S\mid X_{S^c})/m`$. The mean conditional divergence per free block to the product of conditional marginals is $`(m-1)(a_m-a_{m-1})`$ for $`m\ge2`$, by removing one uniform block and using the entropy chain rule. Since $`0\le a_m\le d\log q`$, summing with weights $`1/(m-1)`$ from $`\lceil\beta r\rceil`$ to $r$ gives some $`m\ge\beta r`$ with mean at most $`\eta/2`$ once $`\log(1/\beta)\gt 2d\log(q)/\eta`$ and $r$ is large. The divergence chain rule for the two original comparisons now gives one set and common exterior $z$ with

```math
D(M\Vert U)+D(M\Vert P_z)+D(M\Vert R_z)\le\eta m ,
```

where $`M=\mu_{S\mid z}`$, $`U=\bigotimes_{i\in S}u_i`$ is the product of its block marginals, and $`P_z,R_z`$ are genuine conditional sections.

Sequential maximal coupling of $M$ with $U$ has expected number of differing blocks at most $`\sqrt{mD(M\Vert U)/2}`$ by Pinsker, the chain rule and Cauchy–Schwarz. Since $`H(U)\ge H(M)`$ and $`\log P_z`$ changes by at most $`L=\log(1/s)`$ per block,

```math
D(U\Vert P_z)\le\zeta m,\qquad \zeta=\eta+L\sqrt{\eta/2}.
```

A block with minimum $`u_i`$ atom below $`s/2`$ costs at least $`s^2/2`$ in this divergence by Pinsker applied in the chain rule. Indeed even after partial conditioning each reference row averages full rows with that floor. Among the others let $J$ consist of blocks where $`\sum_v\sigma_i(v)\log u_i(v)\lt g/2`$. Set

```math
t=\min\{s/4,sg/(8\cdot2^d)\},\qquad v_i=u_i+t\sigma_i\quad (i\in J).
```

These rows stay positive and normalized. Changing these product marginals in turn raises the expectation of $`\log P_z`$ by at least $`tg`$ apiece by the uniform orientation on the whole section. The entropy loss per change is

```math
H(u_i)-H(v_i)=t\sum_v\sigma_i(v)\log u_i(v)+D(v_i\Vert u_i) \le tg/2+2^{d+1}t^2/s\le3tg/4.
```

Thus $`|J|tg/4\le D(U\Vert P_z)`$ by nonnegative divergence after all replacements. Take $`\eta`$ so small that $`\zeta\le\min(s^2/8,tg/16)`$ and $`\eta\lt c_*/2`$. At least $`m/2`$ original product marginals now satisfy the product premise.

Condition further on all discarded blocks. The retained product is unchanged and the competitor remains of order at most $`d-1`$ because its factors have merely been restricted. Weight the conditional affinities by geometric means of the two discarded-block marginals, whose sum is at most one. Thus $`\mathcal A(U,R_z)\le C_* e^{-c_*m/2}`$. But the sum of divergences from $M$ to these two laws is at least $`-2\log\mathcal A(U,R_z)\ge c_*m-2\log C_*`$, contradicting the chosen section for large $r$. This proves a bound $`C_1 e^{-c_1 r}`$ for dependent disjoint blocks at the original floor and gap, enlarging $`C_1`$ for small $r$. Limits follow by continuity. At no point does this require marginalizing a competitor while keeping its interaction order.

## Expose certificates and bound overlap

Choose a random free set $S$ of sites independently, each with probability $p$. Fixing the complement to $z$ defines a cell. A support $`B\subseteq S`$ is exposed if some certificate using only pinned values works on this cell. Equivalently its full conditional has a single signed face satisfying (1) for **every** remaining exterior in the cell. Let $`a(S,z)`$ count the exposed supports. For fixed $x$, choose any shortest certificate for each qualifying support. Freeing its sites and pinning its certificate has probability $`p^d(1-p)^{h_B(x)}`$. Therefore

```math
\mathbb E_S a(S,x_{S^c})\ge Z_p(x). \qquad (3)
```

The events may be highly correlated. Their expectation is sufficient.

### A hub cannot belong to many exposed supports

Fix a cell, choose one witnessing face per exposed support and fix a free site $v$. Group the incident supports by the ordered pair of letters $`a,b`$ at $v$. For a nonempty group take the log odds

```math
F(y)=\log P(X_v=a,y,z)-\log P(X_v=b,y,z),
```

on words $y$ of all the other free sites. Using any incident block in the group, these are odds of two cells in one full conditional row. Thus $`|F(y)|\le L`$ everywhere.

Use the **uniform** product measure on $y$, regardless of the actual target. For each support in the group put $`D=B\setminus\{v\}`$. At each $`j\in D`$ with alphabet size $`q_j`$ and chosen letters $`a_j,b_j`$, use the centered unit vector $`\sqrt{q_j/2}\,(\mathbf1_{a_j}-\mathbf1_{b_j})`$ as a function of that site's letter. Let $`G_B`$ be their product. Distinct supports have different $D$, so their functions are orthonormal by a site in the symmetric difference. They need not use the same letters at shared sites. By averaging the signed contrast over the remaining coordinates,

```math
\mathbb E_{\mathrm{unif}} F G_B\ge g\prod_{j\in D}(2q_j)^{-1/2}\ge g(2q)^{-(d-1)/2}.
```

Bessel's inequality bounds the group size by $`L^2(2q)^{d-1}/g^2`$. Consequently every site belongs to at most

```math
D_0=\max\{1,q(q-1)L^2(2q)^{d-1}/g^2\}
```

exposed supports. This constraint follows from the floor and oriented gap throughout a cell. It does not assume bounded incidence of the original target interactions.

### Conditional affinity and averaging

Greedily take a disjoint family of at least $`a(S,z)/(dD_0)`$ exposed supports, since taking one discards at most $`dD_0`$ others including itself. Choose the family using only the cell. Fix all other free sites. On every resulting section the selected blocks have simultaneous fixed orientations, gap and floor. They may still interact across blocks. Apply the disjoint-block theorem to each competitor component separately. Summing first over these extra pins with geometric marginal weights shows that for a single component $R$ on every original cell of positive mass,

```math
\mathcal A(P_{\mid z},R_{\mid z})\le C_1 e^{-c\,a(S,z)},\qquad c=c_1/(dD_0).
```

A cell with zero competitor mass contributes zero. Multiply by the geometric marginal weights of $z$ and by $`e^{c a(S,z)}`$ and sum over $z$. Cauchy–Schwarz on the marginals gives

```math
\sum_x\sqrt{P(x)R(x)}\,e^{c\,a(S,x_{S^c})}\le C_1 .
```

Average over masks and use (3) and Jensen at each word. This proves (2) for one component. For the mixture, subadditivity of square root and $`\sum_j\sqrt{\lambda_j}\le\sqrt K`$ for the mixing weights give (2). All mask choices are auxiliary proof variables. There is no assumption that a competitor observes a mask or chooses components after receiving exterior information.

## Consequences in interacting models

**Bounded-degree target.** Suppose $P$ factors on a graph of maximum primal degree $D$ in the sense that vertices sharing a factor are adjacent. A candidate $d$-site conditional is determined by at most $`dD`$ outside neighbors. Thus it suffices that at least $`a n`$ distinct supports have a full row satisfying (1) at the **sampled** exterior with joint probability at least $`\theta`$. No orientation uniform over all outside words is needed. Apply (2) with $`p=1/2`$. The rival graph can be complete.

There is also a deterministic sufficient hypothesis. Suppose all single-site conditional atoms are at least $`u\gt 0`$ and at least $`a n`$ supports admit one exterior pattern satisfying (1), with fixed parameters. A nonzero contrast requires a factor containing the entire support, since every other log factor cancels. Thus each such support is a clique. Their closed neighborhoods have bounded size, and each site belongs to a bounded number of these neighborhoods, at most $`(D+1)\binom D{d-1}`$ by charging a clique vertex within one step. Greedy packing yields linearly many disjoint neighborhoods. Prescribe one activating neighbor pattern per packed support. Given any outcomes of earlier pattern tests, each next pattern occurs with conditional probability at least $`u^{dD}`$ by the chain rule and averaging full single-site conditionals. Coupling these successive indicators to independent uniforms gives domination of independent Bernoulli trials of that parameter. Hence linearly many witnesses occur except on exponentially small mass. In this setting (2) also gives exponentially small global affinity for sufficiently small exponential menus, by splitting off the exceptional mass with Cauchy–Schwarz.

**Shared visible selector.** Use a uniform visible sign $H$ and, conditionally on it, independent blocks of $d$ signs with probabilities $`2^{-d}(1+\lambda H\prod_j x_j)`$ for $`0\lt \lambda\lt 1`$. Every factor meets the same site $H$. Pinning that one site certifies every block, so the bound applies with $`h=1`$ despite an unbounded-degree target and changing orientations. Bounded-strength additional lower-order interactions of bounded total log oscillation per site preserve the result, since they cancel in (1) and reduce the row floor by at most a constant factor. Such terms may join every pair of blocks. When $`d=3`$ this yields an unconditional fixed-TV obstruction with edges crossing the blocks in **both** models.

## What fails without the hypotheses

**Rare or inactive phases.** Let a visible gate select the preceding positive-orientation product with probability $`\theta`$, and the uniform product otherwise. The gate certifies all the designated groups on mass $`\theta`$. A competitor with the same independent gate and uniform words attains TV at most $`\theta`$. Below $`\theta`$ by any fixed amount the exponential lower bound applies. This includes an arbitrarily rare inactive phase by taking $`\theta`$ close to one. A linear expected number of active groups cannot by itself imply TV tending to one. A vanishing active probability may put the entire difficult phase within a fixed TV tolerance.

**A hub inside the tested supports.** Use a uniform sign $H$ and $m$ disjoint groups of $`d-1`$ signs. Given $H$, take independent rows $`2^{-(d-1)}(1+\lambda H\prod_j x_j)`$. The $m$ supports consisting of $H$ and one group have the same positive alternating gap $`2^{d-1}\log((1+\lambda)/(1-\lambda))`$ at all exteriors. But when other groups all have positive product, the odds against the negative hub are $`((1+\lambda)/(1-\lambda))^{m-1}`$. There is no uniform conditional floor for these supports. Two lower-order components suffice exactly by fixing the hub per component, and replacing each deterministic hub by a noisy copy with error $`\delta`$ gives strictly positive components within TV $`\delta`$. Raw support counts with overlap and gap alone are insufficient.

**Long histories.** On $`n\gt d`$ binary signs use $`P(x)=2^{-n}(1+\lambda\prod_j x_j)`$. Every $d$-set has conditional floor $`(1-\lambda)/2^d`$ and the same absolute gap as above, even for a linear disjoint packing. Flipping any unpinned exterior sign reverses the orientation. Thus $`h_B=n-d`$ and no bounded-size certificate works. Uniform has TV $`\lambda/2`$ and reverse moment $`1+\lambda^2`$. This breaks a conclusion of exponential cost at a fixed tolerance based solely on the count of absolute gaps. The [earlier switched construction](i20-depend-typical.md) separately shows that a common orientation with vanishing true-law exceptions does not ensure exponential reverse cost. Neither samplewise absolute signs nor a high probability of a common sign provides the uniformity inside a pinned cell used above.

## Checks and comparison

The [random-reveal result](i20-reveal.md) at `2bf05ad75` bounds weighted affinity by combined target and rival influences. Equation (2) instead uses a pattern that forces a gap throughout each exposed section and imposes no competitor influence budget. [Hamilton, Koehler and Moitra, Theorem 4.6](https://arxiv.org/pdf/1705.11107#page=16) obtain a local conditional mutual-information guarantee for nonvanishing maximal interactions in a Markov random field. The present argument uses signed log contrasts to bound global approximation by mixtures. No structure-learning implication is required.

[Lean](i20-depend-contrast.lean) proves the finite hub energy inequality given orthogonality and a lower coefficient bound. It also checks the linear averaging step for masks with a uniform exposure probability, an alternative to Jensen when one applies only the TV consequence. Specifically, if at least $m$ short supports at $x$ have individual exposure probability at least $`\alpha`$, then at least $`\alpha m/2`$ of these are exposed with probability at least $`\alpha/2`$ by the first moment and the upper bound $m$. Apply the averaging lemma to the restricted overlap and the event that this many supports are exposed overall. Pinned Lean 4.19.0 at trust zero reports standard axioms only. The geometric section, interpolation, entropy and probability arguments are handwritten.

[Exact tests](i20-depend-contrast.py) enumerate four six-bit targets across all 16,384 word-mask pairs, checking hub orthogonality and energy, short certificates, and exposure at free probabilities $`1/2`$ and $`1/3`$. They include overlapping triples, two gates, global parity and a separate normalization control for the shared-hub star through five pairs. They check finite identities and the failure mechanisms. Independent verification of the transfer remains open. Relaxing the requirement of a common signed face throughout the exposed cell would require a new argument in view of the long-history example.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-contrast.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-contrast.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
