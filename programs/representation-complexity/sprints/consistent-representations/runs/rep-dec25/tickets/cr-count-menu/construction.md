# Choosing a list without identifying the certified sites

SYNTH · cr-count-menu · candidate hand proof · [experiment and lower bound](converse.md)

Let $`M^*(k,b)`$ be the infimum of worst expected total rows at success at least $`2/3`$ on each support of size $k$ among $`2k`$ sites. Use two batches with an integer cap of $`b\ge0`$ bits and free shared coins. For fixed $`0\lt\theta\lt1`$ and large $k$, uniformly in $b$,

```math
 M^*(k,b)=\Theta_\theta\!\left(k\ln\ln k+F(D)\ln k\right),\qquad
 D=(2k-b)_+,\quad F(D)=\frac{D}{\ln(2ek/D)},\quad F(0)=0 .
 \qquad (6)
```

The lower bound is [equation (5)](converse.md#the-row-floor-and-the-joint-lower-bound). We prove the upper bound even for a hard row cap and a single bit per response, recording whether the count was positive. There is also a version where the message leaves every site hard to classify. The decoder uses both full records.

## Spend bits on an exclusion set

For $`D\ge e^{-16}k`$, the second term already has order $`k\ln k`$. Repeat every singleton $`\lceil\ln(6k)/(-\ln(1-\theta))\rceil`$ times in one batch. A union bound on missed positives gives error at most $`1/6`$, with no message.

Otherwise take

```math
 a=\left\lceil\max\left\{k/\ln k,\ 16F(D)\right\}\right\rceil .
```

For sufficiently large $k$, $`1\le a\le k/4`$ and $`a\ln(k/a)\ge8D`$. Indeed for $`D\gt0`$ write $`U=\ln(2ek/D)\ge16`$. Then $`\ln(k/(16F(D)))=U+\ln U-\ln(32e)\ge U/2`$, and $`x\ln(k/x)`$ increases up to $`k/e`$.

Batch one repeats each singleton

```math
 t=\left\lceil\frac{\ln(48k/a)}{-\ln(1-\theta)}\right\rceil
```

times. Let $C$ be the set of sites detected at least once. These are certainly positive. On every support $`\mathbb E|S\setminus C|\le a/48`$, so with probability at least $`1-1/24`$ there are at least $`k-\lfloor a/2\rfloor`$ certificates.

The shared tape specifies $`2^b`$ independent uniform $`(k-a)`$-sets, independently of this first experiment. Send the $b$-bit index of the first entry contained in $C$. In the absence of a hit send a fixed default index and allow failure. No extra flag is needed. Conditional on any such large $C$, each entry hits with probability at least

```math
 \frac{\binom{k-\lfloor a/2\rfloor}{k-a}}{\binom{2k}{k-a}}
 \ \ge\ 2^{-2k}(k/a)^{a/2}.
```

For the numerator take $`P=k-\lfloor a/2\rfloor`$, $`q=\lceil a/2\rceil`$ and use $`\binom Pq\ge(P/q)^q`$ by multiplying the factors $`(P-j)/(q-j)`$. Here $`P/q\ge k/a`$. Thus the mean number of hits conditional on $C$ is at least

```math
 \exp\!\left(\frac{a}{2}\ln(k/a)-D\ln2\right)
 \ \ge\ \exp\!\left(\frac{a}{4}\ln(k/a)\right).
```

Since $`a\ge k/\ln k`$, the conditional probability of no hit is below $`1/24`$ for large $k$ by independence. This is a per-support randomized guarantee. There is no requirement that one fixed tape serve every support simultaneously.

## Leave some known positives in the pools

For each entry $E$ the second list uses zero coefficients on $E$, and fresh independent Bernoulli entries of probability $`1/(2a)`$ on all remaining sites. The shared tape can prescribe all these lists in advance. Selection ignores their random entries. On a hit, exactly $a$ positives remain among the $`k+a`$ sites, including any certified ones outside $E$. Conditional on this selection the chosen masks still have the specified product law on the complement.

Use the [residual batch estimate of cr-batches](../cr-batches/proof.md#matching-upper-budget-using-only-positive-count-bits) at `2305496fea8c981a0701f34e5c56069bbdf5296d`. For completeness let $`c_\theta=(1-\sqrt{1-\theta})/e`$ and use $`m_2=\lceil 6a\ln(2k)/c_\theta\rceil`$ rows. For two proposed residual supports differing by $h$ exchanges, a row hits exactly one member of their symmetric difference and no other member of their union with probability

```math
 \frac{h}{a}\left(1-\frac{1}{2a}\right)^{a+h-1}\ge\frac{h}{ea},
```

since $`h\le a`$ and $`\ln(1-x)\ge -x/(1-x)`$ for $`0\le x\lt1`$. On this event the two response laws have affinity $`\sqrt{1-\theta}`$ because one response is identically zero. Affinity is the sum of geometric means of corresponding probabilities. Including the random mask gives affinity at most $`\exp(-c_\theta h/a)`$ per row. It multiplies over rows. Where a rival has at least the true likelihood, the true mass is bounded by the geometric mean. Therefore the probability that any rival does so is at most

```math
 \sum_{h=1}^{a}(2k)^{2h}\exp(-c_\theta h m_2/a)
 \ \le\ \sum_{h=1}^{a}(2k)^{-4h}\lt 1/6 .
```

Taking a most likely residual and restoring $E$ gives total error at most $`1/24+1/24+1/6\lt1/3`$. This is a statistical existence bound. No efficiency claim is made for storing the menu, finding an index or making the final decision. Both lengths are fixed, with $`2kt=O_\theta(k\ln\ln k)`$ and $`m_2=O_\theta(k+F(D)\ln k)`$, proving (6).

At the requested row scale this permits a saving of $`\Theta(k(\ln\ln k)^2/\ln k)`$ bits from $`2k`$. Substitute $`D=\lfloor k(\ln\ln k)^2/\ln k\rfloor`$, for which $`\ln(2ek/D)\sim\ln\ln k`$. The [converse](converse.md) bounds the saving by the same order for each fixed row constant. Replacing $`2k`$ by the bit entropy of a uniform support changes this benchmark by only $`O(\ln k)`$.

## What does the second designer have to know?

**Even approximate site identification is dispensable.** Fix an integer $`d\ge2`$ dividing $`2k`$. Partition the sites into blocks of size $d$ and simultaneously rotate each block by one place using a permutation $`\pi`$. Use the preceding menu, accepting the first index whose entry $E$ has **any** of its $d$ images $`\pi^j E`$ contained in $C$. The second batch at this index is the concatenation of the $d$ lists for those exclusions with independent mask randomness. The decoder knows $C$ and can choose the first qualifying image without looking at any second response. The probability of finding an index can only increase, and this costs at most a factor $d$ in rows. No image label is sent. The same rule applies to the default index on failure.

Take a uniform support. For each fixed tape $R$, simultaneously rotating the support and its array of singleton detection records preserves their joint law and the transmitted index $V$, since existence of a qualifying image is invariant. This works for each tape even though particular menu entries may have no symmetry. The second designer sees only $`(V,R)`$ before making the measurements. Conditional on these, all sites in any block $G$ have the same marginal probability of being positive, namely $`\mathbb E[|G\cap S|/d\mid V,R]`$. Hence at **each** site the average advantage over a fair guess is at most

```math
 \mathbb E\left|\,|G\cap S|/d-1/2\,\right|
 \ \le\ \sqrt{\frac{2k-d}{4d(2k-1)}}\ \le\ \frac{1}{2\sqrt d}.
```

The middle bound is the standard deviation from sampling without replacement, since two distinct indicators have covariance $`-1/(4(2k-1))`$. Thus expected Hamming error is at least $`k(1-1/\sqrt d)`$ for every estimator from the index and tape. Taking $`d=2`$ already leaves linear uncertainty in Hamming loss for every $k$. Arbitrarily large fixed $d$ allow arbitrarily small marginal advantage along multiples of $d$. At the saving scale $`\mathbb E|S\setminus C|=o(k)`$, so the triangle inequality gives the same linear obstruction for estimating $C$. Large menu cardinality and good marginal prediction are different requirements.

## Observation controls

The lower bound for counts applies to their positive-count bits by coarsening. The entire order (6) also holds if one fresh missed-detection coin per pool is applied **after** noiseless OR. In that separate channel the deletion comparison is identical to a singleton for $`s=0`$ when the restored site is included, and the laws coincide for $`s\ge1`$. Thus every conditional second moment and first divergence used in the converse has the same upper bound. The singleton screen and the distinguishing masks in the upper bound see precisely the same laws. For multiple positives the two bit channels differ, so the latter control uses these direct checks.
