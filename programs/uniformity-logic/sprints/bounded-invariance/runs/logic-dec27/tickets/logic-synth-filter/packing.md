# Packing histories into one forest size

Fix a blank nondeterministic machine on finitely many one-sided tapes. All heads start at zero, move at most one cell per simultaneous step and stay on the tape. Count transitions through entry into a designated accepting halt, which has no outgoing step. All logarithms are base two.

Use the [parent's local tests](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/local.md) on time sites, fillers and a binary forest, with $`R=2^{60}`$, $`A=2^{20}`$. In particular each terminal is a dummy in the forest. A complete tree has a dummy, one first node, then levels of lengths $`2,4,\ldots,2^{u-1}`$ for a total of $`2^u`$ sites with $u$ node levels. The count includes the dummy at every height. At $u=1$ the tree has two sites. Each level is one horizontal cycle with a unique marked first position. Time and forest roles are separate fields on the same set of sites.

The changes concern the computation field, a bit on forest sites and the number of vertices and votes at a site. A computation root must be a terminal, and every terminal may choose whether to serve as a root. Each one earns **one vote** and has to shorten every site in its own binary tree by $R$ vertices. Having many such roots will lower the graph size. The two resources that limit their number are the cost of a complete history and the size of the tree that its levels require.

## Fixed numbers and the price of a complete history

As in the parent let $`C=2^c`$ with $c$ a sufficiently large multiple of $R$, at least $`2^{40}R+2`$. Take $`t_0`$ the least positive multiple of $R$ with $`2^{t_0}\ge c`$. Put $`H_0=R2^{t_0}`$, $`B=H_0^2`$. For $v$ transitions put

```math
 j(v)=\min\{j\ge0:2^j\ge v+1\},\qquad
 S(v)=B+\sum_{i=0}^{j(v)}4^i+(v+1)2^{j(v)} .
```

Use the [parent's square computation rules](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/graph.md#the-computation-field), with their own generators. A clean hierarchy of height $j$ starts at a singleton square and replaces each cell by a two by two block at the next level. Its leaf square of side $`2^j`$ records the blank computation. This uses the same slot, horizontal, vertical and mark equations as the parent. The initial row is blank with the initial heads and state. Each instruction checks reads at heads, state, writes and head arrivals, forbidding outward motion. Require an active first row in the initial state even when the first row is also the last. Require its tag and each later active tag to agree with the state, allowing the halt tag exactly at the accepting state. No instruction may run from the last row. Every instruction must lead to an active row in its target state. Every row following a halt or an inert row must be inert, ignoring the wrap back to the initial row. Thus there are exactly $`v+1`$ active rows, including the halt, and $`j\ge j(v)`$. The simultaneous old and new configurations determine one history. Conversely every such history fits at $`j=j(v)`$ since no head reaches past column $v$.

Add two disjoint roles to the computation field. They cannot overlap the square cells.

* Each active leaf cell requires an extra site by a separate permutation. The required letter at its endpoint has the first new role. In particular the cost of an active row is its whole width even when the minimal height stays unchanged. This is the [active-row charge](https://github.com/amcnamara/research-complexity/blob/50ad449ea516c226369b328e282ff2c7c355513c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-probability/hierarchy.md#size-and-margin) implemented in sites.
* Each root requires a run of $B$ distinct sites of the second new role by iterating one other permutation from itself. Check all positions at the root. These runs from different good roots are disjoint even at failed endpoints. A collision would give the same root at equal offsets or a root strictly inside another run by inverse steps. Only the root needs to test this length. There is no alphabet with $B$ indices.

Hence a fully checked history uses at least $`S(v)`$ sites in this field, attaining it at minimum height. The price strictly increases at **every** transition count. The constant block of $B$ sites will ensure a large minimum price even on the first scale.

## A local constraint on the number of levels

Give every site a short bit. A terminal has this bit precisely when it is a computation root. A terminal having the bit requires its forest child to have it. Each expanding tree node with this bit requires both children to have it. Check these requirements at parents. Other extra short bits can only increase the required reduction in vertex count in the proof below.

On a short dummy require at least $`t_0`$ node levels by following the marked path for that fixed number of steps. On short tree nodes use a residue modulo $R$ for the level number starting at one. Require initialization, increment at both children, and residue zero upon stopping. On a complete short tree this forces $`u\ge t_0`$ and $`R\mid u`$.

A square has one cell marked both first row and first column. The sequence of these cells, starting at the root and taking slot $`(0,0)`$, has length $`j+1`$. Give these cells a permutation into the binary forest. Require the root to map to itself. At each expanding doubly marked cell require its child in that slot to map to the following next site from its own image.

1. From a dummy take the first tree node.
2. From a node whose horizontal successor is unmarked take that successor.
3. When the successor is marked, take the first child of that successor. This step requires expansion.

All referenced walks must exist. The three steps enumerate the dummy and then the levels in order because the last position is followed by the marked first position on its cycle. There is no next step at the end of the last level. The check uses bounded walks even when the tree is large. A complete history on a complete short tree therefore requires

```math
 j(v)+1\le j+1\le 2^u .
```

Conversely when the inequality holds the indicated prefix gives the required injection. Across roots the prefixes are disjoint. The permutation can be completed arbitrarily.

## Counting roots in a damaged system

Let $m$ count checked sites, $d$ those failing any of the required tests, $a$ the good terminals, $y$ the good computation roots and $z$ **all** short checked sites. Require all the old checks for a vote as well. A good root is clean if every site of its square hierarchy including extra cells and the block, and every site in its dummy's binary tree, is good. Write $q$ for their number.

In the computation field different good roots have disjoint descendants up to and including a first failure. The four child slots are stored at children and the generators for each slot are partial injections. Running the forced ancestry backwards from any collision gives the same root or would make a root a child. This argument works also at a failed child since its slot was required at the parent. Extra cells are separate by their letters and the injection, and the runs are disjoint as above. In the binary forest the corresponding argument uses the separate first-node slot and the two child slots. So a failed site can account for at most one root in each field, even if the two fields overlap. In particular

```math
 q\le y\le q+2d,\qquad y\le a,\qquad
 m\ge\sum_{i=1}^q S(v_i),\qquad z\ge\sum_{i=1}^q 2^{u_i}.
```

Here $`v_i,u_i`$ are the extracted time and tree height. The two sums use different fields and are **not added**. These conclusions impose no requirement on unrooted parts of the graph.

## Vertices and votes

Use the [parent's implementation by paths and hubs](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/graph.md#graph-implementation). At a site let $w$ be $C$ or $`C-R`$ according to whether its short bit is absent or present. The site has $w$ vertices. Only good sites can have true first vertices. Give each an allowance

```math
 w/2 -(C/R)\mathbf{1}_{\mathrm{terminal}}
       +\mathbf{1}_{\mathrm{computation\ root}} .
```

This is an integer between zero and $`w/2`$ since good roots are terminals. Use the initial segment of the free tail of exactly this length. For the parent's hub size $g$ and arm length $`k_0`$ take $c$ sufficiently large also for $`C/2\ge g+k_0+R+4`$. This ensures the tail and the distinction of its two directions at all permitted starts. There are a constant number of added permutations and a fixed alphabet extension for the machine, statuses, bit and residues. The large constants $`B,t_0`$ enter walk lengths only. Thus $g$ is still at most quadratic in $c$ for the fixed machine and the choice terminates.

In particular the same weak and checked site tests work with these two tail lengths instead of the parent's pair. The hub codes and exact internal neighborhoods force checked sites to be disjoint or identical. The nearest hub to an arm position stays unique since the path between hubs has odd length and each opposite weak site is checked there. All external maps between checked sites remain partial injections. Unary sets from the singleton, neighborhoods, singleton checks and endpoint comparisons along the fixed walks use just two variable names. There are no color inputs. On a correct realization every permitted start votes, and the graph is simple undirected of degree at most three.

On any input, for $n$ vertices and $b$ true starts there is a count $`\xi\ge0`$ of vertices outside checked sites with

```math
 n=Cm-Rz+\xi,\qquad
 b\le (Cm-Rz)/2-(C-R)d/2-Ca/R+y .
```

Thus the cost of extraneous vertices is included even on disconnected inputs.
