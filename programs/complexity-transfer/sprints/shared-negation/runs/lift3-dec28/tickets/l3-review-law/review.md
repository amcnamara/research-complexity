# A common pair of laws and a linear veto

**Confirmed under the three stated premises.** For fixed positive $`\eta,c`$ and all sufficiently large orders, the same $`\mu,\nu`$ on $X,Y$ work simultaneously for every allowed network $H$. The advantage $`\mathbb E_\mu H-\mathbb E_\nu H`$ is at most $`2^{-cP}`$. Two increasing outputs $`B\le A`$ computed together in $O(P)$ binary gates give $A-B=1$ on the whole chosen positive support and $A-B=0$ on **all** of $V$.

I checked [the second choice of laws and linear veto](https://github.com/amcnamara/research-complexity/blob/f66132a6eb37430e34608bad61d558f500c8b1bb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/computed.md#even-imperfect-global-classifiers) of `l3-weak-guards` at `f66132a6eb37430e34608bad61d558f500c8b1bb`. The pin covers eight files and the [result](https://github.com/amcnamara/research-complexity/blob/f66132a6eb37430e34608bad61d558f500c8b1bb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-weak-guards.json). This verdict excludes the other control laws, sweep, cut, pooling and signed classifier claims.

I previously reviewed the regional outputs, projections, cuts, read bounds and mean advantage implication. The latter exposed a summary of the computed-input claim and parts of the two-law report. Before studying this proof I recorded tests for the direction of advantage, off-support negatives, computed wires and the price of exact amplification. I used the entire socket graph, direct edge tables, deterministic test selection and another local veto to check the argument.

## The one-sided test

Both $A$ and $B$ fit the individual test budget eventually. Applying the asserted bound to $A$ forces $`\nu(A=1)\ge1-2^{-cP}`$. On the negative support $A=B$, whereas $`\mu(B=1)=0`$. Thus the same laws force

```math
 \nu(A=B=1)\ge 1-2^{-cP}.
```

This resolves the apparent conflict. The test of $B$ has a large advantage in the reverse direction. Any increasing function of the pair that accepts $(1,0)$ must accept $(1,1)$ too. The numeric difference describes an event. Neither a subtraction gate nor a free complement is allowed in $H$.

## One fixed pair of supports

Keep the [labelled ordered split construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) including constants, every split tree, the ordered requests and matching, and the singleton charge at the first core vertex. Write $P=16v$. Use the [three lower inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication) of induced packing, Index lifting at $`q=2^{32784}`$ and connected rational Tseitin degree.

Take the packing at its full order $`n=\Theta(P)`$. The skeleton itself expands with fixed constant $h$. Keep every socket cycle and link. Choose one reserved socket $o$ and use its anchor. Each socket has one permission bit per tuple of incident labels in $[q]$. A row chooses exactly one tuple per socket from a common assignment of labels to edges. A column gives one independent binary table of length $q$ per edge. It permits exactly the tuples whose addressed entries sum modulo two to $`[u=o]`$ at socket $u$.

Use the [direct permission map](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants). At each distinct tuple vertex fix the zero star on. Its permission bit enables the one further star activating all incident cell edges and also the unit edge at $o$ when present. Allow even parity at the interiors of every cell tree and the selected unit tree. A split link uses both halves and the edge joining their roots. All other unit trees are inactive.

Use one existing matched request at the selected anchor. The [core path construction](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md#what-each-permission-word-means) simplifies for a single anchor. Start a depth-first search in the cubic expanding core at its matched neighbor. When one third of the core has finished, all edges leaving the finished set lead to the active stack. Expansion and maximum degree three force a stack of linear length. This gives a simple path from the matched neighbor, with no change to any matching or tree.

Require equality between the unit tree and the request at the anchor, and along this path from the request to the far end. The far end, called the source, requires one on its path edge. Every unused incidence at a constrained vertex is zero. Enable just the zero star elsewhere. No optional padding is needed. Thus each raw port is a constant or one uncomplemented permission wire. Denote this map by $`\pi`$.

* **Rows.** Turn on the selected tuples. Each addressed cell tree has two selected leaves, and the selected unit tree has one chosen tuple and the anchor. Connect each such pair inside its tree and set the request and path to one. The resulting coherent assignment puts each row image in $U$.
* **Columns.** Give all edges of each cell tree the same slope, namely the logical table bit at that label. Give slope one to the selected unit tree, the request and the path, and zero to every other edge. Each allowed star has slope dot product zero except at the source, where it is one. Indeed a permitted tuple at $o$ has logical sum one cancelled by its unit incidence. Other permitted tuples have sum zero. Parity and equality take care of all interiors. Choose offsets one along any host path from the source to the charged vertex and zero elsewhere, using the empty path if they coincide. The two entries $`p_e+s_e t`$ on edge $e$ with offset $`p_e`$, slope $`s_e`$ and address $`t\in\{0,1\}`$ now satisfy the prescribed charge on **every** enabled star. This puts each column image in $V$.
* **Residual.** For any logarithmic region break equality at an interior path vertex outside it. Set the path from the source up to that vertex to one and everything beyond to zero. Every row inside the region uses an enabled tuple with free boundary. Thus $`F_+=1`$ even with every permission disabled. For a unit response at the source, its hull forces a one and the directions at subsequent internal path vertices transmit it. The edge to the first missing vertex must be zero, a contradiction. Thus $`F_-=0`$ even with every permission enabled. The whole image lies in $Z$.

Let $`X_0\subseteq X`$ and $`Y_0\subseteq Y`$ be the two nonempty sets of images of rows and columns respectively. No distribution has yet been chosen.

## Quantifiers and physical cost

A binary monotone separator of $`X_0,Y_0`$ of size $g$ pulls back through $`\pi`$ at no cost. For each gate take the address rows on which it is one times the table columns on which it is zero. At an OR the row side gives a covering child and at an AND the column side does. The output rectangle is full. A nonempty input sink identifies a selected tuple violating its socket equation. Constants yield empty rectangles. The connected output cone has at most $`2g+1`$ nodes including inputs by counting wires. This construction keeps all sharing.

The [socket cut estimate](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) applies at this order. If a cut in the inclusive middle third has boundary $d$, at most $d/2$ cycles split. Round each cycle to its representative. The smaller rounded side has at least $`n/3-d/2`$ owners, and at most $`d+\Delta d/2`$ links cross after rounding for degree bound $`\Delta`$. Hence $`d\ge hn/(3(1+(\Delta+h)/2))`$. The graph is connected, and the reserved charge is odd. By the assumed lifting and degree statements its minimum middle boundary is at most $`768\lceil\log_2(2(2g+1))\rceil`$ if the separator exists. Thus every such separator costs more than $`2^{\gamma P}`$ for a sufficiently small fixed $`\gamma\gt0`$. This uses only coherent rows as positives. If the all-ones word is also required, monotonicity already accepts it.

Put $`c=\gamma/20`$, $`\eta=\gamma/12`$, $`r=2^{-cP}`$ and $`S=2^{\gamma P/3}`$. For a predicate of arity $a$ take the OR of the conjunctions corresponding to its minimal true inputs in the formal cube. Empty terms and empty disjunctions use constants. Formal monotonicity gives equality on all inputs, including repeated or correlated arguments. Process nodes in topological order and reuse each produced output. Every allowed network therefore has a positive binary implementation of size at most

```math
 2^{\eta P}\left(2+(\eta P+1)2^{\eta P}\right)\le S
```

eventually. The argument charges each high-arity node once in the original network and each replacement gate once in the expansion. Inputs, constants, wires, fan-out and depth are free. The bound is independent of the number of paths to a producer.

### Independent law argument

Take as tests **all** positive binary circuits of size at most $S$. Suppose every pair of marginal laws on $`X_0,Y_0`$ admitted a test with positive-minus-negative advantage greater than $r$. Apply the [weighted list theorem](https://github.com/amcnamara/research-complexity/blob/d3a03ce53bd6691a4a8c20d8978f86806d342fd7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-mean/Uniform.lean) with the unadjusted bit responses and

```math
 N=\left\lceil64(P+1)/r^2\right\rceil,\qquad
 |X_0\times Y_0|\le4^P\lt \exp(Nr^2/32).
```

For clarity, start each pair with weight one. At each round use the two marginals of the normalized current weights to select a test. Its payoff $`z=H(x)-H(y)`$ has weighted mean at least $r$ even for correlated pairs. Multiply each weight by $`e^{-rz/8}`$. Since $`e^{-t}\le1-t+2(r/8)^2`$ for $`|t|\le r/8`$, the potential decreases by a factor at most $`e^{-3r^2/32}`$ per round. After $N$ rounds its total is strictly less than $`e^{-Nr^2/16}`$. Every pair therefore has cumulative payoff greater than $Nr/2$ on the same list.

Threshold the number of accepting tests at the minimum positive count. This accepts all of $`X_0`$ and rejects every $`Y_0`$. The [Lean contrapositive](HardLaws.lean) checks simultaneous existence of the two laws from the impossibility of such an exact threshold, allowing repetitions. Appending a bit to a count table updates a threshold by OR of the old threshold with the AND of the bit and the preceding threshold. Thus a physical binary separator costs at most

```math
 NS+N(N+1)
 \le 2^{(\gamma/3+2c)P+o(P)}+2^{4cP+o(P)}\lt 2^{\gamma P},
```

a contradiction. Consequently **one** pair of laws works for every test in this larger class and hence for all the requested networks. The final circuits have no randomness.

The pinned minimax argument also works. Failure gives a strict uniform gap above $r$ by compactness and finiteness of the truth tables. Expected payoff on arbitrary pair laws depends only on their marginals. Finite minimax gives one mixture. For $`\lceil4(P+1)/r^2\rceil`$ independent draws the two-sided Hoeffding union bound at tolerance $r/2$ over distinct words is at most $`2^{P+1}e^{-2(P+1)}\lt1`$. This preserves strict separation and fits the same exponents.

## A veto valid on every negative

The [pinned pair](https://github.com/amcnamara/research-complexity/blob/f66132a6eb37430e34608bad61d558f500c8b1bb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/computed.md#even-imperfect-global-classifiers) requires all fixed-one pins, a nonempty list per socket and a common label at the two ends of each edge. Its veto detects two distinct tuples at any one socket. When this veto is zero, each nonempty list is a singleton, so edge agreement forces a coherent logical row. This works at every link and every cycle edge.

I checked a second pair. Let $G$ require only the fixed-one pins and nonempty socket lists. Let $B$ be the OR over all edges and all pairs of endpoint tuples assigning **different** labels to that edge, of the AND of their two permission bits. Set $`A=B\lor G`$. This gives increasing $`B\le A`$ everywhere. The graph has $O(P)$ sockets and edges and the number of tuples per socket is bounded by $`q^3`$, a fixed constant. Both versions cost $O(P)$ binary gates jointly including the pin test, all comparisons and the final OR.

Every word of $`X_0`$ hits. Conversely, on any raw word with $A=1,B=0$ choose an arbitrary enabled tuple at each socket. No two adjacent choices conflict. The choices specify a logical row whose image is contained in the raw word, since every fixed-one port is present and every other required one is a chosen permission. Extra ports cause no difficulty. The word belongs to the upward closure $U$. A coherent physical row cannot be covered by common tables with odd total charge, since summing the selected equations counts each edge twice. Thus no member of $V$ hits. [Veto.lean](Veto.lean) checks increasing order, coherent row hits, extraction of a contained row and the negative conclusion given this disjointness.

Both safeguards matter. Without fixed-one coverage, keeping only the tuple permissions of a coherent logical row gives a false hit. The all-zero table covers those ports because the charge is in the core. Without either form of veto, take a logical column for which each edge table takes both values. Every socket has at least two incidences. Any one label extends to a permitted tuple by adjusting a different incidence. Thus all nonemptiness and individual edge agreement tests pass on an actual negative.

## Verification and limits

[Lipton and Young, Theorem 2](https://arxiv.org/pdf/cs/0205035#page=3) give small uniform strategies in finite games. [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) uses directed discrimination on accepting and rejecting laws in a disjunction lower bound. [Krajíček and Oliveira](https://arxiv.org/pdf/1704.06241#page=2) study extra oracle inputs controlled by locality. Here the operation charged as one node is an increasing function of a bounded number of incoming wires. No oracle advice is available.

I searched the historical and program indexes, including semantic matches, for directed discrimination, monotone preprocessing and the direct permission map. Local history was marked stale. I checked references and citations for `cs/0205035` and its [proceedings DOI](https://doi.org/10.1145/195058.195447), `2608.07611`, and `1704.06241` and its [journal DOI](https://doi.org/10.4086/cjtcs.2018.001). Partial S2AG CS data were dated 2026-11-10 with citing years from 2020, Crossref links through 2026-07 and arXiv snapshot 316 through 2026-12-25. The graph lacked full reference lists and I did not resolve a separate published edition of the sunflower preprint. Priority remains open.

Use the sibling Mathlib build from the checkout root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-law
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

[Replay](verify.py) uses Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust zero and fatal warnings. The list dependency, five new results and [pinned score lemmas](https://github.com/amcnamara/research-complexity/blob/f66132a6eb37430e34608bad61d558f500c8b1bb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/Scores.lean) report only subsets of `propext`, `Classical.choice` and `Quot.sound`. The relevant pinned lemma checks agreement at a single label. The installation, physical costs, lower-bound application and asymptotics remain hand proofs.

The [independent finite checks](check.py) used Python 3.14.0 and a four-socket, two-label analogue on a simple four-regular graph of 107 vertices. They verified 16 coherent rows, 256 columns with 45,824 enabled tuples, 2,814 connected regions of size at most four and 71 source unit failures. Both vetoes agreed on all 131,072 combinations of permissions and fixed-one coverage. All 168 increasing four-input truth tables passed 1,344 evaluations on shared computed arguments. The [pinned tests](https://github.com/amcnamara/research-complexity/blob/f66132a6eb37430e34608bad61d558f500c8b1bb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/scores.py) reproduced 4,096 triangle cases. These controls do not establish asymptotic hardness.

The result bounds only positive-minus-negative acceptance for positive networks. It gives no such bound in absolute value, for a numerical difference of two increasing outputs, or for arbitrary signed gates. The linear pair works on this support. Its coverage for an arbitrary positive law is outside this verdict.
