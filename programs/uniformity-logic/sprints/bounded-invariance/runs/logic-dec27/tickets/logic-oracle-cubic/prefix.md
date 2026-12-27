# A bound for short signed paths that charges width once

Let a graph have $k\ge3$ disjoint parts, each with $D$ vertices. A vertex includes its part. For each tuple $`x\in[D]^k`$ write $`C_x`$ for the graph with exactly the edges of the clique on its selected vertices. We also use $x$ for that set of vertices.

Consider a nondeterministic layered branching program of $T\ge1$ transitions, width at most $W$, with a designated start and finish. A transition is free or requires the presence or absence of an undirected edge between distinct parts. A path works on a graph when all these requirements hold. Parallel transitions, arbitrary rereads and both signs are allowed. A syntactic path may have contradictory tests.

**Lemma.** If the program rejects every $`(k-1)`$-colorable graph, the fraction of tuples $x$ on which it accepts $`C_x`$ is at most

```math
T W \left(\frac{B}{D}\right)^{k-2}
\quad\text{for any integer }B\gt 3T^2.
```

The same proof replaces $TW$ by the sum of the widths after the individual transitions. In particular a positive fraction $p$ requires width at least $`(p/T)(D/B)^{k-2}`$. This is a short-path bound. At time sufficient to read the whole graph the estimate is vacuous.

## Which information must survive a change of tuple?

Put $r=k-3$. A prefix $P$ is a sequence of transitions from the start. Write $V(P)$ for the vertices used by positive tests and $H(P)$ for the endpoints of **all** tests. Thus $`|H(P)|\le2T`$. An acceptable prefix for $x$ must meet these conditions.

1. No edge has both signs. No negative edge joins two vertices of $x$.
2. The graph of positive edges has a proper coloring with $k-1$ colors, injective on $`V(P)\cap x`$.
3. The set $`V(P)\cap x`$ has at most $r$ vertices.

In particular the prefix need not work on $`C_x`$. It can contain old positive edges outside $x$.

For a state $u$ after $s$ transitions call $`(s,u,x)`$ **good** if there is a finite distribution of total mass at most one on such prefixes to $u$ satisfying

```math
\text{mass}\ \ge 1-\frac{3sT}{B},
\qquad
\text{mass of prefixes with }v\in V(P)\ \le \frac{s}{B}
\quad(v\notin x).
```

Mass once discarded is not renormalized. All weights can be rational. The empty prefix has unit mass for every tuple at the start. A good tuple at the finish gives an accepted colorable graph, since the mass is positive and the graph consisting of any surviving prefix's positive edges realizes that path. No probabilistic machine is used.

The last inequality matters. After changing tuples, a future negative test can name a positive edge inherited from a previous tuple. Avoiding collisions just at the instant of a change would leave that conflict uncontrolled.

## Bound the number of failures at one state

Fix a layer $s+1$ and state $u$ there. Let $F$ consist of tuples $y$ for which some transition to $u$ works on $`C_y`$ from a good predecessor for $y$, yet $`(s+1,u,y)`$ is not good. We claim

```math
|F|\le D^k(B/D)^{r+1}.
```

Suppose the claim fails. From $F$ extract a nonempty family $G$ with a set $I$ of at most $r$ common vertices such that for each $`v\notin I`$ the fraction of $G$ containing $v$ is at most $1/B$. Start with the whole family and empty $I$. Whenever a vertex outside $I$ occurs more frequently, keep just the tuples containing it and add it to $I$. After $r+1$ such restrictions more than $`D^{k-r-1}`$ tuples would remain, impossible since the distinct common vertices fix $r+1$ distinct parts. Stop earlier. Only single-vertex frequencies have been used.

### Advance under each tuple

For each $`y\in G`$ choose one witnessing transition and one distribution for its good predecessor. Extend those prefixes by the chosen transition, temporarily allowing more than $r$ vertices in the intersection with $y$.

* A free step changes nothing.
* A positive test names two vertices of $y$. No earlier negative edge forbids it. Retain the old coloring on $V(P)$. Color any new endpoints with different colors unused on $`V(P)\cap y`$. There are at least two such colors. This preserves properness and injectivity on the enlarged intersection with $y$.
* For a negative test pick one of its endpoints outside $y$. Discard every prefix using that endpoint positively. This costs at most $s/B$ in mass and removes every possible contradiction. The new test is negative on $`C_y`$.

All resulting prefixes end at $u$. For each $y$ the mass is at least $`1-(3sT+s)/B`$. No positive endpoint outside $y$ has gained any mass.

### Reuse the state

Take the uniform mixture over $`y\in G`$ of those extended distributions. For a vertex $`v\notin I`$ the mass using it positively is at most

```math
\frac{s}{B}+\frac{|\{y\in G:v\in y\}|}{|G|}
\le\frac{s+1}{B}.
```

Select a recipient $x$ independently and uniformly from $G$. For each fixed extended prefix $Q$, the chance that $`H(Q)\cap x`$ includes a vertex outside $I$ is at most $2T/B$. Averaging over the mixture of mass at most one, there is a particular $`x\in G`$ for which discarding all such prefixes loses at most $2T/B$.

Each remaining prefix from $y$ has $`H(Q)\cap x\subseteq I\subseteq y`$. So no negative edge is internal to $x$. Its coloring is injective on $`V(Q)\cap x`$ and that set now has size at most $r$. Literal consistency concerns the prefix alone and is unchanged. Since $`I\subseteq x`$, the mixture estimate covers every vertex outside $x$. Remaining mass is at least

```math
1-\frac{3sT+s+2T}{B}\ \ge\ 1-\frac{3(s+1)T}{B}.
```

This witnesses goodness for $`(s+1,u,x)`$, contradicting $`x\in F`$. This proves the claim.

## Finish the count

Take any accepting path on $`C_x`$. The start is good and the finish cannot be good. At the first failure on the path, the tuple belongs to the failure set just bounded. Summing over at most $TW$ choices of layer and state and dividing by $`D^k`$ proves the lemma.

Only the current state has to match when a prefix changes hands. The new prefix can have a different earlier state sequence from the original accepting path. In particular, no coordinates fixed in a previous family have to remain fixed in the next one. The small positive mass outside the current tuple makes forgetting those coordinates safe.

## Parameters for the oracle

For $`h\ge8`$ take

```math
T=2^h,\qquad W=2^{h^2},\qquad D=T^{16},\qquad B=T^4,\qquad k=h .
```

Then $`B\gt3T^2`$ and the fraction is at most

```math
2^{h+h^2-12h(h-2)}=2^{25h-11h^2}\lt T^{-4}.
```

The [previous midpoint argument](https://github.com/amcnamara/research-complexity/blob/5e677cf7ab7de36df80febc5e870dfad6536a9a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short/splice.md#budget-for-fixed-vertices) paid for $h$ potentially unrelated midpoint states in a descent. Here $h$ parts suffice in place of $`h^2`$. A list of their labels occupies $`O(h^2)`$ bits. A program storing those labels and testing all pairs uses $`O(k\log D)`$ bits of state and $`O(k^2)`$ transitions if a label list can be chosen in one nondeterministic transition. Thus for this choice of parameters the order of the required **logarithm of width** is attained even for detection of all pure cliques. The blank machine implementation separately pays for writing, guesses and tape scans.
