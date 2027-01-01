# A cubic charge that disappears when the winning vertex can change

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · failure test.** Drop pair uniformity in [the guarded mixtures](guards.md). Even on rows concentrated on one cross pair, any common maximizing vertex forces $`\Omega(D^{3/2})`$ joint factors. Yet the same rows admit $`O(D)`$ total cost with actual optimizer changes. More generally one dictionary costs $`O(Ds^2\log r)`$ on the union of all mixtures using at most $s$ cross pairs, including every losing column. Here $s$ bounds the support of a marginal. The number of masks in the row can be exponential and its moment rank can be linear in $r$.

Use $`r=\lfloor n/12\rfloor\ge7`$, $`k=3r`$, $`t=2(r-2)`$ selectors, $`m=\lfloor r/2\rfloor`$ items in each bank and $`D=n(n+1)/2`$. As before $`\lambda=(32\nu+\mu)/33`$, with the same fixed guard distribution $`\nu`$. Let $`W_e`$ be **arbitrary** probabilities over the $`m^2`$ cross pairs $`e=(j,l)`$ of the two banks in $`\mu`$. Use any conditional law on halves of the selectors at each pair. All these mixtures belong to the [original simplex](../../../../MODEL.md) with its known zero winner.

## Lower bound for common cells

Put $`h=t/2`$. Use one concentrated row for each edge $e$ and each $`z\in\{0,1\}^h`$. Include main selector $i$ if $`z_i=1`$, and its dedicated partner otherwise. They make a half. Test special bits $`(0,1)`$ with one guard and one main selector $i$ on. The loss from $`\nu`$ vanishes. If the word has left bits $b$ and complemented right bits $x$, the target loss times $33$ is

```math
              H(u,b_j,x_l)=u b_j+(1-u)x_l-b_j x_l,\qquad u=z_i.
```

Use columns indexed by $`(i,\epsilon,f)`$ with $`f=(a,c)`$. At $`\epsilon=1`$ set $`b_j=\mathbf1_{j=a}`$ and $`x_l=\mathbf1_{l\ne c}`$. At $`\epsilon=0`$ complement both lists. If $`z_i=\epsilon`$, the entry is one precisely at edge $f$. If $`z_i\ne\epsilon`$, it is one precisely when both endpoints differ from those of $f$. Call the tests at $`(i,z_i,e)`$ distinguished. There are $`hm^2 2^h`$ such entries.

A rectangle of positive entries meeting $p$ different modes among its columns contains at most $`2^h`$ distinguished entries. Indeed for each fixed edge, one column in each mode forces that mode's bit, or rules out the edge altogether. There are at most $`2^{h-p}`$ row choices per edge. For each mode and sign, **only one** column can contribute distinguished entries. A second different edge with that same mode and sign would give a zero at the first column's distinguished row. Hence the bound $`2p\,2^{h-p}\le2^h`$ for $`p\ge1`$.

If a negative vertex wins on a set of $L$ concentrated rows, use that vertex on all the test columns. Every positive factor gives a rectangle there. Thus $`hL\le b2^h`$ for width $b$. In particular

```math
 \text{one common maximizing vertex}\quad\Longrightarrow\quad
 b\ge hm^2=\Omega(D^{3/2}).                                           \qquad (1)
```

Any common point suffices, since the vertices of its minimal face also win. On all the variable-pair distributions the point body costs only $`O(D^{3/2})`$. Pay one row entry per mode, edge and inclusion bit for its joint probability under $`\mu`$, using $H$ on the columns with one selected selector. The remaining words cost $`O(D)`$ as below. So the common-vertex scale is sharp on this restricted family.

## A fixed body for the union of all sparse pair supports

Write $`E=[m]\times[m]`$. For $`1\le s\le m^2`$ take a fixed list of nonempty subsets $P$ of $E$ such that for every $`S\subseteq E`$ of size at most $s$ and every $`e\in S`$, some $P$ satisfies $`P\cap S=\{e\}`$. For $`s=1`$ take just $E$. For larger $s$ a list of $`O(s^2\log r)`$ suffices. Include each edge independently with probability $`1/s`$. A given request succeeds with probability at least $`(1-1/s)^{s-1}/s\ge 1/(4s)`$. Take $`\lceil 16s(s+1)\log(2m)\rceil`$ independent trials, using natural logs. By a union bound over at most $`s^2m^{2s}`$ requests there is a successful list. Drop empty sets. This is the standard disjunct matrix count. Existence suffices and no randomness remains in the table.

For each $P$ take a simplex with one vertex per edge in it and corresponding readings $`3W_e/33`$. These are the readings on $`-3`$ times the respective bank pair coordinate units. Add the simplices by Minkowski sum, using their product as a lift with $`\sum_P|P|`$ inequalities. At each image vertex fix one representing tuple $`(f_P)_P`$ of simplex vertices. The true deficit is

```math
           \frac3{33}\sum_P \left(\max_{e\in P}W_e-W_{f_P}\right).
                                                                         \qquad (2)
```

Use the indicator of each choice $`f_P`$ with its row loss to pay (2) at unassigned subsets, including ties and arbitrary losses.

For the current row assign each positive edge $e$ to one subset $P$ isolating it from all other positive edges. These assignments are automatically distinct. On that subset the scaled loss, multiplying (2) by $33$, is $`3 W_e\mathbf1_{e\ne f_P}`$. For one selected selector we will pay this amount together with its target contribution, turning off the unassigned payment there. Assignments are row choices. All possible column functions are fixed in advance.

## Exact payment at a wrong vertex

For one selected selector $i$, write $`e=(j,l)`$ for the assigned actual edge, $`f_P=(a,c)`$ for the column choice, $`u\in\{0,1\}`$ for the selector's actual inclusion bit, and

```math
          A=\mathbf1_{j\ne a},\qquad B=\mathbf1_{l\ne c},\qquad
          Z=\mathbf1_{e\ne f_P}.
```

For the bank bits of the target word the scaled per-edge identity is

```math
\begin{aligned}
 H(u,b_j,x_l)+3Z
   &=H(u,b_a,x_c)\\[0pt]
   &\quad+[A+u(b_j-b_a)] + [B+(1-u)(x_l-x_c)]\\[0pt]
   &\quad+[Z+b_ax_c-b_jx_l]+[2Z-A-B].                              \qquad (3)
\end{aligned}
```

Every term is nonnegative. The two endpoint differences can be charged using only the corresponding endpoint. This avoids indexing factors by both the mode and the entire edge.

For each $P$ stock the following column functions for words with one selected selector. In the row average (3) over the inclusion bit conditional on the assigned edge, with mass $`W_e/33`$. Use zeros for this part if no edge was assigned to $P$.

| Terms | Index of the column function within $P$ | Count at most |
|---|---|---|
| First term | mode and bit | $`2t`$ |
| Two endpoint brackets | mode, bit and one true endpoint, separately for each bank | $`4tm`$ |
| Sum of last two brackets | true edge only | $`m^2`$ |

Each function indexed by a mode vanishes on other modes. The positive row coefficient selects the appropriate true endpoint or edge and, when needed, the mass having the specified bit. Together with the unassigned payments this gives exactly the one-selector target and (2), after including the constant guard loss.

On all other words pay (2) by the original vertex indicators, including assigned subsets, duplicating that block if necessary. The three ordinary special-bit modes use the singleton and pair probabilities of $`\mu`$ and a constant. With special bits $`(0,1)`$ and no selector, use $`W_e`$ with the loss at the two endpoints. For at least two selectors, [the guard calculation (3)](guards.md#zero-or-several-selectors) still applies. Its expected number of unselected endpoints now uses $`W_e`$ with the corresponding nonnegative count. All these additional target terms cost $`O(D)`$. This accounts for all words and all choices at every simplex, even if they never occur together as image vertices.

For $L$ subsets in the list, the entire sum of lift and joint costs is $`O(D(1+L))`$. The restricted domain is a union of polytopes indexed by allowed edge supports. On each, take the rows at every exact optimizer cell vertex and interpolate by [the finite test](cells.md#which-finite-test-is-exact). The list and the column functions above are identical throughout. This works for real weights with no spacing hypothesis. The uniform guard law alone gives rank at least $t$ to the mask second moment, since the incidence vectors of all halves span the selector space by swapping one coordinate at a time.

## Combining the controls and the remaining obstruction

A union of a fixed number of restricted tests can use just one body. Take the Minkowski sum of their negative bodies, choosing one representing tuple at each image vertex. At a row use one applicable joint dictionary, paying all other negative deficits via their lifts by support duality. All columns are fixed and all losses add. The resulting cost is at most the sum of the joint widths plus twice the sum of the negative lift sizes. This survives ties, free equations and unbounded fibers. In particular a single price of $`O(D\log D)`$ covers the present tests for fixed $s$, the [uniform-pair continuum](guards.md) and the [bounded-rank tests](patterns.md) for fixed rank. Choosing the rank cap at least two includes every pure mask and every segment between two masks.

There is **no** general interpolation rule from this union to its convex hull. In the one-subset example take two different concentrated edges with equal weights. Both simplex vertices win at the midpoint. Either endpoint gives positive deficit on the other's zero-word column, so averaging the corresponding pure coefficients would overpay there. This is precisely the [subtraction problem](../../../../MODEL.md#the-exact-subtraction-problem). The counting loss in (1) can therefore be genuine at a common vertex and still disappear on the same rows after redesign. The missing implication would have to constrain ties on mixtures with many different edges or rule out more general simultaneous sharing.

## Checks

For the subset count compare [Aldridge, Johnson and Scarlett, v4, Definition 1.11 and discussion following (1.17)](https://arxiv.org/pdf/1902.06002v4#page=24), 14 May 2026, [publication](https://doi.org/10.1108/ftcit-11-2025-0150). The local citation checks under both identifiers found citing records and an empty S2AG reference list. The internal comparison used cover-free families and disjunct matrices, with stale vectors. See the [snapshot scope](cells.md#verification-and-attribution). The incidence count and the use of separate endpoints for actual losses are author arguments. Priority and independent review remain open.

[Lean](Pairs.lean) checks the designated hits, reversal, per-rectangle numerical capacity, endpoint signs and (3). Six axiom reports use only standard axioms. [Exact checks](pairs.py) used 65,535 column subsets of a small rectangle test with maximum four distinguished entries, 82,944 payments on two-edge supports, 41,216 tied coordinates and 137,984 losing coordinates. The global counts and geometry are by hand.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/pairs.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pairs.lean")
```
