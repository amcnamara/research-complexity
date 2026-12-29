# Physical cost and the two full closures

Use the [ordered split comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Freeze the labelled four-regular graph, split link trees, order of requests, matching, fillers, constants and singleton charge at the first core vertex before choosing any circuit. Write $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Accept the full upward closure $U$ of coherent global binary edge-address rows. Reject the full downward closure $V$ given by common two-entry edge tables satisfying the vertex parities. One deterministic nonuniform bit, zero error on both sets, free gap. Count every physical binary AND, binary OR and unary NOT once, including input complements and all shared producers. Wires, fan-out, constants, inputs and depth are free.

A direct path goes from a NOT output to a later NOT input along a wire or through only positive gates. There is no intervening NOT. Prescribe a forward missing set $E$ on $n$ distinct endpoints in relative order, with at most two missing predecessors and two missing successors per position. Extra positions may be inserted anywhere and are incident with no prescribed omission. Use $`\lambda`$ and $F$ of [the word theorem](proof.md) on the endpoints. Adding free positions leaves both invariant. For $F$ shorten intervals to their internal endpoints. For $`\lambda`$ take a most frequent setting of the extra bits and project for one inequality, and insert arbitrary extra bits into a legal list for the converse. A newly inserted gain is allowed everywhere later. A drop at a new position has an earlier gain by lex order.

Let $`K_b(E;P)`$ be the minimum NOT count with these direct paths missing at size at most $`P^b`$, in some admissible order. For all sufficiently large host orders, uniformly in $`0\le n\le P/2`$, at the literal eighth power and **every fixed** $`b\gt15/4`$,

```math
\begin{aligned}
 K_b(E;P)&=\max\{n,\ell-L+\lambda\}+O_b(1),\\[0pt]
 \max\{n,\ell-L+F/30\}-O_b(1)
 &\le K_b(E;P)\le\max\{n,\ell-L+96F\}+O_b(1).
\end{aligned}                                                       \qquad (3)
```

These estimates still hold if every other forward pair must be witnessed on **one full raw chain** and every NOT input nonconstant. The necessary inequalities use the three lower premises below and apply at every positive fixed degree without the endpoint limit. The sufficient inequalities require none of those premises.

## One actual residual product

Keep induced packing, full fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree. Fix any physical decision of size at most $`P^b`$ on the [original residual](../l3-review-projections/review.md#lower-check-entirely-inside-the-projected-sets) $`X=U\cap Z`$, $`Y=V\cap Z`$, $`Z=\{F_-=0,F_+=1\}`$. Every full decision qualifies. Use the [actual placement and guard](../l3-prescribed-loss/application.md#necessity-on-one-actual-residual-product) at `75d865c44b96e2e608046921faf798bffad78fe4`, based on [hour seven](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd`. Let $`B=P^{\max(8,b)}`$, $`t=\log_2(2B+1)`$ and $`m=\lfloor\delta P/t\rfloor`$. With $H$ sufficiently large then $`\delta`$ sufficiently small, use one positive substitution of $m$ tasks of order $`\lceil Ht\rceil`$, one padding and one stem. Each task has positive circuit price above $B$. Simultaneous successes are in $X$, a single failure among successes in $Y$.

Record the actual $k$ NOT **inputs**, most significant first. They increase weakly in lex order with raw input, since the first changed cone sees fixed earlier complements. Start every task at its successful top. With the others held at current successes, write $l$ for the minimum success word and $h$ for the maximum failure word of a fresh task. If $`h\le l`$, clamping outputs to the complementary guess $l$ and folding recomputed inputs into the decision in reverse order by OR at zero and AND at one separates this task. The first mismatch is decisive and equality returns the actual decision. Each fold replaces one physical NOT with one positive gate. Shared positive gates cost one copy. This contradicts the price above $B$. Thus $`l\lt h`$. Save a success at $l$ and proceed. The old word dominates $h$, so the $m$ intervals $(l,h]$ are disjoint. Reverse the saved positives including the initial top.

A drop on this chain requires an earlier gain with a direct path to the falling input. After exposing all previous NOT outputs the other inputs to its positive cone can only increase. This argument permits arbitrary shared positive producers, raw bypasses and allowed paths. It gives joint legality for the missing graph of this implementation, hence for any prescribed subset of it. Even if we know only that individual pairs of $E$ have **no sole-gain witness** on the chain, the greedy matching lower argument still works. Joint legality for that larger set need not follow. The three-position example in [the proof](proof.md#why-separate-edge-tests-fail) shows the difference.

With the [full-depth score](../../../../CONTROL.md) equal to the indicator of the selected distinct words,

```math
 m=\Theta_b(P/\ell),\quad j=k,\quad\alpha=1,\quad
 W=(m+1)2^{-k}\le 2^{-F/30},\qquad
 \frac{\alpha(m+1)}{W}\ge (m+1)2^{F/30}.
```

No conditioning loss. The independent list bound supplies the estimate on $W$, while the number of intervals stays $m$. For genuine missing paths use $`W\le2^{-\lambda}`$ as well. Taking logs gives necessity in (3). The placement and all comparisons are on one decision and one product.

## One chain witnessing all permitted paths

Here is a strengthening of [the matching witness argument](../l3-prescribed-loss/witness.md) at `25a2a9f5b6e61e4f24f98fce80187b95a4efbbb6`. The argument works even for an arbitrary ordered missing graph. Write $O(i)$ for its missing successors. On $`k\ge1`$ positions start with a legal list of length $A$. Keep the most frequent setting of $`R=\{0\}\cup O(0)`$, change those fixed bits to one, and add the row with support $R$. This gives at least $`A/2^{|R|}`$ rows starting with one. Gains and drops between old rows are unchanged. The new row is contained in each.

For rows starting with zero, take all prefixes $`B_i=\{1,\ldots,i\}`$ for $`0\le i\lt k`$, including the empty set. Add for each $`1\le i\lt k`$

```math
              H_i=B_{i-1}\cup\{p:i\lt p\lt k,\ p\notin O(i)\}.
```

Group $`B_{i-1}`$ with $`H_i`$ by the first zero after position zero. Within a group the rows are comparable by inclusion. Moving to any later group or to $`B_{k-1}`$ first gains at $i$ and can drop only at an allowed successor of $i$. Across the two starting bits the gain at zero covers every drop because all later rows contain $O(0)$. Sorting and deduplicating therefore gives a legal list. This argument does not assume the omissions are transitive. An attempt to require each one to have all its missing predecessors set could lose an allowed pair across two successive omissions.

The comparison from $`H_i`$ to $`B_i`$ gains only at $i$ and drops at all later allowed targets. From $`B_{k-1}`$ to $R$ the only gain is at zero, witnessing all allowed targets of zero. The empty row and these rows give both values at every position. Keep these at most $2k$ rows and thin freely to any available size at least $2k$. Here $`|R|\le3`$.

## Full separator and prices

Take $`g=\lfloor c\ell\rfloor`$, $`c=\min(1,(b-15/4)/2)`$ and $`D=1+\lfloor P/g\rfloor`$. For $`n\lt10\ell`$ use

```math
            k=\max\{n,\lceil\log_2 D+\lambda\rceil+3\}.
```

Since $`\lambda\le n`$, $`k=O(\ell)`$. A longest list on $k$ has at least $8D$ words, and $`2k\le D`$ eventually. The preceding construction gives exactly $D$ words with all desired witnesses. For an explicit sufficient bound use $96F$ and the largest joint color class instead, with $F=O(n)$ since $`\log_2(1+e_I)\le e_I`$ and there are at most $2n$ arcs. No gate computes a largest class. It is fixed nonuniformly.

For $`10\ell\le n\le P/2`$ take $k=n$. A greedy independent set in the undirected missing graph has at least $n/5$ positions. Varying just those bits gives a legal list of length at least $`2^{n/5}\ge P^2`$. Thus $`\ell-L+\lambda\le n`$ eventually. Use $g=1$ and $`D=P+1\ge2k`$, still affordable after the factor eight. At this width use the positive test for width 16 since the resulting weight is exactly $P$.

Given the fixed rows $`w^0,\ldots,w^{D-1}`$ and raw weight $x$, use [Lift2 synthesis](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md#exact-criterion) at `ced9308d926552ac8bc2299f93a186d533e376c9`. With $`N_j`$ the allowed predecessors, set

```math
 p_j=\bigvee_{a:w^a_j=1}\left([x\ge ga]\land
            \bigwedge_{i\in N_j:w^a_i=0}\neg p_i\right).
```

A single physical complement per position is shared. By induction the row at $`u=\lfloor x/g\rfloor`$ is exact. Its own true terms pass, later ones fail by weight, and any earlier false positive is killed by an allowed gain. Make separate cones after the raw threshold table. Each hit forces a direct path because only that complement falls. Decode rows by conjunctions of the bits and complements, and take prefix ORs. This charges $`O(P^2+D(k+1)^2+k)=O(P^3)`$ gates through the padding controls. The flags feed no NOT input.

Use the [reviewed positive receiver](../l3-review-sharing/review.md#direct-receiver-and-literal-caps) at `32caac989876363cf7284d1ffa17d79a2432ab55` on pin `29430da2b56417c05437786e7d5366bf33cabd8d`. At port $(i,z)$ take column $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$ over the binary field with target $`e_*`$. Every coherent row sums to the target by cancellation and the singleton charge. Every superset retains that expression. On the other side the common table entries and one at the star annihilate every enabled column and evaluate to one at the target, including on all subsets. Enable the first $P-gu$ of $P$ extra zero columns by the prefix flags. Weight becomes $`P+(x\bmod g)`$ without changing span. The single positive test on $2P$ columns accepts and rejects correctly across the entire interval at arbitrary nullity, including both residual signs.

Using the compressed routing price with $`g'=\max(16,g)`$, total size is at most

```math
             P^{15/4}2^{g'+O(\ell/L)}+O(P^3)=o(P^b).
```

In particular at eight the leading exponent is at most $19/4+o(1)$. This proves sufficiency in (3). Without the path restriction take ordinary binary ranks of length $`\lceil\log_2 D\rceil`$ with $`g=\lfloor c\ell\rfloor`$. Each carry from $`2^a-1`$ to $`2^a\lt D`$ hits every later position from that digit. This full implementation escapes the entire class of requirements demanding even one direct omission, and gives $`\ell-L+O_b(1)`$ NOTs on all sufficiently large orders. This statement about the full raw chain does not prescribe which comparisons the residual extraction selects.

If the [recursive proposal](../../reports/2026-12-29-084629-nested-transfer.md#one-test-on-the-two-closures) at `9fbace4cc27b36a05b76b89b73d11edd3c6a6fad` holds, choose fixed $H$ then $`c\gt0`$ with $`3+1/(H+1)+2c\lt b`$ and $`c\le1`$. The same argument would cover each fixed $`b\gt3`$. That additional range is conditional on the proposal and is separate from the reviewed price used above.
