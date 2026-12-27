# Growing labels at a fixed supplier fraction

**EQUIVALENCE · candidate bounds for [cover](../../../../../../OBLIGATIONS.md).** The unrestricted quadratic question remains open. For $`0\lt\delta\lt1`$ fixed and positive integers $R,b$, put $`p=\lfloor\delta R\rfloor`$. The bounds proved here are

```math
\begin{aligned}
W(R,b,p)&\ge \frac{1-\delta}{16}\,b\min\{b,R\},\\[0pt]
W(R,b,p)&\le \min\left\{bR,\ C_\delta\big(b^2+\log_2\log_2(R+2)\big),\ 2^{C_\delta b}\right\}.
\end{aligned}
```

In particular,

```math
W(R,b,\lfloor\delta R\rfloor)=\Theta_\delta\big(b\min\{b,R\}\big)
\qquad\text{for }R\le2^{2^{b^2}}.
```

The same order holds with the corresponding constant throughout $`\log_2\log_2(R+2)=O(b^2)`$. This includes a range far beyond the [previous guarantee](https://github.com/amcnamara/research-complexity/blob/f5eb9646ebb56e8d87825124c066cc4cdab93c94/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-triangular/upper.md) for $`p\le b\sqrt R`$. A sequence violating the requested bound must have both $`b\to\infty`$ and $`\log_2\log_2(R+2)/b^2\to\infty`$ along a subsequence.

## Exact scope

Use the [assigned model](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/proof.md#model-and-general-comparison). The nonempty legal domain on finite alphabets is $`P(x,z)\land Q(y,z)`$. On it the Boolean answer is $`D_1(y,z)=D_2(\beta(x,y),z)`$ with $b$ label bits. The longest list of pairs with $`P(x_i,z_i)`$ and $`\neg P(x_i,z_j)`$ for $`i\lt j`$ has length at most $R$. The cost $W$ is the worst minimum report length in $`D(B(A(x),y),z)`$ over such tasks at first budget $p$. Maps are deterministic with fixed maximum binary lengths and free public descriptions and local work. Both encoders may be redesigned. The reader sees only the report and question.

[The universal graph](universal.md) realizes the cost for every first map with one task. Its vertices pair a first message with a labeling of all suppliers. Two vertices conflict if a question reaches both first messages and their label images on the **full** question support are disjoint. The number of reports is the chromatic number of this one graph. The first messages need not coincide. This distinguishes an actual common decoder from separate decoders for individual cells.

## Proof guide

**Upper bound.** The direct $bR$ protocol sends labels on public hitting representatives. For the bound with a double logarithm read [the two prices and common majority rule](majority.md), [whole-leaf sampling](sampling.md) and [the test for exceptions](gates.md) together.

* A bounded number of global records have distributions under which missing a set of questions is exponentially unlikely in its triangular length. The number of records follows from concatenating their lists. Fields for these questions work for every supplier, including suppliers outside the recorded sets.
* On what remains, failed distribution tests yield a random sequence of restrictions by finite minimax. A product of survival indicators and accumulated weights controls the cost on each path. The ranges of leaves containing one supplier have VC dimension at most $R$, regardless of alphabet size. One fixed public list of terminal classes covers every supplier within the first budget.
* At small lengths the price can increase enough for a strict majority rule. Only the named class's labels are sent. All classes use the same reader without a class identifier in the report. This removes the earlier cost for separate length bands.
* In each large record the reader tests the balance of votes on a short list of labels. Any permitted question still needing repair excludes a constant fraction of the list. Counting missing positions in a triangular list bounds the number of affected first-hit blocks by $`O_\delta(b)`$. A perfect hash family separates just these blocks. One index accounts for the $`\log\log(R+2)`$ term. All random choices are existence proofs for deterministic tables or lists.

[An independent upper construction](upper.md) removes the length dependence entirely by coloring weak intersections and encoding a label-test tree. Its depth is $`O_\delta(b)`$, so sending its nodes costs $`2^{O_\delta(b)}`$. The [earlier few-support calculation](supports.md) gives another estimate in terms of the number of distinct supports.

**Lower bound.** In [the linear task](linear.md), suppliers are all binary vectors of length $R$ and questions use nonzero linear forms. A largest first class spans dimension at least $`R-p`$. Project to $d$ dimensions while preserving that many independent directions in the image. Label the projected points injectively using sets of $`2^d`$ labels with pairwise overlap less than $d$. For each pair a nonzero form annihilates all projected points of the first labeling carrying a common label. Its question meets the class and separates the two full images. A packing gives $`q\ge d(b-2d)`$ against every first map.

For $`b\ge8`$ use $`d=\min(\lfloor b/4\rfloor,R-p)`$. Then $`d\ge(1-\delta)\min(b,R)/8`$ and $`b-2d\ge b/2`$. For smaller $b$ a single supplier and $b$-bit indexing already force $b$ bits. This proves the displayed lower estimate without needing a prior lower theorem. The [prior all-budget lower bound](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/comparison.md#the-previous-lower-bound-beyond-the-former-budget-range) has a different dependence on the fraction.

## Where the remaining issue lies

[The sparse graph reduction](reduction.md) gives an equivalent question when quantifying over all fixed fractions. It suffices to handle incidences with a supplier set $F$ of length proportional to $R$ and a distribution controlling simultaneous misses there. Each observer labeling need only serve a set of questions of length at most $b$ on $F$, hence touching at most $b$ public blocks. The support used to test conflicts is still the full support in $X$. The reduction reserves part of the first budget for the residue and splits the rest among the boundedly many records.

[Mask encoding](masks.md) removes vertices with at most any fixed multiple of $`b^2/\log(2b)`$ distinct supports on $F$ in their individual domains at quadratic cost. A block can contain many distinct supports. We have no uniform quadratic encoding for the remaining vertices and no superquadratic bound on their graph cost after minimizing over first maps.

The following tests narrow the question further.

| Test | Conclusion |
|---|---|
| [Many-label conflict and repeated promises](patterns.md) | All $`2^b`$ requirements can be necessary to witness an empty common intersection. The exclusion task needs exactly $`b+1`$ bits below its full-information threshold and $b$ thereafter. |
| [Literal label tests](size.md) | A terminal record at $`R=b^3+O(b)`$ can force more than $`\lfloor2^b/(8b)\rfloor`$ tree nodes under every allowed coloring of that construction. The true optimum there is $b$ bits. |
| [Binary linear forms](linear.md) | Three-wise intersection cannot be forced by boundedly many public colors even on a large first class. Projected witnesses nevertheless give a quadratic report with the supplier silent, for arbitrary $R$. |
| [Integer rectangle count](rectangles.md) | The quadratic bound holds for all $R$ whenever the number of complete rectangles needed is $`O(R)`$. The proof counts individual exceptional indices. Fractional weight alone does not supply that count. |

These are protocol comparisons and limits of specific methods. The hash lower calculation in [the two-price proof](majority.md#exact-scope-of-the-remaining-loss) assumes separation of arbitrary pairs. It supplies no unrestricted lower bound. [The source comparison](comparison.md) records prior techniques, application differences and search coverage. Priority and independent review remain open. The work makes no claim about unrestricted decision complexity.

## Verification

* [Universal.lean](Universal.lean) checks the two directions of the universal task characterization for fixed message types. [Tests.lean](Tests.lean) checks the depth and separation rule for the intersecting families. [Votes.lean](Votes.lean) checks the count of wrong positions in the repair list given the absence bounds, and the triangular consequence of co-singleton traces on leaves. The printed axioms are only `propext`, `Classical.choice` and `Quot.sound`. The probability arguments, coloring construction, packing, exact bit counts and final optimizations are hand proofs.
* [check.py](check.py) tests 1,376 intersecting families on four labels, 39,520 forced answers and 52,800 pairs of universal vertices including 12,600 edges across first messages. It also checks small exclusion partitions for two, four and eight labels, free choices from balanced pairs, and 306,432 answers from the separating-column construction.
* [votes.py](votes.py) checks 24,461,312 legal vote outcomes including 9,142,272 repairs, 2,437,120 projected answers and 26,880 pairs in a small packing across all 256 first maps. It uses exact uniform lists and the full small projection in place of asymptotic sampling. These finite checks do not establish the general bounds.

Replay from the repository root with Lean 4.19.0 and the sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels
python3 -B "$d/check.py"
python3 -B "$d/votes.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 for file in Universal Tests Votes; do
   "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/$file.lean" || exit 1
 done)
```

**Decision.** Retain the two upper bounds and the linear packing as candidates. Narrow the unresolved uniform question to the sparse graph after the mask deletion. A proof must avoid the unrestricted hash index there, or give an example forcing a superquadratic number of bits against every partition at a fixed fraction. The integer-cover result and the heavily restricted examples do not decide that implication.
