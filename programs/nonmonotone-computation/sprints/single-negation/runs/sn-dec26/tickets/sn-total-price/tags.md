# A test retaining the one-NOT source charge

Use [the tagged total function and split](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#splitting-the-tag-set) from `sn-reverse`. The sign table in this note is chosen with extra properties. We compare genuine lists with an [experiment using only their graph estimates](graphs.md). Both take place on the **same promise inside one total function**.

## Which points and prices

Write $h$ for a base increasing bit on $m$ raw inputs, $`Y,Z`$ for its minimal winners and maximal losers, and $`M=S_0(h)\ge1`$. Put $`d=m+1`$. Let $`L=2^k`$ be the least power of two at least $`2^{24}d^5(M+1)`$. Add $k$ pairs of raw tag bits. A valid tag has exactly one high bit per pair. On $`n=m+2k=O(d)`$ inputs set

```math
H(x,u)=A(u)\lor(C(u)\land h(x)),\qquad
a=S_1(H)+1 ,
```

where $A$ detects any double high and $C$ requires at least one high in every pair. For $`j=0,1`$, fixing a valid tag and building the displayed circuit give

```math
S_j(h)\le S_j(H)\le S_j(h)+4k .
```

Choose a balanced sign table on the $L$ valid tags, with classes $`U,V`$. Take the prescribed sets

```math
\mathcal Y=Y\times U,\qquad \mathcal Z=Z\times V .
\qquad (11)
```

All are extrema of the total $H$, since deleting a valid high forces a loss and adding another high forces a win. Use $a$ above as the base charge on every test of all $n$ raw bits. A block at $`u\in U,v\in V`$ means all pairs $`(y,u),(z,v)`$ for $`y\in Y,z\in Z`$.

## The result for actual lists

There is one choice of signs and a product distribution $`\mu\times\nu`$ on the **base** sides, fixed before any lists, with the following properties for all sufficiently large $d$.

* The separator price on (11) is $M$ even after deleting any $`L/8`$ tags in total.
* For any number of actual lists on (11) with $`T=(1+b)\sum_i T_i`$, if $`T\le c_* M/d^6`$ for a sufficiently small absolute $`c_*\gt0`$, delete a set of $`O(d^4 T)`$ tags depending on the lists. **In each surviving block** the union of the exceptions $`B_i\le bg_i`$ has $`\mu\times\nu`$ probability at most
  $`K_* d^6 T/(M+1)\lt1/2`$ for an absolute $`K_*`$.
* In particular, if the exception union is constant throughout each block then $`R=M`$ at those prices. For arbitrary $T$ in this case,

```math
M\le R+O(d^6 T).
\qquad (12)
```

This covers tests depending only on tags as well as any family whose exceptional pairs are unions of complete blocks. For the more general case a surviving block could still contain some exceptions of small probability. The assertion about $R$ in (12) needs the extra condition.

### Choice of signs and simultaneous hardness

Use the product distributions for $h$ from [SYNTH, (2)](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#the-positive-comparison). For every positive circuit on $m$ inputs of size at most $c$ with acceptance rates $`p,q`$ on $`\mu,\nu`$,

```math
(p-q)_+^2\le \lambda_c \min(p+q,2-p-q),\qquad
\lambda_c=K d^3(1+c)/(M+1).
\qquad (13)
```

The constant $K$ is absolute and can be enlarged. Choose the tags by independent fair signs conditioned on balance. As in [the cofactor count](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#one-table-for-all-tests-and-all-extensions), if a circuit of size less than $M$ is positive, every fixed-tag cofactor fails on some base extremum. Thus for each tag at most one sign is compatible with that circuit. For a fixed circuit the probability of correctness after discarding at most $`L/8`$ arbitrary tags is at most $`(L+1)\exp(-2(3/8)^2 L)`$ by the independent-sign bound and conditioning. There are only $`\exp(O(d(M+1)))`$ descriptions in this range. Uniform hardness after such deletion follows with probability tending to one. Ignoring tags gives the upper bound $M$.

For each positive circuit $`C_0`$ on two groups of $n$ formal bits, let $`D_0(w,w')=C_0(w,\overline{w'})`$. Before seeing the signs form the directed graph on the tags with a nonloop arc $`u\to v`$ if

```math
D_0((z,u),(y,v))=1
\quad\text{for some }z\in Z,\ y\in Y .
\qquad (14)
```

By [the simultaneous matching count (10)](comparison.md#an-application-to-arbitrary-labels-on-paired-inputs) we can require that any such graph compatible with the signs has a vertex cover of size $`O(d(1+c))`$ for a circuit of size $`c\le2^{n+1}`$. Compatibility means no arc from $V$ to $U$. The graph rule is independent of the signs.

### From no reverse activation to a bound in one block

Now take the lists. The circuit in [comparison (6)](comparison.md#a-single-circuit-comparing-two-words) has $`c=O(d^3 T)`$ gates. Its graph (14) is compatible since the last line of (6) holds on (11). Use the vertex cover above. Both the circuit cutoff and a deletion count at most $`L/8`$ hold in the stated range. For any remaining $`u\in U,v\in V`$ the absence of the arc **from $u$ to $v$** gives

```math
D((z,u),(y,v))=0\qquad(z\in Z,\ y\in Y).
\qquad (15)
```

This order of tags follows from deleting a cover. The circuit's initial guarantee only forbade arcs in the other order.

Keeping $`u,v`$ in that order, let $`p_0,p_1,p_2`$ be the acceptance probabilities of $D$ for independent base words of laws $`(\nu,\mu)`$, $`(\nu,\nu)`$ and $`(\mu,\nu)`$ respectively. Then $`p_0=0`$. With the first word fixed, **rejection** is a positive function of the second word of cost at most $c$, by taking the dual on the complemented inputs. With the second fixed, acceptance is positive in the first. Apply (13) in those two orders, averaging by Cauchy–Schwarz. In the first comparison use the sum of the rejection test's two failure rates, and in the second use the sum of the acceptance rates. This gives

```math
(p_1-p_0)_+^2\le\lambda_c(p_1+p_0),\qquad
(p_2-p_1)_+^2\le\lambda_c(p_2+p_1).
\qquad (16)
```

Thus $`p_1\le\lambda_c`$ and $`p_2\le3\lambda_c`$. Indeed if $`p_2\gt3\lambda_c`$ then $`(p_2-\lambda_c)^2\gt\lambda_c(p_2+\lambda_c)`$. Every exceptional pair is accepted by $D$. This proves the per-block bound. When exceptions are unions of complete blocks, the entire remaining product is eligible. Its price is $M$ by the deletion guarantee, proving (12) in the small price range. Outside that range the term $`O(d^6T)`$ suffices.

## The previous distribution estimates on the same table

For use in [the graph comparison](graphs.md) we can additionally require that $`\mu,\nu`$ with independent uniform tags from $`U,V`$ satisfy (13) with a larger absolute constant for tests on all raw bits. Here are details to distinguish this from the penalty-two score in the earlier tag argument.

For a fixed circuit of size $c$ let $`p_u,q_u`$ be the cofactor rates under $`\mu,\nu`$ at each tag. Denote means over all tags with bars and put $`D_*=\min(\bar p+\bar q,2-\bar p-\bar q)`$. By (13) and Cauchy–Schwarz, $`\bar p-\bar q\le\sqrt{\lambda_c D_*}`$. Under the random split the mean $p$ over $U$ differs from $`\bar p`$ by $`L^{-1}\sum_u \epsilon_u p_u`$ for the balanced signs $`\epsilon_u`$. We may replace $`p_u`$ by $`p_u-1`$ since the signs sum to zero. Choose the coefficients corresponding to the smaller branch in $`D_*`$. Their sum of squares is at most $`L D_*`$. The same argument holds for the mean $q$ over $V$.

For $`D_*\gt0`$ the probability that either difference exceeds $`\sqrt{\lambda_c D_*}`$ in absolute value is at most $`4(L+1)\exp(-L\lambda_c/2)`$ by applying [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830) to the chosen coefficients before conditioning and paying the balance factor afterward. Zero $`D_*`$ is immediate. Summing over $`\exp(O(d(1+c)))`$ descriptions at each $`c\le M`$ costs $`o(1)`$, and for larger circuits (13) is trivial. These events can therefore be imposed with the previous ones.

If $`D_*\ge16\lambda_c`$ then $`\min(p+q,2-p-q)\ge D_*/2`$ and $`p-q\le3\sqrt{\lambda_c D_*}`$. Otherwise the new minimum is at most $`24\lambda_c`$ and dominates $`|p-q|`$. This proves (13) with factor 24 under the tagged distributions. Consequently the [previous (13) and (14)](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/distribution.md#rare-exceptions-for-every-list) apply on this very promise. The per-block assertion (16) uses more than these two probability estimates.
