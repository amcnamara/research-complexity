# What if the alphabet changes with the public tape?

**Hour six · supervisor deduction for [chain](../../../../../OBLIGATIONS.md) · candidate.** The [previous comparison](five_six.md) places the first possible linear loss between five and six first-message values, with a mean bound of $5.01$. I can narrow the interval for the **mean** to

```math
4+\frac{2}{2\sqrt{10}-5}=5.5099407\ldots
\quad\text{through}\quad 5.61 .
```

Use the same finite Boolean task, domain $`P(x,z)\land Q(y,z)`$, optimal fractional rectangle weight $w$ of $P$ and exact one-bit code for the cut before $z$. The other separate code sends a message about $x$ to a decoder seeing $y,z$. That code and the chain must have error at most $1/3$ on each legal input fixed before independent public coins. Only the indicated inputs and messages are available. Charge fixed binary maxima including control. Computation and descriptions are free. On tape $t$ count all distinct messages of the first separate encoder over its supplier alphabet, including control, as $`M_t`$. Write $`\mu=\mathbb E_t M_t`$. This statistic gives no free side channel or variable-length transmission.

* For every fixed bound $`\mu\le m_0\lt4+2/(2\sqrt{10}-5)`$ both chain messages can have length $o(w)$ uniformly. This deduction uses the [resampling](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md), [refinement](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/refinement.md) and [chain proof](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) under review. The constants depend on the gap to the endpoint.
* At $`\mu\le5.61`$ a linear chain cost is possible. This side uses the independently checked large-input family and a new mixture of two erasure tests. It needs no resampling premise.

The second assertion uses up to seven values on one tape. Six still suffice as a worst-case bound by the earlier code. The mean optimum and the polynomial-private-input version of this refinement are open.

## A sharper test of the first reversal

Fix a tape with $M$ labels. In the notation of the resampling argument write $P_0$ for conditional expectation from supplier to observer and $`T=P_0^*P_0`$. Write $f$ for the one-hot message vector and $g$ for the observer's acceptance indicator vector, with one coordinate per label. Let $p$ be acceptance with $f$ and $q$ acceptance with $Tf$ evaluated at the same supplier, keeping the original observer. Use

```math
Z=P_0(I-4T/3)f,\quad A=M^{-1}\sum_j g_j,\quad
a=\mathbb E A,\quad v=\mathbb E[A(1-A)] .
```

The sum of the coordinates of $Z$ is $-1/3$. Center $f$ by its uniform vector and center $g$ pointwise by $A$. The squared norms of these centered vectors, integrated over the input law, are $`1-1/M`$ and $Mv$. On each eigenspace of $T$ the squared multiplier of $`P_0(I-4T/3)`$ is bounded by $1/9$ since $`1-9t(1-4t/3)^2=(1-t)(1-4t)^2`$ for $`0\le t\le1`$. The constant component contributes $-a/3$. Cauchy–Schwarz gives

```math
p-4q/3\le\frac{\sqrt{(M-1)v}-a}{3}
\le L(M),\qquad L(M)=\frac16+\frac{2\sqrt{10}-5}{36}(M-4).
\qquad (1)
```

Here is the role of the integer label count in the last inequality.

* For $M=5$, $A$ is a multiple of $1/5$. On that grid $`A(1-A)\le2A/5+2/25`$. Thus $`4v\le(a+3/5)^2`$ by the nonnegativity of $`(a-1/5)^2`$. This gives $`1/5\lt L(5)`$.
* For $M=6$, the six-step grid permits $`v\le2/9+(2\sqrt{10}/15)(a-1/3)`$. Check each possible count from zero to six, or note that the slope lies between the two adjacent secant slopes at $1/3$. Hence $`5v\le(a+(\sqrt{10}-1)/3)^2`$ with extra square $`(a-1/3)^2`$. The score bound is $`(\sqrt{10}-1)/9=L(6)`$.
* Otherwise $`v\le a(1-a)`$ gives $`(\sqrt M-1)/6`$ by maximizing over $a$. Equivalently use the unit circle with coordinates $`1-2a,2\sqrt{a(1-a)}`$. At $M=4$ this equals $L(4)$. At three and seven it is strictly smaller than the line. The derivative $`1/(12\sqrt M)`$ exceeds the line's slope through three and falls below it from seven onwards. This covers the remaining positive integers.

For a randomized test fix its extra randomness first. Average (1) over tapes independent of the law, using linearity of $L$. Solving $`L(\mu)=2/9`$ gives the claimed boundary. This step gains over applying a square-root bound to the mean.

## Passing the strict gap through the protocol

The following details ensure that a small positive score gap suffices. Fix $m_0$ as above. Choose $`0\lt d\lt10^{-4}`$ so

```math
S=\frac{7(1/3-2d)-1}{6}\gt L(m_0),\qquad
z=1-L(m_0)/S\gt0 .
```

In the following estimates $z$ denotes the slack. Write $`\xi=z/10^6`$. Replace encoders on tapes with more than $`40m_0/d`$ possible messages by a constant message with a default answer. Markov bounds the added error by $d/40$. The new mean cannot increase. The per-probe length is bounded uniformly in the alphabets.

In the tape-weighted vector space of [the earlier comparison](five_six.md#why-the-mean-works), sign tests have norm at most $`r=\sqrt{5.51}`$. The squared norm left by centering the one-hot code on each tape is at most $`1-1/5.51`$ by Jensen. Use the tighter series bound

```math
\frac{t^2(1-t)}{1+t}\le\frac{t(1-t^2)}4
\le\frac1{6\sqrt3}\lt0.097
\qquad(0\le t\le1).
```

The first inequality follows from $`4t\le(1+t)^2`$. The left side sums the squared changes of the scalar powers starting at step one. The event $D$ that all those changes of the supplier vector up to the final step have norm below $0.283$ therefore has probability at least $`1-0.097(1-1/5.51)/0.283^2\gt1/125`$. On $D$ later consecutive scores cannot reverse with both magnitudes at least $`s=1/3-d`$ since $`0.283r\lt2s`$.

Append to the designated forward block the flag for $D$ and estimates of steps zero and one, accurate simultaneously to $d/10$ except with probability at most $`\xi`$. With the fixed truncation the block still costs $`O_{m_0}(\log(n+1))`$ on $n$ public rectangles. Select opposite estimated signs with magnitudes at least $`s-d/10`$ if available. Require that appending this block alone changes the step-one scores by at most $d/10$, except with probability $`\xi`$. The precision choices below ensure this.

Condition on $D$ after the block. The flag is known on both sides. Use a fresh tape in (1) and accept the selected estimated first sign, rejecting on no selection. For an accurate selection the first and resampled signs have opposite margins at least $`1/3-2d`$. Thus its contribution is at least $S$. With selection probability $u$ and bad mass $`b\le250\xi`$ under this conditioning,

```math
S(u-b)-4b/3\le L(m_0),\qquad
u\le1-z+(1+4/(3S))250\xi\lt1-z/2 .
```

Consequently the probability of proceeding on $D$ without selection is at least $z/250$. On good estimates no first reversal is then possible at magnitude $s$. The test can use the extended kernel because the supplier determines the entire added block and both sides see the flag. The protocol continues to use the original coarse forecasts.

### Uniform precision choices

Use the [parent graph and budgets](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md#which-true-tiles-keep-their-scores), with weak threshold $s$. These choices replace its fixed numerical tolerances. In particular none of the following transcript lengths needs a bound depending on the alphabet.

1. Choose $K$ large enough that $`1/((2K+1)0.004^2)\le\xi`$. The final supplier and observer vectors are then within $0.004$ except on mass $`\xi`$. The score and conflict errors are below $0.01$.
2. Use refinement threshold $`\gamma\le\xi(d/(10r))^2`$. By the squared difference bound for the entire move, the coarse and fine step vectors differ in score by at most $d/10$ simultaneously except on mass $`\xi`$. The nested projection bound for the first forward block gives the same error allowance separately for step one.
3. Fix the coarse sparse budgets as in the parent, choosing the supplier budget after the current reverse count is known. For allowed weak and conflicting fractions $c$ and $`K\sqrt\eta\le c\xi`$, the two return counts each fail on mass at most $`\xi`$ by the parent's return argument. Choose fine precision $`K(K+1)\delta\le\xi\eta(d/10)^2/(4r^2)`$ at that move. The endpoint variance lemma and Markov then give, outside mass $`\xi`$, a conditional variance at most $`\eta(d/10)^2/4`$ in every score. A pair of specified scores deviates by more than $d/10$ with probability at most $`\eta/2`$ in union. A return of probability at least $\eta$ therefore contains a good endpoint. Returning signs have coarse margin at least $`1/3-d/20-2d/10\gt s`$ and returning pairs agree on active questions. This works separately for every observer.
4. Keep the same graph deletions, overlapping pair comparisons and sparse lists. The margin exceeds $13/40$ and the conflict tolerance remains below $0.01$. Use enough fresh comparisons to keep total comparison error below $`\xi`$. Coarse tabulation alone still gives both lengths below any positive fraction of $n$ eventually.

There are at most eight exceptional events just charged at $`\xi`$ each. With a fair guess on abstention the distributional advantage is at least $`z/500-8\xi\gt0`$. The [minimax, repetition and cover sampling](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md#uniform-pointwise-conclusion) have only a constant factor depending on $m_0$. This proves the asserted implication from the parent estimates. It gives no rate at the boundary.

## A mixture below six

In the [erased-symbol construction](six_values.md) replace the channel. On each public tape choose one row of the table **once for the whole word**. For each position choose a uniform subset of $k$ residues modulo $M$. Give each symbol an independent label conditional on the subset, with total probability $p$ uniform inside and the rest uniform outside. Use independent draws across positions.

| Probability of row | $M$ | $k$ | $p$ |
|---|---:|---:|---:|
| $139/200$ | $5$ | $1$ | $74/125$ |
| $61/200$ | $7$ | $2$ | $837/1000$ |

Send the sum of labels modulo $M$ in three bits. The receiver subtracts the proposed visible labels and tests membership in the subset at the erased position. With $`a=k/M`$ the difference of labels at any fixed mismatch has distribution

```math
\beta\delta_0+(1-\beta)\mathrm{Unif},\qquad
\beta=\frac{(p-a)^2}{(M-1)a(1-a)} .
```

Indeed the collision probability is $`p^2/k+(1-p)^2/(M-k)`$ and all distinct ordered pairs are equally likely. For $j$ visible mismatches the acceptance is $`a+(p-a)\beta^j`$. Both rows have $`0\lt\beta\lt1`$. The five-value row misses the true acceptance target and the seven-value row exceeds the false acceptance ceiling. Their mixture meets both targets.

```math
p_{\rm true}=\frac{26669}{40000},\qquad
p_{\rm false}\le\frac{3999458970217}{12000000000000}\lt1/3 .
```

The worst false input has one visible mismatch. For a finite fair tape, take a common denominator for the entire rational experiment, sample uniformly from the largest divisible initial range and reject outside it with a constant message. Take enough bits for discard probability below $`1/65536`$. True acceptance remains above $2/3$. False acceptance and the mean number of labels cannot increase. The mean is at most $`(139\cdot5+61\cdot7)/200=5.61`$.

Use the [full-set change of basis](five_six.md#six-values-with-all-observer-sets) to replace the separate first code in the [checked restriction family](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-restriction/review.md). The answer and every chain lower bound are unchanged. The public choice of five or seven labels is independent of the private inputs. No simultaneous guarantee across all proposals on one tape is used.

## Replay and limits

[Python](mean_range.py) checks 768 small conditional laws, enumerates the hidden subsets and ordered mismatch pairs in both channels and checks convolution through 64 mismatches. It also checks the square-grid coefficient used in the audit. [Lean](MeanRange.lean) checks the two integer grids, the resulting two score bounds, the later-step arithmetic and the mixture inequalities, using only standard axioms. The spectral, conditioning, statistical, protocol and asymptotic arguments are by hand. The linked review of four labels cannot certify the mean threshold. Priority remains open.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$D/mean_range.py"
F="$PWD/$D/MeanRange.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "$F")
```
