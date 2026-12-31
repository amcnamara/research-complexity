# Counting one vector once across all first differences

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · author result.** The [sign construction](signs.md) and the [full-grid construction](grid.md) rule out charging a drop in surviving dimension to the decrease in optimal activity under an output quotient in the stated scopes. Here is a joint charge that avoids that step. It applies to arbitrary output dimensions and yields a restricted lower bound. Keeping an entire supplied function space can defeat the charge even when a common linear map repairs it.

## One calculation for all outputs

Take any list $`f_i:\{-1,1\}^m\to\mathbb R^j`$. Let $`S_i`$ be its individual vector supports, $`p_i`$ their uniform masses, $`s=\sum_i p_i`$, and $`N(S)`$ the closed distance-one neighborhood of $S$ in the cube. Let $`\Delta`$ be the dimension of the linear functions in the span, equivalently the rank difference in the [transfer](../../../../TRANSFER.md).

For each column separately, cover the input coordinates by sets on which it is affine when the other signs are fixed. A fractional cover with nonnegative weights whose sum at each coordinate is at least one works. Write $`r_i`$ for its total weight. Then

```math
        \Delta\le \sum_i \Pr[N(S_i)]
          \le \sum_i\min\{1,(1+r_i)p_i\}. \qquad (1)
```

At each word $x$, evaluate all the differences $`f(x)-f(x^{(v)})`$, where $`x^{(v)}`$ flips coordinate $v$. Together they determine every coefficient of a linear function. The map is injective on the surviving linear subspace. Its rank on the whole list is at most the number of indices with $`x\in N(S_i)`$. Averaging gives the first inequality without summing output costs.

For each affine set and each fixing of its complement, pick one coordinate with nonzero vector coefficient if possible. Flip this coordinate on the entire fiber, or act as the identity if none exists. This is a permutation. A zero word with an active neighbor obtained by flipping any coordinate of the set must go to an active word under this permutation. Each word in $`N(S_i)\setminus S_i`$ is therefore covered at weight at least one, and each permutation pays at most $`p_i`$ before weighting. Add the original support just once.

In Walsh coordinates a set is eligible exactly when each nonzero monomial meets it at most once. Indeed the coefficient of any pair or larger intersection is a function of the outside signs, zero on every fixing exactly when all its Fourier coefficients vanish. One can thus use fractional coloring of the graph joining variables occurring together. With a common partition into $d$ eligible sets we obtain $`\Delta\le(d+1)s`$. Constant and arbitrary nonsingleton coefficients are allowed subject to that condition. The partition property persists under all linear combinations of the columns and output maps. Activity itself can change under label mixing.

**Controls.** A single affine layer can cost a factor two, as $`x_1+x_2,x_1-x_2`$ span two dimensions with one active column. The [sign blocks](../../../../TRANSFER.md) use $`d=\lfloor\log_2 u\rfloor`$ layers by position in a block. Their ratio $`\Delta/s=u/\lceil u/d\rceil`$ approaches $d$ in relative terms. The [odd blocks](signs.md) have $d$ given layers, with the sharper factor $d$ proved there. The [checked full-grid design](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) uses separate row tiles of height $`gR_*`$. On taking the difference of complementary binary requests, each label depends only on signs in its row tile. Use layers indexed by position in the tile. Even after mixing all the resulting columns, the common partition remains valid. The checked counts give $`gR_*=O(u^{1/8}\log u)`$. This control uses the decoder's actual dependence on inputs. The storage cap alone does not supply those layers.

## When the neighborhood count is too large in every basis

For a growing example let $d$ run over sufficiently large powers of two. Choose

```math
 u=2^{10d},\quad B=u/d,\quad M=Bu,\quad
 N=2^{d-1},\quad q=2^{9d},\quad R=2^{6d}.
```

Partition $u$ variables into $B$ disjoint blocks of size $d$. On each block take all $N$ signed indicators $`b_z(w)=\mathbf1_{w=z}-\mathbf1_{w=-z}`$ with $`z_1=1`$. Give each block $E$ a color $`c_E(x)\in[q]`$ at every full word. A cell is one triple of block, antipodal pair and color. Allow arbitrary vector coefficients $`v_{E,z,t}\in\mathbb R^u`$ and let $V$ consist of the functions

```math
        f(x)=\sum_{E,z} b_z(x_E)\,v_{E,z,c_E(x)} . \qquad (2)
```

There are choices of colors with the following simultaneous properties.

* $V$ has dimension $`L=MNq=u^3/(2d)`$, contains all $`u^2`$ linear functions and has minimum generating activity $M$.
* Every generating list has $`\sum_i\Pr[N(S_i)]\ge qM/2`$. More generally each nonzero column in $V$ contributes at least $`1/(2N)`$ here, so retaining a positive fraction of the dimension still incurs the same order of loss.
* For **every** minimum-activity generating list and **any** $u$ distinct words, the union of active indices has size at least $`MR/2`$. This includes choosing the words after seeing the basis. Using spanning words to make evaluation injective thus costs a factor larger than $`\sqrt u`$ over the minimum mean. Both counterexamples concern the estimation method. They do not refute the target bound on $`\Delta`$.

### Proof by choosing the colors once

Independently for each block and whole word draw a uniform color. These choices are part of the fixed design. On the enlarged domain of words and all $B$ independent colors, let $`p^*(f)`$ be the probability of nonzero output according to (2), referring initially to its coefficient array. On the sampled table write $`p(f)`$ for the actual activity.

**Support gap on the enlarged domain.** A single nonzero vector coefficient has $`p^*=1/(Nq)`$. Every array with at least two nonzero vector coefficients has

```math
                         p^*\ge (2-1/N)/(Nq). \qquad (3)
```

Call a block and pair variable if the coefficient varies with color. Whenever that pair occurs, conditioning on the word and the other colors gives nonzero probability at least $`1/q`$. Two variable pairs occur in union with probability at least $`2/N-1/N^2`$, since pairs on one block are disjoint and the blocks are independent.

A nonzero array constant in color on every pair costs at least $`1/N`$. Fix the other blocks and inspect a block with a nonzero odd function. With zero offset the claimed mass follows, and with nonzero offset at most half its words cancel by oddness. If only one pair varies and no value occurs more than $`q-2`$ times on it, the conditional bound there improves to $`2/q`$. Otherwise replace the unique exceptional value by the majority value. The resulting constant-in-color array is nonzero unless the original was a single coefficient. The replacement agrees with the actual value with probability at least $`1-1/q`$ conditional on each word. This proves (3).

**Uniformity over real coefficients.** There are $`H=2^u q^B`$ potential rows, one for each word with colors, in scalar feature dimension $`P=BNq`$. A vector array vanishes on precisely the rows in a linear kernel. Its zero rows are determined by a basis of at most $P$ of those rows, since their span contains only zeros among the potential rows. Hence there are at most $`(H+1)^P=\exp(\mathrm{poly}(u))`$ patterns. This count includes arrays selected after seeing the colors.

For any one pattern, the nonzero count is a sum of independent indicators across words with mean $`\mu=2^u p^*`$. For $`\eta=1/u`$ the chance of relative deviation greater than $`\eta`$ is at most $`2\exp(-\eta^2\mu/3)`$ by the elementary multiplicative Chernoff bound. Indeed the exponential moment is at most $`\exp(\mu(e^\lambda-1))`$ for either sign of $`\lambda`$ by independence, giving the bound at $`\lambda=\log(1\pm\eta)`$. Except for the zero array $`\mu\ge2^u/(Nq)`$. A union bound gives, with probability tending to one,

```math
                  (1-\eta)p^*(f)\le p(f)\le(1+\eta)p^*(f)
                          \quad\text{for every array}. \qquad (4)
```

This proves injectivity and the stated dimension. Taking coefficients constant across colors supplies the linear functions by the odd block bases. By (3) and (4) every column using several cells costs strictly more than the most costly one-cell column. In a basis at most $u$ columns can belong to each individual cell. Any missing such columns must be replaced in equal number by more expensive columns. Thus every minimizing generating list consists, up to zeros, of a full vector basis on each cell. This costs exactly $M$ at every word.

**All neighborhoods.** For an array varying on one or more pairs, choose a variable pair. Its $`A=2^u/N`$ possible center words each have $`u-d+1`$ words in their closed neighborhood preserving that pair. At each of these words the array has nonzero probability at least $`1/q`$, independently between words. If at least half the centers have no active word in their neighborhood, one can greedily choose

```math
                  h=\left\lfloor A/(2(u+1)^2)\right\rfloor
```

such centers with disjoint neighborhoods, since one choice excludes at most $`(u+1)^2`$ centers. The probability for this pattern and pair is at most

```math
          \binom Ah \exp(-h(u-d+1)/q)
          \le \exp\big(h(\log(eA/h)-(u-d+1)/q)\big).
```

Here $`\log(eA/h)=O(\log u)`$ while $`u/q=u^{1/10}`$. Union over all zero patterns and all $BN$ possible pairs still gives vanishing failure probability. The probability estimate only needs the zero pattern, so for each realizable pattern with variation one may fix any representative and one of its variable pairs. A nonzero color-independent array already has mass at least $`1/N`$. This proves the second property.

**All choices of words.** On fixed $u$ distinct words, a block sees at most $R$ colors with probability at most $`q^R(R/q)^u`$. Different blocks use independent colors. The probability of any choice of words with at least half the blocks that poor in colors is at most

```math
        2^{u^2+B}\big(2^{9dR-3du}\big)^{B/2}
           =2^{(-1/2+o(1))u^2}.
```

On the complementary event at least $`BR/2`$ distinct cells are used and each contributes $u$ distinct active labels in every minimizing basis. All required events therefore occur together.

## A repair with one linear map

For every list in this same $V$, regardless of whether it generates $V$, one has

```math
                      \Delta\le\frac{d+1}{1-\eta}\,s. \qquad (5)
```

Choose a single uniform color independently per block, **shared by all words and all columns**. In (2) substitute these fixed block colors for the word-dependent colors. By injectivity this defines a common linear map on $V$. It fixes all linear functions, which have representations constant in the colors. Thus their surviving dimension cannot decrease. Its expected cost on any column is exactly $`p^*(f)`$ by interchanging the averages. The image uses the $d$ layers given by position within a block. Apply (1) there and take expectations using (4). This proves (5) despite the large neighborhood cost for every basis of the supplied space.

The measurement version can avoid duplicate readings. For each cell store an invertible change of the $u$ coordinates of $`W_E^\top z`$, using distinct Vandermonde rows across its color choices. Decode with the inverse and the orientation sign. The cell bases can be chosen independently for a minimizing list, with the corresponding dual measurements. Choosing just one color throughout each block permits redecoding on the original dictionary. The new functions span a much smaller space. For the original quotient question, this example also admits a minimizing basis aligned across cells, saving $k$ per block for a coordinate kernel of dimension $k$. The [incidence example](signs.md) addresses that stronger obstruction separately.

## A precise test after discarding functions

For any balanced full-recovery span $`V\supseteq\mathcal H`$, ask for a **common random linear retraction** $`P:V\to\mathcal H`$ fixing $`\mathcal H`$ pointwise. Test whether one can have, on a prescribed finite family $`F\subset V`$,

```math
           \Pr_P[P f\ne0]\le C\Pr_x[f(x)\ne0]\qquad(f\in F). \qquad (6)
```

For a generating family, the rank of the retraction gives $`u^2\le Cs`$ by counting nonzero images and averaging. A uniform $`C=O(\log u)`$ for the lists in the brief would suffice for matching. A uniform $`C=O(\sqrt u)`$ would suffice for the milestone. The stronger test allows arbitrary finite dependent families in the same space. In (2) the freezing map followed by all first differences at a uniform word, dividing each difference by twice the flipped sign to reconstruct the linear coefficients, proves (6) with $`C=(d+1)/(1-\eta)`$ simultaneously for every function. In [the incidence space](signs.md) the joint lifted evaluations followed by the inverse of (5) on the coupled words prove it with $`C=d`$. These are auxiliary random witnesses. The underlying schemes remain exact at every request.

**Equivalent finite test.** Give $F$ arbitrary nonnegative weights. Delete enough members for the span of the remainder to meet $`\mathcal H`$ trivially. Condition (6) is equivalent to being able to do this for every weighting with deletion weight at most

```math
                       C\sum_{f\in F} w_f\Pr_x[f(x)\ne0].
```

Indeed the vectors killed by any retraction meet the requirement. Conversely a retraction killing any admissible remainder exists by extending a linear map on a direct sum. There are finitely many patterns of nonzero images on $F$. Separate their convex hull plus the nonnegative orthant from the vector of right sides in (6) if it lies outside. The separating functional minimizing on this upward closed set must have nonnegative coefficients and gives exactly a violating weighting. Membership supplies a finite distribution of retractions.

On an independent list this weighted test alone is circular as an attempted proof from rank bounds. Order by decreasing weight, retaining successive members independent modulo $`\mathcal H`$. At every weight threshold the deleted count is exactly the dimension of the threshold span intersected with $`\mathcal H`$, by rank-nullity. Integrating those counts over the threshold gives the optimal deletion weight. Thus bounds on all such intersections would already give the test. For a dependent family, deletion can cost more. If $`0\ne h\in\mathcal H`$ and $`v\notin\mathcal H`$, two of $`v,v+h,v+2h`$ must be deleted despite the intersection having dimension one. The distinct next question is whether the stronger test on dependent families has a counterexample, or whether a common low-cost retraction can be obtained without assuming the desired rank estimate.

## Checks and attribution

[Layers.lean](Layers.lean) verifies the weighted permutation bound for the neighborhood under the covering premise, with rational weights. [Coupling.lean](Coupling.lean) supplies `activeRank` for the injective map. Their axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The fiber argument, concentration, identification of the minimizing bases and retraction are hand proofs. [layers.py](layers.py) checks all 19,683 ternary coefficient arrays on two layers of two variables, attaining ratio three, and a vector example using the five-cycle fractional cover. With two blocks, two pairs and three colors it checks 531,441 scalar arrays in the enlarged model. The minimum mixed support is $`7/24`$ against $`1/6`$ for one cell. The script also checks shared color freezing and six storage and union-bound exponents. It does not instantiate the random asymptotic table.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector
python3 -B "$D/layers.py"
node graph/github_math.cjs "$D/layers.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Layers.lean")
```

The [older color argument](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive/colors.md) uses masks to obstruct additive splitting. Here the independent choices per block and word test joint first differences and arbitrary spanning sets of requests. [The pair bound](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-rigidity/rank.md) concerns pairs of reading labels. The graph in (1) concerns pairs of input variables within one coefficient function. [Clifford, Grønlund and Larsen v1, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8) charge finite-bit cells over finite fields. Here storage consists of unrestricted real scalars. These comparisons provide no direct implication for the unrestricted target.

**Coverage on 31 December 2026.** The ticket comparison used published program records, the historical and semantic indexes and primary texts for the ingredients in [signs.md](signs.md) and the measurement comparison above. Topics included output quotients, minimum-support bases, sparse Fourier interactions, full spark frames, grid support bounds, polynomial graph overlaps and matrix-vector data structures. Local coverage included arXiv 316 with updates through 29 December, S2AG CS v2 from 10 November and Crossref links from July. Both arXiv and journal or conference DOI lookups were made for 1110.3548, 1508.06020, 1711.05403 and 1504.01836. Outgoing S2AG references were absent for those lookups, and the preprint and journal records for 1711.05403 resolved separately. The historical index warned of staleness. Priority remains open, independent of the proofs and finite checks.
