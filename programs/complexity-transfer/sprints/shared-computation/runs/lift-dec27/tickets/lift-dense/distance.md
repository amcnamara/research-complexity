# Large savings force a family of columns with large minimum distance

The [occurrence bound](reuse.md) tests how often one table cell occurs. We can test **every nonempty sum** of a common large set of cell columns, even after allowing changes invisible within the classes of a row statistic. This also improves the rank range in the [original common-subspace question](subspace.md) by a factor $`M-2`$.

Keep the same full model. Let $`u=ng/N`$ and let $`D_j\in\mathbb F_2^{E(H)}`$ give the linear difference coefficient of cell $j$ on all the host edges. Fix any partition $`\mathcal P`$ of the original address rows into at most $`2^{\rho n/1024}`$ classes. Define

```math
K_{\mathcal P}=\left\{z:\quad
\sum_{h\ni w}(\sigma_h(x)+\sigma_h(y))z_h=0
\quad\text{for every }w\text{ and every }x,y\text{ in one class}\right\}.
```

This includes every vector supported on selectors that are constant within each class. For the one-class partition it consists of coefficient changes whose selected boundary is independent of the row. Distance to this binary subspace uses Hamming weight on physical edges.

**Candidate result.** There are positive constants $`c_\rho,u_\rho`$ depending only on the lower bound on source expansion. If $`u\ge u_\rho`$, then for every such partition there exists a set $P$ of source cells, with at most $`M-2`$ on each edge, such that

```math
|P|\gt\frac{\rho n(M-2)}{32},\qquad
\mathrm{dist}\left(\sum_{j\in S}D_j,K_{\mathcal P}\right)\gt B
\quad(\varnothing\ne S\subseteq P),\qquad
B=g\,2^{c_\rho u}. \qquad (1)
```

Thus the selected columns generate a binary space of dimension $`|P|`$ with minimum distance above $B$, even modulo $`K_{\mathcal P}`$. The set $P$ may depend on the partition. In particular $`N\ge |P|+\lfloor B\rfloor`$, since deleting any $`\lfloor B\rfloor`$ physical positions leaves independent columns.

## Maximality and substituting unused cells

Take a maximal set $P$ satisfying the per-edge cap and all distance inequalities in (1). Assume for a contradiction that it fails the size bound. Let $F$ consist of the source edges where the cap is attained. Then $`|F|\le\rho n/32`$. On each edge in $F$ fix an address outside $P$. On every other edge choose three letters outside $P$ and use their product as the row set for now. **All** cells of $P$ are unaddressed, including on the fixed edges.

For any of the three retained cells $j$ on an unfixed edge, adding $j$ would respect the cap. By maximality there exist $`T_j\subseteq P`$ and $`z_j\in K_{\mathcal P}`$ with

```math
\left|D_j+\sum_{i\in T_j}D_i+z_j\right|\le B. \qquad (2)
```

Here and below vertical bars on a word denote Hamming weight. The failed inequality on adding $j$ must involve $j$ since the old set was admissible.

First substitute on Bob's side. On a table $Y$, add $`\sum_{j:\ i\in T_j}Y_j`$ in cell $i$ for each $`i\in P`$. Here $j$ ranges only over the retained cells on unfixed edges. The source defect on every allowed row is unchanged since no modified cell is read. Use the original affine host slots on the substituted table. This adds the middle term in (2) to each corresponding difference column. The original affine identities hold for the resulting slots on the entire original table cube for these rows. The active indicators are unchanged.

Now keep a largest class of the partition on the chosen product, with loss at most $`\rho n/1024`$ bits of deficiency. Use one reference row $x_0$ in the class. In slot $a$ of host edge $h$, add

```math
(a+\sigma_h(x_0))(z_j)_h
```

to the coefficient of each such $j$. By the definition of $`K_{\mathcal P}`$ every selected sum at a host vertex is unchanged on this class. This realizes the last term in (2) **simultaneously** for all the retained cells. No constant is dropped. The uses of $P$ and of the partition are distinct. The former permits a table substitution before selecting a class. The latter permits the reference-row correction after selecting it.

## Why small size is impossible

Run the [selector fixing argument on supports](reuse.md#fixing-all-selectors-on-one-support) with $`C=B/g`$, initially repairing the projection probability bound if necessary. The argument only uses three letters per unfixed edge. Other cells and later pruned source edges can be set exactly as in [the path test](proof.md#keeping-enough-address-choices) using the table **before** substitution. All addressed cells on the permitted rows keep their prescribed bits. This preserves the adjusted odd charges and active preimages, with all fixed-cell contributions absorbed in the affine constants.

Initially $`|F|\le\rho n/32`$ and we need at least $`\rho n/96`$ further addresses fixed to reach the threshold $`\rho n/24`$. Each repair saves at least a quarter bit per address. If $R$ steps fix the selectors on supports $`S_i`$, the count therefore gives

```math
\frac{\rho n}{96}
\le 4\frac{\rho n}{1024}+5R+4\sum_i\beta(S_i),
\qquad
R\le\frac{N}{\alpha_\rho g},\qquad
\sum_i\beta(S_i)\le129\frac N g\log_2(2+C).
```

Indeed each step fixes one address at a cost of at most one bit, then a pattern of selectors at cost at most the binary cycle dimension on the support. These supports are disjoint and still have sizes at most $B$. The first term allows all initial restrictions by the partition. This is valid for $`N\lt ng`$ and sufficiently large $g$, both ensured by large $u$ since $`N\ge n`$.

After moving the first term to the left we obtain $`u\le A_\rho\log_2(2+C)`$ for some fixed $`A_\rho`$. Taking $`c_\rho=1/(2A_\rho)`$ and $u$ sufficiently large contradicts $`C=2^{c_\rho u}`$. This proves (1).

## Improved rank range and exceptional selectors

Let $L$ be any set of host edges whose joint selector pattern on the full row space takes at most $`2^{\rho n/1024}`$ values. It suffices, for instance, that their span modulo constant row functions have dimension at most $`\rho n/1024`$. On every host edge **outside** $L$ suppose

```math
\Delta_h=s_h+d_h,\quad |s_h|\le 2k,\quad d_h\in V,\quad \dim V=r,\quad k\ge1 .
```

The edges of $L$ have no restrictions on their affine differences. Then

```math
rk\le\rho n(M-2)/432
\quad\Longrightarrow\quad
N=\Omega_\rho\left(\frac{ng}{\log_2(2+k/M)}\right).
\qquad (3)
```

Use the joint selector pattern on $L$ as the partition. Put $`s_h=d_h=0`$ on $L$ for accounting only. For two rows in one class the local change of the dense part at each vertex is in $V$ and has weight at most $`6k+6`$. In fact no ignored edge changes its selector. The three remaining sparse changes use at most $`6k`$ cells and two active stars use at most six. These rows need not be adjacent, so the smaller single-address bound is unnecessary.

Take a basis from the realized local changes. Let $Q$ be the union of supports of that basis, counted in **cells**. Then

```math
|Q|\le(6k+6)r\le12kr\le\rho n(M-2)/36.
```

Every dense column indexed by a cell outside $Q$ belongs to $`K_{\mathcal P}`$, and any omitted contributions on $L$ belong there as well. For large $u$, the set $P$ from (1) therefore gives more than $`\rho n(M-2)/288`$ cells in $`P\setminus Q`$ whose sparse columns each have weight above $B$. It follows that

```math
2kN\ge\sum_{h\notin L}|s_h|
\gt\frac{\rho n(M-2)}{288}\,g\,2^{c_\rho u}.
```

Since $`M-2\ge M/3`$ this implies $`k/M\gt(\rho/1728)u\,2^{c_\rho u}`$ and proves (3). Bounded $u$ already gives (3). Taking $`L=\varnothing`$ covers the original question, including its requested $`\Omega_\rho(ng/k)`$ bound. For the rank condition one may also use the dimension of the span of the changes in place of $r$.

## Arbitrary residuals and short dependencies

Here is a test even when the product condition in (3) fails. Use the same $L$ and partition. Take **any** decomposition off $L$, without a uniform support bound, and let $`W=\sum_{h\notin L}|s_h|`$. Let $`r_*`$ be the dimension spanned by the dense columns modulo $`K_{\mathcal P}`$ after filling zeros on $L$. This equals the rank of the local dense changes within classes. Indeed the map testing all vertex sums of changes on pairs of rows in one class has kernel $`K_{\mathcal P}`$. Its product with the dense matrix has the local changes as rows. In particular $`r_*\le r`$ for a common row space of dimension $r$.

Write $`p=|P|`$ in (1). Some subset $`P'\subseteq P`$ of size $`p'\ge p/2`$ has each residual column of weight at most $`2W/p`$. Then for every integer $`a\ge0`$ with $`4aW\le Bp`$,

```math
2^{r_*}\ge\sum_{j=0}^{\min(a,p')}{p'\choose j} . \qquad (4)
```

Indeed, two distinct subsets of $`P'`$ of size at most $a$ with the same sum of dense columns modulo $`K_{\mathcal P}`$ would yield a nonempty symmetric difference with total residual weight at most $`4aW/p\le B`$. This contradicts (1). In particular a high rank alone is insufficient evidence of a possible saving. The dense columns on a positive fraction of the cells must have no nonempty zero sum of length at most $`2a`$ in this quotient. The conclusion includes $`W=0`$, when all the selected columns are independent there.

## Verification boundary

[Distance.lean](Distance.lean) proves `maximal`, giving the set and all witnesses in (2) from an arbitrary admissibility condition allowing the empty set, and `packing`, the injection of short subsets used for (4) in any finite group of exponent two. Use as the forbidden predicate distance at most $B$ from $`K_{\mathcal P}`$. For packing take the dense column span in the quotient as the finite ambient group. Both report only `propext`, `Classical.choice` and `Quot.sound`. [Changes.lean](Changes.lean) also permits cells as labels in the basis support step. The choice of cap, the inputs and substitutions, probability and cycle charges, and the path contradiction are hand arguments.

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Distance.lean"
```
