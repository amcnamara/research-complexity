# The linear-width single-copy projection is impossible

**Candidate obstruction for [structure](../../../../../../OBLIGATIONS.md).** Let $m$ be the input vertex width and $n$ the output vertex width. Both descriptions have two maps with two named arguments per output. Suppose a projection of their printed bits does the following on every source-valid input.

1. Its graph is exactly the old graph with directed edges subdivided, plus isolates. The distinguished source remains zero, and embedded vertex colours are preserved.
2. The two directed crossing counts depend only on the old width and signed imbalance.

Then using each input bit at most once costs

```math
n=\Omega(m\log m),\qquad N=\Omega(m\log^2 m)=\Omega(L\log L), \qquad (1)
```

where $L$ and $N$ are the complete input and output print lengths. There is **no restriction on stretch**. The lower bound holds for nonuniform projections and even for complemented copies. Requiring all crossings to form a matching cannot help. For a stronger cost statement, at $`n=O(m)`$ even a projection allowed arbitrary repetition must use **all but $`O(L/\log\log m)`$ old bits in both output maps**.

The proof uses only acyclic inputs on which every endpoint is blue. The original paths have at most two edges. We also give a version using only endpoint colours if the printer must cover mixed inputs. These are bounds on a particular transformation of explicit descriptions. A constant answer works on the all-blue tests.

## 1. Layout and comparison family

Use zero-based binary names. Write $`\ell=\lceil\log_2 m\rceil`$ and $`w=\lceil\log_2 n\rceil`$ for the name lengths. There are two arrays of $m$ records in the source and two arrays of $n$ records in the target. Each target record has $`C=2w+4`$ bits. Thus $`L=2m(2\ell+4)`$ and $`N=2nC`$, up to fixed headers. The argument also allows fixed-width padding with $`O(1)`$ extra bits per record or one extra bit per name by adjusting $C$.

For each size the output width, record boundaries and all printed positions are fixed. Every output position is constant, a literal copy of an old bit, or its complement. The positions include **all names**. The printer cannot separately process the actual wiring and then choose where to place an input bit. The proof permits unrelated layout choices at each size. Nothing here bounds a general polynomial-time transformation that computes output bits. All tests can use distinct sorted names in each old record, with irrelevant arguments allowed.

Use [the address controls and segment lemma](control.md). For $`m\ge16`$ take

```math
k=\lfloor\log_2(m/8)\rfloor,\qquad r=2^k,\qquad 8r\le m\lt16r .
```

In one old map and one of its argument columns, take a batch of $r$ records with positions $`Y_i`$ and a disjoint aligned block $W$ of $r$ witness bits. Avoid the three special positions as in the control. The low $k$ bits of the name at each $`Y_i`$ range over all addresses $`A_i`$ within $W$. The other positions can enforce **any chosen pairing** of these $r$ addresses. For every pairing, equality within each pair leaves only the blue edge from zero. Any mismatch adds at least one disjoint blue–red–blue path and keeps imbalance zero.

Call one free bit a cell $`(i,j)`$ for address $i$ and digit $j$. Its support consists of all target records in which the projection places it, possibly inverted. Repeated uses within one record cost separate printed positions but give one support element. The support is independent of the chosen pairing. No cell can be omitted. Choose a pairing containing its address, start with all addresses equal, and flip that cell alone. A single target graph cannot have both all its crossings and strictly fewer than all its crossings on the source path.

Write $`F,G`$ for the target successor and predecessor. For this batch let $A$ count cells supported only in $F$ and $P$ count cells supported only in $G$. The letter $P$ here is a number. If every input bit has at most one occurrence then $`A+P=rk`$.

## 2. Variation in predecessor records

Any two cells of the same digit supported only in $G$ must share a target record. Indeed, pair their two addresses in the old description. Set all other free bits to zero and consider the two agreeing settings $`00,11`$ of these cells. The target successor is fixed. If the two supports were disjoint, taking all records of the first support from the second setting and the remaining records from the first would give precisely the target for $10$, a mismatch. The [fixed-successor segment argument](control.md#two-directions-of-the-path-test) forbids this. It compares paths from zero and allows unequal lengths.

With single copies, all such cells of a digit are in one record. In particular $`P\le kC`$. For arbitrary repetition, let $`p_j`$ count predecessor-only cells in digit $j$ and $`u_v`$ count distinct such cells over all digits in predecessor record $v$. Every ordered pair of a common digit, including a repeated cell, is charged to at least one record. Consequently

```math
P^2\le k\sum_j p_j^2\le k\sum_v u_v^2\le knC^2 . \qquad (2)
```

A pair lying in several records is allowed to be overcounted.

## 3. Variation in successor records

First suppose each cell has at most one occurrence. For any pairing, count $g$ paired digits for which both cells are in successor records and these two records differ. We claim

```math
g\le n. \qquad (3)
```

Vary those $g$ pairs of bits together on a diagonal. For each pair independently choose $00$ or $11$ and fix all remaining free cells to zero. All $`2^g`$ inputs agree within each paired address. All have the same target predecessor. If two of these assignments differ, pick one changed digit pair. Replace just the successor record carrying its first cell by that record from the second assignment. The other cell stays fixed. Even if further cells switch, this is the target for a legal mismatching input, since the varied cells each occur just once and the address block is a full subcube. No other old bits need to change. By the [fixed-predecessor argument](control.md#two-directions-of-the-path-test) the two agreeing assignments must therefore have different source-path terminals. There are only $`2^n`$ possible terminals. This proves (3), including for very long correcting paths.

Label addresses by $k$-bit strings. For each nonzero $z$ use the pairing $`i\leftrightarrow i\oplus z`$. Every unordered pair of different addresses occurs in exactly one of these $`r-1`$ pairings. In digit $j$ let $`a_j`$ count successor-only cells, and let $`l_v`$ count distinct such cells in successor record $v$ across the digits. Each ordered pair of a common digit either shares a record or is counted as a separated pair, in both orders, for its unique shift. Thus

```math
\begin{aligned}
 A^2 &\le k\sum_j a_j^2
 \le k\left(\sum_v l_v^2+2(r-1)n\right)\\[0pt]
 &\le k\left(CA+2(r-1)n\right).
\end{aligned} \qquad (4)
```

Here $`\sum_v l_v=A`$ uses single copies. Combining $`A\ge k(r-C)`$ with $`A^2\le kCA+2k(r-1)n`$ gives, for $`r\gt2C`$,

```math
 n\ \ge\ \frac{k(r-C)(r-2C)}{2(r-1)}. \qquad (5)
```

Indeed $`A(A-kC)`$ is at least $`k^2(r-C)(r-2C)`$ in this range. If $`n\ge m\log_2 m`$ the width conclusion is immediate. Otherwise $`C=O(\log m)`$, and (5) gives $`n\ge(1-o(1))rk/2=\Omega(m\log m)`$. This proves (1). In particular even an arbitrarily slow use of a proposed $`O(m)`$-bit register cannot replace distinct terminal labels for all the diagonal choices.

## 4. What if the printer repeats bits?

Assume now $`n=O(m)`$ and allow arbitrary repetitions. For an integer $`b\ge1`$ restrict attention to the $`A_b`$ successor-only cells occurring in at most $b$ distinct records. Reuse $`a_j,l_v`$ for this subfamily. Call two cells separated if they have the same digit and disjoint supports. For a fixed pairing and a two-colouring of the successor **records**, count paired digits whose supports are wholly on opposite sides of the colouring.

That count is still at most $n$. To see this, form the diagonal on just those digit pairs as in (3). For two different assignments take all records on one side of the cut from the first and the rest from the second. All copies of any varied cell come from a common assignment, including any complemented occurrences. Every changed pair now has a mismatch. The predecessor stays fixed. Thus (3) again follows from distinctness of terminals. Holding all unvaried input bits fixed is essential.

Independently colour each successor record with a fair bit. If the two supports are disjoint with sizes $`d,e`$ between one and $b$, exactly a fraction $`2^{1-d-e}\ge2^{1-2b}`$ of cuts put them wholly on opposite sides. By averaging, each pairing can have at most $`2^{2b-1} n`$ separated unordered pairs of cells. No independence among the different successes is needed. This averaging is over cuts of the layout. Neither the projection nor its guarantee is probabilistic.

Every record contains at most $C$ such cells and $`\sum_v l_v\le b A_b`$. Using all the shifts as in (4) yields

```math
\begin{aligned}
 A_b^2&\le k\left(b C A_b + 4^b(r-1)n\right),\\[0pt]
 A_b&\le kbC+2^b\sqrt{k(r-1)n}.
\end{aligned} \qquad (6)
```

For the second line, if $`A_b\gt kbC`$ then $`(A_b-kbC)^2\le A_b(A_b-kbC)`$. Unrestricted predecessor-only cells still obey (2). The remaining successor-only cells each cost more than $b$ printed positions, so there are at most $`nC/(b+1)`$ of them.

For large $m$ take $`b=\lfloor(\log_2 k)/4\rfloor`$. The batch contains at most

```math
 C\sqrt{kn}+kbC+2^b\sqrt{k(r-1)n}+\frac{nC}{b+1}
 =O\left(\frac{m\log m}{\log\log m}\right)
```

cells failing to occur on both sides. In particular the third term is $`O(mk^{3/4})`$. With a constant cap on the number of copies, just take that cap for $b$ and omit the last term to get $`O(m\sqrt{\log m})`$ exceptions.

**From a batch to the whole printout.** Partition the old coordinate range into consecutive groups of $r$, plus a possible shorter last group. There are at most 16 groups. Fix the three special positions to be the first three indices. For each group choose a different full aligned group for $W$ avoiding the special positions and the two extremes of the range. There are at least eight full groups. Include the tested group's nonspecial coordinates among the $`Y_i`$, filling up to $r$ from spare nonspecial positions outside $W$ if necessary. There is still room for the comparison tree. Use both choices of old map and both choices of argument column. The constant number of tests covers all low $k$ bits of every nonspecial old name. These can be different old inputs for the same projection, so their conclusions constrain one common printed layout. The high $`\ell-k=O(1)`$ bits per name, three special records per map, truth tables and any fixed headers account for $`O(m)`$ further bits.

Since $`L=\Theta(m\log m)`$, all except $`O(L/\log\log m)`$ old bit positions must therefore occur at least once in **each** target map at linear width. This also implies $`N\ge(2-o(1))L`$. With constant multiplicity the number of exceptions improves to $`O(L/\sqrt{\log m})`$. These are necessary conditions for linear width. This proof does not establish sufficiency of two copies.

## 5. Boundary of the test

The all-blue test uses the embedded red middle vertex to force two crossings off the distinguished path. Here is an alternative when colour preservation is required only at endpoints, but the graph and normalisation conditions still hold on mixed inputs. In [the controls](control.md) change only

```math
S_b=\neg t\lor b,\qquad P_b=t\land b .
```

At $`t=0`$ nothing changes. At $`t=1`$ the local table pairs give $`00\to10`$ and $`11\to01`$, one edge of each sign per accepted witness and no other incidences. The old imbalance is still zero. A mismatching input is now mixed, but both signs are forced by endpoint colours alone. The same proof applies if the distinguished edge must still be represented by the path from zero. It would fail if the printer were allowed to introduce crossing components at will on agreeing inputs, or if the total count could depend on the old names at fixed width and imbalance.

## 6. Verification

[Mass.lean](Mass.lean) verifies the double count of shared records and the sum-of-squares charge for arbitrary digit classes, conditional on a bound on the remaining ordered pairs. It proves the record-capacity inequalities for both arbitrary and bounded supports. On Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the five printed lemmas use `propext`, `Classical.choice` and `Quot.sound`. [Segments.lean](Segments.lean) covers path mixing and the injection. The shift pairing, legality of the diagonal edits, cut average and asymptotics are by hand.

[placement.py](placement.py) checks the complete edge sets of 16 mixed-variant controls. It tests all 781 intersecting layouts of four nonempty supports on three predecessor records. On 180 seeded successor layouts, including repeated and complemented positions, it enumerates all shift pairings and record cuts, compares the cut sums with their exact prediction and checks the counting inequalities. It tests legal diagonal switches for 6,723 nonzero differences. These layout tests are combinatorial checks of the bounds. They do not represent actual successful projections.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-subdivision
python3 -B "$dir/placement.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Mass.lean")
```

See [the control replay](control.md#replay) for the other checks.
