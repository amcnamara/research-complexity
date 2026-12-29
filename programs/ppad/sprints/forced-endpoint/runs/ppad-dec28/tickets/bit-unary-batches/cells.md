# How many rows can a few batches confine to a small set?

The lower bound needs unused addresses even **after** the transcript determines the set of addresses to avoid. A separate estimate for each fixed set would leave an exponential union bound. The following argument controls the heaviest set by describing an approximation to it using only a short list of possible row distributions.

## Row experiment

Fix a positive integer $r$, a positive integer $d$ and a constant number $T$ of batches. There are $rn$ independent uniform addresses in an alphabet of size $sn$. Each query tests any Boolean predicate on one address. Lists within a batch are fixed given previous answers. Fixed side information independent of this table is allowed. Allow arbitrary computation between batches. Assume a total budget on all paths of

```math
Q=\left\lfloor n\log_2(n)/64\right\rfloor .
```

On a given transcript the cell of a row consists of **all** its labels giving its recorded answers to that row's tests. Cells of untested rows are the full alphabet. A prefix with positive probability restricts the product space to the product of these cells, since reproducing its answers also reproduces all its lists. Conditionally, rows are therefore independent and uniform in their own cells.

**Claim.** For a sufficiently large fixed integer $s$ depending only on $r,d,T$, and all sufficiently large $n$, except with probability at most $`e^{-5n}`$, the following holds simultaneously for all sets $D$ of at most $dn$ labels. Fewer than $n/2$ rows have their entire final cell in $D$. Any larger fixed $s$ also works, allowing the threshold on $n$ to depend on it.

**Thin cells.** For any fixed $`s\ge1`$, the chance that at least $n/4$ rows have final cells of size less than $`\sqrt n`$ is at most

```math
2^{Q+rn}n^{-n/8} .
```

Indeed there are at most $`2^Q`$ full answer paths by padding early stops. For each path and choice of $`\lceil n/4\rceil`$ thin rows, the probability that these independent original values land in their prescribed cells is at most $`(1/\sqrt n)^{\lceil n/4\rceil}`$. This also works if the alphabet is a fixed subset of a larger space and cells are intersected with that alphabet.

## Large cells

After batch $t$, let $`p_{j,t}`$ be the uniform probability vector on the current cell of row $j$ when the size is at least $`\sqrt n`$, and the zero vector otherwise. At time zero use the full alphabet. Write

```math
M_t(D)=\sum_{j=1}^{rn}p_{j,t}(D),\qquad
H_t=\max_{|D|\le dn}M_t(D).
```

Set $`a_T=1/4`$. Working backwards choose positive constants $`a_{t-1}\lt a_t/2`$ so small that

```math
\left(\frac{2e a_{t-1}}{a_t}\right)^{a_t/2}\le e^{-8}.
```

Choose $`s\gt d`$ with $`rd/s\le a_0`$, so $`H_0\le a_0n`$. All constants are independent of $n$. This choice can be very large.

Fix the entire history before batch $t$ with $`H_{t-1}\le a_{t-1}n`$. Given this history, for any fixed $D$ of size at most $dn$, the terms in $`M_t(D)`$ are independent, take values in $[0,1]$ and have sum of expectations at most $`a_{t-1}n`$. Indeed averaging each posterior distribution over its new subcells gives the old distribution, deletion of thin subcells only decreases the mass, and a thin cell cannot become large. The exponential moment bound for their sum gives

```math
\Pr\{M_t(D)\ge a_t n/2\mid\text{history}\}
\le \left(\frac{2e a_{t-1}}{a_t}\right)^{a_t n/2}
\le e^{-8n}.
```

For the first inequality, bound $`e^{\lambda x}\le1+x(e^\lambda-1)`$ for $`0\le x\le1`$, multiply expectations, use $`1+y\le e^y`$ and apply Markov with $`e^\lambda=a_t/(2a_{t-1})`$.

### A short list of possible heavy sets

The following list depends only on the previous history and the fixed tests of batch $t$. For each row include all vectors it could take after the tests. The surviving subcells are disjoint within a row, so there are at most $`s\sqrt n`$ nonzero choices there, plus zero. From this pool of at most $`rn(1+s\sqrt n)`$ vectors form all ordered samples of size $`k=\lceil n^{3/4}\rceil`$ with replacement. For each sample put the $dn$ heaviest coordinates of its average into one set, breaking ties in fixed order. This produces at most $`\exp(O_{r,s}(k\log n))=\exp(o(n))`$ sets.

To see sufficiency, fix **any** realization of the current batch. Let $p$ be the average of the actual $rn$ vectors. Sample uniformly from those vectors with replacement and let $`\widehat p`$ be the sample average. Every vector has squared Euclidean norm at most $`1/\sqrt n`$, including the discarded rows. Independence of these auxiliary draws and Cauchy–Schwarz give

```math
\mathbb E\|\widehat p-p\|_2^2
\le\frac{1}{k\sqrt n},\qquad
\mathbb E\|\widehat p-p\|_1
\le\sqrt{\frac{sn}{k\sqrt n}}=o(1).
```

Indeed the cross terms of the centered average vanish, and centering subtracts the squared norm of the mean from the second moment. Some sample therefore has error at most $`a_t/(4r)`$ in the sum of absolute values. For the set maximizing $p$ and the one maximizing that sample average, replacing $p$ by the average and back loses at most twice this error. Thus if $`H_t\ge a_t n`$, one **listed** set has $`M_t(D)\ge a_t n/2`$.

Conditionally the probability of this event is at most $`e^{-8n+o(n)}`$. The estimate is uniform over the preceding good histories. Summing the probabilities of a first failure over the fixed $T$ steps costs at most $`T e^{-7n}`$ for large $n$. There is no union over possible preceding transcripts. This is why all the tests of the current batch must be fixed before any answer in that batch.

At the final time every large cell contained in $D$ contributes one to $`M_T(D)`$. Outside the two exceptional events there are at most $n/4$ such rows and fewer than $n/4$ thin rows. The two error probabilities sum to at most $`e^{-5n}`$, proving the claim. All probability here is used to prove existence against each deterministic tree. It gives no assertion about its average error or randomized complexity.
