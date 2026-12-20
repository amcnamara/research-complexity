# Remaining sign question and an adverse family for the deletion test

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Soft penalties](i20-depend-sign-penalty.md) at `d66e569c4`, [unbalanced mixtures](i20-depend-sign-amplitude.md) at `0594d83bf` and earlier channels at [bounded error](i20-depend-bounded.md) `874ef6ec9` and [scale](i20-depend-scale.md) `67cb0bd8e`. Author calculation with partial checks. Independent review and priority open. Class obligations unchanged.

## Scope at handback

**Open.** On $r$ binary triples let $P$ be positive, with a fixed floor $`s\gt 0`$ on every entry of every full triple conditional and fixed absolute alternating log contrast $`d\gt 0`$ there as a lower bound. Leave the tested triple and independently a fixed positive density of other triples free. The mean probability $`\eta`$ of disagreement of the full contrast sign on two independent target completions tends to zero. Does fixed overlap $`1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$ force $`\log K=\Omega(r)`$ for mixtures $Q$ of $K$ visible unary and pairwise laws? The label is the only hidden variable, with all parameter strengths, graphs and probabilities free. The [original definitions](i20-depend-sign.md#sign-without-the-whole-conditional-row) include limits and the reduction from pinning bits.

The unrestricted [section bound](i20-depend-sign.md#a-lower-bound-for-arbitrary-mixtures) gives $`\log K=\Omega(\min(r,\log(1/\eta)))`$. Separate [target-only conditions](i20-depend-sign-anchor.md#cost-and-necessary-cancellation) imply exponential count against all these proposals. They can fail under the stated premises. Below even the **deleted contrast test** used to handle unrelated real constraints can fail on almost every actual completion, in a family with sublinear divergence to a single product. This obstructs the local premises. An average over actual letters below repairs the deletion argument for this family. The general implication remains undecided.

## Change the raw channel

Let $`a=5/4`$, $`b=2`$, $`A=\log a`$, $`B=\log b`$. At each site one of the four odd words is marked. The four even weights are $a$, the marked odd weight is $b$ and the other odd weights are one. The sum is ten and each parity has mass one half. With a list of mark strings indexed by $j$ write $m$ for the number of even triples in word $x$, $`k_j`$ for the number of matches with mark string $j$, and $`F_j=mA+k_j B`$ for its log weight. Under the corresponding normalized product the mean is $`\nu r`$ with $`\nu=A/2+B/5\gt A`$ since $`2^2\gt (5/4)^5`$.

Set $`H=r^{2/3}`$, $`u=\nu r+2H`$ and

```math
M=\left\lfloor \exp((\nu-A)r-3H)\right\rfloor .
```

For large $r$ this grows exponentially. Draw $M$ independent mark strings, each uniform on all sequences of odd letters. Draw a uniform sending index and a word under that product. Say the pair succeeds if its score lies within $H$ of $`\nu r`$ and **every** other score is below $`\nu r-2H`$. The sender miss probability is at most $`r B^2/H^2`$ by independence and Chebyshev. For any fixed word and an independent competing index the mean weight is $`a^r`$, since $`(b+3)/4=a`$. Markov and the union bound give total competitor error at most $`e^{-H}`$. Fix a list whose failure probability is at most

```math
\epsilon_r=r B^2/H^2+e^{-H}=o(1).
```

Use target weights

```math
w(x)=\exp\left(m A+B\min\left(\max_j k_j,\left\lfloor\frac{u-m A}{B}\right\rfloor\right)\right),\qquad P(x)=w(x)/\sum_y w(y).
```

At a successful pair the sender is unique and remains highest on the whole one-triple neighborhood. The cap is inactive there, since the score changes by at most $B$ in a single replacement and the sender has slack at least $H$. Hence the conditional rows on every successful word have exactly the indicated raw form. Always $`w\le\sum_j e^{F_j}`$. At a success $w$ equals the sender term alone. Summing gives

```math
(1-\epsilon_r) M\,10^r\le\sum_{x\ {\rm successful}} w(x)\le\sum_x w(x)\le M\,10^r.
```

In particular failure has target probability at most $`2\epsilon_r`$ for large $r$. Also $`w\le e^u`$, so for the uniform law $U$,

```math
\max_x P(x)/U(x)\le 4 e^{5H}.
```

Thus both the log reverse moment and the divergence to uniform are $`o(r)`$.

## Every row and every tie

On an arbitrary fixed exterior the maximum match count for an even completion can increase by at most one and cannot decrease on replacing it with any odd completion. The same statement holds for the integer cap since $`0\lt A\lt B`$. Their minimum therefore changes by zero or one. After removal of a common factor the four even entries are $a$ and each odd entry is one or two. All conditional probabilities are at least $`1/13`$. With $j$ enhanced odd entries the full even-to-odd product ratio is

```math
(5/4)^4\,2^{-j}\quad (0\le j\le4).
```

The smallest absolute log contrast is $`\log(625/512)\gt 0`$. The full contrast is positive on **all** successful rows because $`j=1`$. Simultaneous sign failure thus has probability at most $`2\epsilon_r`$, and the mean disagreement at any pin density is at most $`4\epsilon_r`$ by the two target marginals.

## Typical deleted contrasts go the other way

Write $`V_i`$ for the product of the bit marginals of the target row given pins outside a uniform set of $n$ free triples. At a uniform free test $i$ this product tends in probability to uniform for every $`n\ge\alpha r`$ with fixed $`\alpha\gt 0`$, uniformly over those sizes. Indeed the target divergence to uniform bounds the sum of expected divergences to uniform of the $n$ pinned marginals by conditioning and product subadditivity. Divide by $n$ and apply Pinsker. Thus every bit log probability approaches $`-\log2`$ in probability.

On a successful row, deleting the enhanced odd word and its even complement leaves product ratio $`125/64`$. But **each of the three other pair deletions** leaves

```math
(5/4)^3/2=125/128\lt 1.
```

The subtraction of $`\log V_i`$ in the [real phase test](i20-depend-sign-real.md#result) changes the corresponding alternating sums by $`o(1)`$ in probability. Therefore the test requiring a positive margin for **every** complementary pair fails with probability tending to one on every fixed positive linear scale. The full coarse row also tends to uniform, giving the opposing nuisance contribution in the [anchor identity](i20-depend-sign-anchor.md#what-survives).

This family cannot supply the requested negative test against a uniform proposal. Its overlap with that law tends to zero by the unrestricted section bound with one component. The list of senders in the definition of the target is exponentially long. Its existence does not show how to approximate the target by a short visible mixture.

## An average that repairs this example

In fact the real phase argument at the two starting revisions admits the following weaker hypothesis. For a uniform set $S$ of $n$ free triples let $`p_i`$ denote the full conditional row, $`\pi(t)=(-1)^{|t|}`$ and $`\sigma_i`$ the full sign. Instead of asking for every deletion, require, with probability tending to one over the actual word and mask,

```math
\frac1n\sum_{i\in S}\sigma_i\sum_{t\notin\{X_i,\overline{X_i}\}}\pi(t)\log\frac{p_i(t)}{V_i(t)}\ge d_*\gt 0. \qquad (1)
```

Use the same uniformity over linear scales and assume the mean distance of the coarse products from uniform tends to zero in probability, or use the weighted version below without that last assumption. This suffices for the polynomial lower bounds for real affine laws and quadratic penalties in the starting revisions. The stronger exponential bound under the original cost condition on the real labels also carries over.

Indeed use the [height test](i20-depend-sign-real.md#recover-the-deleted-contrast). Choose the pinned section with vanishing conditional probability of failure of (1) by shared domination, as with the original deletion error. Replace true signs by their predictions. The mean fraction of erroneous predictions vanishes under the target, and all summands are bounded by the floor. Thus (1) with the predictions and half its margin holds except at target probability $`o(1)`$.

For each contributing label and word put $`v=X_i`$. In the notation of the height test the derivative is evaluated at

```math
h_v=\log(P(X)c_j/q_j(X)).
```

This is independent of $i$, but the source weight $`q_j(X)/V_i(v)`$ is not. To retain the same operator, use the **weighted** version of (1), inserting $`1/V_i(X_i)`$ before the signed sum at each site. In general it is this weighted hypothesis that is sufficient. For the unweighted display we additionally assume the mean discrepancy of $`V_i`$ from uniform tends to zero in target probability. This gives the weighted version by boundedness, with the margin multiplied by four for all sufficiently small discrepancies.

Apply the Taylor estimate at each source and now average over $i$ **before** bounding the linear term. The weighted hypothesis supplies a fixed positive margin times $`q_j(X)\phi'(h_v)`$ on good words. The total quadratic error remains $`O_s(1/H')`$ where $`H'`$ is the fixed smoothing length of that proof. On the exceptional words the linear term is negligible. Indeed its derivative vanishes unless $`q_j(X)\lt e^{H'}P(X)c_j`$, and the costs of positive terms sum to a fixed bound at the word. In the polynomial applications the sole term is the whole retained proposal with cost one. The original shared root estimate supplies positive derivative mass on the remaining words. The upper bound from phases is unchanged. This proves the extension with the specified weighting.

For the new channel, a successful word deletes the enhanced pair on a fraction tending to $`13/40`$ of the tested sites. More precisely this holds in probability under $P$ and the mask. Under any sender the chance at a site is $`(a+b)/10=13/40`$, independently across positions. Chebyshev applies on every fixed mask. At successes the target weights agree with the unique sender, so transferring the exceptional probability costs at most $`1/(1-\epsilon_r)`$ plus the unsuccessful mass. The coarse products tend to uniform on average as shown above. Hence the display tends in probability to

```math
\log(125/128)+(13/40)\log 2\gt 0.
```

Indeed $`(128/125)^4\lt 2`$ and $`13/40\gt 1/4`$. Thus this example falls within the repaired test despite violating the original requirement almost everywhere.

## A growing family that also defeats the average

There is a stronger adverse case for (1). Index four complementary pairs by their even member. Use even weights $`a2^{f_i}`$ and opposite odd weights $`2^{g_i}`$ with

```math
a=17/10,\qquad f=(0,0,2,2),\qquad g^+=(0,2,2,3),\qquad g^-=(2,2,0,3).
```

Both parity totals are 17. Both full contrasts in base two are $`4\log_2 a-3\gt 0`$. When deleting the pair containing a letter sampled from this raw row, the mean remaining contrast in base two is

```math
D(g)=3\log_2 a-3-\frac{1}{34}\sum_i(a2^{f_i}+2^{g_i})(f_i-g_i).
```

The last term including its minus sign is $`262/340`$ or $`220/340`$, respectively. Thus $`D(g^+)\gt 0\gt D(g^-)`$, as follows also from $`3/4\lt \log_2 a\lt 7/9`$ by integer powers. Mix the two choices with probability $`-D(g^-)/(D(g^+)-D(g^-))`$ on the first. At each site of each sender draw this choice independently, followed by a uniform simultaneous permutation of the four pairs.

Use the same list argument with the following explicit substitutions. Now $`A=\log a`$, $`B=\log 2`$, $m$ counts even letters and $`k_j`$ is the sum of the selected integer exponents in sender $j$. The normalized sending product has denominator $`34^r`$. Its mean log score per site $`\nu`$ is the same for all senders since the two templates have identical multisets of weights, and exceeds $`\log(34/8)`$ by the strictly positive divergence of one row to uniform. The independent competitor mean weight at every word is $`(34/8)^r`$. Use

```math
M=\left\lfloor\exp((\nu-\log(34/8))r-3H)\right\rfloor
```

and the same cap and thresholds. Scores per site are between zero and $`3B`$, so the same bounds use $`9rB^2/H^2`$ for the sender miss. In addition require the empirical mean of the raw deleted contrasts at the actual letters over the whole word to have magnitude at most $`r^{-1/4}`$. Under the random list and uniform sender these are independent bounded variables of mean zero by the chosen mixture. Thus this extra failure costs $`O(r^{-1/2})`$ by Chebyshev. Fix the list with the combined vanishing error. The same mass argument gives vanishing simultaneous sign failure and maximum ratio at most $`4 e^{5H}`$ to uniform.

At an arbitrary exterior the integer maxima of exponents over the senders vary by at most three over the eight letters. The integer caps vary by at most one. Taking the minimum preserves the range bound of three. Hence the row floor is at least $`1/(64a)`$, and **even at ties** the base-two contrast belongs to $`4\log_2 a+\mathbb Z`$, whose distance from zero is positive. The target hypotheses hold.

The mean actual deleted contrast on a uniform linear subset tends to zero in probability by sampling without replacement on each successful word. The coarse bit products again approach uniform on average. Both (1) and its weighted left side therefore tend to zero, even though all signs are positive on successful words. This defeats the empirical linear test without choosing templates in advance on known blocks. It does not rule out conditioning on additional information to design a different test. The single-component overlap obstruction still applies.

## Which premises are still missing

| Evidence | Established consequence at fixed shared mass | Limitation |
| --- | --- | --- |
| [Mixed log odds and exterior weights](i20-depend-sign.md) | Linear information to estimate these particular tables with the specified observations | The mixture label need not reveal these values. |
| [Normalized interaction rank](i20-depend-sign-rank.md) and [probabilities on the shared part](i20-depend-sign-floor.md) | Strong rows must concentrate in few directions. For every fixed component floor, almost every label-site pair must violate it with probability at least a constant on its shared part if the count is subexponential. | Very sharp constraints can do both. |
| [Grouped counts](i20-depend-sign-groups.md), [translated cells](i20-depend-sign-slices.md) and [estimated fields](i20-depend-sign-fields.md) | Exponential count for the respective fixed-type, fixed common dimension or controlled diagonal hypotheses | A component can have unrelated large negative diagonal terms and no repeated types. |
| [One designated bit](i20-depend-sign-bit.md), [variable choices](i20-depend-sign-choice.md) and [erasure](i20-depend-sign-erase.md) | Exponential for a common controlled bit, also for varying choices with bounded guessing cost or bounded pattern gain as specified there | Label-dependent choices can carry substantial information after erasure. Some components need not have a controlled bit. |
| [Walsh test](i20-depend-sign-walsh.md), [real phase test](i20-depend-sign-real.md), [unbalanced mixtures](i20-depend-sign-amplitude.md) and [penalties](i20-depend-sign-penalty.md) | Spectral entropy obstruction for general laws, exponential count for the stated balanced classes, quadratic cost for arbitrary overlap of uniform binary affine laws | Real phase tests use the deleted condition. The second family violates even the empirical form. The rank approximation of a general sum pays for the square root of the label count. |

One concrete reopening test is to permit any channel obeying the original sign and floor conditions, starting with the second family where the weighted empirical margin vanishes, against mixtures of unrelated uniform **real affine** slices. Allow all real equations and no bound on overlap multiplicity. Determine whether fixed overlap with $`\log K=o(r)`$ is possible for some sequence of such targets. A positive example would settle the negative direction for visible pairwise limits. For a lower bound the [exact histogram obstruction](i20-depend-sign-real.md#why-the-omitted-term-matters) explains a separate difficulty with generalizing pair tests. The finite translation argument avoids that cancellation, but for unrelated real constraints it currently encodes a separate dictionary per label. A sufficient bridge would be a common estimate of the translated ratios with vanishing error in probability from a message of entropy $`o(n)`$ before a uniform reveal order of $n$ final triples, for the fixed box in the [weighted proof](i20-depend-sign-groups.md#transferring-the-contrast). That would cover this real affine test without requiring any deleted contrast. It would still leave nonlinear interactions beyond affine constraints.

## Verification status

Independent checks exist for [the grouped translation argument](i20-check-groups.md) at `61f97b33f` and [the anchor argument](i20-check-anchor.md) at `163a27ced`. The latter also gives a simpler product comparison for the cyclic example. Neither addresses the unrestricted implication. No novelty finding is claimed.

[Lean](i20-depend-sign-boundary.lean) checks the integer minimum, ratio comparisons and survival arithmetic with standard axioms under Lean 4.19.0 at trust zero. [Exact tests](i20-depend-sign-boundary.py) check 7,200 count and cap combinations and all 16 deletions of successful templates in the first family, and both exact coefficients and signs for the cancelling templates in the second. The list existence argument and asymptotic estimates are handwritten. For the other 14 sign records all Python checks and Lean files were replayed together after `d66e569c4`, with 48 printed axiom reports and no placeholders. These files verify parts of the proofs specified in each note.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-boundary.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-boundary.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
