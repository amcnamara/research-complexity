# One missed query that defeats two list bounds

**Supervisor control for reuse, 27 December 2026.** In the [one-miss model](../../../SPRINT.md#opening-independent-review) there is a family of width $2k$ and binary size $O(k^2)$ on which the following two sufficient conditions both fail.

* With polynomially many [selected-column tests](../tickets/sn-pairs/repair.md) at least one test must have gap $`k-O(\log k)`$ or larger. This holds even for arbitrary ordinary predicates and for the version testing only realizable rejecting unions.
* A disjunction of [projected terms](../tickets/sn-two-labels/projection.md) needs exponentially many distinct conjunctions, allowing both orientations in the same disjunction. The number of distinct positive deficits for the full projected families also grows.

The query itself has a positive circuit of size $O(k^2)$ on the child tables. This separates the two conditions from the ability to share intermediate answers. It leaves open the general layer question in `sn-layer-unions`. The argument uses [the block with a distinguished class](../tickets/sn-pairs/examples.md) and [the projection comparison](../tickets/sn-two-labels/result.md), both read at `ef095a7fd949fa08b3545f4cdc909b8045f247a8`.

## One large rejecting class

Fix $`k\ge2`$, a set $M$ of $2k$ positions, a distinguished position $z$, and $`A=M\setminus\{z\}`$. The two children independently choose $k$-subsets $p,q$ of $M$. Each side has its own copy of the input labels. Let

```math
 K(p,q)=[p\ne q]\land [z\in p\cup q].
```

If $p$ omits $z$, the slice asks whether $q$ contains $z$. Otherwise it asks whether $q$ hits the complement of $p$. The same descriptions hold in the other direction. For arbitrary **nonempty** families of enabled choices with respective unions $X,Y$, existence of an accepted pair is exactly

```math
 [z\in X\cup Y]\land [|X\cup Y|\ge k+1].                         \qquad (1)
```

Indeed if one choice contains $z$ and all pairs reject, every opposite choice equals it. That forces every choice on both sides to be identical. The converse is immediate. Test nonemptiness separately, then OR corresponding table bits and count with the positive prefix recurrence for thresholds. This proves the quadratic upper bound even on unions coming from shared wires.

## Counting tests

For each $k$-subset $W$ of $A$ select two different points $i,j$ in $W$. Use the accepting pair

```math
 p=(W\setminus\{i\})\cup\{z\},\qquad
 q=(W\setminus\{j\})\cup\{z\}.
```

Fix one test selecting slots in the two tagged copies of $M$. It detects a pair if the projected pattern has weight at least its threshold $r$ and its predicate accepts. Denote the maximum weight of a projected rejecting union by $b$. Soundness requires rejection of **every** subpattern of each such union of weight at least $r$. Let $S$ be the underlying positions of $A$ selected on at least one side.

Two kinds of rejecting inputs suffice.

1. For every $k$-set $D$, the diagonal $D,D$ rejects. If the detected pattern mentions at most $k$ distinct positions after forgetting sides, it fits in one such diagonal. Thus it must mention all $k+1$ positions of $`W\cup\{z\}`$, so $`W\subseteq S`$.
2. The input $A,A$ rejects every pair. Its projected union contains all selected slots except possibly the two slots for $z$. Every position in $`S\setminus W`$ contributes at least one slot absent from the detected pattern. Consequently, writing $a$ for the weight of that pattern,
   $`|S\setminus W|\le b-a+2\le b-r+2`$.

If all gaps are at most a nonnegative integer $c$, each test detecting any witness has $`|S|\le k+c+2`$. The number of tests must be at least

```math
 \frac{\binom{2k-1}{k}}{\binom{\min(2k-1,k+c+2)}{k}}
 \ \ge\ 2^{\max(0,k-c-3)}.                                     \qquad (2)
```

Removing a position from a ground set of size at most $2k$ discards at least half the $k$-sets. This proves the claimed gap bound even when tests can overlap and change their selected slots and thresholds.

The same diagonal argument applies to any sound conjunction of positive membership bits, with nonempty children. To fire on one of these witnesses it must mention all $k+1$ underlying positions. It cannot fire for a different $W$. Therefore even a mixture of the two projected-list orientations requires at least $`\binom{2k-1}{k}`$ conjunctions. This counts terms in that representation, without counting repeated occurrences as separate physical gates.

## Why smaller projections cannot restore bounded deficits

For left anchor $u$ a compatible right choice $q$ must pair with every left choice containing $u$. Thus $`u\notin q`$ by the diagonal. If any projected right slot $v$ of $q$ is omitted, the left set $`(q\setminus\{v\})\cup\{u\}`$ contains the anchor and every retained position. Its diagonal would activate the term falsely. Every compatible choice must keep all its slots.

On the displayed witness only the anchor $`u\in p\setminus q`$ can work from the left. This position lies in $A$. Its compatible right choices are exactly all $k$-sets containing $z$ and omitting $u$. Besides $z$ they select $k-1$ positions out of $2k-2$. Relative to $q$ their deficits attain every value from zero through $k-1$. The reverse orientation gives the same range. This is a minimal true data word because deleting any present bit empties one side.

## Realization in a shared circuit

Let $L,R$ be the thresholds at $k$ on the two raw sides $X,Y$. Use the prefix recurrence with a skip and a take branch, so each proof selects exactly $k$ distinct inputs. Put $`V=L\land R`$. With a main tag $s$ and one probe tag $`t_{Z,i}`$ per side and position, write $`L_X=L,L_Y=R`$ and use the positive producer and guard

```math
\begin{aligned}
 D_0&=(s\land V)\lor\bigvee_{Z,i}(t_{Z,i}\land L_Z),\\[0pt]
 G&=\left(s\land\left([|X\cap Y|\ge k]\lor
     ([|X\cap A|\ge k]\land[|Y\cap A|\ge k])\right)\right)
     \lor\bigvee_{Z,i}\left(t_{Z,i}\land[|Z\setminus\{i\}|\ge k]\right).
\end{aligned}
```

A main proof passes the guard-zero test exactly for $K$. A probe proof passes exactly when its named position was chosen. Let $E$ be the upward closure of these accepted supports. It is the OR of the main tag with both sides required and (1) required, and the probe branches each requiring its tag, side threshold and named bit. These tests remain valid for any number of active tags because they ask for existence of one enabled support. Now use

```math
 (D_0\land\neg G)\lor(G\land E).
```

This equals $E$ everywhere. When $G=0$ every enabled proof of $D_0$ passes, and $E$ always implies $D_0$. The other branch forces the guard on its own proofs, adding only empty entries. Use private internal gates for the completion. Count the shared $L,R$ once in $D_0$. All omitted-position thresholds together cost $O(k^2)$ by prefix and suffix counts, combining at most $k+1$ threshold pairs per position. The entire source has $8k+1$ raw bits and one NOT.

The membership columns at each child are available via probes, incomparable and generate all slices, so they are precisely its prime columns. Its rows are prime because probe patterns have equal weight and are distinct, so row width $`\binom{2k}{k}`$ exceeds $2k$. At a live prefix choosing a positive number of positions, a context fixes the suffix. It asks for a constant, membership, or a union of memberships. Each prefix membership is available by taking a probe and any legal completing suffix. The full column is their union. At a take gate the chosen raw leaf can use a row, as can every tag. ORs above separate tag branches have a single exterior, and the private guard-forcing part has empty accepted matrices. This gives consistent width at most $2k$ and no other missed product. At $V$ the only nonempty column is $K$, and every product of two membership columns contains a rejecting diagonal since $`k\ge2`$. Both the exact pairs and $A,A$ used for (2) occur as actual data inputs.

[Finite replay](layer_control.py) checks every input and every selection of slots for $k=2,3,4$, including both slice descriptions and the forced projection test. At $k=4$ there are 35 designated witnesses. The largest counts passing the necessary point conditions at gaps at most zero, one and two are 10, 20 and 30. The gate analysis, width and asymptotic statements are hand proofs. Independent review and priority remain open.
