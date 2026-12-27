# Simultaneous address histories force linear width

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof. The [adaptive scan](../sb-adaptive/adaptive.md) uses linear width. Even with arbitrary changes to the table order, exact computation needs linear width.

## Statement

For $`n\ge1`$, let $`h=2^n`$ and $`N=h+2n`$. On every pair of $n$-bit strings $`x,i`$ and every $h$-bit table $V$ indexed by these strings, output

```math
F(x,V,i)=[x=i]\,V_i .
```

At each layer a deterministic branching program names one individual wire using the layer and current state. Its successor depends on these and the bit read. Every path reads all $N$ wires exactly once. The layer and transition descriptions are free. Width $W$ bounds all reachable states, including control, at each layer. The two final answer labels can be included. The proof only counts layers strictly before the last read when measuring simultaneous occupancy.

The minimum width $`W_*`$ satisfies

```math
n-\lceil\log_2 n\rceil\le W_*\le6n+4.
\qquad (1)
```

Thus $`W_*=\Theta(n)`$ and the optimal number of retained bits is $`\log_2 n+O(1)`$. In terms of the full length $N$ this is $`\log_2\log_2 N+O(1)`$. The upper bound is the pinned [exact construction](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md). We prove the lower bound below.

## What a state fixes

A node is a layer together with a reachable state. Its **read set** is well defined. For each history reaching that node complete its unread inputs with zeros. This preserves the history and makes every later read zero by freshness. The node therefore generates the same suffix of wire names on both completions. Since every wire must be read, these suffixes list identical remaining sets. Also, two histories at a node have the same output function of the unread wires. Any common assignment to them preserves both histories and yields identical continuations.

Use diagonal histories, those with $`x=i=a`$. For a node $v$ let $`A_v`$ be the set of address positions touched in **either** copy and $`T_v`$ the set of table indices already read. For a diagonal history write $`\alpha=a|_{A_v}`$. Its possible diagonal addresses form the subcube

```math
C(v,\alpha)=\{y\in\{0,1\}^n:y|_{A_v}=\alpha\},\qquad
|C(v,\alpha)|=2^{n-|A_v|}.
\qquad (2)
```

Indeed, setting every unread address wire to its value in any such $y$ completes the diagonal while preserving the history. Both copies of each untouched position are free.

**If some compatible cell has not been read, the node cannot merge this history with a different diagonal restriction.** Choose $`y\in C(v,\alpha)\setminus T_v`$. Set the unread address wires as for $y$. On this history varying only the unread cell $`V_y`$ changes the answer. For a second diagonal restriction $`\beta\ne\alpha`$ at the same node, at least one already read address bit disagrees with $y$. With the same unread address wires, either the two addresses disagree, or they agree at some address other than $y$. In either case the output is independent of $`V_y`$. This contradicts equality of the two output functions. Exactness on inconsistent addresses matters here.

**If every compatible cell has been read, the node and restriction determine all those cell values.** Call such a pair $`(v,\alpha)`$ covered, so $`C(v,\alpha)\subseteq T_v`$. Compare any two diagonal histories reaching this pair, possibly with different tables and different orders. For each $`y\in C(v,\alpha)`$ assign the remaining address wires as for $y$ and set the remaining table wires to zero. Both histories must return the same answer, which in each case is its own previously seen value at $y$. This holds for every $y$ in the cube. The argument does not require a literal copy of the table values in the state.

## One table for every shallow history

Fix an integer $`1\le d\le n`$ and put $`m=2^{n-d}`$. Choose a uniformly random table for the counting argument. At a given node with $`|A_v|\le d`$ there are at most $`2^d`$ diagonal restrictions. For a fixed covered pair that occurs at all, every table permitting its occurrence agrees on at least $m$ prescribed entries by (2) and the preceding argument. Thus its probability of occurrence, allowing **any** diagonal address, is at most $`2^{-m}`$.

There are at most $`(N+1)W`$ nodes including the initial and final layers. The following upper bound counts the union over nodes and restrictions.

```math
\Pr[\text{some covered pair occurs with at most }d\text{ positions touched}]
\le (N+1)W\,2^d\,2^{-m}.
\qquad (3)
```

The table choices governing the read order may be arbitrarily correlated with the event of reaching a node. We bound the whole event by containment in a set of tables agreeing on specific entries. There is no conditioning on a transcript followed by an independence assumption.

## Simultaneous occupancy at the first layer reaching the threshold

Suppose the right side of (3) is less than one and fix a table avoiding all those pairs. Over diagonal runs with this **one fixed table**, let $t$ be the earliest layer at which some run has touched $d$ distinct address positions. We count layers by completed reads. Such a layer exists because all wires are read. Every diagonal run at $t$ has touched at most $d$ positions, since each step touches at most one new position.

Choose a witnessing address $a$. List its $d$ positions in order of first touch. In addition to the run for $a$, take one run for each listed position, flipping that position in both copies of $a$. Any two of these $`d+1`$ runs differ at a listed position already touched by **both** by layer $t$. In fact, take the earlier of their flipped positions in the witness list, treating the unchanged address as having no flip. Both follow the witness through the choice of the wire for that position. All earlier replies agree, including all table replies. They now receive different bits on that wire. Their later orders may diverge freely.

If two of the runs share a node at $t$, their touched sets coincide and the restrictions differ on this common position. The chosen table ensures an unread compatible cell at that node. The first distinction argument rules out the merge. Hence $`W\ge d+1`$. This proves the finite alternative

```math
W\ge d+1
\quad\text{or}\quad
(N+1)W\,2^d\ge2^{2^{n-d}}.
\qquad (4)
```

## Choice of depth

Take $`n\ge4`$, $`d=n-\lceil\log_2 n\rceil-1`$. Then $`1\le d\lt n`$, $`m=2^{n-d}\ge2n`$, $`2^d=h/m`$ and $`N+1=h+2n+1\le2h`$. If $`W\le d`$ then

```math
(N+1)W\,2^d
\le 2h\,d\,\frac{h}{m}
\le \frac dn h^2
\lt h^2
=2^{2n}
\le2^m ,
\qquad (5)
```

contradicting (4). This gives (1). For $`1\le n\le3`$ the stated lower bound is one and follows from the start state.

The proof permits arbitrary dependence on earlier table answers, an arbitrary order on each field and different orders on every path. The full domain, deterministic exact output and completion of every read are used. We make no bounded-error lower bound claim.
