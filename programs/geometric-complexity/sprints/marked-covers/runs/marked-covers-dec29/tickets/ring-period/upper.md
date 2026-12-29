# Which lifted solid tori can affect cup products?

**Upper bound.** In any based oriented knot plat with adjacent caps, independently change the signed exponents of any two-strand slots, including empty ones, by multiples of $120$ half-twists. Take the preferred $1/15$ fillings. Through five sheets the labeled actions have the same top tuples and sheet maps. The corresponding covers have naturally isomorphic graded cohomology rings over $`\mathbb F_2,\mathbb F_3,\mathbb F_5`$, preserving the oriented triple evaluations on each component. The isomorphisms commute with pullback and identify degree one by restriction to the common drilled exterior.

Already at multiples of $60$ the same conclusions hold over both odd fields. Even the binary Betti numbers are preserved at $60$. The binary ring needs a separate test.

## From the slot to the lifted slopes

I use the following internal inputs at `99227fa4c09bfe7ecdf8caad4b58339b8cbc9523`.

* [The framed calculation](../framed-period/period.md) and [its independent check](../check-period/review.md) give identical top tuples, an equivariant inverse, retained evaluations and the preferred filling dictionary for changes by multiples of $60$. The period $60$ for actions alone is sharp even for counts among even periods.
* [The simultaneous slope calculation](../cover-products/application.md) and [cover comparison](../cover-products/comparison.md) give the drilled model and comparison of products. The latter's uniform divisibility test on **each** lifted torus is sufficient. We will replace that test where it overcharges particular cycles.

Both closed bases are integral homology spheres. A nontrivial action through five sheets has one orbit of size five with image $`A_5`$. Indeed the image is perfect and every proper subgroup of $`A_5`$ is solvable, as in [the action dictionary](../planted-orbit/dictionary.md). The knot meridian normally generates. Orders three and five have cyclic centralizers of those orders, so a commuting longitude could not have fifteenth power inverse to such a meridian. The meridian therefore maps to a double transposition $m$. In $`A_5`$ the only element whose fifteenth power equals $m$ is $m$ itself. In particular the preferred longitude also maps to $m$. Trivial orbits are copies of the base, with the homology of a sphere.

Drill the knot $K$ and a crossing circle $U$ for each substitution, obtaining $X$. Suppress circle indices when treating one slot. Use the initial meridian and preferred longitude on each torus. Write $d$ for the signed denominator at $U$, of magnitude half the absolute change in exponent, and $w$ for its linking number with $K$. We first assume $`30\mid d`$ at every circle. Comparing the old and new fillings in a basis $`(\alpha,\beta)`$ consisting of the old filling slope and a complement gives

```math
\begin{array}{c|c|c|c}
 &\alpha&\beta&\alpha'\\[0pt]
 U&\mu_U&\lambda_U&\alpha+d\beta\\[0pt]
 K&\mu_K+15\lambda_K&\lambda_K&(1+15B)\alpha-225B\beta
\end{array}
\qquad B=\sum_U d_U w_U^2 .
```

The knot row accounts for the longitude shear $`\lambda_K\mapsto\lambda_K+B\mu_K`$ from doing all the disk twists. Every $w$ is zero or $`\pm2`$. The two meridian systems kill exactly the same actions on these sheets, by the exponents in $`A_5`$ and the table. This restriction to $X$ fixes the top generators and thus realizes the same correspondence as the framed calculation.

Let $Z$ be the connected covered exterior for one orbit. At a cycle of length $r$ of $`\beta`$ the boundary lattice has basis $`(\alpha,r\beta)`$. Use $a$ for the lift of $`\alpha`$ and $b$ for the lift of $`r\beta`$ on this torus. In a row $`\alpha'=q\alpha+D\beta`$ the lifted replacement is $`qa+(D/r)b`$. This slope projects once and is primitive. In particular the denominator is divided by the *cycle length*, even for the nonregular orbit.

At $K$ we have $`r\in\{1,2\}`$. Thus $`-225B/r`$ is divisible by $4,3,5$ and $`1+15B`$ is a unit modulo all three primes. The old and new knot relations impose the same subspace in $`H_1(Z;\mathbb F_p)`$ for every field under consideration. At $U$ the only potential loss of divisibility by $p$ is a cycle of length $p$.

## The meridian calculation on a cycle

The twice-punctured crossing disk writes $`\beta=\lambda_U`$ as a product $xy$ of based conjugates of signed meridians of $K$, up to taking an inverse or a simultaneous conjugate. Choose paths and direction accordingly. Their permutations $s,t$ are double transpositions on the nontrivial orbit, irrespective of strand signs. Each conjugates $st$ to its inverse and so permutes its cycles of a given length.

If a cycle sheet set $S$ is invariant under both $s$ and $t$, the class $b$ on this cycle is the sum of the lifts of $x$ over $S$ plus the sum of the lifts of $y$ over $S$. Indeed, in lifting repeated copies of $xy$ once around the cycle, the starting sheets of the $x$ segments run through $S$, and so do those of the $y$ segments. Each sum closes by itself. After removing the conjugating paths, which cancel in that sum, each term grouped by a meridian cycle is a signed lift of $`\mu_K^j`$ with $j=1$ or $2$.

**Odd coefficients.** If $r=3$ or $5$ the cycle of that length is unique and hence invariant under $s,t$. In the quotient by the old knot relations every meridian cycle as above satisfies

```math
[\widetilde{\mu_K^j}]=-15[\widetilde{\lambda_K^j}] .
```

Both powers lift closed at the corresponding sheet, since the two permutations agree. The identity follows in the peripheral lattice by imposing the lift of $`\mu_K+15\lambda_K`$. Thus $b$ is zero modulo three and five in this quotient. This proves equality of the relation spans even when $`p\nmid d/r`$. For a five-cycle the same conclusion follows simply by transferring the whole base longitude after the knot filling. For a three-cycle one needs to account for the other two sheets.

**Binary coefficients.** In type $`2+2+1`$ denote the three core lifts by $`b_1,b_2,b_0`$ in that order. Over $`\mathbb F_2`$ we have, already in the homology of $Z$,

```math
b_0=0,\qquad b_1+b_2+b_0=0,\qquad b_1=b_2 .
```

Indeed the singleton is invariant under $s,t$. Each meridian has a unique fixed sheet, so the two one-sheet meridian lifts there are homologous up to sign, by conjugacy in the **drilled** group. They sum to zero. The sum over all cycles transfers $`[\lambda_U]=w[\mu_K]`$ from the link exterior and is zero because $w$ is even. This calculation does not assert that either of the two length-two lifts is zero.

## Triples and all pullbacks

For the binary ring assume now $`60\mid d`$ on every circle. The binary relation spans are then identical since $`2\mid d/r`$ on every cycle. Together with the odd argument, we have a common quotient of $`H_1(Z;\mathbb F_p)`$ for the two covered fillings $W,W'$. Dually, restriction identifies their degree-one groups.

To compare triples, use the [local fundamental chain identity](../cover-products/comparison.md#the-local-calculation-for-triple-evaluations). Attach both sets of solid tori to $Z$. Matched degree-one classes extend to this union by Mayer–Vietoris. The difference of fundamental cycles cancels on $Z$ and is a sum of closed pairs of solid tori with opposite orientations, one pair per boundary torus. On each pair the fundamental group is cyclic of order $`|D/r|`$, infinite for zero, with generator the image of $b$. In odd characteristic every degree-one triple on a cyclic pair vanishes by skew commutativity and dimension at most one. This includes the case of order prime to the characteristic.

Over the binary field a local order divisible by four, or infinite, makes every local degree-one square zero by lifting to $`\mathbb Z/4`$ on that pair. This disposes of $K$ and of every odd cycle length at the circles. The two remaining tori in any type $`2+2+1`$ have the **same** two slopes in their respective lifted bases, namely $a$ and $`a+(d/2)b`$. Their closed pairs are identified by matching the bases, since the torus map then extends over both meridional disks and solid tori. Orientation signs disappear modulo two. The three restriction values on $b$ are identical for the two pairs by $`b_1=b_2`$. They determine the restrictions. Consequently the two triple contributions agree and cancel, even for $`d/2\equiv2\pmod4`$. This permits globally nonlifting binary classes.

Use the common first homology isomorphism $J$, its degree-one dual in the matching direction, the identity on constants and oriented evaluation in degree three. In degree two use $`\mathrm{PD}_{W'}^{-1}J\mathrm{PD}_{W}`$. The degree-one by degree-two pairing then agrees. Testing any degree-one product against a third class proves its preservation by duality. This specifies the whole ring without a generation assumption.

All of these assignments commute with pullback. For a sheet map on a source component, the first homology transfer is the sum of lifts of chains from the target component. Representatives in its exterior suffice by surjectivity. Their lifts stay in the covered exterior, so the two transfers commute with $J$. Cap product with the lifted orientation carries cohomological pullback to that transfer. This proves degree-two naturality without dividing by degree. The other degrees follow by restriction, component maps and the common sheet degrees. Apply componentwise for arbitrary disconnected objects. See [the transfer proof](../cover-products/comparison.md#naturality-without-inverting-a-degree) for the chain identities.

## Why first Betti numbers cannot detect the last factor two

Return to $`30\mid d`$, working modulo two. It suffices to make one substitution at a time. A possible discrepancy needs type $`2+2+1`$ at the circle and $d/2$ odd. Fill all tori of $Z$ except the two length-two tori by the old slopes to obtain $Q$. For calculating first homology, the other new slopes give the same relations as these old ones. On the two remaining tori write $`a_i,b_i`$ for the basis classes on the boundary of $Q$.

The kernel $L$ of inclusion on boundary first homology is isotropic for the boundary intersection form. Indeed the exact sequence of the pair represents each kernel class as the boundary of a relative two-class. Poincaré–Lefschetz duality identifies its boundary dual with the restriction of a class on $Q$, which evaluates to zero on the kernel. We proved $`b_1+b_2\in L`$. Thus any vector of $L$ has **equal** coefficients of $`a_1,a_2`$, by pairing with $`b_1+b_2`$. The binary transformation

```math
a_i\longmapsto a_i+b_i,\qquad b_i\longmapsto b_i
```

preserves $L$, since on $L$ it adds either zero or $`b_1+b_2`$ and it squares to the identity. Hence it induces an automorphism of the boundary image in $`H_1(Q;\mathbb F_2)`$. The span killed by the two old slopes and that killed by the two new slopes have the same dimension. This proves invariance of the first Betti number at $60$. It gives no identification by the identity on the exterior in this case.

## Printer convention

The modulus above measures **individual signed letter counts**. In [the reflected printer](../one-filling/proof.md) with positive even parameter $T$, the changes are $4T$ in the prefix, $`(2e-4)T`$ for an original prefix exponent $e$ in the corresponding empty suffix, and $-2T$ or $-4T$ in the center. Thus the published $T=60$ printer already gives the simultaneous ring guarantee through degree five, including the [supplied class and its alternatives](../planted-orbit/applications.md) at the same literal cost. This does not establish a least parameter for that coordinated family or a period at higher degrees.
