# Repairing generic available slacks costs a full set of correlated slots

**INTERSECT · mf-relations · author candidate, 30 December 2026.** [Experiment](../../../../SPRINT.md) · [Faces obligation](../../../../../../OBLIGATIONS.md) · [Parent rank test](../mf-intersect/shared.md) at `4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a`. Starting main `a43f110fe3779b652994747a04c86a705a589c6f`.

## Result and quantifiers

The [parent](../mf-intersect/rank.md) preserves all minimum values and tests every subset rank at width $`O(p m^{3/2})`$ when $`p=m`$. Its doubled boxes can even pass the [shared space tests with numerical ranks](../mf-intersect/shared.md). Here we test actual coefficients of dependencies. At the same width the following **repair obstruction** holds for that family, and for arbitrary fixed patterns of zeros.

Let $`p=m`$, $`d=m^2`$, $`n_0=4^m`$, and fix $`C\ge1`$. Index a table by $`b\le Cpm^{3/2}`$ slots and the $`pn_0`$ one-selector atoms $`(j,x,y)`$. Fix any zero pattern. At every other entry independently draw from any two distinct positive values by a fair coin. Values may be different at every location, and must be specified before drawing. Leave unused rows zero. A designated set of $`o(pm^{3/2})`$ whole rows may instead be arbitrary, even chosen after the draw by overwriting sampled or zero rows.

With probability $`1-2^{-\Omega_C(m4^m)}`$, every table of the same size obeying the relation test below differs from this baseline in at least

```math
 \Omega_C(pm4^m)\ \text{individual entries in}\  \Omega_C(pm^{3/2})\ \text{different rows}.                           \qquad (1)
```

The two counts apply together and outside the arbitrary rows. The comparison allows arbitrary real nonnegative replacements, including changes of support. Additional slots can use the padded rows. One may match the rows after the fact by permuting the final table. This gives a distance from the sampled section, **not** a lower bound on the cost of constructing an unrelated section from scratch. Nor are scalar entries billed as lift inequalities. Only the row count gives a number of touched inequalities. The conclusion concerns any relation-preserving table, even if (R) is not required separately.

## The relation test

Use the full coordinate list, penalties and value-preserving outer model in [the parent](../mf-intersect/rank.md). In particular a polytope contains every projected atom and has the correct minimum at every prescribed price. An arbitrary real lift has free equations, affine output and potentially unbounded fibers. Choose one preimage per atom before testing. At each test take the slots zero at all chosen winning preimages. Write $Z$ for the resulting slack matrix on **all** binary atoms, and $A$ for the matrix of the prescribed mixed readings on those same atoms. Require

```math
             Zc=0\quad\Longrightarrow\quad Ac=0
             \qquad\text{for every real column of coefficients }c .    \qquad (2)
```

Equivalently there is a single matrix $V$ for that test with $`A=VZ`$. Indeed sending $`Zc`$ to $`Ac`$ is well defined and linear on the image and extends to the whole space. The converse follows by multiplication. The equivalence holds on selected columns as well. In particular on every one-selector label the required output is

```math
  A_j(x,y)=(x-q_j)y^\top\quad\text{or}\quad x(y-q_j)^\top,             \qquad (3)
```

according to the prescribed bank. A failure using only these columns extends by zero coefficients to the whole table. The proof below even allows separate choices of $V$ on separate labels within a test. We use the same preimages in calculating all tests and all available supports.

Face equality implies (2) by both signs of the perturbation in [Sampling, equation (2)](../mf-intersect/sampling.md). There a positively used multiplier must vanish against every point of the lifted face by complementary slackness. The current test of the section does not require each available slot to vanish on that whole face. For instance, use the parent's [value-only body](../mf-intersect/rank.md) with independent mixed box. Add free boxes whose lower slacks at the chosen atoms are the four joint bit-state indicators per pair and label (zero elsewhere). A term of (3) is read by the signed indicator of a specified bit mismatch and a one on the opposite bit. Such a slot is available. On the other atoms one can use $`O(N)`$ free boxes for the constant and all original coordinates restricted to atoms with other than one selector, where $N$ is the displayed dimension. These vanish at all one-selector atoms and read the missing columns of $A$ on every test. Use boxes $`[0,3]`$ with these assigned values. This verifies (2) for all columns at $`O(N+pm^2)`$ cost. The mixed box still permits an incorrect optimizer.

## First falsification of independent entries

The generic obstruction can first be seen by a minor. At one label suppose arbitrary auxiliary rows have independent parameters at positive entries and an arbitrary prescribed support. Assume all other available rows there are affine in the bits, as in the parent's unmodified base. Let $r$ be the maximum possible auxiliary rank and suppose $`r\lt 4^{m-1}`$. Pick a nonzero minor of size $r$. Outside its columns, the $`1+2m+d`$ functions consisting of one, singles and mixed products remain independent. Every nonzero multilinear polynomial of degree at most two is nonzero on at least a quarter of the cube. For example, fixing all coordinates except those of one maximum-degree monomial leaves that coefficient unchanged, hence at least one nonzero completion for each fixing.

Complete the minor with independent evaluations of these functions outside the chosen columns. The enlarged determinant is a nonzero polynomial, since one may specialize the auxiliary entries outside the first columns to zero to make it block triangular. Generic positive entries therefore give the full rank increase. The available rows fail to read **any** nonzero combination of the mixed entries modulo affine functions. This holds simultaneously over the finitely many labels and tests, and is compatible with the parent's finite matching-minor requirements. Equation (1) strengthens this argument to allow adaptive edits.

## A deterministic rank cost per word

Fix one test and one label, suppressing the label index. For each available row $i$ in the final table let $`\alpha_i,\beta_i`$ be the two projection densities of its support on the label, with $`h_i=(\alpha_i+\beta_i)/2`$. Assume

```math
                  \sum_i h_i\le C m^{3/2}.                              \qquad (4)
```

At $`m\ge128`$ put all rows with $`h_i\gt16C/\sqrt m`$ into a common space $H$ spanned by their vectors from the decoder $V$. Its dimension $f$ is at most $`d/16`$. Call the other available rows light. The light support rectangles together have volume, counting slot-word incidences with multiplicity,

```math
              \sum_{i\ \mathrm{light}}\alpha_i\beta_i n_0
                \le 16C^2 m n_0.                                       \qquad (5)
```

For each word $w=(x,y)$, let $`r_w`$ be the rank modulo $H$ of the vectors on its positive light slots. Then

```math
            \sum_w r_w\ge \gamma m n_0,\qquad
            \gamma=1/(1024 C^2).                                       \qquad (6)
```

To prove it choose, for each word, any subset of those slots giving a basis modulo $H$. Write $`c_i`$ for the fraction of words selecting $i$, so $`\sum_i c_i=\mathbb E r_w`$ and $`\sum_i\sqrt{c_i}\le\sum_i h_i`$ by projection. Omit zero frequencies. The reading lies in $H$ plus the span of that basis. In [the parent's sampling proof](../mf-intersect/sampling.md) use

```math
 \lambda=2^{1/(2m)}-1,\qquad t=1/(8C),\qquad
 u_i=t\sqrt{\lambda/c_i},\qquad \pi_i=e^{-u_i}.
```

For clarity, independently sampling slots at rates $`\pi_i`$ captures the entire chosen basis with probability at least $`\exp(-\sum_i c_i u_i)`$ by Jensen. Given a sample of size $s$, success puts (3) in a fixed space of dimension at most $`f+s`$. Subtracting a fixed bit gives either the bit or its negated complement. Thus (3) is a uniform binary outer product up to fixed sign changes. A space of dimension $l$ contains such a product with probability at most $`2^{1-m/2+l/(2m)}`$. Indeed left vectors whose right slices have dimension above $`\sqrt l`$ span at most $`\sqrt l`$ dimensions by directness for independent left vectors. Pivot coordinates bound the exceptional fraction and the right fraction off that set each by $`2^{-m+\sqrt l}`$. Apply $`2\sqrt l\le m+l/m`$. Averaging over samples gives the upper bound $`2^{1-m/2+f/(2m)}\prod_i(1+\lambda\pi_i)`$. Hence

```math
 \begin{aligned}
 m/4 &\le (\ln2)(m/2-1-f/(2m))\\[0pt]
     &\le t\sqrt\lambda\sum_i\sqrt{c_i}+
                \sum_i\lambda e^{-u_i}\\[0pt]
     &\le m/8+128 C^2\mathbb E r_w .
 \end{aligned}
```

Here $`\lambda\le1/(2m)`$ by convexity, $`\ln 2\ge2/3`$, and $`e^u\ge u^2/2`$ for $`u\gt0`$. This proves (6).

## Why choosing the decoder after seeing the entries does not help

Keep just this label. Set $`B=16 C^2`$. Consider any possible test choice there, any light rectangles of total volume at most $`Bmn_0`$, any real vectors for their slots and any space $H$ of dimension at most $`d/16`$. Permit $`s\le\delta mn_0`$ arbitrary exceptions **inside** those rectangles. The constant $`\delta=\delta(C)\gt0`$ will be fixed below. A location outside the light rectangles contributes nothing to the light part of this label. We need not count any changes outside them.

Fix for now the rectangles and a set of exceptions. At word $w$ write $`F_w`$ for the sum of $H$ and the span of all exceptional slot vectors there. Write $`G_w`$ for the nonexceptional slots in the rectangles with a sampled pair of values there (omit prescribed zeros). Write $`q_w`$ for the rank of their vectors modulo $`F_w`$. If these choices explain a table obeying (2), we necessarily have

```math
 A_j(w)-\sum_{i\in G_w} z^0_i(w)v_i \in F_w,\qquad
 \sum_w q_w\ge(\gamma-\delta)mn_0,                                     \qquad (7)
```

where $`z^0`$ denotes the sampled table. The first condition even allows the exceptional coefficients to be freely chosen at every word. For the second, the lost rank in (6) is at most the number of exceptions, since adding each vector to the space being quotiented out costs at most one. This works for entries turned off as well as entries turned on.

For **fixed** vectors and space, pick $`q_w`$ independent columns modulo $`F_w`$ and reveal the other draws at that word. The coefficients of the chosen columns are uniquely determined if a solution exists. Hence (7) costs probability at most $`2^{-(\gamma-\delta)mn_0}`$ by independent draws. To make this uniform, enumerate the possible truth values of the tests in (7) as follows.

* Use $`d(b+d)`$ real parameters for all vectors, including a padded generating list of $H$. For each word and each possible outcome there (at most $`2^b`$), record all square minors needed for the ranks of the generators of $`F_w`$, of those generators with the vectors of $`G_w`$, and of the generators with the residual column in (7). Each minor has degree at most $d$. There are at most $`n_0\,2^{O(b+d)}`$ such polynomials. Their zero patterns determine the ranks and all events in (7) **before** drawing any entries.
* For $M$ polynomials of degree at most $d$ in $a$ real variables there are at most $`\binom{a+dM}{a}`$ zero patterns. This is [Rónyai, Babai and Ganapathy, Theorem 1.1](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=1). Take one point per pattern, order by increasing size of the nonzero support, and form the products of polynomials in each such support. Their evaluation matrix is triangular with nonzero diagonal. The dimension of degree at most $`dM`$ bounds their number.
* Thus a single fixed representative for each of $`2^{\mathrm{poly}_C(m)}`$ patterns suffices. The earlier probability bound applies to each representative. In particular a postselected real decoder is covered with no bit bound.

There are at most $`2^{2b\,2^m}`$ rectangle lists by writing both projections of each slot. Empty rectangles allow any choice of available light rows. There are $`2^{m+1}`$ possible label tests. These factors and the pattern cost together are $`2^{o(mn_0)}`$. Inside the rectangles the number of choices of exceptions is at most $`2^{\delta mn_0\log_2(eB/\delta)}`$ for $`0\lt\delta\lt B/2`$, by bounding the binomial sum with weight $`\delta/B`$. Fix $`\delta\lt\gamma/4`$ so small that $`\delta\log_2(eB/\delta)\lt\gamma/4`$. The union bound gives failure probability at most $`2^{-\Omega_C(mn_0)}`$ simultaneously over all labels. Consequently at every label satisfying (4), more than $`\delta mn_0`$ entries **within** the light rectangles must differ from the draw.

## From local changes to the price of a repair

For the final, possibly redesigned section draw a fresh uniform test. For each row let $`s_i=\sum_j h_{ij}`$ where the projection densities are taken on every label before requiring availability. The probability the slot survives is $`\prod_j(1-h_{ij})\le e^{-s_i}`$. Thus the expected total of $`h_{ij}`$ over available slots and labels is at most $`b/e`$. For any set of $k$ rows the analogous bound is $`k/e`$. Both hold with the table and set fixed before this fresh test.

In expectation at least $`(1-1/e)p`$ labels satisfy (4). For **every** such label there are more than $`\delta mn_0`$ differing entries within the light rectangles. Because every location belongs to a single label, averaging gives at least $`(1-1/e)\delta pmn_0`$ changes from the original draw. Moreover if $k$ slots contain all changes, their light rectangles at all labels together have expected volume at most $`16 C n_0 k/(e\sqrt m)`$, by the light threshold and the same survival estimate. This forces $`k\ge (e-1)\delta pm^{3/2}/(16C)`$. Arbitrarily overwriting $`o(pm^{3/2})`$ designated rows in advance can cover only $`o(pmn_0)`$ of the expected required changes in the light rectangles. Subtract those rows before both counts. This proves (1).

## Application and limitation

In [the parent's doubled construction](../mf-intersect/shared.md) use its chosen support pattern and independent two-point values on the auxiliary **lower** slacks at one-selector words. The two choices per entry can be taken rational in $`(1,2)`$ with every matching minor nonzero for **every** sequence of draws. Use distinct indeterminates for the two options per location. For each draw and each matched minor the determinant has a unique matching monomial, so the product of all these finitely many nonzero polynomials is nonzero. Choose a rational point of the open parameter box off its zero set. Include the other atoms in this choice as well. This is existence, with no polynomial bit claim. Thus the parent's rank and shared-space checks still pass for all draws.

Keep the same outer body and section. The nonauxiliary base costs $`O(m^2)`$, covered by the arbitrary-row allowance. Each upper box slack is strictly positive on every atom and is never available. For comparing a redesign, treat these upper slots as absent in the original table, or charge them as new rows if activated by the redesign. One may also compare directly with **both** box slacks by the following convention. In the final test use only available rows. If an upper row is light, it must have been made zero outside its small rectangle, costing at least $`(1-256C^2/m)n_0`$ changes on that label. Its rectangle contains at most $`256C^2 n_0/m`$ entries. Count all entries inside as exceptions against the padded zeros. Their total can be paid by the actual changes outside for sufficiently large $m$, within the same upper row. In either accounting the unmodified generic example fails (2). A small number of arbitrarily chosen repairs, even after observing all draws, cannot fix it at this width.

The obstruction uses actual equalities of coefficients. It does not exclude a specially coordinated, low-dimensional choice of numerical entries with the same supports. In particular, it does not separate the minimum cost of (2) from the parent's order or raise an unrestricted cancellation bound.
