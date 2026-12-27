# Fixed lists for every ordinary difference

**Decision.** With at least three addresses the list must already cover the entire word space. With two addresses a shorter list works exactly when the lists force inconsistent pairwise parities. If the shortest contradiction uses $k$ pairs, $`k+\lceil k/2\rceil`$ coordinates suffice and this bound is sharp in the worst case, even for singleton answers.

The run supervisor proposed the forced positions, consistency test and a $3n$ construction, starting from the [single-clause obstruction](https://github.com/amcnamara/research-complexity/blob/22a40659811b7eaadec8a588c0218fcfc1d8bfb7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/terminals.md). This is a derivation with a smaller construction, matching examples and separate formal and finite checks. This GAME return is not a blind review.

## Guarantee and threshold

Let $`W=\{0,1\}^n`$ and let $R(z)$ be a nonempty set of labels for each $`z\in W`$. The label universe can be arbitrary. Lists are finite sets. Write

```math
X(L)=\{z\in W:R(z)\cap L=\varnothing\},\qquad \tau=\min\{|L|:X(L)=\varnothing\}.
```

This minimum is finite by choosing one label per word. Alice has $`a\in[m]^n`$, Bob has $`b\in(\{0,1\}^m)^n`$, and $`z_i=b_i(a_i)`$. All pairs occur. The private inputs take $`n\lceil\log_2 m\rceil`$ and $nm$ bits, excluding invalid address codes. The maps and lists are deterministic, with no distribution, error, efficiency requirement or further exchange.

Each port consists of separate bits $p(a),q(b)$ and two fixed lists of size at most $t$. When $p=1,q=0$ the positive list must hit $R(z)$. When $p=0,q=1$ the negative list must hit it. Require some difference on every pair and soundness at **every** difference, with arbitrary reuse of labels and coordinates. The sign is the Alice bit. A list can contain wrong labels, and need not contain every correct one.

A single port with $p=1,q=0$ suffices at $`t=\tau`$. Below this threshold every miss set is nonempty. For $`t\lt\tau`$ build a signed multigraph $G_t$ on positions $`[n]`$. For distinct $i,j$ include the equation

```math
z_i\oplus z_j=u\oplus v
```

if there are lists $`L_+,L_-`$ of size at most $t$ such that every word in $`X(L_+)`$ has pair $`(u,v)`$ there, and every word in $`X(L_-)`$ has pair $`(1-u,1-v)`$. Keep one witness per parity, allowing both parities on a pair. Call a cycle inconsistent if its right sides XOR to one. Opposed parallel edges count as a cycle of length two.

The minimum possible maximum list length is

```math
t_m=\begin{cases}\min\big(\{\tau\}\cup\{t:0\le t\lt\tau,\ G_t\text{ has an inconsistent cycle}\}\big)&m=2,\\[0pt]
\tau&m\ge3.\end{cases}
```

There is no claimed efficient way to find the lists. The cycle criterion itself is [Harary's balance theorem](https://doi.org/10.1307/mmj/1028989917), also [Zaslavsky, Theorem 2.1](https://people.math.binghamton.edu/zaslav/Tpapers/sggm.pdf#page=5). A consistent assignment telescopes around each cycle. In the reverse direction choose a root bit in each component and propagate along a spanning tree. A failed nontree equation gives the required cycle.

## Exact restrictions on a port

Fix two nonempty miss sets $X,Y$ for the positive and negative signs. Two rows $a,c$ can realize words $`x\in X,y\in Y`$ at the same table exactly when

```math
a_i=c_i \quad\Longrightarrow\quad x_i=y_i \qquad\text{for every }i.
```

Indeed these are precisely the potential conflicts between requested cells. For every such pair of rows one must have $p(a)=p(c)$. Otherwise order the rows by their bits, swapping the requested words if necessary. The table would force both values of $q$. Conversely, in the absence of a conflict each table has at most one demanded bit, which can be taken as $q$. This criterion accounts for **all** rows sharing the same column.

1. Rows differing everywhere have equal bits. If $`m\ge3`$, any two rows have a common row differing everywhere from each. Thus $p$ is constant. One table with both bit values in each position realizes every word over the rows. For each port the miss set of its constant sign forces agreement at this table. No collection of ports separates.
2. Identify the two addresses with bits when $m=2$. Now $`p(a)=p(\bar a)`$. Put $`S=\{i:\forall x\in X,\ y\in Y,\ x_i\ne y_i\}`$. Nonemptiness implies opposite fixed values throughout $S$. At any $`i\notin S`$ take witnesses agreeing there. The row opposite $a$ except at $i$ has the same bit as $a$. Complementing that row gives invariance under a single flip at $i$. Hence $p$ factors through $`a|_S`$ and is invariant under simultaneous complementation there. These conditions suffice because any jointly realizable rows are opposite throughout $S$.
3. Suppose one word $z$ solves all equations of the ports in use. Take Bob's identity tables. On each $S$ the word $z$ agrees with the common pattern of $X$ or its complement. This also holds when $`|S|\le1`$. Thus $p(z)$ equals the bit on every word of $X$ and of $Y$ regarded as a row. Choose a row in the miss set for that bit. The identity column must match. This forces equality on every port at row $z$, a contradiction.

## A construction for every column

Let $k$ be the length of a shortest inconsistent cycle. Use a port for every edge, with row bit $`p=a_i\oplus a_j`$ and the two witnessing lists. Duplicate the edges of a minimum edge cover of this cycle, keeping the same row bit and **swapping** the two lists. Taking alternating edges with the closing edge if needed uses $`\lceil k/2\rceil`$ duplicates. One duplicate suffices for parallel edges.

* If both tables on an edge are mixed, write $`b_i(a_i)=a_i\oplus h_i`$ and likewise at $j$. Use $`q=u\oplus v\oplus h_i\oplus h_j`$ on both copies. A difference precludes both missed patterns, so either sign is safe.
* Otherwise take the first constant table on this edge in a fixed order. One missed pattern is impossible because its bit disagrees with the constant. Set $q$ to **the opposite of the sign** bearing that pattern. Only this safe list can be reported. The duplicate has opposite $q$, including when both tables are constant.

Any constant table on the cycle therefore causes a difference on a duplicated edge. If all are mixed, agreement on the cycle would solve its equations at $`z_i=a_i\oplus h_i`$. No conditions on other tables are used.

## Sharpness of the port budget

Let $d$ count physical ports at $`t\lt\tau`$ and $m=2$, assuming a feasible encoding exists. Then

```math
\max\{3,k\}\le d_{\min}\le k+\lceil k/2\rceil\le n+\lceil n/2\rceil.
```

Two ports cannot work. At any row and its complement both row bits agree by the local test. Use one row to realize a miss of the first port's sign and the opposite row to realize a miss of the second port's sign. The two requests use disjoint cells and force both column bits to match. A single port can be repeated.

For the $k$ bound, each used port supplies a consistent clique of equations on its forced set. The union is inconsistent by the identity argument. A shortest inconsistent cycle in that union cannot use two edges from one clique. For length at least four those edges supply a chord, and one of the two shorter cycles is inconsistent. For a triangle the clique supplies an opposing parallel edge to the third edge. At length two a consistent clique cannot supply both parities. Hence there are at least $k$ ports.

**Extremal examples for every $`k\ge2`$.** Take $n=k$, an inconsistent cycle with exactly one odd edge, and a label for each of two complementary patterns on each edge, of that edge's parity. A label is legal on all words **except** those showing its pattern. This is a total relation with $`\tau=2`$ and $`t_2=1`$. The only singleton miss sets forcing an opposed pair are complementary patterns on the same edge. Empty lists force no positions. Consequently every nonconstant port is the XOR on one cycle edge, up to negation. Every edge needs such a port. Indeed after dropping constant row bits from the identity argument, a missing edge leaves a consistent path. At the identity table a constant bit always agrees.

Mark one such port per edge. Each extra nonconstant port uses one edge. Charge any extra constant port to the edge of its active label, or to no edge if its active list is empty. If fewer than $`\lceil k/2\rceil`$ extra ports exist, some position $r$ touches no charged edge. Use a constant table there and mixed tables elsewhere.

All constant ports must agree, since each active miss set is attainable. Normalize the nonconstant row bits to XOR by simultaneously negating both bits and swapping signs where necessary. On every nonincident edge the column bit is forced to the shifted parity above. A row realizing a missed pattern has exactly this XOR, and the complementary missed pattern has the same XOR, so whichever sign this XOR names is attainable. This includes all duplicates. On each incident edge only the marked port occurs. Exactly one of its missed patterns is possible. The neighbor table is mixed and the address at $r$ is free, so the corresponding sign is attainable and forces the column bit to that sign. This bit depends only on the constant and the order of the lists.

The XOR of the required row parities around the cycle can now be set to zero. Flipping the orientation at one neighbor of $r$ toggles exactly one nonincident edge when $`k\ge3`$, leaving the incident demands fixed. **For $k=2$ there is no such nonincident edge.** Instead choose which endpoint has the constant table. Across the two parallel ports their positive patterns agree at exactly one endpoint because the parities differ. Make that endpoint constant. Both demands are then the same. In all cases a row meets every demand, contradicting separation.

## Verification

[Port.lean](Port.lean) proves joint realization, the existence criterion for a column bit, constancy for three or more addresses, binary factorization in both directions, the identity obstruction and the two-port collision. [Pair.lean](Pair.lean) proves the local construction, including arbitrary constant tables. Lean 4.19.0 reports at most `propext`, `Classical.choice` and `Quot.sound`. The cycle and counting arguments are by hand.

[ports.py](ports.py) enumerates both nonempty miss sets and all nonconstant splits. It intersects the two sets of tables demanding opposite bits directly, independently of the factorization prediction. For $`(n,m)=(2,2),(2,3),(3,2)`$ it obtains respectively 8 of 3,150, 0 of 114,750 and 280 of 16,516,350 feasible, reproducing the supervisor's counts. The construction on the extremal examples for $`k=2,3,4,5`$ passes all 37,440 input pairs and 144,736 signed differences. These tests measure local feasibility and check supplied encodings, without searching for optimal circuits.
