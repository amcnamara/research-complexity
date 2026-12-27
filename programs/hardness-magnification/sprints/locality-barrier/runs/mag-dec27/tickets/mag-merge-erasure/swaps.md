# Compatible swaps after adaptive exterior queries

MERGE · Candidate hand proof for exact MCSP at $`s=n^2`$. The [supervisor's fixed-probe argument](https://github.com/amcnamara/research-complexity/blob/3a22180445320adedd6b05accc9ab90a814bfb4f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-072444-hour-04.md#an-exterior-test-on-every-prescribed-face) suggests making random labels agree after erasing three coordinates. Its last step is [the previous MERGE exact-size construction](https://github.com/amcnamara/research-complexity/blob/f25571e215f71e112dd3110a0556ce45446b5dd7/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input). Here the next query may depend on every earlier answer. A search for opposite neighbors can reliably invalidate **all** single-coordinate erasures. We use a group of disjoint transpositions and preserve the entire exterior query path.

## Assumptions and conclusion

Write $`N=2^n`$, $`B=2^m=\Theta(n^4\log n)`$, $`h=n-m`$. All logs are binary unless marked. A table assigns a bit to each address consisting of an $h$-bit prefix and an $m$-bit suffix. Let $Y$ be the set computed with at most $s$ gates on the $n$ address bits. Count each binary AND, binary OR, unary NOT and constant once, with free input references, reindexing and fan-out. Gate lists give $`\log|Y|=O(n^2\log n)`$.

Fix a prefix $p$ with at least $`h/4`$ coordinates of each value. Write $x$ for its block and $y$ for the exterior. An exterior tree reads raw bits of $y$ one at a time and returns a bit $`z_p(y)`$. The only requirement on a message is, at every fixed $y$,
```math
M_p(x,z_p(y))=M_p(x',z_p(y))
\quad\Longrightarrow\quad
\mathbf1_Y(x,y)=\mathbf1_Y(x',y) . \qquad (1)
```
All objects are deterministic. A path of length at most $q$ can also be designated successful if its answers force the selector bit on all extensions. Allow unrestricted continuations on the other paths. A **short** trace below means one of those successful traces. Repeated queries can be answered from memory. Bounds hold for all sufficiently large $n$ and
```math
1\le q\le \lfloor n\log n/512\rfloor .
```
This includes the assigned $`\lfloor n\log n/(512\log\log n)\rfloor`$.

**Claim.** Under $q$-wise independent fair exterior labels, with probability at least $`1-\epsilon`$, where $`\epsilon=\exp(-n^{3/4})`$, the following holds. If the path is short, its selector value $b$ satisfies
```math
M_p(a,b)=M_p(a',b)\quad\Longrightarrow\quad a=a'
\qquad (2)
```
for **all** local patterns $a$ of charged suffix complexity at most $`s/3`$ and **arbitrary** $a'$. This is a property of the bit value $b$. One qualifying trace suffices for (2) on that entire branch. It does not assert that the actual exterior accepts $a$.

We analyze the first at most $q$ distinct tests, even on a long continuation. Their bits are fresh fair coins given the history, since each fixed history specifies fewer than $q$ earlier positions and fixes the next address. The proof has three steps.

## 1. Which queries can prevent swapping two directions?

Let $V$ be the at most $q$ distinct queried addresses. In this paragraph distance means Hamming distance on prefixes **within one suffix**. Addresses at different suffixes have no edges. For each address $c$, its star consists of the queried neighbors $`c\oplus e_i\in V`$ at distance one, where $`e_i`$ flips prefix coordinate $i$. Centers need not be queried. Call a center heavy if it has at least $`D=\lceil2\sqrt q\rceil`$ queried neighbors. Let $H$ be the number of heavy centers and $T$ their total star size.

Distinct centers share at most two neighbors. Let $`a_v`$ count heavy centers incident to $v$. Then
```math
T^2\le q\sum_{v\in V} a_v^2
 \le q(T+2H^2),\qquad DH\le T .
```
Consequently $`T\le2q`$ and $`H\le\sqrt q`$.

Process queries in their actual order. Activate each center **after** its $D$-th neighbor has been queried, breaking simultaneous ties in a fixed order. Before seeing the next answer, assign its address to the earliest active center adjacent to it if there is one. If assigned to center number $j$ in direction $i$, record the answer in slot $j$ of direction $i$. That slot cannot be filled twice. This produces one record per prefix direction, with at most $q$ filled entries in all. Only past addresses and the new query determine where to record the next answer.

The records capture all but $`O(q^{7/4})`$ unordered pairs of queried addresses at distance two. Captured means the two answers were recorded at the same center, in the two directions of their difference.

* At any heavy center at most $`D+2(H-1)`$ incidences can be missing. The first $D$ predate activation, and every later miss is shared with another heavy center. Pairs through a heavy center with at least one missing incidence number at most $`(D+2H)T=O(q^{3/2})`$.
* Form a graph on $V$ from the distance-two pairs with **neither** common center heavy. Two distinct vertices have at most $`\max(2D,6)`$ common neighbors in this graph. At distance four a common neighbor flips two of four positions. At distance two it flips one of the two differing positions and one other. In the latter case it belongs to one of the two stars between the original vertices, and that star must be light for the corresponding graph edge to exist. Other distances give none. With degrees $`d_v`$ and $`A=\sum_v d_v`$, counting ordered two-edge paths gives
```math
A^2\le q\sum_v d_v^2
 \le q\bigl(A+\max(2D,6)q^2\bigr).
```
Thus $`A=O(q^{7/4})`$. This argument concerns the realized queried set. No independence of that set and its labels is assumed.

## 2. Keeping directions of both prefix colors

Pad all records with empty slots to length $`\lceil\sqrt q\rceil`$. For the probability estimate retain just the first $`r=\lfloor(\log n)/16\rfloor`$ entries per direction in query order. Fix a target binary word $w$ on the slots. The weight of direction $i$ after $j$ tests is zero if its retained entries disagree anywhere with $w$, and $`2^k`$ otherwise, where $k$ is the number retained there so far.

For each of the two classes $`p_i=0`$ and $`p_i=1`$ the sum of its weights is a martingale. A new retained entry is chosen before its fair answer. Its direction's weight either doubles or vanishes with equal probability. Other updates have zero effect. Stop at the end of the trace or at $q$ and pad with zero increments. Each increment has absolute value at most $`2^r`$. The starting mass of either class is at least $`h/4\ge n/6`$. By the bounded-difference inequality and a union bound over both classes and all targets, the probability that any final mass is below $`n/8`$ is at most
```math
2^{1+\lceil\sqrt q\rceil}
 \exp\!\left(-\frac{n^2}{2048\,q\,2^{2r}}\right)
 \le \exp(-n^{3/4})=\epsilon . \qquad (3)
```
Indeed the drop is at least $`n/32`$, and the negative exponent has magnitude $`\Omega(n^{7/8}/\log n)`$. Equivalently one can get the one-sided tail by multiplying conditional exponential moments, using $`\cosh u\le\exp(u^2/2)`$ at each fresh coin and optimizing the parameter.

Now fix a successful realization of (3). Discard the directions whose **full** records have more than $r$ entries. There are at most $`q/(r+1)\le n/32`$. For this fixed trajectory each truncated record has mean weight one over uniform $w$, since its slots are distinct. Choose a single $w$ with total discarded weight at most $`n/32`$. Each class still has at least $`n/16`$ mass. Therefore each has at least
```math
\frac{n}{16\cdot2^r}\ge n^{15/16}/16
```
directions with their **entire** record matching the same $w$. In particular any two of these directions agree wherever both have an entry.

Take all pairs of these directions across the two classes. Delete the difference pairs of every uncaptured distance-two pair in $V$. Delete also any pair whose swap carries $p$ to a queried prefix, costing at most $q$ pairs since these swaps change both prefix bits. At least
```math
E\ge n^{15/8}/256-O(q^{7/4}+q)=\Omega(n^{15/8})
```
pairs remain. Swapping one such pair cannot identify two different queried labels. If the swap carries one queried address to a distinct queried address, their distance is two and the two records match at their common slot.

## 3. Simultaneous swaps and a charged witness

Choose $`k=\lceil3\log n\rceil`$ pairs independently and uniformly from the surviving set. With probability at most $`\binom k2 2h/E`$ two chosen pairs share a coordinate. Also consider the difference supports of all pairs of queried prefixes and of a queried prefix with $p$. There are at most $`q^2+q`$ such supports. If a support of size between four and $`2k`$ is a union of at least two disjoint chosen pairs, two of the draws must both lie inside it. The union bound for this event is at most
```math
(q^2+q)\binom k2 \left(\frac{\binom{2k}2}{E}\right)^2 .
```
Both bounds tend to zero. Fix a choice avoiding both events. Its swaps commute and generate a group of $`2^k`$ prefix permutations. Since every selected pair has opposite bits in $p$, the target orbit consists of $`2^k`$ different prefixes. No queried prefix belongs to it. Any two queried addresses in the same orbit have the same label. Indeed a product of swaps changes precisely the union of the pairs that it actually flips. The distance-two case was settled individually and larger unions were excluded. Suffixes are never permuted.

To realize the prescribed trace, form a key by replacing each selected pair by its AND and OR, leaving other address bits unchanged. Equality of keys is exactly equality of orbits. Recognize the target orbit by comparing just the prefix key to that of $p$. Repeat $a$ on it. Elsewhere put ones on the full keys of the prescribed ones and zero elsewhere. This satisfies every queried label, including those that would have made a projection impossible.

The keys cost $`2k`$ gates. For the prescribed keys share equality tests for chunks of at most $`g=\lfloor\log n\rfloor`$ bits using a binary tree of prefix conjunctions and shared literal negations. Each chunk costs at most $`4\cdot2^g`$ gates. Combining chunk tests per key and disjoining at most $q$ terms gives total inner cost including the target and selection of at most
```math
s/3+(q+4\cdot2^g)\lceil n/g\rceil+O(n)
\le (1/3+1/512+o(1))s\lt s . \qquad (4)
```
The constant case of no prescribed ones costs one gate. This is one positive starting table. The calculation uses the [SYNTH shared equalities](https://github.com/amcnamara/research-complexity/blob/9561db577c33ede7dcb5e2eb922c16ba67c7a0c2/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md#accepted-family).

Suppose a different $a'$ gave the same message on this branch. Replace $a$ by $a'$ independently at any subset of the target orbit. To make the next replacement, permute that copy back to $p$ by a group element. Membership in $Y$ is invariant by relabeling the inputs of an inner circuit. The off-orbit table is group invariant, so every query of the original path gets its original answer, including after earlier replacements. Inductively the same adaptive path is taken. The selector is forced to its old bit. By (1) the replacement preserves membership. Undo the permutation. The independent choices give $`2^{2^k}`$ distinct positives, impossible since $`2^k\gt\log|Y|`$ eventually. This proves (2).

This argument extends the [supervisor's prefix orbit test](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md) and [MERGE's guarded substitutions](https://github.com/amcnamara/research-complexity/blob/f25571e215f71e112dd3110a0556ce45446b5dd7/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/guard.md). It proves that each such message fiber is a singleton. Unlike a saturated witness, the particular starting table need not reject every change of the row.

## Finite and formal checks

[Star.lean](Star.lean) checks the doubling-or-zero update at a fresh slot, mean one over targets, the choice of a single target after discarding long records, and agreement at shared slots. The activation rule, graph estimates, martingale concentration, swap selection and circuit application remain hand proofs. The [earlier replacement lemma](https://github.com/amcnamara/research-complexity/blob/f25571e215f71e112dd3110a0556ce45446b5dd7/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/Guard.lean) covers induction over legal replacements. Lean 4.19.0 reports `propext` for `step` and `agree`, and `propext` with `Quot.sound` for `normalize` and `bothColors`.

[stars.py](stars.py) checks 131,072 parity-class subsets of the five-cube, 41 orders of overlapping large stars, 1,024 adaptive paths with 512 different address lists, 162 truncated records, 7,468 trajectory and target cases, and 192 mean identities. It checks 99,168 transported pins in 544 examples that block all single-axis erasures. At powers of two with exponents 256, 512, 1024 and 2048 it tests the displayed tail and pair estimates with the stronger read budget. These large integer examples only check slack at selected parameters.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-erasure
python3 -B "$P/stars.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Star.lean")
```
