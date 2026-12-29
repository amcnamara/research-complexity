# Deleting whole centers and fixing all masks

**PRIOR · compare · candidate.** Under [the rank events](events.md), a center failure of probability exponential in $s$ is tolerable. The number of centers that can be lost is decisive. The estimates below include every change between surviving endpoints simultaneously, even if the receiving endpoint is chosen later. No runtime tests of usability are allowed.

## Two passes of deletion

Keep $`S=sz`$, $`u=\lceil\log_2(n+2)\rceil`$, $`p_z,p_s`$ as in [the construction](events.md#coarse-forms-and-centers). Fix a mask and mark. Call an outer trial bad if the common test fails. Otherwise condition on the exact good $`C_0`$. Choose integer thresholds

```math
       \lceil s/u\rceil\le a\le\lceil s/2\rceil,\qquad 1\le k\le z .
```

First expose all centers and leaves. Discard each unusable center and every center with at least $a$ locally bad leaves. These events are independent **between centers** given $`C_0`$, each with probability at most

```math
                  b=\beta+(p_s n^{-10})^a .
```

Here $`\beta`$ is (7). This first pass treats all leaves of an unusable center as one coherent loss. Set aside the locally bad leaves in every remaining center.

Second, conditional on that entire exposure, consider just the retained endpoints. For any ordered change between them that fails its optional rank conditions, delete its **sender** from use everywhere. Test all such ordered pairs at once, before the new deletions. With at most $`2p_zp_s`$ choices of receiver and scale, the conditional probability of a sender deletion is at most $`n^{-8}`$ eventually. Distinct senders use disjoint fresh families, even when their receivers coincide. Discard a remaining center if this costs at least $a$ additional leaves there. For any set of $j$ specified centers the conditional probability that all are discarded in pass two is at most $`c^j`$ for

```math
                         c=(p_s n^{-8})^a .
```

Take $`c=0`$ if only endpoint rank tests are requested. These are sufficient conditions on extra families. A receiver-specific failure shared across all senders would require another estimate.

For any specified set $K$ of centers, expand by which subset $J$ is lost in pass one. Bound pass two **given all endpoints** before averaging over them. Then

```math
 \Pr[K\text{ lost}\mid C_0]\le
    \sum_{J\subseteq K} b^{|J|}c^{|K\setminus J|}
                  =(b+c)^{|K|}.                                      \qquad (9)
```

The event of having many good centers was never used as an independence condition. The same proof works if the two passes only have the indicated bounds for specified subsets. [Discard.lean](Discard.lean) proves this composition for arbitrary finite conditional weights, the subset union bound for reaching a threshold, and the rounding inequality.

Declare the trial bad if at least $k$ centers were lost. Otherwise delete all lost centers and the two sets of failed leaves inside each remaining center in the analysis. There are fewer than $k$ lost centers. Each remaining center has at most $`2a-2\lt s`$ deleted leaves, also for odd $s$. The surviving leaves are locally good and **every** ordered change between them in the optional family meets its rank conditions. One common set of survivors works through all prefixes. This is stronger than a distinct set for each query.

## Sharp cost of the certificate

Unconditioning on the coarse forms, the probability $`p_{\rm bad}`$ for this mask and mark satisfies

```math
       p_{\rm bad}\le 5(n+1)2^{-S}
               +\binom{p_z}{k}\big(\beta+(p_s n^{-10})^a
                                       +(p_s n^{-8})^a\big)^k .      \qquad (10)
```

Even $`a=\lceil s/u\rceil`$ makes the two fine contributions at most $`2^{-6s}`$ each eventually. For $`1\le k\le z`$ this gives $`p_{\rm bad}\le2^{-sk/2}`$ since $`\log_2 n=o(s)`$.

When $`\rho_n=\Theta(n)`$ the loss is more precise. Uniformly over every good $`C_0`$ the probability $p$ of center unusability alone lies between constant multiples of $`n2^{-s}`$ by [the chain estimate](chain.md). Thus exactly $k$ unusable centers already cost

```math
                \binom{p_z}{k}p^k(1-p)^{p_z-k}
```

in conditional probability, with the last factor $`1-o(1)`$. The coarse good event has probability $`1-o(1)`$. In (10) the coarse summand is absorbed since $`sk\le S`$, $`n\le n^k`$. It follows uniformly that

```math
        \log_2 p_{\rm bad}
           =-k(s-\log_2 n)+\log_2\binom{p_z}{k}+O(k).                 \qquad (11)
```

In particular, with $`k=z=S/s`$, the exponent is $`-S+O(z\log n)`$. If $`p_z=O(z)`$ it is $`-S+z\log_2 n+O(z)`$. This is the cost of declaring a trial bad by these tests. Counting all locally failed leaves as independent across a lost center would give a false tail.

## From one mask to one choice of constants

Take

```math
                   F=\left\lceil\frac{128(C+2)n}{sk}\right\rceil
```

independent outer trials, including independent common sequences. For one mask and mark the probability of at least $`F/16`$ bad trials is bounded by

```math
        2^F 2^{-sk F/32}\le 2^{-sk F/64}\le 2^{-2(C+2)n}.
```

There are at most $`2^{(1+C)n}`$ mask and mark pairs. Hence one nonuniform choice of every constant leaves fewer than $`F/16`$ bad trials on each pair. Even though injectivity uses the mark, no single good trial has to be injective on the span of all marks. For the assigned fixed mark it also suffices to union over $`2^n`$ masks. If all surviving leaves give the exact decision, strict positive majority by leaves within a center, centers within a trial and then trials is exact on either sign. Unusable locations may output arbitrary bits. The majority gates use no failure flags. Dense positive threshold tables cost $`O(Fp_zp_s^2+Fp_z^2+F^2)`$ binary gates for these final decisions.

Conversely, under the specified certificate, for every promised mask the first $`\lceil F/16\rceil`$ trials being bad has probability $`2^{-O(Fsk)}`$ by (11) and independence. To get an error estimate $`2^{-\Omega(n)}`$ **on that bad-trial event** for a union bound one needs $`F=\Omega(n/(sk))`$. This quantifies the limitation of this particular fixing argument. Correlations across masks, successful circuits even on failed certificates, or different rank criteria could avoid that requirement.

With constant redundancy the total physical leaf count for this method is therefore $`\Theta(nz/k)`$. Allowing only $`k=O(1)`$ costs $`n^{4/3+o(1)}`$. For $`k=z^{1-\epsilon+o(1)}`$ with fixed $`0\lt\epsilon\le1`$ it costs $`n^{1+\epsilon/3+o(1)}`$. Taking $`k=\lceil z/u\rceil`$ still permits $`O(nu)`$, and $`k=z`$ gives $`O(n)`$. A choice $`k=o(z)`$ forces loss relative to the $`O(n/S)`$ outer count even when the loss is subpolynomial. These statements hold along every growing subsequence in this scaling regime.

## What deletion means for a positive decoder

For incoming replies about one common message, each coordinate has two positive flags. A subrecord allows silence or just the correct value. Exactness demands just that value. At an exceptional coordinate allow either subset of the two flags, including both.

Encode an array of $`z\times s`$ bits along the $z$ axis, then the $s$ axis. Use one coded bit per leaf of the array of shape $`p_z\times p_s`$. Decode first along the $s$ axis inside each center. At each surviving center the inner decoder tolerates the fewer than $s$ deleted leaves. Each decoded position then has a subrecord guarantee, with exactness when surviving replies are exact. For each such position decode along the $z$ axis with fewer than $z$ arbitrary centers. This proves both guarantees. Every decoder sees its full array of flags. **Deletion is solely in the proof.** In particular no hidden test chooses the surviving centers or gates their replies. The distribution of errors need not be a product distribution.

Two price options suffice.

* For the [earlier product decoder](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags) choose $`b_0=\lceil\sqrt u\rceil`$, $`H=\lfloor\log_{b_0}(n^{1/3})\rfloor`$, $`z=s=b_0^H`$, $`p_s=p_z=(16b_0)^H`$. The decoder on each axis has the requisite tolerances. At $`k=z`$ the count $`Fp_sp_z`$ is $`n2^{O(u/\log_2 u)}`$.
* Using the [constant ratio decoder](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/decoder.md#correct-two-flags) at `51fcfb073`, take $`z=s=\lceil n^{1/3}\rceil`$, $`p_s=2^{64}s`$, $`p_z=2^{64}z`$. Its two guarantees are exactly the two above. At $`k=z`$ the count is $`O(n)`$. The two passes together cost $`O(p_sp_z\log_2(2S))`$ positive gates **for one complete requested array**, after delivery of its flags. This uses the cited candidate as a premise. The probability argument itself works for these lengths without any decoder theorem.

The message must genuinely be the same at all contributing leaves. A local image in a center basis depends on the center. Neither a rank test nor a decoder ensures that every sender has supplied an observation of the receiver's vector. A multistep relay reusing a bad intermediate for many channels also needs a separate reliability argument.

[deletions.py](deletions.py) checks the conditioning with coherent losses and endpoint-dependent path risks, and tests a small two-level linear code with silence and contradictory flags. It also checks the large-parameter inequalities for the constant-ratio lengths. These tests illustrate the mechanism and do not certify any implementation of the missing queries.
