# Approximate shifted Hamming width can be small for every predicate

**SHIFT · candidate hand proof.** For $N$ bits let $H$ be ordinary Hamming distance, $J$ the all-ones matrix and $`0\lt\alpha\lt1`$. There is one list of nonnegative outer products on the whole cube such that for every $`0\lt\epsilon\le1`$ their weighted sum $B_\epsilon$ satisfies

```math
 0\le B_\epsilon(x,y)-(H(x,y)-\epsilon)\le\alpha\epsilon
 \qquad(x\ne y).
```

Only the weights change with the shift. The diagonal is zero. Distance-one pairs have no error. The [balanced tree construction](tree.md) costs $`O(N\log(2N)/\alpha^2)`$ terms and has ordinary error rank $`O(N/\alpha^2)`$. This gives near-linear width at fixed error fraction, including at **unit shift**. The supervisor's parity-mask average suggested the starting point. Larger binary vector labels preserve a single disagreement exactly, balanced reuse lets the terms telescope, and a character expansion prices the local nonnegative products.

## Which quantifiers matter?

| Model | Consequence |
|---|---|
| One matrix for every cut, at a given shift | [Equation (4)](limits.md#the-common-requirement) gives width at least $`\Omega(\min(2^N,N/(\alpha^2\log(2/\alpha))))`$ even with arbitrary nonnegative diagonal. The exact requirement would cost at least $`2^N-N-1`$. Just the dictators and their complements already cover all ordered unequal pairs. |
| A new approximation for each predicate | Restricting the common product to all yes rows and all no columns always works. [Equation (8)](density.md) gives width at least $`N-2-4(\alpha\epsilon)^2`$ for every balanced predicate. More generally the lower bound is $`N-O(1+\ln(1/(\rho(1-\rho))))`$ at yes density $\rho$. One yes word can be handled with one term. |
| A new **exact** factorization for each predicate, at its best positive shift | [Equation (5)](limits.md#exact-counting-for-individual-predicates) bounds how many predicates admit width below $`2^{\lfloor N/3\rfloor-3}`$. Most need exponential width even after optimizing the shift. The argument recovers the predicate from exact column equations at the excluded point. It does not impose a common product. |
| Ordinary rank of the actual residual on one cut | For most predicates every polynomial-width approximation at a fixed error fraction has rank of the error at least $`\Omega_\alpha(N)`$. For inverse polynomial $\alpha\le1/4$ the lower bound is $`\Omega(N/(\alpha^2\log(1/\alpha)))`$. [Equations (6) and (7)](limits.md#error-rank-after-arbitrary-refactorization) follow by applying a correction **after** freely choosing the approximation. |

For example at $`\alpha=2^{-\kappa N}`$ with $`0\lt\kappa\lt1/6`$ fixed, most predicates have minimum approximate width $`2^{(2\kappa+o(1))N}`$ uniformly over shifts, with exact minimum at least $`\Omega(2^{N/3})`$. For any inverse polynomial error fraction the approximation is polynomial for **every** predicate.

**Decision.** Keep the [exact all-shifts implication](../../../../../../STRATEGY.md). A polynomial approximation at fixed or inverse polynomial error fraction gives no polynomial upper bound on the exact minimum, even if approximations are available for all positive shifts. Conversely no superpolynomial lower bound on ordinary approximate width in these regimes can hold for any predicate. A transfer would need another condition, for example a sufficiently small error rank. The hard predicates from the count are nonconstructive. There is no new explicit circuit lower bound here. The remaining logarithmic gap in common width does not affect this decision.

## Relation to earlier work

* [Hrubeš, 2020, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) concerns the exact minimum and gives nonexplicit exponential examples. The [sign count](limits.md#exact-counting-for-individual-predicates) uses [Hrubeš and Talebanfard, v1, Theorems 10 and 16](https://arxiv.org/pdf/2105.11996v1#page=7), [Hrubeš, CCC 2024, Theorem 13](https://users.math.cas.cz/~hrubes/PDFs/HardSub.pdf#page=8) and the [finite determinant calculation](https://github.com/amcnamara/research-complexity/blob/b694f3d802ce72928ccc1ec1c5a136698529d043/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-repair/cutoff.md#a-counting-bound-with-no-positive-margin-assumption). No novelty is claimed for exponential exact hardness by counting.
* [Ashburn, v2, Section 6 question (3)](https://zenodo.org/records/25365350) asks about shifted submatrices after studying the unshifted full cube. [Pelleriti and Pokutta, v1, Corollary 3.6](https://arxiv.org/pdf/2612.35578v1#page=17) treats exact normalized distance minus $\eta$ with bounded independence. Our ordinary shift corresponds to $`\eta=\epsilon/N`$, so even independence order $O(N)$ leaves their exponent $`O(N\eta^{3/2})`$ bounded. No result here relies on either deposit.
* For parity the [earlier threshold](https://github.com/amcnamara/research-complexity/blob/595d59281ed0831e7714c694a4cb50bc6e8874e6/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift/sensitivity.md#the-sharp-affine-threshold) assumes affine generators on the row side. The tree permits arbitrary functions, including parity of blocks. The [signed correction bound](https://github.com/amcnamara/research-complexity/blob/b694f3d802ce72928ccc1ec1c5a136698529d043/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-repair/transfer.md#upper-bounds) retains a given product. Here the starting product is unrestricted. The most important extra parameter is the residual rank of **that same product**.
* The [small-bias literature](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.21/LIPIcs.CCC.2026.21.html) gives the standard probabilistic mask count. [Drucker and Li, v1, Theorem 1.1](https://arxiv.org/pdf/2402.00378v1#page=2) concerns the circuit cost of encoding. The proposed transfer explicitly balances child weights across levels before charging the rank-one terms. [Alon, 2009, Theorem 2.1](https://web.stanford.edu/class/cs114/readings/JL-Alon.pdf#page=2) supplies the perturbed identity lower bound. [Rudelson and Vershynin, v3, proof of Theorem 1.1](https://arxiv.org/pdf/1306.2872v3#page=3) gives the decoupling and Gaussian comparison used in the density estimate.

Starting revision `bcec1b6f3e96723a1c5d0a395afac3f4eedf51e1`. Searches covered the program and older local indexes, public lexical and semantic matches, the offline academic graph, primary PDFs and online follow-ups under shifted Hamming distance, sensitivity, approximate nonnegative rank, small bias, efficient encoders and perturbed identities. The older local index reported staleness. The academic snapshot includes S2AG CS dated 10 November 2026, citations within CS from 2020, Crossref-to-arXiv links from July 2026 and arXiv updates through 25 December. Citation checks included the preprint and venue identifiers where available for Hrubeš–Talebanfard, Drucker–Li and Rudelson–Vershynin, and the journal identifiers for Hrubeš and Alon. Coverage was partial, especially for recent preprints, the Zenodo deposit and Rudelson–Vershynin, which lacked a resolved CS citation record. **Priority and independent verification remain open.**

## Checks

From the repository root with the pinned Lean 4.19.0 and adjacent Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal
python3 -B "$d/common.py" || exit 1
python3 -B "$d/limits.py" || exit 1
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Merge Limits
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Common replay](common.py) checks four trees at three shifts including $`2^{-N^2}`$, with all ordered pairs on four, seven and eight bits. [Lower-bound replay](limits.py) checks the sign identities on every nonconstant cut through three bits, the trace count estimate through $N=1024$ and 345 strict tensor inequalities. These are exact finite checks. [Merge](Merge.lean) and [Limits](Limits.lean) check nine local implications with only `propext`, `Classical.choice` and `Quot.sound`. The collision probability proof, character balance, full rank accounting, sign count, spectral argument, correction bound and overall conclusions remain hand arguments. No efficient deterministic construction of the lists is claimed.
