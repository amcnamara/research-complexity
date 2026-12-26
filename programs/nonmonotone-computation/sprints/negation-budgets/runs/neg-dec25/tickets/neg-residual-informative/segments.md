# Forced segments near a fixed permutation

Take $`t=w/n\gg\ln n`$ with $`0\le w\le n^2`$. Throughout, $p$, $d$, $h$ and $k$ are fixed positive constant multiples of $`\ln n`$ up to rounding, with $`h\ge 1000(p+d)`$. We may take an arbitrarily large **fixed** ratio $`k/h`$. We use $p$ and $d$ from [the template bound](templates.md).

Fix a permutation $`\tau`$. Identify column $`\tau(i)`$ with $i$, so that the template is the loop set. Condition a uniform permutation $`\pi`$ on any prescribed partial permutation $P$ of at most $p$ pairs. Let $`F(R)`$ be an arbitrary fixed set of forbidden cells for each partial permutation $R$ of size at most $k$. We call $R$ eligible if

```math
|F(R)|\ge w/2,\qquad |F(R)\cap\tau|\ge h/2,\qquad
|\mathrm{rows}(R)\cap\tau^{-1}(\mathrm{cols}(R))|\le h/100.
```

**Claim.** The following joint event has conditional probability $`n^{-\omega(1)}`$ uniformly.

* Some eligible $`R\subseteq\pi`$ exists.
* Some permutation $`\sigma`$ using at most $`2d`$ edges outside $`\pi\cup\tau`$ avoids $`F(R')`$ for **every** eligible $`R'\subseteq\pi`$.

This includes a choice of witness made after seeing $`\pi`$. We first show how to select a useful forbidden set with incomplete information.

## Expose a small constant fraction of rows

Let $`\delta=10^{-5}`$. Reveal the pairs on $P$ and on a uniform random set of $`\ell=\lfloor\delta n\rfloor`$ rows sampled independently of $`\pi`$. The graph of revealed arcs has disjoint directed cycles and open directed paths, counting isolated vertices as open paths. Contract each open path to one vertex with a free incoming and outgoing end. The remaining permutation on these vertices is uniform. Each bijection of the free tails to the free heads gives exactly one completion. Cycles of exposed arcs have no free ends. Write $M$ for the number of open paths, at least $`n-\ell-p`$.

For an eligible $R$ in the reveal, take $`\lceil h/2\rceil`$ forbidden loops from $`F(R)`$ by a fixed rule. Seek an $R$ such that their vertices meet at least $`j=\lfloor h/6\rfloor`$ distinct open paths, and at least $`w/4`$ forbidden cells of $`F(R)`$ survive on free outgoing rows and free incoming columns. Select any such $R$ by a fixed rule and mark $j$ such open paths, one forbidden loop vertex per path. These choices use only the reveal.

For each $`\pi`$ in the joint event, this search succeeds with probability at least $`(\delta/2)^k/2`$. Indeed fix a witness $R$ and include its rows in the random sample. This costs at most the factor $`(2/\delta)^k`$ in inverse probability. After revealing $R$ and the pins, at most $`h/100+2p`$ vertices are internal to a path or in a cycle, by the last eligibility condition. Each open path contains at most two other vertices. Hence the number of distinct open paths meeting those forbidden vertices is at least

```math
(\lceil h/2\rceil-h/100-2p)/2
```

which exceeds $`0.24h`$. At this stage mark one loop vertex on each of the distinct open paths found. For each such path, only the two free ends can be involved in new joins. Each end is involved with probability at most $`\ell/(n-k)`$ since the whole permutation is fixed here. Thus with probability at least $`3/4`$ fewer than one tenth of the marked paths are touched. Also the pins and witness remove at most $`2(p+k)n=o(w)`$ cells. The expected loss from further pairs is at most $`2\ell |F(R)|/(n-k)`$. Markov gives probability at least $`3/4`$ of losing at most one quarter of the set there. Both requirements hold with probability at least one half. This proves the claimed lower bound on the reveal probability, with the stated slack.

## A deterministic constraint on the final permutation

Fix the successful reveal alone. On the uniform permutation of $M$ open paths, start at each marked vertex and follow arcs to the next marked vertex, allowing a return to the same vertex. Call these $j$ directed segments. They have disjoint arcs. Some unmarked cycles may not be visited at all. An arc corresponds to one original pair from a free tail into a free head.

On each segment start in the original graph at the specified forbidden loop vertex of the first path. Travel forward along $`\pi`$ up to but excluding the specified vertex of the next marked path, using the final arc into that vertex as well. This partitions the **departure rows** on the visited cycles into disjoint stretches. Each stretch contains every free arc of its segment. If the starting vertex cannot use its loop and no departure row in the stretch uses an edge outside $`\pi\cup\tau`$, then $`\sigma`$ must follow $`\pi`$ throughout. The first edge is forced. Each subsequent departure cannot use its loop because its column is already occupied. This argument also excludes a forbidden singleton loop. Hence at most $`2d`$ segments can contain any surviving forbidden arc.

## Counting the segments

Delete the $j$ marked vertices from the ground set for the moment. In the matrix on the other vertices there remain at least $`w/4-2jn\ge w/5`$ forbidden cells for large $n$. If the necessary condition holds, some $`r=\lfloor j/2\rfloor`$ segments avoid all forbidden arcs. Fix any $r$ of the starts, at a union cost of at most $`2^j`$.

The counts of intervening unmarked vertices after the $j$ starts, together with the number left on unmarked cycles, form a uniform weak composition of $`M-j`$ into $`j+1`$ parts. Indeed fix the induced permutation of the marks, then place distinct unmarked vertices in the ordered slots, and permute the leftovers. This gives $`(M-j)!`$ choices per composition for that induced permutation. In particular, given lengths and the induced permutation, the ordered lists are uniform without replacement.

Fix an arbitrarily small constant $`\eta\gt0`$. The probability that the selected $r$ segments have at most $`b=\lfloor\eta M\rfloor`$ intervening vertices in total is at most

```math
\binom{b+r}{r}\frac{\binom{M-r}{j-r}}{\binom Mj}
\le \left(\frac{e(b+r)j}{r(M-r)}\right)^r
\le (8e\eta)^r
```

eventually. Count possible lengths for those $r$ parts, bounding the remaining composition count by its value at zero used. The estimate uses $`r\sim j/2`$.

Otherwise these ordered lists contain at least $`\lfloor\eta M/4\rfloor`$ disjoint consecutive **pairs of unmarked vertices**, chosen at fixed positions given the lengths. At most one vertex per list is lost by pairing consecutively. Each chosen arc is distributed as a pair drawn without replacement from the unmarked set, jointly with all the others. The chance that all avoid the forbidden cells is $`\exp(-\Omega_\eta(t))`$, by the elementary estimate below. Thus the conditional joint probability is at most

```math
2(2/\delta)^k 2^j\left((8e\eta)^r+\exp(-\Omega_\eta(t))\right).
```

For any requested inverse polynomial choose $`\eta`$ small enough first, since $`r=\Theta(\ln n)`$ and $`k=O(\ln n)`$. Then $`t/\ln n\to\infty`$ handles the second term. This proves the claim. We used avoidance of **every** eligible set so that the successful reveal could select a different witness.

## Disjoint random ordered pairs

On $`N\sim c n`$ vertices for a constant $`c\gt0`$, let a set of directed pairs contain at least $`w/5`$ elements. Ignore the at most $N$ loops. Expose $`l=\lfloor c' n\rfloor`$ uniformly random disjoint ordered pairs for a sufficiently small fixed $`c'\gt0`$, ignoring any further pairs. Call the number of remaining forbidden arcs $v$. While $v$ stays above $`w/12`$, the next pair hits one with conditional probability at least $`w/(12n^2)`$ when $`N\le n`$. This bounds avoidance while the count stays high by $`\exp(-\Omega_{c'}(t))`$.

To bound a drop, take the original incident weights of vertices, counting both endpoints of every nonloop forbidden arc. Divide by $`2N`$ so all weights lie in $`[0,1]`$ with total $W$ equal to the initial nonloop count divided by $N$, hence $`W=\Omega(t)`$. A drop below $`w/12`$ consumes at least $`W/4`$ of these weights in the sampled endpoints. For a uniform set of $`2l`$ endpoints, the exponential moment of their weight sum at base two is at most

```math
\prod_v \left(1+\frac{2l}{N}(2^{w_v}-1)\right)
\le \exp(2lW/N).
```

Expand the product over selected vertices using nonnegative coefficients. Any $s$ specified vertices occur with probability at most $`(2l/N)^s`$. The second inequality uses $`2^z-1\le z`$ on the unit interval. Choosing $`2l/N\lt(\ln 2)/8`$ suffices for an exponentially small tail by Markov. This argument applies here with $`N=M-j\le n`$ and a fixed smaller fraction of the available pairs.
