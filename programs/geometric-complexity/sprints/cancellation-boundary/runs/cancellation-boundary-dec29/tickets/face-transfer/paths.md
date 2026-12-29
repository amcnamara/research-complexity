# Direct correlation faces with a sharp cost for equality copies

For every $`n\ge4`$ put $`r=n(n-3)`$ and $`m=4\lceil r/4\rceil`$. In the [mixed hull](boundary.md) with **any** fixed disjoint port rows and **any** $r$ labels with third products, one integral direction of magnitude at most three per entry exposes a face affinely isomorphic to $`C_n`$. The inverse projection selects coordinates. This holds for all secondary scores at once and does not use the cubic stable-set comparison. In the full three-port hull one can leave every extra third product present.

More generally let $G$ be any simple graph on $n$ vertices, including isolated vertices. Retain only its edges in the target correlation vector. With $`d_i=\deg_G(i)`$, use

```math
\ell_i=\max(1,d_i-2),\qquad a=\sum_i\ell_i,\qquad
r=\sum_i\max(0,d_i-2),\qquad m=4\lceil a/4\rceil .
```

One can take any larger allowed $m$. For $`G=K_n`$ this also covers $`1\le n\le3`$ with $m=4$ and $r=0$. Write $P$ for the source mixed hull and $C$ for this target. There is only one direction for the chosen graph and labeling. The transfer concerns the exposed mixed configurations, without a manifold premise.

## Giving each input a path

Use $`\ell_i`$ distinct bit labels for input $i$, none shared with another input. These are its copies. When $`d_i\ge3`$ use labels having all three ports visible. Join successive copies in a path using one port at each end of a link. For example, use port two of a copy with port one of its successor. For $`d_i\ge3`$ this leaves exactly $`3\ell_i-2(\ell_i-1)=d_i`$ free ports. For $`d_i\le2`$ use just the first two ports of the sole copy. Use one free port per incidence, linking the two incidences of every graph edge. Designate one end of each such link the reader and the other the source. Bind **both** ends of path links and **only the source** of graph links.

Here is the complete list of permissions.

* Allow a row pair exactly between the two port rows of each link. At each such row allow only its own exit.
* At every other row, including centers, allow only a single fixed exit, say to the first label. No pair touches these rows. Pin all padding bits to zero.
* A bound port $`v=(b,t)`$ has disagreement $`L_v=x_b+y_{j(b,t),b}-2z_{bt}`$. On a generator this is a zero or one, with zero exactly when its exit flag equals $`x_b`$.

Use a **sparse** linear score $u$ paying two per allowed pair and one per allowed exit, subtracting all bound disagreements and each padding bit. With $`s=9m/2`$ the slack from $s$ counts rows using forbidden choices, bound disagreements and selected padding bits. It is nonnegative, integral on generators, and a violation costs at least one. In particular a forbidden pair is charged twice. The normal has coefficients between $-3$ and $2$.

At zero slack the two rows of each link either pair to each other or both exit. Their flags coincide. The path conditions make all copies equal to a common $`b_i`$. Across a graph link with reader in group $i$ and source in group $k$, both flags equal $`b_k`$. Thus the reader product is $`b_i b_k`$. Conversely choose any input bits. They prescribe every copy and padding bit, both flags on each link, hence the actual link matching and all exits. This gives one zero-slack generator, including for the empty input support. In particular $`h_P(u)=s`$.

Let $`F=F_P(u)`$ be cut out by $`u\cdot p=s`$. Select one copy per group and one reader product per graph edge, in singles then lexicographic edge order, by a coordinate map $`\pi`$. The argument on generators gives $`\pi F=C`$. For the inverse, each link edge indicator is one minus its common flag. Every allowed exit is constant or the source bit. All other row coordinates vanish. Bound products equal their copy, reader products are the target pairs, and any products on unused ports multiply a bit by a fixed flag. All are affine in the selected coordinates. The two composites are identities on the generators and hence on both hulls. This proves affine isomorphism, a stronger conclusion than uniqueness over binary inputs alone.

## Number of third products

For a clique with $`n\ge4`$, use a balanced orientation. On cyclically numbered inputs let each read the next $`\lfloor(n-1)/2\rfloor`$ inputs and break antipodal ties by smaller reader. Use third ports for readers first, end ports for sources first. Each path has $`n-3`$ third ports and two end ports. For $n=4$ every input reads at least once. For $`n\ge5`$ it reads at most $`n-3`$ times. Thus among the $r$ active thirds the two disjoint counts are

```math
r_{\rm read}=\min\left(r,\binom n2\right),\qquad
r_{\rm expose}=r-r_{\rm read}.
```

The former can be charged by the secondary score, the latter already occur in $u$. Each read port is left unbound. For $n=4,5$ the exposing direction alone uses no thirds. Counting its support alone misses the entire change of objective language. For larger $n$, $`r_{\rm expose}=n(n-5)/2`$. There are $`a-n`$ path links, $`|E(G)|`$ cross links and $`2(a-n)+|E(G)|`$ bound-port equalities before aggregation, in addition to allowed-choice restrictions and $`m-a`$ pins. A single face equation suffices.

**Exact limit in the copy model.** Suppose each input has a disjoint connected group of copies, each connection uses separate ports at its two ends, and a distinct cross link between the respective groups supplies each requested edge. A group with $k$ copies of which $q$ have a third port has at most $`2k+q`$ ports. Internal connectivity uses at least $`2(k-1)`$, leaving at most $`2+q`$. Thus $`q\ge\max(0,d_i-2)`$ and $`k\ge\ell_i`$. This holds even with arbitrary extra two-port copies. Paths attain both bounds. More generally the same count applies to branch sets in a degree-three graph minor. It does not price a general mixed face with arbitrary row couplings.

**Limits outside this model.** For the clique, $`d=n+\binom n2`$ is the affine dimension, as seen on inputs of Hamming weights zero, one and two. Any coordinate projection to these bits and products needs $`d\le m+s+2m+|T|`$, since a preimage generator of the all-ones target must supply that many ones, and each row contributes at most one row choice. Thus even with arbitrary fibers it needs quadratically many labels. For a general affine map admitting a section affine in the target coordinates that sends vertices to binary generators, each row-choice indicator on this section is a Boolean polynomial of degree at most two. Each nonzero such function is one on at least a quarter of inputs. Indeed fix the other bits outside a monomial of maximum degree. Its nonzero coefficient survives and at least one assignment to the remaining at most two bits gives a nonzero value. There are at most four live choices per row, summing to one. These coordinates span at most three dimensions per row modulo constants, counting a pair twice only weakens the estimate. Thus

```math
d\le 3s+3m+|T|\le 35m/2.
```

This also covers all affine isomorphisms. It bounds labels, not the number of third products. Without either readout assumption even the dimension comparison must allow the $`\Theta(m^2)`$ potential pair and exit coordinates.

## Output and restriction of a common pair

For the clique the dense mixed dimension $`D=D_T`$ is $`\Theta(n^4)`$. The permission lists, normal, projection and inverse have $`O(m)`$ nonzeros or index entries including the fixed exits, costing $`O(m\log(2m))`$ bits in sparse form. The full normal costs $`O(D)`$ bits and a dense selector costs $`O(dD)`$ bits. The row lookup and path assignments are uniform, even if the port permutation is supplied. Sorting and printing take polynomial time in these lengths. This prices the combinatorial mixed model only.

For a signed integer direction $w$ on $C$ set $`B=1+\sum_j|w_j|`$. Then $`Bu+\pi^\top w`$ selects exactly the maximizing subface on $P$, with support $`Bs+h_C(w)`$. A secondary score has range at most $`B-1`$ on binary generators. Its threshold shifts by $`Bs`$. Dense integer coefficient output takes $`O(D\log(2B))`$ bits plus the unary length and $`O(\log(2+|b|+Bs))`$ bits for shifted threshold $b$. Every tie is preserved. There is no fixed multiplier for all unbounded secondary directions.

Now fix **any** nonempty polytopes $Q,R$ with $P+Q=R$ in the displayed mixed coordinates. Use the very same normal on both before any projection. Put $`q=h_Q(u)`$. Restrict the two lifted outputs by one equation each,

```math
u\cdot y=q,\qquad u\cdot z=q+s .
```

The deficits in the Minkowski sum are nonnegative and add. Equality forces both to vanish, and every sum of maximizing points maximizes. Consequently

```math
Q'=\pi F_Q(u),\qquad R'=\pi F_R(u),\qquad
C+Q'=R'.
```

No projection of the auxiliary variables has to be invertible. The selector is linear, so no translation is counted twice. This preserves **one pair for all directions**, with $`h_C(w)=h_{R'}(w)-h_{Q'}(w)`$. The large integer multiplier just described only concerns $P$. It need not select the desired faces of $Q,R$.

Ordinary inequality counts cannot increase with free equations. Otherwise add at most two inequalities per lift. With explicit ambient output variables, sparse storage adds the normal, right side and selected indices per lift. With an implicit affine output map compose it with the normal for one equation and select the desired rows. For rational descriptions of total binary length $L$ including dimensions and projections, $q$ is obtained by one rational LP with finite optimum. In standard form with $t$ rows plus columns after expanding free variables, a basic optimal solution exists even for unbounded lifts with bounded output. Clearing denominators row by row, determinants have $`O(t(L+\log(2t+D)))`$ bits by the product bound on each determinant term and $`t!`$ terms. The same polynomial bound covers the rational objective after clearing its denominators and the shift by $s$. Exact rational LP and printing are polynomial in $`L+D`$. This establishes uniform preservation assuming a uniform rational source pair. For arbitrary real lifts only the size statement follows.

Thus the infimum of the two ordinary lift sizes for $P$ is at least the corresponding infimum for $C$. A lower bound on $C$ **alone as a single polytope** does not bound that infimum. Even if $F$ is affinely exact, $`Q'`$ may vary on every selected product. For example, take any target summand and include it back in the selected coordinates, zero elsewhere. Its face at $u$ need not keep its variation. To ensure this, pick a vector $v$ in $`\ker\pi`$ with $`u\cdot v=1`$, available from a rewarded center exit. If $J$ is coordinate insertion, use the linear section $`Jy-(u\cdot Jy)v`$ for the summand instead. Its entire image ties at $u$, and projects back unchanged. This operation also adds the same lifted summand to both members of any existing pair at the price of its own lift twice. So no restriction to constant projected summands follows just from this exposure. The first missing step is to charge cancellation in **both** lifts under such changes. See the [program controls](../../../../../../CONTROL.md).

## Comparisons and checks

[Aboulker, Fiorini, Huynh, Macchia and Seif, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3) already give the graph-minor transfer for graph correlation polytopes. Equality along paths uses precisely that operation. [Fiorini et al., Lemma 8](https://arxiv.org/pdf/1111.0837#page=11) already project correlation from a face of a stable-set polytope on quadratically many vertices. Here the conversion of a graph link to an exposed **pair of matching rows**, the distinction between binding and reading, and the all-coordinate inverse are the additional steps. The [earlier project transfer](../../../../../../../../branches/walsh-zero-face-lifts.md) at `593791253085194913075760c5943cce04cd0b15` also uses equality copies but for clause faces. No priority claim.

[paths.py](paths.py) prints the data as the return value of `face(n, rows)`, with zero-based indices except for ports. Run `python3 -B paths.py` in this directory. It checks counts and disjointness under shuffled labels through order 100, all 1022 binary inputs through order nine including an inverse reconstructed from weights zero through two, and every allowed matching and bit vector through order four after forbidden choices are removed. The [paired-row identity](Ports.lean) is formal. The general statements above are human proofs.
