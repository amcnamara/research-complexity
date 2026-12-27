# Combining many masks with one deterministic circuit

Here is a mass guarantee for laws with short lists of slope restrictions and a quantitative limit even when the circuit has many alternative ways to combine them. This construction works directly on the input ports. It requires no assumption about the producer and no given partition of the vertices. It is distinct from guessing one complete support per call.

## Monotone failure bits

Use the row vector $`x\in\mathbb F_2^E`$ and the column convention of [the star law](stars.md). A state has a **fixed** edge mask $a$ and two wires indexed by a bit $b$. The wire reports failure of a certificate for the equation $`a\cdot x=b`$. Failure is monotone in the original inputs. On a raw row it must equal $`[a\cdot x\ne b]`$.

* At vertex $w$ initialize every mask supported on its star. For each right side OR the input ports violating that equation. On a column with incident mask $d$ and local demand $r$, the state for $d$ has zero failure at $r$. The state for mask zero always has zero failure at zero. These initializations for all vertices cost $`O_\Delta(P)`$ gates.
* A binary combination of masks $a,c$ supplies mask $`a+c`$. For right side $b$ compute

```math
(f_{a,0}\lor f_{c,b})\land(f_{a,1}\lor f_{c,1+b}) .
```

This takes six binary gates for both bits. For several alternatives with the same output mask, AND their results separately for each bit. Each alternative uses at most eight gates including the final aggregations. Make states only with at least one justification. The resulting DAG is acyclic, and a physical result can feed arbitrary later computations.

* Output failure for mask zero and right side one. When this state is unavailable use constant one.

On every raw row, each fixed combination gives the correct failure bits because the two actual parities sum to the output parity. AND of alternatives leaves them unchanged. Thus every raw row is accepted. At any input zero failure can be certified by following any successful alternative, using the two matching right sides. This does not require consistency of choices at repeated occurrences of a shared state. Price the actual gates once. All operations are monotone, so successful rejection also holds below each rejected column.

## A sufficient mass criterion

Choose a binary computation of the full vertex set from singletons by symmetric differences. It may reuse vertices and intermediate subsets. For each node $S$, give a finite list $`\mathcal D_S`$ of patterns on its edge boundary $`\delta(S)`$, represented as masks zero outside the boundary. If the lists **jointly** contain the restrictions of a sampled support $D$ with probability at least $p$, the test can reject mass at least $p$. The cost is at most

```math
O_\Delta(P)+8\sum_{S=A\triangle B}|\mathcal D_A|\,|\mathcal D_B|.
```

Indeed combine child patterns that agree on the common crossing edges and whose sum is on the parent list. The identity $`\delta(A\triangle B)=\delta(A)\triangle\delta(B)`$ follows edge by edge. Discard unreachable states. For each jointly covered mask, the pattern at every node has zero failure on the actual sum of demands over that set. This follows by induction since demands in the overlap cancel. At the full set the mask is zero and the demand sum is one. The proof handles every odd demand of the covered support, including the canonical convention on a nonspanning connected support.

Lists can be arbitrary subsets. In particular if a family of mass $p$ has projected binary rank at most $k$ on every used boundary, taking all projected patterns suffices with at most $`2^k`$ entries each. The list criterion can be much stronger. Another sufficient condition is that the sum over nodes of the probabilities of missing their lists is at most $`1-p`$. Neither independence of events nor knowledge of the sampled support at execution is used.

## High rank and high entropy can still be easy

Start with any simple cubic Hamiltonian expander $B$ of large even order $v$, for instance as in [the earlier cycle and matching argument](../l2-global/span.md) at `467830140a56f863779f8974894887f7a23b3aee`. Add a perfect matching $M$ in its complement. A Hamiltonian path in the dense complement exists by the longest-path argument in [routing](routing.md), and alternate edges give the matching. The host is a four-regular expander with $`P=16v`$.

Independently take a uniform subset of $M$ and omit either none or exactly one edge of $B$, uniformly among $`1+3v/2`$ choices. Take uniform odd demands. The remaining support is spanning and connected since the Hamiltonian cycle survives as at least a spanning path. Any two supports share at least $`3v/2-2`$ edges. No support has mass above $`2^{-v/2}/(1+3v/2)`$. The linear span of the masks is **full on every edge subset**, since every edge can be toggled alone between two members. Thus every balanced cut has linear projection rank.

Use a binary tree first pairing the endpoints of $M$, then joining whole pairs. After the singleton level every boundary has at most $`1+3v/2`$ patterns because no matching edge crosses. Singleton lists have bounded size. One $`O(v^3)`$-gate test therefore rejects mass one. The single-mask parity guess of [the routing example](routing.md) gets at most the individual support mass. Here even taking exponentially many distinct supports with full variation rank does not suffice for hardness. With no edge omitted from $B$, the same test needs only $`O(v)`$ gates. The polynomial costs are polynomial in $`N=C_1+1`$ by port sensitivity.

## A limit for any such DAG, including adaptive proof choices

The test family above allows every binary combination and all alternatives, without requiring a common tree, a prescribed subset per state or any bound on what a proof can reuse. On raw rows each state is an affine parity or its complement, with Walsh frequencies contained in $`\{0,a\}`$. Each intermediate OR in the combination has at most the four frequencies $`0,a,c,a+c`$. Aggregating alternatives preserves the state function on rows. Even an intermediate gate of the initializing OR reads only one star. Thus [the physical gate inequality](spectrum.md) gives, for the **other** fixed law constructed in [stars](stars.md), mass at most

```math
\exp(-cv)\left(P\,4^\Delta+4s\,\max(4,2^\Delta)^2\right).
```

There is also a direct explanation. Expand a zero-failure proof only for the argument. At a leaf on a sampled column, a successful equation is either the trivial zero equation or the true local equation, since those are the only linear equations holding on a nonempty affine hyperplane. At each proof node let $S$ be the set of vertices whose true equations occur an odd number of times below that occurrence. Its label is the active cut $`\delta_D(S)`$ with right side the corresponding sum of demands. The root has zero cut and odd right side, so $S$ is the full set by connectedness. Descending through a larger child while the size exceeds $`2v/3`$ reaches a node with size between $`v/3`$ and $`2v/3`$, since symmetric difference has size at most the sum of the child sizes. Each physical label gives just **one** fixed candidate edge set no matter how often used. Its presence in $D$ at that size has exponentially small probability by [the containment bound](spectrum.md). This counts the physical labels without charging a proof tree's repetitions.

Thus at size polynomial in $N$ this method can give the desired mass on all laws only if $`\log N=\Omega(v)`$ on the star examples. These bounds say nothing against monotone circuits generating larger row spectra. The different behaviors of the two laws concern the available certificates.
