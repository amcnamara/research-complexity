# Exact count simulation for the masks used after disclosure

SYNTH · cr-photon-prior · 26 December 2026 UTC · for MIX on cr-click

**Conditional transfer.** The [cr-poisson construction](../cr-poisson/README.md) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f` can use only threshold-one clicks and still present the same joint law for every count its decoder uses. This uses feedback within acquisition. The cost argument needs the particular mask design at the early and blind endpoints. It does not follow from a claim about dense random designs.

## Turn clicks into a count

At a chosen duration $t$, hold one mask fixed. Write $`\mu=\sum_{i\in A}q_{i,t}`$ and $`u=1-e^{-\mu}`$. Each fresh shot clicks with probability $u$. Stop at the first zero. On preceding click number $j$ independently increment a counter with probability $`1/j`$. Start at zero. Return just the counter.

This uses [Shepp and Lloyd, 1966, pp. 341–342](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Ordered-cycle-lengths-in-a-random-permutation.pdf#page=3). They mix a uniform permutation over a geometric size. Its total cycle count is Poisson. Inserting element $j$ into a uniform permutation starts its own cycle in one of $j$ equiprobable positions. Here the number $K$ of clicks has probabilities $`(1-u)u^k`$. For $`0\le v\le1`$ the returned counter $C$ has generating function

```math
 \mathbb E v^C
 =(1-u)\sum_{k\ge0}u^k\prod_{j=1}^k\frac{v+j-1}{j}
 =(1-u)^{1-v}
 =\exp(\mu(v-1)).
```

Thus $`C\sim\mathrm{Pois}(\mu)`$ exactly. Even the zero-mean endpoint works. Conditional expectation given $K$ gives the harmonic sum, the negative of [van Opheusden, Acerbi and Ma, (14)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008483). The extra randomization preserves the full law, including integer multiplicities used in the screen.

The conditional mean cost is $`t e^\mu`$ including the terminating shot. All uses below need only one pool. Ignore the complement, pay the full duration of every repetition, and return zero immediately for a known empty mask. If both counts were required, independent repetitions at the same bipartition can simulate each in turn, paying for both. Fresh randomness after each stopping time makes each simulated count correct given the requested row and all prior simulated counts. Hide internal repetitions from the algorithm, including from any stopping or disclosure decision. Induction gives the joint law on its original transcript. Neither knowledge of $`\mu`$ nor a change of the oscillator is needed.

## Charging the stopped repetitions

Use the [parent experiment](../cr-poisson/converse.md#experiment-and-units) throughout. Set $`q_i=q_{i,1}`$. The only physical bounds needed **for the cost comparison** are $`0\le q_{i,t}\le C_0`$ and $`q_{i,t}\le C_0 t q_i`$, with $`q_i\asymp p_i`$. Singleton requests always incur a bounded expected factor, including adaptive choices of duration and repeated pilots.

For a signed mask, consider one sign, one cell and one time. Before the global screen abort, give every site its own independent hypothetical screen and pilot data, even those that will never request pilots. With the input and disclosed partition fixed, the weight $`w_i`$ is a function of its own data. Take it to be zero when unused. Include with probability $`|w_i|/W`$ for the chosen sign, using independent fresh coins as in [rule (6)](../cr-poisson/screen.md#two-common-measurement-rules). Write $`I_i`$ for inclusion. These indicators are independent **after averaging the site data as well**, in this hypothetical run. Therefore

```math
 \mathbb E e^\mu
 =\prod_{i\ \mathrm{in\ cell}}\left(1+\mathbb E I_i\,(e^{q_{i,t}}-1)\right)
 \le \exp\left(\frac{C}{W}\sum_{i\ \mathrm{in\ cell}}
                      \mathbb E |w_i|\, q_{i,t}\right). \qquad (A)
```

The actual cost has the additional indicator of no abort, which can only decrease the expectation. Conditioning on this indicator first could destroy independence. Different repetitions may share pilot data. Linearity of expected cost suffices. The number of planned repetitions per sign and time is deterministic here.

### At the early choices of screen depth

Let $M$ be the number of screen shots per site. There are at most $`2n/d`$ positions in each balanced cell. Use the **per-site** estimates in [early.md](../cr-poisson/early.md), before summing over labels. Constants may depend on fixed tolerance.

* For $`T\ge24\ln n`$, the [long construction](../cr-poisson/early.md#long-cap) uses $`l_0=\lfloor T/3\rfloor`$ for the pooled terms, and its bound $`w_i l_0 q_i\le C R_i(q_i/y_i)^2/l_0`$ on acceptance has expectation at most $`C/T`$. Here $`y_i`$ is the pilot and $`R_i`$ the normalized screen count. Thus $`\mathbb E |w_i|q_{i,t}\le C/T`$ at all three times. Divide by $`W=C' n(1+n/M)/T^2`$.
* For $`3\le T\lt24\ln n`$, [the short construction](../cr-poisson/early.md) uses weights on $`q_{i,t}/t`$. Its per-site bound is $`\mathbb E|w_i|p_i\le C/T`$ by the same displayed screen and pilot product. Thus $`\mathbb E|w_i|q_{i,t}\le Ct/T`$. Divide by $`W=C' n(1+n/M)/T`$.

In either case the exponent in (A) is at most $`C T/[d(1+n/M)]`$. The long choice $`M=\lceil A d n/T\rceil`$ makes this bounded. So does the short choice $`M=\lceil A d\sqrt{n/T}\rceil`$ since $`T/\sqrt{nT}\le1`$. This is the step where the previously proposed splitting overhead disappears. A rare bright pool is allowed. An upper bound on expected intensity alone would be insufficient.

### Scope of the implication

With $`B_0=dn^3/T^2,\ H=dn^2/T,\ L=d^2n^2/T^2`$, the staged early construction therefore preserves these separate upper bounds on worst expected duration.

| Cap | Before disclosure | Additional after disclosure | Total |
|---|---|---|---|
| Long | $`O(nM)`$ | $`O(dT+L(1+n/M))`$ | $`O(H+L)`$ |
| Short | $`O(Mn^2/T)`$ | $`O(dT+L(1+n/M))`$ | $`O(B_0(d/n+\sqrt{T/n}))`$ |

For disclosure at the start the total is charged after disclosure. For the blind endpoint [the singleton construction](../cr-poisson/screen.md#blind-calibration-with-three-times) costs $`O(B_0)`$ with zero additional duration. These are expectation statements. The simulated work need not have a deterministic bound or fit preset batches.

Conversely an actual count can be thresholded for free, on both pools, preserving every click policy including stopping. Thus the parent's count lower bounds would still apply. **Conditional on the pinned parent**, early duration is little-oh of blind duration exactly for $`d,T=o(n)`$ with both positive indicators. The same per-input probability, unknown nuisance parameters and joint loss over all unions apply since the report law is unchanged. This implication supplies no independent verification of the parent and no general assertion for other prefix budgets.

**Dropped premise.** If all sites shared one inclusion coin, take $m$ equal unit Poisson contributions all selected with probability $`1/m`$ or all omitted. The mean intensity is one but the expected cost factor is at least $`e^m/m`$. This mask control also works with any fixed positive bounded site intensity. Moreover a universally exact simulator using only repeated observations of the chosen pool at unknown unrestricted intensity cannot stop with finite output before the first zero on an all-click path of positive coin probability. Otherwise a particular finite stopping time and particular output would have probability bounded away from zero as $`\mu\to\infty`$, contrary to the Poisson probabilities. This prices that simulation task alone. Direct estimation and different masks remain available.
