# Comparing two laws with one bit each and separate prefix access

**VALUE · j20-value-coarse · 20 December 2026 · starting `cfd97f36e`.** Consider arbitrary laws $P,Q$ on $n$ bits. Each observer knows only its own law through exact conditional next-bit queries at chosen positive prefixes and independent samples. With free shared randomness each simultaneously outputs one bit. Let $D$ be their disagreement probability.

1. There is a protocol with $`D\le0.16`$ for $`\mathrm{TV}(P,Q)\le0.01`$ and $`D\ge0.24`$ for $`\mathrm{TV}(P,Q)\ge1/2`$. The worst-case number of prefix queries per observer is $`\exp(O((\log(n+1))^{3/2}))`$. No samples are required.
2. A restriction to parallel lists of paths that commit to successive blocks makes any fixed positive gap require $`\exp(\Omega(\sqrt{n/\log n}))`$ paths, even with the entire current block of transitions revealed. The exact restriction is stated below. The upper bound can revisit earlier choices.

The first bound rules out any $`\exp(n^{\Omega(1)})`$ query barrier in the unrestricted model. **Polynomial query complexity is open here.** We charge oracle calls. Local computation, real precision and public random bits are unrestricted. Identifying a bit comparison for this fixed gap does not imply accurate proportionality of disagreement to TV as TV tends to zero.

## From full distributions to dynamically generated lists

[Bavarian et al., Theorem 1.2](https://arxiv.org/pdf/1612.01041#page=3) recall the classical full-law correlated sampling guarantee. Marginally exact outputs can be coupled without communication with failure at most $`2t/(1+t)`$ at TV $t$. A random hash gives one-bit disagreement at most half that quantity and at least $`t/2`$. This explains the evaluable-list premise in [`5deea4ead`](j20-value-offline.md#converse-reuse-and-limits). Full enumeration from prefix access would take exponentially many calls.

The starting test here was whether near laws with small separate discrepancies in many transitions can prevent the two observers from reaching the same relevant path. The adaptive construction below arose from the subsequent checkpoint on smoothing random lists. The earlier [`792d16adf`](j20-synth-sketch.md) concerns a guarantee down to shrinking additive errors. Its lower bound is not assumed.

We will produce random finite nonnegative weights $`W_P`$ on a common countable set of labels. Every label contains an output word. The **expected** word masses are $P$. The sum of weights is concentrated near one. We control the distance of the two lists via squared distance of square roots, using the same public random tape. The main issue is that a candidate retained on one side may disappear on the other.

### Rounding a list by mass

Use natural logarithms. Choose an integer $`L\ge4`$ and $`m\gt0`$ and put

```math
\phi(t)=
\begin{cases}
(1+\cos(2\pi t/L))/L & |t|\le L/2,\\[0pt]
0 & \text{otherwise}.
\end{cases}
```

For every real $x$, by summing roots of unity,

```math
\sum_{k\in\mathbb Z}\phi(k-x)=1,\quad
\sum_k \phi'(k-x)=0,\quad
\sum_{k:\phi(k-x)\gt0}\frac{\phi'(k-x)^2}{\phi(k-x)}
\le 4\pi^2/L^2. \qquad (1)
```

Indeed the last summands equal $`(4\pi^2/L^3)(1-\cos(2\pi(k-x)/L))`$ in the interior.

For every input atom of mass $`w\gt0`$ and old label $a$, enumerate integers $k$ with $`\phi(k-\log w)\gt0`$. Independently for each $`(a,k)`$, round $`\lambda_k=m e^k`$ to one of its two adjacent integers with mean $`\lambda_k`$. Produce that many copies, numbered from one, with new labels $`(a,k,j)`$ and weight per copy

```math
u_k=w\,\phi(k-\log w)/\lambda_k . \qquad (2)
```

The rounding variable is indexed by the old label, call and integer, so both observers use the same value wherever it is needed. In particular it is independent of the input mass. Omit zero weights. There is no need to generate absent labels.

Conditional on $w$, expected output mass equals $w$. Each atom is at most $`\kappa=e^{L/2}/m`$ and the expected number of copies is at most $`2m e^{L/2}w`$ by a geometric sum. Each rounded count has variance at most its mean, so the variance of total output mass is at most $`\sum_k \lambda_k u_k^2\le\kappa w`$.

For a differentiable positive mass varying with a real parameter use a dot for derivative. The expected squared derivative divided by weight, summed over positive output atoms, satisfies

```math
\sum_k \lambda_k \frac{\dot u_k^2}{u_k}
\le \frac{\dot w^2}{w}\left(1+\frac{4\pi^2}{L^2}\right). \qquad (3)
```

Here $`\dot u_k=\dot w(\phi-\phi')/\lambda_k`$. Equation (1) cancels the cross term. This controls the cost of changes in **which labels appear**, as well as changes in mass. Square roots of the individual weights are locally Lipschitz in positive $w$ across the support endpoints of the kernel. Near zero, each fixed output integer gives an identically zero weight on a neighborhood of zero.

### Building a list for a conditional word

Pad by deterministic zeros to length $`N=2^h`$, where $`h=\max(1,\lceil\log_2 n\rceil)`$. Work recursively on equal halves of the remaining segment, starting from a fixed prefix. Every invocation receives its own randomness indexed by its location in the recursion and all preceding labels that led to the call.

- For a one-bit segment, read its two masses in one query and round the list by (2).
- Otherwise generate the list for the first half. For each positive first-half label independently generate a second-half list conditional on the word of that label. Use distinct tapes even for repeated words. Concatenate the two labels and multiply their weights. Round this combined list by (2).

No zero-probability prefix needs to be queried. The choice of which second halves to inspect depends on the first list. There is a common potential label space on the two sides, even when they call different subtrees.

Induction gives the expected word masses by conditioning on the first list. In particular each call has expected total mass one. If $`V_j`$ bounds the variance of total mass for height $j$, then

```math
V_0\le\kappa,\qquad V_j\le(1+\kappa)V_{j-1}+\kappa . \qquad (4)
```

Indeed given first weights $a$, the conditional mean of the combined mass before rounding is $`\sum a`$ and its variance is at most $`V_{j-1}\sum a^2`$. Take expectations using $`\sum a^2\le\kappa\sum a`$. Final rounding adds at most $`\kappa`$ in expected variance. The expected size of **every** returned list is at most $`2m e^{L/2}`$. Thus expected queries at the root are at most $`(1+2m e^{L/2})^h`$, by charging one first-half call and then one second-half call per first label.

### Stability in the metric of square roots

Join the square-root vectors of $P,Q$ by the shorter great-circle arc, of angle $`\theta=\arccos\sum_x\sqrt{P(x)Q(x)}`$, parameterized at constant speed on $`[0,1]`$. Square its entries to get laws $`P_s`$. Their support is fixed in the open interval and their conditional probabilities there are smooth. Set $`I(p)=\sum_{x:p(x)\gt0}\dot p(x)^2/p(x)`$ for any conditional law on this path. At the root $`I(P_s)=4\theta^2`$.

For height $j$ and law $p$, the expected sum of $`\dot w^2/w`$ over positive list weights is at most

```math
(1+4\pi^2/L^2)^{j+1} I(p). \qquad (5)
```

At a product of weights $a,b$ the score is $`\dot a/a+\dot b/b`$. Given the first list, the expected sum of derivatives of the second list is zero. This follows first at a rounding by (1), which preserves input derivatives in expectation, then by the product rule in the recursion. The mixed term therefore vanishes. The first cost averages unchanged and the second is averaged by the true first-word law. These two costs add by the same score identity for the actual conditional laws. Applying (3) proves (5). All derivative expectations used here are absolutely integrable by Cauchy–Schwarz with the finite expected mass and second-score bound, starting from finite one-bit inputs. Equivalently one can sum first over the rounding counts at each call and use (1) directly.

For each fixed label and tape the square root of its mass is absolutely continuous on compact interior subintervals by (2) and the product rule. The moving support introduces no jump. At an endpoint any label passing through a newly null branch has a weight tending to zero, since conditional sublists have bounded individual weights and each fixed rounding label vanishes near input mass zero. Other labels have the endpoint limits by continuity. Integrate the derivative on interior intervals, use Cauchy–Schwarz in time, and pass to the endpoints by Fatou. Summing the nonnegative bounds gives

```math
\mathbb E\sum_a (\sqrt{W_P(a)}-\sqrt{W_Q(a)})^2
\le (1+4\pi^2/L^2)^{h+1}\theta^2 . \qquad (6)
```

Since the expected masses are one, another Cauchy–Schwarz bounds the expected half absolute difference by the square root of (6).

### Final comparison and cost

Take $`L=\lceil100\sqrt{h+1}\rceil`$, $`m=10^7(h+1)e^{L/2}`$. Equation (4) gives $`V_h\le(1+\kappa)^{h+1}-1\le10^{-6}`$. Normalize each list to a probability, using one fixed extra label at zero mass. The expected absolute-sum cost of normalization on either side is at most $`10^{-3}`$, including zero mass. At TV at most $`0.01`$ we have $`\theta\le\arccos(0.99)`$, so (6) gives expected normalized TV at most $`0.15+0.001`$. At TV at least $`1/2`$, pushing to words and taking expectations gives expected normalized TV at least $`1/2-0.001`$.

Use one independent public exponential clock of rate one per label. Each side chooses the least clock divided by positive normalized mass, then returns a common independent fair hash bit of that label. For probability lists $p,q$ with TV $t$, the chance of selecting a particular common label $i$ on both sides is

```math
\left(\sum_j\max(p_j/p_i,q_j/q_i)\right)^{-1}
\ge\frac{\min(p_i,q_i)}{1+t}.
```

This follows by conditioning on the clock at $i$. Marginals are exact, so conditional disagreement after hashing is between $`t/2`$ and $`t/(1+t)`$.

Stop each observer with a fixed default bit at a cap of $`\lceil1000(1+2m e^{L/2})^h\rceil`$ prefix calls. This changes disagreement by at most $`0.002`$ by Markov and the union bound. The resulting inequalities are the claimed $`0.16`$ and $`0.24`$. The log cap is $`O(h^{3/2})`$. The construction can enumerate a very large number of copies. No bit-complexity bound on arithmetic or precision is asserted.

## Why the ability to return to a prefix matters

Here is a restricted lower bound on the same fixed TV gap. It applies to parallel generation of candidate paths with irrevocable choices every block. The argument also gives a necessary path-intersection test for fully adaptive queries. The restriction in the last step is essential.

### Hidden transitions and terminal labels

Let the first $N$ bits be the path, in $s$ consecutive blocks of length $l$, with $`N=sl`$. Use $`l=\Theta(\log N)`$ with a sufficiently large constant. Append a two-bit label. Deterministic padding allows any larger length. For example one may choose $l$ from the desired input length and round the path length down to the nearest multiple. At every internal path node $v$ draw an independent standard normal $`G_v`$. Let $`u(g)`$ be $`\tanh(g)`$ rounded to the nearest multiple of $`1/N`$, with symmetric ties. The transition probability of a one is $`1/2+u(G_v)/4`$. The rounded coefficients make the family finite for each $N$.

For a path $y$ its score at a node on the path is $`(2y_j-1)u(G_{y_{\lt j}})`$ at position $j$. A path is good if the sum of its scores within **every** block is at least $`a l`$ for some fixed $`a\gt0`$ chosen below. A specified block string, starting at a specified prefix, meets this threshold with probability at most $`e^{-c_0 l}`$ over fresh node coefficients, by independence and zero means. A random path drawn according to the transitions encounters independent scores of mean $`\mathbb E[u(G)^2]/2`$, bounded below by a fixed positive constant. Choose $a$ less than half this lower bound. By Hoeffding the expected path-law mass of bad paths is at most $`s e^{-c_0 l}=o(1)`$ after decreasing $`c_0`$ and choosing the constant in $l$ large enough.

Use a second coefficient tree $`G'=G\cos\eta+Z\sin\eta`$, where $Z$ is an independent copy and $`\eta=c/\sqrt N`$. The expected TV between the two unlabelled path laws is $`O(c+N^{-1/2})`$. Indeed by the chain rule their expected relative entropy is bounded by a constant times $`N(\eta^2+N^{-2})`$. The Bernoulli parameters stay in $`[1/4,3/4]`$, the unrounded function is Lipschitz, and the next pair of coefficients at an encountered node is independent of its ancestors. Apply Pinsker and Jensen.

Each side attaches an independent uniform two-bit value at each of its good leaves and zero at the others. Compare the following joint experiments on labels, without revealing the choice of experiment to either observer.

- In the common experiment both sides use the same random value whenever both paths are good at the same leaf.
- In the independent experiment all random values on opposite sides are independent.

For any fixed gap $`\Delta\gt0`$, choose $c$ sufficiently small depending on $`\Delta`$. In the common experiment, TV of the labelled laws is at most $`0.01`$ with probability at least $`1-\Delta/8`$ for large $N$. This follows from Markov since the expected upper bound is the unlabelled TV plus the two bad masses. In the independent experiment the labelled overlap $`1-\mathrm{TV}`$ is at most the first bad mass plus the first law's mass on good leaves with coincident labels. Conditional on the trees, the latter mass has expectation at most $`1/4`$ and variance at most $`(3/4)^N`$ by independence over leaves and the maximal path probability. Hence TV is at least $`1/2`$ except with probability $`o(1)`$.

To access a terminal label an observer may ask for it directly on a path. Samples can be realized with local independent coins and next-bit queries, using at most $`N+1`$ oracle calls each in this representation. If the observers' bit disagreements have the promised gap $`\Delta`$, the two experiment averages differ by at least $`\Delta/2`$. But until both sides inspect a common good leaf the runs can be coupled identically by revealing labels only upon first use. Thus in the independent experiment the probability of inspecting at least one common leaf good for both must be at least $`\Delta/2`$. This last necessary condition does allow adaptive probes, including returns to earlier prefixes.

### Restriction to paths that advance in parallel

Grant each observer the whole transition table through the current block. It can use independent and common randomness, all its earlier data and arbitrary computation to extend each of $M$ paths through this block. A path cannot change the prefix it already committed to. All $M$ choices on one side may be coordinated. After the last block, reveal the terminal labels along these paths. The observers may now inspect even the full transition tables and process the resulting labels arbitrarily. All access to terminal labels, including through samples, must respect the committed paths. Thus ordinary simultaneous lists of sequentially generated samples fit this restriction. The model does not include general adaptive backtracking.

Condition on tapes and previous blocks for any fixed pair of path indices on opposite sides, so far at a common prefix. The next block outputs are functions of two standard Gaussian vectors of correlation $`\cos\eta`$. Write $F_y,G_y$ for the indicators of choosing a particular continuation $y$ and meeting the block score threshold. Each family is disjoint and each event has probability at most $`e^{-c_0 l}`$. The two collections need not be the same.

For one family let $`S_F(\theta)`$ be the probability of choosing the same good continuation under two Gaussian inputs at angle $`\theta`$. Take $`k=\lceil1/(\eta\sqrt l)\rceil`$, so $`k\eta\in[1/\sqrt l,2/\sqrt l]`$ for large $N$. The [Gaussian hypercontractivity theorem, O'Donnell Section 11.1](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=333) gives, writing $`p_y=\Pr(F_y)`$ and $`\rho=\cos(k\eta)`$,

```math
S_F(k\eta)\le\sum_y p_y^{2/(1+\rho)}
\le \exp\left(-c_0 l\frac{1-\rho}{1+\rho}\right)\le1-c_1
```

for a constant $`c_1\gt0`$. Interpolate along a common Gaussian rotation at angles $`0,\eta,\ldots,k\eta`$. If all successive pairs choose the same good continuation, so do the endpoints. Thus $`1-S_F(\eta)\ge c_1/k`$. The same holds for the other family. The cross-agreement probability is at most $`\sqrt{S_F(\eta)S_G(\eta)}`$ by Cauchy–Schwarz. Indeed for nonnegative correlation one can generate the two inputs with a common Gaussian part and conditionally independent residuals. Apply Cauchy–Schwarz to the vectors of conditional indicator expectations.

Consequently the conditional probability of continuing a good common path at any one block is at most $`1-c_2\sqrt{l/N}`$ for a constant depending on the requested gap. The next block of coefficients is independent of the conditioned history. Multiply along this pair and sum over the possible pairs. The required intersection implies

```math
\Delta/2 \le M^2(1-c_2\sqrt{l/N})^{N/l}
\le M^2 \exp(-c_2\sqrt{N/l}).
```

This proves the path bound. If an observer inspects a future subtree before choosing which earlier paths to retain, conditioning on the earlier choices can change the law of that subtree. The multiplication step then has no justification.

## Verification and remaining question

[Python](j20-value-coarse.py) checks 1,285 numerical rounding-grid settings, 100 exact races including 40 tight upper bounds, 2,744 exact conditional score decompositions and nine small block examples. [Lean](j20-value-coarse.lean) checks the atom square bound, variance step, derivative algebra, product split and conversion constants at trust zero with standard axioms. The recursion, integration and restricted obstruction are hand proofs. Independent verification and priority are open.

The two ends compare physical prefix queries and the number of proposed paths, respectively. For a parallel path protocol charged at least once per candidate they give an explicit gap relative to adaptive querying. This comparison neither assumes a succinct description of the law nor addresses the precision cost of computing with arbitrary real probabilities. The logarithm of the upper bound is superlinear in log length because each level uses a grid of width proportional to the square root of the height to bound the product of score losses. A polynomial bound would require overcoming that loss or a different construction. A negative answer would need a test that withstands adaptive choice of which prefix to extend after seeing deeper probes.
