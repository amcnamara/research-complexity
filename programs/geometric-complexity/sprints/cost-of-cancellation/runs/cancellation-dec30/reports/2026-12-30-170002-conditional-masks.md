# Geometry · How many sets of inequalities can recognize the conditional winners?

**Supervisor candidate, 30 December 2026 at 17:00 UTC.** [Proof register](../../../../../OBLIGATIONS.md) · [Hour seven](2026-12-30-164502-hour-07.md) · [Conditional averages](2026-12-30-164502-conditional-faces.md). Main at entry `f6a0ce749c043070120a81389219388567d54af2`. Hand proof with local formal and finite checks. Priority and independent review open.

**Decision.** Keep one conditional test per outside word and let it choose its own answer. Even if each test only needs a set of factor slots recognizing one correct winner on its own face, one common crossing price forces many different sets. This avoids assuming a common projected optimizer, a reset price or exact disaggregation of an average. It still leaves a gap between variation of sets and total cost.

Let $`D=n(n+1)/2`$. Consider a fixed common slack factorization of width $b$ for any real $`C_n+Q=R`$ or a fixed graph with $G$ binary maxima computing the support of $`C_n`$ or of $R$. For either resource at most $`B=O(D\log D)`$, one secondary price forces the following simultaneous lower bounds for **every** valid selection of records across the outside words.

| Quantity measured at this price | Necessary size |
| --- | --- |
| Distinct binary records, even after fixed word-dependent relabeling | $`\Omega(n/\log^2 n)`$ |
| Real rank of the matrix of binary records, with one row per word | $`\Omega(\sqrt{n/\log n})`$ |
| Real rank of arbitrary nonnegative coefficient rows whose supports give valid factor records | $`\Omega(n^{1/3}/\log n)`$ |

The price can depend on the representation and the fixed relabelings. The last line concerns the factor model in the original physical coordinates. We can require the first two lines for a graph and a lift together, even with different additions. There is no multiplication of costs across outside words.

## 1. What is allowed to count as a record?

Fix any outside word $x$. Choose once and for all a primary objective $`a_x`$ on outside singles and outside pairs selecting exactly $x$ there on $`C_n`$. All free bits remain arbitrary. Strictly signed singles suffice, and arbitrary exterior interactions preserving this property are allowed. A secondary price $y$ selects a unique free word within that target face in the tests below.

**Numerical model.** Use all real prices and one column $`Z(c+v)\ge0`$ per distinct sum in an exact nonnegative factorization of the positive slacks, with $c$ a moment word and $`v\in Q`$. This permits any ordinary real lift of $R$, free equations and unbounded fibers, by taking optimal multipliers and one preimage per sum. On this primary test it suffices to use the finite list

```math
         p(x,u)+v,\qquad u\in\{0,1\}^f,\quad
                   v\in\mathrm{vert}(F_Q(a_x)),
```

where $`p(x,u)`$ lists the singles and all pair products, $f$ is the number of free bits and $`F_Q(a_x)`$ is the full maximizing face. Retain every word label on repeated sums.

A record is any subset of the $b$ slots. Keep all entries whose column is zero on those slots. Require a nonempty result and require every retained word label to have the correct free bits. **No condition is imposed on any other primary list.** No secondary slack values, common multipliers or inclusion of every winner are required.

Such records always exist. The support of the row at $`M a_x+y`$ for sufficiently large $M$ retains all secondary winners on the list, since the dot product of two nonnegative vectors vanishes exactly on disjoint supports. Primary maximizers add, and so do their secondary maximizers. Each side must maximize separately. This also handles coincident sums. Slots vanishing on the entire list can be set arbitrarily. More generally, in the unit-gap tests below every sum with secondary deficit strictly less than one within this list has the correct free bits, since any incorrect target word loses at least one and the negative-side deficit is nonnegative.

**Signed model.** Permit arbitrary real affine gates, biases, depth and sharing, with one bit per physical maximum. For uniform bounded absolute error on all real prices use the exact homogeneous limit first. On a primary followed by a secondary price choose any full-dimensional open branch whose closure contains $`M a_x+y`$ for sufficiently large $M$. Use one coherent bit per gate, resolving persistent ties consistently. Existence follows from the finite polyhedral cells. For a fixed bit string the affine gradient is fixed. On an open branch of an exact support graph it is a maximizing point and remains one at the price in the closure by continuity. In any decomposition of this gradient in $`C_n+Q`$ the target component must be the prescribed word, since the full target optimum is unique. For the scalar difference use $`Q=\{0\}`$. Infeasible combinations of tied choices have no such guarantee.

**What is actually used.** For each fixed $x$ the record must determine the correct free word by some rule fixed before $y$. Both models satisfy this. The lower bounds still apply to any fixed bijective recoding of binary strings separately for each $x$, including complementing the bits of a preassigned baseline or permuting the slots. This last freedom is only a stronger test of compression. The physical work is counted in the original graph or table.

## 2. A family of tests with no secondary target ties

Use positive integers $`p,g,t,L`$ and $`N=2^L`$. Use $p$ outside selector bits, $t$ disjoint banks of $L$ outside bits and $`gt`$ free bits indexed by $`(j,i)`$ with $`1\le j\le g`$, $`1\le i\le t`$. The outside words tested have selector $`e_a`$ and arbitrary bank integers $`q_i\in\{0,\ldots,N-1\}`$. Use an array of thresholds $`A_{jai}\in\{0,\ldots,N-1\}`$ with every entry independently chosen. A **single** secondary price has score

```math
             \sum_{j,i} u_{ji}\left(1+2q_i-2\sum_a A_{jai}S_a\right),       \qquad (1)
```

where $S$ is the selector vector and the integers $`q_i`$ are linear readings of their binary banks. This uses free singles and crosses only. It works on the full moment hull with every other pair still present. Fix unused outside bits and price any unused free bits at $-1$. At the word $`(a,q)`$ the unique winning free bits are

```math
                      u_{ji}=\mathbf 1_{\{q_i\ge A_{jai}\}}.                \qquad (2)
```

Every coefficient is odd. These are strict tests with a unit margin. One bank is reused by all $g$ groups. Compare [COVER's switching test, §2](../tickets/outside-switches/switches.md#2-the-price-family) at `f6a0ce749c043070120a81389219388567d54af2`. Here the bank values range freely **after** choosing the price. No negative loss or estimate on the size of an optimizer face enters the proof.

## 3. Even lists with unrestricted selection must carry information

Consider any fixed collection of at most $`2^K`$ descriptions. For each description and each outside word, allow an arbitrary list of at most $m$ possible free words. The lists can vary with the outside word. An array is covered if a **single description** works for it on every word. Which answer from each list is correct can be chosen for free, separately at every word, knowing the entire array.

Set $`d=\lfloor\log_2 m\rfloor`$. The fraction of all arrays covered is at most

```math
      2^K\left( N^{-t}\sum_{i=0}^{\min(d,t)}\binom ti (N-1)^i\right)^{gp}
              \ \le\ 2^{K-gp((t-d)L-t)}.                                  \qquad (3)
```

**Proof.** Fix a description and a cell $`(j,a)`$. Consider the distinct $t$-tuples of thresholds occurring in this cell among its covered arrays. Encode a tuple by the subset of pairs $`(i,q)`$ where $`q\ge A_{jai}`$. This is injective. A shattered set contains at most one query per bank since the answers are increasing there. It cannot contain the constant last query $`q=N-1`$. All its queries can therefore be made at once by completing them to one bank word. The list of full answers on that word must project onto all patterns on the shattered set, so its size is at least two to the power of the size of that set.

Thus every shattered set has size at most $d$. The number of threshold tuples is at most the number of shattered sets, by the [Sandwich Theorem, Moran and Rashtchian, v3, Theorem 2.6](https://arxiv.org/pdf/1511.08245v3#page=6). For completeness, split a family by the last coordinate. The union of the two traces and their intersection have total size equal to the family. Every set shattered by the union is shattered in the original family. Every set shattered by the intersection is shattered with the last coordinate adjoined. Induct from dimension zero. Choosing the banks and one nonconstant query per chosen bank gives the sum in (3). Multiply the upper bounds on the sizes of the cell projections, then sum over descriptions. This needs no independence of the covered cells. The last inequality uses $`2^t N^d`$ as the upper bound per cell.

Take $`t=2(d+1)`$, $`p=\Theta(n)`$, $`g=\Theta(n/t)`$ and $`L=\Theta(n/t)`$ with $`L\ge4`$, fitting the bits into a fixed positive fraction of $n$. This is possible for $`d=o(n)`$. Then $`gp((t-d)L-t)=\Omega(n^3/(1+d))`$. Descriptions covering even a constant fraction of arrays need

```math
                         K(1+\log_2 m)=\Omega(n^3).                         \qquad (4)
```

The statement is a count of descriptions. Real constants of a representation are fixed in advance and are never charged bits.

## 4. Consequences for physical labels

Pad the records to $B$ binary positions if necessary. A set of candidate binary records gives a list at each $x$ by applying the fixed decoding rule there, dropping undecodable entries. In particular it may give false answers in addition to the correct one.

1. **Distinct records.** If some selection uses at most $m$ records at each price, send that list in $`K=mB`$ bits. Therefore $`Bm(1+\log_2 m)=\Omega(n^3)`$ for polynomial $m$. The selection may be optimized separately for each price.
2. **Rank of binary records.** If the selected binary rows have real rank at most $r$, specify a basis of at most $r$ of them, padded by zeros. It costs $`K=Br`$ bits. Its span contains at most $`2^r`$ binary points, by projection to independent coordinates. Thus $`Br(r+1)=\Omega(n^3)`$ for $`r=o(n)`$. A fixed binary baseline per word may instead be subtracted from the rows before measuring rank. Send a basis of ternary differences in $`2Br`$ bits. On adding back the known baseline, each word still has at most $`2^r`$ binary possibilities by the same projection. The same bound holds for binary sums modulo two using a basis over that field.
3. **Rank of nonnegative rows.** Allow the designer to choose any real nonnegative row on the physical slots for each word, provided its support is valid there. It can be rescaled independently. Suppose their real rank is at most $r$ with $`1\le r\le B`$. Enlarge their span to dimension $r$ and use any $`r\times B`$ basis matrix. Its nonzero maximal minors determine the independent column sets, since any independent set extends to a basis. The zero positions of a vector in the span are the columns in the kernel of a linear functional. This index set is determined by a basis of the columns it contains, since every column in their span also belongs to the kernel. There are at most $`(B+1)^r`$ choices by listing up to $r$ indices with padding. The list may include extra possibilities.

   Only the zero pattern of the maximal minors needs to be described. For $M$ polynomials of degree at most $r$ in $v$ variables there are at most $`(1+rM)^v`$ zero patterns. For each realized **nonzero** index set take the product over those indices. Evaluating at representatives in increasing order of set size gives a triangular matrix with nonzero diagonal. The products have individual degrees at most $`rM`$, proving the count by dimension. This is the polynomial method of [Rónyai, Babai and Ganapathy, Theorem 1.1 and §3](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=2). Use $`v=Br`$ and $`M=\binom Br`$. Hence $`K=O(Br^2\log_2(B+1))`$ bits suffice. If $`r\log_2(B+1)=o(n)`$, (4) gives
```math
                         Br^3\log_2^2(B+1)=\Omega(n^3).                     \qquad (5)
```

In particular at $`B=O(n^2\log n)`$ the three lower bounds in the opening table follow. To obtain **one price** take three disjoint blocks of linear size. In the first use $`m=\lfloor c n/\log^2 n\rfloor`$, in the second $`r=\lfloor c\sqrt{n/\log n}\rfloor`$, and in the third $`r=\lfloor c n^{1/3}/\log n\rfloor`$. For each block take $d$ from its own list bound, with $`B`$ padded to a common counting budget. For sufficiently small fixed positive $c$ each failure fraction in (3) tends to zero. Sum the three prices on their blocks. For the argument on one block, fix the outside labels of the others and project the replies onto the tested group. The decoder is fixed even as all three arrays vary. A successful compression of the global records would also cover this block. A union bound proves the claim for a fixed finite number of representations or baseline conventions. The same records need not minimize rank and cardinality. The price precedes both optimizations.

## 5. Why the cost question remains open

A polylogarithmic upper bound on the optimized number of records or either rank, valid on every required price, would force the stretch bound for polynomial budgets by (4)–(5). Even $`r=o(\sqrt{n/\log n})`$ in the binary case would beat counting. There is no such upper bound here.

**Cheap source of many records.** Take the [product of stars](2026-12-30-164502-conditional-faces.md#3-what-this-forces-inside-any-one-positive-lift) with averaged exterior readings and separate free centers, one for each free bit. On strictly signed primary exterior singles all stars choose the same prescribed exterior word. The secondary answers are exactly (2). In the direct lift, keeping only the appropriate bound $`u_{ji}=0`$ or $`u_{ji}=1`$ tight on each center recognizes the winner on that conditional face. The $2f$ bound slots alone allow all binary words, and the whole product costs $`O(fs)`$ inequalities and maxima. This test does not enforce a shared exterior word on all price directions or the other pair readings. A proof charging one new inequality per choice fails even on this restriction.

**A small fraction of mistakes matters.** Retain only the leading $h$ bits of each threshold, rounding down, with $`h\le L`$. Under a uniform bank word, a fixed bit answer changes with probability at most $`2^{-h}`$. A union bound gives probability at most $`gt\,2^{-h}`$ of any mistake, for every selector and price. With $`h=\min(L,\lceil 3\log_2 n\rceil)`$ the entire answer thus has a single prediction on all but a fraction at most $`1/n^2`$ from $`O(D\log D)`$ bits per price. Retaining all bits is exact if the bank is shorter. This explains why (3) requires simultaneous correctness at every tested word.

**Attribution.** The threshold banks adapt [COVER's test](../tickets/outside-switches/switches.md). [Earlier common-column work](../tickets/overlapping-columns/fiber.md) used shattering to balance a price fiber. [Aligned columns](../tickets/aligned-columns/marks.md) used polynomial zero patterns on crossed payments. Here the shattering step uses simultaneous queries across banks, with arbitrary selection from lists. The minor patterns allow real multipliers of unrestricted precision. The [switch absorption control](../tickets/outside-switches/absorption.md) at `b4d932672f885d6db5b0f07ee54acb76b80cb62c` concerns differences of losing columns at fixed exterior totals. These tests require recognition of a winner **in each conditional face**. [REUSE's concentration](../tickets/consistent-lengths/baselines.md) at `320caafd5dfb937683aa64c2c5e21097570b3357` concerns switched derivative coefficients at prescribed references. Here the binary rows are coherent comparison records on the moment hull. There is no conclusion about the rank of those derivative coefficients.

## 6. Checks

[ConditionalMasks.lean](ConditionalMasks.lean) checks the exclusion of repeated banks from a shattered set, completion to a single word, projection of the list bound and the reduction to counting small transversals using Mathlib's `Finset.card_le_card_shatterer`. Three further lemmas cover the odd margin, transfer of a unit loss and positivity in a slot. [conditional_masks.py](conditional_masks.py) exhausts 131,836 nonempty threshold families on four small shapes. It checks 131,072 translated column occurrences including 16,384 repeated sums, 6,240 real rank-two matrices with 36 minor patterns and 262,144 coarsened comparisons. The general encoding, sampling of blocks, realization by the two models and asymptotic bounds remain written proofs.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/conditional_masks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/ConditionalMasks.lean")
```
