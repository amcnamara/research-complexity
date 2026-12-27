# Singleton starts after bounded vertex cuts

**Claim.** Let $h$ be a supplied nonnegative integer, fixed across all counts and sizes. Call a finite simple undirected graph admissible if it has at least $`h+2`$ vertices and remains connected after removal of any set of at most $h$ vertices, including the empty set. In particular $`h=2`$ is the four-vertex minimum and double-deletion question. For ordinary two-variable first-order sentences $`\theta`$ using equality, adjacency and the singleton $F$ only, it is decidable whether
```math
 \forall k\ge1\ \exists G\text{ admissible}\qquad
 \min(b_\theta(G),|G|-b_\theta(G))\ge k.
```
Here $`b_\theta(G)`$ is the number of points at which putting the singleton gives true. Both signs are on the same graph. The graph may change with $k$. All evaluations are on $G$ itself. Vertex deletions test connectivity only.

Write $`W(n,k)`$ for existence at size $n$, $`P(k)`$ for existence at some size, and $`U(k)`$ for existence at arbitrarily large sizes. The algorithm gives a computable bound on the first false $`P(k)`$ if there is one. It also gives a constant tail with charged startup.

This file proves the fixed-count part. The uniform argument follows separately.

## Information retained

Use [the connected construction](../logic-proof-connected/construction.md) and [decision](../logic-proof-connected/decision.md) at `2595f70800bd34503f604faee52d52c7a72068ef`. The [semantic tests](../logic-proof-unbounded/finite.md) and [row lemma](../logic-proof-unbounded/rows.md) are at `18edf5fefcd33bd04bb31260074106a2c962e965`. The following recalls the data and specifies the changes.

* Select $k$ pairs of distinct starts of opposite signs, all $`s=2k`$ roots distinct. Each root defines a view. Replace universals with negated existentials. Let $q$ count existential occurrences, rounded up to one with a dummy false bit, and let $d$ be the depth. At each point record one letter per view consisting of the flag for the root and the bits of all occurrences. Each occurrence has at most one free variable, evaluated at the point, or is closed. A word has length $k$ over pairs of letters. Set
```math
 g=2^{q+1},\qquad u=sq,\qquad D=s^2g^2.
```
* In each ordered pair of views, including repeats, count each pair of letters up to two. A cell of value one names its unique vertex. Record the names' equalities, letters at every view and adjacency to one another. The set $C$ of named points after identifying aliases has size at most $D$ and contains all selected roots. A named point's word is unique since it realizes a singleton cell. All other points are ordinary, with no flag and only doubled cells.
* Each existential matrix on a source and a target is evaluated from their letters, equality and adjacency. Use the inner bits at their respective arguments. A bit is legal on a distinct pair if it never witnesses a false slot in either direction in any view. Check the loopless diagonal separately. Every true slot needs a witness, even at every dummy source for a closed slot. Require the designated Boolean answers and flags, including distinct singleton roots, and all fixed data and dummies as in the semantic tests. Induction on occurrences makes these labels exact.

## A finite test with a deletion budget

Use one support $S$ of ordinary words for a proposed table at count $k$. Check all unary and diagonal conditions, consistency of names, simple named edges and their legality. Check the exact capped table with $C$ and two copies of each word of $S$, enforcing the named identities and the ordinary restrictions. Require some legal bit on each ordinary pair, including equal words at distinct points, and between each ordinary word and each named point. Require $`|C|\ge h+2`$ if $S$ is empty.

Call $`w\in S`$ active if some $`v\in S`$ allows bit one with $w$ at distinct points, possibly $`v=w`$. Write $A$ for the active words. A row at $w$ gives a legal bit to each member of $C$, respecting aliases. For feasibility require all true slots of $w$ to have witnesses on the diagonal, in $C$ on this row, or at distinct ordinary targets from $S$ with legal bits. Add the condition
```math
 w\notin A\quad\Longrightarrow\quad
 |\{c\in C:\text{row}(c)=1\}|\ge h+1 .
```
Every ordinary word needs a feasible row. Every true slot at a named point unpaid by its diagonal or named pairs needs a supported word with a feasible row paying the slot on that incidence. In particular when this is a nonedge at an inactive word, its positive attachments must be elsewhere on that same row.

Use one graph $J$ on $`C\sqcup A`$. For distinct endpoints include these undirected links.

1. Between active words use legality of bit one.
2. Between a name and an active word require a feasible row giving that incidence bit one.
3. Between names use their fixed edge, or one inactive word with a **single** feasible row giving both incidences bit one.

Test connectivity of
```math
 J-X \qquad \text{for every }X\subseteq C,\quad |X|\le h.
```
Use the same rows available in the original support for every cut. In particular a bridge witness might also touch a deleted point. Only its two endpoints have to survive. The vertices of $A$ in this test represent classes that will have many copies.

**Necessity.** Take all ordinary words in an admissible realization. Each vertex has degree at least $`h+1`$ since otherwise deleting its neighbors isolates it with at least one other survivor. An inactive point has only named neighbors. Thus actual rows have the required attachment counts. Capped entries are unchanged by using two copies for counts. Pair compatibility follows by taking any two views and realizing the two letters of the second word, then at a distinct point those of the ordinary first word using its doubled cell. The bit between them works in these two views. Failure of both bits globally would give two views, possibly equal, contradicting this. This argument still works for words from different realizations of exactly the same table.

For any such $X$, project paths in $`G-X`$ by keeping surviving names, mapping active points to their words and omitting inactive points. No two omitted vertices are consecutive. Each omitted interior point gives a simultaneous link between its named neighbors or a repetition. Projected paths between mapped endpoints have no greater length. All link vertices have representatives, so the test holds.

**Reconstruction.** Keep $C$. Give each unpaid named request one dedicated ordinary witness with its entire row. For every link of kind 2 and each link needing the bridge in kind 3 supply $`h+1`$ different dedicated copies of its witnessing row. Keep three groups. For each ordinary word use three pools per group with $`(h+1)u`$ copies per pool. Give every copy a feasible row. Dedicated and padding copies go outside the pools in group zero.

Inside each group satisfy requests to ordinary points using the designated target word and the slot index in the next pool cyclically, or pool zero from outside the pools. The first $u$ indices suffice. Different slots at one source use distinct targets and no two requests can traverse the same pair in opposite directions. Complete other pairs legally. Across groups use bit one whenever legal. All slot witnesses and prohibitions now hold on the original graph. Each supported word occurs at least twice and the exact table is preserved.

Delete any at most $h$ vertices and let $X$ consist of the deleted names. Each group still has every ordinary word. Any two surviving copies of an active word reach one another through a surviving positive partner in a group different from both of theirs. Active links use different groups. For every surviving link incident to a named point, its fixed edge or at least one dedicated witness survives. Thus $`J-X`$ connects all remaining names and all remaining active copies. Every surviving inactive point retains a named neighbor. If no names survive then no inactive words were possible, and a nonempty active support is connected by the same argument. If $S$ is empty the named graph alone passes. For nonempty support the pools guarantee the minimum size.

The unpadded size is at most
```math
 H_h(k)=(1+u)D+(h+1)\big(D^2+(9u+D)g^s\big).
```
This counts at most $`uD`$ named requests, $`D^2`$ possible bridges and $`Dg^s`$ active incidences before replication. Nonempty support permits padding to every size at least this bound with additional feasible copies of one word. Consequently $`P(k)`$ and exact realizability of a table are decidable by finite enumeration through $`H_h(k)`$, checking all deletions. For $`n\ge H_h(k)`$ the bit $`W(n,k)`$ equals $`U(k)`$, since a witness above $D$ has an ordinary point. Also $`\forall k\ P(k)`$ implies $`\forall k\ U(k)`$ by taking a higher count forcing more than $D$ vertices for the desired count, retaining only its selected pairs and rebuilding. The converse is immediate.
