# Different affine constraints in the components of a visible mixture

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Sign drift and one additive count](i20-depend-sign.md) at `780933aba`, [label information](i20-depend-sign.md#a-necessary-information-jump-and-a-squared-interaction-bound) at `bedd24360` and [exterior estimates](i20-depend-sign.md#the-information-in-the-probabilities-after-deleting-one-triple) at `374071721`. Author derivation with partial checks. Independent review and literature priority open. No class obligation changes.

## Result

Use the [sign-drift assumptions](i20-depend-sign.md#sign-without-the-whole-conditional-row). In particular $P$ is positive on $r$ binary triples with full row floor $`s\gt 0`$, absolute alternating log contrast at least $`d\gt 0`$ at every exterior and mean sign disagreement $`\eta\to0`$ under independent conditional resampling at fixed positive free density $p$. The competitor mixes $K$ laws of the form

```math
Q_j(x)\ \propto\ \mathbf1\{Y_j(x)=0\}\exp(E_j(x)).
```

Each $`Y_j`$ is an arbitrary real affine map of the visible bits into a finite-dimensional space. A vector of equalities is allowed, and its dimension and coefficients need no bound. The exponent $`E_j`$ is quadratic in the bits. Assume $`|E_j|\le r^C`$ after subtracting constants, for a fixed $C$. Put $`A_j`$ equal to the sum of absolute coefficients of cross-triple bit products divided by $r$, and $`A=\sum_j A_j`$ without mixing weights. Whenever

```math
K(1+A)\log r=o(r),
```

the overlap $`1-\mathrm{TV}(P,Q)`$ tends to zero. Thus even **different arbitrary uniform affine slices** require $`K=\Omega(r/\log r)`$ at positive overlap. With uniformly bounded mean incident absolute cross strength in the base exponents, $`K=\Omega(\sqrt{r/\log r})`$. The bounds follow by passing to a subsequence if the respective ratio has lower limit zero. All mixing weights and sampling randomness are free. The component label is the only hidden variable. Every nonempty component is a limit of visible pairwise laws by adding $`-t\|Y_j(x)\|^2`$ to its exponent and sending $t$ to infinity. These penalties can be dense, with arbitrarily large strength, outside the base budget.

The earlier common-count proof needs a single additive statistic of sublinear entropy. Here a count may identify the entire word, even for one component. Only a list of equalities at boundedly many **bit changes** must be readable. Also the bases can now differ across components. This polynomial obstruction does not yet give an exponential bound for unrestricted mixtures.

## The finite translation calculation

Index the eight words $t$ of a triple by their bit strings, with zero word $0$. Use $`\pi(t)=(-1)^{|t|}`$, a fixed orientation $`\tau=\pm1`$, and unit generators $`e_t`$ in $`\mathbb Z^8`$. Set $`L=1+\log(1/s)`$ and fix $N$ so large that $`112 L/(2N+1)\lt d/2`$. Use the finite box $`[-N-10,N+10]^8`$ on this lattice.

Suppose a function $F$ on the box is unchanged whenever two arguments differ by $`\sum_t\pi(t)e_t`$. Suppose on all interior points required below

```math
|F(g+e_t)-F(g)|\le L+o(1),\qquad \tau\sum_t\pi(t)F(g+e_t)\ge d-o(1).
```

This is impossible. Pair each even word $`a_j`$ with an odd word $`b_j`$ for $`1\le j\le4`$. Write $`v_j=\sum_{k\lt j}(e_{a_k}-e_{b_k})`$ and $`G_j(g)=\tau(F(g+e_{a_j})-F(g+e_{b_j}))`$. The sum of $`G_j(g+v_j-e_{b_j})`$ telescopes to zero by the stated invariance. Each shift has one-norm at most seven. On averaging $g$ uniformly in $`[-N,N]^8`$, a unit shift changes the average of $`G_j`$ by at most $`2(2L+o(1))/(2N+1)`$, by canceling the common points. Thus the original sum has mean at most $`112 L/(2N+1)+o(1)`$, a contradiction. Only a finite number of evaluations is used. In the application, $F$ is the mean of a truncated log density in a translated cell.

## Recording the translated cells

Assume overlap at least $`a_0\gt 0`$ along a subsequence. Choose $n$ with $`K\log r=o(n)`$ and $`n(1+A)=o(r)`$. Reveal the blocks of $`X\sim P`$ in uniform random order. Test the next triple $i$ when a uniform number between one and $n$ remains. As in [the single-count section argument](i20-depend-sign.md#a-section-and-a-root-count), the average sign prediction error from the order and pins is at most $`2\eta`$ for large $r$. A message of entropy $`o(n)`$ is asymptotically independent of the tested triple given the order and pins, in mean TV, by the chain rule and Pinsker.

Use the following message, computed on the original word before the order is chosen.

1. For each $j$, record $`Y_j(x)`$ if it is an integer combination of its bit coefficient vectors with sum of absolute multiplicities at most $`24(N+10)`$. Record a special symbol otherwise. This dictionary has at most $`(6r+1)^{24(N+10)}`$ entries, counting ordered lists with a blank symbol.
2. Record all $`E_j(x)`$ rounded down to multiples of $`r^{-3}`$ and $`\log P(x)`$ rounded down to a multiple of $`1/r`$. These have polynomially many possible individual values by the energy hypothesis and floor.

This costs $`O(K\log r)=o(n)`$ in entropy. Neither $i$ nor the pins are used.

Let $`a_{jt}`$ be the change in $`Y_j`$ from replacing the zero triple at $i$ by $t$. Let $`c_{jt}`$ be the change in $`E_j`$ in that replacement, evaluated with all other free bits set to zero and pins held fixed. At every completion the discrepancy from this last change is bounded by $`\epsilon_j`$, the sum of absolute cross coefficients from $i$ to other free triples. The expectation of $`\sum_j\epsilon_j`$ is at most $`2An/(r-1)=o(1)`$ by uniform sampling. Importantly,

```math
\sum_t\pi(t)a_{jt}=\sum_t\pi(t)c_{jt}=0
```

by the degrees. For $g$ in the box let $`a_j(g)=\sum_t g_t a_{jt}`$ and $`c_j(g)=\sum_t g_t c_{jt}`$. Take independent offsets $`U_j`$ uniform in $`[0,1)`$, only to choose the proof partitions. At position $g$ label each word by the list over $j$ of

```math
\mathbf1\{Y_j(x)=a_j(g)\},\qquad \lfloor E_j(x)-c_j(g)+U_j\rfloor.
```

Call the label $`Z_g(x)`$. The **whole equality predicate**, including its negative answer, translates exactly. For all $g$ its tested value is in the dictionary since each term $`a_{jt}`$ uses at most three bit coefficients. No decoding of the underlying count is needed on the other words. At each fixed $g$, the probability over offsets that the rounded energies give a wrong bin anywhere in this list is at most $`K r^{-3}`$. Thus the approximate independence holds also with the actual labels and the rounded target log probability, jointly, at every one of these finitely many $g$.

Replacing triple $0$ by $t$ at $g$ takes the label to the **same** label at $`g+e_t`$ except for a possible bin crossing. For each fixed source word the probability of any crossing is at most $`\sum_j\epsilon_j`$, since each unrounded score after subtracting the corresponding shift changes by at most $`\epsilon_j`$. This also holds for the reverse map. Hence the expected target probability of transport errors tends to zero, summed over all edges in the box in both directions.

## Choosing a common root

The mean conditional overlap under target pins is at least $`a_0^2/2`$, counting zero when the proposal assigns no probability to the pins. Indeed disintegrate affinity, apply Cauchy–Schwarz to the marginal weights, and use that squared affinity is at most twice overlap. Thus one can fix order, position, pins and offsets with conditional overlap at least a constant $`a\gt 0`$, vanishing total transport errors, vanishing sign prediction error and vanishing TV discrepancies from independence as above. Write $`P_*,Q_*`$ for the section laws. The probabilities $`u(t)=P_*(X_i=t)`$ are at least $s$. Let $`\tau`$ be the predicted sign.

At $`g=0`$ write $`p_z,q_z`$ for the two masses of label $z$. In any such cell, each component is absent or present throughout, and its energy varies by at most one. Thus where $`q_z\gt 0`$ the conditional proposal is within a factor $e$ of uniform on the cell, regardless of the normalizers. Keep labels with $`p_z\gt 0`$, overlap contribution at least $`a p_z/2`$, and $`q_z\le4p_z/a`$. Their total target mass is at least $`a/4`$, since discarding the two types loses at most $`a/2`$ and $`a/4`$ of the overlap. On each retained cell the conditional target has overlap at least $`a^2/(8e)`$ with uniform.

Choose one retained label $z$ for which the following errors, summed over the box, are $`o(p_z)`$.

- Target probability of incorrect sign or outgoing transport failure among words of $`Z_g=z`$.
- For the rounded target log probability $V$ from the message, the sum over $`v,t`$ of

```math
\left|P_*(Z_g=z,V=v,X_i=t)-u(t)P_*(Z_g=z,V=v)\right|.
```

This follows by summing the errors over all labels and averaging over retained roots with weights $`p_z`$. It does not require any lower bound on $`p_z`$ itself. Every cell $`Z_g=z`$ now has target probability $`O(p_z)`$. Indeed the destination mass times $s$ is at most the source mass divided by $s$, plus $`o(p_z)`$, by the independence estimate at the destination, the reverse transport and the row floor. Induct over paths from zero, using the reverse direction as well.

## From probabilities to mean heights

Let $M$ be the cardinality of the root cell. At every vertex use height

```math
h(x)=V(x)-\log P(\mathrm{pins})-\log(p_z/M).
```

In the cell $`Z_g=z`$ give each word weight $`1/M`$, writing $`\mu_g`$ for the resulting measure and $`\mu_{g,t}`$ for its restriction to $`X_i=t`$. In statements about intervals view these as measures on height. At the root the measure has mass one, with positive mass bounded away from zero in some fixed $`[-B,B]`$ by the uniform overlap. Indeed outside that interval the unrounded conditional density ratio to uniform is below $`e^{1-B}`$ or above $`e^{B-1}`$, contributing at most $`2e^{1-B}`$ to the overlap.

On every fixed compact height interval the errors just selected still vanish for these measures, including

```math
\mu_{g,t}=u(t)\mu_g+o(1)
```

in total variation norm on the interval. To verify this, multiply the original probabilities by $`e^{-h}/p_z`$. This gives $`1/M`$ per word up to relative error $`O(1/r)`$, with bounded total mass there by the cell probability estimate. In particular the sign and edge failures in those intervals have vanishing mass, both forward and backward. Take $`D\to\infty`$ slowly enough that all errors on $`[-D,D]`$ are $`o(1/D)`$.

Now use the clipping argument of [the count proof](i20-depend-sign.md#transport-and-the-boundary). A one-block change moves height by at most $L$. With $`R=8(N+10)`$, all $`\mu_g`$ have bounded mass on $`[-D+RL,D-RL]`$ and a positive lower bound on $`[-B-RL,B+RL]`$. For the upper bound shrink by $L$ at each step and use the reverse map on the destination part of the appropriate triple value. For the lower bound enlarge by $L$ and use the source part. Each part has fraction at least $s$ up to the vanishing additive errors, and the maps preserve individual weights, except on the negligible failures. Paths have length at most $R$.

Choose an integer $T$ between $`\sqrt D`$ and $`D/2`$ with

```math
T\sum_g\mu_g\{T-L\le |h|\le T+L\}=o(1).
```

The unweighted sum over candidate $T$ is bounded by finite multiplicity and the upper mass bound, whereas their harmonic sum diverges. Let $`F(g)`$ be mean height restricted to $`[-T,T]`$ in the cell. Replacing the measure by any triple part changes the mean by $`o(1)`$ by the norm estimates and positive retained masses. Draw $w$ from the normalized zero-triple part at $g$ in this interval. Then for each $t$,

```math
F(g+e_t)=\mathbb E h(t,w)+o(1).
```

Indeed on transport to the $t$ part, failures in either direction and losses at the interval boundaries have mass $`o(1/T)`$. The transported heights have magnitude at most $`T+L`$. This proves the bounded difference estimate. Summing with signs gives the contrast estimate since the same $w$ is used for all alternatives, sign mistakes have probability $`o(1)`$, rounding costs at most $`8/r`$, and even on mistakes the absolute contrast of heights is at most $`8L`$. The equality of labels after translation by $`\sum_t\pi(t)e_t`$ is exact by the two degree identities, giving the required invariance of $F$. The finite translation calculation completes the proof.

## A low-entropy first column even with adaptive subsequent counts

Write the columns of bits as $`A',B',C'`$ here to avoid confusion with the coefficient budget. Suppose

```math
Q(x)=f(Y(A'),B',C'),\qquad Y(A')=y_0+\sum_i A'_i v_i
```

for an abelian group and an arbitrary nonnegative table $f$. If $`H_P(Y\mid B',C')=o(r)`$ then the overlap tends to zero. No range bound on $Y$ is required. This statement allows new counts of $`B',C'`$ chosen after observing $Y$ and even arbitrary interactions on those two columns. There need be no common small summary of them. The claim does require the stated dependence on the first column.

Here is the change to the translated-cell proof. First reveal the second and third columns. Reveal the first column in random order and test $i$ at a uniform position among the last $n$ with $`H_P(Y\mid B',C')+\log r=o(n)`$ and $`n=o(r)`$. The chain rule now gives asymptotic independence of $`A'_i`$ and $`(Y,V)`$ given all columns except the remaining first-column bits, in the same mean TV sense. As before $V$ rounds $`\log P`$. For the actual sections, **unpin** the second and third bits of the test triple, keeping all other observations. The sign predictor ignores those two bits. Its error still vanishes, since the observed exterior refines all the pinned triples in the random-mask comparison. Mean conditional overlap for these sections still satisfies the same affinity estimate.

Choose a section with positive overlap, vanishing sign error and vanishing independence discrepancy **averaged over the four test pairs** $`(b,c)=(B'_i,C'_i)`$ with their conditional probabilities. Each pair has probability at least $`2s`$, and both first-bit values have conditional probability at least $s$ given the pair. Use cells labeled by $`(Y,b,c)`$. At any root the proposal is constant within the cell. Keep the same good roots as before. For each root $`(y,b_0,c_0)`$ and each bounded integer $k$ use the cells

```math
(Y,b,c)=(y+k v_i,b,c),\qquad b,c\in\{0,1\}.
```

Each destination has at most four preimages among roots per fixed $`k,b,c`$, so one can choose a root with the same simultaneous relative error bounds as before. The independence estimate used inside each cell now compares its **two** first-bit parts to the corresponding fractions $`P_*(A'_i=a\mid b,c)`$ of the cell. Flipping the first bit from zero to one moves $k$ up by one. The other two bits move freely without changing $k$. These are exact bijections on the specified parts. Thus the cell probabilities, compact height measures, and common threshold bounds follow as before, with the fractions still at least $s$ and paths of bounded length. In particular changes of $`b,c`$ are paid for by the target floor, even if the proposal is zero on the corresponding cells.

Let $`F(k,b,c)`$ be the resulting mean height. Draw an exterior in the zero-first-bit part of $`(k,0,0)`$ with the same cutoff. The mean height of the alternative $`(a,b,c)`$ on this exterior is $`F(k+a,b,c)+o(1)`$, by the direct replacement bijection. Hence

```math
D_k=\tau\sum_{b,c}(-1)^{b+c}F(k,b,c),\qquad |D_k|\le4L+o(1),\qquad D_k-D_{k+1}\ge d-o(1).
```

Taking $k$ from zero through a fixed integer larger than $`8L/d`$ gives the contradiction.

### Why this rules out an adaptive matrix attempt

Index $`r=q^2`$ triples by row and column. Use the vector $Y$ of column parities of $`A'`$ as a key, and interpret $`C'`$ as a square bit matrix. Given $Y$, the vector of integer counts $`C'Y`$ costs at most $`q\log(q+1)`$ in entropy. Changing the key in position $j$ changes this vector by the entire $j$-th column up to sign. Thus two short counts, taken at different keys, can expose a queried bit even if the current count does not determine it. A table of $Y$ and $`C'Y`$ alone is a mixture of at most $`(2(q+1))^{2q}`$ uniform affine slices. Indeed condition on all integer column counts of $`A'`$ and then on $`C'Y`$, now an affine function. This is well outside the polynomial regime above. The one-column test still rules out positive overlap because $`H_P(Y\mid B',C')\le q\log2`$. It makes no assertion about selectors depending jointly on all three columns.

## Fixed-dimensional shared measurements force exponential count

Here the measurement vector can encode **every bit exactly**. No entropy or precision hypothesis on its value is needed. Write $`D'=(B',C')`$ and suppose a proposal law is given by

```math
Q(x)=\sum_{j=1}^K \exp(F_{j,D'}(V A')).
```

The matrix $V$ has $`k\ge1`$ rows. Each $`F_{j,D'}`$ is a real polynomial of degree at most two. A term may be absent at some side words $`D'`$. The scores include all normalization and mixing constants. The entries of $V$, the polynomial coefficients and the dependence of the coefficients on the side word are arbitrary. One can also restrict each term by a single quadratic equality in $`V A'`$, including vector affine constraints via the sum of squares. These families include visible pairwise mixtures with arbitrary real quadratic scores on the same $k$ affine measurements of the first column together with all raw bits of the other two columns. Affine offsets can be absorbed in the polynomials.

If $`k\log(rK)=o(r)`$, the overlap tends to zero. In particular at fixed $k$ **positive overlap needs exponential count**. This covers dense negative quadratic penalties, including centers arbitrarily far from any attained measurement. Compare [the spectral restriction](i20-depend-sign-rank.md) at `a1db2d0e0`. Small rank after row normalization there does not imply this common factorization. The proof below requires common measurements for the components but does not use any spectral limit.

### Encoding translated comparisons

Discard all individual terms below $`e^{-r^2}`$ at each word, and renormalize the remaining law. This changes TV by at most the discarded mass $`8^r K e^{-r^2}=o(1)`$. At the actual word the retained log terms are in $`[-r^2,0]`$. The auxiliary truncated law need not be a pairwise mixture. For any input to a polynomial, use a special bin for an absent or discarded term, unit-width floor bins for retained scores in this interval, and an overflow bin for positive scores. The last convention is needed only at translated evaluation points.

Let $`v_i`$ be column $i$ of $V$, and fix an integer $M$ with $`Md\gt 8L`$. When the two side columns $`D'`$ have been revealed, record the binned values at all tests

```math
F_{j,D''}(V A'-l v_i),\qquad 1\le j\le K,\quad 1\le i\le r,\quad 0\le l\le M,\quad D''_{-i}=D'_{-i}.
```

Include all four values of the side pair at $i$. These tests are known before the random order of first-column reveals is chosen. Each bin is determined by $`O(r^2)`$ quadratic comparisons on a point in $`\mathbb R^k`$. For each fixed $`D'`$ there are $`m=O(Kr^3)`$ comparisons, including any domain equalities. Weak comparisons and equalities can be implemented by strict signs after moving each threshold infinitesimally on the **finite** point set $`V\{0,1\}^r`$, using both directions if needed.

By [Warren's bound as stated in Alon, Moran and Yehudayoff, Theorem 20](https://www.ias.edu/sites/default/files/math/csdm/14-15/AlonMoYe2014.pdf#page=22), at most $`(8 e m/k)^k`$ strict patterns occur for degree two when $`m\ge k`$. For $`m\lt k`$ use $`2^m`$. Thus the whole record has conditional entropy $`O(k\log(rK))=o(r)`$. At fixed $k$ one can instead use just the elementary hyperplane count in the [rank proof](i20-depend-sign-rank.md#estimating-the-sign-at-a-random-position) after lifting to all linear and quadratic monomials. That gives the same exponential conclusion with no polynomial sign theorem. In the scalar case, sorting the at most two roots per nonconstant polynomial suffices.

### Closing the first-column path

Append the rounded target log probability to the record, now calling that value $`V_0`$ to distinguish it from the measurement matrix. Repeat the random reveal and unpinning from the one-column proof, using $`O(k\log(rK))=o(n)`$ and $`n=o(r)`$. For a chosen $i$ and any $l$, take as cell label the list of binned values at that $`i,l`$ for **every** $j$ and all four choices of the side pair. This label is independent of the actual side pair given $`A'`$ and the other side bits. On every actual side pair, conditional independence of the label and $`V_0`$ **jointly from** $`A'_i`$ holds up to the same mean error by data processing. The finite collection of these labels therefore admits simultaneous small error in a section with positive overlap.

At $`l=0`$ and fixed side pair each nonnull cell has truncated proposal density varying by at most a factor $e$ because each component has this property, including the zero terms. Thus the same positive-overlap root selection works. The cell with this label at $l$ and first bit zero maps bijectively to the cell with the same label at $`l+1`$ and first bit one, since the evaluation points agree exactly. The side pair can also be replaced arbitrarily, since all four scores are in the list. Consequently the preceding cell-mass and mean-height argument applies word for word with these labels in place of the translated equality. In particular each destination has at most four possible root side pairs for a given label. The contradiction now follows along $`0\le l\le M`$.

The matrix need not literally be the same at every side word. It suffices that for every fixed $`D'`$ the measurements used by all components at all $`D''`$ differing from $`D'`$ on at most one side pair have joint row span of dimension at most $k$. For the entropy count express all tests in a basis of that span. The test for a given $`D''`$ uses its own measurement matrix on $`A'-l e_i`$, where $`e_i`$ is now the coordinate vector. These tests still agree exactly under the stated replacements.

## Scope and checks

The argument needs enough entropy budget to read the predicates for all components simultaneously. The number of constraints **inside** a component is unrestricted. No step bounds the entropy of the whole affine image under the target. If a single equality has very many distinct values the dictionary only needs the indicated finite orbit. At larger counts a change of one bit can switch the relevant component and expose unrelated information. The proof gives no unrestricted exponential count bound.

[Lean](i20-depend-sign-slices.lean) checks the telescoping identity, the sum over the four translated increments and equality of translated measurement records. Pinned Lean 4.19.0 with trust zero reports standard axioms. [Exact checks](i20-depend-sign-slices.py) test 4,608 translated predicates, 78,336 offset comparisons including 2,448 bin crossings, 1,944 closed paths and all key changes for two-by-two bit matrices. Another 1,344 translated lists include absent terms, both clipping cases and a coefficient $`10^{40}`$. The entropy, transport, clipping, box boundary estimates and one-column argument are handwritten apart from the [earlier Lean telescoping lemma](i20-depend-sign.lean).

Replay from the repository root with `MATHLIB` pointing to built Mathlib v4.19.0.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-slices.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-slices.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
