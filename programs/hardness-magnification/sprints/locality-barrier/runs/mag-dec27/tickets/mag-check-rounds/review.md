# Checking the advice cost of fixed rounds of pair readings

**Both directions confirmed under `cost`.** The sources checked are [the lower bound](../mag-charge-rounds/lower.md) and [the construction](../mag-charge-rounds/upper.md) in `mag-charge-rounds` at `d63c99bdb3e4552b416356b2bfd91a5a9acaab00`.

Let $`N=2^n`$, $`s=n^2`$, $`B=2^m=\Theta(n^4\log n)`$, $`L=N/B`$, $`t=\lfloor s/32\rfloor`$, $`T=Lt`$ and $`H=T\log(B/t)`$. Logs are binary unless marked otherwise. The inner class $Y$ pays one gate for each binary AND or OR, unary NOT and constant up to size $s$ on the address bits. Input references, wires, fanout and output designation are free. Let $`P_i`$ denote the projection to prefix block $i$. For integer $`1\le R\le B/2`$ define

```math
 D_R=\frac{H}{\log(2R)}+T\log\log n.
```

* **Necessary.** Every fixed schedule requires $`Q=\Omega(D_R)`$ arbitrary global advice bits even for recovery on $`\prod_i P_i`$. One may disclose $`o(B)`$ fixed sites per block, then read one endpoint per remaining fixed pair in its assigned round. The choices may use the advice, disclosures and all earlier readings across blocks. This allows no within-round dependence or other raw access.
* **Attainable.** Some schedule with zero disclosures uses $`Q=O(D_R)`$ block-local advice bits, each of arity $B$, with free deterministic processing. It gives the required fixed local index or absence lists of total width $`o(N)`$ on all tables. The decision follows for free or with the same total query order, arity $`O(B)`$, $`O(QB)`$ query pins and $`O(n/\log n)`$ query nesting.

Constants are uniform in $R$ for a fixed block scale. The upper claim includes choice of the pairing and schedule. The round count measures raw readings separately from query nesting.

**Prior exposure.** Before the pin I had reviewed the deterministic affine, depth, error, linear De Morgan, capped cut, balanced affine, menu, incidence projection, hybrid and direct mixing claims in this run. I knew the sparse and affine witnesses, head cancellation, projection lists and common completions. The hybrid paper mentioned an upper bound for a pair relaxation. That file was excluded from my earlier review. I did not recall this tradeoff. The frozen test targeted uneven schedules, advice shared across blocks and histories that might leak the unread sites. For achievability I tested correlated ambiguities, mask selection, short rounds, absence and final decision costs.

## Necessity

### A count that allows arbitrary histories

First suppose $`R\le n`$. For each block choose a largest round and set every bit outside its endpoints $U$ to zero. The density $`d=|U|/B`$ is at least $`1/(2R)`$ eventually. A block is active only in its chosen round. All disclosed sites are zero. We need a random support $`S\subseteq U`$ of fixed size $p$ such that all fillings on it are projected words, and for every fixed skipped half $`F\subseteq U`$,

```math
 \mathbb E\,2^{-|S\cap F|}\le e^{-p/6},
 \qquad p=\Theta(s\log n/\log(2R)).
```

Grant this for the moment. Use independent support seeds and order the blocks by their active rounds, breaking ties arbitrarily. Fix a hypothetical advice string $z$ and extend choices on impossible histories. Given any past history, the skipped half in the next block is fixed before seeing its seed. Earlier inactive readings in this block were all zero. Blocks tied in time cannot affect each other's choices.

I counted possible histories directly. At this block the number of continuations for a seed is at most $`2^{p-|S\cap F|}`$, since only those many patterns on the read sites can vary. Its mean is at most $`2^p e^{-p/6}`$ for each incoming history. By induction down the tree, the expected number of terminal histories for $z$ is at most the product of these bounds over blocks. Even if different branches use the same future seed, linearity of expectation suffices for summing the child counts.

For each fixed seed tuple there are $`2^{\sum_i p_i}`$ distinct tables. Each must have a distinct record consisting of its true advice and terminal history, by recovery on the product. Sum the terminal counts over all hypothetical strings, average over the seeds and cancel the number of fillings. This gives

```math
 1\le 2^Q\exp\left(-\frac16\sum_i p_i\right).
```

In particular $`Q=\Omega(H/\log(2R))`$. Conditioning the support law on the advice actually equalling $z$ would be unjustified. In the pinned proof the reciprocal class weight gives the same count because exactly the unread bits can vary in a fixed simulated transcript.

### Support law and the conditioning estimate

Take $r$ the largest power of two at most $`\max(1,\log n/\log(2R))`$. Use a binary affine permutation of the suffix to index $J$ bins, each with $r$ layers and $`M=B/(Jr)`$ sites per layer. Choose $J$ a power of two in $`(cs/4,cs]`$ making $M$ a square power of two. The two possible exponents let us choose the desired parity. Here $c$ is a sufficiently small fixed constant. Uniformly $`M=\Omega(n^2)`$ and $`dM=\Omega(n)`$.

Under a uniform invertible affine permutation any two distinct suffixes have a uniform ordered pair of distinct images. Thus the count of $U$ in a layer has mean $`dM`$ and variance at most $`dM`$. The probability a bin has any layer outside one percent of its mean is at most $`10^4r/(dM)=o(1)`$. Fix a permutation with at least $`0.99J`$ good bins. In every retained layer $j$ take a set $`A_j`$ of exactly $`\lfloor0.99dM\rfloor`$ sites from $U$. Their common density $a$ is at least $`0.98d`$. Together they cover at least $`0.97|U|`$. For any skipped half, the mean of $`u_j=|F\cap A_j|/|A_j|`$ is therefore at least $`0.47`$.

In each good bin use the uniform-start lazy grid walk in the source. I checked the four affine moves and their inverses against [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69). The nonlazy adjacency upper eigenvalue bound off constants is $`5\sqrt2`$ at degree eight. Laziness removes the negative-spectrum issue. With $`\lambda=(1+5\sqrt2/8)/2`$ and $`k=\lceil\log(300R)/\log(1/\lambda)\rceil`$ steps between visits, the transition on mean-zero densities has norm at most $`\epsilon\le 1/(300R)\le a/100`$.

Here is an alternative to the operator product in the numerator. Normalize after every layer in each of two calculations, with weights

```math
 g_j=1_{A_j}
 \quad\text{or}\quad
 g_j=1_{A_j}2^{-1_F}.
```

Use normalized counting measure. The respective means are $a$ and $`a(1-u_j/2)`$. If the last normalized density has norm at most $`3/\sqrt a`$, the incoming density differs from one by at most $`3\epsilon/\sqrt a`$ in norm. This also holds at the uniform start. Since $`\|g_j\|_2\le\sqrt a`$, the new mass differs from the weight mean by at most $`3\epsilon`$. It is at least $`a/2-3\epsilon\gt0`$. Before division the weighted density has norm at most $`\sqrt a+3\epsilon/\sqrt a`$. Dividing preserves the bound $`3/\sqrt a`$ in both calculations.

Condition on visiting every retained set in the bin. The desired expectation is the ratio of the two mass products, with the weighted product on top. Multiply over independent bins. Each ratio is at most $`(103-50u_j)/97`$. The product is at most $`e^{-p/6}`$ by $`1+x\le e^x`$ and the mean skipped fraction, where $p$ is the number of retained layers. This includes one-layer walks. The pinned sandwich argument also works since the averaging part has norm the geometric mean of the two neighboring weight means and the error costs at most $`\epsilon`$.

Each support consists of one site per retained layer. The conditional seeds can be taken uniform on the successful start and move strings, retaining multiplicities. Only the chosen paths and filling bits enter an inner circuit. Ignore the prefix and store per bin an enable, a starting site, $`4k(r-1)`$ move bits and $r$ data bits. These use $`O(\log n)`$ bits with an absolute bound on the number of chunks of length $`\lfloor\log n\rfloor`$ independent of $c$ and $R$. Indicators for all bins cost at most $`2J+O(\log n)`$ gates. For each chunk group those indicators by the full chunk value. OR within groups and combine at most $n$ group indicators per output bit for $`J+O(n\log n)`$ gates per chunk. The fixed permutation, modular steps, comparison and selection cost polynomially many gates in $`\log n`$. All negations and constants fit by taking $c$ small enough. There is no evaluation of the conditioning event.

### A floor at every round count

Here one parity suffices for the geometric step. For each block a random linear functional on the suffix separates the endpoints of each fixed pair with probability one half. Fix one splitting at least half the pairs and complete it to an invertible change of coordinates. Take a power of two $h$ between $`s\lfloor\log n\rfloor/512`$ and $`s\lfloor\log n\rfloor/256`$. Partition into slices of size $h$ by fixing high coordinates including that parity. At least $`B/3`$ endpoints belong to split pairs eventually. Some slice therefore contains at least $`h/3`$ such endpoints, all with distinct partners outside. Use them as heads.

Allow arbitrary head bits and exactly $t$ partners set to one, with all other positions zero. This is a projected word. For the slice take $w$ the largest power of two at most $`\lfloor\log n\rfloor`$. The same grouped lookup on $`h/w`$ high addresses stores the $w$-bit chunks at cost $`3h/w+O(n\log n)`$, including low address selection. Split the suffix into at most five chunks of at most $`\lfloor\log n\rfloor`$ bits and form all equality indicators in $`O(n)`$ gates using shared partial conjunctions. Each exception costs at most four conjunctions and one OR. With the parity, slice test and final selection the total is at most $`23s/128+o(s)`$.

If the blocks have $P$ heads in total, store the advice and just the $P$ readings of those pairs in schedule order. They determine the run by induction because the other sites are fixed. Only one bit is stored per such pair regardless of the chosen side. Hence

```math
 2^{P+Q}\ge 2^P\binom{\lceil h/3\rceil}{t}^{L},
 \qquad Q\ge Lt\log(h/(3t))=\Omega(T\log\log n).
```

For $`R\gt n`$ this dominates the first term. Otherwise half the sum of the two lower bounds suffices.

## Achievability

### Quantifiers and the first round

Work locally with a catalogue of live words of log size at most $`h=\lceil C s\log n\rceil`$, reusing the upper proof's notation. This holds for every $`P_i`$ by describing ordered gates with two references per gate and a designated output. Put $`u=\min(R,\lfloor n^{1/5}\rfloor)`$. Below a fixed large cutoff on $u$, including $`R=1`$, supply the index or absence and read arbitrary sides. This costs $`O(h)`$ with $`\log(2R)`$ bounded eventually in this regime.

In the large regime put $`\ell=\log u`$, $`b=\lceil B/u^{1/8}\rceil`$ and $`d_0=\lceil64h/\ell\rceil`$. Pair consecutive positions of a random permutation. Use the first and last $b$ pairs together in round one, with position set $Z$. Partition the middle $`M=B/2-2b`$ pairs in order into batches of size $`m_0=\lceil M/(u-1)\rceil\le B/u\le b`$, possibly shortening the last.

Choose the first mask list **before** the permutation. There are at most $`3^{2b}`$ partial prescriptions. For at most $`d_0`$ specified pairs each independent random mask succeeds with probability at least $`2^{-d_0}`$. The list size in the pinned estimate (5) suffices and has log $`d_0+O(\log B)=O(h/\ell)`$, at most $h$ eventually. For each fixed pair of live words differing in more than $`d_0`$ positions, the probability their difference is confined to $Z$ is at most $`(4b/B)^{d_0}\le2^{-4h}`$, since $`4b/B\le u^{-1/16}`$. Thus except with probability $`2^{-2h}`$ at most, all words agreeing off $Z$ have pairwise distance at most $`d_0`$.

Choose the canonical live word agreeing with the input off $Z$. The encoder knows it immediately. The reader knows it after the middle is reconstructed. A mask can expose one disagreement in each changed boundary pair, since at most $`d_0`$ pairs need prescriptions. Supply its index and $`d_0`$ padded bits reporting double changes in observed-disagreement order. This completes the first round's reconstruction at the end. Only the $b$ leading readings enter the middle computation.

### Exposing the order without bias

Fix a true live word and one mask, independently of the permutation. Expose the leading pairs and then the middle sequentially in the proof. The tail positions remain in the random pool. Do not condition on the encoder choosing this mask or on its success. All bounds must survive a union over at most $`2^{2h}`$ word-mask choices.

Group batches into phases of lengths one, two, four and so on, truncating as needed. After $j$ middle pairs the cell consists of live words agreeing on both sides of these pairs and on the leading readings. At phase start the $`p=b+2j`$ known sites form a uniform sample for this fixed mask. The phase has at most $p$ pairs, since before a phase of up to $`2^a`$ batches there have been $`(2^a-1)m_0`$ pairs. Use the first word of the cell as reference throughout the phase. Call a position active if the true word differs there.

The chance a fixed difference larger than $`D_p=\lceil10hB/p\rceil`$ avoids the sample is at most $`e^{-10h}`$. Union over word pairs, masks and phases. For estimates after phase start, stop at the first failed diameter check. This is determined by the exposed prefix. Conditional on a passing prefix there are at most $`D_p`$ active positions. If $`p\ge B/4`$ this is $`O(h)`$. Otherwise at least $`B-p-b\ge B/2`$ sites remain and at most $`2p`$ are drawn. The probability of at least $k$ active sites is at most $`(44eh/k)^k`$ by the binomial bound. Taking $`k=1024h`$ covers the union over all fixed words, masks and phases. The total number of active middle sites is therefore $`O(h\ell)`$ for a successful order.

### Testing replay with a different tail estimate

At each step in the analysis consider every still unexposed coordinate, including possible tail coordinates. Call it high if at least a $`1/u`$ fraction of the current cell disagrees with the phase reference there. At batch start mark positions with at least $`m_0`$ previous high steps in the phase. Freeze marks throughout the batch. Reset at each phase. Each fraction uses the true prefix during analysis. The reader can reproduce it after reconstructing the batch. Freezing the fractions themselves could charge a correlated surprise repeatedly.

A step with a low active endpoint retains less than a $`1/u`$ fraction of the current cell. These fractions for the true successive pair values telescope, and the cell never becomes empty. Thus at most $`h/\ell`$ such steps occur. Put $`D=\lceil10hB/b\rceil=O(hu^{1/8})`$. Before stopping the total disagreement probability over positions is at most $D$, by the diameter check. There are at most $`uD`$ high positions per step and at most $`MuD/m_0\le Du^2`$ marked at any batch start.

For an adaptive event count $X$ with total conditional event probabilities at most $V$ on **each path**, I used the following alternative to (7). With $`(X)_k`$ denoting the falling factorial,

```math
 \mathbb E (X)_k\le V^k,\qquad
 \Pr[X\ge2k]\le (V/k)^k\quad(k\ge1).
```

At a node with remaining budget $v$ and next event probability $q$, every child has budget $`a=v-q`$. The factorial increment when adding one hit to $x$ is $`k(x)_{k-1}`$. Induct on remaining steps, bounding the moment by $`a^k+qka^{k-1}\le(a+q)^k`$. On $`X\ge2k`$ the factorial is at least $`k^k`$. This permits stopping and does not need independence of hits.

* **High, active, unmarked.** For one coordinate these steps number fewer than $`2m_0`$ in one phase. At the start of the last batch containing such a step it had fewer than $`m_0`$ high steps. That batch adds at most $`m_0`$. If there are $`e_i`$ such coordinates just before the next draw, the chance of meeting one is at most $`e_i/b`$ because at least $`2b`$ sites remain. With at most $D$ active coordinates per phase and $`O(\ell)`$ phases, the path budget is $`O(m_0 D\ell/b)=O(h\ell/u^{3/4})`$. For $`k=\lceil16h/\ell\rceil`$ the ratio $`V/k\le u^{-1/2}`$ eventually above a fixed cutoff.
* **Collision.** One endpoint is active and the other active or marked. The chance at a draw is at most $`2D(D+Du^2)/(2b(2b-1))=O(n^{-7/2})`$. This uses $`h/B=O(n^{-2})`$ and $`u\le n^{1/5}`$. For $`k=\lceil8h/\log n\rceil`$ the total budget divided by $k$ is $`O(n^{-3/2}\log n)\le1/n`$.

Both tail probabilities at twice these thresholds are at most $`2^{-8h}`$. This gives the required orders simultaneously after the union bound. The smaller thresholds in the pinned proof also follow directly from its exponential estimate and the prescribed-step collision bound. In particular a single permutation works for all masks, even one subsequently selected using the entire word.

### From true histories to actual choices

Use independent policy entries indexed by pair number and **frozen** marks, preferring the uniquely marked side with probability $`1-\alpha`$, where $`\alpha=1/\ell^2`$, and otherwise using a fair side. On the true history, a collision costs at most $`\log(1/\alpha)`$ bits of negative log success probability. A noncolliding unmarked active endpoint costs one bit, since its partner cannot be marked. The other active pairs cost $`O(\alpha)`$ each. Multiplying the independent probabilities for this fixed history gives

```math
 \log(1/p_*)=O(s\log\ell+h/\ell+\alpha h\ell)
             =O(s\log\ell+h/\ell).
```

Here $`p_*`$ is a uniform lower bound for reading an active endpoint in every changed pair. A list of $`\lceil(2h+1)/p_*\rceil`$ trials covers all word-mask cases with positive probability. Record the policy index. Also record which observed disagreements have double changes. There are $`O(s)`$ such ranks among $`O(h\ell)`$ possibilities, costing $`O(s\log\log n)`$ bits by the binomial bound, including padding.

At batch start, earlier full pairs and the leading readings determine the same reference and marks as on the true history by induction. Make every choice before using any new reading. Agreement certifies both sides. Disagreement gives the observed change and the rank record resolves the other side. Ranks use only earlier disagreements, so the record can be interpreted before learning the final count. The reconstructed batch now supports replay of all its prefix cells. Finally use the known middle to finish the boundary pairs. On an absent input an extra advice bit selects a dummy reading policy and the absent label.

### Resource check

All advice digits are functions of one block, supplied in parallel. The local cost above the cutoff is $`O(h/\ell+s\log\log n)`$. When capped at $`u=\lfloor n^{1/5}\rfloor`$, $`h/\ell=O(s)`$. Otherwise $`\ell=\Theta(\log(2R))`$ in the large regime. Since $`Lh=\Theta(H)`$ and $`Ls=\Theta(T)`$, summing gives $`O(D_R)`$. The schedule uses at most $u$ rounds. Split rounds in advance and ignore the extra feedback to reach exactly $R$ nonempty rounds, up to $`B/2`$. In the bounded regime arbitrary subdivision also works.

Each fixed output list needs only $`h+1`$ bits. Every valid list determines its block exactly. To charge the optional final decision, merge groups of $`2^{\lfloor\log s\rfloor}`$ labels into the index of their concatenation in the corresponding joint projection, propagating failure. The domain is fixed by the tree. At the root success means the actual full input lies in $Y$. Each digit uses one query with $`O(sh)=O(B)`$ pins. All internal nodes combined cost $`O((L/s+1)h)=o(T)`$ digits. The advice layer plus these levels gives the claimed query nesting and total pins. This counts query inputs. It makes no efficiency assertion for the intervening free selector, replay or list computations.

## Coverage and replay

[Histories.lean](Histories.lean) formalizes products of finite seed sets, the adaptive leaf bound and the advice inequality given valid injective records for each seed tuple. It checks the scalar density update and product estimate given the norm and mass bounds. [Replay.lean](Replay.lean) proves the falling factorial and tail bounds, the last-batch exposure bound and exact recovery of the unobserved disagreements from their ordinals. The uniform letters in its finite process can represent a draw without replacement by taking the first two remaining sites in a fresh uniform permutation. The state contains the prefix and the remaining budget, with no further hits after stopping. Lean 4.19.0 reported only `propext` and `Quot.sound` for `earlier` and additionally `Classical.choice` for the other printed lemmas. The spectral input, application to the support distribution, circuit witnesses, existence of good orders and policies, replay induction and asymptotic costs were checked by hand.

[Finite tests](audit.py) use synthetic data. The exact walk check covered 924 skipped halves on four layers with 139 lazy steps between visits. In the history test, each of four advice strings gave a sum of $`13^3`$ terminal counts across seed tuples. Revealing a support before choosing the endpoints raises the one-block sum from 13 to 20. The factorial check covered all 16,384 binary event trees of depth three. A separate catalogue of 80 words and 64 first masks produced 2,880 suitable cases, all replayed exactly, with 3,312 double ranks in the middle and 960 on the boundary. The other 2,240 masks on their respective words failed the initial coverage condition. Every word had a suitable mask. The test checks the interface with a short final batch, without estimating the asymptotic policy list size.

Run from the checkout root with the adjacent mathlib build.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-rounds
python3 -B "$ticket/audit.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Histories Replay
do
  file="$PWD/$ticket/$name.lean"
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file") || exit 1
done
```

The spectral result above concerns expansion, with no advice or round claim. The earlier hybrid comparison used a head versus partner count with an ordinary gate budget. Here only sampled readings and advice carry information. I checked the primary grid statement, the program index and the academic index under the [survey DOI](https://doi.org/10.1090/S0273-0979-06-01126-8). The 2026-11-10 S2AG computer science snapshot has partial citation coverage, arXiv updates run through 2026-12-25 and Crossref links date to July 2026. Some local vectors were stale, and the survey's reference list was unavailable in that citation index. Priority remains open. The result concerns the two assigned resource statements only.
