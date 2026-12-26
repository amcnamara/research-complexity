# Disparate choices can work on one star forest

Here is a sufficient condition for the **actual gap**. It is a condition on an entire menu of sets, with no requirement that one set work on every low graph. The construction changes the graph order and carries data by balanced threshold tests. This operation is outside the scope of the [fixed relabelling obstruction](veto.md).

## The condition

Use [the native model](alternatives.md) with $`g=\lceil\sqrt{\log_2 N}\rceil`$. At every large order $V$ suppose a list of $`L\le N^D`$ signed answers of maximum price $`s\le N^C`$ is given, with a common central start $w$. All of the following must hold for fixed $`\beta,\gamma\gt0`$.

* Every answer rejects every false graph at $`q=w+g`$ on genuine rails.
* One fixed star forest $F$ contains the specified sets $`E_j`$, with $`m_j=|E_j|\ge N^\beta`$. A star forest is a vertex-disjoint union of stars, including isolated edges. The sets may intersect or differ arbitrarily within it.
* Every low true $Y$ has **at least one** index $j$ and one accepting proof there with distinct requests $T$ satisfying

```math
|T\cap E_j|\le \varepsilon m_j,\qquad \varepsilon=N^{-\gamma}.
\qquad (16)
```

The successful index may depend on the entire low graph. The list can consist of restrictions, or the same circuit with different price sets. We charge all gates needed. The existence of this list implies polynomial positive answers on every native interval of span $`\lceil\sqrt{\log_2 r}\rceil`$ at every sufficiently large old length $`r=\binom v2`$. In particular a single common proof policy of zero cost exists after one polynomial family redesign.

## Lay out the data and reserve

Take $`V=\lceil r^b\rceil`$ with fixed $`b=4/\min(\beta,\gamma)`$ and $`p=\lceil\log_2 V\rceil^{-2}`$. Independently place each edge of $F$ in one of the disjoint groups $`C_0,\ldots,C_r`$, with probability $`p/(r+1)`$ for each group, leaving it unused otherwise. There is a choice for which the total used count $B$ and **every** intersection satisfy

```math
B\le 2pV,\qquad
k_{ij}=|C_i\cap E_j|\ge p m_j/(2(r+1)).
\qquad (17)
```

Indeed the first bound fails with probability at most half by Markov. Each other failure has probability at most $`\exp(-p m_j/(8(r+1)))`$ by the binomial lower tail, so their union has probability tending to zero. Fix this choice once. In particular $`k_{\min}=\min_{i,j} k_{ij}`$ grows faster than $`r^2\log N`$ and $`r^2\varepsilon/p=o(1)`$.

For $`1\le i\le r`$ write $`b_i=|C_i|`$ and $`t_i=\lfloor b_i/2\rfloor+1`$. Use the Boolean threshold for $t_i$ high edges in $`C_i`$ to represent old bit $i$. Group $`C_0`$ is ignored. We need these statements for **all** values of the used positions.

This is possible at their prescribed physical locations. To see it, consider a verifier on $B$ bits. It evaluates the thresholds, guesses $`\lceil v/2\rceil`$ old vertices by a membership vector and checks the edge condition on every chosen pair. Binary counters and comparators take $`O(B\log V+v\log v+r)`$ gates in total, which is $`o(V)`$. For example each additional bit costs at most a binary increment on $`O(\log V)`$ places. This verifier is used only to specify constant compatibility edges of the larger graph. Its existential predicate is increasing in the $B$ supplied bits.

Use the [record construction of LIMIT](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) with one modification. Add one singleton part per used star center, using its actual vertex. For each used edge put its leaf at the value-one record of its own data input, with a fresh value-zero vertex in that input part. Only the link from that leaf to its center is the data position. All other links to the center from other parts are high. Distinct leaves and centers are available by the forest property. Use ordinary records for all gates and guessed bits, making compatibility depend on agreement on shared wires, and require output one. Include the unused-by-the-verifier reserve bits as data inputs too. A transversal can choose any input subword of the actual high positions with a valid accepting certificate. This is equivalent to acceptance on the actual word by increasingness. No dependence on the reserve is introduced.

Complete to $K$ parts with fully joined singleton parts and independent spares as in [TABLE at 74f22e67f, (4)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously). The original parts and vertices number $`o(V)`$. Spares miss two complete singleton parts, even with all optional links high. Writing $c$ for fixed ones before spare filling, one has $`c+B\le (1/4+o(1))N`$ and can reach at least $`(3/4-o(1))N`$ using links from spares to representatives in the nonexcluded parts. The first estimate uses $`K+o(V)`$ nonspare vertices, the second the complete new singletons and $`(V-K-o(V))(K-2)`$ available links. For a chosen old weight $`0\le a\le r`$, fix the number of ones **outside** the $B$ positions to

```math
w-\sum_{i=1}^r(t_i-1)-a.
```

The subtraction is between zero and $B$, so both margins suffice. These fixed values and all parts are common to the whole list.

## One draw of the wiring

Select $j$ uniformly. For each $`i\ge1`$ choose a position $`u_i`$ uniformly in $`C_i\cap E_j`$. Give it rails $`(x_i,0)`$ everywhere. Choose a uniform subset of size $`t_i-1`$ of the **other** positions of $`C_i`$ to be fixed high. Give all fixed positions genuine rails. In $`C_0\cap E_j`$ choose $`a+g`$ uniform distinct positions with both rails zero, using $`a+g\le2r`$ and (17). Set the remaining reserve bits to genuine zero. Make the draws independent across groups. Purchase a copy of just the $j$th answer with this substitution.

Every false $x$ of weight at most $`a+g`$ gives a false physical graph of weight $`w-a+|x|`$ by the thresholds. Turn on $`a+g-|x|`$ drawn reserve edges to get a false graph of weight $q$. The two supplied rails are dominated by the genuine rails there. Each copy rejects. This holds for **all** draws and all required false inputs regardless of any winning-index dependence.

## Hide the index from a graph-dependent proof

Fix any true $x$ of weight $a$. Consider a common reference graph $Y$ independent of $j$, taking the high positions of each $`C_i`$, $`i\ge1`$, uniformly at size $`t_i-1+x_i`$ and independently across groups. Reserve positions are low. The graph is a low true graph for every choice. Define $`S_i`$ as the positions in the group with value $`x_i`$, and put $`p_i=|S_i|/b_i\ge1/2`$. For a given $j$ the likelihood ratio of the actual presented word in that group to the reference word is

```math
R_{ij}=\frac{|S_i\cap E_j|}{p_i k_{ij}}.
\qquad (18)
```

In fact the actual draw plants one eligible position with the matching value and otherwise fills uniformly at the required size. For each possible planted position the conditional law is the reference law conditioned on seeing that matching value there, of probability $`p_i`$. Given the resulting word, the live position is uniform in $`S_i\cap E_j`$ whenever it is possible. The joint ratio is the product over groups and the conditional live positions remain independent.

Under the common reference, with probability tending to one, **simultaneously for all indices**,

```math
|S_i\cap E_j|\ge (1-1/(2r))p_i k_{ij}
\qquad(1\le i\le r,\ 1\le j\le L).
\qquad (19)
```

For instance take independent Bernoulli bits of mean $`p_i`$ for membership in $`S_i`$ and condition on the prescribed count. The count is a mode and has probability at least $`1/(b_i+1)`$. Before conditioning, a downward deviation of at least $`k_{ij}/(4r)`$ has probability at most $`\exp(-k_{ij}/(8r^2))`$ by Hoeffding. Thus failure in (19) is at most $`Lr(V+1)\exp(-k_{\min}/(8r^2))=o(1)`$. This estimate is uniform in $x$. In particular the joint likelihood ratio is at least $`(1-1/(2r))^r\ge1/2`$ for **whichever** index is chosen from a good reference graph.

Now select a winning index and proof of (16) as a function of $Y$. Given a good $Y$ and that very index in the actual draw, all positive leaves are available. Only live zeros and drawn reserve edges can lose required negatives. By (17)–(19) the conditional probability of a conflict is at most

```math
\sum_{i:x_i=0}\frac{|T\cap C_i\cap E_j|}{k_{ij}/4}
  +(a+g)\frac{|T\cap C_0\cap E_j|}{k_{0j}}
\le \frac{2(r+1)(4+a+g)\varepsilon}{p}=o(1).
\qquad (20)
```

This calculation uses only the **one** winning proof at that graph. In particular the live positive positions need no negative labels. Multiply the lower bounds for the reference good event, the joint likelihood ratio and conditional success, and include the chance $`1/L`$ of drawing the winning index. Equivalently sum the probabilities of the pairs consisting of a good graph and its chosen index. One draw accepts the fixed true word with probability at least $`1/(8L)`$ eventually. This calculation does not assume that the winning index and the word are independent in the actual draw.

## Pay for all the choices

Take $`8L(r+1)`$ independent draws. The probability of missing some true input of weight $a$ is at most $`2^r\exp(-r-1)\lt1`$. Fix a successful list. A positive circuit of size at most

```math
8L(r+1)(s+1) \qquad (21)
```

accepts every such input and rejects all false inputs through weight $`a+g`$. The selected tests, set names and graph constants are just wiring. No runtime selector for the winning proof or index is free or required.

At old length $r$ put $`d=1+\lceil\sqrt{\log_2 r}\rceil`$. Since $`d-1\le g`$, for any block of at most $d$ weights take (21) separately at every weight $a$ and OR. Each term rejects all false inputs in the block. Each true word has its own term. This keeps the **whole source gap** during each draw. For the exact HC output partition the positive weights into $`M=\lceil r/d\rceil`$ such blocks, set $`u=\lceil\log_2 M\rceil`$ and use [the charged selector of NATIVE](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md). Total size and NOT count are at most

```math
r(8L(r+1)(s+1)+1)+2r^2+4(2^u-1)+u+2M+1,
\qquad u\text{ NOTs}.
\qquad (22)
```

This is one polynomial since $`N=\Theta(r^{2b})`$ and the exponents are fixed. HC is zero at zero for the large orders being tested. The forest implication needs only the list hypothesis. The separate ordinary premise supplies [the unstructured weak lists](weak.md), without showing (16) on one forest.
