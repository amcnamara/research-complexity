# Turning a common report into binary tests

For $`0\lt\eta\le1/20`$ let $`B=\lceil1/\eta\rceil`$, $`b=B^2`$, $m=nb$, $`L=\log_3(1/\eta)`$, $`c=\log_3(2/\sqrt3)`$ and $`D=\sqrt{(3/2)L\ln L}`$. There are $n$ disjoint open squares of side $B$ filled by arbitrary bits. A unit read asks for a horizontal or vertical neighbor parity or the upper left bit of one grid. Every reply is independently correct with probability $3/4$, even on repeats. A list is fixed before seeing any of its replies. The optional second list may depend on the whole first transcript. Work and coins are free.

The reader has public coins, one fixed report of at most $`q=\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and one index disclosed after the report. Require error at most $1/3$ per fixed word and index before coins and noise. Charge the maximum total number of reads $T$, including both lists on all paths. Let $N$ be the number of singleton reads and $M$ the number of edge reads on a path.

The lower bounds apply uniformly in $n$ for every feasible protocol. They are

```math
\begin{array}{c|cc}
 & T/m & \mathbb E N/n\\[0pt]
\hline
\text{one list} & (L-\frac12\log_3 L)/(2c)-O(1) & (L-\frac12\log_3 L)/c-O(1)\\[0pt]
\text{at most two lists} & L+(1-o(1))D & 2L+(2-o(1))D .
\end{array}
\qquad (7)
```

Each entry is a lower bound, with expectation on a uniform word. The singleton column is an aggregate orientation cost. To prove both columns we apply [the batch lemma](batch.md) twice with different information revealed only to a hypothetical estimator. Its small-error requirement will follow from the report budget. We do not assume accurate reconstruction by the observer.

## The site test

Follow the [two-color bound](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/converse.md#two-colors-suffice). Let the word $X$ be uniform. Fix the public and private random tapes $W$ apart from measurement noise, coupling any reader randomness across all possible questions with the correct marginal laws. At a leaf $Z$ including the tapes and all replies, the report determines a vector $Y$ of potential reader answers. Write $`F=X\oplus Y`$ and $`d=|F|`$. For fixed tapes at most $`2^q`$ answer vectors are possible. Drop the selection event of each vector when bounding $`\mathbb E2^{-d}`$ from above. Each fixed vector contributes $`(3/4)^m`$. Thus using Jensen, $`\mathbb E d\le m/3`$ and natural logarithms,

```math
A_z=\ln\mathbb E[2^{-d}\mid Z=z]+(\ln2)\mathbb E[d\mid Z=z],\qquad
\mathbb E A_Z\le q\ln2+m\ln(3/4)+(m/3)\ln2\le m\eta\ln2.
```

For one checkerboard color, reveal all other truths after fixing a leaf. The remaining posterior factors because every recorded likelihood involves at most one remaining site. Even the second list is determined by the tapes and first replies at this leaf. Let $`p_i`$ be the posterior probability of a wrong reader answer at a remaining site. Concavity of the logarithm bounds $`A_z`$ below by the mean of its conditional versions given the revealed truths. The outside loss cancels and the product leaves a sum over the chosen color of

```math
\ln(1-p_i/2)+p_i\ln2\ge p_i(1-p_i)/8\ge\min(p_i,1-p_i)/16.
```

For the first inequality subtract the quadratic to obtain a concave function zero at both endpoints. The minimum is the posterior Bayes error even if **all** other sites are revealed, by conditional factorization. Apply the estimate separately to the two colors. For a uniform independent site $I$ the Bayes risk given the transcript, tapes, $I$ and all other truths is therefore at most $`32\eta\ln2`$.

In this test the unknown bit is fair conditional on the initial side information. Each incident read is a direct noisy copy after a known XOR. All other reads have known noiseless answers. The counts $K,J$ of incident reads satisfy the exact timing assumptions of (1). In particular side information from other first replies is allowed. Since the actual protocol is unaware of the test site,

```math
\mathbb E(K+J)=\mathbb E(2M+N)/m\le 2T/m.
```

This proves the first column of (7).

## The orientation test

Instead choose a uniform independent grid and reveal the truths outside it together with all its bits XOR its upper left bit. That corner remains fair. Only its own singleton reads have any dependence on the unknown sign given these truths. It suffices to show that its average Bayes error is $`O(\eta)`$.

Let $C$ denote the common report. Then $`H(F)\ge H(F\mid C,W)=H(X\mid C,W)\ge(m-q)\ln2`$. Against independent Bernoulli errors of parameter $1/3$ the cross entropy is at most $`mH_2(1/3)\ln2`$ by the mean loss bound. Thus the divergence from their product law is at most $`m\eta\ln2`$. For the random grid, entropy subadditivity over grids followed by convexity under mixing gives divergence at most $`b\eta\ln2`$ against the corresponding product on $b$ sites.

Let $u$ be the probability that this grid has at least $b/2$ errors. Under the reference product law Hoeffding bounds the event probability by $`e^{-b/18}`$. Projecting divergence onto that event gives $`ub/18-\ln2\le b\eta\ln2`$. Hence $`u\le18(\eta+1/b)\ln2\le14\eta`$. Each answer XOR the revealed relative bit votes for the unknown corner. Their majority can fail only on this event, so Bayes risk is at most $u$. This is the [whole-grid test](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/converse.md#what-even-perfect-edge-data-cannot-tell) in estimation form. Now $`\mathbb E(K+J)=\mathbb E N/n`$ and (1) gives the second column.
