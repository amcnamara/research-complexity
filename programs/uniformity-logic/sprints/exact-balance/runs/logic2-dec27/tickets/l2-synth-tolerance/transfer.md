# Moving tables with any fixed error fraction below a quarter

SYNTH · [Decision](../../../../../../OBLIGATIONS.md) · [Gate](gate.md) · [Readout inequalities](Readout.lean) · [Controls](readout.py)

## Statement

Keep the [CLOCK syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) and the [moving-table quantifiers](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#quantifiers). Fix rational $`\eta\gt 0`$. For positive $L$ put $`a_\eta(L)=\lfloor(1+\eta)\log_2(L+1)\rfloor`$. A word is successful if **some** legal history accepts it from tick zero through tick $`2^{a_\eta(L)}`$ inclusive. Count the word once. For a table $v$, force the reply at length $L$ to zero if the successful fraction is at most $`1/3`$, to one if at least $`2/3`$, and leave it free otherwise.

Suppose one deterministic procedure on separated $`1^L,v`$ runs in total time $`2^{O(L+1)}`$. On every sufficiently large dyadic shell $`I_W=[W,2W)\cap\mathbb Z`$ assume

```math
 \max_{v\ {\rm valid},\ |v|\le\eta\log_2 W}
 \frac{\#\{\text{wrong forced replies in }I_W\text{ for }v\}}{W}
 \le \alpha,\qquad 0\le\alpha\lt 1/4.
 \qquad (1)
```

Use zero for an empty maximum. The onset is common to all these moving literal tables. Their error sets can differ arbitrarily. A limsup strictly below $`1/4`$ suffices. Neither the constant nor the onset is supplied.

Take $`N=2^n`$ and

```math
 \tau=\min(\eta,1)/128,\quad b=\lceil\tau n\rceil,\quad q=2^b .
```

For a valid table $e$, prefix $w$ with $`|e|,|w|\le b`$ and **fixed** integer $`0\le a\le\lfloor(1+\tau)(n+1)\rfloor`$, let $`p_r`$ be the fraction of **all** words of length $r$ starting with $w$ and successful for $e$ through tick $`2^a`$. Allow the empty prefix. Given the unary shell, one deterministic procedure computes estimates in $`[0,1]`$ for all these triples in $`2^{O(N)}`$ total time, with

```math
 \frac1N\sum_{r\in I_N}|\widehat p_r-p_r|\le 3/q
 \qquad (2)
```

for each triple on every sufficiently large shell. No sparsity, balance, known support or gap for the $`p_r`$ is needed.

The [original comparison](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md) used $`2^{-36}`$ in (1). The [three further gate choices](https://github.com/amcnamara/research-complexity/blob/d825d8a8ba7e94fe1e11e33d31761562fd35c94e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/panel-gain.md) gave $`1/128`$. We extend the separation **before** fixing any suffix and compare the $8N$ replies directly, preserving all the exponents in (2).

## A finite map calculation

First allow any $`1\le b\le n`$. Put $`B=\lceil\log_2(n+2)\rceil`$, $`D=3^{200}`$. Write $`\Delta`$ for relative Hamming distance. The family below uses at most $`DBq^4`$ leaf occurrences per row and

```math
 20b+O(\log^2(n+2))
 \qquad (3)
```

bits per map, including its entire suffix. For every $`k\ge3`$ with $`k32^k\le B`$ and any Boolean strings $`x,y`$ of length $N$,

```math
 \Delta(x,y)\ge1/q\quad\Longrightarrow\quad
 \max_F\Delta(F(x),F(y))\ge
 \frac12-3(31/32)^k-\frac{B}{(n+2)^3}.
 \qquad (4)
```

In particular the right side is $`1/2-o(1)`$ by taking the largest such $k$ eventually. This rate can be extremely slow. The family depends only on $`n,b`$.

**Two published stages.** Use the [initial step](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#one-step) and its [iteration](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#fitting-the-entire-family) on the entire expanded strings. When their distance $p$ is below $`2^{-32}`$, take the largest power $`2^j\le1/(4p)`$. The cited threshold step raises it to at least $`2^{-8}\sqrt p`$. Enumerate all schedules with at most $`4\lceil\log_2(b+2)\rceil`$ steps, $`j\ge2`$, $`\sum j\le4b`$ and every threshold at each step. This attains $`p\ge2^{-32}`$ somewhere in the list. There are at most $`q^4`$ leaves. At current address width $M$ a step adds four fields of degree $`j+\lceil\log_2 M\rceil`$. Together the stages so far use at most $`16b+O(\log^2(n+2))`$ extra address bits and $`4b+O(\log^2(n+2))`$ schedule bits.

Now list all sequences of up to 200 binary AND, binary OR or ternary majority gates, using the [extra coordinates](https://github.com/amcnamara/research-complexity/blob/d825d8a8ba7e94fe1e11e33d31761562fd35c94e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/panel-gain.md#fitting-the-extra-coordinates) with three fresh field pairs per level of degree $`44+\lceil\log_2 M\rceil`$. Indeed if $`2^{-32}\le p\le1/16`$ and $`a_0,a_1`$ are joint zero and joint one masses, the best independent single-disagreement contribution is

```math
 p\max(2a_0,2a_1,6a_0a_1)\ge29p/24 .
```

The cited shift comparison loses at most $`9\cdot2^{-44}`$ so the gain factor is at least $`9/8`$. Thus some schedule reaches $`1/16`$, at a leaf multiplier at most $D$ and $`O(\log(n+2))`$ more address bits. Both stages allow early stopping. Keep every schedule, including all empty choices.

**Final stage.** Allow stopping, or take either orientation in the [positive gate lemma](gate.md#one-finite-calculation) with integers $`k\ge3,m\ge1,km\le B`$. If the current distance already reaches half, stop in the existence proof. Otherwise the lemma applies on the whole expanded space. For any $k$ in (4) the required $`m\le32^k`$ is included. No marginal, distance or selected gate is advice.

At current width $M$ append $km$ independent pairs of fields of degree

```math
 s=\lceil\log_2 M\rceil+3B .
```

A uniform expanded address has a uniform base $z$ and these independent fields. For each pair $`(a,c)`$ take the draw $`z\oplus\psi(a,c)`$ using the [powering construction](https://johanhastad.se/almostindep.pdf#page=10), Construction 3 and Proposition 3. Specifically $`\psi(a,c)_i`$ is the binary dot product of the polynomial-basis coordinates of $`a^i`$ and $c$ in $`\mathbb F_{2^s}`$ for $`0\le i\lt M`$, including $`a^0=1`$. Every nonconstant parity has bias at most $`\lambda=M/2^s\le(n+2)^{-3}`$ in absolute sign expectation. The parity mask gives a nonzero polynomial of degree below $M$, and off its roots the dot product with $c$ is fair.

Given $z$, one draw has a law $`\pi_z`$ on the **four paired bits**. Let $`\pi`$ be their population law. For each type $u$ with indicator $`f_u`$, convolution by a shift multiplies each nonconstant Walsh coefficient by a number of absolute value at most $`\lambda`$. Parseval in uniform probability normalization gives

```math
 \mathbb E_z |\pi_z(u)-\pi(u)|
 \le\|\pi_z(u)-\pi(u)\|_2
 \le\lambda\sqrt{\pi(u)(1-\pi(u))}\le\lambda/2.
```

Thus $`\mathbb E_z\,{\rm TV}(\pi_z,\pi)\le\lambda`$. Given $z$ the draws are independent. Changing their laws to $`\pi`$ one at a time changes the conditional probability of **any** event, including disagreement of the two outputs, by at most $`km\,{\rm TV}(\pi_z,\pi)`$ in total. At a single step average over all other draws first. This avoids a factor exponential in the number of inputs. Averaging over $z$ and using the gate lemma proves the bound on the full enlarged string.

**All suffixes.** Each stage acts on the entire preceding address space. Only now fix every possible suffix beyond the original $n$ bits, obtaining one map with $N$ rows for each schedule and suffix. Their average distance for that schedule is its expanded distance, proving (4). At each specified path the fields of the outermost draw are fixed. Its shift changes the preceding address by a constant XOR, so all earlier fields remain fixed along the path as well. Each leaf is a permutation of the original positions, even if several paths coincide.

Before the final stage $`M=O(n+1)`$. Its $`2skm=O(\log^2(n+2))`$ suffix bits, self-delimiting $`k,m`$, stop and dual flags, and constant panel choices fit (3). There are at most $`1+2B^2`$ final choices. Use the first monic irreducible found by enumerating and checking all monic divisors of positive degree through half the candidate degree. The [original construction cost](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#fitting-the-entire-family) includes existence and pays $`O(2^{2s}{\rm poly}(s))`$ per field, polynomial in $`n+1`$ for **both** added stages. Recomputing fields and listing one row tree still takes $`q^{12}{\rm poly}(n+1)`$, including $DB$ copies of the original tree. Enumerating the maps costs $`2^{20b+O(\log^2(n+2))}`$ apart from their evaluations.

## A table for each map and column

Return to $`b=\lceil\tau n\rceil`$. Put $`W=8N`$, $`R=q^6`$, $`T=q^{20}`$. For $`1\le i\le R`$ let $`x^{(i)}_{r-N}=\mathbf1_{\{p_r\ge i/R\}}`$. For each $`e,w,a,n,i,F`$ build one literal table using [CLOCK's empirical test](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#turning-a-row-into-forced-replies) with the added positive gates. The row at $`L\in I_W`$ is $`(L-W)\bmod N`$. This gives eight lengths per row.

On the uniform word of length $L$ use a mask of $2N$ bits and then $`2N+T-1`$ bits for $T$ consecutive windows of width $2N$. The sum fits since $`20\tau\lt 1`$. Ignore the remainder. XOR every window with the common mask. Two distinct masked windows are uniform and independent. Given both targets and raw bits before the later window, moving left to right the XOR of the targets determines each later bit from its earlier partner, then the mask is fixed. The remaining bits are free. See the [trial count](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies).

Project the same trials onto the first $r$ bits at a leaf with address $`r-N`$. The empirical successful fraction $`g_r`$ for both the prefix and history tests has expectation $`p_r`$, variance at most $`1/(4T)`$, and

```math
 \Pr(|g_r-p_r|\ge q^{-7})\le1/(4q^6).
```

The table checks the threshold tree on bits $`\mathbf1_{\{g_r\ge i/R\}}`$. At a positive threshold choose the required number of distinct child **occurrences** and verify each. At a leaf choose $`iT/R`$ distinct trial indices in increasing order and certify the prefix and one legal history at each. Words can repeat. By induction this accepts precisely on truth of the empirical tree, including coinciding leaves. No negative certificates are needed.

Call a label near if $`|p_r-i/R|\le q^{-7}`$ and write $`a_i`$ for their number. On a row with no near leaf, the failure probability of reproducing every leaf value is at most $`DB/(4q^2)`$ by a union bound. This is eventually below $`1/3`$, so the true output is forced on **each** of the eight lengths. No independence across leaves is used. At most $`DBq^4a_i`$ rows of any given map can touch a near label, by the leaf permutations. If $`q^5a_i\le N`$ call the column good. Its contaminated fraction is at most $`DB/q=o(1)`$ even for adversarial intermediate fractions.

## Use the full reports

For the fixed triple and column let $`Y_{i,F}`$ be all $8N$ replies in length order. Denote by $U$ eightfold repetition of a whole string. Minimize over Boolean strings of length $N$ $x$, with lexicographic ties,

```math
 \max_F\Delta(UF(x),Y_{i,F}).
```

On every good column $`x^{(i)}`$ has score at most $`\alpha+DB/q`$ by (1), counting every contaminated position as wrong. Any minimizer therefore differs from the true image in relative distance at most $`2(\alpha+DB/q)`$ **in each map**, since repetition preserves distance. Eventually this is strictly less than the right side of (4) at the largest admissible $k$. Thus fewer than $`N/q`$ labels are wrong on each good column. The optimization uses no goodness test. Collapsing the eight replies by majority first would permit a factor two loss on forced errors.

For $`q\gt 2`$ the near intervals are disjoint, so $`\sum_i a_i\le N`$ and at most $`q^5`$ columns can fail goodness. Count all their labels as wrong. At each length average the $R$ decoded bits. The average of the true bits is $`\lfloor Rp_r\rfloor/R`$ even at the endpoints. By the triangle inequality the mean absolute loss is at most $`2/q+1/q^6\le3/q`$, giving (2).

## Uniform costs

* Use the [arbitrary-input movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) and [literal listing](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/clock.md#literal-table-width) as in [CLOCK's charge](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#paid-sizes-and-clocks). Store the raw $`e,w`$ with lengths, $`a,n`$, the $6b$ bits of $`i-1`$ and (3). Frame the short integers by unary bit length, a zero and the numeral. Retain leading zeros of raw strings. The payload is at most $`P=28b+O(\log^2(n+2))`$ bits. With rate $`\nu\gt 2/5`$ the literal has length at most $`P/\nu+O(\sqrt P\log_2(P+2))\le70\tau n+o(n)\le\eta\log_2 W`$ eventually. This includes the fixed continuation and its auxiliary tape triples. Loading and generation cost polynomial time in the payload, restoring the input on successful loading.
* Use a fixed interpreter for the chosen rational $`\eta`$. Scan the length and check the block. Reject on syntax failure. Compute floors by integer powers and bit lengths. Traverse the tree in depth-first order with child counters and path fields on short work tapes. Scan trial indices in order with include or skip choices. Use [one shared sequence of source rows](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) per selected word, including the empty history for initial acceptance. Check the state path and replay that same sequence on every source tape. Check every read and every left boundary even on a last move into acceptance. Allow the final legal tick and no later tick. The [one-sided sweeps](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps) cost $`(N+2^a){\rm poly}(n+1)`$ per trial, including seed scans, prefix test, initialization, clearing and resets.
* The branch cap, including failed paths and $`DBq^4 T`$ possible leaf trials, is

```math
 \big(q^{12}+q^{24}(N+2^a)\big){\rm poly}(n+1)
 =O\big(N^{1+25\tau}{\rm poly}(n+1)\big)
 =o(N^{1+\eta}).
```

The physical deadline $`2^{a_\eta(L)}\gt (L+1)^{1+\eta}/2`$ allows this entire computation eventually. The inner cutoff stays $`2^a`$.

* Descriptions, prefixes, exponents, grid columns, maps including suffixes, and queried lengths have polynomially many choices in $N$. Evaluate **all** required replies including writing unary inputs and reading the outputs. In each column separately enumerate $`2^N`$ candidate strings with polynomial work per string, including sequential access, map evaluation and distance comparisons. The estimates then require only additions and dyadic division. A joint search over all grid-valued vectors could exceed the time bound. All work here fits $`2^{O(N)}`$ with one exponent. Use polynomial scan limits for overlong descriptions and defaults for failed syntax, width or seed-fit checks. No asymptotic onset needs to be computed.

## Consequences and controls

With empty prefix the exponent $`a_\tau(r)`$ takes at most three values on a shell. Use the corresponding separate estimates in (2) and threshold at half. Each wrong promised bit costs at least $`1/6`$ loss. This yields at most $`54N/q`$ mistakes per eligible table at parameter $`\tau`$, hence the [vanishing premise](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#quantifiers) there. The [sparse census corollary](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/moving.md#every-promised-label-in-the-census-regime) then applies with $`\chi=\min(\tau,1/2)/5`$, charging **all** labels above $`1/3`$. This substitution uses the reduced parameter.

Under the same [fixed graph image and batch definitions](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#image-and-batch) and [layout premises](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md), equations (18)–(21) of the [consistent prefix proof](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#a-consistent-prefix-construction) use precisely (2) at this step. They give $`P^\infty_{\tau/60}`$, one deterministic polynomial unary batch estimating every inclusive cumulative count by prefixes of a common bit sequence, with a power saving in the shell mean of the worst normalized prefix error. The [return to local tests](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#returning-to-the-local-tests) gives both local losses for rational $`0\lt \sigma\lt \tau/90`$. The comparisons [back to gap replies](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#local-conditions) allow further positive exponent losses. This preserves the existential comparison at some positive parameters. We make no inference here from merely vanishing unweighted mean.

A useful easy control is the [waiter and illegal final move](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/control.md#a-waiter-next-to-an-illegal-move). At a sufficient deadline one literal succeeds on every word and the other on none. They can be recognized and evaluated directly. Likewise on the [accepting and stuck frames](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md#an-accepting-frame-and-genuine-uncertainty-in-the-rank), test the graph size for the form $`2c(2j+4+(j+2)^d)^2`$ by exact division, square test and binary search in the increasing inner expression. Parse the numeral of $j$ for the fixed frame followed by unary padding. Binary lengths and arithmetic work are polynomial in the bit length of the size. The two answers follow from the initial state and absence of transitions. The compiler is unchanged. Representation width or confusion of two abstract transcripts gives no time lower bound for source-aware recognition. Premise (1) is unproved and (2) still allows isolated errors.

[Readout.lean](Readout.lean) checks a hybrid telescope, the full eight-reply triangle inequality, strict margin and averaging arithmetic. [readout.py](readout.py) checks the conditional shift comparison on all 65,536 ordered pairs of eight-bit strings and the leaf budget on 88,064 map and spoiled-set pairs. On the [small CLOCK test family](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/decode.py) of 344 maps, every one of 256 messages won uniquely with 15 edited bits per map, including one entire row. In a targeted test the full scores were 15 and 17 out of 64. Majority reversed the comparison to 3 and 1 out of 8. There were 147,422 grid comparisons including 28,669 near cases, and 24 seed and leading exponent checks. These finite controls do not verify the literal implementation or the asymptotic steps.
