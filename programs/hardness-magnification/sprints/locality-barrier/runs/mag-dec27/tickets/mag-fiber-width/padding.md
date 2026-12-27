# Why a common prefix need not predict the output

**Density · adverse test for (13).** There are valid free-decoder maps for which, on every seed, *any* affine transcript of depth at most $`m/(32r)`$ has negligible probability of predicting the output even with a separate list of $`m^3`$ guesses on each leaf. This includes transcripts chosen with knowledge of the whole map, the seed and the set of correctly accepted inputs. Indeed, the prediction probability on **uniform distinct inputs** is $`m^{-\Omega(\log w)}`$. As usual $`m=2^w`$ and $`r=2w-1`$.

The example has width $`2\binom m2+O(m^{3/2})`$. The extra functions can be deleted without losing either error guarantee. The result rules out deriving the hypothesis of [the multi-image bound](controlled.md) directly for all listed outputs. It leaves open a reduction that selects a sufficient subcollection, or an implication using a strict saving in the exponent of width.

## Add rare flags with many independent subfamilies

Use the two flags per pair of [the free decoder](upper.md) and also set

```math
b=2w,\quad N=bm,\quad M=2^{\lfloor3w/2\rfloor},\quad
a=\lfloor3w/2\rfloor-2\lceil\log_2 w\rceil,\quad
k=2\lfloor w/4\rfloor .
```

For sufficiently large $w$ we have $`2\le a\le r`$. Choose $M$ blocks $`T_i`$ of $a$ linear forms on the input so that any nonempty sum using rows from at most $`m/8`$ blocks has support on more than $`m/4`$ positions. In particular every such collection of blocks is independent. Choose all rows independently and uniformly to see existence. A prescribed nonempty sum is uniform, and a union bound on failure gives

```math
\sum_{j=1}^{m/8}\binom Mj2^{aj}2^{m+N/4-N}
\le (m/8)2^{3wm/8+m-3N/4}=o(1).
```

Fix such blocks and append the flags $`g_i(x)=\mathbf 1[T_i x=z_i]`$, with independent uniform $a$-bit biases drawn in the seed. They are nonaffine since their uniform means are $`2^{-a}`$. Each pair of these functions is independent on a uniform input, excluding equality and complements. Every added flag varies when only words outside a specified pair may change, by the support property. Thus none duplicates a pair flag up to complement. The support obstruction of [the direct sum test](obstruction.md) still applies when $`h+1\le m/8`$, since only that many blocks are used in its cancellation.

Keep both rejection rules of the free decoder and also reject if at least $`t=\lfloor w^3/8\rfloor`$ extra flags are set. For each fixed input, the new count is binomial over the biases with mean $`\mu=M2^{-a}\in[w^2,4w^2)`$. Its upper tail is at most $`\mu^t/t!\le(e\mu/t)^t`$ by counting $t$-subsets, hence below $`2^{-4w}`$ eventually. The original tail on any fixed distinct input is at most $`1/(4w)!`$. The sum is at most $`m^{-3}`$ for large $w$ and every collision still forces rejection. Each seed permits at most

```math
2^{8w^2}(M+1)^t\le 2^{w^4}
```

correctly accepted outputs. This charges the extra functions at the map, whether or not a redesigned decoder needs them.

## What an arbitrary restriction leaves

Fix **any** seed. In a nonempty transcript leaf let $H$ be the row space of its equations and $`h=\dim H\le m/(32r)`$. Delete at most $kh$ blocks as follows. If a nonzero combination using at most $k$ remaining blocks belongs to $H$, delete those blocks and repeat. The chosen combinations are linearly independent up to and including a hypothetical step $`h+1`$. They use disjoint sets of blocks, together at most $`k(h+1)\le m/8`$, so no nonempty sum vanishes. Thus this step is impossible. Upon termination every collection of at most $k$ remaining blocks has joint full row rank modulo $H$. No assertion is needed about independence from the *deleted* blocks.

Under the uniform law conditional on this leaf, the remaining indicators are therefore $k$-wise independent with common mean $`p=2^{-a}`$. Write $L$ for their number, $S$ for their sum, and $`\nu=Lp`$. We have $`w^2/2\le\nu\le4w^2`$ for large $w$.

In the expansion of the centered moment of even order $k$, singleton indices contribute zero. Each index with multiplicity at least two contributes an absolute moment at most $p$ since the variables are bounded by one after centering. With $`u=k/2`$, the moment is at most

```math
\sum_{j=1}^u\binom Lj j^k p^j
\le \sum_{j=1}^u \frac{\nu^j j^k}{j!}
\le u\,\frac{\nu^u u^k}{u!}.
```

The last bound uses $`\nu\ge u`$. Since $`k\le\nu/2`$, Markov's inequality yields

```math
\Pr[S\lt k]\le u(4eu/\nu)^u=m^{-\Omega(\log w)}.
```

Each predicted output with at least $k$ remaining hits specifies $k$ particular hits. Its probability is at most $`p^k`$. Thus on this leaf the entire list of guesses succeeds with probability at most

```math
u(4eu/\nu)^u+m^3 2^{-ak}=m^{-\Omega(\log w)}.\qquad (15)
```

The bounds are uniform over leaves. Average over the transcript, then condition on distinctness at cost at most two. If selected leaves covering a fraction $`f\ge m^{-o(1)}`$ of all distinct inputs had lists as in (13) with conditional failure $`\beta=o(1)`$, the success probability would be at least $`f(1-\beta)`$, contradicting (15). No union bound over transcripts or seeds is required.

The prediction obstruction concerns the unmodified output, including the extra flags. The original two flags per pair admit a local rejection cover for the collisions. They still do so after this addition. Neither (15) nor the separate word-support obstruction invalidates that route.
