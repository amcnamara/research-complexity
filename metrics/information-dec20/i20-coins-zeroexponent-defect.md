# Exact marginals leave a single decoder dependence test

**COINS · i20-coins-zeroexponent · 20 December 2026.** Partial reduction at a fixed iid prior with one message and separate wire and seed budgets. We can impose **both exact product margins** and an exact encoder information pattern on the tilted auxiliary law. The zero-exponent and vanishing-TV criteria then differ only in how well a report depending on hidden input information must be replaceable by a decoder using the available data. This does not yet settle equality of the regions.

## A common domain

Take finite channels $A,B$ and a fixed prior $`\pi`$. Alice sees the input word, Bob alone sees the conditionally independent observations, the seed is uniform and independent, and both parties have private randomness. Alice sends a single fixed-length message. Bob produces a reusable report before any question. Error is TV on the iid input-report pair, with observations and coins averaged out. Rates $`R,S`$ in bits for the message and seed are limsup upper bounds.

Use $`X,Y,Z`$ for entire words of length $n$. For every sufficiently large $n$ use a finite joint law $q$ with auxiliary $U$ satisfying

```math
q_{XUY}=\pi^{\otimes n}q_{U\mid X}A^{\otimes n},\qquad q_{XZ}=(\pi B)^{\otimes n}. \qquad (1)
```

Use the same two expected budgets throughout,

```math
a=I(X;U\mid Y)\le nR+o(n),\qquad a+c=I(X;U\mid Y)+I(Z;U\mid X)\le n(R+S)+o(n). \qquad (2)
```

The conditional law of $Z$ in $q$ may depend on $X$. Write $`p=q_{XUY}q_{Z\mid UY}`$ for the law obtained by using a legal decoder. Define

```math
d(q)=I_q(X;Z\mid U,Y)=D(q\Vert p),\qquad v(q)=\mathrm{TV}(q,p).
```

**Equivalences.** Within this common domain, with the witnesses chosen separately in each statement,

1. The optimal overlap exponent is zero if and only if one can have $`d(q)=o(n)`$.
2. The rates achieve vanishing error if and only if one can have $`v(q)=o(1)`$. Equivalently one may ask only for $`\mathrm{TV}(p_{XZ},q_{XZ})=o(1)`$ **and** $`I_p(Z;U\mid X)\le c+o(n)`$ in the sufficient direction. In necessity the stronger condition on the full law ensures these two bounds.

The second statement does not charge a coupling to an observation in the operational problem. Its auxiliary full-law comparison follows by choosing the law suitably. Even $`d(q)=o(1)`$ is sufficient there by Pinsker. Conversely $`v(q)=o(1)`$ implies $`d(q)=o(n)`$ by conditional entropy continuity for the finite-alphabet report word. The missing direction concerns replacing **sequences of witnesses**, allowing redesign of the auxiliary.

## Exactification at zero exponent

Start with the [tilted characterization (8)](i20-coins-tiltexponent.md#comparisons-and-the-zero-exponent-boundary) at `046d6e073`. The limit in its (2) gives such laws at all sufficiently large lengths. Denote the old variables by $`X_0,Y_0,U,Z_0`$. Keep $U$ throughout. The decoder defect is $`o(n)`$, the budgets hold, and

```math
D(q_{X_0 Z_0}\Vert(\pi B)^{\otimes n})=o(n),\qquad \mathbb E D(q_{Y_0\mid X_0,U}\Vert A_{X_0}^{\otimes n})=o(n).
```

For the second estimate use the observation divergence and $`I(Y_0;U\mid X_0)`$ in the first tilted cost.

Couple $`(X_0,Z_0)`$ to $`(X,Z)`$ with exactly the iid target, by sequential maximal couplings of pair letters. The expected number of edits is $`o(n)`$ by the chain rule, Pinsker and Cauchy–Schwarz, as in [observation restoration](i20-coins-endpoint-overlap.md#restore-the-observations). Perform this coupling independently of $`U,Y_0`$ conditional on the original pair. Every changed word has conditional entropy $`o(n)`$ given the old one and vice versa, by describing the edit mask and replacement letters. Thus the same is true of all fixed tuples of these words, with or without $U$. Replacing old by new words changes all information terms in (2) and the decoder defect by $`o(n)`$.

It is important to restore the observation **after** the pair. Even if $`A_X^{\otimes n}`$ forbids some of the old observations, we still have

```math
\mathbb E D(q_{Y_0\mid X_0,X,U}\Vert A_{X_0}^{\otimes n}) =\mathbb E D(q_{Y_0\mid X_0,U}\Vert A_{X_0}^{\otimes n})+I(Y_0;X\mid X_0,U) \le o(n)+H(X\mid X_0)=o(n).
```

Restore an observation $W$ with the old product rows conditional on $`X_0,X,U`$ by the same sequential coupling. This costs $`o(n)`$ expected edits. Keep $W$ on positions where the input was unchanged and draw fresh observations from the new row independently on changed positions. The resulting $Y$ has the exact new product law even given $`X_0,X,U`$. It differs from $`Y_0`$ on $`o(n)`$ expected positions. All the information costs again change by $`o(n)`$. This proves necessity in statement 1. The converse follows by direct substitution in the tilted characterization.

## Vanishing TV, necessity

Take any operational code and let $U$ consist of its seed and message. The legal law with report $`Z_0`$ satisfies the two information budgets by independence of the seed, the input-only encoder and the entropy of the message. Given $X$, maximally couple the report to an exact target $Z$ using the coupling kernel on $`X,Z_0`$. The new joint law $q$ satisfies (1) and is within the original mean error of the old full law. Its second conditional information changes by $`o(n)`$ by entropy continuity with $`|\mathcal Z|^n`$ possible reports. Replacing its decoder by $`q_{Z\mid UY}`$ also gives a law within the original error of the old law by marginalization to $`U,Y,Z`$ and using the same input posterior given $`U,Y`$. Hence $`v(q)`$ is at most twice the original error.

## Vanishing TV, sufficiency

Use the legal laws $p$ on each length $n$. Assume only that they give mean error $`\eta_n\to0`$ and obey (2) up to $`o(n)`$. In particular this holds when $`v(q)\to0`$. Repetition must be slow enough to preserve TV yet fast enough to concentrate both costs.

For an intended length $N$ take $`m=m_N\to\infty`$ sufficiently slowly, $`n=\lfloor N/m\rfloor`$, so that $`m\eta_n\to0`$ and $`m=o(N)`$. For example use successive integer values of $m$ once $`N\ge m^2`$ and every length starting at $`\lfloor N/m\rfloor`$ has error at most $`m^{-2}`$. Repeat the legal law independently $m$ times. Send the fewer than $m$ remaining letters directly at sublinear expense. The repeated report has mean TV at most $`m\eta_n`$.

On each copy use the two information densities

```math
L_1=\log_2\frac{p(U\mid X)}{p(U\mid Y)},\qquad L_2=\log_2\frac{p(Z\mid X,U)}{p(Z\mid X)}.
```

The second moments are $`O(n^2)`$ independently of the auxiliary size. Rewrite the first ratio as $`p(X\mid U,Y)/p(X\mid Y)`$. For a word of alphabet size $`D^n`$ given arbitrary data, its self-information exceeds $`n\log_2 D+t`$ with probability at most $`2^{-t}`$ by summation. Apply this to input and report words. Consequently, by Chebyshev with slack $`nm^{3/4}`$, both sums are at most their means plus $`o(N)`$ with probability tending to one.

In the repeated second ratio replace the denominator by the actual target law. This adds at most $`\sqrt N`$ bits except on a set of probability at most $`m\eta_n/(1-2^{-\sqrt N})`$. Indeed wherever the old probability exceeds $`2^{\sqrt N}`$ times the target, at least this fraction $`1-2^{-\sqrt N}`$ of it is excess. This includes zero target cells.

Round the two thresholds up to integers $`d_1,d_2`$, so $`d_1\le NR+o(N)`$ and $`d_1+d_2\le N(R+S)+o(N)`$. At seed length $`s=\lfloor NS\rfloor`$, pay $`a_0=[d_2-s]_+`$ message bits for the remaining randomness and $`d_1`$ for the label. These are precisely [the finite tests (2)](i20-coins-conversion.md#a-finite-test-charging-both-resources) with allocation $`a_0`$, using the true auxiliary posterior as proposal. Retained **mean** overlap tends to one since the two tests pass jointly and the full mean error vanishes. Apply [the finite table construction](i20-coins-conversion.md#sufficiency) at `e42652db9` with $`g=\lceil\log_2(N+1)\rceil`$. Its expected overlap estimate holds on each input with its own retained overlap, before minimizing. Average under the input prior and fix one library. The extra communication is logarithmic and there is no added seed. This proves statement 2.

The all-length hypothesis matters for this argument. At a sparse subsequence of lengths the repeated errors need not remain small when filling an arbitrary gap.

## What sparse input disclosure repairs

With $q$ as in statement 1 let $`\Delta=d(q)`$. Choose an independent uniform permutation of sites. Reveal in the auxiliary the positions and values of a random initial segment of length uniform in $`\{0,\ldots,m-1\}`$ for $`1\le m\le n`$. Denote the enlarged auxiliary by $`U'`$. The positions are independent of all records. The first information in (2) increases by at most $`m\log_2|\mathcal X|`$ and the conditional report information before changing the decoder stays the same. Replacing the decoder by the true conditional law given $`U',Y`$ produces expected single-site pair laws whose average TV distance to $`\pi B`$ is at most

```math
\sqrt{\Delta/m} . \qquad (3)
```

Indeed the input chain expansion of $`I(X;Z\mid U,Y)`$ over the random order bounds the summed conditional informations for the first $m$ positions. Thus at the random next position the expected information about its input given $`U',Y`$ in the whole report is at most $`\Delta/m`$. Given the prefix, this position is uniform among the remaining ones, and already disclosed letters incur zero conditional dependence. Averaging over a uniform site therefore gives at most $`\Delta/m`$. Apply Pinsker and Jensen to the joint law with the legal report. The prefix length can be $`o(n)`$ yet much larger than $`\Delta`$. This requires no sitewise positivity. It gives no guarantee on the second information **after** changing the decoder or on the TV over a whole word.

## A failure at the same witness

For fair binary inputs, constant observation and an independent fair binary target, let $`m=\lceil\sqrt n\rceil`$ and take an independent uniform $m$-bit auxiliary. Give the first $m$ reports by input bits plus the corresponding auxiliary bits modulo two, and sample the rest fairly and independently. This law has exact margins, zero first charge and both $`c=d(q)=m`$. Yet $`v(q)=1-2^{-m}`$. Even using just one hidden bit keeps the defect TV at one half. In both cases replacing the decoder by fresh fair reports achieves the target exactly. This is no rate separation.

For the [six-state pair](i20-coins-seed-region.md) the two-site auxiliary already satisfies (1) with zero decoder defect for input blocks of any prior, and achieves the strict two-site gain. Repeating it on independent pairs and directly coding a leftover gives statement 2 at $`R=0.025,S=0`$ for the uniform iid prior. Thus a one-site restriction would invalidate this reduction even for positive limiting overlap. In the [count covariance criterion](i20-coins-regular-covariance.md) at `ccec3283e` the decoder is legal and has valid support. In (1) the target is exact, so the counts already have the right law. Applying (3) does not preserve this property. A general upgrade of normalized information defect to vanishing TV defect, or a lower bound excluding every alternative witness, remains open.

[Python](i20-coins-zeroexponent-defect.py) checks the chain comparison with hidden erasures and exact report margins, and twelve singular support shifts. [Lean](i20-coins-zeroexponent-defect.lean) checks `HiddenLeakage.restore`, `tail` and `pay` with `propext`, `Classical.choice` and `Quot.sound`. Probability and limiting arguments are handwritten and await independent review.

```sh
python3.13 -B metrics/information-dec20/i20-coins-zeroexponent-defect.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-zeroexponent-defect.lean)
```
