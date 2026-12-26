# Two noisy counts suffice for unrelated random matchings

Fix the entire vector, the matchings and the required positions **before** choosing a restriction or a word. With probability tending to one over independent uniform matchings, the [simultaneous score condition](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/aggregate.md#model-and-scope) holds for **every** restriction, even in its [all-pivots variant](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/aggregate.md#all-pivotal-words-at-the-placement-scale). The proof gives $`F=\ln k`$ and any fixed $`0\lt\gamma\lt1/2`$. It uses no cyclic order. In the same regime [one observed block can be insufficient](one.md).

## Vector and deterministic hypothesis

Use the [bipartite construction](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/ranks.md#the-two-sets-of-blocks) with

```math
s\to\infty,\quad b=4s^2,\quad k=2b,\quad P=2b^2,\quad
r_j=b/2-3s+j,\quad 0\le j\lt s .
```

There are $b$ blocks of $b$ bits on each side. Write $`L_p,R_q`$ for their counts. At each index $j$ choose a bijection $`\pi_j`$ from left to right. Compare the two threshold outputs at rank $`r_j`$ of every matched pair. Keep both AND and OR, all unused thresholds, then duplicate. All threshold lists and comparisons preserve weight before duplication. Thus the map is increasing of mass $`2|x|`$ on the whole cube and arity at most $k$ per output. Prefix threshold tables and the binary comparisons use at most $`4b^3+2bs`$ positive gates with free fan-out. Require one copy of each OR, the single conjunction

```math
\bigwedge_{p,j} g_{p,j},\qquad
g_{p,j}=\mathbf1\{L_p\ge r_j\ \text{or}\ R_{\pi_j(p)}\ge r_j\}.
```

Call a word satisfying it high. A free present bit is pivotal if deleting it breaks a requirement. Repeated partners across indices are allowed.

Assume that for every power of two $`1\le h\lt s`$, left set $A$ and right set $Q$,

```math
\bigl(\forall j\ge s-h,\ \pi_j(A)\cap Q=\varnothing\bigr)
\quad\Longrightarrow\quad h |A||Q|\le C b^2 . \qquad (1)
```

Only indices below $s$ are used. This condition on empty rectangles is unchanged on reversing the matchings. We may increase $C$ to at least one.

**Independent permutations suffice.** For fixed sets and a single random permutation the avoidance probability is at most $`(1-|Q|/b)^{|A|}`$ by sampling without replacement. Thus the probability of any violation of (1) is at most

```math
s\,4^b\exp(-Cb).
```

Take $`C=3`$. This one choice of the list works simultaneously for all the words and restrictions below. The existence argument is nonuniform.

## Test lists and cost

Use

```math
w=\ln s,\qquad t=w^2/b,\qquad r=b/64.
```

Then $`tr=w^2/64\to\infty`$. Mark each free label independently at rate $t$ and replace marked bits with independent fair bits to obtain $Y$. A test passes based on $Y$ alone. Its score is one if it passes and its assigned requirement is high at the original word with at least $`tr/2`$ marked free present pivots. We need expected total score at least $`\beta P`$ for every high word with at least $`P/32`$ distinct free pivotal labels. On fair $Y$ the expected number passing must be at most $PB$ with $`B\sqrt k/(r\sqrt t)\le \exp(-\gamma F)`$. All copies below count toward both totals.

Use both orientations. In each, call the first side left, using inverse permutations when necessary. Keep only first-side blocks having at least $r$ free bits. To check one such block against index $j$, read its noisy count, including fixed ones. Accept within $`2w`$ of

```math
(1-t)r_j+t(z+n/2),
```

where $z$ is its fixed ones count and $n$ its free size. At true count $`r_j`$ this is the mean and the variance is at most $`bt/2=w^2/2`$. Hence the check passes with probability at least $`7/8`$. On fair observations it passes with probability $`O(w/s)`$ uniformly by the largest atom of a fair binomial on $`n\ge b/64`$ bits. No balance on fixed values is needed.

Fix a sufficiently large constant power of two $H$. Use distance from the top $`s-j`$.

* At distances at most $H$ make $b$ copies per kept block and index, checking just that block at the indicated index. Assign $`g_{p,j}`$ for the indicated block $p$.
* For each dyadic $`H\le h\lt s`$ use the band $`h\lt s-j\le 2h`$. For each right partner $q$ and ordered pair of indices $j,l$ in this band let $`p=\pi_j^{-1}(q)`$ and $`p'=\pi_l^{-1}(q)`$. Require distinct kept blocks $`p,p'`$. Check both counts at their respective indices and assign just $`g_{p,j}`$. Use the following number of copies for that ordered pair at $q$.

```math
D_h=\left\lceil \frac b h\sqrt{s/h}\right\rceil .
```

Copies can all be listed at a single free label of $p$. There is no requirement for that particular label to break the position. Each test has at most $`2b=k`$ queries and assigned support at most $k$. The two fair counts in a pair are independent even in a restriction.

The one-count contribution divided by $P$ is $`O(Hw/s)`$. There are at most $`bh^2`$ ordered pairs per orientation before copying. Since $`D_h\le 2(b/h)\sqrt{s/h}`$, the two-count contribution divided by $P$ is at most

```math
O\left(\sum_h h\sqrt{s/h}\frac{w^2}{s^2}\right)=O(w^2/s).
```

The sum uses $`\sum_h\sqrt{h/s}=O(1)`$. We obtain

```math
B=O(w^2/s),\qquad
\frac{B\sqrt k}{r\sqrt t}=O(w/s)=O((\ln k)/\sqrt k). \qquad (2)
```

In particular this meets the stated choice of $`F,\gamma`$. The constant can depend on $C$.

## Counting successful pairs

At least $`b^2/32`$ pivotal bits lie on one side. Use that orientation. At least $`b/64`$ blocks have at least $r$ such bits, since the others contribute at most $`b^2/64`$. Call these blocks active. Each has count exactly $`r_{j_p}`$ at a unique index and its right partner there has count strictly below that rank. All free present bits of $p$ break $`g_{p,j_p}`$.

If $`b/128`$ or more active blocks are within distance $H$ of the top, we have at least $`b^2/128`$ suitable one-count occurrences. Otherwise the active fractions $`\alpha_h`$ in the bands, measured against all $b$ blocks, sum to at least $`1/128`$. Choose $H$ large and a constant $`c\gt0`$ small so that

```math
\sum_{H\le h\lt s}\sqrt{2C/h}\lt 1/256,\qquad
\sum_{H\le h\lt s} c(h/s)^{1/6}\lt 1/256
```

over powers of two, uniformly in $s$. Some band satisfies both $`\alpha_h\gt\sqrt{2C/h}`$ and $`\alpha_h\gt c(h/s)^{1/6}`$, by summing the contrary inequalities.

In that band take $A$ to be its $`m=\alpha_h b`$ active blocks and $Q$ their set of deficient partners. **All the top $h$ matchings avoid this rectangle.** Both counts on any such cross pair are strictly below every top rank, contradicting the required OR if matched there. In particular $`h m |Q|\le C b^2`$. Write $`f_q`$ for the number of these active blocks using $q$ at their tight indices. The ordered pairs of distinct such blocks number

```math
T=\sum_{q\in Q} f_q(f_q-1)
\ge \frac{m^2}{|Q|}-m
\ge \frac{h m^3}{Cb^2}-m
\ge \frac{h m^3}{2Cb^2}. \qquad (3)
```

The last step uses the first bound on $`\alpha_h`$. Each pair is among our tests since a match at one index is a bijection. Both counts are exactly the ones checked before noise. The second bound gives

```math
D_h T\ge \frac{b^2}{2C}\sqrt{s/h}\,\alpha_h^3
\ge \frac{c^3 b^2}{2C}.
```

In either case each selected occurrence passes with probability at least $`3/4`$. The probability that fewer than $`tr/2`$ of its pivots are marked is at most $`\exp(-tr/8)`$ by the binomial tail. Subtraction gives expected score at least $`1/2`$ per selected occurrence eventually. Thus $`\beta=\min\{1/512,c^3/(8C)\}`$ works. This proof even permits arbitrary fixes, with the original $P,k$ retained.

By [iteration of the score](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/aggregate.md#iterating-the-count) the high event with $`P/8`$ or more distinct pivotal labels has log deficit $`\Omega((P/k)\ln k)`$ on the original cube. The new content is the test guarantee. Direct counting by conditioning on one side already gives this order for these bipartite comparisons.

[Partners.lean](Partners.lean) verifies the empty rectangle implication, (3) with an abstract bound on the product, and the band selection step. The random choice, budget and probability estimates are by hand.
