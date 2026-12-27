# Two cuts at the median of the first word

Here is a second proof of the assigned deterministic tail. It uses
two ordinary tape boundaries. If neither boundary balances the
first word, the contents of the interval between them, the exterior
input and its boundary traffic describe the entire first word.
The argument needs no location at which an individual bit is stored.

## The statement and the cut

Write $`m=2h\ge2`$, $`d=\lceil\log_2 m\rceil`$ and
$`L=\lceil\log_2(2d)\rceil`$. On a well-formed word
$`1^m0\,x\,y\,b`$ the required bit is

```math
 I_b(x,y)=\bigoplus_{i=0}^{m-1}x_i y_{\pi_b(i)},\quad
 \pi_0(i)=i,\quad
 \pi_1(j)=2j,\quad\pi_1(h+j)=2j+1\quad(0\le j\lt h).
```

Fix one deterministic finite control and alphabet, one two-way work
tape, a separate pausable one-way input with permanent marker,
and an arbitrary configuration depending only on $m$ just after
the delimiter advance. Set the work origin at this head position.
The machine must be correct for every continuation. There is no
clock, position sensor or reset. A step reads the two current symbols,
can change only the old work cell and moves each head by at most one.
Store an early verdict in the control and drain through the data and
selector to the marker with no work motion. This leaves the paid
count $`M_b`$ of unit work moves through halt unchanged, including
moves during input holds and on the marker.

Each ordinary symbol after the delimiter belongs to the step
advancing past it, at the **old** work position of that step. For a
given $`x,y`$ both continuations have identical histories through the
advance past the last bit of $y$. In particular the positions assigned
to all data bits agree. This is the use of determinism.

## A finite count of changes

Fix a boundary between work cells $k$ and $`k+1`$. Give each data bit
the side of its assigned position as its label. Write $A$ for the labels
of $x$ and $B$ for those of $y$. Define

```math
 F_b=\sum_{i=0}^{m-1}[A_i\ne B_{\pi_b(i)}],
 \qquad R=\sum_{j=0}^{h-1}[A_{2j}\ne A_{2j+1}],\qquad
 H=F_0+F_1+R.
```

On either run, $R$ is at most the number of crossings at $k$. Each
changed pair requires a crossing starting with the first advance
and ending just before the second, and the step intervals are disjoint.

For any labels, a count of ordered endpoints gives

```math
 \sum_{i,j\lt m}[A_i\ne A_j]\ \le\ 2^d d H.
```

To see this, take $t$ possible low parts and put
$`D_t(i)=\sum_{u=0}^{t-1}[A_i\ne A_{(ti+u)\bmod m}]`$,
$`D_t=\sum_{i=0}^{m-1}D_t(i)`$. For each $`j\lt h`$, the starts
$j$ and $`h+j`$ have the same successors $`2j,2j+1`$.
Among the four directed steps from these two starts the number
of changes is at most twice the following sum,

```math
 [A_j\ne B_{2j}]+[A_{h+j}\ne B_{2j+1}]
 +[B_{2j}\ne A_{2j}]+[B_{2j+1}\ne A_{2j+1}]
 +[A_{2j}\ne A_{2j+1}].
```

Indeed, compare each start with its own shuffle target, return by
the straight matching and change the target's last bit if needed.
Splitting $`2t`$ choices according to their leading bit leaves $t$
choices for the remainder. Each successor is used twice and each
directed step is used $t$ times. The triangle inequality gives

```math
 D_{2t}\le 2D_t+2tH,\quad D_1=0,\quad D_{2^d}\le 2^d d H.
```

For each start the first $m$ choices at the last level cover every
target by cyclic translation. This proves the endpoint count without
any power-of-two assumption on $m$. If each side contains between
$`m/4`$ and $`3m/4`$ first-word positions, every start disagrees
with at least $`m/4`$ targets. Since $`2^d\le 2m`$,

```math
 H\ge m/(8d),\qquad
 R\le m/(16d)\ \Longrightarrow\ \max(F_0,F_1)\ge m/(32d).
```

[Routes.lean](Routes.lean) checks the endpoint inequality and this
implication as `BitReview.routes` and `BitReview.cut`. It also
checks the parent's stronger estimate for labels of multiplicity
at most $`m/2`$ as `BitReview.light`.

## Two sparse boundaries

Let $`g\ge1`$ bits suffice per work symbol. Set

```math
 \eta=2^{-12},\quad w=\lfloor m/(64g)\rfloor,\quad
 r=\lfloor\eta m/(dL)\rfloor,\qquad a=\eta/(256g).
```

Call the pair fast when $`\max(M_0,M_1)\lt a m^2/(dL)`$.
For sufficiently large $m$,

```math
 M_0+M_1\lt w(r+1)
```

on such a pair, by $`w\ge m/(128g)`$. Take $p$ to be the lower
median of the $m$ assigned work positions for $x$, with repetitions.
Among the $w$ boundaries indexed by $`p-w,\ldots,p-1`$, one
boundary $`k_-`$ has at most $r$ crossings **in sum** on the two
runs. The same is true for some $`k_+`$ among $`p,\ldots,p+w-1`$.
Otherwise one of the two ranges already costs $`w(r+1)`$ moves.
All these indices have absolute value at most $`2m^2`$ for fast
pairs.

At most half of the $x$ advances are to the left of the first
boundary and at least half are to the left of the second.
Call a boundary balanced when its left count lies in
$`[m/4,3m/4]`$. Either one of these boundaries is balanced,
or the interval $`J=\{k_-+1,\ldots,k_+\}`$ contains strictly
more than half of the $x$ advances and at most $`2w`$ cells.

## An interval with more than half of the first word

Stop just after advancing past $x$ and exclude the unseen next
input symbol from the configuration. This configuration is injective
in $x$. If two different words led to the same one, take selector
zero and a unit vector $y$ at a differing position. The continuations
would give the same answer, violating exactness. In particular an
early answer followed by draining cannot invalidate injectivity.

For every $x$ occurring in this case with some $y$, select one
witness interval. The following description determines that
configuration for fixed $m$ and common preparation.

1. Store both boundaries and the ordered crossings of either
   boundary up through the advance past $x$. Include the boundary,
   direction, control after crossing, number of bits already consumed
   and exposed symbol. Use a placeholder if the last advance has
   just exposed $y$. There are at most $`2r`$ entries.
2. The count ranges between crossings and the known starting position
   specify exactly which bits advanced outside $J$. Store those bits
   in order. They number less than $`m/2`$.
3. Store the contents of $J$ after the last step, the final control
   and the relative work position at this cut.

To check uniqueness, compare any two executions with these fields.
Each exterior visit starts from the common initial data or has the
same entry state, landing position and cursor. Its advances use the
same exterior bits. If it sees a held bit advanced later inside $J$,
that symbol agrees by the crossing field. An exterior visit ending
at the final advance cannot yet have read $y$. A step departing from
the exterior writes there before it leaves, and no step starting in
$J$ can write an exterior cell. Induction on exterior visits therefore
fixes the exterior contents, including all cells never scanned. The
recorded interior and terminal fields finish the reconstruction.
No elapsed time, earlier tape description or bit of $y$ is needed.

Use fixed-length fields and pad the variable lists to their maxima,
including their counts. The number of bits is at most

```math
 m/2+2wg+O_M((r+1)d)\le 3m/4
```

eventually, since $`rd=O(m/L)=o(m)`$. Injectivity bounds the number
of possible first words by $`2^{3m/4}`$. Under uniform data the total
probability of this case is at most $`2^{-m/4}`$, regardless of which
$y$ furnished the boundaries.

## A balanced boundary

For each fast pair in this case, at one of the sparse boundaries
there is a selector $b$ with $`F_b\ge m/(32d)`$. The selector
is allowed to depend on the pair. Record that boundary and selector,
the answer, and the number and sequence of crossings for **that**
run through halt. At each crossing save direction, control, input
cursor and currently exposed symbol after the transition. The marker
is one of the possible symbols. The landing position is determined.
Every crossing ends a visit. A last visit through halt is allowed
to be empty. The control field distinguishes a halting transition.

Here is an explicit encoding that avoids a full cursor price per
crossing. Take successive differences from the initial count zero.
For each difference send its quotient by $`dL`$ in unary with a stop
bit and its remainder in $`\lceil\log_2(dL)\rceil\le 2L`$ bits.
All differences are nonnegative with sum at most $`2m+1`$, even
with repeated crossings during one pause. The record length is at
most

```math
 2rL+(2m+1)/(dL)+O_M(r+d)\le m/(512d)
```

for sufficiently large $m$. The first term is at most
$`m/(2048d)`$ and the other terms are $`o(m/d)`$. The header
includes the signed boundary in the stated polynomial range.
Consequently fewer than $`2^{1+m/(512d)}`$ strings suffice over
all the possible adaptive choices.

Fix one such record. The relative start, crossing order and cursor
counts determine the sets of left and right data positions. Choose
the left data of any realizing input and the right data of any other.
The result has the recorded answer. In fact one can replay the
visits from the corresponding sides in order. At each visit the
entering control, cursor and work head match, and the current side's
cells agree with their donor after its previous visit. Every departure
writes only the old side. A visit consuming $`[i,j)`$ sees only that
interval and possibly position $j$. The exit field fixes the latter
symbol, even across a chain of empty visits until the symbol advances.
At halt the normalized run has reached the marker. The selector and
header are fixed and there is no elapsed-time test. These observations
also cover a crossing coincident with an input advance, including
the last, and all motion on the marker.

Write $`f=F_b`$. Order the $f$ split matching edges and denote their
endpoint bits on the two sides by $u$ and $v$. Distinct edges use
disjoint bits because $`\pi_b`$ is a permutation. Let $P$ and $Q$
be the two sets of projected endpoint patterns from realizing inputs.
Choose one full side assignment for each pattern. On the resulting
rectangle the answer is a constant of the form

```math
 u\cdot v+\alpha(u)+\beta(v)\qquad\text{over }\mathbb F_2 .
```

Here internal edges give the one-sided functions. Adding the four
corners for $`u,u_0\in P`$ and $`v,v_0\in Q`$ gives
$`(u+u_0)\cdot(v+v_0)=0`$. Thus the two spans of translated
patterns are orthogonal. Their dimensions sum to at most $f$,
so $`|P||Q|\le 2^f`$. The other $`2m-2f`$ bits may be left
free for counting. At most $`2^{2m-f}`$ pairs realize this record.

## Combining the exceptional sets

Use the original uniform denominator $`2^{2m}`$ throughout. Neither a
median location nor a record has to be fixed in advance. Every fast
pair was covered by at least one of the two cases. Therefore

```math
 \Pr_{x,y}\!\left[\max(M_0,M_1)\lt a m^2/(dL)\right]
 \le 2^{-m/4}+2^{1+m/(512d)-m/(32d)}
 \le 2^{-m/(64d)}
```

for all sufficiently large even $m$. The threshold for sufficiently
large depends only on the fixed machine. The estimate is uniform
in the preparation, which is shared across all continuations.
The maximum is essential to this argument. The two deterministic
runs use the same data positions before the selector, and the larger
cost is paid on one actual input.
