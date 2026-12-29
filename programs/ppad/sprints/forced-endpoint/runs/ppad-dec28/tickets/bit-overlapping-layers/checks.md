# Tests and scope of the overlapping example

See the [main obstruction](obstruction.md), [two graph choices and printing costs](graphs.md), [affine and dense changes of variables](boundary.md) and [tree rank extension](trees.md). The obligation is [structure](../../../../../../OBLIGATIONS.md). This is a candidate with hand proofs, small formal lemmas and finite checks. It has no independent review credit.

## What changes

I wrote the [earlier phase argument](https://github.com/amcnamara/research-complexity/blob/056a5f8f2de073760d56d0f90ef81303dc610d91/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy/comparison.md) and had seen the [disjoint WIDTH copies](https://github.com/amcnamara/research-complexity/blob/765b3e12a8ce6266c588da40b6cbd50809ba5f18/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md) and [selector variant](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md) before this assignment. A pinned separating bit lets a four-local involution choose which of two systems of copy constraints to remove. The resulting width is at most eight in every order. In the first WIDTH example the copies have common centres and the two tests are disjoint. The later selector uses higher locality. Neither forces a cost after the phase is available to every row.

My first recorded prediction here concerned sparse **linear** substitutions. The cycle space of the graph of alternating copies should obstruct reducing both tests together. I expected a long cycle to be an important adverse test. That prediction alone left two gaps, cancellation at common words and nonlinear changes. The affine argument resolves the first by thinning rectangles. The block argument handles both by testing splices in the two layers at a common offset assignment. A separate prediction before the finite tests concerned the dense forward tree map, sparse inverse and obstruction for sparse forward linear maps even with an unrestricted inverse. Those are the two sides of the [boundary](boundary.md). I then predicted that cutting trees into small parts would extend the bound to nonnegative representations, and that affine changes would allow arbitrary field rank. The stronger arbitrary-field prediction for nonlinear changes came after noticing that at a two-way cut each packed failure has exactly two witness patterns. This exposure and prediction record is separate from independent verification.

### Why a cycle alone is insufficient

Retain only the edges $`(i,i),(i,i+1)`$ with cyclic indexing. The same equations give two common words, the same blue source and the same endpoint count. In cycle order at most two vertices straddle a cut. For either equality test remember the values already seen there in offset coordinates or a permanent failure. With colour read first there are at most five residuals per test, at most 25 for the pair and at most 50 after source exclusion.

In contrast, read colour and all first matching edges before the second matching. For a blue prefix with nonconstant offset labels $u$, the two possible offset suffixes for the exclusive OR are $u$ and its cyclic shift. They differ, and at most two such prefixes yield any given unordered pair of suffixes. Discarding the source prefix still leaves at least $`(2^n-3)/2`$ distinct residuals. Thus an unbounded alternating component can defeat a particular order and still allow constant width after reordering alone. The chords contribute a linear surplus of edges over vertices while leaving sufficiently small edge sets almost acyclic. Both properties enter the obstruction.

### Scope on the two colours

The small red side is the [earlier WIDTH observation, “Why only blue here?”](https://github.com/amcnamara/research-complexity/blob/765b3e12a8ce6266c588da40b6cbd50809ba5f18/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#why-only-blue-here). For **any** valid unary pair the fixed sets are nonempty affine spaces of the same size $D$, since $S$ and $P$ restrict to inverse bijections. Each blue slice has size in $`\{0,D/2,D\}`$. If all answers are red, the blue slices differ by the source alone and their sizes differ by one. Hence $`D\le2`$ and there are at most three answers. The allowed predicate then has width at most four in every order, even after arbitrary transport. With overlap there is at most one answer on this side. This counting observation also explains why a lower bound on the harder blue examples cannot demand expensive labels on *both* sides in the unary case.

No reachability condition enters the exclusive OR. Mutual pairs in other components contribute both ends if they form a one-edge path. Loops, longer cycles and internal words cancel, and isolated vertices pass neither test. General colour-preserving conjugation fixing zero preserves these facts for every component, including on mixed inputs. The obstruction would matter for unrestricted separation only with an implication forcing a cheap separator to supply a polynomial-width representation of these exact vertex labels. The family has constant answer, so a requirement of that kind based only on agreement here would fail.

## Reproduction

From the repository root run

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers
python3 -B "$p/checks.py"
for f in Layers Splice
do
  (cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/$f.lean")
done
for f in obstruction graphs boundary trees checks
do
  node graph/github_math.cjs "$p/$f.md"
done
node --test graph/test_markdown_math.cjs
```

[Layers.lean](Layers.lean) adds formal coverage of the unary realization to the [splice lemmas](Splice.lean). It proves the two compositions, the fixed-set parametrizations, the valid source, its internal successor, the characterization of common words and their distinctness. The structure assumes the anchor equations and offset conditions. `propagates` supplies the consequence of connectedness that agreeing labels across all edges are constant on the left. Proving this for the graphs and counting the finite sets remain hand steps. Lean 4.19.0 reports exactly `propext` and `Quot.sound` for each of `ps`, `sp`, `tails`, `heads`, `source`, `common` and `distinct`. Neither Lean file establishes the complete asymptotic theorem.

[checks.py](checks.py) numbers labels from zero, with colour in the low bit. It generates the cycle and greedy chords also at $`n=4096`$, checking the distance threshold upon insertion. For small examples use minimum distance three to exclude parallel edges. At $`n=3,4,5`$ it enumerates **all** words, checks the proposals, source, intersection, endpoint count and transformed tests. Boolean differences recover the essential names of every row of the permutation, inverse and conjugated proposals. The five permutations are identity, XOR of one control into many targets, XOR of the AND of two controls into many targets or a single target, and the spanning tree map. The tree test checks both potential characterizations on the entire cube.

For a prefix set $I$ a residual is the set of suffix and nonzero-value pairs. Count one empty residual if any prefix is missing. If this gives $`c(I)`$, the optimum up to that prefix obeys $`b(I)=\max(c(I),\min_{i\in I}b(I\setminus\{i\}))`$ for nonempty $I$, initialized with $`b(\varnothing)=c(\varnothing)`$. This tests every cut and optimizes each observable separately. The affine cut comparison is checked only for affine choices. Results at $`n=5`$, or 14 word bits, were

| Change | Left | Right | Pair | XOR | Allowed |
|---|---:|---:|---:|---:|---:|
| Identity | 3 | 3 | 11 | 11 | 11 |
| One control, many targets | 3 | 3 | 6 | 6 | 7 |
| AND, many targets | 4 | 4 | 8 | 8 | 9 |
| AND, one target | 4 | 4 | 10 | 10 | 10 |
| Tree | 3 | 2 | 4 | 4 | 5 |

On the plain cycle at $`n=10`$, the matching cut had 1,025 pair and 1,022 allowed residuals. The alternating order had widths eight and nine respectively. Small examples are far below the size thresholds in the graph proof.

For each shore, `splice` uses three blocks by index modulo three. It enumerates mixtures on the actual queried bits for every equality and tests the support decrease after pinning disjoint active equations. For the temporary freeze it groups diagonal words by exact residuals at the two boundaries. Across all tests 116 surviving equation and box combinations had a missing pattern, including 58 for the nonlinear single-target gate. The fan-out examples can have every disjoint equation touched by the temporary freeze at these sizes. For the [tree argument](trees.md), taking the middle block as parent gives two cuts. The script checked 16 nontrivial triangular submatrices and verified membership with the original union of pins after **each** replacement from the enlarged initial pins. These are finite checks. They do not exhaust partitions, permutations or arbitrary box covers.

The controls use words $`(c,t,y,a,b)`$, swapping $a,b$ in both maps. Keep $t$, set $y$ to $`1-t`$ in $S$ and zero in $P$, and either clear or keep $c$. At $`t=1,y=0`$ this gives loops and two-cycles on the supported colours. At $`t=0`$ it gives paths, including disconnected sources. Clearing colour gives seven blue answers and keeping it gives fifteen mixed answers. For red controls use $`S(c,t,y)=(1,c,e)`$ and $`P(c,t,y)=(t,0,0)`$. Setting $`e=0,1`$ gives respectively one red answer with overlap and three red answers without overlap. These checks use no completion rule for mixed instances.


## Literature and comparison limits

* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) give the exact mutuality tests and a completeness result at some fixed locality for general search. Their guarantee does not impose agreement of all answers. [Mo and Bassler, v2, 19 December 2026, Appendix B, equation B4 and Theorem 4](https://arxiv.org/pdf/2611.19639v2#page=13) bound composition dependencies and test permutations on an entire Boolean network ensemble with a common target pattern. Our two maps can be renamed based on their actual tables, with no target support specified.
* [Kashyap, v1, 10 May 2007, Sections 2.1–2.2](https://arxiv.org/pdf/0705.1384v1#page=4), also [published](https://doi.org/10.1137/070691152), relates linear trellis width and matroid pathwidth. We use the standard projection dimension formula. Here the two membership matrices have to be combined after a shared sparse row transformation. [Sieling, ECCC TR99-019, June 1999, abstract](https://eccc.weizmann.ac.il/eccc-reports/1999/TR99-019/index.html) already discusses the power of parity queries for linear code membership. Only the abstract was available in this check. I could not verify the full report or compare the [journal text](https://doi.org/10.1006/jcss.2001.1818). The tree example accounts for the inverse and both conjugated proposals as well.
* [Bova and Slivovsky, v1, 20 November 2014, Section 4, Theorems 6–7 and Lemma 5](https://arxiv.org/pdf/1411.5494v1#page=11), also [published](https://doi.org/10.1007/s00224-016-9715-z), give order-independent lower bounds for graph CNFs via expansion and distinct subfunctions. Their variables are fixed. The obstruction here must survive every two-sided bounded-locality permutation, including nonlinear ones with unlimited input occurrence.
* The [graph note](graphs.md) specializes the nonreturning-walk argument of [Alon, Hoory and Linial, Theorem 1, pages 2–3 of the author copy](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf#page=2) ([2002 edition](https://doi.org/10.1007/s003730200002)). The random matching proof adapts the small-set counting method of [Krivelevich, v2, 3 May 2017, Definition 2 and Proposition 1](https://arxiv.org/pdf/1704.00465v2#page=2) ([published version](https://doi.org/10.1137/17M1128721)). We need a prescribed alternating cycle, degree cap, girth and local sparsity together. The graph proof gives the counts directly.

I searched the shared academic index and semantic library by matroid pathwidth, code trellises, linearly transformed ordered diagrams, expansion, local sparsity and irregular Moore bounds. Local history and program searches included cycle space and earlier errors of order dependence. A stale local index warning limits those searches. I used the pinned earlier notes directly. Academic coverage was the CS v2 Semantic Scholar graph of 10 November 2026, arXiv release 316 with dated changes through 25 December, and July 2026 Crossref to arXiv citations. I sampled references and citing records under the graph, trellis and diagram papers' available DOIs and preprint IDs, including arXiv 0705.1384, 1704.00465, 0805.2199 and 1411.5494. Some lists were empty. The CS subset misses older citations and the December preprints. Web and versioned paper checks supplement those gaps. The theorem locators use the linked copies. Edition differences, priority and coverage of related lower bounds remain open.

**Further structural test.** Can one remove the inverse cap for nonlinear forward maps on these very graphs? The first missing step is controlling splice failures when a recovered edge may depend on the entire new word. The affine rank argument avoids recovery but uses linearity. Any proposed extension should survive the cheap dense-forward example by explicitly retaining the forward bound.
