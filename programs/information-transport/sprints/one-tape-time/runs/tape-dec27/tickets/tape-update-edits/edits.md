# Encoding the first changes on a prepared tape

**UPDATE · candidate hand proof.** A head can stop very far from its starting point without changing the tape. On a fixed one-dimensional tape the number of stopping positions available to a deterministic finite control is much smaller than the distance might suggest. This limits how much information can be put in the locations of sparse edits, even with unlimited movement.

## Statement

Give one arbitrary configuration for free at a fixed input cut **before** reading the next bit. All continuations use it. The tape alphabet and control are fixed finite sets. In each step the machine observes the state, the current work symbol and the current input symbol. It may write the current work cell, move that head one position either way or stay, and advance the input one bit or stay. The input is separate, with a stationary end marker. No time or absolute position is observable. Answers can be kept in the state and the input drained without further work moves or writes if necessary. There is just one answer.

Consider the pre-read cut after $m$ further input bits. Count **distinct cells** whose symbol changed at least once between the cuts. A write of the same symbol is free. Changing a cell and restoring it counts once. Let $`C(m,e,t)`$ be the number of different configurations there on the runs with at most $e$ such edits and at most $t$ unit work-head moves. The configuration includes the entire tape, state and work-head position. It excludes the unread input. We allow $`t=\infty`$. For finite $t$ write $`u=\min(m,t)`$, otherwise put $`u=m`$.

**Claim.** Uniformly over all initial contents, positions, lengths and choices of the cut, for a constant depending only on the machine,

```math
\log_2 C(m,e,t)\ \le
\min\left\{m,\ c_M(e+1)\log_2\left(2+\frac{u}{e+1}\right)\right\}.
\qquad (1)
```

An empty set of runs satisfies the corresponding cardinality bound trivially. For finite movement one may first replace $e$ by $`\min(e,t+1)`$. The same configurations cover any subset of runs selected by cost **through halt**. The first cut can be moved past any fixed common past.

The information scale in (1) is attained up to constants for $`0\le e\le u`$ with $`u\ge1`$ on simple decision problems below. In particular, separating $`2^{\Omega(m)}`$ residuals on a common preparation forces $`\Omega_M(m)`$ distinct edits, however long the computation. The usual count of placements within travel distance alone would lose a logarithm or more.

## What travel alone says

For finite $t$, write $Q$ for the number of states and $G$ for the alphabet size. Direct counting gives

```math
C(m,e,t)\ \le
Q(2t+1)\sum_{j=0}^{\min(e,2t+1)}
\binom{2t+1}{j}(G-1)^j .
\qquad (2)
```

Specify the final head location, state and every cell still different from its initial value. The distinct-edit bound is sufficient for this count. Taking logarithms gives the second term of (1) with $t$ in place of $u$, by the binomial bound or by the full interval size if $e$ is large. The factor for the head fits since $`(1+t/(e+1))^{e+1}\ge 1+t`$. There are also at most $`2^m`$ new inputs before the second cut. It remains to bound the information using $m$ in place of $t$ without paying for distance.

## A read-only walk has polynomially many destinations

Freeze the original tape. Make a directed graph on its cells. From a cell, for **each** possible state and current bit, follow the deterministic computation on this tape while it neither advances the input nor changes a symbol.

* If the first event would change a symbol, stop **before** that step at the cell to be changed. This rule takes priority over a simultaneous advance.
* Otherwise stop just **after** the first advance, at the new work-head position.
* Add an edge to the stopping cell if the event occurs. An infinite stall needs no edge.

The outdegree is at most $`2Q`$. We may choose the state and bit afresh at every edge, an overestimate. Across any boundary between adjacent cells, consider all edges from its left to its right. They have at most $`2Q+1`$ distinct destinations. If the crossing itself completes an advance, the destination is the immediate neighbor. Otherwise, at the first crossing the head arrives at that neighbor with unchanged tape, one of $Q$ states and one of two fixed bits. That fixes the rest of this walk, including all returns. The reverse direction has the same bound. The argument uses deterministic agreement during a stall. A path that can guess when to stop need not obey it.

From any starting cell, take the finite set reachable in at most $r$ edges. Choose a shortest-path tree from the start by taking one parent at the preceding distance for every other cell. Its degree is at most $`\Delta=2Q+1`$, its diameter at most $`2r`$, and in the spatial order at most $`c=2(2Q+1)`$ tree edges cross any cut. Indeed all the children of those crossing edges are distinct. The original jump graph need not have bounded indegree.

Here is the tree estimate. For an ordered tree of diameter at most $`2r`$, degree at most $`\Delta`$ and at most $c$ crossing edges at each cut, define

```math
P_0(r)=1,\qquad
P_{i+1}(r)=(2r+1)(1+\Delta P_i(r)).
```

The tree has at most $`P_c(r)`$ vertices. The case of no crossing edges is immediate. Remove the unique path between the extreme vertices. It contains at most $`2r+1`$ vertices and crosses every cut at least once. Each remaining component in the inherited order loses at least one unit of cutwidth. To see this, realize any of its cuts at a cut of the original order and count the removed path edge there. The component is a subtree of no greater diameter. At most $`\Delta(2r+1)`$ components attach to the path. Induction gives the recurrence. This is polynomial in $r$ for the fixed control. Neither the distances jumped nor the size of the frozen tape enter it.

## Locating all edits without specifying their order in time

Mark the initial head position as an anchor, even if it never changes. Mark every other cell at the first step that changes it. Keep marks in this mathematical record even when a cell is restored. If the head at the second cut is still unmarked, mark it last as a virtual event. There are at most $`e+1`$ nonanchor marks.

Keep two ordered binary trees, one on each side of the anchor. In each open gap the first mark there is its root. Recurse on the two open gaps it leaves, allowing empty and unbounded gaps. The tree shape specifies the two older bounding marks of each gap, or just one for an outer gap. Earlier marks in disjoint gaps do not affect these bounds. No ordering of incomparable events is needed.

For each new mark $z$ look at the last entrance into its gap before its first change, or before the final cut for a virtual mark. At this time the gap is the component of the complement of the older marks containing $z$. The walk must enter from one of its finite endpoints, by a unit step. If the endpoint is itself just being marked and that very step leaves it, use this step as the entrance. Start the description immediately **after** the entrance. The head is then one cell inside the gap.

Until the event there is no further visit to an older mark and no symbol in this gap has yet been changed. The frozen jump graph therefore suffices. If $d$ advances occur here, excluding the entrance and the editing step, the new mark is reachable in at most $`d+1`$ edges from the specified neighbor. The last edge may stop just before a change. A virtual mark at an advance may instead be its landing position, including the case of zero further steps.

Crucially, these read-only approaches use **disjoint** input advances. After each first change the departing cell is an older mark for all subsequent events. Any later approach must start at or after departure from that cell or from a more recently visited mark. In particular a single long approach that swept across many future edit sites cannot pay for their later locations. Thus $`\sum d\le m`$ over all nodes.

Record the tree shapes, each entrance side, the integer $d$ and the rank of $z$ among the cells reachable in at most $`d+1`$ jumps from that neighbor, in spatial order. The original preparation and the previously decoded bounding marks determine the list. Its length is at most $`P_c(d+1)`$. This is a count, requiring no effective test for nontermination on the advice. Encode $d$ by a length-prefixed binary code and the rank in a fixed number of bits given $d$. Both together cost $`O_M(\log(2+d))`$ bits.

Add the final symbol of every marked cell including the anchor, a bit per mark designating the final head and the final state. A preorder traversal with null children specifies the shapes and all fields unambiguously. Contrary to a chronological list of edit addresses, this needs no permutation of the marks. With $`s=e+1`$, pad the list of approach counts with zeros up to $s$. Concavity gives

```math
\sum_{i=1}^s \log_2(2+d_i)
\ \le\ s\log_2(2+m/s).
```

All other fields cost $`O_M(s)`$ bits. Decoding determines the whole final configuration since every unmarked cell is unchanged. This proves (1), also covering histories that erase all their temporary data.

## Tightness and controls

Take $u$ available positions. For $`1\le e\le u`$ the family of length-$u$ words with at most $e$ ones has log size $`\Theta(e\log(2+u/e))`$. For $`e\le u/2`$ use $`\binom{u}{e}\ge(u/e)^e`$. For larger $e$ already all subsets of the first $`\lfloor u/2\rfloor`$ positions work, with the singleton length case immediate. Starting on blanks, store just the ones in their own positions as the head advances. The locations carry the information. One may require a matching reversed block later, checking it by a backward walk with no further edits. A prepared delimiter on the work tape can mark the boundary after $u$ symbols. For $`m\gt u`$ use all-zero padding to the cut, staying at the delimiter. For a single final decision require a one after any such zeros, followed by exactly the reversed data. A left end flag can occupy a separate cell. This uses $u$ moves up to the cut and $`O(u+1)`$ through the answer. The upper count is sharp already on live, pairwise distinguishable partial inputs. This is a storage control, independent of circuit membership.

At $`e=0`$ advance the work head once for each one among the first $u$ input bits, until a prepared right boundary at distance $u$, starting on a left boundary. Arbitrary zero padding contributes no moves. At the cut the head alone can have $`u+1`$ positions. A later run of ones can require that many left moves back to the start, rejecting any underflow or failure to end at the start. A fixed control can parse a separator by encoding the first bits in pairs, losing only a constant factor, or the cut positions alone give the count. Thus even zero changes do not imply a constant number of names.

An unbounded persistent state with a free trie can record every prefix using zero tape changes. That is outside the fixed-control model. The graph proof allows any deterministic local transition table of the given fixed size. Its conclusion concerns distinct changed cells, not a lower bound on time to compute a transition or on the number of overwrites of any particular stored datum.

## Comparison

For fixed-length residuals, [Küçük, Say and Yakaryılmaz, Lemma 1 and Theorem 7](https://arxiv.org/pdf/1312.2268#page=5) count state and advice-head position and test palindrome recognition. [Ďuriš, Korbaš, Královič and Královič, Theorem 2](https://www.cs.jhu.edu/~misha/DIReadingSeminar/Papers/Bockenhauer18.pdf#page=26) exclude prefix-sensitive languages even with unrestricted advice length in their one-way model. [Ďuriš et al., MFCS 2020, Theorem 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol170-mfcs2020/LIPIcs.MFCS.2020.30/LIPIcs.MFCS.2020.30.pdf#page=5) bound active points polynomially and reduce arbitrary advice to polynomial length for their deterministic one-way automata. [Uçan and Say, 2022, `2 and Lemma 13](https://doi.org/10.1016/j.ic.2022.104878) also distinguish the number and direction of advice heads. The present jump argument bounds reachable positions directly with two-way work motion and one-way input. It does not need a simulation that shortens advice.

Polynomial ball growth on trees of bounded degree and cutwidth also follows from [Chang, ITCS 2024, Propositions 4 and 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.26/LIPIcs.ITCS.2024.26.pdf#page=12). In a linear order the earlier vertices with an edge still crossing, together with the next vertex, give bags of a bounded-width path decomposition. The direct tree proof above avoids importing graph-class machinery.

The proposed step is to use the distinct landing sites at a boundary, then to locate **all** first changes by the ordered gap trees and a single budget of input advances. The tape can be overwritten arbitrarily often between these events. The estimate applies to actual configurations on one evolving tape. It is independent of the [earlier span model](../tape-update-transition/transition.md) at `f6ff7ba033948135cea52d78b0016623ba3a0cf2`, whose temporary control can grow with the lookup width. Priority and independent review are open.
