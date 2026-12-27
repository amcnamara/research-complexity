# The girth cost depends on what the two local maps can read

**The unrestricted bound is false.** For each fixed $`M\ge3`$ there are three-edge-connected simple cubic sources on $n$ edges and simple cubic expanding targets on $N$ edges of girth $`g=\Theta(\log n)`$ admitting an exact reduction with $`N=o(ng)`$. The source expansion in these examples tends to zero. With bounded selector dependence and affine table entries the proposed lower bound **does** hold for all sufficiently large such sources.

## Model and findings

Let $G$ be a connected simple cubic source, $H$ a simple cubic host, with public charges of odd sum on each. Write $`[M]=\{0,\ldots,M-1\}`$. Alice holds the full address vector $`x\in[M]^{E(G)}`$. Bob holds independent unrestricted tables $`Y\in\{0,1\}^{E(G)\times[M]}`$. The indexed word has $`z_i=Y_{i,x_i}`$. A vertex is defective when the XOR of its incident bits differs from its charge. Return any defective vertex.

For each host edge $h$, Alice supplies one binary selector $`\sigma_h(x)`$ and Bob supplies two bits $`b_{h,0}(Y),b_{h,1}(Y)`$. These are separate deterministic functions with no shared input, communication, distribution or error. Public graph data are free. The host reads $`b_{h,\sigma_h(x)}(Y)`$. A fixed map $`\pi:V(H)\to V(G)`$ must send **every** defective host vertex to a defective source vertex for each pair. We do not require a unique defect or a unique preimage. The input lengths in bits are $`n\lceil\log_2 M\rceil,nM`$ and $`N,2N`$, respectively. The address encoding uses only legal codes.

Let $`K_i`$ consist of the selectors changed by **some** two rows differing only at $i$. Put $`D=\sum_i|K_i|`$. This counts the sum, over target edges, of the numbers of essential source addresses. Write $a$ for the maximum of these numbers, so $`D\le aN`$. A literal Bob entry is a source cell or its complement, with constants allowed. An affine entry is a constant plus an arbitrary XOR of cells.

| Bob entries | Selector restriction | Conclusion |
|---|---|---|
| Literal | None | Each $`K_i`$ contains a cycle if the source is three-edge-connected. Thus $`D\ge ng`$. |
| Affine | Fixed $a$ | $`D=\Omega_a(ng)`$ and $`N=\Omega_a(ng)`$, even just assuming source connectivity. |
| Affine | None, source edge expansion $`\rho\gt0`$ | $`D=\Omega_\rho(n\min(g,n))`$. This alone does not bound how many times each selector is counted. |
| Affine, at most four cells per entry | $`a=O_M(\log g)`$ | Some three-edge-connected sources admit $`N+D=O_M(n g^{1-\epsilon})`$, $`\epsilon=\log_{6M^3}3`$. |
| Nonlinear, $`O_M(\log g)`$ cells per entry | $`a\le7`$ | The same conclusion with $`\epsilon=\log_{6\cdot 2^{3M}}3`$. |

The [positive proof](forest.md) starts with the supervisor's constant-table cycle test. For affine slots the decisive extra step is to vary addresses on a source tree. On a forest of changing host edges, each table difference represents a parity of a set of tree defects on the rows that activate it. Taking leading row coefficients bounds the size of that set. The [two constructions](bypass.md) instead distribute a block's defect parity over a tree whose branches guess addresses or guess tables. Only the edges outside the delivery trees need long subdivisions.

There is a universal linear size floor. The row map is injective. Given rows differing at $i=uv$, choose a word defective exactly at $u$ by the spanning tree argument. Put this word in constant tables, except that at $i$ the two chosen cells give opposite bits, with the first row retaining the old bit. The other row has exactly defect $v$. Equal host selector vectors would produce exactly the same host word on this common Bob input, contradicting soundness and odd host charge. Thus $`N\ge n\log_2 M`$.

## Which lower bounds transfer?

For a full rectangle DAG on the host, take the two input preimages of each rectangle and compose every sink label with $`\pi`$. This preserves the full root, arbitrary overlapping binary covers, child enlargement and all merges. A label valid on the entire sink stays valid everywhere on its preimage. It costs no new nodes, including sinks. A host clause naming a wrong star can first be coarsened to its vertex. This direction supplies a lower bound for the host from one for the source.

* [SYNTH, comparison at 412e90d8](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md) shows an unavoidable loss for the specific tuple graph via disjoint cycles. The [startup argument](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md) uses [Chuzhoy–Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=4) and a fixed-alphabet polynomial calculus theorem to give $`\exp(\Omega(N/\log N))`$ at two addresses on every bounded-degree graph family of uniform positive edge expansion and growing order, with odd charges. Here and for the next item the size input is conditional on the [pinned external degree and lifting results](https://github.com/amcnamara/research-complexity/blob/6b5e21f7b80b54b636632b5aa284497023334d20/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md). These use a sufficiently large fixed alphabet, with the explicit witness $`M=2^{32784}`$. They give no automatic exponential source lower bound for every $`M\ge3`$.
* [The earlier regular construction at 76e034c4](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md) gives a linear exponent for specific families using [the geometry of the chosen shear graphs](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/minor.md). Those graphs have eight-cycles. Their embedding is compatible with the girth obstruction. The four-occurrence clause conversion has a separate decoder and is outside the present vertex-map hypothesis.
* On cubic hosts with $`g=\Theta(\log N)`$, any transfer with fixed $a$ and affine entries has $`n=O_a(N/\log N)`$. At fixed $M$, splitting the source rows and having Bob select a defective vertex costs at most $`2M^n|V(G)|-1`$ rectangle vertices. Therefore this class of transfers, by preimages alone, can supply at most an exponent of order $`N/\log N`$. In the two counterexamples even the smaller host relative to $n$ comes with an [independent source upper bound](bypass.md#why-this-does-not-improve-a-lower-bound-on-every-expander) of that same exponent order.
* No obstruction here upper bounds **host** DAG complexity. The unrestricted size question with a uniformly expanding **source** remains open in this argument, as does the size question for global selectors with literal slots alone. A reduction allowed to use the whole forbidden pattern to choose among different source vertices would need its own analysis.

## Checks, coverage and attribution

The reductions and obstructions are hand arguments. They do not depend on the external polynomial calculus package. The high-girth expanding core uses the classical [Lubotzky–Phillips–Sarnak graph theorem](https://www.ma.huji.ac.il/~alexlub/PAPERS/ramanujan%20graphs/ramanujanGraphs.pdf), in the [specific form stated by Alon and Nenadov, Theorem 3.1](https://web.math.princeton.edu/~nalon/PDFS/indunivsodar1.pdf#page=3). The distance argument for degree completion is related to classical high-girth constructions, for example [Reiher, Theorem 2.13 and proof](https://arxiv.org/pdf/2403.13571#page=11). Here a fresh core edge is subdivided for every missing incidence to ensure expansion as well.

The pinned SYNTH note attributes the earlier subcubic routing and median subdivision method to [ChihweiLHBird's December 24 discussion](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json). I use that attribution. The present cost test concerns general separate maps with a fixed vertex decoder. The supervisor proposed the literal prediction and the cycle test. The shared search used girth, Tseitin and cycle terms, lexical and semantic results, the S2AG CS v2 snapshot of 2026-11-10, arXiv metadata through 2026-12-25 and public high-girth graph references. Priority remains open. Independent review of these results is also open.

* [Layer.lean](Layer.lean) checks `exclude_large` and `layer_bound` for masks satisfying the coefficient support hypotheses. Both use `propext`, `Classical.choice` and `Quot.sound`. The local gated XOR cancellation `chain` uses no axioms. This is partial coverage of the positive proof and a local parity identity. It does not formalize the whole construction.
* [checks.py](checks.py) distinguishes all edge types by even subgraphs on the complete four-vertex graph and the complete bipartite graph with three vertices per side. On the three-vertex path at $`M=3`$, all 1,224 nonconstant selector and admissible affine difference pairs pass the cut and leading-term tests. At $`M=2`$ there are eight multiple-cell exceptions. The nonlinear split checks 4,096 guesses times 27 address triples, including disabled and incorrect guesses. It does not materialize a large nonlinear host.
* [bypass.py](bypass.py) checks all two-edge deletions on the first two triangle expansions of the complete four-vertex graph. For one round with $`M=3`$ and minimum girth four it constructs a simple connected cubic host with 152,572 vertices, 228,858 edges and 37,942 attachments. It checks the lack of triangles. On all gate patterns it tests parity by symbolic cell XOR, and verifies that leaf gates cover each source label exactly once per row. The maximum selector dependence is six and the sum is 214,864. A depth-two delivery tree with fixed external tuple has 13,121 edges, 6,561 leaves and maximum dependence nine. The code factors common conditions, leaving 15,756 and 10,824 local cases respectively. The finite core is a prism. This tests degree completion and the maps, with no numerical expansion claim.

Replay at the repository root using the pinned sibling Mathlib checkout.

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth"
python3 -B "$work/bypass.py"
python3 -B "$work/checks.py"
node graph/github_math.cjs "$work/girth.md" "$work/forest.md" "$work/bypass.md"
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Layer.lean"
```
