# Order alone can force quadratic work-head motion

**Candidate theorem.** Fix one pausable one-way binary input with a permanent end marker, one initially blank two-way work tape over a fixed finite alphabet and a single final decision bit. Each step sees the two current symbols, may update the current work cell, and moves each head by at most one cell. The finite control has no external clock or length. Let $`m\ge1`$, $`N=4m+1`$ and let $`P_m`$ be the coordinate permutation defined below. Consider exact recognition of the union of the words

```math
1^m0\, x\, P_m(x)\, x,\qquad x\in\{0,1\}^m.
```

For every deterministic decider there are constants $`b,d\gt 0`$ such that, for every sufficiently large $`m`$, at most a $`2^{-dm}`$ fraction of the seeds take at most $`bN^2`$ work-head moves **from the end of the header through halt**. There is a matching $`O(N^2)`$ time algorithm, including malformed inputs. Replacing the permutation by identity or reversal admits $`O(N)`$ time. Every coordinate occurs three times in each of the three languages.

The proof puts no restriction on encodings, the amount of duplication, when a comparison occurs or whether any individual comparison can be identified. It only observes the steps that advance the input and how the work head moves.

## The permutation

Use zero-based positions. Take $`k=\lfloor\sqrt{m/5}\rfloor`$, $`p=k^2`$, and grid points $`v=(a,b)`$ in row-major order on $`(\mathbb Z/k\mathbb Z)^2`$. For $`k=0`$ use identity throughout. Otherwise group the first $`5p`$ coordinates into consecutive bundles of five. Position $`5(ka+b)+j`$ is port $`j`$ of $`v`$. Send the bit at $`(v,j)`$ to $`(T_jv,j)`$ in the middle copy, where

```math
\begin{aligned}
T_0(a,b)&=(a,b),\\[0pt]
T_1(a,b)&=(a+2b,b), & T_2(a,b)&=(a+2b+1,b),\\[0pt]
T_3(a,b)&=(a,b+2a), & T_4(a,b)&=(a,b+2a+1).
\end{aligned}
```

The remaining coordinates stay put. All four nontrivial maps are invertible by subtraction. The same formulas work at every length and require just integer arithmetic on $`O(\log(m+1))`$ bits. Each seed bit still changes exactly three positions if flipped. The minimum distance is three.

## A cost of putting the copies in different orders

Give the data positions arbitrary labels. Labels may recur in disconnected intervals across all three copies. Require at most $`h=\lfloor p/2\rfloor`$ positions of each label, for $`k\ge2`$. Write $`A(v,j)`$ and $`B(v,j)`$ for the labels at the indicated **physical** positions in copies one and two. Let $`R`$ count adjacent label changes **inside** bundles of those two copies. Let $`F`$ count the pairs $`(v,j)`$ for which $`A(v,j)\ne B(T_jv,j)`$. Ignore the tail and the third copy in these counts.

**Order inequality.** Every such labelling satisfies

```math
R+F\gt p/20. \qquad (1)
```

Color each vertex $`v`$ by $`A(v,0)`$. At most $`p/2`$ vertices have any one color. Take the four forward edges from each vertex, indexed by $`1\le j\le4`$, and their reverses with multiplicity. This is exactly [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). We use the stated upper bound $`5\sqrt 2`$ on the second eigenvalue of the unnormalized adjacency matrix $`H`$. Write $`\gamma=8-5\sqrt 2\gt4/5`$.

For each color class $`C`$, the number of directed edges leaving it equals $`\mathbf 1_C^\top(8I-H)\mathbf 1_C`$. Subtract the constant component of the indicator to bound this below by $`\gamma |C|(1-|C|/p)`$. Summing gives at least $`\gamma p/2`$ directed edges with different endpoint colors. Thus the number $`E`$ of such **forward** edges is at least $`\gamma p/4\gt p/5`$. The reverse of each forward edge contributes the same indicator, including zero on a loop.

For a forward edge $`v\to u=T_jv`$, follow the labels

```math
A(v,0),\quad A(v,j),\quad B(u,j),\quad B(u,0),\quad A(u,0).
```

Different endpoint colors force at least one change along this list. The first and third comparisons cost at most the numbers of internal changes in the corresponding bundles. Each bundle appears four times, using bijectivity for destinations. The second comparison charges a split nonzero port once. The last charges a split identity port four times. Therefore $`E\le 4R+4F`$, proving (1).

For example, if groups of at most $`h/3`$ seed bits are kept intact across the three copies, then $`F=0`$ and their labels must change linearly often within the first two orders. This bounds even groups that need many disjoint intervals. For identity and reversal one can take consecutive groups of $`\lfloor h/3\rfloor`$ seeds and get only a bounded number of changes over the entire input for large $`m`$. Allowing splits trades off against changes exactly in the direction needed for the lower bound.

## What a short run reveals

We use the [global record from the preceding ticket](../tape-reuse/motion.md#one-record-for-the-run), at revision `597c14ed1efc2016ca3a85d33b982768adb7ea3b`. The new step is retaining the **order** of its labels. Here are the details needed to check the use of that record.

Drain unread input after an early answer with the work head stationary, preserving that answer. Start immediately after advancing past the header delimiter. This configuration is common for fixed $`m`$ and can contain arbitrary preprocessing. Let $`q`$ count states including draining and $`g\ge2`$ bound the work alphabet. Put $`n=3m`$. For a tile width $`w\ge1`$ and a crossing allowance $`c\ge0`$, put $`s=\lfloor n/h\rfloor`$ and $`r=c+s`$.

Partition the tape into tiles of $`w`$ cells. For each run with at most $`wc`$ unit moves, some shift has at most $`c`$ crossings because each move crosses in exactly one of the $`w`$ shifts. Choose such a shift. Assign an input advance to the tile containing the head **before** the step. Mark every $`h`$-th advance locally on each tile, counting across all returns. There are at most $`s`$ marks. A label is a tile and the number of marks previously made there. Each advance gets one label, of total capacity $`h`$.

An event is a crossing or a mark, counted once if simultaneous. Record the shift and the following list in chronological order.

* For each event save its type (left or right crossing with or without mark, or mark alone), post-step state, number of consumed input bits and the newly visible symbol, possibly the end marker.
* On a mark save the updated contents of the old tile and, if still there, the new head offset. Crossings determine the landing cell.

There are at most

```math
U=w(r+1)\binom{n+r}{r}(15q)^r(wg^w)^s \qquad (2)
```

records. With $`\ell\le r`$ events their input counts form a weakly increasing list in $`\{0,\ldots,n\}`$, giving $`\binom{n+\ell}{\ell}`$ choices. Each event has at most $`5q`$ type-state choices and three symbols. Only marks pay for tile contents. No durations are saved.

The record determines the visits between events, including their tiles, labels and consumed intervals. A visit ends **with** the event step. Include a final visit through halt, possibly empty. Each visit assigns one label to all of its advances, including the last. Deleting visits with no advances leaves at most $`r+1`$ constant pieces. Thus $`R\le r`$ on this record, including in the presence of pauses, returns and simultaneous events.

## Why each split fixes a bit

Among legal words sharing one record, pick an arbitrary donor for each label, using that donor throughout all visits to its tile with that label. Take the input coordinates of each label from its donor. This mixed word is also accepted.

Indeed, concatenate the chosen visits. If a visit takes the cursor from $`a`$ to $`b`$, its input reads lie in $`[a,b)`$ and possibly at $`b`$. At $`b`$ all donors agree by the event symbol or the final marker. This covers $`a=b`$ too. At entry each tile has the contents it has in its current donor at that boundary. Initially the tape is common. Only the active tile changes during the visit. Its donor can perform that visit exactly, while all other tiles remain unchanged in every donor. At a mark the saved updated tile allows a new donor for that tile. Crossings and marks fix the new control and head positions. The last visit only needs to halt with acceptance. This induction permits unequal durations and any amount of work after the input ends. The mixed run itself need have no speed guarantee.

If a split position took both bit values among donors, use one donor for its first label and the other for its second. The mixed input would give different values at the two copies of that seed bit. Since the header and length are fixed, no third copy could repair this. Exactness therefore fixes each of the $`F`$ distinct seed bits throughout the record class. That class has at most $`2^{m-F}`$ seeds. By (1) the uniform fraction with at most $`wc`$ moves is bounded by

```math
U\,2^{r-p/20}. \qquad (3)
```

This uses a single partition and a single run for each counted seed. No charges from different cuts or different witnesses are added.

## Choosing the two linear parameters

For $`k\ge2`$ we have $`5p\le m\lt 5(k+1)^2\le20p`$, so $`n\le60p`$, $`h\ge p/3`$ and $`s\le180`$. Set $`w=\lfloor\alpha p\rfloor`$ and $`c=\lfloor\beta p\rfloor`$ for fixed positive constants. Applying $`\binom{n+r}{r}\le(e(n+r)/r)^r`$ in (2) gives

```math
\limsup_{m\to\infty}\frac{\log_2 U+r}{p}
\le 180\alpha\log_2 g+
\beta\log_2\!\left(30qe(1+60/\beta)\right).
```

Choose $`\alpha`$ and then $`\beta`$ sufficiently small for the right side to be strictly less than $`1/40`$. This is possible since $`\beta\log(1/\beta)\to0`$. Eventually (3) is at most $`2^{-p/40}`$ and $`wc=\Omega(N^2)`$. This proves the theorem's lower bound. The same argument on the **first two** copies alone gives the corresponding bound for the two-copy equality test. It does not locate the movement before the third copy in the three-copy machine.

## Matching algorithms and the cut comparison

**Exact upper bound through the end marker.** Use the unary header to lay out $`m`$ cells with sentinels and store the three blocks on parallel tracks by forward sweeps, rewinding with input paused. Reject an empty header, missing delimiter, or any length discrepancy. At this point all data checks can still be pending. For identity use a direct comparison. For reversal, store the middle track in a backward sweep instead. Both cost linear time on every input.

For the hard order, regard each five consecutive cells in the core as one grid point with five slots. Compute the dimensions and mark the row boundaries. For instance, mark off $`5(2i+1)`$ further positions for successive $`i`$ starting at zero until the next group would overflow, retaining the last complete boundary. The number of successful rounds is $`k`$. Unary counters, a saved boundary and a moving position marker take $`O(m)`$ steps per unit by full sweeps, with $`O(m)`$ units including the failed round. Use the same budget to mark off rows of $`k`$ points, resetting a unary counter after each row. All auxiliary markers use a fixed number of tracks.

On a scratch copy of the first block do the following operations.

* For each column $`b`$, rotate its port-one entries down by $`2b`$ places and its port-two entries down by $`2b+1`$. For each row $`a`$, rotate its port-three entries right by $`2a`$ and its port-four entries right by $`2a+1`$.
* Mark the current column by one flag per row, advanced to the next column in a sweep. A row needs only its boundary markers and a flag. A unit rotation takes $`O(m)`$ time by remembering the final selected bit and sweeping in order with one bit of carry, even on a strided column. Use a unary tally for repetitions, increased by two for the next line. Copying or consuming a unit by full sweeps fits the same budget.
* There are $`4k^2-2k`$ unit rotations in total. They implement precisely the four forward maps. Identity ports and padding stay fixed. Compare the result to the middle track and the original to the last track.

Thus even including preparation the algorithm uses $`O(m^2)`$ time on a well formed input and $`O(N^2)`$ time overall. The linear controls and this algorithm all fit one tape with a fixed alphabet.

**All cuts agree up to separate reindexing.** Fix the header and length. A cut after $`t`$ data bits partitions the seeds by their prefixes and by their suffixes. The prefix equality relation is agreement on the first $`\min(t,m)`$ seed bits. The suffix equality relation is agreement on the last $`\min(3m-t,m)`$ seed bits. The first and last blocks alone imply both statements for every choice of middle permutation. Thus for each cut the bijections between occupied rows and columns sending each seed to itself are well defined. Extend them arbitrarily on unused rows and columns. The matrices coincide under these permutations, since the ones are exactly the prefix and suffix pairs produced by seeds. Cuts in the common header also coincide up to column reindexing. In particular, throughout $`m\le t\le 2m`$ there are $`2^m`$ nonempty residuals and an identity submatrix of that order.

The same correspondence matches the layered residual graphs if edge symbols are forgotten. Through the first block the extendible prefixes form the same binary tree, since future full copies distinguish first-block choices. Through the middle each live state has just one live successor and retains the seed. In the last block suffixes coalesce according to the remaining seed tail, in the same way for all three orders. Dead states behave identically.

**Where the older count loses the order.** The unrestricted box statistic from [the earlier finite criterion](../tape-reuse/motion.md#a-finite-criterion) is zero for every $`h\ge3`$. Group each triple into one part, independently allowing `000` and `111`. That single product gives the entire legal data set. For $`h=1,2`$, even the factor $`(15q)^s`$ in (2) exceeds $`2^m`$. The improvement in (3) comes from the event bound on label changes. One can still apply the earlier catalogue obstruction to a bound using only the largest box among partitions with at most $`r`$ changes. A heaviest singleton fits on consecutive chunks, and each missing-edge box of the [chunk trie](../tape-reuse/motion.md#distance-and-limits) uses those same chunks with at most $`s`$ changes. This observation limits that record count on sparse catalogues.

## Polarity and guesses

For a nondeterministic recognizer of the displayed language, charge **from the blank start**. Keep the fixed header in the visits and event counts, now with $`n=N\le 81p`$. Labels restricted to the data still meet (1). All donors have the same header, and pasted visits can follow their original choices. Choose one fast accepting path per seed admitting one. Using $`s\le243`$ and replacing $`60`$ by $`81`$ and $`180`$ by $`243`$ in the parameter choice gives the same exponential estimate. Thus on almost every legal input **every** accepting path costs quadratic movement in total. The deterministic post-header conclusion uses the common configuration and would need extra justification for guesses made before that cut.

For the complement there is a linear-time nondeterministic witness. Count the header in binary, least significant digit at a fixed home cell. Missing delimiter and empty header are accepting defects. Given $`m`$, guess a first-copy index in $`[0,m)`$ and choose the second or third copy. Compute the corresponding target position using the formulas above. Guess only a bounded number of digits and discard out-of-range guesses. Compute all three gap lengths surrounding the two selected bits before reading the data. Ordinary binary arithmetic including integer square root by binary search takes $`(\log(m+1))^{O(1)}`$ time on one tape, hence $`O(m)`$.

Store the three countdowns on separate tracks at home. Consume the indicated gaps and compare the two selected bits, retaining the first in the control. Detect gap exhaustion by underflow on a trial decrement with the input held still, using a marked high end. On the two selected bits advance separately. Accept a length error or a mismatch. Every valid guess checks the total length. A counter with $`t`$ unit updates and maximum width $`L`$ costs $`O(t+L)`$ steps. Carries or borrows of length at least $`i`$ occur at most once per $`2^{i-1}`$ updates up to rounding, and returning home doubles the travel. This applies to the header increments and to partial gaps on short malformed words. Extra input can be drained. All paths cost $`O(N)`$ even without a supplied length. Exact deterministic complementation still has the lower bound on the original legal words.

## Checks and antecedents

Run `python3 -B order.py` here. It checks all cut projections and two implementations of the permutation for $`1\le m\le500`$. It exhausts $`327680`$ pairs of binary label assignments on two small cyclic port systems and all $`678570`$ partitions of the eleven slots in the local edge argument. It checks the weak expansion bound of $`2/5`$ outgoing edges per vertex of a set for all nonempty subsets of size at most half at $`k=2,3,4`$, including multiplicity. These are finite tests. The general expansion input is the cited theorem.

The starting [three-block comparison](../tape-reuse/separation.md) at `a0a78e5dec2e25be18dbdce87ee37973d6456c65` used distance amplification. Relevant earlier work includes [Maass, pp. 677–678 and `3](https://igi-web.tugraz.at/PDF/25.pdf#page=3), [Galil, Kannan and Szemerédi, Theorem 2](https://doi.org/10.1016/0022-0000%2889%2990036-6) on graph separators and simulation, and [Dvir and Wigderson, Corollary 1.5](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=5). The graph approach and quadratic simulation bounds have substantial precedent. The claim here concerns the fixed middle permutation, movement on the uniform legal slice, and the matching control languages. Priority for this precise formulation is open.
