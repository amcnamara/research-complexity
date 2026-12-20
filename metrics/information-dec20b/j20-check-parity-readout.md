# Checking one parity beside a noisy total

CHECK · `j20-check-parity-readout` · 20 December 2026 · start `2be0debe5`. Independent check of [TIMING (1)–(6)](j20-timing-parity-readout.md) at `096ee4339`.

**Verdict.** Confirmed. With known independent symmetric readout flips of contrasts $`d_i=1-2q_i`$ and $`A=\prod_i d_i\ge1/R`$, where $`R\le n^c`$, the whole clean count histogram can be recovered to TV $`1/8`$ with probability at least $`2/3`$ using $`O(nR^3)`$ shots and as many calibrated settings. If $`R\to\infty`$, the minimum list length $L$ before calibration has $`\log L=\Theta_c(\log n\log R)`$. The lower bound allows arbitrary shot count and a single random menu drawn independently of the instance.

I knew the [two-imperfect-site review](j20-check-readout-menu.md) `5a71bf198` and the ticket synopsis. That experiment permitted preflips on exchangeable preparations. Here sites within the clean word may be arbitrarily dependent, but shots are independent copies, the readout orientation is fixed, and each chosen parity is observed together with the noisy total of the **same** word. I recorded risks of switching the adversary and random menu, using incompatible hard pairs, and changing the estimator when truncating. I use a centered generating polynomial and a single placement estimate.

## Recovery conditional on every input

[Bravyi et al., Lemma 1 and equations (2), (3), (7)](https://arxiv.org/pdf/2006.14044#page=3) use the full noisy string and bound standard deviation for a bounded diagonal observable by $`A^{-1}/\sqrt M`$ in the symmetric case. For counts, apply the local inverse to the two monomials $`1,z`$. It gives $`[(1-q_i)z^{y_i}-q_i z^{1-y_i}]/d_i`$ on observed bit $`y_i`$. Averaging conditionally on the true bit gives its clean monomial. Conditional independence of the errors suffices to multiply these identities for a fixed clean word.

After extracting $`z^{y_i}`$, the average and half-difference across the two noisy values are exactly the parent's $`\alpha_i,\beta_i`$. Expanding their product gives (2). Thus each term needs only $`T=|Y|`$ for the shift and $`\chi_S(Y)`$ for the sign. Drop out-of-range powers only **after** the shift. Projection onto powers zero through $n$ is linear and contracts coefficient sum norm. This reasoning never multiplies observations from different shots.

The two local coefficient norms are $`1/d_i`$ and $`q_i/d_i`$. Consequently the majorants $`h_S=A^{-1}\prod_{i\in S}q_i`$ have generating polynomial

```math
 \sum_S h_S u^{|S|}=A^{-1}\prod_i(1+u q_i).
```

At one and two the values are at most $`R^{3/2}`$ and $`R^2`$ because $`(1+q_i)^2 d_i\le1`$ and $`(1+2q_i)d_i\le1`$. Sampling by $`h_S/H`$, where $`H=\sum h_S`$, uses no term of zero weight. Divide the shifted signed vector by this **original** probability. Its sum norm is bounded by $H$ for every noisy word. With the list fixed before calibration omit the result on draws larger than the cutoff, spending a dummy query if necessary. The uniform sum-norm bias is at most $`R^2 2^{-k}`$ for cutoff $k$, hence at most $`1/128`$ at the stated cutoff, and zero at $`k=n`$.

For calibrated settings take an independent sample of these corrected vectors as functions of the entire noisy word, indexed by sampled subsets alone. For each fixed noisy word and vector of coordinate signs the sample mean of the signed sum deviates by more than $`1/128`$ with probability at most $`2e^{-L/(2\cdot128^2 H^2)}`$. There are $`2^{2n+1}`$ tests. Choosing $`L=\lceil 2\cdot128^2 H^2(2n+3)\log 2\rceil`$ leaves positive probability that every test passes. Maximizing over signs gives the desired sum norm. A fixed good list therefore works for every preparation. Draw uniformly over its slots with replacement and keep the original scaling, including multiplicities.

In either case, with fresh shots and independent draws, the squared Euclidean error about the biased mean has expectation at most $`H^2/M`$. The expected sum norm relative to the true histogram is thus at most $`1/128+H\sqrt{(n+1)/M}\le1/64`$ for $`M\ge128^2(n+1)R^3`$. Nearest-histogram projection in sum norm costs a factor at most two, canceled by the TV half. Markov gives failure probability at most $`1/8`$. Finding the deterministic good menu can use unrestricted computation.

## A joint transform for every parity

For $l$ sites and subset $S$ consider

```math
 B_S(t)=\mathbb E\left[\chi_S(Y)(1+t)^{l-|Y|}(1-t)^{|Y|}\right].
```

Division by $`(1+t)^l`$ identifies this with the signed count generating function evaluated at $`(1-t)/(1+t)`$. The empty and selected transforms therefore determine the joint distribution of total and sign by half-sums and half-differences. Independent groups multiply transforms using the respective restrictions of $S$.

Given clean signs $`x_i=(-1)^{X_i}`$, the local factor is $`1+d_i x_i t`$ if excluded and $`d_i x_i+t`$ if selected. In the parent's six-site table, compute the empty transform by averaging over pair signs $`(+,+,+),(+,-,-),(-,+,-),(-,-,+)`$ with numerators $`62,125,8,125`$. Multiplying by $`320\cdot9^2\cdot3^2`$ gives

```math
 233280+262080t^2+29120t^4+320t^6.
```

Complementing changes $t$ to $`-t`$ for the empty transform, so the noisy totals agree. The clean weights under the two laws lie in distinct residue classes zero and two modulo four.

For $r$ such blocks let $`U_j,V_j`$ be the two transforms for the chosen restriction to block $j$. Their hidden choices have uniform distribution conditional on parity $b$. Subtracting the two conditional transforms gives

```math
 2^{1-r}\prod_{j=1}^r(U_j-V_j)
```

times the transform of the background. This follows by expanding the product with alternating signs. One missed block kills the difference. A background pair makes the transform zero on a split because it contributes exactly one to the total and a fair sign. A whole pair contributes a signed $`1-t^2`$. A known zero site contributes $`1+t`$. The empty transform is common. Thus either obstruction gives exact equality of joint record laws, without a limit in shot count. Replacing the queried set by its complement multiplies the sign by the known $`(-1)^T`$.

As a finite control, the only six-site subsets with equal transforms are empty, full, the two perfect sites and their complement. Hence with $N$ background sites and $`e\in\{0,1\}`$ additional zeros, the number of distinguishing masks of size $s$ is the coefficient of $`z^s`$ in

```math
 (6z+14z^2+20z^3+14z^4+6z^5)^r(1+z^2)^{N/2}(1+z)^e .
```

This uses that a product of nonzero real polynomials is nonzero. The asymptotic proof only needs the two obstructions.

## Placement and timing of the adversary

Let $`r=\lfloor\log R/(6\log 3)\rfloor\ge1`$ and $`n\ge20r`$. The layout has $`6r+e\le7r`$ marked sites and contrast product $`3^{-6r}\ge1/R`$. For a prescribed mask reduce to its smaller side of size $s$. A random permutation hits each block on this side with probability at most $`(6s/n)^r`$ by choosing one representative per block and sampling without replacement. Condition on the positions of all marked sites. The smaller of the two sides **among background sites** has size at least $`s-7r`$. For no split, each of its sites paired off in turn needs an internal partner. At every successful stage the smaller side still has no more vertices than the other, so each next pairing succeeds with conditional probability at most one half. Odd size is impossible. This gives the joint escape bound

```math
 (6s/n)^r 2^{-\max(s-7r,0)/2}\le(42r/n)^r .
```

Indeed $`v\,2^{-(v-7)/2}`$ decreases on $`v\ge7`$ by differentiation. This implies (5) with room.

Draw the entire layout once independently of the list and all policy coins. For a fixed tape and list, union over its entries. Except on a set of probability at most $`L(42r/n)^r`$, **one fixed layout** makes every permitted record law equal under the two hypotheses. Couple the policy tapes identically and draw identical records after every shared history on this event. Fresh preparations ensure the next-record law depends only on the chosen action and instance. The coupling works through random stopping and even for the entire infinite sequence. Revealing the layout after programming does not change it.

Under hypothesis $b$ the target histogram is supported on $`N/2+2b\pmod4`$. TV success at $`1/8`$ distinguishes the hypotheses by thresholding mass on the first residue at one half. If success were at least $`2/3`$ on **every fixed layout and hypothesis**, averaging over the independent layout would give event probability gap at least $`1/3`$. The coupling bounds that gap by the exceptional probability. This proves (6), without choosing the instance after the list is drawn.

For $`R\to\infty`$ under the polynomial cap, $`r=\Theta(\log R)=O_c(\log n)`$, so the logarithmic lower order follows. All subsets through the cutoff give the matching upper order by counting. Bounded $R$ gives polynomial lists, and any unbounded sequence has a diverging subsequence to which the lower bound applies. The cost counts available settings. It leaves optimal shot cost and minimum calibrated list length open and makes no claim about detector capabilities or estimating calibration.

**Coverage and prior art.** Bravyi's full-string result gives the local inverse, with no restriction to the two simultaneous outputs or timing of the available actions. I found no matching menu theorem in a bounded readout search. Priority remains open. I replayed the parent tests. [Independent Python](j20-check-parity-readout.py) runs with `python3.13 -B metrics/information-dec20b/j20-check-parity-readout.py` and verifies 6,701 exact placement and size checks and 464 conditional inverse and truncation tests. [Lean](j20-check-parity-readout.lean) proves the signed product recursion, cancellation with a blind block and the final probability-gap arithmetic under Lean 4.19.0, repository Mathlib and `--trust=0 -DwarningAsError=true` with standard printed axioms. The transform interpretation, concentration, placement probability and adaptive coupling are hand arguments.
