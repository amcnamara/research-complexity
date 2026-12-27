# Independent review of the fixed size cap

**Confirmed for the two specified upper bounds and for sorted adjacency lists with the prescribed labels.** Write $`K_8(P)`$ for the least number of unary NOT gates in a separator of size at most $`P^8`$. This counts each physical binary AND, binary OR and unary NOT gate once, including input complements and all shared producers. Inputs, constants, wires, fan-out and depth are free. The answer is deterministic and exact on both order closures.

| Claim | Verdict for every sufficiently large $v$ |
|---|---|
| Every allowed matching | $`K_8(16v)\le\lceil\log_2(16v)\rceil-6`$ confirmed |
| Ordered matching | $`K_8(16v)\le\lceil\log_2(16v)\rceil-11`$ confirmed |
| Lexicographically least sorted adjacency lists | Confirmed for the stated label order, up to permutations of a single vertex's deficit units |

**Premises.** Fix any integer $`\Delta\ge3`$, $`q=2^{32784}`$, $`L=\Delta+1`$, $`A=(4L+2)q^3`$ and $`J=1000\Delta`$. Use the socket, tree, filler and cubic cycle construction of the assignment, with a single charge at the first core vertex. The graph, matching and charge are fixed before any budget choice. Constants in the circuit estimates can depend on the fixed construction parameters. They are uniform over both skeletons, the trivalent trees, attachments and permitted chord choices. **No external mathematical premise is needed.** There is no expansion or connectivity hypothesis in these upper bounds.

## Scope of the check

I froze the adverse test and prior exposure at 17:43:11 UTC on 27 December 2026. After the freeze I completed the deferred reading. The [supervisor's published comparison](https://github.com/amcnamara/research-complexity/blob/35d3bdbc8cc295f44a8b65a100a34bf662aee647/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-173342-overlap.md#L106-L109) supplies revision `52da50d3059db28908fdd0e65b20b7160a72b097` of `l2-direct`. I pinned its four default files at 17:47:02 UTC, verified all four hashes and reviewed [groups.md](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md) by Git object. The original proof uses a prescribed host from a packing construction. I checked explicitly that the stated upper arguments extend to every skeleton of the allowed maximum degree.

In this session I previously checked historical search, GLOBAL, per-row edits, the uniform host, weighted parallel producers, total Alice edits, one-bit products and the sparse basis comparison. I knew the two closures, the host construction and earlier inversion and weight arguments. I may have seen related summaries, counts or commit subjects. I had not intentionally consulted this proof to choose my test. After freezing, I used the earlier supervisor rank argument and derived the [alternative count](independent.md) before opening the parent's proof. The formal interval induction and adverse circuit tests followed disclosure.

The concern was that interleaved deficits could use too many independent boundary coordinates, or that holes in negative words, extra positive ports or repeated interval selection could destroy the gate saving. A chain of legal positives actually realizes every boundary rank. The resolution is to count even the last rank and use just one selector for the entire computation.

## Audit of the graph costs

I checked [the host counts and completion](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge) at the cited revision. With $`n=\lfloor v/(10A)\rfloor`$ let $m$ be the number of first-skeleton edges. There are $`2m`$ sockets of degree three, all others of degree two. A tree with $s$ leaves adds $`s-2`$ internal vertices and $`2s-3`$ edges by the degree sum. There are no leaf-to-leaf edges. With tuple count $T$, tree count $b$ and total leaves $W$ including anchors,

```math
\begin{aligned}
T&=2m q^3+(Ln-2m)q^2,\qquad b=q(Ln+m)+n,\\[0pt]
W&=6m q^3+2(Ln-2m)q^2+n(q^2+1),\\[0pt]
N&=T+n+W-2b,\qquad R=4N-2(2W-3b).
\end{aligned}
```

Here $N$ and $R$ are pre-filler order and deficit. Each isolated filler consumes five places including its requests, and each independent filler edge consumes eight. Thus for $z$ isolates and $`t\le4`$ edges, $`v=N+R+5z+8t`$ and the new deficit is $`r=R+4z+6t`$. Both deficits are even. The construction has room at large orders since $`N\le An`$ and $`N+R\le5An\le v/2`$. Choosing $t$ modulo five covers every remaining residue. Core cycles of initial lengths $`J+(\deg\bmod 2)`$ at $`k=\lfloor r/(J+1)\rfloor`$ vertices leave an even remainder between zero and $`k+J`$, eventually at most $`2k`$. It can be filled by lengthening selected cycles by two and pairing unused consecutive runs across their halves. The bounds below cover all valid completions. The final degrees are four, giving exactly $`P=16v`$.

### Arbitrary matching

One original block contains its socket cycle, tuples, anchor and assigned interiors. Its size is bounded in terms of the fixed constants. For a link tree the only possible crossings are the edges to its later endpoint's leaves. There are $`q^2`$ such leaves for each of $q$ trees, so the total cost is $`m q^3`$ edges regardless of shape. Put each core cycle in its own group and attach each filler vertex to one matched cycle. A cycle can absorb at most its length in such vertices. Each isolate costs at most three crossings. Each filler edge costs at most five, including its own possible crossing. The count $D$ of boundary incidences therefore satisfies

```math
D\le 2(mq^3+R+3z+5t)+\Delta k .
```

Substitution of the counts gives the parent's cancellation

```math
3N-2R-5mq^3=m(3q^3-6q)+(Ln-2m)(q^2-2q)+n(3q^2-4)\ge t .
```

The first two terms are nonnegative and the last covers all four filler edges once $`n\ge1`$. Indeed subtracting five times the parenthesized edge count from $`3v`$ gives precisely the left side less $t$. Since $`\Delta k\le v/1000`$, this proves $`D\le1.201v`$. The independent count in [the second derivation](independent.md#count-the-low-degree-vertices) even ignores the internal match at the endpoints of each filler edge and still gives the saving.

### Ordered matching

Merge every cycle matched entirely to one original block into that block. This adds at most the block's fixed number of requests in vertices. Each unmerged cycle meeting original requests must cross an interval boundary, possibly the boundary with the fillers. Disjoint cycle intervals cannot straddle the same boundary. At most $n$ cycles are charged, with at most $`J+3`$ requests each. Each split isolate can be charged to a distinct cycle boundary and loses at most three requests. The $t$ filler edges retain their old bound. Consequently

```math
D\le 2mq^3+2(J+3)n+(6+\Delta)k+40\le0.030v.
```

The three variable terms are at most $`v/40`$, $`v/1000`$ and $`3v/1000`$, respectively, by the floors, $`2m\le\Delta n`$, $`q\ge64`$ and $`\Delta\ge3`$. For $`v\ge40000`$ the last term uses at most $`v/1000`$. No hidden cost scales with the number of core cycles inside a group.

### Lexicographic convention

Compare rows by vertex label, with neighbors in increasing order. If an earlier requesting vertex receives a higher core label than a later requesting vertex, swap those two partners. Both edges remain legal since core endpoints are distinct and each has one request. The first changed row is the earlier requester's, as every core label comes later. Replacing a neighbor by a smaller previously absent one decreases its sorted list at the first difference. Iterating rules out every inversion between distinct requesting vertices. With all noncore labels in the specified blocks and core labels in cycle order, this forces exactly the ordered graph. Units at the same vertex are indistinguishable in adjacency lists. The argument holds with other construction choices fixed, so minimizing over such choices also works if this row comparison is made for the matching. Changing labels to interleave blocks, or comparing binary adjacency matrices with zero ordered first, does not give this conclusion.

## From boundary incidences to paid gates

I checked the [shared rank construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem) at the parent's cited revision. Its original spanning-tree partition requires connectivity. The partitions just counted supply bounded groups directly. The remainder of the proof works unchanged even on disconnected graphs.

**Promises.** At group $i$, form the list $`Z_i`$ of boundary address strings admitting a coherent internal assignment with every vertex tuple present. Enumerate internal witnesses by an OR of ANDs of positive ports. Each group has bounded size, so this costs a fixed number of gates per group. Reject on any empty list. Otherwise let $F$ say that one bit per crossing edge lies, after restriction at each group, in the binary affine hull of that group's list. Adding ports preserves an original Alice witness. Deleting ports under a Bob word leaves every surviving listed string subject to the sum of the group's equations. Indeed each two-entry table is affine in the address bit and every internal edge cancels twice. The summed equation holds throughout the affine hull. Each common boundary assignment would now cancel every crossing table twice, contradicting the odd total charge. A contradiction confined to one charged group is enough, even if all other groups are idle. Groups with no boundary have just the empty string as a possible list entry. Distinct crossing edges with the same endpoints keep distinct variables.

**The ordinary circuit.** Set the score $`R_0=\sum_i\dim\mathrm{aff}(Z_i)`$ with an empty list contributing zero. Let $`N_0`$ mean all lists are nonempty. For each affine hyperplane $H$ at group $i$ use the monotone bit $`q_{i,H}=[Z_i\not\subseteq H]`$. The containing hyperplanes cut out the hull of a nonempty list exactly. To separate any outside point extend a basis of the direction space by its difference from one listed point and take the dual coordinate of that difference. In dimension zero no equation is needed. Thus test consistency of the equations with zero test bit. There are $`O(P)`$ rows of length $`O(P)`$, even counting all hyperplanes, because the group bound is fixed. Replace inactive rows by zero. Insertion into an echelon basis visits at most $`O(P)`$ pivot positions per row. Reducing, storing or passing the current row and updating the pivot costs $`O(P)`$ Boolean gates per visit. Check augmented contradictions. Computing both signs of each wire doubles binary gates at most, with negation implemented by swapping the two output references. This leaves a monotone $`O(P^3)`$ circuit in the positive tests and the slots for their complements. All negative slots are supplied below.

**Restricted calls.** Fix a start $u$ and remaining width $w$. On the current lists the recursive answer must equal

```math
N_0\land[R_0\ge u]\land\big([R_0\ge u+w]\lor F\big).
```

At width zero the first two terms suffice. Otherwise keep the displayed guards and substitute for each negative slot the return at width $`w-1`$ on intersecting its own list with $H$, leaving $u$ unchanged. On live true inputs in the interval each true negative literal leaves the lists unchanged and receives one. On live false inputs in the interval, a false negative literal either empties a list or gives a strict affine dimension drop, since the old list had a point outside $H$. The new score is then strictly below $`u+w-1`$, and removing points preserves falsity. Its return is zero even if the new score falls below $u$. These one-sided comparisons with the exact sign vector suffice by monotonicity. The guards handle the two tails. This proves the displayed invariant on all list states and supplies every complement without adding a NOT.

**One selector.** Count levels zero through $D$ inclusive. There are $`B=\lceil(D+1)/w\rceil`$ intervals. Pad to a binary tree of height $`\lceil\log_2 B\rceil`$ using false comparisons beyond the reachable range. At each depth take the OR over nodes of the live flag AND the original score comparison for that split. Negate that aggregate once. AND the flag with each polarity to produce its children. One flag starts live and exactly one remains live, so the aggregate is the split bit for the actual node. This uses $`O(B)`$ additional gates and one NOT per depth. Every restricted call uses the original leaf flags to choose its own two thresholds at the same start. The recursion is proved for every fixed start, so sharing the choice across restrictions is valid.

**Cost and rounding.** Local affine dimension thresholds use disjunctions over constant-size witnesses of affine independence. Summing their unary bits by prefix thresholds takes $`O(P^2)`$ binary gates per call including selection. Each prefix threshold is the OR of the old threshold and the new bit AND the preceding threshold. Positive-width nodes cost $`O(P^3)`$ and have $`O(P)`$ children, one shared return per test, regardless of fan-out. Width-zero leaves cost $`O(P^2)`$. The total over all nodes is $`O_w(P^{w+2})`$ and there is no extra factor for the number of intervals. For $`w=5`$ this is $`O(P^7)`$, eventually at most $`P^8`$ even with the large constants.

In the arbitrary case $`64(D+1)\le 64(1.201v+1)\le5P`$ eventually. In the ordered case $`2048(D+1)\le2048(0.030v+1)\le5P`$ eventually. For the respective saving $s$, let $`h=\lceil\log_2 P\rceil`$. Since $`(D+1)/5\le 2^{h-s}`$ and the right side is an integer at large orders, rounding up still gives $`B\le 2^{h-s}`$. This covers orders on either side of powers of two. No sparse subsequence is needed.

## Coverage and comparison

I replayed the pinned [Python controls](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.py) and [Lean declarations](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/Returns.lean) by Git object. The pertinent numerical tests include 53,200 count cases and 13,824 consecutive groupings. The relevant Lean statements check the slack identity, the two incidence estimates under the counting hypotheses and the selector inequalities. Their axiom reports contain only subsets of `propext`, `Quot.sound` and `Classical.choice`.

[Independent checks and replay](independent.md#machine-checks-and-what-they-assume) include exact ceiling logarithms, a separate formal interval induction, the first-difference comparison, 216,024 matching lists, 24,340 circuit input and width cases and compressed positive and negative closures. Both Lean files passed with trust zero and warnings as errors. The graph partition, interpretation of the axioms of the interval lemma, uniform group bound and physical gate estimates are hand proofs. Finite tests do not establish the asymptotic comparisons.

**Closest prior results.** [Kardeş v1, Lemma 5.1 and Theorem 5.2, page 10](https://arxiv.org/pdf/2612.00464v1#page=10) gives a saving by any fixed constant for monotone families in polynomial size, with a width-dependent exponent. [CslibFrontier's windowed inverter](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/MarkovFischer/WindowedInverter.html) concerns complementing inputs over a weight window. The [earlier supervisor bound](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) already used grouped rank and saved five at this cap on connected four-regular hosts. Here the extra savings follow from specific group boundaries in the prescribed construction. The selector proof above supplies its own cost.

I searched the program, local and public indexes for inversion complexity, negation limits, monotone windows and rank, and checked the academic graph in both citation directions for `10.1145/320941.320945`, `10.1007/3-540-07407-4_9`, `arXiv:2612.00464` and `10.48550/arXiv.2612.00464`. Coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv metadata through 25 December and selected updates on 26 December. The first two records had eleven and four indexed citing records respectively and no indexed outgoing references in that check. The preprint lacked an S2AG match and had five selected OpenAlex citations. Local and DOI vectors were stale, and the Fischer DOI was inaccessible directly. I checked the Kardeş statement and the windowed inverter documentation. Priority remains open.

**Limit.** The savings are fixed upper guarantees for the stated size exponent. The proofs leave open whether one exponent allows a growing saving, and whether the ordered saving survives every request matching. A useful next test is to bound the best bounded-group cut for deliberately interleaved requests at this same cap. The separate lower comparison uses packing, lifting and degree premises. This review gives no verdict on that comparison, on a lower bound for restricted return wires or on other applications.
