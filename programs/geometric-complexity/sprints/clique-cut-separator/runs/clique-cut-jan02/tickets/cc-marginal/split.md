# A rational split of quadratic losses can only rescale them below exponential degree

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author result on the [clique–cut test](../../../../MODEL.md) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e`. All geometry below uses the observed pairs. The hidden laws supply required examples only.

## Scope and consequence for repeated splits

Let $`l=\lfloor r/3\rfloor`$, $`b=\lfloor l/8\rfloor`$ and take $r$ sufficiently large. Fix $l$ labels $D$ of frequency $`\epsilon=2^{-r^2}`$. The other $3r-l$ labels $H$ all have frequency $`(r-l\epsilon)/(3r-l)`$. Write $h$ for these singletons, $A$ for the affine space of real pair arrays $z$ with row sums $(r-1)h$, and

```math
 F_z(X)=1-h(X)+z(E(X)).
```

Use just the genuine **strictly positive pair arrays** at the common grid scaling $`M=|H|\,2^{r^3}`$ with these frequencies. The method may see the frequencies, scale and support pattern in advance. A proposed summand $`G_z(X)=P_z(X)/Q(z)`$ has a multilinear numerator of degree at most two in selection bits. Its coefficients are real polynomials of total degree **less than** $2^b$ in decoded pairs. The denominator can have any degree and is nonzero at the required inputs in this slice. Assume on those inputs for every selection $X$,

```math
                       0\le G_z(X)\le F_z(X).                         \qquad (1)
```

**Claim.** There is a scalar function $`\lambda(z)`$ such that $`G_z=\lambda(z) F_z`$ as a rational identity on $A$, with $`0\le\lambda(z)\le1`$ on the required inputs. In fact the numerator result needs only that every parent zero is a summand zero.

This applies to **each** member of any additive split into nonnegative quadratic losses, including a residual. No bound on the number of members or restriction to true laws is needed. Separate rational formulas per coefficient of polynomial or quasipolynomial degree fit by clearing at most $`1+k+\binom k2`$ denominators of that degree. For a pair-array piece of mass $a$, its unnormalized loss has constant $a$ and pair coefficients equal to its entries. Hence either it is zero or its normalized array is exactly $z$. Reapplying any such splitting rule to normalized pieces leaves the same array at every live node. Induction needs no bound on the degree of a composition. This statement allows a different universally valid rule at each node. It requires each such rule to obey (1) on the whole slice.

Thus these splits never shrink the residual instance. On a tied input no positive piece can pass the [strict excess test](../../../../MODEL.md#conditioning-and-a-terminal-cut-test). A piece certifying the entire remaining loss on its own is still useful. Also, a choice among rules valid on different parts of the slice is outside this claim. The [conditional-state bound](conditional.md) treats some such choices by another argument.

## 1. Exact ties force identities on hyperplanes

Take any $`B\subset H`$ of size three, four or five. Use words $`X=B\cup U`$ for **all** $`U\subseteq D`$. Their singleton totals are strictly between one and two by a fixed margin for large $r$. For each such word there is a Cartesian grid of side $`2^l+1`$ on its entire affine hyperplane $`F_z(X)=0`$ in $A$, in independent coordinates. We mean a finite grid whose directions span that hyperplane. Every point is a required input at the stated scaling.

**Span.** Take the masks with one or two hits in $X$. They span a hyperplane in full pair space. To see this let a linear form with edge coefficients $`c_{ij}`$ vanish on all their clique vectors. Put $`Z=X^c`$. Comparing two ways to choose the single hit shows that for $`j\in Z`$, its coefficient to each hit label has the same value $`u_j`$. Indeed the differences sum to zero on all $(r-1)$-subsets of $Z$, so swaps give equal differences and then zero. For $`j,t\in Z`$,

```math
 c_{jt}=-(u_j+u_t)/(r-2).
```

After adding the quantity $`(u_j+u_t)/(r-2)`$ the pair sums vanish on every $(r-1)$-subset. Pair coefficients with this property are zero when $`|Z|\ge r+1`$. Swapping two labels gives differences summing to zero on every $(r-2)$-subset of the others. Swapping once more and using the sum makes each difference zero, and the common coefficient then vanishes.

Testing two hits $a,c$ and $r-2$ other labels gives

```math
 c_{ac}+\frac{r-1}{r-2}\sum_{j\ \mathrm{chosen\ in}\ Z}u_j=0.
```

So all $`u_j`$ coincide. This leaves just the normal of the unnormalized cut loss, which indeed vanishes. Intersect this span with zero row sums. Any resulting combination of masks has zero singleton changes by the row formula and therefore zero mass change. It gives exactly the directions of the claimed hyperplane in $A$.

**Grid.** Supply $`2^{r^2}`$ copies of every one- or two-hit mask. The total supplied is at most $`2^{3r+r^2}`$. Subtract the corresponding counts from mass $M$ and the integral singleton counts $`Mh_j`$. Each remaining count lies between zero and the remaining mass $R$ because all original distances from the two endpoints exceed the total supplied. The remaining total in $X$ lies in $[R,2R]$, by the margin above. Fill $R$ rows by assigning each label in $X$ its count of consecutive row positions cyclically, moving the start past the preceding label. Each row gets one or two labels. Do the same with $Z$ and permute these rows to complement each row to size $r$. The two row counts on that side are $r-2,r-1$ with exactly the required multiplicities. No row repeats a label. All pairs occur already in the supplied masks.

As in the [conditional grid](conditional.md#each-tie-has-its-own-large-grid), take an integral basis over the reals of the kernel of the singleton incidence matrix on these tight masks with entry magnitudes at most $k!$ by minors. Select at most $d$ directions whose pair images form a basis of the intersection above. Multiply each independently by an integer from $0$ to $2^l$ and add. The total absolute change per mask is bounded by $`d\,k!\,2^l\lt 2^{r^2}`$ eventually. Thus positivity and the exact tie persist. Entries before normalization lie in $[0,M]$ with $`\log_2 M=O(r^3)\lt dJ-1`$ eventually. All ordinary and cancelling encodings are covered by the hypothesis about decoded entries.

Therefore $`P_z(X)`$ vanishes on the whole hyperplane by polynomial interpolation. Equivalently $`F_z(X)`$ divides it on $A$. These are identities of polynomials in affine coordinates. They permit testing at arbitrary real arrays later, including signed directions, **without** supposing any validity away from the required corners.

## 2. A family of quadratic levels

For fixed $B$ identify $U$ with its bit vector $x$. The map from $A$ to the space of multilinear quadratics $`x\mapsto F_z(B\cup U)`$ is onto. With $`e_{ij}`$ a unit edge, the variation

```math
 e_{ab}+e_{cd}-e_{ad}-e_{cb}
```

on distinct labels has zero row sums and reads $`(x_a-x_c)(x_b-x_d)`$ on the words, where the fixed high labels have bits zero or one as prescribed by $B$. Take $c,d$ outside $B$ in $H$. Taking $a,b$ both in $B$, one in $B$ or both in $D$ realizes the constant, linear and pair basis, respectively. This also verifies nonconstancy of each hyperplane equation.

Group the first $8b$ bits into $b$ blocks of four disjoint pairs each. For $`j=0,\ldots,b-1`$ let $`n_j(x)`$ count the pairs in block $j$ with both bits set. Define

```math
 q(x)=\sum_{j=0}^{b-1}2^j n_j(x),\qquad
 t_s=2^b-1+s,\qquad 0\le s\lt 2^b.
```

**Level lemma.** Every multilinear quadratic vanishing on $`q(x)=t_s`$ is a multiple of $`q-t_s`$. In particular, if it has zero constant term it vanishes everywhere.

Use the counts $`n_j=1+s_j`$ where $`s_j`$ are the binary digits of $s$. Fix two bits outside a common designated pair. Their respective pairs can be left inactive together since at most two of the four pairs per block need be active. Unpaired bits are free. Set the partners to zero, keep the counts using other pairs, and vary the two bits independently. The second difference kills their cross coefficient. For any one bit, keeping its partner zero if present and taking a first difference now kills its linear coefficient. Only the constant and designated products remain.

Exchanging active pairs inside one block shows all four coefficients there agree, say $`a_j`$. For each adjacent pair of blocks, increase $`n_j`$ by two and decrease $`n_{j+1}`$ by one. These counts lie in $[0,4]$ and keep the same level, so $`a_{j+1}=2a_j`$. The polynomial is a constant plus $`a_0 q`$, as claimed.

## 3. Perturbing one line suffices

Fix $B$. Subtract from $`P_z(B\cup U)`$ the product

```math
  \frac{P_z(B)}{F_z(B)}\,F_z(B\cup U).
```

The quotient is polynomial by Section 1. Since $`F_z(B)`$ is nonconstant affine, the remainder $`R_z(x)`$ still has degree less than $2^b$ in $z$. It has zero constant term in $x$ and vanishes whenever the corresponding loss vanishes.

By surjectivity choose $`z_0\in A`$ and a zero-row-sum direction $e$ with loss $`q(x)-t`$ on $`z_0+te`$. Add $u w$ for any zero-row-sum direction $w$. The loss becomes $`q(x)-t+u W(x)`$ for a quadratic $W$. Expand

```math
 R_{z_0+te+uw}(x)=\sum_{a\ge0} u^a R_a(t,x).
```

Each coefficient has zero constant term in $x$ and degree less than $2^b$ in $t$. Substitute $`t=q(x)+u W(x)`$. The sum is identically zero in $u$ for each $x$. At $u=0$ this gives $`R_0(q(x),x)=0`$. For each of the $2^b$ levels the lemma makes $`R_0(t_s,x)=0`$ for **all** $x$. Univariate interpolation now gives $`R_0(t,x)=0`$ identically. Divide the substituted identity by $u$ and repeat on the next coefficient. The sum is finite. Taking $`t=0,u=1`$ and varying $w$ proves $`R_z=0`$ on all of $A$.

Thus for each $B$ the numerator on its words is a polynomial multiple of the original loss with the same multiplier for every $U$. That multiplier is independent of $B$. Compare the coefficient on two fixed distinct rare bits. For the parent it is the same nonzero polynomial $`z_{ij}`$ in every restriction, and for the numerator it also does not depend on the fixed high bits, by degree two.

For each fixed assignment on $D$, the remaining quadratic difference on $H$ vanishes on the three layers of sizes three, four and five. Take second differences starting at a three-set disjoint from any chosen two labels. All pair coefficients vanish. First differences then eliminate linear terms and one value eliminates the constant. This proves the claim on every word and division by $Q$ is legitimate at every required point. The empty word bounds the scalar by (1).

## 4. A different obstruction that permits sharing

The grids also exclude a shared list of low-total-degree **polynomial sign tests in decoded pairs** if they are to certify every required corner locally over the real slice. Precisely, at each such corner and for each cut, suppose its nonnegativity follows on some relative neighborhood in $A$ from the signs of any chosen sublist there. Allow arbitrary proofs, Boolean operations, adaptive use and reuse of the listed signs. A polynomial identically zero on $A$ supplies no information. Then the sum of degrees of the other distinct polynomials is at least $2^l$.

Indeed fix one $B$. At a tie at least one of these polynomials vanishes. Otherwise all signs persist on a neighborhood that also contains a negative reading by the four-edge variation. If their product has degree below $2^l$, Section 1 forces that product to vanish identically on the whole hyperplane. There are $2^l$ distinct hyperplanes by surjectivity and the constant coefficient of the evaluation functionals. Each contributes a distinct linear factor to the same nonzero polynomial, a contradiction. Counting the polynomials once allows any number of paths through the list. A single formal identity for the loss by addition and multiplication of sign-certified quantities and arbitrary squares is one way to meet the neighborhood hypothesis. One may even choose that identity separately at each point. Divisions need their denominators nonzero at use.

This last conclusion requires real local soundness. Arbitrary bit tests can decide on individual corners, and an implicit lift may change feasible witnesses without having to name any such list. Even very high degree need not imply large arithmetic cost. Neither obstruction proves a lower bound for $p$ or prices a redesigned negative body. Neither modifies ties, the common winner, strict losses, zero encodings or the free gap in the original problem.

## Verification and comparison

[Pencil.lean](Pencil.lean) checks the induction after the perturbed substitution and the geometric progression of the coefficients at trust zero. It takes the uniqueness implication on each level as a hypothesis. The level proof, grid construction and geometry are manual. The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [pencil.py](pencil.py) certifies the predicted ranks by nonvanishing minors modulo 1009 for 12 levels, six three-layer tests and six tight-mask examples. It also checks 77 scaling budgets. Use the [corrected elimination](tight.py) at `e288a30dec63d1a0e54da61de0ecf72b6243f4ca`, which reads the reduced row at each pivot. The first version of that helper could misreport a dependent row. The earlier tests passed again after correction.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal
python3 -B "$D/pencil.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Pencil.lean")
```

The four-edge trade also appears in [OUTER's full-support exchange](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/exchange.md) at `898420e99cad7b61405d4584c52a3f4ce7df9ab3`. [PRICE's two-anchor face](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/face.md) at `f07d6d668ddfed9452410fd8eb3082d910ce75d5` likewise realizes a full quadratic reading. Here the new question is whether polynomial maps tangent to all the zero hyperplanes must be scalar. In the coefficient space of quadratics these are logarithmic derivations of a central arrangement, with the scalar solution corresponding to the Euler derivation. [Abe, Dimca and Sticlaru, v2, 16 September 2019, Section 1 and Definition 1.1](https://arxiv.org/pdf/1908.06885#page=2) give the general invariant. The specific exponential degree estimate above uses the redundant binary levels and is self-contained.

Compared the program index and semantic searches for logarithmic derivations, tangent polynomial vector fields and pair marginals, the [earlier search coverage](conditional.md#checks-and-attribution) and the primary text on 2 January 2027 UTC. Offline title and citation checks under arXiv 1908.06885 and DOI 10.1007/s10801-020-00986-9 were sparse, with no local S2AG edge resolution on those keys. No comprehensive arrangement or recourse priority claim. No external research assumption enters the proofs.
