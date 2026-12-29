# Can loop traces record a whole Boolean optimization problem?

[Three-hour spike](sprints/marked-covers/SPRINT.md) · [GLₙ comparison](GLN.md) · [Control](CONTROL.md) · [Literature audit](SECOND-LOOK.md) · [Finite checks](probes.py)

**Opening argument for review.** The [GLₙ source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L122-L126) motivates asking when information from several tests comes from one object. Here a single connected cover must answer all the tests. A permutation trace counts closed lifts of a based loop. No automorphic theorem, proof certification or analytic assumption enters the argument.

## The previous question and a change of quantifiers

In the [archived reduction](../../branches/unmarked-icosahedral-fillings.md) a formula determines the space. The cyclic coloring on the formula knot with the supplied cap gives the planted cover. Within that family, given a connected action, sum $5-\mathrm{tr}(\rho(m_i m_1^{-1}))$ over the Wirtinger meridians of the formula knot, using permutation matrices. Zero means all their images agree. The cap table then gives just the reference cover up to relabeling. Testing a given action leaves the problem of finding a second one intact. The [component projector](../../branches/alexander-component-projector.md) and [longitude programming](../../branches/abelian-longitude-programming.md) already explore related distinctions.

Here fix the space and every probe **before** the instance arrives. The instance supplies only coefficients. Can the resulting set of simultaneous readings realize every correlation vector with no spurious responses?

## A control with one space per length

For $n\ge1$ take $1/15$ surgery on the connected sum of $n+1$ copies of $J=T(3,5)$ in the three-sphere. Use the standard meridional amalgamation with common based meridian $m$. Retain the summands' preferred longitude words $l_i$ with the corresponding basings, even after filling. The relation is $m(l_1\cdots l_{n+1})^{15}=1$. The numerator one gives an integral homology sphere.

1. A connected five-sheeted cover gives a transitive action. Its image is perfect, lies in $A_5$ by sign and cannot be a proper nontrivial subgroup of $A_5$ since these are solvable. A trivial meridian kills the knot group. For a meridian of order three or five its centralizer in $A_5$ has that same order. The total longitude commutes with it, so the filling relation would kill the meridian. The remaining type is a double transposition.
2. Fix that permutation. In each summand enumerate $a^3=b^5$ with $m=a^{-1}b^2$ and $l=a^3m^{-15}$. The [archive's table](../../branches/unmarked-icosahedral-fillings.md) gives one cyclic choice with $l=1$ and eight surjective choices with $l=m$. The [check](probes.py) repeats the count in permutations. Write $y_i$ for the choice of longitude bit. Amalgamation leaves the choices independent at fixed $m$. Surgery requires odd Hamming weight. Any first $n$ bits $x$ extend with one forced padding bit. Odd weight guarantees transitivity even at $x=0$.
3. For every tested word put $d(g)=(5-\mathrm{tr}(\rho(g)))/4$. On identity and double transpositions this gives zero and one. Use $d_i=d(l_i)$ for all $1\le i\le n$ and $d_{ij}=d(l_i l_j^{-1})$ for $`i\lt j\le n`$. Then $d_i=x_i$ and $d_{ij}=x_i\oplus x_j$. Thus

```math
x_i x_j=(d_i+d_j-d_{ij})/2.
```

The inverse sends $(x_i,z_{ij})$ to $(x_i,x_i+x_j-2z_{ij})$. This is the classical [cut and Boolean quadric correspondence](https://doi.org/10.1016/0012-365X%2890%2990056-N). The new question concerns the realization of its coordinates on a common marked space. Independently conjugating the longitude factors before multiplying can spoil the identity. Only simultaneous relabeling is free.

The convex hull in the new coordinates is precisely $C_n$. This preserves all maximizing response vectors, including ties. The number of covers giving a vector need not be one. For total weight $w$ including padding there are $15\cdot8^w$ labeled actions, with free simultaneous $S_5$ conjugation since the centralizer of $A_5$ is trivial. This gives $8^{w-1}$ covers over the base. In particular optimizing and counting need different arguments.

The diagram has linear size with fixed slope. Printing a based path out and back for each probe is polynomial even with linear length per word. Transforming integer objectives needs only a factor of two and sums of at most linearly many coefficients per singleton. Validity of a proposed action and its score is polynomial on these explicit presentations. The [clique threshold](CONTROL.md) therefore transfers to this fixed family. This construction makes no claim about hyperbolicity, short embedded probes or the cost of subtraction.

## Sparse observations and the price of cancellation

Retain only pairs in a graph $G$. In product coordinates, maximizing $u=-\sum_{ij\in E(G)}z_{ij}$ exposes exactly the convex hull of independent sets with all retained edge coordinates zero. Project onto the singleton coordinates to get $S=\mathrm{STAB}(G)$. The same projection works starting from the full polytope, where unobserved pairs are discarded. For ordinary formulations this passes a lower bound from $S$ to the response hull. [Pelleriti and Pokutta, Theorem B.1](https://arxiv.org/pdf/2612.35578v1#page=38) supply fixed bounded-degree graphs for each fixed approximation factor. At factor one the asserted bound is exponential in the number of marks. A bound in tetrahedra would additionally need linear total triangulation size. The face argument alone does not transfer approximate bounds on the ambient hull.

Here is a test for **any** proposed exact pair $C_n+Q=R$. Let $A,B$ be the projections onto singles of the exposed faces of $Q,R$ at the same $u$. Then $S+A=B$ by additivity of exposed faces. Fix $\alpha\ge1$ and use the graph family for this factor. Suppose $k$ points $a_j$ in $A$ collectively achieve

```math
h_A(w)-\max_j w\cdot a_j \le (\alpha-1)h_S(w)
\qquad (w\in\{0,1\}^n).
```

Every translate $B-a_j$ contains $S$. Their intersection has support at most the minimum of their supports, hence at most $\alpha h_S(w)$ on these weights. A lift uses $k$ copies of the lift of $B$ with shared output coordinates. Each independent set has a common feasible output and can take different auxiliary witnesses in each copy. Binary objectives evaluate correctly on these points. This meets the formulation convention in B.1. Consequently, conditional on that theorem, $k$ times the inequality count of the lift of $R$ (allowing the face equation) is exponential in $n$. Equations may be eliminated. No efficient algorithm for choosing the list is required. An analogous block diagonal argument prices semidefinite order.

**Adversarial test.** Pair coordinates of the singleton space into disjoint pairs and take $A$ to be a product of segments joining $M e_{2i-1}$ and $M e_{2i}$ on these pairs. For even $n$ and $M\gt (\alpha-1)n$, the binary objectives choosing one endpoint per pair require distinct list entries. Two differing choices incur combined deficit at least $M$ on one pair, while the sum allowed is at most $(\alpha-1)n$. The segment product has a linear lift and can be added to both sides of an identity. Large lists alone cannot price the two lifts. The more interesting problem is to force a large list even after removing common cheap factors, or to prove that some exposed graph face always permits a small list in an appropriate minimal representation. Minimality itself needs a precise definition and proof.

## A stronger target than the control

Try the [archived plat construction](../../branches/high-distance-cover-transfer.md) with path transport. The [signed frame rule](../../branches/longitude-phase-gates.md) already handles oriented travel for specific source colors. Two geometric meridians return under $2E$ half twists when target exponent divides $E$. During such a pure block the conjugating paths on the two strands can still acquire nontrivial group elements. Test whether repeating that block $E$ times kills each transport as well. Prove this with orientations, both closures, base paths and the preferred framing correction. If successful, $E=\mathrm{lcm}(1,\ldots,k)$ for logarithmic $k$ still permits polynomially many literal crossings. The output should transport named words and all sheet relabelings, in both directions. The [slope bound](https://arxiv.org/pdf/0808.1176v1#page=23) only enters once hyperbolicity of the knot exterior is proved. Distance from the meridian to $1/15$ is fifteen.

Preserving unmarked counts, producing three candidates or fitting a different manifold to each requested score leaves the central quantifier open. A successful transfer should also be tested on the archived planted instance, where a supplied action must survive. All proposed deductions here await independent review and prior-art comparison.
