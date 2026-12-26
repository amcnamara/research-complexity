# Why two partitions help

Here is a separation for the stronger [total size test](overlap.md#covers-of-certificates-chosen-after-the-word). In contrast to simply adding auxiliary inputs to the left blocks, the same bits now supply both kinds of information.

There is a conserved increasing vector with $`P=\Theta(k^2)`$ and one fixed conjunction such that, writing $`R=P/k`$,

* $`D(E)=(3/8+o(1))R\ln k`$ for the high words with at least $`P/8`$ pivotal deletions,
* two fixed partitions satisfy the hypotheses of [the logarithmic bound](overlap.md#statement) for all the requirements, yet
* for any fixed $`C,\alpha,\rho\gt0`$, **every single fixed partition** has conditional probability at most $`\exp(-\Omega_\rho(R\ln k))`$ inside $E$ of covering $`\rho P`$ pivotal labels in parts of size at least $`k^\alpha`$ by zero certificates of total cost at most $Ck$ each. The cost of a certificate is the sum of sizes of the distinct parts it meets.

The partition can depend on the entire vector. Each certificate and each counted deletion may depend on the word. For comparison, on any high word of any vector with arity $k$, one can group the present labels into parts of size $k$ with a possible remainder and leave the absent labels as singletons. Each pivotal deletion then has cost at most $`2k`$ and all but fewer than $k$ of the pivots start in parts of size $k$. This explains why reusing a partition across words matters.

## Strips and ranks

Take $`u=2^\ell\to\infty`$, $`s=u^2`$, $`b=s^2`$, $`k=3b`$. Use a square of $b$ rows and $b$ columns of independent fair bits. Divide the rows into $s$ strips of $s$ consecutive rows. In a strip a chunk is the $s$ bits in one column. A variant $`e=(p,j)`$ specifies a row $p$ and an index $`0\le j\lt u`$. It gets one chunk in each strip. For each strip and each $j$ use a permutation from the $b$ row indices to the $b$ chunks. Write $`N_e`$ for these $s$ chunks together. Each chunk belongs to exactly $u$ variants. Also give each variant $`\ell`$ fresh private bits, so
```math
P=b^2+b u\ell .
```

Use permutations satisfying both properties below. Write $`m=\lceil b(\ln u)^2\rceil`$.

1. For every chunk set $M$ of density $`\nu=|M|/(bs)\ge 1/\ln u`$, fewer than $m$ variants have $`|N_e\cap M|\lt \nu s/2`$.
2. For every set $A$ of at most $b$ variants, if $`d_q`$ counts the members through chunk $q$, then $`\sum_{q:d_q\gt\ln u}d_q=o(bs)`$ uniformly in $A$.

For existence choose all permutations independently and uniformly. For fixed $`M,A`$, put $`Z=\sum_{e\in A}|N_e\cap M|`$, with mean $`\mu=|A|s\nu`$. Then
```math
\mathbb E\exp(tZ)\le\exp((\exp(t)-1)\mu)
```
for every real $t$. In each permutation one samples without replacement from weights $`\exp(t)`$ on $M$ and one elsewhere. The expected product of a sample of size $a$ is at most the $a$th power of the mean weight. Indeed averaging two weights preserves the contribution of sets containing just one of them in total and increases or preserves the contribution from sets containing both. Repeatedly averaging a largest and smallest weight converges to the constant vector, since the sum of squares drops by half their squared difference. Multiply the bounds over permutations and use $`1+x\le\exp(x)`$.

For property 1 take $`|A|=m`$ and $`t=-\ln2`$. The probability of $`Z\le\mu/2`$ is at most $`\exp(-\mu/8)`$ with $`\mu\ge b s\ln u`$. For property 2 the set of heavy chunks has size at most $`bs/\ln u`$. For each candidate $M$ of at most that size and any $`|A|\le b`$, take $`t=(\ln\ln u)/2`$. The probability of $`Z\ge bs/\sqrt{\ln\ln u}`$ is at most
```math
\exp\left(bs/\sqrt{\ln u}-bs\sqrt{\ln\ln u}/2\right).
```
Both bounds tend to zero after summing over at most $`2^{bs+bu}`$ choices. Fix successful permutations nonuniformly.

## One conserved vector and the mass of the event

Require for every $`e=(p,j)`$ the OR of

* the row threshold at $`r_j=b/2+j`$,
* all $`\ell`$ of its private bits, and
* for each chunk in $`N_e`$, the threshold at $`t_j=s/2+\lceil s^{3/4}\rceil+j`$.

Use one sorted copy of every row and one sorted copy of every chunk. All used ranks are distinct within each sort, by the permutations. Use only one copy of each private bit and keep its second copy as a raw output. Implement each OR by comparisons, keeping every AND as well as the last OR and all unused wires. This gives mass $`2|x|`$ on the whole cube and $`2P`$ nonconstant outputs. Every support has size at most $`2b+\ell\le k`$, even if the row and a chunk meet. Binary positive gates with free wiring and fan-out suffice at cost at most
```math
2\bigl(b^3+bs\cdot s^2+bu(s+\ell)\bigr)=O(k^3).
```
One partition takes each row with its private bits. The other takes the chunks, distributing private bits at most one per chunk, possible since $`u\ell\le s`$ eventually. All covers have cost at most $`2b+2s^2\le 2k`$. The products in (7) are at least $`bs/(8k)^2`$, so $`\epsilon=1/3`$ works eventually.

Call a chunk irregular if its count differs from $`s/2`$ by more than $`s^{3/4}/2`$. The probability of more than $`bs/s^{1/8}`$ irregular chunks is at most
```math
2^{bs}\left(2e^{-\sqrt s/2}\right)^{bs/s^{1/8}}
=\exp(-\omega(b\ln b))
```
by independent binomial tails. Outside this event only $`o(P)`$ labels are private or in irregular chunks. At a pivotal deletion of a remaining bit the only possible break is the unique variant in its row whose rank equals the row count. Its private bits must all be zero, all its chunk thresholds low and the row threshold high before deletion. Call it active. In particular $E$ requires at least $`(1/4-o(1))b`$ distinct active rows. A necessary condition for a given row is a rank hit with all corresponding private bits zero. By the binomial maximum and a union over $u$ indices its probability is at most $`O(1/\sqrt b)`$, since each private defect costs $`1/u`$. These necessary tests are independent across rows.

Conversely, on the first $`\lceil P/(4b)\rceil`$ rows require exactly one private defect per row and the matching row count. On all other rows require no private defect. A specified active row costs probability $`\Omega(1/\sqrt b)`$ by the central binomial estimate since $`u=o(\sqrt b)`$ and the chance of exactly one defect is $`(1-1/u)^{u-1}`$. An inactive row costs a constant factor. Conditional on these row events the rows remain independent and the marginal mean of each square bit is between $`1/2`$ and $`1/2+u/b`$. Each chunk uses distinct rows, so all chunks are regular with probability tending to one by a tail bound and a union bound. All row events then suffice for acceptance with the required number of pivots. Combining both estimates, including the upper union over at most $`2^b`$ sets of rows, gives
```math
D(E)=(1/8+o(1))b\ln b=(3/8+o(1))R\ln k. \qquad (13)
```

## The obstruction for any fixed partition

Fix the partition and let $L$ be the square labels lying in parts of size at least $`k^\alpha`$. Suppose the desired coverage occurs. Outside the irregular exception choose one certified pivotal deletion of a regular square bit in $L$ from **each** row providing any. Let $U$ be this set of rows and $A$ their active variants. For $`c=\min(\rho/2,1/10)`$ and all sufficiently large sizes,
```math
|A|=|U|\ge cb,\qquad |L_U|\ge cb^2,\qquad
L_U=\{i\in L:\text{ row of }i\text{ lies in }U\}.
```
Indeed the certified regular square labels together already number at least $`cb^2`$.

For each possible $U$ obeying the size bounds let $M$ be the chunks with at least $`cs/2`$ labels of $`L_U`$. Their density is at least $`c/2`$ by counting all labels of $`L_U`$. Call a variant poor for this $U$ if it meets fewer than $`\nu s/2`$ of these chunks, where $`\nu`$ is their density. The poor list has size at most $m$ by property 1. It depends on the fixed partition and the row set, **not** the values of the bits.

### Why many of the chosen variants must be poor

Suppose at least $`cb/2`$ members of $A$ are not poor. Then at least $`c^3 b^2/16`$ occurrences of labels of $`L_U`$ lie in the chunks of the chosen variants, counting with multiplicity. By property 2, discarding all occurrences on chunks used more than $`\ln u`$ times loses $`o(b^2)`$. Indeed a chunk has just $s$ labels. Call the other chunks light.

For any fixed $`U,A`$ as above, the number of **zeros** among these light occurrences is a sum of independent fair absence indicators with deterministic weights between zero and $`\ln u`$. Their sum of weights is $`\Omega_c(b^2)`$ and their sum of squared weights at most $`b^2\ln u`$. Thus except with probability $`\exp(-\Omega_c(b^2/\ln u))`$ there are $`\Omega_c(b^2)`$ such zero occurrences by the bounded independent sum inequality. This holds simultaneously for all the possible $`U,A`$ outside probability $`\exp(-\omega(b\ln b))`$, even summing over $`2^{b+bu}`$ choices. This union is essential because the chosen rows depend on the word. Discarding occurrences on irregular light chunks loses at most $`b^2(\ln u)/s^{1/8}=o(b^2)`$ more.

For a chosen deletion the only broken output is the required OR of its active variant. A certificate must force this output low by [maximum completion](exposure.md). Hence it must contain every original zero in the horizontal row, since the count after deletion is exactly one below the rank. It must also contain at least $`s-t_j+1`$ zeros from each of its chunks. On a regular chunk this leaves at most $`O(s^{3/4}+u)`$ original zeros there outside the certificate, including the possibility that the deleted label belongs to the chunk. Summed over at most $bs$ chunk occurrences this loss is $`o(b^2)`$. Thus the chosen certificates must altogether supply $`\Omega_c(b^2)`$ original zero occurrences from $`L_U`$ on light chunks.

For a partition part $B$ of size at least $`k^\alpha`$, let $`a_B`$ be the number of rows of $U$ in which it contains an original zero. The horizontal requirement gives
```math
\sum_B |B|a_B\le Ck b.
```
Put $`H=k^{\alpha/2}`$. Parts with $`a_B\gt H`$ account for at most $`Ckb(\ln u)/H=o(b^2)`$ light occurrences. Every other large part contributes at most $H$ relevant zeros to any **one** variant, since its chunks contain just one square label per horizontal row. The total number of uses of large parts by the chosen certificates is at most $`Ckb/k^\alpha`$. Hence the other large parts together supply at most $`HCkb/k^\alpha=o(b^2)`$ occurrences. This contradicts the required total. Thus at least $`cb/2`$ poor variants are necessary outside the stated exceptions.

### Probability of paying for these choices

Fix $U$ and choose $`a=\lceil cb/2\rceil`$ poor variants from its list, with distinct row indices. There are at most
```math
\binom m a\le (\mathrm e m/a)^a=\exp(O_c(b\ln\ln u))
```
choices, using $`m=\lceil b(\ln u)^2\rceil`$. Each chosen variant must hit its **specified** count and have its private defect, costing at most $`C_1/(u\sqrt b)`$ per row. At least $`(1/4-o(1))b`$ rows in total must pass the necessary tests for $E$ from the proof of (13), counting the chosen rows among them. Each additional specified row costs at most $`C_1/\sqrt b`$. These tests are independent even though the actual acceptance events are not. Summing over $U$ and the additional rows costs at most $`4^b`$. Therefore the unconditional probability of coverage together with $E$ is at most
```math
\exp\left(-(1/8-o(1))b\ln b-a\ln u+O_c(b\ln\ln u)\right)
+\exp(-\omega(b\ln b)).
```
Divide by the mass from (13) and use $`\ln u=(\ln b)/4`$. This proves the claimed relative loss. The list-size conclusion also applies to the original short-certificate test. Merge any parts below size $k$ as in [the length proof](exposure.md#one-partition-or-an-indexed-list). A fixed number of parts of size $`O(k)`$ after merging has cost $`O(k)`$ and all pivotal parts now have size at least $k$.

The construction gives no example of deficit $`o(R\ln k)`$. It shows why a proof using only a single partition can miss a family where two fixed partitions already explain the sharp order.
