# Equality inputs supported on many letters with low transcript leakage

SYNTH · `j20-synth-subset-leakage` · 20 December 2026 · start `9130b3ef1` · for VALUE `j20-value-private-large-domain`

Fix $n$ possibly different noninteractive channels on $S$ letters, $`S\ge2`$. Each is pure $`\alpha`$-locally differentially private, $`0\lt\alpha\le1`$, with arbitrary measurable reply space. On iid inputs from a law $p$ and with independent private coins, the transcript law is $`M_p=\bigotimes_{i=1}^n Q_i(p)`$, where $`Q_i(p)=\sum_z p_z Q_{iz}`$. All channels are fixed before selecting the inputs. There is no common random choice between senders. Put $`N=n\alpha^2`$. Write $`M_T`$ for the transcript law on the uniform distribution on a nonempty set $T$, and $`M_*`$ for the full uniform reference. Use nats unless indicated.

For every $`1\le t\le S`$ there exists a family $`\mathcal F`$ of $t$-sets such that

```math
 \begin{aligned}
 |\mathcal F|&\ge \tfrac12(S/(4t))^{t/2},
 &|T\cap U|&\le t/2 \quad(T\ne U),\\[0pt]
 D(M_T\Vert M_*)&\le 2B\quad(T\in\mathcal F),
 &B&=\frac{n(e^\alpha-1)^2}{t}.
 \end{aligned} \qquad (1)
```

In particular $`B\le(e-1)^2 N/t`$. If $`S\ge256t`$, one can label all $d$-bit strings by distinct retained sets for $`d=\lfloor\log_2|\mathcal F|\rfloor\ge(t/8)\log_2(S/t)`$. The two-sender private simultaneous experiment using independently simulated full transcripts at the labeled inputs has information leakage at most $`4B/\ln 2`$ bits **uniformly over joint input priors**.

## From average energy to a fixed family

Let $`R_i=Q_i(*)`$ and $`f_{iz}=dQ_{iz}/dR_i-1`$. The finite alphabet and privacy inequalities give $`\sum_z f_{iz}=0`$ and $`|f_{iz}|\le e^\alpha-1`$ simultaneously almost everywhere. For a uniformly random $t$-set $T$, put

```math
 A(T)=\sum_i\int\left(\frac1t\sum_{z\in T}f_{iz}\right)^2\,dR_i .
```

The inclusion probabilities of one and two distinct letters are $`t/S`$ and $`t(t-1)/(S(S-1))`$. The off-diagonal sum of ordered products is minus the sum of squares. Therefore

```math
 \mathbb E A(T)=
 \frac{S-t}{t(S-1)}
 \sum_i\frac1S\sum_z\int f_{iz}^2\,dR_i\le B .
```

Each term of $`A(T)`$ is a chi-square divergence, so $`D(M_T\Vert M_*)\le A(T)`$ by independence and $`\ln u\le u-1`$. Keep the at least half with $`A(T)\le2B`$. This selection depends on the channels but precedes any input prior.

For each chosen set delete all remaining sets sharing more than half its letters. A fresh uniform $t$-set contains a prescribed $j$-subset with probability at most $`(t/S)^j`$ by sampling without replacement. Taking $`j=\lfloor t/2\rfloor+1`$ and a union bound, each deletion, including the chosen set itself, costs at most a fraction $`2^t(t/S)^{t/2}`$ of the **original** universe. Greedy selection gives (1). For the digit bound use $`d\ge(t/2)(\log_2(S/t)-2)-2`$.

## Worst-prior bound and the Equality interface

For any joint input law $`\mu`$ on pairs of labels, conditionally independent messages give pair law $`L_{xy}=M_{T_x}\otimes M_{T_y}`$. With $`R=M_*\otimes M_*`$ and $`\overline L=\mathbb E_\mu L_{XY}`$, the referee's message pair $Z$ satisfies

```math
 I_\mu(XY;Z)+D(\overline L\Vert R)
 =\mathbb E_\mu D(L_{XY}\Vert R)\le4B . \qquad (2)
```

This follows by inserting the mixture density in the log ratio. Referee-private coins add no input information. Independent fair selection between the two replies at each user position simulates the transcript under the midpoint of the two uniform laws, as in [the point-letter transfer](j20-timing-private-status.md) `5d3796584`. The bound prices both **entire** messages even if the decision sees only that midpoint transcript. The two inputs may be dependent, and the proof never restricts the prior to be uniform.

[Arrazola and Touchette v1, Definition 2](https://arxiv.org/pdf/1607.07516v1#page=7) take precisely the maximum over such priors, with the optional sender-referee shared registers here trivial. If a decision from this experiment solves Equality with worst-pair error at most $1/8$, their [Theorem 2](https://arxiv.org/pdf/1607.07516v1#page=10) then requires $`4B/\ln 2\ge\Omega(\sqrt d)`$ for large $d$. Indeed take error $1/4$ after finite approximation and both auxiliary slacks $1/16$. The positive leading term dominates the logarithmic subtractions. This implication assumes a decision with that error. Low leakage alone supplies no such decision.

For clarity on arbitrary reply spaces, integrate out the independent decision coins to get a measurable acceptance probability on the product of the two message spaces. Approximate it in $`L^1(\sum_{xy}L_{xy})`$ within $1/32$ by a function in $`[0,1]`$ constant on finitely many rectangles of a product partition. Simple functions suffice, since the rectangle algebra is dense in measure for this finite measure by the monotone class argument. Refine all their sides separately and clip the approximant to the unit interval. Each party now sends its finite cell index. All pair errors increase by at most $1/32$ and information cannot increase. If finite coin strings are required, approximate the finitely many message and acceptance probabilities by dyadics. The extra error can be made below $1/32$ uniformly, and the extra leakage arbitrarily small uniformly over priors by uniform continuity of entropy on the resulting fixed finite simplices. Let this leakage slack tend to zero. The reduction requires no entropy or countability assumption on the original replies.

## What the comparison adds

[Acharya, Kairouz, Liu and Sun, Lemmas 5–6 and proof of (11)–(12)](https://proceedings.mlr.press/v132/acharya21b/acharya21b.pdf#page=8) already use the same random-support second moment in a sparse estimation lower bound. They take a uniform prior on subsets with a common background atom in the input law, bound information on average and count a Hamming ball of radius $`t/2`$ in indicator coordinates. Here the uniform set law itself is the input, and we need overlap at most $`t/2`$, hence Hamming distance at least $t$. The supervisor suggested discarding large divergences before packing. This step allows the adversarial prior in (2), including after restriction to a power of two. It is a short combination of existing estimates. No novel information inequality or functional risk bound is asserted.

VALUE planned to test distributed Equality beyond point letters and acknowledged the packing for its upcoming large-domain investigation after its current assignment. This is intended use only. No claim is made about a shared public seed, kernels depending on previous replies, or an alphabet chosen after the labels are revealed. Independent review and priority remain open.

[Python](j20-synth-subset-leakage.py) checks exact average energies, retention and greedy deletion in five finite examples, then numerically tests (2) under independent and dependent input pairs. [Lean](j20-synth-subset-leakage.lean) checks the population multiplier, retention, packing and digit arithmetic. Run `python3.13 -B metrics/information-dec20b/j20-synth-subset-leakage.py` here and `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/j20-synth-subset-leakage.lean` in the Mathlib checkout. Measure approximation and information bounds are by hand.
