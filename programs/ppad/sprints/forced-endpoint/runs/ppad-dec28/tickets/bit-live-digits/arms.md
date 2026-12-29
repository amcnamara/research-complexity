# Two incompatible conditions on one bit

This is a test for the [fixed print subdivision](../bit-subdivision-width/proof.md) at `c74266c09c0979b41a8743d3b0b73af4a580e25a`. Work with the [mutual edge convention](../../../../../../CONTROL.md), old proposals $`S,P`$, new proposals $`F,G`$, first-bit colour and source zero. An exact directed subdivision plus isolates preserves zero and embedded colours. On the tests below require the same total $T$ of crossing edges on every image. Either prescribed pair of directed counts has this property, since every old graph here has signed imbalance zero. Some tests have mixed endpoints.

A **record** means all printed bits of a single output of one map, including its two binary names. Write $C$ for the maximum record length in the target. For this reduction it suffices that each bit of a record is fixed or a signed copy of a single old bit. Reuse and vertex fan-out are free. All incidence and path statements are exact.

## Old records

Reserve the colour $q$, a tag $t$, a path bit $b$ and a free bit $r$. Use

```math
 \begin{aligned}
 S_t&=t,& P_t&=t,\\[0pt]
 S_r&=t\land r,& P_r&=r,\\[0pt]
 S_q&=t\land\neg q,& P_q&=t\land b,\\[0pt]
 S_b&=\neg t\lor q,& P_b&=0 .
 \end{aligned}
```

Use some helper indices whose proposals in both directions are the same one of $`0,t,r,t\oplus r`$. On any mutual edge $`X\to Y`$ the tag and free bit agree at both ends. At tag zero the free bit is forced to zero. Hence each helper has its prescribed value at both ends. All other ordinary records are either constant zero or XOR in $S$ and AND in $P$. In the absence of special wiring, let their names read helpers of value zero.

An **arm** consists of a pair of distinct ordinary indices $`i,j`$, disjoint across arms. Let the successor at $i$ name $j$ and a helper with value $A$. Let the predecessor at $j$ name $i$ and a helper with value $B$. Keep the other records at these indices at their defaults. On a mutual edge we require

```math
             Y_i=X_j\oplus A,\qquad X_j=Y_i\land B.                \qquad (1)
```

One offset may switch among $`0,r,t\oplus r`$, with the other fixed at $t$. Either choice of the switching side works. Use three names consisting of a base helper and two neighbours, each differing from the base in one distinct digit of that name. The three settings are idle, require zero, require one. The three records differ in **only those two old positions**. In particular a change from idle to either requirement changes one digit.

At $`t=0`$ all data and helpers vanish. The unique edge has $`(q,b)`$ changing from $00$ to $01$ at zero. Also $`P(0)=0`$. At $`t=1`$ the two equations (1) have a solution exactly when $`A\land B=0`$. With $`B=1`$ a solution requires $`A=0`$ and the two bits are equal and free. With $`A=1`$ a solution requires $`B=0`$ and gives $`X_j=0,Y_i=1`$. Thus a switched arm imposes the indicated requirement on $r$, and every idle arm permits either value.

Each simultaneous solution for the data supplies exactly the two edges with $`(q,b)`$ equal to $`00\to10`$ and $`10\to01`$. The same assignment to the **pair** of data words is used on both. They need not join, since the arrival data may differ from the departure data. Both edges are detached from zero. They give one crossing of each sign. There are no other edges, because the remaining equations set all other data to zero and the displayed path-bit rules have just these two mutual pairs at tag one. This also excludes stray edges from arbitrary malformed words.

Select two arms. Leave all other arms idle. Index the four tests by bits $`a,b'`$ by making the first require $a$ and the second require $`1-b'`$. On the diagonal $`a=b'`$ the old graph has **only the edge from zero**. Off the diagonal there are detached edges requiring at least two crossings after subdivision. Consequently the entire source path of either diagonal image uses $T$ crossings. The source path of a mixed setting can use at most $`T-2`$.

## Separating the effects of different arms

Suppose there are $L$ arms. For each arm $s$ let $`U_s`$ be a set of target coordinates. Assume these regions are disjoint, avoid the first bit, and have the following property over all three-way settings.

> If only arm $s$ changes, the two successor maps send words agreeing outside $`U_s`$ to words still agreeing outside $`U_s`$.

In particular, data may evolve for arbitrarily long times inside a region. A sufficient condition is that every successor record outside it is unchanged and reads no coordinate inside it. There is no similar assumption on $G$.

Fix a predecessor output $j$. Form the following set $`N_j`$ of arms.

1. Include the owner of $j$, if any, and every arm with a switching digit copied in this predecessor record. There are at most $C$ arms of the latter kind, even with repetitions.
2. Include the owners of the two names read with all arms idle. For each arm with a digit in the record, also include the owners of the names read at either nonidle setting of that arm alone.

The size is at most $`1+C+2+4C=3+5C`$. If a pair of arms is contained in none of these sets, then for each $j$ at least one arm of the pair can change without changing that predecessor record, its returned coordinate $j$ lies outside the region of that arm, and its actual inputs avoid the region. Indeed at most one arm of the pair can affect the printed record, so the list in item 2 includes **all** its possible reads on the four tests.

By counting unordered pairs such a pair exists if

```math
                      L(L-1)\gt n(3+5C)^2.                      \qquad (2)
```

### Why the shorter segment survives

Take the diagonal settings $`00,11`$ and the mixed setting $10$. Iterate their three successors from zero without first checking the returns. At every time the mixed word agrees with the $00$ word outside the first region, and with the $11$ word outside the second region. This follows by induction from the assumed property. Hence their colours coincide.

Until the shorter diagonal path ends, each diagonal predecessor at the arrival returns its own previous word. For each mixed predecessor output $j$, use the diagonal differing in the arm absent from $`N_j`$. The printed record is identical, its inputs agree by induction and the previous words agree at $j$ too. Thus the mixed predecessor returns the previous mixed word at **every** coordinate. The mixed path from zero therefore contains the whole segment with the shorter diagonal's $T$ crossings. It cannot repeat a vertex, since its valid source has no incoming edge and mutual edges have indegree at most one. This contradicts the bound $`T-2`$.

This proves the obstruction under (2). The [earlier fixed-successor test](../bit-linear-subdivision/control.md#two-directions-of-the-path-test) at `dd920eac518286780f7b67a218f8b4541a422786` could use the same orbit in every print. Here the successors, the traversed words and the predecessor input names can all differ. Merely changing a hidden coordinate can join or split paths. The detached crossings are what rule out the surviving segment.

## Checks

[Segments.lean](Segments.lean) proves the two local Boolean claims, the agreement step for a record avoiding a region, the two-region path argument and the crossing count under that argument. The axiom reports give none for `crossing`, `avoid`, `fork` or `reset`, `Quot.sound` for `step` and at most `propext`, `Classical.choice` and `Quot.sound` for `survive` and `splice`. The physical placement and the graph interpretation are hand proofs.

[arms.py](arms.py) uses complete sorted two-name records on 64 bits and three arms. The fixtures vary the halves of the two addressed indices, both switching directions independently and every idle or required setting. They check the printed bit differences and compare the parsed mutual graph against an independent list from the free-bit conditions. After the forced zeros, the 864 prints test 7,077,888 possible tails, 1,728 digit changes from idle and 4,320 actual edges. The test allows different departure and arrival data.
