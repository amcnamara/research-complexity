# Limits on sharing an implicit transition

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidates · [update assumptions](transfer.md) · [exact checks](readouts.py)

The [earlier support count](../cc-design/library.md) leaves open rules with many implicit states. Here the number of supported states and the number of atoms of an underlying law are both unrestricted. We charge the representation of the **simultaneous answers** of the rule on the positive fixed-singleton family. The bounds concern different representations. They cannot be multiplied together.

Use the [proper image](../../reports/2027-01-02-proper.md) of the original $r$-mask grid on $k=3r$ data labels, with $`R=2(3r+2)`$ physical slots. No position expansion is needed. Let $`\varepsilon=E/A`$ in that report at `608eaafd4d17b252226883710401d01e0c3711fc`. An old pure input has the unit edge indicator of an set of size $r$ $B$ and new normalized pairs $`z^0+d_B`$. All these images are positive, with identical singletons and a common strict radius. They are genuine, and have the stated full-support proper extensions. The evidence below uses the exact first update of [the transfer](transfer.md), including a symmetric tensor and safe children. It uses further transitions only where expressly required.

## Forced coefficients

For a specified sequence $J$ of distinct data options reveal their plus endpoints in that order. At every positive step reinsert the entire prefix for purposes of evaluating loss. Let $`H_J`$ be the product of the remaining singleton probabilities of the successive requested endpoints just before disclosure. These are inclusion probabilities, with no division by the remaining size. Let $`M_J`$ be the reinserted transversal loss at the word selecting all minus endpoints. Use the pooled transition described in the transfer if needed. Put $`C_J=H_J M_J`$, with answer zero on a dead path. If a rule stops before the specified depth on a live path there is no depth claim for that rule.

On the pure images, for $`|J|\le r`$,

```math
 C_J=\varepsilon\,\mathbf1\{J\subseteq B\}.                             \qquad (1)
```

Indeed each active data option can be put in its own group, distributing unused options among the groups in any way. The root mass is $`\varepsilon`$. At the root each active option has full mean relative to that mass and every other option has zero mean. Both facts pass to positive descendants, since the mean and its deficit from the mass are nonnegative and average exactly. For an active next option use (3) in the transfer, with one control untouched. Its physical reveal has positive weight whenever the previous mass is positive and the weighted new mass is the previous one. For the first inactive option, assign it to the group of an as yet unrevealed active option. Such a group exists before step $r$. Its new weighted mass is zero. A zero mass remains zero by averaging. This proves (1) for any order. It uses only the chosen rule at the observed array, regardless of which partition was used in the proof.

Already at the **first** update, for distinct data $i,j,k'$,

```math
 t_{i^+j^+{k'}^+}=\varepsilon\,\mathbf1\{\{i,j,k'\}\subseteq B\}.         \qquad (2)
```

Place the three options in distinct groups. Equations (2)–(4) of the transfer and the full or zero means give the formula. This does not require three successive updates. At the center all these entries vanish, since every transversal is tight and a hit containing the three plus endpoints forces the corresponding child pair to vanish.

## Common features, even with arbitrary preprocessing

Suppose a rule through depth $t$ supplies (1) for all sets of size $t$, using one fixed order per set. Allow arbitrary preprocessing of all bits into $m$ real features and a choice among $L$ joint branches per input. The features can themselves depend on that choice. Each branch has a separate polynomial per query, of degree at most $D$ in the features. Require only that the polynomial be zero exactly when $`C_J`$ is zero. This includes rational readouts defined on the selected domain, arbitrary nonzero rescalings and the exact linear case. The branch choice must apply jointly to all queries. Then

```math
 L\binom{m+D}{D}\ \ge\ \binom{2r+t}{t}.                               \qquad (3)
```

Fix a common core of $r-t$ labels. Range over all $B$ obtained by adjoining $t$ of the remaining $2r+t$ labels. Use the latter sets of size $t$ as queries. On the inputs taking any one branch, restrict queries to the matching sets. By (1) the evaluation matrix is diagonal with nonzero diagonal. Its rank cannot exceed the number of monomials. Sum over branches. The argument also works with a smaller domain if it includes that entire diagonal test.

For exact polynomial outputs one has the stronger right side $`\binom{3r}t`$. The inclusion matrix with all $B$ as rows and $J$ as columns has full column rank by [Gottlieb, 1966, Corollary 2](https://www.math.purdue.edu/~gottlieb/Bibliography/Incidence.pdf#page=6). Here is the short real-field proof. If the sums of coefficients $`a_J`$ within every $B$ are zero, compare sets differing by swapping labels $i,j$. On the remaining $k-2$ labels all sums of $`a_{I\cup\{i\}}-a_{I\cup\{j\}}`$ over sets of size $`t-1`$ of any set of size $`r-1`$ vanish. Induct from $t=0$, using $`k\ge r+t`$. All differences vanish. Swaps connect the sets of size $t$, so all coefficients are equal and hence zero. The full rank is at most the sum of the ranks on the branches.

At $`t=\lfloor r/2\rfloor`$, even (3) excludes quasipolynomially many features and joint branches with polylogarithmic readout degree. In particular a vector updated by input-independent linear maps indexed by position, previous labels and next label, then read linearly, has to pay exponential dimension or branch count if it supplies these homogeneous answers. Composition keeps the readouts linear even if there are exponentially many possible states. An input-dependent matrix multiplication at each step can raise the degree. A separate branch choice per query can raise the joint count. A history evaluator giving no zero test on dead paths, and a terminal accepting these inputs before that depth, are also outside (3).

## First-step consequences

**Affine pieces.** For each pure input use the encoding $`(Az^0+\Delta,0)`$. Every bit of every field depends on at most two indicators $`\mathbf1\{i\in B\}`$. This follows directly for data pairs. The data means depend on one indicator, the total is constant and the filler corrections use the corresponding row sums or the fixed overall sum. Thus an affine function of the raw bits, fields or normalized pairs restricts to a polynomial of degree at most two on these masks.

If the joint vector in (2) is affine on any subcollection, **all** cubic squarefree monomials reduce there to degree two. So does each higher monomial by replacing a cubic factor and reducing powers. The degree-two functions therefore span all point indicators on that subcollection. Its size is at most $`1+k+\binom k2`$, even if membership in it is decided arbitrarily. Any menu of affine pieces supplying the whole first tensor requires at least

```math
 \frac{\binom{k}{r}}{1+k+\binom k2}
```

pieces. This is a count of joint affine pieces. A circuit can generate many such pieces.

**A single numeric formula.** Fix just one entry of (2), indexed by a triple $I$. Suppose a rational formula in the **numeric unsigned fields** supplies it on every genuine positive image, with a nonzero denominator there. It may use arbitrary real coefficients. Its numerator has degree at least

```math
 B_0=\binom{k-3}{r-3}.                                                 \qquad (4)
```

Take $`r\ge6`$. Pull the numerator back to the old edge variables $Y$ by the affine encoding $`(Az^0+\Delta(Y),0)`$. It is nonzero as a polynomial by (2) on a mask containing $I$. For any $`S\supseteq I`$ of size $r$, the old cut form is

```math
 L_S(Y)=\sum_{i\lt j}Y_{ij}/\binom r2
          -\sum_{i\in S}\sum_{j\ne i}Y_{ij}/(r-1)+Y(E(S)).
```

By the [tight-span argument](../cc-design/rows.md#tight-cuts-span-hyperplanes) at `1a09b51e203c6ab2dd6a100083a513243bec9937`, one- and two-hit masks span its kernel and the forms for distinct $S$ are nonproportional. Choose a basis of such masks in each kernel. Sum them with arbitrary independent integer coefficients from one through $`B_0`$. Each entry is at most $`\binom k2 B_0`$, well within the old field width, and the pinned embedding fits. All these genuine images have a tight transversal selecting $S$ and neither control. In the branch hitting one plus endpoint of $I$, the other two give a nonnegative pair summand in the zero hit loss. Thus the scalar and its numerator are zero.

If the degree were below $`B_0`$, successive univariate interpolation on the basis boxes would make the pullback vanish identically on every such hyperplane. All $`B_0`$ distinct linear factors would divide the nonzero pullback, a contradiction. This strengthens the earlier row argument in the single-formula case on this slice. It does not cover an independent zero branch, bit operations or high-degree expressions computed with reuse.

## Eight directions at the center

For any designated triple in (2), take its three labels and three fresh alternatives, in three pairs. Fix another $r-3$ labels. A mask contains the fixed labels and one choice in each pair. Average separately over the four even and the four odd choice words, counting alternatives. The averages of all old pairs, hence the two average directions $`d_B`$, agree because each coordinate or pair of coordinates has the same distribution. The designated output has average $`\varepsilon/4`$ on one side and zero on the other.

* **Grid.** Any one affine approximation in numeric pairs has maximum error at least $`\varepsilon/8`$ on these eight images. Also a tensor selector cannot have all coordinates convex, or all concave, even just imposing Jensen's inequalities on the two averages. For actual grid averages use old masks with weight four so their averages are integral. The tensor sum over unordered triples is always $`\binom R3`$ by the marginal equations. All Jensen gaps would have the same sign and sum to zero. Coordinatewise equality on both averages contradicts the trade. These are assertions about one selection per observed array.
* **Smooth interpolation of grid answers.** The norm $`\|d_B\|_\infty`$ is $`\varepsilon`$. The data entries attain it and the filler magnitudes are bounded by it using the report's row sums and $`f=3m-1`$ with $m=3r+2$. A first-order approximation from the center with remainder at most $`L\|d_B\|_\infty^2`$ therefore requires $`L\ge1/(8\varepsilon)`$. This grows exponentially in the old field width by the chosen dilation. A large constant is allowed in the unrestricted price.
* **Continuum only.** If the rule is required along all genuine segments $`z^0+\lambda d_B`$ for $`0\le\lambda\le1`$, the same proof forces the scalar in (2) multiplied by $`\lambda`$. Even relative differentiability at the center fails. A single linear derivative would agree with these eight slopes, contradicting equality of average directions. This does not assume continuity of the underlying laws or of other output coordinates. Requiring a selector only at finitely many grid points imposes no such differentiability requirement.

[Exact checks](readouts.py) use integer elimination on small incidence and tight-span matrices, the eight-word trades, and all 32,104 tested prefix sets across the three sizes $3,4,6$ in a concrete proper-image law with reduced dilation. They evaluate its nonfiller patterns, leaving uniform filler completion implicit since it affects none of those readings. The calculations test the examples. Universality for arbitrary safe transitions is derived above.
