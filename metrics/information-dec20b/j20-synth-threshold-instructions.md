# Paying for the next private threshold

SYNTH · `j20-synth-threshold-instructions` · 21 December 2026 UTC · start `bc7e7a37f` · for TIMING `j20-timing-threshold-broadcast`

**Access check.** The statistical median construction used in [`ba121b18f`](j20-timing-workload-small.md#sequential-construction-from-private-medians) needs at most one paid broadcast bit between consecutive users. The next index can have many bits. Everyone computes it from the same public history.

Use the [`de60d37ac` serial schedule](j20-timing-serial-broadcast.md#communication-and-loss), free independent public tape, fresh independent population samples, one reply per user to the referee alone, and local privacy $`1/2`$ conditional on each public setting. Only the referee's public instructions are charged to the broadcast budget. The eventual signed threshold row arrives after all reports.

## Source and fixed cap

[Aamand et al., ICML 2025, §2 (2), pp. 13–14, Lemma B.1 and Theorem C.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=13) permit dependence on previous replies. In their statistical proof each query flips one chosen coin by randomized response on a fresh threshold comparison. Use the [Gretta–Price v1 Theorem 1.1 worst-case count and (1)](https://arxiv.org/pdf/2311.00840v1#page=4). The expected count of Corollary 1.3 alone would not justify the schedule.

Take $`B=2m+3`$ and put the original letters at positions $`2,\ldots,B-1`$ as in TIMING. For $`q=j/k`$, $`1\le j\lt k`$, $`k\ge2`$, each user privately keeps the letter with probability one half, substitutes position one with probability $`(1-q)/2`$ and position $B$ with probability $`q/2`$. This implements the population analogue of B.1 without announcing padding choices or rounding empirical multiplicities. Write $F$ for the original cumulative distribution function and $G$ for the padded one. At index $x$ the user applies randomized response to the padded comparison with truth probability $`e^{1/2}/(1+e^{1/2})`$. The probability $`p_x`$ of replying one obeys

```math
 G(x)=\frac{1-q+F(x)}{2}\quad(1\le x\lt B),\qquad
 p_x-\frac12=\lambda\left(G(x)-\frac12\right),\qquad
 \lambda=\frac{e^{1/2}-1}{e^{1/2}+1}.
```

Each reply probability for either bit lies between $`1/(1+e^{1/2})`$ and $`e^{1/2}/(1+e^{1/2})`$ for every input. Revealing the padding or response coins is unnecessary. At $`\alpha=1/(8k)`$ the two endpoints $`G(1)`$ and $`G(B-1)`$ lie on opposite sides of one half, each at distance at least $`1/(2k)`$. Thus even if all original mass sits at one letter, the monotone search on indices $`1,\ldots,B-1`$ has a crossing. Ties and jumps cause no difficulty.

Use target one half, coin tolerance $`\lambda\alpha`$ and failure $`B^{-2}`$. The capacity $`1-H_2(1/2-\lambda\alpha)`$ in bits is at least $`2(\lambda\alpha)^2/\log 2`$ by Pinsker. Thus a deterministic cap $`Q=\lceil C k^2\log B\rceil`$ suffices with a universal constant. On success the returned adjacent pair starting at $s$ gives
```math
 F(s)\le q+2\alpha,\qquad F(s+1)\ge q-2\alpha .
```

## Replay on paid slots

Fix the public search tape. Its next action, including whether it has stopped, is a function of the preceding coin outcomes. Allocate exactly $Q$ fresh users and one public bit just after each of the first $`Q-1`$ replies. The referee copies the reply into that slot. After a stop, remaining users reply zero and the same schedule continues. The referee alone uses the final reply. For example, with three slots for users and a stop after the first flip, the public string is that flip followed by zero. No decoder must distinguish a padding zero from a live zero by its value. The simulated state before the slot determines its role.

By induction every active user computes the same requested index as the original search, and the fresh user's conditional reply has exactly the requested coin law. This couples the active histories including termination, then averaging over the independent search tape gives the cited success probability. No reply is assumed visible for free. Neither the output cut nor a stop flag has to be sent. Thus one fixed-accuracy run uses $`O(\log m)`$ scheduled public bits.

Restart independently on each of the $`k-1`$ predetermined levels. Total users and public bits are respectively $`(k-1)Q`$ and $`(k-1)(Q-1)`$. Extra users send constants. With probability at least $`1-(k-1)B^{-2}`$, TIMING's grid decoder estimates every cumulative value to $`5/(4k)`$. Each signed row uses three such values, so after clipping to $`[-1,1]`$ its mean squared error is at most $`(15/(4k))^2+4(k-1)B^{-2}`$. At $`k=\lfloor c(\log m)^{1/6}\rfloor`$ for small fixed $c$, this reproduces the parent bound with $`O((\log m)^{3/2})`$ broadcast bits.

**Scope.** This is a hand deduction from prior search guarantees. The archive and primary check covered statistical median, noisy binary search and serial broadcasts. Before transfer TIMING was testing hashed prefixes in blocks. TIMING accepted the paid median implementation for comparison only. Their separate smaller broadcast construction, necessity, and schedules restricting the placement of public slots are outside this check. No independent verification, formal proof or novelty claim.
