# Keeping the changing-field obstruction with an acyclic upper bound

[The original matching relation](prefix.md) excludes a cheap acyclic protocol. Here the relation **changes** by adding one independent factor. This tests whether the field distinction in [LIFT](../ge-lift/endpoints.md) can coexist with the full upper side of [Li, Pires and Robere, Theorem 39, second separation](https://doi.org/10.4230/LIPIcs.ITCS.2024.74).

For each odd prime $p$, take the prefix matching CNF on $`K_{p-1,2p-1}`$ and conjoin the pebbling CNF on a pyramid with $p$ base vertices. Both sets of variables are independent. Let $E=(p-1)(2p-1)$ and
```math
N=3E+p(p+1)/2\lt 7p^2,\qquad m=64p .
```
Use full Index on each bit with Alice holding addresses and Bob holding tables. Take the full product domain, including all inconsistent prefix assignments. Output the name of **any** falsified clause of either formula. Every clause can be checked with at most three decoded bits. Allow padding of the shorter input and unused address codes mapped to one. Total length is $`\Theta(p^3)`$ bits. In the [same communication convention](intersection.md) the resulting relation $`T_p`$ satisfies
```math
\begin{aligned}
\max\{\mathrm{PPA}^{cc},\mathrm{PPADS}^{cc},\mathrm{PLS}^{cc},\mathrm{SoML}^{cc}\}(T_p)
&\le O(\log p),\\[0pt]
\mathrm{PPAD}^{cc}(T_p)&\gt p/3,\\[0pt]
\chi_{\mathbb F_p}(T_p)&\gt 2^p,\\[0pt]
\chi_K(T_p)&\le10E m^3\quad\text{if }\mathrm{char}(K)\ne p .
\end{aligned}
```
Thus every fixed field eventually has cheap partitions. An argument using a lower bound over one fixed odd characteristic cannot show this result.

## Pebbling

Use vertices $[i,j]$ for $`1\le i\le j\le p`$, with the singleton intervals as sources. The two predecessors of a nonsource are the intervals obtained by dropping one endpoint. The apex is $[1,p]$. The CNF requires each vertex with all predecessors true to be true and requires the apex to be false. For sources, the first requirement is a positive unit clause.

**All-sink PLS.** Make one vertex per implication labelled by that clause, plus a vertex labelled by the negative apex unit. For a false vertex, go to its first false predecessor, if any, and otherwise stop. Send every true vertex to the extra vertex. The latter stops if the apex is true and goes to the apex otherwise. Give true vertices level $p+2$, the extra vertex level $p+1$ and false vertices their interval length. Missing successors point to self with no strict decrease. Every sink, including an unreachable one, reports a valid clause. One local report reads at most three bits. This works on any bounded-indegree DAG using positive topological ranks for false vertices and the two higher levels for the other cases.

**Uniform degree.** For a monomial indexed by a set of fewer than $p$ vertices, give it value one if that set is reachable from the empty set by reversible pebbling with fewer than $p$ pebbles, and zero otherwise. A reversible move toggles one vertex when all its predecessors carry pebbles. Extend linearly after Boolean reduction. This is the design in [de Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13). Multiplying an implication violation by any allowed refinement of width below $p$ gives value zero. Indeed, expanding the extra literals leaves differences of monomials where exactly the permitted toggle relates the two sets. It remains to exclude reachable sets containing the apex.

Here is a path-blocking proof of the weaker bound needed, following the [classical pyramid argument surveyed by Nordström, §4.3](https://jakobnordstrom.se/docs/publications/PebblingSurveyTMP.pdf). Consider the first time every path from a source to the apex meets a pebble. This cannot first occur on removal or on placing an internal pebble, as the predecessors would already block all paths through it. Thus a source $[i,i]$ is newly pebbled. Choose a path from this source that was free immediately before the move.

For each $`j\ne i`$ take the first interval of that path that contains $j$. Join it from $[j,j]$ by growing towards $i$, keeping $j$ as the outer endpoint, then follow the chosen path. Each such path needs a pebble strictly before joining, as the suffix is free. These initial pieces are pairwise disjoint. On the left they have distinct left endpoints and on the right distinct right endpoints. An intersection between the pieces for $j$ on the left and $k$ on the right would be $[j,k]$. On the left piece this requires $k$ to have already entered the chosen path when $j$ first joined. On the right piece it requires $j$ to have entered before $k$. Hence the new source pebble brings the total to at least $p$. Reaching the apex would block every path, so it cannot occur below this budget. This also annihilates all refinements of the negative apex clause, over any field.

## Transfer with the matching factor

Use [the local port construction](../ge-lift/endpoints.md) at `f7ab8a78912dbadd3921825716f27799f513d98a`, with [independent check](../ge-check-four/review.md) at `66a32924df7e1305117473a3d6ec8a463bdbb74e`. Its PPADS and PPA protocols have $O(E)$ vertices and read at most three decoded bits per vertex. Both can ignore the pyramid. The PLS protocol ignores matching. All three return clauses of this one conjunction. [The composition](intersection.md) gives SoML at the stated cost. The argument requires correctness on every allowed protocol output. It does not require the upper bounds to select every possible violated clause.

The same graphs work with query access before the lift. In particular, every local query procedure reads constantly many Boolean bits and the vertex sets and levels have polynomial range. To put the acyclic graph into the proper-sink grid convention, order rows by decreasing level, subdivide each edge across every skipped row using private positions named by its tail, and add a top source connected in the same fashion to the distinguished vertex. That vertex had no predecessor by construction. Test occupancy of a subdivision position from the tail and head reports. Unused positions are isolated, all bottom flags are zero, and each proper sink is then a genuine sink whose vertex tag is valid. Pad to a square of polynomial size. Thus no free path following, reachability or decoding assumption is needed on the query side either.

For the lower bound use the [prefix design and rank transfer](../ge-lift/transfer.md) at the same revision. Over $`\mathbb F_p`$ substitute each prefix by its corresponding edge sum. Through degree $p-1$, a nonmatching monomial has value zero and a matching of size $j$ has value $`c_j`$ with
```math
c_0=1,\qquad (-1-j)c_{j+1}=c_j\quad(0\le j\le p-2).
```
Both side sizes are minus one modulo $p$. This kills uncovered-vertex errors by counting extensions, and local update errors vanish on assignments with at most one incident selection. See [Braulov, Filmus and Smal, v1, Lemmas 5.3–4](https://arxiv.org/pdf/2612.37676v1#page=15). Taking the product with the pyramid design now annihilates **every** refinement below width $p$ of either kind of violation, including mixed terms. The constant still has value one. Such a product is exactly the field-degree disjunction argument in [Hubáček, Khaniki and Thapen, Theorem 18](https://doi.org/10.4230/LIPIcs.ITCS.2024.63).

For full Index, LIFT's equation (2) with threshold $p$ gives
```math
\chi_{\mathbb F_p}(T_p)\ge m^p/\binom Np\ge(mp/(eN))^p\gt2^p.
```
Specifically, the degree dual gives a full multilinear coefficient of one after sign change. Alternating zero and one-hot Bob tables extracts the $`m^N`$ independent address columns. A summand's fixed violated clause allows restriction to that cube, leaving degree at most $N-p$. Therefore its scaled columns cost dimension at most $`\binom Np m^{N-p}`$, by covering all supports of size at most $N-p$ by the sets of exactly that size. This threshold use does not require knowing the actual minimum degree. The [signed endpoint inequality](transfer.md#why-the-original-labels-are-hard-for-ppad) gives the PPAD bound. On the underlying query instance the same count at local depth $c$ gives a signed subcube identity of width at most $3c+3$ by appending the three-bit verification of the reported clause. Thus $`3c+3\ge p`$ in the fixed-label query convention.

Conversely sum the prefix update errors and final error at each site to obtain one minus its selected degree. Subtract left from right and divide by $p$ when possible. Expanding the local truth tables gives fewer than $10E$ terms of width at most three, each implying a failed matching clause. Splitting by the addresses of just these terms gives the claimed partition bound. This proof ignores the pyramid. In every fixed field it works at all but at most one prime. In the exceptional characteristic the degree obstruction excludes **binary** integer proofs below degree $p$ as well as unary ones.

[Finite pebbling tests](compose.py) enumerate reachable configurations for base sizes two through six and check the scalar rank inequality. They do not enumerate the product CNFs. This extension, including the input change and product argument, is a candidate hand proof.
