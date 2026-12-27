# One recursive oracle for every unbounded space ratio

**Yes.** The oracle can be chosen before the space policy. The conclusion holds even for noncomputable policies. The same fixed template defeats a given purported inspector for every policy of unbounded ratio on which that inspector is polynomial on the template.

The proof uses three steps. The [component lemma](component.md) transfers many short accepting paths to a random colorable graph. The [history lemma](refresh.md) handles adaptive choices of those paths. [Choosing recursive data](#choosing-recursive-data) protects the resulting answers for every later decision, so the [final time argument](#why-every-spike-policy-fails-on-the-same-oracle) can use spikes that are learned arbitrarily late.

See the [adverse controls](controls.md), [verification and open checks](verification.md) and [source comparisons](prior.md).

## The precise quantifiers

Keep the [pinned interface](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/cubic.md#model-and-quantitative-statement). A nondeterministic source with an explicit transition list starts blank with ordinary one-sided tapes, heads at zero, moving at most one cell per step. A single unreadable append-only query tape takes at most one bit per step. A separate charged transition submits the word for a membership reply and clears the tape. There is no feedback about its length. Nondeterminism is allowed while writing. Acceptance halts.

Put $`L(t)=\lceil\log_2(t+2)\rceil`$. For a function $s$ let $`S_s^A`$ on $`(M,c,1^n)`$ ask for an accepting branch at some actual $`0\le t\le n`$ meeting two bounds throughout that branch.

* Each ordinary tape visits at most $`c s(t)`$ cells including its origin and any terminal move.
* All submitted words and pending prefixes, including the unfinished word at acceptance, have length at most $`cL(t)^2`$.

Here $c$ is a positive integer in the description. Reject malformed inputs. Both bounds use the **final** $t$. Inspectors are deterministic and exact, with the same charged membership interface and no further space or query bound. Polynomial time per description allows arbitrary dependence of the entire polynomial on $`(M,c)`$.

There is a recursive $A$ with one polynomial-per-description inspector for $`S_{L^2}^A`$. For **every** integer function $`s\ge L^2`$ with unbounded $`s(t)/L(t)^2`$, there is no such inspector for $`S_s^A`$, even if chosen separately for that $s$. Indeed for each deterministic program $`I_i`$ there is a fixed $`(M_i,c_*)`$ such that if $`I_i`$ is correct on this slice for any of these policies, then the slice is all no and $`I_i`$ has superpolynomial running time there.

The [individual separations](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/boundary.md#unbounded-ratios-including-rare-spikes) selected an isolated large time by evaluating the proposed policy. We cover **all sufficiently large times**. There is no policy input, test for totality, or wait for a computation to supply the next spike.

## Data and time windows

List deterministic oracle programs $`I_i`$ effectively from index zero without clocks. Use blocks indexed by
```math
b\ge b_0,\qquad 0\le i\le b,\qquad 4\le d\le b,\qquad
m=2^b,\quad H=dm,\quad T=2^H,\quad n_b=2^{3m}.
```
Here $`b_0\ge64`$ is an absolute effective constant. Order blocks by increasing $H$, with fixed lexicographic ties. All initial segments are finite and effectively listed. Use the [component parameters](component.md#parameters-and-statement) including $`k=8d^2+3`$ parts and $`D=2^{m^2}`$ labels per part.

A graph word is
```math
0\,1^b0\,1^d0\,1^i0\,u\,v\,x\,y .
```
Part indices $u,v$ are $m$-bit fields in increasing order from zero. Each label $x,y$ occupies $`m^2`$ bits. The length is
```math
\ell=2m^2+2m+b+d+i+4,\qquad 2m^2\le\ell\le3m^2\le H^2.
```
One word represents each cross edge. Malformed or unused addresses answer no.

Each block has two possible graphs. Its **off** graph is $`(k-1)`$-colorable. Its **on** graph adds an isolated transversal clique on formerly inactive vertices. The [choice of the graphs](#choosing-recursive-data) will make each switch invisible to all experiments through its own time cap. First specify what those experiments ask.

### A single machine per column

The fixed template $`M_i`$ guesses legal $b,d$ and one label for each of the $k$ parts. Store the entire list, check every pair by writing the appropriate word deterministically, and reject on any missing edge. Guessing, scans, appends and replies are all charged. After success allow acceptance on any step of a **bounded** waiting routine. Require that on successful guesses

1. every integer time from $`2^m`$ through $`2^{2m}`$ is available for acceptance,
2. no branch for that block accepts later than $`n_b`$,
3. through acceptance every ordinary tape uses at most $`C d^2 m^2`$ cells for a fixed absolute $C$.

Here is one implementation. Guess $b,d$ in unary, checking the fixed lower bound and $`i\le b`$ by finite control. Form $m$ in unary by doubling $b$ times, then generate the field lengths by nested scans. Store each label with a delimiter. The list needs at most $`k(m^2+1)+2`$ cells. Separate tapes for field copies, loop counters, addresses and fixed markers fit within the third bound after allowing for origins and turnarounds. The column prefix can be emitted from control. Use fixed-width loops including when labels have leading zeros. All work before the wait, including setting up its counter, takes a fixed polynomial in $m$ since $`i,d\le b\le m`$. In particular, even a whole list scan per pair is polynomial. The lower bound $`b_0`$ can be tested while guessing $b$, by a chain of control states, with no timing overhead depending on the size of that chain.

Use a binary countdown from $`2^{2m}`$ with $2m+1$ bits, rejecting on exhaustion unless acceptance was chosen. Each decrement takes at least one and at most $`O(m)`$ steps by scanning and returning to the low bit. Provide a nondeterministic transition to acceptance instead of **every** step in the countdown, with heads stationary on this transition. There is no divisibility restriction on the possible stopping times. Choose $`b_0`$ large enough that setup costs less than $`2^m`$ steps and the whole run costs at most $`2^{3m}`$. An effective choice follows by bounding the fixed scan loops by monomials and comparing each to powers of two beyond its increasing-ratio threshold. This yields all three requirements.

Fix an integer $`c_*\ge\max\{3,C\}`$. In particular, if the block is on, any $`t\in[2^m,2^{2m}]`$ with $`s(t)\ge d^2 L(t)^2`$ supports a qualifying acceptance. Indeed $`L(t)\ge m`$, which pays for both the questions and the entire workspace at the final time. Conversely any acceptance on any branch requires an on block in column $i$ and occurs by that block's $`n_b`$. The proof does not require a lower bound on the time of the earliest possible acceptance.

## The only summary tag

Words beginning with one may code the square problem. Use a canonical header $F$ with leading one, the machine and binary $c,n$ in fields $`1^{|w|}0w`$, followed by zero padding. Set
```math
s_0=cL(n)^2,\qquad e=\lceil\sqrt{a_M s_0}\rceil,\qquad
\lambda=\max\{n+2,2^{|F|},2^e\}.
```
Choose a computable positive integer $`a_M`$ so $`a_M s_0`$ bits name an ordinary configuration, two times at most $n$, and special start and finish states. Fixed tape-symbol fields and a head flag on each of the first $`s_0`$ cells of each tape suffice since $`s_0\ge L(n)`$.

At length exactly $\lambda$ store the actual square answer. For any fixed graph data this definition is recursive in address length. Enumerate branches separately for each final time $`t\le n`$, imposing its two ceilings throughout. No word submitted by the source can have length greater than $`n\lt\lambda`$. Each fixed description gives polynomial padding in $n+2$, so a single inspector computes and writes the address and returns its answer in polynomial time on that slice.

For a cutoff $`T=2^H`$ fewer than $T$ summary addresses have length below $T$ by the header charge. In increasing length order they ask adaptive questions of exactly the type in the [history lemma](refresh.md). In detail,

* A candidate at any such address has $`a_M cL(n)^2\le e^2\lt H^2`$ and $`n+2\lt T`$. It may discard overlong branches before looking up the offending word. Thus **all raw graph words needed by these summaries have length at most** $`H^2`$, even under repeated earlier calls.
* With earlier replies fixed, take the program from the [pinned reply construction](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/cubic.md#from-replies-to-transitions). In one transition simulate an arbitrary stretch through the next reply. The clear tape at each join allows state names to carry just the ordinary configuration, elapsed time and proposed final time. Give that transition its signed literal if querying the selected block, and otherwise use a constant response. Fold the choice of final time into the first stretch. Check the initial positions and every move inside the initial cell intervals at that final time. With one-sided unit moves this enforces the visited-cell count globally. Check each submitted length and the unfinished word in the terminal stretch ending at exactly the proposed time, including initial acceptance and acceptance on a reply. Enforce halting. There are at most $n+1$ stretches, with empty final stretch allowed. Pad to $T$ by free steps at finish. Each path thus represents a genuine charged branch when its tests hold. Conversely cutting at replies represents each qualifying branch. Width is at most $`W=2^{H^2}`$.

There are no answers stored for a varying policy.

## Choosing recursive data

There is one experiment per block $`q=(b,i,d)`$. Run $`I_i(M_i,c_*,1^{n_b})`$ for at most $T-1$ transitions with the oracle, recording its transcript including any timeout. This experiment has parameter $H$ and cannot write an address of length $T$. A **truncated** experiment uses all genuine summaries but defaults direct graph probes of length greater than $`H^2`$ to no. This truncation is only a device in the construction. The actual inspector always has unrestricted queries at the charged rate.

For each block independently take the finite random data of [the refresh argument](refresh.md). A setting is any choice of an off or on bit per block. For parameter $H$ call the blocks with graph word length at most $`H^2`$ local. The number of local blocks is at most $`(\lfloor\log_2 H\rfloor+1)^3\le H`$, by $`2^{2b}\le H^2`$ and the ranges of $i,d$. The last inequality holds throughout the chosen range by exponential growth from $`\log_2 H\ge64`$. Thus at most $`2^H=T`$ local settings are possible. There are also at most $H$ experiments with parameter at most $H$, since their blocks are local. All their truncated transcripts use just these local data. This is where the **source** word cap controls nesting despite the unrestricted **inspector** queries.

For each block $q$ with parameter $H$, forbid the union of the following three finite events.

1. **Unusable clique.** Some selected vertex of this block is already active in the background. The probability is at most $`kT^{-28}`$.
2. **Visible change.** For some choice of the other local bits, switching $q$ changes a summary shorter than $T$ or the truncated transcript of any experiment with parameter at most $H$. Condition on all other blocks, fixing their bits for this comparison. Their data are independent of $q$. By the history lemma the summary failure probability is at most $`T^{-6}`$. The direct observations cost at most another $`2T^2/D`$, including earlier experiments with smaller truncations. Even when an earlier truncation ignores $q$, its summary calls have already been covered. Taking a union over the other local settings costs a factor at most $T$.
3. **Incorrect default.** For some local setting, the truncated experiment **of this block** directly probes a longer graph word whose answer could be yes in either setting of its block. Condition on all local data. For this setting the truncated transcript is now fixed, no matter what happens outside. Every such probe in a block of parameter $H'$ satisfies $`H'\gt H`$, as $`\ell'\le (H')^2`$. Write $`T'=2^{H'}`$. At a fixed edge the probability of presence in either setting is at most $`(T')^{-28}+1/D'\le 2T^{-28}`$, by looking at just one endpoint's mark or selection in that block. The future setting may itself depend on these data. A union over both possible values is already included. There are at most $T$ probes per setting and at most $T$ settings, so this event costs at most $`2T^{-26}`$. It is finite since no probe can have length $T$ or more.

The total per block is at most $`T^{-4}`$. These union bounds concern **all** setting choices before any are made. In event 2 we first hold the other blocks fixed and vary the current random block. In event 3 we hold the local blocks fixed and vary the more distant ones.

### A computable choice from the finite events

Each bad event is decidable from a computable finite prefix of the independent data. For instance include all blocks with word length at most $T$, enlarging to an initial segment in our order. The tests are finite simulations including evaluation of earlier summaries, never unrestricted runs of a putative clock program. The total sum of bad probabilities is at most
```math
\sum_{H\ge1} H\,2^{-4H}\le\sum_{H\ge1}2^{-3H}=1/7.
```
The same geometric series gives an effective tail by parameter.

Here is an explicit way to avoid all events recursively. For a finite positive-probability prefix $w$ of block data let $V(w)$ be the sum of conditional bad probabilities. Finite initial sums are computable rational numbers. Divide the unconditional geometric tail bound by the probability of $w$ to bound the remaining tail. Thus strict upper bounds on $V(w)$ are semidecidable uniformly in $w$.

Initially $`V(\varnothing)\lt1/2`$. At each step the average of the values at the finitely many possible next data, weighted by their conditional probabilities, is the current value. Some positive-probability child therefore still has value strictly below $1/2$. Search by increasing precision across **all** children until certifying such a child and use a fixed tie rule. This terminates at each step. A violated finite event would eventually be completely determined by a prefix, forcing its value to be at least one. Hence none occur. This gives computable data, without relying on a nonconstructive choice of an infinite random sequence.

### Decide the switches in order

For these data, event 3 being absent makes each truncated experiment identical to its untruncated one **under every setting**, by induction on deterministic transitions. The summaries it sees were genuine throughout. By exclusion of event 2, toggling any block of parameter at least an experiment's own leaves its transcript unchanged in any setting. Simultaneously changing infinitely many such bits also has no effect, because the truncated transcript depends on just finitely many local bits. This includes tied parameters.

Process the blocks in order. For each experiment hold the decided bits fixed and set the remaining bits provisionally off. **Turn this block on if and only if its experiment returns no by the cap.** Leave it off for all other outcomes, including timeouts. Its entire transcript is permanent by the preceding paragraph. A finite prefix of these decisions requires only finitely many computable data and bounded provisional simulations. In particular later data may be computed before their bits are decided. Computing the data never calls the bit-selection procedure.

Membership in the resulting $A$ is recursive. For a graph word compute the data and the decisions through its block. For a summary evaluate its defining finite question, descending strictly in address length. Invalid words give no. In provisional experiments an oracle program that itself tries to calculate the construction is still run only for the specified number of elementary steps.

## Why every spike policy fails on the same oracle

Fix any $s$ in the question and any $`I_i`$ correct on $`(M_i,c_*)`$ at all horizons. There can be **no qualifying branch** on this description. If there were, it would use an on block $`(b,i,d)`$ and accept by $`n_b`$. Turning on that block required a no at this very horizon, and the no persists. This contradicts correctness, whatever the space policy does later.

For any fixed integer $`d\ge4`$, consider all sufficiently large $b$ with $`b\ge\max\{d,i\}`$. Whenever some
```math
2^m\le t\le 2^{2m},\qquad s(t)\ge d^2L(t)^2,
```
the corresponding block must be off. Otherwise its clique yields the impossible qualifying acceptance at $t$. Thus the correct no on $`1^{n_b}`$ takes at least
```math
T=2^{dm}=n_b^{d/3}
```
steps. The windows cover the entire tail of the time axis since the next $m$ is twice the present one. For each fixed $d$ the ratio assumption supplies infinitely many such windows, however sparse the spikes. This holds on the same description for all $d$, contradicting every polynomial bound.

The template and the oracle are independent of $s$. Even a policy computed after obtaining this recursive oracle, or a policy with no effective spike enumeration at all, faces the same implication. The proof gives a relativized separation. No conclusion about unrelativized class separation is required.
