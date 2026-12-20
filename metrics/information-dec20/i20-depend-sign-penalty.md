# Quadratic penalties on unrelated real measurements

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Mixture powers](i20-depend-sign-amplitude.md) at `0594d83bf`, [product phases](i20-depend-sign-real.md) at `043bd4ce6`, [shared directions](i20-depend-sign-slices.md#fixed-dimensional-shared-measurements-force-exponential-count) at `d06154191` and [bounded diagonal argument](i20-depend-sign-fields.md) at `d0cb848c2`. Author derivation with partial checks. Independent review and literature priority open. No class obligation changes.

## A visible pairwise result

Take the [vanishing sign disagreement assumptions](i20-depend-sign.md#sign-without-the-whole-conditional-row) for a positive target $P$ on $r$ disjoint binary triples. The full triple conditionals have floor $`s\gt 0`$ and absolute alternating log contrast at least $`d\gt 0`$. In addition use the [deleted contrast condition](i20-depend-sign-real.md#result). In that test one keeps a uniform set of $m$ triples free and tests a uniform free triple. With probability tending to one, the signed full log contrast against the pinned product of bit marginals remains above a fixed positive threshold after deleting any complementary pair of letters. This is required uniformly for $`\alpha r\le m\le pr/3`$ for each fixed $`\alpha\gt 0`$, with $`p\gt 0`$ the free probability in the disagreement test.

Consider a proposal with $K$ components, arbitrary mixing weights and no hidden variables besides the label. Each component has log weight on its own nonempty real affine solution set $E$ of visible words given by

```math
F(x)=b(x)-\sum_{j=1}^k Y_j(x)^2,
```

and zero mass outside. The functions $`b,Y_j`$ are real affine, unrelated across components. Allow up to $k$ measurements per label, padding with zeros. These are ordinary visible pairwise laws when the sets impose no constraints, and limits otherwise. Suppose, for fixed $`C\ge1`$,

```math
\max_{x\in E} b(x)-\max_{x\in E} F(x)\le r^C \qquad (1)
```

in each component. No bound on the entries of the measurement matrices or the unary coefficients is imposed. At overlap $`1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$,

```math
\sqrt K\,(k+1)\log(2r)=\Omega(r). \qquad (2)
```

In particular for one penalty per component we obtain $`\Omega(r^2/\log^2 r)`$ labels. This is a different trade from the earlier common-direction argument. The latter does not require (1) or the deleted contrast test, but combining all directions there can pay for $`Kk`$ directions.

For example take $`b=0`$ and $`Y_1=M(\sum_i u_i x_i-h)`$ with any real coefficients and any attained level $h$. Condition (1) holds for arbitrarily large $M$, with no repetition of the coefficients required. A negative Gram completion then has own diagonal entries $`-M^2 u_i^2`$. This illustrates why a bound on that particular completion cannot be inserted automatically. Conversely, even a constant measurement of huge modulus can violate (1) as written. Such a constant is removable. Only existence of a suitable representation is required.

## A transfer for finite partitions

Here is the intermediate statement. In each component allow at most $L$ disjoint cells, each an affine solution set intersected with at most $h$ affine inequalities on Boolean words. Strict and weak tests are both allowed. Give each cell arbitrary total mass uniformly distributed inside it. Put

```math
D_r=1+\log(2L)+h\log(2r).
```

Under the same target and overlap hypotheses these proposals satisfy

```math
\sqrt K\,D_r=\Omega(r).\qquad (3)
```

This intermediate statement is about probability tables. No representation of every cell by a pairwise potential is assumed. The proof needs two checks beyond the [real affine phase proof](i20-depend-sign-amplitude.md#real-equations).

### Phase cost of each cell

A single threshold on at most $`3r`$ bits has an exact expansion in phases $`\exp(i\theta\cdot x)`$ of coefficient modulus sum $`O(r\log(2r))`$. For detail first represent its two sides by a signed integer affine form of size $`\exp(O(r\log(2r)))`$. The classical bound of Muroga, Toda and Takasu, 1961, is recalled in [Weights of exact threshold functions, introduction](https://www.mathnet.ru/links/d4b895f49b5f147db6300b5d1cbe1946/im9113_eng.pdf#page=2). We include the weaker estimate needed here.

Use a form strictly separating both sides, moving the constant to resolve ties on the finite cube, then multiply so the margins are at least one. The feasible coefficient vectors satisfy one inequality per word, with normals the appropriately signed vectors $`(1,x)`$. These span the coefficient space. Starting at a feasible point where the active normals do not yet span the space, take a direction orthogonal to them and choose its sign to decrease a slack whose normal is not orthogonal. Move to the first new equality. The dimension of the active span increases. Once there are enough independent equalities, Cramer's rule and the determinant expansion give integer weights after multiplying by the absolute denominator, all of modulus at most $`(3r+1)!`$.

Choose a cyclic group of length $N$ larger than twice the absolute range bound of this integer affine form, with $`\log N=O(r\log(2r))`$. The accepted values are detected by a cyclic interval. Its normalized Fourier coefficients have modulus at most one at zero and at most $`1/(2\min(l,N-l))`$ at $`1\le l\lt N`$ by the geometric series and the chord bound on sine. Their sum of moduli is $`O(\log(2N))`$. Composition with the integer form yields the required phases. Affine equalities together cost at most one by [the earlier expansion](i20-depend-sign-amplitude.md#expansion-cost), so multiplication gives cell cost $`\exp(O(h\log(2r)))`$.

### Separating the columns

The pinned product argument requires that a cell $`E'`$ of probability $`\exp(-o(m))`$ or greater under a product $U$ of $m$ triple laws with floor $s$ must still have probability at least $`\exp(-o(m))`$ under the product $V$ of their individual bit marginals. Assume $`D_r=o(m)`$.

First separate one column from the other two. Write $A$ for the first string and $B$ for the others. All equalities can be tested by equality of two vector-valued functions, one on each side. Each inequality compares a real number on side $A$ with one on side $B$. Rank their joint finite list of attained values in increasing order, with ties handled by equality or ordering according to the test. The ranks have $`O(m+1)`$ binary digits. The comparison is the union of the following tests. One is equality of ranks if permitted. For each candidate first different digit, require equality of the preceding prefixes and require the two digits in the accepted order. The latter two restrictions are local to the sides and can be encoded by distinct failure symbols on opposite sides.

Thus the whole cell is a union of at most $`(C_0(m+1))^h`$ events of equality between two functions by concatenating the tests, including the original affine equalities. The logarithm of this number is $`o(m)`$. One of those events therefore has probability at least $`\exp(-o(m))`$ under $U$. By the [product comparison for a common value](i20-depend-sign-real.md#an-affine-section-cannot-hide-extensive-within-triple-correlation), the event has probability at most the independent-sides probability to a fixed positive power depending on $s$. Hence the cell has probability at least $`\exp(-o(m))`$ after separating the first column. Apply the same argument afresh to the original cell to separate the second column from the other two. The intermediate triple law has a fixed positive floor, giving the assertion for $V$. All estimates are uniform and fixing whole triples does not add tests.

### Combining the estimates

Suppose $`\sqrt K D_r=o(r)`$. Choose the lower endpoint in the [harmonic section proof](i20-depend-sign-amplitude.md#real-equations) so $m$ dominates $`\sqrt K D_r+\log(2r)`$, using a diverging ratio, while the lower endpoint stays $`o(r)`$. The number of cells has logarithm at most $`\log(KL)=o(m)`$. On the selected section we have fixed positive overlap, vanishing target sign and deletion errors, and mean divergence of the pinned uniform cells to $U$ equal to $`o(m)`$. This last claim uses the total proposal divergence to $U$ and the additional label and cell entropy of at most $`\log(KL)`$.

On each retained cell with divergence $`o(m)`$ the $U$ mass is at least $`\exp(-o(m))`$ by conditioning. The column argument supplies the corresponding $V$ mass. The rest of the [cardinality estimate](i20-depend-sign-real.md#an-affine-section-cannot-hide-extensive-within-triple-correlation) applies without change. In detail the sum of marginal divergences to the factors of $U$ is $`o(m)`$, so the expected log weight under each product differs from its own product expectation by $`o(m)`$, using the floors. This gives $`\log|E'|=H(U)+o(m)`$. The exponential concentration of $`-\log V`$ under $V$ and the lower mass estimate give $`\log|E'|\ge H(V)-o(m)`$. As $`H(U)\le H(V)`$, the cell has divergence $`o(m)`$ to $V$.

After dropping exceptional cells of vanishing total weight, apply the [ranked amplitude approximation](i20-depend-sign-amplitude.md#a-scalar-estimate-for-the-power-of-a-sum) with $K$ terms, retaining the original grouping. On a contributing cell each scaled argument is an average of sums of at most $L$ cell indicators with coefficients of modulus at most one. Thus each argument costs $`\exp(O(D_r))`$ by the first check. At fixed frequency and accuracy the polynomial factors cost $`\exp(O(\sqrt K D_r))=\exp(o(m))`$. Multiplying by the contributing cell indicator, summing the cells, and using the common window for the product of bit marginals all keep the cost $`\exp(o(m))`$. Consequently the same bounded average of local operators on the unit products $`V^{1/2+iy}\exp(i\theta\cdot x)`$ vanishes in norm on the approximated vector, up to the prescribed accuracy. The deleted contrast gives the opposite conclusion by the same signed height test on the total proposal, proving (3).

## Discretizing the actual penalty

Assume the left side of (2) is $`o(r)`$ along a subsequence, so $`k\le r`$ eventually. Set $`B=r^C+r^2`$, $`b_*=\max_E b`$ and $`F_*=\max_E F`$. Discard words of $E$ where $`b\lt b_*-B`$ or $`|Y_j|\gt B`$ for some $j$. In the first case $`F\le b\lt F_*-r^2`$ by (1). In the second case $`F\lt b_*-B^2\le F_*-r^2`$. The discarded mass per normalized component is at most $`8^r e^{-r^2}`$, uniformly in the directions. No cutoff on the individual summands of an affine form has been used.

On the remaining words partition each of $`b-b_*,Y_1,\ldots,Y_k`$ into intervals of length at most

```math
\delta=1/(r(1+2Bk)),
```

using disjoint endpoints and the indicated ranges. Every cell uses at most $`2(k+1)`$ inequalities in addition to the equalities. Its log-weight variation is at most $`\delta+2Bk\delta=1/r`$ by factoring each difference of squares. Replacing weights on each cell by their mean thus changes probabilities by factors between $`e^{-1/r}`$ and $`e^{1/r}`$ before renormalization. The resulting proposal has vanishing TV distance from the original, even when the weights across labels are unrelated. The number of cells in any component is at most $`(2+2B/\delta)^{k+1}`$. Hence $`D_r=O_C((k+1)\log(2r))`$ and (3) contradicts the assumed subsequence. This proves (2).

## Checks and scope

[Lean](i20-depend-sign-penalty.lean) verifies the far penalty inequality and cell variation at trust zero under Lean 4.19.0 with standard axioms. [Finite tests](i20-depend-sign-penalty.py) use four systems on 192 words each with a hard equality and coefficients through $`10^{80}`$, 21,844 ordered rank pairs including ties and 6,325 numerical Fourier evaluations. The two largest systems each retain 16 words in two occupied cells. The comparison decomposition and the application of the earlier signed test remain handwritten.

The penalty result covers continuous weights on the visible words, including concentrated laws without a component floor. The target condition on deleted contrasts and the restriction on the loss in (1) remain. This is not a resolution of the general sign question.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-penalty.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-penalty.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
