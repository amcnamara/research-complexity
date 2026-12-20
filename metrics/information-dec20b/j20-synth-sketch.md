# A one-bit comparison cannot in general use only polynomial prefix queries

SYNTH · `j20-synth-sketch` · epoch 1 · start `2e73b9c2e` · 20 December 2026

## Claim for VALUE

For binary words of length $`n+1`$, each observer knows only its own law through exact next-bit probabilities at arbitrary chosen prefixes and its own samples. One common randomized bit rule is applied separately using the same public tape. Even allowing unlimited randomness and computation, **no polynomial query budget** gives, for all pairs $P,Q$,

```math
 c\,\mathrm{TV}(P,Q)-n^{-10}
 \le \Pr[B(P)\ne B(Q)]\le
 C\,\mathrm{TV}(P,Q)+n^{-10}
 \qquad (1)
```

with fixed $`0\lt c\le C\lt\infty`$. It suffices to test dyadic conditionals of $`O(\log n)`$ bits. This rules out polynomial work in length and inverse additive precision under this oracle interface. A fixed constant additive allowance is a separate question. The result concerns the bit comparison itself. It imposes no general lower bound on offline learning or on algorithms given explicit small descriptions.

A sample can be simulated by a path of queries. Chosen point probabilities also cost one path. Give all private random tapes to both parties as extra public randomness. If they use different rules, compare both on the same law. Their disagreement is at most the additive slack. Replacing the second rule by the first with the same tapes thus changes (1) by at most that slack. The proof allows any fixed multiple of the displayed slack. Use measurable rules and a worst-case polynomial bound $q$ on the number of prefix queries, including those used to generate samples.

**Prior test.** After [grouped observations](j20-value-batches.md) at `05708516a`, VALUE's [offline reduction](j20-value-offline.md) at `5deea4ead` uses a quantized atom set and a sparse pairwise independent public selection. The disagreement is between one eighth and one half of TV after rounding. Its local implementation may visit the whole word space. I predicted an obstruction to replacing that search by separate adaptive prefix queries. The starting evidence was depth accumulation for coupled paths and my prior exposure to prefix learners. The falsifier would have been a robust polynomial rule on arbitrary hidden trees. The proof uses the composition of relative changes along a path. It permits the two local algorithms to inspect arbitrary other paths.

## Tree and proof idea

Take $n$ a power of two tending to infinity. Each internal vertex $v$ above depth $n$ has a parameter $`p_v\in[1/4,3/4]`$ for its right child. Each depth-$n$ address $u$ has a tag $`T_u\in\{-1,1\}`$ which is output deterministically as the final bit. All addresses are possible. Let $`P_p(u)`$ be the address probability, the product of its chosen transition probabilities. For estimates below, constants may depend on $c,C$ but are independent of $n$.

We first turn a bit into nonnegative weights $`h_u`$ on a bounded number of important tags, as functions of the tree parameters and fixed public tape. A positive weight requires a substantial chance of inspecting the tag. At any fixed cut an observer decides whether to **enter** a given subtree without seeing its contents. We will move log probability from just after that cut to just before it along an important path. For fixed earlier data, this change expands the later parameter volume by much more than the query budget. The key is proving that some cut admits this move at negligible cost in the weights. In that step (1) is used on a simultaneous perturbation of entire levels, avoiding differentiation of an inequality with additive slack.

## Smooth weights that require queries

Write $`f_\omega(p,T)\in\{-1,1\}`$ for the bit in sign notation at tape $`\omega`$. In evaluating it, clip parameters to $`[1/8,7/8]`$ and round to a dyadic grid of mesh at most $`n^{-20}`$. Write $`s=\kappa/\sqrt n`$ for a small fixed $`\kappa\gt0`$. Define

```math
 F_\omega(p,T)=\mathbb E_Z f_\omega(p+sZ,T),\qquad
 Z_v\ \text{independent with density }\ \tfrac12 e^{-|z|}.
```

Labels are independent uniform signs in all expectations over $T$. We require four properties of weights $`h_u(p,\omega)`$, with constants $`b,H\gt0`$. All sums over $u$ are over the $`2^n`$ addresses.

* At every center $p$, $`\mathbb E_\omega\sum_u h_u\ge b`$. Pointwise $`\sum_u h_u\le H`$, and at most $H$ weights are positive.
* For any address set $S$ fixed given $p$, $`\mathbb E_\omega\sum_{u\in S}h_u\le H(P_p(S)+o(1))`$, uniformly.
* If $`h_u\gt0`$, the chance over $Z,T$ at this center and tape of querying the tag at $u$ is at least $`1/H`$.
* The weights are continuously differentiable in the centers. Their differentials have the form
```math
 dh_u=\mathbb E_T a_u(T)\,dF_\omega(p,T),\qquad
 \sum_u\|a_u\|_\infty\le H,\qquad
 \sum_u\|\nabla_p h_u\|_2^2\le Hn .
 \qquad (2)
```

To construct them let $`N_\rho`$ be the noise operator retaining each sign with probability $`0\lt\rho\lt1`$ and otherwise resampling it. Write $`D_u`$ for half the difference with the function at the flipped tag. On the sign characters these operators multiply by $`\rho^{|S|}`$ and by $`1_{\{u\in S\}}`$, respectively. Use

```math
 G=N_\rho F,\qquad I_u=\mathbb E_T(D_uG)^2,\qquad h_u=(I_u-\tau)_+^2 .
```

Here $`\rho`$ is sufficiently close to one and $`\tau\gt0`$ sufficiently small, both constant. The sum of the $`I_u`$ is at most $`\sup_{j\ge1}j\rho^{2j}`$ by orthogonality. The differential has coefficient $`a_u=4(I_u-\tau)_+ N_\rho D_uG`$. Differentiating the translated Laplace density gives $`\partial_{p_v}F=s^{-1}\mathbb E_Z[\mathrm{sign}(Z_v)f_\omega(p+sZ,T)]`$. The translated densities are continuously differentiable in the integral norm. The signs are orthonormal, so $`\|\nabla_p F\|_2\le1/s`$, proving (2).

By contraction, $`I_u\le\mathbb E_{Z,T}(D_u f_\omega)^2`$ at the jittered input. The two tag settings cannot give different answers unless the tag is queried. For the set bound, the sum of $`I_u`$ over $S$ is at most the same constant $`\sup_j j\rho^{2j}`$ times the squared Fourier mass of $F$ on sets intersecting $S$. The latter is half the mean squared difference under resampling the tags in $S$. Apply Jensen and (1) on the **same** jittered address law. Its expected mass on $S$ differs from $`P_p(S)`$ by $o(1)$, since independent symmetric perturbations preserve the mean of every transition up to rounding and exponentially small clipping tails. Multiplying along a path and coupling the mean transitions costs at most $`O(n(n^{-20}+e^{-1/(8s)}))`$.

### Why some tags have constant influence

Two independent tag tables on the same address law disagree on average on half its mass. By (1), $`\mathbb E_\omega\mathrm{Var}_T f_\omega(p,T)`$ is bounded below by a positive constant. Jittering changes the bit with probability $`O(C\kappa)+o(1)`$ averaged over tapes and jitter. Indeed by the conditional chain rule for relative entropy the expected divergence from the original address law to the jittered one is $`O(ns^2+n^{-38})`$, since the probabilities are interior and the expected squared change at each visited vertex is $`O(s^2+n^{-40})`$. Use Pinsker and (1). Therefore $F$ is close to the original sign in mean square. Resampling each tag with probability $`1-\rho`$ changes on average $`(1-\rho)/2`$ of the mass. Thus

```math
 \mathbb E_\omega\langle F,(I-N_\rho)F\rangle\le C(1-\rho)+O(n^{-10}).
```

This also bounds the expected squared distance from $F$ to $G$. Since $`j\rho^{2j}\le(1-\rho^j)/(1-\rho)`$, the **expected** sum of $`I_u`$ is bounded independently of the choice of fixed $`\rho`$ for large $n$.

For clarity, the cube inequality used next is

```math
 \mathbb E |g-\mathbb Eg|\le
 \tfrac{\pi}{2}\mathbb E\left(\sum_u(D_u g)^2\right)^{1/2}.
 \qquad (3)
```

For $`|h|\le1`$, integrate $`\sum_u\langle D_u g,D_u N_r h\rangle/r`$ from zero to one to obtain the covariance by the character expansion. At each input the vector $`D_uN_r h`$ has Euclidean norm at most $`r/\sqrt{1-r^2}`$, by projecting $h$ of the noisy signs onto the independent standardized flips with means $r$ before standardization. Taking $`h=\mathrm{sign}(g-\mathbb Eg)`$ proves (3).

Clip $`2G`$ to $`[-1,1]`$ as $g$. The expected left side of (3) stays bounded below by closeness to the original sign. The gradient on the right is at most twice that of $G$ and vanishes unless $`|G|\le3/4`$ or some $`|D_uG|\ge1/8`$. Cauchy–Schwarz and the expected energy bound require the union of these events to have probability bounded below. Choose $`\kappa`$ small and $`\rho`$ close enough to one that the first event is negligible compared with this constant. For the second, truncate $G$ to degrees at most a large constant $d$. The sum of squared derivative errors in expectation over tags is bounded by $`\sup_{j\gt d}j\rho^{2j}`$, arbitrarily small. For the truncated derivatives the sum of fourth moments is at most $`9^d\sum_u I_u^2`$. Indeed the sign polynomial inequality $`\|g\|_4^2\le\sum_S3^{|S|}\widehat g(S)^2`$ follows by splitting $`g=a+T_u b`$, expanding the fourth power, applying Cauchy–Schwarz to the cross term and inducting. A union bound now gives a positive lower bound on $`\mathbb E_\omega\sum I_u^2`$. The uniform sum bound on $`I_u`$ allows choosing $`\tau`$ small enough to retain positive expected weight. This proves all four properties.

## A sparse perturbation paid only once in TV

For a path $u$ let $`x_i`$ be the probability at step $i$ of taking its chosen bit. This is either $`p_v`$ or $`1-p_v`$ at the corresponding vertex. Define
$`D_i(u)=x_i\partial_{x_i} h_u`$
with the centers and tape implicit. These path derivatives are distinct from the tag differences above. For **any** $m$ distinct ordered depths $`i_1\lt\cdots\lt i_m`$ with $`4^m\le n^{1/8}`$, we claim

```math
 \mathbb E_\omega\sum_u\sum_{j=1}^{m-1}
 |D_{i_{j+1}}(u)-D_{i_j}(u)|\le H_1
 \qquad (4)
```

uniformly in $p$, for an absolute constant given (1). To see why a single TV charge is possible, choose independently at each vertex of a marked step a bit $`r_v`$ with mean $`p_v`$. Think of forcing that bit. Along a path let $`L_j`$ be the product over the first $j$ marked steps of the match indicator divided by the chosen bit probability $`x_{i_j}`$, starting at $`L_0=1`$. These are likelihood ratios on paths. For each vertex at marked step $`i_j`$ put

```math
 V_v=L_{j-1}(r_v-p_v)
```

using its ancestor path, with zero elsewhere. Then $`|V_v|\le n^{1/8}`$. The first variation in path probability in this direction, divided by that probability, is $`\sum_j(L_j-L_{j-1})=L_m-1`$, whose mean absolute value under the address law is at most two for every forcing table.

### Finite perturbations in the presence of slack

Set $`\lambda=n^{-4}`$. Given $r$, tilt each independent jitter density by
$`1+(\lambda V_v/s)\mathrm{sign}(Z_v)`$
and call the new expected bit $`F^r`$. These are positive densities of integral one for large $n$. We will use

```math
 \mathbb E_{r,\omega,T}|F^r-F|\le O(\lambda).
 \qquad (5)
```

Indeed, couple jittered inputs by matching quantiles at every vertex. Writing $`b=\lambda V_v/s`$, the new Laplace quantile differs from the old by $`b+O(b^2)`$ uniformly. If both quantiles have the same sign this follows from $`\log(1+b)`$ or $`-\log(1-b)`$. When they straddle zero and $`b\gt0`$, the common quantile level $t$ is between $`(1-b)/2`$ and $`1/2`$, and the difference is $`\log(1+b)-\log(4t(1-t))`$. Reflect for negative $b$. Thus on the probability scale the change before clipping is $`\lambda V_v+O(\lambda^2 n^2/s)`$.

Let $`\widetilde p`$ denote the baseline jittered, clipped and rounded probabilities. In a first variation about these probabilities, use the direction $`\widetilde V`$ recomputed from the same forced bits and $`\widetilde p`$. It still telescopes. At each marked vertex the difference between the actual coupled change and $`\lambda\widetilde V_v`$ has expected absolute value bounded by

```math
 O\left(\lambda m n^{3/16} s +\lambda^2 n^2/s+n^{-20}
           + \lambda n e^{-1/(16s)}\right)
```

Indeed each reciprocal is bounded by eight, its change by 64 times the change of its argument. Thus the change in the forcing direction is at most a constant times $`8^m\le n^{3/16}`$ times the sum of the absolute baseline probability perturbations on the marked path up to this vertex. Each has mean $`O(s+n^{-20})`$. Clipping of the coupled quantiles is irrelevant unless $`|sZ|\ge1/16`$, when it can only reduce their distance. These estimates remain valid in the required **path average** under $`\widetilde p`$. One can expose the independent jitters as the path reaches each vertex, so the sequence on the visited path has the original independent jitter law. No maximum over the entire tree is used.

The path likelihood ratio of the coupled change about $`\widetilde p`$ is a product of $m$ factors $`1+O(\lambda n+n^{-20})`$. Dropping terms of order at least two costs $`O(m^2(\lambda n+n^{-20})^2)=o(\lambda)`$ uniformly. In the first-order bound, $`m^2 n^{3/16}s=O(\log^2(n)n^{-5/16})=o(1)`$ and the other terms are smaller. Thus the mean first-order error, summed over $m$ factors and divided by probabilities at least $`1/8`$, is $`o(\lambda)`$. The telescoping term costs at most $`2\lambda`$ in sum norm. Now (1) and $`n^{-10}=o(\lambda)`$ prove (5) by comparison on the coupled inputs. The tags are unchanged.

### Conditioning the forcing bits on just one path

For each $u$, condition on its own $m$ forcing bits and integrate all others out of $`F^r`$. In the product of tilt factors, every off-path factor averages away **exactly**, eliminating descendants first. Its coefficient is centered in its own bit given the ancestors. No conditioned factor depends on an off-path ancestor. For the remaining $m$ factors a first-order expansion gives

```math
 \mathbb E[F^r-F\mid r\text{ on }u]
 =\lambda\sum_{v\text{ on }u}V_v\partial_{p_v} F
    +O\big(m^2(\lambda n/s)^2\big).
```

The error is $`o(\lambda)`$, uniformly even at fixed tags and tape. Multiply by the differential coefficient $`a_u(T)`$ in (2), average over tags, and take absolute values. Summing over paths and averaging over tape and forcing gives

```math
 \mathbb E_{\omega,r}\sum_u
 \left|\sum_{j=1}^m (L_j-L_{j-1})D_{i_j}(u)\right|=O(1).
 \qquad (6)
```

Here Jensen, (2) and (5) bound the total by $`H\,\mathbb E|F^r-F|/\lambda+o(1)`$. In particular the exponential number of paths never multiplies the remainder.

For a fixed $u$ abbreviate $`z_j=x_{i_j}`$, $`d_j=D_{i_j}(u)`$. Put $`a_0=0`$ and $`a_j=z_j a_{j-1}+(1-z_j)d_j`$. On a first mismatch at $j$, the sum inside (6) equals $`(a_{j-1}-d_j)/\prod_{k\lt j} z_k`$. The probability of this case cancels the denominator and leaves a factor $`1-z_j\ge1/4`$. Since $`|a_j-d_j|\le |a_{j-1}-d_j|`$, the triangle inequality proves (4).

## A dyadic block with little response

Now take all center parameters independently with symmetric density
$`w(x)=c_0((x-1/4)(3/4-x))^8`$
on $`[1/4,3/4]`$, with normalizing constant $`c_0`$. Divide the depths into $M$ equal dyadic intervals with $M$ a power of two of order $`\log n`$ satisfying $`4^{2M}\le n^{1/8}`$. In each take two independent uniform positions. Sort and delete duplicates to use (4). The expected total within-pair difference is bounded. Hence if $R_i$ is $`D_i`$ minus its own interval average, Jensen and (2) give

```math
 \mathbb E_{p,\omega,i}\sum_u |R_i(u)|=O(1/\log n),
 \qquad
 \mathbb E_{p,\omega,i}\sum_u |R_i(u)|^2=O(1),
 \qquad (7)
```

for uniform depth $i$. The contributing paths at given $`p,\omega`$ have count at most $H$, since zero weights have zero derivative.

Let $`S(R)`$ be the square root of the sum of the squared dyadic martingale differences on the depth coordinate, refining these intervals to single positions. Its squared integral equals that of $R$ by orthogonality. It satisfies the weak bound
$`\Pr_i[S(R)\gt t]\le 3\mathbb E_i|R_i|/t`$
for each fixed other coordinate. Indeed, discard maximal dyadic subintervals with mean absolute value above $t$. They occupy at most $`\mathbb E_i|R_i|/t`$. Replace $R$ there by its mean, or by zero for a whole starting interval. Outside, no differences change. The replacement has supremum at most $`2t`$ by the parent test, and no larger sum norm. Apply the square integral identity or inequality to the replacement. Integrate these tail bounds over the other coordinates, including counting paths. Below $`1/\log n`$ use the support bound $H$, up to $`\log n`$ use the weak bound, then the squared bound. This gives

```math
 \mathbb E_{p,\omega,i}\sum_u S(R)(u,i)
 =O\left(\frac{\log\log n}{\log n}\right).
```

Choose uniformly one of the dyadic scales with block length $`2m`$ between $`n^{1/3}`$ and $`n^{2/3}`$, then a uniform block at that scale. There are order $`\log n`$ eligible scales, all refining the initial partition. The absolute martingale difference on that block equals
$`|\sum_{i\text{ first}}D_i-\sum_{i\text{ second}}D_i|/(2m)`$.
By Cauchy–Schwarz in the scale variable there is a **fixed** block with

```math
 \mathbb E_{p,\omega}\sum_u
 \frac{1}{m}\left|
 \sum_{i\text{ first}}D_i(u)-\sum_{i\text{ second}}D_i(u)\right|
 =O\left(\frac{\log\log n}{(\log n)^{3/2}}\right).
 \qquad (8)
```

## Transport through the middle cut

Let $`L=4\log((q+1)n)`$, which is $`O(\log n)`$ under a polynomial bound. At fixed path $u$, define $`\Phi_t^u`$, $`0\le t\le L`$, by multiplying each chosen probability $`x_i`$ in the first half of the block by $`e^{t/m}`$ and each in the second by $`e^{-t/m}`$. Complementary probabilities adjust at the same vertices. Off-path parameters are unchanged. The product along the path is exactly preserved. Write $`J_+(t),J_-(t)`$ for the density-weighted Jacobians on the two halves separately. For example

```math
 J_+(t)=\prod_{i\text{ first}}
 \frac{w(e^{t/m}x_i)e^{t/m}}{w(x_i)} .
```

The symmetry of $w$ permits using the chosen probability regardless of the bit.

Call a pair $`(p,u)`$ good if the centers stay interior throughout and uniformly in $t$,

```math
 |\log J_+(t)+t|\le 1/4,\qquad
 |\log J_-(t)-t|\le 1/4.
 \qquad (9)
```

Good pairs have probability tending to one when one draws the centers and then $`u\sim P_p`$. Indeed the chosen probabilities on a sampled path are independent with density $`2x w(x)`$. For this density $`1+xw'(x)/w(x)`$ has mean $`-1`$ by integration by parts and finite variance by the eighth power at each boundary. With probability tending to one all $`2m`$ probabilities have distance at least $`m^{-1/4}`$ to the endpoints, by the union bound. The second derivative of $`\log w(e^z x)`$ on $`|z|\le L/m`$ is then $`O(m^{1/2})`$. Taylor expansion of each sum has uniform remainder $`O(L^2/\sqrt m)=o(1)`$. The sample means of the linear coefficients differ from their expectation by at most $`m^{-1/4}`$ with high probability. This proves (9). The set bound on the weights thus leaves at least $`b-o(1)`$ expected weight on good paths.

For a good path the derivative of $`h_u(\Phi_t^u(p),\omega)`$ is the signed difference inside (8), divided by $m$ and evaluated at the moving center. The change of variables for that path costs at most $`e^{1/2}`$ by the product of the two Jacobians. Integrate (8) for time $L$. We obtain

```math
 \mathbb E_{p,\omega}\sum_{u\text{ good}}
 |h_u(\Phi_L^u(p),\omega)-h_u(p,\omega)|=o(1).
 \qquad (10)
```

Yet the transported weight on originally positive paths must vanish. Let $v$ be a prefix ending at the middle cut. Given all centers **outside** the subtree rooted at $v$ and the tape, the chance over jitter and tags of entering that subtree is fixed. Entry means asking any parameter or tag in that subtree, possibly guessing a deep address directly. Until the first such query no answer depends on the subtree. At most $`Hq`$ prefixes can have entry chance at least $`1/H`$, by summing probabilities. Only those prefixes can have any originally positive weight below them. This count holds pointwise for each complete center and tape, and each individual eligibility indicator is independent of its own subtree parameters.

Fix the outside centers and an eligible prefix $v$. The first-half transformation is identical for all its descendants and changes only outside centers. In the integral over inside centers for each good descendant separately, change variables just on the second half. By (9) the cost is at most $`e^{1/4-L}`$. Drop all remaining restrictions and sum over descendants, now at the **same** transformed outside centers and common integration variable inside. Their weights sum to at most $H$. If the first-half transformation leaves the domain there were no good descendants. Thus

```math
 \mathbb E_{p,\omega}\sum_{\substack{u\text{ good}\\[0pt] h_u(p,\omega)>0}}
 h_u(\Phi_L^u(p),\omega)
 \le H^2 q\, e^{1/4-L}=o(1).
```

This contradicts (10) and the original positive mass. The proof allows every adaptive oracle strategy, including searches that never follow a sampled prefix.

## Which conversions remain available

There are two direct positive comparisons.

1. With full evaluation and sufficient time, [VALUE (1)–(2)](j20-value-offline.md#first-transfer-through-a-finite-list-and-independent-random-tests) pays polynomial public bits in the logarithm of the quantized universe. The test can enumerate the universe, so this is consistent with the query bound. [Bavarian et al., Theorems 1.2–1.3 and Section 4](https://arxiv.org/pdf/1612.01041#page=3) give the classical correlated sampling guarantee and its worst-case optimality with distributions given to the players. The shared-sample upper bound followed by an independent pairwise independent sign on the selected element also gives a bit comparison. Indeed, the disagreement of the selected elements is between TV by coupling and twice TV by their construction. The sign halves it. Their lower bound requires sampling marginals, which are absent from (1). Their upper bound does not pay for accessing a hidden tree.
2. With a **common known proposal** $R$ such that both densities are at most an integer $B$ times that of $R$, take $B$ public independent proposals with independent unit uniforms. Each side reports whether any uniform is below its own density ratio at that proposal divided by $`4B`$. In one trial either side hits with its own probability $`1/(4B)`$ and they differ with probability $`\mathrm{TV}(P,Q)/(2B)`$. The union bound gives an upper bound of half TV. Counting trials with disagreement and no hit elsewhere gives a lower bound of one quarter TV, since the remaining trials have probability at least half to be silent. This needs $B$ point evaluations per side. With polynomial $B$, rational polynomial-time point evaluation and a public proposal with polynomial-time conditional probabilities, the local time and public randomness are polynomial in word length and log inverse slack. Round each proposal transition and each final threshold to a dyadic grid with mesh smaller than slack divided by $`4B(n+2)`$ and couple each draw until the first error. The comparison errors add. Uniform support and absolute continuity with respect to the same reference are different requirements.

For a simple depth control, use a product of $n$ fair bits against independent bits of parameter $`1/2+1/n`$. Maximal independent common-uniform coupling at each step misses the same word with probability $`1-(1-1/n)^n`$, while whole-word TV is $`O(1/\sqrt n)`$ by the chain rule and Pinsker. The fair law dominates the biased one up to $`(1+2/n)^n\le e^2`$, so the second positive comparison works. This depth example alone would have said nothing about other methods.

VALUE confirmed that its first offline implementation treats a fit as an explicitly evaluable law and that the black-box test is distinct. The partition-specific referee at `5deea4ead` is unaffected. [RANK's decoder](j20-rank-decoder.md) at `17a669243` supplies an explicit reverse sampler and evaluator for small cut rank. Our test trees allow arbitrary hidden tags with no corresponding rank bound. Exposing a short description, a useful envelope, or the special structure of a fitted family could change the conclusion. In particular, this proof does not obstruct the logarithmic-rank learner or imply a lower bound for arbitrary processing of a group of training samples.

## Status and replay

Candidate hand proof. Independent review and priority remain open. [Python](j20-synth-sketch.py) checks exact path telescoping, 64 conditional off-path cancellations, 1296 stop and variation identities, the exact weighted density drift and three product depth controls. It also tests 11994 floating-point quantile pairs across all sign cases. [Lean](j20-synth-sketch.lean) checks six scalar identities and inequalities for forced steps, first mismatch and the fourth moment at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The smoothing, differentiated weights, adaptive lower bound, probability estimates and integrations are not formalized.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-sketch.py
p="$PWD/metrics/information-dec20b/j20-synth-sketch.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
