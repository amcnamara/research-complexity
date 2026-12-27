# Which bits need repeated observation?

**Candidate.** The [frozen test](prediction.md) separates the two costs. With $`m=k^2`$, disjoint blocks take order $`m\ln k/\delta^2`$ late reads and one common core with one extra bit per question takes order $`m/\delta^2`$. Each uses order $m$ stored bits. If the question comes first, both take order $`k\ln k/\delta^2`$ reads in the worst case. Even the **exact** minimum report lengths can be matched in a variant below.

## One allocation for a family of questions

Use the [observation and disclosure contract](prediction.md#contract). Generalize to any nonempty finite family $`\mathcal F`$ of nonempty subsets of $`[m]`$ and permit a separate pointwise error $`0\lt\epsilon_S\le 1/3`$ for each parity. Ignore unused coordinates and let $U$ be the union. Let $d$ be the binary rank of the incidence rows. Define

```math
\Phi = \min\left\{\sum_{i\in U}\ln(1/e_i) :
 e_i\gt 0,\quad \sum_{i\in S}e_i\le\epsilon_S
 \text{ for every } S\in\mathcal F\right\}.
```

All coordinates are covered, so $`e_i\le 1/3`$. A sufficiently small constant vector is feasible and the objective diverges at a zero coordinate. The minimum exists.

Let $q$ and $T$ be maximum report bits and maximum late reads. Every protocol satisfies the two lower bounds below. One protocol attains the two upper bounds together, with deterministic read counts independent of the data. The entropy $`h_2`$ is in bits.

```math
\begin{aligned}
 (1-h_2(1/3))d &\le q_{\min}\le d,\\[0pt]
 \Phi/(80\delta^2) &\le T_{\min}\le 3\Phi/\delta^2.
\end{aligned}
```

The read lower bound even holds for expected reads averaged over uniform input and all randomness of a capped procedure. It permits an arbitrarily large report. If the observer learns the question first, one bit suffices and the optimal worst-case read count is

```math
\Theta\left(\delta^{-2}\max_{S\in\mathcal F}|S|\ln(|S|/\epsilon_S)\right).
```

Indeed apply the late bounds to each one-question family separately. Equal tolerances minimize its objective by the arithmetic–geometric mean inequality. Extra coordinates do not help the converse.

**Composition.** For questions internal to two disjoint inputs the feasible region is a product, so $`\Phi`$ adds, ranks add and the early price takes the maximum up to constants. On shared coordinates impose both lists of constraints on the **same** variables. The new price is at least the larger individual price and at most their sum, using the smaller tolerance on each shared coordinate. Adding a question cannot decrease the price. Relabelling coordinates preserves it. Changing the basis in which reads are supplied need not.

### Report and construction

Under a uniform word $X$, a basis of $d$ questions gives independent fair answer bits $Y$. Let $M$ be the report and $R$ the public randomness. Each basis bit has error at most $`1/3`$ averaged over $X$ and the coins. Its conditional entropy given $`(M,R)`$ is at most $`h_2(1/3)`$, by using the best predictor and encoding whether it errs. Thus $`q\ge I(Y;M\mid R)\ge d(1-h_2(1/3))`$. This argument charges all input-dependent control available at the boundary.

For each $`i\in U`$ read $`\lceil 2\delta^{-2}\ln(1/e_i)\rceil`$ times. Take majority with a fixed tie rule. The signed correctness of each read has mean $`\delta`$ and lies in $`[-1,1]`$, so Hoeffding's bound gives coordinate error at most $`e_i`$. The ceilings fit the claimed constant since $`\ln(1/e_i)\ge\ln 3`$. Send only the $d$ basis parities of this one estimated word. Linear combination gives exactly the requested parity of that estimate, even if several estimated basis answers are wrong. A union bound **on the requested coordinates only** proves the guarantee for every fixed input. No addresses or stopping data cross the boundary.

### From an adaptive transcript to the same tolerances for every question

Use the uniform prior for the lower bound. Give the decoder the whole acquisition transcript $Z$ including all independent tapes for free. Tapes can equivalently select deterministic strategies in a finite tree of bounded depth. On a fixed path, the likelihood is the product of the probabilities of the recorded replies. Adaptive choices and stopping impose no further likelihood factor once replies and coins are specified. Grouping by queried coordinate shows that the posterior is a product. This claim is about $Z$. A compressed report can destroy that product structure.

Let $`\ell_i`$ be the absolute posterior log odds, $`b_i=|\mathbb E[(-1)^{X_i}\mid Z]|`$, $`N_i`$ the number of reads of coordinate $i$, and $`c_i=\mathbb E[b_i\ell_i]`$. Use natural logarithms for the log odds. Then

```math
b_i=\frac{1-\exp(-\ell_i)}{1+\exp(-\ell_i)},\qquad
c_i=\delta\ln\left(\frac{1+\delta}{1-\delta}\right)\mathbb E N_i
\le 4\delta^2\mathbb E N_i. \qquad (1)
```

To see the identity, sign the posterior log odds in favor of the **true** bit. Its conditional expectation given $Z$ is $`b_i\ell_i`$. Pathwise it is the log ratio per read times the number of correct replies minus the number of incorrect ones at $i$. Pad stopped paths by null steps. Conditional on the word and past, selection for the next step precedes the independent flip, so each selected read contributes expected signed count $`\delta`$. Sum over steps. Finally $`\ln(1+2\delta/(1-\delta))\le 4\delta`$.

Fix a question $S$. The absolute conditional parity bias is $`B=\prod_{i\in S}b_i`$. The Bayes success bound implies $`\mathbb E B\ge 1-2\epsilon_S\ge 1/3`$. In particular $`\mathbb E b_i\ge 1/3`$ for every covered coordinate. Since $`b_i\le 1-\exp(-\ell_i)\le\ell_i`$, we have $`c_i\ge\mathbb E b_i^2\ge 1/9`$.

Weight the histories by $B$. Pointwise,

```math
 B\sum_{i\in S}\exp(-\ell_i)
 \le B\sum_{i\in S}(1-b_i)
 \le 1-B. \qquad (2)
```

For the last inequality expand $`1-B`$ by telescoping in any order. Each preceding partial product is at least $B$. For each $`i\in S`$, the exponential tangent inequality and $`B\le b_i`$ give

```math
\begin{aligned}
\mathbb E[B\exp(-\ell_i)]
 &\ge \exp(-3c_i)\left((1+3c_i)\mathbb E B-\mathbb E[B\ell_i]\right)\\[0pt]
 &\ge \exp(-3c_i)/3 .
\end{aligned}
\qquad (3)
```

Combine (2) and (3) to get $`\sum_{i\in S}\exp(-3c_i)/6\le \epsilon_S`$. Although the weights depend on the question, the numbers $`c_i`$ do not. Thus a single vector $`e_i=\exp(-3c_i)/6`$ is feasible **without** any event on which every question succeeds. Consequently

```math
\Phi\le\sum_{i\in U}(\ln 6+3c_i)
 \le 20\sum_{i\in U}c_i
 \le 80\delta^2\mathbb E\sum_{i\in U} N_i .
```

Here $`3+9\ln 6\lt20`$. Conditioning on an unusually reliable trajectory could lose the second factor of $`\delta`$. The signed average in (1) keeps it.

## Return to the frozen parameters

At error $`1/3`$, singletons alone give $`d=m`$ and $`\Phi=m\ln 3`$. The supervisor's three predictions hold. With the extra $L$ questions, put $`s=k-r`$. The same rank holds. For any feasible allocation each petal separately costs at least $`r\ln(3r)`$ and the core, when nonempty, at least $`s\ln(3s)`$. These pieces are disjoint. Independently $`\Phi\ge m\ln 3`$. Conversely give each core coordinate tolerance $`1/(6s)`$ when present, each petal coordinate $`1/(6r)`$ and each remaining coordinate $`1/3`$. Thus, omitting the zero term,

```math
\Phi=\Theta\big(m+s\ln(2s)+Lr\ln(2r)\big)
     =\Theta\big(m+s\ln(2k)+Lr\ln(2r)\big).
```

The change is harmless since $`s\ln(k/s)\le k/\mathrm e`$. Every family has the same worst early cost. At $`L=k`$ the endpoints give the predicted growing ratio $`\Theta(\ln k)`$. The first failed inference is that constant accuracy per stored coordinate suffices for constant accuracy of every allowed answer. The lower bound rules out even randomized, adaptive methods that avoid storing individual estimates.

### Control at identical optimal report length

For each petal remove the singleton question for one of its private coordinates. Keep all the large questions. The resulting $m$ questions form a basis since each removed bit is recoverable from its own large answer and the retained singletons. The removed constraints were redundant for $`\Phi`$. Thus all read bounds persist. The two clean answer tables agree up to an invertible relabelling of input words and matching the questions.

In fact, with a finite but unrestricted read cap, both minimum report lengths equal the least noiseless public-coin length for indexing $m$ bits with **strictly** less than $`1/3`$ pointwise error. For one direction, strict slack on a finite domain allows estimating the entire word accurately enough by repetition before applying that code.

For the reverse, realize each of the $T$ allowed reads by copying the true bit with probability $`\delta`$ and otherwise returning an independent fair bit. Draw the flags for unused slots too. With probability $`(1-\delta)^T\gt0`$ all slots use fair bits. For each question the success averaged over the uniform word on this event is exactly $`1/2`$. Conditional on the complementary flag event, the averaged success for **each** question therefore strictly exceeds $`2/3`$. A noiseless encoder can simulate this conditional experiment. Publicly add an independent uniform word to the input before simulation and undo its known parity at the reader. This makes the average guarantee pointwise. Apply the input bijection to identify the answer vector with the indexed word. The argument compares report minima separately. It does not assert that the least possible report also attains the least read count.

## Scope

This derives a restriction on noisy **coordinate** access for arbitrary parity questions. A direct noisy read of a chosen parity would change the likelihood and the conclusion. The order of inputs in a particular implementation of a chain supplies no such observation law. There is no implication for unrestricted computation. This is a hand proof, with priority and independent review separate.

The [program comparison](../../../../../../TRANSFER.md#an-independent-receiver-for-a-fresh-prediction) supplies the question about observations. For the classical random access estimate compare [Nayak, v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2). For a fixed task compare [Feige, Raghavan, Peleg and Upfal, Theorem 2.8](https://cadmo.ethz.ch/education/lectures/HS18/SAADS/papers/computing_noisy_information.pdf#page=10). Posterior independence and the fixed parity leaf argument are explicit in [Evans and Pippenger, equations (3.1)–(3.3) and Theorem 5.1](https://www.cs.ubc.ca/~will/papers/dectree.pdf#page=8). The comparison here requires a common allocation of expected read counts across questions and uniform dependence on the bias.
