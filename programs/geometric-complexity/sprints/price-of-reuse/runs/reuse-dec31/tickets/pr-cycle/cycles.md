# How much of a diagonal can one inequality pay?

**CYCLE · author argument for [test (3)](../../../../SPRINT.md#b-test-whole-rank-one-contributions).** All crosses matter. On a finite table, directed cycles give an exact description of the diagonal of one dominated nonnegative product. Even tests of increasing length can miss an unbounded factor. These conclusions concern the selected diagonal. The value on all admissible pairs of lifts remains open.

## 1. Feasible shares and separation

Let $A$ be entrywise nonnegative with positive diagonal, indexed twice by the same finite set $I$. Write $`P(A)`$ for the maximum in (3). Put $`d_i=A_{ii}s_i`$ for proposed shares $`0\le s_i\le1`$. Then $d$ is the diagonal of some $`0\le uv^\top\le A`$ with $`u,v\ge0`$ exactly when every directed simple cycle $C$, including loops, satisfies

```math
 \prod_{i\in C}d_i\le\prod_{i\in C} A_{i,C(i)}.                      \qquad (4)
```

Here $`C(i)`$ is the successor. Necessity follows by permuting the column factors in the product. For sufficiency work on $`S=\{i:d_i\gt0\}`$, returning the zero product if empty. Every cross there is positive by the two-cycles. Give edge $`i\to j`$ multiplier $`M_{ij}=A_{ij}/d_i`$. Every closed walk has product at least one by splitting at repeated vertices. Take $`v_j`$ the smallest product on a walk from a fixed root to $j$, allowing the empty walk. Erasing cycles proves existence and positivity. Then $`v_j\le v_i M_{ij}`$, so $`u_i=d_i/v_i`$ works. Zero out both factors off $S$. In particular a missing diagonal never demands a nonzero cross. Any additional unselected rows and columns can be zeroed too.

This also separates a proposed weight vector $`x\ge0`$ in (3) by a finite test. On each nonempty support with positive crosses use variables $`t_i=\ln s_i`$ and impose

```math
 \sum_{i\in C}t_i\le\ln\prod_{i\in C}(A_{i,C(i)}/A_{ii}).
```

It suffices to check $`\sum_{i\in S}x_i\exp(t_i)\le1`$ at the vertices of these polyhedra. Indeed from a point with deficient active rank, move on a nonzero line preserving all tight constraints. The loops $`t_i\le0`$ bound at least one direction. With two finite endpoints convexity permits a move to one without decreasing the objective. With one infinite end the direction toward the finite end is coordinatewise nonnegative, so take that end. Active rank increases each time. This test need not be efficient. Checking a single proposed share vector via (4) is a different question.

A useful upper certificate for $`P(A)`$ consists of products $`U^l`$ individually dominated by $A$ and coefficients $`c_l\ge0`$ with $`\sum_l c_l U^l_{ii}\ge A_{ii}`$ on each diagonal. Multiplying the tests by $`c_l`$ and adding yields $`P(A)\le\sum_l c_l`$. Such a cover need not sum to $A$ on the crosses. Conversely the actual negative lift in (1) gives an exact sum using one term per physical inequality. These arguments use the same columns at every row. Positive row or column scalings do not change the attainable shares.

## 2. Exact dense controls

* With all entries one the value is one. On the identity of order $k$ the value is $k$ because each atom can touch at most one diagonal.
* With diagonal one and every other entry $`c=1/k`$, the value is $`k/(1+(k-1)c^2)`$. If the largest share $s$ is at most $c$, the total is at most one. Otherwise it is at most $`s+(k-1)c^2/s`$ by the pairs. Convexity on $`[c,1]`$ bounds this by the larger endpoint value. A product with both factors $`(1,c,\ldots,c)`$ and its permutations attain the bound, proving optimality of uniform weights by averaging. The reciprocal uniform energy in (2) agrees in all three controls.
* With diagonal one, forward three-cycle $`0\lt\varepsilon\lt1`$ and reverse $`1/\varepsilon`$, every pair permits both full shares. The forward constraint gives $`s_1s_2s_3\le\varepsilon^3`$. Since $`u+v\le1+uv`$ on the unit square, the total is at most $`2+\varepsilon^3`$. Every permutation of $`(1,1,\varepsilon^3)`$ passes (4). Thus the exact value is $`3/(2+\varepsilon^3)`$.

For $`k\ge2`$ take diagonal one, strictly upper entries $`\varepsilon`$ and strictly lower entries $`1/\varepsilon`$. Then

```math
 K_{ij}=1,\qquad P(A)=\frac{k}{2+(k-2)\varepsilon}.                  \qquad (5)
```

For every subset of $`r\ge2`$ indices, the increasing cycle returning to its first index bounds the product of shares by $`\varepsilon^{r-2}`$. Other cycles on these indices have at least one descent and give no stronger restriction. On the indices with $`s_i\gt\varepsilon`$ write $`s_i=\varepsilon^{1-z_i}`$, $`0\lt z_i\le1`$. Then $`\sum z_i\le2`$ by that subset bound, also true for zero or one such index. The chord inequality $`s_i\le\varepsilon+(1-\varepsilon)z_i`$ gives total at most the denominator in (5). Setting any two shares to one and the rest to $`\varepsilon`$ passes all the cycles. Averaging these diagonal vectors gives the matching upper certificate. In particular the gap against (2) can be linear in the table order. A triangle already detects an obstruction on this family.

## 3. When even long initial tests miss the obstruction

Fix a loopless digraph on $k$ vertices with no directed cycle of length at most $g$, $`g\ge2`$. Let $`\alpha`$ be the largest size of a vertex subset inducing an acyclic digraph. Use diagonal one, $`\eta=k^{-2}`$ on arcs and $`\eta^{1-g}`$ on every other off-diagonal. Any cycle of length at most $g$ passes (4) with all shares one, since a non-loop cycle must use a non-arc. Thus the relaxation using just these cycle constraints in the share test has value one. For the true test the vertices with $`s_i\gt\eta`$ induce an acyclic digraph by (4). Uniform weights therefore certify

```math
                 P(A)\ge k/(\alpha+k\eta).                           \qquad (6)
```

To specify simultaneous sizes take $`g=h`$, $`N=2^{h^2}`$, and include ordered arcs independently with probability $`p=N^{-1+1/(2h)}`$, excluding loops. Expected cycles of lengths two through $h$ number at most $`h\sqrt N`$. With probability tending to one there are fewer than $`N/2`$ such cycles. An acyclic set of size $`r=\lceil 4\ln N/p\rceil`$ has an order with no backward arcs, by repeatedly removing a vertex with no incoming arc. The probability of any such order is at most $`N^r\exp(-pr(r-1)/2)=o(1)`$. Delete a vertex from each short cycle in a simultaneous success. The surviving $`N/2\le k\le N`$ vertices have $`\alpha\lt r=o(k)`$. This proves a diverging gap while $`g\to\infty`$. It also makes the largest to smallest entry ratio exactly $`k^{2h}`$ when both types occur.

## 4. A limit on dense metric tables

Suppose after positive row scaling $`A_{ij}=d(x_i,y_j)`$ in a metric space and $`K_{ij}\ge\kappa\gt0`$ for **every** pair. Set $`a_i=d(x_i,y_i)`$, $`c=\kappa/3`$. Then

```math
 d(x_i,y_j)\ge c\min(a_i,a_j),\qquad P(A)\le\exp(2)/c^2.           \qquad (7)
```

Indeed a smaller cross would make the reverse at most $`a_i+a_j+d(x_i,y_j)\le3\max(a_i,a_j)`$, violating the pair bound. For any cycle of length $r$ write $`b_i=d(x_i,y_{C(i)})`$. At threshold $s$ mark indices with $`a_i\ge s`$. Between consecutive marks the path from the first start to the next end uses the crosses and the intervening unmarked diagonals in reverse. Its length is at least $`cs`$ by the first inequality, also if there is just one mark. These paths partition the crosses. Capping each contribution at one after division by $`cs`$ gives

```math
 \#\{i:a_i\ge s\}\le \sum_i\min(1,b_i/(cs))+
                    \sum_{i:a_i\lt s}\min(1,a_i/(cs)).
```

Integrate against $`ds/s`$ from a positive $t$ smaller than every $`a_i,b_i`$ to infinity. Each left contribution gives $`\ln(a_i/t)`$. The two right contributions per index give $`\ln(b_i/(ct))+1`$ and $`\ln(1/c)+1`$. Rearranging yields $`\prod b_i\ge(c^2/\exp(2))^r\prod a_i`$. By (4) a single product pays that constant share on the entire diagonal. The estimate concerns even very unequal lengths. It does not assume that high average energy makes every pair compatible.

## Attribution and checks

[Fawzi and Parrilo, 11 April 2014, v1, Theorem 1 and (4)–(7)](https://arxiv.org/pdf/1404.3240v1#page=4) allow a convex cone and algebraic variety with atoms dominated in the cone order. For the nonnegative orthant and matrices of rank at most one they bound nonnegative rank below by the best **arbitrary linear functional** bounded above by one on those atoms. Here (3) restricts the functional to nonnegative coefficients on the diagonal divided by the diagonal entries. The prior theorem supplies the bound mechanism. It gives no large value on these switches. Compare [the earlier full signed test](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-cert/pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232`.

The potential argument is classical diagonal scaling. Compare [Butkovič, Schneider and Sergeev, Theorem 2.7](https://arxiv.org/pdf/1208.1939#page=10) on strict visualization at maximum cycle geometric mean one. On positive support one can take the reciprocal edge matrix and add unit loops for that normalization. The random digraph step follows the high-girth method of [Harutyunyan and Mohar, 21 March 2011, Theorem 2.1 and proof](https://www.math.univ-toulouse.fr/~aharutyu/Dichromatic%20number%2C%20girth%20and%20max%20degree.pdf#page=3). We give the acyclic-set estimate directly because a coloring lower bound alone would not imply the needed upper bound on $`\alpha`$.

I checked program and historical sources and the semantic index under self-scaled nonnegative rank and cycle products. The historical index warned of staleness. The local academic graph used S2AG CS v2 dated 10 November 2026, July 2026 Crossref links and arXiv changes through 29 December. Both `arxiv:1404.3240` and [the journal DOI](https://doi.org/10.1007/s10107-015-0937-7) surfaced eight S2AG and four Crossref citation records with partial references. I checked the theorem numbering in v1 only. These searches leave priority open.

[Lean](Cycles.lean) verifies the multiplicative closed-walk equivalence on positive proposed support, its translation to a dominated product and the partial-cover inequality. The infimum proof works on any nonempty index type. The simple-cycle reduction, zero extension, quantitative examples, metric argument and geometric applications are hand deductions. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` on the three declarations. [Exact replay](cycles.py) compares cycle enumeration with constructed products on 19,683 rational cases including zeros and checks the controls and truncations. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cycle
python3 -B "$d/cycles.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cycles.lean")
node graph/github_math.cjs "$d/cycles.md"
```
