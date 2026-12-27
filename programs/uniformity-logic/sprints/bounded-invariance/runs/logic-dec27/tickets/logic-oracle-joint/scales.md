# Which costs survive on the joint oracle?

Both time scales in the assignment hold on the [joint construction](joint.md). The dependence on the space coefficient can also be tight. A different quantity changes with sparsity, namely the number of distinct targets when a reduction is given an **additional** inclusive service. This note gives a sharp version for one choice of the same sparse oracle, by adding two finite tests to the selection rule. The extra service is absent from all three direct inspection statements.

## The checked degree

For every correct deterministic checked inspector $J$ there is a single machine $D$ with no accepting run such that for **each** fixed positive integer $c$ and all sufficiently large $j$,

```math
T_J(D,c,2^j-2)=\Omega_{J,c}\big(2^{j\sqrt c}\big).
```

This applies to every table satisfying the collision exclusion. We spell out why the [earlier waiting argument](https://github.com/amcnamara/research-complexity/blob/4e7190926f5841639eacff992f2045ea54719a8f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-space/sharpness.md#one-machine-forces-growing-polynomial-degrees) still applies. Replace every acceptance of $M$ by a holding state able to wait and then accept with no more head movement or oracle calls. Call this machine $D(M)$. If $M$ accepts through $m+1$, at most $m+2$ cells per tape were visited. Thus $D(M)$ has a qualifying acceptance at any $`n\ge m+2`$ satisfying $`c\ell(n)^2\ge m+2`$.

Compile one partial unrestricted inspector from $J$. On bound $m+1$ put $`q=K(m)`$. For $`1\le c\le q-a`$ give $J$ a budget of $`2^{q-a-c}`$ steps on $`(D(M),c)`$. Here $a$ is a fixed simulation allowance. For $c=1$ simulate an endless unary word. A finite negative would persist for arbitrarily large finite unary inputs. For larger $c$, set $`j=\lceil\sqrt{(m+2)/c}\rceil`$ and test $`n=2^j-2`$ if $`n\ge m+2`$. Return no on the first timely negative, otherwise idle forever. All returned negatives are sound by waiting.

For fixed $M$, ordinary control costs polynomial time in $m$. All finite input preparation takes $`O(q2^{q/\sqrt2+2})`$ steps since $`m\le q^2`$. Compile one copy of $J$, with linear total simulation cost in its budgets for clock updates, state transitions, actual query writes, replies and resets. On timeout a pending word can be issued and its reply ignored. The sum of the budgets is less than $`2^{q-a}`$. Choose $a$ to absorb the fixed overhead, so all timely negatives are reported before $`2^q`$ for large $m$.

For this partial program's index $i$, [column replay](joint.md#the-column-trials-and-what-they-can-disclose) forces $`M_{i+3}`$ empty and prevents timely negatives for every sufficiently large $m$. The change to one activation per index suffices because the **first** activation would already contradict soundness. The index is tested eventually since $`\lfloor\log_2 m\rfloor`$ tends to infinity. Take $`D=D(M_{i+3})`$. For $c=1$ an answer that never reaches the right end would also occur within the growing budget on the endless input. For $`c\ge2`$ take $`m=cj^2-2`$. The trial selects this $j$ eventually and $`q=j\sqrt c+O(1)`$. The negative must cost more than the assigned budget. This proves the degree assertion with one $D$ across all coefficients.

## A quantitative distinction for extra inclusive calls

Allow an auxiliary service returning $S$ or $U$ on blank descriptions and unary bounds. Charge all writes of a question and one step for its reply. Its targets themselves use just ordinary membership. The deterministic reduction has ordinary membership too. Require polynomial total time on the fixed exact slice of $W$. On its actual computations over a block of $`N=2^k`$ inputs, let $`D_k`$ count distinct service targets, including the predicate and coefficient, and $`B_k`$ be the greatest unary bound in these calls, zero by default. Neither the target set nor a time exponent is supplied.

For the refined choice of table below, every such reduction satisfies

```math
D_k\lceil\log_2(B_k+2)\rceil\ \ge\ \left(\frac78-o(1)\right) k^{11}.
```

For every fixed positive rational $d$ there is a reduction using just the checked service, with a single coefficient depending on $d$, such that

```math
B_k=O_d(N^d),\qquad
D_k\le\left(\frac78+o(1)\right)\frac{k^{10}}d.
```

Thus even the leading factor matches. Compare the [dense predecessor](https://github.com/amcnamara/research-complexity/blob/48158782d0045ccccb29f9754dafe1107c9b8ec3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-exact/targets.md), which requires order $N/k$ targets at polynomial bounds. Its dense-row conclusion cannot simply be carried over. The exact time lower bound in [the main proof](joint.md) charges each bit of an actual oracle address, whereas this comparison grants a different service to the reduction.

### Two more events for the same selection

Use the product space of the main proof. Recall $`r=k^{10}`$, $p=r/N$ and that $X$ counts positive ordinary rows among $7N/8$. First exclude

```math
\left|X-7r/8\right|\gt r/k.
```

The mean is $7r/8$ and variance is at most $r$, so the excluded probability is at most $`k^{-8}`$.

For the second exclusion try the first $k$ deterministic service procedures on every ordinary input of the block with time limit $`T_*=R/N`$ per input. Set

```math
u=\lfloor7r/8\rfloor-k^9,\qquad
s_*=u(k-10\lceil\log_2 k\rceil)-4k.
```

The bad event for one procedure is that $`X\ge u`$ and some stream of $`s_*`$ bits gives **all** ordinary answers correctly within this limit. Start the stream with the same fixed fields for membership summaries and activation lengths as in the main proof, this time for $`T_*`$. Then give a field width in unary with a zero delimiter. For additional targets read one field in order of **first encounter** across the batch, reusing the value on every subsequent call to that target. Store zero if there is no yes through the maximum bound, and otherwise one plus its first yes time. Malformed or missing fields can default to no. The simulation recovers all target names by following the transcript, including calls chosen adaptively. The true string can be padded.

Fix the outside raw data and the independent candidate array as before. A set of first-hit positions determines the transcript for a given stream. It now fixes all ordinary row bits, at least $u$ of which must be positive. For $q$ such hits the probability is at most $`p^uR^{-q}`$. The factor on bits already includes the positives at the hit rows. At most $R$ probes are possible in total. The bad probability per program is bounded by

```math
2^{s_*}p^u(1+1/R)^R\ \le\ 4\cdot2^{-4k}.
```

These extra bounds summed over widths from $`k_0\ge128`$ and all tested programs leave the full bad sum below one. They have computable tails, using the integral bound $`1/(7s^7)`$ beyond $s$ for the inverse eighth powers. Both events have finite computable support. Use the enlarged event list from the outset in the [same recursive choice](joint.md#making-all-choices-recursively). There is no change to an already fixed table.

Now a correct polynomial reduction eventually fits the trial limit. Its truthful string must exceed $`s_*`$ since $`X\ge u`$. The fixed membership and activation fields cost $`O(k^8)`$ at this limit. A width $`\ell(B_k)`$ suffices for the remaining fields, and the delimiter and width cost $O(k)$ for a polynomial reduction. The number of these fields is at most $`D_k`$. Since $`s_*=(7/8-o(1))k^{11}`$, the lower bound follows.


### Recovering a sparse list from thresholds

For each input in the block use the same deterministic sequence of steps below before looking up the requested row. Write $Z$ for the number of positive rows of $W$ over the **whole** block. Each positive in the reserved eighth requires a column word at length $L$, so

```math
X\le Z\le X+\lfloor\log_2 L\rfloor,\qquad Z=(7/8+o(1))r.
```

Use $`g=\max(1,\lfloor dk\rfloor)`$. The following target descriptions are computable in polynomial time in $k$ for fixed $d$.

1. Find $Z$ by binary search between zero and $`4r+\lfloor\log_2 L\rfloor`$. For a proposed $z$, the target guesses $z$ strictly increasing distinct $k$-bit row names. For each it guesses a payload, writes $0xy$ and requires a positive membership reply. It accepts after all checks. The answer by a known common schedule bound is yes iff $`Z\ge z`$. This costs $`O(\log k)`$ distinct targets.
2. On being required to verify exactly $Z$ distinct positive rows in order, every successful branch produces the **same** concatenation of their $k$-bit names. Divide its $kZ$ bits into consecutive pieces of $g$ bits, shortening the last. One target per piece performs this verification and keeps only the bits of that piece. For a piece of width $h$, prepare its value $v$ as a tagged low-bit-first counter and finish by the [uncompensated countdown](joint.md#the-raw-words). If the known common setup ends at $P$, its first accepting time is

```math
P+F_h(v),\qquad F_h(v)=4v-2\,\mathrm{popcount}(v)+h+1.
```

3. The countdown cost is strictly increasing, since the next value adds a positive decrement cost. Binary search over bounds $`P+F_h(w)`$ recovers the piece with at most $h$ calls on its one description. Concatenate the pieces and look up the requested row. If $Z=0$ no pieces are needed.

**Schedule and storage.** Unroll the checks in finite control for the fixed $k,z$ of a target. One can alternate two tapes of length $k$, scanning the previous name and guessing the next from left to right. Track their comparison in finite control. The new row bits can be written to the query as they are guessed. Use the final $`k^2`$ guessing steps for the payload, then pay the reply and rewind the row tapes. The piece can be copied on the fly to its reserved positions, using a fixed reverse scan if needed. The number of transitions before the countdown is independent of the guesses on all successful branches. Use stays to equalize steps and reject on any failed comparison or reply. The unrolling requires polynomially many states, with constant-size status flags per position. Only the previous and current names, one piece, the question and timers need storage. All one-sided starts and legal terminal stays can be included in the schedule. The cost is computable by counting the fixed stages without oracle answers.

Include in **every** target an initial delay counting down from $`2^g-1`$ on a separate tape, with its last stay continuing to verification. It takes between $`2^g`$ and $`O(2^g)`$ steps, including initialization in the upper bound. This guarantees $`\ell(t)\ge g`$ at acceptance. Ordinary tape usage and query storage, including all endpoints, are at most $`C'_d k^2`$ per tape for some fixed constant. Choose a single coefficient $`C_d`$ with $`C_d g^2\ge C'_d k^2`$ for large $k$. Every successful branch then meets the checked test. Small widths can be dealt with directly. The total scheduled time of a target is $`O_d(\mathrm{poly}(k)+2^g)=O_d(N^d)`$. The reduction pays polynomial total time including printing the descriptions and every unary bound.

All inputs in the block reuse the same actual target set. Its size is at most $`O(\log k)+\lceil kZ/g\rceil`$, proving the upper bound. The initial census is important. A guess of fewer positive rows need not specify the same piece on all successful branches.

The census step has direct precedent in [Hartmanis, Immerman and Sewelson, Theorem 1, pp. 163–165](https://people.cs.umass.edu/~immerman/HIS85.pdf#page=6), which recovers a sparse set using its cardinality and ordered positions. See also [Glaßer and Hemaspaandra on the parallel census technique](https://arxiv.org/pdf/cs/0007025#page=4). Here one threshold carries an entire piece, and the lower bound allows both ordinary direct access and adaptive target selection. The extra service does not supply a polynomial direct algorithm. Substitution must pay for padded addresses of varying descriptions.
