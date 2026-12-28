# A crossing bound with shared exceptional events

SYNTH · Decision · Conditional proof · [Finite lemmas](Crossing.lean) · [Controls](shared.py)

## Question and result

Use the [one-deadline premise](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers). At length $r$ a valid fixed CLOCK table $e$ succeeds on a binary word if some legal indexed path accepts through the inclusive tick $`H_0(r)=16\cdot2^{\lceil\log_2(r+1)\rceil}`$, counting the word once. Assume one deterministic procedure on unary length and a table description, in common time $`2^{O(r+1)}`$. On each fixed table its errors at success fractions at most $`1/3`$ or at least $`2/3`$ have upper natural density zero. No rate is assumed.

Write $`N=2^J`$, $`I_N=[N,2N)\cap\mathbb Z`$ and $`U_N=\{0,1\}^{2N}`$ with uniform probability $`\mu`$. The actual event $`A_r`$ on $`U_N`$ uses the unchanged first $r$ bits and $`p_r=\mu(A_r)`$. All ordinary $`p_r`$ are at most half and there are at most a bounded number of exceptions. A pattern gives the memberships of one word in all ordinary events. A trace gives the memberships of one event on $m$ independent words. The trace assumption is

```math
\lim_{m\to\infty}\limsup_{N\to\infty}m^{-1}\mathbb E\log T_m=0 ,
\qquad (1)
```

where $`T_m`$ counts distinct traces. All block limits are along any qualifying unbounded sequence and logarithms in (1) are natural.

**Sufficient condition beyond polynomial pattern count.** Suppose a family of ideal events $`B_r`$ has the [previous trace and pattern bounds](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#answer-and-quantifiers), namely (1) on that family and at most $`N^D`$ patterns for some fixed $D$. Require $`\max_r\mu(B_r)\le1/2+o(1)`$. Allow at most $N$ auxiliary events $`E_j`$ and let each ordinary length use one of them, with arbitrary repetitions. Suppose for fixed positive integers $`s,a`$ and constant $C$,

```math
A_r\setminus B_r\subseteq E_{j(r)}\cup R_r,\qquad
\sum_j\mu(E_j)^s=o(1),\qquad
\sum_r\mu(R_r)^a\le C .
\qquad (2)
```

The auxiliary events and residuals may use the whole word. None of these sets, assignments or bounds are supplied to a machine. Include the exceptions by taking their ideals and auxiliary events empty and their residuals equal to their actual events, increasing the constant by at most the number of exceptions. An unused auxiliary event can always be dropped. The extra empty ideal increases the trace count by at most one and adds no pattern variability.

Then a **single** procedure recovers $`(p_r-1/2)_+`$ with vanishing maximum error on these blocks and answers every promised bit eventually. This criterion also works without (1) on the actual family. The extension over the previous result charges a shared event once in the middle sum of (2), even if it affects many lengths. With no shared or individual errors this includes the previous theorem. Under an additional fixed ideal ceiling $`h\lt 2/3`$ in place of the half ceiling the promised-bit conclusion still holds.

## Proof of the crossing estimate

Use a fixed test with sample count $k$, positive walk power $p$, rational $`1/2\lt \theta\lt 1`$ and list cap $b$. The same $k$ sampled words serve every length. A length passes if at least $`\lceil k\theta\rceil`$ of them succeed. Write $S$ for the list of passing lengths. On the [window walk](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#transfer-the-entire-signature-sequence), set $B$ to the least power of two at least $`4(1+(k-1)p)`$, $`M=2N/B`$ and $`H=M/B`$. For $`2N\ge B^2`$ start with one uniform word and add by exclusive-or $p$ independent increments between successive observations. Increment chunk $j$ is a length $M$ window at offset $jh$ in a fresh $2M$-bit string with fresh uniform $`0\le h\lt H`$. Total seed length is at most

```math
2N+(k-1)p(2M+\log_2 H)\le4N.
```

With $`\lambda=(B-1)/H=O_{k,p}(1/N)`$ the total variation cost for a partition with $L$ cells is at most $`(k-1)\lambda^p\sqrt{L-1}/2`$ by [the transition proof](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#charging-the-common-computation). Its proof replaces transitions from last to first, using contraction on each centered cell indicator. The following applications use different partitions.

* For the **ideals**, take $`p\gt D/2`$ and transfer all the ideal patterns together. By [the independent entropy estimate](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#independent-samples), for every fixed $`\gamma\gt 0`$ and sufficiently large fixed $k$ the probability that any ideal sample fraction exceeds its mean by $`\gamma`$ can be made arbitrarily small eventually.
* For **each auxiliary event** take two cells. By the independent union bound on $s$-subsets of positions and the two-cell estimate,

```math
\Pr\{\text{some } E_j\text{ receives at least }s\text{ hits}\}
\le \binom ks\sum_j\mu(E_j)^s+O_{k,p}(N^{1-p})=o(1)
\qquad (3)
```

for $`p\ge2`$. This sums over the different auxiliary events. All lengths charged to the same event use exactly the same words.
* For **individual residuals**, two cells per length bound the expected number receiving at least $a$ hits by $`\binom ka C+O_{k,p}(N^{1-p})`$. Apply Markov's inequality with a sufficiently large fixed $b$.

Take $`\gamma=(\theta-1/2)/4`$. Eventually each ideal mean is at most $`1/2+\gamma`$. Outside the first two bad events, a passing length needs at least $a$ residual hits as soon as $`2k\gamma\ge s+a`$. This is a pointwise union bound and permits all dependencies. Thus $`T=\Pr(|S|\gt b)`$ is at most $`1/4`$ eventually for suitable fixed $`p,k,b`$ at each fixed threshold. [Crossing.lean](Crossing.lean) checks the finite inclusion and summation steps. If the only residuals are the bounded exceptions then the probability of **any ordinary crossing** tends to zero in the iterated sense of (1). The same is true for independent draws. This does not assert a matching law at each fixed sample size in general.

## Uniform implementation

No experiment has to recognize its own eligibility. Every fixed test, including a test with too little power or the wrong cap, satisfies the [calibration](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#charging-the-common-computation) on every block. Write $`w_r=\Pr(r\in S,\ |S|\le b)`$ and $`f(v)=\Pr(\mathrm{Bin}(k,v)\ge\lceil k\theta\rceil)`$. The two-cell estimate on $`A_r`$ gives $`w_r-o(1)\le f(p_r)\le w_r+T+o(1)`$ uniformly in $r$ for each fixed test.

Use the [unchanged signed ranks](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#positive-evidence-and-delivery-through-one-deadline). A word at length $`m'=8N+t`$ for $`0\le t\lt N`$ supplies the common $4N$ seed with ignored padding. Guess an increasing tuple of passing lengths of a specified size up to $b$, with the specified Walsh sign at the named rank. Subtract the event requiring the identical qualification and one more distinct passing length outside the tuple. At a larger size every qualified tuple extends. Verify each threshold by distinct positions and one positive inclusive $32N$-tick path at each. Count the external word once. Sum signed rows and measure overflow separately with $`b+1`$ lengths.

[Sliding grids](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#from-sparse-bit-errors-to-mean-error-for-a-fraction) at lengths $`2m'+2q^2-1\le3m'\lt 27N`$ turn sparse promised errors into vanishing mean absolute row error for each fixed raw fraction. Fixed grid lengths are injective in $t$. Keep nested intervals up to a conflict or failed refinement so that a correct fixed prefix suffices off $`o(N)`$ rows. Normalized Walsh inversion gives vanishing maximum coordinate error and averaging gives vanishing overflow error. Clip the estimates to $`[0,1]`$. Minimize on the mesh of step $`1/N`$ the sum of distances of each $`f(v)`$ to its estimated interval $`[w_r,w_r+T]`$, weighting enumerated test $i$ by $`2^{-i}`$. Use fixed tie breaking and omit failed constructions. At rounded truth the loss tends uniformly to zero by calibration, the Lipschitz constant $k$ and the geometric tail. Thus every fixed term vanishes at the minimizer.

A fixed positive discrepancy between the two positive excesses puts some threshold in a fixed finite mesh between them with fixed margins. Take $k$ sufficiently large for the two binomial tails to differ by at least $`7/8`$ and choose $`p,b`$ as above. Both tails must approach one interval of width at most $`1/4+o(1)`$, a contradiction. Compare the minimizer to $`7/12`$. Full and empty lengths always and never pass, respectively. At threshold $`7/12`$ and $`k\ge576`$ the binomial tail errors at $`1/3`$ and $`2/3`$ are at most $`1/16`$ by variance. For fixed $`h\lt 2/3`$ choose $`\max(h,1/2)\lt \theta\lt 2/3`$, use $`\gamma=(\theta-h)/4`$ and apply the [two scores](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/ceiling.md#any-fixed-ceiling-strictly-below-the-high-promise) to the same intervals.

Each fixed branch generates its walk by linear scans and verifies a fixed number of simultaneous witnesses. The effective linear coefficient depends on the compiled test. [Paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) puts the entire branch under $`H_0(m')`$ and similarly normalizes each grid. Use exactly the [earlier production caps](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#uniform-cost), including at most the first $N$ tests, $N$ steps for each outer list, $`m'+1`$ steps per grid compilation and a description read cap of $`r+1`$ plus terminator. Every fixed choice eventually fits. Exact rational arithmetic, code production, grid refinement, test selection and final readout take polynomial overhead. All calls share one exponent so total time is $`2^{O(r+1)}`$.
