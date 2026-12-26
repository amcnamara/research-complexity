# A rank stable under the counting game would already give logarithmic bands

Write $`N=\binom V2`$, $`R=\log_2 N`$, $`K=\lfloor N/R\rfloor`$. Compare graphs of order $V$ by [the bijective pebble game](controls.md) using $`\lfloor V/16384000\rfloor`$ pebble pairs. For any function $F$ on labelled graphs let $`\bar F(x)`$ be its mean on a uniform vertex relabelling of $x$. Call a pair equivalent when the second player wins the game starting empty.

The following three assertions are equivalent, allowing different fixed constants and polynomial degrees.

1. [Logarithmic matching bands](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md) have polynomial positive circuits.
2. The [global logarithmic mean gain](scale.md) at length $K$ holds if the intervening tests are restricted to positive circuits of the given price with $`\bar F(x)=\bar F(y)`$ on every equivalent pair. Forward tests remain unrestricted within their price on **every** component.
3. There are [common ranks](rank.md) with $`L=O(N/R)`$ values, polynomial positive cuts and polynomial positive tests separately on each projection and level, such that for **some** fixed $`\delta\gt0`$, on every equivalent pair
```math
|\bar r(x)-\bar r(y)|=O(V^{1-\delta}). \qquad (31)
```

Thus even a power saving from the **number of vertices** in the variation of the orbit mean suffices. This permits exceptional cuts and quite different labelled values. The unrestricted rank from mere list exclusion has no such guarantee.

## What the game tests see

Equivalent graphs have the same number of edges. With two pairs one can retain any first vertex and check its degree by the next bijection, so the first bijection pairs equal degrees. With three pairs one can moreover retain a vertex and any chosen neighbour and check the latter's degree. Thus the first bijection even pairs vertices with equal multisets of neighbour degrees. Compare [the earlier labelled degree-list construction](https://github.com/amcnamara/research-complexity/blob/7f01d61be8768e1849c3a9ac2d8af9bce11d7778/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees/lists.md). That result concerns readers of one given circuit and counts of errors. Here we compare the orbit means of tests of native laws.

Every wire is allowed in 2 since its mean is edge density. The [bound (10) from bands](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#from-bands-to-the-actual-marginals) uses only these intervening tests. It gives $`D_K\ge Ke(1-\epsilon)-(2K-1)N\epsilon`$ for $`e=\lfloor c\log_2 N\rfloor`$, with all repetitions and pins counted. Thus 1 implies 2. In fact one could use just exactly invariant positive tests at the middle by summing the $N$ ordinary native weight cuts at polynomial price. And 1 implies 3 by the [weight-dependent rank](rank.md#when-the-common-rank-only-uses-weight), with no variation at all.

Suppose 2 holds with constants $`A,J,\gamma`$. For a given $m$-flag host and two weights $`a,a+d`$ with $`0\le d\le c'\log_2 m`$, take [the array construction](routing.md) at length $K$. Set $`c'`$ sufficiently small both for (29) and for $`d\lt\gamma R`$. Relabel uniformly, incorporating the permutation in the forward index. If any yes and no laws at these weights had $`\Delta_s\le N^{-J}`$ at $`s=\lfloor N^A\rfloor`$, (28) would give the forward comparisons at exactly that price and error. The coupling of the **actual** middle marginals gives zero intervening drop for all the tests in 2. Formula (30) contradicts 2.

Throughout, absence of such a pair gives the desired positive separator by [the finite vote bound (11)](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#recovering-positive-separators), since $N$ and inverse tolerance are polynomial in $m$. The chosen constants do not depend on $a$ or the host. For a heavier yes use its weight threshold. AND for each yes weight over no weights of the band, then OR over yes weights. The same cited argument reduces inessential positions to the essential case by the fixed cubic restriction with at most $`189m`$ flags. This proves 1.

## Many forward pairs between control changes

Here is how to allow a large variation in (31). Fix an integer $`p\gt4`$. Write
```math
b=m^4,\quad q=m^{p-4},\quad M=qb=m^p,\quad
V=2048M,\quad N=\binom V2 .
```
Use the same $`M\times M`$ array of physical edges and one selector part of $M$ vertices. Divide each row into $q$ consecutive sections of $b$ positions. The controls, with $`n=M`$, specify the selected row and **one independent injection per section** of the $m$ flags and one enabling bit. Use the construction of [the routing proof](routing.md#routing-an-arbitrary-injection) separately per section, with $`B=m^2`$ buckets. Eight choices suffice for sets up to $`m+1`$ since the union bound now has base at most $`\mathrm e^2(m+1)^6/m^{10}`$. The bit count is at most
```math
\lceil\log_2 M\rceil+
q\left(B\lceil\log_2 b\rceil+(m+1)\lceil\log_2 B\rceil\right)\le M
```
eventually. We choose deterministic representatives and defaults given the injections.

Use the address, bucket and matching row parts of (28) in each section. Add a row with just the enabling flag, giving this flag its own matching column. Add a dummy option to each of these $`h+1`$ row parts. Add one further part with $q$ options choosing the section. Its option $j$ permits precisely the real choices in the row parts of $j$, and precisely the dummies in the row parts of every other section. Dummies have all other cross-part edges, and sections have no mutual restrictions. The selector is common. There are
```math
P=2M+2+M+q(B+h+1)
```
parts including controls. Besides the $`512M`$ control vertices, the parts have at most
```math
M+q+2M+q(B+8b+(m+1)B+h+1)
```
vertices. This fits below $`V/2`$ in total for large $m$. Add $`V/2-P`$ universal fillers on the main block and isolate the rest, exactly as before. Each prescription has one common high pin count $C$ outside the $`M^2`$ array, with $`N-M^2-C`$ remaining low pins. The only variable pins across prescriptions see equally sized parity classes. The equivalence for a fixed whole array follows on the whole graph by the same control proof. With $`E_j,x_j`$ the enabling bit and flag word in section $j$ of the selected row, a full transversal exists exactly for
```math
\bigvee_{j=1}^q(E_j\land g(x_j)). \qquad (32)
```
Indeed unselected sections can use all idle and unused choices. The selected section has precisely the original conditions with the additional demanded flag. This argument applies to every assignment on the entire array.

Use $q$ forward pairs in one batch. Draw independent yes and no words in every section. At pair $j$ use the no words before $j$, the yes words after $j$, and the two respective words at $j$. Enable precisely the first $j$ sections. Going from the no at $j$ to the yes at $`j+1`$ simply raises one physical edge. In a forward component freeze the other words, injections, additional ones and inactive rows, with a common index law. Then (32) on **all** inputs of the $m$ remaining flags equals matching, and every flag has one distinct representative. The gap is exactly the original gap. No preservation under conditioning the tested pair is assumed.

For a total of $T$ batches, cycle the selected row. Within each selected section use a uniform injection and uniform additional ones as in (29). In section $j$ put $`s_j=[j=1]`$ and $`d_j=d+1-s_j`$. After $l$ previous visits of this row set $`l d_j`$ additional positions high, independently, among the $`b-m-1`$ unused positions of that section. At the start and end of this batch the section is uniform at the respective weights
```math
a+s_j+l d_j,\qquad a+s_j+(l+1)d_j .
```
This uses symmetry of the injection including the enabling bit. Within the batch the injection and additional positions stay unchanged. Unselected rows use the independent uniform sections prescribed by their own visit counts. Thus at a batch boundary the two whole array laws are identical, with independent fixed-weight sections. Couple them equal, then sample the prescriptions conditionally on that array. The native graphs on this link are equivalent. This is the only place the game is used. All the couplings are compatible by composition on their common marginals.

Take $`T=\lceil cN/(qR)\rceil`$ for any fixed $`c\gt0`$. The sufficient capacity condition
```math
\lceil T/M\rceil(d+1)\le b-m-1
```
holds whenever $`0\le d\le c'\log_2 m`$ with $`c'\gt0`$ sufficiently small. Indeed $`N\le 2^{21}M^2`$ and $`R\ge 2p\log_2 m`$, so $`\lceil T/M\rceil\le c2^{21}b/R+2`$. There are $`Tq`$ pairs and their endpoint gain is $`T(qd+q-1)`$ counting all controls. The expected number of uses per array position as a **matching** flag is $`\Theta_{c,p}(m/\log m)`$ under cyclic visits. Each batch still occupies $`q(m+1)`$ disjoint positions at that time. The same pool supports many batches.

## How much the common rank must change

Assume the rank conditions except possibly (31), with $`L\le C_0 N/R`$ available values and price $s_0$. Suppose a source pair has directed drop at most $`\epsilon=N^{-2}`$ at price $`3s_0+2`$. Relabel the entire experiment by a common uniform permutation. By summing [(25)](rank.md#ranks-exclude-lists-at-the-same-length) over all cuts from 1 through $L$, the mean rank of a forward no exceeds that of its yes by at least $`1-L\epsilon`$. Here the left sum includes the certain cut at zero and the right includes the empty cut at $L$. Within a batch no rank is lost between pairs by monotonicity. If $`X_i,Y_{i+1}`$ are the coupled graphs before relabelling across boundary $i$, then
```math
\sum_{i=1}^{T-1}
\mathbb E[\bar r(X_i)-\bar r(Y_{i+1})]
\ \ge\ Tq(1-L\epsilon)-(L-1). \qquad (33)
```
This is a necessary loss averaged on the actual coupled laws.

Choose $`c\gt 4(C_0+1)`$. The right hand side is at least $`Tq/2`$ eventually. Under (31) choose $`p\gt\max(4,4/\delta)`$. Then $`V^{1-\delta}=o(q)`$. This contradicts (33), excluding the source laws. The vote argument above applies again with price and inverse error polynomial in $m$ for this fixed $p$. This proves 3 implies 1.

The same calculation only needs an upper bound on average boundary loss strictly below $q$ by a fixed fraction, with a corresponding choice of $c$. Conversely if bands fail, every successful common rank has to exhibit losses of order at least $q$ in these experiments for arbitrarily large orders, for **every** fixed integer $`p\gt4`$. Indeed otherwise the exclusion of all hard source pairs at sufficiently small fixed $`c'`$ would give bands as above. The necessity is conditional on the failure of bands.

## Limit of the construction

On the original labelled graphs even one batch boundary has a polynomial positive test of drop one. Decode (32) as in [the one-section test](routing.md#a-positive-test-catching-the-change) and complement on the common native layer there. Relabelling preserves the game comparison. It supplies no proof of the inequalities against all positive circuits. In particular the actual criterion needs the forward comparisons and the intervening comparisons on those very same laws. Providing a game equivalence for each whole array leaves exactly the indicated restriction on the comparison.
