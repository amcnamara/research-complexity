# A successor interpretation of two traversals and letters

**Receiver decision.** The [SYNTH interpretation](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/interpretation.md) transfers with a change of format. The source is a **nonempty** finite text with two genuine successor relations, one letter per point from a finite nonempty alphabet, and equality. The first mismatch in literal reuse is the old start test comparing a vertex with all later offsets using the auxiliary order. For example in its one-letter block on three vertices, offset zero precedes offset two but is not its immediate predecessor in the displayed order. The old test for consecutive representatives in a subset also uses unrestricted comparisons. Replacing those comparisons with single edges loses the intended traversal.

For an alphabet of size $q$ set

```math
m=\min\{r\ge 2:r!\ge q\},\qquad K=m+1.
```

There is an effective translation of any three-name text sentence $`\varphi`$ to a three-name sentence over $`E,S`$ with equality. Here $E$ can be any digraph and $S$ must be the successor of a linear order. Every true instance has $E$ a directed spanning path. The exact sizes at which varying $S$ can change the answer are

```math
\{Kn:n\in\mathrm{Spec}_{\mathrm{text}}(\varphi)\}.
```

The scale saves one vertex per point compared with the earlier paired prefix for $`q\ge2`$. For $`q=1`$ both scales are three. This variant exchanges the two **first ranks**. They need not occupy the first two **path positions**. The [direct grid](direct.md) retains both properties simultaneously.

## Construction and the risk of a false start

In the first traversal put the points in blocks along $E$, each with offsets $`0,\ldots,m`$ in path order. In $S$, list just their starts (offset zero) in first traversal order. Then list the tails in second traversal order. Within a tail, list offsets $`1,\ldots,m`$ in the permutation assigned to its letter. Assign distinct permutations effectively.

Use the [binary term convention](direct.md), including $d$ for domain, $r$ for range, and diagonal sets. Let $`F=I\setminus r(S)`$ mark the first rank. Put

```math
D=S\cap E^K,\qquad
A=F\cup r(FD)\cup d(D^2)\cup (d(D)\cap r(D))\cup r(D^2).
```

A single common step is insufficient. With $`K=3`$ and path vertices numbered from zero, take the auxiliary traversal $`(0,3,2,1,4,5)`$. Both $0$ and $1$ start such a step. Vertex $1$ is inside a block.

On a genuine encoding, $D$ links every pair of successive starts and has no step from the final start. A step of $D$ between tail vertices must cross a group boundary. An $`E^K`$ step changes blocks while every point of a group is in the same block. Two consecutive steps cannot both cross boundaries since $`m\ge2`$. Thus all points incident to a two-step $D$ walk are starts. For three or more starts every start occurs on such a walk. $F$ and $`r(FD)`$ handle lengths one and two. This proves exact recovery **on encodings**. The next checks are required on arbitrary inputs.

## Guard against arbitrary digraphs

Define $`D_i=r(AE^i)`$ for $`0\le i\lt K`$. Require all of the following.

1. $A$ is nonempty and $`SA\subseteq AS`$. The second test closes $A$ under predecessors in $S$, making it an initial segment.
2. $E$ is a partial injection. Every start has an $E$ walk of length $`K-1`$ and the $`D_i`$ partition the entire universe.
3. Require the exact alignment $`AE^K A=ASA`$.
4. Every start carries an allowed letter. For permutation $`p=(p_1,\ldots,p_m)`$ the letter test is

```math
C_p=A\cap\bigcap_{1\le j\lt m}d((E^{p_j}S)\cap E^{p_{j+1}}).
```

All are three-name conditions, by inclusions of binary terms and emptiness checks. They hold on every encoding above. Conversely, the full walks and partition ensure that all offsets exist and different offsets occupy different vertices. By functionality there is one vertex at each offset of each start. By backward cancellation using injectivity two starts cannot reach the same vertex at the same offset. Hence the blocks cover exactly once.

Every nontail-end vertex already has its outgoing edge and every nonstart its incoming edge. Any remaining edge must link a tail end to a start. Such links are precisely the pairs of $`AE^K A`$. By the first and third clauses this is a single spanning successor on the starts. Expanding gives exactly one directed path. There is no detached cycle.

Each allowed letter requires a consecutive $S$ walk listing *all* of its tail in the specified order, so its permutation is unique. Those disjoint intervals of length $m$ tile the entire suffix. Write $`J=\bigcup_p C_pE^{p_1}`$ for the map to each group's first point. The two genuine successors on starts are then

```math
S_1^*=ASA,\qquad S_2^*=JS^m J^{-1}.
```

In particular the second traversal need not agree with the first. Permuting whole tails changes the second traversal legitimately. Permuting whole starts independently of the path violates alignment whenever it changes the first traversal.

## Translation and witnesses

Conjoin the guard **outside** the source formula. Relativize quantifiers to $A$, keep equality and Boolean operations, and substitute the displayed successor and letter terms. For diagonal membership at $x$, bind a local $y$ in the test of the pair $`(x,y)`$. For a successor applied twice to the same variable use false, since the guard implies a genuine traversal. For distinct names use the spare name for composition, only within that atom. An assignment to an outer third name is still available at the next sibling. This proves by structural induction that on every guarded model the translation agrees with evaluation on the decoded text. No assumption on $E$ preceded the guard.

On a prescribed path the directed path order fixes all blocks, and the first traversal is thereby fixed. The second traversal and letters determine the entire auxiliary traversal. Thus the satisfying traversals count exactly the satisfying texts on the first traversal in natural order. In any true instance the first $S$ rank is also the first $E$ vertex. Exchanging the first two ranks breaks this necessary condition while keeping $E$ fixed. There are at least three vertices. Conversely any disagreement includes a true instance. This gives the claimed exact spectrum and hence the corresponding inclusive cutoff.

For the [SYNTH streams](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/streams.md), the first traversal is the regular scan trace and the second pairs matching front and rear events. Two steps in the second must advance by one to four steps of the first. This is a sentence of the required form even without access to either underlying order. The premise is that the scan itself validates the full history before the distance filter. Under the cited stream argument an accepting time $t$ then gives exactly $`2K(t+1)(t+2)`$ vertices. Here $K$ is computed once from **all annotated letters**. This gives a second route with its own proof dependencies. No uniqueness of stream traces per machine branch is needed. The direct proof does not rely on this route.

## Adverse cases and verification

[Starts.lean](Starts.lean) proves isolation from the boundary condition, exact recovery on ranked encodings and the initial segment implication. In its notation $`D(i)`$ marks the step out of rank $i$ and a boundary has rank $`n+pm`$ for some $p$. The block and suffix arguments supplying these premises are by hand.

[text_guard.py](text_guard.py) implements the guard and translation. Run `python3 -B check_text.py` from this directory. The [checks](check_text.py) use the dependencies of [direct.py](direct.py), plus [the stream fixtures](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/streams.py) and their [verifier](https://github.com/amcnamara/research-complexity/blob/891693dccf1ae0b6718f33834b45dce0b98a9944/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads/trace.py). The guard decoded both successors and all letters and rejected the rank exchange on 479 small encodings. The two-step event fixture gave 24 text points, including a rear gap of four. With the test alphabet of 256 **unannotated** events the representation uses 168 vertices. The fixture checks regularity separately, so this number illustrates the representation only.

For a direct test of alignment use nine blocks with identical letters and leave every tail unchanged. On the starts permute their three successive triples into first, third, second. Every start remains on a two-step $D$ walk, yet the order disagrees with the block links. Only alignment fails. With six blocks, break the link from the third to the fourth and return the sixth tail end to the fourth start. The resulting path plus cycle also fails just alignment. Finally use two disjoint three-block paths and insert a whole tail group between their two triples of starts. Now alignment holds locally and only the initial segment test fails. None of these checks needs an assumption of path support.
