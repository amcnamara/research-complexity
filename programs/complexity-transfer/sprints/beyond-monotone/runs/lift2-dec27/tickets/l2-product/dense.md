# Dense charges reduce to one explicit obstacle

**Unconditional circuit comparisons.** The [singleton proof](product.md) works on every prescribed four-regular expander. Its extension to all charges via exterior corrections has a sharp limitation. On the other hand, the universal odd-charge question is equivalent to the very special family that defeats the corrections.

Throughout, $G$ is a connected simple four-regular graph on $v$ vertices. Write $`C_k(G,\sigma)`$ for the least size on the closed product promise with at most $k$ NOTs. Use $`T_k(G,r)`$ for the ternary port problem defined below, charged at just one vertex $r$. Construct an all-one charged four-regular graph $`H(G)`$ on $`N=11v`$ vertices for odd $v$, and $`N=11v+3`$ for even $v$. For every odd $`\sigma`$, any $r$ and every $`k\ge0`$,

```math
\begin{aligned}
T_k(G,r)&\le C_k(G,\sigma)+65v,\\[0pt]
C_k(H(G),\mathbf 1)&\le T_k(G,r)+21671v+4080[v\text{ even}],\\[0pt]
T_k(G,r)&\le C_k(H(G),\mathbf 1)+221v+255[v\text{ even}].
\end{aligned}
\qquad (6)
```

All maps are AND, OR, wires and constants, with no new NOTs and no replication of the substituted circuit. Expansion of $G$ by a fixed positive constant implies the same with a possibly smaller constant on $`H(G)`$. Consequently for **one global NOT**, the universal $`2^{\Omega(v/\log_2 v)}`$ question for all fixed positive expansion bounds is equivalent to each of the following.

* The same lower bound for $`T_1(G,r)`$ for one prescribed singleton on each such $G$.
* The corresponding $`2^{\Omega(N/\log_2 N)}`$ bound just for $`C_1(H(G),\mathbf 1)`$ on these replacements, with **every** physical charge one.

Indeed subtracting a linear cost and changing order by a bounded factor preserves that lower bound. In particular any sequence of counterexamples with subtarget log size also gives such a sequence on the all-one replacements. These equivalences do not establish either outstanding bound. They translate the [earlier ternary **search** comparison](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/ternary.md) to both order closures at unchanged NOT budget and specialize the [two-link obstruction](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/regular.md) to all orders of the base graph.

## Closed ternary ports

On each edge a letter is a nonempty subset of $`\{0,1\}`$. The two parties choose independently. A pair passes when its intersection consists of a single bit, which is then its value. Alice's port vector again specifies one incident tuple per vertex. Bob marks a tuple **only if every incident letter passes** against his letters and the values sum modulo two to the charge. Accept the upward closure and reject the downward closure, on $`81v`$ ports. There is no promise that the private letters pass. These closed sets are disjoint since agreement on a coherent row would give passage everywhere and correct parity at every vertex.

Swapping the two bit names at selected edges on both sides preserves passage and complements the value on passing pairs. Any even difference of charges is the boundary of an edge set by connectivity. Thus changing from any odd charge to any other is a permutation of ports. In particular the choice of $r$ is immaterial.

For the first inequality take a ternary input at charge $`\sigma`$ by this permutation. Send each letter to its membership bit for one. At each vertex output the OR of the ternary ports mapping to each binary tuple. Coherent positive rows map to coherent rows. Given a witnessing negative column, Bob also uses membership of one. On every present ternary port the incident pairs pass, so membership products equal their actual values. Every present output is therefore below the product column, regardless of any missing ports. Each of sixteen fibers is nonempty and there are 81 terms, giving 65 gates per vertex.

## A simple four-regular all-one replacement

At each vertex keep a single core vertex, except that if $v$ is even replace one vertex by a complete graph on four vertices. Assign its four old incidences to distinct vertices of that clique. Denote each core by $`B_w`$ and its size parity by $`c_w`$. For every edge replace it by a private complete graph on five vertices missing the edge $`uv'`$ between two distinguished vertices. Add two links, one from each of $`u,v'`$ to its corresponding core. There are nine internal edges per inserted block. Give every physical vertex charge one. The graph is simple and four-regular, has the order asserted in (6), $`2N`$ edges, one bit per party per edge and $`16N`$ ports. In particular $N$ is odd.

Orient $G$ to make $`c_w+\deg^-(w)=[w=r]`$ modulo two. The sums match since $`|E(G)|=2v`$ and $`\sum c_w`$ is odd. From an arbitrary orientation reverse edges of a subgraph with boundary equal to the even mismatch. Call the link at the tail first and at the head second.

For expansion, assign each inserted block entirely to its tail core. This replaces each vertex of $G$ by a connected set of size at most $`J=24`$ with one remaining link per old edge. If a cut has $b$ crossings, at most $b$ such sets split. Round each to a representative. The rounded cut on $G$ has at most $`5b`$ crossings since only links incident to split sets can newly cross. For base expansion $h$ the side with fewer representatives originally contained at most $`J(5b/h+b)`$ vertices. This bounds the smaller shore of the physical cut as well. The construction has triangles and makes no assertion about preserving girth.

## From a product word on the replacement to a ternary word

This proves the **second** inequality. For each inserted block regard the two link addresses as a mask $X$ on $`\{0,1\}`$, in the order one, zero. Normalize the empty mask to $`\{0\}`$, leaving the three others unchanged.

1. For each of the four masks $X$ make a signal meaning that some assignment to the nine internal addresses and these two fixed link addresses has its matching port present at all five vertices. OR the $`2^9`$ conjunctions of five ports. This costs $`4\cdot512+511=2559`$ gates per mask. Share all four signals at both endpoints.
2. For each core and each of its sixteen incident link address patterns use its single port. For a clique core instead OR the $`2^6`$ conjunctions over its four vertices with the indicated external addresses and coherent internal addresses. This costs $`64\cdot3+63=255`$ gates per pattern.
3. At each old vertex iterate over the $`4^4`$ lists of four masks, one per incident edge. AND the four block signals and the core signal indexed by the appropriate four link addresses. OR these conjunctions in the 81 fibers of coordinatewise normalization. This costs $`4\cdot256+256-81=1199`$ gates.

The cost outside cliques is $`2v\cdot4\cdot2559+1199v=21671v`$. For a positive word read the masks from a single witnessing address assignment. Every test on these masks and cores succeeds, so the normalized row is present.

For a negative word let Bob use the two link coefficients as a mask $Y$ per edge in the same order and normalize it in the same way. Any true block signal has locally coherent witnesses whose five activated ports are all satisfied by the **same** product column. Summing those equations cancels the internal values. The two link products sum to one, so $`X\cap Y`$ is a singleton. Neither mask is empty there. In particular if Bob has an empty mask no signal on that edge can pass. The first link carries the common bit $z$ and the second carries $`1+z`$. At every true output tuple the core witness has the same incident link addresses. Summing its satisfied equations gives the sum of the four incident link products equal to $`c_w`$. Removing the head offsets gives exactly $`[w=r]`$. Therefore the entire output is contained in the ternary column. Distinct output tuples may use different local witnesses. No test requires choosing a global witness on the negative side.

## From ternary ports to product ports on the replacement

This proves the **third** inequality and gives a check on the polarity of the preceding comparison. In a coherent ternary row use membership of one on the first link and membership of zero on the second. For a passing pair Bob uses the same membership convention, giving products $`z,1+z`$. All prescriptions for Bob will depend only on his private letters and the public graph.

* In the inserted block choose a path $`u,p,v'`$ through a third vertex, ordering the ends first to second. Use membership of zero on $`up`$ and of one on $`pv'`$. On the edge joining the other two vertices put constant one. Put zero elsewhere internally. Use the same prescription for each party. The three path vertices each see $z$ and $`1+z`$ and the remaining two see a constant one.
* At a singleton core its four links already give the prescribed parity. For a clique core choose a center and use only the internal star. At each of the three leaves put the **other membership** of its incident link letter on its edge to the center. Put zero on the three other clique edges. At a passing pair each leaf sees sum one. The center sees the XOR of the four link products plus three, which is one since $`c_w=0`$ there.

To implement this by a monotone map on **arbitrary words**, send each old ternary port to the prescribed binary port at each of its core vertices, taking ORs at collisions. For an ordinary core this takes 65 gates. For a clique it takes at most $`4\cdot80=320`$. At an inserted block form, for each of the three letters, the OR of all $`3^3`$ ports with that letter at the tail. Use these three presence bits as the binary ports at each of $`u,p,v'`$ prescribed by their letters. The three tuples there are distinct since both memberships occur. At each remaining inserted vertex supply the fixed prescribed port. All unspecified ports are zero. This costs $`3\cdot26=78`$ gates per block in addition to the cores.

Every coherent input row supplies the entire prescribed product row. On a negative, presence of a letter at the tail certifies passage against the witnessing column on that edge. This is why the three path vertices may use the identities above even when the two private spaces have no compatibility promise. Every present core tuple has a witnessing ternary port certifying both passage and parity there. Thus Bob's prescribed products certify **all** present physical tuples. Constants on the other two inserted vertices are always correct. The total ordinary cost is $`65v+2v\cdot78=221v`$, with at most 255 extra gates in the even case.

## Exactly where the singleton projection fails

The [exterior mask condition](product.md#a-projection-to-a-partial-conjunction) is also **necessary for that port map**. Take input block $i$ equal to its raw all-zero Bob column and all other blocks equal to all ones. This must give a negative host word. At every vertex except $`o_i`$ the port with all variable addresses zero and all exterior addresses one is present. The witnessing Bob bits restricted to $`E_0`$ therefore satisfy every charge except possibly $`o_i`$. Oddness forces precisely the claimed boundary. This test also works if a different fixed exterior address assignment is used, by restricting Bob's bits further to its one edges.

On $`H(G)`$ with all charges one, in every one-defect assignment all but at most one inserted block have opposite link values. A path of zero edges cannot cross any such block. A zero component can therefore touch at most two old cores and at most eight incident inserted blocks, so has size at most $`2\cdot4+8\cdot5=48`$. A component touching no core has size at most five. All variable edges in the projection would be zero edges of the exterior witness. Thus no connected variable block of growing order can be used. For disconnected blocks the charged component alone supplies a bounded-size search and a bounded-size monotone separator, by enumerating the finitely many coherent rows there.

This obstruction concerns only that map. General separator complexity remains undetermined. An independent proof of the singleton ternary bound or an upper bound on a counterexample to it would decide the remaining universal question through (6). No large-alphabet hardness assertion is used in (6).
