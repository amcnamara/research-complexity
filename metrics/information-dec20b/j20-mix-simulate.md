# Polynomial sampling despite a large visible mixture

MIX · `j20-mix-simulate` · start `c71089d60` · [transfer across computational models](../../PROGRAM.md#transfer-across-computational-models) at `4971a6abc`. Uses [the drift comparison](j20-mix-background-drift.md) at `859ea2172` and [conditional sign estimates](j20-mix-background.md) at `7471c379a`. Handwritten proof with partial Lean checks and finite tests. Independent verification and priority open.

## Same law, two resources

Let $`N=2mr`$ signs be grouped into $m$ pairs of groups of $r$ signs, with known left and right group sums $`A_i,B_i`$ as functions of the word. Put

```math
 T=\sum_i A_i B_i,\qquad F=T/r,\qquad S=r\sqrt m .
```

The input supplies a rational symmetric zero-field Ising matrix $J$ of total encoding length $b$ with $`0\preceq J\preceq I/64`$ after diagonal adjustment, a known grouping and a width $`1\le w\le S`$. Use the integer part of $w$ throughout. The same set of words is selected. Arbitrary signed cross couplings are permitted. In canonical order the grouping and threshold require only $`O(\log N)`$ bits. The target for both models is the whole word under

```math
 \Pi(x)\propto\exp(x^\top Jx/2),\qquad P=\Pi(\cdot\mid |T|\le w).
```

* **Static representation.** A single hidden label selects a quadratic Gibbs law on all visible signs. Even arbitrary real parameters, graphs, strengths and component limits require $`\log K_\epsilon(P)\sim m\log s`$ by [the mean criterion, (1)](j20-mix-background-drift.md#decision-rule) for fixed $`0\lt\epsilon\lt1`$ and $`m,r\to\infty`$, $`w=o(S)`$, where $`s=\min(\sqrt r,\max(S/w,|\mathbb E_\Pi F|/\sqrt m))`$. This part uses that earlier representation proof.
* **Randomized simulation.** From the same supplied matrix, a fresh random-bit machine can output a word at TV error at most $`\delta`$ in time and working bits polynomial in $`N,b,\log(2/\delta)`$ for any $`0\lt\delta\lt1`$. It suffices to budget $`O(N\log(2/\delta))`$ tilted background draws. There is also an implementation without a specified stopping constant with $`O(N)`$ expected draws. Neither version needs samples from the target, its partition function, or the exact centering tilt.

The common operation is a one-parameter quadratic change of measure. In the representation proof it locates the effective strip and exhibits the cost of replacing the acceptance condition by a label mixture. The sampler keeps a test of the whole proposed word and can restart. Dropping failures without the test would alter the law of a successful proposal. Equivalently, any conversion of these polynomial samplers back to the static model on the same visible sites and fixed TV incurs the label lower bound above. This is a separation for this specified family. There is no general efficient conversion from arbitrary static components to samplers asserted here.

## A conversion for a finite list of tilts

For any finite background $`\Pi`$, band $D$ and scalar statistic $F$ with $`|F|\le B`$ on $D$, suppose one can sample $`\Pi_t\propto\Pi e^{-tF}`$ for a finite list of $G$ values of $t$. Cycle through the list. At each trial take a fresh sample $x$ and accept with probability

```math
 1_D(x)\exp(tF(x)-|t|B). \qquad (1)
```

For each $t$ the unnormalized successful law is exactly

```math
 \frac{e^{-|t|B}}{\mathbb E_\Pi e^{-tF}}\ \Pi(x)1_D(x).
```

Thus the accepted law is the target even given the index of the first success. The chance of no success in $k$ cycles is at most $`e^{-ak}`$ if one list entry has success at least $a$. This gives $`G/a`$ as an upper bound on expected trials. With truncation, the timeout probability and the sum of the trial TV errors bound the final TV loss by coupling. This estimate prices *unconditional* trial errors, including the decision to restart.

For comparison, [Carlson, Davies, Kolla and Perkins, Theorem 1 and the paragraph following it](https://arxiv.org/pdf/2111.03033#page=5) give a fixed-magnetization sampling scheme for a bounded-degree ferromagnetic Ising model below the critical inverse temperature. They discuss tuning a field to obtain sufficient mass at the desired linear magnetization. Our statistic is quadratic, interactions can have mixed signs, the tilt changes the interactions and the band can contain many different values of the tilted statistic. The cancellation in (1) removes the need to identify a good list entry. The issue for a polynomial guarantee is a lower bound on its actual success.

### Retrospective invariant and composition

For a **fixed** proposal $Q$ define the max likelihood ratio $`R(P,Q)=\max_{x:P(x)\gt0}P(x)/Q(x)`$, infinite at a missing support point. Relabeling preserves it, applying the same stochastic channel to both laws can only lower it by pointwise domination, and independent products multiply it. This is a retrospective interpretation of the rejection argument. It can be evaluated from two finite laws, though exact computation is not required in our grid.

If a procedure may only return one of its independent $Q$ proposals, requesting each new trial before seeing it, then expected count $`b'`$ forces the output law $`P'`$ to satisfy $`P'\le b' Q`$. Indeed the probability of returning a given point is bounded by the expected number of its appearances. This extends the fixed-budget observation in [Block and Polyanskiy, COLT 2023, Lemma 28](https://proceedings.mlr.press/v195/block23a/block23a.pdf#page=27). Conversely for known probabilities, accepting a point with probability $`P'(x)/(b'Q(x))`$ realizes any such probability law in $`b'`$ expected proposals, for finite $`b'\ge1`$. Thus the minimum expected count at zero error is $`R(P,Q)`$. At TV tolerance $`\delta`$ it is the least $`b'\ge1`$ with $`\sum_x(P(x)-b' Q(x))_+\le\delta`$, since one can redistribute exactly this clipped mass into remaining capacities. If no finite value works the cost is infinite.

For independent tasks, if each proposal must be a fresh product and one **entire** proposal must be returned, exact expected cost is the product of the two ratios. With retained separate successes the expected individual draw counts add, and TV errors add as an upper bound by coupling. For example two independent fair words conditioned separately on specified prefixes of length $k$ cost $`2^{2k}`$ fresh pairs versus $`2^{k+1}`$ individual draws. For the grouped target, proposing directly from $`\Pi`$ has ratio $`1/\Pi(D)`$. The grid changes the available source laws. One entry has ratio at most $`S/c`$ by (1) and the bound proved below. This is why the fixed-proposal converse does not apply to the whole grid or to unrestricted random-bit machines.

## One entry with a nearly centered statistic

Apply (1) with $`D=\{|T|\le w\}`$, $`B=w/r`$ and the rational grid

```math
 t=\frac{j}{8k},\qquad -k\le j\le k,\qquad k=\lceil\sqrt m\rceil .
```

For $`|t|\le1/8`$ the matrix of $`\Pi_t`$ after adjustment has spectrum in $`[0,\kappa]`$ with $`\kappa=17/64`$. Indeed the symmetric matrix for $F$ has operator norm one. By [the tilt bounds, (2)–(3)](j20-mix-background-drift.md#recentering-by-one-quadratic-tilt), $`m/4\le\mathrm{Var}_{\Pi_t}F\le6m`$ and the mean is zero somewhere in this interval. Its derivative is minus the variance. A nearest grid point therefore has $`|\mathbb E_{\Pi_t}T|\le S`$. The algorithm uses every grid point. This tolerance is for finding a productive proposal, with **no** output bias due to grid spacing. Exact evaluation of the acceptance ratio uses the same grid point that generated the word.

We show that for such an entry the success probability is at least $`c/S`$ with a universal $`c\gt0`$. This is stronger than a central limit estimate on the scale of typical fluctuations.

## Local mass by reserving a few pairs

Fix a grid law with $`|\mathbb E T|\le S`$. In this section all probabilities refer to that law. Call the following the target lattice,

```math
 \mathcal L=\begin{cases} 4\mathbb Z & r\ \text{even},\\[0pt]
 m+2\mathbb Z & r\ \text{odd}. \end{cases}
```

Every possible $T$ belongs to $`\mathcal L`$. For sufficiently large $m$ we prove, uniformly over all $r$ and $`u\in\mathcal L`$ with $`|u|\le S`$,

```math
 \Pr(T=u)\ge c/(r\sqrt m). \qquad (2)
```

For bounded $m$ the proof below gives the required acceptance bound even in cases where the lattice condition alone does not guarantee feasibility.

### Conditional estimates

Use the [Gaussian representation of the full law](j20-mix-background-drift.md#recentering-by-one-quadratic-tilt). Given the auxiliary field $g$, signs are independent with means $`\tanh g_i`$ and variances $`v_i=\mathrm{sech}^2 g_i`$. We recall the precise estimates used here.

* Every linear functional of the signs or of $g$ is centered subgaussian with variance proxy at most a fixed constant times the squared coefficient norm. In particular $`\mathbb E\|g_I\|^2\le C|I|`$ on any site set $I$ and $`\mathbb E|B_i|^p\le C_p r^{p/2}`$ for fixed $p$.
* For any two distinct sites $`\mathbb E[v_i v_j]\ge1-2\kappa/(1-\kappa)\ge1/4`$ by $`\tanh^2 g_i\le g_i^2`$ and the field covariance bound. Also $`\mathbb E T^2\le7S^2`$ by the grid mean and variance estimates.

Reserve $l$ full pairs for a correction, writing $`T_0`$ for the contribution of the remaining pairs. The integer $l$ will be bounded by an absolute constant. Take $`m\ge\max(2l,l^2)`$. Condition on $g$ and the **unreserved** right sums. The conditional mean and variance of $`T_0`$ are $`M_0`$ and

```math
 V=\sum_{i\ \mathrm{unreserved}} B_i^2\sum_{j\in\text{left group }i}v_j .
```

Conditioning first on $g$, the expectation of $`B_i^2`$ there is at least the sum of its right sign variances. Hence $`\mathbb E V\ge(m-l)r^2/4\ge S^2/8`$. From $`V\le r\sum_i B_i^2`$ and the fourth moments we get $`\mathbb E V^2\le C S^4`$. Also

```math
 \mathbb E M_0^2\le\mathbb E T_0^2\le 2\mathbb E T^2+2l\sum_{i\ \mathrm{reserved}}\mathbb E A_i^2B_i^2\le C S^2.
```

Paley–Zygmund and then Markov on the upper tails show that with probability at least $`c_1\gt0`$,

```math
 c_2S^2\le V\le C_2S^2,\qquad |M_0|\le C_2 S,\qquad \sum_{i\ \mathrm{unreserved}} |B_i|^3\le C_2 mr^{3/2} . \qquad (3)
```

These constants are independent of $l$ given the size assumption on $m$. On (3), the conditional CDF of $`T_0`$ differs from that of $`N(M_0,V)`$ by at most $`C_3/\sqrt{mr}`$ by [Berry–Esseen for independent summands, Theorem 0.1](https://arxiv.org/pdf/2602.06234v1#page=1). Indeed the sum of centered absolute third moments is at most $`8r\sum|B_i|^3`$. Retaining this sum instead of just the largest coefficient is important here.

The normal density is at least $`c_3/S`$ on $`[-2S,2S]`$. Fix a positive integer $K$ with $`2Kc_3\gt2C_3+1`$. If $`m\ge K^2`$, the interval $`[u-Kr,u+Kr]`$ lies in that range. For every realization satisfying (3) it follows that

```math
 \Pr(|T_0-u|\le Kr\mid g,\text{unreserved right sums})\ge 1/\sqrt m . \qquad (4)
```

No assertion about individual atoms has yet been used.

### Reserving two pairs for large groups

Set $`l=2`$. We can impose on the four reserved groups $I$ the extra conditions

```math
 \sum_{j\in I}g_j^2\le C_4 r,\qquad \left|\sum_{j\in I}\tanh g_j\right|\le C_4\sqrt r
```

while retaining joint probability at least $`c_1/2`$ with (3). This uses Markov, the field norm bound and Jensen on the conditional expectation of the group sum. For any fixed $`C_5`$, each such group has conditional probability at least $`c(C_4,C_5)/\sqrt r`$ on **every** compatible value of magnitude at most $`C_5\sqrt r`$ for sufficiently large $r$. To see this, use the [fair refresh argument](j20-mix-background.md#group-atoms-both-ways). The norm condition gives a positive fraction of bounded fields. Each sign can be taken fair with probability $`1-|\tanh g_j|`$ or deterministic otherwise, independently. With probability at least one half there are at least $cr$ fair signs and the sum of the deterministic signs is within $`4\sqrt r`$ of its mean. Stirling applied to the remaining fair signs gives the uniform bound, including parity.

On (4) write $`z=u-T_0`$. We need to produce $z$ using the last two products. Here $`|z|\le Kr`$. If $r$ is odd then $z$ is even. If $r$ is even then $z$ is divisible by four. Put

```math
 (q,c,d)=\begin{cases} (1,1,2)& r\ \text{odd},\\[0pt]
 (2,0,1)& r\ \text{even}. \end{cases}
```

Take coprime positive odd $`a,b`$ in $`[H,2H)`$ with $`H=\lfloor\sqrt r\rfloor`$. There are $`\Omega(r)`$ such choices, by the [common divisor count](j20-mix-grouped.md#constructions-and-central-mass). Specify the two left sums as $`qa,qb`$ and the two right sums as $`q(c+dx),q(c+dy)`$. The equation becomes

```math
 ax+by=\frac{z/q^2-c(a+b)}{d}\in\mathbb Z.
```

Solve for $x$ modulo $b$ with $`0\le x\lt b`$ and then $y$ has magnitude $`O_K(\sqrt r)`$. These are distinct compatible sum vectors, with all entries at most $`C_5\sqrt r`$ in absolute value for a fixed $`C_5`$ depending on $K$. On the good fields the reserved sums are independent and independent of $`T_0`$ after the conditioning above. Their total conditional chance of completing the hit is therefore $`\Omega(r) \cdot\Omega(r^{-2})=\Omega(1/r)`$. Together with the field event and (4) this proves (2) above an absolute group-size threshold $`r_0`$.

### Small groups and few pairs

When $`r\lt r_0`$, reserve $`l=\lceil Kr_0\rceil+2`$ pairs. This is a fixed number chosen after $K$ and $`r_0`$. Take $m$ sufficiently large for (3) and (4) with this $l$. A bound on all reserved fields by a fixed constant retains probability at least $`c_1/2`$ together with (3), by the field moments and a union bound over a bounded number of sites. For odd $r$ use products $`-1,+1`$ to reach every residual in $`[-l,l]`$ of parity $l$. For even $r$ use $`-4,0,4`$ to reach multiples of four in $`[-4l,4l]`$. The residual obeys exactly these restrictions by the lattice and $`|z|\le Kr`$. A specified assignment has conditional probability bounded below by a constant. This completes (2) for large $m$.

If $m$ is below the resulting fixed threshold, use just the central value $`u=mr\bmod2`$. For $`m\ge2`$ and large $r$, the construction with two reserved pairs still works. Bound the fields and conditional sums on the reserved groups as before with arbitrarily high constant probability. By the fourth moment estimate, $`|T_0|\le C r`$ with arbitrarily high constant probability, since the number of remaining pairs is bounded. Condition on the fields and all remaining signs, then use the same coprime count with a larger fixed residual constant. This gives at least $`c/r`$ probability at $u$. With one pair, take both sums equal to zero for even $r$ or to one for odd $r$. The same conditional estimates give at least $`c/r`$. When both parameters are bounded, a single feasible word suffices because each tilted background word has probability at least $`2^{-N}e^{-\kappa N/2}`$. Feasibility follows by pairing cancelling products and using zero or one for an odd final pair.

### Acceptance

For large $m$ choose $u$ as near the preferred endpoint of $`[-w,w]`$ as possible in $`\mathcal L`$, within the band. The gap is less than four, including at $`w=1`$. Thus the acceptance on that value is at least $`e^{-4|t|/r}`$, giving success at least $`c/S`$ by (2). For bounded $m$ the central value has acceptance at least $`e^{-2|t|\sqrt m}`$, again bounded below by a constant. The algorithm itself uses no lattice test beyond membership in the band.

## Implementation and error budget

Use $`\delta\in(0,1/2)`$, for example dyadic. The ideal number of trials has expected value at most $`GS/c=O(N)`$, since $`G=2\lceil\sqrt m\rceil+1`$. After $`\lceil(S/c)\log(2/\delta)\rceil`$ cycles, timeout costs at most $`\delta/2`$ in TV. Round $S$ up if needed. Let $`A=O(N\log(2/\delta))`$ be the resulting deterministic trial limit and set $`\eta=\delta/(8A)`$. Use fresh random bits for every trial. The following budget gives at most $`4\eta`$ error for each draw including its accept or reject decision.

1. Run random scan single-site heat bath from a fixed point. For each grid law the adjusted spectral bound is $`\kappa`$. [Eldan, Koehler and Zeitouni, Theorem 1 and (6)](https://arxiv.org/pdf/2007.08200#page=4) imply gap at least $`(1-\kappa)/N`$ for this discrete scan. Its spectrum is nonnegative since it averages conditional expectation projections. The word probability floor above and $`L^2`$ contraction give TV at most $`\eta`$ after $`U=O(N(N+\log(1/\eta)))`$ updates. This guarantee concerns only the unconditioned tilted background.
2. At each update sample the site with TV error at most $`\eta/U`$ and the conditional spin with error at most $`\eta/U`$. Use dyadic grids of $`O(\log(NU/\eta))`$ bits for each, by rounding a uniform index and a Bernoulli threshold. Including numerical evaluation in these tolerances, the whole scan loses at most $`2\eta`$ extra by coupling. Diagonals cancel from the single-site update. The conditional field is a rational sum of $`O(N)`$ signed entries, of magnitude $`O(\sqrt N)`$ by the spectral bound. Use the exponential of a nonpositive argument in the logistic formula.
3. Compute $T$ by integer sums and products and check the band exactly. Simulate (1) within $`\eta`$ absolute probability. On the band its exponent lies between $`-2|t|\sqrt m`$ and zero. For both this and the spin step, a Taylor approximation to $`e^{-x}`$ for $`0\le x\le C\sqrt N`$ has absolute remainder bounded by $`x^{j+1}/(j+1)!`$ at degree $j$. Degree $`O(\sqrt N+\log(U/\eta))`$ suffices by Stirling. Clip the exponential approximation to $`[0,1]`$ before the logistic conversion. Split each probability error budget between evaluation and rounding. A dyadic comparison uses $`O(\log(1/\eta))`$ further bits for the final decision.

Hence the timeout and the sum of all trial budgets give TV at most $`\delta`$ on the whole output, allowing an arbitrary fallback word on timeout. A feasible fixed word is easy to choose as above. There is no need to divide a numerical error by the original, possibly exponentially small band probability.

For explicit resource bounds put $`D=\lceil\log_2(NU/\eta)\rceil`$ and $`B_0=(N+D)(b+N\lceil\log_2(2N)\rceil+D)`$. Aside from the read-only input, working storage $`O(N+B_0)`$ bits suffices. Compute the current row sum afresh and reuse the same arithmetic workspace for the exponential. A common denominator for a row has bit length $`O(b+N\log(2N))`$ by multiplying the denominators including the grid adjustments. The Taylor sum can be computed over this denominator to the power of the degree times the factorial of the degree, by looping over terms. This fits $`O(B_0)`$ bits. With schoolbook integer arithmetic a conservative bit time bound is $`O(AU(N+D)^2 B_0^2)`$, allowing recomputation of powers and rereading the input. The random bit count is $`O(AUD)`$. All are polynomial in the stated input and accuracy parameters. No interaction or stored proposal history is needed.

The truncation constant $c$ in the proof is universal and unoptimized. The inequalities give effective choices by fixing the moment bounds first, then $K$, the large-group threshold and finally the small-group reserve and the finite case. There is a procedure requiring **no value of this constant**. Cycle until success using $`\eta_i=\delta/(32i^2)`$ at trial $i$ in place of $`\eta`$. Summed coupling loss is less than $`\delta`$. For any consecutive block of $G$ trials starting at $i$, the success chance on fresh randomness is at least $`c/S-4G\eta_i`$ by the ideal comparison. Once $`i\ge C\sqrt{GS}`$ this is at least $`c/(2S)`$. Therefore this procedure stops almost surely, with an exponential tail in trial count divided by $N$ after $`O(\sqrt N)`$ trials. It uses $`O(N)`$ expected draws and the same polynomial bounds in expectation, since log precision grows only as $`O(\log(iN/\delta))`$. This latter version has random running time.

## Boundary and comparison

Even the fair background with $`m=r\to\infty`$ and $`w=1`$ requires $`\exp((1/2+o(1))m\log r)`$ static labels at fixed TV by [the uniform theorem](j20-mix-resolution.md#scope-and-comparison). Its supplied description in canonical order is logarithmic in $N$ apart from the output convention. A dense rational matrix is also allowed. To see the failure of direct rejection on such inputs, start instead with a background proportional to $`\exp(\beta F)`$ with $`\beta=1/128`$. Its width is $`2\beta=1/64`$. Under fair signs the $m$ summands in $F$ are independent symmetric variables of variance one. Hence direct background acceptance satisfies

```math
 \Pi(|T|\le w)\le \exp(\beta w/r)(1+\beta^2/2)^{-m}.
```

At $`w\le S`$ this is exponentially small in $m$. The grid still succeeds with $`O(N)`$ expected proposals. The matrix promise gives a high-temperature path of accessible proposals, and the two reserved pairs supply the lattice hit. A gap estimate by itself would have left the direct-rejection obstruction intact. This separates the simulation and representation resources on the same laws, with known inputs and no statistical learning step.

[Lean](j20-mix-simulate.lean) checks summation of successful sublaws with unequal reach probabilities, the additive error budget and the integer completion identity. Trust zero, standard axioms. [Python](j20-mix-simulate.py) checks 18,540 reserved completions, 9,300 short-move targets, 378 exact accepted cell identities on a dense rational-weight control and 60 floating-point grid settings. The exact control parameterizes likelihood ratios rationally for cancellation tests. The theorem uses rational interactions with numerical exponentials. The conditional probability argument, runtime estimate and drift transfer remain handwritten. Reopen for a law with no accessible centering path or for observations restricted to samples without the supplied matrix. No priority claim.
