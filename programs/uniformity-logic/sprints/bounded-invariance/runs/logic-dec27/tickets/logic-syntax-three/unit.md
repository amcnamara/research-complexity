# Three one-way binary heads at the unit logarithm

**Candidate theorem for independent review under `syntax`.** Let $A$ be a
fixed deterministic finite control with three named heads, all starting
at the left marker of one binary word of length $m$. Each instruction
reads their three symbols and simultaneously moves each head zero or one
step to the right, clipped at the right marker. There is no position,
order or coincidence observation. Let $G(m)$ be the maximum span
(largest minus smallest position) on **all** words of that length at
**all** cuts, including markers, halting and rejecting moves and loops.

For every fixed nonnegative integer $b$,

```math
\left(\forall m,\quad G(m)\le \lceil\log_2(m+2)\rceil+b\right)
\quad\Longrightarrow\quad \sup_m G(m)\lt\infty .
```

In particular the answer is the same at $`b=0`$. The proof uses
[relative replay](windows.md), the [single-placement estimate](placements.md)
and [two estimates for independent streams](critical.md). It supersedes
the partial bounds earlier in this ticket. It does not use the stronger
two-head rate theorem or assume the middle head has a fixed speed.

### Why the extra position is costly

At span $g$ the middle offset costs a factor of order $g$ in the raw
configuration count. Merely prescribing one short route to a larger
span loses too much when that route needs many specific old bits.
We instead use **all** routes to a chosen gain $j$. Their probability
on two independent old streams does two jobs. A lower bound makes it
unlikely that many returns to the same span all miss the gain. An
upper bound limits the number of **starting** windows that can realize
the gain at all. Those windows must also start at least $j$ below the
cap. This last saving in window size is multiplied by the probability
saving.

## A simple path and a global ceiling

Assume the displayed cap and unbounded span. Use positions zero and
$m+1$ for the markers. Before a first hit of positive span $g$ no
head can have been at the right marker, since from that time the
maximum is fixed and the minimum never decreases. On an instruction
first reaching $g$, even an arrival at that marker into a halt can
instead land on a bit. The move used only the previous symbols.
We may thus work with the relative graph offering bits at every
fresh position. The record consists of the control, the named offsets
above the minimum and the whole closed interval of symbols. Every
finite path is realized by a word through the furthest reached bit.
Intervals retain their common part and all positions move forward,
including when names exchange order.

Use the infinite simple path from [placements.md](placements.md).
Recall its choice. At a vertex record the set of ordered pairs of
names with signed difference unbounded above on descendants. Choose
a reachable vertex with minimal nonempty such set and follow an
infinite simple path of descendants with nonempty set. There are
infinitely many, since finitely many would have only finitely many
exits to bounded descendants. Finite branching then gives the path.
The set is constant on the path. Its spans tend to infinity by
simplicity. Each head tends to infinity as well, since a head
bounded by $z$ would realize arbitrarily large spans $g$ on prefixes
of length at most $g+z$, contrary to the cap.

We will use this consequence of the single-placement estimate. For
each fixed $`R_0`$, among the first $`2^d`$ cuts the number with smaller
sorted adjacent gap below $`R_0`$ is $`o(2^d)`$. To see it, there are only
$`O(R_0)`$ placements per span in this set. Below $d-H$ count all their
contents for at most $`O_A(R_0 2^{d-H})`$ cuts. For fixed $H$ and the
remaining levels through $d+b+1$, each such placement at span $g$
occurs $`o(2^g)`$ times by the estimate there with time constant $`2^H+1`$.
Then take $H$ large. This reasoning is unaffected by discarding a
fixed initial part of the path. The single-placement estimate groups
heads at bounded distances on one stream and uses that returns to the
same **named** placement translate every head equally. It needs no
restriction on intermediate orders.

Project the path on bits to a finite graph with vertices the control
and the three current bits. Retain stationary symbols and supply new
bits independently at moving heads. Discard a fixed prefix so that
the projection stays in one strongly connected component $F$.
Write $a$ for the length of a fixed realizing prefix to this new
start, $q$ for the number of control states, and set

```math
T=2^d,\qquad D=d+b+1 .
```

From any of the first $T$ cuts, any continuation on bits of at most
$D$ instructions has span at most $D$, for all sufficiently large $d$.
Indeed the length through the furthest bit plus two is at most
$`a+T+D+2\le 2^{d+1}`$. This ceiling applies also to alternative
continuations obtained by changing the fresh suffix.

## Count the advances of the median

The median of the three positions is nondecreasing with increments at
most one, even through ties and order exchanges. At least
$`\lfloor T/q\rfloor`$ of the first $T$ instructions move some head,
since $q$ consecutive instructions fixing all positions would repeat
a vertex on the simple path. The sum of positions differs from three
times the median by at most the span. Thus for large $d$ at least
$T/(4q)$ instructions advance the median. We count them by their
predecessor cuts.

Fix a sorted order $`U,V,W`$ of the names and a power of two $R$.
We consider median advances in this order with smaller adjacent gap
in $`[R,2R)`$. Take $R$ large, with $`2R\le D`$ since otherwise the
range is empty. The graph $F$ must have a positive cycle for the
weight

```math
\text{advance of }W-\text{advance of }U
```

if the order occurs at arbitrarily large spans. Otherwise cycle
erasure bounds this signed difference throughout the suffix, so the
order can be ignored above a fixed scale. There are only six orders.

Treat the new symbols at $`U,V`$ as prescribed by two independent fair
streams and those at $W$ as free choices. This gives exactly the
weighted graph of [estimate (A)](critical.md). Write $`\lambda`$ for
its finite nonnegative rate. Choose $`h\gt0`$ so that

```math
h\lambda\lt1\lt h(\lambda+\ln 2).
```

This is possible also at zero rate. Choose sufficiently small
$`\eta,\epsilon\gt0`$ such that, putting $`\rho=\max(0,\lambda-\eta)`$,

```math
h(\lambda+\eta)\lt1-2\epsilon,\qquad
h(\rho+\ln 2)\gt1. \qquad (1)
```

Take

```math
j=\lceil h\ln R\rceil,\quad B=\lceil Cj\rceil,\quad
n=\lfloor R/4\rfloor,\quad J=\lceil 4\log_2 R\rceil ,
```

where $`C\ge1`$ is from (A). For large $R$ we have $`n+B\lt R`$.

### Retain starts with many returns at exactly the same span

There are at most $`O_A(R2^{D-J})`$ cuts of this scale with span below
$D-J$. This uses at most $O(R)$ placements per span, $q$ controls
and $`2^{g+1}`$ bit contents at span $g$. Partition the $T$ instructions
into consecutive blocks of length $n$ with a possible shorter last
one. At each span $`g\in[D-J,D]`$ in each block separately discard the
last $`\lceil R^{1-\epsilon}\rceil`$ of the median advances being counted,
or all of them if fewer. This discards at most

```math
O_A(T R^{-\epsilon}\log R)
```

advances at this scale. **Every** remaining start has at least
$`R^{1-\epsilon}`$ later median advances of this same span in its block.
We will count all those starts individually. Charging a full block
to one start would lose the required power of $R$.

## Test two old prefixes at a retained start

At a retained start fix the placement, control and three current bits.
In counting possible contents, the following $n+B$ bits strictly after
each of $`U,V`$ are independent uniform strings $`X,Y`$. They are disjoint
old portions of the closed interval, since both adjacent gaps are at
least $R$. For $n+B$ instructions the order cannot change and neither
old head can reach the next head's initial position. The bits strictly
after $W$ may be chosen freely. This observation applies to every
alternative path below, with no assumptions on the actual run outside
this short segment.

For each $`0\le x,y\le n`$ mark the cell if a path in $F$ of at most
$n$ instructions from the current vertex advances $`U,V,W`$ respectively
$`x,y,x`$ times, using exactly the two old prefixes of lengths $`x,y`$
and arbitrary new leader bits. Such a path has weight zero. Select
one deterministically from these prefixes alone. Stationary symbols
are retained throughout. Every indicated later return of the same
span supplies such a mark, because the two extremes have equal net
advance and the actual projection stays in $F$.

At a mark prescribe the **entire set** of next $B$-bit pairs that
allow a gain at least $j$ within $B$ instructions in $F$ from the
chosen endpoint. By (A) each set has relative size at least

```math
p=e^{-(\lambda+\eta)j}.
```

A hit means the old strings actually realize one of these continuations.
The selected prefix path and that continuation can then be realized
together by supplying their fresh bits at $W$. In particular any hit
at this start implies **both**

* $`g+j\le D`$, by the all-input ceiling, and
* from the original vertex the two old strings permit gain at least
  $j$ on a path of at most $n+B$ steps in $F$, because the first
  part had weight zero.

The second event has fraction at most $`e^{-\rho j}`$ among possible
old strings by the **upper** half of (A). This bound is taken just
once at the original start. It does not sum over possible marks.
A gain on a terminal move is charged just as any other gain.

### Distinct prefix indices

The actual later median advances have distinct $y$ since $V$ supplies
the advancing position. When several have the same $x$, both $U$ and
$W$ have fixed positions between the first and last of them. This
follows from monotonicity and the exact same span at the ends. The
only possible advances between those cuts are by $V$.

Except for an $`O_A(R^{-5})`$ fraction of the possible old strings, no
such scan can make $`s=\lceil H_q\log_2 R\rceil`$ solo advances within
this block and still admit eventual release, for a sufficiently large
constant $`H_q`$. To verify the estimate, fix parked symbols and the
initial control and middle bit of a scan. Until some other head moves
there are at most $2q$ control and middle-bit pairs. From any such
pair admitting release on some stream a simple path can force release
within $2q+1$ instructions, hence before $2q+1$ further solo advances.
Thus in each next group of $2q+1$ new middle bits the fraction permitting
that many solo advances and still allowing eventual release is at most
$`1-2^{-(2q+1)}`$. If release is impossible the fraction is zero.
Iterate on the fresh bits and sum over the fixed finite initial
choices and at most $n+1$ possible starting indices with room for
$s$ advances. This proves the estimate. On the actual path release
is necessary because all heads tend to infinity. No independent
symbol is charged for a stay.

Outside this exceptional set, selecting one later advance per distinct
$x$ gives a marked matching of size at least

```math
r=\lfloor R^{1-\epsilon}/(s+1)\rfloor.
```

By [estimate (B)](critical.md), the fraction with such a matching
and **no** hit is at most

```math
2B^2(B+1)\exp\left(-\frac{p}{4(B+1)}
\left\lfloor\frac{r}{4B^2(B+1)}\right\rfloor\right)
=O_A(R^{-5}).
```

Indeed $`B,s=O_A(\log R)`$ and $pr$ grows at least as a constant times
$`R^\epsilon/\log R`$ by (1). Neither the selected matching nor the
actual leader choices need to be independent of the old strings.

## Sum the two savings

For each placement at each span $g$, after fixing the vertex, the
fraction of possible intervals at retained starts is at most

```math
O_A(R^{-5})+\mathbf1_{\{g\le D-j\}} e^{-\rho j}.
```

We count configurations on a simple path, so each is used at most once.
Summing the geometric series in $`2^g`$ and allowing $O(R)$ placements
per level gives at most

```math
\begin{aligned}
O_A(R^{-4}2^D + R2^{D-j}e^{-\rho j})
&=O_A\left(2^D\left[R^{-4}+R e^{-(\rho+\ln 2)j}\right]\right)\\[0pt]
&=O_A\left(2^D\left[R^{-4}+R^{1-h(\rho+\ln 2)}\right]\right)
\end{aligned}
```

retained starts in this order and scale. The last exponent is strictly
negative by (1). The discarded cuts and advances, divided by $T$, cost
$`O_A(R^{-3}+R^{-\epsilon}\log R)`$, with fixed $b$ absorbed in the
constants. All these bounds are summable over powers of two.

Take the lower scale $`R_0`$ sufficiently large to make the combined
tails for the six orders smaller than $T/(8q)$ in count. The cuts
below this fixed scale contribute $o(T)$ by the single-placement
estimate. This contradicts the median advance lower bound. The theorem
follows.

## Even an infinite subsequence suffices

In fact if $G$ is unbounded then
$`G(m)-\log_2(m+2)\to+\infty`$. Suppose instead there are arbitrarily
large $m$ with $`G(m)\le\lceil\log_2(m+2)\rceil+b`$ for one fixed $b$.
For each use $`d=\lfloor\log_2(m+2)\rfloor-2`$, $`T=2^d`$ and
$`D=d+b+3`$. Every bit prefix used in the ceiling argument extends
to this particular length $m$. A bounded head along the infinite
simple path would give a linear lower bound at these same lengths
by extending its first hits, so the path still reaches bits.

For clarity the small-gap count also works along this subsequence.
If a single placement at some $`g\in[d-H,D]`$ accounted for a fixed
positive fraction of the first $T$ cuts along a subsequence, apply
the proof in [placements.md](placements.md) to those cuts with gain
$`K=H+b+4`$. The intergroup gaps still diverge after extracting constant
or divergent adjacent gaps. The test there uses only a fixed number
of extra steps. A successful alternative would reach at least $`g+K\gt D`$
on a bit prefix extendible to length $m$. The same forbidden column
count excludes that fraction, and the lower levels sum as before.
The rest of the proof uses just the ceiling on each selected prefix,
giving the contradiction.

## Consequences for inspection

Under the all-input promise, enumerate constant spans and test for a
breach with the finite relative graph. Include a choice of right marker
at each fresh position, keep it fixed once observed, and test the
destination even for a halting move. The first bound with no breach
exists by the theorem. Its graph decides **global emptiness**. Neither
$b$ nor a synchronization constant is needed by this procedure. For the
flagged path encoding, an accepting word supplies the two different
orders, so this also decides the corresponding global invariance test.

Inspection only through a unary bound already has a polynomial procedure
per fixed description using the absolute-position graph in
[windows.md](windows.md). It also permits a checked per-word cap.
The replacement arguments above require a promise on **all** inputs,
including rejected words. They make no assertion that the global
procedure works for a cap imposed only on selected witnesses.

For a **supplied** $b$ one can even decide the all-input cap property.
In parallel enumerate finite violations by increasing word length and
search for an absolute synchronization bound as above. On each fixed
word the finitely many configurations make halts and loops decidable.
If a constant is certified first, only the finite initial lengths
where the cap is smaller than that constant still need checking. The
theorem guarantees that at least one search ends. This does not test
the existential choice of $b$ on arbitrary descriptions.
