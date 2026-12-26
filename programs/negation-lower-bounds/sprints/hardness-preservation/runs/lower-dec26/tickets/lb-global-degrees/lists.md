# Even labelled neighbourhood degree lists permit the full error exponent

**Extension of [the fixed-degree construction](fibre.md).** Keep the labelled graph, circuit and comparison conventions there. Now give the reader every function of the following information for free. At each labelled vertex supply the multiset of degrees of its neighbours in the original graph. Its length already gives that vertex's degree. Together the lists determine all edge counts between degree classes. They do not name the neighbours.

Write $`C=\binom k2`$ and $`Y_t`$ for the number of yes graphs on the whole layer of weight $t$. For $`K=2^q`$, take any $`p\gt q`$ with $`2^p=o(N)`$ and put $`L=2^p-K`$. From one exact source with $B$ binary gates and $q$ NOTs there is **one** exact circuit with $p$ NOTs and $`B+O(N^2)`$ binary gates such that the following holds for **every** integer $`\lceil N/3\rceil\le t\le\lfloor 2N/3\rfloor`$ for all large orders.

There is one common tuple of labelled lists at that weight for which any deterministic reader using $`r\lt p`$ NOTs makes at least

```math
(L+1-2^r)\,Y_t\,2^{-o(N)}
\qquad (6)
```

errors in that class, even given all vertex permutations' comparison wires. The loss in the exponent can be chosen uniformly in $t$ and the reader. In particular the minimum error count, even in that single class, has base-two logarithm

```math
\log_2 Y_t+o(N)
  = (N-C)\,\mathcal H\!\left(\frac{t-C}{N-C}\right)+o(N)
\qquad (7)
```

with $`\mathcal H`$ the binary entropy. The same exponent holds on the whole layer since the constant no reader misses exactly $`Y_t`$ there. This compares absolute error counts. It makes no constant-fraction claim. One extra source NOT, $p=q+1$, already suffices.

## A positive filter before the two tests

Set $`h=\lceil\sqrt L\rceil=o(v)`$, $`g=k-h-2`$ and $`\lambda=g-1`$. Retain an input edge if its two ends have at least $`\lambda`$ common neighbours in the input graph. Call this graph $S$. Apply this filter **once**. All clique edges of a $k$-clique survive because each has at least $k-2$ common neighbours. Deleting edges cannot create another clique. Thus $F(S)=F(x)$.

In [the splice](fibre.md#realizing-3-inside-the-circuit), compute $H,A$ on $S$ and use

```math
Z=|E(S)|,\qquad Z_0=C+(h+1)g,\qquad
J=\min\{L,\max\{0,Z-Z_0\}\}.
```

Keep the original source gates on $x$. The proof there uses only positive thresholds, $A=F$ on $H=0$, and the monotonicity of the old positive output in its replacement ports. These properties still hold. Filtering costs at most $`N[(v-2)+2(v-2)^2+1]`$ additional binary gates via the common-neighbour ANDs, positive threshold tables and edge masks. The bound (1) there already pays for counting the retained edges. All $p$ actual NOT inputs implement (3). The witness classes below also give the two constant faults per NOT.

## Matching the degrees at both ends of each switch

Take the core $`c_1,\ldots,c_h,a,d`$ together with $g$ ordinary core vertices $D$. Outside it take $`P_1,\ldots,P_h`$, $`U_1,\ldots,U_h`$, $`V_1,\ldots,V_h`$, $`P_0,z`$ and a set $W$ of size $`v-k-3h-2`$. Order $D,W$ separately. A first block of $n$ neighbours takes the first $`\lfloor n/2\rfloor`$ vertices of $D$ and the first $`\lceil n/2\rceil`$ vertices of $W$. A last block takes the same numbers from the opposite ends. These blocks fit for all large orders.

* Fill the core except $ad$. Join all $h+1$ vertices $P$ to all of $D$, and $`P_0`$ also to the first $h$ vertices of $W$.
* Give each $`U_i`$ a first block of $k-1$ neighbours, each $`V_j`$ a last block of $k-2-h$, and $z$ a first block of $k-2$.
* At every $(i,j)$ choose either $`c_i V_j,U_i P_j`$ or $`c_i P_j,U_i V_j`$. Use exactly $s$ choices of the latter pair, $`0\le s\le L`$. For $f=1$ include $`ad,P_0z`$ and for $f=0$ include $`aP_0,dz`$.
* The only remaining choices are the edges on $`D\times W`$ and within $W$. Call their set the filler.

For any fixed filler the matched degrees in the original graph are

```math
\deg(c_i)=\deg(U_i)=k-1+h,\quad
\deg(P_j)=\deg(V_j)=k-2\quad (j\ge1),\quad
\deg(a)=\deg(d)=\deg(P_0)=\deg(z)=k-1 .
```

Each changed neighbour is replaced by one of exactly the same degree. Therefore every vertex keeps its whole neighbourhood degree list across all switches. These are [N-switches of Barrus and Donovan, section 3](https://arxiv.org/pdf/1507.08212#page=5).

Call a filler good if, in every switch state, **all** present edges incident with $U,V,z,W$ fail the filter. For such a filler all remaining edges pass. Indeed core edges have at least $k-3$ common neighbours and any edge from a $P$ to the core has at least $g-1$ via $D$. Thus

* $S$ has $C+(h+1)g+s$ edges. On a no input $`aP_0`$ replaces the missing $ad$ in that count.
* Every $`P_j`$ for $`j\ge1`$ has at most $`g+h=k-2`$ surviving neighbours. For $`P_0`$ at most $`g+1\le k-2`$ survive. The only possible clique in $S$ is the core.
* Consequently $H=0$, $F=f$, $J=s$. These facts are invariant under relabelling. The original circuit's behaviour on relabelled inputs never enters this score.

## One filler count at every central weight

Directly counting the non-filler edges gives

```math
t_0=C+1+(h+1)g+h+2h^2+h(k-1)+h(k-2-h)+(k-2)
   = C+(3h+2)k-5h-3 .
```

There are $`M=g|W|+\binom{|W|}{2}`$ available filler edges. Put $`m=t-t_0`$. Since $`t_0=C+o(N)`$ and $`M=N-C-o(N)`$, the density $`\rho=m/M`$ lies between $1/10$ and $3/5$ eventually, uniformly across the middle third. The limiting extreme densities are $1/9$ and $5/9$.

To count good fillers, include each available edge independently with probability $`\rho`$. Consider common neighbours in $`D\cup W`$ alone. **No switch touches a vertex of this set**, so these counts need only be controlled once per pair. All other vertices can add at most $4h+4=o(v)$ to the common-neighbour count. For each pair, contributions from different possible common neighbours use disjoint random edges, excluding the two endpoints. The following bounds exhaust all potentially present pairs meeting $U,V,z,W$.

| Pair | Upper bound for the mean count in $`D\cup W`$ |
|---|---|
| $W$ with $W$ | $`\rho^2 v\le 0.36v`$ |
| $W$ with $D$ | $`\rho g+\rho^2 \lvert W\rvert\le0.48v+o(v)`$ |
| $W$ with another vertex outside $`D\cup W`$ | $`\rho(k+O(h))\le0.30v+o(v)`$ |
| $U,V,z$ with $D$ | $`(1+\rho)k/2+O(1)\le0.40v+o(v)`$ |
| $U,V,z$ with a special core vertex or $P$ | $`k/2+h+1`$ |
| $U$ with $V$ | $O(h+1)$ |

The last row uses the overlap of a first and a last block. On each side their lengths sum to at most $k+1$, while each side has size $k-O(h+1)$. The last two rows have deterministic counts. The other rows follow by summing the edge probabilities or their products.

Every bound is below $`\lambda-(4h+4)`$ by a positive constant times $v$ for large $v$. [Hoeffding's inequality, Theorem 2.2](https://people.eecs.berkeley.edu/~bartlett/courses/281b-sp08/13.pdf#page=2) gives failure probability $`\exp(-\Omega(v))`$ per pair. A union bound suffices. Impose also that all raw degrees in $D$ and $W$ lie within $`v^{2/3}`$ of their individual means. The additional failure probability is at most $`2v\exp(-2v^{1/3})`$. The probability of selecting exactly $m$ edges is at least $`1/(M+1)`$ since $m$ is a mode of this binomial law. Conditioning on that event therefore still leaves a $`1-o(1)`$ fraction of the $`\binom M m`$ choices satisfying both requirements.

## Retaining a single tuple of labelled lists

Inside each of $D$ and $W$ the means differ by $O(h+1)$. The random contribution has the same mean within the group, and all differences from fixed incident edges involve at most $4h+4$ exceptional vertices. Each exceptional vertex has a fixed degree. Thus there is a **common** alphabet of at most $`a=O(h+v^{2/3})=o(v)`$ possible degree values across the selected fillers and all switch states. A row of a neighbourhood degree list is specified by at most $v$ neighbours distributed among these values, with at most $`\binom{v+a}{a}`$ possibilities by adding a slack count. Its logarithm is $`O(a\log(1+v/a))=o(v)`$. The whole labelled tuple therefore takes at most $`2^{o(N)}`$ values.

Pick a most frequent tuple. Each contributing filler supplies **every** row $`2s+f`$ with exactly these lists. Distinct fillers give distinct graphs, so the multiplicity per row is at least $`\binom M m\,2^{-o(N)}`$. The count on the entire layer satisfies

```math
\binom{N-C}{t-C}\le Y_t\le\binom vk\binom{N-C}{t-C}
```

by fixing one core or allowing all choices. The extra factor costs at most $v$ bits. The binomial entropy estimate, or bounding the modal probability between $`1/(M+1)`$ and one as above, gives

```math
\log_2\binom M m
=M\mathcal H(m/M)+O(\log N)
=(N-C)\mathcal H((t-C)/(N-C))+o(N).
```

The last step uses uniform continuity of entropy, $`M=N-C-o(N)`$ and $`m=t-C-o(N)`$. This proves the asserted multiplicity. Apply [the same drop count](fibre.md#reading-the-scores) to get (6) and (7). Only the count and the graph realization have changed.

## Which additional information breaks this construction?

Raw lists determine the extra edge-count bit that sufficed for the first construction. Here that bit is useless on the fixed lists. In contrast, the **degrees in the filtered graph** suffice with $q$ NOTs on the entire cube. They give both $H$ and $J$, the latter from half the degree sum. Use a free equality guard to select the odd cut at $2J+1$ on $H=0$. Decode the shifted identity column in $q$ bits on $H=1$. This requires only positive selection and the $q$ decoder negations. Thus the richer obstruction also has an explicit boundary.

The filter is related to [triangle support in graph trusses, section 1](https://arxiv.org/pdf/1806.05523#page=1). It needs one simultaneous round of tests in the raw graph. No iterative truss condition is assumed. The counting argument concerns nonuniform circuit size and how many graphs a reader must misclassify.

## Finite controls

Run `python3 -B lists.py` here. [The check](lists.py) prints order, $h$, weight, largest unwanted support minus cutoff, and rows checked. To certify rejection in all states, it bounds supports by including the union of both options of every switch. That union can overestimate actual support. At orders 128, 257, 512 and 1025 the lower and middle weights pass, while the upper weights miss this sufficient condition by signed margins $11,17,15,1$ respectively. The upper weights at orders 1536 and 2049 pass with margins $-7,-19$. For the ten passing cases the script tests eight rows each for identical labelled lists, filtered edge count, eligibility and answer. The small failures are recorded because there is no finite threshold of 256 claimed for this extension. The asymptotic proof is by hand. [Lean coverage](Fibre.lean) remains the abstract drop count and output mask.
