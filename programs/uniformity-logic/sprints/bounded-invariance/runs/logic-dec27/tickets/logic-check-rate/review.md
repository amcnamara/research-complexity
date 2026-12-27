# Strict logarithmic growth of the maximum head distance

**Verdict — confirmed for the frozen statement.** For a fixed deterministic finite automaton $A$ in the stated binary two-head model, if its maximum distance $`G_A`$ is unbounded then for some $`\epsilon_A\gt 0`$ and $`m_A`$,

```math
G_A(m)\ge (1+\epsilon_A)\log_2(m+2)
\qquad\text{for every }m\ge m_A.
```

The maximum covers **all words of each exact length and all configurations**, including marker arrivals, rejections and halts. The two named heads read one immutable tape, starting at the left marker at zero. Each instruction reads both current symbols before simultaneous stays or unit right moves, clipped at the right marker at $`m+1`$. The control has no other observations or storage. A terminal state halts and a repeated configuration rejects.

**Scope and exposure.** This checks only the stated rate in [logic-syntax-rate](https://github.com/amcnamara/research-complexity/blob/8f535e4d3397f6ec701279cae9ed2f7435829d51/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate/rate.md). All seven files of the linked return were pinned at `8f535e4d3397f6ec701279cae9ed2f7435829d51` after the freeze. I previously checked the flagged path, square-root, gap, power, squared-logarithmic and logarithmic two-head claims and the three-name successor construction. My earlier gap review included an all-word quantitative bound, its unit-coefficient consequence and a promise algorithm. I knew the buffer, fresh-input and marker arguments. I did not recall a review of this exact strict improvement.

My frozen counterexample attempt was a binary counter or de Bruijn traversal occupying nearly all possible buffers before a new record. A polynomial saving on $`2^d`$ at distance $d$ would leave that possibility open. Below I check the two suffix changes and derive an exponential saving with a smaller record, counting all its possible lengths by integer weights. The [endpoint argument](endpoints.md) uses a separate count by single-bit flips. These are independent checks of steps in the parent's approach, with prior exposure as above.

## From an arbitrary run to one component

Unboundedness gives a first hit of each large integer distance $d$ on some input, since the gap changes by at most one per instruction. Once a head is at the right marker the distance cannot increase. If a hit lands there, replace that marker by a bit. The landing instruction only sees the old symbols. Thus a finite bit prefix reaching the hit suffices and **every** longer extension preserves the run through it, even if the hit itself halts.

After the last tie before the hit the orientation is fixed since a change of leader would require a tie. The first step out of the tie gives gap one. During any stretch with a fixed trailing head, suppose the control and the current symbol pair repeat with some progress of the leading head. From this fixed witness one may repeat the newly exposed leading bits indefinitely, since the trailer still sees its old symbol and each copy restores the same local data. This reaches every large distance $d$ on a bit prefix of length $`d+O_A(1)`$, sufficient for the verdict. A repeat without progress prevents a subsequent first hit.

In the remaining case take $`B=16q+2`$ for $q$ states. There are at most $`16q`$ different control and symbol triples before instructions while the trailer stays fixed, and no such triple can repeat before progress in this case. This bounds the wait through a trailer step and the initial and final partial stretches, including a simultaneous last move. If the trailer is still at the left marker just after the tie, wait until it moves onto a bit. A sufficiently large hit must allow this, leaving positive gap at most $`B+1`$.

At a cut on bits with gap $`g\gt 0`$, keep the orientation, state and both current bits as a vertex. Store also the $g$ bits strictly after the trailer through the leader. On two separate streams make one graph edge for a legal instruction sequence of length at most $B$ ending at its only trailer advance. The label is the bit newly reached by the trailer. Record the string of all $h$ newly reached leader bits and give the edge weight $`h-1`$. There are finitely many choices. A stay retains its current symbol.

**Checking the shared tape.** Consume the first stored bit as the edge label, append the leader string at the far end and require the new gap to stay positive. This realizes the edge because the trailer first moves on its last instruction. Identical relative cuts can therefore use identical continuations by supplying the future leader bits. More strongly, any graph path of $`p\lt g`$ edges spelling the next $p$ stored bits is realizable just by changing the suffix beyond the current leader. No prefix of it exhausts the old buffer, even with zero fresh bits. No replay with later progress can run through a repeated absolute configuration, since determinism would trap it there.

Reachable bit cuts of gap at most $`B+1`$ give finitely many relative seeds. Positive continuations from them attain unbounded cut gaps since the final incomplete stretch adds at most $B$. Take a strongly connected component $F$ with unbounded reachable gaps and no strict predecessor with that property. First entries have bounded gaps by the seed bound, finiteness of the predecessors and the edge bound. There are finitely many relative entries, and a path ending in this component cannot leave it and return. One relative entry has unbounded continuations within $F$. Fix a witnessing prefix for it, ending with trailer position $`c_A`$. Replay justifies this choice even if other arrivals had different absolute positions. The component contains a positive cycle, since otherwise deleting cycles in the graph would bound the gain of every walk by a simple path gain.

Let $`N_d`$ be the fewest edges from this entry to a cut with gap at least $d$ on an actual positive-gap run in $F$. Fix a minimizing run. Its cuts have distinct relative configurations since a repeat would permit deleting the intervening edges. Before the final cut the gap is below $d$, and at that cut it is at most $`d+B`$. A bit prefix of length at most $`c_A+N_d+d+B`$ suffices, since each edge advances the trailer by one. An earlier hit inside an edge causes no problem for this upper bound.

## Testing a nearly full set of buffers

Write $`a=\lceil\log_2(1+|V(F)|)\rceil`$ and $`H=a+3`$. For endpoints $`s,t`$ and a bit string $u$, let $`M_{st}(u)`$ be the best graph weight for those endpoints and label, ignoring the shared tape. By [the endpoint count](endpoints.md), fix a block length $k$ so large that at most $`1/16`$ of its strings have **any** defined maximum in $`[-10H,10H]`$. Call such strings small. This $k$ depends only on the fixed component. For large $d$ set

```math
L=\left\lfloor\frac{d}{4k}\right\rfloor,\qquad p=kL.
```

Number the cuts from zero. Of the $`N_d`$ predecessor cuts, at most $p$ have index $i$ with $`i+p\ge N_d`$. Among the rest, cuts of gap $`g\lt d-L`$ number $`O_A(2^{d-L})`$ by distinctness, summing at most $`|V(F)|2^g`$ per gap. All other starts have $`g\ge d-L\gt p`$.

Split the next $p$ edges into $L$ blocks of $k$. Write $`u_j`$ for their label strings, $`v_j`$ for their fresh outputs and $`h_j=|v_j|`$. The starting buffer is $`u_1\cdots u_L Z`$ with $`|Z|=g-p\gt 0`$. After the span it is $`Zv_1\cdots v_L`$. The current trailer bit is always in the vertex. Define the total shortening

```math
D=\sum_{j=1}^L \max(0,k-h_j).
```

### Large shortening

For each fixed $g$ keep the boundary vertices $`s_0,\ldots,s_L`$, $Z$, and an ordered tuple of strings. Entry $j$ is $`u_j`$ if $`h_j\ge k`$, and $`v_j`$ otherwise. Its own length distinguishes the cases. In particular the actual lengths of long outputs need never be supplied.

Suppose two starts $`i\lt i'`$ have the same record. At an entry of length $k$ use the **later** block path, since the inputs agree. At every shorter entry use the **earlier** path, since the outputs agree. The matched vertices concatenate these choices. At the earlier start the mixed span takes the earlier inputs and produces the later outputs. It is legal because $`p\lt g`$, and ends with exactly the later vertex and buffer. Attach the later continuation from cut $`i'+p`$. This reaches the goal in $`N_d-(i'-i)`$ edges, impossible. This works even with overlapping spans or different total output lengths.

For a recorded string of length $`j\le k`$ assign weight $`2^j3^{k-j}`$. Counting all strings including their lengths gives total weight

```math
\sum_{j=0}^k 4^j3^{k-j}=4^{k+1}-3^{k+1}.
```

The tuple has weight $`2^{p-D}3^D`$. For $`D\ge 2HL`$ this is at least $`2^{p+HL}`$ since $`3^2\ge 2^3`$. Dividing the total weight bound $`4^{(k+1)L}`$ by this minimum gives at most $`2^{p-(a+1)L}`$ tuples, as checked in [RateSavings.saving](Savings.lean). The $`L+1`$ vertices and $Z$ cost at most $`a(L+1)+g-p`$ bits. Thus there are at most $`2^{g+a-L}`$ starts of this kind at gap $g$.

### Small shortening

If $`D\lt 2HL`$, put $`W_j=M_{s_{j-1}s_j}(u_j)`$ for the actual boundary vertices. Each $`W_j\ge h_j-k`$, so the sum of their negative parts is at most $D$. Now concatenate **maximizing** graph paths at those same boundaries. They use the original inputs and may change all outputs. This second suffix change needs no continuation. If its final gap were at least $d$ it would give a shorter witness since $`i+p\lt N_d`$. Consequently

```math
\sum_j W_j\lt d-g\le L,\qquad
\sum_j |W_j|\le\sum_j W_j+2D\lt(1+4H)L\le 5HL.
```

Fewer than half the blocks can have $`|W_j|\gt 10H`$, so at least half have small inputs. Choosing a witnessing subset bounds the fraction of possible inputs of length $p$ by $`2^L(1/16)^{L/2}=2^{-L}`$. This counts binary strings, with no independence assumption about cuts of the run. The starting vertex and remaining $`g-p`$ bits give at most $`|V(F)|2^{g-L}`$ starts at gap $g$ by distinctness.

## Why the lower bound holds at every large length

Summing the two counts over $`g\lt d`$ gives $`N_d\le p+O_A(2^{d-L})`$. For $`\beta=1-1/(8k)\lt 1`$ the prefix bound is therefore at most $`2^{\beta d}`$ for every sufficiently large integer $d$. Given a large length $m$, choose $`d=\lfloor(\log_2 m)/\beta\rfloor`$ and extend that prefix to exactly $m$ bits. Then $`G_A(m)\ge d`$, and $`d/\log_2(m+2)\to 1/\beta`$. One can take $`\epsilon_A=(1/\beta-1)/2`$ in this case. The case of repetition with the trailer fixed has a linear lower bound by the same extension argument.

The size threshold and margin may depend on the entire control. The result requires no algorithm producing them. The proof would need a new premise for a maximum over accepted or eligible words, because neither suffix change guarantees eligibility. This review gives no verdict on uniform margins over families, related constructions, inspection algorithms or priority.

## Evidence and reproducibility

[Independent controls](checks.py) test two specific threats.

- In a nine-state graph, three classes have different entry and exit supports. A choice that helps one class hurts another. All 512 words made with the specified frames have the same 12 feasible endpoint pairs. Changing only the appropriate coordinate gave 9,216 strict improvements with endpoints held fixed.
- In a single deterministic run, two eight-edge spans offset by four both start at gap ten and have the same reduced record. Their fresh output lengths are $`(0,4,0,5)`$ and $`(0,5,0,5)`$. The mixed replay saves four trailer moves and matches every state and both translated positions in the continuation through marker arrival. This deliberately uses a nonminimal run to exhibit the shortcut.

The [parent controls](https://github.com/amcnamara/research-complexity/blob/8f535e4d3397f6ec701279cae9ed2f7435829d51/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate/checks.py) also replayed, including 186 minimum-image idempotents, 640 weight improvements, 203,526 growth-prefix comparisons and 126,976 mixed replays. All these are finite checks.

**Formal coverage.** Lean 4.19.0 checked the following with trust level zero and warnings as errors.

| File | Coverage | Reported axioms |
| --- | --- | --- |
| [Cube.lean](Cube.lean) | `edgeSum`, `secondMoment`, `incidence`, `thin` for integer scores rising along each coordinate | `propext`, `Classical.choice`, `Quot.sound` |
| [Savings.lean](Savings.lean) | `account`, `one`, `mass`, `saving` for tuples of binary strings grouped by lengths | `propext`, `Classical.choice`, `Quot.sound` |
| [Parent Rows.lean](https://github.com/amcnamara/research-complexity/blob/8f535e4d3397f6ec701279cae9ed2f7435829d51/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate/Rows.lean) | Minimal rows, transport and disjointness given the marker assumptions | None for `move_minimal`, otherwise `propext` and `Quot.sound` on the printed declarations |
| [Parent Splice.lean](https://github.com/amcnamara/research-complexity/blob/8f535e4d3397f6ec701279cae9ed2f7435829d51/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate/Splice.lean) | Installation and crossing of normalized paths, collision contradiction with the parent's full record | `propext`, also `Quot.sound` for `no_collision` |

The instruction translation, graph hypotheses, choice of frames, passage to the cube, injectivity of the reduced record, small-shortening count and asymptotic deductions are hand arguments. The two new Lean files use Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run from the checkout root with the pinned parent files. The example uses the local Mathlib package cache.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
python3 -B "$d/logic-check-rate/checks.py"
python3 -B "$d/logic-syntax-rate/checks.py"
node graph/github_math.cjs "$d/logic-check-rate/"*.md
(
  cd lean || exit 1
  packages="$HOME/Workspace/math/.lake/packages"
  export LEAN_PATH="$(find "$packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in logic-check-rate/Cube logic-check-rate/Savings logic-syntax-rate/Rows logic-syntax-rate/Splice
  do
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

## Attribution and limits

[Ibarra and Tran, Section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata) distinguish deciding the existence of a constant distance bound from testing a supplied constant. This review concerns the growth rate when no constant exists. [Steinberg, Proposition 3.11(1)](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r164/pdf/#page=16) gives the minimum-image permutation principle. Here it applies to transformations on subsets, while strong connectivity concerns individual vertices. [Merlet, Theorem 2.3](https://arxiv.org/pdf/math/0606668v3#page=6) assumes memory loss and allows a degenerate limit, so it would not by itself establish the required small probability for specified endpoints. The [flip count](endpoints.md) uses the classical influence calculation. No external limit theorem is needed.

I searched the shared program and historical index for head synchronization, logarithmic lag and maximum path weights. Older local vectors were stale. The academic search used S2AG CS v2 from 2026-11-10 with citing years from 2020, arXiv metadata through 2026-12-25 and Crossref matches from 2026-07. I checked citation and reference links under the journal identifier for Ibarra and Tran and both publication and arXiv identifiers for Steinberg, Merlet and O'Donnell. The Ibarra and Tran paper had only one local citing record and Merlet lacked a resolved S2AG identifier. The empty local reference lists do not settle attribution.

**Decision.** Retain the strict all-length rate for one fixed machine. Reopen this check if the model restricts which words or partial runs count, or if the pinned graph or replay hypotheses change.
