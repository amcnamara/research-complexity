# A periodic output and the joint read budget

Work in the [forced endpoint model](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. Count the inputs **named** across the two printed maps $F,G$, even if a table ignores a name. They have $M$ outputs each, of arity at most two. No input occurs more than three times, and at most four occur three times. Let $L$ be the number of mutual edges from the valid source $`v_0=0`$, with $`G(0)=0`$, $`F(0)\ne0`$ and $`G(F(0))=0`$. A loop has both incidences. Uniqueness of predecessors prevents this source path from intersecting any mutual cycle. This argument works with arbitrary other components, on both colour promises and off promise.

**Reduction.** Put

```math
D=1+M+\binom{M}{2},\qquad R=4M^2+3M,\qquad T=2M+R+4M^2 D.
```

If $`L\ge T`$, on the face defined below each direction has exactly two active outputs that depend on two active inputs. Each direction has at least one nonaffine active output. Both maps preserve the face. All four extra reads occur on the varying coordinates, every other varying coordinate has exactly two uses, and the inactive rows read none of these coordinates. This excludes, in particular, a split of three binary rows against one and the possibility of hiding an exit test in an inactive row.

The [earlier bounds](../bit-excess-uses/bounds.md) at `6d22ad506f4e84757f9cda9848aff9ffefbdb404` supply the scalar timing ideas. Here a phase in a linear representation allows many unrelated periods on the rest of the face. A bound on their least common multiple would be unjustified.

## Linear tests on a segment

Write $`w_0,\ldots,w_K`$ for a segment of the path, in either order, with advancing proposal $H$ and reverse proposal $J$. Suppose a state on the segment is decoded from a vector $x$ of $m$ bits and a phase $i$ modulo $P$, by a word $`C_i(x)`$ affine in $x$ over $`\mathbb F_2`$. The phase advances by one. Suppose also the state update on vectors is an affine map $`U_i`$ for each phase. We need this description only for the observed segment, and we need no inverse to the decoding. Then

```math
K \lt P\left(1+m+\binom m2\right).
```

Indeed, use $P$ blocks of features, each consisting of one, the bits and the pair products at distinct indices. Fill the current block and leave the others zero. Affine substitution and $`x_j^2=x_j`$ give a linear update to the next block. On each phase both residuals

```math
H(C_i(x))+C_{i+1}(U_i(x)),\qquad J(C_{i+1}(U_i(x)))+C_i(x)
```

are linear tests of these features, since every binary table is a polynomial of degree at most two. Summing over blocks tests the current phase. The residuals include all coordinates, even constant ones.

If the bound fails, some lifted point is in the linear span of its predecessors. Take the first such point. The predecessors span a nonzero space preserved by the update, since each generator advances into the space. Both tests vanish on all its generators, hence on the space. Start at the first lifted point and continue the specified affine updates indefinitely. They give valid feature vectors and the decoded trajectory consists entirely of mutual edges by the tests. In a finite graph some vertex repeats. Unique predecessors force the starting vertex onto that cycle, impossible on the source path.

## Counting the active rows

For $`0\le j\le M`$ let $`A_j`$ consist of coordinates varying on the closed interval $`[j,L-j]`$. These nested sets are nonempty by simplicity. For some $`j\lt M`$ two successive sets agree. Put $`A=A_j=A_{j+1}`$ and call its coordinates active. On the outer interval $`[j,L-j]`$, all words lie on a face with the other coordinates fixed. Each active output of each restricted map is nonconstant, as seen on the inner interval by looking at its preimages on the outer one.

Let $m$ be the number of active coordinates. Write $`b_F,b_G`$ for the counts of active rows **depending** on two active inputs after restriction. Other active rows copy or complement one active bit. If $w$ counts active names in inactive outputs, counting the $2m$ necessary active reads and all additional ones gives

```math
2m+b_F+b_G+w\le 2m+4 .
```

An affine direction on active outputs is impossible by the linear tests with $P=1$, embedding these $m$ coordinates by restoring the fixed ones. Thus each direction has a nonaffine row.

## One binary row suffices to define a short phase

Suppose one direction has just one active binary row. Advance in that direction from the corresponding end of the outer interval. Let $`y_t`$ denote the bit at that row at time $t$ in this orientation. Each of its inputs traces back along unary dependencies to the row itself, or to a cycle of copies and complements. At most $M-1$ unary steps suffice. A cycle gives a signal with period at most $2M$ after this delay. Feedback gives a copy or complement at a positive lag at most $M$ in the update of $y$. Absorb any complements in the table. We show that $y$ is periodic from $R$ with period at most $`4M^2`$, where equality is required only at times available on the segment.

* With no feedback, two cycle inputs give a period dividing the product of their periods after time $M$.
* With one feedback input, write $`y_{t+p}=f_t(y_t)`$ for $`t\ge M`$, where $`1\le p\le M`$ and the unary functions repeat with a period $`Q\le2M`$. Compose $Q$ successive updates at stride $p$. The same unary Boolean function acts on each block of length $`B=pQ`$ starting at $`t,t+B,t+2B`$. Its third iterate equals its first. Hence $`y_{t+B}=y_{t+3B}`$ and $2B$ is a period from $M+B$.
* With two feedback inputs, $`y_t=f(y_{t-p},y_{t-q})`$ for $`t\ge M`$ and $`1\le p,q\le M`$. The table has odd weight, hence is an AND or OR of literals. With a positive literal, the output is always bounded above or always bounded below by the corresponding delayed bit. Along each residue of that lag the sequence changes at most once from the first update. Among $M+1$ consecutive disjoint blocks of length $M$ starting at $M$, some block has no change relative to this lag. The recurrence propagates agreement thereafter, giving a period by $`M^2+2M`$. With two negative literals, complement the sequence if needed to obtain NOR. A one forces zeros after each lag and hence a one after their sum. From $2M$ onward a zero has a preceding one at a lag, whose repeat after the sum forces the zero to repeat too. The period is at most $2M$.

Now omit the first $R$ steps. Use the active coordinates as vector, restoring the inactive ones as constants in the decoding. Replace just the binary output of the update by its next prescribed value according to phase, extending the observed period around the clock. This is an affine update at each phase. The linear tests check the actual binary table too, so no validity assumption on a continuation is needed. At least $`4M^2 D`$ edges remain, contradicting the bound on the segment.

Thus $`b_F,b_G\ge2`$. Equality in the read count forces the asserted saturation and $w=0$. Inactive outputs are constant at the prescribed values on the whole face. Following $G$ back and $F$ forward puts the entire path on the face, so those prescribed values are zero.

## Cost and scope

There are $2M$ rows, at most $2M+4$ names and at most $8M$ truth bits. With two arity bits per row, $`\lceil\log_2 M\rceil`$ bits per zero-based name and $`O(\log M)`$ framing, the explicit length is $`O(M\log(M+1))`$ and at least linear. A path bound polynomial in $M$ is polynomial in the printed length. The lifted states are a proof device with no extra rows in the instance. There is no randomness or error. This is a restriction on lengths only.
