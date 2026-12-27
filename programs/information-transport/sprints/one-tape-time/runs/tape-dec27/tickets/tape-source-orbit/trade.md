# A fixed false word for local scores on the address orbit

Use [the orbit and original catalogue](orbit.md), with $`M=N/n`$ rows, $`d=\log_2 M`$ row bits and $`|Y|\le 2^H`$. This is a lower bound for a specified class of tests. It places no restriction on how complicated the function of **one visible window** can be.

## The restriction

Fix an input length, a threshold, one machine and a deadline. Fixing the coins gives a schedule $`\omega`$ used on **all words**. We require the following representation of its acceptance by the deadline on the inputs under comparison.

* A branch has any finite collection of terms. Each term sees one interval of at most $W$ input bits, possibly a subset of that interval, and may also see a common prefix of at most $W$ bits. It imposes an arbitrary yes-or-no condition on those bits and contributes an arbitrary real score on those bits. Branch acceptance requires all the conditions and a nonnegative sum of scores. Constant offsets are permitted. Both signs are allowed. Positions, interval choices, tables and constants can differ by term, branch and schedule.
* Up to $q$ branches are combined by OR. For a lower bound it suffices that these branches cover every accepted donor in the selected family and that their accepted words are actually accepted by the deadline. One may discard branches that never accept such a donor. Restrictions apply after fixing the whole schedule, so correlations between terms or branches are unrestricted.
* The common prefix can select a different collection and different scores on every schedule. Only one prefix occurs in the proof, including on all the hybrids. More generally the representation need only hold on the resulting fixed-prefix slice. The fixed schedule cannot choose its branch tables from unrecorded later data.

This covers conjunctions of arbitrary local tests and also a budget on their number of failures. A window table may be supplied for free regardless of its size. The statement is about the resulting acceptance events. It grants no physical machine a free global computation. The [timing and identification analysis](#connection-to-the-machine) specifies the assumption needed of a tape run.

## Finite bound

Choose $`D=2^u`$ rows per cell, $`W=nD`$, and a tag of $`a\ge1`$ successive row bits starting at bit $u$ (bit zero is least significant). Let $t$ target bits be disjoint from the tag, $`1\le t\le d-a`$. Put

```math
T=2^a W,\qquad m=N/T=M/(2^aD),\qquad m\ge H+2 .
\qquad (1)
```

The $m$ consecutive periods have length $T$ **bits**. In each the tag runs through every $a$-bit vector in increasing order, staying fixed for one cell per value. Take any $L$ distinct binary $t$ by $a$ matrices $U$ with $`2q\lt L\le2^{at}`$ and $`q\ge1`$. For each $U$ use the identity polynomial donor. Change the target vector $v$ in the row address to $`v+Uz`$, where $z$ is the tag. Leave all other bits unchanged. This is a linear involution since $z$ is untouched. For the identity donor it simply changes those target lanes in each physical row. These transformations and donors are fixed before the coins.

**Claim.** Suppose each of these $L$ words is accepted with probability at least $`1/2`$. For a single common test as above there exists a fixed $`y\notin Y`$ with

```math
\Pr[\mathrm{accept}\ y]\ \ge\ \frac{L-2q}{2L(L-1)} .
\qquad (2)
```

In particular three possible shears suffice for $`1/12`$ with a single branch. If $`4q\le2^{at}`$, take $`L=4q`$ to force at least $`1/(16q-4)`$. The test may be randomized even when the transformation is hidden at just one position.

### Two complementary NO words per pair

Two distinct matrices give words $`x,x'`$ that agree throughout the first cell in **every** period. There the tag is zero. They differ somewhere in every period since a column of their difference is nonzero and its unit tag occurs. Even a single discrepant lane suffices.

For each of the $`2^m`$ binary masks, make $y$ by choosing $x$ or $`x'`$ independently per period and $`y'`$ by taking the other word in every period. As a function of the mask, **each** of $y$ and $`y'`$ is injective. Thus at most $`2|Y|`$ masks give a YES word on either side. By (1) choose one mask with **both** words outside $Y$. This choice can be made once per pair, with no schedule information.

A window cannot see differences from two periods. To reach a difference in the later period it must pass its entire first cell of $W$ identical bits. More precisely, even positions at distance at most $W$ that both disagree lie in the same period. The common prefix adds no disagreement. Hence each term sees on $`(y,y')`$ the exact two local observations it saw on $`(x,x')`$, possibly exchanged. This holds simultaneously for every possible window. It needs no independence between the two words.

If both parents pass a branch, both hybrids satisfy all its local conditions. Moreover, writing $s$ for its total score gives

```math
s(y)+s(y')=s(x)+s(x')\ge0 .
\qquad (3)
```

At least one hybrid passes. For conjunction alone both pass. The case of signed scores is the elementary two-pair obstruction to linear separation, applied to **indexed local observations**, including the branch-specific tables.

### Count the same pair across schedules

On a fixed schedule let $A$ count accepted parents and $C$ count ordered pairs of distinct parents accepted in at least one common branch. Choose one representative accepted parent per nonempty branch. There are at most $q$ representatives. Every other accepted parent pairs with a representative of a branch accepting it. The pairs and their reversals are all distinct, so $`C\ge2(A-q)`$.

Averaging yields $`\mathbb E C\ge L-2q`$. Some fixed pair shares an accepting branch with probability at least $`(L-2q)/(L(L-1))`$. Its same two NO hybrids cover that event by (3). The union bound gives (2). This averages schedule **events**, with no multiplicity credit for the number of paths, accepting branches or masks. For conjunctions alone the factor two in the denominator of (2) can be omitted.

For any $h$ independent reruns of the same machine, the **same fixed word** from (2) passes all $h$ with probability at least the $h$th power of the displayed bound. If a decision first combines several runs, count the branches and scores of that combined decision. A conjunction of pure local constraints remains a conjunction under repetition, with its new donor completeness to be checked. Two separate inequalities on totals need not combine into one.

## Single shear with unknown position

Take $`a=3`$, $`t=1`$, target bit zero, $`u\ge1`$, and the three one-row matrices selecting respectively tag bit zero, one or two. Each transformation is a **single** XOR into the same known target. Only the position controlling the change is unknown. Condition (1) becomes $`M/(8D)\ge H+2`$. There is also a version with one known controller, $`a=1`$, and three unknown target alternatives outside it. Then $`M/(2D)\ge H+2`$ suffices.

To compare the [published adjacent-block premise](../tape-source-repeat/test.md#a-finite-probability-law) at `9cb6ebaf7bc2d657cb167f1d7cff7fbd2084be4b`, let $R$ be the least power of two at least $K$ and take $`D=2R`$. Any function of two neighboring blocks fits one window. One may use entirely different tests per edge, arbitrary shared coins, one free table for every whole window, a failure count threshold and full processing of the first two blocks. The bound therefore concerns replacements of those tests, beyond the already known failure of their particular predicate.

For this choice, $`R\lt2K\le g S/(32n^2)`$ gives

```math
m=\frac{N}{16nR}\gt\frac{2nN}{g S}\ge\frac{2N}{S}.
```

Throughout the original window with $`nS^2\le N`$, the latter is at least $`2nS`$. Since $`f=\lfloor\log_2 S\rfloor\le n/2`$, we have $`H+2\le(n+6)S+f+4\le2nS`$ for all sufficiently large $n$. This includes the lower endpoint and every fixed threshold exponent strictly between zero and one half eventually. The finite test is (1). When it fails, counting these masks does not guarantee any NO pair.

## Connection to the machine

Use [the same local tape conventions](../tape-source-repeat/test.md#tape-and-control-costs). At most $N$ states, fresh local coins, a blank binary work tape, a pausable one-way input, one final decision and a common $`O(N)`$ deadline are allowed. Pinning an independent coin at each absolute step gives one legal coupling over all inputs. One can also pin complete response tables per step for every possible local query. For fixed length and deadline the schedules can be taken finite because the possible response tables are finite. The proof uses only a common law, including arbitrary weights.

A data-independent timetable, as in the published comparator, preserves local scores under this coupling. Preliminary steps, pauses, the later work, marker inspection and the answer all count in the deadline. A prefix-only choice among timetables is harmless on the common prefix. For unequal durations the argument needs a fixed-schedule representation of **acceptance by the deadline**, not just a list of untimed endpoint checks. Changing an earlier piece may change which random bit is read later. If elapsed time is the sole additive budget, use its negative in (3) with the deadline as offset and impose local validity separately. If the time limit is automatic on all words, a separate score budget is permissible. An additional binding time inequality and a binding accuracy inequality are two global constraints. The proof does not silently merge them.

The lower bound applies even if local computations are free, so charging any actual preparation and later computation inside the same deadline cannot invalidate it within this class. A general one-tape machine can pass information through the common cell, use that information to change later scores, or combine them by a different rule. No reduction of all such machines to the displayed representation has been proved.

## Formal scope

* [Collisions.lean](Collisions.lean) proves the surplus of ordered pairs and finds one common pair by finite real-weight double counting.
* [Trade.lean](Trade.lean) proves catalogue exclusion for two injections, (3) under the displayed guard and score identity, and `OrbitTrade.forced` for arbitrary branches with these properties.
* [Windows.lean](Windows.lean) proves that confining visible disagreements to one period suffices for the identity and gives `OrbitTrade.lowerBound`. The term collection is finite. Repeated terms can be merged by adding their values and conjoining their guards. `commonPeriod` checks the integer boundary inequality.
* [Shears.lean](Shears.lean) proves involutivity, per-period discrepancy and window confinement. `OrbitTrade.shearBound` concludes (2) multiplied through by the denominator, with the actual catalogue and hypothesis $`2\cdot\mathrm{descriptions}(n,S)\lt2^m`$. The [catalogue estimate](orbit.md#all-thresholds-in-the-window) verifies this from (1). It takes the tag, target-lane map, original bit at each position and period map as parameters. Surjectivity onto every period, tag and target lane, the zero tag on the initial cell and the span of every term are hypotheses. They hold here by binary indexing. The chosen tag bits of $`\lfloor i/n\rfloor`$ at position $i$ run through all values once per period of cells, each row has every target lane, and the initial $W$ positions have tag zero. Connecting these indices to the padded matrix in [OrbitRows.lean](OrbitRows.lean), the asymptotic range and the machine interpretation are by hand.

Use the [same environment](orbit.md#verification) with `OrbitRows` already built. In scratch run

```sh
for module in Collisions Trade Windows Shears
do
  lean -j2 -t0 -DwarningAsError=true -o "$`module.olean" "`$module.lean" || exit 1
done
```

All sixteen axiom queries for these four modules returned subsets of `propext`, `Classical.choice` and `Quot.sound`.
