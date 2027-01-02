# How many bit positions must interact in a separately proved loss?

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author method obstruction on the [registered grid](../../../../MODEL.md). The [earlier ray test](adaptive.md) assumes polynomial dependence on decoded integers. A parity of a decoded integer can have very high polynomial degree there and use only the lowest bit position here. Cancellation in the registered fields lets us work directly with functions of bit positions.

## Statement

A **column** consists of one bit position in both fields of every edge. There are $`w=dJ`$ columns. Let $`D=w-16r`$ for all sufficiently large $r$. On one fixed mass and singleton profile of genuine arrays, suppose a finite split of the loss into nonnegative functions has these properties.

1. For each fixed word and piece, the value agrees across all encodings of each array in the profile. On those encodings it is a sum of arbitrary real functions, each reading at most $D$ columns. Different summands may read different columns and have either sign. Allow any number of pieces and summands. In particular a multilinear polynomial of bit degree at most $D$ qualifies if the piece is invariant under duplicate encodings.
2. At every positive value of a piece require [a separate square identity](adaptive.md#result-and-cost-model). The numerators and denominators may depend arbitrarily even on the encoding. No sharing, invariance or input-degree bound on **proofs** is needed.

Then for quadratic word pieces some required identity needs base degree $`\Omega(r^{1/7})`$, and even allowing high degrees some required identity needs $`\exp(\Omega(r^{1/7}))`$ distinct ordinary multilinear monomials among its bases. Either conclusion separately concerns the worst minimum cost. This also holds for arbitrary word pieces under the earlier denominator growth bound $`\max Q\le 2^r Q(X)`$ for a test covering $X$. For word degree at most $`l\ge1`$ one can instead replace $r$ inside both bounds by $`h=\lfloor\sqrt{r-2}/(4096l^2)\rfloor`$ when $`h\to\infty`$, with unrestricted denominator growth.

Thus for polylogarithmic word degree and quasipolynomial expanded proofs, some piece at some word must involve more than $`w-16r`$ columns jointly, or piece values must distinguish some duplicate encodings. Reading all columns jointly can be cheap in a Boolean circuit. This is a statement about which dependencies must occur.

## Unit changes at one profile

Use the lists $`C,T_A`$ in [the ray construction](adaptive.md#one-profile-many-rays) at `4affb93125513dbc92c6ca9140d6864814a57889`. Use the same letters for their integer pair arrays. Each $`V_A=T_A-C`$ has entries in $`\{-1,0,1\}`$. Indeed any pair touching a data label, a copy or the second anchor occurs at most once in either list. Two fillers occur together $`r+1`$ times in both lists. A filler and the first anchor occur together $r$ or $`r+1`$ times.

Set $`L=2^D`$, $`M=2^{15r}`$ and $`H=LM=2^{w-r}`$. Consider any list of directions $`V_1,\ldots,V_b`$ of the above form. Use the integer simplex of arrays

```math
 Y(n)=HC+\sum_{j=1}^b n_j V_j,\qquad n_j\ge0,\quad \sum_j n_j\le H .
```

All are genuine with the same singleton profile and mass $`H(r+2)`$. The largest possible entry is less than $`2^{w-2}`$ eventually. This profile works for all lists. On words selecting both anchors and data subset $X$ the normalized loss at $`Y(0)`$ is zero.

Fix a word and one piece, and write $`f(n)`$ for its value. Write $`\Delta_u f(n)=f(n+u)-f(n)`$ and let $`e_i`$ denote a unit coordinate vector. For any $`D+1`$ axes $`i_0,\ldots,i_D`$, repetitions allowed, we claim

```math
 \left(\prod_{j=0}^D\Delta_{2^j e_{i_j}}\right) f(n)=0 \qquad (1)
```

whenever the top corner remains in the simplex.

Encode this cell with one independent switch at each position from zero to $D$. In an edge with base value $y$, start with residual $y$. At column $j$ let $v$ be the edge entry of $`V_{i_j}`$. Reserve a zero bit in the positive field if $`v=1`$ and in the negative field if $`v=-1`$. At even residual set both bits to zero. At odd residual choose a baseline digit difference of $`-1`$ if $`v=1`$ and $`+1`$ otherwise, respecting the reservation. Subtract this difference from the residual and halve it. This gives a nonnegative integer at the next step. After the last step put the residual in the remaining positive field. The high part in original units is at most $`y+2^{D+1}`$, so both fields fit, including all switches.

Turn on switch $j$ by setting the reserved bit in each edge with nonzero $v$. This changes the array by $`2^j V_{i_j}`$ and touches only column $j$. Each summand misses at least one switch. Its alternating sum over the cell therefore vanishes. Agreement across duplicate encodings identifies the corner readings with the same function $f$ in every cell. This proves (1).

## Equal spacing gives a polynomial on a simplex

Stretch every difference in (1) to step $L$. In axis $`i_j`$ the new difference is the sum of translates of the old one by multiples $`a2^j e_{i_j}`$ for $`0\le a\lt L/2^j`$. The translations commute and every resulting cell fits if the stretched cell fits. Thus all mixed differences of order $`D+1`$ of $`p(m)=f(Lm)`$ vanish wherever defined on the integer simplex of radius $M$.

On that simplex $p$ agrees with a polynomial of **total degree** at most $D$. Indeed expand each unit translation as identity plus unit difference and apply the translations from zero. The formula is

```math
 p(m)=\sum_{0\le a\le m}\left(\prod_j\binom{m_j}{a_j}\right)
 \left(\prod_j\Delta_{e_j}^{a_j}\right)p(0).
```

All terms with $`\sum a_j\gt D`$ vanish by expanding the extra differences on cells inside the simplex. Extend the truncated sum over all multi-indices of total size at most $D$ since the binomial product vanishes at excluded integer indices.

## Recover the two rays

Take a common list containing every $`V_A`$ once. This list is for the lower bound. No cheap enumeration is claimed. For a nonempty collection $I$ of $q$ distinct masks write $`m=s\mathbf1_I`$ for integer $`0\le s\le\lfloor M/q\rfloor`$. Let $`G_I`$ be the mean of the corresponding pure losses on marked words. The loss at this point is $`q s G_I/(M(r+2))`$. Divide the vector of pieces by $`q s/(M(r+2))`$ after cancellation at zero. Call the resulting polynomial vector $`v_I(s)`$. Its degree is at most $`D-1`$ and its value at zero is the average of the similarly scaled singleton derivatives by the linear part of the polynomial.

For each fixed word the singleton derivatives are quadratic functions of the mask bits. Indeed the pair entries of $`T_A`$ have degree at most two in $A$. On any three-dimensional face of mask space the sums of the four directions at even and odd corners are therefore equal. The two corresponding four-axis rays give identical decoded arrays at every allowed integer $s$. Their piece values agree by the invariance hypothesis. Since $`\lfloor M/4\rfloor\gt D`$, the polynomial restrictions agree and the sums of the four singleton derivatives agree. Vanishing third differences on all such faces removes every monomial of degree greater than two, by uniqueness of the multilinear representation.

Now [the interpolation and rigidity proof](adaptive.md#recover-a-first-derivative-from-grid-values) applies. For $`1\le q\le r`$ the interpolation error in vector one-norm is at most $`8D^3 G_I(X)/\lfloor M/q\rfloor`$. For a singleton ray with one or two hits the polynomial vanishes identically by the genuine ties. Quadratic rigidity therefore gives the same vector factor $`\alpha(X)`$ at zero for all rays when at least two data labels are selected. Comparing with the empty-mask ray gives error at most

```math
 16D^3r^2/\lfloor M/r\rfloor\le 2^{-10r}
```

eventually, since $w$ is polynomial in $r$. This is exactly the input to [the retained piece and cross multiplication](adaptive.md#retain-one-piece-on-a-subcube). Word degrees are unchanged, and the positive scaling of either evaluated vector is absorbed in its numerator. Those arguments give the claimed bounds.

## Checks and boundary

Run `python3 -B digits.py` with [rays.py](rays.py) and [checks.py](checks.py) present. The checks cover 542,904 signed corners, 532,752 cells in the telescoping expansion, and 769 whole-array third differences. [Digits.lean](Digits.lean) proves commutation and stretching under an additive simplex budget for arbitrary mixed differences on a commutative additive monoid. Use the [Lean command](blocks.md#verification-boundary) with `Digits.lean`. Both axiom reports give only `propext`, `Classical.choice` and `Quot.sound`. Constructing the cells, the polynomial expansion and the ray transfer are hand arguments. This is an author result, with priority and independent verification open.

The lattice step matters. The parity of the decoded value is the exclusive-or of the two lowest bits, yet as a function of the decoded integer it alternates at every step. Also the positive field alone can change its lowest bit without changing the decoding. If this bit directs a piece into one of two slots, the sum stays invariant while neither slot need agree across different realizations of a common cell corner. Averaging such slots over encodings need not preserve their short separate proofs. An arbitrary circuit or lift has no established reduction to the restricted split here.
