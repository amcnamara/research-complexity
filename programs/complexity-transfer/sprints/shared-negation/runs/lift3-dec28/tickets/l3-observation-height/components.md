# Which dependent switches can restore the test?

The [simultaneous escape](escape.md) extends to a product of many affine factors of logarithmic dimension, even when there are exponentially many possible projected switch addresses. There is no hypothesis on the decoder's running time. The following implementation includes a decoder in the physical budget.

Use the same omitted vertices $T$, monotone data $D$ of length $L$, affine solutions $Z$ and projection onto the address tuples of $T$. Let $`d=\lfloor4\log_2 P\rfloor`$. For a nonempty projection take its finest product decomposition on these vertices, into affine factors, without splitting any vertex. Write $A$ for the union of factors of dimension greater than $d$. For empty projection set $`A=\varnothing`$.

**Claim.** A single sufficient observation within $`P^8`$ has at most $`1+16|A|`$ changes on any chain with $D$ fixed. With one switch port at each vertex of $T$ and nothing else changing the bound is $`1+|A|`$. If $A$ is empty, the only variable signal is the decision on every such chain of promised inputs.

## Find the factors on one data slice

Use the [same weight implementation](escape.md#a-general-sufficiency-rule-on-the-original-vertices). Given $D$ in both signs, find one projected point, and project a homogeneous basis of the full system, deleting dependencies by row reduction. Take the reduced basis with a pivot column unique to each row, treating the four coordinates of each omitted vertex as a group. Use zero rows and columns to pad. Join a basis row to every vertex where it is nonzero. Connected components, including isolated omitted vertices, give a factorization. Rows in different components have disjoint supports, so arbitrary component sums combine. For any Cartesian decomposition on whole vertices, each reduced basis row lies inside its pivot factor. Indeed its projection to another factor, extended by zero, is a direction of the full space and vanishes on every pivot column. It is therefore zero. Thus the components refine every such decomposition. The dimension of a component equals its number of basis rows.

For each component of dimension at most $d$, form the OR over projected points of the AND of their raw tuple ports. The projection is supplied by the signed data alone, even though the point tests use raw positive inputs. AND these results for all small components. Set this aggregate to zero if $Z$ is empty. Give the aggregate, and give raw ports at vertices in $A$, gating the remaining ports to zero. Clip every output to its data slice as before and supply $D$ too.

A positive passes the aggregate and has a point on every large factor meeting the raw lists. Require on the large factors a point meeting the affine hulls of their respective lists, by solving the joint linear system on those factors. Together with passing small-component witnesses this would extend to a point of $Z$ meeting every hull, impossible for a negative. The decoder thus suffices. At fixed $D$ there is just one increasing aggregate and the indicated raw reports. In fact each omitted list has at most two points, since no two differ in two or more positions. From empty through a singleton to a pair there are at most two additions there. This improves the general bound to $`1+2|A|`$ for the detector in [the construction](escape.md#finding-the-switches-without-seeing-the-installation).

## Gate count

With both data signs, matrix operations and transitive closure on the incidence graph cost $`O(P^3)`$ per slice. One may use every vertex in turn as a component representative and duplicate tests. For each of $`O(P)`$ representatives, compute membership of all rows, the prefix counts and whether more than $d$ rows occur. Select the first $d$ rows padded by zeroes using the counts. This costs $`O(P^3(d+1))`$ over representatives, including selecting up to $`O(P)`$ bits per row from $`O(P)`$ candidates. For a representative of a small component and each of the $`2^d`$ patterns, compute the tuple indices by adding the selected rows to the base point. For each vertex allow nonmembership in this component or the indicated port, then AND over vertices. All signed selectors are obtained solely from the data. Skip absent representatives and large components in the aggregate.

This gives at most

```math
 O\big(P^4(d+1)+P^3(d+1)2^d\big)
   =O(P^7\log P)
```

gates over the data slices, including their positive guards. The decoder searches the data weight and the weight of the selected masked ports as in [the first escape](escape.md#a-general-sufficiency-rule-on-the-original-vertices), for at most $`2\log_2 P+O(1)`$ NOTs. It has both signs of the data and the selected ports by these counts and omitted-coordinate tests. Rebuild the factors once, test the large ones by linear equations on the basis coefficients, and combine with the selected aggregate. This fits the same asymptotic gate count and hence the stated cap eventually.

## The obstruction at the full switch set

Allow a variant of [the installation](installation.md) with possibly dependent switch directions, retaining its local wiring, including one variable permission per switch and the detector property. At a parameter for which the fully open word is positive the projection has switch coefficients in a nonempty affine space. Its directions are the kernel of the map sending the switch units to their classes modulo $U$. Thus its support, the set of coordinates nonzero on at least one direction, is independent of the parameter. A coordinate in this support can take both values. In particular **closing just this switch at the full set still leaves a positive**. Every large factor is contained in the support because a vertex fixed throughout the projection is an isolated factor.

Consequently, asking even at **one** parameter that all but $`r=o(P)`$ switches at the fully open word be individually necessary already forces $`|A|\le r`$. At every other parameter the direction space is unchanged or the projection is empty. This one observation then has height at most $`1+r`$ on all those switch chains. When every switch is necessary, the first escape suffices. Thus preserving a simultaneous critical-edge hypothesis up to the top with few exceptions defeats a proposed lower bound confined to this family, even with dependent switches.

A potentially different test would charge only an initial range of sizes, with large dependent components at the fully open set. Independence on every tested prefix need not imply independence there. This is the first point at which the full-set argument stops. Nothing here rules out large height on other chains of the same observer.
