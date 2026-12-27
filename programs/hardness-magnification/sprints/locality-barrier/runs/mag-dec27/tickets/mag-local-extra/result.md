# One extra parity query saves a vanishing fraction of outputs

**LOCAL · local · candidate hand proof.** Let $`w\ge64`$, $`b=2w`$, $`m=2^w`$ and $`N=bm`$. On all ordered lists of $m$ binary words of length $b$, let $D$ denote distinctness. Assume $F$ is deterministic, fixed length, $`F(D)`$ is disjoint from $`F(D^c)`$, and $`\log_2|F(D)|\le w^4`$. Every output bit has its own adaptive affine parity decision tree of worst-case depth at most $`b+1`$. Let $T$ count distinct nonaffine output functions up to complementation. The decoder is arbitrary and uncharged.

Put $`P=\binom{m}{2}`$ and $`t=(b+1)w^4`$. Then
```math
T\ \ge\ \frac{b}{b+2}\binom{m-t}{2}.
```
In particular **quadratically many are still required**, even allowing arbitrary sharing. The [construction](encoding.md) shows that the optimum is $`P-\Theta(P/b)`$. It works for a free decoder, and also for polynomial-length nonuniform exact many-one transfer to the $`n^2`$ circuit threshold. The precise second-order coefficient is open.

## One common restriction

Use the [smaller-image restriction and pivot embedding](https://github.com/amcnamara/research-complexity/blob/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/image.md) with depth $`d=b+h`$, $`0\le h\le w/2`$, and write $`t_d=dw^4`$. Only the restriction part of that argument is used here. Its conclusions hold at these depths for the following reasons.

* As long as at least two yes images remain, split the images by a nonconstant bit. Keep a path through one yes witness on the smaller side. It costs at most $d$ affine equations and at least halves the image count. Thus some space of codimension $`c\le t_d`$ meets $D$ in a single **image** $y$.
* In a full-row-rank constraint matrix of that space, let $`\delta(S)`$ be the rank lost by deleting the word blocks $S$. Freeze a maximizer of $`\delta(S)-|S|`$ at the yes witness. The remaining $`l=m-|S|`$ blocks have rank $`q=c-\delta(S)`$, and deleting any $k$ of them costs at most $k$ rank. Add $`l-q`$ common independent dummy vectors in a disjoint summand to every block. Any $`j\ge1`$ augmented blocks span at least $`q-(l-j)+(l-q)=j`$ dimensions. [Independent representatives, Theorem 17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11) give a basis of $q$ real pivot columns in distinct words.
* At each pivot word fix every other bit to reserve a pair of possible labels differing only on the pivot bit. Avoid the frozen labels and previously reserved pairs. Fewer than $2m$ labels are forbidden and the $`m^2/2`$ possible pairs are disjoint at each step. Solve the pivots affinely in the $`s=l-q\ge m-t_d`$ free words. The right hand sides remain feasible since the pivot columns span the residual column space.

This gives one affine embedding $E$ for **every** tree. The set $B$ of frozen and reserved labels has size at most $`2t_d\le6w^5`$. Call a list **clean** if it avoids $B$, allowing repetitions. Translate all free words and $B$ together to make zero an allowed label, incorporating the translation into $E$. Then $`G=F\circ E`$ equals $y$ on every clean distinct list. Any repeated free word forces $`G\ne y`$. A copied or complemented output can use the same tree after normalization by its bit of $y$. Keep one representative per original function up to complement. This preserves all the required deviations from $y$.

## What an affine leaf can force

**Lemma.** On any $`u\le m`$ words, let $L$ be an affine space of codimension $`a\le b+\lfloor w/2\rfloor`$ containing a clean point. If it contains no clean distinct list, some fixed pair of words is equal everywhere on $L$. In particular $`a\ge b`$.

Consider the word-valued linear maps consisting of single words and differences of two distinct words, one per unordered pair. Each is specified by a binary incidence vector of weight one or two. Call the loss of a map $b$ minus the dimension of its image on the current affine space. A uniform point gives a uniform value on that image. Any two different incidence vectors are independent over the binary field. The corresponding joint map is onto both words on the full domain, so on $L$ the sum of their losses is at most $a$.

Suppose no equality is forced. If some map has loss $`j\gt a/2`$, fix its value. For a single word take its value at the clean point. For a difference take any attainable nonzero value. That one event is now safe. Each other image has remaining dimension at least
```math
(2b-a)-(b-j)=b-(a-j),
```
by projecting the joint affine image onto the fixed value. If no loss exceeds $`a/2`$, leave the space unchanged. In either case all maps still to be tested have loss at most $`\lfloor a/2\rfloor`$. The new codimension is at most $`a+b\le q_0=6w`$.

Few maps can have positive loss. Each supplies a nonzero scalar equation in the row space of the current constraints, using its incidence vector times a nonzero mask on the $b$ bits. Independent incidence vectors supply independent equations even for different masks, by applying a dual functional on the position index to isolate each mask. Hence the affected incidence vectors have rank at most $`q_0`$. Their union of supports lies in the at most $`2q_0`$ positions of a basis. There are at most $`q_0`$ affected singles and $`2q_0^2`$ affected pairs.

Now a union bound on the current uniform point gives failure probability at most
```math
\frac12+\frac{|B|}{m}
 +(q_0|B|+2q_0^2)\,2^{\lfloor a/2\rfloor-b}
\ \lt\ 1 .
```
The first two terms bound unaffected pairs and singles since the alphabet has size $`m^2`$. The last term is at most $`108w^6 2^{-3w/4}`$. This and $`6w^5 2^{-w}`$ are each below $`1/16`$ at $`w=64`$ and decrease thereafter. The resulting clean distinct point contradicts the hypothesis. This proves the lemma, without restrictions on which other positions occur in a path.

## Counting at depth one above equality

For each free pair $p$ let $`H_p`$ be its equality space and $`U_p`$ the space of linear forms vanishing on $`H_p`$. Thus $`U_p`$ has dimension $b$ and its nonzero forms use the same mask on precisely the two slots of $p$. Distinct $`U_p`$ intersect only at zero.

On the free input cube prune queries implied by earlier answers, absorb offsets by swapping branches, and pad leaves with independent tests to depth exactly $`b+1`$. There are enough free bits. Mark a leaf if it gives a deviation from the yes bit and contains a clean point. By the lemma each marked leaf lies in $`H_p`$ for one pair and is an affine hyperplane within $`H_p`$. Two different equalities would require codimension $2b$. An affine output cannot participate. A constant deviating on a clean point would also deviate on distinct lists, and a nonconstant affine deviation halfspace through a clean point contradicts the lemma. This applies to every originally affine bit after substitution.

**At most four marked leaves per tree.** All paths with the same first two answers use the same first three linear forms. If one ends in a mark for $p$, their three-dimensional span meets $`U_p`$ in dimension at least two, since the full path row span contains $`U_p`$ with just one extra dimension. Two such two-dimensional subspaces in three dimensions cannot be disjoint. Thus a fixed prefix of two answers permits at most one pair.

Let $V$ be the span of the first two queries on that prefix. If $V$ is not contained in $`U_p`$, the prefix cuts $`H_p`$ by at least one equation. It can contain only one disjoint half of $`H_p`$. If $`V\subseteq U_p`$, there can be two marks there, but the sibling prefix with the other second answer uses the same $V$ and can have none. Indeed $V$ misses all other pair spaces and only the all-zero answers are possible on $`H_p`$. This gives at most two marks per first answer. The [selector example](encoding.md) shows why disjoint leaves for different pairs are possible.

**How many leaves a pair needs.** Call $p$ anchored if one of its marked leaves contains the all-zero free list. There are at most $T$ anchored pairs, by determinism. On $`H_p`$, identify the two slots of $p$ as one word. Every clean distinct assignment to these $`s-1`$ words has exactly that one collision when expanded. Some output must deviate there and its marked leaf must be for $p$.

* An anchored pair requires at least two marked leaves. A lone half through zero would leave its complementary half in $`H_p`$ uncovered. This complementary affine hyperplane contains a clean point since a uniform point there hits any forbidden word with probability at most $`2(s-1)|B|/m^2`$ in total. The lemma at codimension one gives a clean distinct assignment there.
* For an unanchored pair each marked half in $`H_p`$ is given by a linear form equal to one. With fewer than $b$ of them, setting these forms to zero gives a subspace of codimension less than $b$ containing the clean origin. The lemma again gives a clean distinct assignment missed by every mark. Thus at least $b$ are needed.

Writing $A$ for the anchored count and $`J=\binom{s}{2}`$, we obtain
```math
4T\ \ge\ 2A+b(J-A)\ \ge\ bJ-(b-2)T .
```
This is the claimed lower bound. Counting one preselected witness per pair would miss the factor $b$ in the second requirement.

## Several extra queries

Here is a further quantitative range in the same model. For integer $`1\le h\le w/2`$ the argument yields
```math
\bigl(b+h(4^h-1)\bigr)T\ \ge\ b\binom{m-t_d}{2}.
```
Pad to independent depth $`d=b+h`$. A marked path again forces a unique equality. The first $2h$ replies fix $`2h+1`$ queries. Their span meets the forced $`U_p`$ in at least $`h+1`$ dimensions, identifying $p$ uniquely. Hence a tree can mark at most $`4^h`$ different pairs.

For each unanchored pair it marks, follow the path of zero. Each marked path for this pair first differs from zero at some answer. Take the latest of these first differences. The zero path up to and including that query uses the same forms as a prefix of one such marked path. Their restrictions to $`H_p`$ have rank at most $h$, because the full path contains all $b$ independent rows in $`U_p`$. Setting these prefix forms to zero on $`H_p`$ excludes every mark of that tree for this pair. Thus if $v$ trees mark this pair, $`hv\ge b`$ by the lemma on merged slots. As before $`A\le T`$. Summing incidences gives $`b(J-A)\le h(4^h T-A)`$, which proves the display. In particular $`h4^h=o(b)`$ still forces $`(1-o(1))P`$ outputs.
