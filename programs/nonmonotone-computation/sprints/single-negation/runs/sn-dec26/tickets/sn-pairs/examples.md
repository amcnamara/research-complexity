# Many choices at the failed product

The [local test](repair.md) gives a constant gap per selected block even when the gap on the full list grows, the number of prime rows on **each** side is exponential and **no** prime product fits. The example allows many enabled choices on both sides at a false input.

## Source and total output

Take $`t\ge1`$ blocks and $`k\ge2`$, writing $`w=2kt`$. Each side has $t$ disjoint blocks of $`2k`$ raw bits. Write $`X_e,Y_e`$ for their sets of ones in block $e$. The positive gates $L,R$ each require at least $k$ ones in every block on that side. Use the prefix threshold recurrence, selecting exactly $k$ positions per block in a proof. The other raw bits are a main tag $s$ and one probe tag $`p_{Z,e,i}`$ per side $`Z\in\{X,Y\}`$, block and position. There are $`4w+1`$ raw bits.

Within a block let $`A_*=[k+1]`$. Among the $k$-sets put all subsets of $`A_*`$ into one class and use singleton classes otherwise. On the right first apply the involution $`\pi`$ swapping positions two and three when position one is absent. It preserves $`A_*`$ setwise. Call a block pair different if the left set and the image of the right set are in different classes.

Form one physical product $`V=LR`$ and use the branches

```math
D=(sV)\lor\bigvee_{Z,e,i} p_{Z,e,i} L_Z,\qquad L_X=L,\quad L_Y=R.
```

To realize the involution positively on exact $k$-sets let $`\rho(Y)`$ pass the other bits through, with the two changed bits computed by

```math
\rho_i(Y)=(y_1 y_i)\lor([|Y\setminus\{1\}|\ge k] y_{5-i}),
\qquad i\in\{2,3\}.
```

In a block, for arbitrary sets, define

```math
g(X,Y)=[|X\cap\rho(Y)|\ge k]\ \lor
     \big([|X\cap A_*|\ge k]\land[|Y\cap A_*|\ge k]\big).
```

The guard and continuation are as follows.

```math
G=\left(s\land\bigwedge_e g(X_e,Y_e)\right)
 \lor\bigvee_{Z,e,i}\left(p_{Z,e,i}\land[|Z_e\setminus\{i\}|\ge k]\right),
\qquad f=(D\land\neg G)\lor(G\land D\land E).
```

Set $E$ to the OR of three positive conditions.

* At least two of the tags are on.
* The main tag is on and some block on either side has more than $k$ ones and a one outside $`A_*`$.
* Some active probe's block contains its indicated position and more than $k$ ones.

All binary gates including the guard cost $`O(tk^2)`$. Prefix and suffix thresholds give all the omitted-coordinate tests in a block at quadratic cost. One NOT suffices. Use a private copy of the positive high-guard branch if desired. Every proof of that branch forces $G$, hence adds only empty entries to the default tables. The first branch has exactly the supports of $D$ when the NOT is frozen high.

**Monotonicity.** With multiple tags the answer is $D$, with none it is zero. With a sole probe it is the side gate AND the indicated raw bit. With the main tag alone and $`D=1`$ it is true if there is a block with choices in several classes on one side, or a pair of choices different in some block. Indeed more than $k$ ones including a position outside $`A_*`$ give two classes, by choosing a set containing that position and one omitting it. Otherwise each available block is an exact $k$-set or the full $`A_*`$. On these inputs $`\rho`$ gives the correct image, including $`\rho(A_*)=A_*`$. The guard tests agreement in every block. These existential conditions persist under enlarging the word. Adding a second tag retains $D$ at every previously true word. Thus $f$ is increasing on the whole cube.

## Width and the gap

At $L,R$ the probes give exactly the membership columns. In a main context the other side fixes one target class per block. A left choice fails to be in that class precisely when it hits the complement of the allowed set, either $`A_*`$ or a particular $k$-set. On the right apply the inverse permutation to the singleton class. Thus each main slice is a union of membership columns. These $w$ columns are nonempty and incomparable. The $`\binom{2k}{k}^{t}`$ rows on each side are prime because their membership patterns are distinct and all have size $`tk`$.

Inside a prefix threshold the exterior fixes the remaining choices. The same argument restricts a context to membership tests, a constant, or a union of tests. At a live prefix choosing a positive number of positions, all prefix membership tests are available via the probe branches. A forced singleton choice needs just one column. An AND combining blocks requires only a membership test in a single child, and the other child's proof set is covered by its membership tests. Take-products within a prefix and tag products have a singleton child. The remaining ORs and the output use constant width above the branch selections. These observations give all-column width at most $w$ with no misses elsewhere. The private high-guard branch has no accepted proof.

At $V$ the sole nonempty column is disagreement in at least one block. Every product of two membership columns contains a rejecting pair. In each block use subsets of $`A_*`$ if both demands there lie in $`A_*`$. Otherwise choose an identical set containing one and the required position if only one position is demanded. For two demands in the same block outside that first case and $`k\ge3`$, include position one and both demands.

For $`k=2`$ there is a detail. A cross-demand of position four on one side and position two or three on the other is met by pairing an outside two-set with its image under the swap. A demand of four against one or four is met by using $`\{1,4\}`$ on both sides. Thus there is one miss and no usable prime product. At width $w$ it is forced by the row counts.

For test $e$ take just that block's $`4k`$ membership bits. Test two exact $k$-sets and disagreement in that block, with $`r=2k`$. This ordinary circuit costs $`O(k^2)`$. It can use the negation of the supplied block guard on valid patterns. For a nonempty rejecting rectangle every choice in that block on either side lies in the same class after applying the permutation on the right. Therefore its union uses at most $`2(k+1)`$ bits, and all exact pairs below it agree. This is attained when all available sets of positions on both sides are $`A_*`$. The down-set check is satisfied and the gap equals two. By contrast each full individual pattern has size $`2kt`$, and the same rejecting input gives size $`2(k+1)t`$ for the full union. The full-list gap is $`2t`$. One circuit from [bound (2)](repair.md#turning-the-point-test-into-positive-gates) with $t$ tests suffices before every identification.

On the same input with the main tag alone, the [raw deletion recurrence (7)](https://github.com/amcnamara/research-complexity/blob/9401024dc145c8eca7328190b2ed31e306896355/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) on the supplied cofactors needs exactly $`2t+1`$ steps. Every high subset needs the main tag and at least $k$ positions in each of the $`2t`$ blocks. A right block of size below $k$ has image size below $k$ under $`\rho`$. While a block has a spare position, the opponent can delete a presented label there, keeping $D$ true. Conversely every deletion that keeps $D$ true consumes one spare, and presenting a minimal enabled main proof always gives a legal high set. This comparison concerns that recursion only.

## Checks and limits

[checks.py](checks.py) builds binary positive gates for (1) inside the [earlier shared compiler](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py). The signed test uses the complement of the conditional swap on exact sets and explicitly checks both cardinalities. The high branch can be omitted in counting nonempty tables. At the output the test uses the lower bound $`D E`$, which agrees with the answer at high guard. It checks the repaired bit separately by enumerating available choices in each block.

| $k$ | $t$ | Width | Prime rows per child | Accepted pairs missed | Binary gates for enabled acceptance | Words tested |
|---|---|---|---|---|---|---|
| 2 | 1 | 4 | 6 | 24 | 8622 | 131072 |
| 3 | 1 | 6 | 20 | 368 | 40415 | 8194 |
| 2 | 2 | 8 | 36 | 1152 | 17356 | 69634 |

The first row tests every word. The other rows test every main-tag word with probes off, two stress cases and 4096 seeded random words, counting repetitions. Gate counts describe this unoptimized positive compilation of the proof bit. They omit the separately charged lower cofactor and final OR.

[controls.py](controls.py) tests the following cases with actual wire substitutions.

* In the [six-input bank control](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.py), a choice at each OR of three has two of three probes. Rejecting nonempty rectangles are single diagonal choices, so $`r=b=4`$. Use a left probe missing on the right to detect inequality. A single edge supplies the conflict selector. The resulting 183-gate positive circuit passed every one of the $2097152$ words with the first marker pair tied and $65536$ words with all six tied. Before redesign the historical script gives one miss at the product before tying and two after all ties. The same repair applies throughout (21) by substituting its positive data routes into a repaired seed and paying for its selectors once.
* In the [reversed-guard control](https://github.com/amcnamara/research-complexity/blob/213940d1776a6e1738a74ac1a8507d579778a674/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-090558-guard.md), occupancy $D$ and collision $C$ make the answer $`D\land(C\lor R)`$ where $R$ tests an edge with both one-ports on. When occupied without collision each zero-port is the complement of its one-port. Otherwise $D,C$ settle the answer. Thus for every graph the direct positive rewrite remains exact after any identifications. On two paths over six vertices the 41-gate implementation passed all 2048 words after one identification and 256 after four disjoint ones. The historical five-graph check also passed all 87296 words. It distinguishes the default proof language from the larger language accepting every support with true answer. These rewrites use their own zero guard. They need no bound for the larger language on the old producer.
* If a point test accepts the required $`1001`$ and rejects the rejecting union $`0111`$ but also accepts $`0011`$, formula (1) can err. Take $`r=2,b=3`$ and the test $`x_4 x_1\lor(x_2 x_1\neg x_3\neg x_4)`$, indexing from the right. At $`0111`$ the recursive input for the third position accepts $`0011`$. The fourth position is absent and its recursive input also accepts, since deleting it leaves three ones and the lower thresholds allow both negative literals. Thus the spurious term passes. Dropping the second term fixes this case. This is a control on the abstract interpolation step, not a lower bound on redesign.
