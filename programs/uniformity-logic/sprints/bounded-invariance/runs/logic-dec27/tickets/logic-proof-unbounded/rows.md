# A bounded number of colors for an entire row

## A lemma on words with extra pair data

Fix a finite alphabet $A$, a finite set $B$ and a family $`\mathcal H`$ of finite words over $A$ with an additional map
```math
 d:[m]\times[m]\longrightarrow B
```
on ordered positions of a word of length $m$. This includes equal positions. Assume the family is closed under keeping any subsequence with its induced pair data. Write $L$ for the words occurring after forgetting $d$.

**Lemma.** The language $L$ is regular. Moreover, some finite $t$ works for **every** $`w\in L`$ as follows. There is a member $`(w,d)\in\mathcal H`$ in which
```math
 d(i,j)=T\big(a(i),a(j),\mathop{\mathrm{cmp}}(i,j)\big),
 \qquad a:[|w|]\longrightarrow[t] .
```
Here the comparison is less, equal or greater. The coloring $a$ and the finite table $T$ may depend on the word. The lemma asserts existence of **some** expansion of each word. An arbitrary original map can need arbitrarily many colors. No presentation of $`\mathcal H`$ or procedure for extracting $t$ from it is assumed.

### Step 1. A bounded number of fixed positions

The unadorned language $L$ is closed under subsequences. By Higman's lemma its complement is generated upwards by finitely many forbidden subsequences $`b_1,\ldots,b_r`$. This uses the word alphabet alone. There is no well-quasi-order assumption on the pair data.

For completeness, if a bad sequence of words with no earlier word embedded in a later one existed, choose it successively with each word as short as possible subject to admitting a bad continuation. No word is empty. Take an infinite subsequence with the same final letter. Keep the prefix before the first such word, then use just those selected words with their final letter removed. Any earlier prefix word embedding into one of these shortened words would embed into the original one. Any embedding between two shortened words would extend by the common letter. The new sequence is bad, contradicting the choice at the first shortened word. Thus there is no bad sequence. In particular the distinct minimal forbidden words are finite in number, and every forbidden word contains a minimal one by descent.

The empty language is immediate. Otherwise on a word in $L$ track for each $`b_j`$ the length of its longest prefix seen as a subsequence. Start at zero and increment when the next required letter is read. Greedy matching is correct since a new letter can extend the longest prefix by at most one, and any extension of that length must use that letter at the end. Avoid completing any forbidden word. This finite test proves regularity.

Call a position fixed if reading it changes the vector of prefix lengths. There are at most
```math
 M=\sum_{j=1}^r |b_j|
```
such positions. Between fixed positions, also before the first and after the last, every letter used in the gap leaves the vector unchanged. **Each gap can be replaced by any word on the letters appearing in that gap**, with all the replacements made at once. The run has exactly the same states at the fixed positions and at the end. We will use this even when there are no fixed positions.

### Step 2. Repetition and restriction

Fix $`w\in L`$. Keep its fixed positions. In each nonempty gap list its distinct letters once in a fixed alphabet order. Replace the gap by $N$ repetitions of that list. Use the same $N$ for all gaps. The enlarged word belongs to $L$, so choose any expansion of it from $`\mathcal H`$.

A location in the enlarged word is either fixed or specified by gap, repetition index and letter. Think of one index $i$ as selecting **one list in every gap at once**. Give each index the finite record of all pair values using only that index and fixed locations. Give each pair of indices $`i\lt j`$ the record of all pair values using both of them in either order. The records use gap numbers, letters, fixed-position numbers and ranks among the indices, never the actual indices. Their color sets are bounded in terms of $M$, $A$ and $B$, independently of $N$ and the original gap lengths.

Choose $N$ large enough for finite Ramsey on pairs and the pigeonhole principle on individual indices. We get a subset of at least $`|w|`$ indices on which all individual records agree and all two-index records agree. Take the nonfixed positions of $w$ in order and give each a **different** index in increasing order from this subset, even across different gaps. In its gap take the copy of its letter at this index. Together with the fixed positions this is an increasing embedding of $w$. Restrict the expansion to this embedding. By the family hypothesis the resulting pair data belong to an expansion of $w$ in $`\mathcal H`$.

Use a separate color for each fixed position and a color for each pair of gap and letter. Two distinct nonfixed positions always use different indices, with their ranks determined by position order, so their pair value is in the common two-index record. A single index suffices for the diagonal or a pair involving a fixed position. Fixed-fixed pairs are determined by their colors. Thus
```math
 t=\max(1,M+(M+1)|A|)
```
suffices. The empty word and the case of no nonfixed positions require no Ramsey selection.

### Preserving one specified incidence

One may require up to two positions to remain marked with given distinct marker names in a prescribed order. A repeated position can use a single mark. The family then need only be closed under subsequences **retaining** the marks. Include the marks in the alphabet and formally close the decorated family under all induced subsequences, including ones that omit marks. In this closure the words still carrying every mark have exactly their original admissible expansions. Indeed each mark occurred once in the longer word and had to survive. Apply the lemma in the closure and then use it on words with all marks. Finitely many choices of marked family admit one common bound by taking the maximum.

## The graph row

Fix one [genuine table rule](finite.md#letters-and-tables). In every finite realization at every length consider every ordinary point $x$. Use its word over $`\Sigma`$ and give each ordered position pair $i,j$ the vector of bits from $x$ to the points named by cells at these positions, indexed by the two signs and two letters. Choose zero at every undefined name. This is a fixed finite pair alphabet. A member is one row of one actual point, with all its bits together.

Upon keeping any nonempty subsequence of positions, keep **the whole graph**. Every remaining name denotes exactly its former point. The restricted word and the induced pair vector are still the row of an ordinary point in a realization at the smaller length. One may include the empty restriction. This proves the family hypothesis, including when an exceptional point loses all of its names. It follows that

1. the language of all ordinary words over all realizations of this rule is regular, with length zero ignored, and
2. each such word has a realization in which its **one** row is described by a bounded number of position colors and a table as above.

For a prescribed bit to an exceptional point, choose one cell naming it. Mark the one or two positions of that cell, fixing the order, signs, letters and bit in the definition of the family. Such a family is hereditary when the marks are retained. There are only finitely many such specifications. Hence the bound holds also for any one possible prescription at any positions. All aliases still receive the same bit since the compressed row is an actual row in a graph realizing the same rule. No claim about simultaneously compressing all rows in one original graph is needed.

The [all-length test](certificate.md) will use different realizations to certify different requests. It must therefore keep their words together in a common support set and prove that they can be assembled.

## Formal check

[Colors.lean](Colors.lean) proves `Colors.rowBound` for arbitrary hereditary pair data, assuming the two standard combinatorial statements `wqo` on the letter alphabet and `selection` on the finite record colors. Here `wqo` says every infinite sequence of words has an earlier subsequence of a later word. `selection` is simultaneous finite Ramsey for singleton and ordered-pair records. The proof derives a finite forbidden basis, the greedy automaton and its decreasing rank on changes, the inflation with increasing embeddings, and an expansion factoring through position colors and order. It uses a nonempty letter alphabet with decidable equality, as in the application.

For convenience the Lean proof repeats the whole original gap, selecting one fixed occurrence of each letter per repetition. It assigns the fixed positions separate blocks and can use the slightly larger palette $`(2M+1)|A|`$. The increasing indices can be assigned even to fixed positions, whose site then ignores its index. This permits a common diagonal record and an increasing-pair record storing both directions. The finite-alphabet instantiations, marked-family argument and transfer to graph tables above are by hand.
