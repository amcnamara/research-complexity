# One fixed graph outside a star

**GLOBAL · candidate.** There is one background per size parameter for the whole [general pair question](flag.md#the-two-problems). Only the neighbours of one vertex vary. Even testing at **exactly** $`\lfloor\log_2 N\rfloor`$ surplus on these backgrounds suffices for the fixed-multiple logarithmic question, allowing price exponents to depend on that multiple. With equal counts, a further restriction to **moving one edge** on the star already entails a single ordinary orbit recognition circuit for each fixed template against all other graphs.

These are structural nonuniform comparisons. Every positive test must still accept and reject the two **full** native orbits under arbitrary vertex relabellings. The center, parts, template and background are invisible to that test. The substitutions below use the labelled construction in the other direction.

## The background and its inputs

Fix $`n\ge3`$, $`m=\binom n2`$. Use one singleton part with vertex $z$ and the following independent parts.

* For each unordered target pair $e$ take a part with one vertex for each injection $`p:e\to[n]`$ and bit $b$. Also take a separate two-vertex part with a target bit $`x_e`$.
* For each unordered source pair $f$ take a two-vertex part with a source bit $`a_f`$.

Start with all edges between parts. For two injection parts require that the injections agree on shared endpoints. Between an injection vertex $`(e,p,b)`$ and the bit parts for $e$ and $`p(e)`$ require that the chosen bits equal $b$. These are fixed **pairwise** compatibility edges. No other edges away from $z$ change.

For a template $A$ and target graph $X$, join $z$ to just the vertex $`a_f=A_f`$ in each source part, and to the zero vertex in each target part. Join it to the one vertex in the latter part precisely when $`X_e=1`$. Keep every edge from $z$ to an injection vertex. Thus the choice of $A$ costs one edge per source part in either case. Each $`X_e`$ occurs **once**, positively. The number of parts, number of vertices, number of universal vertices to add and final order before further padding are

```math
\ell=3m+1,\quad W=m(2n(n-1)+4)+1,\quad
u=W-2\ell+\epsilon,\quad v_0=2(W-\ell)+\epsilon,\quad
\epsilon\in\{0,1\}. \qquad (15)
```

Here $`W\ge 2\ell`$ and $`\lceil v_0/2\rceil=u+\ell`$. Also add $m$ independent vertices and $m$ further universal vertices. All universal vertices including the earlier $u$ see **everything**. Outside the universal set each new independent vertex has at most the neighbour $z$. Use any $r$ of those $m$ possible edges. Write $`D(A,X,r)`$ for the result, with the first $r$ chosen in the displayed labelling. Its order $`v=v_0+2m`$ and $`N=\binom v2=\Theta(m^4)`$ are independent of $A,X,r$.

A clique reaching the ceiling-half threshold needs at least $`\ell`$ vertices outside the universal set. Using any of the new independent vertices allows at most two. Hence such a clique uses exactly one vertex of each old part and all the universal vertices. As in [the permutation argument (2)](flag.md#construction), its injections assemble into a bijection. The bits then require every source edge to correspond to a target edge. Conversely such a bijection supplies all the choices. For some fixed constant $H_n$ at each parity this gives

```math
\begin{aligned}
\mathrm{HC}(D(A,X,r))=1
 &\iff \text{some relabelling of } A \text{ is contained in } X,\\[0pt]
|D(A,X,r)| &= H_n+m+|X|+r .
\end{aligned}
\qquad (16)
```

Target permutations transport target parts and precompose their injection labels by the inverse permutation. They leave source bits, $z$ and padding fixed. Source permutations independently transport source parts and postcompose injections. In particular, for fixed $A,r$ the labelled symmetric difference between two targets is reproduced exactly on the star.

## Normalizing the surplus

Take any pair $A,B$ without containment, $`d=|B|-|A|\ge0`$. The pair $`D(A,A,0),D(A,B,r)`$ is native with surplus $`d+r`$. Give its separator the **one** substitution $`D(A,X,0)`$. Every relabelling of $A$ passes. On every relabelling of $B$ the result lies inside a relabelling of the second graph, so positivity forces rejection. No gates are spent. The background after deleting $z$ is always the same at fixed $n$ and parity.

For any fixed $`c\gt0`$ suppose the price on these pairs is polynomial whenever $`d+r=\lfloor c\log_2 N\rfloor`$, even just at even orders. To handle original pairs on $`m_0`$ positions with $`d\le C\log_2 m_0`$, first add isolated vertices to both to reach $`n=\lceil m_0^J\rceil`$ for a fixed integer $`J\ge1`$ with $`cJ\gt C`$. Containment is unchanged. A copy would map all nonisolated vertices into original positions, and unused original positions suffice for the original isolates. Relabellings extend fixing the new vertices. For large $`m_0`$ we have

```math
N=O(m_0^{8J}),\qquad
0\le r=\lfloor c\log_2 N\rfloor-d\le m.
\qquad (17)
```

Thus the restricted price suffices for **every** fixed $C$, by two wire substitutions. Finite exceptions have finite prices by OR over copies of the positive graph. Conversely the general logarithmic assertion includes these native pairs. In particular one can fix $`c=1`$ throughout the test. This argument can increase the price exponent with $C$. If one assumes a common exponent for the **whole band** on these backgrounds simultaneously for all fixed $C$, using $`r=0`$ with the original order and (15) preserves a common exponent in the general problem.

## The equal-weight case already contains one test against all alternatives

The following statements are equivalent, in each case with a polynomial bound independent of the order and of the particular graphs.

1. At surplus zero there are positive separators just for the pairs in (16) with $`r=0`$ and $A,B$ nonisomorphic, where $B$ is obtained by moving one edge of $A$ to another position sharing an endpoint. In the native labelling the two representatives also differ by just one edge moved on the star at $z$.
2. For each fixed graph $H$ there is **one ordinary Boolean circuit** deciding membership in the entire isomorphism class of $H$ on all graphs of that order. It may also supply one witnessing permutation on members.
3. Every ordered pair of nonisomorphic graphs has an ordinary separator on the two full orbits, allowed to depend on both graphs.
4. All equal-weight native yes and no pairs have polynomial positive separators. The same holds with the surplus in any fixed bounded range, with the polynomial allowed to depend on that bound.

Here ordinary gates allow NOT along with binary AND and OR. Statement 2 immediately gives 3. For 3 to 4 use [the fixed-count simulation](flag.md#equal-weights) and [the bounded-surplus recurrence](lift.md#consequences-for-the-pair-question). Statement 4 includes 1. For a bound at a single prescribed positive constant one can also use $r$ in (16) to obtain 1. It remains to prove 1 implies 2.

Fix an $h$-vertex template $H$, $`h\ge3`$, with vertices ordered from one to $h$. For each step $i$ mark the prefix $`1,\ldots,i-1`$ by giving vertex $j$ exactly $`h+j`$ private leaves if $`j\lt i`$, and $h$ private leaves otherwise. Add a distinguished vertex with $`3h+1`$ private leaves and one edge to a selected vertex $`j\ge i`$. Call this marked graph $`H_{i,j}`$. All original vertices and the distinguished vertex have degree greater than one and the private leaves have degree one. Counting leaf neighbours recovers the prefix in order and identifies the distinguished vertex. It follows that

```math
H_{i,i}\simeq H_{i,j}\quad\Longleftrightarrow\quad
\exists\,a\in\mathrm{Aut}(H),\quad
a(i)=j,\quad a(k)=k\ \text{for all }k\lt i. \qquad (18)
```

Such an automorphism extends by matching private leaves. These same-order marked templates differ, when $`i\ne j`$, only by moving the edge from the distinguished vertex.

For each $i$ hardwire the set of $`j\ge i`$ for which (18) fails. By 1 and the substitution (16) we have an ordinary test of $`H_{i,i}`$ versus each such $`H_{i,j}`$, accepting the first orbit and rejecting the second. Let $`T_i`$ be their AND, with the empty AND true. On **every** graph isomorphic to some $`H_{i,j}`$ it accepts exactly the orbit of $`H_{i,i}`$. There are at most $`h^2`$ purchased tests in the whole collection.

Use $h$ successive stages of an ordinary circuit on $X$. For each unused image $w$ evaluate $`T_i`$ on $X$ marked with the chosen prefix images in order and the distinguished edge to $w$. Select the least unused passing image, with an arbitrary fallback if none passes. This is polynomial wiring and Boolean computation, for example by assigning consecutive leaf ranges in vertex order and using the signed indicators of previous choices. No test need be accurate on a graph with an inconsistent prefix.

Indeed suppose $`g:H\to X`$ is an isomorphism extending the choices so far. For each unused $w$ put $`j=g^{-1}(w)`$. The marked input is isomorphic to $`H_{i,j}`$. By (18) the choice passes precisely when $`g\circ a`$ for a prefix-fixing automorphism $a$ can take $i$ to $w$. Every other extending isomorphism has this form. The image $`g(i)`$ always passes. Induction gives an isomorphism at the last stage on every copy of $H$. Finally check bijectivity and every adjacency and nonadjacency against $H$ directly on the selected images. This check rejects every nonmember regardless of the choices.

There are at most $`h^3`$ uses of pair tests, each on marked graphs of order $`O(h^2)`$ before (15), hence on $`O(h^{16})`$ native edge coordinates after (15). This proves a common polynomial price. The advice can depend arbitrarily on $H$, including its stabilizer orbits and the purchased tests. The result supplies no one ordinary circuit for **two variable graphs**. The fixed-template test in 2 would cover all deletion cards in [equation (3)](lift.md) at once. The positive lift there still pays for all the labelled sets when $d$ grows.

## A limitation of padding alone

Even at $`d+r=\lfloor\log_2 N\rfloor`$, if **all** the surplus comes from $r$ then statement 2 suffices. The universal vertices are exactly the vertices of degree $`v-1`$. Each nonsingleton part has internal nonedges, $z$ misses a source choice, and the independent vertices have at most one nonuniversal neighbour. Outside the universals the old parts all have degree at least two, since there are at least three target and three source parts, and $z$ sees every injection. Consequently degree at least $`u+m+2`$ recognizes the union of old parts and universal vertices. Both threshold lists have identical counts on the promises. Use [their two signs](cells.md#exact-information-in-a-positive-circuit) to erase exactly the edges between the independent set and old parts, retaining all universal edges. Now the two graphs have equal counts and still have opposite HC values. Statement 2 and the slice construction apply to these erased graphs. Hence the restricted case of a single move with all surplus in padding is itself equivalent to statement 2. The general test (17) retains the original surplus in the old parts.

## Attribution and checks

[Booth and Colbourn, section 2.2](https://cs.uwaterloo.ca/research/tr/1977/CS-77-04.pdf#page=5) use successive vertex identifications to pass from isomorphism testing to finding a map. [The isomorphic-priors model, pp. 11–12](https://arxiv.org/pdf/2609.37979v1#page=12) also studies problems given templates. Here a polynomial menu of pair-dependent promises suffices because an extendible prefix on a copy of one fixed graph restricts all subsequent queries to that menu. We charge the tests, their repeated use and the final verification. We impose no efficient preprocessing and make no priority claim.

[Choice.lean](Choice.lean) proves the stabilizer correspondence and prefix induction on finite permutations. Both declarations passed Lean 4.19.0 at trust zero with only `propext` and `Quot.sound` printed. [star.py](star.py) checks both parity counts, independent source and target transports at orders three and four (695,520 wire comparisons), 2,880 local bit rows and 4,164 prefix identities on prescribed permutation groups through order five. Use the [replay commands](flag.md#prior-and-checks) with those file names. The graph encoding, prices, equivalences and advice argument are hand proofs.
