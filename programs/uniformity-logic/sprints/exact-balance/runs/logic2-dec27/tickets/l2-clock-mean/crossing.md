# A finite test for independent crossings and the census it protects

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Graph equivalence](mean.md) · [Finite lemmas](Crossing.lean) · [Replay](crossing.py)

**Consequence of (22).** One consistent sequence in statement 4 of [the comparison](mean.md#objects-and-statements) can also estimate **every word cut of every fixed target table** at all bounded linear deadline ratios on certain lengths. The lengths may be identified by high acceptance of a **different** fixed table. The conclusion holds simultaneously for truly high and predicted high lengths. There is a test for when independent upper crossings guarantee this protection. It uses a single finite experiment with a strict inequality. Neither that experiment nor a qualifying table is additional input.

Use the [signed rank method](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#realizing-a-row-by-legal-gap-inputs) and the [ordered sampler](https://github.com/amcnamara/research-complexity/blob/104cd0ec82bbe6afa670f75a72df2500e4588f58/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/scan.md#result). Their hand proofs are dependencies of the algorithmic consequence. The finite criterion below is independent of those implementations. It strengthens the quantifiers in the [short-list application](https://github.com/amcnamara/research-complexity/blob/0f0b03878f9eeababe09653f87aead84f609c825/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/lists.md#a-sufficient-condition-directly-on-independent-draws) and identifies the same class of independent experiments, with a different readout. All conclusions here concern the original acceptance events, with existential paths and unchanged word prefixes.

## Criterion

For dyadic $N$ use all lengths $`r\in I_N`$ and uniform words of $2N$ bits. A fixed table $v$ gives events $A_r$ by testing the first $r$ bits through tick $32N$, with probabilities $`p_r=p_v(r)`$. The next equivalence works for arbitrary events as well. All statements can be restricted to the same unbounded sequence of blocks.

Fix $`0\lt t\le1`$. On $k$ independent words, apply the same increasing Boolean function $f$ to the $k$ membership bits of each length. Increasing allows equality. Let $S$ be the list of lengths passing. Write

```math
 g_f(x)=\Pr\{f(Y_1,\ldots,Y_k)=1\},\quad
 Y_i\ \text{independent Bernoulli}(x),\qquad
 T_{N,k,b}(f)=\Pr\{|S|\gt b\}.
```

The following are equivalent. Letters $k,K$ in this section count observations. The caps are nonnegative integers.

1. There are a fixed $`k\ge1`$, an increasing $f$, a cap $`b\ge0`$ and $`\delta\gt0`$ for which eventually

```math
 T_{N,k,b}(f)\le g_f(t)-\delta .
 \qquad (7)
```

2. For some rational $`0\lt\theta\lt t`$ and constant $`\eta\gt0`$, for arbitrarily large fixed $K$ there is a fixed cap $`b_K`$ such that with block liminf probability at least $\eta$, at most $`b_K`$ lengths have empirical fraction at least $\theta$ on $K$ independent words.
3. For some rational $`0\lt\theta\lt t`$ there are **one cap** $B$ and a constant $`c\gt0`$ such that for all sufficiently large blocks and all sufficiently large $K$, the probability that more than $B$ lengths reach $\theta$ is at most $`\exp(-cK)`$. The two starting indices are independent.

Thus a certificate using any increasing function can be replaced by one using an ordinary threshold. The result includes all exceptional lengths. No information about their identities enters it.

**From 2 to 1.** Take one large allowed $K$. The response at $t$ to the threshold $`\lceil K\theta\rceil`$ exceeds $`1-\eta/4`$ by variance, while overflow is eventually at most $`1-\eta/2`$. Use $`\delta=\eta/4`$. Statement 3 implies 2 immediately.

**From 1 to 3.** Fix a rational $`0\lt\theta\lt t`$ with $`g_f(\theta)\ge g_f(t)-\delta/4`$ by continuity. On a sample of $`K\ge k`$ independent words, consider all ordered $k$-tuples of distinct **positions**. Let $U$ be the proportion on which the list overflows $b$. Its expectation is $`T=T_{N,k,b}(f)`$. Use [Hoeffding, 1963, section 5a, (5.5)–(5.7), pp. 24–25](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=12) on this statistic, symmetrizing the kernel by averaging over the orders if necessary. In detail, randomly permute the sample, cut into $`m=\lfloor K/k\rfloor`$ disjoint groups of size $k$, and drop the remainder. The conditional expectation of the mean of the overflow indicators is $U$. Unconditionally the groups are independent. Jensen applied to the exponential of the centered mean gives the same upper tail bound as for $m$ bounded independent variables,

```math
 \Pr\{U\gt T+\delta/4\}\le\exp(-m\delta^2/8).
 \qquad (8)
```

For a length with empirical fraction $`x\ge\theta`$, sampling positions with replacement gives success probability $`g_f(x)\ge g_f(\theta)`$. Sampling without replacement loses at most $`k(k-1)/(2K)`$ by conditioning on no position collision. For large $K$ this is at most $`\delta/4`$. Outside the event in (8), the proportion of tuples on which this length passes **and** the list is retained is therefore at least

```math
 g_f(t)-\delta/4-\delta/4-(T+\delta/4)\ \ge\ \delta/4 .
```

The sum of retained proportions over **all** lengths is at most $b$. Thus $`B=\lfloor4b/\delta\rfloor`$ suffices, with $`c=\delta^2/(16k)`$ for $`K\ge2k`$. No union over the $N$ labels is needed. This establishes the exchange of limits in 3. Large $K$ is used only in this analytical equivalence.

## What a single sequence can do

For any fixed $v$ let $`\widehat p_r`$ denote the fraction of ones in the sequence for the term $`(v,r,\log_2(32N))`$. Assume (22), equivalently statement 2 of [mean.md](mean.md#objects-and-statements). One sequence with the earlier conclusions can satisfy the following on every sequence of blocks where (7) holds for $v,t$. For **each** fixed target $e$ and fixed finite $`C_0\gt0`$,

```math
 \max_{\substack{r\in I_N\\[0pt]\max(p_r,\widehat p_r)\ge t}}
 \ \max_{2^a\le C_0(r+1)}
 d_{e,r,a} \ \longrightarrow\ 0 .
 \qquad (9)
```

Here the discrepancy is for the actual first $l$ words simultaneously for every $l$, normalized by $`2^r`$. An empty maximum is zero. The target and selecting table may coincide. They can also be independently chosen. The same estimates still have vanishing block mean on unrestricted inputs.

* Take $t=2/3$ and $e=v$. The proof below protects even the lengths with either fraction at least $t'$ for some $`1/3\lt t'\lt2/3`$ depending on (7). To avoid knowing $t'$, we give an explicit bit rule using fixed tests below. This covers a limiting background strictly above half when (7) holds at $2/3$.
* For a ceiling $`0\le h\lt1`$, if (7) holds for every rational $`t\in(h,1)`$, the maximum error in $`(p_r-h)_+`$ tends to zero. A discrepancy of fixed size puts at least one fraction above a fixed rational $t$ by a fixed margin. This includes the [independent criterion above half](https://github.com/amcnamara/research-complexity/blob/0f0b03878f9eeababe09653f87aead84f609c825/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/lists.md#a-sufficient-condition-directly-on-independent-draws) and hence the [bounded exceptions and sublinear expected log trace condition](https://github.com/amcnamara/research-complexity/blob/104cd0ec82bbe6afa670f75a72df2500e4588f58/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/scan.md#result). At $h=1/2$ comparing the fraction with $7/12$ suffices for the bits.
* Any fixed linear-time selection test with constant positive probability of returning the length in a bounded list also gives (9) on those lengths directly, without the independent crossing condition. The list can be defined by existence of legal paths. In particular this protects every position of any such test with deterministic membership and bounded support per block.

## From independent words to a selectable list

Use the [effective trials](https://github.com/amcnamara/research-complexity/blob/104cd0ec82bbe6afa670f75a72df2500e4588f58/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/scan.md#routing-in-linear-tape-time) at fixed $k$. Each trial takes a $4N$-bit seed to $k$ observations of $2N$ bits in a fixed linear time. On every single event, every fixed trial gives the independent membership law to within $o(1)$ in total variation, uniformly in the event. For each fixed $k$ at least one trial also transfers disjunctions of arbitrary predicates on the respective membership vectors of up to $N$ events with $o(1)$ error uniformly. For $k=1$ just use a uniform word. No expansion test or choice of good trial is supplied.

Here is a direct way to use only the disjunction estimate for the joint step. Independently retain each label with probability $\gamma$, on paper only. For every fixed subset the event that any of its labels passes is one of the disjunctions. Averaging, the two expectations of $`1-(1-\gamma)^{|S|}`$ differ by $o(1)$ for the good trial. For a new fixed cap $B$ its overflow probability is bounded by

```math
 T_{\rm trial}(B)\le T_{N,k,b}(f)+ b\gamma+(1-\gamma)^B+o(1).
 \qquad (10)
```

Indeed on the independent side the detection probability on a short list is at most $b\gamma$. On the trial side a list larger than $B$ escapes with probability at most $`(1-\gamma)^B`$. First choose small positive $\gamma$, then large $B$ so the two prices total below $`\delta/4`$. For that fixed trial and cap, (7) gives $`T_{\rm trial}(B)\le g_f(t)-\delta/2`$ eventually. This reasoning requires no random deletion or evaluation of a growing predicate inside the CLOCK machine.

For any trial let $`W_r=\Pr\{r\in S,\ |S|\le B\}`$ and $`T'=T_{\rm trial}(B)`$. Each fixed trial satisfies

```math
 g_f(p_r)\le W_r+T'+o(1)
 \qquad (11)
```

uniformly in $r$ by its single-event guarantee. The pass predicate is a legal selection test. Choose any bit mask accepted by $f$ and witness all its one positions by legal accepting paths on the corresponding original prefixes. The actual membership vector dominates this mask. Conversely the true vector itself is a permitted choice. Use a fixed explicit truth table checked for monotonicity, paying for production. No certificate for a missing path is used.

## Estimating the retained contributions

For a fixed target $e$, integer $u$ and fixed prefix $w$, let $`P_{r,w}`$ count, as a fraction of all words, successful words at $`a=\log_2 N+u`$ that begin with $w$. Use zero on undefined small cases. For each fixed selection test and fixed cap $B$ we obtain clipped estimates

```math
 \widetilde W_r=W_r+o(1),\qquad
 \widetilde D_r=W_r P_{r,w}+o(1),\qquad
 \widetilde T=T'+o(1)
 \qquad (12)
```

uniformly in $r$. In particular use $`u=5,w=\varnothing`$ for the one-deadline fraction of $e$. For positive evidence use [the signed rows](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#realizing-a-row-by-legal-gap-inputs) as follows.

* Encode the row index $`0\le s\lt N`$ by external length $`m=8N+s`$. Decode $N$ as an eighth of the largest dyadic at most $m$. Use the first $4N$ bits for the selection seed and the next $2N$ as independent data, ignoring padding. At position $`r=N+i`$ the row sign is $`(-1)^{\langle s,i\rangle}`$ using the binary inner product modulo two.
* For each exact size from one through $B$ and each rank, ask for an increasing tuple of that many passing lengths with the prescribed sign at this rank. Subtract the same qualification with one further distinct passing length outside the tuple. For the product measurements require also that the data prefix of length $r$ at that rank starts with $w$ and passes the target test, in **both** qualifications. Below the requested size both events fail. At larger sizes every successful tuple extends with its original qualification unchanged. At equality the tuple is unique as an ordered list, regardless of path multiplicity. Difference of the probabilities thus leaves just the desired atom, times $`P_{r,w}`$ for the data version. Subtract negative from positive and sum over sizes and ranks. The separate overflow test guesses $B+1$ distinct passing lengths. At $B=0$ both retained arrays vanish.
* Each fixed test has an explicit linear bound. The selection and data tallies use the base of the source block. In particular $32N$ is used even at $r=2N-1$, and the internal target tally is exactly $`2^{\log_2 N+u}`$. Check initial states, every head movement and inclusive final ticks as in [the grid construction](mean.md#from-2-to-3-by-nested-integer-intervals). Use the [grouped bill](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) at $m$ for each fixed raw predicate. The entire internal acceptance test already stops within the paid bound. Its external deadline is $`16\cdot16N`$ for $`8N\le m\lt9N`$. The raw test is one fixed table, independent of the row and block.
* Estimate each raw fraction by statement 3 of [mean.md](mean.md#objects-and-statements) at its external deadline and full cut. Use that earlier procedure **before** the present modification. The $N$ distinct lengths in $`[8N,9N)`$ lie in a shell of size $8N$, so mean absolute error tends to zero. Internally its grid calls are at most $`3m\lt27N`$, including when a grid crosses the next dyadic seam. The affine map for each fixed grid remains injective. The resulting signed rows are Walsh transforms of the claimed arrays. Orthogonality follows by flipping a bit at which two columns differ. Inverting and dividing by $N$ bounds the error at every coordinate by the mean absolute row error. Average the overflow estimates. This proves (12).

These estimates also work for any fixed selection relation of the [original type](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers) with a $4N$-bit seed and declared linear clock. For such tests alone, no sampler theorem is used.

## One fit with no known good tests

For the fixed input $`e,u,w`$ first take the earlier estimated fraction $`b_r`$ from the difference of the two cuts at that cell. It has vanishing mean absolute error on every block sequence by (1). On the mesh $`0,1/N,\ldots,1`$ choose a vector $x$ minimizing

```math
 \frac1N\sum_r |x_r-b_r|
 +\max_r\sum_{i\le N}2^{-i}L_{i,r}(x_r).
 \qquad (13)
```

Enumerate tests from one. Give each fixed test its own bounded loss $`|\widetilde W_r x_r-\widetilde D_r|`$ using (12), including selection tests for **all** fixed tables $v$. At $`u=5,w=\varnothing`$, also include separate losses $`[g_f(x_r)-\widetilde W_r-\widetilde T]_+`$ for the trials using the input table $e$ as the selecting table. Skip failed constructions. Every fixed loss tends uniformly to zero at the rounded truth by (11), (12) and the Lipschitz bound $k$ for $g_f$ from coupling $k$ Bernoulli coordinates. The geometric tail makes the objective vanish there and therefore at the minimum. The first term preserves mean accuracy. For every fixed test,

```math
 \max_r W_r |x_r-P_{r,w}|=o(1).
 \qquad (14)
```

This follows by inserting both estimates from (12) and using $`0\le x_r\le1`$. Also, at the selecting table's own one-deadline fit we have $`g_f(x_r)\le W_r+T'+o(1)`$ uniformly.

To get bits for one term, use the integer tree of [mean.md](mean.md#from-2-to-3-by-nested-integer-intervals), now at depth $g$ taking the fitted value for each $w$ with radius $`2^{-2g-2}`$, intersected with capacity after scaling. Stop before any infeasibility. The same calculation as (4) works, since the full width is at most $`2^{-2g-1}`$. Finally force the root total to $`\lfloor 2^r x_r\rfloor`$ for the empty-prefix fit at this offset, adding the first necessary zeros as ones or clearing the first necessary ones. At any cut this adjustment costs at most the former total error plus the root fit error and one unit for rounding. Equivalently, if the normalized maximum cut error was $d$, it is now at most $`2d+|x_r-P_{r,\varnothing}|+2^{-r}`$ after normalization. Keep exact short terms intact.

For each fixed depth only finitely many fits are involved. On arbitrary blocks their normalized errors tend to zero in mean, so failure of any fixed tolerance in that finite family costs $o(N)$ lengths. On any lengths with a fixed test's $`W_r\ge c_0\gt0`$ their errors go to zero **uniformly** by (14). After root adjustment these two conclusions hold for all word cuts, by first fixing a depth and then letting it grow in the proof. As in (1), only finitely many offsets remain for a fixed bounded linear range after exact short histories. Consequently the modified estimator keeps all of statement 3, hence the same graph construction gives statement 4.

For $e=v$ and $u=5$ the one-deadline term is residual eventually. Its predicted fraction differs from its scalar fit by at most $`2^{-r}`$ uniformly. Thus (11) holds also with $`\widehat p_r`$ in place of $p_r$. On (7) take the fixed good trial and cap from (10). Whenever either fraction reaches $t$, we have $`W_r\ge\delta/2-o(1)`$ by monotonicity. Applying (14) with this same trial to **any** fixed target proves (9), with no target-dependent choice of protected lengths. By continuity the argument applies also for a sufficiently close smaller threshold. No common onset over all targets is inferred.

## An endpoint decision with unknown margin

For the bit consequence at $t=2/3$, use the estimates (12) with $e=v$, the original deadline and empty prefix. For each fixed trial, predicate and cap, take two nonnegative scores

```math
 Y=(\widetilde D_r-\widetilde W_r/2)_+,\qquad
 Z=\max\{0,\widetilde W_r/2-\widetilde D_r,\space
             g_f(2/3)-\widetilde W_r-\widetilde T\}.
 \qquad (15)
```

Maximize each score after weighting test $i$ by $`2^{-i}`$ over the retained tests. Return one if the first maximum is larger. The wrong score tends uniformly to zero on all promised coordinates by (11), (12), monotonicity and the geometric tail. For the good trial of (10), put $`s=g_f(2/3)-T'\ge\delta/2`$. A high length has $`W_r\ge s-o(1)`$ and hence $`Y\ge s/6-o(1)`$. At a low length, $`W_r\ge s/2`$ gives $`Z\ge s/12-o(1)`$, and otherwise the last term gives $`Z\ge s/2-o(1)`$. This trial has a fixed positive weight. Thus all required bits are eventually correct on these blocks. The product with independent data in (15) removes the low binomial response from the needed overflow margin. Compare the earlier [two-score test](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/ceiling.md#any-fixed-ceiling-strictly-below-the-high-promise). The bit procedure uses the same calculations internally. The graph batch writes only cumulative counts.

**Uniform cost.** Give the input length first. Use the earlier guards, explicit trial instructions and [rank caps](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#recovering-all-coordinates-and-sharing-one-estimator). Enumerate codes in length order, require explicit parameters bounded by $N$ and allow $N$ steps for production of the list for each of the first $N$ tests, including expansion of ports, routes, ranks, truth tables and fixed predicates. Use the declared linear clocks for general selections. A failed format, production, legality or size check omits the test. Each fixed genuine test eventually fits for each fixed target, offset and word prefix. Keep the earlier grid compilation caps for each raw fraction estimate, with bounded defaults on intermediate failures.

For (13), try all attained values of the sum of weighted local losses as caps, minimizing the first term separately per coordinate under each feasible cap. A minimum has a cap among those $`N(N+1)`$ values. Use deterministic ties. Rational arithmetic including $g_f$ on the mesh, signs, weights, products and comparisons uses polynomially many bits. Stop at depth $`\lfloor\log_2 N\rfloor`$ at latest, hence only linearly many prefix fits are needed per offset. Charge full readings of any earlier word vectors, even if only two cuts are used. All auxiliary lengths and calls have the same fixed linear upper bound in $N$, and all ordinary enumeration and writing costs are $`2^{O(N)}`$. This preserves one exponent for the word procedure and one polynomial for the graph batch. There is no request to witness an increasing number of external samples at one fixed test, or to evaluate (7) on true events.

## Checks against actual prefixes

**Two complementary groups.** Take $r=N$ as an exception, always accepting. Else accept if the first word bit equals the parity of $r$ and a further designated bit is one. For $`i=r-N\ge1`$ use zero-based position $i$, inside every corresponding word. This is a single finite CLOCK table by a length scan, geometric doubling, subtraction and a scan to the designated bit, with paid grouping. Ordinary fractions are $1/4$. For any fixed number of observations, condition on their first bits. In each parity group the remaining columns of designated bits are independent fair masks, with the number of columns tending to infinity.

For one observation and any fixed cap, passage by the identity overflows with probability tending to one. For two, even unanimity overflows with limiting probability $1/2$ since this is the chance both first bits agree. Any nonconstant increasing predicate accepts the all-one vector. Of the two-variable functions, the projections and disjunction overflow with probability tending to one. Thus no one- or two-observation test has (7) at $2/3$. For three use unanimity and cap one. Overflow is bounded by the chance all three first bits agree, $1/4$, below $`(2/3)^3=8/27`$ by $5/108$. The original observation positions are unchanged. The expected log trace condition fails since on $m$ independent words the larger parity group eventually displays all patterns on its at least $m/2$ compatible observations with probability tending to one for fixed $m$. The example illustrates eligibility, with an easy exceptional length.

**Equality.** Repeat the same event at every length, using strict lexicographic comparison of the first $N$ bits to the alternating prefix $`1010\ldots`$. Its measure tends to $2/3$. At any fixed cap all lengths pass together or none do, so $`T_{N,k,b}(f)\to g_f(2/3)`$ for each fixed test. All retained masses tend to zero. This is the [endpoint phenomenon](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/ceiling.md#what-breaks-at-the-endpoint) even without an exceptional length. Similarly, success on a distinct fair bit at each length makes every nonconstant increasing test overflow with probability tending to one. Both are easy arithmetic tables. These examples concern (7) and the given observations only. They exclude no unrestricted procedure.

## Verification

[Crossing.lean](Crossing.lean) checks the finite retained mass sum, the deterministic charge giving $`4b/\delta`$, the scalar thinning inequality, the weighted accuracy and both score margins. All six results report `propext`, `Classical.choice` and `Quot.sound` with the [same Lean toolchain and Mathlib](mean.md#checks-and-scope). [crossing.py](crossing.py) tests 23 nonconstant increasing functions through three observations, 9,211 with- versus without-replacement comparisons, 350 positive empirical margins, 5,120 signed positions, 92,340 perturbed scores and 36,408 root adjustments. These are exact finite checks. Concentration, calibrated sampling, machine construction, the common time bound and limits remain hand arguments. No priority or independent certification is claimed.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mean
python3 -B "$D/crossing.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true "../$D/Crossing.lean"
)
```
