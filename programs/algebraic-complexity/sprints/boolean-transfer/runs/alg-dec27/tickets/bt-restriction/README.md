# One coordinate restriction for nine fixed matrix sums

**Yes.** Condition on nonzero boundary vectors. With probability tending to one, a single read-once substitution of constants and positive variables makes all nine formal polynomials equal to the same unweighted grid polynomial. The target has side $`m=\lfloor n/3\rfloor`$ and alphabet $`q=n^{1-o(1)}`$. On the entire Boolean cube the nine outputs therefore coincide with grid parity. The restriction depends on the sampled queries. It uses no information about the subsequent input.

More precisely, put

```math
 p=(2^w-1)^{-9},\quad
 L=\left\lceil (16\ln n/p)^{1/4}\right\rceil,\quad
 q=\left\lfloor n/L\right\rfloor,\quad
 H=\left\lceil 16\ln n/p^2\right\rceil .
 \qquad (1)
```

We use sufficiently large even $n$ and the width of [bt-interleaved](../bt-interleaved/README.md) at `f93fa022e9116c6b7d104d0dca7f43dc9ce8f155`. Only $`w=\Theta(\sqrt{\log n})`$ is needed. The failure probability conditional on any fixed orders and nonzero boundaries is at most

```math
 m^2 q^4 e^{-pL^4} +4m^2 q L e^{-Hp^2}
 \le n^{-10}+4n^{-13}.
 \qquad (2)
```

Indeed $`p=n^{-o(1)}`$, so $`H=n^{o(1)}\le n`$ eventually. The ceiling on $L$ and the floor on $q$ do not affect the stated scale. For a fixed small alphabet the [matching control](#no-side-loss-for-a-small-alphabet) keeps the entire side $n$.

## Formal statement

Let $`G_s`$ denote the ordinary square grid on $`s\times s`$ vertices. An assignment chooses one label per edge, and $`a_v`$ denotes its tuple of incident labels at site $v$ in a fixed order. Write $`[k]=\{0,\ldots,k-1\}`$. Over $`\mathbb F_2`$ define

```math
 Z_{s,k}(X)=\sum_{a\in[k]^{E(G_s)}}\prod_{v\in V(G_s)} X_{v,a_v}.
```

There is one independent variable per site and tuple. On a binary input an assignment is a witness when all its selected bits are one. Checking edge codes and those entries verifies a witness of length $`2s(s-1)\lceil\log_2 k\rceil`$. The polynomial gives the parity of their count.

On $`G_n`$ with alphabet $n$ use physical variables $Y$. For $`1\le j\le9`$, the fixed observation has polynomial

```math
 F_j(Y)=\sum_{b\in[n]^{E(G_n)}} c_j(b)\prod_{v\in V(G_n)}Y_{v,b_v},
 \qquad
 c_j(b)=l_j\left(\prod_{v\text{ in order }\pi_j} A_{j,v}(b_v)\right)r_j .
 \qquad (3)
```

Each permutation uses every vertex once. The tuple matrices are independent uniform invertible $`w\times w`$ matrices over the binary field, independent of the orders and boundary vectors. The nine left rows and nine right columns are nonzero under the conditioning. The probability argument holds for any fixed choices of these vectors and permutations made independently of the matrices, including incompatible orders.

The map $`\rho`$ assigns each physical input coordinate either $0$, $1$ or one unnegated logical coordinate. Every logical coordinate appears **exactly once** in this list. With the probability in (2) as an upper bound on failure, for all nine indices simultaneously,

```math
 \rho(F_j)=Z_{m,q}(X) \qquad\text{in }\mathbb F_2[X].
 \qquad (4)
```

This is an equality of formal sums even before imposing Boolean relations. See [band spans and table weights](bands.md) and [costs, limits and source comparisons](costs.md).

## Prescribing all nine transitions at a site

Designate the sites used by the construction below. Every other site permits exactly the all-zero tuple. First reveal the matrices for those unused sites at that tuple. For each order prescribe a nonzero incoming and outgoing row at every vertex, connecting the initial row to a final row having inner product one with its column.

To see feasibility, follow the prescribed unused factors before the first used site. Choose arbitrary nonzero outputs at used sites before the last, propagating through the unused factors in between. Pick any final row pairing to one with the nonzero column. Propagate it backwards through the unused tail to prescribe the output at the last used site. This works even with a single used site. All unused factors are invertible. Thus no conditions have been imposed on any matrix at any used site yet.

Call a tuple at a used site good if for **each** query its matrix takes the prescribed input row at that site to the prescribed output row. A uniform invertible matrix takes a fixed nonzero row uniformly to one of $`2^w-1`$ nonzero rows, by transitivity. Conditional on the prescriptions, goodness has probability $p$ independently for all distinct site-tuple pairs. Repeated use of a pair always has the same outcome. Every assignment visiting only good tuples at the used sites and the pinned tuples elsewhere has coefficient one in all nine sums, by following the respective paths.

## Four private indices per data site

Use the first $`3m`$ rows and columns of the physical grid. Partition this square into $`m^2`$ disjoint $`3\times3`$ tiles. Each logical vertex has one tile. Number both axes from zero with rows increasing south and columns increasing east. The data site for logical $`(i,j)`$ is exactly $`(3i+1,3j+1)`$. Every tile has the same orientation and its north, east, south and west ports encode the corresponding logical directions.

In the following local array, $D$ is the data site, $`R_i`$ is the relay in direction $i$ and $`B_i`$ is its private leaf.

```math
 \begin{matrix}
 B_W & R_N & B_N \\[0pt]
 R_W & D   & R_E \\[0pt]
 B_S & R_S & B_E
 \end{matrix}
```

No physical leaf needs to have degree one. We pin every incident edge except its edge to the named relay. The active edges are the four spokes from $D$ to the relays, one edge from each relay to its leaf, and the edge joining facing relays of adjacent tiles. All other edges have label zero. At a missing logical neighbor use the dummy external label zero. If a physical edge continues into unused padding, pin it to zero as well. Thus the data site has four spokes even at a logical corner.

Each wire between tiles carries its logical label $`x\in[q]`$. A spoke carries the physical symbol $`xL+t`$, encoding $x$ and a private tag $`t\in[L]`$. This fits because $`qL\le n`$. The spoke need not carry the same physical symbol as the wire.

**Data coordinates.** Pad each logical tuple with the dummy zeros. For every such tuple at a data site there are $`L^4`$ choices of tags, all giving distinct physical rows. Different logical tuples have disjoint sets of rows since integer division by $L$ recovers each label. The chance that any logical tuple lacks a good representative is at most the first term of (2). Fix one good representative per tuple, for example the lexicographically first. Substitute its logical variable at that coordinate and zero everywhere else in the data table.

**Relay coordinates.** For every encoded spoke symbol at a relay, require the external label to equal the decoded one, or restrict the decoded label to zero at a missing neighbor. Try the first $H$ values $y$ on the edge to the private leaf. For a fixed spoke symbol these give $H$ distinct relay rows and $H$ distinct leaf rows. Each trial needs both rows good, hence succeeds with probability $`p^2`$ independently across the $H$ trials. Different spoke symbols can reuse a leaf row. A union bound, without independence between symbols, gives the second term of (2). Fix one successful $y$ per required symbol. Set the corresponding relay rows to one and all other relay rows to zero.

**Leaf and padding coordinates.** Set to one the leaf rows for the values selected by their relay, taking the union in case of repetitions. Set all other leaf rows to zero. At each unused site give the all-zero row weight one and every other row zero. All incident pins are included at each table. Labels outside the spoke and external codes are excluded.

### Exactly one surviving extension

For any logical edge assignment the wires between tiles are determined. The data coordinates choose exactly one tagged tuple per tile. Its four tags force the spoke labels, and each relay now forces its leaf label. All leaf checks pass. Every other edge is pinned. Conversely a physical term surviving the zero substitutions reads a logical labeling on the joining wires. Each relay enforces its decoded label. The data site must use the unique selected representative of that logical tuple. The relay and leaf labels are then forced, even if several relay inputs use the same leaf value. This is a bijection **before** setting any logical input variables.

The surviving product of table entries is exactly the corresponding logical monomial. All nine coefficients are one by the prescribed transitions. This proves (4) and also shows that on Boolean inputs the lift preserves the integer witness count. Setting independent logical entries to arbitrary zeros or ones needs no additional consistency promise.

## No side loss for a small alphabet

Take a fixed perfect matching of $`G_n`$, for example horizontally paired columns. Prescribe the rows with every site used. For logical alphabet $b$ use $b$ ordinary physical labels on nonmatching edges. On each matching edge reserve a disjoint pool of $`\lfloor n/b\rfloor`$ candidates for each logical label, with pools local to that edge. For a candidate require goodness of **all** rows at both endpoints having that candidate and any permitted labels on the other edges.

The number of distinct rows in this test is at most $`2b^3`$. The success probability is at least $`p^{2b^3}`$, independently for different candidates on the edge because their tuple entries differ. The probability some pool has no successful candidate is at most

```math
 \tfrac12 n^2 b\exp\!\left(-\lfloor n/b\rfloor p^{2b^3}\right).
```

This tends to zero for every fixed $`b\ge2`$ and also if $`18wb^3\le(\log_2 n)/2`$. Select one successful code per logical label at each matching edge. Use the corresponding logical variable once on each encoded tuple and zero elsewhere. The encodings agree at the two ends and are injective. This gives (4) with $`Z_{n,b}`$. Its dependence on $`b^3`$ explains the use of private tags for a large alphabet.

## Trading some alphabet for a longer side

A second layout uses no leaves. In each $`3\times3`$ tile put four data sites at the corners and a relay at each side midpoint. These are a logical square of side two with its four edges subdivided once. Orient that square cyclically. Edges joining adjacent tiles run directly between facing corner sites. This gives the logical grid of side $`m'=2\lfloor n/3\rfloor`$. Pin the tile centers, padding and all other unused edges, revealing the pinned matrices before making the row prescriptions.

Each data vertex has exactly one outgoing subdivided edge. Carry its label $x$ as $`xL'+t`$ up to the relay and as $x$ from the relay to the receiver. Every other input to the data site uses its ordinary label. Here take

```math
 L'=\lceil16\ln(n)/p^2\rceil,\qquad q'=\lfloor n/L'\rfloor .
```

For one logical tuple, each tag has to make both its data row and its outgoing relay row good. For that tuple the trials are independent, each with probability $`p^2`$. Across tuples they may share a relay test. A union bound gives failure at most $`(m')^2(q')^4\exp(-L'p^2)\le n^{-10}`$. Select one successful tag per data tuple and enable the union of selected relay rows. Every such relay row checks that the incoming code decodes to the outgoing label. Thus each logical labeling still fixes the data rows and then the relay rows uniquely, and the same substitution works for every query. This layout keeps $`q'=n^{1-o(1)}`$ with a larger alphabet loss than (1).
