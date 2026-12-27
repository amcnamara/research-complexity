# A lower bound with no limit on fresh coins

**UPDATE · candidate hand proof.** In the [array experiment](choice.md#setting-and-quantitative-answer), an exponential edit bound fails. A smaller physical charge survives even when coin tosses, travel and repeated changes at the same sites are unlimited. Here the cost $E$ counts **only actual changes at distinct cells**. The [separate bound on choice sites](sites.md) is stronger when choices are restricted.

For each fixed machine $M$ there is a constant $`\beta_M\gt 0`$ such that for all sufficiently large $d$, except on a set of arrays of probability at most $`2^{-d\lceil 2^{3d/4}\rceil/2}`$, the following holds simultaneously for every common preparation law with error at most $`1/3`$ on every query. On all but a fraction less than $`2^{-d/4}`$ of the addresses,

```math
\Pr\left[
\text{accept and }E\le\left\lfloor\frac{\beta_M d}{\log_2(d+1)}\right\rfloor
\ \middle|\ i,A[i]\right]\le\frac13+\frac4d .
\qquad (1)
```

In particular, the probability of **accepting above** this budget is at least $`1/3-4/d`$ on the same queries. The construction changing $`O(d)`$ sites leaves a logarithmic gap. We do not charge visiting a cell or tossing coins at it as an edit.

## An approximation to the acceptance profile

Fix a prepared tape and state, suffix length $n$, edit budget $e$ and accuracy $`0\lt\epsilon\lt 1/2`$. Define the profile on the $`2^n`$ words to be the probabilities of halting with acceptance within the edit budget. There is a description giving every coordinate to additive error $`\epsilon`$, of length in bits at most

```math
L\ \le\ \left(\frac{n+e+2}{\epsilon}\right)^{K_M(e+1)}
\qquad (2)
```

for a machine constant $`K_M`$. This is an existence and counting statement. There is no assumption of efficient preparation or a bound on the probability denominators in the original process.

First restrict the work line to a large finite interval containing the starting head, killing the path if it leaves. For each word the finite accepting paths within budget have total mass equal to the corresponding coordinate. Increasing the interval captures this mass in the limit. Choose it to lose at most $`\epsilon/3`$ on each of the finitely many words. No estimate of its length is used.

### Event convention

A site is old after its first actual change, whether restored or not. Use events of three kinds, combining simultaneous ones into one event.

* Consume an input bit. A request to advance at the permanent end marker consumes nothing.
* Change a previously unmodified cell.
* Give the final answer. Kill a path on attempting to exceed the edit budget.

Give an answering step a separate terminal state if needed. Record events at the cell **being scanned**, after any local update but before the associated work move. Carry the move in a finite pending instruction and make it a compulsory silent unit move at the start of the next stretch. Thus every crossing before an event is silent. Each fresh coin is used exactly as in the original transition. There are at most $`t=n+e+1`$ events through an answer. Silent steps can change old sites and use arbitrarily many coins. An infinite silence contributes no acceptance.

Fix the set $U$ of old positions, with $`|U|\le e`$. A configuration at a stretch start needs the position, finite control including the pending instruction, the suffix still unread and the assignment $v$ of symbols on $U$. Everything else is still the original prepared tape. We will build **one** set of selected positions for this $U$, shared by all $`G^{|U|}`$ assignments, where $G$ is the work alphabet size.

### First events before touching old cells

Define $`\mu_{xq}`$ as the distribution of the first event from position $x$ and label $q$, **killed on reaching any site in** $U$ before processing the site. In particular it is zero starting there. The label holds the control, pending instruction and current input letter. There are at most $W$ labels for a constant depending only on $M$. Until an event or killing, the letter stays fixed and all scanned symbols are original. Include the event position $y$ and a finite outcome specifying the action, new state, pending motion, possible fresh symbol, consumption and answer as needed. These measures do not depend on $v$. They satisfy [the crossing property](intervals.md#statement) by first arrival across a cut. Keeping a silent return inside the first-event distribution is essential.

For this $U$, use as tests the **true remaining acceptance probabilities** on the trimmed machine immediately after the indicated fresh-region outcome at $y$. The tests range over all assignments $v$, all remaining input strings of length at most $n$ and, if desired, all event horizons up to $t$. For a new edit the test uses the enlarged set $`U\cup\{y\}`$ and the updated symbol there. For an answer it is the answer bit. Set inconsistent outcomes to zero. The number of tests is at most $`G^e 2^{n+1}(t+1)`$, up to a fixed factor. These tests are used to **choose** finite samples only. They are never recorded as tables of answers.

### Excursions following a visit to old cells

We need to approximate the next event even when the path repeatedly returns to $U$ and rewrites it. Split the next-event law into disjoint parts.

1. If no old position is visited before or at the event, use the killed measure above. The assignment has stayed fixed.
2. If the event occurs at an old position, keep the exact subdistribution of the event position, outcome and resulting assignment. All these states have locations in $U$.
3. Otherwise the finite stretch visited $U$ and ended with an event outside $U$. Use its **last departure** from an old site to a fresh neighbor. Group these paths by the neighbor, its arriving label and the old assignment just after departure. For each group use its full probability mass times the distribution $`\mu_{xq}`$ from this neighbor and label, **normalized by its total mass**.

To justify the third rule, sum over all finite histories ending in a specified departure before the next event. For each history the subsequent event before any old visit has precisely the killed law by independence of future coins. Completions with that success are disjoint for different departure times, since an earlier successful excursion cannot have returned to depart again. Each term for a given group has the same conditional event law. Thus the normalized mixture formula follows even when the expected number of earlier excursions is infinite. A zero success mass gives no such paths. This does not apply a stopping-time identity at the last departure.

There are at most $`2|U|W`$ different normalized laws needed for part 3, **independent of the number of assignments**. For each nonzero law choose an empirical distribution approximating every test within $`\eta`$ as in the [interval lemma](intervals.md#approximating-arrivals-and-maintaining-the-horizon). Add all the sampled positions to the seeds. With the original mixture weights the error contributed by part 3 is at most $`\eta`$ in total. It is important to normalize first. The success probability for a single excursion may be extremely small without its total contribution being small.

### Reusing one support for all assignments

In addition to the sampled positions, include the initial head as a seed when $`U=\varnothing`$. For the current set $U$ apply the [interval claim](intervals.md#statement) to part 1, with horizon $t$, all these seeds, cap $`2W`$ and

```math
\eta=\frac{\epsilon}{3t(3+10W)} .
```

Use the resulting positions and ranks for fresh sites. Include all old positions separately at rank $t$. Positions in $U$ have zero killed law and do not occur as event atoms of the killed measures. The number of positions needed, including old sites, is at most

```math
P=\left((t+1)/\epsilon\right)^{O_M(1)}.
```

Indeed, the sampling cost per conditional law is $`O_M((t+1)/\eta^2)`$, the number of seeds is at most one plus that cost times $`2eW`$, and the depth of the interval argument is $`2W`$. It never carries $v$ as part of the crossing label. This is why its polynomial degree is independent of $e$.

For every selected source with positive rank, every control, input letter and assignment, store the sum of the three transition submeasures described above. On a start at an old site omit part 1. The sum has mass at most one. Against the true continuation values, its one-event expectation error is at most $`(3+10W)\eta`$, by (2) of [the interval proof](intervals.md) and the samples for part 3. Every destination not giving an answer either retains the same old set and loses at most one rank, or is a first edit. The rank guarantee follows for part 1 from that proof, for part 2 from the full rank on old sites, and for part 3 from the full rank of each empirical seed. There is no charge per return to an old position inside a stretch.

### When a new site changes

Start the construction with $`U=\varnothing`$. At a first change at $y$ within budget, switch to a child with old set $`U\cup\{y\}`$ and head at $y$. The new location is among at most $P$ selected positions. Build **one child per such location**, shared by all assignments, controls and remaining inputs. In that child $y$ is old and has full rank. Every possible assignment is represented in the child's states. The previous history has no further effect on the true process once the physical configuration, old set and unread input are fixed.

The tree depth is at most $e$. Even keeping separate nodes for different orders of discovery, there are at most $`(P+1)^{e+1}`$ nodes. The total number $H$ of finite simulation states, including positions, assignments and control, satisfies

```math
H\le O_M(1)\,(P+1)^{e+1}P G^e .
```

The factor $`G^e`$ multiplies the number of nodes once. Branching the tree separately for each assignment at each new change would not give (2).

Interpret the stored transitions simply as a probabilistic table on these states with the current letter as input. Record for each successor whether a bit was consumed. Assign missing mass to rejection. No physical coordinates or tape values outside the selected state indices are needed in the description. No assertion is made that this table itself is cheap to run on a tape.

Starting at rank $t$, after $j$ events the current rank is at least $`t-j`$ until absorption. In any continuation with $l$ bits left and $u$ old sites there are at most $`l+e-u+1`$ further events. This quantity decreases on every nonterminal event. Hence transitions out of rank zero are never needed. By backward induction the total error is at most $`t(3+10W)\eta`$. Indeed compare one step against the **true** continuation values first, then use the uniform remaining error for the new states with the approximating weights, whose sum is at most one. This is why the specified finite test family suffices.

Finally round every nonreject transition probability down to a multiple of $`1/D`$ for $`D=\lceil 3t(2H+2)/\epsilon\rceil`$, putting lost mass in rejection. Each row loses at most $`\epsilon/(3t)`$ and no new support is created. The event simulation, rounding and original trimming cost at most $`\epsilon`$ in total. Encoding the table, initial state and sizes uses $`O_M((H+1)^2\log_2(2D))`$ bits. Increasing $`K_M`$ and padding gives (2).

## Applying the count

For $`n=2d`$ take $`\epsilon=1/d`$ and $`e=\lfloor\beta_M d/\log_2(d+1)\rfloor`$. By (2), for sufficiently small fixed $`\beta_M\gt 0`$ and large $d$, the bit length $L$ is at most $`2^{d/2}`$. This follows by taking a logarithm of (2), whose right side then costs $`O_M((e+1)\log d)`$ bits in the exponent.

For a distribution of initial preparations, sample $`T=O(d^3)`$ preparations whose true mean profile on those samples is within $`1/d`$ of the mixture on all queries simultaneously, using [the sampling argument](sites.md#mixing-arbitrary-initial-tapes-including-erroneous-ones). Replace each sampled profile by its finite description to accuracy $`1/d`$. This order avoids needing a measurable choice of approximations for an infinite population of tapes. Declare pairs whose resulting mean is strictly above $`1/3+2/d`$. No wrong pair is declared, and any positive with budgeted acceptance probability above $`1/3+4/d`$ is declared.

For $`r=\lceil 2^{3d/4}\rceil`$, each fixed declaration list naming at least $r$ different rows has probability at most $`2^{-dr}`$ of agreeing with the random array. Conflicting declarations cannot occur in a good approximation. There are at most $`2^{TL}`$ ordered description lists. Since $`TL\le dr/2`$ eventually and $`(r-1)/2^d\lt 2^{-d/4}`$, this proves (1).

This argument uses the physical one-dimensional crossings before a first event, the common preparation before any query bit and the absence of a clock or hidden additional memory. In particular, unbounded internal coin tosses on an entirely read-only tape do not suffice for the address test. The one-sided counterexample uses moving writable boundaries and a stored digit. Neither direction identifies an analogous short residual for small-circuit membership.
