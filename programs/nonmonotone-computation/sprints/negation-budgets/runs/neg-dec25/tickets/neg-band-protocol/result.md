# A sharp threshold for restarting the ordinary DAG game

**Decision on the middle obligation.** There is a polynomial simulation on growing central bands when negatives have few ones among the possible reverse positions. For dense negatives, restarting with locally reconstructed words fails at **every** diverging width, already on a supplied gate game for a projection. This is a candidate obstruction to that method. Whether arbitrary DAG protocols admit a polynomial monotone conversion on some growing band remains open.

## What the rule allows

Take coordinates $`[N]=\{0,\ldots,N-1\}`$ for even $N$. Consider total monotone functions on those bits and $`r=H+1`$ consecutive layers starting at $`N/2`$, with $`1\le r\le N/2+1`$. The supplied deterministic ordinary protocol works on all positive-negative pairs. The output must solve the forward-difference game on the full product of the two band domains. The circuit may err outside the band. Sharing, proof overlap and circuit depth are unrestricted.

The [rule](threshold.md#the-rule-being-tested) may edit **either** word at genuine reverse differences, batch edits, forget them and choose summaries by arbitrary processing of the pair. On actual executions it can give any direct forward answer except at a designated coordinate 0. Returning 0 requires a forward exit from the supplied strategy on the permitted words or strictly greater virtual weight for Alice. At the first such weight crossing, each player must be able to reconstruct their own virtual word from their original input, the current node and the local transcript. The number of opening rectangles is at most $`M2^t`$ for $M$ possible opening nodes and local depth $t$. The lower bound allows the words to be genuine edits only on actual executions. The final monotone protocol must satisfy [local consistency](restart.md#accounting-convention) even at nodes the current pair never reaches.

## Universal cost within the rule

Fix $`R\subseteq[N]\setminus\{0\}`$ of size $`N/2`$ and $`0\le l\le N/2`$. Assume all negatives have at most $l$ ones in $R$ and every consistent ordinary reverse exit lies in $R$. With a fixed polynomial source size and logarithmic local depth, **every** such presentation admits a polynomial number of nodes with logarithmic local depth exactly in the regime

```math
r\log_2(1+l/r)=O(\log N).
```

This is an asymptotic statement about the whole class. A particular target can be easy outside this regime. [Proof for all widths](colors.md) · [Preliminary mask construction](restart.md) · [Lower bound with two edited words](threshold.md#necessity-including-protocols-that-edit-both-words).

* **Sufficiency.** Bob chooses one public coloring injective on his original ones in $R$. A reverse exit either exposes another position of that color held only by Alice or permits clearing the whole color. Alice checks the absence of ones on cleared colors. Bob checks injectivity and occupancy locally. Each clearing removes one of Bob's ones. After $r$ removals Alice is heavier. After $l$ removals the pool is exhausted. The source is still valid on the changed negative even if it left the band.
* **Cost.** Put $`h=\min(r,l)`$ and let $K,T$ be the source node count and local depth. The outer path takes $`O((h+1)(K+1)+\log N)`$ steps. The local cost is $`T+O(\log N+h)`$. For $k$ inner nodes and local depth $t$ the binary monotone conversion costs at most $`(k2^t+1)2^{t+1}`$. In this construction one common separator has size at most $`(K+N+1)4^T N^{O(1)}\exp(O(r\log(1+l/r)))`$. This includes selection and consistency checks. The coloring family is fixed nonuniformly. There is no random choice at evaluation time.
* **Necessity.** For $`f(x)=x_0\lor[|x\cap R|\ge l+1]`$, choose the [binary signed presentation (12)](colors.md#a-signed-source-with-no-escape-by-changing-tie-choices). On nested supports with a gap of $d$ and 0 as the only original forward position, every legal gate choice gives a reverse exit until all $d$ differences are edited. At crossing one player must name at least half. Fixing that player's input leaves too many possible sets of differences for a single transcript to cover. Choosing $`d=\min(r,\lfloor l/16\rfloor)`$ for $`l\ge16`$ forces $`\log_2 M+t\ge\Omega(r\log_2(1+l/r))-1`$. The example has a small monotone circuit by immediate simplification. A converter free to replace the supplied gate game evades this argument.

At the requested $`r=\lfloor\log_2\log_2\log_2 N\rfloor`$, the polynomial range includes $`l=\lfloor N^{1/r}\rfloor`$, while $`l=N/2`$ is excluded. At $`r=\Theta(\log N)`$ the criterion requires $`l=O(\log N)`$. In fact with this last bound on all negatives the same protocol works on the full cube by omitting weight comparison altogether and continuing until the reverse positions are exhausted. The guards and state count with $`h=l`$ are unchanged. This special case imposes no bound on density outside $R$.

## How much information can two players share?

For the [count-first presentation](threshold.md#necessity-including-protocols-that-edit-both-words) of the projection, at triple iterated logarithmic width, impose a cap $`0\le b\le r`$ on spurious forward positions of the virtual words throughout each opening rectangle. Final answer error is always zero. The minimum number of opening transcript rectangles is

```math
N^{r-\lfloor b/2\rfloor+o(1)}.
```

[Crossing two inputs](trade.md) proves the lower bound. [Explicit routing](routing.md) attains this exponent with logarithmic local depth. It may spend a polynomial factor more on other nodes and a long sequence of trials. It uses the projection's guaranteed answer at 0 for off-route consistency. With no cap the exponent is $`\lceil r/2\rceil+o(1)`$. Requiring all virtual forward positions to be genuine costs essentially the full $r$ in the exponent. This measures openings, and makes no lower-bound claim for arbitrary circuit size.

**A reproducible crossing.** Label six positions $`1,\ldots,6`$, take signs $`+,+,+,-,-,-`$, use modulus seven and take $`d=b=2`$, empty public set and signed sum $`\sigma=4`$ in the [local tests](routing.md#a-family-of-rectangles). Seven suffices for the six distinct labels in this example. The same name decodes the following two pairs.

| Alice | Bob | Alice adds | Bob clears | Common virtual support in the pool |
|---|---|---|---|---|
| $`\{4\}`$ | $`\{1,4,6\}`$ | 1 | 6 | $`\{1,4\}`$ |
| $`\{5\}`$ | $`\{2,4,5\}`$ | 2 | 4 | $`\{2,5\}`$ |

Cross the first Alice input with the second Bob input. They are still nested. The virtual words now suggest positions 1 and 4, both false. With $`N=12`$, four common filler ones and the distinguished forward bit, the weights are six and seven in all cases. The actual protocol validates slots before committing. The opening can still handle the crossed pair locally by returning 0. This is why reconstructing genuine edits along a path alone does not certify arbitrary virtual answers on the rectangle.

## Verification and next decision

From the checkout root run

```sh
T=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol
python3 -B "$T/check.py"
python3 -B "$T/colors.py"
(cd lean && for f in Local Cross Color; do ~/.elan/bin/lean "../$T/$f.lean" || exit 1; done)
node graph/github_math.cjs "$T"/*.md
```

* [Local.lean](Local.lean) proves `Restart.start` and `Restart.closed` for an abstract ordinary source and valid mask updates. The latter gives a genuine answer, a consistent successor with progress, or the weight exit with sound forward positions. Use each coordinate once in the count list.
* [Cross.lean](Cross.lean) proves `Opening.crossing` for disjoint witnesses and `Opening.fiber` for finite covers given the two hit bounds. [Color.lean](Color.lean) proves `Colored.dispatch`, `unique_factor` and `forced`. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the first five named results, and only `propext` and `Quot.sound` for the last two.
* [check.py](check.py) tests public masks on all 3,848 and 5,488 band pairs of the eight-bit examples at widths two and three, including off-route guards. It checks 716 nested pairs for each cap from zero through four on six coordinates, the products of the candidate local tests, and all partial replay subsets on covered pairs. Peak spurious counts were 0, 0, 2, 2, 4. [colors.py](colors.py) checks 82,818 guarded six-bit states including 4,227 weight exits and 2,607 exhaustion states. It tests 10,593 collision exits and 32,652 fresh-color moves, plus 816 forced negative factors and 153 ties through $`l=16`$.
* The probabilistic families, incidence estimates, packing, routing, asymptotics, circuit costs and assembly of the theorem are hand arguments. The scripts test components on finite examples. No independent review or end-to-end formal verification is claimed.

[Comparison and source pins](comparison.md) credit the one-sided coloring construction and distinguish the protocol model from the unrestricted middle question. A useful next test is whether local nodes can certify a forward step using only comparisons on the current block, with no need to recover the two edited words at any advanced stage. Simply skipping the last reconstruction still leaves the [penultimate-call obstruction](threshold.md#if-the-last-comparison-has-no-materialized-state) for one edit per restart.
