# What survives finite error on the exit-price test?

**Candidate for robustness only.** The measurement savings in the [branch comparison](https://github.com/amcnamara/research-complexity/blob/3574798a14a2639d5eaffb28624ef9ecc9d24473/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-190616-branch-prices.md) and CANCEL's [bounded-list comparison](https://github.com/amcnamara/research-complexity/blob/930a21dfa233476c6cede065b5a5ed308e82aa25/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/endpoints.md) keep their orders under **uniform absolute error at most $`2^{-18}m^{-4}`$** on their normalized price box. This permits arbitrary finite functions of the measurements, including discontinuous functions. The matching examples and the exact comparisons belong to those sources. In particular the terminal-leaf construction is CANCEL's comparison, used once as a prior upper example.

The result uses the [published exit menus](https://github.com/amcnamara/research-complexity/blob/b809fff95df6a8096663837e8de0dbd3526853a3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/menus.md) and the [equal-measurement argument](fibers.md). The changes for finite error here are a weighted count of shifted probes, simultaneous control of tangent directions, and stable recovery of menu symbols in a quotient. No lower bound on the difference of the two cheaply augmented supports follows. In fact the demand below appears on **both** terms of that easy difference.

## Targets and measurement model

Take $4\mid m$, $k\ge2$, $g\ge1$, $r=gk\le m$ and $d=r(m-1)$. On each of the $r$ third rows vary the $m-1$ alternative exit prices $`p_{ij}`$, leaving the own label at index zero. Use the open box $`(-2,4)^d`$ and the fixed coefficients of the linked menu test. Apart from affine terms the support is the sum over blocks of

```math
F_I(p)=\max\left(1+\sum_{i\in I}\max(0,p_{i1},\ldots,p_{i,m-1}),
\ \sum_{i\in I}\max(2,p_{i1},\ldots,p_{i,m-1})\right).
\qquad (1)
```

This follows from either branch of the bipartite summand $S$. For the mixed slice the cyclic links force one common bit per block. Its bit cost is one, so relative to (1) the mixed support merely subtracts one per block and adds the fixed center term. A forbidden choice costs $4r+2$, exceeding the available positive gain. The two-port support $`h_{P_2}`$ on this slice has the ordinary exit maximum independently on each third row, since the third product is absent and forbidden pairs still lose. The cube $`B_{\rm bit}`$ contributes a constant here.

The three branch targets are the supports of $S$, $`P_2+B_{\rm bit}+S`$ and $`B_{\rm bit}+S`$. The lower estimates also hold for the mixed slice. Write the target as $F+q$ with $`F=\sum_I F_I`$ and a convex addition $q$, including possible affine offsets. Use [the nonlinear measurement model, equation (2)](fibers.md#claim-and-resources). At most $L$ graphs of order at most $V$ can each read arbitrary affine vertex prices, with the remaining edge and offset functions depending on a fixed linear measurement of rank at most $h$ per graph. The graphs, compulsory vertices, price vectors, functions and measurement maps are all fixed over the box and may differ between graphs. Arbitrary sharing and ties are allowed. The entire outer maximum must have the stated error. There is no averaging over inputs.

## Bounds and scales

For $`t=\lfloor g-2\log_2(8L)\rfloor\ge1`$, write $`E=(2V+1)^2`$. Then

```math
(m^k-1)^t
\le L\binom gt E^t
\left(1+\frac{h+t}{kt}\right)^{kt}
\sum_{j=0}^t\binom{2kt(m-1)}{j}.
\qquad (2)
```

For a short list there is a second bound. Take $s=1$ for $L=1$ and $`s=1+\lceil 2\log_2(8L)\rceil`$ otherwise. With $z=Ls$,

```math
d-h\le g(m-1)\log_m(1+zE2^z)+(z-1)k(m-1).
\qquad (3)
```

The following two choices of scale $D$ suffice for (2) and (3), always with normalized error $1/(8D)$. Set $R=16g(g+1)$.

* **Locally affine addition.** This includes all three branch targets and the mixed slice. Set $A=C=64dR$, $`D=16k^2 C`$. Since $`d\le m^2`$ and $`k^2 g(g+1)\le2m^2`$, one has $`D\le2^{15}m^4`$. This proves the advertised tolerance.
* **Arbitrary further common addition.** Translate $q$ by an affine function so that both $q$ and $F+q$ are Lipschitz with constant $H$ in one-norm on the box. For a support addition use any integer $H$ at least one plus the largest width in a varying price coordinate of the total added summand, including the original extra terms in $q$. The slopes of $F$ have entries in $[0,1]$. Put $J=3dgR$, $`A=256Rd^2 HJ`$, $`C=512d^3RHA`$ and $`D=16k^2 C`$. No bound is placed on the number of optimizing faces or their degeneracies. Width affects the sufficient tolerance. A large added affine translation alone has no cost.

Here and below positive integer scale $D$ means we analyze $`D(F+q)(p/D)`$ on $`(-2D,4D)^d`$ with error $1/8$. A proposed approximation is rescaled with it, retaining its rank. We never assume homogeneity of the nonlinear functions.

## Ties for any subset of blocks

Tie any $\ell\ge1$ of the $g$ blocks. In a tied block choose a nonempty word on the $m$ labels. For its $a$ nonzero symbols give the named alternative price $2-1/a$ in their rows. In its zero rows give alternative one price three. Set every remaining price, including every price in untied blocks, to $-1$. Both branches tie in the chosen block. All individual winners conditional on a branch are strict by at least $1/k$. An untied block chooses all own labels and its second branch strictly. The same conditional row choices and all untied branch winners persist for perturbations of infinity norm below $1/(4k)$. In particular the additional two-port and cube terms are affine throughout this neighborhood.

Up to an affine term the local response is the sum of positive parts of the changes in the named alternative totals, one hinge per tied block. The difference of first branch minus second has positive mask, with one unit at each named position, zero elsewhere. This orientation is the reverse of the menu note's equivalent choice. The masks use at most $k$ positions apiece regardless of the ambient dimension.

Use a pivot on each mask and let $B$ be the tangent matrix of [the fiber argument](fibers.md#which-blocks-can-be-read-on-a-fiber), now including plain unit columns on every untied coordinate. There are $n=d-\ell$ columns. They have one-norm at most two, and $`\|Bx\|_\infty\le k\|x\|_\infty`$. Use exactly its hit condition (4), correction vectors $`w_{a,i}`$, corrected probe directions $`z_i`$ and tangent projection $\Pi$, with the present $R$. Write $`q_a`$ for graph $a$'s hit count among the $\ell$ ties.

For the arbitrary-width scale the proof of [the translated-label bound](fibers.md#enough-centers-survive-translation) applies with $n\le d$, $\ell\le g$ and the indicated enlarged $A,C,J$. In (7) there use $`\zeta=1/(32Rd^2)`$. The boundary loss is at most $ngR/C$, the second-difference loss at most $`2nHA/(\zeta C)\le1/8`$, and the final upper sum at most $`21A/(256Rd)`$, below $A/(4Rn)$. All deviations from the scaled mask center are below $4kC=D/(4k)$ by the infinity bound on $B$, since $C\ge64gR$ and $A\le C$. This yields $`\sum_a 2^{q_a}\ge(21/32)2^\ell`$ using $16g$ choices per shift coefficient. We next get sufficient collision bounds at the smaller scale for locally affine $q$.

## Smaller scale by averaging the tangent test

Use the same labels and signed probes as in [the fiber proof](fibers.md#enough-centers-survive-translation), with the integer mesh now from zero to $4C-1$ per coordinate and representatives in $`[-2C,2C)^n`$. Use only inputs whose tangent center $x$ has $`\|x\|_\infty\lt C`$. The shifts of size at most $gR$ cannot wrap. Record the graph, its hit signs, and the translated label as before.

A collision would put two probes on one measurement fiber through a common center $c$. Hits are fixed there and misses are tied. The midpoint argument gives one differing miss with

```math
\left|\sum_l b'_l\cdot z_i\right|\ge 1/2,
```

where $`b'_l`$ are the alternating endpoint sums. Use simultaneous tangent directions $`y=B\Pi\sigma/b_n`$ for all sign vectors $`\sigma\in\{-1,1\}^n`$, with $`b_n=\lceil\sqrt n\rceil`$. They lie in the fiber and satisfy $`\|y\|_\infty\le k`$. All centers, doubled probes and neighbors at $c\pm Ay$ remain inside the local patch, since each perturbation is bounded by $`k(C+gR)+1+2(1+kgR)+Ak\lt4kC`$.

For any $v$, the sign sum $`X=\sigma\cdot v`$ has second moment $`\|v\|_2^2`$ and fourth moment at most $`3\|v\|_2^4`$ by expansion. Hölder gives $`\mathbb E|X|\ge\|v\|_2/\sqrt3`$ by interpolating its first and fourth moments. With $`v=\Pi B^\top b'_l`$, the first inequality of [equation (6)](fibers.md#which-blocks-can-be-read-on-a-fiber) gives

```math
|b'_l\cdot z_i|\le 2R\sqrt n\,\|v\|_2
\le 8Rn\,\mathbb E|b'_l\cdot y|.
```

Consequently $`A\mathbb E\sum_l|b'_l\cdot y|\ge A/(16Rn)\ge4`$. But the exact target is affine between $c$ and each doubled probe, because all varying hinges start at a tie. Each winning affine score on the fiber is thus at least the target at $c$ minus $3/8$ by extrapolation. The true symmetric difference at $c\pm Ay$ is zero. Switching components for each $y$ then gives $`A\sum_l|b'_l\cdot y|\le 8/8=1`$ pointwise. This excludes a collision. The signs are used in a proof of a deterministic inequality only.

## Counting without an exponential boundary loss

Discarding all centers within $gR$ of the boundary of a box of radius $C$ could cost order $ngR/C$. Instead, weight the input label at $x$ by the product of

```math
f(x_j)=(1-|x_j|/C)_+^2.
```

Use the product of $`v(x'_j)=f(x'_j)+\rho^2`$ on output labels, with $\rho=gR/C$. Both are periodic on the representative interval of length $4C$. For any unit mesh phase the sum of $f$ differs from its integral $Z=2C/3$ by at most two, by its total variation. For a shift $`|a|\le gR`$ the square root of $f$ changes by at most $\rho$. So

```math
(f(x-a)-v(x))^2\le 8\rho^2 v(x).
```

Indeed the absolute difference is at most $`2\rho\sqrt{f(x)}+2\rho^2`$. Summing over any such mesh, expanding the square and using the two integral comparisons gives

```math
\sum v(x)\le Z(1+3/C+6\rho^2),\qquad
\sum\frac{f(x-a)^2}{v(x)}\le Z(1+9/C+48\rho^2).
```

With $`d\ge g^2`$, $C=64dR$ and $R\ge32$, one has $`n(9/C+48\rho^2)\lt1/2`$. Thus over the $n$ mesh coordinates the input mass is at least $`Z^n/2`$, and the output and ratio sums are each at most $`2Z^n`$. These estimates are uniform in the shift coefficients, since fixing them only changes the mesh phases. In the ratio sum each coordinate shift is fixed once the graph and signs are fixed.

Let $`N_0=(16g)^{L\ell}`$ be the number of coefficient tuples. The sum of input weights over labels and sign words assigned to graph $a$ is at most

```math
\left((8/7)2^{q_a}N_0\,2 Z^n\right)^{1/2}
\left(2^\ell N_0\,2 Z^n\right)^{1/2}.
```

This is Cauchy–Schwarz with the output weight. Injectivity bounds the first factor squared by all output mass, including the enlarged coefficient ranges for that graph. For the second, sum the squared input weight divided by the corresponding output weight even over inputs assigned elsewhere, applying that graph's shifts. The prior ratio estimate applies separately for every sign. The translated input outside the support has weight zero. Comparing with total input mass at least $`2^\ell N_0 Z^n/2`$ yields

```math
\sum_a 2^{(q_a-\ell)/2}\ge1/8.
\qquad (4)
```

The arbitrary-width count also implies (4). For one graph and one tied block, the unweighted count works directly even at the smaller scale. Use representatives in $`[-C,C)^n`$ with a boundary strip of width $R$, losing at most $`nR/C\le1/64`$. A miss could accommodate at most $(8/7)/2$ of the original labels and signs. Therefore that block must be hit.

## Recovering symbols and transferring the two counts

For (2) take $\ell=g$. By (4) some graph hits at least $t$ blocks. Use [the normalized witnesses and determinant argument](fibers.md#recovering-the-masks-despite-error). The following precision detail allows $R$ to be independent of $d$. Each normalized witness has **total** absolute error at most $1/R$ against its blockwise pivot multiples by the one-norm in the hit definition. After combining $t$ witnesses with coefficients at most $t+1$, the total is at most $t(t+1)/R$. Each reconstructed coordinate uses coefficients of magnitude at most one, so its error relative to the ideal is at most $`2t(t+1)/R\le1/8`$, including its own original error. Thresholding at $1/4$ still works.

The basis has at most $h+t$ positions. In each of the $kt$ selected rows the recorded ideal entries are zero except for at most one. Thus if the row has $`a_i`$ basis positions there are at most $`1+a_i`$ records there, as in CANCEL's count. Their product is at most $`(1+(h+t)/(kt))^{kt}`$. Use the affine thresholds at both signs of $1/4$ on $kt(m-1)$ forms in $t$ variables. Counting the regions, graph, block selections, endpoint sums and the remaining free words proves (2).

For (3) use the block selection in CANCEL's bounded-list comparison with the $s,z$ given here. The new issue is the error after quotienting. For each graph take **maximum absolute determinant** coordinate images as a basis in the quotient by its measurement row space $U$. Every input axis has quotient coefficients bounded in magnitude by one. If a tested block is hit, normalize its witness at its pivot. Its mask in that quotient is within infinity distance $1/R$ of the span of the projected endpoint sum and the other tied masks, because the full original error is bounded in one-norm by $1/R$.

For completeness consider $z\le g$, as otherwise (3) is automatic. If (3) fails, each graph has at least $z$ blocks with more than $`(m-1)\log_m(1+zE2^z)`$ quotient basis positions each. Greedily assign $s$ of these to each graph disjointly. Tie exactly the $z$ blocks. In each use nonempty masks on the assigning graph's quotient basis positions. With $`a_i`$ such positions in a row, $`\log(1+a_i)\ge(a_i/(m-1))\log m`$ by concavity. Hence there are more than $`zE2^z`$ choices in that block, with binary quotient images.

Fix the choices in all other blocks. For each projected endpoint sum, the relevant span in this graph has dimension at most $z$. At most $`2^z`$ binary images lie within infinity distance $1/R$ of it. Indeed choose at most $z$ coordinates determining the span by maximum determinant. Reconstruct from the nearby binary word's entries there. Each output coordinate is within $`(z+1)/R\lt1/2`$ of its original binary entry. Thus the determining entries fix the word. This proves that the fraction of choices giving a hit for that block is strictly below $1/z$. A union bound avoids every assigned hit simultaneously. For $L=1$ this contradicts the single-block conclusion. Otherwise $`L2^{-s/2}\lt1/8`$ contradicts (4).

## Consequences, precision and countertests

Use the order budgets of the cited comparisons, $`16m^2\le V\le m^c`$ for fixed $c$, and write $`h_*`$ for the minimum achievable maximal rank at the stated small error. The exact upper constructions there remain admissible. These estimates concern the three branch targets.

* By (3) the saving $`d-h_*`$ remains $`\Theta_c(gm)`$ for one graph, and $`\Theta_{c,L}((g+k)m)`$ for fixed $L\ge2$.
* For any fixed $a\gt0$ and up to $`m^a`$ graphs, on $`g=k=\sqrt m`$ the saving remains $`\Theta_{a,c}(m^{3/2}\log m)`$. Indeed (2) gives $`h\ge kt(m-1)-m\lambda-t`$, where $`\lambda=\log[L\binom gt(2ek(m-1)E/(1-m^{-k}))^t]`$ with natural logarithms, by bounding the region sum by $`(2ek(m-1))^t`$, taking roots and using $`\exp(-x)\ge1-x`$. Here $`g-t=O(\log m)`$ and $`\lambda=O(g\log m)`$.
* To save a fixed fraction $`0\lt\eta\lt1`$ on $`k=\lceil c'\log m\rceil`$, $`g=\lfloor m/k\rfloor`$, the minimum $\log L$ remains $`\Theta_{\eta,c}(m/\log m)`$ for a sufficiently large fixed $c'$ depending on $\eta,c$. If $`\log_2 L\le\eta g/16`$, then $`t\ge(1-\eta/4)g`$ eventually and $`m\lambda+t\le\eta d/2`$ by choosing $c'$ large. This would save less than $\eta d$. The cited branch construction supplies the reverse order.

The same **necessary** bounds apply after arbitrary further common addition at the width-dependent error. They apply to the component being represented, with no requirement to use the same graph for both signs. If the negative support is supplied exactly, subtracting it preserves this error on the difference. No claim forces the hypotheses for an arbitrary signed circuit or a pair of lifts.

**Rational probes.** For rational measurement entries of bit bound $b$ as in [the precision argument](fibers.md#precision-preprocessing-and-limits), one may restrict to normalized box inputs having a common denominator at most

```math
D\, k!\,d\left(d!\,(d\,2^{2db+2})^d\right)^{L(g+1)}.
```

The old bound uses $d$ in place of the ambient dimension, with $k!$ covering the pins. The new sign directions divide by $`b_n\le d`$ in place of $n$ on the smaller scale. Each test uses just one of these divisors. Divide by $D$ to normalize. Thus the priced directions need polynomial bit length for polynomial $L,b$ and polynomial-bit width, without rounding a discontinuous function. A smaller predetermined finite grid gives no general conclusion for unrestricted real measurements. The real test permits arbitrary coefficients and uses the box, with no continuity or measurability condition.

**Large errors can erase this price.** The second branch of (1) trails by at most one because its row maxima dominate those in the first branch. Using only the second branches with a constant $g/2$ added has error at most $g/2$ on the whole box. Each row is a compulsory star with optional leaves carrying the alternative prices or the constant two. This has rank zero. Add the ordinary private-leaf or cube control as appropriate. This comparison concerns the branch targets alone. It leaves a substantial gap between the two error scales.

[noise.py](noise.py) checks the label margins, tent estimates, sign moments, scales, large-error endpoints and finite-grid obstruction. These are finite tests of the estimates, with no independent review or Lean proof of (2)–(4).
