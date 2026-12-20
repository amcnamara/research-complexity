# Passive transfer when the input law is unknown

RANK · `j20-rank-unknown` · 20 December 2026 · [paired erasure](j20-rank-erasure.md) `1bbc7a368` · [paid conversion](j20-rank-tests.md) `59455df7d` · [multiple continuations](j20-rank-fixed-repeats.md) `484e34770`

## What transfers

Assume polynomial robust training with one sibling for fixed alphabets and fixed ordinary cut rank bounds. This means independent original words, at most one independent continuation after a realized prefix per word at a cut chosen before the draw, no further queries on a branch and no probability values. Under hidden independent full-cut probability fits of aggregate TV error $U$, the trained rational sequential generator has whole-word TV error at most $`\varepsilon+f(U)`$ with probability at least $`1-\beta`$, where $`f(0)=0`$ and $`f(U)\to0`$ as $U$ tends to zero. Require polynomial samples, bit work, description and paid memory in length, $`1/\varepsilon,\log(1/\beta)`$ and input lengths. Public time and horizon are free. A quantum output also suffices by [the discriminator reduction](j20-rank-tests.md), which consumes only fresh originals in addition to that learner's data.

In the passive problem $P$ is a law of $n$ input letters $X$ and one terminal label $Y$. Its full prefix versus suffix tables have **exact** ordinary ranks at most fixed $r$. The input marginal $R$ is unknown. We receive only iid labelled records. We prove the following.

* If $R$ has the bounded-depth structure below, the hypothesis gives a passive polynomial learner of paid rational classical generators at TV $`\varepsilon`$ and confidence $`1-\beta`$. The partitions and actual summaries used by the source are hidden. The observable summary banks are supplied. The result allows arbitrarily many segments, nonhomogeneous laws, long dependencies within segments, unboundedly rare positive histories and arbitrarily ill-conditioned fits.
* There are full-support rank-two input laws a **constant TV distance** from this structure for every specified polynomial bank and fixed depth. They have exact two-state realizations. Thus the structural assumption cannot be inferred from rank alone.
* Substituting an approximate input sampler into every successively shorter paired erasure call has a real precision problem. Even for rank-one inputs, validity checks that are safe for every actual target can detect the substitution. Requiring a guarantee uniform in the preceding TV error alone at every such call leads to a superpolynomial precision demand.

These results do not decide passive transfer for a general unknown fixed-rank input. In particular, the last statement concerns a black-box use of a specific simulator.

## The structure and composition rule

Fix a constant depth $H$, a block limit $`l=O(\log(n+2))`$ and a polynomial bank of known polynomial-bit deterministic summaries, each with polynomially many values. A bank can depend on the interval and the proposed segment, with common polynomial bounds. Include the constant summary. A summary reads only the part of its enclosing interval before the segment, with no future observation. Represent a distribution recursively.

* At depth zero a string of length at most $l$ has arbitrary law, including an empty string.
* At positive depth, split the interval into nonempty contiguous segments. At each segment evaluate one bank summary on the preceding local history. Conditional on the entire history, the segment law depends only on this summary. Write the segment as a body and a terminal group of at most $l$ letters, allowing either part to be empty. Given the summary, the body law has one lower depth. The terminal group may have **any** conditional law given this body and the summary. The lower-depth partition and summary choices may vary with the inherited value.

All partitions at a node are fixed before its local history is generated, given the inherited choices. The splitting rule and banks need no minimum mass. A leaf and a long segment with a single final label are special cases. For example, two levels allow arbitrarily many segments, each consisting of independent short pieces followed by a channel acting on that entire segment body.

At a composition step the word TV is bounded by the sum, over segments, of the TV errors of the conditional laws averaged under the **true** preceding history. Indeed insert hybrids using the real prefix through each successive boundary followed by the candidate suffix rule. Thus a segment response used only on a rare value has just its actual weight in the error. This is a representation condition on the unknown law in addition to the rank assumption. It permits unequal costs across values and arbitrarily many changes of the summary map. A public summary may require the entire history to compute. It will be used only in offline evaluation and training.

The hierarchy is closed under independent concatenation of positive-depth instances with the same limits if the bank includes the shifted summary maps ignoring earlier factors. Join the top partitions. At every internal cut the other factors can be added by separate stochastic operations and removed by marginalization, so exact ranks there are unchanged. At the seam the rank is one. The proof below does not require independent segments inside a partition.

## The primitive with an approximate input sampler

Consider a single string of input letters followed by one label. Assume its exact ranks are bounded by $r$. By [the paired erasure construction](j20-rank-erasure.md#simulating-training-without-the-tables), under the hypothesis one can learn its full law to TV $`\delta`$ using polynomially many labelled originals, each with at most one **unlabelled** input continuation from that original prefix. The exact source promise is used here. The address, gate and activation choices in that reduction depend only on the requested scale, rank and fixed learner. The construction never queries an input conditioned on a prescribed word. At most one labelled path is needed from each source record.

Suppose one has instead a fixed paid input model $Q$ with $`D(R,Q)\le\eta`$, writing $D$ for TV. On a passive labelled original with prefix $u$ use the conditional continuation of $Q$ at $u$, with a fixed fallback at a null prefix. At any cut the extra TV of the record is at most
```math
\mathbb E_{u\sim R_U}D(R(\cdot\mid u),Q(\cdot\mid u))
 \le D(R,Q)+D(R_U,Q_U)\le 2\eta .
\qquad (1)
```
Insert the joint law with true prefix marginal and conditional kernel from $Q$. Multiplying by the original's conditional law including the label preserves the discrepancy. For at most $T$ records a successive coupling therefore costs $`2T\eta`$, even at adaptive choices on earlier records. This is a bound on **training failure probability**, not a claim that an invalid record stream satisfies the learner's promise. Choose $`\eta\le1/(1000T)`$ at fixed confidence. The input model is learned on disjoint data. The polynomial cap $T$ comes from the ideal primitive, independent of input sampler precision. Conditional sampling from rational forward kernels follows by multiplying the observed letter maps, normalizing at the end, and sampling future letters. Products of per-step common denominators give polynomial bit lengths regardless of the prefix probability. Capped binary rejection makes the extra failure probability arbitrarily small at logarithmic cost.

One can handle a terminal group of at most $l$ letters at polynomial cost under the same input access. For each of its $m$ possible values learn the joint law of the body and the bit indicating that value. Each such contraction at body cuts preserves the rank bound. For each body word attach the mass assigned to bit one by each of the $m$ models. Normalize the resulting nonnegative table globally, with a fallback if its mass is zero. If every bit model has TV error at most $`\delta/(4m)`$, the unnormalized table has absolute sum error at most $`\delta/2`$. Normalization costs at most that error again. Total masses for the bit-one events follow by summing the kernels over the body letters and then restricting the bit. For sampling, choose the terminal value in proportion to its total, then use the corresponding body model conditional on bit one. Compute backward acceptance vectors and reweight each transition by the next vector component over the current component on positive states, as in [the paid conditioning argument](j20-rank-erasure.md#resource-accounting-conditioning-and-validation). Record the terminal value until all its letters have been emitted. This pays at most a polynomial factor in $m$, which is polynomial in $n$ for fixed alphabet. Empty terminals use the body alone, and empty bodies require only empirical frequencies.

All invoked learners can be run at constant confidence then amplified without demanding an inverse failure probability in (1). Repeat independently a logarithmic number of times, then select by fresh iid [candidate comparison sets](https://proceedings.mlr.press/v99/bousquet19a/bousquet19a.pdf#page=4) as in the [paired validation bound](j20-rank-erasure.md#resource-accounting-conditioning-and-validation). In particular if there is a candidate within $`\delta/8`$ and all comparison probabilities are accurate to $`\delta/40`$, minimizing the maximum observed discrepancy returns a candidate within $`3\delta/8+\delta/10`$. This selection needs exact evaluators and independent samples from the candidates, both available here.

## Find a hidden partition with labelled originals alone

We prove by induction that each depth admits passive learning of its law to prescribed TV with the stated polynomial costs, for exact ranks at most $r$. Use fixed depth and the ambient length $n$ for all banks and limits. The zero-depth case uses the empirical distribution on polynomial support and coordinate concentration. At a positive depth, perform the following constant-confidence trial to accuracy $`0\lt\delta\lt1/2`$.

**Candidate edges.** Enumerate all possible single segments with their summary and terminal length. They are the directed edges of a graph on interval boundaries, including parallel edges for the alternative choices. If the interval length is $b$ and there are $E$ edges, the number of full paths is at most $`D_0=(1+E)^b`$. Set
```math
m=\lceil 32\delta^{-2}\log(100D_0)\rceil,\qquad
a=1/(1000m),\qquad \gamma=a/(4(n+1)).
\qquad (2)
```
Use a conservative bit-length bound for the logarithm. If $M$ is the maximum number of values in any summary, train a segment law at each value of each edge, using tolerance $`\gamma`$ and failure budget $`1/(1000(1+EM))`$.

Use fresh originals selected by the observed value of that edge's summary. They are iid conditional draws. At every positive value the conditional segment joint law has cut ranks at most $r$. Indeed conditioning on an event on the earlier prefix sums a subset of rows at every internal cut. Discarding the rest of the word sums columns. Positive normalization is scalar. These operations also preserve the asserted bound for the body and each terminal indicator. For the true edges the required body structure holds by assumption. Train the body model by the lower-depth induction to the precision in (1), and then use the primitive. This is the only step requiring recursion to a smaller depth.

If a training call requires at most $J$ accepted records, allow $`\lceil 8M(J+\log(1000(1+EM)))/\gamma\rceil`$ original attempts. A binomial lower-tail bound makes the failure probability at most $`1/(1000(1+EM))`$ at any value of mass at least $`\gamma/M`$. On failure use a point law. Cap all recursive resources by the promised polynomial budgets even for incorrect edges. Use syntactically checked stochastic kernels with fixed fallback on invalid output. Thus every path gives a normalized law, including off-promise paths. Failure of a guarantee on a wrong path does not matter. On success for the true path the small values at any edge carry total mass at most $`\gamma`$. By the composition rule there is a path law $`Q_0`$ with
```math
D(P_0,Q_0)\le 2b\gamma\le a,
\qquad (3)
```
where $`P_0`$ is the interval target. The internal confidence budgets may always be reduced by constant factors.

**Validation on an exponential path set.** Draw $m$ fresh interval words. For each edge multiply its learned probabilities for that edge's substrings on all these words, computing the summary on each observed local history. Return a maximum-product path using the recurrence that the best score ending at a boundary is the maximum over incoming edges of the predecessor score times the edge score. There is no decoding of hidden state paths inside a learned kernel. Sum those out in each edge probability. This distinction is related to [Koolen and de Rooij, Section 3.5](https://arxiv.org/pdf/0802.2015#page=21) on the limitations of Viterbi maximization with ambiguous hidden paths. Here each **edge likelihood** has already been marginalized. Products and comparisons are exact rational operations with polynomial bit lengths.

Conditional on successful training, couple the validation words to iid $`Q_0`$ at cost $`ma=1/1000`$. Under that law a candidate $Q$ at TV greater than $`\delta/2`$ from $`Q_0`$ beats or ties it with probability at most
```math
\left(\sum_x\sqrt{Q(x)Q_0(x)}\right)^m
 \le (1-\delta^2/4)^{m/2}.
```
On the winning set true likelihood is bounded above by the geometric mean. The last inequality follows from Cauchy–Schwarz on the difference and sum of probability roots. By (2) a union over all paths costs less than $`1/100`$. The selected path is within $`\delta/2+a\lt\delta`$ of the target with constant high probability. This validation has no log-probability floor. A path law is easily evaluated or sampled offline by processing the chosen successive edges using their actual prefix inputs.

**Paid deployment.** Amplify by the candidate comparisons above. Apply [the whole-word test conversion](j20-rank-tests.md#expose-a-missing-direction-using-one-global-test) on fresh originals. At exact rank a path evaluator of TV error $`\tau`$ gives a rational classical generator of TV error at most $`2\tau+\xi`$ with $`O_r((n/\xi)^{r-1})`$ paid labels. Thus use $`\tau=\delta/8,\xi=\delta/2`$ for a final accuracy $`\delta`$, reducing the preceding tolerances accordingly. The full history needed for a summary is never made free at deployment.

Every step is polynomial in the preceding inverse tolerance and the ambient input sizes at **fixed** depth. Recursion can use fresh disjoint pools throughout. Logarithmic amplification is done outside the constant-confidence trials, so no recursive precision depends on an exponentially small failure budget. Finally train the unknown input marginal in this way and use (1) once more for the terminal label of the original problem. No input continuation oracle remains.

## Rank two need not admit the hierarchy

Fix the polynomial banks before choosing the source, with $H$ and $l$ as above. For large $n$ let $`\theta=1/(100\lceil\sqrt n\rceil)`$. Draw signs $`X_1,\ldots,X_n`$ with
```math
\mathbb E[X_i\mid X_{1:i-1}=u]=\theta\,\chi_{i,S}(u),
\qquad \chi_{i,S}(u)=\prod_{j\lt i,\ j\in S}u_j ,
\qquad (4)
```
for a subset $S$ of positions. A single running sign realizes this law $`P_S`$ with two classical states, hence ordinary ranks at most two. All words have positive mass. A fixed independent terminal label can be appended.

For some $S$, **every** law $Q$ in the hierarchy is at TV distance at least an absolute positive constant from $`P_S`$ for all sufficiently large $n$. Here the lower bound even allows arbitrary numerical conditional laws and full knowledge of $S$ in selecting the hierarchy. It concerns a specified bank, not all possible learners or all possible summaries.

To prove this, use the uniform reference on prefix signs. Relative likelihood of a prefix under (4) is a product of factors $`1+\theta X_i\chi_{i,S}`$. Its second moment is $`(1+\theta^2)^t`$ at length $t$, by fresh fair signs under the reference. Thus every prefix marginal is within TV $`\sqrt{\exp(10^{-4})-1}/2\lt1/100`$ of the uniform reference, by Cauchy–Schwarz.

For any late position $`i\gt n/2`$, evaluate the conditional prediction of $Q$ by tracing its path of enclosing segments given the already seen prefix. At a segment's terminal group the prediction can use the entire preceding body of that segment. Exclude the position on this path if it belongs to the terminal group of a segment of length greater than $`n/8`$. At any other position the path ends at a leaf or at a terminal group whose whole segment has length at most $`n/8`$. Take all choices on null histories to follow the same rules, extending zero-probability conditional rows arbitrarily within their local alphabet and input convention.

For any complete history, at each depth the segments along the realized splitting are disjoint. Thus over all late positions there are at most $`8Hl`$ exclusions on that word. This pathwise count also holds under any distribution on histories. It does not bound the number of possible partitions. At a **specified** late position the list of possible sequences of at most $H$ enclosing intervals, terminal lengths, summary maps and observed summary values has polynomial length. For one particular such sequence ending without exclusion, all decisions to enter it are determined by the indicated summary values and the choices of the hierarchy. Its indicator times any bounded prediction on it lies in a fixed space of functions of the prefix. One may take all functions of the summary values on that sequence together with the last $`\lfloor n/8\rfloor`$ letters of the prefix. This space has dimension at most $`\mathrm{poly}(n)2^{n/8}`$. For $`H=0`$ there is no long instance.

Take the sum of these spaces over all possible nonexcluded sequences, giving a single space $`V_i`$ with the same dimension bound up to a polynomial. It is fixed before $S$ is chosen. For uniform random $S$, $`\chi_{i,S}`$ is uniformly distributed over an orthonormal basis of the functions on fair prefixes. The mean squared norm of its orthogonal projection onto $`V_i`$ is $`\dim(V_i)/2^{i-1}`$. Summing over late positions gives a quantity tending to zero. Hence some $S$ satisfies simultaneously
```math
|\mathbb E_{\rm fair}\chi_{i,S} f|\le 1/100
\quad \text{for all } f\in V_i,\ \|f\|_\infty\le1
\qquad (i\gt n/2).
```

Take $f$ equal to the sign of the conditional mean prediction by $Q$ on nonexcluded histories and zero elsewhere, assigning positive sign at ties. It lies in $`V_i`$. Under $`P_S`$ its correlation is at most $`3/100`$ in absolute value. The sum of probabilities of nonexcluded wrong signs over late positions is therefore at least
```math
\frac12\left(\frac{97}{100}\lceil n/2\rceil-8Hl\right)\ge n/5 .
```
At each such prefix the TV of the two next-letter laws is at least $`\theta/2`$ and their affinity deficit at least $`\theta^2/8`$. If $`D=D(P_S,Q)\lt1/10`$, weighting each prefix by the geometric mean of its two probabilities loses at most $D$ per time on these events, because those weights dominate the minimum. The sum of the geometric weights on wrong signs is then at least $`n/10`$. Telescoping the prefix affinity deficits yields
```math
D\ge1-\sum_x\sqrt{P_S(x)Q(x)}\ge n\theta^2/80\ge 1/3200000.
```
This also holds if $`D\ge1/10`$. Allowing the bank to contain the particular running sign changes the outcome immediately. A depth-one decomposition into single letters with that summary is exact.

## Why direct precision recursion can fail

Consider the specific substitution (1) inside the [paired simulator](j20-rank-erasure.md#simulating-training-without-the-tables). Take deterministic all-zero inputs and use an approximate sampler $Q$ which agrees except for an independent last input bit equal to one with probability $`\eta`$. Both have rank one and TV distance $`\eta`$. Use the same rule to sample the positive envelope at each requested cut, including how its auxiliary unlabelled records are obtained. Given the sampled envelope atom, its tuple is drawn exactly. Thus this part of the simulation preserves original-letter marginals across cut choices. In the clean portion of the paired simulator draw one true input original and one input continuation from $Q$, whether or not a label is retained, as in the paired construction. One may exchange the two paths randomly.

Look at a single addressed block. In different independent records request a cut immediately before the last input bit or immediately after it. Use the average of the last input bits on both branches as the observation. At the earlier cut its mean on the clean portion is $`\eta/2`$, irrespective of orientation. At the later cut both bits equal the true observed bit zero. If the normalized envelope weight is at most one half, the mean difference is at least $`\eta/4`$. For **every genuine record source**, even with arbitrary errors in the fits, both means agree since both copies have the original marginal. A rare conditioning event was not needed.

A hypothetical robust learner can safely first check agreement at these named cuts. On one fixed training layout with $T$ records per cut, reject for absolute empirical difference above $`6/\sqrt T`$. Under a genuine law, rejection probability is at most $`4\exp(-18)`$ by Hoeffding. On the substituted records with $`\eta\ge 48/\sqrt T`$, acceptance has probability at most that same bound. Layout knowledge can be avoided by testing adjacent cuts throughout, with the corresponding logarithmic adjustment to sample size. More explicitly one can request $`T\lceil\log(16N/\beta)\rceil`$ records per cut in place of $T$ and retain the same threshold. The union bound permits adding such checks at failure budget $`\beta/2`$ and running the original learner at the remaining budget. A rejection can output a fixed fallback. The test compares what is observed, so adaptation or hidden internal state of another learner is unnecessary.

For example with $`T=N^4`$ and the paired reduction at extraction scale $s$, even the number of blocks is at least $`2^{12}s^{-2}`$. Uniform validity based only on a preceding tolerance thus requires $`\eta\lt 48/N^2\lt s^4`$ in that call. Recursing to the previous input letter with such a tolerance at each stage, using the same construction at the required or finer scale, makes inverse tolerances grow by repeated fourth powers. The required gated lengths alone cease to be polynomial. This conclusion concerns substituting any preceding model within a promised TV tolerance and insisting that each fixed-scale invocation behave like a genuine experiment. A learner might repair the preceding model on this easy example, use another simulator or succeed without this guarantee. There is no general sample lower bound here.


## Adaptation on the separating family

There is a useful control on the fixed-bank failure. **The inputs (4) themselves are passively learnable.** Write $`C_i`$ for the running sign after time $i$ and $`Z_i=X_i C_{i-1}`$. The $`Z_i`$ are independent signs of mean $`\theta`$ by (4). At $`i\in S`$ we have $`C_i=Z_i`$, and elsewhere $`C_i=C_{i-1}`$. The mean of $`C_i`$ is either one or $`\theta`$. For $`2\le j\lt n`$ consider the observable triple,
```math
\begin{aligned}
\mathbb E X_{j-1}X_j X_{j+1}
&=\theta\,\mathbb E X_{j-1}X_j C_j\\[0pt]
&=\begin{cases}
\theta\,\mathbb E X_{j-1} C_{j-1}\ge\theta^2 & j\in S,\\[0pt]
\theta^2\,\mathbb E X_{j-1}\le\theta^3 & j\notin S .
\end{cases}
\end{aligned}
```
Indeed $`X_{j-1}C_{j-1}`$ is the innovation there if there is no reset and the earlier running sign if there is a reset. The first update is recognized by $`\mathbb E X_2=\theta^2`$ for an update and $`\theta`$ otherwise. The final update is irrelevant. With $`\theta`$ as specified, estimating all means to $`\theta^2/8`$ takes $`O(\theta^{-4}\log(n/\beta))`$ passive samples by Hoeffding. This recovers an exact rational two-state generator with high probability. It also supplies the running summary to the passive transfer if an arbitrary rank-bounded terminal label is attached.

More generally the bank may be learned from separate passive data if, with high probability, it has the required bounds and contains summary maps supporting the decomposition. Condition on that preliminary sample, and use fresh data for everything that follows. This does not supply such a bank in general. The example shows why excluding an entire preassigned bank does not exclude efficient recognition of the appropriate summaries from data.


## Comparison and verification

The [single-sibling decoder](j20-rank-decoder.md) `17a669243` observes a conditional second sample even at exact rank. It does not provide unlabelled continuations here. The [known-summary result](../information-dec20/i20-synth-views.md) fits cut tests directly using original paths. Our induction instead assumes an aggregate learner with a sibling, uses its passive implication on long terminal dependencies, chooses between unknown interval structures by marginal likelihood, and pays for summary evaluation through a separate compilation. If the unknown input can already be passively estimated and sampled at **every** required polynomial accuracy, (1) alone transfers terminal learning without any depth restriction. The depth hypothesis is a sufficient way to supply that operation at polynomial cost. Reopen the general implication on a way to charge the preceding error across many calls without multiplying precision demands, or a reduction avoiding these calls.

[Python](j20-rank-unknown.py) checks 27 path laws and 256 two-record optimizations against exhaustive comparison, 64 substitution gaps through $`2^{-1200}`$ and 3,076 triple checks covering all updates on short words with smaller rational biases. [Lean](j20-rank-unknown.lean) checks the substitution gap, running update, detection margin and final scalar loss inequality. All four declarations use `propext`, `Classical.choice` and `Quot.sound` at trust zero. Recursion, validation, the projection dimension argument and resource bounds are hand proofs. The separating family is a test of bank coverage. Independent review and priority remain open.
