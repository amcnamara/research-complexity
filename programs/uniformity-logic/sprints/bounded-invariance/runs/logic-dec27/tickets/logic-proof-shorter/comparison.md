# Why the offset ceases to encode a word

Use $Q$ for the [assigned exact-size decision](ramsey.md#exact-size), with the ceiling of the square root of the bit length as count. All comparisons to `logic-proof-prescribed` here are to `eaa4402520b36eeb742822d662dc4bb589f2e7fb`. Let $`\mathrm{NE}`$ mean nondeterministic time $`2^{O(h+1)}`$ on $h$ input bits. Use all binary words of each length, including leading zeros.

## First separate existence from comparison

Consider assertions about **every** fixed language in $`\mathrm{NE}`$.

* $`X_2`$ asks for a deterministic decision on $`1^h`$ whether the language has a word of length $h$, in time $`2^{O((h+1)^2)}`$.
* $`M_2`$ asks for the first such word in lexicographic order, or an absence flag, in the same deterministic time. The algorithm and constant can depend on the language.

Clearly $`M_2`$ implies $`X_2`$. Also $`M_2`$ is equivalent to deterministic time $`2^{O((h+1)^2)}`$ for every $`\mathrm{NE}`$ language that forms a final interval at each length. From the first word one can decide membership in such an interval. In the opposite direction, for any $`L\in\mathrm{NE}`$ the language
```math
 \{x:\exists y\in L,\quad |y|=|x|,\quad y\le_{\rm lex}x\}
```
is such an interval language in $`\mathrm{NE}`$, by guessing $y$. Test the last word for absence and binary-search for the first yes in the nonempty case. There are at most $h+1$ calls and $`O((h+1)^2)`$ bits to write for them, within the stated clock. This uses the [earlier first-word argument](../logic-proof-prescribed/classes.md#one-sentence-suffices) with a different budget.

**Even $`X_2`$ suffices for $Q$.** This conditional proof explains the resource requirement before using the unconditional algorithm. Write $`k=\lceil\sqrt{\lceil\log_2(n+1)\rceil}\rceil`$. The answer when $`n\ge H_\theta(k)`$ is the [large-size bit](projections.md#building-the-witnessing-graph) $`U_\theta(k)`$. It concerns the existence of a graph at a single explicit size. It does not ask which graph is first.

Use **one** language in $`\mathrm{NE}`$, encoding the syntax and $k$ entirely in the word length. Fix an ordinary binary syntax in which the number $q$ of quantified occurrences, rounded up to one, is at most the code length plus one. Let $z$ have binary writing one followed by the code of $`\theta`$. Use
```math
 h=2^z(2k+1).
```
Reject at length zero, for a malformed index or syntax, or for $k=0$. Recover $z$ as the two-adic valuation of the length and $k$ from the odd part. Ignore the data bits and accept just if $`W_\theta(H_\theta(k),k)`$. The envelope bound $`H_\theta(k)\le 2^{(10q+6)k}`$ and $`q\le 2^z`$ on valid lengths give a **uniform** exponent linear in $h$. Guess the edge table on unordered distinct pairs. On that same table try each singleton and tabulate every subformula for assignments of the two variable names, scanning for witnesses at quantifiers. Even sequential lookup, counting and arithmetic cost a joint polynomial in the syntax size and carrier. This is one nondeterministic exponential clock with a common constant.

Given the sentence and unary size, handle $`n\lt H_\theta(k)`$ directly at the specified size, a finite range per sentence. Otherwise form $h$ and write the unary input for the single decider from $`X_2`$. With $z$ fixed, $`h=O_\theta(k+1)`$. Since $`(k-1)^2\le\log_2 n`$, the resulting time $`2^{O_\theta((k+1)^2)}`$ including all padding is polynomial in $n+1$. No selection among infinitely many deciders or effective exponent is used. In fact the [unconditional argument](ramsey.md) computes this special $U$ directly, with a linear exponent in $k$ per sentence.

## The block itself

The [earlier graph comparison](../logic-proof-prescribed/price.md#statement) for $a$ input bits uses fixed $`c\ge3`$, $`d\ge5`$ and
```math
 r=2c+1,\qquad K=d+ra,\qquad N=3\cdot 2^{K-2}-1 .
```
It asks at $`N+\mathrm{val}(x)`$, with $`|x|=a\ge1`$. The old requirement is $K$ at these sizes. If the same requirement is wanted under the new rule, the **first** allowed size is $`2^{(K-1)^2}`$. The entire original price interval ends before $`2^K`$. Any new assignment of offsets inside the block for $K$ has the **same answer throughout** for large enough $K$, by the size envelope for this fixed sentence. This obstruction holds even if one can afford to write a unary graph query of length $`2^{O((a+1)^2)}`$.

Here is a direct adverse example for the particular [selector and grid tests](../logic-proof-prescribed/history.md#a-grid-in-each-replica). It does not rely on the complexity of the machine or on completeness of the previous reduction.

1. Build both ordered families of prefixes in full, with $ra$ selectors, the specified columns, private markers, roles, attachments and discounts. Use the prescribed cycles but choose **every input bit zero**, so no charge points are required. The resulting size without padding is $N$. Give every tiled role the same ordinary nondelimiter tile, for instance a headless triple of blanks. Use all required copy edges, with **no** horizontal or vertical edges from the source role.
2. Every selector except the last passes. Both orders of prefix tests, including requirements at neighboring markers, hold on the complete families. The bit updates on grid edges and the tests on delimiter vertices are vacuous. Only the last selector demands the top neighbors and checks the boundary rows. Its test fails already at a source with nonfinal position. The fixed bonus and passing selectors give exactly $`K-1`$ true starts. The other points give at least as many false starts. The reserved padding code allows any additional points without changing these true starts.
3. At each original offset, $`K-1\ge\lceil\sqrt K\rceil`$ because $`K\ge12`$. Thus this graph qualifies under the new count at **every original query**, even with an empty machine language. It fails the intended logarithmic test.
4. For the new block of count $K$ use **one more cycle** in this same defective construction. There are now $`K+r-1\ge K`$ true starts. The unpadded size is strictly less than $`2^{K+r}\le2^{2K}\le2^{(K-1)^2}`$. Pad to any size in that block. The unwanted witness already fits **before** its first legal size.

[The direct controls](offsets.py) erase all 224 horizontal and vertical edges in each of the earlier one-cycle fixtures at 49,151 and 49,152 vertices and replace the top tile codes by blank triples. Re-evaluation from the labelled edge tables leaves only selector index six failing and 15 true starts in each graph. The new requirement is four and the old one is 16. The arithmetic checks also cover 450 windows and the neighboring sizes at 240 late blocks.

## Which implication is missing?

The established chain is
```math
 M_2\quad\Longrightarrow\quad X_2\quad\Longrightarrow\quad Q,
 \qquad Q\ \text{holds unconditionally}.
```
At the new count even the **sequence of blocks** at a fixed sentence eventually gives no input information. For example a lengthwise final interval first accepting at $`10^{a-1}`$ has both signs at every length. A direct same-block reduction cannot realize it. More generally each fixed graph slice is finite or cofinite. For a finite list of fixed slices all their replies can be hardwired by thresholds and finite exceptions. A deterministic reduction using only that list, paying for each unary query, can replace all calls by these comparisons with at most polynomial overhead. The number of calls, all data bits and any dependence on the original input are still charged. This shows no hardness for varying descriptions and excludes no algorithm that computes the answer by other means.

Since $Q$ is proved, an ordinary implication from $Q$ to $`M_2`$ would constitute an unconditional first-word algorithm for general $`\mathrm{NE}`$ languages. Neither that algorithm nor an ordinary separation is obtained here. [The oracle comparison](oracles.md) gives a precise failure of a relativizing converse, even granting mere existence for **all** those languages. The obstruction is stronger than a shortage of space for one particular tableau.
