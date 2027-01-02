# A rank requirement on the actual inequality slacks

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Every lift is subject to the requirement below. It is a rank requirement on a function carried by one physical inequality. It does **not** yet force superpolynomially many inequalities. The last section gives a control on the very same inputs.

## Statement

Use the [registered grid](../../../../MODEL.md#the-registered-test) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e` and the [star restriction](star.md) at `83ab5c0837bc9c251a558303b8fbcf9869a4bd9e`. Write $m=2r-2$. For every sufficiently large $m$ there is **one** bounded-degree graph on these $m$ varying bits and one layer of weight $t$, fixed before the lift. Selections containing an edge are genuine. Independent selections are forbidden. Each bit is complemented in its physical field. The rest of the word is fixed.

Take any of the following witnesses of size $s$.

1. A real lift with $s$ inequalities for an inner polytope in the whole reflected polygon that keeps all required vertices and misses every forbidden vertex. Extra projected points, unbounded fibers, free equations and arbitrary affine maps are allowed. The cube version works as well. Choose **any one** lifted point for each required word. Read its $s$ physical inequality slacks.
2. Any exact $s$-product nonnegative factorization on the prescribed required-by-forbidden cut of either squared reflected distance or Hamming distance, decreased by **any** common $`e\gt0`$ leaving the entries nonnegative. Read its $s$ left factor values at each required word. No fixed-scale claim is needed.

In fact, the result only needs all required and forbidden examples on the one layer. For each readout, keep its values on the required selections of this layer. A **completion** assigns arbitrary reals to the other selections, independently for each readout. This includes arbitrary values off the layer. Split the $m$ sites into parts each of size at least $`m/3`$ and view a completion as a matrix indexed by assignments on the two parts. Rank below always means ordinary real matrix rank unless specified otherwise.

**Result.** On every such split at least one readout has minimum completion rank at least

```math
                \Omega\!\left(\frac{m}{\log(2ms)}\right).                   \qquad (1)
```

In particular a polynomial budget forces rank $`\Omega(n/\log n)`$ on one physical slack or factor. A constant bound on all these ranks requires $`s=\exp(\Omega(n))`$. The hard readout may depend on the split. The choice of values in the lift remains completely free before measuring any of them.

There is a stronger tradeoff. Take any completions, all of rank at most $R$ on **one** common balanced split. Suppose their negative regions on this layer can be covered by $L$ strict negative tests, each nonnegative on every required selection there. Each test can choose its **own** balanced split and any matrix of rank at most $h$, $`1\le h\le m`$, whose negative entries implement that test. Only the signs on the layer matter. Then, with absolute constants,

```math
  1\le (m+1)^{O(1)}
      \left((1+N^2+sR)\exp(-\Omega(m))+L\exp(-\Omega(m/h))\right).         \qquad (2)
```

For (1) choose minimum-rank completions on the requested split. Use the completions themselves as the tests with $L=s$ and $`h=\max(1,R)`$. If $`R\gt m`$ there is nothing to prove. Rank zero for every readout is impossible since then all lift equations below hold on the whole layer except an exponentially small fraction of the forbidden examples, while no sign fails there. Since $N$ is polynomial in $m$, (2) implies (1). In (2) even subexponential common rank is allowed when ruling out polynomially many tests of rank $`o(m/\log m)`$.

## A common population of forbidden vertices

There is a simple graph of maximum degree $`\Delta=256`$ having an induced matching of size at least $`\gamma m`$ crossing **every** balanced split, for a constant $`\gamma\gt0`$. Indeed take the union of 128 independent uniform permutations, joining each vertex to its image and removing loops and repeats. For fixed disjoint sets of size $`a=\lfloor m/5\rfloor`$ the chance that all permutations avoid sending the first into the second is at most $`\exp(-128a^2/m)`$. This beats the $`3^m`$ possible ordered pairs for large $m$. Greedily take crossing edges, deleting both endpoints and all their neighbors. Each step removes at most $`2(\Delta+1)`$ vertices. Until one side has fewer than $a$, another edge exists. This proves the assertion, for example with $`\gamma=1/(20(\Delta+1))`$. There are fewer than $`2r^2`$ edges for large $r$. No graph generation assumption is used for a lower bound.

Fix a small constant $`\alpha\gt0`$ with $`\Delta\alpha\lt\gamma/2`$ and choose $`\eta=4^{-1/\alpha}`$. Give an independent set $I$ probability proportional to $`\eta^{|I|}`$, and all other sets probability zero. Denote this distribution by $`\nu`$. Since the empty set has weight one, the probability of size exceeding $`\alpha m`$ is at most $`2^m\eta^{\alpha m}=2^{-m}`$. Fix a most probable size $t$. It has probability at least $`1/(m+1)`$ and $`t\le\alpha m`$ for large $m$. This fixes the [physical bit layer](star.md#all-variation-has-one-bit-per-leaf) once and for all.

For the split of any test fix a crossing induced matching as above. Condition on the choice outside its endpoints. More than $t$ selected vertices can be ignored since we estimate only the mass **on** the layer. Discard pairs having a neighbor already selected outside, conditioning on the remaining choices in the discarded pairs too. At least $`k_0=\gamma m/2`$ free pairs remain since at most $`\Delta t`$ pairs were discarded. The matching is induced, so on the remaining $`k\ge k_0`$ pairs the law is a product over pairs with respective probabilities

```math
             (00,10,01)\quad\longmapsto\quad(1-2q,q,q),
                \qquad q=\eta/(1+2\eta).                                \qquad (3)
```

We have **not** conditioned on the total size. All subsequent estimates count only selections of size $t$ inside this distribution. They are uniform in the outside choices and the split.

## Equalities survive arbitrary separate completions

Let a matrix of rank $u$ vanish on every required entry of the layer. Its nonzero mass there under $`\nu`$ is at most

```math
                     (m+1)u(1-q)^{k_0}.                                \qquad (4)
```

Condition further on which of the $k$ free pairs are active, meaning exactly one endpoint was chosen. Say there are $j$ active pairs. Their orientations are independent fair bits. For a fixed number selected on the left, index the rows by the corresponding left subsets $A$ of the active pairs and the columns by complements of such subsets $B$ on the right. If the total size is wrong the contribution is zero. Otherwise any $`A\ne B`$ has some $`i\in A\setminus B`$, so crossing those choices selects both endpoints of an edge without changing the weight. That entry is required. The submatrix is diagonal, hence at most $u$ diagonal entries can be nonzero. Summing over the at most $j+1$ left sizes and taking expectation gives (4) by $`\mathbb E 2^{-j}=(1-q)^k`$.

In a lift, the pairs consisting of a displayed point and a slack vector arise by projecting the affine equations defining those quantities and the free lift equations, then requiring all slacks to be nonnegative. Projecting just the equations gives an affine subspace, regardless of fiber boundedness. In a factorization, use the equations pairing the left vector against **every** right factor to give the prescribed shifted readings. A forbidden word fails its own equation for every nonnegative vector, since the right hand side there is $-e$. The lift and factor cases therefore both forbid simultaneous equality and nonnegativity there.

Substitute the separate completions into these equations on the fixed bit subcube. In both cases each residual is an affine combination of the completions and the displayed coordinates. For Hamming distance the latter are the bits. For the parabola they are $`f,f^2`$. Expanding the [reflection recurrence](../../../../MODEL.md#pay-for-one-common-decrease) gives $f$ as a sum of $N$ weighted products of initial signs. Each such product separates across **any** split, including an interleaved split. Thus $f$ has rank at most $N$ and its square at most $`N^2`$. All residuals vanish at the required entries and have rank at most $`1+2N^2+sR`$ on the common split. The same bound holds for every linear combination. Take a combination nonzero wherever any equation fails on the layer. Such coefficients exist since a finite union of proper hyperplanes cannot cover their real parameter space. One can first take a finite equation basis. Thus (4) charges the **union** of failures just once.

## A bound for one strict negative test

Here is the geometric estimate needed to avoid dependence quadratic in the rank in the exponent. For a product probability on a finite row set and at most $`2^m`$ columns, let a matrix of rank at most $`h\le m`$ be strictly negative with probability $`\delta\gt0`$. It contains an all-negative rectangle of row mass at least $`(\delta/K)^{2h+1}`$ and column mass at least $`\delta/2`$, where $K$ is polynomial in $m$. The second side has no power depending on $h$.

To see this, factor the matrix into row points and column linear forms in $`\mathbb R^h`$. Put the points inside a bounding box. Consider the list of all possible vertices from $h$ independent planes among the column hyperplanes and the box walls. Ignore identically zero forms. There are at most $`(2^m+2h)^h`$ candidates. For each simplex on at most $h+1$ such vertices, say a column crosses it if it takes **both strict signs** there. A sample of $`b=\lceil C(m+1)^3/\delta\rceil`$ independent columns hits the crossing set of every candidate simplex of crossing mass greater than $`\delta/4`$ with positive probability. This follows from the union bound over at most $`(h+1)(2^m+2h)^{h(h+1)}`$ choices and miss probability at most $`\exp(-b\delta/4)`$, taking $C$ large. A zero form in the sample can be dropped.

Fix such a sample. The box split by its hyperplanes has at most $`(b+1)^h`$ full-dimensional cells, by adding hyperplanes one at a time and counting the regions on each new hyperplane, giving the binomial sum through $h$. Cover each closed cell by at most $`(b+2h)^h`$ simplices on its vertices. Recursively cone from one vertex over each facet avoiding it. Each face has at most $b+2h$ facets by restriction, and following a ray from the chosen vertex proves coverage. Include relative interiors of all simplex faces so boundary points are covered too. Assign each point to one such relative interior. There are at most $`2^{h+1}(b+1)^h(b+2h)^h`$ groups. No sampled hyperplane crosses its simplex. Except on columns of mass at most $`\delta/4`$ per group, strict negativity is constant within the group. A linear form weakly nonpositive on all vertices is strictly negative throughout the relative interior if it is negative at even one vertex, and otherwise zero. The opposite case is immediate.

It follows that the mean column mass negative throughout a group, weighted by row mass, is at least $`3\delta/4`$. Groups with such mass at least $`\delta/2`$ account for row mass at least $`\delta/4`$. Taking the largest of them proves the estimate, for instance with $`K=C'(m+1)^3`$ for a large absolute $`C'`$. Ties need no perturbation.

### Asymmetric resampling

Use (3) for the test's own split. Write $a=q$ and $`b=q/(2h+1)`$. Represent each free pair by a fair coin. On heads take independent endpoint indicators of probabilities $`a,b`$ conditioned against selecting both. On tails use the residual law. It exists because the conditional probabilities of $`10,01`$ are at most $q$ each, and the probability of $00$ is at most $`1\le 2(1-2q)`$. Use independent samples across pairs. Expose the coins and fix all tail values.

For the $l$ heads first use the **unconditioned** product law on the left and right. Restrict rows and columns to specified numbers of selected heads on each side giving the correct total weight. All negative entries in this submatrix must avoid every double hit. Within any all-negative rectangle, at each head at least one endpoint is absent throughout its side. Thus its row mass under the original product law is at most $`(1-a)^{l/2}`$ or its column mass is at most $`(1-b)^{l/2}`$.

Let $`\delta`$ now be the unconditioned mass of negative entries on these two cardinality classes. Applying the geometric estimate after normalizing each class gives a rectangle of **unconditioned** masses at least $`(\delta/K)^{2h+1}`$ and $`\delta/2`$. Indeed if the classes have masses $`u,v`$, the normalized density is $`\delta/(uv)`$ and multiplying the conclusions by $`u,v`$ respectively suffices. Consequently

```math
               \delta\le K\exp(-bl/2).
```

There are at most $`(m+1)^2`$ pairs of cardinalities. Restoring the no-double-hit conditioning costs at most $`(1-ab)^{-l}\le \exp(2abl)`$. As $`a\le1/8`$, the negative mass on the layer is at most $`(m+1)^2K\exp(-bl/4)`$. Averaging over the fair coins gives at most

```math
 (m+1)^2K\left(\frac{1+\exp(-b/4)}2\right)^k
       \le (m+1)^2K\exp(-b k_0/16).                                     \qquad (5)
```

This holds for each test separately. Crucially all estimates are against the same $`\nu`$. Equal endpoint biases of order $`1/h`$ would lose another factor of $h$ in the exponent.

Every independent selection on the layer fails an equation or makes some completed readout negative. Apply (4) and (5) and use layer mass at least $`1/(m+1)`$. This proves (2).

## What can be charged on overlapping intervals

For any bit order split its reflected intervals at the prefix containing half the varying sites. The remaining interval has the suffix coordinate $z$. At every endpoint before this split, the corresponding folded coordinate is $`A(x)+\epsilon(x)z`$ for prefix $x$ and a sign $`\epsilon(x)`$. Its square has the same suffix square on all prefixes. All later coordinates depend on the suffix alone. Thus one affine test on **all** these coordinates, their squares and the raw bits has the form

```math
                   a(x)+b(y)+c(x)z(y).
```

It has rank at most three, including on overlapping restrictions. Consequently even if **each test chooses a different order**, exponentially many such tests are needed to exclude the forbidden vertices while retaining the required ones. Apply (5) directly. The same applies to arbitrary real functions of the two sides with a bounded number of mixed products, on a balanced split chosen per test. A test that only applies on a subinterval must include the cost of enforcing that qualification in its negative region.

For a single reflection lift augmented by $s$ arbitrary inequalities and $j$ additional continuous variables, suppose the only other coordinates used are these fixed endpoint readings. First eliminate equations. Consistency conditions are affine equalities, and the solution is affine in the readings plus at most $j$ free variables. A basis of consistency conditions costs only $O(N)$ tests of both signs. Infeasibility of the remaining inequalities has a nonnegative multiplier annihilating the free variables. Normalize its sum to one and take a vertex of this multiplier polytope that still witnesses strict infeasibility. Such a vertex uses at most $j+1$ independent columns of the equality system including normalization, or a dependence permits a two-sided perturbation. Each support determines at most one vertex. Therefore

```math
                   O(N)+\sum_{i=1}^{j+1}\binom{s}{i}
                        \ \ge\ \exp(\Omega(m)).
```

For polynomial $s$ this forces $`j=\Omega(m/\log m)`$. Exponentially many **projected** tests can be supplied by polynomially many physical inequalities. The physical statement (1) avoids counting projected tests as paid inequalities.

## Sharpness control on the same family

In [the shared control](star.md#a-single-cheap-lift-defeats-the-whole-example-family) keep the computation for each incident pair local. Use AND gates to mask each raw entry bit by membership of either endpoint or both in the chosen cut. Instead of Boolean addition for the final loss, impose its one signed linear inequality directly on these masked bits, with the integer place values and the coefficients given there. At endpoints this is exact, with the same polynomial size and bit bounds. It preserves the whole required set and rejects every independent example in the construction at every encoding. This is still a subfamily of the forbidden set.

On the fixed layer, each raw field and each local cut membership uses at most one variable site. For the true center, any pair reading masked by both memberships uses at most two sites, since a varying spoke involves the center itself. For a different center only its reading of the true center can vary among the membership bits. Thus every gate slack and final cut slack on the cube has a completion of degree at most two in the varying bits, by using the same gates and linear readings off the layer. A quadratic has matrix rank at most $m+2$ across any split by grouping mixed terms by one endpoint. On the reflected polygon use the same construction with the given order. On a prefix split the extra reflection and linkage slacks have rank at most three. This gives an upper control within a logarithm of (1). For either shifted table restricted to these forbidden examples use the dual multipliers for the corresponding tangent or Hamming readings and a constant slack for the residual above a sufficiently small common positive shift. The minima are positive by compactness and exclusion. Thus the same row ranks suffice.

The full polygon alone has the two-inequality reflection step per bit. At shift zero the squared distance telescopes into the two directed products per bit of the [reflection comparison](https://github.com/amcnamara/research-complexity/blob/2c97e9081444a2b8d20db1fb2552dd55402dad00/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-parabola.md#what-reflection-transfers). On a prefix split each left factor then has rank at most two. The contradiction in the equation argument uses $`-e\lt0`$, so it disappears exactly at zero.

The unresolved cost is supplying the high-rank readings for **all** obstructions simultaneously. The same physical inequality can have high rank in many restrictions. Neither (1) nor (2) alone excludes any polynomial budget for the unrestricted separator, or supplies a direct lower bound on the full mixture price.

## Evidence and attribution

* [Diagonal.lean](Diagonal.lean) proves the crossed selection claim and rank count on each fixed-size set of active orientations, with the vanishing property and a factorization through the specified rank as hypotheses. The axiom reports for both declarations at trust zero contain `propext`, `Classical.choice` and `Quot.sound` only. Toolchain and mathlib revision are as in [the first checks](star.md#verification). [crossing.py](crossing.py) tests 243 orientation probabilities with exact rational arithmetic, 17,577 crosses and 4,096 prefix readings. The graph, probability bounds, hyperplane argument and pricing are hand proofs. These are author checks.
* [Bova, Capelli, Mengel and Slivovsky, v3, 19 February 2015, Lemma 3 and Corollary 2](https://arxiv.org/pdf/1411.1995v3#page=8) use a matching across an expander cut to force many fixed variables in vertex covers. Their [IJCAI 2016 paper, Theorem 6](https://ijcai.org/proceedings/2016/147) uses rectangles with multiple balanced partitions. Complementing vertex covers gives the independent sets used here. Ordinary rectangles need no low-rank completion argument.
* [Fox, Pach and Suk, v3, 14 October 2016, proof of Theorem 1.1 and Lemma 2.2](https://arxiv.org/pdf/1502.01730v3#page=7) use cuttings for dense semi-algebraic incidence, also in the [published article](https://doi.org/10.1137/15M1007355). The sampling argument above tracks the growing dimension and unequal side masses. The complete polygon uses the classical reflection step, compare [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=4). [Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) concerns optimized Hamming rank and separation. The [internal shifted completion](https://github.com/amcnamara/research-complexity/blob/e62fd52e5799a38f697f6f4c38966aff2ae6df11/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-grouped/completion.md) concerns split products on two copies and typical labelings.
* I searched the programs and historical indexes and the lexical and semantic paper index for reflected intervals, rank completion, cyclic polygons, graph CNFs, cuttings and density bounds. The local historical index reported staleness. I checked the academic graph in both directions on the two preprints above, the SIAM DOI, the cyclic polygon preprint and DOI, the Hrubeš DOI and arXiv:2105.11996. S2AG CS v2 is from 10 November 2026 with limited citing years, Crossref to arXiv from July 2026, arXiv snapshot 316 with updates through 29 December 2026. The SIAM DOI did not resolve locally. A broad cyclic title search hit a temporary storage limit. I used direct identifier lookups and web checks of the primary texts. Some reference lists were empty. The fixed layer, asymmetric resampling, separate completion bound and application to this promise are deductions here. Priority is unresolved.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola
python3 -B "$d/crossing.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Diagonal.lean")
```
