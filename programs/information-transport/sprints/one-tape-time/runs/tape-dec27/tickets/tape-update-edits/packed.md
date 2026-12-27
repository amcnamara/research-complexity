# Distinct edits on exact circuit membership inputs

**UPDATE · candidate.** For $`N=2^n`$, $`S\ge n^2`$ integral and $`S\log S=o(N)`$, some accepted input forces $`\Omega_M(S\log S)`$ different work cells to change **after** one freely prepared prefix. There is no movement restriction. Even allowing unlimited motion cannot reduce the order on this family. A matching walk on the family uses only fresh cells and $`O(S\log S)`$ movement, preserving exact decision on all continuations with unrestricted fallback cost.

The [old random rows](rows.md) behave differently. Their movement lower bound coexists with few edited cells. The source here has many incompatible continuations and a long interval of fresh data. The edit bound pays for retaining new information. It does not force the machine to rewrite its old data. The [joint bound](retention.md) also charges temporary changes needed to leave sparse data at the next cut.

## Exact claim

Use the deterministic [one-tape model](edits.md) with free arbitrary preparation depending on a fixed prefix and length. Every suffix of the stipulated length must be decided correctly from this **one** configuration. The input can pause, the work head has unit speed, all work through the final bit counts and there is no other answer. An edit counts a cell once if its symbol ever changes in the designated interval, even if restored. Include the transition advancing past the last bit of the interval. Use binary logarithms. Circuits have free inputs, output wire and fan-out, binary AND and OR, unary NOT, and either free or charged constants.

Use the packing parameters of [the earlier motion proof](../tape-update/motion.md) at `e734494c45afdea9f450269a8e95bd4110ac87fe`. Set

```math
\begin{aligned}
L&=\lfloor\log S\rfloor,\quad H=\lceil\log L\rceil,\quad
u=L-6H,\quad w=2^{3H},\\[0pt]
D&=w\left\lfloor\frac{S(L-10H)}w\right\rfloor,\qquad
m=2^{\lfloor\log(D/3)\rfloor},\qquad b=D-3m .
\end{aligned}
```

Eventually $`w\mid m`$, $`w\mid b`$, $`0\le b\lt3m`$, $`m=\Theta(SL)`$ and $`b+4m\le N`$. Draw independent uniform words $X$ of length $b$ and $`A,U,V`$ of length $m$ each. Define the fixed prefix and the three final blocks by

```math
P=X0^{N-b-4m}A,\qquad
P\,U\,V\,W,\qquad W=A\oplus U\oplus V .
\qquad (1)
```

Here the sum is bitwise exclusive-or. Present the full table in increasing binary address order.

**Theorem.** All words (1) are YES. There is a set of prefixes of fraction at least $`1-2^{-4SH}`$, determined by circuit membership alone, with the following property for each fixed exact deterministic machine and all sufficiently large $n$. Fix **any** such $P$ and any valid prepared configuration for it. On uniform $`U,V`$, except with probability $`2^{-\Omega(SH)}`$, the same run changes at least $`\delta_M h`$ distinct cells **during every contiguous interval** of $`UV`$ of length

```math
128SH\ \le\ h\ \le\ m ,
\qquad (2)
```

for a constant $`\delta_M\gt0`$. For each interval, start on first arrival at its first bit before testing it, and stop immediately after advancing past its last bit. The exceptional set can depend on the preparation and machine. No output, time limit or reset is imposed at these cuts. In particular take $`h=m`$ on $U$ alone. Through halt the edit set contains this many cells. Sets for separate intervals can overlap and are not added.

## Packing all the positives

Divide the first $b$ addresses and each of $`A,U,V`$ into aligned groups of $w$ consecutive table bits. Compute the $w$ indicators of the low $`\log w`$ address bits. Partition them into sets of size at most $u$ and precompute the OR of every subset in each set using at most $`\lceil w/u\rceil 2^u`$ additional gates and a shared zero. OR one such value per set for each arbitrary group of table bits. There are $`D/w`$ groups and each needs at most $`\lceil w/u\rceil-1`$ gates, for a total at most $`D/u`$ beyond the shared preparation.

For the first $b$ addresses, enable each group by its high-address indicator and OR the results, omitting this part for $`b=0`$. For this initial interval test the common leading zeros after rounding its number of groups up to the next power of two. A binary tree generates the remaining indicators with $`O(b/w)`$ gates. For each of the last four slots, use the same low $`\log m`$ address bits inside the slot. Combine groups for each of $`A,U,V`$ using the $`m/w`$ internal group indicators. Their three outputs at this address also supply $W$ with a constant number of gates. The four slot enables use the high address bits. Negations, enables and combining terms give the total

```math
D/u+\lceil w/u\rceil 2^u+O(n+w+D/w)\ \le\ S .
```

Indeed $`S-D/u\ge4SH/u`$, $`w=\Theta(L^3)`$ and $`2^u\le S/L^6`$. All terms after the first are $`o(SH/L)`$. This pays also for synthesizing a zero from an input and its negation if necessary.

## How many new histories have the same answer set?

Let $Y$ be the **entire** YES set at these parameters. For clarity the sharp leading term in its standard description count matters. Remove unused gates and visit predecessors from the output in a fixed depth-first order. Among at most $`2j`$ input slots of $j$ reached gates, $`j-1`$ discover new gates. The rest need at most $`j+1`$ references to numbered gates, inputs or the two constants. Types, flags, a direct output and the gate count take $`O(S)`$ more bits. This gives, allowing free constants for the upper bound,

```math
\log |Y|\le (S+1)\lceil\log(S+n+2)\rceil+O(S)
\le SL+O(S)\le D+12SH .
```

See the [DFS precedent](https://github.com/amcnamara/research-complexity/blob/6834c6d366f40fe5f3cc71faa2977f30c83aca84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber/rows.md) and [packed table precedent](https://github.com/amcnamara/research-complexity/blob/9556fa27c22bbd34ba6f0ed909e70d0e94fcf758/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/common.md). Distinct $P$ give disjoint sets of whole inputs and there are $`2^{D-2m}`$ of them. Call $P$ good when it has at most $`2^{2m+16SH}`$ YES completions. At most a $`2^{-4SH}`$ fraction can be bad.

Fix a good $P$. Write $`UV=pzr`$, with $`|p|=i`$, $`|z|=h`$ as in (2) and $`|r|=2m-i-h`$. Use the same $i,h$ throughout one test. For each fixed $p$, every $z$ has at least the sampled accepting endings

```math
E_{p,z}=\{r\,W(pzr):r\in\{0,1\}^{2m-i-h}\}.
```

These sets are **pairwise disjoint** as $z$ varies. Given $p,r$ and $W$, each hidden bit is recovered by the exclusive-or equation and its partner in the other data block. The two positions of one column in $`UV`$ are exactly $m$ apart. No interval of length at most $m$ contains both, including one straddling the join. In particular, after $U$ there are $`2^m`$ possible continuations in this sample alone. Each of $V$ and $W$ individually ranges over every word. Neither one is a prescribed copy.

Group $z$ for each $p$ by equality of their **full** sets of accepting endings. If a class has size $c$, every member accepts the union of its $c$ disjoint sampled sets. Thus the class contributes at least $`c^2 2^{2m-i-h}`$ words to the YES set under $P$. Contributions from different histories $`pz`$ are disjoint. No assertion that every sampled cross-splice is NO is needed.

For classes of size above $`2^{h/2}`$, each of their histories contributes more than $`2^{h/2}2^{2m-i-h}`$ YES words. Dividing the good-prefix bound by this price and then by the $`2^{i+h}`$ histories shows that their combined probability is at most

```math
2^{16SH-h/2}\le 2^{-3h/8}.
\qquad (3)
```

This estimate holds for the actual circuit predicate before any machine is chosen.

## Paying with actual changes

For each $p$, determinism fixes one complete entry configuration before the first bit of $z$. All choices of $z$ and all later bits use it. At the end of $z$ equal configurations give equal full accepting residuals by deterministic continuation on every ending, including unsampled endings. The input cursor is the same and no previous input symbol can be reread. No end configuration can depend on $r$ or $W$.

Apply [the first-change bound (1)](edits.md#statement) with $h$ new bits and unlimited movement. For $`e=\lfloor\delta_M h\rfloor`$, choose $`\delta_M`$ small enough that eventually

```math
c_M(e+1)\log_2\left(2+\frac h{e+1}\right)\le h/4 .
```

This is possible since $`x\log(2+1/x)\to0`$ as $`x\downarrow0`$. Thus for each $p$ there are at most $`2^{h/4}`$ cheap end configurations. Outside the large classes in (3), each accounts for at most $`2^{h/2}`$ choices of $z$. The cheap fraction here is at most $`2^{-h/4}`$, uniformly in $p$. Including (3), the probability of too few edits in this interval is at most $`2^{-h/4}+2^{-3h/8}`$. A union bound over at most $`(2m)^2`$ intervals proves the theorem.

**Movement comparison.** If travel in the interval is limited to $t$, one may use the smaller of $h$ and $t$ in the logarithm of the first-change bound. Counting only addresses within distance $t$ would give a price of order $`h/\log(2+t/h)`$ for $`t\ge h`$. The first-change argument removes the logarithmic discount even for arbitrary advice and unlimited stalls. Since $t$ moves reach at most $`t+1`$ cells, travel below $`\delta_M h-1`$ is also excluded on these runs.

## Sharpness on this law

An exact continuation with free preparation has $`O(m)`$ travel and at most $`3m`$ distinct edits on **every** sample from every $P$. In the preparation put the $m$ bits of $A$ along a marked strip with three **separate blank physical cells** at each column for the three incoming bits. Keep the prefix itself available. A finite alphabet suffices for nonblank codes of zero and one. Make one forward pass per block, walking back in between while the input waits. Append each new value to the corresponding unused field. At the third pass check the column equation, accumulating one failure bit. Delimiters specify the ends. If all checks succeed the circuit above proves YES. Otherwise all suffix bits are saved and the full input can be supplied to an arbitrary exact fallback. Walking between stored tracks costs nothing on the shortcut beyond the three passes and returns. No claim on fallback speed is needed. This is a common initial layout and an exact decision, with no fixed deadline. In particular it gives a matching upper bound for the chosen positive law at linear travel and at all larger budgets up to constant factors.

The number of distinct changes is here of the order of **new input entropy**. In fact the information required just for $U$ can be stored on new blank cells. There is no need to maintain a compulsory translated version of $A$ or to erase any initial copy. A copied block with matching reversal also costs linearly many edits by [the same counting bound](edits.md#tightness-and-controls) applied to its singleton residuals. Equation (1) here supplies many legal future pairs and proves separation for the entire exact predicate, without assuming singleton residuals.

## Which overwrites can be forced?

1. **Original data can always stay fixed.** At any designated free cut replace each prepared cell by a pair. The first holds the old contents forever. The second is blank until a simulated change, then holds a nonblank code for the current value, even on restoration. Simulate while parked on this second cell with the current value in the finite control. On arrival consult the pair, using the old value if the second cell is blank. Unit moves suffice with $`O(T+1)`$ travel for $T$ simulated moves, irrespective of stationary computation. The number of changed cells is exactly the original distinct-edit count. No cell nonblank at preparation ever changes. This is an alternative preparation at the designated cut, not a promise of such a layout at every later cut simultaneously.

2. **Polynomial movement does not force even a second edit of a cell.** Suppose a bound $t$ is available in preparation and consider runs with at most $t$ moves. Lay out the initial reachable interval of $`2t+1`$ cells and $t$ further blank copies of the same format with static delimiters. Use separate physical fields for each record's nonblank data code, current-head flag, departure value, next-head flag and processed flag. In the current copy keep the simulated head's working symbol in finite control through stationary steps. When it moves, write its departure value and mark the neighboring destination using unused fields. Copy the block left to right into the next block. For each element use the next unprocessed source and next empty destination, set the processed bit once and transfer the effective value and next-head flag in the control. Then seek the new head. Each source and destination is locatable by a linear scan from a marked boundary. The destination starts unused, and all temporary flags are in fresh cells. No physical symbol changes twice. Copies do not advance the input. A partial simulation spanning $T$ moves, $`T\le t`$, costs $`O((T+1)(t+1)^2)`$ moves. The stored value at the final head need never be written back after the answer. If $t$ is only a bound for selected paths, reserve the original tape too. On a further move one can resume an unrestricted simulation from the saved block, cached value, state and remaining input, using the original cells outside the interval. This preserves exactness on other paths. The construction can increase the number of changed cells. It separates that price from a demand to overwrite live data, and makes no linear-time claim. For the distinction between bounding updates and simulating the read-only portions, compare [On multiply-exponential write-once Turing machines, Theorem 2 and Lemma 3](https://arxiv.org/pdf/1407.7592#page=3). The block layout and work-move accounting here are a direct construction.

3. **Guesses and free lookups.** Before free preparation ends, a branch allowed to guess and validate an entire circuit can prelay its predicted suffix, checking agreement with the prefix. It needs zero edits on the successful forward comparison. Different branches need not use one layout. Even starting from a common layout, a nondeterministic path may choose its later actions using the future. In the proof the state after $z$ must be fixed before **any** ending, and the read-only jump must be fixed at each stalled crossing. A free persistent trie would also permit zero edits by putting the name in unbounded control. A [free walked lookup](../tape-update-transition/transition.md#controls-and-limit-of-the-conclusion) with constant tracks at width $`K=\lceil\log |Y|\rceil`$ can instead reuse a frame of $`O(K)`$ physical cells for all blocks, raw buffer, depth and prefix name. This observation concerns that relaxation, with $`K=\Theta(SL)`$ here by packing and counting.

**Limit of the argument.** At a fixed cut there are at most $`|Y|`$ live histories, plus a dead residual if needed. Neither this count nor its combination with [the configuration bound](edits.md#statement) can force a distinct-edit lower bound above order $`SL`$. Indeed for a data interval of length $h$ there are at most $`2^h`$ histories per starting past and at most $`2^{O(SL)}`$ live ones. With a travel budget of at least order $h$, an order $`\min(h,SL)`$ edit allowance already accommodates that many names numerically. This is a ceiling for a **single residual count**. It is no upper bound on the true resources of arbitrary exact machines. Adding edit counts for separate intervals requires proving that the changed locations are different. The theorem and controls do not give this premise. The next decision is whether one can force the use of disjoint new locations beyond storage of the new data, or price the repeated computation at the same ones. No total-time exponent gain or class conclusion follows.
