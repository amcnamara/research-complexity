# Total Alice additions with one shared NOT

**Decision for the circuit obligation.** Fix a four-regular expander and one charged vertex. Accept words containing one coherent address assignment with at most $b$ extra ports in total. Reject every word below a single Bob table word. There are $P=16v$ ports. Minimize the number $`C_1`$ of physical binary AND and OR gates and unary NOT gates, with at most one NOT including input complements. Charge all producers once, with free sharing, constants, inputs, depth and wires. Redesign is arbitrary, correctness exact on the promise and behavior elsewhere free. Put $`L=\log_2(2C_1+1)`$.

| Graph choice | Findings under the premises below for $`\log_2 v\le b\le v`$ |
|---|---|
| One fixed family chosen before $b$ | $`L=\Theta(b)`$ simultaneously for all budgets |
| Every such expander of fixed positive expansion | $`L=\Omega(\log v+b/\log v)`$ and $`L=O(\log v+D_G(b))`$ |
| Almost every simple four-regular graph | $`L=O(\log v+b/\log(2v/b))`$ simultaneously, with fixed positive expansion |
| Same typical hosts, $`b\le v^{1-\delta}`$ for fixed $`0\lt\delta\lt1`$ | $`L=\Theta_\delta(\log v+b/\log v)`$ |

* [The upper bound](upper.md) is unconditional and deterministic nonuniform. $`D_G(b)`$ is the maximum number of induced edges minus vertices on at most $b$ vertices, allowing the empty set. In particular $`D_G(b)\le b`$. One global threshold guard restricts the location of ambiguous edges. Monotone tests with fixed parity guesses handle the remaining rows.
* [The lower bounds](lower.md) beyond the port floor use the pinned sparse matching separation theorem. The every-host claim also uses the expander minor theorem. A second argument gives the fixed-family result on the very graph from HOST, under its packing, lifting and degree premises. These constructions may give different families. Both count additions against a **single** global positive witness on each word.
* [Sparsity and girth](sparse.md) give the obstruction to extending the linear exponent to every expander. Under the lower premises a polynomial bound on all hosts holds exactly for $`b=O(\log v)`$, whereas some fixed expander family permits polynomial cost exactly for $`b=O(\log^2 v)`$. At $`b=v^{1-o(1)}`$ the minimum possible exponent remains open between the second and third rows. [Counting cycles](cycles.md) explains why both displayed embeddings can import only $`O(1+b/\log v)`$ source scale on typical hosts even in that interval.

## Reproduce the author checks

Run from the repository root. Tested with Python 3.14.0, Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the existing local build.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits
python3 -B "$d/gates.py"
python3 -B "$d/replay.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Excess.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### Testing the continuation on complete covers

[The batch replay](gates.py) represents a wire by a vector of bits across examples on $`K_5`$. It evaluates the increasing part of the circuit after the guard. No circuit is given an actual assignment, set of free edges or list of edited rows. For either budget, increasing an accepted raw positive preserves acceptance by that part. At most $b$ additions imply at most $b$ multiple rows. Empty rows always fail. It suffices to test upper bounds for the remaining negatives because any smaller word still fails the increasing part.

* For $b=5$, use one color per chord of a fixed five-cycle. Leaving all edges blank instead led to **1,736** accepted cases among the 16,384 choices of slope vector and odd right side, despite testing a pin at every vertex. With the five colors all 16,384 were rejected and all 1,024 raw address words passed. These are parameter counts, with repetitions of words possible. All odd right sides occur for any fixed odd charge by changing offsets on a spanning tree.
* For $b=4$, a nonempty negative passing the guard has at least one singleton row $w$. Use five colorings, one for each possible $w$. Its four crossing addresses are fixed. In the other four equations substitute these addresses. The resulting right sides have odd total by cancellation with the satisfied equation at $w$. For each of the 16 singleton tuples, 64 internal slope choices and eight odd adjusted right sides, even allow **all** tuples at the four other vertices that disagree with $w$ on their common edge. This gives a dominating word, possibly outside the promise. Its two colors each contain one internal edge and two crossing edges. The one coloring corresponding to $w$ rejected all 8,192 such bounds for that vertex. This suffices for the AND across colorings. Each of the five colorings accepted all 1,024 raw positives.
* These particular small lists work directly. Neither needs the fixed exceptional set. The test uses the semantics of binary reductions and stops unchanged rounds early. It does not synthesize or minimize a gate list.

### Counting and exterior checks

[The integer subset tests](replay.py) use all 1,024 subgraphs of $`K_5`$ and five budgets. They check the residual density bound, single-edge reductions, the number of unordered deletion sets and the probability in the coloring argument against $`81^{-D}`$ using integer arithmetic. This includes 116,345 eligible free subgraphs with repetitions across hosts and budgets, of which 6,521 have positive excess. A separate 16-vertex example has $D=6$, a dense set of size five, four initial deletions and residual excess two. Exactly 68 pairs among the 18 residual edges work. These are finite checks of the estimates. The asymptotic probability bound uses the hand proof.

For extraction, vary the single charge over all vertices. Enumerate the active tables, active addresses and saved addresses. Test that the exterior is full before lowering, that precisely the active defects give forward differences and that every second negative is below its saved first positive.

| Host | Additions on first restriction | Additions on second | Active pairs | Second negatives |
|---|---:|---:|---:|---:|
| $`K_5`$ | 2 | 0 | 120 | 40 |
| Two copies of $`K_5`$ with one edge removed in each and a common new neighbor of the four endpoints | 10 | 0 | 11,352 | 1,408 |

The second host uses a four-vertex star as the saturated piece. Its center costs seven and its leaves cost one each. Removing that piece leaves two exterior components. An edge joins the two active pieces directly. No finite example serves as an expansion or hardness assumption.

### Formal coverage

[Excess.lean](Excess.lean) uses arbitrary finite edge sets with two endpoints per edge.

* `residual` proves the density conclusion given the excess cap, a maximizing set and the pseudoforest edge inequalities inside it. It prints `propext` and `Quot.sound`.
* `many_erasures` proves the common maximizer and number of lowering choices via a smallest maximizer. `count_deletions` inducts by double counting incidence between first deletions and unordered sets. At excess $j$ and density cap $`k/b`$ above one, it proves $`b^j\le k^j`$ times the number of successful $j$-sets, used at $k=2D$.
* `isolate` proves uniqueness of a free bit in a color with fixed remaining bits and prescribed parity. These last three results print `propext`, `Classical.choice` and `Quot.sound`.

The probabilistic method, gluing across components, gate counts, reductions and asymptotics remain hand arguments. The external results were examined at statement level and their formal projects were not rebuilt. Independent review of this ticket remains open.

## Comparisons and next decision

* The prior [per-row review](https://github.com/amcnamara/research-complexity/blob/6e3ec180d4c9a24b03dfba90320d04e115dd25cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-edits/review.md) permits additions at every vertex. The [uniform-host review](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) treats full closure. Its reviewed HOST proof at `3b08d319` is byte-identical to that proof at the assigned `a8cfaef25`. Neither review establishes the present total bounds.
* [Alon, Yuster and Zwick](https://csaws.cs.technion.ac.il/~hadas/Seminar/Winter1011_236801/Papers/Color_coding.pdf) give the color-coding method. [Bessière et al., Theorem 2](https://arxiv.org/pdf/0905.3757#page=4) relate monotone consistency checking to polynomial decompositions. [Krivelevich, Theorem 1](https://arxiv.org/pdf/1704.00465#page=3) extracts expansion under fixed local sparsity hypotheses. The more direct circuit antecedent is [CHAIN's parity isolation](upper.md#gates-and-witness-consistency). Here arbitrary allowed tuples can destroy propagation along chains. The key additional steps are the fixed dense part, counting many alternative sets of deletions, and allowing a cycle per component after guessing. The lower proof credits the matching source, Cruz's reduction and the earlier guest and extraction arguments at their use sites.
* On 27 December 2026 I compared project records from `6e3ec180d4c9a24b03dfba90320d04e115dd25cb` and the linked published revisions, the program index, lexical and semantic results, public primary statements and offline academic records. Searches covered monotone circuits, treewidth, feedback sets, parity masks, color coding, local sparsity and cycle packing. The academic snapshot used S2AG CS v2 of 10 November 2026 with CS citing records from 2020, July 2026 Crossref links and arXiv metadata through 25 December. Citation probes included arXiv 0905.3757, 1502.04482, 1901.09349, 1011.1058, 1704.00465 and DOIs 10.1145/210332.210337, 10.1137/17m1128721 and 10.1017/S0963548314000844. Local vectors were partly stale and some citation directions and editions unresolved. Priority remains open.
* For review, challenge the choice of a single coloring against **all** guesses on a negative and the ability to glue components after different vertex tests. Test the charge correction when the active piece disconnects the exterior. For further work the missing case is the near-linear budget on typical hosts. The cycle count motivates testing a direct lower bound there without importing a connected piece that spends edits on linearly many disjoint cycles. No conclusion about unrestricted circuits follows.
