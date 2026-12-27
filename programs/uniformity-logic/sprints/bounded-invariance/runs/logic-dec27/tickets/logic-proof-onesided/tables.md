# What remains of the spatial cut bound?

Use the [table example](../logic-proof-cubic/split.md) at `0680d819f24d71937e4f461a48c2f61a5ae88648`. There are $`r=2^d`$ entries on each side, $`m=r^2`$, $`\ell=L(m)=\lceil\log_2(m+2)\rceil`$, $`k=\ell^3`$ bits per entry and $`K=2^k`$ possible values. All statements about these parameters concern sufficiently large $d$. The original output is refutable exactly when

```math
 E(x,y)=1\quad\Longleftrightarrow\quad \exists i\quad x_i=y_i.
```

For a positive pair require **every** successful auxiliary representation to be refutable. For a negative pair require **some** successful representation to be a tautology, with a polynomial-time writer in a machine implementation. Require at least one successful representation per pair. Other successful representations of negative pairs may be refutable.

**Result.** The previous lower bound $`e\ge k-d-2`$ collapses. With a polylogarithmic first record the new lower bound on the assignment at the cut is $`d+1`$ bits. Unrestricted local tests attain it with $`O(\log m)`$ first bits. A uniform polynomial-time writer and forward producer attain $`d+2`$ bits. Even deterministic local paths after fixing the first record suffice for $`O(\log m)`$ assignment bits.

## The quantifier that changes

A first record $s$ of $c$ bits permits independent prefix and suffix checks. For fixed $s,x$ let $`\mathcal A_s(x)`$ be the family of sets of assignment messages admitted by the left paths. Each path contributes its own subset of a universe of $`H=2^e`$ messages. Define $`\mathcal B_s(y)`$ similarly. A missing path gives no family member. A legal path admitting no assignment contributes the empty set. The interface includes all semantic flags required to combine the halves, with syntax, partial tokens and layout in $s$. Free joining means any two paths at the same record can be combined, and their joined output is refutable exactly when their sets intersect. In particular this model applies to a spatial split of the [pinned flat CNF evaluator](../logic-proof-cubic/split.md#applying-the-bound).

For every positive pair all compatible path pairs at every record intersect. For a negative pair **only a chosen pair of paths at some record must be disjoint**. The same pair of inputs can lie in the positive subrectangle cover obtained by existentially projecting *other* paths at that record. For instance left sets $`\{0\},\{1\}`$ and right set $`\{1\}`$ allow both outcomes. Taking the union on each side loses the successful negative witness.

In the earlier argument one concentrated many pairs $`(x,\sigma(x))`$ at a common record, for the coordinatewise flip $`\sigma`$ of the leading bit. Even if we concentrate **selected paths** and keep exactly one left and right path per diagonal pair, a positive rectangle among these paths may now include off-diagonal nonmatches. Only the selected disjoint pairs must be excluded. For example, label a right path by its preimage $y$. A witness of $`x\ne y`$ takes one coordinate, one bit position and its orientation. It is absent on the selected diagonal and present whenever $`E(x,\sigma(y))=1`$. It also covers nonmatches. The old small-projection bound required every such witness to force an actual match. This example diagnoses that step. The constructions below cover **all** negatives as required.

## A replacement via the negative cover

Write $`N_0`$ for the minimum number of ordinary rectangles covering all and only the negative pairs. At fixed $s$ and subset $U$ of the message universe take the product of the following tests.

- Some left path admits a set contained in $U$.
- Some right path admits a set disjoint from $U$.

Every such rectangle is negative by free joining. Conversely, from any disjoint path pair choose $U$ equal to the left set. Thus

```math
 N_0\le 2^{c+H}.\qquad (1)
```

Conversely, for $`H\ge2`$ the following suffices with arbitrary local tests.

```math
 N_0\le 2^c\binom{H}{\lfloor H/2\rfloor}.\qquad (2)
```

Index the negative rectangles by a record and a distinct middle-size subset within that record. For membership on the left offer the subset, and for membership on the right offer its complement. Give both sides the full universe as an additional default path. These defaults intersect everything offered. The nondefault sets are disjoint exactly for equal subset indices, by incomparability. This gives exactly the required one-sided condition. [Joins.lean](Joins.lean) checks the logical decompositions of (1) and (2).

For any relation on two $n$-bit inputs one could even let the left path guess the right word and use an arbitrary local test of negativity. Offer the position-value pairs in the guessed word, while the right offers the pairs disagreeing with its actual word. Disjointness enforces equality. Add full defaults for $`n\ge1`$. This takes $`H=2n`$ with one record. It need not be computationally realizable. In particular no purely combinatorial lower bound from this interface can require $`\omega(\log n)`$ assignment bits on binary inputs.

## The sharp abstract cost on the table

In any all-negative rectangle the two projections at each coordinate are disjoint. Their sizes have sum at most $K$, hence product at most $`K^2/4`$. The whole rectangle contains at most $`(K^2/4)^r`$ pairs. There are $`(K(K-1))^r`$ negative pairs. By (1),

```math
 c+2^e\ge r\log_2(4(1-1/K)).
```

Thus $`e\ge d+1`$ for $`c=o(r)`$. This holds with arbitrary local nondeterminism.

For the abstract upper use the [random rectangles in the parent](../logic-proof-cubic/split.md#two-distinct-costs). Independently for each coordinate and value choose one side for that value by a fair coin. Take all pairs with values on the indicated sides at all coordinates. Each negative pair is covered with probability $`4^{-r}`$ and no positive pair is covered. The expected number missed by $`\lceil 4^r(2rk\ln 2+1)\rceil`$ trials is less than one. Take $`H=2r`$. The middle coefficient is at least $`4^r/(2r+1)`$. Hence (2) applies with $`c=O(\log(rk))`$, giving $`e=d+1`$. This record count does not provide a uniform algorithm for the rectangles.

## Polynomial-time selection

View each entry as the coefficients of a binary polynomial of degree at most $k-1$. Take a fixed prime $`rk\lt p\le2rk`$ by Bertrand's postulate, for example the first, found by trial division. For each differing pair of entries the difference polynomial is nonzero modulo $p$ and has at most $k-1$ roots. Enumerating all $p$ evaluation points therefore finds one $a$ distinguishing every unequal pair simultaneously. The procedure has polynomial time in $m$. Equality survives every choice.

Already with $a$ in the first record, each half can calculate its residues deterministically. A witness of refutability is an index and common residue. To print the corresponding negated CNF, force the residue bits for the chosen index on both sides by the same guarded clauses as in the original table, with just one group. Every match survives. The selected point gives a tautology on any negative input. This costs $`d+\lceil\log_2 p\rceil`$ assignment bits. It explicitly defeats the diagonal argument even without local path choices at a fixed record. For example, two unequal entries differing only above the constant term coincide at zero. On a table with no equal pairs this can give a refutable auxiliary output.

### Within one bit of the abstract optimum

We next use local choices. Set $`b=\lceil\log_2 p\rceil`$. On a negative input choose the distinguishing point above. Repeatedly choose a binary mask of $b$ bits whose parity on the residues differs on at least half the remaining entry pairs. Each pair of distinct residues is separated by half the masks, by toggling a differing position. Thus enumeration of fewer than $2p$ masks suffices per round. Retire every separated entry and let $`j_i`$ be the round of its retirement, starting at one. This gives

```math
 \max_i j_i\le d+1,\qquad \sum_i j_i\lt 2r.
```

Indeed the second sum counts each entry once per round until retirement. The round sizes fall geometrically.

On each side use a local path choosing a point, $d+1$ masks, and a number $`j_i\in[1,d+1]`$ for each entry, with $`\sum_i j_i\le2r`$. Require canonical fields and fill unused masks in the selected proof by zeros. Such paths always exist, for instance all indices one. Locally write a binary payload consisting of the following fields in order.

1. The point and all the masks with $b$ bits each.
2. For each successive entry, $`0^{j_i-1}1`$ and then the parity for mask $`j_i`$ on the evaluated entry. Complement that parity on the right.
3. Zero padding to length $`B=(d+2)b+3r`$.

Two identical payloads have the same point, masks and indices by unique parsing. In particular every entry differs between the original tables. Conversely the indicated polynomial-time choices give equal payloads on every negative pair. There is no need to trust any local claim about how the masks were chosen.

Append the number of zeros of each payload in fixed-width binary of length $`\lceil\log_2(B+1)\rceil`$. Extend with zeros to $4r$ positions. This fits since $`b=O(d)`$ and $`r=2^d`$. The resulting words form an antichain under coordinatewise order. If the first payload is properly contained as a bit set in the second, it has a larger zero count, precluding containment of its binary header. Hence some position has left bit one and right bit zero exactly when the extended words differ. [Code.lean](Code.lean) checks the count argument and the sum of the round sizes.

### Output and physical charges

Use $d+2$ Boolean variables for an address $I$ of the $4r$ positions. For each left zero and each right one at position $t$ impose $`I\ne t`$ by its mismatch clause. At other positions print a tautological clause on the same low variables. Negate the whole list. The inner CNF is satisfiable exactly at a left one and right zero. No clause crosses the middle. The only assignment message is $I$. The two halves may make their choices independently, even with completely different seeds. At any actual source match they **cannot** obtain equal payloads.

For the valid table layout, the writer places the local choices in fixed-width fields before each half or the relevant entry. This preserves the order of the original proof cells and uses polynomial length. For example use the two half headers, one fixed-width index immediately before each entry and all original data and padding, with a leading zero prefix making the custom length $`(m+2)^D`$ for a sufficiently large fixed $D$. Invert on the length track. A forward producer checks all formats, scans each entry once by polynomial evaluation, emits its indicated bits as clauses and counts their zeros. It needs $`O(\ell^2)`$ work for the masks and $`O(\ell)`$ more for arithmetic and counters. Reset between halves. There is no assignment depending on its stored work. Emission and all loops have a fixed polynomial clock, including trial division and bit formatting. The name retreat is $`O(\ell)`$. Use both $Q$ heads together, even through the last move. Equivalently one forward head suffices. Format errors are outside successful joins and give the prescribed fallback, using stationary silent timeout after any partial output. Distinguish these errors from **legal** bad choices, which can give a false auxiliary formula. The unrestricted verifier must check successful representation before using any equality with a target output.

The table comparison concerns the full well-formed table domain of the parent. For other original lengths and malformed padding its custom output is the fallback, which the final verifier can return directly. The general history construction treats all original proofs and failures.
