# What a balanced gate must remember

Consider a deterministic binary monotone DAG exact on specified central layers. Its depth, sharing, constants and access to the source formula at design time are unrestricted. A **proof** on a positive input unfolds from the output, choosing one true child at each OR and both at each AND. A gate can occur more than once. At one occurrence split the proof into the subtree below that occurrence and everything else, called its context. We count distinct label positions used on both sides. Repetitions within either side are free.

## Claim

For sufficiently large multiples $N$ of four, set

```math
D=\lfloor\log_2\log_2\log_2 N\rfloor,\qquad d=\lfloor(D-1)/3\rfloor,\qquad r=8d,\qquad a=N/2.
```

Let $q$ be the largest power of two at most $N/(24d)$. We give a total monotone function on $N$ bits with a De Morgan formula of size at most $`N^5`$. At a conjunction the halves check equal numbers of label positions. On each of $`q^d`$ specified positives of weight $a$, its left side requires one negative literal per address row. Every one of the $`q^d`$ sets of negative requirements occurs.

Use $D$ consecutive layers starting at $a$. Suppose each specified positive has *some* simulator proof with *some* gate occurrence satisfying both conditions.

* Its subtree uses between $3d$ and $6d$ distinct label positions, inclusive.
* At most $k$ label positions occur in both that subtree and its context. Every other kind of input can occur on both sides for free.

Let $s$ count distinct underlying gates chosen, one occurrence per input. For $`0\le k\le 2d`$ put $`t=\max(0,k-d)`$. Then

```math
s\ \ge\ \frac{q^d}{\displaystyle\sum_{i=0}^t {8d\choose i} q^i}\ \ge\ 2^{-8d}q^{\min(d,2d-k)}. \qquad (1)
```

In particular $`s\ge q^d`$ for $`k\le d`$. Any proof using all $8d$ labels admits a balanced occurrence by descending while a child uses at least $3d$ labels. At the stopping occurrence the union has fewer than $6d$ labels by binary fan-in. The extra hypothesis concerns overlap there or at some other balanced occurrence.

The [upper constructions](control.md) attain $`q^{\min(d,2d-k)}`$ distinguished gates with polynomial cost per choice. Thus losing an unbounded number of positions from $2d$ precludes polynomial size under this hypothesis. Overlap $`2d-O(1)`$ suffices on this family. In particular the targets themselves have small monotone formulas. The same targets have small zero-overlap constructions on each layer individually.

## The total function

Index two public bit arrays $W,Y$ by $d$ rows and by the field $`\mathbb F_q`$. There are $r$ label positions, each a block $`L_j`$ of $q$ input bits interpreted as a subset of that field. The remaining $`N-10dq`$ bits are ignored by the target. Use $r$ distinct field points, possible since $`q\ge 10d`$. For $`u\in\mathbb F_q^d`$, let $`c(u)`$ list the evaluations there of the polynomial of degree below $d$ taking values $u$ on another $d$ distinct points. Any $d$ positions determine $u$ by interpolation, since a nonzero polynomial of degree below $d$ has fewer than $d$ roots.

Write

```math
T_{ij}=\bigwedge_{h\ne j}Y_{ih},\qquad E_{ij}=W_{ij}\land T_{ij}.
```

An eligible message $u$ has $`E_{i,u_i}=1`$ in each row. A label block is multiple if it contains at least two values. A message matches a nonempty block $`L_j`$ if the block is multiple or contains $`c(u)_j`$. The target $F$ requires every label block nonempty and at least one of the following.

1. Some row of $W$ has at least three entries set.
2. More than $d$ label blocks are multiple.
3. Some eligible message matches every block.

All conditions are monotone. A double label makes its position unconstrained. Both bypass conditions are false on the mixed inputs used below to contradict correctness.

For the **hole input** of $u$, set just $`W_{i,u_i}`$ in each row, set all of $Y$ except $`Y_{i,u_i}`$ in each row, and put exactly $`c(u)_j`$ in block $j$. Use the same $`a-dq-r`$ padding bits for every message. These inputs have weight $a$ and are positive. A second set of **filled inputs** fills the $d$ holes and drops $d$ fixed padding bits. There are enough padding bits in both cases, including at least $r$ unused ones, by $`10dq\le 5N/12`$ and the choice of $d$.

## A signed formula with this cut

First construct a positive test for condition 3 when at most $d$ labels are multiple. It works on any subset of at least $2d$ label positions with that limit on multiples. Require all local blocks nonempty. For **every** choice of $d$ local positions require that some chosen block be multiple or that the message interpolated from those blocks be eligible and match all local blocks. At least one choice consists of singletons. If a message works, every singleton choice decodes that same message. Conversely a passing singleton choice gives a witness. The argument allows additional tests on the decoded message, including specified linear forms and positive public tests indexed by its symbols.

Use a binary basis of $`\mathbb F_q`$. On a singleton block, OR the entries with bit one and separately those with bit zero to supply both rails of that bit. Interpolation and re-evaluation give binary linear forms in the input bits. Compute parity and its complement by a balanced tree using both rails. For example, the positive output for two bits is the OR of the two unlike pairs. A formula for one parity rail on $b$ bits has $`O(b^2)`$ leaves by padding to a power of two. Equality to a field value uses one rail per bit. OR over field values to test eligibility or matching. The extension off singletons is monotone, and a choice containing a multiple block already passes its first disjunct. With more than $d$ multiples overall, condition 2 suffices. Denote this global monotone test for condition 3 by $V$.

Split the labels in halves $I,J$. For two more positive tests $`M_I,M_J`$, use the row vectors $`(T_{ij})_j`$ as input rails for message symbols, with the same bit conversion. Require the resulting evaluations to match every label in the indicated half. This is exact when the rows of $T$ are singletons. Use the following conjunction for the branch with no full row of $Y$.

```math
A=\left(\bigwedge_i\bigvee_j(W_{ij}\land\neg Y_{ij})\right)\land M_I,\qquad B=\left(\bigwedge_i\bigvee_j T_{ij}\right)\land M_J.
```

Require nonempty labels throughout. In place of condition 3 use

```math
(A\land B)\ \lor\ \left(\left(\bigvee_i\bigwedge_j Y_{ij}\right)\land V\right).
```

The conjunction forces exactly one hole in each row of $Y$. Its choices in $A$ must name the holes and be marked in $W$. With no full row, any eligible message forces this very configuration. With a full row only the second branch applies. Therefore the formula computes $F$ on the entire cube. Distribute nonempty tests inside the branches and split them by half at $`A\land B`$. On the hole inputs only this conjunction can serve, and each negative set is forced. Both halves test $4d$ blocks. They can use identically sized evaluation trees by including both rails for each input bit with fixed coefficient masks. The two extra row conditions cost $`O(dq^2)`$ in total, so the halves have comparable tree size.

Even replacing a single $`\neg Y_{ij}`$ by one can cause a false positive. Take messages differing only in row $i$, with the first using $j$. Form the union of their hole inputs on $W,Y$ and padding. Use only the first codeword on $I$ and the second on $J$. Each half sees all the positive row rails of its own message. The modified conjunction accepts. No message fits both halves by interpolation, and neither bypass applies. This input has weight $a+2$.

Enumerate at most $`2^{8d}`$ choices of positions for either the interpolation test or the multiple threshold. A message bit rail using $T$ costs $`O(q^2)`$ leaves before parity. An evaluation bit needs at most $`O((d\log q)^2)`$ such copies. A match test tries $q$ field values and uses $`O(\log q)`$ bits per value. Tests on singleton label inputs cost no more, including eligibility checks. Public overflow can use a disjunction over triples. Even without sharing, binary expansion including literal NOTs costs $`2^{O(d)}q^3(d\log q)^{O(1)}`$, below $`N^5`$ for large $N$. The only negative literals are the entries of $Y$ in $A$, once each.

## Splicing after arbitrary rewriting

A proof at a hole input must use its one live bit in **every** label block. If it missed a block, delete that bit and set an unused padding bit. The proof would still accept at weight $a$ despite the empty block. This works for filled inputs as well.

At the selected occurrence for $u$ let $`P_u,Q_u`$ be the sets of label positions used in the subtree and the context. Their union is all $r$ positions. Let $`b_u=|P_u\cap Q_u|`$. Record the gate and $`\max(0,b_u-d)`$ positions of the intersection with their actual field values, choosing the first such positions in a fixed order. This gives at most the denominator of (1) possible records per gate.

Suppose distinct $u,v$ have identical records. Orient them so that $`|P_u|\le |P_v|`$. Replace just the chosen occurrence in the proof of $v$ by the subtree for $u$. For any monotone DAG this is a proof at any input containing all resulting leaves. Other occurrences of the gate can make their own OR choices.

Turn on the union of the two original public and padding supports. For labels take just the bits from $`P_u`$ at their values for $u$ and $`Q_v`$ at their values for $v$. The number of distinct label bits is at most

```math
|P_u|+|Q_v|-\max(0,b_v-d) \ \le\ r+b_v-\max(0,b_v-d) \ \le\ r+d. \qquad (2)
```

Indeed the recorded positions give actual duplicate bits. Public weight rose by at most $2d$, one extra $W$ entry and one filled $Y$ hole per differing row. The mixed input has weight at most $`a+3d\le a+D-1`$. If it is below $a$, add unused padding bits until it reaches $a$. At most $r$ suffice. No row of $W$ has three entries.

If any label is empty, the target rejects. Otherwise (2) permits at most $d$ multiple labels. Outside $`Q_v`$ we see singletons of $u$ on

```math
r-|Q_v|=|P_v|-b_v\ \ge\ 3d-2d=d
```

positions. Outside $`P_u`$ we see singletons of $v$ on at least $`r-6d=2d`$ positions. A matching message must equal both. This contradicts correctness on the band. Records are therefore injective, proving (1). For a subset of the specified positives use its cardinality in place of $`q^d`$ in the numerator.

This prices the retention of a balanced cut with limited duplication of label checks. It applies even if proof choices, label partitions and gate locations depend on the input and all public bits are freely shared. It leaves arbitrary high-overlap monotone DAGs available.
