# The exact cost of testing ranks on all subsets of columns

**INTERSECT · author candidate** · [Sampling bound](sampling.md) at `cdd3c3f6353e5db272c9edadddfe1bf158bccc1b` · [Experiment](../../../../SPRINT.md). The construction below is a counterexample to a proof method. It **fails face equality** and gives no new upper bound for the original question.

## What is sharp

Keep $`p\ge1,m\ge128`$, $`d=m^2`$, $`N=d+2pm+2m+p(p+1)/2`$, all retained coordinates, every penalty and the same inequality cost. Relax the face requirement as follows.

1. Require a polytope containing $P$ with the correct minimum value at every test. Choose a preimage of **every** original binary atom once, including the atoms with zero or multiple selectors. All support tests below must hold for this one section.
2. At a test let $I$ consist of the inequality slots zero at all chosen winning preimages. For an atom $w$ let $`D(w)`$ be the slots in $I$ positive at its preimage. Evaluate a basis of **all affine readings of the output** zero on the prescribed face at $w$, obtaining a column $`M(w)`$.
3. Require, for **every test and every subset** $C$ of atoms, including subsets crossing any number of labels,

```math
 \dim\mathrm{span}\{M(w):w\in C\}
     \ \le\ \left|\bigcup_{w\in C}D(w)\right| .                       \qquad (R)
```

The minimum inequality count under these requirements is

```math
                          \Theta(N+p m^{3/2}).                         \qquad (6)
```

At balance this is $`\Theta(D^{5/4})`$ in the brief's dimension $D$. Moreover, with $`p\ge10`$ we can arrange that at **each of ten labels separately**, on all its words, the actual available slacks linearly recover all the readings at every test. But even allowing arbitrary new scalar coefficients on their supports, **no common list of mixed reading vectors works for those ten labels** at one test. For $`p=10`$ these are all labels. For larger $p$ we assert only (R) on the other labels. This second example is detailed in [the common vector test](common.md).

The original face requirement implies (R) by the two perturbations of each affine reading. To see the lower bound for the relaxation, take all atoms to get $`b\ge a=N-p(m+1)+1`$, which is at least $`N/2`$. In the sampling proof the event of coverage by a fixed slot set $`H\cup R`$ means the sampled words all belong to

```math
                  C=\{w:D(w)\subseteq H\cup R\}.
```

By (R), the mixed readings on this entire set lie in **one** space of dimension at most $`|H|+|R|`$, because they are linear combinations of the basis readings. This suffices for (4) of [the sampling argument](sampling.md) with $`r=|H|`$ and for all the subsequent charges, including setting aside a pool once for a whole sequence. In particular (1) follows. The stronger use of actual vector dependencies, such as a forced rank deficiency **within** $H$, remains outside (R).

## An outer body with the correct values

Use the hull of two pieces on the non-mixed coordinates. In the first take the unit box, impose the linearized selector square at least one, and bound each selector-bank coordinate above by its selector. This contains all atoms with other than one selector. Every penalty is at least one there. In the second take weights $`\lambda_j\ge0`$ summing to one. The coordinates $`x_{ja},y_{jb}`$ for each label lie between zero and $`\lambda_j`$. Output these as selector-bank products, their sums as bank singles, the weights as selectors, and zero selector pairs. The penalty is nonnegative, with minimum zero. The hull uses scaled copies with nonnegative piece weights summing to one, so its size is $`O(N)`$. This adapts [the earlier hull, section 6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5`.

Independently allow **each mixed output** in $`[-1,2]`$. Use its true binary value at each chosen atom, and use just the indicated piece there. This retains all original atoms and the exact values. Arbitrarily changing a mixed coordinate on a winner is now possible. Both box slacks on each mixed output are positive on winners, so neither is available.

Install each auxiliary slot below by a separate variable in $`[0,3]`$, choosing its prescribed value in $`\{0,1,2\}`$ on the fixed section. The upper-bound slack is always unavailable. Count both inequalities. This use of a free coordinate follows the caution in [Available slots](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) at `906ca09701e3abdc9e94008b06079043e27dddc1`. These slots need only vanish at the chosen winning points. They need not vanish on the whole lifted face. Use $`N+1`$ slots equal to one on all first-piece atoms and zero elsewhere. Whenever $C$ contains such an atom these alone pay for (R). Below we use disjoint pools across groups of one-selector labels, with every unspecified auxiliary value zero. Ranks are subadditive across those groups.

## Paying for arbitrary subsets within a group

Partition labels into groups of size at most $`g=\lfloor\sqrt m\rfloor`$, using full groups except possibly the last. To include the additional obstruction first remove ten labels and use [the special construction](common.md) on them. This removal is optional for (6).

For one group use two types of slots.

* **Private slots.** Choose a four-letter code of length $`16mg`$ for the binary $m$-bit words with distance at least $`4mg`$. Independent uniform symbols work with positive probability. For a given pair the probability of at least $`12mg`$ agreements is at most $`2^{16mg}4^{-12mg}=2^{-8mg}`$, and there are fewer than $`4^m`$ pairs. For each label, bank, position and symbol install the indicator of that symbol of the encoded bank word at that label. Every losing word has at least $`4mg`$ available private slots, by comparing the specified side to its winning codeword.
* **Shared slots.** Put $`Q=32\lceil\sqrt m\rceil`$. For each of $`8m`$ tables choose two independent random functions per label, mapping left and right words respectively to $`[Q]`$. Values at distinct arguments are independent uniform symbols, with fresh functions at each table. A word activates the indicator of the cell given by its two symbols. Each table has just $`Q^2`$ slots shared by the group. A test makes at most $`gQ`$ cells unavailable in a table, since each label marks one row or one column.

View a word $`(j,x,y)`$ as an edge between $`(j,x)`$ on the left and $`(j,y)`$ on the right. We claim there is one choice of the functions such that **at every test**, every matching of $`g\le l\le m`$ losing edges uses at least $`4ml`$ distinct available shared slots.

Fix the group test and a matching. First expose only the specified symbols in every table. These determine the forbidden lines. Every matching edge is losing, so neither of its two random symbols has been exposed in that table. The matching ensures no repetition of a function argument within a side and label. Reveal the $`8ml`$ cell placements in table order. Conditional on the past, the probability of landing on a forbidden line or repeating an earlier cell of this table is at most

```math
                    g/Q+(l-1)/Q^2\lt1/16 .
```

An allowed line-free cell counted as new is certainly available. If fewer than $`4ml`$ new cells are obtained, at least half the placements are bad. By specifying half and multiplying the conditional bounds, the probability is at most $`2^{8ml}16^{-4ml}=2^{-8ml}`$. There are at most $`2^{(m+1)g}`$ group tests and $`(g\,4^m)^l`$ ordered matching lists. Their product is at most $`2^{5ml}`$ in this range. Summing $`2^{-3ml}`$ over the lengths gives less than one. Choose successful functions separately for each group. This is an existence proof for a section, with no efficient generation claim.

Fix any column set in the group and omit winners, whose readings are zero. For the remaining edges take a maximum matching of size $l$. If zero, there is no charge. Otherwise its endpoints meet all edges. With a label and one bank fixed, every retained coordinate is affine in the other bank. Thus all readings on a star have linear span of dimension at most $`m+1`$, and the full rank is at most $`2l(m+1)`$.

* For $`1\le l\lt g`$, the private slots at a single losing edge suffice.
* For $`g\le l\le m`$, the available shared slots of the matching suffice.
* For $`l\gt m`$, take just $m$ matching edges. They give at least $`4m^2`$ available slots. Across the entire group every reading is a common linear combination of the $d$ mixed products plus a separate affine function per label. This gives rank at most $`d+g(2m+1)\le4m^2`$.

The private cost is $`O(pmg)`$. Each group uses $`8mQ^2=O(m^2)`$ shared slots. Summing over at most $`1+p/g`$ groups, adding the first piece, the output and optionally ten distinguished labels, gives $`O(N+p m^{3/2})`$. The table is fixed before all tests. No change of section across tests or per subset was used.

**Consequence.** Even charging the rank on all columns supported inside every proposed sample at once does not improve the order of (1). To go farther, retain the compatibility of the vectors for **different** samples, the numerical values, or the way a slot is forced to vanish throughout a lifted face.
