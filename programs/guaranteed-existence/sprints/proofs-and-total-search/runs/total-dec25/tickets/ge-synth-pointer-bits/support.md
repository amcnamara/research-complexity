# Testing both conclusions of the pointer-to-proof conversion

For literal **bit** depth, the [width-three degree obstruction](width.md#testing-a-signed-identity) can be paired with an exponential size obstruction on the same input. In both constructions below the formula has $M$ clauses on three distinct variables each and $`\Theta(M)`$ variables. There is a positive constant $c$ such that every real signed identity of violation refinements equal to one needs
```math
\text{maximum full width}\ge cM,\qquad
\text{distinct support}\ge 2^{cM}. \qquad (9)
```
The support bound allows arbitrary width and coefficients. It applies after combining equal cubes and dropping conflicts. Both conclusions also hold after the [exact four-occurrence construction](width.md#keeping-exactly-four-occurrences), since it changes the parameters only by a constant factor and projects cubes to cubes or zero.

With [batching and replay](width.md#general-upper-and-lower-tests), each endpoint problem has log size and pointer-bit depth $`O(\sqrt M)`$ even with constant decoders and a pair per clause. Equations (8) and (9) thus exclude **both** width or degree $O(d)$ and size $`m^{O(1)}2^{O(d)}`$ for a general conversion from bit depth $d$ and $m$ sites to such identities. The former fails even with unrestricted size, the latter even with unrestricted degree. This concerns the numerical bounds in [Göös et al., Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=22) if read with bit depth. Their proof queries whole names. Concatenation gives the appropriate loss for this test.

## Direct restriction with one remaining parity equation per cycle

Begin with the [cubic graph](width.md#a-cubic-graph) on $18h$ vertices. Write $`p=\lfloor h/32768\rfloor`$. The character argument there excludes every real identity of full width at most $p$ on its clause formula. We first give a version requiring no polynomial calculus size theorem.

Replace each vertex by a six-cycle, two ports for each old incident edge. Double every old edge into two external edges, joining corresponding ports. The resulting cubic graph has $108h$ vertices, $162h$ edges and $432h$ parity clauses. Place the old vertex charge at one fixed port of its cycle and zero at the others, now using additive bits. The charges still sum to one modulo two. All assignments of these new edge bits are allowed. The following random substitution is used only **after** fixing an entire proposed identity.

* Independently per old edge, choose one of its two external copies uniformly and set it to a fair bit. Set the other to this bit XOR the old input bit. Use the same two values at both ends.
* Independently per cycle, choose one internal edge uniformly and set it to a fair bit. Starting with the port clockwise after this edge, set the next edge to satisfy the local equation, continuing for five ports. Every internal edge is now a function of at most the three old bits incident to the old vertex. The final port is the only possible failure. Adding the six equations cancels all internal edges and leaves the original equation at that vertex. Thus even the final port can fail only on a genuine old violation.

A fixed cube of width $w$ touches at least $w/6$ distinct groups, counting a pair of external copies or a cycle of internal edges as one group. Pick one tested edge per touched group. In a pair it is pinned against the tested bit with probability $1/4$, and in a cycle with probability $1/12$. These pinning events are independent. The substituted edge **functions** need not be independent. A necessary condition for a nonzero cube is that none of these pinning events occurred. Hence
```math
\Pr[\text{the cube survives on any old assignment}]\le(11/12)^{w/6}.
```

If there are fewer than $`(12/11)^{p/18}`$ distinct cubes, one substitution kills every term with $`w\gt p/3`$ by a union bound. Every surviving term depends on at most $3w$ old bits. Include all three old incident bits for each cycle whose internal edge is tested. Each tested external edge needs at most one further bit. The source of the refinement fixes a whole port star, so this list includes all three old bits at that vertex. Expand the term by partitioning on its list. Every accepting cell fixes an old violation there. The resulting real identity has width at most $p$, impossible. Likewise, if all widths were at most $`p/3`$, any substitution would work. This proves (9) on the doubled graph. This is a local version of the [paired restriction](../ge-synth-simultaneous/product.md#pebbling-and-the-common-restriction) at `0678f4e969e162e882d25e0ae2932376702c2740`. A random pinned edge in every cycle keeps the new auxiliary bits from escaping the width test.

## Comparison using known polynomial calculus results

The **original cubic graph** already satisfies (9) via known methods. The following gives the accounting for our graph and our pointwise proof convention. Treat the size bound from this route as a consequence of earlier results. The two arguments for (9) share the cut property.

**Dynamic degree.** Use the character comparison underlying [Buss et al., Theorem 8](https://logic.pdmi.ras.ru/~grigorev/pub/binomial_journal1.pdf#page=12). Here only the balanced-cut condition in terms of representatives is assumed. Let $`k=\lfloor p/2\rfloor-1`$, taking $h$ sufficiently large. Consider supports of size at most $k+1$. Put two supports in the same class if their symmetric difference is a cut. Associate to such a pair the product of the charge signs on the selected small shore of the cut. That cut has at most $p$ edges.

Signs compose. For three equivalent supports the symmetric difference of the first two successive small shores gives a shore of the third cut. It contains strictly fewer than $2h/3$ representatives, so it cannot be the larger shore of this small cut. Thus it is the selected one. Multiplication of signs implements the symmetric difference.

Choose a reference support within each class. Linearly send each character to its class basis vector times the sign relative to that reference. Constants have nonzero image unless zero. A clause violation maps to zero by the star toggle in [the static test](width.md#testing-a-signed-identity), now using the signed vector equality within each class. Boolean and complement axioms are zero as functions. The kernel is spanned by the signed differences within each class. For inputs supported through size $k$, such differences suffice using only supports present in each class of the input, since the signed coefficient sum vanishes separately in each class.

Multiplication by a single edge character toggles that edge on both supports of a difference, preserving their relative cut and sign. Sizes remain at most $k+1$. This proves kernel preservation on inputs of degree at most $k$ for multiplication by either literal, a linear combination of one and this character. Every proof line of degree at most $k$ has character support sizes at most $k$ after interpreting the twins as complements. Linear combination and multiplication therefore preserve the kernel throughout any such polynomial calculus resolution (PCR) refutation. The extra layer allows even cancellation in a product. This contradicts the target one.

**Size and complemented literals.** By the Impagliazzo–Pudlák–Sgall size–degree bound as stated for PCR in [Mikša and Nordström, CCC 2015, Theorem 2.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol033-ccc2015/LIPIcs.CCC.2015.467/LIPIcs.CCC.2015.467.pdf#page=6) and [JACM 2024, Theorem 2.3](https://doi.org/10.1145/3675668), width three on $27h$ variables with minimum degree above $k$ requires PCR monomial size at least $`\exp(\Omega((k-3)^2/(27h)))`$.

To apply this to pointwise identities one must pay for the complement equations. A given real support of size $S$ admits rational coefficients by linear elimination on the finite system with rational entries. Subtract one from the formal sum of the $S$ resulting twin monomials. The polynomial is multilinear with no conflicting literals, and vanishes when twins are assigned complementary Boolean values. [Braulov, Filmus and Smal, v1, Lemma 3.1](https://arxiv.org/pdf/2612.37676v1#page=10) already express it formally as a sum of multiples of the complement equations with polynomial total sparsity. Thus in PCR derive each original monomial by literal multiplication from its source, derive each side monomial times its complement equation the same way, then subtract the side sum from the original sum. The result is formally one. There are polynomially many lines and monomial occurrences in $S+h$, including intermediate linear combinations. Coefficient bit cost plays no role in the lower bound on this count. Consequently $`S=2^{\Omega(h)}`$, proving (9) for the original graph too.

## Adverse checks

Run `python3 -B support.py`. [The script](support.py) checks all 12,288 local six-cycle substitutions, including the direction and location of the one possible failing equation. It also tests signed transitivity for supports of size at most two and cuts of size at most four.

* On the Petersen graph every such cut has a shore of size strictly below one third. All 661 triples of equivalent supports have consistent signs.
* On the complete bipartite graph with three vertices per side, permitting equality at one third gives 36 disagreements among 406 triples. In the script's edge order the integer masks 10, 68 and 160 have pairwise differences with three disjoint two-vertex shores. Their signs multiply to minus one. This defeats this choice of class signs even though the [single scalar test through degree four](width.md#finite-control) passes there.

These finite tests check local components of the arguments. Neither the general support conclusion nor the cited size theorem has been formalized here.
