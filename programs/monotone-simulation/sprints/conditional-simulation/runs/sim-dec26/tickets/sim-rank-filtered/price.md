# Price of the filtered observations and the rank

Use nonuniform circuits at the original length $`n=\binom v2`$, with binary AND and OR and unary NOT, unit gate cost including input negations, free constants and fan-out. All score and comparison implementations below are positive. The [rank obstruction](bound.md) itself grants even free evaluation of arbitrary graph-monotone pair maps.

## All cutoffs in one table

Write $`B_u(t)=[\deg_X(u)\ge t]`$. At pair $i,j$ compute

```math
J_t=\sum_{\substack{u\lt w\\u,w\notin\{i,j\}}}
 x_{iu}x_{ju}x_{iw}x_{jw}x_{uw}B_u(t)B_w(t).
\qquad (18)
```

All $`0\le t\le v`$ suffice, with $`J_0`$ the unfiltered count. A table of all thresholds on $m$ bits costs at most $`2m^2`$ gates by OR of the previous entry with the next bit AND the previous lower entry. Each summand in (18) costs at most six gates. The price for all thresholds on all these counts at every labelled pair is at most

```math
2v(v-1)^2+n(v+1)(6n+2n^2).
\qquad (19)
```

The first term buys the shared degree tests. Even if every test uses a different cutoff at every pair this table is shared. For another $`n(v+1)(4v+8v^2)`$ gates compute all thresholds on the four counts at each cutoff of the two rows, their intersection and their union, excluding the two observed labels. Intersect each row first with the set passing the degree test. Call the total price with this addition $`S_1`$. These bits plus the central bit determine the full profile including [all minima (6)](local.md), by taking differences as a mathematical decoding. Differences need not be positive gates.

## Paid combinations

One option uses any positive circuit on these wires, charging its gates. For instance choose at most $c$ counts per pair, selecting cutoffs freely. At fixed $c$, arbitrary coordinatewise increasing real maps of these counts and the bit have at most $`M=2(n+1)^c`$ attained tuples for large $v$. For an upper cut, OR the conjunctions of coordinate lower bounds of the accepted tuples. At most $`(c+2)M`$ gates suffice. This also works for order preservation only on the attained tuples. In particular the [earlier closed high count](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/control.md) on a present central edge is $`J_t+(B_i(t)+B_j(t))c_t+B_i(t)B_j(t)`$, where $`c_t`$ counts common passing vertices. The endpoint flags use row sizes and the bit. The whole test gated by the central bit has constant dimension.

Another option uses any old paid map at each fixed value of one additional $`J_t`$. If the resulting upper cuts $`H_k`$ are increasing in that value on every old profile, implement the cut as

```math
\bigvee_{k=0}^n [J_t\ge k]\land H_k .
\qquad (20)
```

Charge the actual joint price of the old cuts and at most $`2(n+1)`$ gates per new cut. For instance the [preceding paid classes (14)–(16)](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/price.md#paying-for-the-induced-count) work at a fixed polynomial exponent, taking one more factor of $`n+1`$ in the bound on attained values. Formula (20) assumes those monotone extensions to every frozen value. [A seven-label example](tie.md) shows why this assumption matters and gives a separate paid class using degree incidences directly.

For a map with at most $M$ values, subtract its minimum into the outside threshold and use the successive positive jumps as weights of upper cuts. For nonnegative weighted thresholds of $m$ Boolean features write $`B(m)=P(m)(m+P(m)+2)`$, using a fixed nondecreasing polynomial gate bound $P$ in [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7). Remove duplicate wires at each unbounded gate before binary expansion. Real weights suffice by taking a threshold strictly between the two finite classes of sums and approximating with total error below the margin, then clearing denominators. Handle constant predicates separately.

For $N$ comparisons using the first option with at most $c$ counts and one map per pair the total price including raw guards as threshold tests is at most

```math
S_1+N\left(n(c+2)M^2+B(nM)\right).
\qquad (21)
```

For combinations of the options, charge shared tables once, actual feature gates and $`B(m)`$ for the actual number of features per threshold. A raw guard alone can just AND its bits. With arbitrary free profile maps the monotone comparison itself always admits an upper bound of $`(n+1)2^n`$ gates from a disjunction over its true graphs, using each graph's present edges as one term. There is no claim of polynomial size for every such map.

## Certificates, actual cuts and selection

Let $`S_P`$ pay for the pool as above. At rank $i$ collect the chosen conjunctions of at most $`b-1`$ tests from [the directional hypothesis](bound.md). If there are $Z$ distinct terms counting levels, the joint price of disjoining them per level is at most

```math
S_P+(b+1)Z,\qquad Z\le K\sum_{j=0}^{b-1}\binom Nj .
\qquad (22)
```

These predicates imply $`[R\ge i]`$ and hold at every yes of actual rank $i$. They might miss other inputs above the cut. Charge the exact cuts separately at positive joint price $`S_R`$ unless the computed predicates already suffice. Conversely a circuit for the exact cuts need not provide these short certificates.

Only for the usual receiver assume ordinary size $`s_0\le n^A`$ for native HALF-CLIQUE eventually at fixed $A$. With $Q$ raw entries and $D$ input occurrences in their conjunctions, [the same-length construction](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/price.md#conditional-receiver-and-boundary) takes

```math
S_R+D+2Q+2(n+1)s_0+O(n^3+K)
\quad\text{gates and at most}\quad
\lceil\log_2 K\rceil\ \text{NOTs}.
\qquad (23)
```

On the layer of weight $w$ the threshold for $w$ ones among the other bits supplies each missing complement. Compute both signs of each source gate, clip the layer output to zero below and one above, and OR the guarded outputs at each level. The actual level is correct by the two directional conditions, including ties by exactness on the layer. Bisect the rank levels with the exact cuts, masking the split bits with node activity and using one shared negation at each depth. The tree and output selection use linear size in $K$. Charge (22) as well if it is needed in addition to the actual routing gates. All budgets for a polynomial simulation must use a common fixed exponent.

At fixed $`b\ge2`$ a rank equal to weight uses $`K=n+1`$, one true lower test and one always-enabled raw entry named by its rank. All weight cuts together cost at most $`2n^2`$. Thus [the lower order (12)](bound.md) is tight for this representation. With $q$ negations in a general circuit one can use their inputs in topological order as the binary digits of an increasing rank. A first differing digit can only increase on comparable inputs. To infer $`2^q b^2=\Omega(n)`$ by the retained argument would additionally require short true certificates at each yes of rank $i$ forcing $`2R+F\ge 2i+1`$ on the full cube, for output $F$. This would force preserving no inputs to have strictly larger rank. Neither small ordinary size nor polynomial positive cut size has been shown here to supply that premise.
