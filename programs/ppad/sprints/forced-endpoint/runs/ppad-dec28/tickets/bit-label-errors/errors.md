# Relative error for overlapping unary endpoint labels

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md).** For each fixed pair of positive locality bounds $a,b$, a polynomial-width deterministic ordered scan makes at least a fixed fraction of the number of answers in total errors. The fraction may depend on the bounds. The conclusion holds with arbitrary polynomial zero padding and arbitrary instance-dependent choices of order and relabelling.

Use the [overlapping family](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md) and [padding conventions](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md). Let $m$ be the original word length, $h$ the number of extra zeros, and $H$ one permutation of the full enlarged cube, fixing zero and colour. Each coordinate reads at most $a$ named inputs forward and $b$ backward, with arbitrary truth tables and unrestricted input occurrence. Write $F$ for the **encoded nonzero endpoint set** and $G$ for the set accepted by a deterministic scan of width $w$ in any order of all $`m+h`$ coordinates. Count on the entire enlarged cube

```math
f_+=|G\setminus F|,\qquad f_-=|F\setminus G|.
```

**Quantitative result.** Put $`k=ab`$ and $`\epsilon_{a,b}=2^{-(8k+8)}`$. If $`f_++f_-\le\epsilon_{a,b}|F|`$, then at all sufficiently large original dimensions in the family

```math
w\ge 2^{\Omega_{a,b}(m^{1/(512ab)})}
```

for the polynomial-time printable construction. The [existence construction](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md) gives $`w\ge 2^{\Omega_{a,b}(m)}`$. These width estimates are independent of $h$, including for any finite number of extra bits. Polynomial padding makes them superpolynomial in the enlarged fixed-slot description length as well. The input tables and order can be free advice for the lower bound.

The denominator here is $`|F|`$, as in uniform **strong approximation** in [de Colnet and Mengel, IJCAI 2020, Definition 2](https://ijcai.org/proceedings/2020/0254.pdf#page=4). Under uniform sampling of the entire cube, rejecting everything has a very small error probability. It has relative error one here.

## Setup and the stronger tradeoff

Here $`N=2^n`$ counts label assignments on one shore. The graph has two shores of size $n$, degree two or three and $`5n/2\le M\le 3n`$ edges. There is one bit per edge and one colour bit, $`m=M+1`$. Use the two layers

```math
A(u)_{ij}=r_i\oplus u_i,\qquad B(v)_{ij}=r_i\oplus v_j,\qquad r_i=[i=1].
```

Here $`(i,j)`$ ranges over edges. The [unary proposal calculation](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md#the-unary-pair) gives these sets, with blue colour, as the fixed sets of the two compositions. The graph is connected. The two common words are the constant label assignments in offset coordinates. The source is $`A(r)=0`$ and is left-only. Encode either layer by adjoining colour zero and the $h$ zero helpers and applying $H$. Denote the resulting injections by $`L_A,L_B`$. Let $`F_A,F_B`$ be the exclusive parts of their images, deleting the encoded source. Thus $`F=F_A\sqcup F_B`$ has size $`2N-5`$. This description includes all disconnected components.

Write $`f_-^D=|F_D\setminus G|`$ for $`D\in\{A,B\}`$, and $`g=2^{-4k}`$. We prove the width bounds whenever **both** shores satisfy

```math
f_-^D+\sqrt{f_+|G|}\le gN/4 . \qquad (1)
```

Indeed, total error at most $`g^2|F|/256`$ gives $`|G|\le 3N`$, $`f_-^D\le 2g^2N/256`$ and $`\sqrt{f_+|G|}\le\sqrt{6}\,gN/16`$, implying (1). In particular if there are no false positives, avoiding the width bound requires missing more than $`gN/4`$ true words on at least one shore.

## The difficulty with rare pins

For exact recognition, one can pin labels to zero until every splice across a cut satisfies the required layer equations. With error, an approximating scan might reject **the entire pinned slice** once sufficiently many labels are fixed. No estimate obtained by dividing the error budget by the size of that slice suffices.

Instead, use witness patterns on the few labels read by each failed equation. Even if the number of pins grows, the relevant part of any one witness has bounded size. Two accepted words matching the patterns can be crossed. Keeping the complementary word controls collisions among the resulting false positives. An exponential moment then accounts for the scan's ability to choose different patterns to miss in different states.

## 1. Packing at one cut

Fix a prefix cut, writing the two sides as $I,J$. A splice $`[x,y]`$ takes $I$ from $x$ and $J$ from $y$. Accepted words form a disjoint union of at most $w$ rectangles. For each reached state take the prefixes reaching it times the suffixes it accepts. The argument uses only this disjoint rectangle property at each cut.

Work first on shore $A$. The checks for being in its full image are as follows. Decode by the **whole** inverse $`H^{-1}`$. Require colour and every helper bit to be zero. For every left vertex compare each pair of incident edge bits after removing the offsets. These checks characterize the layer, including its internal words and source. No answer test or promise about the spliced word is imposed. For shore $B$ compare edges at right vertices.

On a splice of two $`L_A`$ words, a check depends on a set $T$ of at most $`s=2k`$ old left labels in total. Each of at most two inverse rows uses at most $b$ new bits, each of which reads at most $a$ old labels on its fixed side of the cut. Include all these labels in $T$. The number of helper checks is immaterial. Every check passes on a diagonal pair.

Fix a set $P$ of fewer than $`n/4`$ left labels pinned to zero. A check is active if some pair of labellings respecting these pins gives a failing splice. Consider a packing of $t$ active checks whose **free** supports $`T\setminus P`$ are pairwise disjoint. We will show

```math
t\le s+4g^{-1}\ln(w+1). \qquad (2)
```

### Two patterns per check

Use two edges meeting at a right vertex and having distinct unpinned left endpoints. Such edges exist since more than $n$ edges leave the unpinned left vertices. Give those two labels different values, choosing the first so its raw bit is one. Let $Q$ consist of all labels used by the two inverse edge rows through the forward rows, of size at most $s$. It includes both endpoint labels by recovery on arbitrary diagonal assignments. Complete the choice to a pattern $`\gamma`$ on $Q$, zero on $`Q\cap P`$. For any two labellings matching $`\gamma`$, both diagonal words and their splice decode with these two specified edge values. This excludes the right layer and zero. In particular both diagonals belong to $`F_A`$.

Discard the at most $s$ packing members whose free supports meet $Q$. For each of the remaining $`r\ge t-s`$ checks indexed by $i$, put

```math
S_i=T_i\setminus P,\qquad
C_i(u)=[u|_Q=\gamma,\ u|_{P\cap T_i}=0].
```

The $`S_i`$ are pairwise disjoint and avoid $`P\cup Q`$. Choose a failing pair for check $i$ respecting all pins. Restrict its two labellings to $`S_i`$, calling the resulting patterns $`p_i^0,p_i^1`$ in prefix and suffix order. They are distinct since otherwise a diagonal could fail. Say a labelling matches pattern $z$ for $i$ if $`C_i(u)=1`$ and $`u|_{S_i}=p_i^z`$.

For **any** two labellings matching patterns 0 and 1 respectively, their encoded splice fails check $i$ and is outside $F$. They need not respect any of the pins outside $`Q\cup T_i`$. This is the reason the witness is frequent. For uniform $u$, either prescribed match has probability

```math
2^{-|Q\cup T_i|}\ge 2^{-2s}=g . \qquad (3)
```

### Upper bound from counting errors

Fix a surviving check $i$ and one accepting rectangle $R$. Let $`m_0,m_1`$ count labellings matching the respective patterns whose encodings lie in $R$. Both splices of a pair of such words are in $R$. The first splice is a false positive and the second records all complementary bits. The ordered pair of splices recovers both original words, hence both labellings. Thus

```math
m_0m_1\le |R\setminus F|\,|R| .
```

For this check and rectangle designate the less frequent pattern, breaking ties arbitrarily. Summing its count over rectangles and using Cauchy–Schwarz bounds the result by $`\sqrt{f_+|G|}`$. The disjointness is essential to this accounting.

Give rejected words one extra state $`\bot`$ and designate either pattern there for each check. A rejected match is a false negative on shore $A$ by the two-edge condition. For a uniform labelling $u$ let $`Z(u)`$ be the rectangle of its encoded diagonal or $`\bot`$ if rejected. For a **fixed** state $z$, let $`X_{iz}(u)`$ indicate a match to its designated pattern for check $i$, including $`C_i`$. We have proved

```math
\mathbb E X_{i,Z(u)}(u)\le (f_-^A+\sqrt{f_+|G|})/N\le g/4. \qquad (4)
```

### Lower bound from disjoint free supports

First fix the state $z$, and expose the random labels on $`P\cup Q`$. Now $`C_i`$ are fixed. The $`X_{iz}`$ are independent since they depend on disjoint remaining labels, and their conditional means are $`d_i=C_i\,2^{-|S_i|}`$. These means are independent of the choice of pattern in state $z$. Define the deficit

```math
V_z=\sum_{i=1}^r (d_i/2-X_{iz}).
```

Each factor in the conditional exponential moment is at most one, since

```math
e^{d_i/2}\big(1-(1-e^{-1})d_i\big)\le1 .
```

Multiplying and averaging gives $`\mathbb E e^{V_z}\le1`$. For the actual, data-dependent choice $`Z=Z(u)`$, Jensen's inequality and a sum over states give

```math
e^{\mathbb E V_Z}\le \mathbb E e^{V_Z}
\le\sum_z \mathbb E e^{V_z}\le w+1 .
```

But $`\mathbb E d_i\ge g`$ by (3). Combining with (4) yields $`rg/4\le\mathbb E V_Z\le\ln(w+1)`$, proving (2). In this argument the distribution of $u$ is always the full uniform labelling law. In particular the conditioning for the moment calculation never requires the scan to accept a pinned input.


## 2. Exact closure obtained from the approximate scan

The rest of the argument uses (2) in place of the exact packing estimate in the [padded tree proof](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/rank.md). We give the details because they specify which pins must persist and where padding enters.

At the chosen cut start with no pins. In each round take a maximal packing, then permanently pin its entire free support to zero. The two-edge pattern $`\gamma`$ was for counting only. Any check still active was active before and has lost a free label by maximality. An active check cannot have empty free support, so at most $s$ rounds suffice. Thus at most

```math
p_{*}=s^2\big(s+4g^{-1}\ln(w+1)\big)
```

pins per shore per cut suffice for **every** splice of two layer assignments respecting these pins to lie in the same full layer image. If a round first reaches $`n/4`$ pins then $`p_{*}\ge n/4`$, which already gives log width of order $n$. For the right shore interchange the two sides of the bipartite graph and use $`f_-^B`$ in (4). This uses no assumption of small error on the pinned slice.

Let $`B_0\to\infty`$, $`B_0\le m`$, satisfy the [graph condition](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md) that any set of at most $`aB_0`$ edges contains a forest retaining at least a $`1-1/(64k)`$ fraction. Mark the union of the new input names of the $M$ old **edge** rows of the inverse, at most $`bM`$ positions. Cut the order into consecutive blocks with at most $`B_0`$ marks each, using at most $`bM/B_0`$ internal cuts. All unmarked positions stay in the blocks.

For each shore take the union $P$ of that shore's pin sets over these cuts. For each pin choose one incident edge and include the labels used by its inverse row through the forward rows in an enlarged set $`P'`$ together with $P$. Then

```math
|P'|\le(1+k)(bM/B_0)p_{*} .
```

Assign a layer word to each block using arbitrary labels zero on $`P'`$. In **any** block mixture of these words the chosen edges at the original pins decode with offset removed equal to zero, since their queried bits are just as on the all-zero label assignment.

Start with the first block's entire word. At each cut keep the current prefix and replace the rest by the suffix of the next block's entire word. Inductively the current word is a layer image with decoded labels zero on $P$. Indeed it is a block mixture and meets the pins for the next cut. The splice closure just proved therefore places the new word in the layer, and the chosen edges again enforce zeros on $P$. The extra zeros on $`P'\setminus P`$ are only needed in the initial words. The final block mixture is arbitrary. Testing the inverse helper rows at each two-way cut was important for this induction, even though those rows did not contribute marks.

## 3. Applying the two-layer obstruction

Here is the graph step from [the original block proof, Steps 2–3](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md#2-how-much-of-the-graph-a-block-can-use) with the [marked-block modification](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#partition-by-decoder-reads). Write $`l=64k`$ and $`R_0=4kl`$. If $`\ln(w+1)\le c B_0`$ for a sufficiently small positive constant $`c=c(a,b)`$, the combined size of the two enlarged pin sets is at most $`2^{-R_0}n/128`$ for large $n$, by the preceding estimate and $`M\le3n`$.

* For an old edge $e$ and a block $I$, take the set of old edges read by forward coordinates in $I$ queried by inverse row $e$. Their union in $I$ has at most $`aB_0`$ edges. Weight each by the number of these sets containing it. Across blocks the total weight is at most $`kM`$.
* In each block take a greedy forest by decreasing weight. Each prefix retains maximum forest cardinality there, hence loses at most a $`1/l`$ fraction by the graph condition. Summing prefix counts against successive weight drops gives the same bound on lost weight. Root the trees and delete the cheapest residue class of child depths modulo $l$, losing at most another $`1/l`$ fraction. The components now have original diameter at most $`2l`$.
* Keep a comparison edge $e$ only if every set demanded by its inverse row survived in the corresponding forest. At most $`2kM/l=M/32`$ comparisons are lost. Discard comparisons incident within distance $`R_0`$ of either enlarged pin set, at most $`9n/128`$ more by degree three. The remaining edge count exceeds $`2n/(1-1/l)`$. Thus one component has more than $`aB_0`$ edges, or the graph condition would supply disjoint forests totalling more than $`2n`$ edges. Bounded degree and growing $`B_0`$ give vertices $x,z$ there at original distance greater than $`R_0`$.

Assign one bit per vertex of both shores per block, respecting the enlarged pins. These values supply a left and a right mixture. By Section 2 every vertex has a well-defined decoded label on its shore. If the assigned bits are constant on each block forest component, then the two mixtures agree on the queried new bits for every retained comparison edge. Indeed each old input read there has identical values on its two ends after subtracting the same offset, and both encodings start with colour and helpers zero. Thus the decoded labels at $x,z$ must agree along the comparison path.

Instead examine the one-row recovery of $x,z$ using one incident edge each. Their combined label support contains those vertices by diagonal recovery and has size at most $`2k`$. Join two labels of this support if they share a forest component in some block. The class of $x$ cannot contain $z$, since each join has length at most $`2l`$. Even one further join cannot reach a pin from that class. In each block put one on the entire components meeting the class of $x$ and zero elsewhere. This respects the pins and agrees across blocks on the combined support with the indicator of that class. Diagonal recovery forces the two decoded labels to differ, a contradiction.

This proves $`\ln(w+1)=\Omega_{a,b}(B_0)`$. The explicit alternating cycle with greedily chosen distant chords allows $`B_0=\lfloor n^{1/(512ab)}/a\rfloor`$. The existence family allows $`B_0=\lfloor\lambda n/(2a)\rfloor`$ with $`\lambda\gt0`$ fixed for the caps. No further expansion hypothesis is used. In particular the two-layer argument needs both the edge surplus and the small-set forest property, beyond the presence of a long cycle.

## Accounting

With $`d=m+h`$, $`p=\lceil\log_2(d+1)\rceil`$, pad both proposals by clearing all helpers on every input. This keeps the unary pair on the zero slice and isolates every other word. Conjugation by $H$ preserves all mutual edges, source and colour. Each new proposal row consults at most $a$ unary rows and hence at most $`ab`$ inverse inputs. The [parent's fixed-slot accounting](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#realization-and-print-on-the-enlarged-cube) charges $`d((a+b)p+2^a+2^b)`$ for both directions, $`2d(abp+2^{ab})`$ for the rewritten pair and at most $`dp`$ for the order, plus logarithmic headers. Substitution and printing take polynomial time given the tables at fixed caps. Printing the original padded pair adds $`2d(p+2)`$ bits besides headers. A layered scan can itself be stored with $`O(dw\log(w+1))`$ transition bits and its order.

Only the vertex-label statistic is obstructed. The promised colour on this family is always blue, and no argument forces a separator of descriptions to approximate the membership set.


## Formal boundary

[Cross.lean](Cross.lean) proves that the pair of complementary splices recovers the original ordered pair, and proves the finite product inequality $`m_0m_1\le |R\setminus F|\,|R|`$ for any binary cut. It takes as hypotheses a splice-closed list of words, duplicate-free lists of the two kinds of witnesses contained there, and failure on the prescribed crossings. The left side counts words, which equals the count of labellings here by injectivity. On Lean 4.19.0, `recover` uses `propext` and `Quot.sound`. The list-counting proof `rectangle_bound` also uses `Classical.choice`. The witness construction, Cauchy–Schwarz step, exponential moment and subsequent geometric deduction are hand arguments. There is no independent review credit.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-errors
(cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Cross.lean")
```
