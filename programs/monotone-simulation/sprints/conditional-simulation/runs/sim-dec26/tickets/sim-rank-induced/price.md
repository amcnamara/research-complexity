# Price of comparisons, certificates and selection

Use binary AND and OR, unary NOT, one charge per gate including input negations. Constants, wires and fan-out are free. All positive costs below use only binary AND and OR. Use native $`n=\binom v2`$ and nonuniform circuits with a single polynomial exponent across all sufficiently large lengths.

## Paying for the induced count

At pair $i,j$ the new observation is

```math
J=\sum_{\substack{u\lt w\\ u,w\notin\{i,j\}}}
 x_{iu}x_{ju}x_{iw}x_{jw}x_{uw}.
\qquad (14)
```

The central bit is separate. A prefix table for all thresholds on $m$ bits costs at most $`2m^2`$ gates by taking the previous entry OR the conjunction of the next bit and the previous lower entry. Thus at most $`4n+2n^2`$ gates per pair pay for all thresholds on (14) jointly. This table is shared across the whole pool. For each pair also compute thresholds on the two row sizes excluding the observed endpoints, their intersection and their union. Another $`2v+8v^2`$ gates suffice per pair.

Here are two explicit ways to combine these observations.

**Without degree filters.** Allow arbitrary graph-monotone maps of the bit, endpoint degrees, codegree and $J$. The exact order governing this price is coordinatewise order on the central bit, the two external row sizes, intersection size, union size and $J$. All six coordinates increase under edge addition. Conversely for any two attained tuples ordered in these six coordinates there are nested realizations. Place the old common set inside the new one. Put members of each old exclusive class into its corresponding new class as far as possible. Each surplus fits in the extra common slots by its row-size comparison. If both have surplus, their sum fits by the union comparison. Select the old induced edges arbitrarily within the old common set, then extend to the required new number in the new common set. No third-vertex degrees are prescribed here. This realizes the required inclusion. Hence an upper cut can OR the six lower bounds conjoined at each accepted tuple.

**With degree filters.** Add a degree cutoff over each entire neighborhood and one over their intersection. The three cutoffs may be unrelated across coordinates, tests and labelled pairs. Write $H$ here for all the old observations, including the central bit. One paid class consists of maps admitting the form $`f_J(H)`$ with each $`f_j`$ graph-monotone on the old observations on the entire cube and $`f_j(H)`$ nondecreasing in $j$ for each attained $H$. This includes arbitrary increasing combinations of the new count with old graph-monotone scores. An upper cut at $u$ is

```math
\bigvee_{j=0}^n [J\ge j]\land[f_j(H)\ge u].
\qquad (15)
```

The [previous positive table construction, (13)–(16)](https://github.com/amcnamara/research-complexity/blob/33e95e6b328ac6adc353c9a37507778c22e7cc3a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-exclusive/tables.md) applies to each frozen slice. It partitions internal degrees of the other labels into at most six bins. For endpoint cutoffs $a,b$ and common cutoff $c$, the only relevant boundaries are $`a-1,a-2,b-1,b-2,c-2`$ since an exclusive neighbor has one external edge and a common one two. The row flags supply the other endpoint's contribution to each whole-row count. With the old shared incidence and avoidance tables the bound is $`256v^{110}`$ per frozen cut. This option uses the cited hand lemma. For plain coordinatewise increasing maps one can instead use degree prefix tables, AND the relevant threshold bits into the memberships, count those memberships, and enumerate accepted tuples directly. The first option without filters is independent of the hand lemma.

## Pool and certificate costs

In either option $`M=2(n+1)v^{24}`$ bounds the number of tuples at a pair, using up to 24 membership counts and the bit before $J$. For a real map write its attained values in increasing order. Represent it by the minimum plus, for each successive increase, the positive jump times the corresponding upper-cut bit. Move the constants into the outer threshold.

A nonnegative weighted threshold on $m$ bits costs at most $`B(m)=P(m)(m+P(m)+2)`$ binary gates using a fixed nondecreasing polynomial gate bound $P$ from [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7). Remove repeated predecessors before expanding unbounded gates. For real weights discard zero coefficients and separate the largest rejected from the smallest accepted feature sum on the finite Boolean cube. Choose a cutoff strictly between them and rational approximations with total error below the smaller margin, then clear denominators. Constant functions are immediate.

A joint positive upper price for the $N$ comparisons including the raw guards is

```math
\begin{aligned}
S_0={}&4nv^5+n(4n+2n^2+2v+8v^2)\\[0pt]
&+N\left(nM\left(6M+(n+1)(256v^{110}+2)\right)+B(nM)\right).
\end{aligned}
\qquad (16)
```

Here $`4nv^5`$ is for shared incidence and avoidance tables. The $`6M`$ and $`(n+1)(256v^{110}+2)`$ terms cover either type of upper cut. Thus a polynomial pool uses a fixed polynomial degree. The [obstruction (11)](bound.md) covers **all** graph-monotone joint profile maps, including maps supplied by other circuits. Formula (16) does not assert a fixed polynomial implementation for every such map. If further score cuts are supplied, charge their actual joint price and the expanded feature count.

For each rank $i$ let $`E_i=[R\ge i]`$. Keep separate the following two charges.

1. At the actual rank of each yes, require some $`b-1`$ or fewer true tests jointly implying $`E_i`$ everywhere. Another true guard supplies the direction. If desired, form the OR of all distinct chosen certificate terms for each $i$. With $Z$ terms total this costs at most $`S_0+(b+1)Z`$, where $`Z\le K\sum_{j=0}^{b-1}\binom Nj`$. This bounds the size at fixed $b$ of the predicates witnessed on these yes inputs.
2. Supply the **exact** rank cuts with joint positive price $`S_R`$. The preceding predicates suffice if they compute those cuts everywhere. In general they may be strictly smaller at other inputs. No charge for a routing circuit can be inferred merely from existence of the short certificates. Conversely an inexpensive positive rank cut need not come with those particular certificates. If both systems are needed, charge the union of the gates, at most the sum of these budgets.

## Conditional receiver and boundary

Only for the receiver, **assume** eventual ordinary size $`s_0\le n^A`$ at fixed $A$ for native HALF-CLIQUE. Use $Q$ raw entries and $D$ guard input occurrences. The [same-length receiver](https://github.com/amcnamara/research-complexity/blob/33e95e6b328ac6adc353c9a37507778c22e7cc3a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-exclusive/price.md#the-remaining-cuts-and-selector) on the actual rank cuts costs

```math
S_R+D+2Q+2(n+1)s_0+O(n^3+K)
\quad\text{binary gates and at most}\quad
\lceil\log_2 K\rceil\ \text{NOTs}.
\qquad (17)
```

For clarity, at weight $w$ the threshold for $w$ ones on the other bits complements the omitted bit. Full and omission tables cost at most $`2n^2+2n(n-1)^2`$. Compute both signs of the source on each layer and clip its output to zero below the layer and one above. At each level OR the conjunctions of guards with their named outputs. The directional conditions and true ties give the answer at the actual level. For bisection start with the root active. At each depth OR the midpoint cut of each internal node masked by that node's activity. Negate this one shared bit. These two values route the active node to its children. This uses at most four binary gates per split and one NOT per depth. Select the output at the active leaf with at most $`2K-1`$ binary gates. The certificate predicates need no further gates in (17) unless used to compute the cuts or the guards.

The order in (11) is tight at fixed $`b\ge2`$. Use weight as rank, with $`n+1`$ levels and one always-enabled guard named by that level. The weight cuts cost at most $`2n^2`$ jointly and one true threshold suffices at each yes. The layer answers still have to be supplied.

Alternatively, for an arbitrary exact circuit with $q$ NOTs let $R$ be the binary integer of their **inputs** in topological order, first bit most significant. A first difference on comparable graphs can only be upward since the earlier negation outputs agree. If at each yes of rank $i$ some at most $b$ true tests of the given kind jointly imply $`2R+F\ge2i+1`$ everywhere for output $F$, every preserving no has higher rank. The [scheduled argument](bound.md#stronger-scheduled-claim) applies directly without raw guards. It yields $`2^q b^2=\Omega(n)`$ in (10). This short certificate for the odd cut is an additional premise. General positive redesign, and a growing saving for native HC or fixed K3 under ordinary polynomial size, remain open.

## A surviving schedule

For [the moving-window receiver (4)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#the-receiver-can-depend-on-the-schedule), when $K$ does not exceed the number of available pairs feed in the first $K$ pairs of [weights (5)](graphs.md#clique-and-weight-tests). Increasing weights give nondecreasing anchor bins with all interior positions between the anchors. At least one pair survives. At each retained weight every graph of its specified truth value belongs to that domain. The [retained-pair argument](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md) applies by the scheduled claim at the **new** indices with the original advances still spent. This one leaf defeats the specified certificate rule even with fresh wiring per leaf. The hypothetical price across $L$ leaves with joint positive leaf bound $U$, including all guards, ties and actual cuts, is at most $`2KL(1+\max(2n^2,U))+2K`$ before output selection. The price must have a common polynomial bound. Neither this comparison nor (11) rules out other positive guards.
