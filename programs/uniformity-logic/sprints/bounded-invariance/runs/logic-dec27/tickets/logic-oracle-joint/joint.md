# Two obstructions at one sparse recursive oracle

**Yes.** One membership oracle $A$ supports all three statements below. It is recursive and has only polynomially many members per word length.

A source description is a blank nondeterministic machine $M$ and an integer $`c\ge1`$. Write $`\ell(t)=\lceil\log_2(t+2)\rceil`$. A run qualifies if by its accepting time $t$ it has visited at most $`c\ell(t)^2`$ cells on each tape. Write $S$ for existence of a qualifying acceptance through unary $n$, $U$ for the same inclusive question without the cell test, and $E$ for acceptance at exactly $n$.

* One deterministic inspector decides $S$ in $`O_{M,c}((n+2)^{\sqrt c})`$ time with one membership query.
* For every deterministic inspector correct for $U$ there is one fixed source, with $c=1$, on which it needs at least $`2^{\lceil\sqrt{n-1}\rceil}`$ steps for **all sufficiently large** $n$. One inspector achieves $`O_{M,c}(2^{\sqrt n})`$ on every fixed source.
* One fixed machine $W$ works against **all** correct deterministic procedures for its exact slice. Every accepting run qualifies with $c=1$. Put $`N=2^k`$, $`L=k^2+k+1`$ and $`R=2^{k^2}`$. For each such procedure, on **more than half** the times $`N\le n\lt2N`$ in every sufficiently large block, the answer is no and the cost exceeds $`LR/16`$. Time $`O(LR)`$ suffices on the entire block. This applies to $E$ with or without the cell test.

Thus a uniform polynomial per description exists for the checked inclusive problem and fails in either of two directions. The different quantifiers are essential. Each individual inclusive slice has a first yes time or is empty, so it can be decided cheaply in isolation. A single exact slice need not have this property.

The [scale comparison](scales.md) gives the matching checked degree and distinguishes direct access from an additional inclusive service. For all results together use the enlarged event list described there when selecting the one table below. The [verification record](verification.md) separates the Lean results from the hand arguments and finite checks.

## Access, sources and the combination problem

All parties have direct membership access to the same $A$. Each ordinary tape is one-sided and initially blank with one head at cell zero. Inspectors also have ordinary input tapes. One joint transition reads and updates the scanned cells, moves each head by at most one or stays, and can append at most one bit to a pending query. A reply takes a further transition, clears the question and resets the query tape. Count the initial cells, query storage including any advance after the last bit, and destinations of terminal moves. A legal entry into a terminal state halts immediately. No illegal move is a run. There is no advice, time degree or extra query cap.

We use the source machines in the two assigned records, with a shift of three in the column indices. See [the column construction at 4e7190926](https://github.com/amcnamara/research-complexity/blob/4e7190926f5841639eacff992f2045ea54719a8f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-space/separation.md) and [the exact clock at 48158782d](https://github.com/amcnamara/research-complexity/blob/48158782d0045ccccb29f9754dafe1107c9b8ec3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-exact/exact.md). All oracle contents are chosen afresh.

Merely retaining a cheap true summary for unrestricted acceptance would decide $U$. Even after omitting it, two issues remain. A summary of a long computation must be insensitive to a new column word. Conversely, if column words are chosen after seeing exact rows, their locations could convey those rows to the exact inspector. We use a single kind of summary with two padding requirements. For the second issue, each column can activate at most one word, whose candidate position at every length is sampled independently of the exact rows. Only its activation length needs to be charged as information.

## One table of checked summaries

Reserve words starting with zero for raw data. With $`h=1\,\mathrm{enc}(M)\,\mathrm{enc}(c)\,\mathrm{enc}(n)`$, use $`\mathrm{enc}(z)=1^{|z|}0z`$ on binary strings, representing numbers in canonical binary. Use an effective explicit machine encoding. Allow only $`1\le c\le n+1`$ in canonical addresses. Put

```math
\begin{aligned}
b&=\min\{n+1,c\ell(n)^2\},\qquad K(b)=\lceil\sqrt b\rceil,\\[0pt]
P&=\max\{n+2,|h|,2^{2^{|M|}},2^{K(b)}\}.
\end{aligned}
```

The word $`h0^{P-|h|}`$ returns $S(M,c,n)$ relative to the completed oracle. The empty word, malformed words and unassigned words return no.

For each possible accepting time $`0\le t\le n`$, evaluate legal runs of exactly that duration using the **same final** cap $`\min(t+1,c\ell(t)^2)`$ throughout this trial. Discard an overflowing branch before using an oversized query. The minimum with $t+1$ is harmless by unit moves. The budget at a shorter prefix could be too small, and the budget at $n$ could be too large. Every necessary query has length at most $`b\lt P`$. Thus induction on length uniquely completes any raw data, recursively if the data are recursive.

Two consequences hold for **all** raw tables.

1. If they agree strictly below length $m$, the completions agree on every summary of length less than $`2^{K(m)}`$. Indeed such a summary has $b\lt m$, and the two completed oracles agree at all lengths below $m$ by length induction. This covers arbitrary nested and adaptive calls.
2. For $`T\ge2`$ let $`H=\lfloor\log_2 T\rfloor`$. At lengths through $T$, there are at most $2H$ candidate machine strings since $`2^{|M|}\le H`$. Also $`c\le b\le H^2`$ because of canonical clipping. The answers on each of the at most $`2H^3`$ pairs $`(M,c)`$ are determined by just one threshold, its first qualifying time, or none through $T$. This uses the test at the actual accepting time.

For $S$, clip the supplied coefficient to $n+1$. This changes no answer since all runs through $n$ use at most $n+1$ cells on each tape. The inspector prints the corresponding address and pays for one reply. Since $`K(b)\le\sqrt c\,\ell(n)+1`$, this gives the stated time for each fixed description. For $U$, choose $n+1$ unconditionally, giving $b=n+1$. Both costs include reading and counting unary input, binary header arithmetic and printing. A little-endian binary counter returning to its low end has linear total traversal cost over successive increments or decrements by the geometric sum of carries. The remaining arithmetic takes polynomial time in the bit length for fixed description. The large description padding is a computable fixed cost.

## The raw words

**Columns.** For each deterministic program $`I_i`$, enumerated without clocks starting at $i=0$, use the old machine $`M_{i+3}`$. It writes $`0\,1^{i+3}0`$, guesses a nonempty payload and on each write chooses whether to finish. It accepts precisely on a positive reply in the next step. A word of length $m$ therefore costs $m+1$ transitions. Its column starts with $0111$. Distinct columns are disjoint.

**Exact rows.** For $k$ above a fixed minimum $`k_0\ge128`$, including the endpoint, use the words $0xy$ with $`|x|=k`$, $`|y|=k^2`$ and $x$ **not** beginning with $111$. This gives $`7N/8`$ rows disjoint from all columns, even at a shared word length. The length $L$ identifies the width $k$. For each such row independently sample a bit $`b_x`$ and a uniform $`k^2`$-bit payload $`y_x`$, independently of the bit. Put

```math
r=k^{10},\qquad p=r/N,\qquad
\Pr[b_x=1]=p,\qquad
0xy\in A\ \Longleftrightarrow\ b_x=1\ \text{and}\ y=y_x.
```

This small bias will give sparsity. The exact machine $W$ itself treats **all** rows alike. At time $`n=N+\mathrm{val}(x)`$ it accepts iff some $0xy$ is present. The remaining eighth of times may therefore depend on columns. We make no prediction requirement on that eighth in the lower bound.

Here is the schedule from the pinned exact clock. The branch chooses $k$ and prepares ten timing tapes plus a copy in $2k+3$ steps, using endpoints at zero and $k+1$. A timing head receiving a signal moves toward its destination, or on already reaching it stays, reverses and passes a signal. Joint moves propagate simultaneous carries. One signal per step into the first head gives the first output of the last after $`(k+2)^{10}`$ steps. During this phase guess $x,y$ and prepare the question with a sentinel, a low-end tagged $k$-bit counter $u$ and $w$ unary marks. Set

```math
\begin{aligned}
H_0&=(k+2)^{10}+L+3k+7,\\[0pt]
n-H_0&=4u+v,\qquad 0\le v\lt4,\qquad w=2\,\mathrm{popcount}(u)+v.
\end{aligned}
```

Read $k$ from the copy, compute on $`O(k)`$-bit registers, and use two nested loops to prepare payload positions in order. The fixed $`O(k^4)`$ work including rewinds fits the timed phase for large $k$. Use the original sufficiently large minimum for the machine so that $`H_0\lt2^k`$, $`0\le u\lt 2^k`$ and all linear scratch bounds fit. Take $`k_0`$ at least that minimum. Copy the question, stay at its sentinel and receive the reply, costing $L+2$. Reject on no. On yes traverse the marks and stay once. A positive decrement clears the first one after flipping the low zeros, returning to the tagged low cell with two stays in total. It costs twice the number of trailing zeros plus two. Summing over positive values through $u$ gives $`4u-2\,\mathrm{popcount}(u)`$ by summing $`\lfloor u/2^j\rfloor`$ over $`j\ge1`$. Underflow costs $k+1$ including the final legal accepting stay. The total is $`H_0+4u+v=n`$. The copy and query use at most $`L+1\le(k+1)^2`$ cells each, the short delay at most $2k+4$, the counter $k+1$, and each timing tape $k+2$. Since $`\ell(n)\ge k+1`$, this proves qualification with $c=1$. The upper bound for this source reads the unary time and tests all $R$ payloads at cost $`O(L)`$ apiece.

## The column trials and what they can disclose

For $`m\ge256`$, put $`h_m=\lfloor\log_2 m\rfloor`$. For every $`0\le i\lt h_m`$ independently choose a uniform candidate $`Z_{m,i}`$ of length $m$ in column $i$ (machine $`M_{i+3}`$). Its payload has $`m-i-5`$ bits. All these choices are independent of the rows. Choose the actual members by the following increasing-length rule, initially with all columns empty.

1. At stage $m$ use the completed oracle with the **whole** exact-row table, previously activated column words below $m$, and no column words from $m$ on.
2. For each $`i\lt h_m`$ run $`I_i`$ on $`(M_{i+3},1,1^{m+1})`$ for at most $`2^{K(m)}-1`$ steps, all against that same provisional oracle. Remember the direct column probes, including future lengths, repetitions and timeouts.
3. If the trial answers no and column $i$ has never been activated, activate $`Z_{m,i}`$. Keep that word forever and never activate another word in this column.

This rule is defined even for tables on which some trial will fail to be preserved. Declare a **collision** at stage $m$ if any candidate there occurs among the direct column probes of stages through $m$, whether or not activated. Conditional on the entire exact table and the earlier candidates, these probes are already determined before the current candidates are inspected. There are fewer than $`mh_m2^{K(m)}`$ probe occurrences in all. The union bound over $`h_m`$ candidates gives

```math
\Pr[\text{collision at }m]
\le mh_m^2\,2^{K(m)+h_m+5-m}
\le 2^{-m/2}.
```

Indeed $`\log_2 m\le\sqrt m\le m/16`$ for $`m\ge256`$, and the base-two logarithm of the middle expression is at most $`4\log_2 m+\sqrt m+6-m`$.

**Replay in a collision-free table.** In a trial at $m$, every summary actually read has length below $`2^{K(m)}`$ and hence is unchanged by all subsequent column placements, including those at $m$. The exact table does not change. A direct column query of length $`j\ge m`$ cannot later turn positive, since the collision test at $j$ includes this trial. At shorter lengths the columns are already fixed. Induction on the actual transcript proves preservation through the stopping point. In particular an unasked branch of an adaptive computation cannot be the first difference.

If $`I_i`$ is correct for $U$, its column is never activated. The first activation would give it a preserved negative answer at a bound with an accepting run. So its answer is always no on this fixed source. Every sufficiently large $m$ includes this index. Any timely negative then would cause the first activation, proving the claimed eventual lower bound. The same argument uses just the soundness of the trial negatives. It does not require correctness on other inputs for that one-sided consequence.

**Information in the final columns.** Fix the whole candidate array, independent of all exact bits. For a time budget $T$ only columns with $`i\lt H`$ can have a member of length at most $T$. Given the activation length through $T$, or zero for none, all replies for that column are known. In particular we need no encoding of a very long chosen payload. The lengths may depend arbitrarily on the exact rows. This is why we charge them to the next count, even though they are generated by a deterministic rule. Picking the first unqueried payload instead could make the payload itself depend on those rows.

## Counting an exact inspector's successes

Enumerate all deterministic procedures on the fixed exact slice, including partial ones. For $`k\ge k_0`$ try the first $k$ of them. For a given procedure run the ordinary $`7N/8`$ inputs in the block, in order, on fresh tapes. Cap each at $`T=LR/16`$ steps. A Boolean answer within the cap predicts that row's bit. All other outcomes abstain.

Fix the candidates and the raw exact data outside this block. Simulate all summaries and column replies using a single bit string for the entire batch. In a predetermined order store one field per possible summary pair and one per possible column index through $T$. A summary field stores one plus the first qualifying time through $T$, or zero if there is none. A column field stores the activation length as above. A field of $H+2$ bits suffices. Ignore invalid addresses and answer no on malformed encodings. A fixed stream gives a deterministic simulation with only direct exact-row probes remaining. Its truthful choice reproduces the entire real transcript, including the program's adaptive choice of descriptions. The stream is solely a counting device. The inspector receives no auxiliary data.

With $`H\le 2k^2`$ the full budget fits, since

```math
s=(2H^3+H)(H+2)\le 54 k^8\le r/16.
```

Each direct question in this block requires $L$ fresh writes, so the number of these probes is at most $`Q=NR/16`$. There is no cap on queries other than their cost.

**Weighted count.** For $`0\lt p\le1/2`$, the probability that some $s$-bit stream yields at least $a$ predictions and no incorrect prediction is at most

```math
2^s(1-p)^a\left(1+\frac{p}{(1-p)R}\right)^Q . \qquad (1)
```

For a fixed stream, record the positions among $Q$ probes at which a **new row** first answers yes. At a previously hit row, the payload discovered on its first hit determines the answer. At an unhit row answer yes just at the recorded positions. This reconstructs the transcript across the whole batch. A set of positions inconsistent with the replay is discarded. If the set has size $q$, it forces $q$ distinct positive bits and $q$ payload values. Their joint probability is $`(p/R)^q`$. At least $`\max(0,a-q)`$ of the predictions concern other rows. Each specified bit has probability at most $1-p$. Ignoring the remaining constraints, including any negative probes, bounds the mass for this transcript by

```math
(p/R)^q(1-p)^{\max(0,a-q)}
\le (1-p)^a\left(\frac{p}{(1-p)R}\right)^q .
```

Sum over subsets of positions and streams to prove (1). This argument constrains independent raw coordinates after the transcript is specified. It never conditions those coordinates on the correctness of the stream. In particular no independence of activated columns or true summaries is presumed.

Declare such success bad for $a=N/4$. By (1), using $`p=r/N\le1/2`$, its probability per procedure is at most

```math
\exp\!\left(s-pa+\frac{pQ}{(1-p)R}\right)
\le\exp(r/16-r/4+r/8)=\exp(-r/16).
```

Also declare it bad if the number $X$ of positive ordinary rows exceeds $4r$. Since $`\mathbb E[2^X]=(1+p)^{7N/8}\le\exp(r)`$, the probability of this event is at most $`(\mathrm e/16)^r`$. Thus all exact bad events at width $k$ together have probability at most $`k\exp(-r/16)+(\mathrm e/16)^r\le2^{-k}`$ for $`k\ge128`$.

Outside the bad events, a correct procedure on this slice has fewer than $N/4$ timely outputs on ordinary rows once tested. More than $5N/8$ ordinary rows are slow. Even deleting all $`4r\lt N/8`$ possible positives leaves more than half the **full** block slow with answer no. This proves the quantitative exact obstruction.

## Making all choices recursively

We need one assignment of both the ordinary rows and the independent column candidates avoiding **both** families of events. The trials used the entire ordinary table as a parameter. This does not require an infinite computation.

* At stage $m$ all trials through this stage are finite. Their provisional summaries use only shorter words, and their direct probes have length below $`2^{K(m)}`$. Replaying these stages needs only finitely many ordinary coordinates up to that length and candidates through $m$. Even if a collision occurs, the activation rule used for later stages is still defined.
* A block test uses only the current ordinary rows, direct raw data accessible within $T$, and streams of a fixed finite length. It ranges over all streams, so no truthful future threshold or future activation needs to be computed to decide this event.

In particular each event has a computable finite support and rational probability, also after intersection with any prescribed finite assignment. The estimates above give a total bad probability less than one with a computable summable tail. For instance the collision majorant $`2^{-\lfloor m/2\rfloor}`$ gives a rational geometric tail when grouped in pairs.

Enumerate coordinates effectively in increasing word length with fixed tie breaking. For a prefix assignment $C$, write

```math
g(C)=\Pr[C]-\sum_F\Pr[C\cap F],
```

summing over the individual bad events. The empty prefix has positive value. Its analogue for any positive prefix is the sum of the values on its finitely many one-coordinate extensions. Test the children in parallel by taking longer finite sums, subtracting also the unconditional bound for the omitted tail. Take the first child certified strictly positive at the first successful precision. All finite intersections can be computed by finite enumeration. Some child is positive, so this procedure terminates at every step. An event holding on the resulting sequence would hold on an entire chosen prefix by finite support, forcing nonpositive value there.

Thus every ordinary bit and candidate is computable. Compute a column word by running the finite activation rule up to its length with the computable ordinary table. The provisional oracles in this replay use only already activated columns and the ordinary table. Complete the final oracle by length induction. This proves recursiveness without a feasible evaluation bound for the oracle itself.

At length $m$, ordinary members number at most $`4k^{10}=O(m^5)`$ if $m=L$ for a row width $k$, and zero otherwise. There are at most $`h_m`$ active column words for $`m\ge256`$ and none earlier. The summary pairs and bounds contribute $`O(m(1+\log m)^3)`$ potential addresses. Hence the oracle is sparse. The exact count and the column replay now hold on this **same** oracle.

## Scope and precedents

The quantitative content is the simultaneous pair of time bounds with their different fixed-source quantifiers. No independent verifications of the pinned tickets are presumed. The construction changes the oracle and retains their source schedules. It does not retain the earlier easy **unrestricted** inclusive service, whose presence would directly contradict the column conclusion.

[Baker, Gill and Solovay, Theorems 1, 3 and 5](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=4) supply precedents for inductive coding, sparse diagonalization and protecting earlier probes. [Allender, Theorem 1](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=9) counts accessible summary answers by a short vector. [Drucker, Theorems 1.1 and 1.4](https://arxiv.org/pdf/1005.0644#page=4) gives direct product and threshold bounds for independent inputs. Here (1) uses the simultaneous constraints imposed by a first hit on a rare positive row and its unique payload. No cited external theorem is required as a premise. These are oracle statements only. The argument does not transfer a lower bound to ordinary inspection or to a two-head evaluator.
