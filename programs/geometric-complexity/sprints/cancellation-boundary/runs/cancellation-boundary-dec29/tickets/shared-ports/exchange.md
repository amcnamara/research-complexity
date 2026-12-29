# How many matching tables cover the third interaction?

**Candidate for the third obligation.** For $r$ disjoint triples the exact minimum is $2^r$ alternatives, even with unlimited sharing inside a graph and complete redesign between alternatives. This still holds below uniform absolute error $1/2$. At error proportional to $r$ the optimum exponent follows from the diameter of a binary family. The price here is the number of terms of an outer maximum evaluated on the **same boundary table**. Querying only an optimized value changes the problem.

## The table and the allowed witnesses

In the [mixed projection at the starting revision](https://github.com/amcnamara/research-complexity/blob/f912ae246ad7765b88905ca8f86444903dc6d1a4/programs/geometric-complexity/sprints/cancellation-boundary/EXPERIMENT.md#the-intermediate-experiment) take $m$ the least positive multiple of four at least $r$. Use only the first $r$ triples. Write $z$ for their $3r$ own-exit flags and $s_i$ for the sum in triple $i$. Every pattern is possible by giving each row its own exit or another exit as prescribed and using no matching edges. Use bit price $-3$, own-exit prices $-1$ and interaction prices $2$ on these triples, zero elsewhere. Maximizing over the bits at fixed flags gives

```math
F(z)=\sum_{i=1}^r\big(\max(0,2s_i-3)-s_i\big)
=-\#\{i:0\lt s_i\lt 3\}.
```

This is also the negative minimum number of disagreements with one bit per triple. Replacing products by XOR and singles gives exactly the same test since $2xy-x-y=-(x\oplus y)$. A constant number of bits per coefficient suffices on the fixed list of $O(m^2)$ coordinates.

An alternative is any finite loopless weighted multigraph with distinct terminal vertices, one per flag in any order and with either polarity. Each flag prescribes saturation or non-saturation of its vertex. Any other vertex is free, required covered, or required uncovered throughout. Maximize the sum of fixed signed real edge scores plus any affine function of the flags. An infeasible entry has value $-\infty$. Parallel edges, shared auxiliaries, graph size, preprocessing, coefficients and all ties are free. The entire list is fixed before seeing the flags. Write $G$ for the pointwise maximum of $L$ such tables. There is no random choice or averaging. The same proof works for any tables having the simultaneous exchange property below.

**Control with two flags.** Any four real numbers have form $b+lu+rv+\Delta uv$. Use terminal-private edges priced $l+w,r+w$ with $w=\min(0,\Delta)$, edges to one shared auxiliary priced $l,r$, and a terminal-terminal edge priced $l+r+\Delta$. Add $b$. At joint saturation the best two separate edges pay $l+r+w$ and the direct edge supplies the desired total. Singletons and the empty input have their required prices. Thus one graph suffices for a sum on disjoint pairs, including negative interactions, joint ties and degeneracy. A whole pair can change along just one path.

## Crossing paths can split every changed triple at once

Pick two maximizing matchings of the same alternative, one at each of two constant-on-triples words $X,Y$. Keep common edges fixed. Their symmetric difference consists of alternating paths and even cycles. The changed terminals are path endpoints because their saturations differ. The other endpoints are free auxiliaries. Hence the changed terminals are partitioned into singletons and pairs by the paths meeting them as endpoints. Switch any subset of those paths between the two matchings. This preserves feasibility at the switched flags and the sum of scores, including affine terms. Internal vertices keep their saturation. Consequently the sum of the two table values after switching is at least the original sum.

Construct a multigraph with one vertex per changed triple and one extra vertex $a$ to receive singleton ends. Put one edge per part of the partition, joining its triples or joining a singleton to $a$. Same-triple pairs give loops counted twice. Each triple has degree three. Add a temporary edge from each triple to $a$. All degrees are now even, and the graph is connected when any triple changes. Follow an Euler tour from $a$ coloring successive edges alternately. The possible color mismatch at the join of the tour occurs only at $a$. Every triple has two incidences of each color. Deleting the temporary edges leaves both colors at each triple. Switch exactly the paths of one color.

If the two underlying binary words differ at $d$ places, **both** switched words have value $-d$ under $F$. The proof permits a path to cross many triples internally. Its endpoints alone determine its part. This also explains why a local argument that requires a path to stay in its own triple would be too strong.

## The resulting diameter and the error tradeoff

Suppose $F-\alpha\le G\le F+\beta$ everywhere with $\alpha,\beta\ge0$. Assign each constant-on-triples word to any winning alternative. Two words assigned together give

```math
-2\alpha\ \le\ G(X)+G(Y)\ \le\ G(X')+G(Y')\ \le\ -2d+2\beta,
```

where primes denote the switched words. The middle inequality uses the common winning graph at the two original words and only an upper bound on it at the switched words. Thus each assigned binary family has diameter at most $D=\lfloor\alpha+\beta\rfloor$. In particular $D=0$ forces $L\ge 2^r$.

For $D\lt r$ put $B(n,e)=\sum_{j=0}^{e}\binom{n}{j}$. By [Kleitman's diameter theorem, as stated by Huang, Klurman and Pohoata, Theorem 1.1](https://arxiv.org/pdf/1812.05989v1#page=1),

```math
L\ \ge\ \frac{2^r}{A(r,D)},\qquad
A(r,2e)=B(r,e),\qquad A(r,2e+1)=2B(r-1,e).
```

The singleton case is immediate. This is sharp up to a factor $O(r+1)$ for all $D\lt r$. For one center bit use the terminal saturation convention that counts disagreements with the center. Join the three terminals in a triangle and give each its own private neighbor. Every edge costs one unit of score. With $s$ disagreements the graph pays $-\lceil s/2\rceil$. The loss against the target is two precisely on the opposite uniform triple and zero otherwise. The two possible centers give equality by taking a maximum. Independent centers on $r$ triples therefore attain the exact count $2^r$.

For $D=2e$, take centers of radius-$e$ balls covering the binary cube. Given arbitrary flags, extend the uniform triples to an arbitrary binary word, ignoring the mixed triples. Some center loses at most $2e$. For $D=2e+1$, spend one unit of loss on one triple by making its table constantly $-1$ with zero-price private edges. Cover the remaining coordinates at radius $e$. In either case add $\beta$ to each graph. This gives the stated error band. Each graph uses at most $6r$ vertices, $6r$ edges and a constant. Random independent translates of the indicated ball or double ball leave fewer than one uncovered word in expectation after $\lceil(r\log 2+1)2^r/A(r,D)\rceil$ draws, using natural logarithms. This proves existence of a deterministic list. For symmetric error at least $r/2$ one constant $-r/2$ suffices. At $1/2$ the first drop to $2^{r-1}$ is exact by ignoring one triple with this shift.

## Scope, attribution and replay

* [Kazda, Kolmogorov and Rolínek, Lemma 59 and proof](https://arxiv.org/pdf/1602.03124v6#page=29) already pair deleted terminals by alternating paths for matching-realizable even delta-matroids. [McQuillan, Theorem 6 and `1.4](https://arxiv.org/pdf/1301.2880v1#page=5) gives the ternary windability inequality for nonnegative counting weights and discusses simultaneous exchanges. Its exponential-weight limit already explains the local obstruction. The weighted switched-pair argument here is direct. The [earlier project comparison](https://github.com/amcnamara/research-complexity/blob/f912ae246ad7765b88905ca8f86444903dc6d1a4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-exchanges/result.md#source-boundaries-and-priority) counts paths between occurrences of edge names. Here only terminal saturations are observed.
* The deductions under test are the simultaneous loss on every changed triple, its conversion to a diameter bound for a maximum of alternatives and the near-matching cover. Priority remains open. The exact lower bound uses no external diameter estimate.
* Run `python3 -B exchange.py` from this directory. The [finite test](exchange.py) checks all $4,76,2620,140152$ partitions for one through four changed triples by direct color search. Of these, $139896$ cross blocks at order four. It checks $625$ two-flag tables, a signed overlapping graph including mandatory coverage and ties, and all $512$ inputs of the three-triple two-center example at error one. These checks do not verify the general proof.
* Revealing a different set of flags or attaching their values to arbitrary edges changes the exchange property. In particular a lifting identity supplies no table witness by itself. Adding support functions corresponds to Minkowski addition. Substituting pointwise addition on fixed flag fibers would require its own proof.
