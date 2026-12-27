# CHECK of lookup with a pathwise cap on table runs

**Verdict and scope.** Confirmed for both models in `sb-check-intervals`. I used the default 16-file source set of [the parent result](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-path-intervals.json) at `eda226422d428139976991bdf2aaa2f9cef40f40`, inspected with `git show` and checked against the pin digests. The question concerns arbitrary $n$-bit addresses $`x,i`$ and a binary table $V$ with $`h=2^n`$ cells. The answer is $`[x=i]V_i`$. Set

```math
D=2n,\qquad K=\left\lceil n/\log_2 n\right\rceil,\qquad n\ge2 .
```

The program reads all $`D+h`$ wires exactly once on every input and seed, one per layer with no jumps. The layer, state and seed choose a wire and its two successors. Count all control in maximum width over layers and seeds. The layer and gate descriptions are free. Each path has at most $K$ nonempty maximal runs of table reads. Public coins are independent of each fixed input and must give success at least $`2/3`$ on it. The deterministic computation must always be correct.

**Public coins.** Width $`\Omega(nK)`$ is necessary even for average success on a uniform common address and independent uniform table. The exact upper bound also works with no use of the seed.

**Exact deterministic.** Width $`O(nK)`$ suffices on the full domain. The public-coin lower bound applies to this model too. Thus both minima have order $`\Theta(n^2/\log_2 n)`$.

**Prior exposure.** Before the pin I froze my adverse test and disclosed twelve earlier reviews in this session, from the opening chain through noisy pair reads. I knew related table prediction arguments and had seen program materials, searches and earlier discussion of access order and width. I had no identified previous review of this precise interval budget. My test challenged the use of time as free storage, path merges, variable run endpoints and the cost of waiting at several address groups at once.

## A separate lower bound using shifted grids

### Restrict the table first

Fix a seed and a table. Mark a vertex if it queries an address wire. Keep both transitions there and only the actual reply at table queries. Every path from the source in this graph is realizable. Induct on the chosen edges. At any reachable prefix the next address query must be fresh, so either answer can be set without changing the prefix. The table is already fixed. This uses the full domain for $`x,i`$. We will impose equality only at decoding.

At a merge in the original program, for a fixed seed, the set of wires read so far must agree on the two paths. Otherwise the same state would have to finish with two different sets of remaining wires. More explicitly, choose any common suffix of the state graph. Its replies can be realized from either history one step at a time, since a first repeated query on either extension would already violate the rule on a completion of that prefix. Full consumption then identifies the same complement. In particular this creates no hidden source of control for a suffix. Our count also allows a merge to have different numbers of runs in its prefixes.

For this fixed table call a layer **active** if some reachable vertex is marked. I claim that the number of active layers is at most

```math
H=D^2\binom{W+K}{K}
\qquad (1)
```

at width $W$. I bound the layer count for each table separately. The set of times may change completely when the table changes.

### Choosing a grid separately for each path

Let $A$ be the set of address times on a path, using time zero for the first query. There are exactly $D$ such times in at most $`b=K+1`$ runs. For each $`0\le r\lt D`$ partition time into consecutive slabs by the labels

```math
g_r(t)=\left\lfloor\frac{t+D-r}{D}\right\rfloor .
```

Each slab has at most $D$ layers. An adjacent pair of address times $`t-1,t`$ can be separated only by $`r=t\bmod D`$. Since at most $`D-1`$ address times have an address predecessor, at least one phase leaves every address run intact. That path visits at most $b$ slabs containing address tests in this phase. Distinct runs can share a slab.

[Shifted.lean](Shifted.lean) proves this choice in `goodPhase`. Its `cover` theorem shows that if each phase captures the address slabs of all its eligible paths using at most $C$ slab labels, the whole family occupies at most $`D^2 C`$ address layers. One factor $D$ pays for phases and one for times in a slab. It does not require a single phase to work for all paths.

### Counting one phase with merges

At slab boundaries retain the reachable states. From a state at the start of a slab, all continuations agree on whether there will be an address test in the slab. Until the first such test every transition is forced by the fixed table. Give that state charge one if a test occurs and zero otherwise. Connect it to each distinct possible exit at the next boundary. A state of charge zero has only one exit. Add an uncharged terminal layer. The contracted graph has width at most $W$.

For each reachable vertex compute the **minimum** cumulative charge along a path to it, including its own charge. Use one incoming edge attaining that minimum. Keeping only vertices of minimum at most $b$ leaves a rooted tree, since the chosen parents have no larger minimum and depth strictly decreases toward the root. Every root path in the tree has charge at most $b$. Every charged vertex on any original path of charge at most $b$ survives, even if some other path through that vertex paid more. Only the count uses this tree.

Here is the tree bound. Let the width be at most $w$. For a path budget of zero there are no marked vertices. For a positive budget $u$, the total number of marked vertices is at most

```math
C(u,w)=\binom{w+u-1}{u-1}.
```

Remove any initial uncharged unary segment. If a mark remains, count its root and order its children by decreasing last depth occupied by their subtrees. Child $j$, numbered from zero, has at most $`w-j`$ available width at every depth it uses. Each preceding sibling occupies at least one vertex there, since the siblings start together and edges do not jump. The subtrees are disjoint after the predecessor choice. There are at most $w$ children. For $`u=1`$ the root is the only mark. For larger $u$ the inductive bound is

```math
1+\sum_{j=0}^{w-1} C(u-1,w-j)
=1+\sum_{v=1}^w \binom{v+u-2}{u-2}
=\binom{w+u-1}{u-1}.
```

[SlabTree.lean](SlabTree.lean) verifies the child width charge and this recurrence for ordered depth profiles, with arbitrary finite fanout, unary waits and early termination. A finite rooted tree supplies a profile by listing its vertex counts at each depth and sorting its children as above. The count for $`u=K+1`$ is $`\binom{W+K}K`$. The charged states supply the slab labels required by `cover`, proving (1).

### Eliminate the original clock

Use the **full** fixed-table computation for replay. At each active layer there are at most $W$ states. Compose every intervening stretch of inactive layers into the following active layer. A stretch is a fixed state map on its reachable inputs because it uses only table transitions. Thus from each old state the next row needs only a coordinate in $`[n]`$ and two successor labels. On a common address both copies of a coordinate agree. A table gate in an active layer has a fixed successor and can use a dummy coordinate with both successors equal. Use arbitrary defaults at unused states. Absorb the last inactive stretch into the output map.

Name states in each layer by $`[W]`$ and the initial one by $1$. Pad the description with identity rows to exactly $H$ rows. These are auxiliary descriptions of answer vectors. They need no original times and are subject to no program read constraint. The number of possible descriptions for the fixed seed as the table varies is at most

```math
M=2^W(n W^2)^{WH}.
\qquad (2)
```

In particular the layer number could encode information about which skip was taken. The composed maps account for all effects of that information.

### Success and growth

Draw a uniform common address and an independent fair table. Fix a seed with mean error at most $`1/3`$ under this law. This averaging works for an arbitrary public tape. At least a fifth of tables have diagonal answer vectors at Hamming distance at most $`5h/12`$ from the table, by Markov's inequality. A ball of this radius has size at most $`2^{hH_2(5/12)}`$ where $`H_2`$ is binary entropy in bits. Indeed the independent bit-flip law with probability $`5/12`$ gives each vector in the ball probability at least $`2^{-hH_2(5/12)}`$. Counting these tables using (2) gives

```math
(1-H_2(5/12))2^n
\le \log_2 5+W+WH\log_2(n W^2).
```

If $`W\gt n^2`$ we already have the required lower bound. Otherwise for an absolute constant $c$,

```math
2^n\le c n^5 \binom{W+K}{K}
\le c n^5\left(\frac{e(W+K)}{K}\right)^K .
```

For the last estimate keep the degree-$K$ term of $`(1+K/(W+K))^{W+K}\le e^K`$. Taking the $K$-th root gives

```math
W\ge K\left(\frac{2^{n/K}}{e(cn^5)^{1/K}}-1\right)
=(1/e-o(1))nK .
```

Indeed $`n/K=\log_2 n+O((\log n)^2/n)`$ and $`\log n/K=o(1)`$. This proves the public-coin lower bound.

## A countdown scan for the exact upper bound

Let $`r=\lceil\log_2 n\rceil`$. Use consecutive groups of $r$ pairs of address bits, most significant first, with a shorter last group if needed. Their number $`g=\lceil n/r\rceil`$ is at most $K$. For a group of $c$ pairs after $a$ pairs, write $`R=2^c\le2n`$ and $`B=2^{n-a-c}`$. Maintain one bit $f$ saying that the compared bits agree so far.

At entry the first $a$ bits of each address and the first $p$ table cells have been read. The cursor $p$ is the start of the block specified by the length-$a$ prefix of $i$, hence a multiple of $`RB`$. Initially $`a=p=0`$ and $f$ is true. Read the $x$ bit of each pair and then its $i$ bit. Update $f$ and accumulate the $c$-bit digit $j$ of $i$. The schedule continues unchanged on a mismatch.

Enter a waiting label holding $j$ as a countdown. With $t$ reads completed the next table index is $`z=t-2(a+c)`$. If the countdown is positive, read and discard $`V_z`$. Decrement the countdown precisely when $`z+1`$ is a multiple of $B$. Starting at $p$ this discards exactly $`jB`$ cells and reaches the next child block. The cursor $`p+jB`$ remains strictly inside the parent block. Neither $p$ nor a within-block counter is stored.

When the count is zero, the current gate reads the first $x$ bit of the next group immediately, preserving the entry invariant. In the final group it instead reads $`V_i`$ because $`B=1`$ and $`p+jB=i`$. Save $`f\land V_i`$ and read the rest of the table in order using $`z=t-2n`$. This works even when the desired cell is the last one. Each nonfinal group gives zero or one table run. The last skip, target and suffix together give exactly one. There are no idle layers or jumps.

At pair offset $d$ there are $`2\cdot 2^d`$ ready labels for the agreement flag and partial digit, and $`4\cdot 2^d`$ pending labels including the saved $x$ bit. Including the offset, the group's own label range, and its waits costs at most

```math
\sum_{d=0}^{c-1}(2+4)2^d+2R=8R-6 .
```

Sum over all groups, since waits in different groups can coexist. With two saved answers the width is at most $`g(16n-6)+2\le16nK`$. The [executable scan](counter.py) uses only the displayed labels and the free clock.

## Checks on the pinned argument

I checked the [parent derivation](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md) separately. Its balanced group layout also has maximum radix at most $`2n`$. Its increasing cursor starts at a multiple of the parent size. The first occurrence of residue $`jB`$ modulo $`RB`$ is therefore exactly $`p+jB`$. This validates the wait even for digit zero. The last group requires no extra run or gate, and the saved low digit bit suffices for the pending comparison when $i$ is read first.

In the lower bound a spanning tree of the fixed-table graph can delete incoming edges for counting. All root paths in it remain legal prefixes. After deleting a common unmarked prefix, the root is marked. Cut $D$ layers later. If the cut suffix has any mark, reaching its first one from the marked root visits at least $`D+1`$ vertices. At least one intervening vertex must be unmarked. Thus a full block has been lost even if the cut is inside a later block. This justifies the recursive decrease. The simultaneous width argument above applies to the disjoint cut subtrees sorted by last occupied depth, including subtrees ending early. The parent's resulting bound on marked vertices is $`D(\binom{W+b}b-1)`$.

The parent restores the deleted transitions for its descriptions. With at most $L$ numbered tests, each test can specify a coordinate and two destinations among tests and the two outputs. Its initial destination accounts for a possible table prefix. Hence $`M'=(L+2)(n(L+2)^2)^L`$ suffices. For a fixed description the agreement-minus-disagreement score against the uniform table is a sum of $h$ independent signs. At parameter $`1/3`$ the exponential moment is at most $`e^{h/18}`$. Summing over descriptions bounds the exponential of the actual score even when the description depends on the table. Jensen and mean score at least $`h/3`$ yield $`h\le18\ln M'`$.

The auxiliary binary-tree bound $`L\le D2^D`$ follows by charging at most $D$ marked ancestors to each leaf, with at most $`2^D`$ leaves. This gives $`\ln M'\le13nL`$ for $`n\ge2`$. Combining the two bounds on $L$ reproduces the parent's coefficient $`468n^2`$ before the binomial. Replacing $K$ by $`K+1`$ in the root extraction still gives $`n/(K+1)=\log_2 n+o(1)`$. I found no failed step for either of the two requested models.

## Adverse schedules and replay

[Phase checks](phases.py) test the counting argument on schedules. Write $A$ for an address query and $T$ for a table query in the following two controls. The order within each kind is fixed.

* At $`n=3`$ use $`A^2 T^j A^3 T^{8-j} A`$ with $`j\in\{1,3,5\}`$ selected by the first two index bits. Every shift splits a run on some path. My initial test for a failure of the common count was too weak. Two blocks can share a slab, and five shifts still keep the count at most three for every path.
* At $`n=5`$ use $`A^2 T^j A^6 T^9 A T^{23-j} A`$ for $`9\le j\le14`$. This uses ten address and 32 table wires in three table runs. The first two index bits choose the delay. With delays $9$ and $14$ both available, every residue modulo ten occurs as an internal cut of the six consecutive address tests on one path. The table gaps are all at least nine, so no slab can meet two address runs. Some path therefore needs five slabs for every fixed phase. All paths admit a good phase individually.

The second control enumerates all $`6^4=1296`$ delay functions. In 496 cases no phase works for every path. In 8,374 combinations of schedule and phase, taking a most expensive incoming history would drop a charged state reached within budget. The minimum-cost trees retained the required coverage in every case. The script also checks an injection by recording the zero-based child ranks along the path to each mark. At the marked depth every earlier sibling counted at every ancestor still occupies a distinct vertex, so the rank sum stays below the width. The schedule graph forgets answer data on purpose. It tests the counting step alone.

[Counter checks](counter.py) track consumption, the index prefix, pending comparison, agreement, answer and run count in an external harness. The gates see only their legal arguments. Both replies at every reachable step through $`n=14`$ gave 3,616,290 symbolic reply edges. At $`n=14`$ the observed peak was 102 labels against 394 reserved. The separate replay of (2) checked 10,240 diagonal answers from 300 descriptions, including every table at $`n=2,3`$.

I also ran the pinned [Python replay](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/replay.py) with its [scan](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/scan.py) on extracted bytes. It reproduced the [parent's counts](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/README.md), including 16,640 exhaustive inputs, 16,328,886 reply edges and 78,125 small graph descriptions. Both pinned Markdown files passed the math preflight. The parent's [Lean driver](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/verify.sh) loads eight modules at revisions outside the default pin. I inspected the supplied sources and did not run that cross-revision build.

Replay the new controls from the checkout root with the pinned Mathlib build.

```sh
set -e
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-intervals
python3 -B "$here/phases.py"
python3 -B "$here/counter.py"
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for unit in Shifted SlabTree
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/$unit.lean"
done
```

Strict Lean 4.19.0 passed. The reported axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`. The new formal coverage concerns grid choice and union accounting, child widths and the profile recurrence. Translating an actual program into these objects, minimizing prefixes, the description argument, the exact scan and asymptotics are hand proofs.

## Attribution and decision

The following sources are comparisons only. No external theorem enters the verdict.

[Chen, Lyu, Tal and Wu, ICALP 2023, Definition 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=4) give the layered adaptive read-once model. The pathwise table cap adds a scheduling constraint. [Beame and Vee, STOC 2002, Definition and Proposition 3.1](https://homes.cs.washington.edu/~beame/papers/multibp.pdf#page=2) use a fixed query sequence in the alternation argument for oblivious programs. Here even the times of the switches can vary with replies. [Bollig, TR07-110, Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) gives total size $`2h+1`$ for the single-address direct storage access function. The question here concerns the maximum number of simultaneous states under the interval cap. The live report endpoint was intermittent. I checked the indexed report text and the [journal record](https://doi.org/10.1016/j.ipl.2007.11.009).

[Dahiya and Mahajan, v1, Proposition 2.7](https://arxiv.org/pdf/2209.12877v1#page=7) recall the binary decision-tree rank versus size inequality. The profile step here permits a charged slab to have many children and uses simultaneous depth occupancy. [Beame, Grosshans, McKenzie and Segoufin, v1, proof of Proposition 7.1](https://arxiv.org/pdf/1608.01932v1#page=25) bypass fixed variables in a subfunction count. The additional estimate needed here bounds how many different times can retain unfixed inputs for a given table.

I searched the program, public and local collections of the semantic index and checked public sources for adaptive order, read-once branching programs, alternations, direct storage access, table intervals, rank and subfunction counting. The index returned this parent and earlier adaptive scan and width work. The discovery graph reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, Crossref to arXiv links of July 2026 and arXiv 316 through 25 December. The graph returned the following counts by identifier.

| Work | Citations | References |
| --- | ---: | ---: |
| Chen et al., ICALP | 6 | 27 |
| Bollig, journal | 0 | 0 |
| Beame and Vee, STOC | 1 | 0 |
| Dahiya and Mahajan, each edition queried | 10 | 27 |
| Beame et al., each edition queried | 4 | 0 |

These partial records and unresolved edition differences leave priority open.

**Decision.** Accept the order of growth for the redesign obligation under the stated worst-path restriction. An expected interval budget, the optimum leading constant and a transfer to unrestricted computation remain outside this review.
