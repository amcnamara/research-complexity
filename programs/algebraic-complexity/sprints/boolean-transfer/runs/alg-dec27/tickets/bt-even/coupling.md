# Why exact rank consistency across prefixes costs exponentially many inequalities

FACE · `alg-dec27/bt-even` · [simultaneous tests within prefixes](joint.md) · [scope](forest.md)

There are two distinct sources of dependence in a greedy parity witness. One is whether the forest selected now respects earlier connectivity. The other is whether the odd-degree choices agree inside a realized forest. Each exact condition below has a hard face. Neither is required of an arbitrary ordinary separator.

## Earlier graph and later edges

Fix an edge order and an earlier prefix $P$. Let $D$ be any set of later edges. Write $`\rho(W)`$ for the number of vertices minus the number of components of $W$, counting isolates. Consider the condition

```math
\exists X\subseteq P\text{ random},\qquad
\mathbb E[1_X]=z|_P,\qquad
h(D)\le\mathbb E[\rho(X\cup D)-\rho(X)] .
\qquad (1)
```

The law may even depend on $D$. An exact joint sample of both prefixes with nested forests satisfies (1). The earlier forest spans $X$, and the selected edges of $D$ must extend it acyclically. On every Boolean yes row the [greedy lift](forest.md) has this property. At binary $z$ its $h$ is forced, since an earlier input path excludes selection and an earlier disconnection prohibits bypass flow.

**Detecting the fractional example.** Stop in a bottom block just after its gaps and before its chords. Take $D$ to consist of its forthcoming chords. At most the number of missing path gaps can be gained in rank by adding these chords, since with all gaps restored the block is already connected. Fixed edges have marginal one. By [the construction](joint.md),

```math
h(D)=\alpha Bk/2\gt(B-1)\alpha=\sum_{\text{block gaps }i}(1-z_i).
```

Thus (1) fails for $`k\ge3`$. Even just the chords at indices $`B/4,B/2`$ exceed their allowance. Their total weight is $`3\alpha B/4`$ and the common initial path up to the farther endpoint loses only $`\alpha B/2`$. Under the [change of order](order.md), stop after the last completion of a block gap. Include in $D$ all later legs of those chord paths. The earlier legs of each such path have marginal one. Each new noncompletion leg can increase the rank allowance by at most one, and contributes one to the left side. With all missing backbone gaps restored, completing a chord contributes no further rank. The same contradiction follows.

## Two late edges suffice for a hard face

Let a polyhedron in any extension variables have boxed $z,h$, contain a greedy lift of **each** yes vertex, and satisfy (1) for every earlier prefix and later pair. Then its extension complexity is $`2^{\Omega(n)}`$ for **every** fixed order. Only a single pair selected from that order will be used. No monotonicity is needed. This is a restriction on the extra coordinates and on how they relate to the input.

Scan the order backwards until a vertex $B$ first has two neighbors $A,C$ among the scanned edges. Use the entire scanned set as the suffix and all earlier edges as $P$. The suffix before the last backwards step was a matching. Use $`D=\{AB,BC\}`$. On the face $`h_{AB}=h_{BC}=1`$, (1) forces the three terminals to be in **distinct** components of $X$ almost surely. Indeed the increment is at most two, and is two exactly in this case.

Off the terminals remove all suffix neighbors of the terminals. Among the remaining vertices the suffix edges form a matching. Keeping one endpoint per matched pair and all isolates leaves at least $`(n-5)/2`$ vertices, with every edge among them and from them to the terminals in $P$. Choose $`4s`$ of these with $`s=\lfloor(n-5)/8\rfloor`$.

We now take successive faces. For each $`i=1,\ldots,s`$ use vertices $`a_i,b_i,c_i,d_i`$ with these allowed terminal lists in order.

```math
(A,B),\qquad (B,C),\qquad(C,A),\qquad(A,B).
```

1. At each vertex make the sum of its two listed terminal edge coordinates one. The upper bound one is valid by terminal separation. Hence in every sample exactly one listed edge is present there. Call its terminal the vertex's label. An edge between labeled vertices can be present only when their labels agree.
2. For each consecutive pair $u,v$ of a quadruple let $R$ be the unique terminal common to their lists. Take equality in $`2z_{uv}\le z_{uR}+z_{vR}`$. This inequality holds sample by sample. Equality forces both indicators of label $R$ to agree, and the pair edge to equal them. Writing $`x_i=[a_i\ \text{has label }B]`$ in the sample, the successive label strings are $`A,C,C,B`$ for zero and $`B,B,A,A`$ for one. In particular $a_i$ and $d_i$ have opposite labels.
3. For each $`i\lt j`$ take equality in $`z_{a_i a_j}+z_{a_i d_j}\le1`$. At most one pair has agreeing labels. The second edge now indicates $`x_i\ne x_j`$ in every sample.

A face of a face is a face. All almost-sure statements hold together for the **one** distribution in (1) for this fixed pair. The resulting face maps into the correlation polytope $`\mathrm{conv}\{xx^\mathsf T:x\in\{0,1\}^s\}`$ by

```math
W_{ii}=z_{a_iB},\qquad
W_{ij}=W_{ji}=(W_{ii}+W_{jj}-z_{a_i d_j})/2\quad(i\lt j).
```

Conversely every bit string gives a connected yes graph. Take the indicated terminal edges and the prescribed equal-label edges, attach all unused nonterminals directly to $B$ in the prefix, then add just $AB,BC$ in the suffix. All those attachments are available since the suffix neighbors of $B$ are precisely $A,C$. The earlier components are exactly the three color classes, so both late edges are selected by the greedy rule. This proves nonemptiness, tightness and surjectivity for the same face. Therefore the inequality count is at least $`(3/2)^s`$ by [Kaibel and Weltge, corrected v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). This is exponential in $n$, or in $`\sqrt N`$ on the $`N=\binom n2`$ input bits.

The proof needs only that on this two-edge face the early coordinates be the mean of a graph separating the three specified terminals. A collection of separate numerical bounds on the expected number of connected pairs need not supply that common law.

## Agreement of odd stars given the forest

A different strengthening asks for a common distribution of final forests with means $h$ and, **conditional on each sampled forest**, odd star distributions whose shared edge marginals agree and are supported in that forest. Gluing along the trees as in [the local parity calculation](forest.md#what-local-parity-certifies-on-any-forest) gives an odd factor in every sample. Equivalently for this implication one could require an actual joint distribution of pairings with edge-disjoint connecting paths. Every forest carrying such a witness has even components. Since $`z\ge h`$ in the box, one can add edges at random to the sampled graph to obtain mean $z$. This preserves acceptance. If every yes vertex is included, the projected set is precisely the yes hull.

At $`z(E)=n/2`$ the exact hull has the perfect matching face, since every vertex must be covered. Its known exponential lower bound applies by [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3). This route to a hard face uses the extra conditional agreement. It cannot be inferred from unconditioned star marginals, even when every single prefix has a joint distribution.
