# What the comparison can actually catch

Fix the planting $P$ and the paired cube $C$ from [the local lemma](packets.md). Use the [sprint machine](../../../../SPRINT.md#target-and-failure-tests). A rule sees the law and may inspect the comparison word, including for words never drawn. It cannot send a signal, create a new configuration or select several points of that word. The following controls are fixed machines, with indices in the same enumeration as the upper bound.

## Pay for a schedule before designating its points

Use [the all-target schedule](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/prices.md#charge-the-earlier-work) after [canonical recovery](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/recovery.md#make-a-literal-cut-at-the-previous-recovery-cost). On this profile the active mask rows are precisely the rows of positive weight, at most $`k=\lceil33Z/Q\rceil`$. Every comparison word on it has nonzero suffix. This follows from separation from the zero prediction for nonzero $P$, and from a genuine change for zero $P$. There is a common recovered planting on that profile, even on comparison words outside the list and even when several seeds describe the planting. Constant rows may be dropped.

The schedule uses the actual input from blank and verifies length. It pays for the read, recovery, exact preprocessing and comparison with every genuine negative on the profile. On a negative, put its match last. Every comparison input therefore reaches a point for **each** negative target. At the start of a comparison the literal strips have the target on an additional fixed track. For that target the initial state, relative layout, codes and used exterior through its match are common throughout the profile. The scan on a match rejects in $`O(kQ)=O(Z)`$ moves, eventually less than $`ZQ/(2^{24}i)`$ for its fixed index. The verified length convention and ordinary exact fallbacks on other words are inherited. A schedule may be very slow. All costs before the chosen point remain on the run.

For any summary select a most probable negative in each occupied value. On **every** input with that value designate the actual comparison against the selected negative. Use a fixed point on unused classes. This one rule is fixed before the draw. At least the sum of the selected probabilities qualifies. No part of the list, matrix or designated index is supplied to the machine.

## Dense rows can attain the label bound

The paired list has $2^H$ equally probable words and the $H$ label bits are distinct left endpoints of free pairs. The first $b$ label coordinates already give $2^b$ equally sized classes, for $`0\le b\le H`$. The schedule catches at least $`2^{b-H}`$. This conclusion still holds for matrices genuinely dense on the comparison profile.

For $`1\le b\le H`$ use $b$ unit rows on the first $b$ labels. Add to each row a linear combination of the pair sums of the $R-H$ **unlabelled** pairs. One such sum uses both endpoints. On $C$ each sum equals one. The output on the list is therefore the label projection plus a fixed offset. This matrix can be chosen after the cube and label positions are fixed and **before** selecting the representatives.

For each unlabelled pair choose its vector of $b$ coefficients independently and uniformly. For any nonzero combination of output rows, the coefficients on these pairs are independent fair bits. Even after an arbitrary complement of the coefficients in each logical row, with positive probability between one third and two thirds of the pairs have coefficient one, **simultaneously** for every such combination and complement. In fact with $U=R-H$ the failure probability is bounded by

```math
2^{b+M/Q}\cdot 2\exp(-U/18)=o(1)
```

by the fair sign estimate in [the parent](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.md#make-the-constant-part-small), since $U=\Theta(Z)$ and $b+M/Q=o(Z)$. Fix such coefficients. This gives full rank on the paired cube and at least $2U/3$ nonzero entries even modulo the known row parities.

At **any** paired target, pin fewer than $U/3$ literals. In at least one logical row two untouched unlabelled pairs must have different coefficients for the chosen nonzero combination. Otherwise one complement per row could make every untouched coefficient zero. Each pin touches at most one pair. Swap a one of one such pair with a zero of the other. This preserves every row weight, all the pins and even all $H$ labels, while changing the combination. The new comparison may be outside $C$. Thus the dense example behaves like a label projection on the draws while on the full profile each nontrivial combination needs $`\Omega(Z)`$ literal observations to certify at a paired target.

## Other conditional laws

For a law supported on $K$ distinct recoverable negatives of one profile, some common $`b\times M`$ binary matrix and the same fixed schedule catch probability at least

```math
\frac{1}{1+(K-1)2^{-b}} . \qquad (4)
```

For a uniform random matrix and any fixed supported word $x$, let $s_x$ count the supported words sharing its output. Each other word agrees with probability $2^{-b}$ by independence of the rows and a differing coordinate. Thus the denominator in (4) is the expectation of $s_x$. For any fixed matrix and probabilities $p_x$, the sum of the heaviest masses per output is at least $`\sum_x p_x/s_x`$, by taking the average in each occupied class. Convexity of the reciprocal and averaging over matrices prove (4). This allows biased atoms. For several profiles with common canonical recovery on each, apply the bound conditionally and choose the respective matrix on each profile.

In particular for $K\le2^H$ and $b\le H$ the lower bound is at least $`2^{b-H-1}`$. The law may even be fixed before choosing this adverse matrix. For the constructed list the dense construction attains the full $`2^{b-H}`$ and at $b=H$ catches every draw. Zero padding covers larger $b$. Hence a gap $`H-b=\Omega(H)`$ is necessary for exponentially small failure for every included machine with this bit budget and these recoverable profiles. The [upper bound](cover.md#sampling-against-these-tests) suffices at every such gap. For $H-b$ growing but sublinear the obstruction concerns exponential rate, not necessarily a constant failure probability.

## What arbitrary local rules can encode

For $1\le K\le2^H$ give a summary designer a set $T$ of $K$ distinct $M$-bit words. The single summary bit is membership in $T$. There are at most $`2^{KM}`$ such descriptions, using $D=KM$ bits before compression. The family of all such subsets is fixed before selecting the list. Afterwards take any $K$ list members as $T$. Computation and communication in this paragraph describe the **partition**, with no advice given to the decider.

There is a short deterministic public transcript, for **every** shift, on exactly the small block participants of [the prior protocol test](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/limits.md#summaries-that-preserve-the-product-argument). Let $f=M/w$ be their number. Start with the public candidate set $T$. Ask the participants once each in fixed order. At each step partition the remaining candidates by the next block. Rank the nonempty parts by decreasing size with fixed tie breaking.

* If the observed block is absent send a zero and stop with output zero.
* Otherwise send a one and the positive rank $r$ coded by its binary expansion preceded by one fewer zeros than its bit length. The leading zeros and first one specify how many more bits to read. Update to that part. After all blocks an existing candidate must equal the input.

When $s$ candidates become $s'$ we have $`rs'\le s`$, even with ties. Over the successful prefix the product of all ranks is at most $K$. Each success uses $`2+2\lfloor\log r\rfloor`$ bits including its flag. An absent response uses just one of the unused participants. The total is at most

```math
2f+2\lfloor\log K\rfloor\le 2M/w+2H=o(Z).
```

This covers the whole domain including nonmembers. Even a one-round version on the **larger** packets uses at most $g(H+1)=o(Z)$ bits. Each sends a first matching target index for its local projection or a sentinel. The transcript decodes all packets when possible and tests the assembled word for membership. Checking individual packet membership alone would allow false matches.

The one-bit partition makes a real fast cut possible on **all** of $T$. Use the [canonical literal recovery](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/recovery.md) at verified length. On the relevant profile preserve the strips and charge the entire exact verdict computation on separate workspace. Restore the head to a common offset on a delimiter with the decision in the control, then halt according to it. Use this actual pre-halt point on each comparison word, with an ordinary full-domain fallback elsewhere. On the positive membership fiber all words are genuine negatives, with the same rejecting control and scanned delimiter. The layout and codes there are fixed. No common behavior on the complement is needed for these witnesses. The machine never computes the summary or learns $T$. All earlier work, including the verdict, is charged. The final displacement can be zero.

The failure probability for this one-bit protocol can thus be at least $`K2^{-H}`$. For $D=KM$ this matches the order of the $D/Z$ term in the [family bound](cover.md#sampling-against-these-tests) at fixed index. With $K=2^H$ it is one. A fixed short transcript budget alone gives no guarantee when the protocol description may be chosen arbitrarily after the list is revealed. For a matrix, even its raw $bM$ bits fit the family count. This separates the number of outputs, the cost of a transcript, and the information in the partition itself.
