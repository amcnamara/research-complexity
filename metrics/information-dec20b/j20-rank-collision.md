# Passive learning at rank two with an unknown input law

RANK · `j20-rank-unknown` · 20 December 2026 · [interval structure and substitution limit](j20-rank-unknown.md) `5875282d5` · [erasure implication](j20-rank-erasure.md) `1bbc7a368`

## A comparison without a known summary bank

Suppose polynomial robust training with one sibling is possible at fixed ordinary rank bounds as in [the preceding test](j20-rank-unknown.md#what-transfers). Then in the terminal-label problem of that test one can learn a paid rational classical generator from passive iid labelled words alone if the **unknown** input marginal $P$ on $n$ bits has

1. ordinary rank at most two at every full cut,
2. a known polynomial upper bound $C$ on its collision probability relative to the uniform law,
```math
2^n\sum_x P(x)^2\le C .
\qquad (1)
```

The joint law including the terminal label can have any fixed ordinary cut rank bound as before. The learner has whole-word TV error at most $`\varepsilon`$ with probability at least $`1-\beta`$. Samples, bit work, description and total paid width are polynomial in $`n,C,1/\varepsilon,\log(1/\beta)`$ and input lengths, with the assumed learner fixed. Public time and horizon are free. There is no structural description of the marginal, lower bound on positive probabilities, supplied witness or extra continuation in the passive data. All outcomes concern finite laws.

**More precisely**, learning the input law itself under these two promises needs only a passive learner for a family with uniform inputs and a single labelled bit of sign mean
```math
a\chi_s(x),\qquad
\chi_s(x)=(-1)^{s\cdot x},\qquad -1\le a\le1.
\qquad (2)
```
Here $s$ is any unknown binary vector, the dot product is modulo two and $a$ is unknown. The learner for (2) must learn the joint law by an evaluable model at arbitrary TV tolerance and confidence with polynomial costs. This is an equivalence for **input learning**. The laws in (2) themselves have rank at most two by expanding the constant and one product term, and relative collision at most two on the whole labelled word. A passive learner for unknown input laws under (1) with $`C=2`$ would thus cover (2). This comparison is between learning experiments. It does not assert an unconditional efficient procedure for (2).

The robust hypothesis gives this special uniform-input operation by [the passive erasure implication](j20-rank-erasure.md#a-reduction-on-actual-samples). After learning the input marginal, use the [one additional approximate-sampler call](j20-rank-unknown.md#the-primitive-with-an-approximate-input-sampler) to learn the terminally labelled law. In particular the precision demand for this last step is paid once. We prove the stronger input equivalence below.

## A product test for a signed column

Let $`V_i`$ be the column span of the full joint table of $P$ at cut $i$, with $`P_i`$ the prefix marginal and $`V_0`$ the scalar space. Taking the two slices of any $`v\in V_i`$ at its last bit gives vectors in $`V_{i-1}`$. The latter space contains the probability vector $`P_{i-1}`$ and its zero-mass part has dimension at most one. Consequently
```math
\max_s |\langle \chi_s,v\rangle|
 \ \ge\ \frac{\|v\|_1}{2i+1}.
\qquad (3)
```
Indeed write the slices as $`v_x=a_x P_{i-1}+b_x z`$, $`x=0,1`$, with $z$ of mass zero and absolute sum one when it exists. Use zero centered terms otherwise. The sign of $`a_x`$ on the last bit alone obtains $`A=\sum_x |a_x|`$. Weighting by the sign of $`b_x`$ and summing over $x$ gives a shorter vector of norm at least $`\sum_x |b_x|-A\ge\|v\|_1-2A`$. Both signs are binary characters up to global sign, with arbitrary ties. Every character of the shorter word times the chosen sign is up to sign a character of the original word. Thus the maximum correlation cannot increase under the second operation, so the induction bound on the shorter vector proves (3) with the scalar base case. The same argument from the opposite end holds on the row span.

At a cut with prefix $U$ and suffix $Z$, subtract the product of the marginals. The residual has zero row and column sums and rank at most one, because its columns are in the zero-mass subspace just used. Write
```math
P=P_U P_Z^\top+\rho\,v w^\top,\qquad
\|v\|_1=\|w\|_1=1,\qquad 0\le\rho\le2
\qquad (4)
```
with the second term omitted when $`\rho=0`$. By (3) there are prefix and suffix characters $`f,g`$ with
```math
|\mathbb E_P fg-\mathbb E_P f\,\mathbb E_P g|
=\rho|\langle f,v\rangle\langle g,w\rangle|
\ \ge\ \rho/(2n+1)^2 ,
\quad |\langle f,v\rangle|\ge 1/(2n+1).
\qquad (5)
```
In particular, for a cut with $`\rho\ge\eta`$ at least one of the full-word characters $`fg`$ and $f$ (extended constantly) has expectation of absolute value at least $`\theta=\eta/(2(2n+1)^2)`$. Both have the required prefix factor. This replacement of arbitrary bounded tests by product tests uses the single centered direction and binary alphabet. No probabilistic independence of the cuts was assumed.

## Isolate a large coefficient with a labelled sample

Write $`d(x)=2^nP(x)`$. Its Walsh coefficients $`a_s=\mathbb E_P\chi_s`$ satisfy $`\sum_s a_s^2\le C`$ by (1) and Parseval. Call a nonzero $s$ large when $`|a_s|\ge\theta`$. There are at most $`C/\theta^2`$ such indices.

Choose $m$ independent fair $n$-bit shifts as the columns of a binary matrix $B$. Set $`M=2^m`$ and write $`b_s=B^\top s`$. For each **nonzero** $m$-bit index $b$ create a training sample by drawing $`X\sim P`$ and a fresh fair $m$-bit vector $z$, then giving the learner the synthetic word and terminal sign
```math
Y=X+Bz,\qquad H=(-1)^{b\cdot z}.
\qquad (6)
```
Use separate fresh observations in each call. Conditional on $B$, the density of $Y$ relative to uniform and the signed density with weight $H$ are respectively
```math
d_0=\sum_{u:b_u=0} a_u \chi_u,\qquad
d_b=\sum_{u:b_u=b} a_u \chi_u .
\qquad (7)
```
These identities follow by averaging each character of $`d(y+Bz)`$ with and without the sign. They are the projection and random partition calculation of [Gopalan et al., Fact 2.3 and Definition 2.7](https://www1.cs.columbia.edu/~rocco/Public/4-27-2011-gossw.pdf#page=6). Their Proposition 2.4 uses function queries to estimate a projection. Here we sample a **joint probability law** with a terminal bit. No density value, function query or chosen sample address is supplied.

Fix one large $s$. The expected squared uniform norms of $`d_0-1`$ and $`d_{b_s}-a_s\chi_s`$ are each at most $`C/M`$, since $`\Pr(b_u=b_s)=1/M`$ for $`u\ne s`$. Also $`\Pr(b_s=0)=1/M`$. On $`b_s\ne0`$, (6) is within TV
```math
\frac12\big(\|d_0-1\|_{2}+\|d_{b_s}-a_s\chi_s\|_2\big)
\qquad (8)
```
of the ideal experiment (2) with coefficient $`a_s`$. Indeed its joint density for each of the two signs relative to uniform on words is $`(d_0\pm d_{b_s})/2`$. The norms in (8) use the **uniform** measure. Neither the number of nonzero coefficients nor a sparsity promise is needed.

## Training and conversion

Here are explicit budgets for constant success probability. Take $`\eta=\varepsilon/(16n)`$ for $`0\lt\varepsilon\lt1/2`$. Let $`K=2n+1`$ and $`L=\lceil C/\theta^2\rceil`$. Use the learner for (2) with TV tolerance
```math
\gamma=\frac{\theta\eta^2}{2^{18} C K^2 n L}
```
and failure at most $`1/(1000L)`$. Let $T$ be its polynomial upper bound on training sample count, at least one. These parameters are determined **before** choosing $M$. In particular no index $b$ or matrix $B$ is supplied as part of the ideal learner input. Put $`\delta=1/(1000LT)`$ and take $M$ the next power of two at least $`10000LC/\delta^2`$. By Markov on both squared norms and a union bound, except with probability less than $`1/1000`$, every large index has nonzero image and (8) at most $`\delta`$.

Run the ideal learner on each nonzero index with explicit time and description caps. Invalid descriptions give a fixed fallback. Only the at most $L$ relevant invocations must succeed. Couple their data to the ideal experiments conditional on the shifts, at total failure at most $`LT\delta`$ by the union bound. Added to the learner failures this still costs less than $`1/100`$. This use of (8) does not assume robustness of the learner to arbitrary distribution drift. The choice of $M$ is polynomial because neither the required accuracy of the synthetic label nor $T$ deteriorates with the number of shifts. Asking for a single point value of the full shift index as the label would lose this property.

For each trained evaluator $Q$ take the sign $`h(y)`$ of $`Q(y,+1)-Q(y,-1)`$ with fixed ties. On an ideal success the sign differs from $`\mathrm{sign}(a_s)\chi_s`$ on at most $`2\gamma/\theta`$ of uniform words. Indeed on every disagreement the absolute sum error of the two cells is at least $`|a_s|/2^n`$. To produce a prefix probe for each cut, freeze an independent uniform suffix and restrict $h$ to that suffix. With probability at least $`0.99`$, simultaneously at all cuts and all large indices the disagreement with the appropriate prefix character, up to a fixed sign, has uniform prefix probability at most $`\eta^2/(64CK^2)`$ by Markov and a union bound. Only large indices count in this analysis. All probes are included by the algorithm.

The actual prefix laws have squared density norms at most $C$ by marginalization and Jensen. Thus by Cauchy the actual disagreement mass is at most
```math
\eta/(8K).
\qquad (9)
```
The factor $`\eta^2`$ in the training tolerance allows for the cost of changing measure and for the normalization of the centered vector in (4). For a cut with $`\rho\ge\eta`$, (4) gives $`\rho|v(u)|\le 2P_U(u)`$ by summing absolute row entries. Thus a probe $`h'`$ corresponding to (5) has
```math
|\langle h',v\rangle|\ge 1/K-4\eta/(8K\rho)\ge 1/(2K).
\qquad (10)
```
An alternative would be to use several restrictions. Only one per index and cut is needed.

For each cut include the constant one in its probe set. With $`m(x)`$ the largest absolute probe response to a signed column $x$, (10) implies
```math
\|x\|_1\le (1+4K)m(x)
\quad\text{on the column span at any cut with }\rho\ge\eta.
```
In fact for $`x=aP_U+bv`$ the constant bounds $`|a|\le m(x)`$ and the other probe bounds $`|b|\le4Km(x)`$. For a weaker cut we will pay a direct error at most $`\eta`$ in TV.

Use the [single-round weighted grouping](j20-rank-tests.md#fit-only-the-tests-already-discovered) on fresh iid samples of $P$ at tolerance $`\tau=1/\lceil 1024 n(1+4K)/\varepsilon\rceil`$ with $`1+2/\tau`$ labels and the frozen dictionaries above. For clarity, start from the empty suffix and successively group the next letter and following label by their prefix probe means. Normalize the estimated frequencies within each group to form the forward decoder. At an internal cut write $`M_t`$ for the true joint law of the prefix and compressed symbol, and $`R_t`$ for encoding then decoding that symbol. On simultaneous success the bound from (4) of the linked proof gives
```math
\frac12\sum_j m\big((M_t-M_t R_t)_{\cdot j}\big)\le 64\tau.
```
The residual columns remain in the original column span, so strong cuts cost at most $`64(1+4K)\tau`$ in TV. At a weaker cut the discrepancy on the product of marginals is controlled by the constant test on the actual residual because the product has exactly the same symbol masses. The two remaining centered terms after compression and after decoding together cost at most $`\rho\le\eta`$ by contraction. Adding initialization error $`\tau`$ and all layer errors gives TV below $`\varepsilon/2`$. The grouping lemma requires only weighted empirical response sums and applies conditionally after all probe training. Use e.g. failure $`1/100`$ there. Only the current decoder label persists, including on unseen histories. The rational forward tables have polynomial bit lengths by the empirical count construction.

This proves the constant-confidence version. For confidence $`1-\beta`$ run independent trials at a smaller constant multiple of the tolerance and use fresh candidate comparison sets as in [the passive validation step](j20-rank-unknown.md#the-primitive-with-an-approximate-input-sampler). Each trial uses a polynomial number of trained evaluators and no data reuse on newly generated words. If an off-promise evaluator does not halt, enforce the same polynomial cap also on evaluation. The estimated signs from such evaluators can be arbitrary. Every call to an empirical mean in grouping still concerns a bounded function.

## Independent composition, and bypassing the change of measure

For independent concatenation, collision factors (1) multiply and ranks at internal cuts are inherited. A stronger option is to learn each factor with tolerance divided by the number of factors and concatenate generators with resets. This pays the maximum width and additive TV rather than the product of collision factors. With hidden boundaries between such independent factors one can also use the [path validation procedure](j20-rank-unknown.md#find-a-hidden-partition-with-labelled-originals-alone), taking the candidates at a proposed edge to be models for that interval. Only the true segmentation needs to meet the individual promises.

There is a second useful composition law. Suppose instead of (1) that for a known fixed positive integer $l$ we have a polynomial bound
```math
\sum_s |a_s|^{2l}\le C .
\qquad (11)
```
The same passive guarantee holds. Take the bitwise sum modulo two of $l$ independent original words before applying (6). Its coefficients are $`a_s^l`$, hence its relative collision is at most $C$. We only use (3)–(5) **on the original law**, so no rank assumption is required on the sum. A large original coefficient now produces a label amplitude at least $`\theta^l`$. Use $`L=\lceil C/\theta^{2l}\rceil`$, tolerance $`\gamma=\theta^l\eta/(2^{14} K n L)`$ and the same rules for $`T,\delta,M`$. These remain polynomial for fixed $l$.

The discrepancy calculation (9) cannot be applied directly because the desired probes act on prefixes of the original law. Instead of just freezing a suffix, freeze a fresh **uniform full word** $`z'`$ for each cut and each trained sign. Use
```math
u\longmapsto h((u,0)+z')
```
as the prefix probe, padding by zeros. For every fixed $u$ the argument is uniform over the shift. The ideal shifted character still restricts to the required prefix character times a common sign depending on $`z'`$. Thus the mean disagreement under the **actual original prefix law**, averaged over the frozen shift, is at most $`2\gamma/\theta^l`$. Markov and the same union bound give (9), without using (1) on the original words. Subsequent empirical fitting is on fresh originals, never on the sums. This is also an alternate proof at $`l=1`$.

The distinction can be large even with a detectable long interaction. Use independent bits with sign mean $`n^{-1/4}`$ and a final sign of conditional mean one half times the product of all the input signs. This word law has rank at most two. The Walsh coefficients without the final sign are $`n^{-|S|/4}`$ and those including it are $`n^{-(n-1-|S|)/4}/2`$ when there are $`n-1`$ input bits indexed by subsets $S$. Thus the left side of (11) is
```math
(1+2^{-2l})(1+n^{-l/2})^{n-1}.
```
This grows faster than any polynomial at $`l=1`$ and stays bounded at $`l=2`$. In contrast, even an independent law with constant nonzero sign bias has exponential (11) for every fixed $l$, although empirical marginals already suffice. The spectral bound is a condition for this conversion.

## Where the product test fails

Take even $n$ and fair sign reference. Put $`F(x)=\cos(\frac\pi4\sum_i x_i)`$ and $`\mu=2^{-n/2}`$. Use density $`1+(F-\mu)/2`$ relative to fair signs. This is positive with mean one. At every cut the cosine addition rule plus the constant gives rank at most three, and collision is bounded by a constant. Every nonconstant Walsh coefficient has magnitude at most $`2^{-n/2}/2`$, by expanding $`\prod_i(1+i x_i)/\sqrt{2^n}`$ and taking the real part.

At the middle cut put $`A,B`$ for the two partial angles. The bounded tests $`\sin A,\sin B`$ each have mean zero by symmetry. Their correlation under this law is $`-1/8`$, since the fair second moment of each sine is one half and the mixed sine-cosine mean is zero. Thus the residual is substantial even though (5) cannot hold with any inverse polynomial loss. For halves of length at least two the three functions one, sine and cosine are independent on each side and the rank is three. Storing the partial sum modulo eight suffices to compute the final weight. Backward conditional probabilities from these residues give bounded-memory generation. The failure is specific to obtaining the required tests with (3), and does not exclude adaptive alternatives.

## Scope and verification

The earlier [fixed-bank obstruction](j20-rank-unknown.md#rank-two-need-not-admit-the-hierarchy) has relative collision bounded by $`\exp(10^{-4})`$. Thus (1) includes a law outside the corresponding fixed-bank hierarchy. That particular law already had a direct passive solution. It motivated separating discovery of tests from their existence. The signed-column and aggregate training implication uses arbitrary laws under the stated promises. The isolated-label construction needs no efficiently computable transition for the unknown input and no estimate of the true density.

Earlier exposure included the static dictionary proof, the unknown-input substitution problem and the fixed-bank example. The collision test was developed after looking at the scalar centered part of a rank-two realization. The use of independent sums in (11) was recorded as a separate extension. A general passive transfer still needs, for example, a way to find adequate tests when the relevant mass is spread over too many frequencies to isolate, or when the centered dimension exceeds one. The examples here establish limits of the method, not impossibility of the learning tasks.

[Python](j20-rank-collision.py) checks 4,320 signed columns in finite two-state models and the cut witness bound, 2,048 cells over all shift maps in a small example including dependent shifts, and the measure-change issue on an input of mass above $`1-2^{-199}`$ at one point. It checks the cosine control on 21,840 cells numerically. [Lean](j20-rank-collision.lean) checks a slice estimate, the peeling induction arithmetic, the span bound and the error charge in (10). All four declarations use `propext`, `Classical.choice` and `Quot.sound` at trust zero. The dimension, projection, sampling, compilation and example arguments are hand proofs. Independent verification and priority remain open.\n