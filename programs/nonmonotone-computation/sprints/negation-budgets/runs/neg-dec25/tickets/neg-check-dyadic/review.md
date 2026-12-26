# CHECK · Stopping early when removing a NOT

**Confirmed for the three assigned assertions.** I reviewed `neg-share-dyadic` at `beb89e357aac099794c7f572a173fb3024c848a6`, specifically the [score construction](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md), [price, (4)–(6)](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/price.md) and [stopping argument, (8)](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/coins.md). The same unpadded sequence gives both lower bounds. The simulation is unconditional. The hard family uses the external matching theorem identified below.

The source computes a single total increasing bit on independent inputs. These are nonuniform DAGs with free inputs, wires, constants and fan-out, charged binary AND and OR and charged unary NOT, at unrestricted depth. The sampler chooses the entire target circuit independently of the input. The NOT cap applies to every draw, and success is at least $`2/3`$ at each input. Only fair bits supply randomness in the last two assertions. Internal decoding costs, average success over inputs and mean NOT budgets fall outside this verdict.

**Independence.** I froze the adverse test and [prior exposure](../../results/neg-check-dyadic.json) at 06:34:02 UTC on 26 December 2026, then pinned the default sources at 06:37:15. All nine digests matched. I had reviewed eight earlier tickets in this run. My [earlier price review](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) already contained the three phases, rank sums and a level comparison. I knew the uniform ternary sampling problem and had seen related supervisor reports. The first assertion was familiar. My new tests included a strict boundary example and a separate proof for unbounded samplers by finding one chain for the entire tape law.

## Three equal choices

For a source of size $s$ let $r$ be the two-bit word of inputs to its NOT gates in topological order, most significant first, with leading zero padding if needed. Write $y$ for its output and $`t=2r+y`$. Each cut $`[t\ge 2a+b]`$, with $`b\in\{0,1\}`$, costs at most $`s+2`$ monotone gates. Freeze the NOT outputs to complements of the corresponding bits of $a$. Start with one for $`b=0`$ or the frozen output for $`b=1`$. Sweep the two positions backwards, combining the current result with the frozen NOT input by OR at a proposed zero and AND at a proposed one. At the first disagreement in forward order that input is still correct and settles the comparison. Earlier equalities transmit the result. A single frozen DAG serves the cut.

All three rows start at zero at position zero and end at one at position seven. On the pairs $`(1,2),(3,4),(5,6)`$, use the three cyclic rotations of `10`, `00`, `11`. At each internal position exactly two rows give the required parity. There is no fall between pairs, including the rotation from `11` to `10`. Each row has a single fall, at the start $b$ of its second run of zeros. If $a$ and $c$ start its two runs of ones, use

```math
[t\ge c]\ \lor\ \bigl([t\ge a]\land\neg[t\ge b]\bigr).
```

This costs at most $`3(s+2)+3`$ gates with one NOT. Choose one of the three rows uniformly. It does not require a finite fair-bit implementation of that choice.

## One sequence fixed before the sampler

**External input.** Use Cslib Frontier's [degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) at `377e003c2f0a2316cacab66131eab604dc40ad76`. It supplies degree-three bipartite hosts with $r$ vertices per shore where deciding perfect matching on all subgraphs needs $`2^{\Omega(r)}`$ monotone size. The hosts may be nonuniform. I checked the statement, [slot encoding](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L73-L134) and [HOST build receipt](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). I did not rebuild that library.

Take $`r=\lfloor m/3\rfloor`$. Give each left vertex three private edge slots, ignoring unused slots and trailing bits. Every string specifies a subgraph. The resulting matching predicate $f$ is total, increasing and of polynomial unrestricted size by ordinary bipartite matching. Conversely a monotone circuit for $f$ can read each occupied slot from the corresponding all-pairs variable and fix unused slots to zero. It then solves the promised problem. Counting input nodes and constants adds at most polynomial overhead. Thus for monotone minimum $M$, we have $`\log_2 M(f)\ge cm`$ for some $`c\gt0`$ and all large $m$. Only this deterministic lower bound and polynomial unrestricted upper bound are needed.

**Hand deduction.** Set $`m=2^\ell-1`$. Partition weights zero through $m$ into consecutive aligned intervals of length $`2^i`$ at level $i$. Clip $f$ to each interval by setting the value below it to zero and above it to one. All clips are increasing. The singleton clips cost polynomially many monotone gates. Propagate both signs through an unrestricted circuit by De Morgan's laws. On weight $j$ the negative literal at one position is the threshold of at least $j$ ones elsewhere. Gate the answer by weight at least $j$ and OR with weight above $j$. Ordinary prefix counts cost $`O(m^2)`$ per threshold, also handling endpoint weights.

Use the maximum over each whole level. For the clips $`f_I`$ let

```math
L_i=\log_2\max\bigl(\{2^{\ell^2}\}\cup\{M(f_I):\lvert I\rvert=2^i\}\bigr).
```

Eventually $`L_0=\ell^2`$ and $`L_\ell\ge cm`$. The product of the successive ratios telescopes, so some $`L_{i+1}/L_i\ge(cm/\ell^2)^{1/\ell}=2-o(1)`$. Put $`K=2^{L_i}`$. An actual parent $g$ attains the larger level maximum since it exceeds the floor. Both its children have cost at most $K$, while $`M(g)\ge K^{2-o(1)}`$ and $`m=K^{o(1)}`$. Hence $g$ is nonconstant and $`g(0)=0`$. If $v$ is the threshold for reaching the upper half, the three cuts of $`2v+g`$ are the lower child, $v$ and the upper child in order. Each has cost $`O(K)`$.

Take $`F=\bigvee_{i=1}^3 g(x_i)`$ on three disjoint blocks and $`V=\sum_i v(x_i)`$. The score $`2V+F`$ has seven nontrivial cuts. Even cuts count the three split bits. For the odd cut at $`2j+1`$, OR the three tests $`[V+g(x_i)\ge j+1]`$. The two child bits on block $i$ sum to $`v(x_i)+g(x_i)`$, so each test counts four available positive bits. All cuts together cost $`O(K)`$.

Writing $`C_j`$ for these cuts, take $`p=C_4`$ and $`q=(\neg p\land C_2)\lor(p\land C_6)`$. They encode $V$ in binary. Reuse $`\neg p`$ and $`\neg q`$ to select $`C_1,C_3,C_5,C_7`$ for the four respective values of $V$. This reads $F$ exactly with two charged NOTs. Choose an integer cap $`s=C(K+1)`$ for a sufficiently large fixed integer $C$. As $`\ell\to\infty`$, both $`n=3m`$ and $s$ diverge, $`n=s^{o(1)}`$ and $`M(g)\ge s^{2-o(1)}`$. No choice here depends on the bit cap or law.

## The error budget on completed prefixes

Fix a depth $j$ and set $`H=2^j`$ and $`e=\lfloor H/3\rfloor`$. Pad every earlier stop to depth $j$, retaining multiplicity. Let $S$ count completed prefixes. Their circuits have sizes $`u_i`$, NOT inputs $`r_i`$ (zero when absent) and outputs $`y_i`$. Write $`U=\sum_i r_i`$ and $`Y=\sum_i y_i`$ on these rows. Every wrong completed prefix contributes $`1/H`$ to the error. Even with perfect continuation, $`Y\ge S-e`$ on positives and $`Y\le e`$ on negatives. For mean size $u$,

```math
\sum_{i=1}^S(u_i+1)\le H(u+1).
```

This charges a rare large circuit at its full price for every completed prefix carrying it. Neither inequality conditions on stopping. With a cap $h$ and $`j=h`$ the cost inequality is an equality.

Start with three zero blocks. At each step leave earlier blocks fixed at negatives of $g$ and later blocks zero. Let $A$ denote $U$ before varying the next block. Test

```math
[U+Y+e\ge A+S].
```

The restriction computes $g$ as its true target. Each $`r_i`$ is monotone, so the test accepts all positives. Any false positive gives a new negative fixing with $`U\ge A+S-2e`$. If $`S\gt3e`$, three such increases exceed $S$, impossible even from initial rank zero. Thus **one fixed restricted test recovers the entire block**. This uses the same rows on every input. Overlap of individual error events is unrestricted.

The two odd cuts of $`2r_i+y_i`$ sum to $`r_i+y_i`$ and cost $`O(u_i+1)`$ by freezing. The threshold on their sum is constant across the chosen block inputs. It costs $`O(H\log^2(2H))`$ extra gates by [Batcher sorting](https://doi.org/10.1145/1468075.1468121). To see the bound, pad to $`2H`$ bits and merge two sorted lists by recursively merging odd positions and even positions separately. In each original list the number of ones in odd positions either equals the count in even positions or exceeds it by one. After merging, the two counts therefore differ by zero, one or two. Interleaving in descending order, odds first, only the difference two needs a swap. Compare disjoint adjacent pairs starting at position two, using OR and AND. This gives a merge of length $L$ in $`O(L\log(2L))`$ gates and the stated sorting cost.

Consequently, with an absolute constant $D$, at **every** depth,

```math
S\gt3e\quad\Longrightarrow\quad
M(g)\le D H\bigl(u+1+\log_2^2(2H)\bigr). \qquad (1)
```

**Bounded tape.** At its cap $`S=H=2^h`$ is indivisible by three, so the premise of (1) holds even for $`h=0`$. If $`H\ge s^2`$ the claimed bound is immediate. Otherwise $`\log_2(2H)\le1+2\log_2 s`$. Thus the loss against $`M(g)`$ in bounding $`2^h(u+1)`$ from below is at most a fixed polylogarithmic factor in $s$. This proves $`2^h(u+1)\ge s^{2-o(1)}`$ uniformly in $h$.

**Unbounded tape.** Let $T$ be the stopping depth. With $`u\le s^{1+o(1)}`$, for each fixed $k$ all $`0\le j\lt 2k`$ eventually violate the conclusion of (1). Hence $`S\le3e`$. The unfinished mass at depth $j$ is at least $`(2^j\bmod 3)/2^j`$. The same bound applies through $`(1-\eta)\log_2 s`$ for fixed $`0\lt\eta\lt1`$ by (1), though fixed depths suffice. Pairing depths $`2i,2i+1`$ gives two terms of $`4^{-i}`$. Thus

```math
\mathbb E T\ge\mathbb E\min(T,2k)
=\sum_{j=0}^{2k-1}\Pr(T\gt j)
\ge \frac83(1-4^{-k}).
```

Take the lower limit along the sequence and then let $k$ increase. This proves $`8/3-o(1)`$ even when the bit mean can be infinite. For equality in the limit, read pairs of fair bits and restart on `11`, using the other three values for the three rows. Each round costs two bits and succeeds with probability $`3/4`$.

## Independent stress test for the stopping claim

I also tried to avoid the completed-prefix argument by splitting heavy leaves across block tests. The obstruction is a **single chain** for all tapes. The following proof only needs approximate thirds.

Let $`\epsilon=1/m`$. On each successive negative restriction as above let $`A=\mathbb E r`$ at the start, with $r$ the random NOT input and $y$ the output. Suppose no negative filling increases $`\mathbb E r`$ by at least $`1/3-\epsilon`$. Then $`\mathbb E(r+y)`$ is at least $`A+2/3`$ on positives and at most $`A+2/3-\epsilon`$ on negatives.

Draw $`L=\lceil100(m+1)/\epsilon^2\rceil`$ independent circuits from the law. By [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830) for variables in $`[0,2]`$, the probability that the sample mean errs by at least $`\epsilon/3`$ anywhere on the block is at most $`2^{m+1}\exp(-L\epsilon^2/18)\lt1/4`$. By Markov's inequality the sum of sizes plus one per sample is at most $`4L(u+1)`$ except with probability at most $`1/4`$. A single list meets both requirements. Threshold its sum at the rounded-up midpoint times $L$, namely $`\lceil L(A+2/3-\epsilon/2)\rceil`$. The two odd cuts per trial and a quadratic-size counting network recover $g$ for $`O(L(u+1)+L^2)=s^{1+o(1)}`$ gates, contradicting its minimum. This list witnesses a deterministic circuit and need not be generated under any bit budget.

So one can fix a negative extension with the stated increase three times on one chain. Every tape has a nondecreasing rank bit on this chain. The three events of a rise at the respective steps are disjoint, each of mass between $`1/3-\epsilon`$ and $`1/3+2\epsilon`$. The residual mass is at most $`3\epsilon`$. Each stopped prefix determines its entire circuit and hence a single event or the residual category. At fixed $`H=2^j`$, eventually $`6H\epsilon\lt1`$. The residual then contains no completed prefix at depth $j$. Each rise event contains at most $`\lfloor H/3\rfloor`$ completed prefixes because the distance from $`H/3`$ to the next integer is at least $`1/3`$. This recovers the required tail and rules out saving bits by splitting a stopped leaf. It allows an arbitrary number of outputs of the sampler and arbitrarily uneven gate charges.

## Verification scope

* **Lean.** [Replay](replay.py) verifies the SHA-256 digests of the pinned [Dyadic.lean](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/Dyadic.lean) and [Schedule.lean](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/Schedule.lean), then checks both in an isolated directory. Their relevant results cover extraction from aggregate rank and error bounds, unfinished counts, votes and row falls. My [Stopped.lean](Stopped.lean) imports that exact Dyadic module. It models a single function from finite bit prefixes to an optional circuit row, with an output bit and a rank bit monotone under fresh-block extension. Only the first three coordinates of the block vector matter in the application. `rows` derives the aggregate bounds from pointwise completed errors. `full` obtains extraction at a fully stopped depth. `step` proves the truncated cost recurrence. Given those error bounds and the absence of extraction for $`j\lt2k`$, `mean` proves $`8\cdot 2^{2k}\le3B+8`$, where $B$ is total bits read up to depth $`2k`$, summed over all words of that length. Dividing by $`3\cdot 2^{2k}`$ gives the finite mean bound. Lean 4.19.0, Std, trust zero and warnings as errors passed. The printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`.
* **By hand.** The sampler-to-prefix probability interpretation, rank interface for actual DAGs, gate estimates, matching transfer, clipping, asymptotic inequalities, alternative sampling proof and passage to the limit are hand arguments. In particular the absence of a cheap extraction is supplied by (1) and the hard family. The Lean result alone gives no gate lower bound.
* **Finite controls.** [controls.py](controls.py) checked every unordered triple with repetition from the 93 eight-column rows with at most one fall. Of 138,415 triples, 45 passed, each assigning the three necessary falls to different rows. It checked 65,814 binary sorting inputs and all 64 inputs to the three-block source with $`g(x,y)=x\land y`$ and $`v(x,y)=x`$. On this example, take $e$ copies of each phase. Setting the new block to $`(1,0)`$ raises $U$ by $e$ and gives $`Y=e`$, a false positive at $`S=3e`$. With one additional exact positive row, every such test recovers the block. There were 585 restricted comparisons across depths zero through 17, including other negative prefixes and nonzero baselines. Nine capped rejection trees through 16 bits checked the total read cost and charged a rare fallback of size $`4^{2k}`$ after $k$ rejections. These checks test the strict boundary and accounting only. The small block has no hardness claim.

From the repository root run

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic
python3 -B "$d/replay.py"
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

## Comparisons and limits

[Morizumi, Theorem 2](https://www.kurims.kyoto-u.ac.jp/`kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2) counts falls for probabilistic circuits with coin inputs, also discussed by [Jukna, page 5](https://arxiv.org/pdf/2012.12798v1#page=5). An increasing target has no such falls. [Fathi, v1](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf) gives transcript comparisons in Lemma 7, rank and vote arguments in Theorem 9, Proposition 11 and Theorem 17, an interval argument in Theorem 30 and pairing in Theorem 47. I used the edition checked in my [earlier review](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) against the [manifest](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv). A fresh Zenodo fetch timed out.

The [earlier scalar construction](https://github.com/amcnamara/research-complexity/blob/8a3f769a31d621bcd1869125fb84b309f1337f4e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-coins/examples.md) and [fixed-success comparison](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-053558-budgets.md) explain the equal-choice upper bound. The [mean NOT comparison](https://github.com/amcnamara/research-complexity/blob/4a0c937bd5153da131b12da32fc07b18d552f45f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-mean/uniform.md) uses a different budget. Here even a one-row surplus matters, and the sample count in a fixed-margin argument can grow when the margin shrinks. Charging completed prefixes directly preserves the uniform dependence on $h$.

[Lumbroso, section 2.1, equation (3)](https://arxiv.org/pdf/1304.1916#page=7) gives the Knuth–Yao cost of generating a specified uniform law, yielding $`8/3`$ for three outcomes. The assigned sampler is free to choose its law. The main issue is why the gate bound forces the same shallow tails even for this freedom.

**Priority remains open.** I searched the shared program and history indexes, semantic and public searches, academic titles, citation and reference records and web sources for inversion complexity, probabilistic circuits and generation of discrete uniform laws. The two Morizumi entries, Knuth–Yao, the arXiv and DOI entries for Lumbroso and Jukna, and the Fathi DOI were queried. The S2AG CS snapshot of 10 November 2026 filters citing years to 2020 onward. Crossref-to-arXiv runs through July 2026 and arXiv metadata through 25 December 2026. Some vectors were stale, some reference lists empty and the Fathi DOI unresolved in the academic graph. No priority inference follows from these searches.

**Decision for reuse.** Both fair-bit bounds survive the tests under the assigned interface. No step in this check establishes a superpolynomial separation, a uniform compiler, or an internal random-input implementation. A separate test for the remaining size question would need to control the largest circuit on a rare fallback branch. An estimate only on its contribution to the mean cannot provide that control. No verdict here covers the other claims in the parent.
