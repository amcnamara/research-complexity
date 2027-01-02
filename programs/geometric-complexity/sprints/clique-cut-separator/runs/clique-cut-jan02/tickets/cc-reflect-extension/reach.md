# One forbidden word for signed sums that omit control columns

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Here is a restriction under which the requested signed reach really occurs. The test works with actual common readings, no bound on their coefficients, and no hypothesis about their signs on the forbidden side. The [all-row payment](guard.md) escapes by allowing individual terms that see every control column.

## Statement on the signed grid

Use the [paired switch section](../cc-reflect-features/twins.md) with its literal printing, including the common positive low block. A segment has $h$ controls. A **control column** means the bits in one position across all free segments. This differs from a column of the Hamming table. On a section of $b$ entirely free segments write $`z=(z_1,\ldots,z_h)`$ for those columns. The promise bit is

```math
 G(z)=c_0\oplus\bigoplus_{j=1}^b\prod_{i=1}^h z_i(j)
```

with a fixed offset from other segments. One means genuine and zero strictly forbidden. Each word is distinct. All raw coordinates are constants or literals.

On the **entire** required grid $X$ choose any $s$ nonnegative readings $`f_i`$ with the following restriction on just the genuine points of this section. Each is a sum of real functions, each summand omitting at least one of the $h$ control columns. The omitted column may differ for every summand of every reading. A term may read the other $`h-1`$ columns in full. There is no restriction on the number, signs or magnitudes of terms. The representations need only exist on the genuine points. Choose any such representations for the proof. No continuation sign is assumed.

For $`Q=2^h`$, $`l=b-1`$ and $`u=\lfloor l/(100Q^3)\rfloor`$, suppose

```math
              h\ge2,\qquad u\ge20,\qquad
              N+1,\ s,\ \kappa\ \le 2^u,\qquad \kappa\ge1.        \qquad (11)
```

Here $`\kappa`$ is the positive integer called $k$ in [the assigned test (32)–(33)](https://github.com/amcnamara/research-complexity/blob/3b39d10be21ed8f3940d6f9fa442eee835282831/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary-canonical/criterion.md#exact-criterion). Let $`B(x)=(1,x,f(x))`$ and $t$ be the dimension of the span of $`B(X)`$. On **every** designated set $`D\subset X`$ of size $`\min(|X|,(1+2\kappa^2)t)`$ satisfying (33), there is a forbidden $y$ of this section and a single signed vector on $D$ with

```math
 \sum_{x\in D}\lambda_x=1,\quad
 \|\lambda\|_2\le 1/\kappa,\quad
 \sum_{x\in D}\lambda_x x=y,\quad
 \sum_{x\in D}\lambda_x f(x)\ge0 .                              \qquad (12)
```

The last inequality holds simultaneously for the entire list. This is failure for **every** admissible positive decrease. In particular such readings cannot supply a full-grid payment even with completely arbitrary real right factors. The witness may depend on $D$.

Two applications explain the scale.

* Without queries take the full literal section $`b=m=\lfloor(r-2)/(t_0+5h)\rfloor`$, with $`t_0`$ the least odd integer at least $h$. At fixed $h$ this rules out $`2^{\Omega(r)}`$ readings up to a sufficiently small constant in the exponent. In particular this applies to signed sums of arbitrary functions of at most $`h-1`$ stars per term, or any real polynomial of degree below $h$ in arbitrarily many star observations. Each star sees at most one control on the section.
* Allow the [adaptive cut queries](../cc-reflect-features/collision.md#operations-covered) in their full stated regime, including the previous extra tests, with $`3\le h\le(\log_2 r)/32`$. Fix the query family first. By [the positive-transcript argument](../cc-reflect-features/collision.md#positive-replies-on-a-whole-subcube) there is a placement and a section of $`b=\lfloor r^{1/2}\rfloor`$ entire free segments with all these replies fixed. Use only that step, before the final reduction to one free column. Allow arbitrary dependence of the readings on those replies, subject to the omission restriction with the replies fixed. In particular (11) covers $`s,\kappa\le\exp(r^{1/8})`$ for large $r$ since $`l/Q^3`$ grows at least as a constant times $`r^{13/32}`$. The observations can be redesigned for that section as long as the restriction holds.

## A one-sided estimate without coefficient bounds

Fix one free segment to all ones, leaving $l$ free segments. This choice will also be used in the norm estimate. Take the remaining bits independent uniform. Write $F$ for the event $`G=0`$, $R$ for $`G=1`$ and $`\chi=(-1)^G`$. For any product $P$ of functions bounded by one in absolute value, each omitting some remaining control column, the box inequality gives

```math
 |\mathbb E\chi P|\le (1-2^{1-h})^{l/Q}
                 \le \eta=\exp(-2l/Q^2).                       \qquad (13)
```

To see this, group factors by a column they omit. Square the expectation using Cauchy–Schwarz over the columns except the first, removing its bounded group and duplicating that column independently. Repeat for each column. Earlier copies are kept when duplicating the next column. All groups disappear. The $Q$-th power of the original magnitude is bounded by the expected product of $`\chi`$ over the resulting box. Each remaining segment contributes the sign of the product of the $h$ bit differences modulo two, negative with probability $`1/Q`$, independently across segments. This is the classical cylinder discrepancy calculation, compare [Viola and Wigderson, Lemmas 3.4 and 3.5](https://theoryofcomputing.org/articles/v004a007/v004a007.pdf#page=20). The same repeated squaring on an indicator of density $`\alpha`$ gives an all-corners probability at least $`\alpha^Q`$.

Take any one real reading $f$ with its chosen representation and write $`A_f=\{z:f(z)\lt0\}\subseteq F`$, of density $`\alpha`$. Draw a box by taking two independent copies per remaining control column. Index its $Q$ corners by choices in $`\{0,1\}^h`$, split by parity of the choice index. The alternating sum of $f$ over this box is zero because each summand cancels across one index. Consequently the event

* all even corners belong to $`A_f`$, and
* all odd corners belong to $R$

has probability zero. This uses just nonnegativity on genuine words.

On the other hand replace each odd-corner indicator by its constant part $`1/2`$, one at a time. For a corner being replaced, condition on the unused copy of each column. Every other corner then omits at least one of the copies selected at this corner. Thus (13) bounds the error from the remaining $`-\chi/2`$ by $`\eta/2`$ times the previously removed factors of $`1/2`$. The total error is at most $`\eta`$. Requiring only the even corners in $`A_f`$ has probability at least $`\alpha^Q`$ by the all-corners bound. Hence

```math
 0\ge 2^{-Q/2}\alpha^Q-\eta,\qquad
 \Pr(A_f)\le \sqrt2\,\eta^{1/Q}.                              \qquad (14)
```

In particular the union over the actual readings costs at most $`s\sqrt2\,\eta^{1/Q}`$. There is no approximation of the readings or their coefficients in this argument.

## Controlling the designated norm

Use the same fixed segment of all ones. For every forbidden word $y$ in this slice, form another box by toggling any subset of **that one segment's** $h$ bits. Every nonempty toggle makes the segment incomplete and reverses the promise, so the other $`Q-1`$ corners are genuine. The zero alternating sum holds for every coordinate of $B$, including the constant and raw bits. It expresses the chosen extension $`B(y)`$ as an alternating sum of $`Q-1`$ actual $`B(x)`$ with coefficients of absolute value one. This also proves independence from the chosen representations on this slice.

For every $z$ in the slice, let $`V(z)`$ be the minimum Euclidean norm coordinate vector on $D$ expressing $`B(z)`$. It exists since (33) spans all rows and the toggle identity covers the remaining words. It is linear in $`B(z)`$ by restricting the row combination map to the orthogonal complement of its kernel. On genuine names its norm is at most one by a unit vector on $D$ or (33) outside. On the slice it is everywhere at most $Q$ by the toggle expression. In particular every scalar coordinate of $V$ has zero alternating sum on the remaining control columns.

Fix a reference word of the remaining columns. In each scalar coordinate $`V_i`$ use the alternating sum on the box joining the input to the reference. This expresses $`V_i`$ as a signed sum of $`Q-1`$ functions each omitting a control column and bounded by $Q$ on the entire slice. They are simply the values at the other corners. This re-expression **after** the norm bound avoids any assumption on the coefficients of the original readings. By (13) applied to products of two such terms after division by $Q$ per term, for $`M=|D|`$,

```math
 \left|\mathbb E\chi\|V\|_2^2\right|\le M Q^4\eta .
```

Every word in the slice has probability $`2^{-hl}`$. On $R$ outside $D$, (33) gives squared norm at most $`1/(2\kappa^2)`$. Using (13) also for $`P=1`$ gives

```math
 \begin{aligned}
 \mathbb E[1_F\|V\|_2^2]&\le
       (1+\eta)/(4\kappa^2)+M2^{-hl}+M Q^4\eta,\\[0pt]
 \Pr[F,\ \|V\|_2\le1/\kappa,\ f_i\ge0\ \forall i]&\ge
       (1-\eta)/2-(1+\eta)/4\\[0pt]
       &\quad-\kappa^2 M(2^{-hl}+Q^4\eta)-s\sqrt2\,\eta^{1/Q}.
 \end{aligned}                                                  \qquad (15)
```

The second line uses Markov's inequality on the forbidden side and (14). It is positive under (11). Indeed $`M\le 6\cdot 2^{3u}`$, $`l\ge100uQ^3`$ and $`Q\ge4`$. Each of $`\eta`$, $`\kappa^2 M2^{-hl}`$, $`\kappa^2 M Q^4\eta`$ and $`s\sqrt2\,\eta^{1/Q}`$ is at most $`1/64`$ by substitution, using $`\exp(-x)\le 2^{-x}`$ for $`x\ge0`$. Taking $`\lambda=V(y)`$ at any surviving word proves (12).

## Scope and evidence

This argument changes the earlier collision in two ways. It uses the full $h$-column section, and it controls the **union of negative sets** directly. An identity of moments alone would allow negative values on different layers. The omission condition is essential to this proof. A complete segment conjunction already has a nonzero alternating sum. The [guarded construction](guard.md#charging-the-signs-and-the-physical-list-separately) can consult the entire group after reading the header and escapes this obstruction with polynomial physical cost. No general lower bound on the unrestricted table follows.

[Reach.lean](Reach.lean) checks the alternating sign contradiction, representation substitution and a squared norm bound on signed compositions used for the toggle estimate. All four declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. [boxes.py](boxes.py) enumerates 8,448 boxes at heights two through four with a nonlinear sum and a negative slab, checks the exact box moment, the forbidden pattern exclusion, 101 toggle representations and three sample size budgets. The classical discrepancy argument, conditioning, least-norm construction, probability estimates and geometric application are hand deductions. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-extension
python3 -B "$d/boxes.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Reach.lean")
```
