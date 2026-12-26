# What a terminal has to distinguish

Use [the single-forest condition (16)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#the-condition) with **one matching** $F$. At each sufficiently large order $V$, write

```math
K=\lceil V/2\rceil,\qquad N=\binom V2,\qquad
N/3\le w\le2N/3,\qquad g=\lceil\sqrt{\log_2 N}\rceil,\qquad q=w+g.
```

Fix $w$ and $F$ arbitrarily, with $`M=|F|`$ polynomially large in $N$. Each paid entry $j$ has a fixed set $`E_j\subseteq F`$, $`m_j=|E_j|\ge N^\beta`$. It must reject **every** false native HALF-CLIQUE graph of weight $q$. For **every** true graph of weight $w$ some entry must have a proof with at most $`b_j=\lfloor m_j N^{-\gamma}\rfloor`$ distinct negative requests in $`E_j`$. Here $`\beta,\gamma\gt0`$ are fixed. There is no soundness demand on lower weights in this test. The hypothesis in the proposed upper construction is eventual ordinary size $`N^A`$ for native HALF-CLIQUE. The obstructions below hold independently of it.

Charge one per binary AND or OR and unary NOT including at inputs. Constants, wires and fan-out are free. An entry is a positive DAG on positive and negative rails. An ordinary gate can be kept with its dual by De Morgan, charging both outputs and the required input negations. Charge every entry, routing rule and guard at one common polynomial exponent, with a polynomial number of entries. Shared gates can be counted once.

## Precisely what a negative request buys

Suppress the index. Freeze the **whole** outside of $E$ to $a$, using both genuine signs. Freeze the negative rails in $E$ to the indicator of $`T\subseteq E`$ and leave the positive rails $X$ there variable. Write $`h_{a,T}(X)`$ for the resulting increasing function. On a genuine word the cheap proof condition at this entry is exactly

```math
\exists T\subseteq E\setminus X,\qquad |T|\le b,\qquad h_{a,T}(X)=1.
\qquad (1)
```

Trace one accepting child at each OR and both at an AND to see both implications. If a procedure reads a negative but bypasses it in the successful proof, it need not belong to $T$. The procedure's circuitry still counts. The proof may depend on the entire input. On every genuine upper false word with $`X\cap T=\varnothing`$, (1)'s last equality is impossible by monotonicity in the negative rails.

Here is the **prescribed summary** tested first. For each fixed $`a,T`$ the positive computation factors through at most $k$ counts

```math
|X\cap D_1|,\ldots,|X\cap D_k|,\qquad D_i\subseteq E.
\qquad (2)
```

Allow arbitrary outside-dependent sets and arbitrary decoding as long as $`h_{a,T}`$ is increasing in $X$. Even the next set may depend deterministically on the preceding counts. A short run can be padded by empty sets. A proof may instead select one of $R$ such mechanisms provided each selected mechanism certifies acceptance of $`h_{a,T}`$ wherever it succeeds. Include all selecting conditions that depend on $X$ in its description. This formulation covers an OR of mechanisms and allows a separate bound on the number of choices when a DAG describes them implicitly. It does **not** assume that a small DAG has few proof choices.

## A single frozen outside for the full matching

First take $`E_j=F`$ throughout. Set $`r=\min(\lfloor M/2\rfloor,\lfloor V/64\rfloor)`$, of order $M$. Use $`2r`$ matching positions in $r$ ordered pairs, calling their sides left and right. The following graph realizes

```math
\bigwedge_{i=1}^{r}(x_{i,L}\vee x_{i,R})
\qquad (3)
```

for **all** values of these positions with the other matching edges fixed low.

Use two vertex parts per pair. Put one endpoint of each of its two matching edges in each part, high links between the two parts allowed only at these two matching positions. Make all links to other pairs and to $`K-2r`$ singleton parts high. The singleton parts are fully joined. Parts are independent. There are $`z=V-K-2r`$ remaining vertices. Make them independent spares, each allowed links to one representative of each of $`K-2`$ parts. This degree excludes every spare from a $K$-clique. For each remaining matching edge put one endpoint in a singleton and one in a spare, forbidding that link. There is room since $`M\le\lfloor V/2\rfloor`$. Thus (3) is exact by transversality.

The number of fixed ones before spare filling is at most $`\binom{K+2r}{2}\le((17/32)^2+o(1))N`$. After all permitted links it is at least

```math
\binom{K-2r}{2}+z(K-2)-M
\ \ge\ ((15/32)^2+15/32-o(1))N\ \gt\ 2N/3 .
```

Hence fix exactly $`w-r`$ outside ones. All $`2^r`$ orientations choosing exactly one high per pair are low true words on **the same outside graph**.

## Crossing with the exact upper weight

More generally suppose there are $r$ active pairs. Freeze everything else. Assume that every orientation is low true and any word on the pairs missing one pair is false even if other pairs are doubled. For a fixed entry the pairs lie inside $E$. Assume $`r\ge b+g+2`$. Write $`X(A)`$ for the orientation with left set $`A\subseteq[r]`$ and right set $`[r]\setminus A`$.

For each orientation won by this entry record one witnessing $T$, a mechanism index, and the **left contributions** to (2) from the active left positions. For adaptive sets also record the right contributions. Frozen contributions are determined already. Suppose two distinct orientations have the same record. Name them $A,B$ with $`|B|\le |A|`$. Combine the left of $B$ with the right of $A$. Every answer seen on $A$ is unchanged. In the adaptive case the two original runs asked the same sets by induction on their common two-sided transcript. Thus the mixed word still passes with this mask. Its active part has

```math
s=r-|A|+|B|\le r
```

ones, misses the pair at any $`i\in A\setminus B`$ and avoids $T$. Among the $`2r-s`$ remaining positions, at least $`2r-s-b-2\ge r+g-s`$ avoid both $T$ and that pair. Raise exactly $`r+g-s`$ of them. Positivity of the partial evaluation preserves acceptance. Enabling the rest of the genuine negative rails does too. This gives a false graph of weight **exactly** $q$, a contradiction. The ordered choice of the shorter side saves having to record its size. [Cross.lean](Cross.lean) checks the finite extension, missing pair and message injection.

Consequently the number won by that entry is at most

```math
R \left(\sum_{i=0}^b\binom mi\right)(r+1)^{d k},
\qquad d=1\ \text{for fixed sets},\qquad d=2\ \text{for adaptive sets}.
\qquad (4)
```

Equivalently, any message determining $T$ and preserving partial acceptance under that crossing has capacity at most one orientation. For integer additive sums one can replace the last factor by the product of the numbers of possible side messages, counting both sides when adaptive. A large binary coefficient can have a large message even at small gate price.

For the fixed outside in (3) sum (4) over entries. Here $`\log_2\sum_{i\le b}\binom Mi\le (b+1)\log_2(M+1)=o(M)`$. If all mechanisms together number polynomially many, completeness forces some entry to use

```math
k=\Omega(M/\log M).
\qquad (5)
```

If all use $`o(M/\log M)`$ counts there must instead be $`2^{\Omega(M)}`$ mechanisms. This excludes a polynomial **explicit** list of these alternatives. An implicit selection with unrestricted access to the matching positives has to be analyzed in its own right. In particular (4) places no charge on the number of possible $T$ masks as gates. It grants every cheap mask in the counting bound and still requires the actual circuit paying for its use.
