# Compatible singleton views of a triple

We build one ordinary membership oracle. Its auxiliary bits let a deterministic verifier select one word from **every** circuit with exactly three accepting words. The bits can behave differently on a singleton. To rule out repairing this freedom using boundedly many passing tags, two facts will matter.

1. Each raw triple can be compared with three legal singletons. The marginal distribution of each singleton depends only on its own marked address. There is no leakage of its two companions through that marginal.
2. [A packing argument](packing.md) bounds the set of companions that can change a short list of passing tags when moving from a fixed singleton to a compatible extension.

This file proves the first fact. The setting permits nested uses of the same oracle, including inside the circuits whose words the auxiliary bits select.

## What the oracle must encode

Reserve all $0z$ for raw data. Use disjoint blocks of addresses beginning with one. A block is specified by a $d$-bit code $c$, for $`d\ge1`$. Its cells are indexed by candidate words $w$ of at most $d$ bits in a fixed canonical padding. For example, use the first $d$ bits after the leading one for $c$, then a $2d+1$ bit field consisting of unary length, delimiter, word and zero fill, and pad the entire address with zeroes to length $`(d+2)^2`$. The length identifies $d$. All addresses outside the two formats have fixed value zero.

Let $c$ encode a deterministic oracle verifier, its public input, a word length and a unary clock at most $d$, by self-delimiting fields. A computation runs for at most that many steps and must write every bit of a query. Let $W(c)$ be its accepted words of the specified length, empty for a malformed code. Each such acceptance depends only on addresses of length at most $d$. Consequently $W(c)$ is settled before setting any bit of its block. For a fixed polynomial time verifier on a given input the padded addresses have polynomial length and are computable in polynomial time. Bits for wrong word lengths must be zero.

Write $P(c)$ for the set of cells set to one in the block. The complete legality rule for its choices is

```math
P(c)\subseteq W(c),\qquad
\lvert W(c)\rvert\le3\ \Longrightarrow\ \lvert P(c)\rvert\le1,\qquad
\lvert W(c)\rvert=3\ \Longrightarrow\ \lvert P(c)\rvert=1 .
```

In particular there is **no upper bound other than inclusion** above three. A legal finite prefix through complete lengths extends by setting raw bits arbitrarily and filling the blocks in increasing length order. The construction can determine whole finite sets by unbounded finite reasoning. A machine sees individual membership answers only.

On any completed legal oracle the three-word rule is immediate. Check the word and ask for its pick bit $e$. For an accepted word of original sign $s$ retain one distinguished tag. Add $`|e-s|`$ copies of sign equal to the sign of $e-s$, with none for zero. The net is $e$ and at most three tags pass. This applies to the complete signed list of genuine pairs, with their original labels, and uses a constant tag alphabet including on dense inputs. It is a deterministic test with one extra oracle call after word verification.

## Comparing legal prefixes

Fix an earlier prefix and choose $`n\ge2`$ beyond it. Complete legally through length $n$. Consider new lengths through a clock bound $`H\ge n+1`$ polynomial in $n$. The active row is the set of $`N=2^n`$ raw addresses $0z$ with $`\lvert z\rvert=n`$. Identify a row with the subset of indices carrying ones. Set all other fresh raw bits to zero in every comparison. A world is a legal prefix through $H$. Use grades given by the successive ranges

```math
(n,n^2],\quad (n^2,n^4],\quad \ldots,\quad
(n^{2^{h-1}},n^{2^h}],
```

cut off at $H$. A constant $h$ suffices for all large $n$ at a fixed polynomial clock. Every new coded block depends only on earlier grades or the frozen prefix, since its clock is smaller than the square root of its address length. The raw row is treated first. Later computations referring to frozen blocks cannot see the row through them.

Fix one empty-row world $E$. In each fresh block with a nonempty accepted set select just its lexicographically first member, even when there are many. In any world $B$ call the first up to four members of $`W_B(c)`$ its leaders, denoted $`L_B(c)`$. Four are enough since keeping four members active leaves no small-cardinality obligation.

We associate a finite set of raw indices $`D_B(a)`$ to every address $a$. A set disjoint from it will be allowed to change the row while keeping the answer at $a$ fixed. At an active raw address take its own index, and at any other fixed address take the empty set. Define the following sets in grade order.

* $`V_B(c,w)`$ is the union of $`D_B`$ over the actual queries made when checking $w$ in $B$. For a word rejected by syntax use the empty set. If those answers persist, the whole verification replays, including any rejection.
* For $E$ use $`G_E(c)=\bigcup_{w\in L_E(c)}V_E(c,w)`$ and $`D_E(c,w)=G_E(c)\cup V_E(c,w)`$.
* For any comparison world $B$ use

```math
\begin{aligned}
G_B(c)&=G_E(c)\ \cup\!
   \bigcup_{w\in L_B(c)}\bigl(V_B(c,w)\cup V_E(c,w)\bigr),\\[0pt]
D_B(c,w)&=G_B(c)\cup V_B(c,w)\cup V_E(c,w).
\end{aligned}
```

The extra empty-row checks distinguish a newly activated word from one already present at the empty row. Each set $`D_B`$ or $`D_E`$ has cardinality at most $`F=(1+15H)^h`$. At a grade the union involves at most four empty-row leader paths, eight paths for the comparison leaders and two for the queried word, each with at most $H$ queries. This is a bound on the number of dependencies. It does not assert that the leaders can be found efficiently.

Call $T$ **compatible** over $B$ for an addition $S$ of new raw marks if it has that enlarged row and agrees on all addresses $a$ with $`D_B(a)\cap S=\varnothing`$. Use $`D_E`$ for comparisons over $E$. Compatibility is directed. It implies that every old verification whose $`V_B`$ misses $S$ has the same outcome, by deterministic path replay.

**Extension lemma.** There is a compatible world for every addition. Work upwards, assuming all required lower answers agree. If $`G_B(c)`$ meets $S$, nothing is prescribed in that block. Otherwise all old leaders remain active. All individually protected addresses have unchanged active status. If there were at least four old words, the four surviving leaders allow arbitrary consistent picks on protected active cells. If there were at most three, all old words survive and their picks can be kept. For a new total of exactly three and no old pick, there is a new active word available to select, since an old triple already had a pick. Such a word is unprotected, as its activity changed. Other cases allow simply keeping the old picks. This proves the induction, and works identically from $E$. The small-set step is formalized as `JointBlocks.extend` in [Blocks.lean](Blocks.lean).

## Coupling lemma

For each index $i$ there is a distribution $`\mu_i`$ on compatible singleton extensions of $E$ marking $i$. For **every** three-element set $A$ we can draw worlds $`B_i`$ for $`i\in A`$ and a legal world $T$ on row $A$ such that

* $`B_i`$ has marginal law $`\mu_i`$, independent of which other two indices are present,
* $T$ is compatible over **each** $`B_i`$ for addition $`A\setminus\{i\}`$.

The $`B_i`$ need not be independent of one another. Only their individual marginals are fixed. The statement imposes no requirement on how $T$ and another triple world are coupled.

### The singleton law

Draw one singleton $`B_i`$ grade by grade, using independent randomness for its new blocks conditional on its lower grades. Once $`W_{B_i}(c)`$ is known, choose as follows.

* If $`i\notin G_E(c)`$ and $`W_E(c)`$ is nonempty, use the same single pick as $E$.
* Otherwise, if the singleton block has at most three active words, put each word in its own one of three slots, padding with blanks. Choose a uniform slot and pick its word if occupied. With more than three active words pick nothing.

This law is supported on compatible extensions of $E$. In the first case the first old word still passes by the induction on lower grades. In the second case, either there is no prescribed cell or all individually protected cells are still inactive. This also proves legality, since a three-word block without an inherited pick has no blank slot.

### Simultaneous construction

Fix $A$ of size three. Induct on grades. Condition on the lower histories of all four worlds. For each new block write $`W_i=W_{B_i}(c)`$ and $`W_*=W_T(c)`$. They are already determined. Call $`i\in A`$ protected for this block when

```math
G_{B_i}(c)\cap(A\setminus\{i\})=\varnothing .
```

Only protected indices can require agreement at any cell of this block. For each of them every leader in $`W_i`$ remains active in $`W_*`$, by replay of its lower-grade verification. Also, at **every** cell with $`D_{B_i}(c,w)`$ disjoint from the two companions, the activity of $w$ agrees between $`B_i`$ and $T$. These statements about activity use only earlier grades, before any pick at this block is drawn.

If there is no protected index, use any legal choice in $T$. If there is just one, use the extension lemma's block rule from that singleton. Singleton choices in both cases can be drawn independently with their prescribed laws.

Suppose there are at least two protected indices. Then $`A\cap G_E(c)=\varnothing`$, since a mark in that intersection would leave at most that mark protected. When the empty block has an active word $u$ chosen first in $E$, all three singletons use $u$. Use $`\{u\}\cap W_*`$ in $T$. At protected cells this agrees since their activity agrees. If $`\lvert W_*\rvert\le3`$, every protected singleton has at most three active words, since otherwise four leaders would have survived. Hence all its words including $u$ survived and the pick is legal. For a larger $`W_*`$ the choice is legal even if $u$ ceased to pass.

It remains to handle $`W_E(c)=\varnothing`$. If a word $w$ is active in $`W_i`$ then $`i\in V_E(c,w)`$, since otherwise it would replay the empty-row rejection. In particular, if that word's addressed cell is protected against the other two additions, $`V_E(c,w)`$ contains neither companion, so $w$ cannot be active in another singleton. This is the role of including empty-row traces.

* If $`\lvert W_*\rvert\ge4`$, sample the singleton picks with their specified laws and copy the individually protected answers into $T$. They are consistent. Any required one is active in $T$, and a second singleton protecting that same cell would also have to see it active, just excluded. Fill the rest with zeroes.
* If $`\lvert W_*\rvert\le3`$, all protected lists have at most three words. Each of their words is a leader and has its **entire** cell protected by the definition of $`G_{B_i}`$. Thus these lists are disjoint subsets of $`W_*`$. Put their union into three slots, filling the rest with blanks. Draw one uniform slot. For each protected singleton use its word if chosen, otherwise no pick. Each of its words has precisely probability $1/3$, and the remaining probability gives no pick, just as in $`\mu_i`$. In $T$ keep the choice on the union and extend to $`W_*`$. If the draw was blank and $`W_*`$ is a triple, at least one word outside the union is available. Such a word cannot be individually protected by any singleton, since then its activity would agree. Draw the unprotected singleton choices separately.

Use independent draws across blocks conditional on the joint lower histories. Every singleton has its prescribed conditional law, depending only on its own lower grades and $E$. Iterating proves the marginal assertion, including for adaptive computations that consult many blocks. This is a coupling for the proof, with no randomness provided to the verifier.

The [Lean file](Blocks.lean) proves slot existence and the exact one-of-three frequency for every word, including when there are blanks. The grade construction and preservation of marginals are written arguments here.
