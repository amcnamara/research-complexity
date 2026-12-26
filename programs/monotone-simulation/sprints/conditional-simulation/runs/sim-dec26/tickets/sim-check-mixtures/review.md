# CHECK · Removing designated atoms from the band charge

**Confirmed for the stated three-cap implication.** I checked [mask (1)–(3)](https://github.com/amcnamara/research-complexity/blob/250d36aea23f86b523dede58cd6880cb742b1a12/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-mixtures/mask.md) and [signed (4)–(5) with its proof](https://github.com/amcnamara/research-complexity/blob/250d36aea23f86b523dede58cd6880cb742b1a12/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-mixtures/signed.md) at `250d36aea23f86b523dede58cd6880cb742b1a12`. All 14 pinned file hashes, including the result record, match `git show`. The verdict excludes clipped bounds, converses, other cap profiles and subsequent extensions.

**Prior exposure.** The freeze records substantial related work, including my [raw continuation review](https://github.com/amcnamara/research-complexity/blob/095e8d74f56b923ade0c137cf8547351cd291862/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-raw/review.md) and [crossover review](https://github.com/amcnamara/research-complexity/blob/e4ac94868553564698d2f4454fd1032e88fc035c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-crossover/review.md). I knew the earlier graph embeddings, switching, signed read and anchoring arguments. I had not deliberately checked this precise exemption of a set of atoms. The test I froze was to concentrate nearly all mass on designated circuits and align their pivotal edges with those of a tiny remaining class. Losing even a small absolute amount of success when selecting the graph could swamp its margin. I checked the contact bound by resampling, and the signed step by forcing a mask coordinate live and comparing two vertex samples.

## Quantifiers

At each sufficiently large labelled order $V$ put $`N=\binom V2`$, $`h=\lfloor\log_2 N\rfloor`$ and use HALF-CLIQUE with threshold $`\lceil V/2\rceil`$. One finite input-independent law has deterministic single-output atoms of masses $`p_i`$ and NOT caps $`q_i\in\{0,1,h\}`$. Charge each binary AND, binary OR and unary NOT once, including input inversions. Constants, wires, fan-out and sharing are free. In a topological order of each draw, every next NOT input after fixing earlier outputs admits a positive unbounded fan-in description of depth at most two. Mean gate count and mean total description cost over all prefixes, even unreachable ones, have fixed polynomial bounds. The positive continuation can have arbitrary depth.

Every word of weight in the middle third has success at least $`(1+\gamma)/2`$ under the whole law, with $`\gamma\ge N^{-D}`$ for fixed $D$. For fixed $`0\lt\delta\lt1`$ and any set $H$ of at most $`N^{1-\delta}`$ deterministic atoms, set

```math
g(0)=0,\qquad g(1)=1,\qquad g(h)=(\log_2 N)^{3/2},\qquad
A=\sum_{i\notin H}p_i g(q_i).
```

For some $`c\gt0`$ and integer $`J_0`$ determined by the fixed parameters, every fixed integer $`J\ge J_0`$ works. Put $`v=\lfloor V^{1/J}\rfloor`$, $`n=\binom v2`$. Whenever $`1\le d\le n+1`$ and $`(d-1)A\le cN\gamma`$, each interval of $d$ weights in $`[0,n]`$ admits one exact positive binary circuit for the smaller ceiling-half target throughout the interval. The degree is uniform over orders, starts, lengths, laws and choices of $H$ for fixed parameters and $J$. There is no ordinary-size premise.

## The event that protects the designated votes

Choose an integer $a$ so the combined cost above $`V^a`$ has probability at most $`N^{-D-3}`$ by Markov. Replace those circuits by zero, keeping their original masses. Enlarge $a$ by a fixed amount as needed for padding by constant tests and the polynomial expansion of the actual transcript bits. There are at most $`2^h\le N`$ leaves per draw. All bounds below are uniform per truncated atom. In particular the total description size of the designated trees is polynomial even if the mean conditional on membership in $H$ was very large.

Use a pool of $`B=\lfloor V/4\rfloor`$ vertices and $`L=\binom B2`$ edges. For the moment fix any exterior pins and any $`p\in[1/8,1/4]`$. Independently sample the product word $X$ at bias $p$, the product mask $M$ at retention $`\theta=c_*/\lceil\log_2 N\rceil`$, and a uniform $v$-set $S$ in the pool. Put $`P=E(S)`$. For $`v\le V^\beta`$ with $`\beta\lt\delta/4`$, we need the following high-probability event $G$.

> After revealing just the coordinates outside $`M\cup P`$, the designated transcripts are independent of the bits of $P$ for every filling of $`M\setminus P`$.

In particular $G$ ignores the mask decisions on $P$ and can be evaluated for each $S$ from the ordinary mask and its revealed bits, before reading any live value. It may depend on $S$. This distinction is essential in the signed estimate.

### Check of the scan and tree cost

Use a DNF for each frozen test or complement a CNF, reversing its answer. Remove contradictions and repeated literals. Choose $`w=\lceil C_0\log_2 N\rceil`$ with $`C_0`$ sufficiently large for the joint polynomial bound. From any longer term select $w$ distinct edges in advance. For at least half of them to lie in $P$ requires at least $`\sqrt w`$ vertices. The probability is at most $`2^w(v/B)^{\sqrt w}`$ by union over subsets and sampling without replacement. Otherwise at least half are exterior and each is independently fixed to a blocker with probability at least $`1/16`$ if $`\theta\le1/2`$. Thus the sum of the last probability bound and $`(15/16)^{w/2}`$, multiplied by the polynomial term count, can be made at most $`N^{-8}`$. Delete long terms for counting. A surviving long term in an ordinary exact evaluator triggers reading all live positions.

In each shortened test use the first term without a known blocker, even if a later term is already satisfied. Visit it even when no queries are needed. Otherwise read its entire live block and keep the answers across tests. Write $F$ for maximum live query depth of the ordinary tree on $M$ alone, for a transcript of at most $q$ tests. The [adaptive code (14)](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md#switching-along-the-path) still gives (1) with this scan,

```math
\Pr(F\ge t)\le 4^q\sum_{j=t}^{t+w-1}(128\theta w)^j .
```

Indeed choose a witness path, stopping after the first block reaching $t$. Fix the $j$ queried positions to satisfy their first queried literals. Padded answers and unary block counts with stops cost at most $`2^{2q+j}`$ records. Positions, block ends and path values add at most $`(4w)^j`$. Earlier terms stay falsified by originally fixed or restored bits, so the first satisfied term identifies each recorded block. Restore its answers before proceeding and unset all recorded positions at the end. A later satisfied term cannot interfere. Each new constant increases mass by at least $`1/(16\theta)`$. This proves the bound without conditioning on a reached prefix.

For (2) the tree has at most $`2^F`$ leaves and at most $`F+q`$ visits per path. With $`\xi=\delta/4`$, take $`t_0=\lfloor(\xi/2)\log_2 N\rfloor`$. The lower depths cost $`O((\log N)N^{\xi/2})`$. The rest cost at most

```math
\frac{4^q}{1-u}\sum_{j\gt t_0}(j+q)(2u)^j,\qquad u=128\theta w.
```

For the mask lemma with $`q\le C\log_2 N`$, choose $`c_*`$ so $`u\le1/32`$ and $`\log_2(1/(2u))\gt(4C+4)/\xi`$. The tail tends to zero and $`\mathbb E[(F+q)2^F]\le N^\xi`$ eventually. This choice still has $`1/\theta=O(\log N)`$. The unweighted depth has mean $`O(q)`$ for $`q\ge1`$ by summing (1) past $q$, and tail $`O(N^{-8})`$ above a sufficiently large multiple of $`\log N`$.

### Check of (3) by resampling

Fix $S$ and the ordinary partial assignment **outside** $P$. Unset all of $P$. If a transcript can vary with the planted bits, some path has a first visited term meeting $P$. Select a witness using only this partially assigned problem. Let $b$ be the number of its planted edges. Now independently restore the original three-state product law on $P$. With probability at least $`16^{-b}`$, all $b$ specified positions are fixed to their satisfying values.

That event suffices for the chosen ordinary visit. Every preceding rejected term had an exterior blocker, and earlier visited terms were disjoint from $P$. Hence the same exterior path reaches the contact term. The visit remains present if the term becomes fully satisfied. [Replay.lean](Replay.lean) checks the implication from no contact to equal outputs, and preservation of the first contact through the entire adaptive scan. Its leaves may carry any transcript. Complemented tests exchange the continuations on success and failure.

For each ordinary visit with $`b\ge1`$ planted edges charge $`16^b`$. Conditional on the exterior and plant, the expected total charge is at least one whenever contact was needed. Unconditionally the ordinary tree is independent of $S$. For a fixed visit, union over the subsets of its term with $b$ edges. If $`r(b)`$ is the smallest integer with $`\binom{r(b)}2\ge b`$, the bound per transcript is therefore

```math
N^\xi\sum_{b=1}^w\binom wb16^b(v/B)^{r(b)}
=O\big(N^\xi w(v/B)^2\big).
```

For $`b\ge2`$ we have $`r(b)-2\ge\sqrt b/2`$ by pair counting. After factoring out $`(v/B)^2`$, the log of the remaining term is at most $`b\log(16w)-(\sqrt b/2)\log(B/v)`$. The first part is uniformly $`o(\sqrt b\log V)`$. Summing these terms leaves the singleton bound dominant. Over $H$ the failure probability including long terms is $`O(N^{-\delta+\xi+\beta}\log N)+N^{-8}=o(1)`$ uniformly in $p$. This proves the needed event without assuming independence of the witness term and the graph.

## One law and three charges

Choose $`J_0`$ after $a$ and $`\delta`$. Take $`\beta=1/J`$ with $`1/J_0\lt\delta/4`$ and $`1/J_0`$ at most the exponent of the [anchored comparison](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md#parameters-and-comparison) for cost $`V^a`$. In particular $`4/J_0\lt\lambda`$ for its sprinkle exponent $`\lambda`$. Use the same mask constant for all $`J\ge J_0`$, using $`1/J_0`$ as the upper bound on $`\beta`$ in the preceding estimates.

Join a forced clique of $`k=\lceil V/2\rceil-\lceil v/2\rceil`$ vertices to the whole pool, isolating the rest. The endpoint weights $`\binom k2+kB`$ and $`\binom{k+B}2`$ divided by $N$ tend to $`1/2`$ and $`9/16`$ respectively. Thus both middle-third cutoffs hold for all fillings eventually. Sample $p$ uniformly in $`I=[5/32,7/32]`$, then $`X,M,S`$ as above. In the final circuit use $X$ to fix the pool outside $P$. Its internal values are an auxiliary completion.

Require every outside pool vertex to have at most $`v/3`$ neighbors in $S$ and the outside pool clique number to be at most $`v/8`$. Failure has probability at most $`B\exp(-v/72)+B^j4^{-\binom j2}`$ for $`j=\lfloor v/8\rfloor+1`$ by Hoeffding and a union bound. This beats every inverse power of $V$ at each fixed $J$. On success a pool clique touching the exterior has size at most $`v/3+v/8\lt\lceil v/2\rceil`$. The forced vertices give exactly the desired label on the whole cube for both parities. Apply this embedding condition only after estimating the signed cost, since it can inspect live bits.

Both conditions can be imposed before sampling any particular atom. Given the placement, the original law still has all its original probabilities. Thus the success assumption is never needed for a cap class or a single atom. On $G$ every designated transcript becomes constant after the other mask positions are assigned. Freeze its NOT outputs to the actual values, retaining a positive circuit. A zero-cap atom already has this form.

### The two nonzero charges outside the designated set

Fix a truncated atom. Write $T$ for its list of NOT inputs and $`y(X)=C_{T(X)}(X)`$ for its answer with positive continuations indexed by that list. Use the ordinary query set $`Q(M,X)`$ computing $T$, independent of $S$. Evaluate $`\Delta_e y=y(X^{e=1})-y(X^{e=0})`$ at the auxiliary completion.

For an internal edge $e$, an alternative to the conditional read weight in (6) is the Boolean mark

```math
R_e(M,X)=[e\in Q(M\cup\{e\},X)].
```

Each edge uses its own modified mask. Given $`p,X,S,G`$, the mask bit at $e$ is still independent of all other mask bits with mean $`\theta`$. Thus the conditional mean of $`R_e`$ equals (6) wherever defined. A transcript change on flipping $e$ forces the mark. The algorithm cannot use that live bit before its first query, even on fallback. Averaging these marks implements the same replacement probability. This identity avoids dividing by a small conditional survival probability in computations.

**One NOT.** Use only the indicator of a transcript change at $e$, bounded by $`R_e`$. Drop the success indicator $`[G]`$ after taking the absolute upper bound by the number of pivots. Each edge has unconditional inclusion probability $`n/L`$. The [single monotone test](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/reached.md) changes at most once along an increasing chain. Equivalently, differentiating its product expectation with respect to $p$ sums the pivotal probabilities, so their integral on $I$ is at most one. The bound after conditioning is $`n/(L|I|\Pr(G))`$. This explains the constant charge for cap one.

**Logarithmic cap.** At fixed $p$ abbreviate $`\mathbb E_p`$ as expectation over all remaining randomness. Restoring the read indicator and pairing the two values at each queried bit gives

```math
\theta p(1-p)\mathbb E_p\left[[G]\sum_{e\in P}R_e\Delta_e y\right]
=\mathbb E_p[y(X)\overline Z],\qquad
\overline Z=\mathbb E_S\left[[G_S]\sum_{e\in Q\cap E(S)}(X_e-p)\right].
```

Here $`G_S`$ is the simultaneous event for a proposed $S$. The average on the right holds $X$ and the mask fixed. For each internal edge, $`G_S`$ reads neither its value nor its mask choice. The actual response uses no mask or plant. This proves (8) and legitimizes averaging $S$ before taking the size of the sum.

For an independent check, fix the mask and revealed bits. Draw two independent vertex sets $S$ and $`S'`$. Both eligibility indicators are now known. Use the **same** live values and query path for both sets. Write $`Z_S`$ for the centered sum over queried edges inside $S$, before applying eligibility. In the product $`Z_SZ_{S'}`$ all distinct-time terms vanish by conditioning just before the later query. The next fresh bit has variance $`p(1-p)`$. Pad with zero increments past stopping. Therefore

```math
\begin{aligned}
\mathbb E_p \overline Z^2
&=p(1-p)\mathbb E_p\!\left[[G_S][G_{S'}]\,
     |Q\cap E(S)\cap E(S')|\right]\\[0pt]
&\le p(1-p)(n/L)^2\mathbb E_p|Q|.
\end{aligned}
```

The last step drops the two indicators only after obtaining a nonnegative diagonal. It uses independence of the two vertex samples and of the ordinary path from them. [Pair.lean](Pair.lean) verifies the mask and value pairing, the shared-path covariance, and the square after averaging two samples. Since $`\mathbb E_p|Q|=O(h)`$, Cauchy–Schwarz, integration and division by $`\Pr(G)`$ give $`O((n/L)\sqrt h/\theta)=O((n/L)g(h))`$. This proves (7) for both charged caps.

**A weaker event fails this test.** With two live bits $`x,y`$ and designated test $`x\land y`$, let two singleton plants be the two coordinates. Testing constancy only at the actual exterior values admits the first plant when $`y=0`$ and the second when $`x=0`$. A path reading both bits gives cross moment $`p^2(1-p)^2\gt0`$ after multiplying by these indicators, although the plants are disjoint. Quantifying over all exterior live values excludes both plants. This is why the stronger simultaneous event in the pin matters.

## Error relative to the charged mass

For a surviving charged atom write $`r_e`$ for its prescribed weight, using the pivot indicator for cap one. For $`e\in P`$, let $`A_e`$ indicate variation away from $e$ on at least one side. On side $i$, first freeze the transcript at $`X^{e=i}`$, then keep $`e=i`$ and vary the other positions of $P$. This test depends on the graph and vertex set but uses no mask. Put $`r_e^0=\Pr_M(e\in Q\mid X,p)/\theta`$ without conditioning or replacing by pivots. Positivity of the summands gives

```math
\mathbb E\left[\sum_{e\in P}r_e A_e\mid G\right]
\le\frac1{\theta\Pr(G)}\mathbb E\sum_{e\in P}[G][e\in Q]A_e
\le\frac{\mathbb E\sum_{e\in P}r_e^0 A_e}{\Pr(G)} .
```

In the first inequality use the conditional read identity and domination for cap one. Dropping the event before this conversion would require a pointwise comparison between conditional and unconditional read probabilities that is not given.

I matched the cited [read estimate](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/reads.md#the-continuation-at-a-queried-edge), [anchored comparison](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md) and [band proof](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/bands.md) byte for byte to the earlier raw parent at `4b8c94fe1a20272c0f9f31ad64899180ee2e0e98`. The unconditional estimate still holds with this mask, as follows.

* Given a read edge and the word, the uniform vertex sample contains that edge with probability $`n/L`$ and then has the required two fixed endpoints. With each continuation frozen first, variation is its extreme-filling difference. The two-anchor comparison at the two settings costs $`4V^{-1/2}`$ plus the corresponding changes under independent product additions and deletions at rate $`\tau=V^{-\lambda}`$. Every such circuit is positive with size at most $`V^a`$, with arbitrary fixed background.
* The read indicator is unchanged by the edge's own value. Averaging over that value costs at most eight to return from both settings to the actual one. Enlarge the noise to include the edge using positivity. This leaves a common frozen-continuation gap $W$ between additions and deletions at the actual transcript, bounded in $`[0,1]`$.
* By the query tail, $`\mathbb E[|Q|W]\le O(\log N)\mathbb E W+O(LN^{-6})`$, allowing correlation. Replacing the frozen answers by actual responses costs at most two transcript-change indicators. The mean signed response difference is at most $`\tau/((1-\tau)|I|)`$ by translating the integration interval, since the response is fixed across biases. The two endpoint biases are $`(1-\tau)p`$ and $`(1-\tau)p+\tau`$. For each ordered pair with $X$, couple by independent uniform arrival times. In the larger bias range the sum of pivotal probabilities is at most $`\mathbb E_p|Q|/\theta=O(q/\theta)`$ by forced reads. Integrating across intervals of length at most $`\tau`$ bounds $`\mathbb E W=O(\tau q/\theta)`$.

Including the prefactor $`n/(L\theta)`$, the conditional bound is $`O(J_*)`$ for $`J_*=(n/L)V^{-\lambda}(\log N)^4`$. Hence $`nJ_*=o(1/N)`$ because $`4\beta\lt\lambda`$.

The [support argument](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md#iteration-and-the-support-bound) applies to each actual transcript bit. Expand over prefixes as an OR of conjunctions of earlier prescribed outcomes and a frozen test, pushing complements down. This has constant depth and polynomial size after truncation. Thin first to $`U=\lfloor BV^{-1/8}\rfloor`$ vertices, then choose the final $v$ uniformly inside that set. Two different surviving edges require at least three vertices. Thus the conditional probability of two or more relevant transcript positions is bounded by

```math
\eta=\frac{2V^{-6}+(qV^{1/100})^2(v/U)^3}{\Pr(G)},\qquad n\eta=o(1/N).
```

Indeed the second exponent after multiplication by $n$ is $`2/100+5\beta-21/8\lt-2`$ up to logs.

Discard to zero if the transcript has at least two relevant edges or has one edge $e$ while the answer has at least two. In the latter case the transcript changes at every flip of $e$, and on some side the answer still varies, so $`r_e=A_e=1`$. Thus the discard event $`F_*`$ costs $`\eta+O(J_*)`$ at most. On retained literal outputs replace $`x_e`$ by zero with probability $`r_e`$ and replace $`1-x_e`$ by one. A fall forces a transcript change by positivity. The signed coefficient $z$ of the subtraction against that bit is respectively $`r_e`$ and $`-1`$, zero elsewhere. Keep constants and other retained positive continuations.

On retained literals or constants $`\sum_{e\in P} r_e\Delta_e y=z`$. On retained multi-edge answers the transcript is fixed and there is variation at some setting of each edge. On discards use the trivial bound $n$. Consequently

```math
\mathbb E\left[\left|z-\sum_{e\in P}r_e\Delta_e y\right|\mid G\right]
\le n\Pr(F_*\mid G)+O(J_*)=o(1/N).
```

Thus $`|\mathbb E[z\mid G]|\le C_1(n/N)g(q)`$ per charged atom. The delayed embedding test preserves this estimate and the $`o(1/N)`$ discard bound because $`|z|\le1`$ and its conditional failure probability beats every inverse power. All constants in the leading estimate can be chosen independently of $J$ above $`J_0`$.

### The whole vote

An independent uniform vertex bijection chosen last makes the mean value at a distinguished edge $`|x|/n`$ on any fixed data word $x$. Denote the acceptance mean of the original untruncated law on retained embeddings by $`Y(x)`$. The new positive votes have mean

```math
Y(x)-b|x|-e(x),\qquad
|b|\le C_2 A/N,\qquad
0\le e(x)\le N^{-D-3}+\varepsilon_V A/N,
\qquad \varepsilon_V\to0 .
```

Only nondesignated atoms of nonzero cap pay the discard loss. Their mass is at most $A$, so the last term vanishes exactly when $`A=0`$. Truncation has its own absolute bound. In particular no error term is proportional to the possibly large mass on $H$.

For $`d\ge2`$ take $`c\le1/(4\max(1,C_2))`$. The worst drift between opposite labels in the band is at most $`C_2(d-1)A/N\le\gamma/4`$. Since $`A/N\le c\gamma`$, the error on a yes word is eventually at most $`\gamma/4`$. Thus the original pointwise separation leaves at least $`\gamma/2`$, including the case $`A=0`$ and the entire weight range when admitted.

For $`d=1`$ there is no such comparison between $`A/N`$ and the margin. Fix a good embedding and use the truncated draws directly. At the desired weight $w$ an input complement is the positive threshold for at least $w$ ones among all other inputs. This includes $`w=0,n`$. Carry both polarities at each gate by De Morgan's laws, exchanging them at NOT gates. The only loss is truncation.

In either case $`m=\lceil1024(n+1)/\gamma^2\rceil`$ independent draws admit one list simultaneously within $`\gamma/8`$ of all required means. Hoeffding and a union bound give failure probability at most $`2^{n+1}\exp(-m\gamma^2/32)\lt1`$. Fix the list. The minimum yes count separates the labels, using a constant if only one occurs. Positive prefix counting costs one AND and one OR per interior table entry. Including shared omitted-input thresholds when needed gives cost $`O(n^3+m(V^a+1)+m^2)`$ for a band. All real probabilities disappear.

Finally $`V\lt(v+1)^J`$ implies $`N=O_J(n^J)`$ and $`m=O_J((n+1)n^{2JD})`$. Thus a common polynomial degree suffices, with the onset allowed to depend on fixed $J$. The same argument reaches every sufficiently large target order via $`V=v^J`$. The additional law is a premise throughout.

## Verification record

I replayed `mask.py`, `weighted.py`, `Mask.lean` and `Weighted.lean` from the pin. The parent scripts checked 145,800 mask and plant cases, 103,662 first contacts, 768 normalizations, 288 forced reads, 729 second moments and 4,374 signed identities.

My [independent test](stress.py) uses exact integer weights at bias $`1/6`$ and mask rate $`1/4`$ on four vertices. It verified 11,664 paired moments on shared adaptive paths, 768 forced-mask identities and 3,072 eligible word-mask-plant triples. There were 441 revealed states with partial plant survival. The first one-NOT example lacked falling literals, so I changed its continuation to test both signs. The final examples exercise 16 falls, 32 charged rises and 312 discards. In 2,904 affine identities the mixture uses separate designated votes and all three cap classes, including a case with a designated relative weight $`2^{80}`$ and a case with zero charged mass. These finite tests concern the identities, with no assumed HC success at four vertices.

From the checkout root with a built Mathlib project at `../math`, run

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-mixtures
python3 -B "$dir/stress.py"
sh "$dir/check-lean.sh" ../math
```

The [replay script](check-lean.sh) adds six Lean declarations. The 13 axiom reports across parent and review use only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The adaptive scan is represented by a finite tree of term tests in the formal replay. Translation from the guards, the switching code and probabilistic estimates, parameter choices, restriction, sampling and circuit costs remain hand arguments.

### Comparison

[Rossman, Lemmas 4.1–4.3](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) give ordinary and combined switching estimates. [Chen and Flum v1, Lemmas 4.4–4.5](https://arxiv.org/pdf/1606.08014v1#page=14) give vertex switching and iteration. Here the mask must keep an entire induced graph free in addition to an independent product set. [Schramm and Steif v2, Theorem 1.8](https://arxiv.org/pdf/math/0504586v2#page=6) control Fourier levels through revealment for an algorithm determining its output under uniform input. Here only the transcript needs to be determined by the queries, the input is biased and the remaining response may inspect every unread edge.

Program and paper searches used lexical and semantic matches for switching, conditional reads and revealment. The historical index reported stale vectors. I checked the cited texts and the offline academic graph, with S2AG CS v2 dated 2026-11-10, citing years from 2020, arXiv 316 with updates through 2026-12-25 and Crossref to arXiv through 2026-07. Reference and citation checks included arXiv `math/0504586` and DOI `10.4007/annals.2010.171.619`, arXiv `1606.08014` and DOI `10.48550/arXiv.1606.08014`. The revealment paper lacked a resolved S2AG ID and the vertex-switching source had incomplete reference lists. The linked editions govern this comparison. Priority remains open.
