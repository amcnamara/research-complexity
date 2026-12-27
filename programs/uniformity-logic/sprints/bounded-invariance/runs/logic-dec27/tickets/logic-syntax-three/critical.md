# Two estimates for the unit bound

These strengthen [the dyadic argument](doubling.md) and
[the matching estimate](matching.md). Both estimates are used in
[the three-head proof](unit.md). Logarithms denoted by $`\ln`$ are
natural.

## A. Preserve the exponential rate at a linear horizon

Take a finite strongly connected graph $F$ with integer edge weights
and a positive cycle. Edges may each consume zero or one specified
bit on each of two streams. Multiple edges and free choices are allowed.
Given two independent infinite fair strings, any path must consume
their prefixes exactly. Choice of path can use the entire strings.

Let $`p_s(j,N)`$ be the probability that some path from $s$ of length
at most $N$ has weight at least the positive integer $j$. Put

```math
p(j)=\max_s\sup_N p_s(j,N),\qquad
\lambda=\liminf_{j\to\infty}\frac{-\ln p(j)}{j}.
```

Then $`0\le\lambda\lt\infty`$. Repetitions of a positive cycle prescribe
at most a constant times $j$ bits. For **any** $`\eta\gt0`$ there is
a finite constant $C$ such that for all sufficiently large $j$ and
**all** $s$,

```math
p_s(j,\lceil Cj\rceil)\ge e^{-(\lambda+\eta)j},
\qquad
p(j)\le e^{-\max(0,\lambda-\eta)j}. \qquad (A)
```

The upper bound follows from the liminf. The lower bound needs some
care because prescribing a single path could cost far more than this,
and a successful endpoint need not be a stopping time.

### Joining two successes

On a finite product of two independent strings let $E$ have probability
$`p\gt0`$. If the conditional probability of $E$ reaches $`a\gt0`$ on some
pair of prefixes, the probability of that happening is at most

```math
p(1+\ln(1/p))/a.
```

Indeed, fix the whole first string. The maximum $Z$ over prefixes
of the second has $`\Pr(Z\ge t)\le p/t`$ after averaging, by summing
over disjoint first crossing prefixes. Integration from zero to one
using also the bound one gives $`\mathbb E Z\le p(1+\ln(1/p))`$.
Fix the whole second string and take conditional averages of $Z$
over the first string given successively longer prefixes. At length
$i$ this dominates the conditional probability of $E$ at $i$ and
**any** second prefix length, by independence and the definition of
$Z$. The first crossing bound for these averages gives the claim.
The zero case is immediate.

Suppose an event of probability $`e^{-u}`$ asserts there is a path from
one fixed vertex to another satisfying given gain and length bounds.
Suppose a second such event from the latter vertex has probability
$`e^{-v}`$. Require a concatenation, with the two sets of bounds on
the respective pieces. Its probability $`e^{-w}`$ satisfies

```math
w\le u+v+\ln(1+w)\le u+v+\ln(3+2u+2v). \qquad (2)
```

For each prefix pair certifying the first path, the conditional
probability of the combined event is at least $`e^{-v}`$ because the
unread streams at that **fixed** pair of lengths are fresh. The
rectangle estimate gives the first inequality. Positivity follows
also by concatenating a pair of fixed witnesses. All events here
have finite horizons. Use $`\ln(1+w)\le1+w/2`$ to obtain the second
inequality. The estimate still applies if the target event is enlarged
to require only the summed gain and length bounds.

### From a good subsequence to all targets

Along a sequence $`L\to\infty`$ attaining the liminf, choose a starting
vertex and finite horizon retaining at least $p(L)/2$. Fix an ending
vertex retaining at least a $`1/|F|`$ fraction of this, where $`|F|`$
counts vertices. Close back to the start by a fixed path with bounded
weight loss and bounded negative log probability, uniformly over
the finitely many vertex pairs. By (2) there are return events
of gain at least $`J=L-O_F(1)`$ within some finite $N$ whose costs
$`u_0`$, measured in negative log probability, satisfy

```math
u_0\le (\lambda+o(1))J.
```

In particular the cost of closure, beyond the fixed choice losses,
is only $`O_F(\ln(L+2))`$. Take $J$ integral by bounding the weight loss
by an integer. The horizon $N$ may be very large.

Write $`u_i`$ for the cost of a return from this same vertex with
gain at least $`2^iJ`$ within $`2^iN`$ steps. By (2),

```math
u_{i+1}\le 2u_i+\ln(3+4u_i),\qquad
1+u_{i+1}\le4(1+u_i).
```

The second bound also follows directly from the first inequality in
(2). Divide by $`2^{i+1}`$ and sum the first recurrence, using
$`3+4u_i\le4^{i+1}(1+u_0)`$. Thus simultaneously for all $i$,

```math
u_i/2^i\le u_0+\ln(1+u_0)+2\ln 4 .
```

Choose one sufficiently large $J$ so the right side is at most
$`(\lambda+\eta/4)J`$. Fix a large integer $M$ with
$`(1+1/M)(\lambda+\eta/4)\lt\lambda+\eta/2`$.
For any sufficiently large target $j$, choose $i$ with
$`M\le j/(2^iJ)\lt 2M`$ and let $`l=\lceil j/(2^iJ)\rceil`$.
Join $l$ returns at scale $i$. This uses at most
$(1+1/M)jN/J$ steps. By (2) the cost is at most

```math
l u_i + O_M(\ln(j+2))\le
(1+1/M)(\lambda+\eta/4)j+O_M(\ln(j+2)).
```

There are at most $2M$ pieces, each having cost $`O_F(j)`$ with the
chosen constants, so induction in (2) gives the indicated overhead.
Prepend a fixed path from any required start, increasing the target
by the bounded loss. Such a prescribed prefix has constant probability
and leaves fresh independent bits. The remaining margin in the exponent
absorbs these constants, proving (A).

## B. Linear dependence on the mass of a forbidden set

Let two independent fair bit strings supply prefixes of lengths
$`x,y\in\{0,\ldots,n\}`$ followed by at least $B$ bits each, $`B\ge1`$.
At each cell a rule using just these two prefixes may mark the cell
and prescribe a forbidden set of pairs of next $B$-bit words of
relative size at least $`p\gt0`$. A hit realizes **some** pair in that
set. A matching uses distinct $x$ and distinct $y$ throughout.
For any integer $`r\ge1`$,

```math
\begin{aligned}
&\Pr(\text{no hit and a marked matching of size at least }r)\\[0pt]
&\quad\le 2B^2(B+1)
\exp\left(-\frac{p}{4(B+1)}
\left\lfloor\frac{r}{4B^2(B+1)}\right\rfloor\right).
\end{aligned} \qquad (B)
```

In particular the exponent uses $p$ to the **first** power.
The matching itself can depend on the whole input.

First restrict the prefix lengths to one residue pair modulo $B$.
Condition on the two initial remainders, and let the subsequent
disjoint blocks be letters in alphabets of size $`2^B`$. The mark in a
column $x$ and row $y$ is known before either of its letters is read,
given both earlier prefixes.

At a mark, for each row letter measure the fraction of column letters
it forbids. Group positive fractions into $B+1$ classes
$`[2^{-i},2^{1-i})`$, $`0\le i\le B`$. Some class contributes at least
$p/(B+1)$ to the mean. Assign the mark to one such class deterministically
from the prefixes. For fixed $i$, retain only these marks. At each
retained mark at least a fraction $`\alpha`$ of row letters are in its
chosen class, and each of these good letters forbids at least a
fraction $`\beta`$ of column letters, where

```math
\alpha=\frac{p2^{i-1}}{B+1},\qquad
\beta=2^{-i-1},\qquad \alpha\beta=\frac{p}{4(B+1)}.
```

Empty classes can be ignored. In classes with marks $`\alpha\le1`$
and $`\beta\le1/2`$.

Fix the column string and expose the row string in order. On each
row with a retained mark in a still unreserved column, try the first
such column. Reserve it if the row letter is good at that mark. Take
factor $`(1-\beta)/(1-\alpha\beta)`$ on reservation, $`1/(1-\alpha\beta)`$
on any other trial, and one when there is no trial. Each factor has
conditional mean at most one. The product has mean at most one.

Separately, fix the row string and expose the column string in order.
At a column with some retained mark having a good realized row letter,
choose the first such mark. Take factor zero on a hit there, otherwise
$`1/(1-\beta)`$. Use one in all other columns. Again the product has
mean at most one. Neither scan conditions on the results of the other.

If there is no hit, the two products multiplied together are at least
$`(1-\alpha\beta)^{-a}`$, where $a$ counts trials. Indeed each reserved
column earns a factor $`1/(1-\beta)`$ in the second scan. The tried
rows and reserved columns cover all retained marks, so a matching
of size $4t$ requires $`a\ge2t`$. One product must then reach
$`(1-\alpha\beta)^{-t}`$. The sum of the two upper tail bounds is at
most $`2(1-\alpha\beta)^t`$. Finally one residue pair and one class
contain at least $`r/(B^2(B+1))`$ edges of the given matching. Sum the
bounds over the choices to obtain (B).

## Formal checks and their scope

[Prefixes.lean](Prefixes.lean) proves a dyadic version of the rectangle
bound used in (A). With $`A=2^n`$ strings on each side, `f` and `G`
are indicators of $E$ and a set of pairs each admitting a certifying
prefix rectangle. The scaled average `avg` counts completions, doubling
once per exposed bit. The argument of `box` is $A$ times the indicator,
so a rectangle threshold $t$ represents conditional probability $`t/A^3`$.
If $`2^m\Pr(E)\ge1`$, `PrefixMax.two_prefixes` proves

```math
(t/A^3)\Pr(G)\le (1+2m)\Pr(E).
```

It counts over both finite strings and permits a different certifying
rectangle at every pair. Equal horizons suffice by padding with unused
bits. Taking $`m=\lceil\log_2(1/\Pr(E))\rceil`$ gives the same logarithmic
loss up to constants. The sharper integral formula above, its application
to path events and the rate argument are by hand.

[Exposure.lean](Exposure.lean) verifies the two score estimates in (B)
given the letter counts and the cover inequalities. Use an alphabet
of $k$ letters, allowing a dummy doubling to make $`\beta k`$ an integer.
Take $`r_0=\lceil\alpha k\rceil`$ and $`c=k-\beta k`$. Then
$`L=k^2-r_0(k-c)`$ and the baseline integer weight per step is $Lc$.
The row miss, reservation and nonzero column factors in these units
are $`k^2 c,k c^2,k L`$, using $`r_0/k`$ in place of $`\alpha`$.
`PrefixPairs.dense_factors` bounds the local sums and checks the
pairing identity. `score_bound` gives the large score implication,
and `tail_bound` counts paths above a threshold given the local sums.
Pad a shorter scan by inert slots. The choices of classes, scans,
cover argument and application to machine paths are by hand. Neither
file formalizes the entire synchronization theorem.
