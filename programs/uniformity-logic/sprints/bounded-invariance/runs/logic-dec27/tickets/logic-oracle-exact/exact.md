# One oracle separates exact and inclusive bounded acceptance

**Yes.** There is a recursive membership oracle $A$ and one fixed blank nondeterministic machine $W$ with the following properties.

* One deterministic inspector, on a machine description $M$ and unary $n$, decides whether $`M^A`$ has an accepting run through time $n$. It uses one query and time $`O_M(n+1)`$. There is no space restriction on $M$.
* For $W$, deciding acceptance at **exactly** $n$ is outside deterministic polynomial time even with direct access to $A$. Every accepting run of $W$ at time $t$ visits at most $`\lceil\log_2(t+2)\rceil^2`$ cells on each tape, including query storage. Thus the same hard slice works with or without that test.
* Quantitatively, put $`N=2^k`$, $`L=k^2+k+1`$ and $`R=2^{k^2}`$. For **each** correct deterministic procedure on this fixed slice, in every sufficiently large interval $`N\le n\lt 2N`$, more than half of the $N$ inputs cost more than $`LR/16`$ steps. Exhausting the row of $R$ candidates costs $`O(LR)`$ on every input in that interval.

The same ordered transition table has both an exact and an inclusive interpretation. No machine or inspector is given a time degree, advice or an extra query-length bound.

The [comparison with Allender](prior.md) derives the qualitative distinction from earlier results and shows how to retain a double-exponential collapse in the quantitative construction. See also the [sharp number of inclusive targets](targets.md), the [boundary just above logarithmic space](spacing.md) and the [verification record](verification.md).

## Oracle format

Each machine has finitely many initially blank one-sided tapes, one head per tape at cell zero. One joint transition can read, write and move by one or stay on the ordinary tapes and append at most one query bit. A separate reply transition clears the query tape. All machines use the same membership set. A halt occurs on entry into a legal terminal state. Illegal moves cannot yield a run. Count the initial cells and the destinations of terminal moves. An inspector also has ordinary input tapes.

Raw words have the form $`0xy`$, where $x$ has $k$ bits, $y$ has $`k^2`$ bits, and $`k\ge K`$ for a fixed large constant to be specified. The length determines $k$. Each row $x$ has a bit $`b_x`$ and a string $`y_x`$. Put

```math
0xy\in A\quad\Longleftrightarrow\quad b_x=1\ \text{ and }\ y=y_x .
```

Even a zero row can have a designated string, which has no effect on membership. The bits and strings will be chosen together.

For a valid binary machine code $M$ of length $d$ use the canonical word

```math
1\,1^d0\,M\,0^{2^{2^d}}\,1\,1^m
```

for its inclusive question through $m$. Store the true answer relative to $A$ itself. The empty word and all other words answer no. A computation of at most $m$ transitions only asks words of length at most $m$, strictly shorter than this code. Length induction therefore gives a unique completion of every raw table. It is recursive for a recursive table, by finite simulation and recursion on word length. The inspector prints the fixed prefix, copies the unary bound and pays for the reply. The large prefix is a computable constant for each fixed machine.

Two limitations on the information in these words will be important.

1. In $T$ steps all accessible codes have $`2^d\le\log_2 T`$. There are at most $`2\log_2 T`$ possible descriptions, even taking the union over all runs with this budget. This is a consequence of the address format and charged writes.
2. For a given description the replies are a single threshold, its first accepting time, or always no. All later accepting times of this same machine leave the threshold unchanged. This holds even if that machine makes adaptive calls to other coded words.

## One source with an exact clock

For every $`k\ge K`$ and $k$-bit string $x$, write $`n=2^k+\mathrm{val}(x)`$. The machine below realizes

```math
W^A\text{ accepts at exactly }n\quad\Longleftrightarrow\quad b_x=1.
```

It has no accepting runs below $`2^K`$. It receives no input bound. Each branch first chooses $k$ and $x$, and guesses $y$ for the query $`0xy`$. Branches follow a fixed schedule apart from the final variable delay.

**Setup.** Use ten timing tapes and one auxiliary copy. Write their left markers at zero and move right. Choose $k$ by writing $k$ unary marks moving right, write a right marker at $k+1$ moving left, return across the $k$ marks, and stay once at the left marker. These are $`2k+3`$ transitions. Use finite control to require $`k\ge K`$. A branch that never ends its choice does not accept.

**Timed preparation.** Give this phase exactly $`(k+2)^{10}`$ transitions. Initially each timing head points right from its left marker. The first gets a signal every step. On a signal a head moves one cell toward its destination, except that if already at its destination it stays, reverses direction and signals the next head. Heads without a signal stay. The joint transition uses all scanned symbols, so carries to several heads can occur in one step. Each head passes one signal per $k+2$ incoming signals. The first signal out of the tenth ends the phase.

On the other tapes perform the following work, idling on completion. Put

```math
\begin{aligned}
H(k)&=(k+2)^{10}+L+3k+7,\\[0pt]
n-H(k)&=4u+r,\qquad 0\le r\lt 4,\\[0pt]
w&=2\,\mathrm{popcount}(u)+r .
\end{aligned}
```

Prepare the entire query on one ordinary tape followed by a sentinel. Prepare $k$ low-bit-first binary digits of $u$ on another, with cell zero tagged and a sentinel at $k$. Prepare $w$ unary marks and a sentinel on a third. Position each of these heads at zero before the phase ends.

These operations have uniform finite implementations. Read $k$ from the auxiliary tape, guess the $k$ bits of $x$ and assemble the numeral $1x$. Binary arithmetic on $`O(k)`$ bits computes the fixed powers, subtraction and division by four. A pair of loops guesses the $`k^2`$ remaining query bits, one per position. Even allowing a full linear scan for each bit and schoolbook arithmetic, $`O(k^4)`$ steps suffice. Apart from the three prepared tapes and the timers, use $`O(k)`$ cells per tape. The arithmetic and copy routines can be fixed **before** the minimum $K$ is set. Choose $`K\ge64`$ so that for every $`k\ge K`$, $`H(k)\lt 2^k`$, the work finishes within the phase, and all linear tape bounds fit in $`(k+1)^2`$ cells. Such a computable constant exists from the fixed loop bounds and exponential domination. Consequently $`0\le u\lt2^k`$. An unfinished preparation at timeout must reject.

**Issue and delay.** Copy the $L$ bits in $L$ steps. At the sentinel take a stay transition into the query state. Use one reply transition. Reject on no. On yes, traverse the $w$ marks, then take one stay at their sentinel to start decrementing $u$.

At a positive value $v$ scan the low zero digits, turning them to ones. At the first one write zero and stay to start the return. Move left back to the tagged low cell, then stay once to start the next decrement. Thus the cost is $`2\nu_2(v)+2`$, where $`\nu_2(v)`$ counts the trailing zeros. At value zero traverse all $k$ zeros and accept by a final stay transition at the sentinel. This last underflow costs $k+1$ even when the initial value was zero. Since $`\sum_{v=1}^u\nu_2(v)=\sum_{j\ge1}\lfloor u/2^j\rfloor=u-\mathrm{popcount}(u)`$, the total is

```math
\begin{aligned}
& (2k+3)+(k+2)^{10}+(L+2)+(w+1)\\[0pt]
&\qquad {}+4u-2\,\mathrm{popcount}(u)+(k+1)\\[0pt]
&=H(k)+4u+r=n .
\end{aligned}
```

The coefficient of each power of two in the floor sum follows by summing its lower powers. The unary delay compensates for the digit-dependent decrement cost. This gives a distinct time for every row with no gaps or collisions.

The copied question and query storage each visit at most $`L+1=k^2+k+2\le(k+1)^2`$ cells. This includes a possible advance after the last emitted bit. The timing tapes visit $k+2$, the countdown visits $k+1$, and the short delay visits at most $2k+4$. No head crosses a left marker. All accepting terminal moves stay. As $`\lceil\log_2(n+2)\rceil\ge k+1`$, the per-tape claim follows with $c=1$.

For the matching time upper bound on this slice, recover the row from the binary form of the unary bound and test all $R$ possible payloads by membership. Generating, writing, and resetting each costs $`O(L)`$. This also gives a direct check on the scale of the lower bound.

## Counting a block of predictions

For the existence argument, provisionally take the pairs $`(b_x,y_x)`$ independent and uniform over the $2R$ possibilities in each row. We will remove this randomness effectively.

Run a deterministic procedure separately on the $N$ times in a block, in increasing order, stopping each after a prescribed number of transitions. Count a returned Boolean as a prediction and a timeout or missing answer as an abstention. It may make direct membership calls. To treat the comparison with reductions at the same time, we also enumerate programs that can ask for inclusive answers on machine codes and unary bounds with charged writes and one reply step.

Simulate all coded replies by a string of $s$ bits shared across the block. This is a counting device only. For each fixed string the simulator is deterministic and uses no information from the oracle except **raw** probes. The string can describe thresholds as follows.

* Begin with two positive field widths, each written in unary followed by a zero, one for coded membership and one for additional inclusive calls. Keep a separate dictionary for each kind.
* At the first occurrence of a description in its dictionary read one field of that width, in order of encounter across the block. A zero means all replies are no. A positive value is one plus a threshold. Later queries reuse the field by comparison with their bound. Default to no on a missing field or a malformed stream.
* On a real batch, for each dictionary take $B$ to be the largest bound actually asked, or zero if unused. Width $`\ell(B)=\lceil\log_2(B+2)\rceil`$ suffices. Record zero if there was no yes, otherwise record one plus the true first accepting time. This time is at most $B$. Pad the stream to length $s$ if necessary.

The stream need not name the descriptions. Induction on the actual transcript reconstructs the first encounters in order, including targets chosen from previous replies. The procedure itself never receives this string.

**Counting lemma.** If the entire batch uses at most $Q$ direct raw probes in the current block, the probability that **some** $s$-bit string gives at least $a$ predictions, all correct, is at most

```math
2^{s-a}(1+1/R)^Q. \qquad (1)
```

Fix all raw data outside the block that could be queried, and fix a string. Record the positions of the first positive probe in each distinct row that is hit. Repeated probes to an already hit row are answered using the unique marked payload learned at that first hit. On any other probe in the block answer yes at recorded positions and no elsewhere. Thus a subset of $h$ positions among $Q$ determines the transcript, even across restarts. An unused position or inconsistent record can simply be discarded.

If the transcript predicts at least $a$ bits correctly with no errors it fixes at least $a$ of the $N$ row bits. The $h$ first hits fix $h$ independent payload coordinates as well. At most $`2^{N-a}R^{N-h}`$ block assignments are consistent. Dividing by $`(2R)^N`$ and summing over position sets gives $`2^{-a}(1+1/R)^Q`$. Taking the union over strings gives (1). This count places no independence assumption on actual summary replies. The chosen string may depend on the entire table.

## Two tests on the same table

Enumerate all deterministic programs, including partial ones, with the interfaces above. At block $k$ test the first $k$ programs. Use fresh input and work tapes on each execution. For each program the following two events are bad.

1. **Many quick correct answers.** With time limit $`T=LR/16`$ on each input, some stream of $`s=N/4`$ bits gives at least $`a=N/2`$ predictions and no errors. A raw question in the block costs at least $L$ transitions, so $`Q=NR/16`$ suffices. By (1) and $`(1+1/R)^R\le4`$ the probability is at most $`2^{-N/8}`$.
2. **A short description of all answers.** With time limit $`R/N`$ per input, some stream of $`s=N-4k`$ bits gives all $N$ correct answers. Even counting one probe per step gives $`Q\le R`$. By (1) this costs at most $`4\cdot 2^{-4k}`$ in probability.

The elementary bound used here follows, for example, by raising $`1-1/(R+1)`$ to $`R/2`$ and using Bernoulli's inequality, then taking reciprocals and squaring. Both tests are finite. Each event depends only on raw choices at finitely many lengths bounded by the trial time, together with the current rows. Even probes into much later blocks are allowed. The simulator supplies the coded replies from the string, so testing a bad event never requires evaluating an unknown future summary.

## A recursive choice, with no gaps between blocks

The sum of the bad-event probabilities at block $k$ is at most $`k(2^{-2^k/8}+4\cdot2^{-4k})\le 2^{-k}`$ for $`k\ge K`$. This gives a computable tail estimate. To select the entire raw table, enumerate its rows by length and then lexicographically. For a finite assignment prefix $C$ use the quantity

```math
\mu(C)-\sum_E\mu(C\cap E),
```

where $E$ ranges over the individual bad events and $`\mu`$ denotes the independent product probabilities. Only finite rational calculations and the tail estimate are necessary. The empty prefix has positive value. The finitely many one-row extensions have values summing to that of the prefix. At least one therefore has positive value whenever the prefix does. To find one, compute the partial sums through successive blocks for all children and subtract the known tail bound as well. Choose the first child certified positive at the first successful precision. Each finite intersection can be computed by exhaustive finite enumeration. Strict positivity of some child guarantees termination.

No bad event can hold on the resulting table. Its finite support would eventually lie in a chosen prefix contained in the event, forcing nonpositive value. Each row is computable by running this selection up to the row. This proves recursiveness, without a feasible time claim for the oracle itself.

## Direct access still costs time

Take any correct direct inspector for the exact slice. For large $k$ it is one of the first $k$ programs. In the first test, $`T\le 2^{2k^2}-2`$, so at most $`4k^2`$ coded descriptions are reachable. The first width is at most $`2k^2`$, the unused second width is one. The entire truthful stream, including the width prefix, costs at most

```math
8k^4+2k^2+3\le N/4 .
```

If at least half the inputs finished by $T$, every timely prediction would be correct. This is the first forbidden event. Hence more than half require more time. The cap here is a test of speed applied to arbitrary programs. It is never a promise imposed on the inspector.

The second forbidden event measures how many additional descriptions can be useful. In particular, direct oracle access cannot repair a reduction limited to a fixed finite set of inclusive targets. The [full comparison](targets.md) gives a matching construction when the target set grows.

## Context

The [SYNTH comparison](../logic-synth/queries.md) at `2d2007f1d19360a774cab8338d975a820f031717` explains the finite-target distinction for ordinary exact and inclusive problems. [Chen and Flum, Theorem 2 and Lemmas 4–5](https://shelah.logic.at/files/95653/953.pdf#page=277) and [Chen, Müller and Yokoyama, section 3.2, equation (2)](https://doi.org/10.1017/jsl.2024.44) use exact accepting times to encode a binary input. The clock here makes the time the input numeral itself at every large size, with charged queries and a per-tape bound.

Compare [Baker, Gill and Solovay, Theorems 1 and 3](https://doi.org/10.1137/0204037) on recursive coding and unseen words, and [Drucker, Theorem 1.1](https://arxiv.org/pdf/1005.0644#page=4) on many independent query problems. Estimate (1) is an elementary count specialized to at most one positive site per row. No external theorem is used as a premise. The result concerns one oracle. It proves no ordinary separation and makes no two-head simulation claim.
