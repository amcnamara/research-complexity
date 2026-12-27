# A clock below every fixed positive power

**Candidate upper bound under `syntax`.** In the
[designated-state model](stretch.md), for every $`\epsilon\gt0`$
one can choose a fixed deterministic control satisfying

```math
G(m)\le\lceil\log_2(m+2)\rceil,\qquad
P(m)\le m^\epsilon \qquad(m\ge0)
```

with unbounded span. Count all requests on **every** word, including
failed, repeated and rejecting instructions. The machine halts on every
finite input. Under these two promises both finite synchronization and
global emptiness are undecidable. Finite inspection through a unary
bound is still polynomial per fixed description.

The exponent and the finite control are chosen together. This gives no
single machine working for every exponent, and no logarithmic budget.

## Two interleaved numbers

Choose a fixed integer $`k\ge1`$ with $`1/(k+1)\lt\epsilon`$.
Put $`a=2^k`$, $`w=k+1`$. At the main width $`d=wr`$ the interval from
the trailer $T$ inclusive to the leader $L$ exclusive consists
of $r$ blocks of $w$ bits each, for a sufficiently large $r$.
The remaining head is $P$. The sole allowed test is $`T=P`$ in
positions (heads $`1,2`$, with $L$ head $3$). We use $P(m)$ for
the request bound as in the linked model.

Block $i$ has a bit $`b_i`$ followed by the $k$ bits of a digit $`x_i`$.
In order of arrival, starting with index zero, they encode

```math
B=\sum_{i=0}^{r-1} b_i a^i,\qquad
X=\sum_{i=0}^{r-1} x_i a^i,\qquad M=a^r-1 .
```

All writes below mean verifying bits on the same immutable word
before consuming them at $L$. Advancing $`T,L`$ together reads the
front and appends the checked output. Missing or incorrect required
bits reject. We give the finite implementation and its behavior on
bad prefixes below.

### Launch records

Use constants $`K=128`$ and $`J=32\lceil\log_2 r\rceil`$. Write
$`Z=(0,a-1)`$ and $`E=(1,0)`$ for two possible blocks.
Use primitive binary strings $b$ of length $r$, meaning strings with
$r$ distinct cyclic rotations. For each choose the lexicographically
first rotation among the following eligible rotations, skipping that
cyclic class entirely if there is none.

* Its first $K$ bits are ones, its last $K$ bits are zeros.
* Its $J$ bits just after the first $K$ have no run of $K$ zeros.

This is a condition on the bits $`b_i`$. Use only the chosen
representative. Define

```math
g=\gcd(B,M),\qquad
H=\max\{h:1\le h\le 2^J,\ h\mid B,\ h\mid M\}.
```

For each representative in increasing lexicographic order take all
$`j=0,\ldots,H-1`$ in order. The launch value is

```math
X_j=a^r-a^{r-K}+a^K j . \qquad (4)
```

Take $r$ large enough that $`2K+J+K\lt r/2`$.
The first $K$ blocks are $E$, the last $K$ are $Z$, and the only
run $`Z^K`$ is at the end. The digits of $j$ fit in $J$ blocks.
Elsewhere between the two ends the $`x_i`$ are zero. Also
$`B+1\lt X_j\lt M`$ since $`B\lt a^{r-K}`$.

## Long stretches without any request

Start a launch with $`P=L`$ and carry $`u=0`$. On an ordinary block,
copy $`b_i`$ and check the digit $y$ given by

```math
y+a u'=x_i+b_i+u,\qquad 0\le y\lt a,\qquad u'\in\{0,1\}.
```

Replace the carry by $u'$ and advance all heads equally.
There is **no action at a row boundary**. For analysis only, group
ordinary blocks by $r$. At an aligned cut with value $X$ and
carry $u$, put $`V=X+u`$. At the next aligned cut,

```math
X'+a^r u'=X+B+u,\qquad V'\equiv V+B\pmod M .
```

A return to $`V=X_j`$ after a positive number of rounds has carry
zero. Indeed, a final carry one would give
$`V'=V+B-M\le B+1`$ since $`V\le M+1`$.
Also $`0\le V\le M+1`$ makes $`X_j`$ the unique value in this range
in its residue class. Hence after $M/g$ rounds we recover exactly
the launch record and zero carry.

### One proposed end, including a wrong rotation

After at least one ordinary block, the input may propose a stop
with carry zero. Where the old bit is one, the new leading bit zero
in place of its copy selects this proposal. Park $P$ at the
pre-proposal leader position. Check that the first $K$ old blocks
are $E$, writing $`Z^K`$ instead. Then copy blocks until the **first**
run $`Z^K`$ has been read at the trailer. Count the run in the old
stream only. At its end make a single request whether $`T=P`$.
Reject on a negative answer. If equality holds, restore the first
$K$ blocks from $Z$ to $E$ by a sweep and require the entire old row
to be a valid launch record, with some index $j'$.

Here are three distinct safeguards.

1. If $s$ blocks have been consumed at the request, equality is
   equivalent to $`s=r`$. An accidental earlier run cannot shorten a
   successful check. Even if no run was present, the one appended
   first comes under $T$ by $r+K$ blocks. Thus even a wrong proposal
   has span at most $d+wK$, including the interval **after** passing
   the parked head. A missing bit truncates these same moves.
2. At a true answer, restoring the overwritten prefix gives exactly
   the interval at the time of proposal. Its $b$ track is a rotation
   of the launched word. Both must be canonical, and primitivity
   forces a multiple of $r$ ordinary blocks. This is where a guessed
   partial round is excluded.
3. The recovered $B$ determines the same $H$. In a whole number $v$
   of ordinary rounds the congruence gives
   $`a^K(j'-j)\equiv vB\pmod M`$. Since $H$ is odd and divides both
   $`B,M`$, this forces $`j'=j`$. Thus $M/g$ divides $v$. A proposal
   cannot skip indices. The traversal can compute the next record
   solely from the recovered one.

Conversely the first aligned return described above offers a valid
proposal. In particular the search for the first $`Z^K`$ in the old
row ends exactly at $r$. Delaying a successful proposal by whole
periods can only add work. No new proposal is allowed during a
check. A failed check halts.

## Enough long launches

Here all probabilities count rows. For uniform independent bits
$`b_0,\ldots,b_{r-1}`$ at least a fixed positive fraction of the $`2^r`$
words are primitive, have an eligible rotation and have $`g\le 2^J`$
for all sufficiently large $r$. The last condition is invariant
under rotation since rotation multiplies $B$ modulo $M$ by a unit.

First there are at most $`r2^{r/2}`$ nonprimitive words. For orientation,
use disjoint strings of $2K+J$ positions. Require first $K$ zeros
then $K$ ones, and in the next $J$ positions force ones at indices
$`0,K,2K,\ldots`$ within that part. Each trial has probability at least
$`2^{-2K-\lceil J/K\rceil}`$ and supplies a suitable rotation. Since
$`J/K\le(\log_2 r+1)/4`$, the expected number of successes in these
independent trials tends to infinity. The probability of none tends
to zero.

For the divisor condition it suffices to show

```math
\mathbb E\log_2 g \le 10\log_2 r \qquad (5)
```

eventually for each fixed $k$. For every prime power $`h=p^u`$ with
$`u\ge1`$ dividing $M$, use the following estimates.

* If $`h\gt r^{4k}`$, set $`v=\lfloor\log_a h\rfloor\le r`$.
  Conditional on the digits from $v$ on, the first $v$ digits give
  distinct integers in $`[0,h)`$. Hence
  $`\Pr(h\mid B)\le 2^{-v}\le 2r^{-4}`$.
* If $`h\le r^{4k}`$, then $`\Pr(h\mid B)\le 2/h`$ for all sufficiently
  large $r$, uniformly in these $h$. To see this, for $`1\le t\lt h`$
  average $`\exp(2\pi\mathrm{i}tB/h)`$ over the independent digits.
  The magnitude is the product of
  $`|\cos(\pi t a^i/h)|`$. In each consecutive group of
  $`1+\lceil\log_a h\rceil`$ indices at least one distance from
  $`t a^i/h`$ to the nearest integer is at least $1/(2a)$.
  Indeed the initial distance is at least $1/h$ since $a$ is
  coprime to $h$. While below $1/(2a)$ it multiplies by $a$
  at the next index. Thus the product is at most
  $`\cos(\pi/(2a))^{\lfloor r/(1+\lceil\log_a h\rceil)\rfloor}`$,
  eventually at most $1/h$ uniformly over this polynomial range.
  Sum the characters over $`t=0,\ldots,h-1`$ and divide by $h$.
  The geometric series is the indicator of divisibility.

Now sum $`\log_2 p`$ times the probability over those prime powers.
Their unweighted log contributions sum to $`\log_2 M\lt kr`$.
Large powers contribute at most $`2kr^{-3}`$ and the rest at most

```math
2\sum_{p\mid M}\frac{\log_2 p}{p-1}.
```

Primes above $r$ contribute at most $2k$. For those up to $r$ use
$`1/(p-1)\le 2/p`$, $`\lfloor r/p\rfloor\ge r/(2p)`$ and
$`\sum_{p\le r}\lfloor r/p\rfloor\log_2 p\le\log_2(r!)`$.
This bounds their contribution by $`8\log_2 r`$ and proves (5).

Markov's inequality and the two vanishing exclusions leave at
least $`2^r/2`$ suitable words eventually. Each orbit has $r$
words. For these orbits $`H=g`$, so summing the required numbers of
rounds over their indices gives at least $M$ rounds per orbit.
A complete enumeration thus consumes at least

```math
\frac{2^r}{2r}\, M\, r w\ \ge\ \frac{w}{4}2^{wr}
\qquad (6)
```

fresh bits. The number of proposed ends, including a possible
last unsuccessful one, is at most $`1+2^r 2^J`$ per enumeration.

## Implementing the short computations

The tests and enumeration use ordinary sweeps of a framed interval.
We spell out the space requirement because a second whole row for
scratch work would spoil (6).

**After a true answer** $`T=P`$, and the interval has a known
inserted prefix $`Z^K`$. From then to the end there is a copy of
the old row after its first $K$ blocks. Since the old first $K$
were $E$ and its terminal $`Z^K`$ was the first run, we can restore
$`E^K`$ by copying once with $`T,P`$ together, ignoring the first
$K$ blocks in the search for the terminal run. This also removes
any overlap with the inserted prefix. There is exactly one terminal
marker on the restored interval. In particular no arbitrary
work bits have yet been assumed zero.

First check that the back part of the $x$ track is zero except
for that marker. For example let $P$ scan up to two blocks for
each one copied by $`T,L`$, parking on reaching the end of the
unique run. The scan starts at $T$ and stops after $r$ advances
in block units. From then on, after $`\lceil r/2\rceil`$ copied
blocks, require every remaining digit to be zero until exactly
$K$ final $Z$ blocks. The first such $Z$ starts the required final
run. A deviation rejects. This test leaves $`P=T`$ at the new front.
On valid launches the check passes. To mark the first cell of the
second half, repeat this pass, setting a work flag in the first
verified zero digit after the split. The forward scanner reads
the original interval during that pass.

The resulting workspace has linear length. For specificity,
reserve a fixed-width pattern of digit slots in the second half,
leaving at least every other digit zero and a constant blank margin
before the final marker. Use slots also for a boundary flag and a
moving work head. A fixed delay of a constant number of blocks in
the leader's outputs permits recognizing the terminal run before
touching its neighborhood. Move $`T,P`$ first, buffering the pending
outputs, then flush by moving $L$ alone. This only decreases the
span temporarily. Blank spacing prevents accidental $`Z^K`$ in the
work area, including at its edges. At the split the preceding
digit is required blank before setting the flag, which can be
checked on that pass. On the first half keep the data unchanged
until validation. Its current marker exclusion follows from the
successful stopping test. The margins can be checked by the
same fixed buffering.

Repeated sweeps implement a deterministic work tape with a
fixed finite alphabet in the slots, using a local update with
one neighboring slot of delay. For input access use $P$ as a moving index.
During a full sweep keep its offset above $T$ unchanged by taking
the same steps. At a sweep boundary increase it one block by moving
$P$ alone. Read that block and continue, retaining the finite symbol.
Starting at offset zero one can scan the interval in this way, stopping
at the unique final marker, and count $r$ in binary on the work tape.
One can pause the index through any needed work sweeps. A fixed delay
in the output may put $P$ ahead of $L$ by at most that fixed delay.
To reset the index, park it for one sweep and request coincidence at
each block boundary until $T$ catches it, then keep them together.
The same test selects an indexed block for writing. This gives
polynomially many instructions and requests per indexed operation,
including misses. The offset never needs to exceed the row length.
The workspace is large enough for the count even before $r$ is known.

Using $`O_k(\log r)`$ work bits, verify primitivity and canonical
orientation by comparing rotations bit by bit and testing the
specified positions. Compute $H$ by trying all integers up to $`2^J`$
using modular reduction of $B$ and $`a^r-1`$ with small remainders.
Read $j$ and check the full digit format and $`j\lt H`$. These
procedures take polynomial time in $r$ including the cost of
indexed access. The work tape can reject on an attempt to cross
its margins. On legal data choose the starting width so this is
never necessary.

After validation, advance $j$ or search successive bit strings
between the fixed ends by binary incrementation. Keep the $x$
payload zero during the search, clearing it before changing the
bits of $B$. Create the next payload only for an eligible word,
so setting even a subset of its intended nonzero digits cannot
create an intermediate marker. Preserve the terminal blocks.
On exhausting the list use the fixed control to select a repeat
or finish the width. Before a launch clean the work area, with
$`T=P`$ at the front. Advance $P$ alone to the end of the unique
marker. Now $`P=L`$ and the ordinary computation starts. This uses
no observation involving $L$.

The first search at a width can start with an all-zero interior
between $`E^K`$ and $`Z^K`$. On a repeat it is easy to restore that
frame by a sweep. Between widths first clear the interior and then
replace the terminal marker by a blank block followed by the
marker. This requires only one extra block at the leader. The
fixed buffer can recognize the terminal run before emitting the
replacement. This grows $r$ by one block. The new workspace is
prepared afresh.

**Accounting.** The successful checks have strictly increasing
indices within a representative and then strictly increasing
representatives. The intermediate binary searches are disjoint.
All framed work therefore takes at most
$`C_k r^{c_k}2^r`$ instructions and requests per enumeration, including
any final failed validation. A wrong orientation may cost a full
validation once. A failed or unfinished unframed proposal costs
at most one request. Ordinary addition has no requests even if it
continues until the end of the word. There is a fixed bit constant
$F$ with span at most $wr+F$ at every instruction associated with
width $r$, including the transition to the next width. Choose
$F$ to cover the $wK$ overshoot, fixed buffering, growth and
any fixed control operations with partially decoded blocks.

## The cap and the request budget

Choose a constant number of complete enumerations per width so
that (6) costs at least $`2^{wr+w+F}`$ before any growth from that
width. Start with a sufficiently large fixed $`r_0`$ and first
consume a fixed common prefix of ones with all heads together
after leaving the left marker. Require at least $`2^{wr_0+F}`$
such bits before creating the first frame with the leader alone.
Further fixed prefix padding is allowed below. The constants
for the width overhead do not depend on the repeat count or
initial padding.

Thus on words reaching width $r$ even the first time,
$`m\ge2^{wr+F}`$. This pays for every attempted move at that width,
including the extra block on growth, which occurs only after the
larger cost has been paid. Reject missing bits before any required
consume. Landing on the end marker is allowed and never needs a
move beyond it. On a malformed request reaching beyond the parked
position, the inserted marker bounds the overshoot whether or not
the controller ever asks. There is no unchecked unbounded solo scan.
Every finite input halts, since ordinary blocks consume leader bits,
the proposal has bounded duration at its width, and the framed loops
have the finite bounds just given.

Through the last reached width $r$, the request count is at most
$`C'_k r^{c'_k}2^r`$, after summing over widths and a fixed number
of repeats. This is at most $`m^\epsilon`$ eventually since
$`w\epsilon\gt1`$. Cover the remaining finitely many widths by
increasing only the initial common prefix, which costs no requests.
All these choices can be made effectively. The estimates use
explicit bounds tending to zero by comparison of powers and
exponentials, with fixed $k$, and polynomial loops on the work
track. For a specified real exponent one may use a fixed positive
rational strictly below it. No parameter of this controller changes
with the input length.

Conversely every exact proposal and every mandatory framed update
can be supplied by writing its required bits at the successive fresh
positions. Every later read of an appended bit is consistent with
that one word. This reaches arbitrarily large widths on finite
prefixes.

## Global consequences

One can insert the [forced history check](../logic-syntax-onepair/global.md)
of `logic-syntax-onepair` at
`8aeb821de214fe4e3efe2eea55194881427ecb65` after the required
enumerations and before growth. Here are the alignment details.

Use the cleared frame $`E^K`$ followed by blank blocks and $`Z^K`$.
With $`T=P`$ at its start require a computation row at $L$, in
lockstep, through the terminal marker of the old frame. Use $`E^K`$
as a header starting with one and a fixed positive multiple of
$w$ bits per cell, each cell starting with zero. Test only widths
with a positive integral cell count, tracked by the residue of $r$
in the finite control and a fixed small-width exception. These
counts tend to infinity. The code depends on the source machine.

Start the blank semi-infinite tape at its leftmost cell with a
second, timing marker there. On each later paired sweep require
the exact deterministic successor and advance the timing marker
one cell right. A one at the next cell boundary under $T$ after
the header means the new header has been reached, since the
previously verified row fills exactly the interval and the new
header was checked at the leader. The old neighbors determine
the new cell, with fixed left boundary, a blank exterior on the
right and a rejection on crossing the boundary. Check a halt
first after each row, accepting only at the leader's right marker
and forbidding further continuation. If the timing marker is
last without a halt, require the cleared frame again in one
paired sweep. Its first bit is one as required. Resume growth.

With $u$ cells the first $u-1$ steps fit and are forced, even
when $`u=1`$. All history work preserves width and uses no requests.
The prescribed choices of frame, traversal and ordinary rounds
give successful prefixes until a source halt. Extra whole
periods in an ordinary phase do not change the computation.
Consequently halting yields bounded span and some accepting word.
Nonhalting gives unbounded span and the empty language. This proves
both undecidability statements for every fixed positive exponent.
One may fix the clock for that exponent and encode any given
source using a larger cell length, with any additional finite-buffer
allowance paid by the same constant-repetition method.
