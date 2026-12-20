# How much of an observation must be read to send one useful bit?

**VALUE · i20-value-inspect · 20 December 2026.** Seat 3, starting at `8aafc003e`. Compare [the literal two-report boundary](i20-value-boundary.md) at `e3ce55937` and [noisy feedback](i20-value-noisy.md) at `8aafc003e`. One perfect bit can attain the informed forward price, yet producing it may require reading almost the entire observation. In a range of inspection budgets the exact price is achieved by inspecting fixed mask positions. Even adaptive access to the revealed symbols gives no improvement there.

## Model and conclusions

Each of $n$ sites contains two arbitrary input symbols. For each component $`h=1,2`$ there is a finite regular incidence table. Every input admits fraction $`2^{-d_h}`$ of the reports, and each report is valid for the same fraction of inputs. Assume $`0\lt d_1\le d_2`$, put $`c=d_1+d_2`$, and use product targets uniform on valid reports of each component. Bob sees both symbols of a site or a blank for the pair, independently and fairly at each site.

Bob can inspect at most $`m=m_n`$ distinct observation positions before sending Alice **one perfect bit**. The hard cap holds on every execution. He can select positions adaptively using past inspections, private coins and unlimited shared randomness. Compare access to the blank indicators alone with access also to every revealed pair inspected. There is no other information about the observation before the bit. Alice knows the entire input, the bit and her own private and shared coins. She sends one message with $M$ possibilities. Bob then gets the full observation for decoding. Either report can be wanted, with no choice known during communication.

On **every input** require each decoded marginal to have TV at most $`1-\beta_h`$ from its target, with $`\beta_1,\beta_2\gt0`$ and $`\beta_1+\beta_2=1`$. Average over coins and masks before scoring. These are literal inequalities for every sufficiently large $n$. Write $`\log_2 M\le nR+o(n)`$ and $`m/n\to\lambda`$. The infimum forward rate allows sublinear overhead. All logarithms use bits. Put $`D(t)=1-h_2(t)`$, and $`[x]_+=\max(x,0)`$.

- For equal $`d_1=d_2=d\ge1`$, including deterministic $`2^d`$-ary reports, the full-mask forward rate $`2d/3`$ is attainable exactly when $`m=n-o(n)`$.
- For equal $`d\ge2`$ and $`1/2\le\lambda\le1`$, the exact forward rate is $`d r`$, where $r$ is the unique solution in $`[2/3,3/4]`$ of

```math
\boxed{\lambda D\left(\frac{r-1+\lambda}{2\lambda}\right)=D(r).} \qquad (1)
```

At half inspection $`0.709\lt r\lt0.710`$. This already saves a positive forward rate over a hidden mask.

For two ternary uniform-other reports each separate advance event is free. At $`R=0.7\log_2(3/2)`$, inspecting at most 40 percent asymptotically is insufficient, while 80 percent suffices.

The lower bounds allow adaptive observed values. The upper bounds use just a fixed prefix of mask bits.

## The cost of unseen positions

Use independent uniform symbols in both components and evaluate both decoders on the same observation, message and shared randomness, sampling any required private coins. Let $J$ denote probability both are valid and $F$ probability neither is valid. Overlap is at most validity probability, so the two floors imply $`1+J-F\ge1`$. For a fixed mask of $e$ blanks we have

```math
J_e\le\min(1,M2^{-ce}),\qquad F_e\ge 1-M(2^{-d_1e}+2^{-d_2e}). \qquad (2)
```

Fix all coins and revealed symbols. For each possible message the proposed reports are fixed. Drop the requirement that the message was sent, count independent missing symbols, then sum over messages. The individual version and $`\beta_2\gt0`$ force $`R\ge d_2/2`$.

Pad inspections to $m$ distinct positions by inspecting additional positions without using the results. Repeated reads can use a stored answer. Expose the ordered transcript of inspected positions and their complete observations, even for a mask-only rule. Include all coins in the conditioning. At each new position the fresh mask is fair and its underlying pair independent uniform. Conditional on the transcript, every uninspected position still has this product law, and inspected erased pairs are still independent uniform, also independent of the untouched positions. Indeed a transcript fixes the replies at just the listed indices. Once coins are fixed the choices of indices along that path impose no further conditions.

Let $`l=n-m`$, let $i$ count inspected blanks and $j$ count unseen blanks. Their unconditional laws are independent fair binomials of lengths $m,l$. Write $`J_{ij},F_{ij}`$ for the conditional success and failure probabilities at these counts. For $`j\le k\le l`$, given the transcript, use the first $j$ or $k$ positions of a common uniform permutation of the untouched sites as additional blanks. These are the correct two conditional laws, since the unseen count is independent of the transcript. Both executions have the same bit and the same forward message. Thus

```math
J_{ij}\le F_{ik}
 + M\left(2^{-d_1(i+k)-d_2(i+j)}+2^{-d_2(i+k)-d_1(i+j)}\right). \qquad (3)
```

In fact joint success on the finer mask implies failure of both on the coarser mask or success of some component on the coarser and the other on the finer. For a fixed candidate message expose the coarser observation. The first success costs at most $`2^{-d_h(i+k)}`$. Reveal the additional symbols for the finer observation. The other component on the $`i+j`$ remaining blanks is independent uniform even given the first success, because that success tested only component $h$ on the coarser blanks. Count this second success and sum over directions and messages. This proves (3) even before averaging over transcripts of given $i$. The conditional joint bound of (2) applies with $`e=i+j`$ as well.

Define $`L=\max(1,l)`$. The finite estimate is

```math
\boxed{F\le L\,\mathbb E_{i,j}\min\left(1,2^{1+d_1}M\,2^{-ci-d_1 l-(d_2-d_1)j}\right).} \qquad (4)
```

For $`2j\lt l-1`$ choose $`k=l-j-1`$. The binomial weight at $j$ divided by that at $k$ is $`(j+1)/(l-j)\le 1-1/L`$. The mapping on count pairs is injective. The message terms in (3) sum to at most the exponential inside (4), and we can clip that charge at one because $`J_{ij}\le1`$. For larger $j$ use the conditional raw joint bound, which fits the same clipped charge since $`2j\ge l-1`$. On averaging, the reflected failures cost at most $`(1-1/L)F`$. Now $`F\le J`$ gives (4), including when the reflection range is empty.

At any feasible $`R\lt d_1`$, this implies

```math
\begin{aligned}
D(R/d_1)&\ge T_\lambda(R),\\[0pt]
T_\lambda(R)&=\min_{0\le u,v\le1}
\left\{\lambda D(u)+(1-\lambda)D(v)
+\left[c\lambda u+(1-\lambda)(d_1+(d_2-d_1)v)-R\right]_+\right\}.
\end{aligned} \qquad (5)
```

For the failure lower bound use (2) at $`\lceil nt\rceil`$ with $`R/d_1\lt t\lt1`$. Conditional failure tends to one. The fair probability of a type $`t'`$ in $N$ trials lies between $`2^{-ND(t')}/(N+1)`$ and $`2^{-ND(t')}`$. Apply these bounds also to (4) with $`u=i/m,v=j/l`$, ignoring empty groups. There are polynomially many terms, and the displayed objective varies uniformly continuously with the parameters. Send $t$ down to $`R/d_1`$. At $`\lambda=0`$ this recovers the [hidden bound](i20-value-boundary.md#a-necessary-hidden-rate) because the positive part is then active throughout. At $`\lambda=1`$ the exponent is the informed joint success exponent.

## A bit computed on fixed positions

For $`d_2/2\lt R\lt c/2`$ and $`\lambda\gt0`$, put

```math
u_*=\frac{R/c-(1-\lambda)/2}{\lambda},\qquad
Q_b(R)=\min_{0\le t\le1}\{D(t)+[R-bt]_+\}.
```

A sufficient condition is

```math
0\lt u_*\lt1/2,\qquad \lambda D(u_*)\lt Q_{d_2}(R). \qquad (6)
```

Inspect the first $m$ mask bits. Send the indicator of $`i\le nR/c-l/2-n^{2/3}`$. Its probability is $`p=2^{-n\lambda D(u_*)+o(n)}`$ by binomial types. Conditional on this trigger the untouched count still has mean $`l/2`$ and variance $`l/4`$. Hence $`i+j\le nR/c`$ except with conditional probability $`O(n^{-1/3})`$.

On the trigger serve both reports. Otherwise serve a designated primary alone. Use independent shared [exponential races](i20-value-boundary.md#successes-optimized-separately-with-the-mask-hidden) with $`M=\lceil n^2 2^{nR}\rceil`$ labels. For a report of cost $b$ or the pair of cost $`b=c`$, Alice samples the target by minimizing exponential clocks divided by target probabilities over words and labels. Bob uses the selected label and divides by the proposal uniform on valid reports at reveals and on all reports at blanks. The likelihood ratio on the target support at $e$ blanks is $`2^{be}`$. The race bound gives disagreement with Alice's ideal sample at most $`2^{be}/(M+2^{be})`$, uniformly in the input. On the trigger the conditional pair disagreement therefore has a common upper bound $`z=o(1)`$. Primary disagreement off the trigger contributes at most its unconditional single-race bound $`a=2^{-nQ_{d_2}(R)+o(n)}=o(p)`$ by binomial averaging and (6).

The primary overlap is at least $`1-a-pz`$ and the other at least $`p(1-z)`$. These guarantees couple actual outputs to target samples on each branch, using fresh randomness independent of the trigger. Their sum is strictly above one. Mix the two choices of primary using a shared coin. As the endpoints approach one and zero, the two desired floors can be strictly exceeded by splitting the excess equally. Overlap is concave in the simulated row. At each finite length there are finitely many deterministic strategy pairs, so rounding their probabilities to sufficiently fine dyadics preserves strict slack. Thus a finite uniform shared seed suffices even for the literal inequalities.

## Sharp consequences for equal costs

Write $`R=dr`$. For $`d\ge1/2`$, (2) and the failure lower bound force $`r\ge2/3`$. Indeed at $`r=2/3`$ the joint exponent

```math
\min_t \{ D(t)+d[2t-r]_+\}
```

has unique minimizer $`1/3`$ by strict convexity and $`D'(1/3)=-1`$. It equals $`D(2/3)`$ and cannot decrease as $r$ decreases, whereas the failure exponent bound $`D(r)`$ strictly decreases down to $`r=1/2`$.

At equal costs (5) minimizes $`\lambda D(u)+d[2\lambda u+1-\lambda-r]_+`$. Set $`t=\lambda u+(1-\lambda)/2`$. Convexity gives $`\lambda D(u)\ge D(t)`$. For $`\lambda\lt1`$ equality requires $`t=1/2`$, incompatible with the unique minimizing $`t=1/3`$ at $`r=2/3`$. Compactness makes the gap strict. Continuity excludes even rates slightly higher. Applying this to any subsequential limit below one proves the inspection necessity.

For $`d\ge1`$, $`Q_d(2d/3)=D(2/3)`$. To see this, for $`r\ge1/2`$ the minimizer in $`Q_d(dr)`$ is $`\min(r,2^d/(1+2^d))`$ by differentiation. With $`\lambda=1`$, (6) holds strictly just above $`2d/3`$. Use a sequence of rates decreasing to that endpoint, switching only beyond each rate's length cutoff for the literal guarantees. This attains the endpoint with sublinear overhead even if $`l=o(n)`$ grows.

Now let $`d\ge2`$ and $`\lambda\ge1/2`$. For $`2/3\le r\le3/4`$, $`u_*=(r-1+\lambda)/(2\lambda)`$ lies between $`1/6`$ and $`3/8`$. This is above $`1/(1+2^{2d})`$, so the minimum in (5) is at the corner $`u_*`$ by differentiation. Also $`Q_d(dr)=D(r)`$ since $`r\le3/4\lt2^d/(1+2^d)`$. Thus (5) and (6) match up to strictness. The left side of (1) decreases strictly in $r$ and the right increases strictly. At $`2/3`$ the left is at least the right, as already proved. At $`3/4`$ we have $`u_*\ge1/4`$, so the left is strictly below $`D(3/4)`$ by symmetry and either $`\lambda\lt1`$ or $`u_*\gt1/4`$. This proves (1) by the same limiting construction. In contrast, with a hidden mask (5) at $`r=3/4`$ would require $`D(3/4)\ge d/4`$, false already for $`d=2`$.

## Free separate events

Take independent ternary components, each target uniform on the two other letters, with $`d=\log_2(3/2)`$. For a specified singleton return yes exactly on a reveal of a different symbol. Complements and constants give all events for one site. Randomizing over level sets then [lifting one coordinate at a time](i20-value-conversion.md#which-questions-cost-nothing) gives any advance word event on either alternative at zero communication using the full observation. This statement has no requirement to return one word for all subsequent tests.

The informed endpoint $`2d/3`$ from [the boundary calculation](i20-value-boundary.md#controls) still requires $`m=n-o(n)`$ by (5). The sufficient condition at that endpoint used $`d\ge1`$, so it leaves one-bit attainability open here. Instead take $`r=7/10`$. Dropping the positive-part clipping in the objective of (5) gives the lower bound $`\lambda\log_2(18/13)+(1-\lambda)d-R`$, by minimizing $`D(u)+2du`$. It decreases with $`\lambda`$. At $`\lambda=2/5`$ this bound is

```math
(2/5)\log_2(18/13)-d/10\gt D(7/10).
```

At $`\lambda=4/5`$, $`u_*=5/16`$ and

```math
(4/5)D(5/16)\lt (7/10)d-\log_2(5/4)\le Q_d(R).
```

The final inequality follows by dropping the positive-part clipping in $`Q_d`$. Thus (6) applies. Larger budgets can ignore extra positions.

## Scope and checks

[Asnani, Permuter and Weissman, Probing Capacity, v1, Theorem 1](https://arxiv.org/pdf/1010.1309v1#page=3) treat cost-constrained state acquisition at a channel encoder for reliable transmission with state known at the decoder. Here the observer inspects positions under a hard cap before a single reverse bit, and the forward task imposes two literal marginal TV bounds. The reflected comparison holds because unseen coordinates can change without altering the feedback. No claim of priority or independent verification.

[Python](i20-value-inspect.py) counts 1,850 conditional comparisons in (3) at lengths four and five. The second inspection depends on the first mask and both revealed components. It verifies the product count law, reflected inequality before using the floors, the bracket at half inspection and the two ternary logarithmic comparisons by exact arithmetic. For the ternary example at length 30,000 it checks positive surplus with 24,000 inspections, trigger cutoff 7,422 and 12,314 forward bits. This finite check uses a margin just above the square root of the unseen length, a single-bin lower bound on trigger probability and Chebyshev for conditional misses. It checks the sufficient probability inequalities without generating the full code.

[Lean](i20-value-inspect.lean) proves the weighted clipped sum step of (4) for a partial injection satisfying the weight ratio, with $`\delta=1/L`$ here. The theorem uses only `propext`, `Classical.choice` and `Quot.sound`. The transcript conditioning, counting, type limits and construction are handwritten. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-inspect.py
file="$PWD/metrics/information-dec20/i20-value-inspect.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The exact general tradeoff outside the matching range remains open. A different question is whether the need to inspect nearly every position survives an expected inspection budget, where rare paths can use far more inspections than typical ones.
