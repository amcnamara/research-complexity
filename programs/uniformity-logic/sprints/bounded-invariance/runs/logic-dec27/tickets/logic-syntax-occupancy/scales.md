# How often must expensive widths occur?

The [consecutive gains](chains.md) can all be concentrated at one
width. A sublogarithmic budget and unbounded span would require a
different phenomenon. On **every** ray of shortest prefixes, large
multiplicities would have to occur at many distinct spans. This
gives a logarithmic lower bound even allowing unrestricted behavior
at a sparse set of exceptional widths.

Take the model of [walks.md](walks.md). Fix any positive factor
length $k$. Below, a placement is rich if *each* half-open gap
contains all binary words of length $k$. This is a test for
necessary occurrences. We assume nothing about omitted factors.

## Quantitative statement

Suppose span is unbounded and take an infinite
[shortest ray](projection.md). Let $m$ be large,
$`n=\lfloor\log_2 m\rfloor`$, and $p$ the number of requests in its
first $m$ instructions. In particular $`p\le P(m)`$, by using that
prefix on a word of length $m$. Let $q$ be the number of controls.

There are constants $`C,B,L_0,\eta\gt0`$ depending only on the
machine, cap allowance and $k$. Take integer $`L\ge L_0`$ and put

```math
A=\lceil\log_2(n+1)\rceil+B,\qquad
R(a)=\eta\, 2^a/(a+1)^2 .
```

Use integer $B$. For all but at most $C(L+1)(p+1)$ integers
$`d\in[1,n]`$ there is a span $g$ with

```math
L\le a=d-g\le A . \qquad (1)
```

At this span the following hold together.

1. Before time $`2^d`$, a single component stretch of the ray
   contains at least $`2^g R(a)`$ rich cuts at span $g$.
   They can be taken with a common physical order. At each of
   these cuts at least $R(a)$ distinct rich middle placements
   have the **same control and closed word** on this stretch.
2. For one such group of placements there is an actual
   continuation to a sensitive instruction, common in the
   sense of [sites.md](sites.md), giving at least $R(a)$
   distinct middle placements at **one** control and closed
   word of span $g'$ with $`|g'-g|\le8q`$. These new placements
   have both gaps at least $R(a)$. They are reachable at
   length $m$ and may use different words of that length.
   The common *new* window need not itself be rich.

When $`L\gt A`$ the exception bound must cover the full range.
The nonvacuous use is with $L$ smaller than $A$ and
$(L+1)(p+1)$ small compared with $n$.

## Proof

Work wholly within the first $m$ instructions. There are
$`O_A(p+1)`$ boundaries of request-free component stretches,
including the ends of the bounded left-marker part and
the individual requests. In estimates, the subscript on
$`O_A`$ denotes dependence on the machine and fixed parameters,
independent of $`m,d,L`$ and the upper cutoff $A$ in (1).

Choose a large fixed integer $c$. Discard $`d\gt n-2`$,
$`d\le L+c`$, and every further $d$ for which

```math
[s,e)=[2^{d-L-c},2^d)
```

is not contained in one stretch. One boundary at positive
time spoils at most $L+c+2$ choices of $d$, by taking
logarithms. This gives the exceptional count in the statement.
The estimates of the parent apply to **truncated** stretches.
They need only a walk in the component through the indicated
cuts.

By [the nonpositive count](projection.md#count-only-the-nonpositive-orders)
we have $`e\le C_0(s+1+N)`$ with $N$ the number of cuts in
nonpositive orders. Taking $c$ large leaves $`N\ge c_0 2^d`$
for fixed $`c_0\gt0`$. In each such order, cycle deletion bounds
the current span by $`\lceil\log_2(s+2)\rceil+b+8q`$ for cap
allowance $b$. By increasing $c$ this is at most $d-L$.

We give the discards explicitly. Their total will be smaller
than $`c_0 2^d/2`$.

* All spans $`g\lt d-A`$ together cost at most
  $`O_A((n+1)2^{d-A})`$ by simplicity, since span $g$ gives
  at most $`6q(g+1)2^{g+1}`$ records. Choose $B$ large.
* At each remaining span, all nonrich placements cost
  $`O_{A,k}(2^g)`$. At smaller gap $h$ there are at most two
  placements in an order. For a missing word of length $k$,
  disjoint blocks give fraction at most
  $`(1-2^{-k})^{\lfloor h/k\rfloor}`$ on that side. Sum over
  both sides, all words and $h$. The total cost over all
  spans is $`O_{A,k}(2^{d-L})`$.
* For each nonpositive order and span let $z$ be its last
  cut in the truncated stretch. Group rich cuts at that
  order and span by control and closed word. Drop a group if
  from none of its members is there a sensitive instruction
  for the middle name by $z$ on the ray. The group is then
  inside the terminal interval ignoring that name through
  $z$. The [terminal estimate](sites.md#the-part-after-the-last-use)
  costs $`O_A(2^g+d+1)`$ **for all such groups** at this span and
  order. It also applies with only rich members in a group.
  The total is $`O_A(2^{d-L}+(d+1)^2)`$. Bounded spans may be
  dropped entirely at constant cost.
* Drop further groups with fewer than $8R(d-g)$ rich
  positions. The number of keys per span is at most
  $`6q2^{g+1}`$, hence the total cost is bounded by

```math
96q\,\eta\,2^d\sum_{a\ge L}(a+1)^{-2}.
```

Take $`\eta`$ small and then $`L_0`$ large. The polynomial cost
is harmless since $`d\gt L+c`$. Distinct members within one
key have distinct middle offsets by simplicity.

A positive fraction of $`2^d`$ cuts remain. If every remaining
span and order had fewer than $`2^g R(d-g)`$ of them, their sum
would be at most $`6\eta\,2^d\sum_{a\ge L}(a+1)^{-2}`$. Choose
$`\eta`$ small enough to exclude that as well. This proves
part 1.

Take any surviving group at this span and order. Replay up
to the first sensitive instruction from the selected member,
as in [the transfer argument](sites.md#transfer-to-the-first-use-of-a-bit).
At that instruction the signed distance of the old extreme
names is between $g-8q$ and $g+8q$. For the upper bound
delete cycles on the way **from** the selected member, and
for the lower bound delete cycles on the way **to** $z$.
In each replay the two readings and their intervening word
are common, and all middle offsets undergo the same translation.

The histories fit length $`2e\le m`$. Consequently the new
span including the third name is at most $`d+O_A(1)`$ on
each copy. At most $`2a+O_A(1)`$ translated offsets are outside
the two common endpoints. At most another $`2\lceil R(a)\rceil`$
are within distance less than $R(a)$ of either endpoint.
For sufficiently large $`L_0`$ these losses leave at least
$R(a)$ positions, since $R(a)/a$ tends to infinity. The
remaining full span is the common separation $g'$. This
proves part 2. The first-use comparison does not require a
request at that instruction.

## Distinct spans and sparse exceptions

The two conclusions come with a common location estimate.
A fixed span $g$ can cover at most $A-L+1$ integers $d$ in (1),
or at most $A-L+1+16q$ if one counts by the sensitive span
$g'$ instead. In particular the lower limit on the number of
distinct spans is meaningful even when one chooses the most
favorable placements and histories separately at each width.

* If $`p=o(n)`$ along any sequence, choose $`L\to\infty`$ slowly
  with $`(L+1)(p+1)=o(n)`$ and $`L=o(\log n)`$. At least
  $`(1-o(1))n/\log_2 n`$ **different** spans in $`[0,n]`$ must
  have the property of part 1 with multiplicities tending
  uniformly to infinity. The same lower bound holds separately
  for the sensitive spans in part 2. Increase $`L_0`$ past
  $8q$ to keep $`g'\le n`$. All these claims are on a common
  shortest ray for part 1.
* For any fixed $K$, let $`E_K`$ consist of spans where
  **some** control and closed word admit more than $K$
  reachable sensitive middle positions in the sense of
  [sites.md](sites.md), allowing any length. If for some
  $`\epsilon\gt0`$ and all large $n$

```math
|E_K\cap[0,n]|\le(1-\epsilon)n/\log_2 n ,
```

  then unbounded span forces $`\Omega_A(\log m)`$ requests
  at every sufficiently large length. Otherwise take a
  subsequence with $`P(m)=o(n)`$ and apply the first item.
  One can use the same test with $`E_K`$ defined by the existence
  of a shortest prefix with more than $`K2^g`$ visits to span
  $g$. For example, [route bounds](hubs.md) can enforce the
  visit bound off the exceptional spans. No uniform bound at
  the exceptional spans is needed.
* If $`p=O(n/\log n)`$, choose $`L=\lfloor\alpha\log_2 n\rfloor`$
  for a small fixed $`\alpha\gt0`$ depending on that upper bound
  and on $C$. At least half the $d$ survive. Thus at least
  $`\Omega_A(n/\log n)`$ distinct widths must support polynomial
  multiplicities, at least $`n^{\alpha/2}`$ for large $n$, by
  the formula for $R$. This applies both to normalized visits
  and to the number of sensitive placements.

These conditions impose no positive-density requirement on
the widths themselves. They show why even arbitrarily many
consecutive large gains at a sparse set of optional widths
do not settle the comparison.
