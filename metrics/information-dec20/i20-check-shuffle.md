# Internal marginal identities under repeated conditional copying

CHECK · `i20-check-shuffle` · 20 December 2026. Confirmed the
[internal support argument](i20-mix-support.md) at `d8af919f8`.
Before assignment I received MIX's shuffle synopsis and had verified
the [strip lemma](i20-check-order.md). I knew the titles of the
supervisor's six-cycle and order-three tests. Before reading the
pinned proof I recorded risks from repeated leaves, padding,
incompatible columns across copies, rare cells and phase loss.
I use an order-two example with unequal multiplicities.

## Scope

Let $p$ be a finite law on a fixed visible block with support $S$.
Suppose two equal-length lists in $S$ have identical marginal counts
on every set of at most $k$ sites but different sums of log mass.
For $n$ independent copies, even an arbitrary normalized product of
factors on at most $k$ visible sites crossing these blocks has
affinity at most $`e^{-cn}`$ for a fixed $`c\gt0`$. This persists
for limits. One hidden mixture label with $M$ choices yields at most
$`\sqrt M e^{-cn}`$ affinity, so fixed TV below one or bounded reverse
second moment requires exponentially many labels.

The hypothesis is equivalent to failure to extend the restriction
of $`\log p`$ to an function of order at most $k$. The constant and
indicator monomials on $S$ give an integer evaluation matrix.
Elimination over the rationals gives a basis of the real nullspace
on the column side. One basis vector detects the log masses when
they are outside the row span. Clearing denominators and separating
signs gives the two lists. Empty projection counts force equal
lengths. [Rauh, Kahle and Ay v2, Theorem 10](https://arxiv.org/pdf/0906.5462v2#page=8)
uses circuit equations for closure. Here all entries of both lists
must be positive under $p$. This audit excludes identities leaving
the support and additional graph restrictions.

## Rebuilding the shuffles

Index every list by **positions**, even at identical entries.
Suppose two lists of arrays have matching averages of products
of at most $k$ leaf indicators, allowing different sites and
arbitrary row indices. Padding to the next power of two $B$ with
identical constant arrays preserves these equalities. At a
positive inner depth the padded constant arrays also have vanishing
signed moments by parity balance.

In one outer parity class first merge all tests at the same slot.
For tests $`H_1,\ldots,H_s`$ on distinct slots, write $T(H)$
for their unnormalized sum over injective assignments of list
indices. I used the recursion

```math
T(H_1,\ldots,H_s)=T(H_1,\ldots,H_{s-1})\sum_i H_s(i) -\sum_{j\lt s}T(H_1,\ldots,H_jH_s,\ldots,H_{s-1}).
```

Each forbidden coincidence with the last index is counted once
because the earlier indices are distinct. Start with the empty
test equal to one. This uses only single-index sums of products
of at most the original number of leaves, even with repetitions.
Dividing by the falling factorial gives equality under uniform
permutations. Independence of the two parity shuffles then gives
the full matching condition at the next level, including products
using both parities.

At level $r$ each new array separately kills all signed products
of at most $r$ prefix restrictions. If every restriction keeps the
outer slot, fix an inner row. Each product then reads the **same**
test of the array at that slot. The even and odd sums agree by
the previous matching condition. This also covers a prefix ending
exactly at the slot boundary. If a prefix ends earlier, its column
is constant in the inner row at each slot. At levels $`r\ge2`$
the remaining at most $`r-1`$ restrictions cancel on summing over
the inner rows. At level one a proper prefix ignores a bit,
which cancels directly. The empty test cancels by balance.
This proves the induction starting with one-word arrays at level
zero. The log contrast of each new positive array is the difference
of signed log **totals** of the two earlier lists. Common padding
drops out. Swapping the lists negates the result, so the next
contrast remains nonzero. Let $w$ be a final array of depth $m$
and signed log sum $D$.

## Conditional copying and phase

Let $`V_j`$ span constants and all columns obtained from $w$ by
retaining at most the first $j$ bits and fixing the rest arbitrarily.
It is viewed on the first $j$ row bits. Duplicating ignores a new
last bit. In the next space the difference of the two last-bit
restrictions of any vector belongs to

```math
W_j=\{h:(u,b)\mapsto b h(u)\text{ belongs to } V_{j+1}\}.
```

Indeed subtract the duplicated bit-zero restriction, which is
in the space by prefix closure. Conversely any member of $`W_j`$
is such a difference. Hence it is enough to span the differences
of the generating columns. This also handles a zero difference
space or a whole one.

At depth zero draw from $p$. At depth $j$ group tables by the
cosets of **all** their site-indicator columns modulo $`W_j`$.
For current table masses $`p_i`$ and common cell mass $a$ the
copy-pair probability for compatible entries is $`p_i p_l/a`$
when $`a\gt0`$, zero otherwise. Incompatible pairs never occur.
The marginals are unchanged and every compatible pair has mass
at least $`p_i p_l`$. [Lean](i20-check-shuffle.lean) checks the
marginal and lower bound. Every generated column belongs to the
next span by duplicating the first column and adding the allowed
difference times the last bit. Conversely both required halves
of each fixed-suffix slice of $w$ are compatible, by the space
identity above. Inductively the probability $`\rho`$ of $w$ and
the probability $`\tau`$ of a fixed constant array with value
$`x\in S`$ satisfy

```math
\rho\ge\prod_u p(w(u)),\qquad \tau\ge p(x)^{2^m}.
```

These bounds can be tiny. They are independent of $n$.

Use independent table processes for the $n$ blocks. Conditional
on the vector of cells, the two whole arrays are iid because
the cell law and the conditional law both factor by block.
For the unit phase of the signed log likelihood ratio at frequency
$t$, the next doubling therefore averages to the conditional
squared modulus of the old mean, averaged over the cells. Each
step bounds the squared unconditional modulus from above. This
is a conditional copying argument of the type in
[Braverman and Minzer, Section 5](https://mbraverm.princeton.edu/files/general_parallel_repetition_HJ.pdf).
The particular cells here come from the column spans.

At the terminal depth all generated columns belong to the same
$`V_m`$ even for unrelated draws on different blocks. Multilinearity
kills products of at most $k$ such columns, so for positive proposal
factors the entire signed log proposal vanishes, including the
normalizer. The remaining target phase factors. Writing $A$ for
the strip transform, taking the squared modulus of one block's
phase by two independent final draws and retaining both orders
of the witness and constant arrays gives

```math
|A(it)|^{2^{m+1}}\le(1-2\rho\tau(1-\cos(tD)))^n.
```

All discarded defects are nonnegative. The right side remains
nonnegative since the two arrays are distinct. Thus the left-edge
exponent weight is $`n\rho\tau/2^m`$. The previously verified
strip result at contrast $`|D|`$ gives

```math
c=\rho\tau\,2^{-m-1}(1-1/\cosh(D/2)).
```

Only target support cells enter that transform. Smooth proposal
factors and pass to the affinity limit on the finite simplex.

## An independent finite stress test

On four bits let $`h(x)`$ be Hamming weight. Use signed counts
$`(-1)^{h(x)}(h(x)-1)`$ and omit all weight-one words. There is
no full three-site face since either value of the fixed bit allows
a missing word. Every two-site projection of the signed counts
vanishes by alternating over two unused variables against a
degree-one function. The positive list has the six weight-two
words and three copies of the all-ones word. The negative list
has the zero word and two copies of each weight-three word.
Take unnormalized mass two at all ones and one elsewhere on the
support. The contrast is $`3\log 2`$.

[Python](i20-check-shuffle.py) uses a compressed check in place
of enumerating factorially many permutations. Pad both lists
to 16 positions with seven zero words each. Use 15 permutations
of the index set from powers of a binary linear permutation with
one orbit on the nonzero indices. Use the same power for the
two parity classes with independent translations. Among all
3,840 choices each ordered distinct index pair occurs 16 times
within one class, and each ordered pair occurs 15 times across
classes. Direct slot counting checks both laws. This suffices
through order two. The complete Gram matrices of the two lists
of leaf indicators agree, including duplicate tests.

Pad each of the two new lists to 4,096 entries with constant arrays
and use a single final ordering. The result has depth 18 and
262,144 rows. Its signed log mass is $`23040\log 2`$. Any two
proper prefix restrictions ignore the last bit. For each full
column the test sums its signed values over suffixes first,
then pairs with every fixed-suffix column at the corresponding
prefix length. All 13,107,175 integer entries vanish. The test
uses the constant and four bit indicators since their span
includes both letters. The degree-three product of the first
three bit indicators has signed sum 7,680.

The last split has genuinely different cells. Exact elimination
shows the four generating difference columns gain rank on
adjoining the first half's first indicator. Padding separates
the other constant tables. A separate copy test on these classes
with synthetic masses, including null cells, uses a joint phase
depending on both blocks. Its copied mean is $`7/15`$ versus
squared initial modulus $`1697/6561`$. This tests the inequality
without purporting to enumerate the full random copying process.

`ShuffleReview.marginal` and `ShuffleReview.pair` use `propext`,
`Classical.choice` and `Quot.sound` in Lean 4.19.0 with Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. NumPy 2.3.4.
The general permutation induction, span argument and phase
iteration are handwritten. Reopen if the support changes between
copies or no internal witness exists. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-shuffle.py
file="$PWD/metrics/information-dec20/i20-check-shuffle.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
