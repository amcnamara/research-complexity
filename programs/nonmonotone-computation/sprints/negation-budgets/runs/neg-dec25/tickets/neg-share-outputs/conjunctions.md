# Conjunction outputs leave exactly a smaller unassisted problem up to polynomial factors

Suppose every shared bit is a conjunction of raw literals. Its negative is still allowed as a literal of a column. Allow arbitrary overlap, width and reuse across the $g$ conjunctions. Let $`m=n-g\ge 3`$, and let $`C_{\land}`$ and $`C_0`$ refer to the infima in [the same model](elimination.md), with these helpers and with none. Then for each of support and absolute mass,

```math
C_0(m,\epsilon)\ \le\ C_{\land}(n,g,\epsilon)
\ \le\ (1+n^2)C_0(m,\epsilon)+n^3+n . \qquad (4)
```

The upper transformation preserves both costs to the indicated bounds on the very same pair of lists. It uses only $`O(n^2)`$ preprocessing gates. The lower transformation works for arbitrary Boolean functions of a **common** set of $g$ fixed raw cubes even with many such outputs.

## Demoting one vertex per test

Keep a free leading block and an ordered tail, initially empty. The block beats the tail. Process each test once. If a comparison of the test is still free, choose one such required direction $`u\to v`$ and move $u$ to the **front** of the tail. Now $v$ beats $u$ forever and the conjunction is false. If there is no such comparison the test is constant already. No previous decision is undone. In particular if $v$ later moves, it moves **ahead** of $u$. Arbitrarily complete the tail to size $g$.

All fixed helper literals are now constant on an entire copy of the $m$-vertex problem. In every surviving column a star still needs its internal star, and a triangle must be internal since the cut points forward and the tail is transitive. Restricting and merging can only decrease either cost. This proves the first inequality. There is no exponential expansion of negative conjunctions.

The same argument applies if the entire preprocessing has $r$ distinct ORs and nonliteral NOTs. Expand only through AND gates as in [the cone argument](https://github.com/amcnamara/research-complexity/blob/4285daa839b75a816df7bb203cc578007ad0137e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-failures/cones.md), recording a cube for each incoming wire to one of the special gates and for each final output. The shared total is at most $`2r+g`$. Thus $`n-2r-g`$ can replace $m$ in the lower bound whenever at least three remain.

## Repairing a prefix answer

Expose $`P_j`$ for $`m\lt j\le n`$ as defined in [the record construction](elimination.md). If some exposed record is true, gate by its being the last one. The gate here is a single column condition on the helper literals. Use that case's star and first-upset triangle columns. The output tests specifying the chosen index are $`P_j`$ and all later record negatives. This part gives one exactly whenever a late record exists.

Otherwise require all exposed bits false and start with an arbitrary unassisted list at error $`\epsilon`$ on the first $m$ vertices. Keep each column specifying a triangle, including all its extra tests. For every remaining column choose its specified prefix star at $j$. Keep the column and all its literals as a factor and multiply by the following sum.

* Use the additional wins of $j$ over **all** later vertices beyond $m$.
* For each $`h\gt m`$ require $h$ to be the first such vertex beating $j$. Require $`k\lt h`$ to be the first earlier vertex beating $h$, for each choice $`k\ne j`$.

On this branch $`P_h=0`$ and such $k$ exists when $h$ is needed. Then $j$ beats $k$ by the prefix star or by minimality of $h$. Thus each replacement column specifies a full raw star or all three raw edges of a cycle, including the edge $`j\to k`$. Exactly one summand applies whenever the old prefix star holds. So the entire sum, including any original error, agrees pointwise with the old list on this branch. There are at most $`1+n^2`$ copies per old column and fewer than $`n^3+n`$ additional unit terms. No coefficient becomes input dependent.

## Consequences

At zero error, polynomial cost in $n$ for either resource is equivalent to

```math
\log^2(\max\{3,n-g\})=O(\log n).
```

Indeed apply [both exact bounds (2)](elimination.md) and the [simultaneous upper bound](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) to (4). If fewer than three vertices remain use the construction with three and pad with unused outputs. As usual restrict $g$ to polynomial size for explicit output lists. This sharpens a bit-count comparison between logarithmic and linear budgets. Almost every record can be necessary under the conjunction restriction, even though the last record alone in binary suffices for unrestricted preprocessing.

For fixed error $`1/3`$ the [unassisted superpolynomial bound](https://github.com/amcnamara/research-complexity/blob/150524b8f2e26ccc14fed58822e53d323ee8a09f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/result.md) requires $`n-g\le n^{o(1)}`$ for polynomial cost. Otherwise along some subsequence $`m\ge n^\delta`$ for fixed $`\delta\gt 0`$ and every polynomial in $n$ is bounded by a polynomial in $m$. The exact construction still suffices in the range just proved. Equation (4) transfers any further rate improvement in either direction. In particular even logarithmically many conjunctions leave both superpolynomial obstructions intact.
