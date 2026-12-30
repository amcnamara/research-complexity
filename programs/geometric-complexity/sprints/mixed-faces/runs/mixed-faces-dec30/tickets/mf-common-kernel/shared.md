# One cut reveals simultaneous cancellation on the shared slots

**INTERSECT · strongest joint test.** [Local residual argument](local.md) at `73442bdda74d19e8b278e93b913483e988f17bb7` · [joint charge](overlap.md) at `254e7ee69df79a9668bb362bc5d3a387cde0294e` · [tree bound](cuts.md) at `49c543c44a8120a5da08536e1d889774b9c67c14`.

In (9) it is possible to charge dimensions that actually cancel large mixed contributions at one common test. This rules out attributing the required overlap solely to unused auxiliary directions. The [examples](orders.md) at `ed722ab028de009505d87cb3a5d23b00c33dd925` are controls for the limits of dimension and intersection tests alone.

## Result

Assume $`p=m`$, $`b\le C_0pm^{3/2}`$, with $`C_0\ge1`$ fixed. Fix $`0\lt\epsilon\lt1`$. Constants in the order estimates below depend only on these two parameters. For all sufficiently large $m$ there are one test with available list $I$, a partition $`I=S\sqcup T`$, a set $J$ of at least $`(1-\epsilon)p`$ labels, and an integer $`r=\Omega(m^2)`$ with the following properties. Use **any** one decoder $V$ for that test, chosen before the partition. As in (21), $`V_S,V_T`$ mean partial maps on the same domain with omitted coordinates zeroed. The cut and witnesses may depend on $V$.

* There are linear maps $`Z_j:\mathbb R^r\to K_j`$ and one common linear map $`D:\mathbb R^{m^2}\to\mathbb R^r`$ such that for **every** $`j\in J`$,

```math
                  D V_S \pi_I Z_j=1,\qquad D V_T\pi_I Z_j=-1             \qquad (24)
```

where $1$ is the identity on $`\mathbb R^r`$. Even before applying $D$, the two partial readings sum to zero. Each column of $`Z_j`$ is a combination of actual residuals from the section.

* Each $`\pi_I Z_j`$ is supported on a set $`S_j`$ of order $`m^2`$ slots. Each of those slots sees order $`\sqrt m`$ labels with both densities of order $`1/\sqrt m`$, counting labels in the whole experiment. The sets have maximum multiplicity $`O(\sqrt m)`$.
* The labels in $J$ partition into $`O(\sqrt m)`$ classes such that within each class the available supports of the chosen maps are **disjoint**. In particular one class contains $`\Omega(\sqrt m)`$ labels. Either side of the same cut recovers a common vector of $r$ coordinates separately on every one of those disjoint supports, with opposite signs.
* For any nonempty $`A\subseteq J`$ the actual dimension of the sum of the images of $`Z_j`$ for $`j\in A`$ is $`\Omega(\max(m^2,|A|m^{3/2}))`$. This holds even after projection onto $S$ alone or $T$ alone. The bound (16) for intersections with a common space applies separately to either side as well, with the new constants.

The signs in (24) measure exact linear dependencies. The maps need not be positive. The cut is a proof device and is not an additional test price.

## First force a large partial reading on a local space

Fix any test and label satisfying (3) at constant $C$. We strengthen (4) to give, for **every** tree on the available slots, an edge with

```math
        \dim V_{S_e} K_0\ge c_* d,\qquad
        K_0=(\pi_I K_j)\cap\mathbb R^{P_j},\qquad d=m^2,                \qquad (25)
```

where $`P_j`$ uses the same form of thresholds as (4), possibly enlarged by increasing $B$ and decreasing $`\tau`$. Here $`c_*\gt0`$ depends only on $C$. This is a statement about the image of the space after cutting the coordinates. The full map $V$ sends that space to zero.

Use the linear map $`G=1-F\pi_O`$ in (7) and the notation of the local argument, with $`P=P_j`$, $`O=I\setminus P`$. For any subset $A$ of available coordinates let $`t_A=\sum_{i\in A}h_i`$. Form $`N_A`$ from the unit mixed differences of $`V_A Gz`$. Under disjoint partition these maps still sum to the identity by $`VG=V`$. Put $`k_A`$ equal to the rank of $`N_A`$ modulo $`V_A K_0`$. This quotient function is separately affine because $`G`$ sends the residuals to $`K_0`$.

For **any** constant $`\xi\gt0`$ we may choose $B$ large enough and $`\tau`$ small enough, uniformly in $A$, that

```math
                  \mathrm{rank}\,N_A
          \le\dim V_A K_0+(96 t_A)^{4/3}+8\xi d .                     \qquad (26)
```

Indeed when $`k_A\gt0`$, apply the contraction in [the proof of (20)](cuts.md) with $`R=\lceil\sqrt{k_A}\rceil\le m`$ to that quotient function. Expected affine rank is at least $`k_A/4`$. In (6), the direct terms $`V_A z`$ cost at most $`12 k_A^{1/4}t_A`$, exactly as for (20). The correction $`-V_A F\pi_O z`$ uses no more than $`Cd/B`$ fixed directions from $`h_i\gt B/\sqrt m`$. Choose this at most $`\xi d/2`$. All its other positions have $`\alpha_i\beta_i\lt\tau^2/m`$. Their probability bounds $`u_i=4R\alpha_i\beta_i`$ are at most $`4\tau^2`$, with $`\sum_i\sqrt{u_i}\le 2\sqrt m\sum_i h_i\le2Cd`$. Choose $`4\tau^2\le1/2`$ and $`\sup_{0\lt u\le4\tau^2}\phi(u)/\sqrt u\le\xi/(4C)`$. Then these positions also cost at most $`\xi d/2`$. Thus

```math
                  k_A/4\le12k_A^{1/4}t_A+\xi d .
```

Either $`k_A\le8\xi d`$ or $`k_A^{3/4}\le96t_A`$. This proves (26), including at zero. The outside correction must be included even when $A$ itself has no outside slots.

In the tree argument for (23), choose $`u=\nu m^{3/2}`$ with $`\nu\gt0`$ so small that $`96^{4/3}(2\nu)^{1/3}C\le1/4`$. For sufficiently large $m$, $`u\ge1`$. There are at most $`C/\nu`$ cuts and at most $`1+C/\nu`$ components. Choose $`\xi`$ with $`8\xi(1+C/\nu)\le1/4`$ and use the resulting $`B,\tau`$ throughout. Sum (26) over the components. The two error terms total at most $`d/2`$. Hence

```math
             d/2\le(2C/\nu)\max_e\dim V_{S_e}K_0 .
```

This proves (25) with $`c_*=\nu/(4C)`$. The choices were made in the order $`C,\nu,\xi,B,\tau`$.

## A simultaneous balanced cut

Use $`C=4C_0/\epsilon`$ and the common test of (10). Keep all available coordinates. Use (11) with $`c=c_*`$ and the thresholds just chosen to obtain $J$, the set $U$ of slots with controlled incidence, and $`S_j=P_j\cap U`$. Replacing $`K_0`$ by $`W_j=(\pi_I K_j)\cap\mathbb R^{S_j}`$ costs at most $`c_*d/2`$ dimensions in (25), by (11) and the deletion of exceptional labels. For every $j$ in $J$ there is thus some cut on which the partial map on $`W_j`$ has rank at least $`c_*d/2`$.

Now put each available coordinate into $S$ by an independent fair coin and let $`T=I\setminus S`$. For a fixed label, the restricted map is a sum of rank-one terms $`\sum_i \xi_i v_i a_i`$, with $`a_i`$ the coordinate functionals on $`W_j`$ and $`v_i`$ the decoder columns. Write $`l=\lceil c_*d/2\rceil`$. The existence of a cut of rank at least $l$ implies there are $l$ terms with **both** their $`v_i`$ and their $`a_i`$ independent. Expand a nonzero minor of the witnessing sum by Cauchy–Binet. At least one product of minors is nonzero.

Condition on all coins except these $l$. Fix a postcomposition sending the selected $`v_i`$ to unit vectors and a precomposition on which the $`a_i`$ become the corresponding coordinate projections. The resulting matrix is a fixed matrix plus a diagonal of $l$ independent bits. In successive leading principal submatrices the rank never decreases, and it rises with conditional probability at least $`1/2`$ at each step. Indeed border any previous full-rank minor of the previous rank by the new row and column. Its determinant is affine in the fresh bit with nonzero slope, using the empty minor at rank zero.

If $R$ is the final rank, this gives $`\mathbb E 2^{-R}\le(3/4)^l`$ by conditioning successively. The chance of rank below $`l/4`$ is at most $`(2^{1/4}3/4)^l`$. The initial conditioning can be removed, and a union bound over $`p=m`$ labels gives one cut working for all of $J$, in fact with failure probability $`2^{-\Omega_C(d)}`$ at the indicated $C$. Both partial images have equal rank since they cancel on $`W_j`$.

## Disjointness within a class and common output coordinates

The weighted coloring argument after (14) applies to the **whole** $`S_j`$, now with weights $`|S_j\cap S_k|`$. Their maximum multiplicity is at most $`\Delta=M\sqrt m/\tau`$, and $`|S_j|\le Cd/\tau`$, so the weighted degree at each label is at most $`Cd\Delta/\tau`$. Use $`\lceil 16Cd\Delta/(\tau l)\rceil`$ colors and minimize monochromatic weight. Each same-color weight is at most $`l/16`$. Set to zero every coordinate shared with another label of that color. This removes at most $`l/16`$ dimensions from $`W_j`$, leaving partial rank at least $`l/4-l/16`$. Within a class these shortened spaces have disjoint supports in $I$.

Take $`r=\lfloor l/8\rfloor`$ and select $r$ vectors in each remaining space giving independent images on $S$. Lift each list to $`K_j`$. One common linear postcomposition $D$ to $`\mathbb R^r`$ is invertible on each of the selected image spaces. Indeed each determinant is a nonzero polynomial in the entries of $D$, so their product is nonzero somewhere over the reals. Change each list by the inverse of its own resulting matrix to get (24). This changes no supports outside the selected sets. The dimension claims follow by taking a largest color class in $A$, using injectivity on each side and disjointness there. For (16) use the leading positions on each side after projection, with the same maximum multiplicity.

This proof locates a common cancellation in the chosen decoder at the sampled width. It does not rule out large joint reuse by an unrestricted system that can sustain all these partial maps simultaneously.
