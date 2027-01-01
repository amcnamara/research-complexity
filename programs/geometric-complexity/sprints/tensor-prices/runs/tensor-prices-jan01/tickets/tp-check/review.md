# Independent check of the two tensor prices

**Confirmed for Section 2.** The [pinned calculation](https://github.com/amcnamara/research-complexity/blob/4529bbda0f9b89ce95cd552baaf13095d3828b3b/programs/geometric-complexity/sprints/tensor-prices/TRANSFER.md#L29-L66) is the historical input to `tp-price`. This review covers the [statement](../../../../SPRINT.md#first-independent-review) only. It gives no verdict on subsequent work by PRICE.

| Operation or characterization | Numerical price $F$ | Support price $`F^0`$ |
|---|---|---|
| Product of sitewise nonnegative linear maps | Nonincreasing | Nonincreasing |
| Direct sum with a common tag at every site | Additive | Additive |
| Kronecker product paired site by site | Submultiplicative | Submultiplicative, with equality |
| Unit weight on one cut | Minimum total weight of dominated rank-at-most-one atoms covering the entries | Fractional positive-rectangle cover on that flattening |

Use the same finite set of at least two sites, finite nonempty alphabets and the same weights throughout. Drop zero weights and normalize the rest to sum to one, as in the source's division by total weight. Each cut has two nonempty sides. The arrays have nonnegative real entries. There is no approximation. Only the support version was submitted for multiplicativity.

I had no previous exposure to the evidence. Before opening the brief or proof I froze the possibility that a correlated product rectangle beats independent tests, or a merge needs different input laws for different cuts. I tested the three-entry L and a weighted merge before reading the proof. The main independent check uses linear certificates in place of the source's mutual information calculation. The merge kernel and single-cut separation agree with the source.

## One law and a simultaneous coverage threshold

For nonzero $X$ let $E$ be its positive entries. An atom lies in the entrywise box below $X$ and has rank at most one across its cut. It obeys closed minor constraints. The atom set and its finite-dimensional convex hull are compact. Write $`V_C(X)`$ for the hull divided coordinatewise by $X$ on $E$. A uniform mixture of single cells at their full values gives $`1/|E|`$ on every entry. The extended loss, summing only on the positive mass of $P$, is lower semicontinuous with a finite minimum. Each cut can use its own minimizer at the **same** law.

For a tuple of ratios $`v_C\in V_C(X)`$, let $`g(v)_e=\prod_C v_{C,e}^{w_C}`$. Then

```math
 t_X=\max_{(v_C)}\min_{e\in E} g(v)_e,\qquad F(X)=1/t_X. \qquad (1)
```

Indeed the set of nonnegative vectors bounded above by some $g(v)$ is compact, contains a positive vector and is convex by concavity of weighted geometric mean. To see concavity, fix one cell and write $`z=\sum_i a_i x_i`$ for a convex combination of strictly positive vectors indexed by cuts. Weighted AM–GM gives $`g(x_i)/g(z)\le\sum_C w_C x_{i,C}/z_C`$ at this cell. Averaging over $i$ gives a right side of one. Zeros follow by continuity. The set is disjoint from the open orthant of vectors strictly above $`t_X`$ in every coordinate. A separating functional must be nonnegative by unboundedness of that orthant. Normalize it to a law $P$. Then $`\mathbb E_P g(v)\le t_X`$ for every tuple. Applying Jensen to negative log gives weighted loss at least $`-\log_2 t_X`$ even after minimizing over the tuple. Conversely a maximizing tuple has every coordinate of $g(v)$ at least $`t_X`$, giving the opposite bound at every law. This proves (1) including laws with zeros and shows the supremum is attained.

**One cut.** A cover of positive total weight $c$ gives a ratio at least $1/c$ everywhere by dividing the atom weights by $c$. Conversely multiply a maximizing mixture by $`1/t_X`$ to cover $X$. Thus the minimum is attained with finite mixtures. Every individual rank-at-most-one member of $`K_C(X)`$ is already an atom since it is in the box. A numerical cover yields a fractional support cover by enlarging each atom to its support indicator after normalization. On a binary input the rectangle indicators themselves are admissible. An exact nonnegative factorization gives a numerical cover of cost at most its number of terms, since each term is individually dominated.

**Why aggregate excess matters.** Take the binary support $`\{1,2\}^2\cup\{1,3\}^2`$. The two squares give cost two. No atom can meet both private diagonal cells $`(2,2),(3,3)`$, so two is optimal. At cost two each class has weight one and must saturate its private diagonal. Each of its two adjacent off-diagonal ones must also be saturated throughout that class, since the other class cannot reach them. The minor then forces both classes to saturate $`(1,1)`$. Exact aggregate equality at cost two is impossible.

## Checks of the three operations

**Local maps.** Write $`Y=LX`$ where $L$ is the product map. Assuming nonzero output, use the same stochastic kernel for both prices and all cuts,

```math
 T_{fe}=\frac{L_{fe}X_e}{Y_f}\quad (Y_f\gt0,\ e\in E).
```

Numerically $`v_C=R_C/X`$ becomes $`Tv_C=(LR_C)/Y`$. Across each cut the map factors into left and right multiplication, preserving rank at most one on atoms, and positivity preserves domination. For supports replace input atoms by full rectangle indicators, which only improves coverage. Each rectangle has a rectangular image on that cut under the local positive relations, contained in the output support. Its indicator dominates the $T$-average of input membership, even under many-to-one merges. Empty images give zero. Mixing produces feasible output ratios at least $`Tv_C`$. By concavity and monotonicity their geometric mean dominates $Tg(v)$, hence preserves the floor in (1). Equivalently, the source's lifted law is common to all cuts. In the support argument one can also use any one contributing input per output.

**Tagged sum.** In the flattened sum, two positive cells in distinct blocks have both crosses zero. Their minor prevents any atom from meeting both blocks. Conversely either block's atoms extend by zero. For nonzero blocks every mixed ratio on the sum is therefore of the form $`(\alpha_C v_C,(1-\alpha_C)u_C)`$, with zero atoms allocated arbitrarily. If a common floor $t$ is attained, then

```math
 tF(X)\le\prod_C\alpha_C^{w_C},\qquad
 tF(Y)\le\prod_C(1-\alpha_C)^{w_C}.
```

The right sides sum to at most one by weighted AM–GM. Equality in the resulting floor bound is attained using optimal block tuples and $`\alpha_C=F(X)/(F(X)+F(Y))`$ for every cut. This proves additivity for both versions. It also checks the source's entropy step, since at fixed block mass $p$ the cross-entropy is minimized at split $p$, including the endpoints.

**Paired product.** Tensor products of atoms are admissible on the paired cut, so independently mixing them gives the product of two feasible ratios. Thus $`t_{X\otimes Y}\ge t_Xt_Y`$ for both versions. At any joint law the expected log loss of this choice splits by the two marginals, agreeing with the source.

**Zero inputs and restrictions.** A zero input or zero output poses no log question. A zero block just pads by zeros, with inclusion and projection both local. A product with zero is zero, and the empty cover costs zero. Use the source's logarithmic inequalities on nonzero tensors or extend log price at zero by minus infinity. Tagging just one side can turn two unit scalars into one rank-one vector of price one. Signed maps also fail. The matrix $`\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)`$ has support price one and numerical cost at most $3/2$ by the all-ones atom and half of the bottom-right singleton of value two. Its signed inverse on the left gives an identity matrix of both prices two.

## Why correlated rectangles cannot lower the support product price

Fix a cut, a support and a law $P$. A minimizing ratio $r$ can be taken to be a mixture of allowed rectangle indicators. Put $`d_e=P(e)/r_e`$ on the positive mass of $P$ and zero elsewhere. For every feasible $v$, consider the expected natural log of $`r+t(v-r)`$ at $`0\le t\lt1`$. It is maximized at zero. All relevant coordinates are positive there, so the right derivative gives

```math
 \langle d,v\rangle\le 1=\langle d,r\rangle .
```

Conversely a nonnegative $d$ with $`d_er_e=P(e)`$ and this upper bound certifies optimality. For a competitor positive on the law, sum $`\ln(v_e/r_e)\le v_e/r_e-1`$ with weights $P(e)$ on its positive mass. The resulting log gain is at most $`\langle d,v\rangle-1\le0`$. A missing entry on positive mass has infinite loss. Changing log base preserves the optimum.

Take a second support with law $Q$, minimizer $s$ and test $b$. A rectangle on paired rows and paired columns projects to two rectangles. In each projection every row combines with every column since the two witnesses can be chosen on opposite sides of the original rectangle. Each projected cell is allowed because its joint witness is positive. The joint rectangle need only be **contained** in the product of the projections. Nonnegativity therefore bounds its $`d\otimes b`$ mass by the product of two masses at most one. This bound passes to all atoms by enlargement and to mixtures by linearity. Moreover

```math
 (d_e b_f)(r_e s_f)=P(e)Q(f).
```

The converse proves that the feasible product $`r\otimes s`$ is optimal at $`P\otimes Q`$. Its loss is the sum of the factor losses. Take one maximizing law per factor for the weighted objective and use their product for every cut. This proves the reverse inequality for $`F^0`$. The projection step controls rectangle indicators. For numerical inputs the normalized values on a projected rectangle need a separate argument.

**Source audit.** In Section 2C the average conditional divergence from a reference law equals mutual information plus the divergence of the output marginal from that reference. With reference fixed, restricting it to rectangles containing the observed cell and renormalizing minimizes the conditional divergence. Zero reference mass there costs infinity on any observed cell. Projection is deterministic, and independence gives $`I(E_1,E_2;J)=I(E_1;J)+I(E_2;J)+I(E_1;E_2\mid J)`$. Data processing gives the displayed inequality in the source. This check and the certificate argument agree.

## Verification and prior scope

[Exact tests](adverse.py) enumerate all five nonempty rectangles of the L, all 37 on its square and all 225 pairs of laws of denominator dividing four, including point masses. Twelve joint rectangles are proper subsets of the products of their projections. Every product test attains maximum one. A three-site merge with unequal entries checks the same posterior kernel on nine rectangles per cut. The supplied `controls.py` also ran successfully. Its other examples are outside this verdict. These are finite controls.

[Lean](Certificates.lean) verifies the directional derivative bound on the positive mass of the law (`testOfOptimal`), the converse log comparison allowing zero probabilities (`logCertificate`), and the product packing bound for arbitrary finite row and column sets (`productPacking`). With Lean 4.19.0 and trust level zero, each reports only `propext`, `Classical.choice` and `Quot.sound`. Compactness, separation, passage to mixtures, the rest of the tensor argument and the pinned text itself are checked by hand. Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check
python3 -B "$d/adverse.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Certificates.lean")
```

**Attribution.** The proof above is self-contained. These are comparisons, with no priority claim.

* [Csiszár, Körner, Lovász, Marton and Simonyi (1990), Lemma 15 and (9)](https://www.renyi.hu/~simonyi/csklms.pdf#page=12) give the containing-set channel. Their [Theorem 16(i), numbered 5.1(i) in this copy](https://lovasz.web.elte.hu/morepapers/ent.pdf#page=15) gives product-law additivity of convex corner entropy. The downward closure of the support rectangle hull on the product is exactly their tensorial product by projection in one direction and product rectangles in the other. The [earlier project comparison](https://github.com/amcnamara/research-complexity/blob/4529bbda0f9b89ce95cd552baaf13095d3828b3b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noise/entropy.md#prior-entropy-and-its-scope) concerns a different question family.
* [Boreland, Todorov and Winter, Corollary 6.8](https://arxiv.org/pdf/2103.14091#page=29) gives the maximum entropy formula for a standard convex corner. The downward closure in (1) is such a corner, with largest constant vector $`t_X\mathbf1`$. [Fawzi and Parrilo, Lemma 1, (9)](https://arxiv.org/pdf/1404.3240#page=6) instead use exact membership in a scaled hull. The two-square example separates that gauge from the one-cut price.
* [Chee, Le and Ta, v3, Lemma 4.6](https://arxiv.org/pdf/2308.07187v3#page=15) gives the single-matrix support laws. [Vrana, Theorem 1.1](https://arxiv.org/pdf/1903.01857#page=3) gives the analogous graph laws. On a cut, connect distinct entries when they share an allowed rectangle. A clique fits inside a rectangle by taking all its rows and columns. Different cuts can yield different graphs on the same entries.

I checked the program and historical indexes, semantic and academic searches on rectangle covers, graph entropy and convex corners, linked references and citations, and primary text. The historical index reported that it was out of date. The academic snapshots have partial coverage through 10 November 2026 for S2AG CS, July 2026 for Crossref links and 29 December 2026 for arXiv metadata. I used the linked editions without reconciling all journal revisions or later citations.

**Decision for `slack`.** Retain these price laws. The review gives no lower bound uniform over affordable redesigns. The next test is to bound $`t_X`$ from above for a table constructed from each such redesign and to charge its construction to the original shared representation. A new claim would need its own review.
