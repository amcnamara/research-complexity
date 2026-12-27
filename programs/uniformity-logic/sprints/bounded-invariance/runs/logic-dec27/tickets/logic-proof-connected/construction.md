# Rebuilding one connected graph

Let $`\theta`$ be an ordinary first-order sentence over equality, a simple undirected edge relation and the unary singleton $F$, using only two reusable variable names. At a start $x$ interpret $`F=\{x\}`$. For positive integers $n,k$ write $`W(n,k)`$ for existence of one **connected** graph of size $n$ giving at least $k$ true and at least $k$ false starts. Write $`P(k)`$ if some size works and $`U(k)`$ if arbitrarily large sizes work. Only the graph and the choice of starts can vary. No order, extra vertex colors or additional labels are observable.

Use the [genuine tables and local tests](../logic-proof-unbounded/finite.md) at revision `18edf5fefcd33bd04bb31260074106a2c962e965`. Here is the notation needed for the connected version.

* Pair up $k$ starts of each sign into $k$ positions, with $`s=2k`$ distinct singleton views. Let $q$ count existential occurrences after replacing universals by negated existentials, using a dummy false slot if necessary so $`q\ge1`$. At a point, each view has a letter giving the flag for this start and one bit per slot. Read each quantified occurrence at its remaining free variable, or as a sentence if closed. Write $`g=2^{q+1}`$ for the alphabet size per view, $`\Sigma`$ for the alphabet of pairs of letters and $`u=sq`$ for the number of requests a point can make. A point has one word in $`\Sigma^k`$.
* In each ordered pair of views, allowing repetition, count each pair of letters up to two. A singleton cell names its unique point. Keep all aliases of such names, the letters of each name in every view, and adjacency between names. The set $C$ of named points after identification contains all starts, and $`|C|\le D=s^2g^2`$. All other points are ordinary, with unflagged words using only doubled cells. A name uses a singleton cell, so its **full word** identifies that vertex uniquely among all vertices.
* Evaluate an existential matrix from source and target letters, equality and the edge bit, reading maximal inner quantifiers from the letter at their argument. Closed occurrences can use the source. A bit on a distinct pair is legal if it never witnesses a false slot in either direction, in any view. Check the diagonal separately with equality and no loop. Every true slot needs a witness, including at every dummy source of a closed slot. Check flags, prescribed answers, dummies and all prohibitions as in [the parent](../logic-proof-unbounded/finite.md#letters-and-tables). The syntax induction there proves that a graph passing these checks has exactly its actual letters.

## The additional test

Take a proposed table and a set $`S\subseteq\Sigma^k`$ of ordinary words. Require the [parent support conditions](../logic-proof-unbounded/finite.md#support-at-one-length) with the following strengthening.

1. Require consistency of all named data, a simple graph on $C$, all unary and diagonal checks, and legality of its fixed bits. Check capped counts with $C$ and two copies of each word of $S$, enforcing exact identities of singleton cells. Each ordinary word must pass the unary and diagonal tests and use only doubled cells. Every pair of ordinary words, including equal words at distinct points, must allow some legal bit. Require this also for every ordinary and named pair.
2. Call $`w\in S`$ **active** if there is a $`v\in S`$ allowing the bit one with $w$ at distinct points, possibly $`v=w`$. Write $A$ for the set of such words. An ordinary **row** at $w$ assigns one legal bit to each member of $C$, respecting aliases. For feasibility, every true slot of $w$ must have a witness on the diagonal, in $C$ on that row, or at a distinct ordinary point with some word of $S$ on a legal bit. If $`w\notin A`$, also require at least one bit one in the row. Every word needs a feasible row.
3. For each true slot at a named point unpaid on the diagonal or in $C$, require an ordinary word with a feasible row paying this slot on the assigned incidence. This incidence can have bit zero. All parts of feasibility use that same row.
4. Form an undirected graph $J$ on $`C\sqcup A`$. Use the following links between distinct vertices and require $J$ connected.
   * Join active words if bit one is legal.
   * Join a named point to an active word if the word has a feasible row incident to it with bit one.
   * Join two named points if adjacent in the table **or** if some word in $`S\setminus A`$ has one feasible row incident to both with bit one.

An ordinary word outside $A$ can only have neighbors in $C$. Two rows for that word may give two separate leaves. Only a single row containing both positive incidences gives a path through that word. The empty support is allowed, in which case all tests reduce to checks on $C$ alone.

## Necessity

Use all ordinary words of a genuine connected graph. Actual rows witness the slot conditions. An ordinary vertex whose word is outside $A$ has a neighbor since the graph is connected with at least two vertices, and every such neighbor lies in $C$. Ordinary multiplicities can be changed to two for counting cells since these words use only doubled cells.

For pair legality, consider any ordinary word and any other word, even a second copy of the first. At any two views, choose a point with the two letters of the second word, then a different point with the two letters of the ordinary word. The latter is possible by the doubled cell. Their actual edge bit is legal in these views. If neither bit worked globally, one view would exclude zero and another would exclude one, contradicting this two-view test. The same argument works across graphs realizing exactly the same table.

Map named vertices to themselves and ordinary vertices of active word to their word. Omit the other vertices. In a path between mapped endpoints two omitted vertices can never be consecutive. Every interior omitted vertex lies between named points and supplies their simultaneous row. Each remaining step therefore projects to a link or a repetition. This proves connectivity of $J$. It also proves that the distance between images is at most the original path length.

## Sufficiency and sizes

Keep the named graph. Allocate dedicated ordinary copies with entire feasible rows as follows.

* Supply one for each unpaid named request in step 3.
* Supply one for every active word to named point link.
* Supply one for each named pair using the second alternative of the last link test.

Use **three groups**. In each group, for each word of $S$ create three pools of $u$ copies with feasible rows. Place all dedicated copies, as well as any padding copies of supported words with feasible rows, in the first group outside the pools. All edges to $C$ use the specified rows.

Within each group, satisfy ordinary requests to distinct ordinary targets as in the [three-pool construction](../logic-proof-shorter/projections.md) at `3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c`. For a given slot use the target word's copy at that slot index in the next pool cyclically, or in pool zero for a source outside the pools. Two distinct slots at one source cannot request the same target. No request returns along a requested pair or uses the diagonal. Fill remaining pairs in that group with arbitrary legal bits. This pays even requests that require a nonedge.

**Between groups**, use bit one whenever legal, zero otherwise. These pairs have no outstanding prescriptions. For any two copies of an active word choose a word allowing bit one with it. There is a copy of that partner in a group different from the groups of both sources. This joins the two sources by a walk of length two, even if the only partner is their own word. Any link between active words is realized between different groups. The dedicated rows realize the other links, with one intermediate point when required. Consequently all active copies and all named points lie in one component. Every remaining vertex has a positive incidence to a named point by step 2. This also covers padding and dedicated copies used for negative incidences.

The local syntax checks now hold. All ordinary words occur at least twice, no new singleton is formed and the prescribed table is exact. With $`|S|\le g^s`$ the unpadded size is bounded by
```math
 H(k)=(1+u)D+D^2+(9u+D)g^s .
```
Indeed the three kinds of dedicated copies cost at most $`uD`$, $`D|S|`$ and $`D^2`$. If $S$ is nonempty, every size at least $`H(k)`$ works with that table.

Thus for fixed $k$ we can decide $`P(k)`$ and realizability of any given table by enumerating connected graphs up to $`H(k)`$, checking the distinguished starts and, when required, actual table entries. For $`n\ge H(k)`$,
```math
 W(n,k)\quad\Longleftrightarrow\quad U(k)
 \quad\Longleftrightarrow\quad W(H(k),k).
```
Any one witness above $D$ vertices has an ordinary vertex, so it can be rebuilt and padded. Also $`\forall k\ P(k)`$ is equivalent to $`\forall k\ U(k)`$. For each fixed $k$ take a larger count forcing more than $D$ vertices and retain just $k$ pairs on the whole connected graph.
