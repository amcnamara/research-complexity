# Three variables suffice with both directions hidden

**Candidate for symmetry and the bounded inspection endpoint.** Fix a blank-input nondeterministic machine $M$ as below. One can effectively produce **one** first-order sentence $`\theta_M(E,S)`$ using equality and only $`x,y,z`$. The input $E$ is an arbitrary simple undirected graph. The auxiliary relation $S$ consists of the unordered consecutive pairs of one linear order of the entire carrier. The formula sees no order comparison, endpoint, direction, label, counting operation or arithmetic.

* Every true expansion has $E$ equal to one spanning undirected path. Every nonpath is rejected for **every** legal $S$.
* The sizes at which the **same graph** admits two auxiliary adjacencies giving different answers are exactly

```math
\{G_M(t):M\text{ accepts after exactly }t\text{ steps}\},
\qquad G_M(t)=3K_M(t+1)(2t+1).
```

* At this size fix any particular graph path. If $h$ counts accepting histories with transition indices distinguished, there are exactly $2h$ true adjacency relations, or $4h$ true auxiliary lists. From each true adjacency a rejecting one is obtained by exchanging ranks two and three of its recovered forward list, with the graph unchanged.
* The [two-variable problem](control.md) is globally decidable on all simple graphs and separately on path inputs, even with counting. This precludes such an effective machine translation in two variables.

No external orientation information is required. Reversing a whole list makes **no change** to its relation. The coding determines a direction for each path jointly from their two adjacencies. The promise on the auxiliary relation is essential to this argument. A path plus a detached cycle in place of $S$ can fool the formula.

## Exact machine convention and proof

There are $`d\ge1`$ two-sided tapes over a finite alphabet $`\Gamma`$, initially blank with all heads at zero. One step reads every head, chooses a table entry in the current state, writes and moves each head by at most one. Acceptance ends a history in a designated state, possibly initially. Take halting states to have no outgoing transitions. Let $g$ count transition indices plus one stop tag per designated state. Put

```math
\ell(j)=\min\{r\ge1:2^r\ge j\},\qquad
K_M=3\left(7+d(\ell(\lvert\Gamma\rvert)+1)+\ell(g)\right)+3.
```

Use the [directed successor result](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/result.md) with directed graph $D$ and directed linear successor $T$. It enforces a spanning directed graph path even on arbitrary digraphs. Its [history construction](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/machine.md) records one tape position of all tapes per cell in blocks of $`K_M`$ points. A row has one transition or stop choice. Opposite markers start at the origin and reach the two sides on the last row, giving $`2t+1`$ columns for $`t+1`$ rows. The [successor argument](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/direct.md) forces the correct horizontal progress without access to the underlying order. The directed model sizes are exactly $`K_M(t+1)(2t+1)`$ on accepting histories. For a fixed directed graph path the satisfying successors correspond bijectively to those indexed histories.

The hypothesis needed to save one position per source point is present in the directed formula itself. Its cell starts are $`A=d(D\cap T)`$, where $d$ here takes a relation to its domain diagonal. Disjointness of blocks excludes $`AT^iA`$ for $`1\le i\lt K_M`$. In particular two consecutive common forward steps would give a pair in $ATA$, impossible. This only uses the start and disjointness clauses.

Apply the [three-position interpretation](blocks.md). It replaces every source point by a graph segment in order $`(0,1,2)`$ and an auxiliary segment in order $`(0,2,1)`$. A common edge marks the pair $`1,2`$. A conflict in orienting that pair can occur only at a shared forward step. The absence of two consecutive agreements resolves it. A four-position version works for other path-supported sources without this condition. The guard recovers a directed auxiliary successor, so the directed theorem applies before making any assumption about the connectivity of $E$. Reconstruction then forces graph path support. There are two graph readings per satisfying source successor. Reflection interchanges them. The rank exchange produces an internal edge set allowed by neither reading. This proves both the time image and the counts.

The transfer handles positive source sizes. Truth is excluded at target size zero. On one or two points there is only one undirected adjacency of an order. On the machine family even time zero requires $`3K_M`$ points.

## Bounded inspection in both directions

The question is existence of one deterministic algorithm on a description and unary bound $n$ deciding agreement on every input through size $n$, polynomial in $n$ for each fixed description. Its polynomial can depend arbitrarily on that description. The inspector has unrestricted computational access to its inputs. There is no required procedure producing its exponent.

**Use the undirected inspector.** Since $`G_M(t+1)-G_M(t)=3K_M(4t+5)\gt0`$, disagreement through $`G_M(n)`$ is equivalent to acceptance by time $n$. Negate the answer to pass from agreement to acceptance. The target sentence is independent of $n$.

For the full problem take any fixed least fixed-point sentence $`\varphi`$ with auxiliary order over a finite relational vocabulary. Use its [synchronized blank machine](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/result.md#from-the-full-inspector-to-the-restricted-one-and-back). It guesses a positive size $j$, one structure and two orders on it and verifies different truth values. Malformed guesses reject. A fixed point of arity $r$ needs at most $`j^r`$ strict increases and one last check. The fixed formula yields a computable polynomial bound $`c(j+1)^a`$ for the verifier, including the guesses after selecting $j$. Use a unary prefix and separate timer tapes in parallel with the verifier. The prefix takes $`2j+3`$ steps. Each timer level runs the inner timer at $`j+1`$ positions, spends one step per position advancing or turning, then $`j+1`$ more resetting the head. One final step reads the latched answer. Thus accepting times are exactly

```math
T_\varphi(j)=2j+4+U_a(j),\qquad
U_0(j)=c,\qquad U_{i+1}(j)=(U_i(j)+2)(j+1)
```

for the positive disagreement sizes $j$. A branch writing the prefix forever never accepts. This time is strictly increasing and the timer covers the verifier. Consequently full agreement through $n$ is equivalent to undirected agreement through $`G_{M_\varphi}(T_\varphi(n))`$ for the **single** compiled sentence. Zero is harmless because the empty order is unique. Compilation costs a constant per fixed $`\varphi`$. Writing the composed bound in unary and running the target inspector take polynomial time per $`\varphi`$. Graph path support permits either graph domain for the target inspector.

**Use the full inspector.** Define $S$ from the auxiliary order by testing immediate succession in either direction. Conjoin symmetry and irreflexivity of $E$ to suppress inadmissible inputs. For inspection only on path inputs also conjoin an order-independent path test. Use reflexive transitive closure of $E$ by a positive least fixed point to require connectivity. Permit a singleton or require maximum degree at most two and a vertex of degree one. On finite simple connected graphs with at least two vertices this excludes precisely the cycle alternative after imposing the degree bound. The empty carrier can be rejected. Thus any truth away from the chosen class is immaterial. The same unary bound works.

This yields the full inspector equivalence on each domain. By [Chen and Flum, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), the existence question is equivalent to the existence of a p-optimal proof system for TAUT. Indeed an inspector plus evaluation on a supplied ordering implements the bounded semantics $`L_{\le}`$. In reverse, on a size $n$ structure with all relations empty disjoin the $`L_{\le}`$ model checks of the sentence and its negation. Invariance through $n$ is precisely when one succeeds. Handle zero directly. This argument leaves existence open and gives no algorithmic lower bound.

[Evidence and replay](evidence.md) identify the prior results, the part checked in Lean, and the remaining need for independent review.
