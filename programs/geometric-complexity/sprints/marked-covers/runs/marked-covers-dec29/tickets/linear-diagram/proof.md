# Three rows suffice for a linear crossing bound

**Result.** Give an oriented based knot in $`S^3`$ as a literal plat with $`m\ge1`$ adjacent cap pairs at each end and $t$ signed letters. Fix any positive even integer $P$. Set $`b=\max(2,m)`$ and $L=t+b-m$. There is a deterministic mark-independent replacement with $2b$ strands and

```math
N=3P(b-1)+L+(P-2)r\le P\bigl(3(b-1)+L/2\bigr),
\qquad 0\le r\le \lfloor L/2\rfloor .
```

It retains the two boundary cuts of every letter and every exponent modulo $P$, including the inserted zero slots. Its preferred $1/15$ filling is a closed hyperbolic integral homology sphere. This proves $O(P(t+m))$ **literal** crossings. There is no requirement to recognize a minimal bridge presentation or compute a distance.

The method is to use periodic twists to obtain alternation as in [Samperton, v4, section 3.3](https://arxiv.org/pdf/2201.00857v4#page=10), but keep the original ordered word and guard both ends of the plat. The crucial fact is a criterion for two-edge cuts valid for an *arbitrary* intervening word.

## Construction

Read from top to bottom with positions numbered from the left. A positive letter at index $i$ takes the incoming right strand over the left. The downward geometric meridian update is $`R(x,y)=(y,y^{-1}xy)`$. Use common front basing paths. Preserve the direction of the given starting top port.

Only when $m=1$, add a pair at the right and append a positive letter at index two. The old last strand runs under the crossing, around the new bottom cap, up the new outermost lane, back through the new top cap and over the crossing into the original bottom cap. Shrinking the empty right strip removes one curl. This is the right stabilization of the [previous proof](../one-filling/proof.md#the-diagram) at `0051039becb4fdd6ebca6909520c2a414ef57506`. It fixes the old top ports and transports the preferred framing. On geometric meridians the last old pair and new pair $`(u,v,c,c^{-1})`$ become $`(u,c,c^{-1}vc,c^{-1})`$. The bottom inverse-pair equations are exactly $`c=v=u^{-1}`$. Thus even in the narrow case the extension and restriction of top tuples are explicit. Write $W$ for the resulting $L$ letters, each in its own slot.

Form the sequence $`X\,Y\,W\,X`$. Both extra row types start with all exponents zero. The indices are

```math
X=(2,4,\ldots,2b-2),\qquad Y=(1,3,\ldots,2b-3).
```

In particular $Y$ stops before $2b-1$. Slots in each row are disjoint. Take sign $`s_i=\delta(-1)^i`$ for a single $`\delta\in\{1,-1\}`$. Choose $`\delta`$ so that as few letters of $W$ as possible disagree with their assigned signs, preferring $+1$ in a tie. The disagreement count $r$ is at most $L/2$. Replace an exponent $e$ at index $i$ by

```math
a_i(e)=
\begin{cases}
s_iP & e=0,\\[0pt]
e & e=s_i,\\[0pt]
s_i(P-1) & e=-s_i .
\end{cases}
```

Every slot is nonempty, has sign $`s_i`$ and is congruent to its old exponent modulo $P$. Print $`|a_i(e)|`$ individual signed letters, keeping cuts even between two consecutive slots at the same index. Use both original adjacent cap matchings after stabilization. Print the slope $(1,15)$ in the positive meridian and oriented zero-linking longitude basis.

A slot's endpoint permutation depends only on parity. Thus every slot has its original wiring, and composing them and the cap matchings gives one knot with the original directions at the retained ports. For $`\delta=1`$, at the top of every individual crossing the odd position passes over and the even position passes under. At the bottom these statuses reverse by position. Vertical segments at a fixed position and caps between opposite parities therefore connect opposite statuses. For $`\delta=-1`$ all statuses reverse. In either case the diagram is alternating. The reasoning applies through long repeated indices, including runs crossing a boundary between added and original slots.

## A criterion for the shadow

Forget overpasses and use every **individual crossing** as a vertex. An edge runs between consecutive vertices along the projection, through a cap when needed. At every vertex resolve the four half-edges vertically by **position**, following the same column above and below. This is only a device for partitioning the edges. It need not follow the traveling knot strand.

**Lemma.** Suppose the first and last rows each use every even index in $X$ with positive multiplicity, and no other indices. Between them allow any braid word. The shadow has no cut of size two if and only if every interior cap pair $j$, $`2\le j\le b-1`$, has at least one crossing at index $2j-1$.

For necessity, if that index is missing, the vertical line between positions $2j-1$ and $2j$, closed through infinity, cuts only the two corresponding cap arcs. The end rows guarantee crossings on both sides. This also exhibits a diagrammatic connected sum when the plat is a knot.

For sufficiency, the vertical resolution and caps partition the edges into closed walks $`C_j`$, one for each pair of columns $2j-1,2j$. Empty stretches of a column just extend an edge. An even-index crossing at $2j$ is visited by both $`C_j`$ and $`C_{j+1}`$. Call such a vertex shared. An odd-index crossing at $2j-1$ is visited twice by $`C_j`$, once in each column. Call it private. The end rows join all walks into a connected graph.

Suppose a nonconstant binary coloring of the vertices has exactly two edges with different colors at their ends. Each closed walk accounts for an even number of changes. Hence just one walk $`C_j`$ is mixed. All other walks have a constant color each, and adjacent constant walks agree by their shared vertices.

* If $j$ has two neighbors of different colors, its two columns meet opposite colors first in the top row and last in the bottom row. The top and bottom cap edges have already used both changes. The two vertical paths must then be constant with different colors. A private crossing lies on both paths by hypothesis, a contradiction.
* Otherwise all neighbors of $j$ have one common color. There is at least one neighbor since $`b\ge2`$. Every shared vertex on $`C_j`$ has this color. For $`C_j`$ to be mixed, some private vertex must have the other color. Its two visits split $`C_j`$ into two paths, one through the top cap and one through the bottom cap. Each path contains a shared vertex in the corresponding end row, including when $j$ is an end pair. Each therefore changes color at least twice, another contradiction.

This proves the lemma. In the construction $Y$ supplies every required private crossing. No twists have to be amalgamated or flyped to apply the criterion.

## Hyperbolicity of the specified filling

1. **Primeness and reduction.** A separating circle meeting the shadow transversely twice away from crossings and leaving vertices on both sides would give a two-edge cut. Indeed the graph is connected and all degrees are even, so a nonempty cut has size at least two. The lemma precludes such a circle. There are no loop edges. An edge without caps descends strictly, an edge through one cap meets distinct vertices since the end row has only even indices, and a column bypassing the braid joins vertices of the two different end rows. A nugatory crossing would give either a loop edge or a two-edge cut by taking the vertices in one nonempty lobe. Thus the projection is reduced and prime.
2. **The exceptional diagram.** The first crossing in the $Y$ slot at index one has three distinct neighbors. Its upper half-edges run to the first and last crossings of the first $X$ slot at index two, one via the top cap and the other directly. Those crossings differ because $`P\ge2`$. Below is the second crossing of the index-one slot. In the standard closed two-braid projection every crossing has at most two distinct neighbors. Our nonempty diagram is not that projection.
3. **Exterior.** Use the diagram form of Menasco's theorem as stated by [Lackenby, introduction, p. 1](https://arxiv.org/pdf/math/0012185v2#page=1) and [Samperton, Lemma 7 and its preceding paragraph](https://arxiv.org/pdf/2201.00857v4#page=5). A connected reduced prime alternating knot diagram with crossings and outside the standard two-braid case represents a hyperbolic knot. The diagram distinction matters here. The uniqueness of the reduced alternating projection of a two-strand torus knot is included in the cited formulation. Thus the actual knot exterior has complete finite-volume hyperbolic interior.
4. **Filling.** This is a compact orientable exterior with one torus boundary. Its meridional slope $(1,0)$ is exceptional since it yields $`S^3`$. Its absolute determinant with $(1,15)$ is $15$, exceeding eight in [Lackenby–Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1). Hence the requested filling is hyperbolic. Its first homology is the infinite cyclic exterior homology modulo the class of $`\mu+15\lambda`$. The longitude dies and the meridian generates, so this quotient is zero. Closed orientable duality and universal coefficients give the integral homology of $`S^3`$.

## Cost and scope

The added slots cost $3P(b-1)$. The $L-r$ agreeing letters cost one each and the $r$ disagreeing letters cost $P-1$ each. This proves the displayed formula. Two passes over the source and expansion suffice, with $`O((N+t+m)\log(2+P+t+m))`$ bit operations for counters, signed indices and cuts. The crossing count is linear in the literal source size at fixed period. This does not bound a triangulation with local marks.

The [earlier bound](../one-filling/scope.md) at `4fe36d2eb7dcbf41f02e2f45d341801029b69b69` charges each box in a full rectangular layout. That obstruction survives on that layout. Here no extra row is charged per input letter. For the empty two-strand input at $P=2$, the literal word is $(2,2,-1,-1,2,2,2)$. The last source slot after stabilization and the bottom row form a single run with a retained internal cut. Seven crossings cannot supply two twist regions with six crossings each as required by [Futer–Purcell, Theorem 1.4](https://arxiv.org/pdf/math/0412307v3#page=2). The proof above needs neither twist reduction nor a lower bound on twist lengths.

The [framed-period dictionary](../framed-period/period.md) at `2b29420068b3e31b2ef0ba2055c2c34a4cb19919` can now be used whenever its period condition holds. Slot boundaries are recorded as cumulative crossing counts, so every old letter retains both cuts even inside a longer twist region. Translated words use the same common basing and any old top words are copied. Under that separate result $P=60$ suffices for the five-sheeted filled actions, and $`P=2\,\mathrm{lcm}(1,\ldots,k)`$ works simultaneously through degree $k$. The latter still gives polynomial size for logarithmic $k$. Arbitrary even $P$ gives the geometric conclusion and residue agreement alone. No marked list, score or supplied action affects the output.
