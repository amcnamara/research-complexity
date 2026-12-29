# A control surviving the short-direction test

The new [bound from short directions](directions.md) and the earlier numerical prices can simultaneously fail to certify large bond. This remains true on an example with a separate superpolynomial lower bound on the actual binary rank. There is also a limit on proofs by counting proportional rows, even for nonlinear weights. The latter result uses a description bound on the family of candidate supports and weights. Neither limitation lower-bounds the sum of **actual ranks** for an unrestricted common weight.

## Add independent square mixtures off the special region

Use the [joint construction](../bit-linear-bank/joint.md) at `6117baad0c91dedea147bdefa071f52f1bb01af0` with all of its wiring and responses. Write $`l=\Theta(r/\log\log r)`$ for the number of complete responses. The special data positions form a set of size $`M=2^{\lfloor(\log_2 r)^{3/4}\rfloor}=o(l)`$. Put $`T=2l`$. Take the [shared ternary encoder](../bit-linear-bank/rectangles.md#shared-encoder) at the same revision, this time on the $r$ data sites alone. It has rows $`C_i`$, length $`O(r)`$ and relative distance greater than $`3/5`$. Write $z$ for the data word and $`z_*`$ for its restriction to the special positions extended by zeros. Add $l$ trits with independent uniform ternary coefficient vectors $w$ of the form

```math
\sum_i w_i\big((C_i z)^2-(C_i z_*)^2\big).
```

Fix these choices at the end of the proof. Two encoder evaluations and all the squares take $`O(r)`$ wires and products. The $T$ free rows take $`O(rT)`$ trits and operations directly. Collect dependent off-diagonal square vectors as in [the normalization](reduction.md#prints-and-admissible-choices). All conclusions use the actual responses. The list is still nonadaptive and no intermediate value is exposed.

The added trits are independent modulo the earlier responses and affine terms with probability tending to one. For any fixed nonzero combination of the added terms the resulting weight is uniform. Consider the mixed row from one ordinary data bit to every other ordinary data bit. It is uniform, as shown below. The probability of lying in the earlier row span is at most $`3^{l-(r-M-1)}`$. A union bound over fewer than $`3^l`$ combinations proves the assertion.

For every pair of disjoint ordered sets $A,B$ of $k$ data positions, write $`B_{\xi,\eta}`$ for the mixed matrix at old and new frequency vectors $`\xi,\eta\in\mathbb F_3^l`$. If $`\eta\ne0`$, any fixed nonzero row direction on $A$ gives a **uniform** vector on the ordinary sites of $B$, for fixed $`\xi`$. Indeed the restriction of the mixed row from a square mixture is the corresponding linear combination of encoder columns with coefficients scaled by twice the codeword of the direction. On the support of that word the ordinary columns are independent. A dependence would give a nonzero codeword with disjoint support. The subtracted squares use no ordinary positions. All assertions also hold with left and right exchanged. For any linearly independent list of new frequencies the resulting random weight vectors are independent by surjectivity of the coefficient map.

## The full list of directional inequalities can be vacuous

Write $`\nu_{\xi,\eta}`$ for the ternary nullity of the mixed block. With probability tending to one, simultaneously on every block,

```math
\mathbb E_{\xi,\eta}\nu_{\xi,\eta}\le T+o(T) .
\qquad (4)
```

This expectation is over all frequencies **after** fixing the bank. For the proof remove special data sites and trim to a square of size $`k'\ge k-M`$, taking the empty square if necessary. In this square, for fixed $`\eta\ne0`$ and $`\xi`$ the expected number of nonzero kernel vectors over the random bank is at most one, by the uniformity just proved. The probability of nullity at least $`2l`$ is at most $`1/(3^{2l}-1)`$. Put $`j=\lfloor l/2\rfloor`$. The probability of this event on all members of **some** independent list of $j$ new frequencies for a single old frequency and block is at most

```math
4^r\,3^l\,3^{lj}(3^{2l}-1)^{-j}=o(1).
```

Here the count includes all old frequencies and unordered choices of the two sets. Permutations do not change ranks. We used $`r=o(l^2)`$. Thus for each old frequency fewer than or equal to $`3^j`$ new frequencies can be bad, including the possible zero. Restoring the deleted sites raises the nullity by at most $M$. This proves (4), since $`M+r3^{j-l}=o(l)`$.

Take **any** subspace $E$ of column covectors of dimension $a$, and **any** independent row directions $`d_i`$ with corresponding dimensions $`b_i`$ modulo $E$ as in [the robust test](directions.md#robustness-to-a-common-exceptional-subspace). The probability over the frequencies that $`d_i^\top B_{\xi,\eta}\in E`$ is $`3^{-b_i}`$. At each frequency the number of such directions is at most $`a+\nu_{\xi,\eta}`$ by independence and rank-nullity. It follows that

```math
\sum_i 3^{-b_i}\le a+T+o(T).
```

Every support size is at least one. Convexity gives $`-\log_2(1-x/4)\le x\log_2(4/3)`$ for $`0\le x\le1`$. Hence

```math
P-a\log_2 3\le(\log_2(4/3))(T+o(T))\lt (4+\log_2 3)T.
```

The entire family of inequalities (3) is consistent with unit bond. The same calculation works after dropping inactive data since (4) is simultaneous over blocks. The old numerical prices still allow unit bond by [the plane already present](../bit-linear-bank/joint.md#the-two-numerical-tests), using zero added frequencies. These comparisons concern stated upper estimates for the frequency ranks. For example, they do not constrain all possible choices of a center optimized directly for those ranks.

## A limitation of counting proportional rows

Let a test specify an ordered data block as above, a set $X$ of distinct Boolean words on each side with the same indexing, and **any** matrix $G$ with unit diagonal over four elements. Row and column words may be different injections of the index set. A fixed enumeration of the column words is understood throughout. At each frequency consider the number of proportionality classes of rows of the weighted phase matrix. Its rank is at most that number. Terms of the exponent involving only a row or a column merely rescale rows and columns, so this class count uses only the mixed matrix and $G$.

For any family of at most $`2^{o(l^2)}`$ tests specified before sampling the **new** mixing rows, with probability tending to one **none** can obtain a superpolynomial saving by substituting the class counts for the ranks. The result also holds if choosing the smaller of row and column class counts separately at each frequency. A test can be selected from the family after seeing the entire list. The family can include all tests with $`o(l^2)`$ bits of description in any fixed language independent of the fresh draws. It can include all tree orders since $`r\log r=o(l^2)`$. Description length must include the mechanism specifying the words and weight. An unrestricted reference to the new bank as an external input is not covered.

To prove it, fix a test and a row $x$. Write $S$ for its support in $G$ and $`s=|S|`$. Proportional rows must have identical support, and by the unit diagonal all their indices lie in $S$. If $`s\lt3^T`$, every class containing this row has fewer than $`3^T`$ members.

Suppose $`s\ge3^T`$. Let $d$ be the dimension of the affine span over $`\mathbb F_3`$ of the column words indexed by $S$. We have $`d\ge\log_2 s`$ by injection into pivot coordinates. Consider a possible distinct partner row $y$. Proportionality at $`(\xi,\eta)`$ for $`\eta\ne0`$ prescribes the restriction of the mixed row difference to the difference span of these columns, if consistent at all. Indeed take entry ratios with the same fixed support column to remove the unknown scalar. The ratios in the group of order three prescribe ternary values on all column differences. At least $`d-M`$ independent differences vanish on the special positions, by rank-nullity. The uniformity on ordinary columns therefore bounds the probability of this partnership by $`3^{M-d}`$.

A union bound over the possible partners gives probability at most

```math
s3^{M-d}\le 3^{M-(\log_2 3-1)\log_3 s}
 \le 3^{M-2(\log_2 3-1)l}.
```

This bound beats $`3^{-l}`$ by an exponential factor since $`2(\log_2 3-1)>1`$. If some fixed test, row and old frequency has $j$ independent new frequencies with a partner, a union bound over the ordered frequency choices costs at most $`3^{lj}`$. Independence raises the last probability bound to the power $j$. The product is $`3^{-\Omega(l^2)}`$ even allowing different partners. This beats the number of tests, the at most $`2^r`$ rows per test and $`3^l`$ choices of old frequency. The same bound handles columns.

At a given frequency charge each index the reciprocal of its class size. The sum is the class count. For each index, in all but a $`2\cdot3^{j-l}`$ fraction of frequencies, both its row class and its column class have at most $`3^T`$ members. Either charge is then at least $`3^{-T}`$. Summing first over frequencies and then over indices shows that even the smaller-class-count rule gives a sum at least

```math
(1-2\cdot3^{j-l})|X|.
```

This proof permits arbitrary zeros in $G$. It concerns **proportionality**, a much narrower issue than general linear dependence among the rows. It also permits specified word sets that turn out not to be reached. The conclusion applies in particular to any tests from this family that are reached.

### Unrestricted word subsets for a full-cube image estimate

For weights of the form $`G(x,y)=\omega^{F(x)\cdot(y-x)}`$, one can count images on selected rows in the **full** column covector space, as in [the direction proof](directions.md#one-choice-before-summing-the-ranks). Allow arbitrary functions $F$ from a predeclared family of $`2^{o(l^2)}`$ choices on the full row cube, for either orientation. At $`k\ge T\log_2 3`$, apply the preceding no-partner estimate to the entire cube with $`s=2^k`$. Each row has a unique image at all but a $`3^{j-l}`$ fraction of frequencies, because two identical images would yield proportional full rows. The uniqueness remains true after selecting any subset of rows, even depending arbitrarily on the new bank. At $`k\lt T\log_2 3`$ the number of frequencies already exceeds the word count. Thus summing this particular image bound fails even with unrestricted choice of the subset. Projecting images again to the span of a newly selected column subset is a different estimate.

## What the bit actually costs

Fix choices satisfying all the simultaneous conclusions. The added trits vanish whenever $`z=z_*`$. The [post-tree rank product](../bit-linear-bank/joint.md#a-high-rank-product-after-the-tree-is-chosen) proving

```math
\log_2 D=\Omega((\log_2 r)^{5/4})
```

uses precisely inputs with all ordinary data zero, and all its alternative switch settings survive the new probes. Its choice of tree can therefore be arbitrary, and its forced cells are still reached. The proof permits every filling. In more detail, one retained linkage supplies $`M^{0.7b}`$ or more paired labels with $`b=3\lfloor\sqrt{\log_2 r}/3\rfloor`$ occupied positions per side. The binary orthogonality filter on all cross pairs has rank at most $`(8\log_2 M+1)^{b^2}`$. Its product with the completed scalar is the identity, giving the displayed estimate. The corresponding label set is smaller than $`3^T`$. The common-weight sum cannot itself give any saving on **this** set because each frequency has rank at least one.

Every constant-transcript rectangle for the extended list was already constant for the earlier list. The earlier $`r^{o(1)}`$ ceiling on one side therefore holds across every cut. The original encoder can still be used in the full-capacity implementation. This produces a bank passing the numerical tests above and retaining a high actual rank. No negative verdict about arbitrary common weights on **other** diagonal sets follows from these tests.

A fresh bank can expose the entire special region and remove that particular witness for $`o(r)`$ trits. This observation does not construct a cheap leaf for all other inputs. The ordinary linear Boolean decision circuit on the family stays available. The new probability and counting arguments in this note are hand proofs. The separate scalar estimate inherits the hypotheses and formal coverage of the earlier joint example.
