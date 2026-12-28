# Expected log trace count at a common deadline

SYNTH · Decision · Conditional proof · [Finite sign lemmas](Traces.lean) · [Exact controls](entropy.py)

## Answer and quantifiers

**Yes.** Under the [scalar premise](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers), the stated trace and pattern bounds suffice. One deterministic procedure recovers the positive excess above half uniformly on those blocks, and hence every promised bit. It uses neither the bounds nor the exceptional list. The class and its traces are used solely to analyze the procedure.

Let $e$ be a fixed valid CLOCK table. A word succeeds if some legal indexed path accepts from tick zero through $`H_0(r)=16\cdot2^{\lceil\log_2(r+1)\rceil}`$ inclusive at length $r$. Count a word once. Assume one deterministic procedure given unary length and table description, with common time $`2^{O(r+1)}`$. For each fixed table its errors on fractions at most $`1/3`$ or at least $`2/3`$ have upper natural density zero. No rate is assumed and either answer inside the gap is allowed.

Write $`N=2^J`$, $`I_N=[N,2N)\cap\mathbb Z`$ and $`U_N=\{0,1\}^{2N}`$ with uniform measure $`\mu_N`$. Let $`A_r`$ be the event on $`U_N`$ that the length $r$ prefix succeeds, and $`p_r=\mu_N(A_r)`$. Use an arbitrary unbounded sequence of qualifying dyadic blocks. On each, omit at most a fixed number of exceptional lengths. Let $`\mathcal F_N`$ consist of the ordinary $`A_r`$, with repetitions allowed and $`p_r\le1/2`$. Ignore finitely many initial blocks so that this class is nonempty.

* A **pattern** records the memberships of one word in every ordinary set. Assume at most $`N^D`$ possible patterns for some fixed finite $D$.
* A **trace** records one set's memberships on an ordered list of $m$ words. Let $`T_m`$ count distinct traces on $m$ independent uniform words, including multiplicities of sample positions. Write $`H_{N,m}=\mathbb E\log T_m`$ with natural logs. Assume

```math
\lim_{m\to\infty}\ \limsup_{N\to\infty}\frac{H_{N,m}}m=0 .
\qquad (1)
```

Every block limit in this note is along the qualifying sequence unless stated otherwise. The limit order is essential. At fixed $N$ the trace count is bounded by $N$. For [independent fair columns](https://github.com/amcnamara/research-complexity/blob/e530fe9fbee73208319299afaa01d54546a4c43e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-groups/slots.md#two-actual-tables), at fixed $m$ all $`2^m`$ traces occur with probability at least $`1-2^m(1-2^{-m})^J`$ when all $J$ groups occur. Thus the inner limit in (1) is $`\log 2`$ there. Even with at most $N$ joint patterns, some whole group passes unanimity with probability tending to one at every fixed sample count.

## Independent samples

The expected logarithm is the entropy in [Vapnik and Chervonenkis, Section 2.6](https://courses.grainger.illinois.edu/ece544na/fa2014/vapnik71.pdf#page=10). Their [Theorem 4](https://courses.grainger.illinois.edu/ece544na/fa2014/vapnik71.pdf#page=12) characterizes uniform convergence for a fixed class and distribution. Here both can change with $N$. We give finite inequalities in both directions so that the order of limits is explicit.

For $m$ iid words $`X_i`$ put

```math
\Delta_{N,m}=\mathbb E\max_{F\in\mathcal F_N}
\left|\frac1m\sum_{i=1}^m{\bf1}_F(X_i)-\mu_N(F)\right|.
```

Write $`f={\bf1}_F`$. Introduce an independent copy of the sample and independent fair signs $`\epsilon_i`$. Replacing each true mean by its independent sample estimate inside the absolute maximum can only increase the expectation by convexity. The paired differences have unchanged law when independently swapping the two entries in each pair. By the triangle inequality this gives

```math
m\Delta_{N,m}\le 2\mathbb E Y,\qquad
Y=\max_f\left|\sum_i\epsilon_i f(X_i)\right|.
```

Conditional on the words there are at most $`2T_m`$ signed choices including the outer sign. For $`t\gt 0`$, each exponential moment is bounded by $`\exp(mt^2/2)`$ since $`\cosh t\le\exp(t^2/2)`$. Sum the moments to bound the moment of the maximum. Taking the conditional logarithm **before** averaging the words gives

```math
t\mathbb E Y\le\log 2+H_{N,m}+mt^2/2,\qquad
\Delta_{N,m}\le 2\sqrt{2(\log 2+H_{N,m})/m}.
\qquad (2)
```

The second inequality minimizes over $t$. [Traces.lean](Traces.lean) checks the finite step from an exponential moment to an average. No bound on $`\log\mathbb E T_m`$ is required. Markov's inequality and (1) now give arbitrarily small simultaneous deviation probability with sufficiently large **fixed** $m$, eventually in $N$.

### Converse for the independent comparison

In fact (1) is equivalent to vanishing $`\Delta_{N,m}`$ in the same iterated sense. Let $v$ be the VC dimension of the realized trace family on positions. Conditional on the words, choose a shattered set of $v$ positions. Choose a trace matching the positive signs on it, using only those signs. It earns $`v/2`$ in expectation inside the set and zero off it. Thus

```math
\frac12\mathbb E v\le \mathbb E\max_f \sum_i\epsilon_i f(X_i)
\le\sqrt m +2m\Delta_{N,m}.
\qquad (3)
```

For the upper bound subtract the true means, paying at most $`\mathbb E|\sum_i\epsilon_i|\le\sqrt m`$. Replace the means by the independent sample, swap as above to remove the signs and bound both empirical deviations. The Lean proof of the lower bound pairs sign patterns by toggling all signs off the shattered set, then takes complements. It permits repeated sample inputs.

By the [finite trace bound](https://www.numdam.org/item/10.5802/aif.938.pdf#page=9), $`\log T_m\le m\phi(v/m)`$ with $`\phi(u)=u(1-\log u)`$ for $`0\lt u\le1`$ and $`\phi(0)=0`$. Indeed with $`u=v/m\gt 0`$ multiply $`\sum_{i\le v}\binom mi`$ by $`u^v`$, then bound by $`(1+u)^m\le\exp(v)`$. At $`v=0`$ there is one trace. The function $`\phi`$ is increasing and concave, so (3) implies $`H_{N,m}/m\le\phi(\min(1,2/\sqrt m+4\Delta_{N,m}))`$. This proves the converse. It concerns a two-sided independent deviation. A single crossing threshold or the success of a general decider would be weaker evidence.

## Charging the common computation

Use the [previous procedure](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#from-a-uniform-sample-to-every-promised-position) unchanged. We specify why the sampling analysis and calibration still apply.

**Common observations.** Fix $k$ observations and an integer $`b\ge1`$ bounding the list length to retain. Fix rational $`1/2\lt \theta\lt 1`$ and an integer $`p\ge1`$ giving the increments between observations. The [window walk and transition proof](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#transfer-the-entire-signature-sequence) needs only a bound on the number $R$ of cells in the observed partition. Start with a uniform $2N$-bit word. With $B$ the least power of two at least $`4(1+(k-1)p)`$, set $`l=2N/B`$ and $`H=l/B`$, skipping $`2N\lt B^2`$. Each independent increment uses $2l$ bits for a window source and $`\log_2 H`$ for its stride. The total is at most $4N$ bits. The one-step contraction is at most $`\lambda=(B-1)/H=O_{k,p}(N^{-1})`$.

Replacing transitions from last to first bounds sequence total variation from independent cell labels by

```math
\frac{k-1}{2}\lambda^p\sqrt{R-1}.
\qquad (4)
```

Indeed after one replacement the already independent suffix costs nothing. Expose the preceding uniform state and sum the absolute transition errors to each cell, averaged over that state. For a cell of mass $u$ the mean absolute error is bounded by $`\lambda^p\sqrt{u(1-u)}`$ by contraction on its centered indicator. The sum of square roots is at most $`\sqrt{R-1}`$ by Cauchy–Schwarz. This proves (4) by telescoping. Membership patterns are the cells for the simultaneous test. Take any fixed $`p\gt D/2`$ to get $`o(1)`$ for each fixed $k$. Swaps in (2) were on **independent** samples. We transfer the entire event to the walk via (4).

**List.** On the common seed select a length if at least $`\lceil k\theta\rceil`$ observed words succeed on the respective prefix. Write $S$ for this list, $`T=\Pr(|S|\gt b)`$ and $`w_r=\Pr(r\in S,\ |S|\le b)`$. Take $b$ at least the number of exceptions. By (2) followed by (4), the probability of any ordinary selection is at most

```math
\frac{\Delta_{N,k}}{\theta-1/2}+o(1).
```

Choose $k$ sufficiently large but fixed using (1). Thus $`T\le1/4`$ eventually. No hypothesis about the exceptions is used to transfer the ordinary event. At a full length selection is certain and at an empty one impossible. At $`\theta=7/12`$ and $`k\ge576`$ the binomial error across $`1/3`$ versus $`2/3`$ is at most $`36/k\le1/16`$ by variance. A high coordinate then retains at least $`11/16-o(1)`$, a low one at most $`1/16+o(1)`$, at a successful test.

**Every test is calibrated.** For a fixed test on any block, apply (4) to just one actual event and its complement. With $`f_{k,\theta}(v)=\Pr(\mathrm{Bin}(k,v)\ge\lceil k\theta\rceil)`$ this gives

```math
w_r-o(1)\le f_{k,\theta}(p_r)\le w_r+T+o(1)
\qquad (5)
```

uniformly over the block for any fixed $`p\ge1`$. This is true even where (1) fails. It justifies using the same uniform procedure without supplying the successful parameters.

**Payments.** Use exactly the [unweighted ranks](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#positive-evidence-and-delivery-through-one-deadline). On external length $`m'=8N+t`$ for $`0\le t\lt N`$ use the first $4N$ bits for the same walk on every candidate and ignore padding. A threshold witness guesses distinct positions and verifies a path at each, including tick $32N$. For each rank, sign and size up to $b$, require an increasing tuple of selected lengths with the prescribed Walsh sign at the given rank. Subtract the event with the identical qualification and one more distinct selected length outside the tuple. At larger sizes every qualified tuple extends. At the named size the tuple is unique. Signed sums give the Walsh rows of $w$, and a separate event requiring $`b+1`$ selected lengths gives overflow. All paths for one event refer to one external word. There are no negative certificates or supplied membership tests.

The [grid proof](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#from-sparse-bit-errors-to-mean-error-for-a-fraction) uses $`2q^2`$ pairwise independent words at length $`2m'+2q^2-1\le3m'\lt 27N`$. For every fixed grid and description the row lengths are distinct. Upper density zero gives $`o(N)`$ promised errors on them. Intersect intervals through an increasing grid prefix, stopping before a conflict or failed compilation. For every fixed precision a correct finite prefix suffices outside $`o(N)`$ rows. Thus each fixed raw fraction has vanishing mean absolute row error. Signed sums and normalized Walsh inversion give maximum coordinate error $`o(1)`$, since each inverse coefficient has magnitude $`1/N`$. Average the overflow rows. Clip both estimates to $`[0,1]`$.

Each fixed branch checks only a fixed number of selected lengths and samples, including the walks, threshold positions and clocked paths. It takes an effective $`K(m'+1)`$ raw steps. The [deadline grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) charges at most $`16(m'+1)\le H_0(m')`$, with separate normalization for the grids. Use the [same code production caps](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#uniform-cost), including capping input description access at $`r+1`$ bits plus terminator, outer construction at $N$ steps per fixed list and grid production at $`m'+1`$ per description. Overlarge tests are omitted and failed refinements stopped. Every fixed choice eventually fits. There are polynomially many bounded constructions and scalar calls. Their total deterministic time, including arithmetic and final readout, is $`2^{O(r+1)}`$ with one exponent.

**Choice.** Enumerate the fixed tests. Minimize on $`\{0,1/N,\dots,1\}`$ the sum of the distances of $`f_{k,\theta}(v)`$ to the measured intervals in (5), weighted by $`2^{-i}`$ for included indices $`1\le i\le N`$. Use fixed tie breaking. At rounded truth each fixed term vanishes uniformly by (5) and the binomial tail's Lipschitz bound $k$. Each loss is at most one. The geometric tail implies vanishing total cost there and hence vanishing loss at the optimizer for every fixed test. If the positive excesses at truth and optimizer differ by a fixed amount, a threshold from a fixed finite mesh above half separates them with fixed margins. We have just proved small overflow at a sufficiently large fixed test for each mesh threshold. Choose the count large enough also to put the two tails on opposite sides of $`1/16`$ and $`15/16`$. They cannot both be within $`o(1)`$ of the same interval of width at most $`1/4+o(1)`$. This proves uniform positive excess recovery. Compare the optimizer with $`7/12`$ to read the promised bit.

## Comparison classes and exceptions

The proof also works when the pattern and trace hypotheses concern ideal sets $`B_r`$ of measure at most $`1/2+o(1)`$, and $`\sum_r\mu_N(A_r\setminus B_r)^a\le C`$ for some fixed positive integer $a$ and finite $C$. For each threshold take $`\gamma=(\theta-1/2)/4`$. Eventually the ideal sample fractions are at most $`\theta-\gamma`$ except with arbitrarily small probability by (2) and (4). On the good event any selection needs at least $a$ residual hits for $`k\gamma\ge a`$. By (4) on two cells and the independent union bound, the expected number of lengths with at least $a$ such hits is at most $`\binom ka C+O_{k,p}(N^{1-p})`$. Increase the fixed cap and apply Markov. This recovers the same small overflow. A bounded number of arbitrary exceptions can use empty ideals. Adding the empty set adds at most one trace and no new patterns on the underlying words.

For promised bits alone one may instead assume $`\mu_N(B_r)\le h`$ for an unknown fixed $`h\lt 2/3`$. Use $`\max(h,1/2)\lt \theta\lt 2/3`$ in the proof, with $`\gamma=(\theta-h)/2`$. Then the [two score argument](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/ceiling.md#any-fixed-ceiling-strictly-below-the-high-promise) applies verbatim to (5). At every fixed test the wrong score vanishes, and at one fixed test the correct score has positive margin. The separate covering test allows arbitrary such $`B_r`$ when testing whether the **previous bounded VC criterion** already suffices.
