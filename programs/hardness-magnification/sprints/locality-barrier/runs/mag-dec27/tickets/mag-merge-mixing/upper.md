# Routing parity checks for the changed words

**MERGE · Candidate upper bound.** Use [the same decision model](lower.md). We extend the [supervisor's decision construction](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md) from $`r=B`$ to every $`1\le r\le B`$. The only required output is one exact membership bit. Write
```math
 F=\frac{\ell}{\log(1+r/s)},\quad G=\frac{\ell}{\log(2+r/s)},\quad
 \ell=\log s,\quad s=n^2,\quad H=s\ell,\quad
 B=2^m=\Theta(s^2\ell),\quad L=N/B .
```
Here logs have base two. For all sufficiently large $n$ the construction works even for an arbitrary nonempty $`Y\subseteq\{0,1\}^N`$ of size at most $`2^h`$ with $`h=\lceil2H\rceil`$. This includes the exact paid slice by [the reachable-gate count](lower.md#a-shared-word-on-any-large-set-of-suffixes). The bounds are
```math
 Q=O(LF),\qquad A=O(B),\qquad
 J=O(n/\log n),\qquad \text{total pins}=O(NG) . \qquad (7)
```
Here $A$ is maximum arity and $J$ maximum number of gates on a path. Every gate reads raw positions of at most $r$ blocks and returns one bit. All pins are fixed, even if the data determine which input a gate uses. We may choose the gate functions separately. There is no preprocessing by ordinary gates and no advice or randomness on the decision input.

For $`r=B`$ the supervisor routes all $B$ bits per selected word, using $B$ gates per bucket of up to $B$ blocks. Simply decreasing the bucket size would spend $`\Theta(LB/r)`$ gates. We route $`O(rF)`$ bits per bucket instead. Set $`v=\max(s,r)`$. A bit of a word's encoding will use at most $`\lceil B/v\rceil`$ of its positions. Keeping $`v\ge s`$ limits raw pin reuse even when few blocks can meet at a gate. It is essential to exclude words outside the local projection before relying on this encoding.

## A short list of small parity tests

Fix one block with live words $`P\subseteq\{0,1\}^B`$, the projections of $Y$ there. Put $`d=\lceil16\ell/\log(1+v/s)\rceil`$. There are at most $`5vd`$ parity tests with distinct result vectors on $P$. Each uses at most $`\lceil B/v\rceil`$ positions. Each position is used exactly once per round, for a total of $d$ occurrences.

In one round send each position independently to a uniform bin in $`[4v]`$. Use the parity of the bits in each bin. For two words differing in $j$ positions, collision requires that all $j$ differing positions occur with even multiplicities by bin. Odd $j$ is impossible. For positive even $j$ take $`a=\min(j/2,v)`$. By the [ORACLE incidence estimate (3)](https://github.com/amcnamara/research-complexity/blob/bc19100059a6b24fb5176e7b0ce732dbb5e0c7b1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-incidence/incidence.md#a-probability-bound-for-any-fixed-difference), the probability is bounded by
```math
 \left(\frac{2a}{4v}\right)^a
 \le 2^{-(j/2)\log(1+v/j)} . \qquad (8)
```
Indeed condition on all but $`2a`$ draws. Split those $`2a`$ into two batches of $a$. If $p$ is the distribution of their individual parity vectors, the probability of any specified sum $z$ is $`\sum_x p(x)p(x+z)\le\sum_x p(x)^2`$ by Cauchy–Schwarz over binary vectors. The latter is the probability of an even outcome, bounded by pairing equal draws in at most $`(2a)^a`$ ways with probability $`(4v)^{-a}`$ per pairing. For $`j\le 2v`$ use $`4v/j\ge1+v/j`$. For $`j\gt2v`$ use $`(j/2)\log(1+v/j)\le v/(2\ln2)\le v`$.

Take $d$ independent rounds. For $`1\le j\le s`$, (8) gives collision probability at most $`2^{-8j\ell}`$. It depends only on the difference support. Sum over at most $`B^j\le2^{3j\ell}`$ supports at each such weight. For $`j\gt s`$, monotonicity of $`x\log(1+v/x)`$ gives probability at most $`2^{-8H}`$. Sum now over at most $`2^{2h}`$ pairs of live words. The total tends to zero. Fix successful choices for this block and repeat the existence argument separately at every block. There is no simultaneous random draw with an unaccounted factor of $L$.

To meet the arity bound, **split each bin** into parts of size at most $`\lceil B/v\rceil`$ and output the parities of the parts. The parity of the original bin is their XOR. Equality after splitting implies equality before splitting, so no decoder needs extra wires for the original bins. A round has at most
```math
 4v+B/\lceil B/v\rceil\le 5v
```
nonempty parts. Pad with empty tests if needed. This completes the claim. Only the fixed subsets are defined at this point. Computing these tests separately at every block would cost too many gates.

Here $`d=\Theta(G)`$ and $`vd=\Theta(rF)`$. For $`r\le s`$ both $`vd`$ and $`rF`$ are of order $H$. For $`r\ge s`$ use $`v=r`$ and $`F=\Omega(1)`$. Also $`H\ln2\le rF\le B\ell/\log(1+B/s)=O(B)`$ by $`\ln(1+x)\le x`$ and monotonicity of $`x/\log(1+x/s)`$. Thus $`H=O(vd)`$ and $`vd=O(B)`$ uniformly. The full list of selected digits for a bucket fits into one gate's arity budget.

## Pick the reference and list exact differences

These steps check and reuse [the supervisor's summary and overflow argument](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md#pick-a-reference). Set $`k=4h`$. Give every possible word in each block an independent fair color bit. Apply an independent uniform binary linear map to reduce the $L$ colors to $k$ bits. A pair of positives differing in more than $k$ blocks agrees on the colors with probability at most $`2^{-k}`$, and if the colors differ the probability of equal summaries is $`2^{-k}`$. The union bound over all pairs is at most $`2^{2h+1-k}\lt1`$. Fix the choices. For each summary realized on $Y$ choose one positive representative, and declare all other summaries invalid. Each positive differs from its own representative in at most $k$ blocks.

* Use $L$ one-bit gates, one per raw block, for the colors. Each summary bit uses a parity tree of arity $B$ over answers, costing $`O(L/B+1)`$ gates and depth $`O(n/\log n)`$. One gate validates the summary.
* At each block use one gate on the word and summary for the disagreement flag, and **one further gate** on the word for membership in its own projection of $Y$. Combine these local validity bits by a tree of ANDs using arbitrary gates. Require all valid. An absent word would make the global table negative and could imitate a live word on the small tests. For an invalid summary any fixed dummy reference will do, since the final gate rejects.
* List the flagged block names, with a length and overflow bit, keeping at most $k$ names. Group the flags $B$ at a time first. Then combine lists, preserving overflow and testing whether the combined count exceeds $k$. A list has $`w=O(kn)=O(n^3\log n)=o(B)`$ bits. The higher fan-in in lists is $`\lfloor B/w\rfloor=\Omega(n)`$. Use one gate per output digit per node, including overflow and length. The total is $`O((L/B+1)w)=O(L)`$ gates and depth $`O(n/\log n)`$. Overflow forces rejection.

This computation is deterministic on every input. The assignment and list of differences are known exactly on every surviving input, including negatives.

## Fixed routing under the direct block limit

As in [the supervisor's Hall argument](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md#read-the-deviations-on-fixed-wires), take three independent uniform permutations of the block names, each split into $`M=\lceil L/r\rceil`$ buckets of size at most $r$. Give all $`3M`$ buckets different names. A Hall failure on some $j$ blocks, $`1\le j\le k`$, puts their neighbors in some $j$ buckets after padding. For each permutation at most $`jr`$ positions are available, giving probability at most $`(jr/L)^j`$ by sampling without replacement. Thus the total failure probability is at most
```math
 \sum_{j=1}^k \binom Lj\binom{3M}{j}(jr/L)^{3j}
 \le \sum_{j=1}^k(6e^2jr^2/L)^j=o(1). \qquad (9)
```
Indeed $`M\le 2L/r`$ and $`kB^2/L=o(1)`$. Fix successful buckets. For every possible list of at most $k$ distinct names fix a matching assigning each name to a different incident bucket. The assignment is part of the truth tables on the common input list.

From the global list, compute a tag of $`b=\lceil\log(r+1)\rceil\le r`$ bits per bucket, naming its assigned member locally or signaling unused. Pay one query per bit. This costs $`O(Mb)=O(L)`$ gates with $`w=o(B)`$ pins each.

Use $`5vd`$ further gates per bucket, one per digit. Each gate has pins for the local tag and for the corresponding part of **each candidate word in that bucket**, using the previously fixed tests of that block. Its raw pins number at most
```math
 r\lceil B/v\rceil \le B+r\le2B .
```
These pins meet at most $r$ blocks. Return the parity of the assigned word's part, or zero when the bucket is unused. This is one arbitrary Boolean gate per digit, including the selection logic. The count is at most $`15Mvd=O(LF)`$. Each raw position appears exactly $`3d`$ times at this stage. Replacing a whole-word selector by this construction is where the saving enters. There is no indexing of raw wires by a data-dependent address.

## Merge selected restrictions and decide

The list specifies the selected block, if any, at each bucket. Each such word is live by the separate validity gate, so its test vector determines it uniquely. At each bucket produce the label of its restriction in the corresponding projection of $Y$, with failure on invalid encodings and the empty restriction for unused buckets. Each digit is an arbitrary gate on the local tag and at most $`5vd=O(B)`$ earlier answers.

Now use the [projection tree](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md#check-a-common-completion) on the selected restrictions only. The list specifies the exact coordinates of each child. These are disjoint because the same matching is used throughout. A failed child prevents a positive extension. Otherwise the labels determine the joint restriction. Index that restriction among projections on the union or return failure. Each label fits in $`h+1`$ bits. Take fan-in $`\lfloor B/(h+1)\rfloor=\Omega(s)`$ in labels and supply the list separately. Each digit of each node costs one gate. Including leaves the total is $`O((M+1)h)=O(LH/r)=O(LF)`$, and the path length is $`O(n/\log n)`$.

The final gate checks the guards and uses the root label, list and summary to test the unique table combining the selected restriction with the representative elsewhere. Every positive passes, since it has live restrictions, a valid representative, and at most $k$ differences. Conversely a surviving table has the recovered words on the assigned blocks and the representative at every other block. Thus a positive completion tested at the output is the actual input. Failure of joint extendibility can be detected at a merge even when every individual word is live.

## Total pins including earlier answers

The reference, list and tag stages have $`O(L)`$ gates and therefore $`O(N)`$ pins. At the routed parity gates there are $`3Nd`$ raw pins and $`O(Mvdb)=O(Lvd)=O(N)`$ tag pins. Leaf labeling requires $`O(MH(vd+b))`$ pins. This is $`O(Nd)`$ since $`H=O(vd)`$, $`b\le r\le v`$ and
```math
 \frac{MHvd}{Nd}=O\!\left(\frac{Hv}{Br}\right)
 = O\!\left(\frac{v}{sr}\right)=O(1).
```
Only the internal tree nodes and final test need global coordinates at this stage. There are $`O(M/s+1)`$ internal nodes, each with $`O(H)`$ queries reading $`O(B)`$ pins including the list. Their total of $`O((M/s+1)HB)=O(N\ell/r+HB)`$ is $`O(Nd)`$, since $`\ell/r=O(d)`$ for all $r$ and $`HB=o(N)`$. The final gate has $`O(B)`$ pins. This proves (7), including the requested $`O(QB)`$ bound by the arity cap itself.

Every operation, including conjunction and each parity digit, was paid as a one-bit query. Tags are unnecessary for separate arbitrary gate functions. If one Boolean language is requested, reserve lengths one and two to generate constant answers zero and one from pins in a single block. Use these two additional query gates for self-delimiting size and gate tags on longer calls. They cost $`O(n)`$ pins per query since $`\log Q=O(n)`$. These tags also fit the pin estimate because $`nLF=O(NG)`$ by $`rF=\Theta(vd)`$ and $`v/r\le s`$. The raw-block condition is unchanged. None of these local operations is claimed to have small ordinary circuits.

## Controls

[Routing.lean](Routing.lean) verifies the fixed-pin implication for an assigned digit, propagation of failure, and exactness of the guarded completion condition given coverage of differences and separation on live words. Lean 4.19.0 reports `propext` for `fixedPins`, no axioms for `failurePropagates` and `propext`, `Classical.choice` and `Quot.sound` for `correct`. Existence of the tests, routing, circuit realization, resource estimates and the choice of reference remain hand proofs.

[routing.py](routing.py) checks (8) exactly on 1,024 pairs of parameters, splits all 6,561 assignments of eight positions to three bins, and checks 175 parameter ledgers. A separate routing example uses two parity bins, split at the direct capacity $`\lceil B/r\rceil`$. This tests the logical interface, independently of the asymptotic parameter choice. On four blocks of four bits with 12 positives it tests all 65,536 tables at each of $`r=1,2,3,4`$. All 15 short lists have matchings at each limit. In each case 116 tables have live words but incompatible selected restrictions. Removing the local validity guard gives 874 false positives for each of the three compressed examples, and zero for the fourth, which reads the entire assigned word. The control uses an explicitly listed finite relation.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing
python3 -B "$P/routing.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Routing.lean")
```
