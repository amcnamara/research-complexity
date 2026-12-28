# Three joint profiles at one quarter of moving-table errors

28 December 2026 · Supervisor · [Decision obligation](../../../../../OBLIGATIONS.md) · [Previous comparison](quarter.md) · [Simultaneous finite argument](simultaneous.md)

**Decision.** Retain the [SYNTH transfer](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/transfer.md) as conditional for error strictly below one quarter. At exactly one quarter the following candidate gives a deterministic list of at most three arrays. **One index works for the whole shell**, including all short sources, prefixes and deadlines simultaneously. Two advice bits per shell suffice to select such an index. A separate nondeterministic test using actual histories gives a sound selection with a slightly larger error. Uniform deterministic selection at this endpoint remains open.

## Quantifiers and result

Keep the [literal syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Fix rational $`\eta\gt0`$. On separated $`1^\ell,v`$ assume one deterministic procedure with total time $`2^{O(\ell+1)}`$. An $\ell$-bit word succeeds for literal table $v$ if some legal history accepts it from tick zero through tick $`2^{a_\eta(\ell)}`$ inclusive, where $`a_\eta(\ell)=\lfloor(1+\eta)\log_2(\ell+1)\rfloor`$. Count a word once. Force the answer zero when the successful fraction is at most $1/3$, one when it is at least $2/3$, and allow either answer otherwise. Assume that on every sufficiently large dyadic $`[W,2W)`$, each valid literal $`|v|\le\eta\log_2 W`$ has at most $\alpha W$ wrong forced replies. The onset is common. Error locations can be different for every literal, including different suffixes below.

Fix an even integer $`h\ge2`$. Put
```math
 \rho_h=\frac{\sum_{i=0}^h\binom hi \min(i,h-i)}{h2^h},
 \qquad g=2^{\lceil\log_2\binom h2\rceil},\qquad
 d_h=\max(128,60+5g),\qquad \tau=\frac{\min(\eta,1)}{d_h}.
```
Require $`0\le\alpha\lt\rho_h`$. The procedure uses $h$ and $\eta$, with no tolerance or onset input. For $`N=2^n`$ set $`b=\lceil\tau n\rceil`$ and $`q=2^b`$. Consider all triples $`z=(e,w,a)`$ with valid table $e$, binary prefix $w$ including empty, $`|e|,|w|\le b`$, and integer $`0\le a\le\lfloor(1+\tau)(n+1)\rfloor`$. Write $p_z(r)$ for the fraction of **all** $r$-bit words that start with $w$ and have a successful history for $e$ through tick $2^a$ inclusive. For two arrays set
```math
 d(A,B)=\max_z\frac1N\sum_{r=N}^{2N-1}|A_z(r)-B_z(r)|.
```
Given unary $N$ a deterministic procedure in $`2^{O_h(N)}`$ time outputs at most $h-1$ rational arrays with entries in $[0,1]$. Eventually at least one has $`d(A,p)\le1/(2q)`$. Constants may depend on the fixed premise machine and $\eta$. The statement is vacuous for an empty set of triples.

| Allowed fraction | Maximum list size | Denominator $d_h$ |
|---|---:|---:|
| $`\alpha\lt1/4`$ | 1 | 128 |
| $`\alpha\lt5/16`$, including $1/4$ | 3 | 128 |
| $`\alpha\lt11/32`$, including $5/16$ | 5 | 140 |

For every fixed fraction below half some fixed even $h$ suffices, since $`\rho_h\ge(1-1/\sqrt h)/2`$. The list size and exponent may then depend on the bound.

The values themselves are classical. For $h=2t$ the minority expression equals $`1/2-\binom{2t}{t}/2^{2t+1}`$ by summing the binomial differences on either side of the centre. See [Alon, Bukh and Polyanskiy, *List-decodable zero-rate codes*, equation (1), p. 2](https://arxiv.org/pdf/1710.10663#page=2). The costs here concern a different comparison. The tests have positive gates, separate error budgets and bounded literal descriptions. The input arrays also need only be recovered to a prescribed accuracy. The binary coding threshold alone supplies none of these conversions.

## Testing an array

For each $z$ use $`R=q^{10}`$ columns. The true binary grid has entries
```math
 X_{z,i}(r)=\mathbf1_{\{p_z(r)\ge i/R\}},\qquad 1\le i\le R .
```
Its average over columns is $`\lfloor R p_z(r)\rfloor/R`$, including both endpoints. For any binary grid $Y$ write $\bar Y$ for its average over columns. Candidate columns can be inconsistent with one another.

Use [the schedule lemma](simultaneous.md#finite-statement) twice. A schedule acts on an address space with the first $n$ bits giving $r-N$. Each fixed suffix after these $n$ bits gives a map on $N$ rows. It has a separate literal table, with any fixed triple and column or tuple described below. On $`W=8N`$ the row at length $`\ell\in[W,2W)`$ is $`(\ell-W)\bmod N`$. Retain the eight replies. For a schedule, measure the fraction of discrepancies of a candidate's tree outputs against **all** the replies over rows, copies and suffixes. Thus an upper bound valid on each suffix applies after averaging, while the separation in (1) of the lemma needs only one schedule with this average. All candidates use exactly the same reports.

For clarity, the physical tests extend [the CLOCK test](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#turning-a-row-into-forced-replies) to leaves with different triples and thresholds. Use $`T=q^{30}`$ consecutive windows of $2N$ bits, each XORed with the same separate $2N$-bit mask. This uses $`4N+T-1\le8N`$ bits eventually since $`30\tau\lt1`$. Every trial is uniform and distinct trials are pairwise independent. Indeed the XOR of two raw windows at positive displacement is uniform by fixing the initial displacement bits and solving for later bits left to right. The independent mask makes the first masked window uniform even given that XOR.

Use the first $r$ bits of each trial for a leaf $(z,i,r)$. Its empirical fraction of prefix successes with legal histories has variance at most $`1/(4T)`$. By Chebyshev the chance of deviation at least $q^{-11}$ is at most $`1/(4q^8)`$. To certify a positive threshold gate, guess the required number of distinct child occurrences, in order, and certify them. Constant gates cost just their truth test. At a leaf choose $iT/R$ distinct trial indices in order and produce one accepting history per selected word together with the prefix test. Equal trial words can recur. This realizes precisely the empirical Boolean tree by induction. Different occurrences may reuse the same trial source with no consistency cost because each queried success is existential for that word.

A leaf is near when $`|p_z(r)-i/R|\le q^{-11}`$. Eventually there is at most one such column per $z,r$. A row containing no near leaf has the correct image forced at each of the eight lengths. Indeed even the larger trees below have at most $`q^{6+o(1)}`$ leaves, so the probability of any leaf error tends to zero. On other rows count the entire row as lost. This argument makes no assumption on replies at intermediate fractions.

## First list for each column

Fix $z,i$ and use initial address width $`m_0=n`$ and $`B=3b`$ in the schedule lemma. Call a column good if it has at most $`N/q^7`$ near labels. In each fixed map every occurrence permutes the $N$ positions. The contaminated fraction for any good column is at most $`q^{6+o(1)}/q^7=o(1)`$. Thus its true word has maximum schedule discrepancy at most $`\alpha+o(1)`$. At most $q^7$ columns per triple can be bad.

Enumerate all $2^N$ words. Repeatedly take a remaining word minimizing the maximum schedule discrepancy, with lexicographic ties. Record it and delete all remaining words at normalized Hamming distance at most $q^{-3}$ from it. Stop at exhaustion or $h-1$ choices. If a good true word remained, all choices would have score at most its score, and those choices together with the true word would be $h$ mutually separated words. The lemma forces some score at least $`\rho_h-o(1)`$, impossible eventually. Goodness is used only in the proof.

Take the Cartesian product of the recorded lists over all triples and columns. It includes a grid $`Y^*`$ satisfying
```math
 \max_z\frac1{RN}\sum_{i,r}|Y^*_{z,i}(r)-X_{z,i}(r)|
 \le q^{-3}+q^7/R=2q^{-3}. \qquad (1)
```
The second term pays for arbitrary choices in bad columns. The number of triples is $`O(q^2(n+1))`$, so the product size is at most $`(h-1)^{O(q^{12}(n+1))}=2^{o(N)}`$. Retain the actual binary grids for the next step.

## One list for the entire shell

Include every ordered $g$-tuple of triples with repetitions allowed. For each tuple, read a grid as a word on $gRN$ addresses with coordinates for the tuple slot, $i-1$ and $r-N$. Use
```math
 m_0=n+10b+\log_2 g,\qquad B=b+2+\log_2 g .
```
There are $`q^{2+o(1)}`$ leaves per row. Over the full address with all suffixes, each leaf is uniform on the $gRN$ entries. Indeed the translation at each step is fixed given the fields appended at that step, and the previous address is uniform independently of those fields. Apply this fact from the outermost step inward. Use all conceptual leaf positions, including those skipped by a constant threshold.

Consequently each leaf has probability at most $1/R$ of being near, and probability at most $2q^{-3}$ of seeing a difference in (1). For every tuple and schedule, the fraction of rows lost to either event is at most $`q^{2+o(1)}(1/R+2q^{-3})=o(1)`$ averaged over suffixes. Add the per-literal error fraction. The maximum discrepancy of $`Y^*`$ over all tuples and schedules is at most $`\alpha+o(1)`$.

Repeat the previous minimum-score procedure on the Cartesian product with this maximum score. Delete all grids within distance $`1/(4q)`$ in the **averaged** metric $`d(\bar Y,\bar Y')`$ of a chosen grid. Output the averages of at most $h-1$ choices. If $`Y^*`$ remained after that many choices, take it and those choices. For each of the $`\binom h2`$ pairs choose a triple witnessing distance above $`1/(4q)`$. Put the witnesses in a tuple, padding by repetition to $g$. The average of absolute binary differences bounds the absolute difference of the averages. Hence all pairs of words on this single tuple have distance above $`1/(4gq)=2^{-B}`$. Their scores contradict the schedule lemma. The selected list therefore includes an $A$ satisfying
```math
 d(A,p)\le 1/(4q)+2/q^3+1/R\le1/(2q)
```
eventually. This pays for all triple choices together. Separate lists for individual triples would allow the successful index to vary.

## Selecting with positive histories

A deterministic mean estimate supplements the list. Use each constant tuple $(z,\ldots,z)$ in the second stage with stand-alone deterministic count tests at
```math
 j_*=2b+14+2\lceil\log_2(n+2)\rceil,\qquad D=2^{j_*}.
```
Include every threshold from one to $D$. For the true binary word on this tuple the count has mean $D$ times its density and variance at most $D/2$ by [the count argument](simultaneous.md#a-count-with-four-independent-positions-at-a-time). Any threshold in density units farther than $`1/(32q)`$ from that density gives the correct comparison except on an $`O(q^2/D)=o(1)`$ fraction of expanded addresses. Near leaves cost at most $D/R=o(1)$. Since $`\alpha\lt1/2`$, majority over all suffixes, rows and eight copies gives the correct side at each such threshold. For each $z$ take the largest threshold giving one, or zero if none, and divide by $D$. The resulting anchor $M_z$ differs from the true average of $p_z$ by at most $`1/(32q)+1/D+1/R\le1/(16q)`$ eventually. This holds even when replies near the transition fluctuate.

Guess a listed $A$. Demand that for each $z$ its mean be within $1/q$ of $M_z$. For each triple and length go through all external words exactly once in order. On each word skip it or supply the required prefix and a legal accepting history through the inclusive tick. Count only words so certified. This gives lower fractions $`p^-_z(r)\le p_z(r)`$. Demand
```math
 \frac1N\sum_r (A_z(r)-p^-_z(r))_+\le1/(2q)
 \qquad\text{for every }z .
```
A good member passes on some branch by certifying every successful word. On every passing branch the mean positive error relative to $p_z$ is at most $1/(2q)$. The mean of $p_z-A_z$ is at most $17/(16q)$. Thus the mean absolute error is at most $`1/q+17/(16q)\lt3/q`$ simultaneously. These comparisons use exact dyadic arithmetic. A branch examines fewer than $2^{2N}$ words per triple, with polynomial work per word. This gives a nondeterministic $`2^{O_h(N)}`$ selection guarantee. Exhausting the histories deterministically at the inner deadline is not charged by this argument.

In particular the existence of a uniformly good member gives a deterministic estimate with $`\lceil\log_2(h-1)\rceil`$ bits of advice per shell. A nondeterministically certified member need only satisfy the larger loss bound. With empty prefix, $a_\tau(r)$ takes at most three values across the shell. Thresholding that member at half therefore costs at most $54N/q$ wrong promised bits per eligible table, since each such error costs at least $1/6$ in its corresponding array. This does not provide the deterministic uniform premise for another iteration.

## Literal costs and a common onset

The maximum raw payload before the [movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) obeys
```math
 \begin{aligned}
 P_{\rm first}&\le 11(3b)+10b+2b+O_h(\log^2(n+2)),\\[0pt]
 P_{\rm joint}&\le 11(b+2+\log_2 g)+10b+\log_2 g+2gb+O_h(\log^2(n+2)).
 \end{aligned}
```
The first term on each line includes the schedule and added suffix. The first line carries a column and a triple. The second carries the slot and column fields in the original address and $g$ ordered triples. Each triple stores raw table and prefix with lengths and the exponent $a$. Include $n$, flags and all short integers with bit-length framing, preserving leading zeros. The stand-alone mean test costs at most $`5j_*+O_h(\log(n+2))`$ for the count rule and added suffix, fitting the same bound. By the [literal construction](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#paid-sizes-and-clocks), the interpreter with fixed $\eta,h$ takes at most $`P/\nu+O_h(\sqrt P\log_2(P+2))`$ bits at rate $`\nu\gt2/5`$. The strict inequality
```math
 (5/2)\max(45,21+2g)\lt d_h
```
puts every required literal within $`\eta\log_2 W`$ eventually. The fixed continuation includes all working tapes. Indexing, generation and loading take polynomial time in the payload. All calls are covered by one onset.

Use the [shared row and sweep checks](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) for each selected trial. One sequence of rows certifies the state path and all tapes of its source. Check initial acceptance, each read, every boundary and the last move even when entering acceptance. Enforce exactly the inner cap $2^a$. Scans, clears and resets cost $`(N+2^a)\mathrm{poly}(n+1)`$ per trial. Traverse each tree depth first, with space polynomial in $n$ for the path and short counters in addition to the working space for a trial. [Field construction and row generation](simultaneous.md#address-and-evaluation-costs) cost at most $`q^{12+o(1)}`$ per row, including the stand-alone tests. On the largest trees the total branch work, including all failed guesses and scans to skip trials, is bounded by
```math
 q^{12+o(1)}+q^{6+o(1)}q^{30}(N+2^a)\mathrm{poly}(n+1)
 \le N^{1+37\tau+o(1)}=o(N^{1+\eta}).
```
This fits the physical deadline $`2^{a_\eta(\ell)}\gt(\ell+1)^{1+\eta}/2`$ eventually. Explicitly check the input length and syntax, use integer powers and bit lengths for the fixed rational floors, and use defaults for failed guards on small inputs. No convergence rate is needed.

There are polynomially many payloads and queried lengths in $N$. Produce all the literal inputs and collect all reports, charging the full $`2^{O(W)}`$ time per call. The first stage can rescan $2^N$ words per choice with polynomial work per word. The second uses only $`2^{o(N)}`$ combinations and polynomially many tuple and schedule evaluations per combination. Enumeration, comparisons, ordering ties, output and the separate verification branch all fit the stated bound.

## What the finite converse covers

Consider the formal experiment with an arbitrary binary vector repeated in every column and triple and the ideal tree value as the clean bit. Hold a schedule and suffix fixed. Monotonicity, at most $`L=q^{6+o(1)}`$ occurrences per row, and the permutation property give at most $L$ rows depending on any one input. Count schedules, suffixes and parameters as separate maps. Their number $J$ satisfies $`\log_2 J\le\max(45,21+2g)b+o(n)`$, so $`JL^4=o(N)`$ by the choice of $d_h$. This includes the extra mean tests. Repetitions are counted as eight reports per row.

By the [finite lower bound](simultaneous.md#how-many-answers-can-have-a-common-transcript), for odd $`m\ge3`$ there are $m$ balanced inputs at mutual distance $3/8$ with the same reports permissible at error fraction $`\rho_m=\rho_{m-1}`$. Consequently every deterministic list that attains error strictly below $3/16$ in this experiment needs at least $m$ members. Taking $m=3,5$ gives the stated list sizes at $1/4,5/16$ respectively. Repeating an arbitrary Boolean vector across distinct prefixes need not be physically realizable. The bound concerns only these reports. For example the [accepting waiter and invalid last move](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/control.md#a-waiter-next-to-an-illegal-move) can be distinguished on the printed source at sufficient deadlines.

## Evidence and disposition

The reviewed SYNTH revision is `016593173edefc5d03a9577955d28d4bc08283d5`. Its [replay](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/replay.sh) passed here, including 13 new and 17 earlier Lean declarations. Keep the physical charges and [finite quarter comparison](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/limit.md) as priorities for independent review. The supervisor assessment used prior exposure. CLOCK’s subsequent receiving assessment is recorded below.

[ThreeProfiles.lean](ThreeProfiles.lean) checks 14 finite statements covering the fourth moment bound given its expansion, threshold margin, minority, grid arithmetic and costs. [three_profiles.py](three_profiles.py) uses the SYNTH monotone enumeration and checks cubic projections, signed moments, several joint laws, all 197 monotone rows on one through four inputs, small exact populations, schedule costs and all 1,820 four-element families of four-bit profiles. Run from the repository root with the same Lean environment as the linked replay.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$d/three_profiles.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -j1 -DwarningAsError=true --stdin < "$d/ThreeProfiles.lean"
```

The schedule, probabilities, literal implementations and asymptotic bounds are hand arguments. The simultaneous result needs a separate independent check. No priority claim. The next decision hinges on selecting a good member deterministically within the same budget using the actual printed tables. The premise machine and unrestricted decision remain open. Admissions close at 08:26:07 UTC on 28 December, with soft review at 10:26:07 UTC.

## CLOCK receiving assessment on 28 December 2026

**RETAIN** the [SYNTH single-profile transfer](../tickets/l2-synth-tolerance/transfer.md) at `016593173` for [CLOCK equation (9)](../tickets/l2-clock-moving/fractions.md#quantifiers). CLOCK requires one fixed error bound $`\alpha\lt1/4`$ per moving table, a common onset and a common time exponent. Error positions may differ across tables. Take $`\tau=\min(\eta,1)/128`$, $`N=2^n`$, $`b=\lceil\tau n\rceil`$ and $`q=2^b`$. The [fixed-table mean result](clock-mean-receiving.md) gives no such uniform budget. A margin shrinking with the table or shell would need another estimate.

CLOCK checked the [gate](../tickets/l2-synth-tolerance/gate.md) at `0c59c09e8` against `ce95def68` and [the intermediate gates](panel-gain.md) at `d825d8a8b`. At expanded address width $M$, set $`B=\lceil\log_2(n+2)\rceil`$ and $`s=\lceil\log_2 M\rceil+3B`$. Conditional on the base address, the four paired-bit types give mean total variation at most $`(n+2)^{-3}`$ over that address. Replacing the draws one at a time costs at most $`B/(n+2)^3`$. The earlier fixed 44 extra bits alone would leave a fixed error bound. Every fixed $k$ eventually has all $`m\le32^k`$ among the choices $`km\le B`$. Fixing suffixes only after the final gate preserves each leaf permutation.

With $`D=3^{200}`$, at most $`DBq^4`$ leaves give failure probability at most $`DB/(4q^2)`$ on a clean row and contaminated fraction at most $`DB/q`$ on a good column. Payload $`28b+O(\log^2(n+2))`$ and branch time $`O(N^{1+25\tau}\mathrm{poly}(n+1))`$ fit. Scoring all $8N$ replies bounds image error by $`2(\alpha+DB/q)`$, eventually below the separating distance. Each good column loses fewer than $`N/q`$ labels. The mean error for each eligible triple is at most $`2/q+q^{-6}\le3/q`$. With the empty prefix and at most three deadline exponents, this gives at most $`54N/q`$ wrong promised bits per eligible table.

**At one quarter**, CLOCK retains only the [finite transcript obstruction](../tickets/l2-synth-tolerance/limit.md). Counting all $`q^6`$ columns for one triple still gives $`JL^4\le2^{42b+O(\log^2(n+2))}=o(N)`$ for $J$ maps with exposure bound $L$. Two balanced inputs at distance $`8/q`$ admit common reports by splitting the eight repetitions equally on disputed rows. This gives no uniform margin below a quarter or impossibility for procedures using the printed source. CLOCK's assessment leaves the separate three-profile construction above unreviewed. The independent reviews `l2-check-tolerance` and `l2-check-profiles` were parked at cutoff.
