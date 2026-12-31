# Separate erasure test for two unrestricted lifts

The [circuit test](erasure.md) uses two orientations per gate. Its packing and erasure conclusions have a one-column version for $V$. The ordered split potential, the incoming-wire test (23) and the relay construction are specific to circuits.

Use the same prices (2) with the same register, ignoring constants. At the current length take arbitrary real polyhedral lifts of $Q$ and $`R=C_m+Q`$ with any nonempty polytope $Q$, and count all inequality positions in the pair. Work in the direct sum of the direction duals of the two affine hulls. Write $L$ for the pair of pullbacks of a common price, and $`d_i`$ for the normal of row $i$ in its own summand. Since $R$ is full dimensional, $L$ is injective. Fix a decoder $F$ with $`FL`$ reading the mixed price block.

For every sign $a$, choose one open patch of perturbations on which the exposed faces of both projected polytopes are fixed. Such patches exist by the finite vertex lists. Let $`I_a`$ be the positions tight throughout the full preimages of these faces in their respective lifts. On the patch the pulled-back objectives lie in the span of $`d_i`$ for $`i\in I_a`$. Indeed in each preimage, averaging witnesses of slack gives a point strict on every remaining inequality, or take any point when there are none. Every direction in the common kernel of the tight rows within the affine hull permits small moves of both signs. The objective must vanish on that kernel. No bounded-fiber or vertex assumption on the lift is needed.

Subtract objectives on the patch. Since the differences of the perturbations span $`\mathbb R^u`$, choose row vectors $`x_i(a)`$ supported on $`I_a`$ such that

```math
                       LT_a z=\sum_i d_i\,x_i(a)z
                            \quad\text{for every }z.                           \qquad (25)
```

A linear choice follows by lifting a basis. These are coefficients of **variations**, so signs are unrestricted. The supports must come from the actual two exposed faces at the common price. Merely adjoining redundant rows with the right normals would not ensure (25) on those added positions. Choose the arrays once across all groups, with one row per position.

Now use the definition of a sufficient set in [the test](erasure.md#the-test) on the $`x_i`$. Whenever its combination is nonzero some position in the set belongs to $`I_a`$. The proof of (21) with the same weights and cost therefore bounds the number of rows tight at one common trial. Impose the maximizing face in each lift by equations and turn every inequality tight throughout into an equation. Projection to all retained singles and pairs yields a feasible pair for the smaller task. Indeed at the common price the exposed face of $R$ is the Minkowski sum of the other two exposed faces, and (2) gives the full smaller hull for the first summand. No new inequality is required.

For a bound $s$ on the tight counts, the same disjoint packing argument gives $`|H|\le ts/\gamma`$. Outside $H$ at least $`u^2-|H|`$ dimensions of the mixed functions survive, since each erased position cost just one row in (25). For every fixed decoder this also follows by requiring $C$ to annihilate the $`|H|`$ decoded normals as in [the circuit proof](erasure.md#what-a-cheap-survivor-would-require). All the comparisons in (24) apply with costs measured in rows and $G$ replaced by $V$, including recomputing (25) after any redesign. This is a hand proof with **Open** unrestricted rate. It does not use a converse to the simulation of circuits by lifts.
