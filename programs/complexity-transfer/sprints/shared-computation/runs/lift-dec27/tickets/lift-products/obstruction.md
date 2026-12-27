# A barrier to local reductions into one-bit products

**Scope.** Consider the full Tseitin communication problem on an undirected graph with odd total charge. A vertex is defective if its incident edge bits sum modulo two to a value different from its charge. The players give independent local input strings and any defective vertex is a legal output. Count physical nodes of exact binary rectangle DAGs. The root contains all pairs, two children cover their parent with overlap and enlargement allowed, and a single answer works throughout each sink.

On a simple bounded-degree edge-expanding family with specified charges, any separate input maps from a hard full Index Tseitin problem to one-bit AND, with a fixed output map, would yield a **linear-size DAG for the source**. This applies even if any host vertex may be defective and no path structure is preserved. It also applies to fixed decoders of complete wrong patterns. This is a barrier to proving the proposed lower bound by these reductions. The complexity of unrestricted AND on this family is a separate question.

## A linear DAG for separated XOR

Let $G$ have $N$ vertices. If each edge value is $`u_e(x)\oplus v_e(y)`$ with arbitrary local functions, a DAG of at most $8N-6$ nodes suffices for a vertex. Charge Alice's parity at each vertex by its prescribed bit. For a vertex set $S$, let $A(S)$ be the sum of these charged Alice parities over $S$, and $B(S)$ the corresponding sum of uncharged Bob parities. A defect is a singleton mismatch. On the whole graph $A=1$ and $B=0$ since each edge occurs twice.

Take a fixed binary tree of vertex sets with singletons at its leaves. At each tree node $S$ create two rectangles for opposite values of $A(S),B(S)$. Use the appropriate full root. For each nonsingleton rectangle split it into two rectangles by Alice's parity on the left child. On each such part use Bob's two possible left parities to select the next node. If different go to the matching left rectangle. Otherwise the right values are determined by subtraction from the current values and are opposite. Each of the two chosen children contains its case, so no node recording Bob's answer is needed. All histories may use the same child. There are $2(2N-1)$ rectangles of the first kind and $4(N-1)$ of the second. Delete unreachable nodes. For a fixed finite alphabet and bounded degree a constant-size local transcript tree at each singleton recovers an incident pattern too.

There is no bound on local computation. The [December 24 discussion by ChihweiLHBird](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) already gives a quadratic-size parity search tree for separated XOR. Sharing the two parity states per set is the change used here. For surjective separated XOR on a connected host, every single defect is realizable. Pair the vertices in the even difference between the charge vector and that singleton and sum connecting paths modulo two. Thus at least $N$ output nodes are necessary.

## A host that obstructs every fixed vertex decoder

Take a simple graph of maximum degree $D$, subdivide **each** edge once and call the original vertices the core. Give every new vertex charge one. Choose core charges to make total parity odd. Write $N$ for the total number of vertices. This is an admissible expander family when starting with cubic expanders, which exist for all sufficiently large even orders by [Friedman's theorem, Bordenave, Theorem 1](https://arxiv.org/pdf/1502.04482#page=2). Indeed the spectral gap $`\delta`$ gives edge expansion at least $`\delta/2`$ by testing a centered cut indicator. For original edge expansion $h$, let a host cut have $k$ crossing edges. On the side with fewer core vertices let there be $a$ core vertices. Every old crossing contributes a crossing so $`k\ge h a`$. On that side at most $Da$ inserted vertices touch these core vertices and every other inserted vertex costs two crossings. The smaller shore has size at most $(1+D)a+k/2$. Thus the expansion is at least $1/((1+D)/h+1/2)$.

Let $R$ be any total source relation on a full product $`X\times Y`$. Alice and Bob independently map their inputs to one bit per host edge, with no injectivity assumption. The host bit is the product. Suppose a fixed decoder maps each possible defective vertex to a legal source answer on **every** pair where it is defective. The following two statements explain the barrier.

1. If each inserted vertex has a Bob column on which it is correct for all rows, then $R$ has rectangle-DAG size $`O_D(N)`$. The columns can be different at different vertices. Alice and Bob can also be interchanged separately at each vertex.
2. A sufficient condition is that every possible fixed label of an inserted vertex can be made invalid for every row by a choice of column. This holds for a defective-vertex output on a full Index lift of connected loopless Tseitin on at least two vertices. Simply use constant tables matching the charge at the specified source vertex. If an inserted vertex cannot be defective, any column works.

### Why one column is enough

At one inserted vertex, write $(p(x),q(x))$ for the Alice bits and $(a(y),b(y))$ for the Bob bits. Correctness is
```math
p(x)a(y)\oplus q(x)b(y)=1.
```
Fix the promised column. If its Bob pattern is $11$, then every Alice row has exactly one set bit. On **any** correct pair the products must then equal Alice's two bits. If the column is $10$, then $p$ is identically one. On every correct pair the two products equal $`(a(y),1\oplus a(y))`$. The case $01$ gives $`(1\oplus b(y),b(y))`$. The pattern $00$ is impossible.

Use this replacement even on failing pairs. It always gives opposite values on the two edges. Each edge belongs to just one inserted vertex, so these replacements yield a well-defined separated XOR assignment on the whole graph.

Use the linear DAG above. Every inserted check now passes. Hence a returned vertex must be in the core. At such a vertex inspect the **original** two products for each adjacent insertion by revealing at most $4D$ bits in a fixed order. If some adjacent insertion fails, that vertex is a true defect. Otherwise every incident host edge still has its original value and the reported core vertex is a true defect. A deterministic tie rule and the transcript fix the answer, including any requested wrong pattern. The corresponding decoder now gives a valid answer on the entire transcript rectangle. Every local reveal is a binary split and adds at most a constant factor. This construction uses no protocol for the host.

### Lists, exceptions and a quantitative obstruction

More generally, let $b$ count inserted checks having neither an all-correct column nor an all-correct row. Assume that for each host vertex a rectangle DAG of size at most $T$ decodes on the promise that this vertex is defective. Require root, covers and terminal validity on this promise. Allow the same for decoders indexed by vertex and incident pattern. Then

```math
\mathrm{RectDAG}(R)\ \le\ 2^{4b}\left(1+8N\,2^{4D+1}\right)(T+1).
```

First reveal the four input bits at each exceptional insertion. If any fails, decode there. Otherwise retain their original wires as constants within that transcript rectangle. Apply the separated construction to the rest, intersecting all nodes with the transcript. At most $`2^{4b}`$ such copies are used. The final inspection at a core vertex needs fewer than $`2^{4D+1}`$ nodes. Attach the appropriate decoder at each resulting rectangle by intersecting all its nodes with that rectangle. It lies wholly within the decoder promise. The estimate even allows duplication of decoder nodes between different transcripts. Constant decoders have $T=1$.

Suppose the answer on an inserted defect is always in some prescribed list of possible source labels. One column excluding the **whole list** suffices to make this insertion nonexceptional. For a connected source with $t$ vertices every proper subset of the defective-vertex labels can be ruled out by constant Bob tables. Realize a unique defect at an omitted vertex by the path-pairing argument above. For source clause labels, count their distinct underlying vertices. In particular a fixed decoder per host clause at an inserted vertex uses at most two possible source vertices. This covers clause decoders for $`t\gt2`$. If the source requires $`\exp(\Omega(t))`$ vertices and $`\log N=o(t)`$, then
```math
4b+\log_2(T+1)=\Omega(t).
```
Consequently subexponential decoding cost would force linearly many distinct inserted vertices each with **all** source vertex labels in its possible range. This includes arbitrary maps of the entire inputs, independent of their computation cost. If $`t=\Theta(N/\log N)`$ the obstruction applies at the scale of the [two-address comparison](../lift-synth/comparison.md) at `412e90d8004438097c85b921a4df031c72dffaf4`. The barrier itself is elementary. The exponential benchmark at large constant Index range uses the separate [external degree theorem](../lift-synth/degree.md).

## Where the argument stops

On the unrestricted inputs for a single degree-two check there is **no** column that works for every row, or conversely. Restrict both parties locally to $10,01,11$. Six pairs pass. They form a cycle in the bipartite incidence graph. The first product equals one on exactly three cycle edges. A separated XOR on this cycle has even sum since every endpoint occurs twice. Thus the replacement cannot simply be used on the original AND problem. The proof also leaves open the search complexity at arbitrary charges on a general host. Complementing the gadget output on every edge changes effective charges at odd degrees only, so the degree-two obstruction survives a global output flip.

[Repair.lean](Repair.lean) checks the replacement, how exclusion of a list gives the required column, and the explanation of the defective core parity. Run `(cd lean && ~/.elan/bin/lean ../programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/Repair.lean)`. The pinned Lean 4.19.0 uses only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B local.py` here for [finite checks](local.py) covering all 24 possible local triples with a passing reference column, 48 two-by-two maps and all 64 separated assignments on the six-cycle. The global DAG construction, counts and expansion bound are hand arguments. This is a synthesis result awaiting review.
