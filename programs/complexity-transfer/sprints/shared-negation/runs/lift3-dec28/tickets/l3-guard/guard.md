# One comparison for many possible prefixes

**GUARD · reuse · candidate.** A low positive and a higher negative are the only ordered pair that needs help. At their first different bit the guard needs a monotone signal in the opposite direction. Local tests of just those pairs suffice. The construction below evaluates each original binary gate once, including every gate of the continuation.

Use the [Lift3 scope](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. At each sufficiently large order $v$ fix Lift2's ordered split host, constants, socket and tree choices, request order, matching and single charge on the first core vertex before the budget and circuit. On $`P=16v`$ ports accept all supersets of coherent edge-address rows and reject all subsets of words enabled by common two-entry edge tables at the required local parities. Other answers are free. Exact nonuniform DAGs count binary AND, OR and unary NOT once per physical gate, including input complements. Constants, inputs, wires, fan-out and depth are free. The source has size $`s\le P^8`$ with $k$ NOTs. The lemma also holds on any two promised sets $R,D$ after a fixed substitution by constants and uncomplemented wires. No randomness or free tests enter.

## What information suffices

Read the first $j$ actual NOT **inputs** in topological order as the word $p$, most significant bit first, $`0\le j\le k`$. Use $`R_u,D_u`$ for inputs of each sign whose word starts with $u$. At each proper prefix $u$ ask for a positive test $`H_u`$ satisfying just

```math
 H_u(R_{u0})=1,\qquad H_u(D_{u1})=0. \qquad (1)
```

A demand on an empty set is vacuous. The tests are defined on the raw inputs and can be completely arbitrary outside these demands subject to monotonicity. Pay the size $T$ of their joint positive DAG, with all shared gates counted once. If the tests are supplied through a positive feature vector $B$, include its implementation in $T$.

**Exact information criterion.** Consider replacements for the first $j$ NOT outputs computed monotonically from $B$, the earlier pairs of producer and replacement bits and optionally the current producer. Combine them by the backward sweep below. With no size limit such a guard is possible precisely if

```math
 x\in R,\ y\in D,\ p(x)\lt p(y)
 \quad\Longrightarrow\quad B(x)\not\le B(y)
 \quad\text{coordinatewise}. \qquad (2)
```

Here the left comparison is lexicographic. If (2) holds, the upward closure in feature space of the low positives at each split excludes the high negatives there. Its DNF gives (1), possibly at high cost. Conversely, absent (2), the two histories through any matching common prefix have identical complementary pairs. At a common zero the positive needs replacement one, forcing one on the negative. At a common one the negative needs zero, forcing zero on the positive. At the first different bit the positive needs one and the negative zero even though the producer and features are ordered the other way. This fails for **all** continuations.

**Cost converse for one split.** Suppose the feature and replacement gates together cost $L$, with ports for earlier pairs and current producer. At a prescribed $u$ drive the producer ports through that prefix by its constant bits and the next producer by zero. Recompute the replacements as wired. Use the last replacement as the tail and apply (4) backwards over the prefix, one AND or OR per position since the producer bit is constant. This solves (1) at cost at most $`L+|u|`$ without the original continuation. Indeed any earlier error on one of the two sets has the right sign. If all earlier bits match, a low positive needs one at the next position, and a high negative needs zero even with its actual one there, hence also with zero. This argument does not claim simultaneous extraction of all splits for that price.

The smallest conflict is $`j=1`$, one positive with input bit zero and one negative with input bit one, no suffix required. With raw words $10$ and $01$ take the second bit as producer and its complement as output. Equal features fail, while the first raw bit as a feature succeeds. No smaller number of tested bits or of opposite words admits a strict inversion. Even every fixed guarded comparison together, followed by arbitrary positive postprocessing, fails on this pair. Each such comparison gives an ordered pair of answers in the wrong direction. This statement concerns the specified interface. Exposing other internal signals changes $B$.

## The physical guard and an interval price

An interval $`I=[a,b]`$ of $j$-bit integers suffices when all positives have $`p\ge a`$ and all negatives have $`p\le b`$. Only ask for (1) **inside** $I$, at splits with both children meeting $I$. In particular negative inputs below $a$ may take any earlier exit. Use the binary tree of prefixes of $I$. Give a node with only the zero child test one, and a node with only the one child test zero.

Copy the source once. Denote the resulting wire entering removed NOT number $i$ by $`g_i`$. Replace its output everywhere by $`z_i`$. Start with a true root flag. At each depth use the following gates, with $u$ ranging over the retained nodes at that depth and children formed only when needed.

```math
 z_i=\bigvee_u(F_u\land H_u),\qquad
 F_{u0}=F_u\land z_i,\qquad F_{u1}=F_u\land g_i. \qquad (3)
```

Keep the remaining $`k-j`$ NOTs with all their shared inputs. Start the tail $Y$ at the modified output. In reverse order through the removed gates update

```math
 Y\gets (g_i\land z_i)\lor((g_i\lor z_i)\land Y). \qquad (4)
```

A matching pair passes the tail. Until the first erroneous replacement, only the true prefix flag is live, all earlier substitutions equal the old NOT outputs and the current producer is true to the original computation. On an inside positive at a zero, (1) forces one. On an inside negative at a one it forces zero. Thus the first equal pair $`g_i=z_i`$ forces the correct sign. All later readings, flags and even the output can be wrong. This also covers direct output from a removed gate.

On a negative below $a$, while the prefix is retained a next one can only occur at a node with **no retained zero child**. Any retained zero child would contain a word below that negative. So a one gets the required zero replacement. The negative either exits earlier at a zero or reaches the first missing child, necessarily zero, and is forced to zero there. For a positive above $b$ exchange zero and one. With no error the unchanged continuation is exact. No actual negative is assumed to follow a positive.

Write $h$ for $j$ minus the common prefix length of $a,b$. For $`h=0`$ the fixed comparison costs at most $s$. Otherwise let $N$ count the retained internal nodes from the first branching node inclusive, excluding the common stem. A bound on the physical size with $`k-j`$ NOTs left is

```math
 s+T+E,\qquad E=3N+2h-2-2[ h\ge 2 ],\qquad
 N=\sum_{r=1}^{h}\left(\left\lfloor b/2^r\right\rfloor-
 \left\lfloor a/2^r\right\rfloor+1\right)\le b-a+2h . \qquad (5)
```

Indeed the stem has constant replacements and one guard gate per bit. Take the stem as matched for purposes of the deeper flags, since any error there already decides the answer. The first branch uses its test directly, with both first child flags free. The remaining level selectors use $`2(N-1)-(h-1)`$ gates and the internal child flags $`N-1-2[h\ge2]`$. Charge four gates per variable sweep position in place of one NOT, a net $3h$. This gives (5) before simplifying other constants. For one split with $`h=1`$ the overhead beyond $T$ is three. Setting $`j=k`$ leaves a monotone circuit. A proof excluding a monotone separator of size only $s$ cannot spend the extra $`T+E`$ without slack.

## Sparse exceptional outcomes

There is also a version priced by the number of **positive** labels, even if their numerical gaps are large. For each distinct positive $j$-bit label $c$ buy one positive test $`W_c`$ accepting its positives and rejecting all negatives with $`p\gt c`$. A label with no higher negative uses constant one. Let $T$ now be the joint cost of these tests. At position $i$ use

```math
 z_i=\bigvee_{c:\ c_i=0}
 \left(W_c\land\bigwedge_{r\lt i:\ c_r=1}g_r\right). \qquad (6)
```

Until the first error a positive at a zero gets one from its own term. On a negative at a one every eligible term has earlier label bits coordinatewise at most the true earlier bits, hence $`c\lt p`$, so its test is zero. This proves (4) again. No matching or order condition on the remaining bits is needed. If (2) holds the upward closures give these tests as well.

Let $`l_c`$ be the last zero position, numbering from one, or zero if absent. Let $d$ count positions with a nonempty OR. Update each term only on ones before its last zero. The updates plus OR gates cost $`\sum_c l_c-d`$, since each zero contributes one term and each nonempty OR saves one gate. Charge three net gates for (4) at those $d$ positions. The resulting bound is

```math
 s+T+\sum_c l_c+2d\le s+T+(B_++2)j, \qquad B_+=|\{p(x):x\in R\}|. \qquad (7)
```

In particular a default label plus $B$ exceptions needs at most $`B+1`$ tests and one continuation. This upper bound does not make a test cheap merely because it concerns one label.

## Origins and verification

All repository links here refer to `c060812c806717c8acbca153a2de1d39121b3dfc`. The [fixed comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md), [reached-prefix hypotheses](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-mixed-guards/proof.md), [controlled split prices](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/scalar.md) and [variable replacement sweep](../../../../../../../nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/sources.md) are antecedents. In the controlled split problem the test points high on specified negatives and low on specified positives to **use** a NOT. Here (1) points the other way to **remove** it. Compare also [one-pass addressing](../../../../../../../monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-splice/review.md). Formula (4) itself is old. The proposed change is to pay only for inverted pairs, with interval clipping and local selection in the same pass.

[Guard.lean](Guard.lean) checks the arbitrary-tail overwrite, sufficiency of the branch demands and the ordered-strategy obstruction. With Lean 4.19.0 and trust zero all three reports list only `propext`. The translation of circuit wiring into those hypotheses, selectors and costs are hand proofs. [replay.py](replay.py) builds physical multiplexer DAGs with the same producer used directly and via its complement. Through five NOTs the 968 interval and prefix cases gave 144,184 evaluations, 33,060 on each exterior side, 60,335 with at least one spoiled producer and 10,934 with a wrong unguarded tail. Those controls for (3)–(5) vary free readings in two ways. A separate check of (6) covered 36,739 cases over all positive label sets through three bits. Neither check enumerates general circuits.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard
python3 -B "$d/replay.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Guard.lean")
node graph/github_math.cjs "$d/guard.md"
```
