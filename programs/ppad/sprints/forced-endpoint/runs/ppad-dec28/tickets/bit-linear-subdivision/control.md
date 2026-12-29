# When the source path must account for every crossing

This note proves the structural test for the linear-width obstruction. It uses only [source-valid local maps](../../../../../../CONTROL.md) with a blue answer, no cycles, and paths of length one or two. It works for all four choices of an old map and an argument column. A second note counts how many printed positions obey the test.

## The test and its quantifiers

At fixed old width $m$, require the target to have zero as source, preserve the mutual graph up to directed edge subdivision and added isolates, and preserve colours at the embedded vertices. Both crossing counts must be functions of $m$ and the signed imbalance. Write $T$ for their **sum** at imbalance zero. We use only that this sum is fixed. The requirement that crossings form a matching can be dropped for the lower bound.

For an old graph consisting of a single blue edge from zero and isolates, all $T$ crossing edges must lie on the new source path. For an old graph with that same edge and at least one disjoint blue–red–blue path, the new source path has at most $`T-2`$ crossings. Each of the other paths needs both changes of colour, and these components remain disjoint from zero. In particular $`T\ge2`$ for a common target rule. All the inputs here have the same answer and the same signed imbalance. This tests the embedding of the graph. The answer is constant on the examples.

As a preliminary case, set all old successor outputs constant to the head of one blue edge and all predecessor outputs constant zero. **Every legal choice of all old names** gives the same single edge. Changing the names may change the representation of the new path. The argument below allows all those changes. To test how a printer places the names, it is essential that it must also work with *other* fixed truth tables in the same layout.

## Many independent name choices

Take $`r=2^k`$ with $`k\ge1`$. Reserve three positions $`q,t,b`$ including the physical first bit $q$. Use an aligned block $W$ of $r$ other positions, with indices $`ar,\ldots,ar+r-1`$ in zero-based order. Use $r$ separate positions $`Y_i`$ indexed by $`0\le i\lt r`$, disjoint from both $W$ and the three special positions. The remaining space must fit $`r/2`$ XOR bits and $`r/2-1`$ OR bits. Thus $`m\ge3r+2`$ suffices given the chosen disjoint positions. Take $W$ strictly internal so a dummy name is available on each side. Each old output has exactly two distinct names in the usual binary format and four truth bits. Fixed choices of unused arguments are allowed.

Choose once which map does the work on the auxiliary fields, $S$ or $P$, and which argument column carries the variable names. Let $`\pi`$ be **any** perfect matching of the $r$ positions $`Y_i`$. For each $i$ let $`A_i`$ independently range over all $k$-bit addresses in $W$. The low $k$ bits of the chosen name of record $`Y_i`$ are exactly $`A_i`$. Its other name is ignored. A fixed smaller or larger dummy can be used to keep the two names in increasing order. All positions of the variable address bits stay fixed as $`\pi`$ varies.

On the working map use simultaneous rules on the stored word as follows.

1. For each witness bit $`x_j`$ in $W$ output $`t\land x_j`$.
2. At $`Y_i`$ output $`x_{A_i}`$ using the chosen argument. This is a copy gate, including when the second column is chosen.
3. For each pair $`\{i,j\}`$ output $`Y_i\oplus Y_j`$ on its own bit. Compute the OR of these bits by any fixed binary tree with separate output positions. With just one pair use the XOR itself. Denote the final stored flag by $f$.

On these fields the other map copies the stored word. Unused fields are reset in both directions. On the three special positions, irrespective of the working map, use

```math
\begin{aligned}
 S_t&=t,& P_t&=t\land f,\\[0pt]
 S_q&=t\land\neg q,& P_q&=t\land b,\\[0pt]
 S_b&=\neg t\lor q,& P_b&=0.
\end{aligned}
```

All these are tables on at most two old coordinates. They read the indicated **input** fields, without evaluating any other output in the same step.

**Full incidence classification.** On a mutual pair the tag $t$ agrees because of $`S_t`$. The witness and every computation field agree because one map copies them. Therefore they must form a fixed assignment of the working rules. This reasoning applies to either choice of working map and also forces unused fields zero at both ends.

- For $`t=0`$ the witness is zero. Gate order then forces the entire computation to zero. On $`(q,b)`$ the successor is constant $01$ and predecessor constant $00$. There is exactly the edge $`00\to01`$, starting at the all-zero word. Also $`P(0)=0`$.
- For $`t=1`$ the witness is free, and for each witness gate order fixes precisely one computation. The predecessor tag permits the pair only if $`f=1`$. Then the two proposals on $`(q,b)`$ are $`(\neg q,q)`$ and $`(b,0)`$. Direct substitution gives $`00\to10\to01`$, with $11$ isolated. Different witnesses give disjoint paths. There are no other incidences.

Thus a second path exists exactly when some $`A_i\ne A_j`$ for a paired $`i,j`$. If the addresses differ, one can set their two witness positions to different bits. If every pair agrees, every witness gives a zero flag. This includes all malformed computation words in the exclusion argument. In particular there is no spare loop that can carry a correction.

The two-bit path rule is from [the unary refinement of the stretch example](../bit-no-detours/construction.md#5-exact-stretch-and-cost) at `7c369a26f6c1c6dd1ddfa7000a63e0a20b7c1e8a`. Here a tag and a fixed assignment test turn it into an address comparison. The choice of $`\pi`$ uses only other printed positions. These will be fixed before each comparison.

## Two directions of the path test

For the target maps denote the successor by $F$ and predecessor by $G$. At fixed target width a **record** contains all the names and truth bits for one output in one map. We will combine records from different descriptions only when the resulting printout comes from a legal input under the same printer.

Let a segment start at $u$ and take $l$ steps of a fixed map $f$. Validity with respect to $g$ means $`g(f(x))=x`$ at each departure. Its cost is the number of changes of the first bit. If two valid segments from $u$ use the same $f$ and return maps $`g_1,g_2`$, the shorter segment stays valid under **any recordwise mixture** of the two return maps. At each of its arrivals both return words are the same preceding vertex, so choosing the outputs coordinate by coordinate gives that same word. A return record can have arbitrarily complicated local data. Only whole records are selected.

Apply this with two descriptions on which all paired addresses agree. Each target has a source path carrying $T$ crossings. A valid forward segment from zero with $T$ crossings, or a valid backward segment **ending** at zero with $T$ crossings, is impossible on a mismatch. Reversing the latter gives the former. Every such forward segment belongs to the unique source path, by mutuality and the source convention.

- **Fixed successor.** Start both segments at zero with $`f=F`$. The shorter path still has $T$ crossings. Thus a mixture of predecessor records cannot realize a mismatch.
- **Fixed predecessor.** Suppose the two source paths have the same terminal $u$. Start at $u$ with $`f=G`$ and traverse backwards. The shorter segment still ends at zero and has $T$ crossings. Thus a mixture of successor records cannot realize a mismatch either. Consequently any family in which every two distinct agreeing examples admit such a mismatch mixture needs **different terminal words**, hence at most $`2^n`$ examples at target width $n$.

There is no assumption that a terminal must still be terminal after mixing. The surviving segment already accounts for all crossings. The proof has no dependence on $l$, even if the printer arranges a very long verification procedure along the subdivided path. There is also no requirement of a common terminal encoding in advance.

## Replay

[control.py](control.py) uses actual two-name truth tables. It checks all old words of 76 controls at widths 8 and 14 against independently generated full edge lists, in both maps and both argument columns. It verifies 104 isolated changes of address positions and 81,756 tests of the segment recombination with competing return functions, including unequal lengths.

[Segments.lean](Segments.lean) proves that a whole-record mixture respects common output words, that the shorter segment remains valid, that equal cost with any common end predicate survives, and that the common-start certificates are injective under the off-diagonal exclusion. On Lean 4.19.0, `records` uses `Quot.sound`. The other three printed lemmas use `propext`, `Classical.choice` and `Quot.sound`. The control construction, passage between segment tests and subdivisions, and accounting of the projection are by hand.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-subdivision
python3 -B "$dir/control.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Segments.lean")
```

The distinct-terminal step is a path-specific application of the fooling-set argument for equality. Compare [Roughgarden, Section 4.2, equality discussion and Corollary 4.7](https://arxiv.org/pdf/1509.06257#page=67). Here each certificate is a vertex of one target graph. Legal realizability of an off-diagonal mixture is proved by the placement argument, separately from this segment lemma.
