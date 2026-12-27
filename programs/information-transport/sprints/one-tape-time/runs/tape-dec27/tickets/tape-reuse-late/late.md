# One shifted inner product chosen after both strings

For $`m\ge1`$ the well-formed words are

```math
1^m0\,x\,y\,1^s0,\qquad
x,y\in\{0,1\}^m,\qquad 0\le s\lt m .
```

Accept just when $`I_s(x,y)=\bigoplus_{i=0}^{m-1} x_i y_{(i+s)\bmod m}`$ is one. Reject malformed words. Length $`N=3m+s+2`$ is **not supplied**. The input is a separate pausable one-way tape with a permanent end marker. A step reads both current symbols, updates the single current work cell and moves each head by at most one position. The work tape is two-way, initially blank. The state set and work alphabet are fixed and finite. There is no clock. Charge all unit work-head moves through the single final decision, including work after the input ends.

## Candidate theorem

For every exact deterministic decider there are constants $`a,d\gt0`$ such that, for every sufficiently large $`m`$, all but a $`2^{-dm}`$ fraction of the **pairs** $`(x,y)`$ have the following property. Order the $`m`$ shifts by the number $`M_s`$ of work-head moves from the end of the header through halt. With ranks starting at one,

```math
M_{(k)}\ \ge\ a m k\qquad (1\le k\le m). \qquad (1)
```

The bound holds simultaneously over all ranks on the same data. In particular a positive fraction of shifts each force $`\Omega(N^2)`$ on an actual run. This conclusion also holds on a positive fraction of accepting inputs under uniform independent data and shift. Indeed the overall probability of acceptance is $`(1-2^{-m})/2`$, by conditioning on $`x\ne0`$. Take rank $`\lceil m/4\rceil`$ in (1) to exclude at most a quarter of the shifts below a suitable quadratic threshold on typical data. The same reasoning works for rejection.

Each individually specified shift admits a linear sweep. There is one deterministic delayed-selector algorithm attaining $`O(mk)`$ at rank $`k`$. A nondeterministic machine can guess the shift and verify it in linear time on every branch. The difference comes from having to process both data blocks before seeing the selector.

## The stronger statement about configurations

Allow branching. A path can abort or return a certified bit. **Every** return must be correct on well-formed inputs, and we need only discuss shifts for which a returning path exists. For ordinary nondeterministic recognition, count just acceptances as certified ones. A rejecting branch of such a recognizer need not certify anything. For a decider both outputs count.

The proof starts from one common configuration independent of the data and selector. Use the blank start and include the header for arbitrary guessing. For a deterministic decider we may instead start just after the delimiter of the header, with any fixed work tape and head depending on $`m`$. Normalize early returns by draining the remaining input with the work head stationary, preserving the answer in the control. This adds no work-head moves.

For $`k`$ distinct shifts on the same data take one returning path per shift. At first arrival just past $`y`$, let $`B`$ be the number of distinct configurations among those paths. Here a configuration comprises the control, work head and entire work tape, at the common consumed input position. It excludes the unread symbol, remaining length and future choices. Then, outside one exceptional fraction $`2^{-\Omega(m)}`$ of data pairs, for **every** such selection,

```math
\sum_{s\ \mathrm{selected}} M_s\ \ge\ a\,m k^2/B,
\qquad
\max_{s\ \mathrm{selected}} M_s\ \ge\ a\,m k/B . \qquad (2)
```

Take the $`k`$ cheapest shifts and use $`B=1`$ for (1). That identity is the indispensable deterministic step. Even the entire prefix computation agrees through the step advancing past the last data bit. This would fail if the machine saw the total length. For instance, $`N`$ and $`m`$ would reveal $`s`$.

The sum in (2) is an averaging device. Only the maximum lower bound is a charge on one input. No one computation is required to answer two shifts.

## A bound on monochromatic products

Fix $`s`$. The $`m`$ matched pairs are disjoint. Partition the $`2m`$ data positions into parts, with any allowed set of patterns per part. If their nonempty Cartesian product has constant $`I_s`$, and $`F`$ matched pairs have their ends in different parts, then the product contains at most

```math
2^{2m-F}\quad\text{data pairs}. \qquad (3)
```

To see this, take two different parts joined by $`t\gt0`$ matched pairs. Project each part's allowed patterns to its endpoints of these pairs in the same pair order, regardless of which block the endpoint came from. Call the projections $`U,V`$. Choose representatives of $`u,u'\in U`$ and $`v,v'\in V`$. Hold all other parts fixed and add the four answers modulo two. All terms except those joining these two parts cancel. Thus

```math
(u+u')\cdot(v+v')=0\quad\text{over }\mathbb F_2 .
```

After translating by one base point on each side, the two linear spans are orthogonal, so their dimensions sum to at most $`t`$. Hence $`|U|\,|V|\le2^t`$. Multiply over unordered pairs of parts. The endpoint coordinate sets used for different neighbors of one part are disjoint. Its patterns are determined by these projections and the remaining bits, even if those projections are dependent. The $`F`$ separated pairs allow at most $`2^F`$ choices in total on their endpoints. The $`2m-2F`$ other positions cost at most one bit each, proving (3). In particular the rectangle across all of $`x`$ versus all of $`y`$ has size at most $`2^m`$.

## Small records through the answer

Use the [visit record](../tape-reuse/motion.md#one-record-for-the-run) at `597c14ed1efc2016ca3a85d33b982768adb7ea3b`, with marks counted only on data advances. Fix $`m,s`$, a capacity $`h`$, a tile width $`w\ge1`$ and a crossing budget $`c`$. Tile the work tape in intervals of $`w`$ cells with offset $`u`$ chosen from $`0,\ldots,w-1`$ relative to the common starting head. A crossing is a move between tiles.

Count advances on the $`2m`$ data bits locally on the tile of the head **before** each step, keeping the count across visits. Mark after every $`h`$ such advances on each tile. Assign each data position the label consisting of that tile and its number of **previous** marks when the position is consumed. Each label has at most $`h`$ data positions. For a fixed offset these labels depend only on the path through the last data advance. This holds even when the last advance is a crossing or a mark and the newly visible symbol is part of the selector.

Record every crossing or mark through halt as one event, including simultaneous occurrences. Save the offset, answer and the following chronological list.

* Save the event type (a left or right crossing with or without a mark, or a mark alone), the state after the step, the consumed input count and the now-visible bit or end marker.
* For a mark save the updated contents of the old tile and, if the head stays in it, the new head offset. A crossing determines the landing cell.

Let $`q`$ be the number of states after normalization and $`g\ge2`$ bound the work alphabet. For $`m\ge1`$ the consumed length is at most $`5m`$ even from the blank start. With $`b=\lfloor2m/h\rfloor`$ and $`r=c+b`$, there are at most

```math
U_h=2w(r+1)\binom{5m+r}{r}(15q)^r(wg^w)^b \qquad (4)
```

records of paths with at most $`c`$ crossings. Indeed there are at most $`b`$ marks. The consumed counts for $`\ell\le r`$ events form a weakly increasing list with at most $`\binom{5m+\ell}{\ell}`$ choices. Repeated counts allow arbitrary input pauses. No timestamps or independent full cursor descriptions are needed.

For each record, the data pairs realizing it lie in a monochromatic product on its labels. Here is the substitution argument to handle the delayed comparison explicitly.

1. The events determine the sequence of visits, ending each visit just after its event step and including a last visit through return. Each visit consuming the interval $`[i,j)`$ can also read position $`j`$, which is common to all donors by the event symbol or final marker. This includes $`i=j`$. The header, if included, and selector are fixed in this argument.
2. Choose one realizing path independently for each tile window, including windows with no data. Build the input from their respective data positions. Concatenate their visits in record order. Initially every tile agrees with its current donor. During a visit the active donor sees its own input symbols and its own tile. Other tiles remain unchanged in every donor. Control and both heads agree at the next boundary.
3. When a tile changes donor at a mark, its updated contents are common by the snapshot. This also covers a crossing and mark on the same step. Thus the invariant continues through the last visit. Different donors may use unequal durations or different guesses. The pasted path returns the recorded bit, which is correct by soundness.

In particular this argument uses no reset, prescribed cell for a bit, or deadline for making a comparison. All data mixed this way are well-formed for the fixed $`s`$. A record with at least $`m/2`$ separated pairs can cover at most a $`2^{-m/2}`$ fraction of the data, by (3).

## One exceptional set for every shift and offset

Take $`c=\lfloor\beta m\rfloor`$ and $`w=\lfloor\alpha h\rfloor`$. There are fixed $`\alpha,\beta\in(0,1)`$ and an integer $`H`$ such that for all sufficiently large $`m`$ and every $`H\le h\le m`$ we have $`U_h\le2^{m/4}`$.

Indeed choose $`H\ge\max(2/\alpha,2/\beta)`$. Then $`\beta m/2\le r\le2\beta m`$ for large $`m`$. Since $`\log_2 w\le w`$ and $`\binom{5m+r}{r}\le(e(5m+r)/r)^r`$,

```math
\frac{\log_2 U_h}{m}\le
2\alpha(1+\log_2 g)+2\beta\log_2\!\big(15qe(1+10/\beta)\big)
+O((\log m)/m).
```

Choose the constants small enough that the first two terms sum to less than $`1/8`$, then take $`H`$ as above. The remainder is uniform in $`h`$.

Union bound (4) times $`2^{-m/2}`$ over the at most $`m^2`$ choices of $`s,h`$. Offsets and both answers are already included. Outside a fraction at most $`m^2 2^{-m/4}`$ of data, **every** returning path for **every** such choice and offset satisfies

```math
F\ge m/2\quad\Longrightarrow\quad
\text{more than }c\text{ crossings at this offset}. \qquad (5)
```

No extra factor for the number of paths or configurations appears. Only the data are random. The choice of path, menu, shift and offset may be adversarial after those data are fixed.

We will also need the linear scale. A path with at most $`L`$ moves through first arrival past $`x`$ has at most $`q(2L+1)g^{2L+1}`$ possible configurations there, since cells outside the common starting radius $`L`$ are unchanged. For a fixed $`s`$, configuration and certified answer, join any prefix reaching this configuration within budget to any suffix returning this bit from it. The cut is before reading the next bit. This gives a monochromatic rectangle in $`x,y`$ and hence data mass at most $`2^{-m}`$. Taking $`L=\lfloor\lambda m\rfloor`$ for sufficiently small fixed $`\lambda\gt0`$ makes $`2m q(2L+1)g^{2L+1}2^{-m}`$ exponentially small. Enlarge the exceptional set by that amount. Every returning path on the remaining data has $`M_s\ge\lambda m`$.

## Where determinism enters

Fix data outside the exceptional set and a selection as in (2). For each of the $`B`$ configurations after $`y`$ choose the least costly prefix among the selected paths arriving there. Replace all their prefixes to that configuration by this one. This is legal because the input prefixes coincide, the step into the cut has yet to read the selector and the entire work tape agrees. A suffix can make its original choices. Total costs can only decrease. Thus even guesses that use different histories to reach the same configuration give just one history per configuration for this lower bound.

Take $`h=\lfloor k/(4B)\rfloor`$. If $`h\lt H`$, the linear bound gives (2) with constant $`\lambda/(4H)`$. Otherwise fix **one offset** for all the paths just constructed. For a particular history the labels of $`x`$ and $`y`$ are fixed. Each $`x_i`$ has at most $`h`$ possible $`y`$ positions with its label. As $`s`$ ranges over the $`m`$ cyclic shifts, its partner visits every $`y`$ position once. Therefore the number of intact pairs summed over the selected shifts using that history is at most $`mh`$. This argument permits the history itself to depend on the data and on which set of shifts it serves.

Summing over the histories, at most $`Bmh\le km/4`$ pairs are intact across the $`k`$ matchings. At least $`k/2`$ of the shifts must have at least $`m/2`$ separated pairs. By (5) each such path crosses more than $`c`$ times at this offset. The expensive shifts can change with the offset.

Now sum across **all** $`w`$ offsets. A unit work-head move crosses exactly once in this sum. Writing $`C_{u,s}`$ for the crossing counts on the substituted paths, we obtain

```math
\sum_s M_s
\ \ge\ \sum_{u=0}^{w-1}\sum_s C_{u,s}
\ \ge\ wkc/2
\ \ge\ (\alpha\beta/64)\,m k^2/B .
```

The final inequality uses $`h\ge k/(8B)`$, $`w\ge\alpha h/2`$ and $`c\ge\beta m/2`$. This proves (2). Choosing a different sparse offset first on each run could have lost the common ownership argument. Likewise requiring all shifts to have the same full record would be unjustified. Only the prefix labels at a fixed offset have to agree.

## Checks and provenance

Run `python3 -B count.py` in this directory. It tests all $`4360`$ ownership partitions through $`m=4`$, all $`140346`$ nonempty product and shift cases through $`m=2`$, and every translated left projection with its largest compatible right projection for up to four matched coordinates. It checks pairs of profiles permitting adaptive choice between two histories and $`4900`$ relaxed tables for two offsets at $`m=4`$. The finite checks do not establish the asymptotic statement.

The function is an instance of the shifted inner product of [Krause, Savický and Wegener, ECCC TR99-011, just before Corollary 1](https://eccc.weizmann.ac.il/report/1999/011/download/#page=8), with a late unary selector. They already choose a shift separating many pairs for a fixed variable order. Their result is an approximation bound for ordered binary decision diagrams. The [fixed permutation argument](../tape-reuse-order/order.md) at `7537ff71260e96a50c3e106df94b4b73373e31ee` charges one order even on guessed paths. Here the history serving several continuations, combined with (3) and the sum over offsets, is essential. See also the [first-hour configuration comparison](../../reports/2026-12-27-064544-hour-01.md#how-much-can-a-guess-at-the-cut-buy) at `4ce444ab508fdede2fabcf888af3affed24cfc39` for a different suffix problem allowing free preparation. Our charge on the two data blocks includes their preparation. Priority is open.
