# A realizable obstruction to a cheap inverse on most coefficient directions

**RIGIDITY · author counterexample to an intermediate step.** The price in [covariance.md (1)](covariance.md) can exceed $`u^2`$ by a power even on just one output. Unlike [the earlier expanding lists](../slq-rigidity/boundary.md), all the lists below use **one real dictionary**. A short-list policy cannot simply remove duplicates to avoid the obstruction.

## Statement

Fix $`0\lt\nu\lt1`$, for example $`\nu=1/4`$. Take any family of full schemes at unbounded sides $v$ with worst common list length $`t(v)=o(v^2)`$ and at most $`v^3`$ readings. At $`u=8v`$ there are full schemes with

```math
 L\le u^3,\qquad s=O_\nu(N),\qquad N=u+t(v),\qquad
 \mathbb E_{\rm grid}\min |S_a|=\Theta_\nu(N).                       \qquad (7)
```

Thus either hypothetical $`o(v^{3/2})`$ or $`o(v^2/\log v)`$ would survive. An unconditional input is [CONSTRUCT's sharper scheme](../slq-construct/rectangular.md) at `3c37c6027079c26f98b873eb820c34210e9ec46d`, with Lee's pruning. This gives an actual $`O(u^2\log\log u/\log u)`$ example. The argument does not assert a cheaper unconditional query scheme.

There is a fixed event of absolute positive density in the full grid such that for **every shortest-list policy and every exact decoder on those lists**, under the conditional law with all outputs retained, any family of directions from [the metric test](covariance.md#a-criterion-with-no-restriction-on-overlaps) satisfying a floor of $`1/2`$ off at most $`c u^3`$ modes has

```math
                   \mathcal C=\Omega_\nu(u^{3-\nu}\log u).            \qquad (8)
```

Here $`c\gt0`$ is a sufficiently small absolute constant. The floor means that at most that many eigenvalues on the image of the covariance are below $`1/2`$. There is no bound on the number of maps, their overlaps, their norms or the condition number. The obstruction already holds for **only the special output**. It holds for every policy of inclusion-minimal lists with mean length within a sufficiently small fixed percentage of the optimal mean, allowing the dense event to shrink depending on the policy. An equivalent full-grid test may omit the special output outside this event as detailed below.

This defeats a proposed uniform estimate on the price of a spectral floor. A proof may instead choose its best output compression. In this example it may drop the special output everywhere. Also a larger constant factor in length allows a fixed list for this subsystem. These are real limitations of (8), not claims of optimality. The [last section](#redesign-and-comparison) specifies the escapes.

## Ordinary columns and the special column

Keep $`u-1`$ ordinary columns. As in SPAN's [forced-color transformation](../slq-span/forced.md#readings) at `fbabf8f995f94346adb168f64d8a20a6f10745a6`, tile into $`8\times8`$ blocks of side $v$ and project away the special output. Split each query coordinate in each row block into its two digits to base $`v^4`$, enough for $`u^4-1`$ at large $v$. Use the supplied scheme on each tile and digit, then recombine by the place values. This costs at most $`128v^3=u^3/4`$ storage and $`128t(v)`$ readings for all ordinary outputs. We call this the ordinary store.

Use the [triples](ingredients.md#a-sparse-incidence-matrix-with-two-distance-properties) with $`d=1024`$, $`n=3\lfloor u^3/(100d)\rfloor`$, $`m=dn/3`$. Number the rows of $H$ by $`0,\ldots,n-1`$. The columns are in $d$ groups indexed by $g$. Let $`i(y,g)`$ be the unique column in group $g$ touching row $y$. Write $q$ for the smallest power of two at least $n$ and $P$ for the smallest power of two larger than $`m^{d+2}`$. In particular $q$ divides $P$ for large $u$. Fix two vectors of integer labels $`b_1,b_2`$ of length $m$ as follows.

* Use representatives in $`[0,q-1]`$ with $`(H b_1)_y=y\bmod q`$.
* Use representatives in $`[0,P-1]`$ with $`H b_2=0\bmod P`$, such that the sum of labels on any transversal (one option per group) other than a row of $H$ is nonzero modulo $P$.

An odd full minor gives the first system and surjectivity for the second. For a nonrow transversal the augmented matrix also has an odd full minor by property 1. Hence for uniform $`b_2`$ in the kernel its extra evaluation is uniform modulo $P$, by surjectivity and equal fiber sizes. Union bound over at most $`m^d`$ transversals gives the required vector. No integer restriction on real decoders is being assumed.

Write $`K=u^4`$. Choose an odd positive integer $D$ as large as specified in [the price proof](#why-actual-directions-are-expensive) and put $`\varepsilon=P/D`$. In the special output, make an invertible coordinate change on the input factor. Use disjoint raw query coordinates for $A$, $`a_g`$, $`Y_1,Y_2`$ and the carry positions below. The new coordinates are

* one completion coordinate $A$,
* one anchor $`X_g=A+\varepsilon a_g`$ for each group,
* two tags $`T_1=Y_1`$, $`T_2=P Y_2`$,
* the unchanged carry coordinates and all remaining raw coordinates as completions.

All counts except the number of completions are constants for fixed $`\nu`$ and large enough $u$. This is invertible since $`\varepsilon\ne0`$. In transformed target space we must represent these values times the special component of $z$. At the end apply the inverse coordinate map to every stored matrix. The span identity then represents $`az^\top`$ for every $z$ on exactly the same list, and pairing each matrix with $W$ gives the required scalar readings.

### Base readings and carries

For option $i$ in group $g$ store a unit at anchor $g$ plus $`b_{1i},b_{2i}`$ at the respective tags. The $m$ options are the main readings. Write $`q_1=q`$, $`q_2=P`$. For each tag $j$ reserve two sets of carry positions, one for ordinary integers and one for integers divided by $D$. In each set use a fixed number $l$ of digit places $`p=0,\ldots,l-1`$ to base $K$, with $`K^l\gt 2(d+1)PK`$. A constant $l$ suffices by the bound on $P$. Each place has its own $k$ raw carry coordinates from the [carry lemma](ingredients.md#constant-many-carry-positions), with $`B=\lceil u^\nu\rceil`$. At each carry coordinate the options are its unit plus

```math
            q_j K^p e \quad\text{or}\quad q_j K^p e/D
```

times the unit at tag $j$, using the indicated set, for integers $`|e|\lt B`$. Each carry coordinate is a separate family. Finally include one individual unit per tag and one per completion. Each individual tag is a singleton family.

On the **good event** all raw coordinates are positive, $A$ is odd, $`y=Y_1 A^{-1}\bmod q`$ lies in $`[0,n-1]`$ and every carry block meets its simultaneous guarantee. Select precisely $`i(y,g)`$ in each group. The remaining value at each tag divided by $`q_j`$ equals

```math
 \frac{T_j-A\sum_g b_{j,i(y,g)}}{q_j}
 -\frac1D\left(\frac P{q_j}\sum_g b_{j,i(y,g)}a_g\right).              \qquad (9)
```

Both integer quantities have absolute value below $`K^l`$ by construction. Expand each magnitude to base $K$, carry the sign to each digit and use the simultaneous guarantee for each block. Use one option per carry coordinate, with coefficient that coordinate. Together with all completions this represents the entire special output without individual tags.

For **every** query there is also a fixed fallback. Use one fixed option per group, the zero multiplier at each carry position, all completion units and both individual tags to correct the residual. All coefficients are fixed by the query and the special component of $z$. No readings are observed before selection.

## Preserving this choice under a relative allowance

We now modify the dictionary. For every main, carry and individual tag family choose $N$ maps to two bins as in [the repetition lemma](ingredients.md#repeating-the-cost-without-adding-response-directions). Each bin of each map gets a fresh mask, a real matrix. Add to a base option the sum of the $N$ masks of its bins. Store also each **negative** mask by itself. Completion units and the ordinary store are unchanged. There are $`O_\nu(N)=o(u^2)`$ masks and $`m+O_\nu(u+B)`$ base readings besides the ordinary store. These fit strictly inside $`u^3`$ eventually. To use an option by itself in its family, read also its $N$ negative masks with the same coefficient. Thus both previous decoding rules hold on one common list, proving the worst bound of (7).

Choose the masks simultaneously independent modulo the sum of the special column space, the target $`E_a`$ and **any** at most $`u^2/4`$ ordinary readings, for every query. Indeed these sums have dimension at most $`2u+u^2/4`$, so for each of finitely many requirements the desired independence follows outside a proper algebraic set, by choosing complementary vectors to witness a nonzero minor. This is SPAN's generic mask device, used here for bin sums. Therefore on any list of size at most $`u^2/4`$, coefficients of negative masks must equal **exactly** the corresponding bin sums, counting an absent mask as coefficient zero. Base representations on the special and ordinary columns then solve their problems separately.

Let $`M_a`$ be the minimum number of ordinary readings for the ordinary demand. On a good query a base cost of $`M_a`$, all completion positions and $`N+1`$ per main and carry family is necessary. Indeed for the special standard vector every such family has nonzero prescribed total, requiring at least one option and a nonzero bin in every map. The base cost is attained by (9), hence is the actual minimum. Longer lists beyond the mask guarantee cannot be shorter than this cost. The good event has probability bounded below, so the mean minimum in (7) follows.

Take any successful list with excess at most $`c_* N/3`$ on such a query. For every test vector with nonzero special component, a main or carry family with at least two nonzero options exceeds that allowance. Up to $`c_*N`$ options the repetition lemma gives the extra bins, above that many the options alone besides the first exceed the allowance for large $u$. A nonzero individual tag would also cost $`N+1`$ extra. This forces the same single nonzero option per mandatory family for all tests, since a generic test vector avoids the kernels of all nonzero coefficient rows. Only the prescribed anchor value times the special component can be its coefficient. The argument permits arbitrary linear solutions, signed real coefficients and excess zero rows.

Apply this at special component one. Multiply each tag equation by $D$ and reduce modulo $`q_j`$. The carry contributions vanish and $`D X_g=D A+P a_g`$. Since $D$ and $A$ are odd, tag two forces a transversal in the kernel modulo $P$, hence a row. Tag one forces its number to equal $y$. Thus the **actual** main coefficient functions on the special standard vector are

```math
         \phi_i(a)=\mathbf1_{\{i=i(y,g)\}}(A+\varepsilon a_g)
                     \quad (i\text{ in group }g).                    \qquad (10)
```

The mask coefficients add only fixed linear combinations of the base functions. This is why spending a constant fraction of the budget on the repetition does not supply cheap new correction directions.

## Which law and which alternative decoders

Use a small fixed $`\delta\gt0`$ with $`8\delta\lt\gamma`$ and $`\delta\lt1/100`$. Before requiring positivity and carry success let $`\mathcal A_y`$ denote the event that $A$ is odd and $`Y_1 A^{-1}=y\bmod q`$. For each $`0\le y\lt n`$ its probability is between $`1/(6n)`$ and $`1/n`$ for large $u$, since any residue of $`Y_1`$ has probability $`1/q+O(1/K)`$ and $`n\le q\lt2n`$. Given $`\mathcal A_y`$, $A$ has maximum atom at most $`4/K`$, and the other raw coordinates outside this pair are still independent uniforms. The positivity failure within it is $`O(u/K+q/K)=o(1)`$. Take $k$ large enough in the carry lemma so the total carry failure is at most $`1/16`$ even conditional on each such event.

For shortest policies take the good event itself, the same for every choice. For mean length at most $`(1+\zeta)`$ times the mean minimum, remove the queries with excess over $`c_*N/3`$. These have unconditioned probability at most $`3\zeta C_0/c_*`$ for a fixed constant $`C_0`$ from the upper bound in (7). Choose $`\zeta\gt0`$ so small that on all but $`\delta n`$ of the $`\mathcal A_y`$ at most half the conditional probability is lost to **all** failures combined. This follows by summing their probabilities and using $`1/(6n)`$ for each. Drop the exceptional $y$ entirely. Write $Y$ for the surviving row set and $Q$ for the remaining event. Its grid probability is at least $`(1-\delta)/12`$. On $Q$ we use all outputs with the conditional probability law. In particular each retained row has mass at least $`1/(12n)`$ there.

For a shortest or inclusion-minimal successful list the selected matrices are independent, since any dependence permits removing one. After mask cancellation, the ordinary store on the list is independent and gives zero coefficients for the special standard vector. Conversely the special readings (including masks) give zero coefficients for ordinary standard vectors. Indeed their aggregate contribution vanishes there by the separate representations, so independence kills the coefficients. This argument includes all alternative solutions on any such list. For a dependent list the forcing of (10) still holds. One may pass to any inclusion-minimal sublist, or set ordinary coefficients on the special vector to zero and special coefficients on ordinary vectors to zero on the short lists where masks cancel. This preserves exactness and does not increase the list size. Equation (8) for dependent lists applies to these separated solutions. Arbitrary extra relations among ordinary readings could encode functions of the special input. We do not include such added coefficients in that extension.

## Why actual directions are expensive

Use $`\mathcal H`$ and $`\mathcal B`$ from [the covariance argument](covariance.md#proof-and-a-sharper-form) on the conditional law on $Q$. Denote by $`\mathcal P`$ the span of (10) along the special output. It lies in $`\mathcal B`$ by separation. At least $`m-d\delta n`$ labels occur on $Y$, and their functions are independent. In fact on a fixed row $y$ a linear combination with some nonzero active coefficient has, before restriction within $`\mathcal A_y`$, probability at most $`1/K`$ of vanishing by variation of that $`a_g`$. At least half of this event's mass survives.

Project each vector function to its special component. It has the form

```math
             \phi c+\text{a linear form on the remaining raw completions}
                              +\sum_{j=1}^{r} d_j w_j .              \qquad (11)
```

Here $`\phi c=\sum_i\phi_i c_i`$. Include $A$ in the last term along with all carry options, so $`r=O_\nu(B)`$. All remaining completions use variables distinct from the tags, $A$ and the $`a_g`$. The functions $`w_j`$ may depend on the whole query via arbitrary carry choices. Mask rows add no new functions. We use a fixed linear choice of coefficients in (11), for example by taking a linear section from $`\mathcal B`$ to label directions first.

### Central estimate with no auxiliary functions

Suppose the last sum of (11) is absent and the function is nonzero with probability at most $`\tau`$, where $`\tau\gt0`$ is a sufficiently small absolute constant. Nonzero coefficients on any remaining raw completion would give conditional probability of zero at most $`2/K`$ on every retained row, so there are none. By the same argument with the $`a_g`$, the labels with nonzero coefficient meeting $Y$ touch at most $`24\tau n`$ rows there, hence number at most $`24d\tau n`$. Ignore labels missing from $Y$. Fix $`24d\tau\lt\gamma`$.

Let $E$ be the common exceptional set of size at most $`4\delta n`$ in [the robustness argument](ingredients.md#a-sparse-incidence-matrix-with-two-distance-properties). Let $`\mathcal L`$ be the span of $`A\mathbf1_{\{y=y_0\}}`$ for each $`y_0\in Y`$ and of $`\phi_i`$ for $`i\in E`$. For every such sparse $c$, on its support write $`c=c_0+c_1`$, with $`c_0`$ in the kernel of $`H_Y`$ on these columns and $`c_1`$ orthogonal to that kernel. Then $`c_0`$ is supported on $E$ and

```math
        \|c_1\|\le C(u)\|H_Y c\|.
```

One can take $`C(u)\ge1`$ to be the largest reciprocal positive singular value over the finitely many submatrices of $H$, enlarged to one if necessary. This is fixed before $D$ or any policy. For each retained $y$, varying $A$ shows

```math
 \mathbb E_Q[(\phi c)^2\mid y]\ge c_0' K^2 |(H_Y c)_y|^2
```

for an absolute $`c_0'\gt0`$. Indeed before restriction its form is $`A(H_Y c)_y`$ plus an independent shift. If the slope is nonzero, an interval of radius $`K|(H_Y c)_y|/100`$ catches at most $`(2K/100+1)4/K\lt1/4`$ probability. At least half the event survives. Using the lower row masses and subtracting $`\phi c_0`$ and the rowwise leading term for $`c_1`$ gives

```math
 \mathrm{dist}(\phi c,\mathcal L)\le\varepsilon K\sqrt d\,\|c_1\|
       \le C'\varepsilon\sqrt n C(u)\|\phi c\| .                     \qquad (12)
```

The constant $`C'`$ is absolute. No conditioning bound on an unknown matrix is needed.

### Arbitrary mixed directions

Take any finite family of directions in (1), ignore zero responses and normalize the others to unit norm as functions. Call a normalized function cheap if its nonzero probability is below $`p_*=\tau/(r+1)`$. Among the auxiliary coefficient vectors in (11) of cheap functions choose a basis of maximum volume, of size at most $r$. All cheap vectors have expansion coefficients of absolute value at most one by replacing one basis member and comparing determinants in the span. This includes the empty basis case. Subtract the same combination of corresponding normalized functions from each cheap function. Its special component has no last sum in (11), norm at most $`r+1`$ and support probability at most $`(r+1)p_*`$. By (12) each original cheap special component is within

```math
                  (r+1)C'\varepsilon\sqrt n C(u)
```

of $`\mathcal L`$ plus the span of the at most $r$ selected special components. Take the odd denominator $D$ in advance large enough to make this at most $`K^{-u}`$, using the total number of carry options plus one as an upper bound on $r$. This is allowed even if the resulting condition number is enormous.

Intersect $`\mathcal P`$ with the orthogonal complement of that enlarged space on the special component. Call the result $V$. It has dimension at least

```math
            m-d\delta n-n-4\delta n-r=\Omega(u^3).
```

Every cheap unit function has squared projection on $V$ at most $`K^{-2u}`$. Its probability is at least $`K^{-u}`$ since the underlying law is uniform on a subset of the grid. Every other unit function pays at least $`\psi(p_*)`$. Undoing the normalizations therefore gives

```math
            \mathrm{tr}(P_V T)\le \mathcal C/\psi(p_*).
```

A floor of $`1/2`$ off at most half $`\dim V`$ modes forces this trace to be at least $`\dim V/4`$, proving (8). The only use of the ordinary component was that it gave no new functions on the special component. The proof also works for the special problem in isolation with its actual bin equations.

For the full uniform grid, on $Q$ retain all outputs and elsewhere omit the special output. Set $`J_a=0`$ on lists longer than $`u^2/4`$ if necessary. This last set has probability $`o(1)`$ by (7) and the mean allowance. The special functions are now supported on $Q$. Their ranks are unchanged and their norms are multiplied by $`\sqrt{\Pr(Q)}`$. In the cheap-vector argument use $`\Pr(Q)p_*`$ as cutoff, so the special component restricted to $Q$ has the same support bound there. A unit function has conditional norm at most $`1/\sqrt{\Pr(Q)}`$, which cancels upon returning to the full norm. The same trace bound up to absolute constants follows. In particular for shortest policies the retained projector can be fixed independently of all their choices.

## Redesign and comparison

The construction is a test of coefficient conditioning with a common dictionary. It changes SPAN's [relative allowance construction](../slq-span/relative.md) at `fc17e630007d3b02b2ddd15f354a90dc2cc1dda2`. SPAN forces an overlap of many containing spaces in the **target**. Here the two modular tags, sparse incidence matrix and bin sums force many nearly dependent directions in the **coefficient functions**, even after all exact linear recombinations. Generic masks and the carry estimate come from SPAN, building on RECURSE's [mask argument](https://github.com/amcnamara/research-complexity/blob/e1fb35a2f938be4d9b967ca642ea94b7b5973d34/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/grouping.md). The single-output demand alone has only $u$ target coordinates. None of the $`\Omega(u^3)`$ coefficient dimensions increases its target rank.

One may use the fixed fallback everywhere with worst cost $`O_\nu(N)`$. On this special subsystem the coefficient functions are then linear in the raw query with span of dimension at most $u$. An orthonormal basis costs at most $u$ in (1). The effect can also be removed by projecting out this output, or replacing it by its $u$ coordinate readings. Thus (8) obstructs the universal rank objective for supplied short policies, including all shortest ones. It does **not** exclude a proof choosing favorable solutions under a larger constant allowance, deleting a few outputs, redesigning the dictionary, or pricing only directions seen by the target.
