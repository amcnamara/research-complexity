# Keeping only the sum at a moving group of contacts

**Candidate · circuit.** One decision now covers changes of both the projected relations and the locations of hard tasks. It compresses the **union** of actual full drops as in [the common selector](synchronize.md). There is no bound of $`\ell`$ on the number of contacts in a group and no enumeration of their assignments. The additional hypothesis is that all interactions between different groups pass through one total parity. We allow many possible groupings on the same physical inputs.

## An interface with a connected parity region

Keep [the two physical guards](../l3-row-mass/release.md#two-physical-bounds) and the [one-unit installation](projection.md#exact-data-retained-at-a-link) with the stem. On the owner skeleton choose a nonempty connected set $U$. Each symbol has a first binary digit. At sockets of $U$ fix prescribed XORs of incident digits, of total $b$. On cycle edges one may fix two representative symbols, one per digit, or keep the entire alphabet. For a socket without a link require all allowed cycle pairs of the prescribed XOR. At a link require every allowed cycle pair to occur with the link digit completing the socket XOR. Extra tuples violating these menus, including using a disallowed cycle symbol, are upper violations.

At each link incident to $U$ split the rows of the incidence graph by link digit, keeping two formal copies per row at a non-$U$ end. The two contributions sum to the old row sum there. Within each digit all prescribed rows at the $U$ ends must be joined. At a contact from $U$ to an outside owner fix a set of permitted symbols per digit at the outside end. For every such symbol require a path to the prescribed rows through the $U$ end in its fiber. Forbid any outside use of other symbols by the upper mask. These are sufficient tests. One may simply choose one common symbol per digit and require its occurrence at every prescribed row. Other symbols at $U$ can then vary. All presences and paths just requested are positive. Every forbidden incidence has a positive violation bit. This implements the interface at $O(P)$ cost for fixed alphabet. Take $D$ a fixed set of outside owners including all possible contributors. Forbid outside use of digit one at contacts outside $D$.

By [(9)](projection.md#exact-data-retained-at-a-link) in each fiber, it suffices to keep at a contact **one positive bit per outside row and digit** saying the row has an incidence in that fiber. Its coefficient contributes to the cycle sums and to the corresponding link digit. Inside $U$ all prescribed rows are available. Each fiber has to have even total across the two ends. With odd socket totals, matching just the digit-one sums suffices. This works also for arbitrary supported coefficients of an outside row in both fibers at once. The two coefficient vectors are added, with no requirement that a row use a unique digit.

Consequently the entire $U$ region imposes just one equation on the outside choices,

```math
                    \bigoplus_{v\in D} s_v=b ,                   \qquad (11)
```

where $`s_v`$ adds its digit-one contributions at **all** contacts. Necessity is cancellation. For sufficiency the prescribed exterior bits leave even total demand in $U$. Solve the internal owner link digits toward a root in a spanning tree. Complete each cycle by choosing its first digit arbitrarily on one edge and propagating, consistent by the owner sum. Use one permitted cycle symbol per digit consistently. Formula (9) lifts all remaining sums, including the already chosen exterior contributions. This argument needs neither a choice among solutions as an input nor a deletion of actual skeleton edges.

## Outside links

Use the universal unordered row pairs of (9) on every link with both ends outside $U$. At a row call the OR of its enabled pair bits its live bit. Isolated or singleton rows must have sum zero. At a link whose relation is a single even-sum equation on all live rows, **any** live-supported row vectors with odd totals at the two ends can be joined. Their overall sum is even. The all-zero relation with no live rows satisfies the implication vacuously.

Mark a link released by any positive certificate of this property. For instance, test that all link symbols are connected, which holds if even one row is repeated over the entire alphabet. A second option is [the interval test](projection.md#using-fewer-virtual-coordinates) with one representative and a fixed upper mask whose violations are excluded. It can release links even when most symbols are unavailable. Combine sufficient tests by OR. The marks are used for guarding. **They are absent from the selector weight.** Let $`H_x`$ contain all remaining outside links. No literal revealing an absent release is supplied to the circuit.

## Choosing groups without their names as inputs

Use the [catalogue](../l3-row-mass/growth.md#uniform-prices) of $`O(P^{5/4})`$ sets of size at most $`V=O(\ell X^\gamma)`$, restricted to outside owners. Include singletons. Here $`X\ge1`$, $`G=1+\log_2 X=o(\ell)`$ and $`\gamma`$ is fixed. Require each component of $`H_x`$ to be contained in some catalogue set.

Specify a binary DAG of subsets of $D$, rooted at $D$. A split partitions its set into two disjoint children. A choice takes alternatives for the same set. A leaf with set $T$ may be used with **any** catalogue set $S$ containing $T$ for which

```math
 \mathrm{Reach}_{H_x}(T)\subseteq S,\qquad
 \mathrm{Reach}_{H_x}(T)\cap(D\setminus T)=\varnothing .          \qquad (12)
```

Paths of length zero count. This groups together all components meeting $T$, including ones that meet only one site there. The second test prevents using a component twice. Empty $D$ needs only a zero sum. All containment and separation conditions are positive in release bits. Compute their failures by monotone reachability in formal unreleased bits, then exchange AND and OR and swap constants to compute the dual directly on release bits. One transitive closure serves all tests. Require a valid grouping, computed by OR over allowed leaf witnesses, AND at splits and OR at choices. Include these requirements in the positive support. This allows infeasible groupings to depend on the current word.

For $S$ in the catalogue, test the outside affine system on $S$, with all cycle equations, totals, allowed contacts and link pair variables on internal links. At each outgoing outside link use just independent live row variables at the inside end. This relaxation is necessary for the restriction of any genuine solution. Call this the plain test. Require **all** plain tests. For each $T,S$ as above also test with one equation

```math
                         \bigoplus_{v\in T} s_v=c
```

for each bit $c$. OR these answers at the leaf over $S$, gated by (12). Compute the two attainable sum bits at a split by binary XOR convolution, using two conjunctions and one OR per output. Take bitwise OR at a choice. Test $b$ at the root.

A full solution supplies a witness in every plain test and gives the correct partial sum along any valid grouping. Conversely, a successful computation selects a grouping and a witness at every chosen leaf. Restrict each to the union of the components meeting that leaf. These unions are disjoint by (12) and cover every component with a contact in $D$. For every other component take the plain witness from a containing set and restrict it. All obligations discarded across restrictions occur at released links. Even a row assigned using an internal pair before restriction is live if nonzero. Thus the odd-total argument joins every discarded link, including between two groups. The sum (11) remains intact. This proves both directions on the guarded branch.

The size of an individual group is now limited by containment in $S$, **independently** of the number of assignments it admits. A tree of alternative cuts can represent exponentially many partitions, for instance independent choices between two ways of pairing four subgroups at successive disjoint places. Endpoints separated on some inputs may require a common group on others. This differs from the earlier [bag computation](../l3-coupled-marginals/moving.md#a-tree-of-possible-sites), which allows a more general coupling at a cost exponential in the number of bits at a bag. Here a single sum suffices at each leaf. Substituting separate marginal tests for this joint equation fails already for the [two-site equality example](../l3-coupled-marginals/layouts.md#a-counterexample-to-using-only-single-site-tables).

## Size with one actual selector

The selector vector consists of the outside pair bits, the contact bits, and permissions on unlinked outside sockets. Their count $N$ is $O(P)$. A pure live row on an always released link may replace its pairs throughout. Within a local test, live bits for outgoing links can be formed by OR of its incident pair bits. Thus each predicate has support $O(V)$ in the indicated vector and is positive as a function of **independent** bits there. Signed size is polynomial in $V$ by binary elimination on the coefficient equations. Enable a variable only when its bit is one. Separate masks and reach tests never enter that elimination. Computing all fields positively costs $O(P)$.

At any integer width $`2\le w\le w_0=\lfloor c_0\ell/G\rfloor`$, use the [cleared-subset construction](../l3-coupled-marginals/quotient.md#decision-cost) with $`c_0`$ sufficiently small. For each predicate $f$ on support $A$, build positive thresholds of $`|x_A|+wf`$ in its own fields. Only a strip of $w$ weights needs signed computation. Negative literals are replaced recursively by clearing that coordinate and lowering the upper endpoint. The log of the number of cleared sets at support $`V'\le C_1\ell X^\gamma`$ is bounded by

```math
 (c_0\ell/G)(\log_2(2eC_1/c_0)+\log_2 G+\gamma\log_2 X)\le\ell/2
```

eventually, enlarging $`C_1`$ to cover all constants. This count includes the empty set by the binomial sum estimate. Add the count of outside fields by a triangular table. Thus each predicate costs $`O(P^2)`$ including every cut and lookup. Given the index $`r=\lfloor|x|/w\rfloor`$ on the whole vector, cut $(r+1)w$ returns exactly $f$. Correlation of fields has no effect on the identity.

With $O(P)$ grouping nodes there are $`O(P^{9/4})`$ predicates. The joint price is $`O(P^{17/4})`$. Transitive closure costs $`O(P^3)`$. After it, (12) for each candidate containment costs $O(PV)$, since $`|T|\le V`$ or we skip the candidate. The plain component checks, all split and choice gates and the two guards fit in the stated total. A height $`1+\lfloor N/w\rfloor`$ suffices. Width $`w_0`$ gives the interior NOT count at most $`\ell-L+\log_2 G+O(1)`$, uniform in the placement scale.

## Overlapping branches

One can also take up to $`P^2`$ pairs of positive supports $`B_i`$ and upper domains with positive violations $`E_j`$, provided **each** compatible pair has the indicated implementation. For instance, on a common $U$ use different release certificates, groupings and sets of links required released for each $i$. Require enough connections in each support for the union of permitted contact symbol sets. Use different upper masks $j$ on those symbols and on the outside rows. With a common allowed site set take (12) for that set, independent of the upper mask. The pair may omit forbidden rows and replace the compulsory released links by live rows when computing its own index and local equations. For a mask with forbidden rows omit them only if the whole row is forbidden. Partial masks retain paths computed in the current graph. These choices supply the cross pairs, including off the original proposed products.

The [minimum and maximum construction](synchronize.md#combining-local-decisions) uses just one index of the maximum height. In particular two supports can demand release on opposite link sets, both satisfied when both sets repeat. On this overlap the contributions of fully connected live rows at a link with $m$ live rows can be $m$ in one index and $`\binom m2`$ in another. Varying a permitted row can change their difference. No fixed additive offset is required. An OR of answers evaluated at the wrong indices would have no correctness guarantee.

On a source of size $s$ and $k$ NOTs take the [full route](synchronize.md#full-physical-circuit-and-label-set) with leading zeros. The joint prices for $B$ compatible or tabulated pairs are

```math
 H=O(1+P/w),\quad k'=2+\max(k,\lceil\log_2 H\rceil),\qquad
 s'=s+O(B P^{17/4}+k).
```

Incompatible pairs may use arbitrary interior results on their empty domain. Count their table entries too. For $B=1$ or $`B\le\sqrt P`$ slack $`P^5`$ suffices at the literal cap with logarithmic $k$, and for $`B\le P^2`$ slack $`P^7`$ suffices. Any fixed degree above eight suffices for a saturated source. For the [known full source](../l3-review-windows/review.md) the joint price is below $`P^8`$ eventually. The numerical union bound $H-1$ is simultaneous across every compatible product whose two positive endpoints stay in the union of the guarded branches. It includes any movement of probes or aliases that leaves the guards valid. There is no new conditioning cost.
