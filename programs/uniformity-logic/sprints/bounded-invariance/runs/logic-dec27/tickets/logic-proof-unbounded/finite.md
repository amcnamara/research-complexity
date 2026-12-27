# The fixed-count question and genuine tables

Use ordinary first-order syntax with two reusable variable names, equality, a simple undirected edge relation and one unary predicate $F$. At a start $x$ set $`F=\{x\}`$. There is no order or other access to labels. Write $`W_\theta(n,k)`$ if one graph on exactly $`n\ge1`$ vertices gives each Boolean answer on at least $k$ different starts. Throughout, $`k\ge1`$. Define
```math
 P_\theta(k)\ \iff\ \exists n\ W_\theta(n,k),\qquad
 U_\theta(k)\ \iff\ \forall N\ \exists n\ge N\ W_\theta(n,k).
```
The requested property is $`\forall k\ P_\theta(k)`$. Each count can have its own graph. At one count both signs must use the very same graph.

Use the [parent notation and local proof](../logic-proof-shorter/projections.md) at `3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c`. We will strengthen the table test to require all its entries to be **true of the reconstructed graph**. This matters when changing the number of views.

## Letters and tables

Select $k$ disjoint pairs of starts. Position $i$ gives one true and one false view, each with its own singleton. Write $`s=2k`$. After replacing universals by negated existentials, use one bit per quantified occurrence, with a dummy false bit if there is none. With $q$ these many bits, put
```math
 \Gamma=\{0,1\}^{q+1},\qquad g=|\Gamma|,\qquad
 \Sigma=\Gamma\times\Gamma,\qquad u=sq.
```
The extra bit in a letter from $`\Gamma`$ is the flag for the selected start. A point's word in $`\Sigma^k`$ gives its letters for the two signs at each position. An existential bit at a point is evaluated with the remaining free variable there, or with no argument for a closed occurrence.

For clarity the following checks suffice for a labelled graph of such words.

* Each view has exactly one flag and each point at most one flag. The prescribed answer holds in every letter for its view when evaluating outer Boolean operations using the recorded bits. Dummy bits are false.
* At a source point in one view, evaluate the matrix of an existential slot at any candidate target by the source and target letters, equality and the adjacency bit. Proper maximal quantified subformulas use their recorded values at the corresponding argument. Closed subformulas can be read at the source. The check on the diagonal uses equality and no loop.
* No false existential bit may have a successful matrix test. On a distinct pair a bit is **legal** if it avoids every such violation in **both** directions and all views. Every true bit requires a successful test somewhere, called its witness. For a closed bit the source is a dummy point and we require the check at every source.

Induction in syntax order proves the bits correct, including the closed ones. Indeed a quantified subformula has at most one free variable, and once its inner tests are correct, the two directions of its existential equivalence are precisely prohibition and witnessing. Conversely a genuine graph supplies all the labels. Thus no labels have been added to the vocabulary of the problem.

For each ordered pair of views, including repetitions, and pair of letters, record its number of points capped at two. Call this entry a **cell**. A cell of value one is a **name** of the corresponding point. Record also the letter of the named point in any one further view, and the equality and adjacency of any two names. Use a fixed dummy answer for unused entries. Identify names of the same point. The set $C$ of named points, called exceptional, contains all the selected roots and satisfies
```math
 |C|\le D=s^2g^2.
```
A point outside $C$ is called ordinary. Its word is unflagged and all its cells, obtained by reading any two of its letters, have value two.

A **rule** $R$ for tables uses only the lookup kind, the letter arguments, signs and relative order including equality of the position arguments. There are at most four positions in any lookup. For fixed syntax there are effectively finitely many total rules. At count $k$ any rule expands to a specific table. Let $`G_R(k)`$ mean that the table is the actual table of some finite graph with the indicated $k$ pairs of starts. This includes the exact capped multiplicities. A rule may be inconsistent.

## Support at one length

Here are sufficient and necessary conditions for a table to be genuine. They apply to arbitrary tables at this length, including those obtained by a rule. In the conditions, a row at a word $w$ assigns a bit to each member of $C$, respecting all name identifications.

1. The fixed data on $C$ must be consistent. Names give an equivalence relation, well-defined words with their defining letters and simple undirected edges on the quotient. Check flags, Boolean answers, diagonals and legality on $C$. Require the designated dummies where appropriate.
2. Supply a set $`S\subseteq\Sigma^k`$ of unflagged words satisfying the Boolean and diagonal conditions, with all their cells of value two. Check all capped cell counts by taking $C$ and **two copies of each word** of $S$. Each cell of value one must give exactly its named point. Check existence of a legal bit between any two ordinary words, including a word and itself at distinct points, and between any ordinary word and any member of $C$.
3. For every $`w\in S`$ require a row giving legal bits to all of $C$. At each true slot of $w$ at least one of the following must be available on this same row. Its diagonal works, a member of $C$ works on its assigned bit, or some $`v\in S`$ at a distinct point works with a legal bit. Separate slots can use separate copies in this last alternative.
4. For every true slot at $`c\in C`$ left unpaid by the diagonal and the fixed edges in $C$, require $`w\in S`$ with a row as in step 3 whose bit to $c$ also pays this request **at** $c$. Different requests can use different rows even at the same word.

An empty $S$ is allowed. It requires $C$ alone to pass. The conditions make sense for a proposed set of words even if its rows have been chosen by different arguments.

**Necessity.** Take all ordinary words of an actual graph. Replacing their multiplicities by two preserves all capped entries since each ordinary point uses only doubled cells. Actual rows suffice in steps 3 and 4. For pair legality, an ordinary word might have occurred only once. More generally suppose a word $w$ has only doubled cells, and $v$ has only occupied cells. For any two views, choose a point realizing those two letters of $v$, then a different point realizing the two letters of $w$. Their bit works in those two views. If no bit worked in all views then one view would forbid zero and another would forbid one, contradicting this argument, even if the two views coincide. This [compatibility argument](../logic-proof-shorter/projections.md#what-to-retain-from-the-graph) works also when the two full words came from **different** realizations of the same table.

**Sufficiency.** Keep $C$. For each unpaid request at $C$ create a dedicated point with the chosen word and entire row of step 4. For each word in $S$ use three pools of $u$ points, each with a feasible row. A point needing an ordinary target requests it at the index of that slot in the next pool cyclically, or pool zero if the source is dedicated. A slot index includes both view and occurrence. Equal targets for one source imply equal slots, and the chosen pool transitions exclude loops and requests back. Fill the remaining pairs by any legal bits. This is precisely the [simultaneous assembly](../logic-proof-shorter/Assembly.lean) of the parent. The result passes all local checks. The new points have no flags and hit only cells already of value two. Every word in $S$ occurs at least twice. Thus the capped counts are exactly the stipulated ones and no new name appears. All named data are preserved. Relabelling bijectively gives a genuine finite graph.

The size is at most
```math
 H_\theta(k)=(1+u)D+3u g^s .
```
If $S$ is nonempty, extra points of one such word can use a feasible row and request from pool zero. This works at every size at least $`H_\theta(k)`$.

## What is already decidable

* $`P_\theta(k)`$ is decidable by enumerating labelled graphs through $`H_\theta(k)`$ and evaluating the formula at every start. Any witness supplies an actual table at this count, and the proof rebuilds it within the bound. Checking $`G_R(k)`$ additionally enumerates the chosen distinct pairs and compares the actual entries with the rule.
* $`U_\theta(k)`$ is equivalent to $`W_\theta(H_\theta(k),k)`$. More than $D$ points suffice to give an ordinary point, hence the padding argument applies. For every $`n\ge H_\theta(k)`$ the exact answer is this same bit.
* Both $P$ and $U$ are nonincreasing in the count. They can differ. Require a root to have exactly one neighbor and exactly one distinct nonneighbor, by singleton tests on unary predicates defined using $F$. An edge and an isolate give both signs, but a true start forces size three. Thus $`P_\theta(1)`$ holds and $`U_\theta(1)`$ fails. Conversely the sentence saying the root is the unique isolate has $`U_\theta(1)`$ true, by adding a clique of any size at least two. It has $`P_\theta(2)`$ false.
* $`\forall k\ P_\theta(k)`$ and $`\forall k\ U_\theta(k)`$ are equivalent. For a given count take a witness at a higher count forcing more than $D$ vertices for the given count, then retain just the requested pairs and pad. Equivalently one can force size at least $`H_\theta(k)`$ and apply stabilization.
* For a **fixed rule**, $`G_R(k)`$ implies $`G_R(j)`$ for $`1\le j\le k`$. Keep all vertices and any $j$ positions in their original order. Every retained cell counts exactly the same vertices as before, so the names it defines, their letters in retained views and all their mutual edges agree. A formerly ordinary point stays ordinary. A named point may become ordinary. The retained table is the rule at length $j$.

The last property requires genuine tables. The [parent's sufficient test](../logic-proof-shorter/ramsey.md#a-fast-sufficient-test) allows guesses which need not equal the realized multiplicities. The [all-length argument](certificate.md) uses the stronger test here.

## A local guess need not be genuine

Here is a concrete distinction. Take $`\theta=\exists x\exists y\,(F(y)\land E(x,y))`$. At each positive position count use positive roots with one private leaf each, negative roots that are isolated, and two spare isolates. Pair the roots. The tables have a common rule. Indeed each positive root and its leaf form a component, every other component is a singleton, and vertices from unused components read as unflagged nonneighbors in the retained views. Two spare isolates already saturate that last cell. Restriction therefore gives the same table as building on the shorter list. Some points are ordinary at every length.

In the positive view taken twice at a position, change a zero count to two for two equal copies of the letter with flag zero, neighbor bit zero and closed answer false. Do this at every position. This change never introduces a name or alters name data. The unflagged candidate words passing the prescribed outer truth test cannot use this letter. The parent's local legality, row and assembly checks therefore still have exactly the same witnesses. Yet no graph giving the required positive answer can realize even one occurrence in the altered cell. The stronger two-copy test in step 2 rejects it. The effective extension theorem is stated for genuine rules. For the original weaker tests we only use the implication from success to existence of a graph.
