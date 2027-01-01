# Binary arrays force exponential width under the projected kernel bound

**Confirmed** for all three statements in the assignment. I checked [DESCENT, binary.md](https://github.com/amcnamara/research-complexity/blob/63ba550922f2d985abac7758f359b8f94b737f4e/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent/binary.md) at `63ba550922f2d985abac7758f359b8f94b737f4e`. The argument below keeps a single set of coordinate indices and compares the arrays in one quotient. This avoids choosing extensions of linear functionals from the reading space.

| Statement | Verdict |
|---|---|
| $`N(a,h)N(a,m)N(m,6e)^m\ge 2^{m^2}`$ | Confirmed, including the saturated binomial sums. |
| $`a\ge2^{\Omega(n)}`$ for polynomial $b$ and $`h=O(n)`$ | Confirmed for the given negative column map under the rowwise existence hypothesis. |
| $`2^{\Omega(n)}`$ relative facets for polynomial $b$ | Confirmed for the hull of pure loss lists, independently of the other negative representations. |

**Prior exposure.** I previously reviewed mixed cuts, fixed-price examples, the signed rank estimate and bounded membership patterns in this session. I knew the model, the explicit rank constant, sparse and tied-face arguments and some search snippets on face counts and fixed frequencies. I could have encountered related ideas incidentally. I froze the test and exposure before receiving this revision. My tests concerned arbitrary changes of support with dependent rows, binary errors spread over many coordinates, saturation, and duplicated or nonextreme readings in a proper affine hull. The result record lists the twelve pinned file hashes, all verified. The scope is the three slice statements above.

## Hypotheses and notation

Let $`r=\lfloor n/12\rfloor\ge5`$, $`k=3r`$, $`m=r-2`$. Use all probability mixtures of the masks of size $r$ on $`[k]`$ and all words $`V\subseteq[k]`$. Set $`g(u)=(u-1)(u-2)/2`$. The assumptions are the exact nonnegative real factorizations

```math
\mathbb E_\lambda g(|A\cap V|)+T_\lambda(z)=c_\lambda^\top f(V,z),\qquad
T_\lambda(z)=d_\lambda^\top j(z),\qquad
\min_{z\in Z}T_\lambda(z)=0
```

of lengths $b$ and $a$ respectively on one nonempty finite list $Z$. All columns, including losers and ties, are fixed. Differences of offsets are affine in the mixture and quadratic or lower on pure masks. Set

```math
N(t,l)=\sum_{i=0}^{\min(t,l)}\binom ti,\qquad
e=1+\left\lceil2^{146}\log_2^8(2b)
             \big(\log_2\log_2(4b)\big)^2\right\rceil .
```

Let $U$ be the space of quadratic functions on the mask layer and $M$ the span of differences of $j$ columns. The pure negative rows give a well-defined linear map $`P:M\to U`$ by evaluation, since every linear dependence of column differences persists against each row. For every representative $d$ of the negative row at $`\lambda`$,

```math
d^\top x=\mathbb E_\lambda (Px)(A)\quad(x\in M)
```

by affinity on generators and linearity. Write $`H=\ker P`$. Only for the first two statements do we assume each mixture has some representative whose positive support $J$ satisfies $`\dim\mathrm{pr}_J H\le h`$. This does not bound $`|J|`$ or require coherence among the representatives.

## A fixed space of item differences

Use the pin's $m$ item labels $`X_j`$, $m$ selector labels $`A_i`$, gap $Y$, two spares $`w,\bar w`$ and $`r+1`$ filler labels. These total $`3r`$. For each binary $`m\times m`$ array $S$ form $m$ masks $`B_j`$ using $`X_j,Y`$, the selectors with $`S_{ji}=1`$ and the first $`m-\sum_i S_{ji}`$ fillers. All are distinct masks of size $r$. Write $`E_u`$ for membership of label $u$ in a variable mask.

For selector $i$ and bit $s$, use words with only that selector on, gap value $`1-s`$, complementary spares, and all fillers off. Items with $`S_{ji}=s`$ are free and the others equal $s$. For a free item the number of hits on $`B_j`$ is one plus its bit. Otherwise it is two for $`s=0`$ and one for $`s=1`$. Every word has zero loss on all $`B_j`$.

Change a free item from zero to one with the other items at $s$ and with $`\bar w`$ on. Since $`g(u+1)-g(u)=u-1`$, the two formulas for the changes, defined on the entire layer, are

```math
\begin{aligned}
v^0_{ji}&=E_{X_j}\left(E_{A_i}+E_{\bar w}+E_Y-1\right),\\[0pt]
v^1_{ji}&=E_{X_j}\left(E_{A_i}+E_{\bar w}+\sum_{\ell\ne j}E_{X_\ell}-1\right),\\[0pt]
D_j&=v^0_{ji}-v^1_{ji}
   =E_{X_j}\left(E_Y-\sum_{\ell\ne j}E_{X_\ell}\right).
\end{aligned}
```

Only $`v^{S_{ji}}_{ji}`$ needs to arise in that array's block. The opposite choices for the other items make $`D_j`$ independent of both $i$ and $S$. Also $`D_j(B_\ell)=\mathbf1_{j=\ell}`$ for every array. Write $`D=\mathrm{span}\{D_j\}`$, of dimension $m$.

## The slice restriction and its one extra dimension

Fix any positive mixture of the array masks, with negative winner list $F$. Put $`M_F=\mathrm{span}\{j(z)-j(z'):z,z'\in F\}`$. For one of the cubes above let $W$ be the subspace of $U$ vanishing on all masks that hit every word of that cube once or twice. It contains every relevant item change. The local bound needed for the count is

```math
\dim W-\dim(W\cap P M_F)\le e . \qquad (1)
```

**Identification on the whole layer.** There are $d$ independent bits, the free items and $w$, with $`1\le d\le r-1`$ even for an empty item block. The selector is a pin fixed to one. There are at least $`r+1+(m-1)\ge r+2`$ fixed zeros. Treat all fixed zeros as fillers. Exchanging two fillers in a quadratic gives an affine difference on the remaining sets of size $`r-1`$. It vanishes on a pin plus $`r-2`$ fillers. Varying those fillers equates all remaining filler coefficients. Replacing one by any nonpin nonfiller still gives zero since the pin and at most one other bit are hit. Thus all coefficients except the pin's are equal. The complementary spares plus $`r-3`$ fillers give zero without the pin. These two cases exhaust the possible values of the pin, so the exchange vanishes everywhere.

Consequently averaging over filler permutations preserves the function. For $L$ fillers and $u$ selected nonfillers, the mean of one filler bit is $`(r-u)/L`$ and of a distinct pair is $`(r-u)(r-u-1)/(L(L-1))`$. The resulting polynomial on nonfillers still has degree at most two. Write its coefficients as $`c,-l_i,B_{ij}`$ for constant, singles and pairs. Padded masks containing a fixed one $p$ alone or with one other nonfiller imply $`l_p=c`$ and $`B_{pi}=l_i`$. The spare pair alone, then with a pin, gives $`l_w+l_{\bar w}=c`$ and $`B_{w\bar w}=0`$. With another label $u$ it gives $`B_{wu}+B_{\bar w u}=l_u`$. Hence the padded subsets of the independent labels determine the entire function, so $`\dim W\le1+\binom{d+1}2`$.

**Applying the checked rank bound.** Move to a generic strictly positive mixture on all tight masks of this cube, sufficiently close to the original mixture to keep every outside loser out. This is possible by finite strict gaps against one original winner. Avoid the finitely many proper affine tie sections. All pair differences on the new winner list $`F'\subseteq F`$ vanish on every tight mask separately. Thus $`P M_{F'}\subseteq W\cap P M_F`$.

Pad each subset of independent labels to size $r$ using a fixed choice of zeros. Move a common fraction $`\epsilon\gt0`$ from the new mixture toward each padded test. At the finitely many resulting endpoints every column outside $`F'`$ remains strictly above a fixed member of $`F'`$ for small enough $`\epsilon`$. Affinity of differences makes this true throughout their convex hull. Keep all of $`F'`$ there. The minimum remains zero, the joint columns are fixed and the target losses are exactly the full subset table scaled by $`\epsilon`$. Negative differences divided by $`\epsilon`$ are the padded quadratics above. This uses no affinity of individual offsets.

The [signed rank review](https://github.com/amcnamara/research-complexity/blob/5484d957c6d4140c94ab82b02f382b3b2cc972ec/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-rank/review.md) therefore gives rank at least $`\binom{d+1}2-(e-1)`$ after a linear map on $`P M_{F'}`$. The dimension of $`P M_{F'}`$ before that map is at least as large. Comparing with the upper bound on $`\dim W`$ proves (1) and accounts for the extra one in $e$. No common refined winner list or common perturbation size across the cubes was used.

## An independent count using one set of indices

For any set $`K\subseteq[a]`$ use the following spaces, both independent of the array.

```math
A_K=P\big(M\cap\ker(\mathrm{pr}_K)\big)\ \subseteq U,\qquad
M_D=\{x\in M:Px\in D\}.
```

Choose the weights on the $`B_j`$ before selecting a representative. For every $K$ with $`A_K\cap D\ne\{0\}`$ fix one nonzero member $`y_K`$ of that intersection. Some $`y_K(B_j)`$ is nonzero by the dual evaluations of the items. Exclude the weights for which $`\mathbb E_\lambda y_K=0`$. Each excluded set is empty or a proper affine section, and the list is finite. There is therefore a strictly positive probability vector outside their union.

Choose a valid representative with support $J$ and $`\dim\mathrm{pr}_J H\le h`$. Every active coordinate vanishes on all winning columns by nonnegativity. It therefore vanishes on $`M_F`$. On $`M_D`$ the rank of the active coordinates satisfies

```math
\dim\mathrm{pr}_J M_D
\ \le\ \dim\mathrm{pr}_J H+\dim P M_D\ \le\ h+m . \qquad (2)
```

Indeed $`H\subseteq M_D`$, and a basis of $H$ can be extended to a basis of $`M_D`$ by adding $`\dim P M_D`$ vectors. Record only a subset $`K\subseteq J`$ indexing a basis of these coordinate restrictions on $`M_D`$. The two consequences are

```math
P M_F\subseteq A_K,\qquad A_K\cap D=\{0\}. \qquad (3)
```

The first inclusion uses vanishing on winners. For the second, any $`y\in A_K\cap D`$ has a lift in $`M_D`$ vanishing on $K$, hence on all of $J$ by the basis property. Its evaluation under the chosen mixture is zero by the representative identity. If this intersection were nonzero, the same would hold for $`y_K`$, excluded above. The representative can therefore change arbitrarily. No basis coefficients need to be recorded.

Now compare arrays $`S,S'`$ with the same record $K$. Work in the single quotient $`U/A_K`$. By (3) the images of all $`D_j`$ are linearly independent. For a fixed selector $i$, the images of the $`v^{S_{ji}}_{ji}`$ belong to two subspaces of dimension at most $e$ each, one per block. These are the images of the two spaces $W$ by (1) and (3). The second array gives two more such subspaces. At every differing item the difference between the two changes is $`D_j`$ or $`-D_j`$. All these independent vectors lie in the sum of the four subspaces. The total number of differing bits at that selector is at most $`4e`$. No assumption of coordinate sparsity follows from, or is needed for, the dimension bound.

Fix one such record per array, then one array in each nonempty record class. Each of its $m$ selector columns permits at most $`N(m,4e)`$ choices for another array in the class. A record is a subset of at most $`h+m`$ indices. Splitting $K$ into its first $`\min(h,|K|)`$ elements in increasing order and the remaining elements is injective. Thus

```math
2^{m^2}
 \le N(a,h+m)N(m,4e)^m
 \le N(a,h)N(a,m)N(m,6e)^m . \qquad (4)
```

In particular $`6e\ge m`$ already makes the requested last factor $`2^{m^2}`$, including when $`r=5`$. The argument also covers $`h=0`$ and $`h\ge a`$.

**Comparison with the pinned proof.** Its two recorded bases also suffice. Subtracting the active restrictions on $H$ using a basis preserves any combination vanishing on $H$ by uniqueness. The corrected functions on the selected second basis are then common to the arrays because the extension off $`PM`$ is fixed. For the pin's auxiliary cube, $m$ items, the gap and the spare give $`m+2=r`$ independent bits, with a selector pin and at least $`r+2`$ zeros. The same proof of (1) applies with $`d=r`$. Four-word differences in its tight space give the individual pair monomials used in $D$. This bounds the missing dimension on $D$ by $e$. Here the pin uses genericity on all of $M$ to place all $`B_j`$ evaluations in the active span. The same finite avoidance argument works for each candidate support missing an evaluation. The dual evaluations therefore give rank at least $`m-e`$ for the second matrix. On a directed change set of size $u$ deletion leaves rank at least $`u-e`$, while the two block errors give at most $`2e`$. Summing both directions gives the pin's $`6e`$. The independent proof above avoids the auxiliary cube by restricting the recorded coordinates to $`M_D`$ from the outset.

## The two exponential conclusions

For polynomial $b$ we have $`e=O(\log^8 n\,(\log\log n)^2)`$. The elementary bound $`N(t,l)\le(t+1)^l`$ follows by padding an increasing list with zeros. Hence $`\log_2 N(m,6e)\le6e\log_2(m+1)=o(m)`$. Taking logs in (4) gives

```math
(h+m)\log_2(a+1)\ge (1-o(1))m^2 .
```

Since $`m=\Theta(n)`$, the asserted $`a\ge2^{\Omega(n)}`$ follows whenever $`h=O(n)`$. No assumption about the dimension of all of $H$ has been added.

For the facet conclusion write $`y_z=(T_A(z))_A`$, $`C=\mathrm{conv}\{y_z:z\in Z\}`$ and let $`\ell_\lambda`$ denote expectation in these coordinates. Affine differences and the actual zero minimum imply

```math
T_\lambda(z)=\ell_\lambda(y_z)-\min_{y\in C}\ell_\lambda(y).
```

Take one inward affine slack for each facet **in the affine hull of** $C$, evaluated at every original $`y_z`$. This includes all nonvertices and duplicates. Each normalized loss is a nonnegative combination of these slacks. Indeed at a minimizer the linear part of $`\ell_\lambda`$ on the direction space belongs to the cone of the active inward normals. Otherwise separation from this finitely generated closed cone gives a decreasing direction with all active slack derivatives nonnegative. A small step preserves every inactive strict inequality, contradicting minimality. Evaluating at the minimizer fixes the constant term with no extra factor.

In this separate factorization any linear combination of differences of slack columns is the linear part of the slack map applied to the corresponding combination of reading differences. If that reading combination is zero the slack combination is zero too. Thus its kernel $H$ is zero. The width conclusion applies directly with $`h=0`$. If $C$ is a point, all negative losses vanish and one zero coordinate suffices with $`h=0`$, impossible for large $n$ at polynomial $b$. This handles the degenerate case without counting artificial facets.

This argument imposes no condition on supports for any other representation. It gives an intrinsic facet bound. A projection can have many more facets than the polyhedron defining it. The remaining gap for unrestricted negative width is controlling the projected kernel dimension when a row has no inexpensive choice of support.

## Independent stress tests and replay

[fixtures.py](fixtures.py) checks 16 cube shapes at $`r=5,6`$ by exact integer row operations on all 77,032 tight masks across the fixtures. Pair indicators span quadratics on these layers by summing the pairs incident to each label and then summing all pairs. Tight rows leave exactly $`1+\binom{d+1}2`$ missing dimensions in the pair matrix. Padded tests of size at most two before padding restore full rank. If tight tests without the chosen pin $p$ are removed, $`(1-E_p)E_{\bar w}`$ survives all the remaining tight and padded tests. This tests why masks away from the chosen pin matter.

A second fixture uses three items with readings $`D_j`$ and columns over the binary cube $`x\in\{0,1\}^3`$, with duplicates and a center. Put $`c_j=\mathbb E_\lambda D_j`$ and take negative losses $`c^\top x-\sum_j\min(0,c_j)`$. The list includes every minimizing corner. It admits a trivial joint dictionary with a separate unit vector per column, so this is a local test with no small joint width assumption. Redundant coordinates include $`2x_j\pm y`$, $`2x_j\pm2y`$, $`1-x_j`$, $`\sum_j x_j`$ and four unused coordinates. Only the all-one corner has copies with $`y=\pm1`$. Four extra zero-corner copies vary the unused coordinates. The kernel has dimension five and its projection on the tested positive supports has dimension one.

* The fixture compares these negative columns to the six relative facet slacks on all 3,003 pure rows and a mixture where averaging the original deficits would give the wrong minimum.
* For weights proportional to $`(1,2,8)`$ on the three array masks with no selectors, it checks 27 supports and 288 distinct bases. No basis is common to all supports. Each recorded basis suffices.
* At uniform weights on those masks the single coordinate $`\sum_j x_j`$ with coefficient $`1/3`$ represents that row but spans none of the three individual evaluations. A proof using arbitrary weights in place of the generic choice could lose separation.

[Record.lean](Record.lean) verifies (2) on the restricted domain, independence in the quotient given separation, and the $`4e`$ distance bound given the four local subspaces. The restriction argument, genericity, basis selection, counting, facet normalization and asymptotics were checked by hand. I also replayed the pinned Python and Lean evidence. The Python checks passed 27,027 item comparisons, 4,608 dual entries, 62,208 tight entries, 192,000 padded entries and five dense-error examples. All seven printed axiom reports across the two Lean files use only `propext`, `Classical.choice` and `Quot.sound` or a subset.

The shell snippet in the pinned `binary-checks.md` has misplaced backticks and fails shell parsing. These commands ran successfully from the checkout root with Lean 4.19.0.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets
rev=63ba550922f2d985abac7758f359b8f94b737f4e
python3 -B "$d/om-check-binary/fixtures.py"
git show "$rev:$d/om-descent/binary_checks.py" | python3 -B -
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/om-check-binary/Record.lean"
  git -C .. show "$rev:$d/om-descent/Binary.lean" |
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
```

## Comparison and priority

The [earlier two-basis estimate](https://github.com/amcnamara/research-complexity/blob/0602f85fa20d052e5924c2fafa15d25c39c21949/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-pivots.md#claim) and [DENSE facet comparison](https://github.com/amcnamara/research-complexity/blob/d160d8b453947997bafb1506471804a7badf7895/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense/signs.md) have a polylogarithmic loss in the exponent in this regime. The pin adapts the [GLUE blocks](https://github.com/amcnamara/research-complexity/blob/0a8d48db7c1d276ec9bdf208c3f3ddba938a7626/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue/blocks.md) and [DENSE filler exchange](https://github.com/amcnamara/research-complexity/blob/a4924be07c4d0befe6fe2b622407ff9c2311602f/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense/slices.md#putting-the-cube-inside-one-negative-face). Using the two different base words makes the same $m$ item directions work at every selector. That removes the extra factor depending on $e$ in the record length.

[Braun, Fiorini, Pokutta and Steurer, Theorem 1, page 7 of arXiv v3](https://arxiv.org/pdf/1204.0957v3#page=7) relates a nested polyhedral pair's extension complexity to nonnegative rank within one. The bound here concerns particular negative representations and the intrinsic reading hull. The signed rank input uses [Braun and Pokutta, ECCC TR13-056 revision 5, Theorem 4.4, page 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) for the shifted matrix. Neither external statement supplies the binary comparison.

I searched the program and historical indexes and semantic matches for projected kernels, mask blocks, relative facets and slack factorizations. The historical local index warned of staleness. The academic graph included CS S2AG from 10 November 2026, arXiv 316 updated through 29 December, July Crossref links and selected updates. I sampled references and citations for `arXiv:1204.0957`, its [journal DOI](https://doi.org/10.1287/moor.2014.0694) and the [common information article](https://doi.org/10.1007/s00453-016-0132-0). Reference coverage was sparse and `10.1109/FOCS.2013.79` did not resolve locally. I used the linked preprint editions for theorem numbering. Priority remains open.
