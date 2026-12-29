# Simultaneous ranks and weight classes

**Candidate for reuse.** Even the **global** enabled-column rank, nullity and weight together permit one large hard installation with an identical word on every order and every tie at a given step, if the word is any function of those observations. The circuit can be chosen first. This also holds for boundedly many ranks of arbitrary fixed sublists of the physical columns and boundedly many counts of arbitrary classes of ports. No bound on the locality of a rank change is required.

Use the [same experiment and three lower inputs](middle.md#experiment). The baseline is the common direct placement of [the local count result](equalize.md#what-is-observed), with unused exterior lists pinned to the zero star. Fix the partition of raw ports into $r$ count classes and $s$ rank lists. Each rank uses any fixed subset of columns of either of the two physical matrices specified below, then retains only enabled columns. Lists may overlap arbitrarily. To include nullities as well, refine the count partition by membership in the required lists before counting $r$. Assume $r2^s\le C\ell$ for fixed $C$. On successful settings of this direct permission cube let any two masks with the same observations have actual labels differing by at most $B$.

The result keeps $n=\Omega(P/(\ell r4^s))$ hard tasks, and at the endpoint omits at most $\log_2(1+B)+O(r4^s)$ gates to get all pairs witnessed on every order. For $B=0$ all orders have the same word sequence. This is a statement about actual producers and imposes no restriction on the output bypasses.

## Why these ranks are sums on the cube

Use the [port columns](../l3-review-middle/review.md#from-the-raw-mask-to-one-output) at the seven-file upper pin, or the [projection columns](../l3-review-projections/review.md#what-the-raw-ports-certify). At physical vertex $u$ and binary star $z$ these are, respectively,

```math
     c_u e_*+\sum_{e\ni u}e_{e,z_e},\qquad
     e_u+\sum_{e\ni u}z_e e_e ,
```

where $c$ has the fixed singleton charge. The two matrices have the same kernel on all raw columns. In a zero relation of the first, summing the two rows of any edge says the sums of coefficients at its endpoints agree. Connectivity and the charge row make every vertex sum zero. The address-one rows give the remaining equations of the second. Conversely the address-zero rows follow from those equations and the zero vertex sums.

In the [common stem](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) installation, partition vertices among the direct pieces and the exterior. Give each piece its cell-tree and unit-tree interiors, its tuples and its chosen anchor. Both ends of all omitted incidences are pinned to zero, except that a selected anchor communicates with the core by its one request edge. For a zero relation on available columns, record the sum of star incidences on each edge at each of its ends. These two sums agree. At the source the sum on the path is zero because the allowed list is a singleton and the vertex coefficient sum is zero. At each successive internal vertex, equality of all used incidences propagates that zero. This reaches every selected request by the tree. All cross-part incidence sums therefore vanish.

Consequently every zero relation splits as a sum of zero relations supported in the individual parts, by simply restricting its coefficients. This survives any fixed sublist, since restriction by part never inserts a column. Nullity adds over the parts and so does rank. This argument is about relations on physical columns. It does not require a decomposition of the original decision or data supplied at the circuit input.

## Turn a rank into independent unit changes

In each piece compare a coherent donor to top. Denote the two permission sets by $a\subseteq b$. Each list's local rank on this interval is the rank of some vectors, starting with possible fixed columns. A permission absent from the list can be viewed as a zero vector. For one rank, extend a basis at $a$ greedily with columns in $b\setminus a$ to a basis at $b$. Write $x$ for $a$ together with the selected indices. On $[a,x]$ the rank rises by one for every added permission, independent of order and of the others present. On $[x,b]$ it is constant.

Repeat this split on both intervals with the next rank. Earlier rank behavior persists on every subinterval. After $s$ ranks there are at most $2^s$ successive intervals. Their sets of varying sites partition $b\setminus a$. Within each interval one may switch **any subset** of its varying sites, with a fixed vector of rank changes in $`\{0,1\}^s`$ per site. This is a chain of intervals from donor to top. It need not cover the Boolean cube between those two endpoints.

Colour a removed site by its rank-change vector and count class. There are at most $R=r2^s$ types. Their histogram determines the change in every observation from top to this donor. Partition donors within each piece by this histogram and by the selected tuple at one socket. The [hardness estimate](equalize.md#preserve-hardness-while-separating-sites) with $R$ types keeps positive price greater than $P^8$ in one part at sufficiently large fixed piece constant. There are no crossing sites to delete here.

For a representative of each retained part, use its interval decomposition. In [the supply calculation](equalize.md#supply-independent-copies-of-individual-effects) replace the $D$ independent colours by these $D=2^s$ intervals, padding by empty intervals if necessary. A reserved piece chooses one of its intervals uniformly, making all the changes in that interval available. Values outside it are fixed at the interval's endpoints. Every subset of available removals still contains the representative donor and contributes the indicated vector, independently of other pieces. The mean and variance estimates hold verbatim with $R$ types, since $D,R=O(\ell)$. In particular there are enough sites to correct all deficits on $\lfloor m/(16DR)\rfloor$ unreserved pieces, where $m=\Theta(P/\ell)$ now denotes the starting number.

Use [the same disjoint assignment of switches](equalize.md#final-installation). The observations after any number of steps are constant over orders and over all donors at each step. The positive guard forces the minimum off top, giving the claimed conclusion by [the bin argument](equalize.md#from-equal-observations-to-the-same-comparisons). Both the repeated-permission and separate-private-bit options preserve the full signs and the original residual. The changes cost no physical gates.

## Limits and checks

General signed recodings of these ranks are included through the equality hypothesis. Rank after an arbitrary **row projection** may couple the pieces and need not satisfy the splitting argument. An adaptive choice of sublist can be included when its entire menu fits the rank bound. The argument also works directly with any stated list of vector ranks adding by piece.

[Rank.lean](Rank.lean) checks the two tight rank cases by arithmetic, the interval count split and the propagation of vanishing vertex sums. [rank.py](rank.py) tests 21,324 simultaneous rank changes on 1,665 nonempty intervals for three binary matrices at a time, including zero columns and nontrivial initial sets. The kernel, host and asymptotic assembly are hand arguments.
