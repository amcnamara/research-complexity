# Linear hyperbolic replacement with a variable denominator

**Author result for `sparse`.** The uniform bound holds. Given a connected closed oriented simplicial PL 3-manifold with $n$ tetrahedra and vertex stars of size at most $B$, and any integer $`q\gt8`$, the construction produces **one closed hyperbolic 3-manifold with $`O_B(n+q)`$ tetrahedra**. The vertex star bound and subdivision per old edge depend only on $B$. The comparison map back to the input has degree one, induces an integral homology isomorphism and fixes the subdivided original graph. Pullback gives a natural bijection on based actions for every group of exponent dividing $q$, even for groups whose commutator subgroup alone satisfies this bound. All old based loop evaluations and images are preserved simultaneously.

## Why the costs add

The [fixed-denominator construction](../hyperbolic-loops/result.md) at `f292bed5d71d7bc09ded8f9fc13ea1a0b175c131` uses a rotating disk with $9qm$ tetrahedra for $m$ longitudinal intervals. Its central vertex stars also grow with $q$. The following steps replace that attachment throughout.

1. [Reduce the width](collar.md) of the provisional tube grid by grouping at most three columns at a time, using fresh vertices on each level. The geometric sum pays for reaching a four by four torus. A fixed block between opposite square diagonals can realize either elementary shear. Use one block per twist and read the basis from the core outwards.
2. If the provisional parallel has linking number $k$, the columns in provisional coordinates must be $(q,1-qk)$ and $(1,-k)$. Implement the separate powers for the framing and the filling. The [cap printer](cap.py) uses at most $`64m+192(q+|k|)`$ tetrahedra and at most 160 incident at any vertex before the common final subdivision.
3. [Apply the cap three times](transfer.md). Both figure-eight summands are filled with fixed width and $k=0$ before drilling. Thus the ambient mesh for the controlled Myers construction has $O(n+q)$ tetrahedra and uniformly bounded stars. The new knot has $m=O(n+q)$ and $`|k|=O_B(m)`$. Boundary overlays, the straight layer for the comparison map, all twists and all simplicial subdivisions fit the bound.

The manifold and old-edge dictionary use $`O_B((n+q)\log(2(n+q)))`$ bits and can be printed in polynomial time in $n+q$. A polynomial piecewise linear description of the map is also available. No score, action, randomness or hyperbolicity test is needed. The [geometric proof](transfer.md) explains why the actual filling is hyperbolic.

## How much is necessary?

For the specified outer grid and meridian, [the relative lower bound](cost.md) gives $`\Theta(m+q+|k|)`$ even with unrestricted competing stars. More generally the optimum for a primitive column $(a,b)$ is of order $m$ plus the sum of the Euclidean quotients of the absolute coefficients. Closing against one visible basis cycle gives the relevant lens space. The bound includes the whole solid torus up to the stated interface. It leaves other ways of producing a closed manifold open.

## Consequence for the sparse family

Use [local-loops](../local-loops/result.md) at `2e5b175566e938b4b69abae7ea8fb992f900951a` on its specified graph sequence of order $N$. With $q=O(N)$ the new hyperbolic integral homology spheres still have $`\Theta(N)`$ tetrahedra, bounded incidence and pairwise disjoint simple marked cycles of bounded length. The same five-sheeted singles and pairwise exclusive-or readings, their stable-set face and all ties survive. The earlier exponential formulation consequence still requires [Pelleriti and Pokutta v1, Theorem B.1](https://arxiv.org/pdf/2612.35578v1#page=38), **EXTERNAL-PREPRINT S1**. No formulation premise enters the general transfer.

At each sufficiently large $N$ choose the largest $d$ with $`\exp(A_d)\le N`$, using group exponent, and take $`q=\exp(A_d)`$. This [integer rule](degree.py) preserves **all symmetric groups through $`d=(1+o(1))\log N`$** on one linear-size output. The sharper test works since a preferred longitude must map into the derived subgroup. The [degree proof](degrees.md) gives the precise budget criterion. In this universal peripheral test, using $`\lfloor\log N\rfloor`$ without adjustment fails a uniform linear bound by the two-sided oscillation of the prime counting error. The obstruction concerns the test, even with the indicated normal-closure constraint. It need not apply to the extendible actions of a particular exterior.

## Status

[Verification](verification.md) gives the six Lean results, example triangulations and adverse controls. [Prior work](prior.md) separates earlier layering, exponent and closure arguments from the combined claim. This is a proof candidate awaiting independent review. The code prints the relative cap and selects the degree. The full geometric transfer is a proof by construction. A useful distinct review would check the incidence at the coarsening seams, reconstruct the two marked columns directly from the triangulation and audit the use of the inherited drilling lemma on the growing summands.
