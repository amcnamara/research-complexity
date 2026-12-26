# Edge cost of a hard forward link

Use $`N=\binom v2`$ independent edge coordinates and $`k=\lceil v/2\rceil`$. Take an [alternating list](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) of $K$ pairs of native HALF-CLIQUE laws
```math
P_1,Q_1,P_2,Q_2,\ldots,P_K,Q_K
```
with $P$ on yes graphs and $Q$ on no graphs. The directed requirement from $P$ to $Q$ at price $s$ and gap $`\epsilon`$ is
```math
\mathbb E_P G-\mathbb E_Q G\le\epsilon \qquad (1)
```
for every positive binary AND and OR DAG $G$ of size at most $s$. Gates count once with free fan-out, constants, projections and input wires. There is no depth bound. A test may depend on the transition. An interior law is the same on both links. There is no coupling hypothesis.

On each forward link take a mixture with a common index law for both signs. At each index take one fixed positive projection, with constants and repetitions allowed, realizing perfect matching on a bipartite host of maximum degree three and side $h$ on the full flag cube. Its $m$ flag names are distinct and essential, so each is read at least once, $`h\le m\le N`$. The host and all placements and pins may vary. Use $Y,Z$ for the component's active yes and no laws. First impose (1) componentwise. Testing the native output coordinates or the flag coordinates is equivalent at the same price, by choosing one representative wire per flag or substituting the projection. On $`Q_i`$ to $`P_{i+1}`$ we only need (1) for native **wires**. In particular histories, re-use of input positions and random changes of active coordinates between pairs are unrestricted.

## A small collection of cheap tests

Fix an integer $`r\ge2`$. On the row set take the graph joining two rows when they have a common column in the **host**. Its maximum degree is at most six. For each connected nonempty row set $S$ of size at most $r$, use the positive test
```math
[\,|\Gamma_X(S)|\ge |S|\,],
```
where the neighborhood uses the active input $X$. Each test accepts all yes words. At most $`3|S|`$ incident flags and that many column indicators suffice. Form each indicator by OR and count by updating unary thresholds using one AND and one OR per entry. Size including one gate to join another test is at most $`c r^2`$ for an absolute $c$, say $`c=32`$.

There are at most $`h36^r`$ tests. A connected set of size $a$ has a rooted spanning tree whose traversal is a walk of length $`2(a-1)`$ in the host row graph and visits exactly that set. Sum the walk bound from one to $r$. For $`s\ge c r^2`$ group the tests into
```math
B=\left\lceil\frac{h36^r}{\lfloor s/(c r^2)\rfloor}\right\rceil
```
or fewer conjunctions. Each conjunction is an admissible single test. By (1), the probability of any failure under $Z$ is at most $`B\epsilon`$.

Here is the weight consequence. A no graph has a nonempty Hall-deficient row set. For completeness take a maximum matching and start at the unmatched rows. From reached rows follow nonmatching edges and from reached columns follow their matched edges. No reached column can be unmatched, since flipping the path to it would increase the matching. The reached rows contain all the matched mates of reached columns and also an unmatched row. All their neighbors were reached, so they are deficient.

Choose an inclusion-minimal deficient set $S$ of size $a$. It is connected in the host row graph since otherwise the component neighborhoods are disjoint and some component is deficient. If all grouped tests pass then $`a\ge r+1`$. There are exactly $`a-1`$ neighbors, by removing a row and using minimality. Every neighbor sees at least two members of $S$, since removing a sole incident row would leave deficiency. Outside $S$ every row has at least one present edge by the singleton tests. Consequently
```math
|X|\ge 2(a-1)+h-a=h+a-2\ge h+r-1 . \qquad (2)
```
On failures the deficit from $h$ is at most the number of isolated rows, of expectation at most $`h\epsilon`$ by their separate tests. Hence
```math
\mathbb E|Z|-h\ge(r-1)(1-B\epsilon)-h\epsilon . \qquad (3)
```
The earlier [bottom nullity upper bound](https://github.com/amcnamara/research-complexity/blob/e59ae9c3fac24cc6c83edc5fe6816f89103a1c5e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md) and [review](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-bottom/review.md) give another test at sufficiently large polynomial prices. With no isolate and $`|X|\le h+D`$ the nullity is at most $D$. The connected-set argument uses the degree bound to allow arbitrarily small positive price exponents and a gap as large as $`1/N`$. It also works at any fixed degree by changing six.

## Total cost at native length

Write $`\sigma=\mathbb E|Y|-h`$ for expected active slack. With flag multiplicities $`b_e\ge1`$ the actual no-minus-yes increase in expected native weight is
```math
\Delta=\mathbb E|Z|-\mathbb E|Y|+ \sum_e(b_e-1)(\Pr[Z_e=1]-\Pr[Y_e=1]).
```
The constants cancel **within this component**. The last sum is at least $`-(N-m)\epsilon`$ by (1) on wires. Thus
```math
\Delta\ge (r-1)(1-B\epsilon)-N\epsilon-\sigma . \qquad (4)
```
This bound ignores neither the repetitions nor an unbounded number of random projections. First average (4) over the common index law for this pair. Each intervening native link loses at most $`N\epsilon`$ in expected weight. Adding across the entire list telescopes with total increase at most $N$. Let $`\bar\sigma`$ denote the average slack over forward links and their components and bound all $B$ by $`B_*`$ obtained by replacing $h$ by $N$. Then
```math
K\big((r-1)(1-B_*\epsilon)-2N\epsilon-\bar\sigma\big)\le N. \qquad (5)
```
The retained history need not be readable by a test. The available tests may differ in the componentwise hypothesis.

In particular let $`s=\lfloor N^A\rfloor`$, $`\epsilon=N^{-J}`$ for **any fixed** $`A\gt0,\ J\ge1`$. With $`r=\lfloor A\log_2 N/(2\log_2 36)\rfloor`$ we have $`B_*\epsilon=o(1)`$. An active minterm has exactly $h$ flags. Thus
```math
K=O_A(N/\log N)
```
for minterms, for $`\bar\sigma=o(\log N)`$, and more generally for $`\bar\sigma\le(1-\delta)(r-1)`$ with a fixed $`\delta\gt0`$ allowing the constant to depend on $`\delta`$. The same conclusion holds with $`N\epsilon=o(\log N)`$ at these prices. All logarithms are binary. This is a ceiling on this source of alternating lists. It gives no upper bound on the length obtainable by other laws.

One may also mark only a fraction of the forward components and require the Hall tests just there. Use (1) on **wires** for the others. If a fixed positive fraction of the joint mass over uniform links and their components is marked and their conditional average slack is $`o(\log N)`$, the same order follows by using (4) on that mass and the wire bound elsewhere. More generally the error $`B\epsilon`$ in (3) can be replaced by the actual probability of a deficient set of size at most $r$, with the isolated-row charge still counted separately.
