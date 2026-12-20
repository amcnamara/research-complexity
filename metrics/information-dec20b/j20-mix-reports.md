# Exact linear reports and a residual test for tied scores

MIX · `j20-mix` · Companion to [the corner reduction](j20-mix.md) at `5f4153ee4`, independently checked in [`7d5e07303`](j20-check-corner.md). New hand argument, partial Lean and finite checks. The graph implication remains open.

## What changes

On the same graph $F$ and with the same allowed scores, an exact summary construction can be tested by counting columns. Call a real matrix $M$ fitting if its diagonal is one and its off-diagonal entries vanish on nonedges. Define $`r(M)`$ to be the largest size of a set of columns with all its subset sums distinct. No symmetry or positive semidefiniteness is implicit.

* A fitting $M$ with $`r(M)=o(n)`$ and a positivity condition **only on ternary differences** gives exact synthesis in closure with $`\exp(o(n))`$ labels for all fixed block laws. This upgrades the [earlier discrete report criterion](../information-dec20/i20-mix-zeros.md#three-sufficient-conditions) from vanishing TV to exact count for its low-entropy Gram reports on unbiased bits.
* Conversely, suppose a corner score has $`3^n\exp(-o(n))`$ tied maximizers, all valid. If a certain residual on **one bit per pair** can be specified using a common report of entropy $`o(n)`$, a fitting $M$ with $`r(M)=o(n)`$ must exist. This allows arbitrary couplings within each column of bits and between columns. The residual condition is automatic when the second column has no internal couplings. The converse does not give positivity.
* A perturbation on cliques shows why it would be unsound to assume the residual condition of an arbitrary exposing score. Even recovering the residual to exponentially fine precision can miss the exact requirement.

Thus a graph with no fitting matrix of small subset-sum dimension would force any successful score to use extensive residual information on **both** sides. This is a conditional obstruction. No such graph of small Gram cost is established here.

## Range, entropy and a single fiber

For any matrix $M$ with $n$ columns let $`\mathcal I=M\{0,1\}^n`$ and let $Z$ have iid fair bits. Put $`r=r(M)`$. Then

```math
 r\log 2\le -\log\max_t\Pr(MZ=t)\le H(MZ)\space
 \le\log|\mathcal I|\le\log\sum_{j=0}^r {n\choose j}. \qquad (1)
```

The first bound follows by fixing all other bits. For the last bound choose one subset representing each sum, minimizing the sum of the positional weights $`2^{i-1}`$ on its indices. A set of indices $T$ shattered by these representatives must have distinct subset sums. Otherwise replace the costlier of two equal-sum subsets in a representative whose intersection with $T$ is precisely that subset. This lowers its cost and preserves the represented sum. The [Sauer–Shelah counting bound](https://www.sciencedirect.com/science/article/pii/0097316572900192) gives (1). For completeness, the number of shattered sets is at least the family size by induction. Split by the last bit and remove it. The union of the two sections supplies shattered sets without the bit, and their intersection supplies sets to which the bit may be adjoined. The two section sizes sum to the union and intersection sizes combined.

Consequently sublinear $r$, sublinear entropy, **one** fiber of size $`2^n\exp(-o(n))`$, and subexponential size of the entire range are equivalent. The last bound controls even arbitrarily correlated inputs. There is no coefficient height assumption. Rank alone does not control it, as the scalar weights $`2^{i-1}`$ illustrate.

## Exact synthesis

In addition to fitting and $`r(M)=o(n)`$, require for every $`v\in\{-1,0,1\}^n`$

```math
 v^\mathsf{T} M v\ge0,\qquad v^\mathsf{T} M v=0\ \Longrightarrow\ Mv=0. \qquad (2)
```

For a supported unit Gram this is automatic. Condition (2) is weaker as a matrix test. For instance the unit-diagonal path matrix on three vertices with both adjacent entries $`-18/25`$ in both directions is strictly positive on nonzero ternary differences and negative at $`(5,7,5)`$. This does not separate existence on graphs.

Take any fixed finite block law $p$ as in the parent. Report $Ma$ for every vector $a$ of proper pattern indicators across the blocks. By (1) these reports jointly use $`\exp(o(n))`$ labels even with no discarding. Each specified report with witness $`a_0`$ is exposed by the legal score

```math
 -(a-a_0)^\mathsf{T} M(a-a_0).
```

The diagonal terms are unary functions of proper patterns. By (2) its maximizing set is exactly the intended fiber. Every summed one-block table can be represented there, since each letter indicator splits into two proper indicators with vectors $`a,b`$, and

```math
 \sum_i b_i a_i=b^\mathsf{T}(Ma)-\sum_{i\ne j}b_i M_{ij}a_j .
```

The first term on the right uses the known report. As in the parent, on each fiber of positive probability represent the log table with a finite negative penalty on missing letters. Enforce the fiber first, then send the penalty to infinity. This is the target conditional in closure. Mixing by the report probabilities gives exact equality. The label is chosen before the visible word, with no additional hidden sites. Finite positive factors can attain arbitrarily small whole-word TV.

For a supported Gram, the parent's entropy assumption on proper pattern reports already implies small $r$ whenever at least one indicator is nonconstant on the support. Indeed if its repeated bits have success probability $`p_0\in(0,1)`$, conditioning on the other columns gives the lower bound $`r H(\mathrm{Bern}(p_0))`$. A single supported letter needs no label information.

## A necessary test with unrestricted couplings

Use the parent alphabet $`U=\{00,10,01\}`$ and an allowed score $q$ on the **full** pair cube with all maximizers in $`U^n`$. Let $B$ be their set with $`\log|B|=n\log3-o(n)`$. Write $`X,Y`$ for the first and second bit vectors. The field for the second bit at each site is the score with that bit set to one minus the score with it set to zero. These fields form

```math
 g(X,Y)=h+AX+CY .
```

Both $`A,C`$ have zero diagonal and vanish off the graph, and $C$ is symmetric. The remaining score on $X$ can be arbitrary within the model.

Sample uniformly on $B$. Suppose some discrete report $T$ of entropy $`o(n)`$ and some functions $`a_i(T),b_i(T)`$ satisfy

```math
 \mathbb E\#\{ i:X_i=0,\quad\space
 g_i(X,Y)\ne(1-Y_i)a_i(T)+Y_i b_i(T)\}=o(n). \qquad (3)
```

There is **no requirement** on the report at sites with $`X_i=1`$. The report can include any weighted or coarsened statistics and can be randomized. The comparison to the fields is exact. Then there exists a fitting matrix with $`r(M)=o(n)`$.

### Fix a report and align three rotations

By Markov on the sum of report surprisal and the number of errors, a set of probability at least half uses $`\exp(o(n))`$ reports and $`\exp(o(n))`$ possible error sets of size $`o(n)`$. Fix one report and error set giving a subset $`B'\subseteq B`$ of size $`3^n\exp(-o(n))`$. With randomized reports take all words compatible with this choice. Uniformity of the original word gives the same size lower bound.

For a uniform word $W$ on $`U^n`$, apply the same cyclic rotation of the three letters to every position, using powers $`j=0,1,2`$. Each word is marginally uniform. By the [Hamming transport estimate](j20-mix.md#three-copies-and-a-fixed-sparse-repair), with probability at least half all three can be put in $`B'`$ by $`o(n)`$ total edits. Fix the edited positions, their old values and new values in each rotation by pigeonholing over $`\exp(o(n))`$ choices. There remains a set $`\mathcal W`$ of original words with uniform probability $`\exp(-o(n))`$. Write $`W_j=(X_j,Y_j)`$ for the three repaired words. Each is in $`B'`$.

Let $I$ exclude all edited sites and the fixed error set. At each $`i\in I`$ the three local letters run through $U$ once. On all sites the sums of the three first bits and of the three second bits are fixed, even at edited sites by the recorded values. Thus $`\sum_j g_i(W_j)`$ is fixed by affinity. Two terms are $`a_i,b_i`$ from (3). The third, at $10$, must therefore also have a fixed value $`c_i`$. Optimality gives

```math
 a_i\le0,\qquad b_i\ge0,\qquad c_i\lt0.
```

The last inequality is strict since changing $10$ to $11$ cannot preserve a maximum. Hence at least one of $`c_i-a_i,b_i-a_i`$ is nonzero. Applied to $`W_0`$, and absorbing the fixed changes from the original word into the constant, this proves on $`\mathcal W`$ that

```math
 LX+NY=\text{constant},\qquad\space
 L_{i,*}=A_{i,*}-(c_i-a_i)e_i^\mathsf{T},\qquad\space
 N_{i,*}=C_{i,*}-(b_i-a_i)e_i^\mathsf{T} \quad(i\in I). \qquad (4)
```

Here $`X,Y`$ are the **original** word and the matrices have only rows indexed by $I$.

### Extract the matrix

For any $r$ columns of $L$ with distinct subset sums, under iid uniform corners the event (4) has probability at most $`(2/3)^r`$. Condition on $Y$ and on all other first bits. At the selected positions with $`Y_i=0`$ the first bits are independent fair bits, and at most one assignment can work. Each selected position contributes an average factor $`1/3+(2/3)/2=2/3`$. The lower probability from $`\mathcal W`$ forces $`r(L)=o(n)`$. Interchange the two bits for $N$.

By (1) both binary images have subexponential size. For every $`i\in I`$ choose the row of $L$ or $N$ with nonzero own coefficient and divide by it. Use identity rows on the $`o(n)`$ other positions. The resulting fitting matrix has image size at most the product of the two image sizes times $`2^{n-|I|}`$. Apply (1) again.

If there are no couplings among second bits, (3) is automatic with $`a_i=b_i=0`$. Indeed given $X$ in the projection of $B$, all maximizing choices for $Y$ are independent choices on the zero fields. At $`X_i=1`$ the field is strictly negative. The expected number of nonzero fields on $`X_i=0`$, times $`\log 2`$, is the conditional divergence to the uniform valid completion of $X$, averaged over $X$. This is at most $`n\log3-\log|B|`$ by the chain rule.

## Why a prescribed field can fail the test

Take a clique of size $`n=3k`$, $`u=\sum_i X_i`$, $`v=\sum_i Y_i`$, and let $`w(z)=\sum_i2^{i-1}z_i`$. Consider

```math
 \begin{aligned}
 q_0&=-4n((u-k)^2+(v-k)^2)+(u-k)(v-k)-\sum_i X_iY_i,\\[0pt]
 q_\eta&=q_0+\eta\big((u-k)w(X)+(v-k)w(Y)\big),\space
 \qquad 0\lt\eta\le2^{-n^2-2n}.
 \end{aligned}
```

The displayed forbidden products cancel in the expansion, and bit squares are unary. Both scores expose precisely the balanced disjoint words with $`u=v=k`$. Indeed the mixed term is bounded by half the squared deviations and the perturbation has magnitude below one. On the balanced counts only the overlap penalty remains. The number of these words is $`n!/(k!)^3=3^n\exp(-o(n))`$.

At $`X_i=0`$ the second field on this set is

```math
 (2Y_i-1)4n+\eta\big(w(Y)+(1-2Y_i)2^{i-1}\big).
```

For $`q_0`$ no report is needed. For $`q_\eta`$, **any** correctly predicted such field determines $Y$ given the index and its bit. With probability tending to one some prediction is correct under (3), since $2k$ sites qualify. Sending that index and bit on success and the whole word on failure would give $`H(Y)\le H(T)+o(n)`$. But $Y$ is uniform on the slice of weight $k$ and has linear entropy. The same argument holds on the other side. Thus even on the identical maximizing set one must allow changing the score. Coarse agreement of the fields is insufficient.

## Relation to collective variables and verification

The [retinal comparison](../2026-12-20-information-literature.md#depend--population-counts-and-k-pairwise-models-in-retinal-neuroscience) and [centered-count example](j20-depend.md) at `4b31116fe` concern the cost of changing the weight of a statistic. Here a statistic would have to retain the field information in (3). The [level-set bound](j20-collective.md#the-price-of-a-level-set) at `bb925f909` prices each level separately. For arbitrary quadratic backgrounds, a checkable sufficient condition for one such level is a distribution on subsets of it exposed by allowed scores, with every point in the level included with the same probability at least inverse polynomial. Sample polynomially many subsets and use Chernoff as in the parent. Their incidence counts approximate a constant simultaneously, so restriction and reweighting work for every background even when the level probability is tiny. For the parent the sparse pins can be chosen uniformly as part of a trial, giving a subexponential version of that condition. No conclusion for arbitrary coarse affine levels follows from their range alone.

[Lean](j20-mix-reports.lean) checks the minimum-cost replacement on shattered sets, the range upper bound for a representative family by Mathlib's Sauer–Shelah lemma, and the nonzero diagonal alternative. The choice of representatives, entropy and probability arguments, construction and asymptotic conclusions are handwritten. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at `--trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-mix-reports.py` for 3,127 subset-sum tests, the ternary example, all 4,096 scores per variant on six vertices and 720 exact field decodings. No independent review or priority claim. Neither a general score reduction to (3) nor a proof or counterexample to [the graph implication](j20-mix.md#decision) is supplied here.
