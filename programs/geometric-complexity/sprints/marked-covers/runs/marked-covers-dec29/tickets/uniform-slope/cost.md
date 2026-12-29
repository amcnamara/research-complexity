# A sharp relative cost for one marked solid torus

The following compares **attachments**. Include all collars, refinements and intermediate layers between the specified outer torus and the filling core. Require their union to be a solid torus. No bound on the degrees or layering of a competing triangulation is assumed.

For a primitive pair $(a,b)$ let $`p=\max(|a|,|b|)`$ and $`r=\min(|a|,|b|)`$. Define $E(a,b)$ as zero for an axis slope, and otherwise as the sum of the simple continued fraction coefficients of $p/r$. Equivalently, repeatedly subtract the smaller absolute value from the larger until a coordinate vanishes, counting the final subtraction at equality. Euclidean division groups the steps into the continued fraction coefficients.

**Claim.** On the [grid](collar.md) of size $m$ by four with $`m\ge4`$, prescribing just the meridional slope $`a\lambda_0+b\mu`$ costs

```math
\Theta\big(m+E(a,b)\big)
```

tetrahedra with universal constants. The upper bound has universally bounded vertex stars. There is a lower bound $`\Omega(F+E(a,b))`$ more generally for any solid torus with $F$ outer triangles and the two specified basis classes represented by simple edge cycles on that surface. In particular subdivisions preserving those edge paths cannot evade the lower bound. Coefficients are measured in the **visible** basis, before any change of marking. A free change of marking with no triangulated realization is outside the claim.

## Lower bound by one test closure

Suppose the attachment uses $t$ tetrahedra. Then $`F\le4t`$. On its outer triangulation, either chosen basis cycle can be made the meridian of an auxiliary solid torus for $O(F)$ additional tetrahedra. Cut the surface along that cycle to obtain an annulus. Cap both copies of the cycle by equally triangulated disks, for example cones to two new vertices. The resulting sphere has $`F+2\ell`$ triangles for cycle length $`\ell\le 3F/2`$. Cone the sphere to obtain a 3-ball, then identify the two disks according to the cut. A ball with these two boundary disks is a disk times an interval as a pair, and gluing the disks to restore an orientable torus boundary gives a solid torus. Its meridian disk is the identified disk. The auxiliary triangulation may have large stars. This is allowed in the lower bound. For the closure one can keep the paired faces, since the complexity theorem below permits affine face gluings.

If $`p\ge2`$, then $`0\lt r\lt p`$. Kill the basis curve corresponding to the **smaller** coefficient in the auxiliary torus, so the two meridians have intersection number $p$. In the longitude and meridian basis of the auxiliary torus the attaching meridian has coefficients $`p,\pm r`$ up to simultaneous sign. The longitude here is the other basis curve with suitable sign. This is $L(p,r)$ up to orientation, by the genus-one gluing description. Changing the sign of the longitude or the meridian separately is allowed for the unoriented type by reflection of a solid torus. Hence [Lackenby and Purcell, Theorem 1.1](https://arxiv.org/pdf/2212.04683v1#page=1) gives a universal $`c\gt0`$ with

```math
cE(a,b)\le\Delta(L(p,r))\le t+F+2\ell\le17t.
```

Together with $`F\le4t`$ this proves the claim. For $p=1$ one has $`E\le1`$, already covered by the boundary bound. On the grid $F=8m$. The proof needs no comparison of the two bases away from the surface. It works even when the two cycles are very long, since either cut individually costs only $O(F)$.

## Upper bound and relation to layered triangulations

After the width reduction in [the explicit collar](collar.md), realize each signed subtraction by one of $U,L$ or an inverse. For instance to reduce $`|a|\ge |b|\gt0`$ replace $a$ by $`a-\mathop{\mathrm{sgn}}(ab)b`$. The other case changes $b$ symmetrically. After $E(a,b)$ steps the primitive column is a signed coordinate vector. Start with the core swap, which has first column $`e_2`$. The alternative $`e_1`$ up to sign costs only a bounded number of letters, since $`UL^{-1}U`$ sends $`e_2`$ to $`e_1`$. Undo the subtractions in reverse order. This gives an orientation reversing attachment with the required **unoriented** slope. Each generator costs $192$ tetrahedra and different levels have disjoint vertices. The list can be printed in polynomial time in $m+E(a,b)+1$ since the sizes of the coordinates grow by at most a factor of two per reverse step.

This is the Euclidean construction underlying [Jaco and Rubinstein, Proposition 4.2 and Theorem 4.3, pp. 18–19](https://arxiv.org/pdf/math/0603601v2#page=18), with marked product layers in place of keeping a single boundary vertex through all the moves. [Lackenby and Purcell, Theorem 1.6](https://arxiv.org/pdf/2212.04683v1#page=3) already compares the product cost between one-vertex torus triangulations to flip distance. The claim here combines the cost of the many-vertex outer interface with the meridian cost, with bounded stars on the upper side. It asserts no exact minimum or uniqueness for layered triangulations.

## The signed framing test

For $`q\gt8`$ and any integer $k$, set $(a,b)=(q,1-qk)$. The relevant fractions and sums are

```math
\begin{array}{c|c|c}
\text{condition}&p/r&E\\[0pt]
\hline
k=0 &[q]&q\\[0pt]
k\lt0 &[|k|,q]&|k|+q\\[0pt]
k=1 &[1,q-1]&q\\[0pt]
k\ge2 &[k-1,1,q-1]&k+q-1 .
\end{array}
```

In the last row $(qk-1)/q=k-1+(q-1)/q$. Thus the optimal order is $`\Theta(m+q+|k|)`$, even if one only specifies the slope. The [explicit cap](collar.md) attains it while also mapping the second column to the preferred longitude. For the controlled knot $`|k|=O_B(m)`$ the optimal order at this interface is $`\Theta_B(m+q)`$. In particular, a large $q$ cannot be replaced here by a cost logarithmic in $q$ using binary notation for the same slope.

## Scope of the exponent obstruction

Here is a variant where the exact slope is not specified. Require the meridian in the **preferred** basis to be $`a\lambda+b'\mu`$, at nonzero distance from $`\mu`$, with the following two uniform rules.

1. It preserves integral first homology under filling of a null-homologous knot in an integral homology sphere, so $`|b'|=1`$ since the exterior has first homology generated freely by $`\mu`$ with $`[\lambda]=0`$.
2. Killing this slope and killing $`\mu`$ give equivalent equations for **every commuting pair** of peripheral labels in the specified targets, independently of which pairs extend over a particular exterior.

For all targets of exponent dividing $q$, taking $`\mu`$ trivial and $`\lambda`$ a generator of the cyclic group of order $q$ forces $`q\mid a`$. For all symmetric groups up to degree $d$, using a cycle of each length through $d$ forces $`\mathrm{lcm}(1,\ldots,d)\mid a`$. Both conditions also suffice in the respective settings. After simultaneous sign change take $b'=1$. In the provisional basis the column is $(a,1-ak)$. For $`|a|\gt8`$ the preceding calculation applies with $`q=|a|`$ and $k$ replaced by $`\mathop{\mathrm{sgn}}(a)k`$. This forces linear cost in the required common multiple for this class of attachments.

The universal peripheral test is stronger than the condition on actions extending over one particular exterior. The lower bound leaves open a different representation of the output, a construction using different pieces, or an argument that exploits special restrictions on extendible labels.
