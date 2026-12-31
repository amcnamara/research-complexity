# Many different comparisons at one ordered family of prices

For any graph passing the [smaller all-wall test](sections.md), a **single trace** needs many different physical labels with exponentially large rectangle covers of their positive coefficients. This holds after arbitrary simultaneous choices of traces and of representations by predecessor rows. A comparison can be charged at only one level of that trace.

**Adverse result.** A single cubic-size family of comparisons passes this selected-chamber test simultaneously for **all** permutations of the disjoint groups, all depths and even all positive mixtures of a tuple's prices. All of the large covers can occur at comparisons of raw coordinates with zero. The family misses every generic apex wall of every word of weight at least two. Thus this coefficient bound by itself does not yield a physical size lower bound.

## Which observation is being charged?

Use $k$ ordinary bits and the [notation for vertex moves](moves.md). Let $g$ be the number of physical maximum gates and $P$ the sum of their slope polytopes. If vertex $p$ is uniquely exposed on the apex side, define $`R_i(p)=-D_i(p)`$, the chosen child's slope minus the other child's on the same trace at each maximum $i$. All are nonnegative when paired with any price in the closed normal cone of $p$. By [the conic move identity](moves.md#exact-load-accounting), for each ordinary word $x$ there exist nonnegative coefficients satisfying

```math
                         H_x=\sum_{i=1}^{g}\mu_i(x)R_i(p).                         \qquad (1)
```

We require only conic membership here. No bound on the coefficients or unit moves at noncoexposed words is being assumed.

For $`A\subseteq[k]`$ use price $`w_A`$ with apex coordinate one, single price one on $A$ and zero elsewhere, and pair price $-2$ within $A$ and zero elsewhere. Identify words with their sets of ones. The paired gap is

```math
                 \langle H_x,w_A\rangle=(1-|A\cap x|)^2 .                          \qquad (2)
```

Choose $l$ disjoint groups of $`m+1`$ positions each, $`l(m+1)\le k`$. Each has a marker $`u_j`$ and $m$ remaining positions indexed by $`[m]`$. For every tuple of subsets $`a=(a_1,\ldots,a_l)`$ of $`[m]`$, take $`A_j`$ equal to marker $`u_j`$ and the positions indexed by $`a_j`$ in that group. Consider

```math
                  w(t)=\sum_{j=1}^{l} t^{j-1} w_{A_j},\qquad t\downarrow0 .
```

For each tuple choose any high vertex $`p(a)`$ whose closed normal cone contains $`w(t)`$ for arbitrarily small positive $t$. Such a vertex exists because every $`w(t)`$ belongs to the closed apex cone $X$, the closed high cones cover $X$, and there are finitely many. Choose a coherent trace there and any (1) for every word, allowing the coefficients and choices to depend on the whole tuple. The following argument needs only an apex-side chamber of this kind per tuple satisfying (1).

The **level** of physical label $i$ at this tuple is the first $j$ with $`\langle R_i(p(a)),w_{A_j}\rangle\ne0`$, or none. Its first nonzero value must be positive by taking $t$ arbitrarily small. This is on one trace, including all shared uses. For $`b'\subseteq[m]`$ use the word $`x(j,b')`$ containing all earlier markers and the positions indexed by $`b'`$ in group $j$, and nothing else. Its earlier gaps vanish. Equation (1) implies that no label at an earlier level has positive coefficient for this word, by induction on the first nonzero level. At level $j$,

```math
 |a_j\cap b'|\ne1\quad\Longleftrightarrow\quad
 \exists i\text{ at level }j\text{ with }\mu_i\big(x(j,b')\big)\gt0 .              \qquad (3)
```

In particular the right-hand side covers all disjoint pairs.

## Simultaneous lower bound

Hold all components of $a$ except $`a_j`$ fixed. For each $i$ form the Boolean table on $`(a_j,b')`$ recording the event on the right of (3) for that specific $i$. Its cover number is the minimum number of combinatorial rectangles (row set times column set) whose union is exactly its positive support. Different tables can use different rectangles.

If a positive integer $Q$ satisfies

```math
                          glQ\lt (3/2)^m,                                         \qquad (4)
```

then there is **one** tuple $a$ and a disjoint partner $`b'_j`$ for each of its components such that for **every** $j$, every supplying label at that pair has cover number **greater than** $Q$ on its indicated slice. In particular at least $l$ distinct physical maxima have that property since a label has only one level at the common tuple. For example $`m=\lfloor\sqrt{k}\rfloor-1`$ and $`l=\lfloor\sqrt{k}\rfloor`$ allow $`Q=\lfloor 2^{m/4}\rfloor`$ for polynomial size and large $k$. Here $`k=b-1`$ in the section argument.

We include the counting argument of [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Each rectangle avoiding singleton intersections covers at most $`2^m`$ disjoint pairs. Represent a disjoint pair by a string over $`\{0,1,2\}`$, the two nonzero letters indicating membership on the left and right. For any two such strings in the same rectangle, the number of positions with left letter one in the first and right letter two in the second cannot be one. Split by the first letter and denote the three sets of tails by $`V_0,V_1,V_2`$. Both $`V_0\cup V_1`$ and $`V_0\cup V_2`$ obey the same condition on tails. Also $`V_1\cap V_2=\varnothing`$, since a shared tail would violate it on the original strings. The sum of the two union sizes is at least the original count. Induction from length zero proves the bound.

Now independently at each level take a uniform disjoint pair, of which there are $`3^m`$. This is only a counting device after all graph and witness choices. With the other pairs held fixed, a label supplying this pair on a slice of cover number at most $Q$ occurs with probability at most $`Q(2/3)^m`$. The union bound over labels and levels gives the conclusion by (4). No distribution on the original prices or approximate correctness was assumed.

## Adverse test for all reorderings

Here the graph is fixed before the ordered groups or markers are chosen. For ordinary prices write $`y_i`$ and $`y_{ij}`$. Include the comparisons

* of each $`y_i`$ with zero and with each other single,
* of each $`y_{ij}`$ with zero, and of $`y_{ij}+2y_h`$ with zero for every single index $h$.

Put $`s_i=\sum_{h\lt i}y_{hi}`$, $`U_i=\max(0,y_i+s_i)`$, $`V_i=\max(0,y_i+2s_i)`$. Include those maxima and one comparison of $`\alpha+\sum_i V_i`$ with $`2\sum_i U_i`$. All expressions use raw prices, zero, binary sums and maxima only. Feed twice the sum of the maximum wires to make the padding invisible. Total cost is $`O(k^3)`$ physical gates.

To check the signs, take **any** ordered disjoint nonempty sets $`A_j`$, even without designated markers. Use any positive combination of their $`w_{A_j}`$. Denote the least index of each $`A_j`$ by $`h_j`$, independently of any marker, and write $`z_j=y_{h_j}`$. In the mixture, positions of $`A_j`$ have single price $`z_j\gt0`$, internal pairs have price $`-2z_j`$ and cross pairs vanish. At a least index both readings for $`U_i,V_i`$ are strictly positive. At every other member of that set both are strictly negative because of an earlier internal pair. Outside the sets the readings vanish.

Perturb the apex upward, each nonleast single downward (including outside singles) and every pair downward by arbitrarily small amounts. The strict readings persist and all outside readings become negative. Throughout the resulting patch

```math
                         2\sum_i U_i-\sum_i V_i=\sum_j z_j .
```

Here and below a patch can be made generic by small variations preserving the strict inequalities. The signed row of the last comparison on this chamber is the linear form $`\alpha-\sum_j z_j`$. For each nonleast single the list contains a row $`\bar y_i-y_i`$ with $`\bar y_i=z_j`$ on $`A_j`$ and zero outside. Likewise for each pair it contains $`\bar y_{ih}-y_{ih}`$ with $`\bar y_{ih}=-2z_j`$ within $`A_j`$ and zero otherwise. At a least index the residual is identically zero. Reversing the order of the two scalar inputs in a signed inequality does not require a negative physical weight, as the displayed pair comparison to zero shows.

For every ordinary word $x$, as a **linear form on all prices** using these selected rows,

```math
 \langle H_x,w\rangle=\left(\alpha-\sum_j z_j\right)
   +\sum_j (1-|A_j\cap x|)^2 z_j
   +\sum_{i\in x}(\bar y_i-y_i)
   +\sum_{\{i,h\}\subseteq x}(\bar y_{ih}-y_{ih}).                                \qquad (5)
```

This follows by counting the internal pairs. The $`z_j`$ rows come from raw singleton comparisons with zero. All other coefficients are zero or one. Thus the chosen chamber is inside the apex cone, and the unperturbed mixture is in its closure. For a sequence $`t\downarrow0`$, pass to a fixed trace along a subsequence. For the tables of (3), the residual rows and last row in (5) vanish at every level, and the only required suppliers are raw comparisons at the least indices. The large support covers can all sit there, even though the comparison directions themselves are constant. The same selection can also be made after appending these bypassed comparisons to any supplied full witness. Refine the chambers, keep (5) and set the old coefficients to zero. This demonstrates a bad choice under redesign, without requiring every choice to concentrate in the same way.

**Failure of actual coverage.** Every comparison except the last is independent of $`\alpha`$. At a generic simple wall earlier exposed faces are singletons, since a nonzero exposed difference would have to be parallel to $`H_x`$ with nonzero apex coordinate. The final gap has apex coefficient one and every pair coefficient even, for any earlier choices. It cannot be parallel to $`H_x`$ for $`|x|\ge2`$. Consequently all maximum faces are singletons at such generic prices. The control passes the selected-chamber inference and fails the full hypothesis.

## All approaches and a missing cost bound

There is a further requirement absent from (5). In a genuine witness, expose every wire first at $`w_A`$ for nonempty $A$. Pick $`i\in A`$ and refine by penalizing the other bits of $A$ with negative single prices. This leaves the apex and exactly the words with the bit $i$ on, the other bits of $A$ off and arbitrary bits outside. Every simple apex wall on the remaining $`k-|A|`$ bits must be covered by that **same restricted graph**. Indeed use an infinitesimal further price on the apex and only the remaining singles and pairs. A generic small-wall contact lifts to a simple wall, and the unit segment in the original face projects to its prescribed direction. Finite exclusion gaps justify the successive faces also at ties. Thus all comparisons strict at $`w_A`$ can be deleted for this restriction. With $`L(k)`$ as in [the reduction](sections.md), those initially strict number at most $`s-L(k-|A|)`$ in a witness of size $s$ when at least one bit remains. The same observation holds after an ordered disjoint prefix, using its positive mixture and one retained marker from each set.

The open operation is to control how **the same predecessors** can supply the conic representations while their tied restrictions pass **all** those further tests. A sufficient statement would permit polynomial redesign and a joint choice of high traces and nonnegative coefficients for the ordered probes so that, on every tuple, fewer than $l$ labels contribute at their own levels on slices needing more than $`2^{(1+\log_2(s+2))^a}`$ rectangles for some absolute $`a\ge1`$. With the displayed square-root parameters, (4) would then give $`\log_2(s+2)=\Omega(k^{1/(2a)})`$, allowing a constant change for polynomial overhead. Counting rows, comparing different witness lists, or proving only (1) on selected approaches cannot supply this statement. No such simultaneous upper bound is proved here.

The correlation input is specifically (2) and the forbidden singleton intersection pattern. In the matching control two specified disjoint edges both crossing the odd cut and both present in the matching certify positive odd-cut slack. Conversely every positive entry has at least two such edges, giving a polynomial rectangle cover, as explained by [Rothvoß, p. 6](https://arxiv.org/pdf/1311.2369#page=6) following Yannakakis. A nonnegative rank comparison alone loses this distinction. The [invisible-term and varying-comparison checks](contributors.md#controls-comparison-and-coverage) still apply. No output correctness is used.

## Attribution and checks

The squared gap and valid-set count are established correlation polytope tools, see [Kaibel and Weltge, published edition](https://doi.org/10.1007/s00454-014-9655-9). The application here concerns first nonzero levels on one physical trace, arbitrary simultaneous conic witnesses on slices and the failed cost implication. The [comparison snapshot](contributors.md#controls-comparison-and-coverage) was searched semantically for unique disjointness, matching slack and rectangle covers, with reference and citation checks on `arXiv:1307.3543`, `arXiv:1311.2369` and DOIs `10.1007/s00454-014-9655-9`, `10.1145/2591796.2591834` and `10.1145/3127497`. The graph's early references are incomplete and editions differ. Priority and independent review remain open.

[Lean](Levels.lean) proves the valid-set induction and cover count, positive leading-level equivalence, uniqueness, simultaneous finite slice bound by injection, marker identity and local control arithmetic. Only `propext`, `Classical.choice` and `Quot.sound` occur in the axiom reports. The trace choice, passage to a leading sign, application to the graph, full perturbation and cost analysis are written proofs. [Integer replay](levels.py) exhausts the left sides of rectangles on three bits, all 1,081 nonempty ordered disjoint families on five positions with all 32 column identities, and 12,288 ordered gap checks.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B "$D/levels.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Levels.lean")
node graph/github_math.cjs "$D/levels.md"
```
