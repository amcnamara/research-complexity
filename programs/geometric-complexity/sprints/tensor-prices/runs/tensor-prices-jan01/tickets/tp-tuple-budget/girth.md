# A near-cubic inequality requirement for flow lifts

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · author argument, 1 January 2027. This supersedes the node restriction of [the first flow estimate](flow.md). It uses [the stronger restriction](spread.md), [linear selection](selection.md) and [positive conversion](spans.md).

**Result for the original test.** Fix $`0\lt\epsilon\lt1`$. Take any added body with a presentation
```math
 Q=\pi\{x:Ax=b,\ x_e\in I_e,\ e\in[p]\},\qquad p=O(n^{3-\epsilon})
```
as in [the interval formulation](flow.md#1-a-necessary-condition-on-every-presentation). Each interval coordinate has at least one finite endpoint. Either of the following hypotheses suffices.

1. The equation matrix $A$ has at most two nonzeros per column, with arbitrary real values. This includes capacitated flow systems on arbitrary graphs.
2. The kernel of $A$ is the row space of a matrix with at most two nonzeros per column. This includes arbitrary potential differences with interval constraints.

The [independent product test](../../../../TRANSFER.md#6-coordinated-recovery) then attains
```math
 m=\lfloor n/12\rfloor,\qquad (3/2)^{m/t}\ \ge\ \exp(\Omega(n^{1/32})).
```
In particular **no affine image of a capacitated flow lift at the counting budget escapes**. The statement allows an additional summand resolved by a constant number of rounds of $`\exp(n^\theta)`$ affine comparisons for any fixed $`0\lt\theta\lt1`$, or whose support is already affine on the initial cube. Products of finitely many interval systems of the two kinds are allowed, using the bound on total size. All maps may be chosen after seeing the body. The score lower bounds the price of one exact joint factorization of that body.

These restrictions concern the existence of a particular presentation. There is no claim that all lifts of small cost have either property. For ordinary flows any entirely free arcs can first be eliminated. In a component of free arcs, summing balances is necessary and sufficient, since a tree of those arcs can supply any zero-sum residual by eliminating leaves. The tree completion is affine, and discrepancies between completions have zero image by boundedness. Contract each such component, retaining loops if necessary. Fixed arcs can be deleted by substitution. Thus with lower and upper bounds charged individually, the number of remaining coordinates is at most the inequality budget even allowing free arcs. For general two-entry columns the same elimination works by taking the quotient by the span of the free columns. Each connected component of their support graph contributes at most one dimension in the quotient, since a two-entry column makes its two coordinate units proportional modulo that span. A one-entry column simply kills a unit. An affine completion exists by a linear section on the span.

## 1. How much rank a sparse presentation can retain

Use $`G_\ell(A)`$ from [the deletion argument](flow.md#1-a-necessary-condition-on-every-presentation). For $`k\ge2`$ and $`p\ge1`$ both cases above satisfy
```math
 G_{4k}(A)=O\left(\frac{p\log(2p)}{k}\right).                              \qquad (1)
```

**Two entries in the equations.** Fix any retained set $J$ with no dependency of size at most $4k$. Make a multigraph whose vertices are the rows, with an edge for a column, joining the two entries or making a loop at a sole entry. Zero columns cannot remain. A connected subgraph on at most $4k$ edges has at most one cycle, since more edges than vertices would force a column dependency irrespective of values.

Remove isolated vertices and peel vertices of degree one, counting a loop twice. A leaf equation forces its one variable to zero in any dependence, so nullity is unchanged. In the remaining graph write $e,v,c$ for the numbers of edges, vertices and components. The empty case is immediate. The columns of a spanning forest are independent by the same leaf argument, so the nullity is at most $`e-v+c`$. Components with $`e_i=v_i`$ contribute at most one each to this estimate but can have nonzero nullity only when $`e_i\gt4k`$. Every component with more edges than vertices also has more than $4k$ edges. Thus the sharper bound $`e-v+e/(4k)`$ suffices, by dropping the small unicyclic components from the component term.

At any two ordered endpoints there are at most three walks of length $k$ without an immediate edge reversal, distinguishing the two traversals of a loop. Otherwise four distinct walks would have a connected union with at most $4k$ edges, hence at most one cycle. In a tree such a walk is the unique simple path if it exists. In a unicyclic graph a walk avoiding the cycle edges is unique if possible. A walk using the cycle has forced approach and exit through the trees attached to the cycle. Its length fixes how many cycle edges it uses, with just two choices of orientation. This also handles loops and two-edge cycles.

Start a random walk with a uniform oriented edge, then pick uniformly among continuations excluding the reverse edge. Every oriented edge is uniform at each step since an edge leaving vertex $i$ has $`d_i-1`$ possible predecessors each sending probability $`1/(d_i-1)`$ onward. With $P$ the probability of the realized walk, in binary logarithms
```math
  \log_2(3v^2)\ \ge\ \log_2\mathbb E(1/P)\ \ge\ \mathbb E\log_2(1/P)
  =\log_2(2e)+(k-1)\frac{\sum_i d_i\log_2(d_i-1)}{2e}.
```
The first inequality counts the possible walks. Since $`d_i\log_2(d_i-1)\ge d_i-2`$, this gives $`e-v\le e\log_2(3v^2)/(k-1)`$. Use $`v\le e\le p`$ to obtain (1).

**Two entries for potential changes.** Write $`\ker A=\{W^\top y\}`$ for the indicated sparse matrix $W$. To obtain changes supported on $J$, impose all equations $`(W^\top y)_i=0`$ off $J$. In the graph of two-entry columns off $J$, each component permits at most one parameter, since each edge prescribes a nonzero ratio. Single entries or cycles can force zero. Different components are independent for these constraints. Choose one spanning vector per surviving parameter, supported on that component. The images of these vectors span the changes supported on $J$, and across the images each index occurs at most twice. Any nonzero image uses more than $4k$ indices by independence. Thus the dimension is at most $`2p/(4k)`$. This proves (1) and includes the special case of a potential matrix with signed unit entries.

For block diagonal systems the nullities add, as do the bounds from (1).

## 2. Charging a single physical lift

More generally take **any** polynomial-size interval presentation and any fixed $`0\lt\alpha\lt1`$. One surviving cube of $`q=\Omega_\alpha(n)`$ labels at one face has reading rank at most $`G_{\lfloor n^\alpha\rfloor}(A)`$. Indeed apply the optional preliminary rounds first. Then take the list of readings of all support-minimal dependencies of size at most $`\lfloor n^\alpha\rfloor`$. There are at most $`(1+p)^{n^\alpha}`$. For $`\alpha\lt\gamma\lt1`$ this is at most $`\exp(N^\gamma)`$ at the current linear size $N$. Apply [one round](spread.md). All listed directions with zero reading at the tight base have zero reading on all new rows. Reduce the common dilution if necessary to keep all strict losers at that base out on the new hull. The [face and deletion proof](flow.md#1-a-necessary-condition-on-every-presentation) now applies without change. It requires no vanishing on old rows away from the new cube.

Consequently escape from all tuples of score at least $`n^{2+\delta}`$, for any fixed $`\delta\gt0`$, requires a column restriction in **every** such presentation with every $`\lfloor n^\alpha\rfloor`$ or fewer columns independent and
```math
 \text{nullity}\ \ge\ 1+q+\binom q2-O_\delta(\log^{64}n)=\Omega_\alpha(n^2).
```
This much independent variation must remain visible on the new rows. The constants allow the stated preliminary rounds.

For either sparse system use $`\alpha=1-\epsilon/2`$, $`k=\lfloor n^\alpha/4\rfloor`$. Equation (1) gives $`G_{4k}=O(n^{2-\epsilon/2}\log n)=o(n^2)`$. Hence the deficiency on this cube is $`\Omega(n^2)`$. [Selection](selection.md) and [conversion](spans.md) give an exact test on $`\Omega(n^{1/32})`$ bits at one actual vertex. [Grouping disjoint blocks](flow.md#2-capacity-constraints-and-the-size-of-the-graph) gives the asserted price. There is no multiplication of costs of unrelated faces or subgraphs. Ties and nonwinning columns all remain in the original table.

## 3. Boundary of the conclusion

The graph can have as many nodes as the lift permits. Capacities may be tight on large faces, and an entire cycle space may be invisible. The bound counts only changes still needed after deleting invisible directions. For the special case of ordinary incidence columns, a simple cycle already gives a dependency and the walk count can be tightened. Neither a constant improvement nor a bound on the number of original vertices of $Q$ is needed.

For a dense presentation at cost $`O(D\log D)`$ even the independent-column condition through $`n^\alpha`$ does not suffice to force escape, as [the interpolation example](flow.md#3-stress-tests-and-scope) illustrates. General slack presentations can have that much independence. The deduction is a restriction on how the designer may achieve a low price and an exclusion of two classes of lifts. It leaves open whether $`B(n)=\min_Q(\mathrm{xc}(Q)+\mathrm{rank}_+(S_Q))`$ exceeds counting order. It gives no new unconditional price for the full virtual objective $V$.
