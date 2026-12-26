# Exactly which forest prefixes can be prescribed?

This test uses the [long-candidate address rule at 9d3a41d80, (10)–(11)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md#accounting-for-negative-answers). Write $`K=\lceil V/2\rceil`$, $`H_0=\binom K2`$ and let $t$ be the threshold for unread internal edges. At each step the candidates are the $K$-sets avoiding all known absent edges with at least $t$ unread internal edges. A new queried position has incidence at least $`1/16`$ times the maximum over unread positions if the estimates are within factors $`1/2`$ and $8$. We call this the factor-16 rule. Exact maximization is a separate case.

A step is **early** when the prior number of distinct probes is at most $`H_0-t`$ and the number $`b_0`$ of distinct negative replies so far is at most $`V/2048`$. Take $`V\ge4096`$. Here every $K$-set avoiding the known negatives is still a candidate. In particular the effect of large numbers of positive probes on the stopping rule is excluded explicitly. A legal step must query an unread position.

## The incidence calculation

Let $G$ be the graph of known negative edges. A vertex is free if it is isolated in $G$. At least $`V-2b_0`$ vertices are free. Some free pair is unread since there have been at most $`H_0`$ probes. All free pairs tie for the maximum incidence. Indeed, to replace a prescribed endpoint by a free vertex, interchange the two vertices in every candidate containing the prescribed pair. This maps injectively into candidates containing the modified pair, since among vertices with constraints the image can only lose vertices. Use one or two such interchanges. There are candidates containing any free pair.

Suppose a proposed edge has a center $c$ with $d$ prior negative neighbors of degree one in $G$. Even if the proposed other endpoint has constraints, replacing it by a free endpoint can only increase incidence. Compare this fresh extension with a free pair. Condition on the membership of all endpoints of $G$ except $c$ and these $d$ leaves. A selected other neighbor of $c$ makes the numerator zero. Otherwise, on the remaining $v$ vertices the only constraints are the $d$ forbidden links from $c$, with $k$ vertices to be selected. The ratio to the free-pair count in this class is

```math
R_d(v,k)=
\frac{\binom{v-d-2}{k-2}}
 {\binom{v-3}{k-2}+\binom{v-d-3}{k-3}} .
\qquad (20)
```

The numerator fixes the center and a free leaf, excluding the other $d$ leaves. The denominator distinguishes omitting and including the center. All feasible classes have room for the indicated choices. The ratio is one for $`d=0`$. For $`d\ge1`$, write $`p_i=(k-2)/(v-3-i)`$. Then

```math
R_d(v,k)^{-1}=
 \prod_{i=0}^{d-2}(1-p_i)^{-1}+p_{d-1},
\qquad
0.498\le p_i\le 0.502\quad(0\le i\lt d).
\qquad (21)
```

For the bounds use $`V-2b_0\le v\le V`$, $`K-2b_0\le k\le K`$ and $`d\le b_0`$. For $`1\le d\le4`$ the inverse is between one and $`(1/0.498)^3+0.502\lt16`$, strictly above one. For $`d\ge5`$ it is at least $`(1/0.502)^4+0.498\gt16`$. These comparisons pass to the ratio of the sums over feasible classes. In particular

* an exact-maximizing early step cannot touch a center with even one degree-one negative neighbor,
* a factor-16 early step cannot touch a center with five such neighbors.

These prohibitions allow **arbitrary** previously queried positions, even outside the forest. Other missing neighbors can only hurt in the comparison after conditioning.

## Sharp fixed-prefix classification

Prescribe an ordered list of $`L\le V/2048`$ distinct edges in a star forest, with $`H_0-t\ge L-1`$. Require the addresses to be legal at every step whatever the replies. Then

| Address requirement | Exactly the possible prescribed forests |
|---|---|
| Maximum true incidence | Matchings |
| At least one sixteenth of the maximum | Maximum degree at most five |

To prove necessity, return negative replies to the first incident edge or first five incident edges at a violating center. All the corresponding leaves have negative degree one. The next step at that center is prohibited. The transcript can occur even on a low true graph. Put a clique outside the endpoints of the prescribed forest and fill to $w$ avoiding those negative labels. The $`2L`$ endpoint bound and the central weight give room. For sufficiency the next leaf in this order is always free. All earlier negative neighbors of the center have degree one. For a matching the center is free as well. Equation (21) now gives the required **lower** bound for each class, because there are no other neighbors of the center in $G$.

The factor-16 sufficiency also has a polynomial realization if the estimator can be chosen subject to the numeric inequalities of [the earlier (10)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md). For an unread edge condition on its two endpoints being selected and count admissible choices in each disjoint star or single vertex by size, in tables with at most six vertices per component. Multiply their generating polynomials through degree $K$. All coefficients fit in $`V+1`$ bits and ordinary polynomial-size adders and multipliers suffice. For the intended address use eight times its true count, for competitors half their true counts and break ties in the intended order. These values satisfy the required bounds, with a fixed factor two clearing fractions in the comparison. On these histories the address itself can be hardwired. The claim concerns numerical admissibility. A specific random family of estimators may have other tie behavior. The necessary bounds apply to all estimates satisfying (10).

## What the rule alone cannot settle

Take a fixed matching $E$ of size $`L\le V/2048`$ with $`H_0-t\ge L-1`$. Under even the exact rule all its positions can come first independently of replies. Wire the two true response signals at these stages directly to the two corresponding input rails, using the constant addresses in [the earlier (12)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/weak.md#pay-only-for-the-negative-answers-read). The identity holds on **partial rails** too. For the old terminal word (13) with no guesses, the known-present flag inside $E$ is exactly this positive read, and the corresponding negative flag is this negative read. Outside $E$ the terminal word agrees on genuine inputs with the original graph, whether or not a later read took place.

If a redesign may simplify those unpriced inputs to the original pairs and use an arbitrary two-layer terminal, **any** signed answer at this order can be used as that terminal, with precisely the original two-rail function. There is no computation of missing signs in this observation. A fixed prefix requires only wiring and shared input negations. If the rest of the old history is retained, pay the polynomial bound after (11) under the ordinary hypothesis. It provides no further power for this particular wiring. The observation does not implement an unknown terminal or force the literal unsimplified suffix to work on partial inputs.

Thus the price of bypassing actual negative reads cannot be inferred from the incidence approximation alone. On one matching this relaxed redesign has all the original freedom of the terminal. At the level of eventual existence, [the comparison at 9d3a41d80](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/reach.md#an-existence-equivalence-at-the-assigned-span) already converts a one-forest list into positive answers at all starts, with enlarged orders. Such answers may take any matching of $`\lceil N^{1/4}\rceil`$ edges for this prefix and need zero negative requests. This explains the scope of the [low-input bounds](history.md). A rule prescribing genuine reads and a rule requiring their negatives in an accepting proof have different consequences.
