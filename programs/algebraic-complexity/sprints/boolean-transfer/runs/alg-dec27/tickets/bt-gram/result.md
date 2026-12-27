# When the Gram error can be removed

**SHIFT · candidate hand proof.** Take ordinary Hamming distance $M$ on every yes word against every no word of a nonconstant $N$-bit predicate. Let $J$ be all ones. At $`0\lt\epsilon\le1`$ retain a supplied nonnegative product

```math
 B_\epsilon=M-\epsilon J+\epsilon C,\qquad C_{xy}=u_x^\top u_y
```

with unit real vectors. This is the error model of the [common approximation](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/tree.md). A correction of relative shift $\delta$ means appending a nonnegative product equal to $`\epsilon((1-\delta)J-C)`$, leaving the exact shift $\epsilon\delta$. Only the appended terms count toward its width.

**Decision.** Keep the strict factorization norm as a sufficient test. Reject it as a general transfer from approximating the shifted matrix. For binary-linear labels the test is a restriction on the predicate's representation by parity functions. Even an inexpensive arbitrary correction can fail to give such a representation. Improving the width of the correction alone leaves the norm unchanged.

## What each test buys

* Put $`g=\gamma_2(C)`$. [Equations (2)–(4)](gram.md) identify $g$ as the maximum root fidelity of the two sets of second moments. Strictness $g\lt1$ is equivalent to disjointness of the convex hulls of $`u_xu_x^\top`$ and $`u_yu_y^\top`$. It gives width $`O(\mathrm{rank}(C)\log(2/(1-g)))`$ at relative shift $(1-g)/2$ for $g\gt0$. At $g=0$ the starting product is already exact.
* For $L$ equally weighted one-hot labels with total alphabet size $D$, [equation (5)](rational.md) gives polynomial extra width and polynomial bit length per normalized factor entry whenever strictness holds. [Equation (8)](fold.md) evaluates both sides separately by rational rotations. The gap can be exponentially small, as shown by [a comparison on singleton labels](cuts.md#a-strict-gap-can-be-exponentially-small).
* For binary-linear labels, [equation (6)](cuts.md) says exactly which Walsh masks a separating score may use. Allowing any polynomial list gives precisely polynomial threshold density, even with inverse polynomial error fraction required for the common approximation. [Equation (7)](cuts.md#dictators-and-other-parity-cuts) gives the exact norm for every parity cut. With the singleton list a dictator has gap $1/N$ and three-bit parity has gap zero.
* On $N=2m$ bits, [inner product modulo two](cuts.md#inner-product-defeats-every-polynomial-list) has $g=1$ eventually for **every** polynomial list, even when tailored to the predicate. Yet its minimum exact width over all positive shifts lies between $N+1$ and $4(N-1)$ for $m\ge2$. The upper bound works at unit shift. For any list whose tuples never mix the answers, a correction of width at most $`4(N-1)+N(D+4(L-1))`$ leaves shift $`\epsilon/(LN)`$.
* More generally let $R$ be the exact minimum with free redesign and $A$ the minimum extra width for a fixed binary-linear list at any positive shift. [Equation (1)](transport.md) gives $`R\le A+4ND`$ and $`A\le R+N(D+4(L-1))`$ when tuples respect the answer. If a tuple mixes answers, $A$ is infinite. Thus for polynomial lists with no mixed tuple, arbitrary correction and the exact minimum are equivalent at polynomial scales. Failure of the norm test gives no such lower bound. The [explicit hard predicate objective](../../../../../../OBLIGATIONS.md) remains open.

## Provenance and verification

The supervisor suggested the cone approximation, second-moment test and inner-product control. The starting revision was `87252ef035ff4c83dda9ef74ae4c3c1d21cdcfba`. The [first comparison](https://github.com/amcnamara/research-complexity/blob/419a3888fa77884fb79a5a0592cc85f4a5811c9e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/transport.md) uses the common construction's character identity. The previous [signed error correction](https://github.com/amcnamara/research-complexity/blob/b694f3d802ce72928ccc1ec1c5a136698529d043/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-repair/transfer.md#upper-bounds) uses ordinary error rank and maximum absolute error. Here the actual Gram structure supplies a separate sufficient condition.

The exact norm identity specializes the trace-norm duality of Lee, Shraibman and Špalek, with standard fidelity inequalities. The real width bound uses Ben-Tal and Nemirovski's Theorem 1.1 and homogeneous Farkas. The rational construction uses Kocuk's two-coordinate system. The spectral obstruction uses Bruck's threshold-density argument, with Forster's sign-rank comparison. The linked proofs identify statements and editions. These ingredients are established prior work. The applications to correction width, including both directions of (1) and the counterexample to necessity, are deductions here. **Independent verification and priority are open.**

Lexical and semantic searches covered earlier program evidence, the local and public graph, and online primary sources under factorization norms, shifted Hamming distance, second-order cone lifts, rational polyhedral approximations, moment separation, threshold density and sign rank. The local history index reported stale vectors. The academic snapshot reports S2AG CS as of 10 November 2026 with CS citations from 2020, Crossref links from July 2026 and arXiv metadata through 25 December. Reference and citation checks used publication identifiers for Ben-Tal and Nemirovski, Lee and coauthors, Hrubeš, Forster, Bruck and Håstad and both arXiv and publication identifiers for Kocuk and Matoušek and coauthors. Coverage is partial. Some older reference lists were empty and the journal identifiers for Forster and Matoušek and coauthors had no resolved CS record. The comparison uses Forster's journal statement and the verified v2 theorem locator for Matoušek and coauthors.

### Replay

From the project root with the pinned Lean 4.19.0 and adjacent Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram
for f in transport cuts fold
do
  python3 -B "$d/$f.py" || exit 1
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Transport Gram
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Transport](transport.py) checks two entire four-bit cubes. [Cuts](cuts.py) checks 30 parity decompositions, the comparison signs through six pairs, and explicit matching moments on 16 and 18 bits. In the 16-bit example with two bits per label the crude mask test is inconclusive because $274\gt256$. Direct evaluation gives maximum absolute projection $210/256\lt1$, so the witness still works. [Fold](fold.py) checks 100 exact cross entries for four rational constructions. All finite checks use integer or rational arithmetic.

[Transport.lean](Transport.lean) verifies five local statements. [Gram.lean](Gram.lean) verifies eleven, including the score contradiction for matching coordinates, the paired rotation and the inequalities controlling precision. The declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. The matrix duality application, separation and determinant arguments, full product counts, tree induction, Fourier characterization and asymptotic claims remain hand proofs.
