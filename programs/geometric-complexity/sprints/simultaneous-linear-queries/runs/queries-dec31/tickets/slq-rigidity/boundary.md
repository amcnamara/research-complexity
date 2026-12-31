# Expanding lists that defeat the frequency tests

**RIGIDITY · limitation of the method.** For each sufficiently large $u$ there are prescribed lists of size $`O(u)`$ on $`L=u^3`$ labels such that

* every family of queries passes the subset union rank test,
* no real dictionary answers all queries on these lists,
* the [group obstruction (7)](rank.md#stronger-statement) and the [hierarchy obstruction (16)](hierarchy.md#weights) cannot certify this failure by their frequency hypotheses, even with polynomially many copies and query-dependent assignment to copies.

Moreover at size $`O(u\log^2 u)`$ all of these properties coexist with INFORMATION's **common local rank table and local real witnesses on every region of at most** $`(1-1/\log u)L`$ **labels**. For each fixed height the lists may be chosen for all polynomially bounded routings (with any fixed exponent, for large enough lengths). Here and throughout, the witnesses may disagree on actual coefficients. This uses [INFORMATION's local argument](../slq-information/local.md) at `ec1ef7703daa3edfcc6fb5792f3f0da248835b54`. The change is a distribution of lists that cannot be separated into weakly correlated groups.

These are adverse incidence patterns, **not dictionaries**. They rule out deducing the frequency hypotheses just from the indicated rank and list tests. In particular they do not exclude a proof that uses the numerical decoder blocks of an actual factorization.

## Graph and distribution

Use $n$ vertices, where $n$ is a multiple of four and either $`n=Cu`$ for a sufficiently large absolute multiple of four $C$, or $`n=4\lceil100u\log^2 u\rceil`$. Put

```math
 q=\lfloor\sqrt{L/n}\rfloor,\qquad L'=nq^2,\qquad L'/L=1-O(1/q).
```

Choose a cycle and a perfect matching between its first and second halves so every vertex set of size between $`n/4`$ and $`n/2`$ has at least $`\xi n`$ edges leaving it, with $`\xi=1/1024`$. Parallel edges are harmless. Here is an existence check. For the cycle alone there are at most $`2\sum_{j\le \xi n}\binom nj`$ sets with so few boundary edges, by recording the initial bit and its changes. For a uniform matching, if the two side sizes of the set differ by more than $`\xi n`$ we are done. Otherwise the first side size $l$ lies between $`n/9`$ and $`n/3`$. Its random matched image would have to differ from the second side in at most $`\xi n`$ positions. The probability is at most

```math
 \frac{\sum_{j\le\xi n}\binom{n/2}j}{\binom{n/2}l}.
```

Both small binomial sums are at most $`2^{n/50}`$ for large $n$ by $`\binom nj\le(en/j)^j`$. The denominator is at least $`2^{n/9}`$ by symmetry and $`\binom mk\ge(m/k)^k`$. A union bound works.

Orient the cycle consistently and the matching from the first half to the second. For each nonzero grid query independently draw a uniform assignment of symbols in $`\mathbb Z/q\mathbb Z`$ to the edges, subject to incoming sum equaling outgoing sum at each vertex. The list contains one label per vertex, consisting of the vertex name and the ordered pair of incident cycle symbols. This pair determines the matching symbol as well. There are $`L'`$ possible labels. Pad the label universe to $L$. Use an empty list at zero.

Symbols on any edge set whose deletion leaves a connected graph are independent uniform. Indeed, choose arbitrary symbols off a remaining spanning tree. The tree symbols are then unique by removing leaves, with the last equation automatic. Split each half of the cycle into its odd and even positions. In any one of the resulting four classes, delete both cycle edges incident to every vertex of that class. They are distinct and the other half of the cycle stays connected, with the matching reaching every deleted-edge vertex. Thus the vertex labels within a class have independent uniform pairs. Each local edge symbol, including a matching symbol, is individually uniform.

## Rank tests and failure of realization

For a fixed set $R$ of $w$ labels write $`w_v`$ for the number belonging to vertex $v$. A list fitting in $R$ must fit on each class. The probability is at most the geometric mean of the four class probabilities and therefore at most

```math
 \left(\prod_v (w_v/q^2)\right)^{1/4}
 \le (w/L')^{n/4}. \qquad (23)
```

For $`k\le u`$ nonzero queries and a containing set of $`uk`$ labels, union over choices costs at most $`u^{7uk}`$, while (23) contributes at most $`(2/u)^{nk/4}`$. Sum over $k$. With high probability every such union has size at least $`uk`$, which implies every subset rank test by taking at most $u$ independent queries.

For the larger $n$ use $`\eta=1/\log u`$, $`H=\lfloor\eta u^2/2\rfloor`$. In [INFORMATION (10)](../slq-information/local.md#lists-with-enough-expansion) substitute $n$ here for the list size there. The three simultaneous expansion estimates still hold.

1. For $`1\le k\le H`$, take $`w=2uk\le\eta L`$. The factor $`(w/L')^{nk/4}\le 2^{-nk/4}`$ beats $`u^{10uk}`$ choices of queries and containing sets.
2. For $`H/2\le k\le H`$, take $`w=\lfloor(1-\eta/2)L\rfloor`$. Now $`w/L'\le1-\eta/3`$, so the probability factor is at most $`\exp(-\eta nk/12)`$. This beats $`u^{16uk}`$ choices, counting the omitted labels instead.
3. For $`2\le k\lt n/u`$, expose the first list. A union of at most $`n+uk`$ fits in this list plus $`uk`$ labels. There are at most $`u^{7uk}`$ choices including the queries, and the remaining independent lists contribute at most $`(2n/L')^{n(k-1)/4}`$. For $`k\ge n/u`$ the first expansion estimate already suffices.

The cited argument from (10) to (11)–(13) there is deterministic. It supplies the common rank function and local witnesses, including the exact ranks upon removing any subset of a single list. In particular these local tests model essential readings.

For either size the [global impossibility argument](../slq-information/local.md#why-no-global-dictionary-works) applies unchanged. For clarity, for each fixed dictionary the expected number of nonzero queries answered is at most $`M=(u^4)^{\lfloor n/u\rfloor}`$ by identical list laws and the pivot count per list. Independence across queries bounds the chance of $`8M`$ successes by $`(e/8)^{8M}`$. The [Rónyai–Babai–Ganapathy argument](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=5) there bounds the number of distinct success tables on **all possible** query/list pairs by $`\exp(O(u^7\log u))`$ using minors in the $`u^5`$ real dictionary entries. Take one representative per table before the draws. Since $`M\ge u^{4C}`$ eventually, the union bound still tends to zero. This use of independence is why nonrealizability does not transfer to an arbitrary supplier's chosen lists.

## Uniform control of small sets of symbols

Use uniform queries on any translated and nontrivially rescaled Boolean cube in the grid, or on the whole grid. Put $`\delta=\xi/1000`$. At each incidence of an edge with a vertex, mark any subset of the $q$ symbols. For each fixed $`\beta\gt0`$ needed below, choose a sufficiently large constant $`K_\beta`$. If in total at most $`3nq/K_\beta`$ symbols are marked across incidences, then on all but a $`2^{-u/2}`$ fraction of queries fewer than $`\beta n`$ incidences see a marked symbol. The bound holds simultaneously for all these marking rules and cubes, for each fixed finite collection of parameters.

Indeed for one query, $`\beta n`$ hits require at least $`\beta n/12`$ vertices in one class to have a hit. Within this class the indicators are independent with summed means at most $`3n/K_\beta`$. The probability of at least $`r=\lceil\beta n/12\rceil`$ such vertices is at most $`(3en/(K_\beta r))^r`$ by the subset bound. Choose $`K_\beta`$ so the resulting union bound over four classes is at most $`2^{-2n}`$. For $N$ queries in the test distribution apply the same subset bound to $`\lceil 2^{-u/2}N\rceil`$ bad draws, treating zero separately as having no hits. This gives a doubly exponentially small failure probability since $`N\ge2^u`$. It beats the $`2^{3nq}`$ possible marking rules and the number of cubes, at most $`(u^4)^{u+1}`$. One may also condition on events of original probability at least $`2^{-u/4}`$, losing only a factor $`2^{u/4}`$ in the exceptional fraction.

In particular a set of at most $`u^2`$ labels contains fewer than $`\delta n`$ selected labels off the exceptional set, by marking the corresponding matching symbols at their vertices. Choose $C$ so large that $`u^2\le3nq/K_\delta`$ for both list sizes. Any polynomial number of sets can be tested together, even when chosen after the lists, because the exceptional estimate is uniform.

## Why no grouping has the required frequencies

Here is a common relaxation of the two sufficient tests. Ignore any $`u^2`$ fixed labels. One may also suppress at most $`u/8`$ selected positions on average. Route each remaining selected label to a copy of that same label in one terminal group. Routing may depend on the query. Allow polynomially many groups with fixed contents. A tree of fixed height $h$ organizes the groups at its tips, with the root at depth zero. Write $`p_t`$ for the probability that at least one copy is routed into subtree $t$. Take $`p_{\rm root}=1`$.

Assign each copy $i$ a nonnegative weight $`a_i`$, with total at most $u$. Write $`a(t)`$ for the sum of weights in subtree $t$. Suppose

* the expected sum of widths of active terminal groups is $`o(u^2)`$,
* for copies $i,j$ in distinct terminal groups with lowest common ancestor $t$, their routing events obey
```math
 \Pr[i,j\ {\rm used}]\le R_t a_i a_j,\qquad\space
 R_{\rm root}=u,\qquad R_t=\sqrt u/p_t\quad(t\ne{\rm root},\ p_t\gt0). \qquad (24)
```

For (7), use one level, assigning $`a_i=uw_g`$ to each copy in terminal group $g$. Then (24) follows even from the activation probabilities, and (7) bounds expected activated width. For the sufficient test using (16), use a singleton group per leaf with $`a_i=\alpha_i`$. Its small total leaf weight, $`\alpha_t\ge p_t/\sqrt u`$ off the root, and (16) imply these hypotheses. Indeed the expected active singleton width is at most $`\sqrt u\sum_i\alpha_i\le u^{3/2}`$. The fixed-constant hypothesis (14) with the short-list bound used in that proof is therefore also excluded. The original activation probabilities may overcount actual uses, which only strengthens the comparison. The rare-query deletion there costs a negligible fraction. If local suppression is measured by rank, the same count argument works for the local rank model where $k$ removals from one list lose $`\min(k,u)`$ dimensions, except that one must discard queries losing all $u$ dimensions, of probability at most $`1/8`$. No rank property of a nonexistent global decoder is asserted.

We prove these hypotheses inconsistent. Call the graph edge between two retained vertices **cut at** $t$ when their routed copies lie in different children of $t$ and have lowest common ancestor $t$. We control these cuts only at nodes with more than $`n/2`$ routed vertices, called large nodes. There is at most one per depth.

At each node $t$ of depth $d$, for every oriented incidence $`(v,e)`$ and symbol $j$ count the total weight of copies in the node with vertex $v$ and symbol $j$ on edge $e$. The sum of these counts is $`3a(t)`$. Mark counts greater than $`K_{\beta_d}a(t)/(nq)`$ with $`\beta_d=\delta 2^{-d}`$. If $`a(t)=0`$ mark nothing. The uniform estimate shows that for a typical query at every node fewer than $`\beta_d n`$ edges touch a mark. The constants for the root depend only on $`\delta`$.

For unmarked edges the expected number cut at $t$, without requiring it to be large, is at most

```math
 \frac{3 K_{\beta_d}R_t a(t)^2}{nq}. \qquad (25)
```

Indeed the two endpoints must have the **same** edge symbol. Fix one copy and incident edge. The other endpoint's compatible unmarked copies have total weight at most $`K_{\beta_d}a(t)/(nq)`$. Apply (24), then sum over the three incidences and all copies. This overcounts each successful cut, which is harmless.

At the root (25) is at most $`3K_\delta u^3/(nq)`$. Since $`q\ge\frac12\sqrt{u^3/n}`$, choose $C$ large enough for this to be at most $`\delta n/100`$. At each other depth skip nodes with $`a(t)\gt 2^d n p_t`$, giving probability at most $`2^{-d}u/n`$. For the remaining nodes at depth $d$ sum (25) to get at most

```math
 3 K_{\beta_d} 2^d\, u^{3/2}/q=o(n)
```

for either size. This is summable over the fixed height. Thus with positive probability all of the following hold, by Markov's inequality and the union bound, taking $C$ sufficiently large.

1. Fewer than $`2\delta n`$ vertices are omitted in all, including suppression, and the query is nonzero.
2. No skipped node is active. There are fewer than $`\delta n`$ unmarked cuts at all remaining nodes combined. The marked cuts on large nodes total at most $`2\delta n`$.
3. Every active terminal group has width at most $`u^2`$ by the expected width bound. None contains even $`\delta n`$ selected labels, by the uniform estimate.

This is impossible. Start at the root. Repeatedly split the unique large part, if present, into its children. Keep omitted vertices as singletons. The total graph boundary between parts during this process is at most $`6\delta n`$ edges incident to omissions plus $`3\delta n`$ cuts. If every part has size at most $`n/2`$, a union of parts has size between $`n/4`$ and $`n/2`$, by taking one such part or accumulating smaller parts. This contradicts expansion. So a large part persists down to a terminal group, contradicting item 3.

The construction works for any fixed height and polynomial bound on copies. It also works for each fixed finite set of the distributions just described. It does not test arbitrary changes of basis among the labels before routing, arbitrary new queries or subspaces tailored to the actual values of the decoder coefficients. The next rank step would have to use more than the scalar frequencies and local rank data retained here.
