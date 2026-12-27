# A test for ONLINE on actual circuit joins

SYNTH · [Fourth-root obstruction](split.md) · [Shared gates](shared.md) · [ONLINE result](../tape-online-replies/result.md)

**Decision.** Keep polynomial reply price as a separate premise. The count, restrictions, cheap joins, duplications and even the true first-split margins do not imply it. The precise next test asks how much cancellation occurs among matchings of partial words whose **actual joins** are accepted.

## What must transfer

For [tape-online-replies](../tape-online-replies/movement.md) at `c5d406f07184d9442e08a01a52454af20279c827`, $n$ counts independent fair data and request pairs. Its fixed deterministic machine has one pausable one-way input, one initially blank work tape, one head and a single append-only unreadable buffer erased by each stateless reply. It computes exact dyadic-lag parity at halt. Work displacements include all pauses and computation after the last pair. There is no limit on local calls. Here $M$ means **query length**, $`m=\log M`$ is address length and nonpower lengths can return a constant. In ONLINE's movement equations $M$ instead counts moves.

The receiving prediction at 09:26:24 UTC charged $`\log G`$ per shared reply using exact records and tensor factors, and proposed testing the small positive catalogue. It gave no claimed price for true circuit membership. Our prediction at 09:36:15 UTC was that the exact count and forced joins would leave room for large price. The supervisor suggested a signed orthogonal block. The comparison below uses the subsequently published argument. No acknowledgment of this comparison is assumed.

* [Equation (4)](../tape-online-replies/factors.md#charging-true-answers) at `a976af3a6fdf6837a7268dcc2ffa45db3d5dc4be` pulls each indicator back by separate functions of the two histories. Tensoring charges the **product** of indicator prices over named submissions. A word spanning multiple visits is named once. All combinations on the fixed record must be covered, even where a negative answer is decisive. Counting only the positives on an original path gives no such guarantee.
* [Equations (8)–(11)](../tape-online-replies/movement.md#movement-theorem) at `af59122970e0ab8acd1560e2fec7b6d8243554de` use both prices on every partition through the length cap $Q$. For $`Q,G\le n^{O(1)}`$ the candidate gives $`\Omega(n^2/(\log n)^{3/2})`$ moves outside joint mass $`2^{-\Omega(n/\sqrt{\log n})}`$ on capped runs. A uniform $`M^{O(1)}`$ price is sufficient. Their variable-price formulation can use only the record's named lengths, splits and polarities instead. We test the uniform premise, with no independent review of the movement proof.
* [Equation (13)](../tape-online-replies/prices.md#counting-positive-words) at `0bc7ce2e3a8142e090e25aec5deda96c682e5027` sharpens the constant in our elementary bound to $`a^{1/4}`$ for YES, $`1+a^{1/4}`$ for NO. The weighted trace proof uses Cauchy–Schwarz on the support and the unit squared row and column bounds of a contraction. Their sparse signed example controls cardinality alone. The [new comparison](split.md#statement-and-scope) matches the leading exponent while enforcing actual coordinate tests and margins. Even the stronger [small cofactor test](shared.md#preserved-layers) fails.

For the positive control, equality checks local pairs on each side, then compares labels on separated pairs in pair order. Use one unit vector per label, zero on failure. Price is one and the complement costs at most two by adjoining a constant coordinate and negating one factor. This includes mixed local and separated pairs, as in [ONLINE's analysis](../tape-online-replies/prices.md#equality-on-an-arbitrary-split). The exponential rank of an identity is consistent with cheap replies. In contrast, existentially choosing labels from input-dependent sets could realize an arbitrary relation by equality, since a column could offer all incident row labels. Deterministic local functions matter for the history argument. The catalogue obstruction itself is static and gives no deterministic advantage over guessing a circuit.

## Sizes that matter

From (1) and (3) in [the construction](split.md), $`\log a=s\log s+O(s\log\log s)`$. The leading worst-case log price permitted by the tested data is $`(1/4+o(1))s\log s`$. For any polynomial cap, the count suffices if the largest $`s\log s`$ is $`O(\log n)`$. When $`M=n^{\alpha+o(1)}`$ for fixed $`\alpha\gt0`$, the consequences are as follows.

| Schedule | Leading log price permitted at length $M$ | Comparison with ONLINE |
|---|---|---|
| $`s=m^2`$ | $`(1/2+o(1))m^2\log m`$ | Superlogarithmic in $n$. At a polynomial cap, substituting this upper scale in (11) gives $`\Omega(n^2/((\log n)^{5/2}\log\log n))`$. |
| $`s=\lfloor M^\nu\rfloor`$ | $`(\nu/4+o(1))M^\nu m`$ | At $`Q=n^C`$ with $`C\nu\lt1`$, (11) gives $`\Omega(n^{2-C\nu}/(\log n)^{3/2})`$, as in [ONLINE's scale comparison](../tape-online-replies/scale.md). For $`C\nu\ge1`$ the count estimate alone does not meet the small-log-price condition in (10). |

These substitutions are for the pair problem under the receiving theorem. Large price allowed by the data supplies neither an algorithm nor an upper bound on movement. ONLINE's further sum over submitted lengths in [equations (15)–(17)](../tape-online-replies/scale.md#proof-by-charging-submitted-lengths-once) uses additional path accounting. Even proving cheap actual prices would leave [the affine donor issue](../tape-online-replies/scale.md#first-missing-implication-for-scale) for SCALE. No bound on raw-table time follows here.

## Necessary and sufficient test using actual completions

For a partition of the $M$ positions, choose **any** $k$ distinct words on each side, in any fixed orders. In the bipartite graph join them if their assembled word is in $`Y_m(s)`$. Let $`N_+,N_-`$ count perfect matchings according to the sign of the matching permutation. The following is equivalent to polynomial price for both replies on every partition. A single constant $c$ must work uniformly for all sufficiently large $m$, all partitions, all $k$ and all choices of words.

```math
|N_+-N_-|\le M^{ck}. \qquad (7)
```

Indeed the left side is an absolute determinant. For a matrix $C$ let $`\Delta(C)`$ be the maximum of the absolute minor raised to the power $`1/k`$ over all orders $k$. By [Matoušek, Nikolov and Talwar v2, Theorem 3.1](https://arxiv.org/pdf/1408.1376v2#page=11),

```math
\Delta(C)\le\gamma_2(C)\le O(1+\log\mathrm{rank}C)\,\Delta(C)
```

for nonzero matrices. The logarithmic loss is at most $`O(M)`$ because the sides contain at most $`2^M`$ partial words. Zero matrices are trivial and the opposite reply costs at most one more. This proves the equivalence. For the logic of the upper bound, use their [Theorem 2.4](https://arxiv.org/pdf/1408.1376v2#page=10) and weight the rows and columns by square roots of probabilities. The product of the top $k$ singular values squared is bounded by the sum of all squared weighted minors of order $k$, by Cauchy–Binet. This sum is at most $`\Delta(C)^{2k}/(k!)^2`$ since each elementary symmetric sum of probability weights is at most $`1/k!`$. Hence the singular value at index $k$ is at most $`e\Delta(C)/k`$. Summing proves the stated loss.

On the leading split it suffices to check just **one minimum-cost level on each side at a time**. There are at most $`(s+1)^2`$ nonoverflow cells, polynomial in $M$. Restricting and padding by zeros costs nothing, so necessity follows by restriction and sufficiency by the triangle inequality. Cells forced by the selector have price one if nonempty. Diagonals or a prescribed polynomial number of entries per row may be removed before the test, since their signed correction has polynomial price. The remaining issue is cancellation on arbitrary subsets of the true unresolved cells. A sufficient structural certificate would partition those YES entries into rectangles with each row and each column in at most polynomially many rectangles. Use incidence vectors of rectangle names. Overlaps counting a pair several times would require a correction. The all-partition claim additionally needs control on splits beyond address-bit restrictions.

### Adverse test at fixed costs

The obstruction even gives large determinants in the very same cost cell, for either reply. In the selected square write the reply as $`(J\pm S)/2+E'`$, with $`\|E'\|_F^2\le4e=o(D^2)`$ by [the exceptional tile count](split.md#testing-the-two-replies). On the subspace of dimension $D$ of vectors $`(u,-u)`$, the ideal matrix scales every norm by $`\sqrt D`$. At most $`16e/D=o(D)`$ singular values of the error exceed $`\sqrt D/2`$. Intersect that subspace with the orthogonal complement of their right singular vectors. The reply of the **surrogate** scales norms there by at least $`\sqrt D/2`$. Thus at least $`k=D/2`$ singular values are that large. Cauchy–Binet bounds the sum of squared minors of order $k$ below by $`(D/4)^k`$. There are at most $`2^{4D}`$ minors, so some matching imbalance is at least

```math
\left(\frac{\sqrt D}{32}\right)^k.
```

This violates (7) for every fixed $c$ in both regimes. A full all-ones square already has $`k!`$ matchings at price one, so bounding their unsigned number in (7) would be too strong. The margins above by themselves allow large imbalance. To decide the real price one needs a reason why actual gate sharing controls this cancellation, or a large imbalance proved directly on the real predicate.
