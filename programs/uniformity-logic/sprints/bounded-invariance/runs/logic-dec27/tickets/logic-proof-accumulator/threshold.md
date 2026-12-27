# Joint budget test for consuming joins

**Candidate theorem.** This sharpens the [two relative failures](diagonal.md) at `dabee553c37fff233917e1b95f8c9664f4a84741`. One expression suffices even when the resource that is tight changes infinitely often. The upper conclusion is ordinary and also holds with a shared oracle. The lower conclusion is **only** a pair of oracle counterexamples.

Use the [same checked path, decoder, clocks and syntax](direct.md#definitions-and-result) with $`L=L(m)=\lceil\log_2(m+2)\rceil`$. Take nonnegative integer functions $r,U,j,S$ bounded by fixed polynomials and computable from $m$ in polynomial time and $`O(L^3)`$ work without an oracle. Require $`1\le r\le L`$. Write $D$ for arbitrary consuming producers with at most $r$ registers, $U$ raw bits and at most $j$ joins in which **both** operands have length greater than $S$. The other joins are unlimited within the clock. Take these as limits on successful paths with the usual discard on overflow. Write $`D_1`$ for their single-accumulator subclass. The two premises below use the original uncapped $`B_0`$ and $`A_{\rm fin}`$.

```math
 M(m)=\min\left\{r,\frac{Ur}{L^4},
                 \max\left\{\frac jL,\frac{Sr}{L^3}\right\}\right\}.
```

1. If $M$ is bounded, $`P(B_0)\Rightarrow P(D)`$ and $`E(B_0)\Rightarrow E(D)`$. These hold also relative to every oracle with the [charged convention](diagonal.md#models).
2. If $M$ is unbounded, there are two recursive oracles $X,Z$ with

```math
 P^X(B_0)\ \land\ \neg P^X(D_1),\qquad
 P^Z(A_{\rm fin})\ \land\ \neg P^Z(D).
```

The oracles may depend on the given functions. The second negative witness still uses only designated accumulators as receivers, just a growing number of them. These conclusions describe when the two implications to the **capped** classes hold for every shared oracle. The [modified diagonal](length.md) gives relative length-only failures above the same threshold. The unbounded case remains open for ordinary unrestricted targets, for both length and writing.

For example let $r=L$. An arbitrarily slowly growing effective allowance $f$ tending to infinity suffices for both relative failures with total raw length at most $`fL^3`$, **even requiring simultaneously** at most $fL$ joins in total and every donor of length at most $`fL^2`$. This simultaneous version uses the explicit witnesses below. Keeping the total raw length at $`O(L^3)`$, keeping the total join count at $O(L)$, or keeping every donor at $`O(L^2)`$ separately gives the positive implication. Take polynomially bounded integer allowances, or truncate a larger computable allowance at $L$ before using it in the construction.

## The upper implication

Take a fixed integer $`C\ge1`$ bounding $M$. At each parameter use the first applicable case. The choice is effective once $C$ is fixed.

1. If $`r\le C`$, use [the immediate buffer schedule](transfer.md#concrete-schedules) with one singleton per insertion. Even if every boundary has a full window of distinct names, only a constant number of intervals are present at a cut. This step uses semantic release on one authenticated path.
2. If $`Ur\le CL^4`$, buffer each string through length $`q=\lceil L^3/r\rceil`$. Form a new long piece only on first overflowing this size by insertion or short-short join. A piece uses two signed streams for its ends. Charge more than $q$ disjoint raw bits to each creation, giving at most $`U/q\le CL`$ pieces. A short partner of a long string may be folded into the relevant end. Concatenate lists at a long-long join.
3. Otherwise $`j\le CL`$ and $`Sr\le CL^3`$. Use the same method with threshold $S$. The total number of pieces created is at most $r+j$ since every creation increases the number of long strings and only a join of two long ones decreases it. This includes $S=0$.

In the last two cases the short buffers occupy $`O(L^3)`$ bits together. Stream metadata and index lists fit this too. The final permutation of $O(L)$ streams supplies the exact original raw word to the original forward decoder. This is the [bounded-join construction](../logic-proof-sweeps/joins.md#no-joins-and-a-bounded-number-of-long-joins) at `1bc5836b037bba3356a2cc6cb6c19d77accf68bc` with the threshold scaled by the register count.

One may use a separate globally sound producer per case with fallback on the other parameters. Simulate all original restrictions on successful paths. In the first case require the [complete frame checks](transfer.md#the-unrestricted-release) with the same specific path, parameters, case test, schedule and formula. Even when the original code in a frame is unsound, revealing a false output would require proof of a false compared formula. In the two direct cases the writer just invokes the original target on the proof for the exact compiler. Use one target with these branches. For $E$ use the same proof lengths existentially. No choice of correct bounds has to be made uniformly over sources.

### Common oracle in the upper proof

The direct cases preserve the query word, reply charges, resets and visited extents. For the constant-register case simulate the same charged production queries when checking ranks and generating the constraints. A partial literal at a cut can contain an unfinished oracle call. In addition to the ordinary truth data carry the **values of all already parsed argument bits**, including constants, by slots in their actual order. Keep partially parsed names and the argument count in the verified parser state. Count a name at argument completion. A used bit can leave the name window while its argument slot still carries the value. On finishing the atom, generate a truth wire equated to the oracle result on these ordered argument wires, using the two implication clauses with the atom and its negation. Use the atom's sign for the flag update. Reset the argument slots on completion and handle the empty word directly. Each row has room for the windows, flags and all partial arguments across constantly many interfaces. Each clause uses at most two adjacent rows, and even a whole argument lies within the enlarged squared arity and name bound. The proof of equivalence of falsity follows by the same wire copying, now with the oracle value on the very same tuple. The unrestricted release replays all calls. This also applies to the [fixed accumulator schedule](transfer.md#concrete-schedules), which has constantly many exposed intervals. Thus $`P^O(A_1)\Leftrightarrow P^O(A_{\rm fin})`$ for every shared oracle $O$ in this convention. The same argument works for $E$.

## Smaller banks for the lower implication

Choose any parameter $m$ with $a=L(m)$, including non-power-of-two parameters. Let $v$ be the largest nonnegative integer with $`1024v^4\le M(m)`$. Ignore parameters too small for what follows. As $M$ is unbounded there are parameters arbitrarily far out with $v$ arbitrarily large. Take $K$ the largest power of two at most $`r/(2v)`$ for $`v\ge1`$, requiring $`K\ge8192`$. Write

```math
 q=\lceil a/K\rceil,\qquad
 u=vq,\qquad t=vq,\qquad g=1\text{ or }v .
```

Use the [same source](diagonal.md#a-competitor-at-every-target-index) with these $t$ rounds and $g$ lanes, but place just **one bank of size** $u$ in each site. The key and vertex values still have $`h=8a^2`$ bits each. For large $v$, $`r/(4v)\lt K\le r/(2v)`$, $`v\le K`$ and $`u\le 2va/K\le2a`$. Current and previous banks fit cubic space.

Change the **bank order** to round, natural site index, lane, then within-bank position. Thus every round has $K$ groups of $g$ sites apiece, one site per lane. Use $gK$ donors to build the round in this order. Then consume the donors of each lane in permuted site order into its own accumulator, reusing the empty donors in the next round. The **path order** is still lane, round, permuted site, then within-bank position. A block continues to mean the $K$ sites in one lane and round.

The raw length and joins meet the following bounds.

```math
 \begin{aligned}
 gK+g &\le r,\\[0pt]
 gtK &\le 2v^2 a,\\[0pt]
 hu &\le 64 v^2 a^3/r,\\[0pt]
 gtKhu &\le 128 v^4 a^4/r \le U .
 \end{aligned}
```

The second line counts **all** joins and the third is the length of **each** donor. At least one of $`j\ge 1024v^4 a`$ and $`S\ge 1024v^4 a^3/r`$ holds. The former covers all joins, and the latter leaves zero joins of two long strings. In the simultaneous example above the same bounds fit both extra caps since $`M=f`$ when $`1\le f\le L`$, $`U=fL^3`$, $j=fL$ and $`S=fL^2`$.

Two implementation details matter at these scales.

- Replace the scale in each raw address by a canonical framed $m$. Use a common field of $12a$ bits per coordinate, sufficient for the polynomial in $a$ displayed above. Use $i$ and separate type prefixes as before. All active raw lengths still lie between $h$ and $`O_i(a^2)`$. No other parameter may address the same slice.
- With $K$ as large as order $a$, avoid taking time $K!$ to find the order. Guess a permutation on the path and verify the two-order property over all subsets, in $`2^K`$ times a polynomial in $a$, polynomial in $m+1$. Include the entire permutation in the **edge** addresses, in a canonical framed list of $`O(K\log(K+2))`$ bits. At the chosen parameter activate only one valid permutation's edge slice, choosing it by finite search when defining the oracle. Leave every other slice zero. A path with any other permutation cannot pass even the first required edge. Triple addresses use just the path index, actual key value and two vertex rows after the type and parameter fields. The decoder obtains $a$ from $m$ and the number of triples from the raw length divided by $h$. It needs neither the permutation nor the possibly cubic computation of the budgets. The choices of permutation and keys give a common typed proof on the two plantings. No header bits need be added to the raw word.

Use the exact same eligibility flags, elimination and finite stages of [the diagonal](diagonal.md#finite-stages), with the stage cap $`2^{Da}`$. Vary $m$ in the finite searches, enforcing all displayed size and implementation conditions. For each fixed active set and pair the argument below guarantees success for all sufficiently large $v$ and $a$. Thus searching successive $m$ terminates, without an assumption of monotone resource ratios. Skip small parameters in the candidate too, for example require $`v\ge1`$, $`K\ge8192`$ and the explicit size bounds.

## Counting pieces inside a block

The [two-order mixing](mixing.md#reading-off-the-two-bounds) uses the bank size only in the final charge for changes in the median membership string. With size $u$ the number of changes at each generation cut along the bank list is at most

```math
 b=4B/u=O(a/u)=O(K/v).
```

The number along the path list at each formula cut remains bounded by a constant $`c\ge1`$. Use one representative per site, the bank median. Keep the generation order and formula order of these same representatives.

Freeze after the first half of the representatives in generation order as in [the previous contradiction](diagonal.md#why-a-surviving-family-of-tests-rarely-detects-the-planting). Since $b$ may exceed $t$, the earlier count of partial rounds need not give **any** complete round.

That is why lanes are now interleaved **at every site index**. At most $b$ groups of $g$ sites are partial at this freeze. Each involves an internal change in the bank list. Thus at least $`tK/2-b`$ groups are wholly early and at least that many wholly late. Every lane has at least this many probes of each kind.

An early accumulator interval in formula order touches at most $2c$ lanes. Indeed no lane is wholly early, and each partially met lane contributes a path-order change to one of the two boundary cuts of the interval. Exclude all lanes touched by the at most $H$ accumulator intervals for a fixed finite set of positive descriptions with at most $H$ accumulators each. In the join-free case $H=0$. In the second case $g=v$ grows. At least half the lanes remain for large $v$. All their early sites lie in the $O(a)$ monotone pieces of the [frozen partition](diagonal.md#why-a-surviving-family-of-tests-rarely-detects-the-planting).

In each remaining lane at least $t/6$ blocks have at least $K/4$ early representatives. Indeed for large $v$, $`tK/2-b\ge 3tK/8`$, and a fraction $p$ of such blocks can supply in total at most $`tK(p+(1-p)/4)`$ early sites. Fix one of these blocks. Consider the **earlier** generation cut selecting just its first $K/4$ representatives. Their membership string in natural site order has at most $b$ changes by the subsequence rule, even though sites from other lanes occurred in between. Thus their membership in path order inside this block has at least $K/64$ changes once $`b\lt K/64`$.

For each frozen monotone piece that meets this block, its representatives selected by that earlier generation cut form a single interval of formula order before restricting to the block. They form either a prefix or a suffix of the piece. Any such interval gives at most $2c$ changes along the path list, by cutting at its two endpoints. Restriction to a block preserves the bound. Taking a union costs at most the sum of the changes. Since every selected representative of this block was early at the freeze and avoids accumulator intervals, at least $`K/(128c)`$ distinct pieces must meet the block.

Conversely no monotone piece can contain **any** whole block. Such a block lies entirely in the early region, and the same quarter-cut argument would require more than one piece, regardless of lane. Thus every block met by a piece is partial for the piece. There are at most $2c$ of these per piece by the same two-boundary argument applied to blocks. The number of incidences required is at least

```math
 \frac{g}{2}\cdot\frac t6\cdot\frac{K}{128c}
 \ge \frac{va}{1536c}.
```

Only $O(ca)$ are available. This contradicts arbitrarily large $v$ with fixed positive descriptions and clocks. In particular the argument charges a piece only a bounded number of times even when the blocks use **different** earlier cuts.

The bad-fraction estimate in [the diagonal](diagonal.md#elimination-or-diagonal-step) follows at the selected scales, with $`p=2^{Da}`$ still covering the composition and $`s=a^2`$ still paying for the query union bound. All eliminated descriptions have an actual false proof. Every surviving sound target has a single globally sound source in the claimed caps defeating all writers. This proves the two assertions.

## What the test distinguishes

For constant $r$, even unbounded string lengths can require superpolynomial **direct** simulation while the unrestricted writer implication holds. For growing $r$ the raw budget $`L^4/r`$ suffices for direct polynomial simulation and the joint test locates a relative writer obstruction above it. For instance with $r=L$, arbitrarily slow simultaneous growth above the raw, count and individual length scales suffices. The adverse argument uses polynomial choice padding and arbitrary release checks. It does not turn a statement about direct simulation into an ordinary impossibility for polynomial-time writers.
