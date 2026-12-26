# What one shared complement costs at reconvergence

SIGN · neg-dec25 · 26 December 2026 · obligation [reuse](../../../../../../OBLIGATIONS.md)

**Decision.** A complemented wire can be reduced to one use at linear Boolean DAG cost. Putting its value and the two frozen outputs on **one decomposition tree** is a different requirement. Even with two live consumers, cheap frozen outputs on one tree and cheap individual branches, the answer can need exponential size as a sum of squares. Each square may choose a different tree. The same obstruction holds for a function with a linear monotone circuit. Thus this representation cost alone cannot lower-bound the NOT budget.

A weaker representation does transfer. One signed gate label plus the rows needed to exchange proof pieces gives a rectangle cover at the minimum accepted weight. This gives a quantitative size bound for the **original** DAG. It charges negative tests even on rows touched on just one side, unless the split really duplicates a common negative justification. [The eight-bit control](#why-one-sided-tests-matter) shows why.

## One signal, two values, one output

Use exact total Boolean functions, free input wires and constants, binary AND and OR, and count each noninput gate once, including every NOT. Depth, fan-out and repeated reads are unrestricted. Let the unique NOT output be $`z=\neg G(x)`$. Replace this one label everywhere by a formal bit to get $`H(x,z)`$, and write $`A=H(x,0)`$, $`B=H(x,1)`$. At every downstream gate propagate the **pair** of values with coordinatewise operations. In particular two consumers $U,V$ meeting at AND give $`(U_0 V_0,U_1 V_1)`$. There are no mixed indices. For example, on an input with $`U_0=0,U_1=1,V_0=V_1=1`$, the mixed product $`U_1V_0`$ would give a false acceptance at $`z=0`$.

Monotonicity in the formal bit gives $`A\le B`$. Thus the output is

```math
F=A\lor(z\land B)=GA+(1-G)B .
```

Here the rightmost equality is arithmetic on Boolean values. In a circuit of size $s$, let $d$ count binary gates **downstream** of the NOT. Keep the other gates once, evaluate two copies of these $d$ gates with the same constant on all former NOT edges in each copy, retain the NOT and add one AND and one OR. This uses at most $`s+d+2\le 2s+1`$ gates, one outgoing use of the NOT, one answer and no read limit. It need not remove the NOT. This elementary cofactor calculation also works with arbitrary fan-out.

For the arithmetic comparison use singleton real input tables, weighted sums of equal scope, and binary products on disjoint scopes following a binary tree of the inputs. Charge edges, allow signed weights and shared subcircuits, and use full root scope. If $G,A,B$ already have such representations on the same tree of edge costs $`g,a,b`$, the identity gives a signed representation of cost

```math
O\big((g+1)(a+b+2)\big).
```

Use $`GA+B-GB`$, memoizing pairs at aligned products, distributing at sums and multiplying singleton tables pointwise. A sum of compatible squares follows with the square of this cost because $`F^2=F`$. This is the standard [compatible multiplication rule](https://arxiv.org/pdf/2408.11778v3#page=11). In particular common costs linear in $s$ would give a quadratic signed bound. The next example defeats even a polynomial bound from **separate** small representations.

## A sparse matching control

Take a simple graph on $n$ core labels with $h$ edges, maximum degree four and at least $`n/20`$ crossing edges for every core bipartition with both sides of size at least $`n/3`$. Such graphs exist nonuniformly at all sufficiently large $n$. Take the simple union of two independent uniform paths. For a fixed balanced set, the membership string of a path is uniform at its weight. At most $`2^{1+n H_2(1/20)}`$ strings have at most $`n/20`$ transitions, out of at least $`2^{n H_2(1/3)}/(n+1)`$ strings, where $`H_2`$ denotes binary entropy. The entropy gap exceeds $`3/5`$. Square the probability and sum over at most $`2^n`$ sets. This is the [two-path argument](https://github.com/amcnamara/research-complexity/blob/150c9e99673ebb6f1ee00e0f6dda1b6935966384/metrics/information-dec20b/j20-check-tree-menu.md#signal-and-cut-checks).

For each edge $`ij`$ introduce two private labels $u,v$ and the arcs of $`i\to u\to j\to v\to i`$. Give every label one loop. Each allowed arc is a separate bit in a bipartite board, from its tail row to its head column. There are $`m=n+2h\le5n`$ labels per shore, $`N=n+6h\le13n`$ bits and at most five bits per row or column. A permutation means a selection with one bit per row and per column. The all-loop permutation permits an independent switch to the four arcs in each of any vertex-disjoint set of cycles.

Let $G$ test whether **some column** contains two or more ones. Let $`R_0,R_1`$ test that all core rows, respectively all private rows, are occupied. Put $`R=R_0\land R_1`$. Let $D$ test for a row collision, $C$ for coverage of all columns, and $`T=[|x|\gt m]`$. Fix one edge $`ij`$ and let $p$ be the loop at $i$ and $q$ the arc $`i\to u`$. Use exactly one gate computing $`z=\neg G`$, with consumers $`p\lor z`$ and $`q\lor z`$. Define two single-output circuits, separately, by

```math
\begin{aligned}
U&=R_0\land(p\lor z), & V&=R_1\land(q\lor z),\\[0pt]
F_L&=(R\land D)\lor(U\land V), &
F_T&=(T\lor U)\land(T\lor V).
\end{aligned}
```

They have the following properties on **all** inputs.

* With $`z=0`$ forced, $`U\land V`$ requires a doubly occupied pivot row and full row coverage. Thus the two frozen answers for $`F_L`$ are $`R\land D,R`$ and for $`F_T`$ are $`T,T\lor R`$.
* With the actual wire, $`R\land z`$ means exactly a permutation. The two outputs equal $`R\land(D\lor C)`$ and $`T\lor(R\land C)`$, respectively. Both are monotone. Below weight $m$ they vanish, at weight $m$ they are precisely perfect matching. Above that layer they can accept boards with no perfect matching. For example start with all loops, replace the loop at $i$ by $q$, then add $`j\to v`$. Column $i$ stays empty.
* Neither outgoing occurrence can be replaced by either constant in the supplied DAG. On the loops and on the switched cycle, respectively, setting the second or the first occurrence to zero breaks acceptance. Replace just the loop at $i$ by $q$, or just the loop at $v$ by $`v\to i`$. These two row-complete nonpermutations are falsely accepted on setting the first or the second occurrence to one, respectively. A global redesign remains possible.
* Let $P$ count unordered pairs within columns. The row pair count is the same, and $`P\le2N`$. Use $`2P-1`$ gates per collision test, and $`N-2`$ for the two row groups together. Including all joins and the NOT costs $`N+4P+5`$ gates for $`F_L`$ and at most $`N+2P+5+2N(m+1)`$ for $`F_T`$. For the latter use prefix thresholds $`W_{i,j}=W_{i-1,j}\lor(x_i\land W_{i-1,j-1})`$ through $`j=m+1`$ with constant boundary values. Direct unfolding copies the NOT twice and expands the threshold twice, each time with at least $`\binom{N}{m+1}`$ leaves by Pascal recursion. This is exponential on the path-union hosts. It is an expansion count, with no implication for minimum formula size.
* Cutting the connection from the NOT leaves a common row-order representation for the formal-bit computation and both frozen answers. Read one row at a time, keeping coverage, collision and pivot flags, plus a weight counter if needed. The separate signal is linear in column order. Even each **actual branch**, including its own view of this same signal, has a small representation. For $U$, cluster columns according to the unique core row feeding them. Each core column has one core loop and each private column one incoming core arc. The groups are disjoint and of bounded size. For $V$, group each core column with the private columns of the private rows feeding it. Each such row has just its loop and its outgoing arc. The groups again partition the columns. Thus a scan needs only constant state for row-group coverage, column collisions and the pivot bit. Adding $T$ uses $`O(N)`$ states in either order. Each scan gives a tree circuit by storing a suffix function per position and state, splitting on the current bit with its two indicator tables. This costs $`O(N)`$ edges without $T$ and $`O(N^2)`$ with it. For $`F_T`$ the first meeting of the two branches is the output. Every proper gate has a polynomial representation individually, including prefix threshold gates and their intermediate conjunctions by counting a specified prefix. These different orders need not agree.

The monotone implementation of $`F_L`$ is linear and permits one accepting proof per minterm with at most two reads per bit. Pick one bit per row and either one colliding pair or one bit per column. This is a control on the cost of an extra hypothesis.

## One distribution for unrelated trees

Call a board cut balanced if it splits the **core loop bits** with at least $`n/3`$ on each side. A component $L$ can be any real table vanishing below weight $m$ and at every nonpermutation of weight $m$. No restriction applies above that layer. Take any balanced cut at which its flattening has rank at most $r$.

**Claim.** There is one law $`\mu`$ on permutations, independent of the cut and component, with

```math
\Pr_{X\sim\mu}[L(X)\ne0]\le r\exp(-c n),\qquad
c=\frac{1}{20\cdot 43\cdot256}. \qquad (1)
```

Mark each core edge independently with probability one half. Keep just marks with no other marked edge incident to either endpoint. They form a matching $M$. Starting from all loops, switch a fair independent subset of its cycles.

Fix $M$. Suppose $k$ retained edges cross the cut of core loops. Condition on all the other switches. The $`2^k`$ words left are equally likely. Consider just those words hit by $L$, ordered by decreasing weight of the left part. Index rows by their left parts and columns by their right parts in that same order. Both lists are injective since every free switch toggles a loop on each side.

Below the diagonal the hybrid has weight at most $m$. A switch where the two words differ has opposite loop statuses at its two core endpoints. Only loops and arcs of this isolated cycle are available on its labels in the hybrid, even if the host has additional allowed arcs. In a permutation, a tail loop and an outgoing arc have opposite bits by the row condition. This arc and the head loop have opposite bits by the column condition. Thus the loop statuses propagate unchanged along the two arcs between the endpoints. The hybrid cannot be a permutation. The minor is upper triangular with nonzero diagonal, so its order is at most $r$. The conditional hit probability is at most $`r2^{-k}`$. This is the step checked in [SwapRank.lean](SwapRank.lean) given the sorted factorization and low-weight incidence constraints.

To average, select from the crossing core edges a list at pairwise distance at least three in the line graph. Its maximum degree is at most six, so greedy deletion of radius two costs at most $`1+6+36=43`$ vertices per choice. There are at least $`n/(20\cdot43)`$ choices. Their closed neighborhoods are disjoint, so survival events are independent with probabilities $`p_e\ge2^{-7}`$. The expected discount $`\mathbb E[2^{-k}]`$ is bounded above by the product of $`1-p_e/2`$ over this list, at most $`\exp(-cn)`$. This proves (1) without choosing a different law for each competitor.

**Consequences.** For any target agreeing with perfect matching through weight $m$, a sum of squares $`\sum_i L_i^2`$ with the same support costs

```math
\sum_i r_i\ge \exp(cn), \qquad (2)
```

where each $`r_i`$ can be the rank at a separately chosen balanced cut. Indeed each component vanishes on forbidden inputs and their nonzero sets cover the law. The union bound gives (2). The same proof covers support by rectangles on different balanced cuts, taking each indicator with rank one. It also covers the true matching predicate on the host, and on the complete board by pinning unused bits to zero. In the dense case the exponent is linear in the side, which is the square root of the number of available bits.

In a binary tree, assign weight one only to core loop leaves. Descend through children of weight above $`2n/3`$ until none remains, then take a heaviest child. This gives a balanced subtree. In a signed structured circuit for $`L_i`$, stop at gates of that scope. Above it, sums take linear combinations, and a product has a single child containing the subtree, multiplying by a function outside. Induction on **named gates** therefore bounds rank by the number of stopped gates. Different paths merely add coefficients. See the [earlier common-scope proof](https://github.com/amcnamara/research-complexity/blob/9bbb569411ccac31ab7fdb25bad4b331107dfc21/metrics/information-dec20b/j20-check-socs.md#common-row-functions-and-the-psd-bound).

Consequently if $S$ charges the union of all amplitude edges and the output list, even allowing shared gates, then $`\sum_i r_i\le(S+1)^2`$. If instead charging the actual structured square circuits, apply (1) to their nonnegative outputs directly. A signed single tree for the Boolean answer is itself an eligible table. In each convention $`S=2^{\Omega(N)}`$ on the sparse hosts. This excludes a polynomial conversion for the entire indicated class. It does not exclude cancellation between signed **summands on different trees**, or arbitrary unstructured signed amplitudes. The proof uses exact zeros.

## A size inequality for Boolean DAGs

Here is a way to price the missing compatibility without presupposing a tree. Let a DAG of size $s$ on this host agree with perfect matching through weight $m$. Larger weights are arbitrary. The next bound even permits more NOTs.

Use a signed accepting proof of a word. Start at the output with required value one. Flip the required value at NOT. At a true AND or false OR retain both children. At a false AND or true OR retain one sufficient child. Leaves certify literals or constants. A gate may occur many times. Satisfaction of all retained literals implies the required output by induction, even for repeated labels. In particular on a permutation **each** selected bit occurs positively, since otherwise deleting it keeps all retained literals true.

Mark an occurrence whose subtree uses positive bits from between $`n/3`$ and $`2n/3`$ distinct core rows. Such an occurrence exists by the same heavy descent, since the parent count is at most the sum of child counts. Separate its inside proof from its outside context. Charge a set $E$ of rows comprising

1. every row with a positive bit in both pieces, and
2. every row with any negative literal in either piece.

Let $`\eta_t`$ be the mass under $`\mu`$ of words having **some** proof and such a mark with $`|E|\le t`$. Then

```math
\eta_t\le 2(s+N+2)\exp(-cn)
\sum_{j=0}^{\min(t,m)}\binom mj 5^j. \qquad (3)
```

**Proof.** Choose one witnessing proof and mark for each word counted. Record the original signed gate or input label, $E$, and the selected entry in each row of $E$. The number of records is the prefactor and sum in (3) apart from the exponential discount. No path or identifier for an unfolded occurrence is needed.

Within a record, write $`S_X`$ for the rows outside $E$ touched positively inside the proof on $X$. The outside positive rows off $E$ are exactly its complement there. Substitute the inside from $X$ in the context from $Y$. The signed gate labels agree. Form a board with the selected entries of $X$ on $`S_X`$ and those of $Y$ on all rows outside $`S_Y`$, taking the union if a row occurs twice. This fills all of $E$ consistently. It supplies all demanded positives and violates no negative literal, because every such literal was confined to $E$. Hence the DAG accepts this board.

If $`|S_X|\le |S_Y|`$, the union has weight at most $`|S_X|+m-|S_Y|\le m`$, so it must cover every row. Thus $`S_Y\subseteq S_X`$ and the cardinalities force equality. Reverse the roles for the other ordering. [Exchange.lean](Exchange.lean) checks the signed substitution under the stated soundness hypothesis and this row-set deduction.

All words of the record therefore have a common split off $E$. Allocate the rows of $E$ to the two sides according to the inside positive rows of one representative, putting all remaining ones outside. This makes a balanced cut of whole rows and changes no hybrid since entries on $E$ were fixed. The Cartesian product of the two projections of the record is a rectangle of permutations by the substitution just proved. It has mass at most $`\exp(-cn)`$ by (1). Sum over records.

**What (3) charges.** For sufficiently small absolute $`\epsilon\gt0`$ and $`t=\lfloor\epsilon n\rfloor`$, the sum is at most $`\exp(cn/2)`$ at large lengths. For instance bound it by $`(t+1)(25 e n/t)^t`$ for $`1\le t\le n`$. Therefore polynomial DAGs force linear charge at **every** balanced mark of **every** proof on all but exponentially small mass. A proof with $`m+a`$ positive occurrences and $b$ distinct negative bits has charge at most $`a+b`$. In particular the linear monotone control admits read two, yet any monotone implementation affording proofs of length $`m+o(n)`$ on even inverse-polynomial mass has exponential size. This is a statement about proof occurrences. Input fan-out is unrestricted.

For the single shared NOT, its input is monotone. When the complemented bit certifies one, its justification is entirely negative apart from constants. We may reuse the very same justification at all occurrences on that input. At a split with this justification on **both** sides, all negative rows are shared, so $E$ is exactly the set of rows touched on both sides, regardless of sign. This interpretation requires coherent proofs and a mark separating the two full uses. Mere syntactic fan-out two need not give such a mark. Inequality (3) itself needs neither assumption.

## Why one-sided tests matter

Use a single four-cycle as above. In core rows then private rows write the bits in (loop, outgoing arc) pairs $`(a,b),(c,d),(e,f),(g,h)`$. The following is another circuit for $`F_T`$ on this board. Juxtaposition denotes AND.

```math
z=\neg(be\lor cf),\quad U=(ae)z\lor(df)z,\quad V=cg\lor bh,\quad
F=[|x|\gt4]\lor UV.
```

Of the four products before the test, the two mixed choices violate $z$, leaving only the loop and arc permutations through weight four. Both children in $U$ use the very same $z$. Mark $U$. On loops choose $`ae`$ and certify $z$ by absence of $b,f$, with $`cg`$ outside. On arcs choose $`df`$ and certify $z$ by absence of $e,c$, with $`bh`$ outside. Each mark is balanced and in each proof the inside and outside row sets are disjoint. Yet the hybrids $`aebh`$ and $`dfcg`$ both fail. Their negative justifications lie only inside the marked gate. Recording just the signed gate and overlap would incorrectly group these proofs. This refutes that **exchange step**, without claiming that every possible cover requires that record.

## Comparison and decision

* [Loconte, Mengel and Vergari, v3, Definitions 1–4 and Algorithm A.1](https://arxiv.org/pdf/2408.11778v3#page=3) use compatible squares. Their multiplication gives the positive comparison. The sparse example starts from Boolean gates, outside their structured-source questions. [Zhang, 22 December 2026, Theorem 5.2 and Corollary 5.3](https://zenodo.org/records/25520229) treats binary pairwise constraints against unstructured sums of squares with a tensor-price premise, and a structured tree source against mixtures of chains. Here the law is on sparse swaps and (2) allows different branching trees but retains a balanced low-rank cut per component. No tensor-price premise enters.
* [Jukna, v3, Lemma 8](https://arxiv.org/pdf/2207.08701v3#page=24) uses the lowest ones of dense row and column coverage to separate read budgets. [Meng et al., SAT 2026, §4, Theorems 2–4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol377-sat2026/html/LIPIcs.SAT.2026.26/LIPIcs.SAT.2026.26.html#S4) use minimization and de Colnet's permutation bound for DNNFs. The minimum-layer observation is prior art. The sparse four-cycles here give one distribution for rank charges on unrelated cuts, including signed tables where a nonnegative rectangle decomposition is unavailable.
* [Kadri, v1.1, 22 December 2026, proof exchange and Theorems 3–4](https://zenodo.org/records/25533898) exchanges proof pieces and prices total length for sound matching circuits and negative tests for exact matching. Those guarantees concern dense permutations and stronger soundness. Our controls deliberately violate matching soundness above the minimum layer. Bound (3) prices a single balanced occurrence, permits arbitrary answers above weight $m$, and concerns the sparse law. The short-proof corollary only allows a small excess. No bound on charged NOT gates follows from the number of negative literals in their justifications.
* The [earlier matching restriction](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/branches/shared-negation-lower-bounds-for-ordinary-bipartite-perfect-matching.md) needs the actual matching target on residual boards. The elementary criterion here cannot distinguish it from $`F_L`$. The [HALF-CLIQUE control](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/branches/half-clique-on-the-complement-of-a-bipartite-matching-input.md) uses Boolean duality, preserving the DAG without imposing decomposition trees.

**Recommendation.** Retire a conversion based only on separate small branch trees or the minimum permutation layer. To distinguish true matching, test whether rejection of nonmatching **overloaded** hybrids forces a stronger exchange bound when the two proof pieces reuse many rows. A useful new implication must derive a small exchange cost or another obstruction from the permitted circuit resources. No such implication, general monotone simulation, growing negation saving or class separation is established.

**Priority.** Hand derivation, unreviewed. Compared the pinned local proofs, shared lexical and semantic indexes, primary statements above and public searches on structured multiplication, permutation DNNFs and proof reads. The offline graph has S2AG CS v2 of 10 November 2026, arXiv through 23 December, Crossref to arXiv July 2026 and selective updates. Checked reference and citation results for arXiv 2408.11778 and 2207.08701 and their journal or conference DOIs, plus the two Zenodo DOIs. The latter had no local identifier matches in the bulk citation pass, although primary page text was indexed. Some semantic shards were stale. The December deposits are comparisons with unverified preprints. Priority remains open.

## Verification

Run `python3 -B control.py` in this directory. [The standard-library check](control.py) encodes both DAGs and compares all inputs on three boards.

| Input bits | Linear gates | Linear unfolded | Threshold gates | Threshold unfolded | Permutations |
|---|---|---|---|---|---|
| 8 | 29 | 43 | 61 | 529 | 2 |
| 15 | 56 | 87 | 166 | 51,532 | 3 |
| 16 | 53 | 83 | 181 | 97,289 | 4 |

The check counts gates excluding constants and inputs, overrides each consumer separately and both together, and selects one signed proof per permutation to test record exchange. The final version records negative rows, superseding the overlap-only finite test at `0b59c69fc9aa5a2a0b3bf09974c8372e13a3cc0f`. It separately checks all 256 words of the failed one-sided recipe. On two disjoint swaps all 65,536 cuts give 169,184 required off-diagonal zeros across the tested minors. On the complete three-by-three bipartite core all 512 edge markings give a worst balanced-cut mean discount of $`3856/4096`$. These finite checks do not test asymptotics.

Use a Lake project with the repository's Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From that project run `lake env lean --trust=0 -DwarningAsError=true` with the absolute path to each of [SwapRank.lean](SwapRank.lean) and [Exchange.lean](Exchange.lean) separately. Both passed. The printed axioms of `propagate` and `agree` are `propext` only. Those of `charge`, `signed_mix` and `same_split` are `propext`, `Classical.choice` and `Quot.sound`. Extracting the incidence and proof hypotheses from circuits, the graph construction, probability calculation and asymptotic conclusions remain hand proofs.
