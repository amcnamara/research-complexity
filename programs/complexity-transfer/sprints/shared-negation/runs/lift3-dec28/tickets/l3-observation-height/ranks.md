# A linear price in levels when threshold gates must be cheap

Use the [same model, face and rank definition](decoder.md). The observer has no bypasses. Every new unary record threshold below is required by some pair of opposite host answers. The lower statement even concerns a rank allowed to see **all raw inputs**, to make extra changes where the observation stays fixed, and to respect changes on just one sign on the specified face. We do require its threshold circuits to be monotone, as would be needed before an inversion selector.

## Tradeoff

Fix an integer $`\log_2 P\le t\le cP`$ for sufficiently small fixed $`c\gt0`$. To any sufficient monotone observation with height $h$ and size $s$ one can add $`O(P\log P)`$ gates and obtain another sufficient observation of height at most $`h+O(t)`$. On the active face the following all hold.

* On **each sign** its physical height is $`\Theta(t)`$. A rank of width $`O(t)`$ on the face has all positive cuts together at cost $`2^{O(t)}`$.
* Under induced packing, fixed-alphabet lifting and rational degree exclusion, every rank separating the changes on either chosen sign with width less than $`c_1P`$ has a cut of monotone size $`2^{\Omega(t)}`$. The constant $`c_1\gt0`$ is uniform.
* An unrestricted decoder that receives just the observation needs $`\log_2 P-O(1)`$ NOTs, even if the monotone rank condition is dropped.

Thus $`t=C\lceil\log_2 P\rceil`$ for sufficiently large fixed $C$ defeats any specified polynomial cut budget, including $`P^8`$. Taking $`t=\lceil\log_2^2 P\rceil`$ defeats every fixed polynomial with the same sequence of observations. For a given width $`o(P)`$ at least the exhibited short width, the exponential dependence on $t$ is tight on the face. Raw Hamming weight always gives width $P$ at quadratic cost. The [width-seven starting vector](decoder.md#price-on-the-full-graph) yields examples within the exact cap on the whole host, though its own height is linear. For a hypothetical sublinear starting height there is only the stated additive overhead in gates and height. There is no claim of free slack at the cap.

The two halves of the argument adapt [the history construction](https://github.com/amcnamara/research-complexity/blob/ba1cc335a6ce8492c52a2a584750482122d6e8b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/rank.md#recursion-and-chains) and [its optimality tests](https://github.com/amcnamara/research-complexity/blob/ba1cc335a6ce8492c52a2a584750482122d6e8b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/observe.md) at `ba1cc335a6ce8492c52a2a584750482122d6e8b8`. The important change for linear width is to allocate as much space to **every leaf** as to an internal test. A chain pays the full leaf cost only once. A cheap rank pays for every leaf. Sharing the children's raw controls at each depth would invalidate the argument, since the common section would have to set them high for the lower embedding and low for the upper one.

## Small controls

On $t$ owners use a connected socket graph with fixed parameters of [the individual test](../l3-interfaces/restriction.md#individual-hard-test) at `8d4425deedf43343a0c29b6b954e6a9be75ac714`. Use the whole auxiliary skeleton of order $t$ without deletions. These are indices for a monotone circuit on the spare inputs. The physical graph stays fixed. With the [induced packing premise](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md), use its $t$-vertex expander, replace each owner by the cycle of $`\Delta+1`$ sockets and retain its links. The socket degrees are two or three. The [cycle inequality](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) at `c060812c806717c8acbca153a2de1d39121b3dfc` gives middle boundary at least $`\lambda t`$ with fixed $`\lambda\gt0`$.

Write $X$ for the tuple permission bits on these sockets at alphabet $`Q=2^{32784}`$. Take rows given by one cell at each edge and columns given by arbitrary full tables at each edge testing parity at a singleton socket charge. A row cannot be contained in a column since summing the equations cancels the edge readings. A monotone circuit with $g$ gates separating **all** these rows from columns gives a full Index rectangle DAG on at most $`2g+1`$ nodes by the gate rectangles. At OR the row side covers, at AND the column side covers. Sinks decode to defective sockets. The assumed [Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) at the [exhibited alphabet](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and [connected rational degree exclusion](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) give

```math
 \lambda t\le768\lceil\log_2(4g+2)\rceil .
```

Thus there is a fixed $`\epsilon\gt0`$ such that no monotone separator of size at most $`2^{\epsilon t}`$ exists eventually. Only this lower step needs the lower inputs. The positive construction itself can use any graph with the stated local sizes, parity and disjointness.

Use fresh pairs of input bits for each binary digit of a row certificate $Y$ and column certificate $Z$. A certificate is complete when each pair contains a one and collides when a pair contains two. On complete collision-free certificates the bits give both signs of every digit. Form the following four monotone tests.

* $a$ detects a collision in $Y$.
* $p$ is $a$ OR the conjunction of completeness of $Y$ and the test that the specified row is contained in $X$.
* $q$ is completeness of $Z$.
* $b$ detects a collision in $Z$ or the conjunction of completeness of $Z$ and the existence of an enabled tuple violating its specified column.

Evaluate the row and violation tests with the supplied pairs on every word. Their meanings on malformed certificates are used only under the indicated guards. At each socket enumerate its bounded tuple set and the constant-size parity tests on table entries. The joint size and inputs are $`O(t)`$, allowing the fixed alphabet constants. In particular $`p=1,a=0`$ certifies that $X$ contains a row and $`q=1,b=0`$ certifies that $X$ is contained in a column. The former cannot precede the latter on an increasing chain.

## A long unary record with short physical chains

At a leaf on $t$ fresh bits take the prefix ANDs of lengths one through $t$. They give the positive unary thresholds of a number from zero to $t$. At each internal node take disjoint children $L,R$ of common record length $m$ and fresh controls. Concatenate the vectors

```math
 \bigl(a\lor(p\land L),\quad a\land(b\lor(q\land R))\bigr).\qquad (2)
```

Each half is initially zero, can expose its child, and ends full, allowing skipped phases. A nonzero second half requires the first full. Every length is attained, by exposing the left child with a row certificate or the right child with a column certificate. The half-records are monotone. On one chain the first could expose a child only at $`a=0,p=1`$ and the second only at $`a=1,b=0,q=1`$. Both exposures on one chain would contradict row-column disjointness. By extending the exposed child chain by its two corners, that half costs at most its child height, while the other costs at most one change. Conversely expose the left child for a longest chain and then go to the top, gaining one change. At depth $j$ the height is exactly $`t+j`$, and the length is $`N=2^j t`$.

Choose the largest $j$ for which $`C_0 2^j t\le15v-19`$ with a fixed bound $`C_0`$ covering the input counts. The range of $t$ ensures existence. Then $`N=\Theta(P)`$. The total size is $`O(2^j t+jN)=O(P\log P)`$ including every vector operation. Use this record as the thresholds of $T$ in [the one-row face](decoder.md#near-the-largest-possible-decoder-cost), with the row OR there denoted here by $e$. Report the gated thresholds of $`2T+e`$ and the masked old observation. The parity decoder and its lower bound work for $`N+1`$ possible integers by padding the search. On either sign $e$ is fixed and the height is $`t+j`$ on the face. On mixed chains $e$ contributes at most one more change. Entry to the face costs at most one. Each new threshold is the unique changed message bit for some pair of opposite signs, including the even thresholds. Thus pruning any redundant observation coordinates still leaves all the changes on either sign.

## Why the cuts must pay

Fix $`F=1`$ and fix the whole row of the exceptional vertex to one of the two outcomes for $e$. Restrict all unused free ports to constants. Only the tree inputs vary. Thus every input in this proof has the same required sign. Any proposed rank on that domain must strictly increase on comparable changes of the record. For a rank whose cuts all cost at most $`2^{\epsilon t}`$, prove inductively that its width must be at least the record length. A leaf has a chain of $t$ changes.

At a node with two children of length $m$, shift the minimum to zero and write $W$ for the width. Consider the section

```math
 E(X)=(X,Y=\mathbf 1,Z=\mathbf 0,L_{\rm in}=\mathbf 1,R_{\rm in}=\mathbf 0).
```

Here the last two settings are **all raw inputs** of the children. For a row $X$ set $Y$ to its valid certificate. Let the left inputs range freely below the section. The observation (2) is the left child followed by zeros. Its restricted rank still has cheap cuts, by pinning and shifting threshold indices. Hence the rank at $`E(X)`$ is at least $m$. For a column $X$ set $Z$ to its valid certificate. Let the right inputs range freely above the section. Now (2) is ones followed by the right child and the section rank is at most $`W-m`$. If $`W\lt2m`$, the rank cut at $m$ evaluated at $`E(X)`$ separates all rows from all columns at the forbidden cost. This proves the induction. It only extracts **one** cut from a purported joint circuit. No copies are charged for different settings. The original length $N$ is itself attained as a rank width at cheap threshold cost on the fixed sign, by the unary record.

## A short rank with explicit circuit cost

For completeness give a positive implementation at the other end of the tradeoff. At a node let $D$ indicate that $X$ contains some row. This increasing predicate has a monotone DNF of size $`2^{O(t)}`$ by enumerating all address assignments. If $`a=0,p=1`$ then $`D=1`$. If $`q=1,b=0`$ then $`D=0`$.

Let child ranks $`r_L,r_R`$ have width $h$, attain zero and $h$ at the corners and have the property that rank zero implies the empty record and rank $h$ the full record. Use the leaf prefix length at depth zero. At the parent take

```math
 r=\max\{p D r_L,\ a,\ a D h,\ a q(1+r_R),\ a b(h+1)\}.\qquad (3)
```

A bit times a rank simply gates each positive unary threshold. Thus every cut is positive. The possible phases in order are

| Conditions | Record length | Rank |
|---|---|---|
| $`a=0,p=0`$ | $0$ | $0$ |
| $`a=0,p=1`$ | left length | $`r_L`$ |
| $`a=1,b=0,q=0`$ | $m$ | $`1+(h-1)D`$ |
| $`a=1,b=0,q=1`$ | $m$ plus right length | $`1+r_R`$ |
| $`a=1,b=1`$ | $`2m`$ | $`h+1`$ |

Within a phase the rank property is inherited or the length is constant. The second phase can reach the middle only with $`D=1`$ there, and cannot reach the fourth. Entering the fourth from the middle requires $`D=0`$ already in the middle. At a tie across such a boundary the exposed child must be at its corresponding endpoint rank and hence has the endpoint record. This also checks ties at zero and $`h+1`$ and proves the endpoint property inductively. Thus the displayed rank has width $`t+j`$, the exact physical height on each sign. On both signs together add $e$. There are at most $P$ nodes and $`t\ge\log_2 P`$, so the cost of all gates for all cuts is $`2^{O(t)}`$. This construction of short positive cuts uses enumeration at the **control** scale. An assertion that such cuts were polynomial regardless of $t$ would contradict the preceding lower test.
