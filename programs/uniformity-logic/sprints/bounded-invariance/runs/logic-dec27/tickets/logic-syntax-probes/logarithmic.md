# One request per completed width

**Candidate theorem under `syntax`.** In the [designated-state
model](stretch.md), for **every** fixed $`c\gt0`$ there is a fixed
three-head machine satisfying

```math
G(m)\le\lceil\log_2(m+2)\rceil,\qquad
P(m)\le c\lceil\log_2(m+2)\rceil\qquad(m\ge0)
```

with unbounded span. The only observation of positions is a request
for equality of heads $`1,2`$. All requests count, through failed
checks, rejections, marker visits and loops, on **every** input.
All runs of the construction halt. The same promises give
undecidability of global emptiness and of finite synchronization.
Inspection through a unary bound is polynomial per fixed description.

In contrast, [the lower bound](stretch.md) forces bounded span with
a constant request budget, even with fixed additive span allowance.
Together the results put the necessary worst-case cost at least at
order $`\log m/\log\log m`$ and the sufficient cost at most at order
$`\log m`$. They leave a factor of order $`\log\log m`$.

The argument uses [short replays](replay.md) and modifies the
[earlier arithmetic clock](powers.md). The earlier version charges
a request on each return and uses further requests for work.
Here arbitrary early returns can succeed. They can only move the
ordered bit word backward. A full cycle of the list requires a single
request at its attempted completion.

## Ordered launches

Use a sufficiently large **fixed** integer $k$, base $`a=2^k`$, block
size $`w=k+1`$ and width $wr$ bits. Each block is a bit $`b_i`$ and
a digit $`x_i`$ in base $a$. The $r$ blocks are the half-open
interval from head $T$ to head $L$. A launch starts with head $P$
at $L$. Name the physical heads $`T,P,L`$ in the order $`1,2,3`$.
The letter $P$ also denotes the worst-case request count when
written with its length argument. Use the notation

```math
B=\sum_{i=0}^{r-1} b_i a^i,\qquad X=\sum_{i=0}^{r-1} x_i a^i,\qquad
M=a^r-1,\qquad g=\gcd(B,M).
```

Take every admissible bit word from [the replay lemma](replay.md)
in **lexicographic order of arrival**. Thus the initial four bits
are ones, the final run of $`q(r)=\lceil\log_2 r\rceil+5`$ zeros is
preceded by a one and is the unique longest run. Set

```math
J=32\lceil\log_2 r\rceil,\qquad
H=\max\{h:1\le h\le 2^J,\ h\mid B,\ h\mid M\},\qquad
u=\lceil\log_2 r\rceil^3 .
```

Choose $r$ sufficiently large throughout, with $`4+u\lt r-1`$.
For each $`j=0,\ldots,H-1`$ take the lexicographically first sequence
of $u$ bits $`z_i`$ for which

```math
Y_j=\sum_{i=0}^{u-1} z_i a^i \equiv j \pmod H .
```

Existence is proved below. The digits of the launch are given by

```math
X_j=(a-1)a^{r-1}+a^4 Y_j .
```

They have four initial zeros, a final digit $a-1$, and all other
digits in $`\{0,1\}`$. In particular $`B+1\lt X_j\lt M`$, using the
zero last bit and sufficiently large $a$. For each bit word take
the labels in increasing order, repeating each a fixed $R$ times.
This last count is in finite control.

## Ordinary steps and true returns

With carry $`v=0`$ at launch, the ordinary step consumes one block at
each head, copies the bit, and checks a digit $y$ at the leader
with outgoing carry $v'$ given by

```math
y+a v'=x_i+b_i+v,\qquad 0\le y\lt a,\qquad v'\in\{0,1\}.
```

There is no instruction at a wrap. After at least one ordinary
block, with carry zero and old front $`E=(1,0)`$, the fresh block
$`Z_1=(1,a-1)`$ selects a proposed update. It differs from the
ordinary $`(1,1)`$. Use precisely the [proposal and sweeps](replay.md).
One can keep $P$ parked while decoding the choice at $`T,L`$, then
advance it the same block on the ordinary branch. Partial-block
moves need only a fixed allowance. Every required bit must be
present. A mismatch or an unavailable consume rejects.

At a **true** validation the length seen is $r$. For a proper
launch the unique final run forces a whole number $`t\ge1`$ of
ordinary rounds of length $r$. The rotation and hence the bit word
are unchanged. On a whole round with old value $X$ and new value
$X'$ the digit equations telescope to

```math
X'+a^r v'=X+B+v,\qquad X'+v'\equiv X+v+B\pmod M .
```

If the validated label is $j'$ then
$`a^4(Y_{j'}-Y_j)\equiv tB\pmod M`$. Reducing modulo $H$ and using
that $H$ divides $M$, hence is odd, gives $`j'=j`$. It follows that
$M/g$ divides $t$. Conversely after $M/g$ rounds the residue is
again $`X_j`$. In $`[0,M+1]`$ this forces the actual sum of digits'
value and carry to be $`X_j`$. An outgoing carry one would give
$`X'+v'=X+v+B-M\le B+1`$, which is too small. Therefore the entire
launch and zero carry are restored. The agreed proposal can be
supplied at that time.

On validation repeat the record or advance to its successor as
prescribed above. Reset the repetition count when changing labels
or bit words. At the last repetition of the last label of the
greatest bit word, attempt the single request $`T=P`$ **before**
rearming $P$. A false answer halts rejecting. A true answer
completes this width. Make no other requests. A premature success
on a shorter framed computation has exactly the effect proved in
[the replay lemma](replay.md). By its first-passage argument the
full list, including all repetitions, has to be paid for before
successful completion. We need the period argument only during the
uninterrupted stretches starting from proper launches.

## Number of long traversals

Here are the details justifying both the restricted digit payload
and the count. We use the elementary character estimate from
[powers.md](powers.md#enough-long-launches). For any odd
$`h\le r^C`$ with $C$ fixed, on a sum of $N$ consecutive powers of
$a$ with independent fair bit coefficients, the probability of
**any** residue differs from $1/h$ by at most

```math
\cos(\pi/(2a))^{\lfloor N/(1+\lceil\log_a h\rceil)\rfloor}.
```

For $`h=1`$ the error is zero. For $`h\gt1`$ each nonzero character
has at least one such cosine loss per indicated group because its
distance to an integer multiplies by $a$ while below $1/(2a)$.
The first distance is at least $1/h$, since a power of $a$ is a
unit. Translating the sum by fixed digits or the target residue
only affects phases. Averaging the characters gives the bound.
For $`N=u`$ it is eventually below $1/h$ uniformly for
$`h\le 2^J`$. This proves existence of all $`Y_j`$.

For the count, first fix just the four initial ones and the suffix
$`1\,0^{q(r)}`$, leaving $`N=r-q(r)-5`$ independent bits. Another
zero run of the required length has probability at most
$`r2^{-q(r)}\le1/32`$ by the union bound. Any other occurrence must
be in the free interval since both ends have the separating ones.

Under this same conditioning the proof of
[estimate (5)](powers.md#enough-long-launches) still gives

```math
\mathbb E\log_2 g\le10\log_2 r
```

eventually. To check the two changes, prime powers $`h\mid M`$ up
to $`r^{4k}`$ have divisibility probability at most $2/h$ by the
character estimate on the free interval. For larger powers take
$`\min(N,\lfloor\log_a h\rfloor)`$ successive free positions. Their
contributions after removing the common power of $a$ are distinct
integers below $h$, so the probability is at most $`2r^{-4}`$.
Each bound is uniform in the fixed end bits. The large powers
contribute at most $`2kr^{-3}`$. Smaller powers contribute at most
$`2\sum_{p\mid M}(\log_2 p)/(p-1)`$, with the sum over primes.
Those above $r$ contribute at most $2k$ and the others at most
$`8\log_2 r`$ by the factorial bound in that proof.

Markov's inequality and the other-run exclusion therefore leave at
least half of the $`2^{r-q(r)-5}`$ words admissible with $`g\le2^J`$.
There are at least $`2^r/(4096r)`$ of these since
$`2^{q(r)}\le64r`$. On each, $`H=g`$ and the sum of the minimum
numbers of rounds over all labels is $M$. Thus the required fresh
leader bits on a completed width are at least

```math
R\frac{2^r}{4096r}\,M r w \ \ge\ \frac{Rw}{8192}2^{wr}.
\qquad (7)
```

## Finite implementation of the framed work

The [replay protocol](replay.md) provides a genuine framed interval
of length $s$ between $`P,L`$, possibly much shorter than $r$.
Everything in this paragraph uses $s$ in place of $r$ in the
formulas. The other reader $T$ checks the same blocks as $P$.
There is ample space because the digit track is essentially blank
on a launch, and a whole sweep is available per work step. No
indexing requests or extra heads are needed.

* On the first sweep restore the initial two blocks while keeping
  the payload in a single bit track. The original last block is a
  known $`Z_0`$ with no work bits needed there. Every subsequent
  sweep ends at that block, checking the matching terminal output.
  Encode the work alphabet by digits below $a-1$, with zero and
  one available for clean payloads. The initial exceptional
  $`Z_1`$ is never reintroduced.
* A marked cell on the work track and finite control implement a
  single tape with a fixed number of bit tracks on the first $s-1$
  blocks. During a sweep read the old marked symbol and compute
  the changed symbol and a move by one cell. Delay the output by
  one block for a move to the left, and flush at the boundary.
  Keep the tape state in finite control between sweeps. Detect the
  left edge at sweep start and the right edge by $`Z_0`$. Reject
  illegal moves. Input bits remain readable throughout. This gives
  ordinary sequential access with an end test and exact copying.
* Count $s$ in binary, check the bit word and the terminal run,
  and compute $H$ by testing divisors up to $`2^J`$ with modular
  accumulators for $`B,M`$. Read the proposed payload and check its
  length, padding and least representative by enumerating all $u$-bit
  candidates for its residue. Use a separate bit track for the
  next bit word, incrementing in lexicographic order up to the
  next admissible word or exhaustion. All candidates for this
  search have the last bit zero, stored implicitly. Compute the next
  payload on a work track by the same finite searches.
* These operations use a fixed number of full binary tracks plus
  $`O_k((\log s)^3)`$ scratch bits. The registers for modular arithmetic
  need only $`O_k(\log s)`$ bits by reducing after each digit.
  The fixed track count can be chosen independently of $k$, with
  the finite tape program and minimum length then depending on $k$.
  Thus choose $k$ large enough for the tracks, and the minimum
  width large enough for scratch. Check this minimum by a finite
  count on the initial sweep. All large-parameter estimates above
  have effective thresholds by their displayed bounds.
* Throughout these searches copy the old bit word unchanged after
  the first restoration. Emit the new bit word only in the last
  sweep, along with a clean payload. On exhaustion keep the old
  word for the request. Insert unchanged sweeps if necessary to
  meet the minimum sweep count. After a successful ordinary update
  rearm $P$ by the specified solo scan. All sweep loops are finite.

## Cost on arbitrary words

Choose a fixed positive integer $`D_0`$ with $`cwD_0\ge1`$.
Use widths in blocks $`r_i=r_0+iD_0`$ starting at a sufficiently
large $`r_0\ge D_0`$. After a true completion initialize the next
width. At that moment $`T=P`$ and a framed row is available. Clear it
in a single sweep, keeping the end marker, inserting $`D_0`$ blank
blocks at the leader before that marker. The two rear heads move
together. On the new framed interval find and emit the least record
by the same work algorithm, initialize the repeat count, and advance
$P$ alone over the verified row. Initial creation can write a blank
framed row directly with the leader alone.

There is a fixed bit allowance $F$ for all partial blocks, buffering
and growth, so every move between creation of width $`r_i`$ and the
next initialization has span at most $`wr_i+F`$. Take $F$ large enough
to cover $`wD_0`$ as well. It is independent of the repetition count
$R$ and of the initial prefix. Choose $R$ so that
$`Rw/8192\ge2^{wD_0+F}`$. Move together off the left marker.
Consume a fixed common prefix of at least $`2^{wr_0+F}`$ ones with
all heads together before creating the first width. There is no
request in the prefix.

Every input reaching work at width $`r_i`$ already has length
$`m\ge2^{wr_i+F}`$ by the prefix and (7) on the preceding completed
width. This pays for **every attempted move**, even on a word
which never reaches a request. Reject on a wrong or missing
required bit, including during decoding and growth. Arrival at
the right marker causes no further advance beyond it. An
unsuccessful proposal, sweep, or solo scan has the bounds in
[the replay proof](replay.md). An infinite loop on a finite word
is impossible since every ordinary block and each sweep consumes
leader bits, and the other operations are bounded at that width.

Through width $`r_i`$ the number of requests is at most
$`i+1\le r_i/D_0\le cwr_i`$. This includes a final unsuccessful request.
Hence both stated ceilings hold on every input. Conversely supply
all prescribed fresh bits, taking true proposals at the first
aligned returns. The read intervals are exactly the previously
written records. This reaches arbitrarily large widths on finite
words.

## Inspection

Insert the mandatory bounded history check of
[the power-budget proof](powers.md#global-consequences) after
the sole successful request and before growth. The two rear heads
coincide. A sweep can supply the cleared frame with a leading one
and a unique last marker. To avoid any divisibility condition on
$`D_0`$, choose the cell length to be a multiple of $w$ and choose
$`D_0`$ also a multiple of the cell length in blocks. Choose $`r_0`$
so that the header and an integral positive number of cells fill
each width. The number of cells then grows without bound.
Adjust $`F,R`$ and the prefix once for this choice.

Use the initial sweep to verify a blank initial computation row,
then force the successive local updates and the advancing time
marker. The next header is recognizable at a cell boundary by its
first bit one, with all cell starts zero. After a full nonhalting
test through the last timing marker, require a return to the cleared
frame by the same header rule. Halt of the source forces a terminal
acceptance test at the right marker, with no continuation. These
paired sweeps keep width and make no requests. The first $v-1$
steps fit for $v$ cells, including the test of the initial row.
This is the forced check of
[logic-syntax-onepair](../logic-syntax-onepair/global.md)
at `8aeb821de214fe4e3efe2eea55194881427ecb65` with the header
convention above.

If the source halts, some supplied true path accepts and all spans
are bounded, since even a detour cannot pass the first width
detecting the halt. Otherwise the language is empty and arbitrarily
large widths are possible. This proves both global undecidability
claims. The finite algorithm in [stretch.md](stretch.md#consequences-below-this-rate)
uses actual head positions and still applies. No conclusion about
the unrestricted logical inspector follows.
