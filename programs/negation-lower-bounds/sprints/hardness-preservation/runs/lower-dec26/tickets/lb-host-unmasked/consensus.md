# Independent local choices with one underlying word

**HOST · family · conditional upper bound.** In [the added layer](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#common-target-and-price), retain only clauses that are ORs of positive input variables. The output has the form

```math
\bigvee_{\text{terms}}\space
\bigwedge_{\text{requirements}}\space
\bigvee_{\text{alternatives}}\space
\bigwedge_{\text{clauses}}\space
\bigvee_{v\text{ in the clause}} x_v.
```

Here and below a constant is allowed, and every connective is expanded into binary gates for the price. There are no supplied signals. In particular there is no call to an ordinary circuit or a clipped seed answer inside these five layers.

Let $`L=\log_2 n`$, $`\ell=\log_2 L`$ and $m$ be the least prime at least $`L^2\ell^3`$. Use the [actual monotone seed](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#common-target-and-price) $h$. The construction works for any monotone function of these $m$ bits under the following hypothesis.

**Signed source premise.** For each $`0\le p\le m`$, on inputs of weight exactly $p$, $h$ agrees with an OR of CNFs in **signed** input literals, of total description length at most $`n^A`$. Use one fixed $A$ for all weights and sufficiently large lengths. Away from the specified weight the formula can be arbitrary. An ordinary depth-three OR of CNFs for the seed on the whole cube would suffice. Ordinary polynomial size at unrestricted depth does not supply such formulas by any argument here.

Then all odd cuts $`G_i=[2r+h\ge 2i+1]`$ of one rank have the displayed positive form at one polynomial price, with

```math
D=\left\lfloor\sqrt{L/\ell^5}\right\rfloor,\qquad
r(X)=\left\lfloor\frac{|X|}{D+1}\right\rfloor,\qquad
u=\lfloor m/(D+1)\rfloor=o(m).
```

Even cuts are ordinary positive thresholds. We also implement those and all threshold terms used within the odd cuts in the raw form below. No constraint on arbitrary competing even cuts is used.

## A label and two scales of subsets

Put $`b=\lfloor L\rfloor`$, $`g=\lceil\sqrt{m/b}\rceil`$. Cut the positions into chunks of $b$ consecutive positions, with at most the last shorter. Form groups of at most $g$ chunks. Use consecutive batches of $g$, leaving at most one short batch. There are at most $g$ groups.

Assign each position $v$ a string $`\alpha_v`$ of

```math
a=\lceil 2D\log_2(m+1)\rceil+1
```

bits such that no nonempty set of at most $2D$ positions has zero bitwise sum modulo two. Such labels exist. Take independent uniform strings. Each fixed nonempty sum is uniform by conditioning on all but one summand. There are at most $`(m+1)^{2D}`$ sets to avoid, so their total failure probability is at most $`1/2`$. Fix successful strings once and for all weights and queries at this length.

Write $`\sigma(Z)`$ for the sum of the labels in $Z$ and $`t(Z)=(|Z|,\sigma(Z))`$. Totals combine by integer addition and strings by bitwise addition modulo two. All calculations with labels are used to **select wires at construction time**. No data gate computes a parity.

One elementary fact will synchronize the choices. If two sets of size $q$ have the same label and are both contained in a set of size at most $`q+D`$, each differs from the other by at most $D$ deletions. Their symmetric difference has size at most $2D$ and label zero. They are equal.

This is constant-weight coding. Compare [Graham and Sloane, Theorem 4, p. 38](https://fanchunggraham.ucsd.edu/ron/papers/80_05_constant_weight.pdf#page=2) and [BAND's power sums](https://github.com/amcnamara/research-complexity/blob/4ae0de811a5311caaa00a8a4a2ac81d592da6459/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/advice.md#sharp-leading-term-with-free-monotone-maps). There the direct enumeration can have exponential gate cost. [BAND's polynomial decoder](https://github.com/amcnamara/research-complexity/blob/4ae0de811a5311caaa00a8a4a2ac81d592da6459/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/buckets.md#removing-simultaneous-errors) uses repeated predictions and a supplied signed evaluation. Here the extra partition into chunks lets one recover each requested sign with exactly three positive layers. The labels need only the elementary existence argument above.

## Each group request is an OR of positive CNFs

Fix $p$. A term specifies a pair $`(q_H,s_H)`$ per group $H$, with $`0\le q_H\le |H|`$, $`s_H`$ an $a$-bit string and $`\sum_H q_H=p`$. On input $Y$ a candidate in $H$ means a set $`Z\subseteq Y\cap H`$ with $`t(Z)=(q_H,s_H)`$. A request asks whether there exists a candidate, optionally requiring that a designated bit be in it or that the bit be absent from it.

For each request, independently OR over tuples of chunk pairs adding to the specified pair in the group. Within one alternative, for each chunk $K$ require that $`Y\cap K`$ contain a subset with the chosen pair and satisfying the optional bit test if that bit belongs to $K$. This is an increasing predicate on the **raw positive variables** of $K$, even when the request specifies absence from the subset. For every losing $`W\subseteq K`$ include the raw clause on $`K\setminus W`$. The resulting CNF is exact because failure is downward closed. Conjoin these CNFs inside the alternative. Union of the chosen subsets is a candidate, and conversely every candidate induces an accepting tuple. This proves the request specification on the entire cube.

Every term requires a candidate in each group. When the guards pass and $`|Y|\le p+D`$, for every group $H$ we have

```math
0\le |Y\cap H|-q_H\le |Y|-p\le D .
```

Thus each group has exactly one candidate. Write $Z$ for their union. All sign requests now answer according to the **same** $`Z\subseteq Y`$, $`|Z|=p`$, however the independent ORs make their choices. This holds also at a label tuple fixed before the input is known and never realized at any other word.

## From signed CNFs to odd cuts

Take the source at $p$. Make one term per tuple of group pairs and per source CNF. Include the group guards. For each signed clause in that CNF, make a requirement by taking the OR of the corresponding sign requests in their respective groups. Their OR layers merge. No other gate is needed between the alternatives and the term's AND. Call the OR of these terms $`B_p`$.

* Below $p$ a group guard must fail.
* At $p$ choose the group pairs of the input itself. All guards pass and all signs are exact. Conversely every successful choice at this weight must give that same input. Thus $`B_p=h`$ here.
* At weights $p$ through $`p+D`$, any accepting term supplies $Z$ as above satisfying its signed CNF. By the source promise at $p$ we have $`h(Z)=1`$, so $`h(Y)=1`$. No promise at the heavier weight is invoked.

For $`s=i(D+1)`$ output

```math
[|Y|\ge s+D+1]\ \lor\space
\bigvee_{p=s}^{\min(m,s+D)}B_p(Y).
```

Inside the interval, a true word uses its actual weight. All terms reject a false word. Outside, the answer is zero below and one above. This is precisely $`G_i`$. For a raw weight threshold at $j$, omit the signed CNFs and just OR the group guards over tuples of total $j$. Any $j$-subset is enough, even far above the interval. This implements the extra upper threshold and every even cut $`[r\ge i]`$. Out-of-range thresholds use constants.

## One price and many implicit profiles

There are at most $`P=(m+1)2^a`$ possible pairs in any one chunk or group. There are at most $`P^g`$ outer tuples per weight and $`P^g`$ alternatives per group request. Each chunk CNF costs $`O((b+1)2^b)`$ binary gates. If $S$ is the maximum source description length, a bound for the entire table, paying even for separate occurrences, is

```math
(S+1)m^{O(1)}2^b P^{2g}.
```

Indeed $`g=O(\sqrt L\,\ell^{3/2})`$ and $`g\log_2 P=O(g(D+1)\ell)=O(L)`$. The count covers bottom clauses, all the choices, the guards, outer wiring, weight tests and all addresses. Common subexpressions may instead be paid for once. Signed formulas presented as polynomial-size depth-three DAGs can be expanded at polynomial cost at this fixed depth.

One term can serve **superpolynomially many distinct arrays of chunk counts** on genuine seed yes inputs. Fix the identity image of size $`k=\Theta(\sqrt m)`$. At least $`\lfloor m/b\rfloor-k=\Omega(m/L)`$ full chunks miss it. Pair up these chunks, choosing a designated bit of exactly one chunk per pair, independently. Take the union with the identity image and no other positions. The words are true, have the same weight $p$, and have $`2^{\Omega(m/L)}`$ distinct chunk count arrays. On each such word all accepting group requests of the guards force the actual chunk counts, since the word has weight $p$. The number of tuples of group labels is only $`2^{O(L)}`$. Thus some **one conjunction of guards** supports $`2^{\Omega(m/L)}`$ different arrays, unconditionally. With the signed source premise, pigeonhole also over its CNFs to obtain the same conclusion for one actual odd term at the rank of this weight. Here $`m/L=\Theta(L\ell^3)`$. No gate list contains all these joint arrays. The number of local alternatives at each requirement is included in the price.

## Checks and scope

[Consensus.lean](Consensus.lean) proves that a local test extends under the guards and that independent existential choices give one common tuple under uniqueness. It also checks the two size inequalities and the conversion to an odd cut. The largest axiom list is `propext`, `Classical.choice` and `Quot.sound`. Label existence, conversion to clauses, the price and the application to the seed are hand arguments.

Run `python3 -B consensus.py`. [The finite controls](consensus.py) use affine images of four and five points in fields of sizes seven and eleven, with $`D=1,2`$ respectively. Short test labels have only the entire group as a nonempty dependence there. They allow collisions outside the prescribed distance. A signed source splits on two exact bits, uses positive clauses for each cofactor and includes a spurious contradictory CNF. Local requests are expanded into literal raw clauses. Across both controls there are 58512 request checks, 42048 enabled group combinations in the tested range, and 8704 whole-cube odd comparisons. Thirteen group cases **beyond** the promised excess admit contradictory sign answers. If all other guards pass as well, the upper threshold already accepts there. These small tests do not establish the source premise at growing lengths.
