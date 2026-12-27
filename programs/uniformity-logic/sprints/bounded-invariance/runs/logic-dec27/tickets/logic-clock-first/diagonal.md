# Hiding a first time from every proposed compiler

CLOCK · continuation of [the certificate construction](oracle.md). All parties use its single membership oracle. We complete the construction under $`\liminf g(x)/x=0`$.

## Stages and programs

Enumerate **unclocked** deterministic oracle programs $`D_i`$, $`i\ge0`$, that on a description $M$ and unary $n$ try to output a verifier and a unary bound. Include partial programs. A genuine compiler together with its map gives one such program by compiling and then evaluating. For any fixed input description the verifier description must be independent of $n$, and the time including both outputs must be polynomial in $`n+2`$. Even oracle-dependent compilation is allowed.

Against $`D_i`$ use the fixed blank machine $`N_i`$ which writes $`0\,1^i0`$, guesses at least one suffix bit and can end its guess on any such write. Each write takes one transition. A further reply transition accepts exactly on yes. Its possible accepting times are $`m+1`$ for the active raw words of length $m$ in column $i$. All control decisions can be made on the indicated transitions. The column prefixes are incompatible.

At stage $`s\ge1`$ target $`i=\nu_2(s)`$ and use $`d=2^s`$. Choose a dyadic $k$ with

```math
 k\ge\max(64,8d),\qquad k\gt d_{\rm prev} k_{\rm prev},
 \qquad \sum_{k\le\ell\le dk,\ \ell\ {\rm level}} w_\ell \le k/d . \qquad (2)
```

Omit the previous-stage condition at the first stage. Find the least such $k$ by doubling. For this fixed $d$ take arbitrarily large dyadic $X$ with $`g(X)/X`$ arbitrarily small, by rounding a good argument down to a power of two and using monotonicity of $g$. For $`k=X/d`$ the sum is at most

```math
 (1+\log_2 d)(2+\log_2 X+g(X))=o(k)
```

along a subsequence with $d$ fixed. Thus the search terminates without a convergence rate. Stage choices depend only on $h$ and $s$. This stage reserves the $`2^k`$ possible raw lengths $`2^k\le m\lt 2^{k+1}`$ in its column. The deterministic trial budget is $`T=2^{dk}`$. A later raw candidate has length strictly above $T$.

## A second finite requirement on the free bits

For each choice of earlier raw activations and all labels below $k$, simulate $`D_i(N_i,1^n)`$ through $T$ steps at every integer $`n\in[2^k,2^{k+1}]`$. Take all raw stages from this one onward inactive and every label at levels $`\ell\ge k`$ zero. The original even arrays at these levels remain visible. Include all probes before timeout and count query writes. Require that these trials

1. never query any candidate raw word at the current stage, and
2. never query an array address at levels $`\ell\ge k`$ with key $`Y_\ell`$, regardless of the label or position fields.

For any fixed earlier choices, the entire provisional transcript is independent of the current candidate suffixes and the future keys including the one at $k$. This is an **unconditional** assertion in the initial sampling law. The fixed choices in this argument are values, without any condition that they are consistent labels. A question of a specified raw length risks one candidate. Its probability of hitting is at most $`2^{-(2^k-i-2)}\le2^{-k^2}`$, since $`i\le k`$ and $`k\ge64`$. A question specifying a key at level $`\ell\ge k`$ has hit probability at most $`2^{-\ell^2}`$. No question has both forms.

Earlier raw and label choices number at most $`2^{7k}`$ by the bounds in [the stability estimate](oracle.md#stability-under-a-change-of-label). There are at most $`2^{k+1}`$ horizons and $T$ probes per trial. The stage failure probability is therefore at most

```math
 2^{(8+d)k+1-k^2}\le 2^{-k^2/2}. \qquad (3)
```

For any fixing meeting these requirements, replace the provisional oracle by **any** current and later raw choices and any labels from $k$ upward, keeping the earlier choices. A first difference in a deterministic trial would require a query to an activated raw word or a flipped cell. Later raw words cannot be written within the budget. Both other possibilities are excluded. Therefore each transcript through timeout persists. The earlier genuine labels do stay fixed as these raw choices vary, by [descending elimination](oracle.md#removing-the-apparent-circularity).

## Recursive simultaneous fixing

The two types of bad events are computable cylinders in a product of fair bits. The stage schedule is computable. Finite test limits bound all question lengths and branching, so one may enumerate the finite oracle coordinates and branches needed, without any efficiency condition. Sampling the even arrays by all but the last bit gives a computable product presentation. In particular a last-bit query may require the rest of its finite row. Include the whole row when bounding dependencies.

The sum of the bounds $`2^{1-7\ell}`$ for stability and (3) for hiding is less than $`1/2`$, even counting every integer index from 64 once for each type. There is a computable tail, for example bound each term by $`2^{-k}`$ at its own index $k$. The probability of avoiding all bad events **and** extending a given finite prefix is consequently a computable real. Enumerate the union for finite initial segments exactly and use the unconditional tail, with no independence assumption between events. At a prefix of positive such probability at least one binary child has positive such probability. Refine lower approximations until that is certified for some child and choose one effectively. A resulting infinite sequence cannot realize a finite bad event, because some finite prefix would then have zero remaining good probability.

Use this one recursive fixing throughout. There is no extra oracle for the samples or for the activation pattern. The probabilistic argument only proves that the computable choices can continue.

## A collision of entire observable oracles

Proceed by the stages in (2). After defeating an index, leave all later stages in its column inactive. Otherwise there is still no active word in this column. Run that stage's deterministic trials with the true earlier choices. The labels below $k$ can be calculated in finite time from the earlier raw stages and the fixed samples, with later choices provisionally absent.

If any trial fails to complete within budget, leave this stage inactive and retry that index on its later turns. A completed malformed output or differing verifier descriptions already violate the requirement and persist, so may be recorded as a defeat with no activation. Otherwise use the common verifier $V$ and the returned bounds, each at most $T$ by the writing charge.

For each of the $`2^k`$ potential activations at this stage consider the actual oracle on addresses of length at most

```math
 H=L(T)^2=(dk+1)^2\lt2^k .
```

Here $`d\le k/8`$ and $`k\ge64`$. Current and later raw words are invisible on these addresses. Earlier arrays, including those with levels below $k$ but long addresses, have fixed contents. An array at a level above $dk$ is also invisible since the next dyadic level is $`2dk`$ and its key alone has length $`(2dk)^2`$. For the remaining levels $`k\le\ell\le dk`$ all samples are fixed. **Only the labels can vary.** Their values depend on no later stage, since direct probes at those levels fall short of the next raw length and [their defining tests](oracle.md#removing-the-apparent-circularity) have eliminated future labels. Consequently the number of possible restrictions to length $H$ is at most

```math
 2^{\sum_{k\le\ell\le dk,\ \ell\ {\rm level}} w_\ell} \le 2^{k/d} \lt 2^k .
```

For a large separation, look only at $`2^{k/d+1}`$ activations starting at $`2^k`$ and spaced by $`S=2^{k-k/d-1}`$. Both $d$ and $k$ are powers of two and $`k\ge8d`$, so this is an integer sublist of the stage. Find two lengths $`m\lt m'`$ agreeing on the whole restriction, for instance by comparing label vectors. They differ by at least $S$. The test horizon $`n=m+1+S/2`$ lies in the trials. It is at distance at least $`S/2=2^{k-k/d-2}`$ from either potential first time. Its deterministic output is identical in both cases. At every word length at most the returned bound, a promised verifier asks only questions of length at most $H$. The same word therefore sees the same run and inclusive answer under both activations. This is a comparison of all inputs, without a bound on how many possible questions the verifier could cover over its words.

For an effective choice even on invalid programs, evaluate the checked bit at the common output. Enumerate the finitely many words through that bound and test acceptance within the required caps. Stop on a violation or repeated configuration, including the pending question. The state, positions and bounded pending word on a fixed input give a finite configuration set. The result agrees with promised inspection whenever the candidate is valid. This test is part of the recursive oracle construction and carries no polynomial-time assertion.

If the checked bit is one, activate the word at $`m'`$. Otherwise activate the word at $m$. The true first time is respectively $`m'+1`$ or $`m+1`$, so a promised candidate is wrong at $n$. This tests a discrepancy on the scale $`2^{k-o(k)}`$ along large stages, without requiring a common running-time degree. Mark this index defeated. No later activation or recomputed label can change the trial, that checked bit or the first time in the column.

## Quantifiers and cost

Each index has infinitely many turns. If it is never defeated, its column stays empty and a trial times out at each turn. For all the tested horizons, $`n+2\le2^{k+2}`$. For any fixed integers $`K,c`$, eventually $`2^{dk}\gt K2^{c(k+2)}`$ on those turns, since $d$ grows unboundedly. The persistent timeouts contradict a per-description polynomial on that **one fixed machine**. There was no list of proposed polynomial exponents. A huge but finite compilation cost fits the same argument.

Every raw decision is thus computable by finite work from the recursive samples and earlier decisions. Every requested label is computable by increasing levels from the raw choices, and decoding any address requires only finite indices. This proves recursiveness of the final common oracle. The [weak compiler](oracle.md#a-single-verifier-for-each-source) works there. No inclusive compiler works there. In fact the collision proof does not use strict increase of the defeated callers. The construction allows arbitrary deterministic preprocessing charged to the fixed description but supplies **no** truthful inspection reply to the caller.
