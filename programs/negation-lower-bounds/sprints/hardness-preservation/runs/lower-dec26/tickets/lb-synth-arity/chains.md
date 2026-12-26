# Many thresholds on a real predecessor

[CHECK](https://github.com/amcnamara/research-complexity/blob/ce90c4963949c0cfc1a4a567bc6e05d23b1236ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-arity/review.md) confirmed the Boolean size implications of [equation (18)](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/result.md#the-quantifiers). The mixed basis of [COPY's separate extension](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/transfers.md#allowing-real-gates-and-many-thresholds-per-predecessor) permits real-valued nodes and arbitrarily many different threshold tests on one predecessor. This note gives an exact reduction **within** that basis, plus a bounded-range case reducible to the reviewed Boolean theorem.

## Accounting for the extra tests

A node costs one. Allow unary and binary coordinatewise nondecreasing real functions. A list gate can freely read any finite list of increasing threshold tests on preceding values and apply an increasing Boolean table with the two weighted endpoint conditions of [the conversion](span.md#definitions-and-a-sharper-parameter). These are cuts on one real at a time. The inputs to a table are Boolean. The output can have a final increasing threshold.

Suppose a list takes $L$ distinct tests on $p$ predecessors. Merge identical tests and subtract the contribution of constants. There is no bound on $L$ in terms of $p$. Restoring duplicate bits in the old rule gives the monotone formal table $F$. For the moment take $t$ as in [equation (2)](span.md#definitions-and-a-sharper-parameter) on the $L$ test results, with weights $`w_i\ge0`$ and real span $D$. One ordinary list of span $t$ and $`O(p+1)`$ additional real gates suffice.

Indeed, when $t=L$ use the full table. Otherwise normalize as in that proof, giving $`v_i\ge1`$, lower endpoint $A$ and span strictly below $t+1$. For each predecessor $y$ compute by **one** unary gate

```math
\sum_{i\text{ testing }y}(v_i-1)[y\text{ passes cut }i].
```

Add the $p$ answers by binary addition to get $R$. Now use $`L+t+2`$ free threshold positions on **that one new real value**, with cutoffs $`A+j-L`$ for $`0\le j\le L+t+1`$. Include each of the $L$ original tests once. [The table (3)](span.md#keep-one-position-per-signal) realizes the result. This construction uses descriptions and list positions for free, just as in the ordinary mixed model. Building a separate Boolean **node** per cutoff could cost more than the size bound allows.

## A smaller parameter from ordered levels

On one real predecessor, order the distinct nonconstant tests so their response is a prefix of ones followed by zeros. Let $`L_j`$ be the number on predecessor $j$. A level $q_j$ means the first $q_j$ pass. Let $`W_j(q_j)`$ be their total weight. Use the entire product of these chains, including combinations that do not occur together. Define

```math
T=\max\left\{\sum_j(q_j-p_j):
 0\le p_j\le q_j\le L_j,\quad
 \sum_j\big(W_j(q_j)-W_j(p_j)\big)\le D\right\}.
\qquad (6)
```

The levels are integers. Each difference is a contiguous interval of increments on that chain. Thus $`T\le t`$. **One may use span $`\min(t,2T)`$ at the same gate cost.** For example take one chain with increments $1,M,1,M,\ldots,1,M$ and $D$ equal to the number of ones, with $`M\gt D`$. Then $T=1$ while $t=D$. This example distinguishes the parameters only. One predecessor alone can of course be handled by a unary gate.

It suffices to prove the result for $`2T\lt L`$. Put $k=T+1$. Among choices of one interval, possibly empty, per chain of total length $k$, let $C$ be the minimum combined weight. Such a choice exists and $`C\gt D`$. Put $b=C/k$. For level $q$ use the cumulative score

```math
V_j(q)=q+Z_j(q),\qquad
Z_j(q)=\max_{0\le p\le q}\left(W_j(p)/b-p\right).
```

The correction $Z_j$ is nonnegative and nondecreasing, hence computable by one unary gate from the original real predecessor. For all level vectors $q$,

```math
0\le \sum_j\big(V_j(q_j)-W_j(q_j)/b\big)\le T .
\qquad (7)
```

The lower bound uses the endpoint $`p=q_j`$ in each maximum. For the upper bound choose maximizing $p_j$ and concatenate the corresponding intervals in chain order. A consecutive block of $k$ entries in that word still takes at most one interval per chain. It costs at least $C$. The total excess in (7) equals the length of the word minus its weight divided by $b$. Each successive full block contributes at most zero. The last partial block contributes at most $k-1=T$.

Consequently the new lower endpoint is $`A=a/b`$ and the new span need be at most $`D/b+T\lt 2T+1`$. Use $`R=\sum_j Z_j(q_j)`$ and the same single final list with span $2T$. The clipped table is increasing on **all** formal assignments because $F$ is. Its agreement with the original is needed only on prefix patterns, where (7) applies. This proof does not assume the incoming real predecessors are independent random variables.

## Which size conclusion follows

Write $d$ for the maximum of $`\min(t,2T)`$ over list gates, $s$ for the size and $m=3h$ for the slot input length. The same fixed host and graph and table assumptions apply throughout. The two routes have different premises.

1. **Arbitrary ranges.** On each draw the new circuit costs $`O((s+1)(m+s+1))`$ gates by sharing. Thus **if** the ordinary mixed-basis extension in [COPY's argument](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/transfers.md#allowing-real-gates-and-many-thresholds-per-predecessor) holds, then for some absolute $`c,\delta\gt0`$ and all sufficiently large $h$, $`d\le\delta h`$ implies $`\log_2(s+2)\ge ch`$ in the weighted mixed basis. This includes pointwise two-thirds mixtures with per-draw caps by exact replacement. The extra premise concerns the availability of real predecessors and their orders even at ordinary unit weights. [The verdict](https://github.com/amcnamara/research-complexity/blob/ce90c4963949c0cfc1a4a567bc6e05d23b1236ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-arity/review.md#coverage-and-priority) excludes the applications in `transfers.md`.
2. **At most $B$ attained values per real node on the whole slot cube, $`B\ge2`$.** Here the reviewed Boolean theorem suffices, with no mixed descent premise. For each circuit fix each node's sorted set of attained values. Represent that node by the bits saying it reaches each of its levels. Any cut is then a wire or constant. At a unary node each output bit is such a cut. At a binary node, for each output cut, scan the first argument's levels. For each level take the AND of its threshold bit and the cut on the second argument at the least level that passes with that first level, omitting impossible terms. OR these terms. This is exact because the binary function is increasing on the whole rectangle, including pairs of levels that never occur together. Each bit costs $O(B)$ ordinary AND and OR gates, hence each real node costs $`O(B^2)`$. Use this coding **on the original real nodes**. At each list gate use only the distinct tests after merging equal cuts on the finite ordered sets. There are at most $`B(m+s)`$ such tests. Run the construction above with each unary correction on a finite ordered set. Each correction has at most $B$ attained levels. Compute each needed comparison of their sum by a single positive Boolean threshold with repetitions on their level bits, using the nonnegative successive increments of the corrections and [finite rounding](span.md#two-ways-to-pay-for-the-auxiliary-bits). The sum itself need never be represented by all its levels. The final list is unchanged. Merging adjacent threshold positions or fixing constants cannot increase either $t$ or $T$. An interval of merged increments lifts to an interval of original increments of the same mass and at least its length. A subset lifts by choosing representatives. Hence total size is $`O((s+1)(B^2+B(m+s)+1))`$ and all new gates obey the asserted span cap. With $B$ a per-draw cap, (18) gives $`\log_2(s+2)+\log_2 B=\Omega(h)`$ for sufficiently small $`d/h`$, including the same pointwise case. In particular $`B=2^{o(h)}`$ is enough for exponential size.

A binary tree adding $m$ independent bits with powers of two as coefficients can have $2^m$ distinct values at its root. This explains the gap between the second route and unrestricted real ranges.

## Checks

[Chains.lean](Chains.lean) verifies the block estimate and (7) after multiplying by $C$, given the window hypothesis and the sums and maximizing choices from the concatenated intervals. The construction of the intervals, circuit implementation, and size implications are hand arguments. Both printed declarations passed with only `propext`, `Classical.choice` and `Quot.sound`. With [the pinned Lean 4.19.0 setup](obstruction.md#checks) run

```sh
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-arity"
python3 -B "$ticket/chains.py"
(cd ../math && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Chains.lean")
```

[chains.py](chains.py) enumerated all ordered chain lengths through five positions with increments from $`\{0,1,3\}`$, all integer spans from zero to the total, and additional alternating chains of length through 64. It tested 34,543 cases. In 1,628 cases $T$ improved on $t$, and in 24 cases even $2T$ improved on it. There were 492,338 checks of (7) and 3,005,626 comparisons at different base levels in the nontrivial span construction.
