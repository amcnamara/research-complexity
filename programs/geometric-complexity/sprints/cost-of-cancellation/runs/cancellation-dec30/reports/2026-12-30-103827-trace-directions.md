# Geometry · Many trace directions and the payments between them

**Supervisor candidate, 30 December 2026 at 10:38 UTC.** [Proof register](../../../../../OBLIGATIONS.md) · [Visible chains](2026-12-30-100827-visible-chains.md) · [Trace payments](2026-12-30-102327-trace-payments.md). Main at entry `6735e5746db5509cf024a53e1495d36783bec71e`. The argument uses the join, mode construction and perturbations of `afe712a79fcef49b23a46c522943143dcc62852c` and the split in `c38645d3e7a95d4a134fa5a82727ecb4b049e023`. No independent verdict.

**Decision for slack and signed work.** At one endpoint of any prescribed edge, every ordered pair from a list of $`2^{\Omega(D\log D)}`$ boundary tests requires $`\Omega(D)`$ different payment coordinates. Their values vary independently on the second test's negative winners and are priced positively by the first test. The same list works for all ordered pairs. In the signed model these are distinct physical maxima feeding the negative expression. At counting cost many of the same coordinates must serve many tests in both roles. A cheap control below passes the pairwise rank test.

## 1. Joint rank across modes

Take the hull $C$ of $n$ binary singles and their unordered pair products in $`D=n(n+1)/2`$, with $`C+Q=R`$ for arbitrary nonempty real polytopes. Assume a positive lift with $`b\le n^A`$ inequalities, free equations and possibly unbounded fibers, for fixed $A$. A common nonnegative product of width $b$ for the tested numerical slacks on **all** sums suffices. No cost assumption on $Q$ is used. Logs are binary.

Fix one edge, its orthogonal price hyperplane $W$, the joining price and the list $V$ from [Sections 1–2 of the chain test](2026-12-30-100827-visible-chains.md#2-the-wall-and-its-observable-points). In particular, use one representative per projected negative vertex uniquely exposed on the open wall near that price. The construction works equally on the exposed join alone. For any chosen face $S$ of the construction, the test price $w$ is generic within a relatively open patch of its normal cone, with $`F_C(w)=S`$ and

```math
 \mathrm{span}(F_Q(w)-F_Q(w))\subseteq\mathrm{span}(S-S).        \qquad (1)
```

Use the trace $`T=V\cap F_Q(w)`$. On every further target refinement retaining the edge, a sufficiently small price change still admits a negative optimizer from $T$. We can shrink the patch until the whole negative face is fixed.

Use [the same ordered blocks](2026-12-30-100827-visible-chains.md#3-a-face-with-many-independent-chains). There are $B$ blocks with $`m=h(p+q)`$ data bits each, $h$ chains per block and $`M=\binom B2 m`$ modes. One mode selects a bit in one block and allows a later payload block. Its chains have prefix lengths from zero to $p$ and $q$ item bits addressed by tags. Use the joint list of $`a=Mhp`$ selector–anchor pair readings $X$ and $`Mhq`$ selector–item readings $Y$ across **all** modes, extended by zero to the endpoints. In its own mode an anchor reads its prefix bit. In other modes it reads zero. The mode construction implements every tag array $\lambda$ by one quadratic price with a target face $`S_\lambda`$ on which

```math
                     Y=P_\lambda X,                                       \qquad (2)
```

where each output position copies the specified anchor in its chain. By (1) this holds for differences of trace points. All affine readings on differences use their linear parts.

Choose $g$ with $`(3/2)^g\gt 2b+1`$, put $`k=g(g+1)/2`$ and assume $`h\ge k`$. For **each** array,

```math
 \dim\mathrm{span} X(T-T)\ \ge\ a-E,\qquad E=M(k-1)p.                 \qquad (3)
```

In fact one can discard at most $k-1$ entire chains per mode and retain independent coordinate functionals on this space across all remaining modes and chains.

**Proof.** Row reduce a basis of the annihilator of $`\mathrm{span}X(T-T)`$ in the $a$ coordinates. If some mode contains pivots in $k$ different chains, select one per chain. Each chosen row defines a linear form $L_i$ in the readings with coefficient one on its pivot and zero on all other chosen pivots. It is constant over $T$. Coefficients outside the mode can be arbitrary.

Refine the target in the base to the chosen mode. At a pivot in position $u$, allow just lengths $u-1,u$ by fixing the preceding anchor to one if present and the following one to zero if present. Set all other chains of this mode to length zero. On these words only the $k$ pivot readings vary among the anchors, so $`L_i=c_i+x_i`$ for constants $c_i$ and the raw free bits $x_i$. The endpoints still read zero. Impose the raw product penalties of [Section 4](2026-12-30-100827-visible-chains.md#4-why-many-indistinguishable-anchors-would-be-expensive) so these $k$ bits are the singles and products of $g$ bits. This leaves all $`2^g`$ base words and both endpoints. Write $H$ for height one on the base and zero on the endpoints.

At this refinement take the nonempty surviving sublist of $T$. For nonempty $`I\subseteq[g]`$ use the linear form $\eta_I$ adding the singles in $I$ and subtracting twice the pairs within $I$. Perturb by a common small positive multiple of

```math
                       \eta_I(L)-(1+\eta_I(c))H.                           \qquad (4)
```

On the base word indexed by $U$ this gives $`-(1-|I\cap U|)^2`$ before scaling, and it vanishes at the endpoints. Since the $L_i$ are constant across the surviving trace, one of two fixed members maximizes on the negative side, according to the sign of the height coefficient. Choose the member of largest or smallest height accordingly. This choice is valid among **all** negative points because some member of the surviving sublist is optimal. Using a single minimizer for all rows could fail when the offsets have different signs.

For each of the two choices add that same member to every base column. Restrict the positive factors to the rows using that choice, pad by zero on the other rows, and concatenate the two products. After scaling these are the exact squared slacks. One more term supplies the empty row. This contradicts the $`(3/2)^g`$ lower bound by the disjoint-pair argument of [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Thus at most $k-1$ chains in each mode contain a pivot. The nonpivot coordinates are independent on the original space since a nonzero annihilating form has a nonzero pivot entry. This proves (3). The global elimination is needed because separate full ranks could be supplied by a diagonal subspace.

## 2. Choosing the tests

Take $`\ell=\lceil\log n\rceil`$, $`B=\ell`$, $`g=\lceil\log_{3/2}(2n^A+2)\rceil`$, $`h=k\ell`$ and

```math
 p=q=\left\lfloor\frac{n-2-B(2+\lceil\log(n+1)\rceil)}{2Bh}\right\rfloor .
```

These choices leave room for the two mode flags and the count bits in every block. Then $`a=(1/2-o(1))D`$, $`E\le a/\ell`$ and $`\log p=\log n-O_A(\log\log n)`$. Use a permutation of the $p$ anchors for the item tags in each chain. For any integer $`0\le r\lt a`$ choose a family of size

```math
              N\ \ge\ \frac{(p!)^{Mh}}{2^a p^r},
       \qquad \mathrm{rank}(P_\lambda-P_\mu)\gt r
                 \quad(\lambda\ne\mu).                                    \qquad (5)
```

Indeed, the kernel dimension for a pair within a block of $p$ positions equals the number of cycles of their relative permutation, counting fixed points. Insert the next letter as a singleton or after any existing letter. Only the latter increases the rank, by one. Thus the rank enumerator about any fixed array is $`\prod_{j=0}^{p-1}(1+jz)^{Mh}`$. Its coefficient at $z^i$ is at most $`\binom ai(p-1)^i`$. Remove balls of radius $r$ greedily to obtain (5).

For $`r=\lfloor\alpha a\rfloor`$ and fixed $`0\lt \alpha\lt 1`$ this gives $`\log N\ge((1-\alpha)/4-o(1))D\log D`$. Each projected trace direction in $(X,Y)$ has dimension at least $a-E$. The intersection of any two has dimension at most $a-r-1$ by (2). This uses a smaller family than the leading entropy test. The additional conclusion is separation in dimension.

## 3. An ordered pair charges many coordinates

Fix an endpoint $c$. On the patches of these $N$ selected faces, factor the common table on columns $`c+v`$ for $`v\in V`$ with width $s$,

```math
     M(w,v)=h_Q(w)-w\cdot v=F(w)Z(v),\qquad F,Z\ge0 .                         \qquad (6)
```

The same argument permits a separate factorization of this subtable. For example, either a positive or a negative lift works, choosing one preimage per column. The positive cost hypothesis used in (3) still applies. The columns must be fixed across the patches. For each $\lambda$ write $`T_\lambda`$ for its trace, and let $`J_\lambda`$ consist of the slots $j$ with $`Z_j`$ **nonconstant** on $`T_\lambda`$. Let $`I_\mu`$ denote the strictly positive row slots at a generic price on patch $\mu$. Then simultaneously,

```math
 I_\lambda\cap J_\lambda=\varnothing,\qquad
 |I_\mu\cap J_\lambda|\ \ge\ r+1-E\quad(\lambda\ne\mu).                       \qquad (7)
```

More precisely, at least that many independent functions modulo constants on $`T_\lambda`$ survive among the positively priced slots. This applies also to the individual payments after multiplying by the row weights.

**Why the generic choice is legitimate.** On patch $\mu$ the row $`M(w,\cdot)`$ on $V$ is linear in the price, since one maximizing point works throughout the patch. For each subset $I$ of slots consider the preimage under this linear map of the span of $`Z_j(\cdot)`$ for $`j\in I`$. Either it contains the whole price space of the patch, or it is a proper linear subspace there. Avoid the latter subspaces simultaneously. Consequently the actual positive support $`I_\mu`$ at any remaining price spans the whole patch's rows. This uses no continuity or genericity of the supplied factors. One can even prescribe a finite list of $`1+D2^s`$ prices per patch in linear general position, so that at least one works after the columns are chosen. In dimension $d$ take successive points outside the spans of all preceding sublists of size less than $d$. A proper subspace then contains at most $d-1$ listed points. The patches have positive relative dimension.

Every row vanishes on its own trace, proving the disjointness in (7) by nonnegativity. The individual entries of $`Y-P_\mu X`$ vanish on $`S_\mu`$ including both endpoints. Their linear parts therefore give directions in the price space of that patch. Moving slightly in either sense along any such direction keeps the same faces. Subtract the two resulting rows of (6), divide by minus twice the step, and disregard constants on $`T_\lambda`$. This recovers the corresponding coordinate of

```math
                 (P_\lambda-P_\mu)X
```

on differences of members of $`T_\lambda`$. By (3) and (5) these recovered functions have rank at least $`r+1-E`$ modulo constants. Only the slots in $`I_\mu\cap J_\lambda`$ can contribute to this rank. This proves (7). The same selection of one price per patch works for every opposite trace. A column choice allowed to depend on the tested row would invalidate this proof.

### Physical comparisons

Start with any polynomial-size signed real affine and binary maximum graph with arbitrary depth and reuse for the exact support of $C$. Bounded uniform absolute error on all real prices permits taking the homogeneous limit first. At the joining price keep the directional graph. Use the negative expression of [the split, equation (7)](2026-12-30-102327-trace-payments.md#4-actual-signed-graphs), with one maximum per retained label and the positive lift of size at most twice the original gate count $G$. Increase the fixed polynomial exponent if needed. The two nonnegative slot gaps per maximum are row factors. The backward loads from a compatible linearization for each projected vertex are column factors. At persistent ties the allowed choices include convex mixtures. Fix each choice across all boundary rows.

At most **one slot per gate** belongs to $`I_\mu`$. Thus (7) gives $`r+1-E`$ distinct physical maxima strict on test $\mu$ whose losing-slot loads vary independently across the visible winners of $\lambda$. This holds after any allowed simultaneous choice of columns and a generic choice of the test prices. A winning column uses only tight slots at $\lambda$ wherever it carries positive load. The corresponding gate at $\lambda$ may be tied. Different columns can witness the variation at different gates. This is a statement about the nonnegative split, without a claim of nonzero signed influence at the scalar output or of strict opposition on both sides. Compare [BRIDGE's bypass](../tickets/shared-sources/bypass.md) at `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0`.

### A necessary frequency of reuse

Set $`u=r+1-E\gt 0`$. For slot $j$ let $`f_j,g_j`$ be the fractions of tests in whose $I,J$ it lies, respectively. Double counting (7) gives

```math
  f_j+g_j\le1,\qquad
  \sum_{j=1}^s f_j g_j\ge (1-1/N)u.                                      \qquad (8)
```

For $`N\ge2`$ at least $u$ slots have **both** frequencies at least $`u/(4s)`$. Slots failing this threshold contribute at most $u/4$ in total, and each remaining one contributes at most $1/4$. For fixed $\alpha$ at counting cost this gives $`\Omega(D)`$ such slots with each frequency $`\Omega(1/\log D)`$. In the graph use $`s\le2G`$ and convert slots back to at least half as many gates. An upper bound $`\min(f_j,g_j)\le\rho`$ for all but $`o(D)`$ slots in a suitable representation would force $`s=\Omega(D/\rho)`$. A bound $`\rho=o(1/\log D)`$ would beat counting. The stretch would follow from $`\rho\le D^{-1/2}(\log D)^{O(1)}`$. Neither upper bound has been proved. Counting each pair separately as new work would be incorrect.

## 4. An adverse control with the same separated directions

Replace the target by a segment in an extra coordinate. Take the negative summand to be a product of $Mh$ permutahedra on $2p$ coordinates, negating the last $p$ coordinates in each factor. This fits in $D$ dimensions for the stated parameters and large $n$. For each permutation in a block, give an anchor and its matched item the same price **before** sign reversal, using different levels for different pairs. Every maximizing permutation puts the two consecutive ranks of a level at that pair, in either order independently. Swapping them gives precisely the graph direction with equal entries on the anchor and its matched item after sign reversal. The product face therefore has direction $`Y=P_\lambda X`$ of full dimension $a$. All vertices are visible on the open segment wall, arbitrarily near zero. Taking the segment price zero and perturbing pair levels together supplies the required rows of (6). The same ordered-pair estimate holds with $E=0$.

Yet the negative lift and the positive lift with the added segment each have size $`O(Mhp\log p)=O(D\log D)`$ by [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and the [sorting network size bound](https://doi.org/10.1007/BF02579338). Compare [RIGID's use of the same lift](../tickets/broken-symmetry/addition.md) at `99aafda93981300a3951a9304f5c920f38526d2a`. Counting all the separated directions and their ordered payments alone thus permits extensive sharing. The segment lacks the binary refinements used in (3). Its scalar support is cheap by itself. This example tests the common table and makes no claim that the split of an optimal signed graph has that negative summand.

## 5. Checks and limits

[Lean](TraceDirections.lean) verifies seven local facts for the pivot, height choice, shifted score, tightness, two-sided differences and slot count. [Exact replay](trace_directions.py) checks 324 pivot scores with interfering coefficients, 188 block permutations against the rank enumerator, and 616 ordered permutation pairs with 75,520 side readings of a shared test factorization. The last check uses perturbed mismatch counts. The global rank, face and circuit arguments are hand proofs. Priority remains open. The new test concerns simultaneous variation of payment coordinates. CHECK's image-face review covers a separate estimate.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/trace_directions.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/TraceDirections.lean")
```
