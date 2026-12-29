# Realizing ordered words at the reviewed price

**Candidate · circuit.** Any list passing [the missing-pair test (2)](variation.md#the-restriction-and-many-usable-pairs) for a matching has a physical realization in the reviewed WINDOW construction at the costs below. Conversely (2) is necessary on every increasing raw chain. Thus decoding imposes no further loss in the polynomial regimes considered here. We exhibit a single circuit attaining density $`\Omega((1+r)^{-3/2})`$ in the word count. The [first variation estimate](variation.md) bounded this density by $`O((1+r)^{-5/4})`$. The subsequent [square estimate (9)](squares.md) gives the matching upper bound $`O((1+r)^{-3/2})`$.

## The fixed decision

Use the [brief](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. For the entire labelled Lift2 ordered split host on $v$ vertices keep all constants, link trees, request order, matching and first-core singleton charge. Let $P=16v$, $`\ell=\log_2P`$ and $`L=\log_2\ell`$. Require acceptance of every superset of a coherent binary edge-address row and rejection of every subset of a word from common two-entry tables satisfying the vertex tests. Outside those two full closures the answer is free. Count each binary AND or OR and unary NOT once, including all complements, with free wires, input ports, constants and fan-out. Arbitrary depth and deterministic nonuniform choice are allowed. Use no lower premise for this construction.

Use [the reviewed decision](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md#a-single-selector) at its historical [seven-file pin](https://github.com/amcnamara/research-complexity/tree/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights). The later formal suffix is unnecessary. For integer $`16\le g\le\ell`$ this circuit selects the bin

```math
                  d=\lfloor|x|/g\rfloor,\qquad 0\le d\lt D,
                  \qquad D=1+\lfloor P/g\rfloor .
```

It uses the live leaf to enable the first $P-gd$ identity columns. All other logic is positive, covering the mask padding, tests, repeated trials and combining gates on the two full closures. We replace the entire selector up to the leaf flags. The rest receives exactly its original values on **every** raw input, including the last possible incomplete bin. The reviewed two projections and their original residual are unchanged.

## Exact synthesis on a prescribed list

This is the [Lift2 exact criterion and formula (3)](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md#exact-criterion) at `ced9308d926552ac8bc2299f93a186d533e376c9` specialized to a matching and the reviewed threshold inputs. See also the [supervisor application](../../reports/2026-12-29-070129-missing-pairs.md#opposite-test-with-many-missing-arcs) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca`. The different choice of words below removes the explicit header, covers the case where every position is paired, and allows every other direct arc to be retained.

Fix $D$ distinct increasing words $`w^0,\ldots,w^{D-1}`$ of length $k$ and a matching of forward pairs. For each pair no two list words may satisfy (2). Put $`N_j=\{i:i\lt j\}`$ minus the single forbidden predecessor if any. Using positive raw threshold signals $`T_b=[|x|\ge gb]`$ for $`0\le b\lt D`$, take the actual input $`p_j`$ to NOT $j$, and its output $`n_j`$, as follows.

```math
          p_j=\bigvee_{b:w^b_j=1}
                 \left(T_b\land\bigwedge_{i\in N_j:w^b_i=0} n_i\right),
                    \qquad n_j=\neg p_j .                           \qquad (6)
```

Use a separate positive computation for each $j$, sharing the raw table and the individual complemented outputs. In particular **do not reuse a flag containing the missing predecessor**. Every path from an omitted predecessor to this NOT input has another NOT internally. The decoder below has no edges back to these gates.

Induct on $j$ at bin $d$. A one in $`w^d_j`$ passes via the term $b=d$. A spurious term would have $`b\lt d`$, $`w^b_j=1,w^d_j=0`$. Lexicographic order forces a previous gain. No gain is in $`N_j`$, by the conjunction and the induction hypothesis. Hence the only previous gain is the missing first endpoint, contradicting (2) for $`w^b,w^d`$. This proves $`p=w^d`$ using all ordered pairs and allows arbitrary other losses.

After the selector form each actual live flag

```math
                      H_b=\bigwedge_{i:w^b_i=1}p_i
                            \ \land\bigwedge_{i:w^b_i=0}n_i .         \qquad (7)
```

Exactly $`H_d`$ is one. Both polarities are already paid. The raw threshold table costs $`O(P^2)`$, (6) costs at most $kD(k+1)+k$ gates with exactly $k$ NOTs, and (7) at most $Dk$ further binary gates. Use the original prefix ORs for padding. No inverse coding algorithm or external advice bit is used at evaluation.

In particular the [two reviewed full prices](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md) now suffice with an extra $`O(P^2+D(k+1)^2)`$ gates. With $`k=O(\ell)`$ the costs are

```math
        P^b 2^{37g+O(\sqrt\ell)}/g^2+O(P^3),\qquad b=7\text{ or }5.
```

At $`g=\lfloor\ell/128\rfloor`$ even the first is $`o(P^8)`$ since $`7+37/128\lt8`$. At every fixed $`a\gt5`$ use the second with $`g=\lfloor c\ell\rfloor`$ for $`0\lt c\le1`$ and $`37c\lt a-5`$. This gives $`o(P^a)`$ on every sufficiently large order. The size exponent does not vary with the growing matching.

## A large list without a separate header

Take $`k\ge 2r`$ and put the $r$ first endpoints before every second endpoint, for example in positions $`1,\ldots,r`$. Match to any $r$ distinct suffix positions in **any** order. For a uniform string $u$ of length $r$, set

```math
           Z(u)=\sum_{i=1}^r i u_i,\qquad
           \mathbb E Z=r(r+1)/4,\qquad
           \mathrm{Var}(Z)=\tfrac14\sum_{i=1}^r i^2\le r^3/4 .
```

By Chebyshev at least three quarters of the strings have score within $`r^{3/2}`$ of its mean for positive $r$. Choose the most populated integer value in this interval. Its level $U$ contains at least $`c_0 2^r/(1+r)^{3/2}`$ words for absolute $`c_0\gt0`$. For $r=0$ take the empty prefix. Append all free suffixes of length $k-r$. In the increasing list of these words, if distinct prefixes have their first gain at $i$ and no other gain, the score difference is $i$ minus the sum of the indices lost. With no loss it is positive, and even one loss makes it negative because each lost index exceeds $i$. Both contradict equality. Thus there are at least two prefix gains in every comparison of distinct prefixes. A comparison at equal prefix has no gain at a missing start. This proves (2) can never occur. The argument also works if unmatched coordinates are inserted freely, interpreting the level on just the ordered matched starts.

This construction spends the same order of redundancy as a header for a central weighted sum. The cost here is the count of discarded prefixes, including all rounding. There is no free header read. Choose

```math
       k=\max\{2r,\ \lceil\log_2 D+\tfrac32\log_2(1+r)+C_0\rceil\}    \qquad (8)
```

for a fixed $`C_0`$ with $`2^{C_0}c_0\ge1`$. Take any $D$ surviving words in order. Equation (6) implements them, so an increasing chain going through each raw weight realizes all $D$ words. In the range where the second entry in (8) dominates, this is $`\Theta(2^k/(1+r)^{3/2})`$ actual distinct words. For arbitrary larger $k$ the underlying list has that order of capacity, while the reviewed decision needs just $D$ of them.

## Keeping all the other direct dependencies

For $`r\to\infty`$, even two arbitrarily prescribed prefix bits can be extended to a word of $U$. After removing the prescribed positions there is a consecutive run of $`m\ge (r-2)/3`$ unused indices. The sums of $`\lfloor m/2\rfloor`$ distinct members of this run fill an integer interval of length $`\Theta(r^2)`$ centered within $O(r)$ of half the sum of the run. Indeed from the leftmost subset move the last index to its rightmost position one unit at a time, then the penultimate one, and so on. The difference between the extreme sums is $`\lfloor m/2\rfloor\lceil m/2\rceil`$. On the remaining unused indices choose a partial sum within $r$ of half their total by stopping at the first crossing, taking zero if empty. The two prescribed positions cause at most $2r$ deviation from their own half total. Therefore the entire central interval of radius $`r^{3/2}`$ is covered eventually.

With $`k=O(\ell)`$ there is room among the $D$ selected words to witness every pattern on every two positions, at most $`4\binom k2`$ witnesses. The suffix positions are free. Select these first and fill arbitrarily, then sort. Every NOT input takes both values. For every allowed $`i\lt j`$ some term in (6) with $`w_i^b=0,w_j^b=1`$ uses $`n_i`$ by a direct positive path and passes at its own bin. Thus the **only** missing arcs in this order are the prescribed ones. For instance one may use $r$ first positions and the last $r$ positions with a spare middle position, so consecutive pairs are all present and the order is forced. This last choice costs at most one extra NOT if a spare position must be added. The conclusion concerns the installed circuit, without assuming that an optimized implementation is constrained to preserve its arcs.

[Selector.lean](Selector.lean) checks a single selector step given the lex and missing-pair hypotheses, the score change and the decoder. [selector.py](selector.py) replays binary gates on small chains including incomplete final leaves. In a first trial using only the first and last surviving prefix for most suffix choices, some allowed direct paths were absent. Including both constant suffixes at **each** retained prefix gave the desired path set in the finite control. The two-position witnesses above are the general sufficient rule.
