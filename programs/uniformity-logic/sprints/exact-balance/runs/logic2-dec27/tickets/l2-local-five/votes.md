# A fixed-centre criterion for all rank-five votes

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [paired controls](controls.md) · candidate hand proof

**Claim.** Work on a finite uncoloured simple undirected graph of maximum degree three. Use ordinary two-name first-order logic with equality, adjacency and a unary singleton $F$ at $r$. Beyond the common rank-four record, three sets of signatures suffice in the large case. They describe the views from layers two, three and four. Under the common record their equality is **equivalent** to agreement on every sentence through rank five. A few additional bits or a bounded exception suffice at smaller populations. All marks on the same graph use the same degree totals. One can discard the names and multiplicities of outer points once the signatures are formed.

## Logical invariant

Use the unary types

```math
T_0(x)=F(x),\qquad T_{i+1}(x)=
\left(T_i(x),\{T_i(y):E(x,y)\},\{T_i(y):y\ne x,\ \neg E(x,y)\}\right).
```

For clarity, these are **sets**, with self excluded in the last coordinate. The support of $`T_4`$ is exactly the invariant for the indicated sentences. With both names assigned, the two types of level $i$ and the atomic relations decide rank $i$ by induction. A quantifier retains at most one point. Range over equality, neighbours and distinct non-neighbours of the retained point using the level below. For an unused retained name choose any point. Outermost quantification only requires the support at the preceding level. Conversely each type has a characteristic unary formula of its level by prescribing the old type and all the existence and absence tests. Shadow the old name inside a lower type. The alphabet at each level is finite, so an existential detects any change of support. This repeats the [ordinary type argument](https://github.com/amcnamara/research-complexity/blob/2086085ed6e667a05002b1e92a001d5284cb2837/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/contacts.md#exact-logical-comparison) one level higher.

Write $I$ for the number of isolates, $M$ for the live population of positive degree, $`N_j`$ for the number of vertices of degree $j$. One sufficient global vector is

```math
 \left(\min(I,3),\ (\min(N_j,47))_{j=1}^3\right).
```

For an isolated mark reserve it first. Remaining isolates can be clipped to two **for computing types**. They are interchangeable, and any test uses only presence and, from such an isolate, presence of another. This follows inductively from the recursion. Keep exact vote multiplicities.

Use the [layer notation and ordinary rows](controls.md) and put $`K=\{r\}\cup A\cup B`$. Set $`R_2`$ equal to the live points outside $K$, $`R_3=R_2\setminus C`$ and $`W=R_3\setminus D`$, including live points in other components. The input already gives the induced $K$ with true degrees and the set of rows on $C$. The maximum orders of the balls of radii two, three and four are 10, 22 and 46 by summing the layer bounds $`3\cdot2^{i-1}`$. For $`M\ge47`$ all the abundance tests below hold and $W$ is present. For smaller $M$ all live degree totals are exact.

## Through level three

Suppose $`|R_2|\ge5`$, decidable from $K$ and the global vector. At level one the mark, nonleaf and leaf parts of $A$, unmarked isolates and the live remainder form separate types when present. Every point has a distinct unmarked non-neighbour, since at most four members of $`R_2`$ can be self or neighbours. At level two the live exterior $`R_2`$ has one type. Its neighbours have the level-one type of the live remainder, and all level-one types occur as distinct non-neighbours. Within $B$ the varying tests at level two are covering the active part of $A$ and having a neighbour outside $A$. The only types in $B$ which can touch $C$ are therefore $U$ and $P$. Their populations include points with only lateral edges outside $A$.

All types through level three on $K$ follow using known edges, true degrees and the common exterior type at levels zero through two. For each lower class compare its size with the number of its neighbours at the test point plus one for membership of the point itself. For a class containing $`R_2`$ the distinct non-neighbour test is automatic. At level three on $C$ the type is exactly the row, with fixed tests understood. Its last bit says there is a neighbour of the exterior level-two type. On $`R_3`$ the same calculation gives one type with no $B$ contacts and a neighbour of that exterior type. Record whether $`R_3`$ occurs. These statements include an isolated mark. Distinct layers through three, the farther live type and unmarked isolates are logically separate by distance tests and having a neighbour.

## Last quantification inside the vote

For a class $J$ and a point $x$ put

```math
 p(x,J)=\left([N(x)\cap J\ne\varnothing],\space
 [J\setminus(N(x)\cup\{x\})\ne\varnothing]\right).
```

Let $`\mathcal K`$ partition $K$ by level-three types. Let $`\mathcal B`$ be the partition of $B$ by **level-three** types and $`\mathcal C`$ the partition of $C$ by rows. Index by the logical types, omitting empty classes. Use the following sets, taking one tuple per indicated point and discarding repetitions.

```math
\begin{aligned}
 x\in B:\quad &\left(T_3(x),\ (p(x,J))_{J\in\mathcal K},\ (p(x,J))_{J\in\mathcal C}\right),\\[0pt]
 x\in C:\quad &\left(T_3(x),\ (p(x,J))_{J\in\mathcal B},\space
             (p(x,J))_{J\in\mathcal C},\ p(x,R_3)\right),\\[0pt]
 x\in D:\quad &\left((p(x,J))_{J\in\mathcal C},\ p(x,R_3)\right).
\end{aligned}
\qquad (1)
```

At $`|R_3|\ge5`$ the second bit of $`p(x,R_3)`$ is always one. At any size also retain the set

```math
 \left\{[|R_3|\gt 1+\deg x]:x\in W\right\}. \qquad (2)
```

For $`M\ge47`$ this is always $`\{1\}`$ and $`R_3`$ is present. For small populations evaluate the second bit of $`p(x,R_3)`$ by the actual population comparison including self. In (2) use the remaining live degree multiset after subtraction through layer four. Thus no edges within the fourth layer or beyond are needed.

To verify sufficiency, the mark and $A$ see only neighbours in $K$, so the tests for every outer type use presence alone. At $B$ all varying outer contacts are with $C$. Pair these bits with the **whole interior view** at the same point. Even if $`T_3`$ agrees at two points, the tests of their neighbours’ level-three types must remain attached to their respective outer contacts. At $C$ all neighbours belong to $B$, $C$ or $`R_3`$. At $D$ all neighbours belong to $C$ or $`R_3`$. At $W$ all neighbours belong to $`R_3`$ and some neighbour exists. Unmarked isolates use just the support and whether another such isolate exists. This accounts for every coordinate, in particular self exclusion on a lateral edge and at a fourth-layer point. Ignoring the first coordinate in the first two lines of (1) could combine data from different types.

Conversely, presence of $`R_3`$ is read off the level-three support. With the same earlier data, the classes used as indices agree. Projecting a full level-four type to the listed coordinates recovers its tuple. It is possible to select the relevant layer in the support because exact distance four is a rank-four test and live points of greater or infinite distance are separate. Thus the presence bit, (1) and (2) are also necessary **as sets under the fixed input**, with no claim that each field is independent. In particular these sets may lose full incidence information. The [paired examples](controls.md#why-the-scores-differ) exhibit genuine uses of the first line, the second line and both kinds of fourth-layer tests.

## The remaining small case

If $`|R_2|\le4`$, at most 14 live points exist. One can retain this entire live graph, with a distinguished mark if live. Even here one may use just the induced three-ball, the incidences from $C$ to individual points of $D$, true degrees through layer four and the global vector, as in the [general radius rule](https://github.com/amcnamara/research-complexity/blob/dbfde69b5fc3b016e89abb15a337af6798542e7a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local/radius.md#when-the-reserve-fails).

Indeed if $C$ occurs, at most three live points remain outside the three-ball. The unseen degrees follow by subtraction. The remaining labelled degrees on this set of at most three fix its edges. For three points twice the indicator of a given edge equals the sum of the two endpoint degrees inside the set minus the third degree. For fewer points the claim is immediate. If $C$ is absent the exterior is a separate live graph on at most four points. Its degree multiset determines it. At order four, two edges require a matching, three a path or star, and at least four are handled by taking complements with at most two edges. For two complement edges their degrees distinguish disjoint and incident. Compute ordinary types directly.

## Shared witness and cost

For fixed tests on a supplied adjacency list, count the degrees once, then scan through distance four with true degrees for each mark. The data above require constant work per mark on words of $`O(\log(n+2))`$ bits, hence $`O(n\log(n+2))`$ bit operations for the scans and additions with indexed access. The type tables are finite and effective, with no bound here on the practical constants. Sum **exact** multiplicities of accepted records for each sentence. A common histogram on one graph works for any list. No independent choice of a completion at each mark is licensed. This is a scoring theorem. Realizing the simultaneous records remains a separate problem.

## Reproduction

Run `python3 -B signatures.py` here. For the same mark and a common type dictionary, it reconstructs the full support from the above tests and compares with direct unrestricted type recursion in [controls.py](controls.py). It covers all labelled simple subcubic graphs of orders one through five, the four paired patterns with isolates, trees at the population thresholds with several choices of exterior component, and a fixed sample with varied degrees. In Python 3.14 all 15,226 marks on 1,153 presentations agreed.

| Population test | Marks |
|---|---:|
| $`\lvert R_2\rvert\le4`$ | 4,411 |
| $`\lvert R_2\rvert\ge5,\ \lvert R_3\rvert\le4`$ | 427 |
| $`\lvert R_3\rvert\ge5,\ M\lt47`$ | 4,975 |
| $`M\ge47`$ | 5,413 |

The script also checks 854 paired marks where short returns can disappear silently. These are regression tests. The equivalence above is a hand proof.
