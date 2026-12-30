# Two valid samples of one encoder give opposite answers on the test

Use the twelve supports in [the comparison of permissions](permissions.md) at `244eee068e3ab35dd8f17c074bf7aed5e84ae4fa`. Let $`\mathcal K`$ consist of all even combinations of these supports. There exists **one** binary encoder in the recipe of [the original rank control](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d`, with two possible samples of the same size $w$, both meeting the stated sparse guarantee, such that

* the first needs $`\Omega(N)`$ changes or shared positions on (25) by (27),
* the second transmits the signed maps on **every ordered pair in every coset of $`\mathcal K`$**, with the original separate parity lists, the prescribed odd maps everywhere and zero signed directions on the residual.

Both use the very same number of reserved positions, including repetitions. Both have complete exact payments with total width $O(NL)$. The residual circuits after pruning and the numerical factors may differ. This does not give the even maps **between** distinct cosets.

## Arrange two choices simultaneously

Pick one pivot $`b_i`$ in each $`F_i`$, including $`F_0`$. Use $`\pi`$ as in [the corrected sample](encoder.md#choosing-the-sample-in-the-original-construction) with the eleven nonreference pivots. Thus $`\pi`$ annihilates $`\mathcal K`$. Reserve two disjoint sets of $w$ outputs at the last layer. In the first set use $`g(\pi x)`$ as before, with independent random ordinary final forms $g$. In the second set distribute the twelve indices as evenly as possible and for index $i$ use

```math
                              g(\pi x)+x_{b_i}                       \qquad (28)
```

over the binary field. The last-layer operation needs at most twelve extra raw inclusions, still within the original constant allowance used for the example. Every such choice is a possible sample of trials and inclusion bits at an output gate. For $x$ of positive weight at most $N/L$ the unmodified trial $`g(\pi x)`$ is one with probability between $2/5$ and $1/2$. The deterministic toggle preserves the lower bound. The sample test therefore fails in either group with probability at most

```math
          2(\mathrm e L)^{N/L}\exp(-w/32)
```

by the same union bound counting both groups. This is less than $1/2$. If any first-group coordinate is zero on the true input cube, replace it with a raw bit outside all supports. This still annihilates $`\mathcal K`$ and cannot decrease the first-group weight on any true input. Every second-group coordinate is already nonconstant since its restriction to $`\mathcal K`$ reads a specified label bit.

Since $`w\le8n_0`$, at least $`112n_0`$ ordinary final outputs remain. For all nonzero padded words together, the probability that these alone fail to give weight $`32n_0`$ is at most $`2^{33 n_0}(4/5)^{112 n_0}\lt 1/2`$. Fix one encoder satisfying all requirements. The two groups are two possible samples with replacement.

## Spending the permits

Over any coset, changing by $`\sum_i y_i F_i`$ for even $y$ toggles exactly the output positions in (28) with $`y_i=1`$. Thus the sampled copies are usable together with the raw positions of the corresponding support. Orientation is relative to the chosen base of that coset. Each physical bit has both orientations, so changing its base value presents no problem. Each index in each list has at least

```math
       LK+\lfloor w/12\rfloor\lceil8N/w\rceil
            \ \ge\ N/2+2N/3-8N/w\ \ge\ N
```

copies per orientation for large sizes. Here $w$ grows and $`w\ge48`$ suffices. Use the first $N$ of these copies in the [identity input readings](permissions.md#repair-with-separate-lists) on the appropriate parity. The row and the column each know their own tuple and hence their own coset. This is a single choice of signed rows on the entire domain, paying for every position only once. The crossing of two cosets produces unconstrained even blocks, which is the first missing implication.

## A limitation of the small-support test under random sampling

For **any** fixed encoder with relative distance at least $1/4$, a uniform sample of $w$ coordinates with replacement has probability at most

```math
    (\mathrm e L/4)^{4N/L}(3/4)^w
```

of annihilating even one nonzero difference of weight at most $4N/L$. The first factor bounds the number of such differences by the weighted binomial theorem. The second is a bound for a fixed difference. This tends to zero in the stated range. Conditioning on the original sparse success event still gives a vanishing probability, since that event has probability tending to one by the original estimate. In particular the annihilation used above, with a word of weight $2K$, is atypical. The argument says nothing about the existence of joint directions for a typical list. It rules out transferring the obstruction by simply finding another such sparse invisible difference in each sample.
