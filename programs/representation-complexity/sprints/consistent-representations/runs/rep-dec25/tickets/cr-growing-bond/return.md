# Growing bonds allow exact squares beyond high-degree message bounds

COINS · `rep-dec25/cr-growing-bond` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate

**Decision.** Keep three polynomial conversions. Discard the conjecture that every small exact list permits a constant-factor approximation by a polynomial mixture of small unambiguous trees. The unrestricted growing-bond question remains open.

Take $n$ Boolean leaves, nonnegative source tensors on a binary tree, bond at most $r$ and positive-entry log range at most $B$ as in [the independent review](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9`. Seek one real vector $f$ satisfying $`\sum_j f_j(x)^2=P(x)`$ on **every** word. Amplitudes may have either sign. Charge each explicit compatible self-product and the final sum, allowing an arbitrary common target tree. These are structural bounds with unrestricted real parameters. No construction time or bit complexity is claimed.

## Results

1. **Fixed fourth powers.** Suppose the law is a nonnegative product reference times $`1+\langle A,\bigotimes_i u_i(x_i)\rangle`$ with unit-ball leaf vectors, $`\lVert A\rVert_F\le1`$ and tree ranks of $A$ at most $r$. There are $`O(nR^4)`$ amplitudes and $`O(n^2R^{16})`$ expanded edges for $`R=\max(2,r)`$, at any depth. At a join the loss in fourth power of norm passes the right list with one multiplier, the squared norm of the left message. The local loss uses a pair of ordinary projection lists. This covers every deterministic hidden Boolean tree of polynomial width tested for agreement with visible parity. Its zero and unit sources can have growing rank on **every** tree. The indicator of exactly one active bit on three bits defeats the criterion while being its own square.
2. **Two approximate directions.** The deterministic local directions and sibling probability inequality [in (4)–(5)](estimate.md#source-test-and-result) give $`O(nr^5)`$ amplitudes and $`O(n^2M^{12}r^{17})`$ expanded edges with at most $M$ labels in each direction. The product of two continuous child errors is charged to the product of their squared energies. A weighted fourth-power identity then needs only two real coordinates per inherited group. In particular allow any polynomial bond and **any tree shape** with positive internal table ratios at most $`1+\tfrac12(24n)^{-1/l}`$ for $`l=\lfloor\log_2\log_2(n+2)\rfloor`$. Leaf tables can be arbitrary nonnegative tables. A comb allows every fixed finite internal ratio. Integer replicas give zero and unit examples.
3. **Overlapping products.** [Equation (20)](overlap.md#a-cut-bound-for-an-ordered-product) extends the single exceptional factor construction to shared variables using one fixed order for quaternion multiplication. For example suppose each $`1\pm X_b`$ has a list of polynomial expanded size on the same tree. For $N$ polynomially many factors $`1+\alpha_b X_b`$, $`|\alpha_b|\le N^{-c}`$ for fixed $`c\gt0`$, polynomial total edges suffice if at each cut the product of one plus the scalar ranks of the crossing $`X_b`$ is polynomial. For strengths bounded by a fixed constant below one, a bounded number of crossings and logarithmic scalar ranks there suffice. [The sharper bound (23)](overlap.md#a-joint-span-can-replace-the-product-in-this-application) uses one span of low-degree products. Shared bridge bits between parity windows give a zero and unit source in this class. A graph of crossing rank-one signs shows why the crossing cost matters.

**Adverse result.** The [graph construction (13)](exchange.md#claims) has both a zero and unit realization and, for its small blocks, a positive realization of bond $`O((\ln n)^2)`$ with internal ratios at most $`1+\exp(-(\ln n)/(40\ln\ln n))`$. It has a polynomial exact compatible list. Yet even a nonnegative sum of polynomially many unambiguous estimates on independently redesigned trees needs some width $`\exp(\Omega((\ln n)^2))`$ for factor two. Unambiguous permits the unique active computation to depend on the entire word. For the large-block unit version, even with arbitrary cancellations in each amplitude, some amplitude of every polynomial exact list has $`\Omega(n/(\ln n)^5)`$ active parses on some word. This does not force many edges.

A common input law first selects one scalar which is large on enough inputs. Its tree supplies at most one cut per block. Between many selected pairs of words, exchanging the two sides of this partition makes the product of the two weights much smaller. An entrywise power has exponentially high rank across this partition, and the number of active products controls its multinomial expansion. The same test forces high homogeneous evaluation rank at some edge for at least one term of every admissible approximate list. The exact construction uses many overlapping contributions and only one exceptional certificate per term.

## Comparison and decision boundary

The [reviewed bound](../cr-branch/branch.md) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a` is $`[nr(1+B)]^{O(r^2)}`$. The new regimes remove the dependence of the exponent on $r$ under additional hypotheses. The grid and graph examples and the window case with equally many grids as rows per grid require unbounded scalar bond and superpolynomial [homogeneous evaluation rank](../cr-branch/directions.md) at `6ccfee94f2e17481865d773192967f9d80fb7e39` on every scalar tree in the stated growing regimes. Even the graph with interactions reduced enough for the two-direction conversion keeps the high exact ranks. This isolates a difference between the new criteria and the old sufficient conditions.

The [switch examples](../cr-switch/return.md) at `721eba39c431b928a955597dc9ffd08288148002` separate one unambiguous estimate or many bottom-up estimates at potentially very large log range. The graph test here defeats many unambiguous estimates at controlled range. It requires growing source bond. For these graph inputs a constant already estimates the law within a factor exponential in a polynomial. The counts-versus-probes test by itself only imposed a cost on a particular cut. The graph construction changes that decision by allowing every tree.

**First missing implication.** Polynomial $r$ and $B$ alone do not supply the local labels, and one cannot require them of every cheap target. A positive general result still needs one small exact vector without these source certificates. A negative result still needs to make a necessary property costly for every small vector on every tree, even when it has many active parses and arbitrarily high ranks after powering. I recommend independent review first of (9)–(11), the labeling implementation and (15). The graph control directly tests the distinction between these two directions. The assigned alternatives have decisive evidence for restricted growing regimes only.

## Evidence and prior work

| Proof and replay | Main revision | Coverage |
|---|---|---|
| [Fourth power](fourth.md) · [Lean](Fourth.lean) · [Python](fourth.py) | `0314ffca1c88029f2c2bc79f733201fbd62f1ee6` | 5 formal results, 1,056 word and tree evaluations, 126 balanced partitions |
| [Directions](estimate.md) · [Lean](Estimate.lean) · [Python](estimate.py) | `5347c04da1afc56fe7c7e1e5b235e6f047d9d4e8` | 5 formal results, 64 words including 16 zeros and 192 positive local corrections |
| [Exchange](exchange.md) · [Lean](Exchange.lean) · [Python](exchange.py) | `bb504844f4f389c0259e0e1f80998c47338f0705` | 6 formal results including sparse rank and counting, 1,536 weighted pairs, 210 block placements |
| [Overlaps](overlap.md) · [Lean](Overlap.lean) · [Python](overlap.py) | `46dde6e741f6ebd487f133ad9228f25d323100f9` | 4 formal results, 96 coefficient tests, 2,048 distinguished products |

The [earlier product identity](../cr-multiply/product.md) at `776178a1a49ddb858ffdd5b81be26f39777dfe18` is an input to the last two proofs. I replayed its tests too. [The word proof](../cr-words/ratios.md) at `8b6d0ca50bb5abd4022065a69bf398527d230ee3` handles two directions for linear updates. [The planar disk proof](../cr-rank-three/disk.md) at `6782ce249a2f8086fd825350fb25b1e7885ecead` transports a local loss with quaternion products. Here a fixed fourth power permits arbitrary growing dimension under the stated hypotheses.

[Loconte, Mengel and Vergari, Definitions 1–4 and Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) supply the benchmark. [The scope comparison](../cr-scope/scope.md) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` records the final edition and why the December chain result does not cover general trees. Fixed-tree canonical coordinates are standard, see [Shi, Duan and Vidal, Theorem 1](https://arxiv.org/pdf/quant-ph/0511070#page=2). [Quist et al., Theorems 3–4](https://arxiv.org/pdf/2605.00106v1#page=6) compare tree and circuit representations. [Zhang et al., Theorem 5.1](https://arxiv.org/pdf/2411.12256v2#page=8) address depth. [Ihler, Fisher and Willsky, Theorems 6 and 8](https://www.jmlr.org/papers/volume6/ihler05a/ihler05a.pdf#page=9) control message error. The new positive test needs an exact residual list for nonlinear joins. For the negative test [Alon, Lemma 2.3](https://web.math.princeton.edu/~nalon/PDFS/identity1.pdf#page=2) uses entrywise powers and rank, and [Leland and Choi, Theorem 4.1](https://arxiv.org/pdf/2506.01281#page=7) establish a total variation separation with a hard support. Here the distinguishing cost concerns unambiguous mixtures for a positive source with multiplicative error.

Searches through 26 December UTC included the program and history indexes, semantic queries for compatible squares, hidden directions and unambiguous approximation, external papers and the shared citation index. Local coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref-to-arXiv, arXiv metadata through 25 December and selected OpenAlex updates. Run `python3 -B graph/ontology.py scholar cite ID --all`. S2AG incoming/outgoing counts were 23/59 for `arxiv:2408.11778`, 201/0 for `arxiv:quant-ph/0511070`, 4/35 for `arxiv:2605.00106`, 9/63 for `arxiv:2411.12256`, 3/41 for `arxiv:2506.01281` and 27/0 for `doi:10.1017/S0963548307008917`. The venue queries `doi:10.1103/PhysRevA.74.022320` and `doi:10.52202/085713-1432` overlap the respective preprints. The lead venue `doi:10.1609/aaai.v39i18.34100` and preprint each showed 33 OpenAlex incoming records. Some semantic views fell back to lexical results. Missing editions and incomplete citation coverage leave priority open.

## Replay and limits

Use Lean 4.19.0 and the built sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the root run

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-growing-bond
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in fourth estimate exchange overlap
do
  python3 -B -Werror "$ticket/$f.py"
done
for f in Fourth Estimate Exchange Overlap
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/$f.lean")
done
node graph/github_math.cjs "$ticket/"*.md
node --test graph/test_markdown_math.cjs
```

All four Python tests passed. All 20 formal reports list only `propext`, `Classical.choice` and `Quot.sound`. The formal parts cover selected identities, inequalities, the sparse expansion and the rank argument. The tree constructions, concentration, full compiler, asymptotic and edge bounds are hand proofs. These claims await independent review.
