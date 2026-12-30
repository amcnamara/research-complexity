# Which lifted edges can connect tied optimizers?

GLUE · [Faces](../../../../../../OBLIGATIONS.md) · Author argument

A linear tie on a base edge makes **every** pair of lifted endpoint choices jointly optimal. Requiring a single edge between those choices changes the answer. The following test gives an exact minimum for this stronger observation. It counts base edges containing projections of hidden vertices. The minimum can be large even when the projection and its scalar evaluation are cheap.

## Model and result

Fix a polytope $P$ and observe any graph $E$ of its edges. The entire preimage of an exposed base face in a polyhedral lift $K$ is exposed by pulling back the objective. Over each base vertex $i$ take **all** vertices of its fiber as the labels. Quotient out lineality first, so an edge or vertex always refers to that pointed quotient. Lineality and recession lie in the kernel because $P$ is bounded. Write $`R_{ij}`$ for the relation of pairs of labels joined by an edge of $K$, with transpose on reversal. Call an observed edge *subdivided* if a vertex of $K$ projects to its relative interior. This term records existence, even if some direct edges still span it.

**Claim.** Suppose each vertex has $`k\ge 2`$ labels and each prescribed relation is the graph of a permutation, inverted on reversal. Among lifts realizing these data, the minimum number of subdivided observed edges equals

```math
\min_{\mathcal B}\#\{ij\in E : i,j\text{ lie in different parts of }\mathcal B\}.
```

The partitions $`\mathcal B`$ allowed here must give identity permutation around **every** closed walk of the graph induced by each part. Checking only that a root label can survive all loops is insufficient. The condition applies to chords too. On a simple cycle with nonidentity product the minimum is two, even if the permutation fixes all but two labels. Splitting off one vertex attains two. Deleting one edge would break the cycle but cannot be the entire geometric cost.

## Why a common linear perturbation suffices

Take one generic linear functional $d$ on the lift, strictly negative on every nonzero recession direction. Such functionals contain an open set since the recession cone is pointed. Avoid ties between distinct vertices in each of the finitely many vertex fibers. Write $`c_d(i)`$ for its unique maximizing label there. Every single label occurs for some such $d$ by strict exposure in its fiber, followed by a small perturbation. The vertex fibers are faces with the same recession cone as $K$.

1. Every direct pair in $`R_{ij}`$ occurs as $`(c_d(i),c_d(j))`$ for some $d$. Expose the segment exactly. The exposing functional has strict negativity on recession directions since the segment is bounded. It strictly selects the stated labels within their respective fibers. Perturb to avoid all other fiber ties while preserving those two choices. The perturbed functional need no longer tie the two endpoints.
2. If $ij$ is unsubdivided, **every** such $d$ gives a direct pair. Work in the face over $ij$. Add a multiple of the base edge parameter, pulled back, to equalize the two chosen values. All vertices of this face lie over endpoints, and strict negativity on its recession cone persists. The new maximizing face is exactly the joining segment. A face of a face is a face.

Thus one choice at every vertex works simultaneously on all unsubdivided edges. Even a prescribed direct pair elsewhere extends to an assignment respecting all those edges. This is a statement for relations. Individual pair extensions need not work with each other. Composition along a walk uses existential intermediate labels, and a section of several walks must reuse the same label at each shared vertex.

Now suppose the direct relations are permutations. In each connected component of the unsubdivided graph, a label at one vertex determines all others by transport along paths. Take any observed chord in that component and any label at its first end. By step 1 its prescribed partner occurs with it in some simultaneous choice. Step 2 forces this partner to coincide with the transport along the path, even if the chord is subdivided. Hence **every** $`c_d`$ respects the induced graph in each component. Every starting label occurs, so every internal closed walk acts identically. The component partition gives the lower bound.

[Transport.lean](Transport.lean) checks this propagation and the chord implication from the two incidence properties, plus the triangle contradiction for two unsubdivided sides. The proof requires no inverses in the forward propagation step. The exposure and realization arguments are by hand. From the repository root use

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/tied-cycle
(cd lean && "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/Transport.lean")
```

Lean 4.19.0 reported no axioms for `propagate`, `chord` and `triangle`.

## Attainment, including arbitrary relations across parts

In each part relabel by transporting a root frame along paths in each connected component. Identity around closed walks makes this well defined, so internal relations now pair identical labels. Use a separate $k$-coordinate block per part. Write $`e_{B,a}`$ for its unit vector at label $a$ and $`u_B`$ for the average of its unit vectors. Include the points

```math
z_{i,a}=(i,e_{B,a}),\qquad i\in B .
```

For every observed crossing edge $ij$ with endpoint parts $`B,C`$ and every forbidden pair $`(a,b)`$ include one further point

```math
w_{ij,ab}=\left(\frac{i+j}{2},
 \frac{5e_{B,a}-u_B+5e_{C,b}-u_C}{8}\right).
```

Here vertex names in arithmetic denote their base coordinates. Take the convex hull and project onto the base. Over a base edge only generators projecting onto that edge can contribute, by the face property. Each vertex fiber is the stated simplex. An internal edge has product preimage, with precisely the equal-label pairs as direct edges and no hidden vertex.

For a crossing edge and a tested pair $`(a,b)`$ use the sum of coordinates $`B,a`$ and $`C,b`$. Its value at the two chosen endpoints is one and at every other endpoint zero. Off the matching extra point its value at an extra generator over this edge is at most $`5/8`$. Thus an allowed pair spans an exposed edge. For a forbidden pair, the corresponding extra point uniquely maximizes with value $`(10-2/k)/8\gt1`$, so is a hidden vertex. The midpoint of the two endpoints is $`4/5`$ times this point plus $`1/5`$ times the average of the two fiber barycenters. If the segment were a face it would contain this extra point, which it does not. Hence the pair is absent. This proves attainment, with $`k(k-1)`$ hidden vertices per crossing edge for permutations.

More generally **any** binary relations on observed edges, even empty relations, occur by taking singleton parts and using the same construction. This uses $`k|V(P)|`$ endpoint generators plus one per forbidden pair. The exposed-face test concerns this convex hull itself. Passing to a simplex of convex coefficients gives a small further formulation but may change all the direct relations.

## What the count prices

With $b$ inequalities and free equations, even the pointed quotient has at most $`2^b`$ vertices by active sets. If the minimum above is $h$, this gives $`b\ge\log_2(k|V(P)|+h)`$ **under the label prescription**. The partition minimum need not count inequalities or scalar maxima linearly. There is no assumption of efficient minimization over partitions.

The common perturbation is the edge case of coherent subdivision, compare [Olarte and Santos, §2 and Theorem 2.2 crediting Billera and Sturmfels](https://arxiv.org/pdf/1906.05764#page=3). [Gao, Brodzki and Mukherjee, §2 and Theorem 2.1](https://arxiv.org/pdf/1610.09051v3#page=12) treat consistency of specified group transports. [Pashkovich and Weltge, Theorems 2.2 and 3.1](https://arxiv.org/pdf/1404.2752v2#page=4) force hidden vertices in minimum-size extensions of particular polytopes. Here the extra premise is **prescribed direct incidence** in an arbitrary lift, and the price counts distinct base edges hit. The induced-chord argument and attaining construction are deductions here, with priority open.
