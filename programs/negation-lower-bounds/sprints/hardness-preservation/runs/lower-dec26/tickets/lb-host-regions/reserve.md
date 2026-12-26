# Locating many pivotal positions from a single regional predicate

**HOST · family · candidate lower bound.** An OR of products of arbitrary Boolean functions of disjoint regions cannot satisfy the two seed promises at polynomial price. Even allowing mixed clauses, at some one pivotal winner **every accepting term** must have exponentially large accepting rectangle covers across many cuts of its own partition. The proof bounds arbitrary predicates, without restrictions on rank, support inside a region or computation within one side of a cut.

## Target and model

Take the [Kardeş seed, v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6) and [CKR parameters and inclusion estimate, v2, Lemma 2.5 and proof of Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=7). Let $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$. Thus

```math
 k=\Theta(\sqrt m),\qquad c=\Theta(k/\lambda),\qquad
 m^c\le 2^{k/2},\qquad d=\lfloor c/2\rfloor.
```

The increasing seed $h$ tests containment of a witness, an image on $`1,\ldots,k`$ of a polynomial of degree below $c$ over the field of order $m$, with at least $`\lceil k/2\rceil`$ distinct values. Use [the original promises](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md) at each integer $`m/32\le p\le m/16`$.

* Accept every $p$-set with $`h(X)=1`$ and $`h(X\setminus\{v\})=0`$ for some $`v\in X`$.
* Reject every $p$-set $Y$ with $`h(Y)=0`$ missing at most $`a=\lceil 2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ positions of some witness.

These weights include anchors. Consecutive anchor ratios are $`1+O(L/k)`$ starting at $`2k=o(m)`$, so the first anchor reaching $`m/32`$ belongs to this interval eventually. The answers outside the promises are free.

For the application take the [prescribed partition](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) separately for each term of the OR. It has $`G=O(\ell^5)`$ regions of size at most $`b=\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$. Each term is a CNF and each individual atom of a clause depends on one region. The atom may be an arbitrary Boolean function for the lower bound. This includes all single-region residue and signed literal tests. In the actual source charge all partitions, coefficients, membership data, occurrences and wiring under one $`n^A`$ description bound across lengths and weights. We will need only the bound on the number of terms.

## A list fixed before drawing the winner

List at most $`2^{c\lambda/8}`$ pairs $`(U,f)`$ with $U$ any subset of the positions and $f$ any Boolean function on $U$. Independently specify a list of at most $`2^{c\nu}`$ sets of size at most $b$. No partition hypothesis is needed for either list.

**Claim.** For all sufficiently large lengths there is a required winner $X$, with disjoint subsets $`B,K\subseteq X`$, such that

* $`|B|=p-k`$, $`|K|\gt k/16`$, and deleting any element of $K$ makes $X$ false.
* Each set on the second list meets $K$ in fewer than $d$ positions.
* For each listed $`(U,f)`$ with
```math
 d\le |K\cap U|\le c,\qquad |(X\setminus B)\cap U|\le a,\qquad f(X\cap U)=1,
 \qquad (1)
```
there is a required loser $Y$ agreeing with $X$ off $U$, containing $B$, with $`f(Y\cap U)=1`$.

The pair, region and proposed accepting term may all be chosen after seeing the winner. Different tests may have different losing replacements.

### Draw a pool independently of the polynomial

Draw $B$ uniformly of size $`p-k`$. Outside it, draw a reserve $R$ by independent inclusions of probability $`1/32`$. Write $`P=B\cup R`$. With probability $`1-o(1)`$, $`|R|\ge k`$ and $`|P|\le m/8`$ by the mean and variance. Conditional on its size the pool is uniform. As in [the earlier pool argument](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/vectors.md#an-exterior-image-point-outside-all-the-obstructions-for-a-given-system), with $`j=\lfloor k/16\rfloor`$ the probability some witness is missing at most $j$ points from such a pool is at most

```math
 2^{k/2}\binom{k}{j}8^{-k/2+j}=2^{-\Omega(k)} .
```

Independently draw a polynomial by uniform coefficients, with image $S$. Its expected number of colliding pairs of evaluations is $`\binom k2/m=O(1)`$, so it is valid with probability $`1-o(1)`$. Before any conditioning, interpolation gives

```math
 \Pr[T\subseteq S]\le (k/m)^{|T|}\qquad (|T|\le c).
 \qquad (2)
```

Assign the points of $T$ injectively to evaluation indices and sum the probabilities of the prescriptions. For a fixed set of size at most $b$ the chance of at least $d$ image points is at most

```math
 \binom bd(k/m)^d\le (\mathrm e b k/(md))^d
 \le 2^{-(2-o(1))c\nu},
```

since $`b/m=O(\ell^{-5})`$ and $`k/d=O(\ell)`$. This controls the whole second list.

On success choose $`K\subseteq S\setminus P`$ inclusion-minimal with $`h(P\cup K)=1`$ and a witness $`W\subseteq P\cup K`$. Every true subset of $`P\cup K`$ contains all of $K$, so $`|K|\gt k/16`$. Complete $`B\cup W`$ to a $p$-set $`X\subseteq P\cup K`$ by adding reserve points. This is possible since $`|W|\le k`$ and $`|R|\ge k`$. The winner has the stated pivots. No distribution on the chosen minimum, witness or padding is needed.

### Count the possible additions to the reserve

Fix $B$ and one pair $`(U,f)`$. For any set $A$ outside $B$ and $`0\le q\le k`$ select the lexicographically first $q$-set $`Z\subseteq A\cap U`$ with

```math
 f((B\cap U)\cup Z)=1,
```

leaving the selection undefined if none exists. Take $`T=K\cap U`$, $`t=|T|`$, $`q=|(X\setminus B)\cap U|`$. Under (1) a selection exists at $`A=R\cup T`$ since $X$ supplies one candidate. Replacing the inside by $`(B\cap U)\cup Z`$ preserves weight, stays in $`P\cup K`$ and loses at most $`q\le a`$ elements of $W$. If $Z$ misses even one point of $T$, this gives the required loser by minimality.

It remains to avoid $`T\subseteq Z`$. Bound **all** possible choices of $`T\subseteq S\setminus P`$ of a fixed size $`d\le t\le c`$ that yield this containment. For fixed $A$ there are at most $`\binom qt`$ choices in its selection. Each determines the old reserve $`R=A\setminus T`$. Write $`\mu`$ for the reserve law given $B$. Then

```math
 \mu(A\setminus T)=31^t\mu(A).
```

For each such choice, (2) applies independently of the reserve. Summing over $A$ gives the following bound on the probability of any successful encoding at these $`q,t`$.

```math
 \sum_A \mu(A)\binom qt (31k/m)^t
 =\binom qt(31k/m)^t
 \le (31\mathrm e k^2/(mt))^t
 \le 2^{-(1/4-o(1))c\lambda}.
 \qquad (3)
```

The bound is zero if $`q\lt t`$. For the last estimate use $`k^2/m=O(1)`$ and $`\log_2 d=(1/2-o(1))\lambda`$. The polynomial number of $`q,t`$ and the entire first list still give probability $`o(1)`$. This proves the claim. In particular we have paid for all possible choices made using $S$ **after** taking the unconditioned probability bound. Conditioning on the other regions of the winner before using (2) could destroy that bound.

## What a mixed clause has to do

For a term $F$ and a union $U$ of its regions, let $`N(F,U)`$ be the least number of rectangles across $U$ and its complement that cover the required winners accepted by $F$ and avoid all required losers. Each rectangle is the conjunction of an arbitrary predicate on each side. Its behavior off the promises is unrestricted. Suppose the OR is correct. For each term and cut with $`N(F,U)\le 2^{c\lambda/16}`$ fix such a cover and put each inside predicate on the first list. Put all regions on the second list. Even taking all $`2^G`$ cuts per term fits the bounds since $`\log_2 n=L=o(c)`$.

Take the resulting $`X,B,K`$. For **any** term accepting $X$, **every** cut with the two cardinality conditions in (1) has

```math
 N(F,U)\gt 2^{c\lambda/16}.
 \qquad (4)
```

Otherwise some listed rectangle accepts $X$. The losing replacement still passes both predicates, a contradiction.

Order the regions of this term arbitrarily. Accumulate them until at least $d$ pivots occur and restart, dropping a final short remainder. Every completed interval has fewer than $2d$ pivots since each region has fewer than $d$. There are $`\Omega(k/c)`$ disjoint completed intervals. At most $`k/a=o(k/c)`$ of them have more than $a$ positions of $`X\setminus B`$ since $`c=o(a)`$. Thus (4) holds on $`\Omega(k/c)`$ disjoint intervals **in every ordering**.

A clause can touch both sides even though every atom touches only one. If $s$ clauses cross this cut, choose for each one which side supplies a true atom. The choices give at most $`2^s`$ rectangles for the entire term, including the one-sided clauses on their respective sides. Hence (4) forces more than $`c\lambda/16=\Omega(k)`$ crossing clauses at each of these cuts. This argument concerns the number of possible acceptance certificates for a term. It charges no expanded choices as actual gates.

In particular if every clause uses **one common region for all its atoms**, no clause crosses. The cover is impossible, even for arbitrary functions on whole regions. The same conclusion holds with $`o(k)`$ exceptional mixed clauses per term, or if the regions can be arranged so that each prefix cuts $`o(k)`$ clauses. An interval then cuts at most twice the maximum for a prefix. Unrestricted polynomially many mixed clauses escape this inference.

## Controls and verification

[The SYNTH parity menu](https://github.com/amcnamara/research-complexity/blob/81bfefb71cae060b8249c8c870de9579cd5cc3d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/result.md#a-control-on-extending-the-restriction-estimate) consists of products of regional tests with full live degree. It covers all $p$-sets. The argument uses rejection to exclude a replacement, so there is no degree simplification hypothesis. [The third-partition obstruction](https://github.com/amcnamara/research-complexity/blob/3f00a7db6435793da7314d962ae85920e2b718ec/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/third-partition.md) frustrates repeated short count-preserving changes under fresh-reserve constraints. Here one replacement may change any number of the $q$ selected points. It preserves total weight. There is no requirement to restore other counts or leave a fresh reserve. In the special case of a product, the replacement preserves the truth of one whole regional factor or product of factors. Only the chosen rectangle's inside predicate must survive for (4).

[Region.lean](Region.lean) proves compulsory containment from minimality, replacement and the near-witness promise, recovery of the reserve, and the mixed-clause split. It passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The finite counting, probabilities and asymptotics above are hand arguments. Run `python3 -B reserve.py` here. [The script](reserve.py) checks the encoding on all 3,136 fixed-weight predicates in four small regimes, with a uniform hidden set in place of the image. It checks 106,840 encodings in 66,485 positive events, of which 27,395 have multiple choices, against exact reverse counts and the bound before asymptotics. No independent review or priority claim.
