# Recomputing after uniform vertex filters

## Model and conclusion

On the full labelled graph cube with $`n=\binom v2`$ edge inputs let $`h=\lceil v/2\rceil`$. For a graph $X$ put

```math
C_X(i,t)=|\{u\in N_X[i]:\deg_X(u)\ge t\}| .
\qquad (12)
```

A test may first filter the graph. The requested filter retains the edges between vertices satisfying $`\deg_X(i)\ge h-1`$ and $`C_X(i,t)\ge k`$, with the same $t,k$ at every vertex and new choices allowed for every test. Isolated labels remain in the vertex set. Compute **all observations anew** in the resulting graph. Use a threshold on a sum of the [labelled pair maps](profiles.md), each graph-monotone on the whole cube. This includes every choice of the degree cutoff for the induced common edges per test and per pair.

The proof also permits any fixed finite sequence per test of such operations. In each round one may even use any uniform coordinatewise increasing Boolean function of the degree and the entire vector (12), always computed in the current graph. A uniform function makes the same decision on equal data at different labels. The function and sequence are fixed as part of the test. Evaluation may be granted free for this lower bound. In fact each observed pair in a test may choose its **own** such preprocessing, including edgewise unions and intersections of filtered graphs. Each individual vertex decision is still uniform across the graph on which it acts.

Take one increasing rank with $K$ levels starting at zero. Each entry at a level has a guard requiring a conjunction of present edges, and names a weight from zero to $n$. At the actual rank every half-clique yes enables some name at most its weight. Every name enabled on a no is at least its weight. For each yes of rank $i$, some at most $`b-1`$ true tests together imply $`R\ge i`$ everywhere. Include the selected guard as one more test using the identity filter. Count all entries in the pool size $N$.

**Claim.** For $d$ in [equation (1)](graphs.md), positive integers $b,N$ and all sufficiently large $v$,

```math
\begin{aligned}
2^{51}b^2&\le d,\qquad b\ln(Nv)=o(v),\qquad
T=\left\lfloor d/(2^{51}b^2)\right\rfloor\\[0pt]
&\Longrightarrow\qquad K\gt(d/24+1)T,\qquad Kb^2=\Omega(n).
\end{aligned}
\qquad (13)
```

This requires no ordinary size hypothesis. A polynomial pool and bounded certificates therefore still force linear rank in edge bits.

## When the deleted edge survives

Use the [constructed step](graphs.md) with old yes $X$, heavier no $Y$ and deletion between fresh eligible main centers. Before the step the two centers simultaneously minimize degree and **every** closed count (12) over $S$ and the active set. Here is the proof.

Full degree differs from residual degree by $s$ on the active set. Write $`u=t-s`$ for the corresponding residual cutoff. Every active row has all of $S$ in its closed neighborhood. Subtract their identical contribution. The active counts at a fresh eligible main are

| Cutoff | Active contribution |
| --- | ---: |
| $`u\le D`$ | $`D+1`$ |
| $`D\lt u\le D+17`$ | $`64d+51m`$ |
| $`D+17\lt u\le M`$ | $`64d`$ |
| $`M\lt u`$ | 0 |

This follows directly from [the reference table](profiles.md#matching-the-reference-pairs), including the other endpoint and the vertex itself. The same values hold at fresh eligible matching endpoints paired for insertion. Degrees in $S$ exceed those of reference endpoints, and closed neighborhoods in $S$ contain the entire active set and $S$.

* At the lowest cutoffs all active vertices have residual degree at least $D$. At the two intermediate ranges every nonendpoint active label sees at least $`166d`$ supply labels above $M$, or is a supply vertex with $`512d`$ such neighbors. Every ineligible endpoint sees its $B$ private high labels of degree $M$. All those counts exceed $`64d+51m`$.
* Every eligible endpoint sees the $`64d`$ remainder or stationary labels. For the lower intermediate range it also sees, in its closed row, all $`6m`$ advanced mains or dummies. It sees all $`24m`$ advanced opposite boundaries and at least $`12m`$ advanced own boundaries, one per earlier spent slot and group. For the slot of the endpoint itself, if spent, both new boundaries are visible. The [shifted window count](profiles.md#matching-the-reference-pairs) uses the old intervals, also at spent positions. It gives at least $`9m`$ additional high labels from the cyclic lists at a main or from eight cyclic lists and earlier partners at a matching endpoint. Thus every eligible endpoint attains at least $`64d+51m`$.
* For $`u\gt M`$ no reference neighbor in the active set contributes, and no more is needed.

From $X$ to $Y$ all degrees weakly increase, since the two endpoints each gain seventeen neighbors and lose one. All closed counts weakly increase at **every** vertex, even at the deletion. If the lost neighbor met a given threshold, it had old degree $`s+D`$, and each newly added helper had precisely that degree before the step. One new neighbor suffices. No other row loses a neighbor.

Consequently for any permitted single filter $F$ either

```math
F(X)=X,\quad F(Y)=Y,\qquad\text{or}\qquad F(X)\subseteq F(Y) .
\qquad (14)
```

Indeed if the deletion edge was retained, its endpoint has minimum data, so every nonisolated label passes on $X$ and still passes on $Y$. If that edge was absent from $`F(X)`$, every retained edge persists, by the count comparison. In the latter case even completely new neighborhood and degree data in $`F(Y)`$ cause no problem, since the subsequent maps increase on inclusion. In the former case both whole graphs reach the comparison unchanged. The same alternative holds through an arbitrary sequence because every filter is increasing on ordinary inclusions. It is also preserved under fixed edgewise unions and intersections of branches because each branch is a subgraph of its own input, so an unchanged branch absorbs a union and drops out of an intersection. Both ordered branches stay ordered under either operation.

More precisely attach an indicator $`\eta`$ to each preprocessing expression at this schedule position. Start at one on the input. At a filter, AND the previous indicator with the uniform decision evaluated on the minimum data in the table. Take AND and OR of indicators at intersections and unions respectively. By the preceding proof, one guarantees identity on **both** graphs and zero guarantees the ordered case of (14). A zero branch already has ordered inputs to every later filter on that branch, so there is no need to predict its later vertex decisions. The indicator uses only the expression and the position. In particular it is independent of which edge will be deleted.

## One labelling before the answers

For each block, step and pool test use the original **unfiltered** profiles $U,V$ in [equations (6)–(8)](profiles.md). Sort all labelled pairs by decreasing $`\Delta_{ij}=\eta_{ij}\max(0,f_{ij}(U)-f_{ij}(V))`$ breaking ties by label. Use the indicator and postprocessing map for that labelled pair in this test. In the requested single-filter model the indicator is the same for the entire test. Both profiles are independent of all earlier choices. These orders can therefore all be set before one permutation of the labels, without guessing which case of (14) each test will use.

Here are details of the [prefix estimate](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/bound.md#why-the-labelling-can-be-fixed-first) at the new scale. Put $`a=d/24`$ and $`k=\lfloor d^2/(2^{13}b)\rfloor`$. At each block the $a$ potential matching insertions with center in $I$ are disjoint. Under a uniform permutation expose those slots one by one. For one order let $`g_i`$ count the first $k$ pairs incident at label $i$. Then $`\sum_i g_i=2k`$. For the sum $Z$ of $`g_i/v`$ over the $`2a`$ exposed labels, successive conditioning and the chord bound for the exponential on $`[0,1]`$ give

```math
\mathbb E\exp Z\le
\left(1+\frac{2(\mathrm e-1)k}{v(v-2a)}\right)^{2a}
\le\exp(k/(8v)),
\qquad (15)
```

since $`v\ge64a`$. The chance of ever touching more than half the prefix pairs is at most $`\exp(-3k/(8v))`$. Until then a new matching slot hits the prefix with conditional probability at least $`q=k/(2n)`$. Count slots starting after that event as hits. Iterating the conditional bound on $`2^{-J}`$ for this hit count $J$ yields

```math
\Pr[J\le aq/2]\le 2^{aq/2}(1-q/2)^a
\le\exp(-(1-\ln2)aq/2).
```

Since $`v\le32768d`$, $`n\le2^{29}d^2`$ and $`k\ge d^2/(2^{14}b)`$, we have $`aq/2\ge d/(2^{50}b)\gt bT`$. Both errors are $`\exp(-\Omega(d/b))`$. The union bound over at most $NdT$ orders gives **one permutation** with more than $`bT`$ genuine prefix slots for each. No randomness is supplied to the representation.

## Preserving the selected tests

After any history, for any list of at most $b$ true tests, more than $`(d/48)^2`$ main crossing pairs of eligible fresh centers remain, since $`a-bT\gt d/48`$. Exclude each selected order's prefix, at most $`bk\le d^2/2^{13}`$ pairs altogether. Delete a remaining pair. For each order allocate a distinct unused central matching slot in its prefix. This is possible even at the last step because fewer than $`bT`$ slots have already been spent when each allocation is made. Fill all three lists to $b$ choices each. Make the full step with this deletion.

At every pair with zero indicator the summand is preserved by inclusion. Every pair with indicator one sees exactly $X,Y$. By [the local comparisons](profiles.md#local-comparisons) the loss at the deletion is therefore at most its masked $`\Delta`$. At the assigned matching insertion the gain is at least its own masked $`\Delta`$. In particular if a positive loss must be paid, the prefix order guarantees a positive indicator there as well as a large enough difference. All other terms weakly increase. This argument for all selected tests uses a **single** heavier no.

At a yes of rank $i$, the chosen true certificates force this no to have rank at least $i$. Equality would still enable the selected raw guard naming at most the yes weight, strictly below the no weight by (5). Thus the no has higher rank. Restoring the edge and completing blocks use only additions. Starting at any nonnegative rank, traversing $`(d/24+1)T`$ pairs proves (13), using $`T\ge d/(2^{52}b^2)`$.

The same proof survives deletion of any whole weight pairs from the schedule and a fresh rank and pool designed for the retained schedule. At omitted positions still make the advances with no deletion. At retained index $i$ starting at zero, rank at least $i$ suffices inductively. An overshoot needs only the advances. At equality one needs only a list of at most $b$ true tests forcing any preserving no at the paired weight above rank $i$. Thus the strict increase conclusion even applies under that local premise. The labelling is chosen after fixing the retained indices and the new pool, before subsequent choices.
