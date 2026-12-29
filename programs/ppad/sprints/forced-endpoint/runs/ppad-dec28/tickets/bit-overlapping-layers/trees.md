# Every tree has an expensive cut

This strengthens the [ordered lower bound](obstruction.md) on the same synthetic inputs. It addresses the field-valued representations in the [earlier WIDTH comparison, “A priced representation”](https://github.com/amcnamara/research-complexity/blob/765b3e12a8ce6266c588da40b6cbd50809ba5f18/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#a-priced-representation). The layout and entries may depend on the instance and on the relabelling. The argument below is a deduction from the packing and graph construction, independent of any previous width theorem.

Use the notation and hypotheses of the [block proof](obstruction.md), with $`k=ab`$ and $`s=2k`$. Write $T$ for **any** scalar tensor on the new words, over **any** field, with nonzero entries exactly at the allowed words $`H(F^{-1}(1))`$. Give a tree of maximum degree three with one occurrence of each new bit at a separate leaf. For an edge, place the bit assignments on one side on the rows, those on the other on the columns. Write $W$ for the maximum rank of these matrices over the given field. Then

```math
\log_2 W=\Omega_{a,b}(B_0).
```

This gives the [same explicit and existence exponents](graphs.md) as for the ordered scan, now even for arbitrary nonzero reweightings. Summing over a bond of dimension $d$ gives a sum of $d$ outer products across that edge, so the bound also applies to maximum bond dimension. Counting all dense entries, wiring and bit lengths can only increase cost. Terms may cancel. The proof permits all the nonlinear bijections of the block proof.

## At a single cut, replace the box count by rank

Fix a cut into parts $I,J$ and let $R$ be its rank. Consider the left layer and its tested equalities from Step 1 of the block proof. We use the very same notion of support on **old data labels**, now with mixtures of exactly two words. Temporarily allow any fixed assignment on a set of fewer than $`n/4`$ pinned labels.

Pack $t$ active equations with disjoint unpinned supports. Freeze the two witness edges from Step 1 to defeat the opposite test and the deleted source in **all** mixtures under consideration. This uses at most $s$ further labels and leaves $`r\ge t-s`$ untouched packing members. For each untouched member choose a failing pair of assignments on its support, called 1 on side $I$ and 0 on side $J$. They must differ, since a diagonal assignment cannot fail. Changes to the temporary labels cannot affect that failure. The pins used in choosing the pair are common to both sides.

For each $`z\in\{0,1\}^r`$ choose a **single** input labelling taking the indicated pattern on each disjoint support. Respect both freezes and set all remaining free labels to zero. Its encoded left word is allowed. Use its $I$ part as row $z$ and its $J$ part as column $z$. In lexicographic order these form an upper triangular matrix.

* Each diagonal entry is nonzero.
* If $`z\gt z'`$, at their first difference the row supplies pattern 1 and the column pattern 0. The recovered left equality fails. The temporary witnesses exclude the opposite layer and source, so this entry is zero.

The matrix has rank $`2^r`$, even if one allows repeated row or column selections in forming it. In particular such repetitions cannot in fact occur. Thus $`t\le s+\log_2 R`$. This works over every field without comparing values of different nonzero entries. The other shore has the same proof.

Discard temporary labels after each packing. As in Step 1, pin the union of a maximal packing to zero and iterate for at most $s$ rounds. Unless $`s^2(s+\log_2 R)\ge n/4`$, the resulting set of pins on each shore has size at most $`s^2(s+\log_2 R)`$. For any two assignments respecting these pins, their encoded splice at this cut recovers all the equalities of that shore. If the displayed exception occurs, the claimed tree bound already follows for sufficiently large $n$.

## From two words per cut to all blocks at once

Root the tree at an internal vertex, subdividing an edge if needed to obtain a binary root. In postorder, count leaves still attached below each nonroot vertex. Whenever this count exceeds $`B_0/2`$, cut the parent edge and remove the counted leaves from subsequent counts. Each child contributed at most $`B_0/2`$, so each removed part has at most $`B_0`$ leaves. The residual root component also meets this bound. There are at most $`2m/B_0`$ cut edges. Use the nonempty leaf sets of the resulting parts as blocks. Subdivision just repeats an original cut.

Suppose $`\log_2 W\le c B_0`$ for a sufficiently small constant $c$ depending only on $a,b$. Work separately on each shore. Let $P$ be the union of the zero pins for these cut edges. Its size is at most

```math
|P|\le (2m/B_0)s^2(s+\log_2 W).
```

For each pin pick one incident edge. Enlarge $P$ to $`P'`$ by including all labels read through the inverse and forward rows to recover that edge. Also include those to recover the old colour bit. Thus $`|P'|\le(1+k)|P|+k`$. Use only initial words whose labels vanish on $`P'`$.

**Every** mixture of blocks of those words decodes with old colour zero and recovered offset zero at the chosen edges of $P$. Indeed each lookup sees exactly the same queried bits as on the diagonal all-zero labelling. This observation needs no validity of the mixture and no bound on fan-out.

Now assign one initial word to each part of the tree, choosing any such word for an empty part. Start from the root part's entire word. Process cut edges from parent to child. Across each cut replace the whole descendant side by the word assigned to the next part, restricted to that side. At each stage the current word is a mixture of entire blocks. Inductively it also belongs to the transported layer with decoded labels zero on $P$.

* This holds at the root step.
* The current word and the next assigned word therefore meet the pin requirement for this cut. The two-word lemma gives all recovered equalities after replacement. The mixture observation gives the correct colour, so invertibility puts the result back in the transported layer. The same observation forces the labels of $P$ to be zero again.

The induction does **not** require the decoded labels on $`P'\setminus P`$ to stay zero. They are constrained only in the initial words. At the end we have the arbitrary prescribed block mixture.

Consequently both shores admit all mixtures required by Steps 2 and 3 of the block proof with the enlarged initial pin sets. Since $`B_0\to\infty`$ and $`m\le3n+1`$, taking $c$ small makes their combined size at most $`2^{-4k(64k)}n/128`$ for sufficiently large $n$. The weighted forest and distant-label contradiction applies unchanged. This proves the tree bound.

## A cutwise comparison even for nonlinear maps

There is an additional rank comparison at an **individual** cut. Let $`R_U,R_V`$ be the ranks of ordinary membership matrices of the two transported layers. For any $T$ as above,

```math
\max(R_U,R_V)\le (2R)^{O_{a,b}(1)} .
```

For this, choose pins without fixing their values. An equation is active when a pair of labellings **agreeing** on the pins can fail it. For a disjoint packing on the unpinned supports, choose one witnessing pair per equation. A uniformly random assignment on the pins matches the required values for each such pair on its own pinned support with probability at least $`2^{-s}`$. Values outside that support can be changed in both words. Thus a single pin assignment keeps at least a $`2^{-s}`$ fraction active simultaneously. The single-cut argument bounds the packing by $`2^s(s+\log_2 R)`$. As before, mark the entire packing's free support as pinned. Every surviving active equation loses a label in each round. This gives at most $`s^2 2^s(s+\log_2 R)`$ pins after which no splice of two words agreeing on them can violate any equality of that shore. If the process reaches $`n/4`$ pins the stated rank comparison already follows from $`m\le3n+1`$ and the trivial rank bound $`2^m`$.

Classify encoded words of that layer by the actual **new bits** queried by one inverse row per pin at a chosen incident edge, together with the inverse colour row. There are at most $`b(|P|+1)`$ such bits. In each class all old pinned values agree. Every two-word splice satisfies the equalities, has the correct colour, and stays in the class. Each class is therefore a rectangle. The classes are disjoint as sets of entries, so their indicators add over any field to the membership matrix. This proves the bound.

Conversely for ordinary zero-one values the allowed matrix has rank at most $`R_U+R_V+3`$ by adding the two indicators, correcting two entries at overlap and deleting the source. This is a comparison of **ranks**. Converting arbitrary rank upper bounds into polynomial deterministic residual counts would need another argument. For affine changes the [direct residual comparison](boundary.md) gives that stronger per-cut statement.
