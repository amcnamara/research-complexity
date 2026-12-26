# Paying for recomputation, certificates and routing

Keep the native length $`n=\binom v2`$. Count nonuniform binary AND and OR and unary NOT with unit gate cost, including input negations. Constants and fan-out are free. All bounds up to the final selector use positive gates only. There is no randomness in the circuits or error allowance.

## Filtering and observing

All threshold bits on $m$ Boolean wires cost at most $`2m^2`$ gates. For each prefix and threshold, OR the old entry with the next wire AND the old entry one threshold lower, using constant boundary values.

For the requested [uniform filter](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/control.md#a-different-two-level-test) normalize the two cutoffs to integers from zero through $`v+1`$, including the impossible cases. Let $Q$ be the number of distinct output graphs requested, including the unfiltered graph for raw guards. Then $`Q\le 1+(v+2)^2`$. One shared bound for preprocessing is

```math
S_F=2v(v-1)^2+(v+2)(v(v-1)+2v^3)+Q(v+2n).
\qquad (20)
```

The first table gives all full-degree tests on the original input. At each degree cutoff take one conjunction per ordered incidence. Include a vertex's own passing bit directly, then compute the closed count tables. Per output graph conjoin each vertex decision with its degree test at $`h-1`$ and gate each edge by both endpoints.

For **each different output graph** rebuild degree tests and [all pair tables](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/price.md#all-cutoffs-in-one-table) on those wires. The price per graph is at most

```math
S_1=2v(v-1)^2+n(v+1)(6n+2n^2+4v+8v^2).
\qquad (21)
```

At every cutoff test an induced edge in the common set with five edge bits and two degree flags. Take its count table. Also count the two rows restricted to passing labels, their intersection and their union, always excluding the observing pair. All the tail counts determine the profile mathematically. An implementation using differences or exact degrees must still pay for a positive realization.

For expressions as in [the stronger bound](bound.md), charge the actual shared computation graph. Each union or intersection costs at most $n$ gates. Each vertex filtering node can use (20) at its input, sharing tables only for the same input graph. For an arbitrary increasing vertex function use the degree and closed count tables and charge a positive circuit on those thresholds, duplicated at each label as needed. Even a disjunction of lower orthants works, potentially at exponential cost. Use (21) for every different graph observed by a pair. No size bound on the expressions is needed in the lower bound.

## Score tests

Here is a polynomial example with full recomputation. At every pair choose up to $c$ counts from the tables of its chosen graph, allowing the bit too. For fixed $c$ an increasing real map of these coordinates takes at most $`M_0=2(n+1)^c`$ values for large $v$. A cut on this map is the OR of conjunctions of lower bounds from its accepted tuples. At most $`(c+2)M_0`$ gates suffice. This also works for a map increasing on the attained tuples in coordinate order. General graph-monotonicity alone need not give this tuple order.

Subtract the least value into the threshold and weight each upper cut by the corresponding positive jump. Let $`B_+(m)=P(m)(m+P(m)+2)`$ for a fixed nondecreasing polynomial size bound $P$ for positive weighted thresholds from [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) ([published article](https://doi.org/10.1016/j.ipl.2005.09.008)). Remove repeated inputs of unbounded gates before binary expansion. On a finite Boolean domain choose the separating threshold strictly between the two classes of sums, approximate with nonnegative rationals within the total margin and clear denominators. Handle constants separately.

For the requested filters and $N$ tests including raw guards the total is at most

```math
S_P=S_F+Q S_1+N\left(n(c+2)M_0^2+B_+(nM_0)\right).
\qquad (22)
```

Raw guards can just AND the named input bits. For other paid maps use the actual positive feature price and threshold arity, with sharing wherever justified. An arbitrary graph-monotone test always has a positive disjunction over its true graphs costing at most $`(n+1)2^n`$. The [rank lower bound](bound.md#model-and-conclusion) grants free tests even in this generality.

## From a certificate to a selector

Collect one chosen certificate at each yes and disjoin the different terms by rank. Count a repeated term at two levels twice. With $Z_0$ terms a joint bound is

```math
S_P+(b+1)Z_0,\qquad Z_0\le K\sum_{j=0}^{b-1}\binom Nj.
\qquad (23)
```

These predicates imply the indicated cuts and cover every yes of the specified rank. They need not compute $`[R\ge i]`$ on higher ranks or on no inputs. Charge exact cuts at their own joint positive size $`S_R`$. Having small positive cuts by itself gives no short representation in the chosen pool.

Only for the following **conditional** comparison assume that native HALF-CLIQUE eventually has ordinary circuits of size $`s_0\le n^A`$ at one fixed exponent. For $`Q_0`$ raw entries containing $D_0$ edge occurrences, the [same-length selector](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/price.md#certificates-actual-cuts-and-selection) uses at most

```math
S_R+D_0+2Q_0+2(n+1)s_0+O(n^3+K)
\quad\text{gates and}\quad
\lceil\log_2 K\rceil\ \text{NOTs}.
\qquad (24)
```

On the layer of weight $w$ the threshold for $w$ ones on the other inputs supplies a bit's complement. Build both signs of each ordinary gate with these positive inputs. For every layer force zero below and one above that layer, paying once per weight. At each rank OR the guarded named outputs, with empty OR zero. At the actual rank a yes has a true term naming at most its weight, whereas on a no every enabled name is at least its weight. Equality uses the ordinary circuit on its layer. Bisect the rank range with the exact cuts. OR the right-turn bits masked by the active nodes at a depth and negate this one bit to route all left turns at that depth. Only one node is active. The padded tree and final output selection cost linear size in $K$. Charge (23) separately if used in addition. Every claimed polynomial budget needs one common exponent.

For $`b\ge2`$ the rank equal to weight attains $`K=n+1`$. One weight threshold certifies each cut and one always-enabled entry per level names that level. All weight thresholds cost at most $`2n^2`$. Thus (13) is tight in order for fixed $b$ and polynomial pools. In this range the selector's logarithmic budget cannot have a growing saving via reducing the number of levels.

## First missing implication

For a circuit with $q$ NOTs use their input bits in topological order, most significant first, as a rank $R$. On comparable inputs the first differing bit can only rise because earlier NOT values agree. This gives at most $`2^q`$ levels. For output $F$, the [retained-pair argument](bound.md#preserving-the-selected-tests) would give $`2^q b^2=\Omega(n)`$ if every relevant yes of rank $i$ had at most $b$ true pool tests jointly forcing $`2R+F\ge2i+1`$ everywhere. In fact forcing preserving no inputs at just its paired weight above level $i$ suffices. The needed short witnesses from **one** small pool are missing. The same issue arises for arbitrary positive guards unless their truth at the selected yes can also be preserved within that budget. Formula (24) is an upper price under the stated assumptions and gives no lower bound on general circuits or on the NOTs actually required.
