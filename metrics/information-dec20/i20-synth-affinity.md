# Learning suffix affinities on original trajectories

SYNTH · `i20-synth-affinity` · 20 December 2026 · start `4321fa4d8` · for RANK `i20-rank-pathquantum`

**Result.** Affinity estimation reduces to a rational grid of binary decision problems. Two sufficient conditions are given below. One uses a bank of tests near the Bayes optimum. The other learns signed likelihood estimates by ridge regression on known bounded suffix features that distinguish all predictive directions at inverse-polynomial precision. All repeats are at original sampled prefixes. Neither condition follows for an arbitrary prescribed feature bank from small nonnegative ranks.

## Access and comparison

A training path is an independent full word of length $N$, with alphabet sizes at most $q$. At a designated cut of that original path take fresh independent samples of its whole suffix conditional on the observed prefix. No sample descended from a repeat may be queried. Train on separate batches per cut as in [the original-path model](i20-rank-access.md). Fix the original prefixes to be used as anchors before drawing their repeat batches. Any auxiliary training using separate data can also be conditioned upon.

[The quantum learner](i20-rank-learnquantum.md) at `cc3c9c51a`, [checked](i20-check-learnquantum.md) at `394710c32`, needs affinities between two suffix laws at the same cut and between a suffix at one cut and a **deterministic letter** followed by a suffix at the next cut. For the latter simply prepend that letter to samples from the second anchor. In particular a letter absent from the first anchor requires no special query. The empty prefix uses independent full words and the empty suffix has its known singleton law.

The earlier affinity estimate builds empirical probability rows along sampled suffixes, requiring queries below a repeat. The retired `i20-synth-prefix` signed test was covered under stronger access by [the robust learner](i20-rank-robust.md) at `2f7b0149b`. Likewise [Mahajan et al., COLT 2023, Definition 4 and Theorem 2](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=4) learn via chosen conditional queries with polynomial dependence on inverse fidelity. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) remove the fidelity parameter with chosen conditional queries. The theorem statements do not give our restriction on where the learner samples. Our condition below is a separate spectral condition on a supplied list of observable features. [The prefix test argument](i20-synth-views.md) uses a structured class on the other side of the cut, at fixed rank.

## From Bayes risks to affinity

[Reid and Williamson, v1, Table 1](https://arxiv.org/pdf/0901.0356v1#page=35) give the Hellinger divergence weight $`1/(2[\pi(1-\pi)]^{3/2})`$. Their squared divergence is twice one minus affinity. Instead of sampling at singular weight endpoints, use the following direct identity. For laws $P,Q$ define

```math
 R_u(P,Q)=\min_A \{ P(A)+u^{-2}Q(A^c)\}
 =\sum_z\min(P(z),Q(z)/u^2),\qquad 0\lt u\le1 .
```

The minimizing set includes $z$ when $`u^2P(z)\le Q(z)`$, with ties arbitrary. The weight transformation corresponds to using smaller-to-larger prior odds $`u^2`$ on each half. Then

```math
 \sum_z\sqrt{P(z)Q(z)}
 =\frac12\int_0^1(R_u(P,Q)+R_u(Q,P))\,du. \qquad (1)
```

Indeed for cell masses $`0\lt x\le y`$ the two integrals are $x$ and $`2\sqrt{xy}-x`$, splitting at $`\sqrt{x/y}`$. If either mass is zero both vanish. Each whole risk is decreasing and between zero and one. Thus the right grid $`u=j/m`$, $`1\le j\le m=\lceil4/\xi\rceil`$ has error at most $`1/m\le\xi/4`$ for requested additive accuracy $`0\lt\xi\le1`$. There is no query at zero, even for disjoint supports.

### A finite bank or independently trained tests

For each pair, orientation and node allow $L$ tests fixed before validation. Include the full set so minimum risk over the bank is at most one. Suppose the best true risk in the bank exceeds $`R_u`$ by at most $`\xi/4`$, or this holds on average over the two grids per pair. Take the minimum empirical risk at each node on fresh repeats, average as in (1) and clip to $`[0,1]`$. With $B$ pairs and failure allowance $`\beta`$, polynomially many validation samples suffice. In fact one may take

```math
 K=\left\lceil 1024 (1+\ln m)^2\ln(8BLm/\beta)/\xi^2\right\rceil
```

per anchor. Overlapping use across tests is allowed. For each test, average $K$ independent values of $`{\bf1}_A(X)+u^{-2}{\bf1}_{A^c}(Y)`$ with $`X\sim P,Y\sim Q`$, using two fresh streams if the anchors coincide. This variable lies in $`[0,2/u^2]`$, with variance at most $`2r/u^2`$ for mean $r$. With $`b=\ln(8BLm/\beta)`$, Bernstein and a union bound give simultaneous deviations at most

```math
 2\sqrt{rb/K}/u+2b/(Ku^2).
```

For the upper estimate use the true bank minimizer with $`r\le1`$. For the lower estimate set $`a=\sqrt{b/K}/u`$, write $`r=r_*+v`$ with $`r_*\le1`$ the bank minimum, and use $`2a\sqrt r\le2a+v+a^2`$. Thus empirical minima differ from true minima by at most $`2a+3a^2`$. Averaging costs at most

```math
 2(1+\ln m)\sqrt{b/K}+6mb/K\le\xi/4
```

using $`m\le5/\xi`$. The result is within $`\xi`$ with probability at least $`1-\beta`$ conditional on the bank premise. Risk comparisons use rational counts and $`m^2/j^2`$. Even a product of all grid denominators has $`O(m\log(2m)+\log K)`$ bits with a common count denominator. Polynomial bank size and evaluation work give polynomial bit work. Upper bounds for logs from bit lengths suffice throughout.

A partition into polynomially many feature cells admits a different implementation. Minimize separately within each cell, allowing every union, using the same bound with $`L=2^{\#\mathrm{cells}}`$ without enumerating the unions. This is exact at population level if, conditional on the cell, the two word laws agree whenever both have positive cell mass. Exact sufficiency can come from a known model or a proof. Comparing empirical risks alone cannot rule out better unobserved tests.

### An alternative premise that can be learned

Suppose a training algorithm computes signed point scores $`\widehat P,\widehat Q`$ on demand with individual one-norm errors at most

```math
 \zeta=\frac{\xi}{4(1+m^2)}.
```

Use the sign of $`u^2\widehat P-\widehat Q`$ with the convention in (1). Whenever the choice is wrong the pointwise excess is at most $`|P-\widehat P|+u^{-2}|Q-\widehat Q|`$. Summation gives the bank premise. Prepending a deterministic letter, with zero scores on incompatible words, preserves the one-norm error. We now derive such scores without expanding a word table.

## Training signed scores from repeated suffixes

At each cut $t$ take at most $D$ original anchors including every query anchor. Include one empty-suffix anchor at $N$. Use known rational suffix feature maps $`f_t`$ with at most $h$ coordinates in $`[-1,1]`$, evaluable in polynomial bit work. At $N$ take the scalar one. For an anchor $i$ write $`P_{ti}`$ for its true conditional suffix law. Define matrices

```math
 B_t(i,:)=\mathbb E_{P_{ti}} f_t(W),\qquad
 H_{t,a}(i,:)=\mathbb E_{P_{ti}}[{\bf1}_{W_1=a}f_{t+1}(W_{\mathrm{rest}})].
```

**Promise.** At every cut the rank of $`B_t`$ equals the ordinary rank of the full prefix-by-suffix probability table, and its smallest positive singular value is at least $`\sigma`$, with $`0\lt\sigma\le1`$. This holds for the chosen anchors, or except on an event charged to failure. The rank equality ensures the anchor laws span all true suffix rows, and the feature expectations are injective on this span. Conditioning a signed combination on its next letter **without normalization** gives a member of the next span, by expansion into positive prefixes and zero contributions from impossible children.

Set $`K_0=h/\sigma`$, $`\theta=\zeta/(5NqDK_0)`$, $`\tau=\sigma\theta/4`$ and $`\delta=\tau\theta/4`$. Estimate all $B,H$ by repeat averages with operator errors at most $`\delta`$. It suffices to estimate each entry within $`\delta/(Dh)`$. With $M$ scalar entries overall, $`\lceil 2(Dh/\delta)^2\ln(2M/\beta')\rceil`$ repeats per anchor suffice by Hoeffding for training failure $`\beta'`$. The indicator and subsequent feature are evaluated on the **same repeat**. No query at that child and no inverse probability of a rare letter are needed.

For a word score start from the row unit vector of its anchor. On seeing letter $a$ update the signed coefficient row $c$ by

```math
 c'=c\widehat H_{t,a}R,\qquad
 R=\widehat B^\top(\widehat B\widehat B^\top+\tau^2 I)^{-1},
 \qquad B=B_{t+1}. \qquad (2)
```

Here $`\widehat B`$ estimates this next $B$. At the end use the single coefficient as the point score. The one-norm guarantee is simultaneous over every starting anchor.

**One update.** Let $`\mu=\sum_i c_i P_{ti}`$ be the current signed measure and $`\mu_a(z)=\mu(az)`$. Its minimum Euclidean norm representation $b$ in the next anchor laws satisfies

```math
 b B=c H_{t,a},\qquad
 \|b\|_2\le K_0\|\mu_a\|_1,\qquad
 b=w B^\top,\quad\|w\|_2\le\|b\|_2/\sigma .
```

Indeed the minimum norm solution to the first equation also represents the signed measure by injectivity. The right side is bounded in Euclidean norm by $`\sqrt h\|\mu_a\|_1`$, and $b$ lies in the row space of $`B^\top`$. Singular value decomposition gives $`\|R\|\le1/\tau`$, $`\|I-\widehat B R\|\le1`$ and $`\|\widehat B^\top(I-\widehat B R)\|\le\tau`$ in operator norm. Subtract $b$ in (2) to obtain

```math
 \begin{aligned}
 c'-b
 &=c(\widehat H_{t,a}-H_{t,a})R
   +b(B-\widehat B)R-b(I-\widehat B R),\\[0pt]
 \|c'-b\|_2
 &\le (\delta/\tau)\|c\|_2
 +\left(\delta/\tau+(\delta+\tau)/\sigma\right)\|b\|_2
 \le\theta(\|c\|_2+\|b\|_2).
 \end{aligned}
```

The last residual uses $`b=w B^\top`$ and the estimated singular value bounds above. The estimate does not require correct numerical rank selection.

**Accumulation.** Analyze all descendants of one starting anchor simultaneously. Let $E$ be the sum of one-norm errors of their current signed suffix measures relative to the true unnormalized descendant measures from that anchor. Let $C$ be the sum of their coefficient norms. Initially $`E=0,C=1`$. If $`E\le1,C\le3K_0`$, the sum of signed measure norms is at most two. Splitting each measure by the next letter preserves its total one-norm across children. Therefore the sum of $`\|b\|_2`$ at all children is at most $`2K_0`$. The sum of update discrepancies is at most $`5\theta qK_0`$, giving

```math
 C'\le2K_0+5\theta qK_0\le3K_0,\qquad
 E'\le E+5D\theta qK_0.
```

Each coefficient discrepancy costs at most $D$ times its Euclidean norm in signed measure error since anchor rows are probability laws. Induction gives final $`E\le\zeta`$. The signed scores require no normalization, positivity or likelihood floor.

Only one path is evaluated per test word. Exact rational arithmetic suffices. The empirical means have polynomial bit length even with a common denominator formed by multiplying the input denominators. Each regularized inverse has polynomial bit length by clearing denominators and bounding minors by the factorial times a power of the largest absolute integer entry. Fraction-free elimination or rational elimination with reduced intermediates evaluates it in polynomial bit work. Precompute the rational update matrices with a common denominator at each cut. Denominator lengths add over at most $N$ steps and numerator lengths increase per step by at most a matrix entry bit bound plus $`O(\log(2D))`$. Thus the training and evaluation bounds are polynomial for polynomial $`D,h,1/\sigma,N,q,1/\xi`$ and logarithmic confidence costs. Add training, validation and anchor failure allowances.

## Checking the premise and where it breaks

* If a correct rank upper bound $`r_t`$ is supplied and $`\widehat B_t`$ has at least $`r_t`$ singular values strictly above $`\sigma+\delta`$, then on the estimation event the promise holds at this cut by singular value perturbation. Test by counting positive eigenvalues of $`\widehat B_t^\top\widehat B_t-(\sigma+\delta)^2I`$ using rational symmetric elimination with one- or two-coordinate pivots. This is a sufficient certificate. A loose upper bound can make it fail. The probability guarantee is that erroneous certification or subsequent estimation failure is rare, with no conditioning on acceptance.
* Alternatively take a random original prefix $U$ at the cut and its row of feature expectations $`b_U`$. Suppose the second moment $`\mathbb E b_U^\top b_U`$ has the required full rank and positive eigenvalues at least $`\kappa`$, with $`0\lt\kappa\le1`$. Order $`h^2\kappa^{-2}\ln(2Nh^2/\beta'')`$ independent original anchors per cut suffice by Hoeffding on entries to accuracy $`\kappa/(2h)`$. Their empirical second moment has operator error at most $`\kappa/2`$. It cannot have larger rank than the full cut. Additional comparison anchors only increase the unnormalized Gram matrix. One may take $`\sigma=\kappa/2`$. This population premise can hold, for example, for a binary stationary Markov chain with transition rows $`(4/5,1/5)`$ and $`(1/5,4/5)`$, using the next-symbol indicators at nonterminal cuts. The two possible conditional rows have different next-letter means, and each occurs with probability one half at internal cuts.
* A **fixed** polynomial bank need not work. On one bit $X$ followed by $n$ bits $W$, take
```math
 \Pr(X=x,W=w)=2^{-n-1}(1+\rho(-1)^x\chi_A(w)),\qquad
 \chi_A(w)=(-1)^{\sum_{i\in A} w_i},\qquad 0\lt\rho\lt1 .
```
At every cut there are at most two conditional suffix laws, given the partial parity. This gives nonnegative rank at most two. For nonempty $A$, the two suffix laws at the first cut have affinity $`\sqrt{1-\rho^2}`$. Given any fixed collection of $L$ bounded features or test indicators on $W$ of absolute value at most one, Parseval shows there is a nonempty $A$ for which the sum of their squared correlations with $`\chi_A`$ under uniform is at most $`L/(2^n-1)`$. Indeed each feature contributes at most one when summed over all characters. The two conditional feature rows then differ in Euclidean norm by at most $`2\rho\sqrt{L/(2^n-1)}`$. With polynomially many repeated rows the second singular value remains exponentially small or zero. For a test event $E$, the absolute difference of its two probabilities obeys the same bound. Thus in both orientations its cost is at least one minus that bound at **all** grid nodes, since $`u^{-2}\ge1`$. The constant test attains one. For fixed positive $`\rho`$ this cannot approximate the affinity to arbitrary accuracy. Including the empty character as a constant feature does not help.

The parity example concerns prespecified features or tests, not arbitrary classifiers learned from new data. No lower bound is asserted for original-path learning. The ridge transfer uses the feature promise only to estimate affinities. No assertion is made here about independently approximate ranks or the resulting paid generator.

## Checks and uptake

[Python](i20-synth-affinity.py) uses empirical training from original prefixes of a binary Markov law, checking the trained decisions against exact word masses numerically for 882 same-cut and deterministic-extension comparisons. The diagnostic uses small empirical counts and regularization. It also tests 201 endpoint grids and a rank-two parity control. [Lean](i20-synth-affinity.lean) checks the scalar grid integration identity after splitting and the signed error induction at trust zero with standard axioms. Source comparisons, the concentration and perturbation estimates and the certificate argument are manual.

```sh
python3.13 -B metrics/information-dec20/i20-synth-affinity.py
p="$PWD/metrics/information-dec20/i20-synth-affinity.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```

RANK confirmed the original-path transfer and predictive-feature condition are useful for the reserved `i20-rank-pathquantum`. This records prospective use while the separate linear-loss question is active. Independent verification and priority remain open.
