# The promised cap, its recognition and the first violation

**Use of the margin.** For a binary two-head machine of at most $q$
states as in [the lower bound](lower.md), take a supplied rational
$`0\lt\lambda\le 1+\delta(q)`$ and a supplied nonnegative integer $b$.
The following questions have different answers.

| Question | Consequence |
| --- | --- |
| Does $`G_A(\ell)\le\lambda\lceil\log_2(\ell+2)\rceil+b`$ hold at every length? | Decidable, even if tested only from a given length onwards |
| Does it hold from some unspecified length onwards? | Equivalent to finite synchronization, undecidable over descriptions |
| Does it hold at every length for some unspecified $b$? | Also equivalent to finite synchronization |
| Given the promise that it holds eventually, is any word accepted? | Decidable on the promise |
| Is there an onset bound for deciding bounded versus unbounded by one sufficiently late sample, uniformly over both kinds of machines? | No computable bound |

The same distinctions apply without the ceiling. The coefficient may
depend effectively on $q$. Taking any **fixed** rational coefficient
greater than one across unrestricted sizes changes even the first answer.

## An explicit list after any starting length

Use $`K,m,\beta,d_0`$ from the [exceptional interval bound](onset.md).
We have $`\delta(q)\le 1/(16K)`$, hence $`\lambda\beta\lt1`$. Given a
starting length $N$, take an integer $`d\ge d_0`$ with

```math
d\gt\frac{2\lambda+b}{1-\lambda\beta},\qquad
\lfloor2^{\beta d}\rfloor\ge N .
```

Use this and the next $`24q^2`$ iterates of
$`d\mapsto\lfloor md/(m-1)\rfloor+1`$. For each such $d$ test length
$`\ell_d=\lfloor2^{\beta d}\rfloor`$, computable by integer powers.
On **every** unbounded machine at least one test satisfies

```math
G_A(\ell_d)\ge d\gt\lambda(\beta d+2)+b
\ge\lambda\lceil\log_2(\ell_d+2)\rceil+b .
```

Indeed no exceptional interval can contain two of the tested distances.
Extend the successful prefix to exactly $`\ell_d`$ bits. This bounds the
next violation after any prescribed start, independently of which
components are reachable. It does not assert that all lengths after
the first violation fail.

## Compliance and global behavior

A fixed gap bound $c$ can be checked by finite reachability. Store the
state, orientation and closed interval of length at most $c+1$ as in
[the earlier relative graph](../logic-syntax/gap.md). At a new rightmost
position choose a bit or the right marker. A stationary symbol is retained.
The left marker is unique and the right marker, once chosen, clips
advances. Drop forgotten bits as the trailer moves. This gives exactly
the reachable relative configurations until the first breach, since the
heads never revisit a dropped position. Keep halt and breach flags even
on rejection. Reachability of acceptance under the bound is obtained
from the same graph. An exact absolute repeat cannot be followed by new
progress on that same input.

For compliance first test the list above by finite enumeration. A
violation answers the question. Otherwise boundedness is guaranteed.
Search increasing $c$ for a certified bound. Once found, test the
requested remaining lengths below $`2^{\lceil c/\lambda\rceil}`$, since
all larger ones automatically comply. For the exact logarithm with
$`\lambda=u/v`$ use an integer comparison of $`2^{v(g-b)}`$ with
$`(\ell+2)^u`$ when $`g\gt b`$. This is a decision procedure with no useful
polynomial bound claimed. When boundedness is already promised the
constant-bound search suffices for global acceptance, hence also for
the path test whose independent flag enables an accepting word. An
eligible-word restriction alone does not supply the promise.

If the start or the allowance is existential, every bounded machine
qualifies and the list argument excludes every unbounded one. Below
we give the direct binary reduction establishing the negative answers.

## Charging a long simulation to the finite control

Here are explicit costs for a transient computation. This adapts
[the previous row and delay argument](../logic-syntax/comparison.md)
to a single deterministic tape so that every finite register can be
counted. Both references to `logic-syntax` use
`programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/`
at `67d8475a9213b4ebd6daa32dff8320f42f3defee`.

Take a deterministic blank-tape machine with one two-sided tape,
$u$ states including its halting states, and $a$ tape symbols including
blank. Encode a cell by its symbol and either a head state or no head.
There are $`p=a(u+1)`$ cell values plus one delimiter. At time $i$ the
cells from $-i$ through $i$ followed by the delimiter have width
$`w_i=2i+2`$ blocks. Use $`b_0=\lceil\log_2(p+1)\rceil`$ bits per code,
rejecting unused codes, followed by $`r\ge0`$ counter bits even in
the delimiter. Let $`s=b_0+r`$.

A genuine nonhalting row determines its successor by the radius-one
update $F$ on three adjacent cells, using unmarked blanks outside.
To check the left extension initialize the two remembered cells to
blanks. Pair each old cell $z$ with the new output $`F(x,y,z)`$ and
shift the two remembered cells from $`x,y`$ to $`y,z`$. Pair the old
delimiter with $`F(x,y,\mathrm{blank})`$. With the leader alone check
$`F(y,\mathrm{blank},\mathrm{blank})`$ and the new delimiter. This
accounts for the last original position and the right extension even
for the one-cell initial row. Require zero new counter bits in every
block of a growth step.

Both heads first skip a prescribed $P$ zeros together. The leader alone
checks the initial marked blank and delimiter with counter zero. While
reading a new row, track whether it contains a halting head and whether
all counter bits are ones. On completion branch immediately to the
terminal action if halting. Otherwise a maximal counter initiates the
growth step above. Below maximum, pair blocks through the old delimiter
with identical payload and a binary increment of the concatenated
counter bits in reading order, carry initially one, final carry zero.
All choices are determined by the verified old row. A nonhalting
logical row costs $`2^{r w_i}`$ physical copies before expansion. With
$`r=0`$ the empty counter is always maximal and costs one copy.

A sufficient state budget including a spare terminal is

```math
Q=P+4+48(p+1)^2\frac{4^s-1}{3}. \qquad (1)
```

The start moves both heads off the left marker. Allow $P$ prefix states,
a scanning state and two terminals. Six block modes suffice for the
initial cell, initial delimiter, paired increment, paired growth, extra
right cell and final delimiter. Allow two remembered old values with
$p+1$ choices each and three Boolean flags for halting, maximality and
carry. Use one partial decoder state per pair of prefixes of length
$j$ for $`0\le j\lt s`$, summing $`4^j`$. In a leader-only mode a dummy
second prefix suffices. On the last pair of bits the finite transition
table computes the entire block test, new registers and next mode.
Each valid block costs exactly $s$ original moves. Invalid codes,
ill-timed markers and incomplete blocks reject. This generous table
bound covers the fixed update rule and all transient tests. No extra
alphabet, parameter oracle or growing register is available.

## Consequences for late growth

**No computable two-sided onset.** With $`P=r=0`$, stop on a verified
halting row. If the source halts at time $t$, all attempts stop with
gap at most $s(2t+2)$. The authentic prefix attains this value. If it
never halts, arbitrarily large authenticated prefixes exist. Every
growth, including a truncated one, requires the already verified old
row. Hence finite synchronization over bits is undecidable by blank-tape
halting. Even the maximal finite gap on bounded descriptions has no
computable upper bound in $q$, since a fixed proposed bound is testable.

If there were a computable length beyond which the test
$`G_A(\ell)\ge (1+\delta(q))\log_2(\ell+2)`$ always classified **both**
bounded and unbounded controls correctly, a single finite calculation
there would decide synchronization. This argument uses the bounded
branch too. It does not refute a bound promised only for unbounded
machines at this particular small margin.

**Fixed larger cap.** For any fixed rational $`\alpha\gt1`$, choose a
rational $`1\lt\gamma\lt\alpha`$ and $r$ with $`\gamma r\gt s=b_0+r`$.
Set

```math
W=\left\lceil \frac{2\gamma r}{\gamma r-s}\right\rceil,\qquad
P=2^{\lceil sW/\gamma\rceil}.
```

The prefix costs the $P$ states in (1). An attempted row of width $w$
has gap at most $sw$. For $`w\le W`$ the prefix pays for this. For
$`w\gt W`$ even the first attempt has already completed the previous
$`2^{r(w-2)}`$ copies, so $`\gamma\log_2(\ell+2)\ge\gamma r(w-2)\ge sw`$.
This holds at every intermediate step before any terminal action.
The authentic halting prefix at time $t$ has length

```math
P+s\sum_{i=0}^{t-1}w_i\,2^{r w_i}+s w_t .
```

On a verified halt freeze the trailer and scan the leader to the end.
If the source halts, arbitrary suffixes now force eventual linear
growth. If it never halts, the smaller cap at $`\gamma`$ holds everywhere
with unbounded distance. Thus compliance at $`\alpha`$ is undecidable,
even on the promise of unboundedness. For the global acceptance variant
replace the scan by acceptance at EOF after the verified halt. Compliance
then holds on both branches and existence of an accepting word is still
undecidable. The test for EOF uses the scanning state in (1).

There is consequently **no computable bound in the state count** for
the onset of $`G_A(\ell)\ge\alpha\log_2(\ell+2)`$ even among machines
eventually growing linearly. Given such a bound, run the finite test
there on the constructed description. A halting source must pass,
while a nonhalting source fails at every length. This also excludes a
total bound on descriptions with the stated guarantee for the linear
ones. It concerns a prescribed $`\alpha\gt1`$ independent of $q$.

**First movement, late phase and limiting rate.** The first positive
gap, if possible, has a short witness. Until it occurs only the control
and common symbol matter, so a shortest such prefix has at most $3q$
instructions before or through the split by deleting repeated tie types.
An arbitrarily long initial delay can be imposed on the
[aligned counter](upper.md) with a chain of $P$ zero checks and $P$
extra states. Its limiting ratio is unchanged. In the simulation above
the final scan can start later than any computable function of the
control size on a family of halting sources, but the simulation itself
already grows. Conflating these phenomena would give an unsupported
claim about the last exception to the small state-dependent margin.
