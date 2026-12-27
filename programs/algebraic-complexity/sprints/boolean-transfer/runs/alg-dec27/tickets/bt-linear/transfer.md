# From affine words to exact shifted products

[Universal endpoint](endpoint.md) · [Symmetric factors](orbits.md) · [Separate scores](prices.md)

Throughout, $d_i$ denotes disagreement of a specified bit between the two words. Write $H$ for ordinary Hamming distance, $H_F=H(F(x),F(y))$ and $W_\delta(F)=\mathrm{rank}_+(H-\delta H_F)$ on all ordered pairs. A negative entry means infinite width. For a nonconstant Boolean predicate $g$, write $R_\eta(g)$ for the nonnegative rank of $H-\eta J$ on all accepting rows and rejecting columns, with $J$ all ones. The minima over positive shifts are written $W(F)$ and $R(g)$. The parameter being minimized is **width**.

## Direct prices for a parity layer

For $F(x)=Ax+a$ over the binary field, constants in the outputs are immaterial. Collect each distinct nonempty support $S_j$ with weight $w_j$ equal to its multiplicity, $`k_j=|S_j|`$. One can also use arbitrary positive weights for the sum of disagreements, with a separate scaling. Choose any real column $b_j$ with entries $\pm1$ on $S_j$ and zero elsewhere. Set

```math
 G=\sum_j w_j b_j b_j^\top,\qquad
 T_0=\max\left(1,\max_i\sum_h|G_{ih}|\right)
 \le\max\left(1,\max_i\sum_{j:i\in S_j} w_j k_j\right).
```

By [collecting and folding](endpoint.md#two-elementary-products), for every $T\ge T_0$,

```math
 \mathrm{rank}_+\left(T H-\sum_j w_j d_j^{\rm out}\right)
 \le 4N+2\sum_j\lceil\log_2 k_j\rceil . \qquad (8)
```

Indeed $T I-G$ is diagonally dominant. Apply the collected product to this matrix and add the two-product folds of the scores $b_j^\top x$ down to their parity bits. This needs no block split, completion or random signs. For $m$ output positions $T_0\le mN$ when $m,N\ge1$. At $T_0$ the new factors can use $O(\log(2Nm))$ bits per entry for ordinary multiplicities. With $m=O(N/\log(2N))$, (8) is already linear at some positive shift.

Here is the direct comparison to [SYNTH's gate budget](https://github.com/amcnamara/research-complexity/blob/c02bde197bd325017b1338379dfc80d38e179f1c/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md#budgets-along-the-circuit) and [the simultaneous digit test](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/decoder.md#simultaneous-digit-extraction). For support size $k$ take $h=1+\lfloor\log_2 k\rfloor$ digits of the unsigned count. A high-to-low digit test subtracts the earlier digits with their place values and thresholds at the next place value. The gap is one. A unit charge at the lowest digit gives reverse multipliers $\lambda_0=1$, $`\lambda_t=2^t\sum_{s\lt t}\lambda_s`$. The input price per occurrence is their sum $`P(k)=\prod_{t=1}^{h-1}(1+2^t)`$. Thus charge $`\max(1,\max_i\sum_{j:i\in S_j}w_jP(k_j))`$ and width $`4(N+\sum_j h_j)`$ on the **whole** square. A saving for a bit having only one orientation on a cut cannot be applied here. We have $P(k)\ge k$ since retaining just the constant and singleton terms in the expansion gives $2^h-1$. In fact $`P(k)=2^{\Theta(\log^2 k)}`$ as $k$ grows. Formula (8) improves this price while keeping simultaneous extraction.

For a single parity of $k$ inputs, the prefix construction has width at most $2(N-k)+4(k-1)$ at **unit** shift. Repeating the same output $w$ times divides that shift by $w$ with no change in factors. For all $N$ nested prefixes the same $N-1$ gates suffice with maximum input demand $N$, so width is $O(N)$ at shift $1/N$. For arbitrary masks, a shared circuit can pay much more than the maximum column weight. The [backward demand](orbits.md#converse-with-a-price-for-reuse) counts paths even when they cancel modulo two.

## Transport an existing factorization

Take a Boolean $g$ on $m$ bits and $f=g\circ F$, with $f$ nonconstant. Then

```math
 R_{\delta\eta}(f)\le W_\delta(F)+R_\eta(g). \qquad (9)
```

Choose the rows and columns of the product for $g$ indexed by $F(x)$ and $F(y)$, allowing repeated indices. On the cut of $f$ it equals $H_F-\eta J$. Adding $\delta$ times it to the restriction of $H-\delta H_F$ proves (9) exactly. It is enough to start with a product on the full cut within the image of $F$. Pulling back a predicate from the image requires it to be constant on every fiber. For a surjective affine map there is an affine right inverse by lifting a basis and adjusting the translation, so (9) also compares in the other direction using the right inverse and its own shift.

The [endpoint](endpoint.md) gives width $`R_\eta(g)+O((N+m)\log(2m))`$ at $\eta/m$. The [supervisor's earlier comparison](https://github.com/amcnamara/research-complexity/blob/a8b471d86b8527d236973bc8715532ce6fef3693/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/transport.md) gives every fixed fraction below this shift with the same order of width. The endpoint here is universal over $A$. An individual map with maximum column weight $b\lt m$ may allow the larger shift $\eta/b$ when $b\gt0$.

A product on one predicate cut need not give the square product in (9). In fact an all-pair product of width $r$ supplies a common list of at most $r+2m$ row factors for every full square $H-\delta d_j^{\rm out}$ by appending the other output disagreements. Conversely, if a common list of $w$ row factors supplies all these squares, average their column factors to obtain a width $w$ product for $H-(\delta/m)H_F$. Independent cut products lack both the common list and the off-cut entries. For example, a projection on a single bit has cut width at most $2(N-1)$ at unit shift even when unused outputs of a larger map are arbitrarily complicated.

## Sums of parities

A nonnegative weighted sum of parity **disagreements** is precisely (8). A binary sum of the output bits is itself one parity plus a constant. For a threshold of an ordinary signed sum, complement negative literals and absorb constants into the bias. Write $s=\sum_j w_j z_j$ for the resulting score with positive weights and let $u$ be the minimum accepting score and $v$ the maximum rejecting score, so $u\gt v$. On that cut

```math
 \sum_j w_j d_{z_j}-(u-v)J
 =(s(x)-u)+(v-s(y))+2\sum_j w_j(1-z_j(x))z_j(y).
```

This adds at most $m+2$ products to (8) for the listed $m$ parities and gives shift $(u-v)/T$. Complemented copies may be kept separately at this last step. No independence of the input sets of the parities is used.

An **absolute difference of ordinary counts** is a different matrix. Let $s(z)=\sum_{i=1}^m z_i$. Threshold all $m$ levels $[s(z)\ge j]$ simultaneously. Their Hamming distance is $`|s(z)-s(z')|`$. The gate calculation below pays $T=m$ and at most $8m$ products on the $m$ bits. Composing with $F$ costs its comparison width in addition and gives shift $\delta/m$. At unit shift even the identity map gives a tight obstruction

```math
 \mathrm{rank}_+\big(H(z,z')-|s(z)-s(z')|\big)=\Theta(m\log m)
 \quad\text{as }m\to\infty.
```

Identify words with subsets. An entry equals twice the smaller cardinality minus twice the intersection size, and vanishes exactly for nested sets. For each permutation sum the columns of its prefix sets. A row is zero in this column sum precisely when it equals the prefix at its own cardinality. Distinct permutations therefore give $m!$ distinct zero patterns. A width $r$ product allows at most $2^r$ patterns of nonnegative column combinations. These column sums divided by two are exactly the lower-facet slacks of the permutahedron, including redundant empty and full rows. For the upper bound sort with an $O(m\log m)$ comparator network. The decrease in Hamming distance across one comparator is nonnegative and depends only on two bits per side, so costs at most four terms by fixing the row state. Sum through the network. The final sorted distances equal the count differences. Compare [Goemans, Theorem 1, Corollary 2 and the sorting network discussion](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=2) for the underlying vertex count and the Ajtai–Komlós–Szemerédi bound. This separation concerns a scalar count at a fixed shift. It gives no superlinear lower bound on $W(A)$.

## Account for reuse in a mixed circuit

A chain of comparisons composes by adding the next pulled-back comparison multiplied by the product of preceding shifts. The resulting shift is the product of shifts and the widths add. One may first collapse adjacent affine layers into a single map if no intermediate outputs are required. When wires skip layers, include all live wires in those layer maps. Here is an alternative that charges the actual fan-out and includes mixtures of thresholds and unbounded parity gates.

Use one trace $z_i(x)$ for every input or gate in a finite DAG. A threshold gate $h$ has score $`\ell_h=\sum_i a_{hi} z_i`$, upper zero-side endpoint $u_h$ and lower one-side endpoint $v_h\gt u_h$ on reachable words. A parity gate $g$ has integer score $`L_g=\sum_i b_{gi} z_i`$ with nonzero coefficients $\pm1$ and support size $k_g$. Its bit is the parity up to complementation. Simplify repeated predecessor uses modulo two there. Constant values may be substituted. Set the target disagreement prices $r_i\ge0$ at **all** desired nodes, counting copies. Go backwards to define

```math
 B_i=\sum_{h\ \mathrm{threshold}}\lambda_h |a_{hi}|
       +\sum_{g\ \mathrm{parity}}p_g k_g |b_{gi}|,\qquad
 \lambda_h=\frac{r_h+B_h}{v_h-u_h},\qquad p_g=r_g+B_g .
```

Use $`T=\max(1,\max_{i\ \mathrm{input}}(r_i+B_i))`$. Missing coefficients are zero. Form

```math
 F_i=Y_i-D_i,\qquad
 D_i=\sum_h\lambda_h a_{hi} z_h+\sum_g p_g b_{gi}L_g
```

with $Y_i=Tz_i$ at inputs, $Y_g=p_g z_g$ at parity gates and $Y_h=\lambda_h\ell_h$ at thresholds. The range length of $D_i$ is at most $B_i$. The one-side lower bound of $Y_i$ exceeds or equals its zero-side upper bound plus $r_i+B_i$. Take $c_i$ to be the zero-side upper bound minus the minimum of $D_i$. We have $F_i\le c_i$ at zero and $F_i\ge c_i+r_i$ at one. Denote the respective nonnegative margins by $s_i$.

For the two traces subtract values using $\Delta$. The threshold forward sum cancels the threshold reverse sum wire by wire. A parity reverse sum is a square. Thus

```math
 \sum_i\Delta z_i\Delta F_i
 = T H +\sum_g p_g\big(d_g-(\Delta L_g)^2\big).
```

Moreover $`\Delta z_i\Delta F_i-r_i d_i=d_i(s_i(x)+s_i(y))`$. Adding the folded losses with weights $p_g$ proves

```math
 \mathrm{rank}_+\left(T H-\sum_i r_i d_i\right)
 \le 4(N+\#\mathrm{gates})+2\sum_{g\ \mathrm{parity}}\lceil\log_2 k_g\rceil .
```

The backward sums include every later use, with factor $`|a_{hi}|/(v_h-u_h)`$ through thresholds and $k_g$ through a parity use. Expansion along paths shows why small width alone need not preserve a large shift. This extends the [threshold cancellation](https://github.com/amcnamara/research-complexity/blob/c02bde197bd325017b1338379dfc80d38e179f1c/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md#cancellation-and-factors). No finite precision assumption is made for arbitrary real threshold weights.

## Linear letters

Use [the answer-preserving section](https://github.com/amcnamara/research-complexity/blob/419a3888fa77884fb79a5a0592cc85f4a5811c9e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/transport.md#from-a-new-product-back-to-a-correction). There are $L$ letters of alphabet sizes $q_i$, total size $D=\sum_i q_i$ and average letter mismatch $K$. The representative on $N$ bits has coordinates $z_j(a)$ equal to the parities of $`s_j(a)=\sum_i p_{ji}(a_i)`$ for bit functions of one letter. Selecting representatives from the given cut product of width $r$ and shift $\eta$ gives $H_z-\eta J$. Each of the following residual products can be added, then rescaled.

On one-hot indicators the decoder is binary linear, and ordinary indicator distance is $2LK$. Thus [the endpoint bound](endpoint.md) gives $2NLK-H_z$ in $O((D+N)\log(2N))$ terms, giving final shift $\eta/(2NL)$.

Alternatively, for each letter let

```math
 P_i(a,b)=\frac{NL}{2}[a_i\ne b_i]
 -\sum_j(p_{ji}(a_i)-p_{ji}(b_i))(s_j(a)-L/2).
```

This is nonnegative by $`|s_j(a)-L/2|\le L/2`$ and costs at most $q_i$ terms by fixing the column letter. Summing both orders over $i$ gives $`NL^2K-\sum_j(\Delta s_j)^2`$. Fold the scores down to their parity disagreements. This gives $NL^2 K-H_z$ in $`2D+2N\lceil\log_2 L\rceil`$ terms, with final shift $\eta/(NL^2)$.

For comparison, [SYNTH's collected and centered prices](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/decoder.md#original-shift) give $D+4N(L-1)$ terms at $\eta/(NL)$ and $`2D+4N(1+\lfloor\log_2 L\rfloor)`$ at $\eta/(NL P(L))$. These are all **additional** costs beyond $r$ for arbitrary correction. Any initial scaling of the correction multiplies the shift accordingly. None changes a fixed list's second moments or proves the strict norm criterion.
