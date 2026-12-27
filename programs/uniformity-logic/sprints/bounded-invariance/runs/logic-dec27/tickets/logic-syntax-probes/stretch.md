# How much time can a stretch without requests buy?

**Candidate lower bound under `syntax`.** Consider a deterministic
finite control with $q$ states and three named heads on one binary
word. All start at the left marker. Read the three symbols and move
each head zero or one step right simultaneously, clipped at the right
marker. Designated states also read equality of the positions of
heads $`1,2`$. Every instruction in such a state costs one request,
including a false answer or an answer ignored by the transition.

Let $G(m)$ be the largest span on words of length $m$ and $P(m)$ the
largest number of requests on such a run, possibly infinite. Take both
maxima over **all** words and count through rejection, halt, markers
and loops. Suppose for a fixed nonnegative integer $b$ that

```math
G(m)\le\lceil\log_2(m+2)\rceil+b\qquad\text{for all }m.
```

If the span is unbounded, then at all sufficiently large lengths

```math
P(m)=\Omega_A\left(\frac{\log m}{\log\log m}\right).
```

Constants may depend on the machine and $b$. In particular **a constant
budget forces bounded span**. This estimate alone does not settle a
budget proportional to $`\log m`$.

The proof localizes the [nonsensing argument](../logic-syntax-three/unit.md)
to one portion of a run. It uses the two stream estimates
[(A) and (B)](../logic-syntax-three/critical.md) from `logic-syntax-three`,
revision `d68e9910d951af4f923ad27930edfe81718a9a8e`.
It does not assume the nonsensing conclusion for a machine started
on an arbitrary queue.

## Paths and component stretches

Use the relative records of [windows.md](../logic-syntax-three/windows.md)
at that revision. Record the state, the named offsets from the minimum
position and the whole closed interval of symbols. This determines
the answer to any designated request. Offer a freely chosen bit at
each fresh maximum, retaining overlaps. We can work before the right
marker because a first hit of a larger span cannot follow an earlier
arrival there, and an arrival on the hitting move can be replaced
by arrival on a bit. Every finite path from the initial vertex is
realized on a word through its furthest bit. Common translation of
a repeated record preserves all future equalities, regardless of
changes of order. A path to a new span can therefore be shortened
to a simple one by erasing repetitions. Erasure can only remove
requests.

Number cuts by elapsed instructions, from zero. Consider **any**
simple path from the initial vertex with fresh positions filled by
bits. Cuts that still have a head at the left marker occupy a bounded
initial interval. Indeed a maximum of $g$ there already realizes
span $g$ at length $g$, impossible for $g$ sufficiently large.
Simplicity then bounds their number.

On bits use the finite graph whose vertices consist of the control
and the three current bits. Delete designated states. At other
states preserve stationary symbols and permit independent new bits
at advancing heads. Use only edges whose endpoints remain in the
graph. Each maximal part of the path avoiding requests projects to
a walk through at most $8q$ strongly connected components. We call
an interval of cuts projecting into one such component a stretch.
Write $`[s,e)`$ for its time interval. The following estimate is
uniform in the initial path, the component and the contents at entry.

```math
e \le C(s+1)\log_2(s+2). \qquad (1)
```

It is important that the right side uses **elapsed time from the
initial configuration**. A constrained interval inherited from
earlier work need not behave like a freely chosen input.

## A scale away from all six maxima

If (1) fails, take stretches with
$`e/((s+1)\log_2(s+2))\to\infty`$. For each stretch and ordered
pair of distinct names let $`M_{ij}`$ be the largest value of
$`\mathrm{pos}_i-\mathrm{pos}_j`$ in the entire stretch.
We can choose $`T=2^d`$ with

```math
d\to\infty,\qquad 4T\le e,\qquad
\frac{(s+1)d}{T}\to0,\qquad
\min_{i\ne j}|M_{ij}-d|\to\infty. \qquad (2)
```

Indeed, put $`L=\lceil\log_2((s+1)\log_2(s+2))\rceil`$
and $`U=\lfloor\log_2 e\rfloor-2`$. The difference $U-L$ tends
to infinity. In the upper half of this interval six points leave
an integer at diverging distance from them all. Write $`d=L+v`$
there. The third condition follows from
$`L=O(\log_2(s+2))`$ and $`(1+v)2^{-v}\to0`$.

Take a subsequence with fixed component $F$. At every cut in
$`[T,2T)`$ even an alternative bit continuation of up to $`D=d+b+2`$
instructions has span at most $D$. Its maximum plus two is at most
$`2T+D+2\le 4T`$. A path extension to length through that maximum
suffices. For actual cuts through $4T$ the span is $O(d)$ for the
same reason.

At least $T/(4q)$ instructions in $`[T,2T)`$ advance the median for
large $d$. Indeed, every $q$ successive steps advance some head by
simplicity. The sum of positions differs from three times the
median by at most the span. The same argument on $`[2T,3T)`$ shows
each head moves there for large $d$.

Fix names $`U_0,V,W`$ sorted from rear to front at a counted start,
breaking ties by name. Give the edges in $F$ weight equal to the
advance of $W$ minus that of $`U_0`$. If no cycle has positive weight,
erasing cycles bounds the signed difference at the start by its
value at entry plus $8q$. At entry the span is at most
$`\lceil\log_2(s+2)\rceil+b`$. Hence the number of possible records
in this order is $`O_A((s+1)\log(s+2))=o(T)`$ by (2), counting
$O(g+1)$ placements and $`2^{g+1}`$ bit intervals at span $g$.
The order need not have persisted from entry.

## Bounded gaps, including actual coincidences

For any fixed $`R_0`$, only $o(T)$ cuts of the epoch have smaller
adjacent gap below $`R_0`$. Otherwise there would be a fixed order and
a single named placement of span $`g=d+O(1)`$ with at least $`\eta T`$
occurrences along a subsequence, for some $`\eta\gt0`$. Indeed, below
$d-H$ these placements together have $`O_A(R_0 2^{d-H})`$ records.
Fix $H$ large, then use the bounded number of remaining levels and
placements. Take a further subsequence with a fixed close gap and
the other gap tending to infinity.

Choose a fixed integer $K$ so large that $`g+K\gt D`$. By (2) the
signed maximum $`M_{W U_0}`$ is at least $g+K$, since it is at
least $g$. It must occur later than all these cuts by the time
ceiling through $2T$. Therefore **at every such cut a gain of $K$
for the current extreme names is possible before leaving $F$**.
This step uses the six maxima, even if the actual walk changes
order and the next request will use a different pair of extremes.

For clarity, apply the [grouped placement test](../logic-syntax-three/placements.md)
as follows. Put the close pair on one stream with its true offsets
and intervening symbols, and the singleton on another. Keep both
groups internally consistent on unbounded forward streams, allowing
arbitrary changes of internal spacing and order. In this relaxation
fix one gain witness for every initial group record admitting gain
$K$ within $F$. There are only finitely many records at the chosen
placement when one forgets the intergroup distance and contents.
Thus some constant $`B\ge1`$ bounds the witness lengths. Each actual
continuation supplies a relaxed one. This projection needs the
absence of designated states in $F$.

Choose a large constant $n$, then take $d$ so large that $n+B$
is less than the intergroup gap and $`B\le D`$. At a starting
occurrence mark $`p\le n`$ if a path of at most $n$ steps in $F$
can translate every head by $p$ and finish at a group record
admitting the fixed gain. This uses only the first $p$ bits after
the rear group's front, with fresh choices for the leading group.
Choose such a path using only that information. Its endpoint's
witness specifies one forbidden next block of $B$ rear-stream
bits, padding if needed. A match would realize a gain on the real
word after changing only the fresh suffix, contradicting the
ceiling. Here take $d$ large enough also that $`n+B\le D`$.

In blocks of $n$ cuts discard the last $`\lfloor\eta n/4\rfloor`$
occurrences per block. At least $`\eta T/2`$ remain. Each has at
least $`\lfloor\eta n/4\rfloor/q`$ distinct marks, since actual
later occurrences translate all names and at most $q$ can have
the same translation. Some residue modulo $B$ has at least
$`r=\lfloor\lfloor\eta n/4\rfloor/(qB)\rfloor`$ marks. For a fixed
residue expose the successive disjoint blocks. Conditional on all
earlier bits, a marked block excludes a fraction $`2^{-B}`$ of its
choices. Induction on the number of remaining blocks bounds survival
with at least $r$ marks by $`(1-2^{-B})^r`$. A union bound over the
residues times $`q2^{g+1}`$ tends below $`\eta T/2`$ on choosing
$n$ large. This contradicts simplicity.

## Separated median advances in a positive component

The remaining estimate is the local part of
[unit.md](../logic-syntax-three/unit.md). We give the details of
its use here since assuming that this component must itself contain
a positive cycle would lose the entry term in (1).

For the fixed order suppose $F$ does have a positive cycle for
its weight. Give the new bits on $`U_0,V`$ two independent fair streams
and leave the bits after $W$ free. This is a count of possible old
contents. It imposes no randomness on the actual path. Use (A) of
[critical.md](../logic-syntax-three/critical.md) with rate $`\lambda`$.
Choose $`h\gt0`$ and then $`\eta,\epsilon\gt0`$ small enough that for
$`\rho=\max(0,\lambda-\eta)`$,

```math
h(\lambda+\eta)\lt 1-2\epsilon,\qquad h(\rho+\ln 2)\gt1 .
```

This is possible since $`\lambda`$ is finite and nonnegative.
For a large power of two $R$ count median advances with smaller
gap in $`[R,2R)`$. Set

```math
j=\lceil h\ln R\rceil,\quad B=\lceil C_1 j\rceil,\quad
n=\lfloor R/4\rfloor,\quad J=\lceil4\log_2 R\rceil ,
```

where $`C_1`$ is from (A). We have $`n+B\lt R`$ and $`2R\le D`$ for
nonempty large scales. Discard spans below $D-J$ for a cost of
$`O_A(R2^{D-J})`$ records. In each block of $n$ consecutive epoch
instructions and at each remaining span separately, discard the
last $`\lceil R^{1-\epsilon}\rceil`$ counted advances, or all if
fewer. This costs $`O_A(T R^{-\epsilon}\log R)`$.

Each retained start has at least $`R^{1-\epsilon}`$ later counted
advances of the same span in its block. During $n+B$ steps the
order cannot change. Fix the starting vertex and placement. The next
$n+B$ bits after each of $`U_0,V`$ are disjoint old portions of the
interval. Mark a pair of prefix lengths $`(x,y)`$ if some path in $F$
of at most $n$ steps advances the three names by $`(x,y,x)`$, using
those old prefixes and free leader bits. Choose the path using just
those prefixes. Its weight is zero. At that cell forbid all next
pairs of $B$-bit blocks permitting gain $j$ within $B$ steps in $F$
from the selected endpoint. Their fraction is at least
$`p=\exp(-(\lambda+\eta)j)`$ by (A).

A hit at **any** cell implies $`g+j\le D`$ by replay with the fresh
leader bits. It also certifies gain $j$ in $F$ from the original
start, an event of fraction at most $`\exp(-\rho j)`$ by (A), applied
once. No designated instruction is needed on the replacement
paths, including at a state where a head might otherwise have
been tested. The next request in the original computation need
never be reached on the replacement.

The actual later advances give marks with distinct $y$. Repeated
$x$ means both extremes stayed put between the corresponding cuts.
Except on a fraction $`O_A(R^{-5})`$ of old contents, no such interval
allows $`s_0=\lceil C_2\log_2 R\rceil`$ solo advances by $V$ followed
eventually by release. Indeed, call a move of either extreme or
leaving $F$ a release. With parked symbols fixed, the control and
middle bit have at most $2q$ possibilities. If release is possible
on any stream, a simple route forces it within $2q+1$ instructions
by prescribing at most that many bits. In each group of $2q+1$
fresh middle bits, at most a fraction $`1-2^{-(2q+1)}`$ can give that
many solo advances with release still possible. An unreleasable
start contributes nothing. Iterate and sum over the finite initial
choices and at most $n+1$ starting indices, taking $`C_2`$ large.
Actual release follows from the movement through $3T$ proved above.
It suffices here to allow release on the independent projection.

Otherwise there is a marked matching of size at least
$`r=\lfloor R^{1-\epsilon}/(s_0+1)\rfloor`$. By (B) of the same
reference the fraction having such a matching and no hit is at most

```math
2B^2(B+1)\exp\left(-\frac{p}{4(B+1)}
\left\lfloor\frac{r}{4B^2(B+1)}\right\rfloor\right)=O_A(R^{-5}).
```

Indeed $pr$ grows at least as fast as a constant times
$`R^\epsilon/\log R`$. Sum the exceptional fractions and hit bounds
over $O(R)$ placements per span and the geometric series of contents.
Including the discards, the fraction of epoch instructions counted
at this scale is at most

```math
O_A\left(R^{-3}+R^{-\epsilon}\log R+
 R^{1-h(\rho+\ln 2)}\right).
```

The last term uses **both** the hit restriction $`g\le D-j`$ and the
probability bound at the start. These terms are summable over powers
of two. Their tails for the six orders can be made smaller than
$1/(8q)$ by a fixed choice of $`R_0`$. The bounded-gap and nonpositive
cases cost $o(T)$ instructions. This contradicts the median count,
proving (1).

## Requests versus elapsed time

Consider any simple path of $N$ instructions. A bounded initial part,
at most $8q$ stretches per request-free part, and the request cuts
themselves partition it. Each stretch multiplies elapsed time plus
one by at most $`C_3\log_2(N+2)`$ by (1). Charge its outgoing instruction
to the last cut even if that instruction exits the component.
A request multiplies elapsed time plus one by at most two. Thus for
$r$ requests

```math
N+1\le C_4\big(C_3\log_2(N+2)\big)^{8q(r+1)}2^r . \qquad (3)
```

In particular a request-free stretch of many instructions cannot
start with a fixed amount of elapsed time in this simple path.
If span is unbounded there are arbitrarily long simple paths by
first hits and erasure. For each sufficiently large $m$ take a
prefix of exactly $m$ instructions. Its furthest reached position
is at most $m$, so it is realized at length $m$. Apply (3) with
$`N=m`$ to obtain the asserted lower bound. It uses actual requests
on that word. Earlier or later failed probes, repetition or looping
cannot reduce the cost.

## Consequences below this rate

If the worst number of requests is $`o(\log m/\log\log m)`$, even
along a subsequence, the promise forces a constant span. Under these
two promises, find a bound by testing successive proposed constants
in the relative graph. Offer a right marker or a bit at a fresh
position until the marker is reached, and test even the destination
of a terminal move. Once a bound is certified, finite reachability
decides global emptiness. No numerical rate of convergence is needed.

For the constant budget alone there is also a short argument from
the nonsensing theorem. Take an infinite simple path of bit records
by finite branching. All its finite prefixes obey the request
bound, so beyond some fixed cut there are no further requests.
A nonsensing machine checks the finite history up to that cut by
hardwiring its answers and validating the observed symbols, then
rejects on entering any requesting state. On the fixed initial
history the head positions, hence the answers, are determined by
the validated observations. Reject on any earlier unexpected marker.
Every prefix on any word is therefore safe under the cap, yet arbitrarily
large spans still occur along that path. This contradicts the
[nonsensing theorem](../logic-syntax-three/unit.md).

Finite inspection through a unary length is polynomial per fixed
promised description for **every** request budget, by the absolute
graph of [windows.md](../logic-syntax-three/windows.md). Decide a
transition using the actual positions in that graph. To check a
per-word budget through acceptance, append a counter capped at the
given budget plus one and charge each designated instruction.
Logarithmic budgets add only a logarithmic factor. These algorithms
for finite inspection alone supply no global stopping rule.
