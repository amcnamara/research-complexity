# Choosing simultaneous folds with total weight one

COUNT · candidate lemma · [finite cases](patterns.py) · [LOCAL's original disjoint fold](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/stars.md)

A **link** consists of three internally disjoint length-three paths with common distinct ends in a simple subcubic graph. It consists of two disjoint stars and a matching between their triples of tips. The star centres are called poles. The problem here is to choose folds among an arbitrary *active subset* of links. The underlying graph, the subset and the other short returns can all vary. In particular the number of maximal disjoint families depends on the active subset.

## Statement

Number the incidences at each vertex, orient each edge for bookkeeping, and allow a bit marking one vertex, called the anchor. Walks can go either way and record both port numbers on every step. The active list consists of true occurrences, each specified by a start and an ordered triple of port words. Distinct directed descriptions of the same geometry are allowed. Each particular description at a start occurs at most once.

There are finite vertex decorations, rational local weights and bounded walk-tree checks giving the following family of choices.

1. Every active occurrence meets a chosen one, possibly itself, at some vertex.
2. Chosen occurrences have disjoint vertex sets with one permitted exception. They may share entire middle edges. At every common tip their shared edge is the middle edge in both, and the remaining two incident edges go to different chosen poles, one in each link. In particular no pole is shared.
3. On a connected component containing a unique anchor the sum of choice weights is **one for each fixed input**, including each active list and orientation. On a component without an anchor there is a finite, possibly zero, sum. Choices and weights factor across components.

A walk tree contains visited decorations, including the active lists, and the directed port pairs, without identities between different nodes. The lemma assumes that the active descriptions are genuine. The counting construction separately checks them. All tests below can be used as local constraints on guessed bits. In particular a dependency chain need not be solved by a bounded number of rounds.

## Local data and a finite list

Use the rooted trees of **all** walks including reversals. Their depth-zero data include the anchor bit, active lists, degree and orientation at each numbered port. A step specified by both ports is a partial injection, since the reversed step is its inverse. Thus given a vertex and one role in a specified description there is at most one occurrence placing that role there. One follows the inverse of a specified path to the start and reads its list. Use one fixed path for each role. For true descriptions this lists all incident occurrences with their bits, using bounded walks. Tests of incidence with earlier chosen occurrences can use existence alone.

Use roles $`X,Y,a_0,b_0,a_1,b_1,a_2,b_2`$ with arms $`X a_i b_i Y`$. Partition these eight roles by equality of the depth-$s$ trees at their vertices. Choose the first $s$ from 32 through 39 at which the partition is the same at depth $`s+1`$. This exists since partitions refine and there can be at most seven strict increases. Call the classes states. A used port of a state determines a step to a definite state with definite return port. Indeed the depth-$`(s+1)`$ tree at one representative contains the depth-$s$ tree at the next vertex. This remains true if the same port is used in another role in that state. The reverse step is consistent as well.

Consequently the eight roles map into a multigraph of states of maximum degree three, locally injectively on the incident edges of the pattern. Only used edges are included. A loop consumes two different ports, since the orientation signs at the two incidences differ. We give each edge a symbol, with a minus sign for traversal backwards. For naming the symbols in the table the first traversal is positive, independent of the bookkeeping orientation. A state need not uniquely identify a vertex.

Order the arms and choose a direction to minimize the following code lexicographically. Renumber the states from one by first occurrence in the role order. Then renumber the signed edges by first occurrence on the three successive arms. Preserve the original ordered description, direction and permutations as extra data, breaking ties by a fixed order on the twelve transformations. Group occurrences by the entire resulting finite type, including this extra data, the trees of depth $`s+1`$ at all roles, the value of $s$ and the actual port words. For two occurrences of one type a shared vertex necessarily represents the same state. Equal roles there force identical occurrences.

Here is the complete list of possible immersion codes before any further feasibility tests. Each row represents all port choices inducing the displayed coincidences. The three triples give signed steps from $X$ to $Y$.

| No. | States | Arm 0 | Arm 1 | Arm 2 | Rule |
|---:|---|---|---|---|---|
| 1 | 11111122 | 1 1 1 | −1 −1 −1 | 2 3 −2 | closed |
| 2 | 11223344 | 1 2 −1 | 3 4 −3 | 5 6 −5 | consecutive |
| 3 | 11223443 | 1 2 −1 | 3 4 5 | −5 −4 −3 | clique |
| 4 | 11223443 | 1 2 −1 | 3 4 5 | −5 6 −3 | consecutive |
| 5 | 11233442 | 1 2 3 | −3 4 5 | −5 6 −1 | consecutive |
| 6 | 12111222 | 1 1 2 | −1 2 3 | 2 −3 −3 | closed |
| 7 | 12212121 | 1 2 1 | −2 −1 −2 | 3 −1 3 | closed |
| 8 | 12212121 | 1 2 1 | −2 −1 3 | 3 −1 −2 | intervals |
| 9 | 12212121 | 1 2 1 | −2 3 −2 | −3 −1 −3 | closed |
| 10 | 12212121 | 1 2 3 | −2 −3 1 | 3 −1 −2 | closed |
| 11 | 12212134 | 1 2 1 | −2 −1 −2 | 3 4 5 | clique |
| 12 | 12234143 | 1 2 3 | 4 5 1 | −5 6 −2 | consecutive |
| 13 | 12343456 | 1 2 3 | 4 2 5 | 6 7 8 | shared |
| 14 | 12344356 | 1 2 3 | 4 −2 5 | 6 7 8 | shared |
| 15 | 12345678 | 1 2 3 | 4 5 6 | 7 8 9 | disjoint |

[patterns.py](patterns.py) generates this finite premise. Enumerate the partitions in first-use order. For each next pattern edge try each old symbol in either direction with matching states, or create a fresh one. Respect the two slots of a loop, the degree bound and the rule that a signed incidence may not occur twice at a single role. This recursion includes every immersion by following the state and edge names of that immersion. At the leaves minimize over both directions and all arm permutations and remove repeated codes. No graph-size cutoff is involved.

## Homogeneous neighbourhoods

Two facts justify local deductions using these codes.

* If a state occurs at least twice in the pattern, none of its role vertices can see the unique anchor within $s$ steps. Otherwise the same port word from two distinct roles reaches that one anchor, contradicting injectivity.
* From $X$ follow a walk of length $`j\le 16`$ in the state diagram. Its lift exists and arrives with the depth-$`(s-j)`$ tree of the indicated state. This follows one step at a time, since the available port can be read at **any** representative of that state. In particular, from any such reached copy of the state of $X$, the three displayed paths end together. This follows from the presence of the original active description in the tree and the truth of that description. If the canonical direction was reversed, first follow one reversed arm to the original start. The original list there and the actual return along the chosen arm force the other reversed arms to return there too. The needed tree depth is at most six. This deduction uses the original active list, regardless of later eligibility for selection.

For the five **closed** rows, all states use all three ports and each occurs at least twice. In a component with one anchor these rows cannot occur. Here are finite certificates of the assertion, generated by `seal` in [patterns.py](patterns.py).

Start with one named position of state 1. In a round, from all currently named positions add every missing step of the state graph and its inverse, using fresh positions as necessary. Then at every position of state 1 now present, follow the three arms, creating their missing steps as well. Equate their ends. On each identification equate also any targets of a common signed step, iterating until deterministic. All identifications are forced in the actual graph by the preceding facts and port uniqueness. Each position has a defining walk of length at most four times the round number. Use the same round even if an identification makes a shorter witness available.

After two rounds every position has all its steps for rows 1, 6, 7, 9 and 10, with respectively 12, 16, 12, 14 and 16 remaining positions. The image of this set is closed under all neighbours, since each state uses every port. It contains the entire connected component of $X$. But every position is within eight steps of $X$, which cannot see the anchor. We reject an occurrence of any of these five types outright, even if on an unanchored component.

## Local selection rules

Process the finitely many full types in a fixed order. Within a type make an occurrence eligible exactly when it meets no earlier choice. A local test compares the proposed choices with this condition. All rules below concern only eligible occurrences. Ineligible ones cannot be chosen. In every case an eligible unchosen occurrence must meet a choice. There is no dependence on the order of vertices in the input.

**Disjoint and shared.** In row 15 different occurrences cannot meet. In rows 13 and 14 the only repeated states are the tips of the first two arms. They use the same middle symbol, possibly reversed. A common vertex therefore forces that whole middle edge in common. The spokes at it use distinct ports by the code. Poles are in singleton states so are never shared by distinct occurrences. Choose all eligible occurrences at unit weight. No third occurrence can use an already shared tip.

**Cliques.** In row 3 all tips have a prescribed port to the state-1 pole of their star. Any intersection implies a common pole. The two arms using symbol 4 have the same matching edge symbol in opposite directions. If the second pole of one occurrence starts another, the tip at that star of state 3 has its matching to the old state-4 tip already forced, so the new second pole must be the old first one. The reversed argument applies at the other end. Thus each conflict class uses one pair of poles and has at most two occurrences.

In row 11 the first two arms form a simple six-cycle, with steps 1 and 2 alternating in the forward direction round it. The two tips of the third arm have singleton states. Any intersection of distinct occurrences is on the common directed cycle, which continues uniquely in both directions. Each conflict class uses one such cycle and has at most three occurrences. For both rows one can count the eligible starts exactly at a common pole pair or at the three state-1 positions of the cycle, which are distinct. Require exactly one choice per nonempty class and weight its chosen start by the reciprocal of that count. Thus each class has total weight one.

**Consecutive occurrences.** In rows 2, 4 and 5, any tip determines the adjacent pole of its star via the same incidence whenever its state recurs. The other two incidences of that tip state are distinct, one used for an incoming matching and one for an outgoing matching. Intersecting occurrences must be consecutive directed transitions $`X\to Y`$ on the poles. Equality at the same end would already give identical occurrences. At most one transition enters and one leaves a pole. A directed cycle of occurrences would use both matchings at every star. All ports of every star would be occupied and the component would consist entirely of those stars. Each state occurs twice, excluding an anchor at any such vertex.

For row 12 use positions $`x_i`$ of state 1. Write $`y_i`$ for the step 1 out of $`x_i`$, $`z_i`$ for step 2 out of $`y_i`$ and $`w_i`$ for step 4 out of $`x_i`$. The transition from $`x_i`$ to $`x_{i+1}`$ is steps 4, 5. The three arms read

```math
 (x_i,y_i,z_i,y_{i+1}),\qquad
 (x_i,w_i,x_{i+1},y_{i+1}),\qquad
 (x_i,w_{i-1},z_{i+1},y_{i+1}).
```

Here $`w_{i-1}`$ is specified by inverse step 5 from $`x_i`$. Each of the four states identifies a position of the transition. For $`y,z`$ use the inverse route to $x$ and for $w$ use step 5 to the following $x$. Thus any intersection forces consecutive transitions or the same occurrence. On a directed cycle all positions use the full cubic diagram, including step 6 from $`w_{i-1}`$ to $`z_{i+1}`$. Again the component is closed and has no anchor.

For each consecutive row choose a transition exactly when it has no chosen eligible predecessor, with unit weight. Verify this equivalence at each transition, using the inverse of its fixed route to locate a potential predecessor. On an anchored connected graph there are only directed paths, so the choices are unique by induction from their beginnings.

**Intervals.** In row 8 use $`y_i=x_i\cdot 1`$ and $`x_{i+1}=y_i\cdot 2`$, writing a signed symbol for a step. These partial maps are injective. At an occurrence starting at $`x_i`$ the arms are

```math
 (x_i,y_i,x_{i+1},y_{i+1}),\qquad
 (x_i,y_{i-1},x_{i-1},y_{i+1}),\qquad
 (x_i,y_{i+2},x_{i+2},y_{i+1}).
```

Thus it uses the four consecutive positions from $`i-1`$ through $`i+2`$ on the directed chain of steps 1, 2. The eight vertices are distinct. The transition maps are specified on the displayed interval and the arm equalities imply $`x_i\cdot 3=y_{i+2}`$. This last equation holds also at nearby positions within three transitions by the homogeneous neighbourhood argument. The notation indexes along a partial directed path or circuit and presumes no global starting point.

Overlapping intervals share a position, since a common $y$ forces its $x$ via inverse step 1. Their starts are within three transitions in one direction. Choose an eligible occurrence exactly when none of the preceding three starts carries a choice, with unit weight. A cycle of these dependencies would travel round a directed circuit in jumps of at most three. Every position is covered and lies within three transitions of a start. Hence step 3 goes from each $`x_i`$ to $`y_{i+2}`$ on the circuit. Together with steps 1 and 2 this accounts for all ports on both sides, making a whole component without an anchor. On an anchored connected graph the dependency relation is therefore acyclic, so it forces a unique selection.

In the last two rules a cyclic dependency on an unanchored component may have zero or multiple solutions. Even there, any accepted solution has the required intersection and coverage properties. All queries in these rules read a bounded number of walks, positive occurrence lists and choice bits. In particular they never ask for the length of an arbitrary circuit. Conditional on the earlier choices, the total weight at each type is one on a singly anchored connected graph. This proves the lemma.
