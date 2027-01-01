# Why changing every local basis still leaves a large common width

**Confirmed for the assigned implication.** I checked [KERNEL, separation (1)](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/separation.md) at `94f5db634625d51b31b1ee885ff7ae80967616ef`, including its [marker estimates](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/marker.md) and the [definition of the shifted coefficients](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/dilation.md). All nine pinned file digests matched. The [slack obligation](../../../../../../OBLIGATIONS.md) is the relevant one.

Use the [fixed common-zero family](../../../../MODEL.md), all probability mixtures and all binary words. Put $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`\ell=\lfloor r/100\rfloor`$, $`d=\mathrm{rank}(G)`$. For $`\ell\ge16384`$ and every real nonempty polytope $`Q_0`$ with maximum full-cell nonnegative rank $`R(Q_0)=d`$, there is a polytope $Q$ in the same moment space satisfying

```math
 \mathrm{xc}(Q)\le\mathrm{xc}(Q_0)+4n^2,\qquad
 R(Q)=d,\qquad b_*(Q)\ge(3/2)^\ell .
```

Here $`b_*(Q)`$ minimizes the shared nonnegative width of the columns $`c_{qi}(\lambda)+M_{qi}T_\lambda(q)`$ over all allowed containing cells, width-$`d`$ bases and constants $`M_{qi}\ge0`$ making the entries nonnegative. For each vertex $q$, $`c_{qi}`$ extends the local coordinate affinely and $`T_\lambda(q)=h_Q(u_\lambda)-u_\lambda(q)`$. I use $`\gamma`$ for the marker mass on the common rows to avoid a collision with the name of this minimum. The lower bound concerns exact representations. The only randomness describes specified probability mixtures. No joint table is assumed. No conclusion follows here about arbitrary joint factorizations or whether a cheap input with the local property exists.

## Trying to defeat the statement

I froze the test before opening this revision. I had previously reviewed mixed cuts, prices, signed rank, bounded patterns, binary arrays, simultaneous kernel ranks, conditional region changes and unconditional local rank in this run. I knew the affine extension, exposed faces and rectangle methods and had seen related search snippets. This was a fresh statement-only test with that exposure.

My challenge was to move zeros by changing the full cell and its basis, then erase any remaining obstruction with large unequal shifts, a dilated body or invisible coordinates. [The exact test](tied_bases.py) uses the actual $`r=2,k=6`$ layer. Write $`a,b,c`$ for the first three of the fifteen pair coordinates. Fix $`0\lt z\lt1`$ and give six points independent invisible singleton tags and the scores

```math
             -b,\quad -c,\quad z a-2b,\quad z a-2c,\quad -(b+c)/2,\quad -1 .
```

Pair and constant readings realize these scores. The tags expose all six vertices without changing the scores. The first two cells are $`za\le b\le c`$ and $`za\le c\le b`$. The fifth vertex wins exactly on their intersection, the sixth nowhere. All cells allow the ordinary coordinate cone, since the pair image at this size is a simplex. On each of the first two cells replace the first ray by $`t(e_0+u e_i)`$ with $`t\gt0`$, $`0\le u\le z`$ and $i$ the index of the smaller coordinate. The affected coefficients are $`a/t`$ and $`w_i-ua`$. These are genuine minimum-width bases, since the word columns include the coordinate tests.

At $`b=c=za`$ with $`a\gt0`$ the second coefficient can vanish or be positive. At $`b=c=(z-\xi)a`$ with $`0\lt\xi\lt z`$ and $`a\gt0`$, it can be negative before shifting and positive afterwards. The test reproduces both effects at body dilations up to $`10^{75}`$, ray scales from $`10^{-60}`$ to $`10^{60}`$ and shifts up to $`10^{120}`$. I corrected my initial control on the tied residual from $z$ to $`3z`$, since a two-hit word in mode $`(1,0)`$ has loss three. Across 2,160 row and basis choices and 552,960 word entries there were 36 zero cases at the probe and 36 adjacent sign reversals. Thus a proof relying on fixed coefficient zeros or approximate ties would have a gap. The surviving operation removes one forced contribution at exact ties.

## Independent lower bound by a limit at fixed size

Let $P$ be the image of the mixture simplex in pair frequencies $w$. On the entire pair space define

```math
 s=\frac{\sum_{i\lt j}w_{ij}}{\binom r2},\quad
 p_i=\frac{\sum_{j\ne i}w_{ij}}{r-1},\quad
 L_J=s-\sum_{i\in J}p_i+\sum_{\{i,j\}\subseteq J}w_{ij},\quad
 g(j)=\frac{(j-1)(j-2)}2 .
```

Here $`s=1`$ on $P$, and $`L_J(A)=g(|A\cap J|)`$ on a mask. The word cone $X$ imposes nonnegativity of every word loss. This includes the pair coordinates in mode $`(0,0)`$ and all $`L_J`$ in mode $`(0,1)`$. Fix markers $a,b$ and put $`m=w_{ab}`$.

A weighting orthogonal to all masks has, for any two labels, incident weight differences summing to zero on every set of $`r-1`$ other labels. Exchange one member to see all those differences are equal, hence zero. All weights are then equal and zero. This still works after deleting either marker. Thus $`d=\binom k2`$ by the pair words, and masks missing at least one marker span $`\ker m`$. The affine projection onto $P$ preserves full dimension in the sense needed here. A relatively open part of the simplex projects to a set with interior in $P$, and the inverse image of a relatively open nonempty part of $P$ has interior in the simplex. All comparisons factor through $w$.

On a full cell the word rows span the whole word image. Any width-$`d`$ factorization has independent word factors in that image. Their unique preimages are a basis in $X$, and the coefficients are the linear coordinates in this basis. Their extensions on the mixture simplex are therefore unique. A smaller winning cell is contained in a full vertex cell. Indeed finitely many full vertex cells cover $P$ by taking limits from the interiors of the pieces of the upper envelope. Choose one meeting the relative interior of the smaller cell. The affine difference of its score from the smaller winner has one sign on the smaller cell and vanishes at that interior point, so it vanishes throughout. An empty cell allows any choice. Shifts exist since each affine coefficient is nonnegative where the vertex wins. On the vertices of a finite subdivision where its deficit is affine, bound the negative part divided by the positive deficit whenever the latter is positive, and interpolate. Finitely many columns always admit a common finite width.

### Which quantity is forced

For each $`Y\subseteq[\ell]`$ write $y$ for its sign string. Use the masks and mixtures in the pin. The head set $`J_y`$ selects one of each pair, positive on $Y$. The mask $`A_y`$ contains these heads, both markers and fixed fillers. The signal mask $`S_I`$ has just the positive heads in $I$, the corresponding unprimed hidden labels and $U$, padded by fillers. Write $`\beta=2/((2\ell-1)(\ell-1))`$, $`\mu=\mu_0`$, $`H=\mu_\beta`$, and form $`H_y=(1-\theta)H+\theta B_y`$ where $`B_y`$ replaces marker $b$ of $`A_y`$ by a filler.

Assume the construction below gives for each $y$ a full vertex cell with rows spanning $`\ker m`$ on its marker-zero face and containing

```math
 U_y=(1-\rho)A_y+\rho H_y,\qquad
 W_I=(1-\delta)\mu_\eta+\delta S_I\quad\text{for every }I .
```

A full cell contained in another full cell equals it, since both affine scores agree on a set with interior. Hence even the containing-cell choice made for this vertex retains all the contacts.

Let $v$ be any basis vector with $`m(v)\gt0`$, which exists because of the probe $`U_y`$. Its coordinate $`c_v`$ satisfies $`0\le m(v)c_v(w)\le m(w)`$ on the cell. It vanishes on the spanning contacts, hence throughout $`\ker m`$. Evaluating at $v$ fixes $`m(v)c_v=m`$ everywhere. Applying this to the other basis vectors shows that none of them has positive marker. Write $`z_y=v/m(v)`$.

Keep $n$, $`\delta`$ and $`\theta`$ fixed. Take positive $`\rho,\eta`$ tending to zero, allowing new bodies, winning vertices, bases and shifts at every step. Since $`U_y-(1-\rho)z_y\in X`$,

```math
       0\le (z_y)_{ij}\le (A_y)_{ij}+\frac{\rho}{1-\rho}(H_y)_{ij}.
```

Any subsequential limit $z$ is supported on pairs of $`A_y`$, belongs to $X$ and has $`m(z)=1`$. The singleton words give $`p_i(z)\le s(z)`$. Since $`\sum_i p_i(z)=r s(z)`$ all $r$ inside marginals equal $`s(z)`$. The two-label losses now give $`z_{ij}\ge s(z)`$ inside. The pair total forces equality everywhere inside, and the marker fixes $`s(z)=1`$. Thus $`z_y\to A_y`$ for every sequence of choices. This argument never places the rays in $P$.

### Taking limits without bounding the shifts

Restrict the shared matrix to the common rows. At each chosen vertex its shift terms vanish exactly. Form column $y$ by combining that vertex's columns with their word values at $`L_{J_y}`$, omitting $v$, and divide by $`\delta`$. The recombination is nonnegative and preserves any upper bound on width. Since $`m(W_I)=\gamma=(1-\delta)(\beta-\eta)`$ and $`L_{J_y}(\mu_\eta)=\beta g(\ell)`$, the result is

```math
 \begin{aligned}
 N_{I,y}&=\frac{L_{J_y}(W_I)-\gamma L_{J_y}(z_y)}{\delta}\\[0pt]
        &=g(|I\cap Y|)+\frac{1-\delta}{\delta}
          \left[\eta g(\ell)+(\beta-\eta)\big(g(\ell)-L_{J_y}(z_y)\big)\right]
          \ \longrightarrow\ g(|I\cap Y|).
 \end{aligned}
```

If infinitely many of these bodies admitted width below $`(3/2)^\ell`$, take that subsequence and pad the resulting product sums to $`B=\lceil(3/2)^\ell\rceil-1`$ terms. Every entry of each nonnegative summand is bounded by the corresponding entry of $N$. Take a further common subsequence of the summand matrices in this finite box. All their two-by-two minors remain zero. Their positive supports are rectangles since two positive entries force both crossed entries positive. They cover every disjoint pair in the limiting table and avoid every single intersection. Neither the bases nor the raw factors need converge.

For completeness, a rectangle avoiding single intersections covers at most $`2^\ell`$ disjoint pairs. Delete the last bit and call the row and column families for each deleted bit $`A_0,A_1`$ and $`B_0,B_1`$. Both $`(A_0\cup A_1)\times B_0`$ and $`A_0\times(B_0\cup B_1)`$ avoid singles. For disjoint shortened strings, extensions $10$ and $01$ cannot coexist since $11$ would give a single intersection. Extension $00$ contributes to both projections, and either other extension contributes to one. Their combined count dominates the original. Induct from the empty pair. Of the $`3^\ell`$ disjoint pairs at least one would be missed by $B$ rectangles, a contradiction. Thus some finite choice of parameters works for **all** optimizers.

I also checked the finite estimate in the pin. For $`E=\sum_{i\notin A_y}p_i(z_y)`$ the sum of inside singleton deficits is $E$, and summing the pair identities bounds the inside two-label losses by $`(r-1)E`$. These two nonnegative corrections have opposite signs in the selected loss. The marker gives $`|s(z_y)-1|\le(r-1)E`$, so the error bound in marker (1) follows using $`E\le r\rho/(1-\rho)`$. Under marker (5), for width $`b\lt(3/2)^\ell`$ the crossed product at a single hit is at most $`\varepsilon(\ell+1)^2\lt1/(4b^2)`$. This rules out two opposite entries at least $`1/(2b)`$ in the same product. Both proofs have the same exponent.

## Checking that the required cells coexist

I checked [the background construction](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/marker.md#the-masks-and-a-background-with-one-tight-word) and [the four tests](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/separation.md#linear-readings-for-the-signal) in the fixed family. The following details matter for uniformity in the preceding limit.

### The nearly tight word

In $`\mu_\eta`$ choose four heads uniformly, choose each hidden pair and the event pair as a unit with probability $`1/4`$, and give the two markers marginals $`1/4`$ with joint probability $`\beta-\eta`$ for $`0\le\eta\le\beta`$. These groups are independent. Pad uniformly to size $r$. The pool of $`k-4\ell-4`$ fillers suffices even after four heads, all hidden pairs, the event pair and both markers are drawn. There are at most $`2\ell+8`$ nonfillers in this background draw. Conditional on those choices the inclusion probability of a filler is between $`3/10`$ and $`3/8`$ by $`r\ge100\ell`$. The fixed count of four heads keeps their identities independent of the nonhead draw including padding. Every nonhead marginal lies in $`[1/4,3/8]`$, and every nonhead pair except the marker has probability at least $`1/20`$. This follows by the independent groups and, for two fillers, the product of two successive sampling fractions. One head has probability $`2/\ell`$, two have probability $`6/(\ell(2\ell-1))`$. Hence every pair outside the marker is strictly above $`\beta`$. After removing $`\beta A_y`$ from $`\mu`$, the modes formed from pairs or singles and pairs are strict except where identically zero on $`s=1,m=0`$ after normalization.

For a set of $j$ heads the background loss minus $`\beta g(j)`$ expands to

```math
  \frac{(j-\ell)((2\ell-3)(j-\ell)+1)}{\ell(2\ell-1)(\ell-1)} .
```

It vanishes on the integer range only at $`j=\ell`$, where the only way to subtract the full $`\beta g(\ell)`$ is to choose $`J_y`$. For $`j\ge3`$ the actual mask loss is bounded by $`g(j)`$, and for $`j\le2`$ subtracting even $`\beta`$ leaves a strict margin. This also proves the background identity used for $N$.

For $`u\ge1`$ further nonheads, write $`x=j/\ell`$, $`N'`$ for their number hit, $`M=\mathbb E N'`$ and $`P_2=\mathbb E\binom{N'}2`$. The displayed head expression differs from $`(1-x)^2`$ by at least $`-\beta`$ on $`[0,2]`$. The nonhead contribution is $`(2x-1)M+P_2`$ by independence. The possible growth in mask loss is at most $`1+2\ell u+\binom u2`$. Thus it suffices to prove

```math
 (1-x)^2+(2x-1)M+P_2 \gt \beta\left(2+2\ell u+\binom u2\right).
```

* For $`u\le8`$ and $`M\le1`$, completing the square gives at least $`M(1-M)+P_2`$. For one or two labels $`1/4\le M\le3/4`$. For three or more at least one pair contributes $`1/20`$.
* For $`u\le8`$ and $`M\ge1`$, minimize at zero to get $`\mathbb E g(N')\ge\Pr(N'=0)\ge2^{-u}`$. Each independent group misses with probability at least one half. Each of up to eight specified fillers can still be avoided with probability at least one half conditional on all prior avoidances, by the pool size. The right side in both cases is at most $`2(30+16\ell)/\ell^2\lt1/256`$.
* For $`u\ge9`$ the same minimum is at least $`g(M)\ge g(u/4)\ge5u^2/2592`$ by variance and monotonicity. Dividing the right side by $`u^2`$ gives a decreasing function bounded by $`1/600`$ already at nine.

In the mass-one marker plane, $`R_y^0=(\mu-\beta A_y)/(1-\beta)`$ therefore has precisely the extra equality $`L_{J_y}=0`$, up to unused bits, and $H$ is interior to the word inequalities there. Choose a small simplex in this extra hyperplane around $`R_y^0`$ and an apex a little beyond $H$ on the segment's line. All vertices lie in $X$ by strictness and finiteness. The resulting simplex $`\Sigma_y`$ has dimension $`d-2`$. All its facets except the base have strictly positive margins on the whole compact segment.

### Uniform choice of the chamber parameters

I use the pin's $`Z_i=h_i-h_i'`$, $`t=\mathbb E[U(1-V)]/\delta`$, $`p=m-\gamma t`$, $`h=1-t-p`$, $`L=p+\theta h`$ and $`D_i=p_{i^+}-p_{i^-}-\mathbb E Z_i`$. The four possible hidden pairs give zero for equal bits, $`1-U+V`$ for the unprimed bit alone and $`2+U-V`$ for the primed bit alone in the nonnegative test $`R_i`$. Thus at zero expectation the $`Z_i`$ are bits supported on $`U(1-V)=1`$. When $`y_i D_i\ge0`$ the magnitude tests give $`D_i=Ly_i`$. Then $`|D_i+D_j|-L=Ly_i y_j`$ even at zero. This recovers every singleton and pair of $`L A_y`$ using only the allowed readings.

In detail the first two tests impose $`0\le p\le1-\rho`$, $`h\ge0`$, $`\mathbb E R_i=0`$ and $`|D_i|=L`$. The remaining tests compare the coordinates to $`t(1-\delta)\mu_\eta+L A_y+(1-\theta)hH`$ in this chamber, using the absolute values above for the global formula. Each discrepancy has magnitude at most $`\delta t+\theta h`$. On positive heads the discrepancies must equal $`\mathbb E Z_i`$ and $`\mathbb E Z_iZ_j`$ for singles and distinct pairs respectively, and they vanish on head-only coordinates involving a negative head.

At exact tests, $`t,h\ge0`$, $`t+h\ge\rho`$ and $`1-m=(1-\gamma)t+h\ge(1-\beta)(t+h)`$. The discrepancy bound gives

```math
 w-mA_y=t(1-\delta)(\mu_\eta-(\beta-\eta)A_y)
           +h(\theta A_y+(1-\theta)H)+E,\qquad
 \|E\|_\infty\le\delta t+\theta h .
```

Compare with $`(1-\gamma)tR_y^0+hH`$. The difference divided by $`t+h`$ tends uniformly to zero as $`\delta,\theta,\eta`$ tend to zero at fixed size. This follows by continuity of the finite mask probabilities and the displayed bound. After normalization by $`1-m`$ the other facet margins therefore persist for sufficiently small fixed positive $`\delta,\theta`$ and all sufficiently small positive $`\eta`$, uniformly in $`\rho`$ and all signs.

For the base facet, the exact head equalities supply the singles and pairs in the expansion below. The discrepancy in mass supplies $`\delta t`$. With $`Y=\{i:y_i=1\}`$ this gives

```math
 \begin{aligned}
 L_{J_y}(w-m A_y)={}&t(1-\delta)\eta g(\ell)
       +h(\theta g(\ell)+(1-\theta)L_{J_y}(H))\\[0pt]
       &+\mathbb E\left[U(1-V)-\sum_{i\in Y}Z_i+
                     \sum_{i\lt j,\ i,j\in Y}Z_iZ_j\right] .
 \end{aligned}
```

The bracket is zero off the event and equals $`g(\sum_{i\in Y} Z_i)`$ on it. The first line is strictly positive since $`t+h\gt0`$. This checks the boundary case without cubic readings. The residual $`(w-m A_y)/(1-m)`$ is in the relative interior of $`\Sigma_y`$. Together with $`m\lt1`$ this is relatively open since the residual always lands in the mass-one marker plane. In each closed chamber the compact complement has strictly positive maximum violation at every point. Minimize that continuous maximum on each nonempty complement, then over the finite signs. This gives the tolerance $`\zeta\gt0`$ for a fixed parameter choice. It may shrink along the sequence.

### Lift cost, every full region and the common contacts

All affine readings here have representatives in the original space via the constant and pair terms. Write each signed test violation as $`f_j=a_j+\sum_l b_{jl}|D_l'|`$, using the singleton and pair-sum directions of the pin. Choose $K$ with $`K,K+b_{jl}\ge1`$. Let $Z$ have support $`K\sum_l|D_l'|`$ and $`P_g`$ be the hull of the translated zonotopes with supports $`h_Z+f_j`$. With $c$ a point of constant reading $`C_0\gt\max_P h_{Q_0}`$, use

```math
 Q=\mathrm{conv}\big(Z\cup(P_g+\tau(Q_0-c))\big),\qquad
 0\lt\tau(C_0-h_{Q_0})\lt\zeta \quad\text{on }P .
```

Compactness supplies $`\tau`$ separately for each input and tolerance. An arbitrary dilation or invisible component of the input creates no extra inequalities. Exact tests make the second branch strictly lose, and even tied wins of $Z$ imply the required tolerance.

For $`F=k(k+1)/2`$ singleton and pair readings there are at most $`3+4\ell+4F`$ signed tests, counting both directions of every equality. The direction count is $`\ell+\binom\ell2\le F`$. Use nonnegative weights $`\alpha_0,\alpha_j`$ summing to one and one signed coordinate per direction, with absolute value at most $`K+\sum_j\alpha_j b_{jl}`$. Each such interval equals the weighted sum of the branch intervals, since a common fractional position attains each point. Use the weighted translates and homogenize a single lift of $`Q_0`$ at total weight $`1-\alpha_0`$, scaling its affine image, translation and equations with the weight as appropriate. At weight zero every recession direction projects to zero by boundedness of $`Q_0`$. Thus unbounded fibers are harmless. With equations free the added inequalities number at most $`4+4\ell+6F\le4n^2`$.

Any winning vertex of the second branch fixes an old point in a decomposition, which must win wherever this vertex wins. If the new cell is full, restriction from that full old cell gives width $d$. A vertex of $Z$ has a fixed endpoint decomposition. Wherever it wins its singleton signs give one closed chamber, and the tolerance places the rows in the simplex on $`A_y`$ and the vertices of $`\Sigma_y`$. These are $d$ independent rays in $X$ since the former has marker one and the others have marker zero and mass one. Their word images give width $d$. Any full region of a nonvertex is contained in the region of each vertex used in its decomposition. This covers coincident readings and all full regions. Their ordinary rank gives the matching lower bound.

Finally the triples $`(t,p,h)`$ at $`W_I,H_y,U_y`$ are respectively $`(1,0,0),(0,0,1),(0,1-\rho,\rho)`$. Their discrepancies from the prescribed readings are $`\delta S_I`$, $`\theta(B_y-A_y)`$, and $`\rho\theta(B_y-A_y)`$. The last two vanish on heads. The first agrees on heads with the hidden moments. The hidden tests vanish and $D$ is respectively zero, $`\theta y`$ and $`(1-\rho+\theta\rho)y`$. Hence all three types pass exactly.

In a relative neighborhood of $`H_y`$ in the marker face, the second branch still loses strictly and the singleton and equal-sign pair sums retain their strict signs. Some full vertex cell meets that neighborhood in the full dimension of the face. Otherwise finitely many proper affine subspaces cover a relatively open part of the face, impossible even at a boundary point. This supplies the homogeneous span of $`\ker m`$. The winning endpoint choices also win at $`U_y`$ because all opposite-sign sums tie there, and at every $`W_I`$ because every direction ties there. This supplies precisely the contacts used in the independent lower bound. The order of choice is essential. Fix the two small mixing weights, vary the two errors, take a tolerance and input scale for each body, and only then allow the optimizer all its choices.

## Comparison and limitations

The [earlier regional review](https://github.com/amcnamara/research-complexity/blob/a5194517927facd9898cd69ab70ea4b9ee83f094/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-regions/review.md) used a supplied joint representation to control separate regional representations. The present claim starts from the local rank property alone, changes the body and tests one coefficient table shared across all vertices. A transfer to every joint dictionary would require an additional implication relating such dictionaries to optimized rank-exact regional coefficients with controlled cost. This review supplies no such implication. It also gives no verdict on the other statements in the pinned directory.

The nested-polytope comparison is [Gillis and Glineur, Theorem 1](https://arxiv.org/pdf/1009.0880#page=4). Here ordinary rank already forces the word factors into the given image. [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) give the rectangle count. [Lim and Comon, Proposition 6.2(a)](https://arxiv.org/pdf/0903.4530v2#page=9) give closedness at bounded nonnegative rank. I used an explicit limit of nonnegative summands after vertex-dependent column recombinations. [Balas on convex hulls](https://doi.org/10.1016/S0166-218X%2898%2900136-X) provides the disjunctive comparison. The common directions here allow shared intervals. What needs checking in this particular implication is that one inexpensive body enforces the simultaneous contacts for every basis choice while controlling every full cell.

I compared program and historical search, including the older history index with stale coverage, and academic semantic results for shifted coefficients, local bases, simultaneous nonnegative rank, nested simplices and rectangles. I sampled references and citations using the above arXiv identifiers and the publication identifiers `10.1016/j.laa.2012.06.038`, `10.1007/s00454-014-9655-9`, [`10.1002/cem.1244`](https://doi.org/10.1002/cem.1244) and the Balas DOI. The local sources cover S2AG CS through November 10, 2026 with citing years from 2020, arXiv 316 through December 29, 2026 and July 2026 Crossref links with selected updates. Some identifiers have empty or missing links, including unresolved S2AG mappings for the nested-polytope and nonnegative tensor articles. I checked the displayed primary preprint statements and the Balas abstract, without collating all editions. Priority remains open.

## Verification and replay

[Contact.lean](Contact.lean) checks forcing of a positive-marker coordinate, exact deletion at a tie, compactness and passage of the minor identities to the limit, rectangular support and coverage of positive entries. Its five declarations passed with trust zero and warnings as errors using only `propext`, `Classical.choice` and `Quot.sound`. The [independent Python check](tied_bases.py) also maximizes disjoint counts for 65,814 row families through four labels, using every allowed column for each family.

The pinned [marker code](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/marker.py) replayed 32,769 and 40,001 head sizes at $`\ell=16384,20000`$, 968 small nonhead envelope tests and 418,472 probe values. The [region code](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/regions.py) replayed 128 test rows with 336,384 comparisons and 1,024 tied entries. Its $`\ell=5,r=24`$ instance tests identities only. The eight [marker lemmas](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/Marker.lean) and seven [region lemmas](https://github.com/amcnamara/research-complexity/blob/94f5db634625d51b31b1ee885ff7ae80967616ef/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases/Regions.lean) passed under the same Lean settings and axiom ceiling, with no axioms for the hidden bit test. The full geometric construction, uniform choice of parameters, lift count, face incidence and general counting induction remain hand proofs.

Run from the checkout root with the project Lean dependencies built.

```sh
set -eo pipefail
rev=94f5db634625d51b31b1ee885ff7ae80967616ef
dir=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-bases
git show "$rev:$dir/marker.py" | python3 -B -
python3 -B - "$rev:$dir/" <<'PY'
import subprocess, sys, types
def source(name):
    path = sys.argv[1]+name+'.py'
    return compile(subprocess.check_output(['git','show',path]), path, 'exec')
marker = sys.modules['marker'] = types.ModuleType('marker')
exec(source('marker'), vars(marker))
exec(source('regions'), {'__name__':'__main__'})
PY
for f in Marker.lean Regions.lean; do
  git show "$rev:$dir/$f" | (
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  )
done
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-coeff/tied_bases.py
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-coeff/Contact.lean"
)
```
