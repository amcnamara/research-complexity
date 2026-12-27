# How far out must the margin hold?

Use $`S,B,D,K`$ and $`\delta(q)`$ from the [effective margin](lower.md).
In particular $K$ depends only on $q$. Write

```math
m=4K,\quad h(d)=d-\lfloor d/m\rfloor,\quad
\beta=1-1/(8K),\quad d_0=(16K(B+S+20))^2 .
```

**Effective bound with finitely many revisions.** Suppose the distance is
unbounded. At integer distances $`d\ge d_0`$ consider the assertion that
a prefix of at most $`2^{\beta d}`$ bits witnesses distance at least $d$.
All its failures lie in at most $`24q^2`$ intervals of the form

```math
H\lt d\le \frac{mH}{m-1}. \qquad (1)
```

Here the $H$ are finite reachable heights. We need no algorithm to
list them. Starting at $`d_0`$, test successive distances. At each failure
replace the proposed onset by $`\lfloor md/(m-1)\rfloor+1`$ and resume there.
On unbounded machines this computable sequence of proposed thresholds
stabilizes after at most $`24q^2`$ replacements at a correct threshold.
There is no stopping signal in this argument.

## Which heights count

A tie type consists of control state and current symbol at equal positions,
using a bit or the left marker. There are at most $3q$ types. Work only
through bit positions before arrival at the right marker. For first hits
we can replace a final marker arrival by a bit, because moves consult the
previous positions.

After a reachable tie of type $`\tau`$, consider paths that split on
the very next move and keep strictly positive separation in that
orientation. If the split leaves the trailer on the left marker, require
it to reach its first bit within $B$ further instructions. The first
configuration with both heads on bits is the first cut, of gap at most
$B+1$. Subsequently use the graph of the [normalization](../logic-syntax-rate/rate.md#from-individual-moves-to-a-finite-graph),
with edges of at most $B$ original instructions ending at a single trailer
advance. Require actual positive one-tape continuations. This definition
restricts the paths being counted and works even on machines with a
reachable stationary-trailer repetition elsewhere.

For each $`\tau`$ and component $F$ in the two disjoint oriented graphs
let $`H(\tau,F)`$ be the supremum of the separations at cuts in $F$ on
these paths, zero for an empty set. There are at most $2S$ components,
hence at most $`6qS=24q^2`$ heights. A finite positive supremum is attained.
A continuation from a tie on a bit depends on that bit and the control,
since a fresh suffix is arbitrary and earlier positions cannot be visited.
At the left marker it has the same property.

## Either a fast prefix or a nearby finite height

Fix $`d\ge d_0`$, let $`h=h(d)`$, and assume **no** finite height lies in
$`[h,d)`$. We prove the prefix assertion. Use a shortest instruction path
to distance $h+B+2$, which exists by unboundedness. No relative
configuration before the hit repeats. Its state, orientation or tie, and
closed interval, possibly including the left marker, allow replay of
the later suffix at the earlier configuration. For each predecessor
gap $a$ there are at most $`2q(2^{a+1}+2^a)`$ possibilities. Consequently
the instruction count is at most $`6q\,2^{h+B+2}`$.

Consider its last tie. After the split, a stretch of more than $B$
instructions through a next trailer move, or with the trailer fixed
all the way to the hit, entails a repeated control and current symbol
pair before trailer advance. With no leader progress the path would
stall. With progress we can already extend the prefix to distance $d$
by repeating the intervening leader bits, using at most $d$ further
bits if we stop at the hit. This also handles a long stay at the left
marker. In the remaining case the cuts above apply and a cut of gap at
least $h$ precedes or coincides with the hit. The final unfinished edge
adds at most $B$. Thus this last tie supplies a type $`\tau`$ with a
short prefix to it and some $`H(\tau,F)\ge h`$.

Among components with this property for **that same type** choose
a minimal one for directed reachability. By assumption its height is
at least $d$. All strict predecessors have height below $h$. Starting
from this tie we may now change the whole suffix. Take a shortest
path in number of edges to a cut of gap at least $d$ in this component.
Before entering it the cut gaps are below $h$, and the entry gap is
at most $`\max(B+1,h+B)`$. After entry the path stays in this component.
Without a positive cycle the gain after entry is at most $SB$, by
removing cycles. But $`d-h=\lfloor d/(4K)\rfloor\gt (S+2)B`$. Thus
the component has a positive cycle.

## Uniform accounting for this target

No two cuts of this shortest path have identical relative configurations,
by the same suffix replay. There are at most $`2S\,2^h`$ predecessor cuts
outside the component. Within it use the [block count](../logic-syntax-rate/rate.md#count-by-the-shorter-side-of-each-block)
at the length $`k\le K`$ supplied by [the finite calculation](lower.md).
Both references to the earlier proof use
`programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate/rate.md`
at `8f535e4d3397f6ec701279cae9ed2f7435829d51`.
The count works for this single target. A shortcut ends in the chosen
component, so it competes with the path just minimized. In detail, with
$`L=\lfloor d/(4k)\rfloor`$ we have $`d-L\le h`$.

- At most $d$ final cuts lack a full span strictly before the last cut.
  Below gap $d-L$ there are at most $`2S\,2^h`$ cuts.
- With deficit at least $H(k)L$ in the notation of the lower bound,
  the mixed record has at most
  $`\lceil\log_2 d\rceil+\lceil\log_2(S+2)\rceil+d-1-L`$
  bits. All records up to this length number at most $`4d(S+2)2^h`$.
- Remaining cuts have at least half the trailer blocks in the small
  event. The $`2^{-L}`$ fraction bound on intervals gives at most
  $`2S\,2^h`$ such cuts.

The trailer position at the end is bounded by the prefix to the tie,
$B+1$ further steps and the number of edges. The final gap adds at most
$d+B$. Including the direct repetition case, the bit length is at most
$`C d\,2^h`$ with $`C=2^{B+12}(S+2)`$. For $`d\ge d_0`$,

```math
1+\log_2(Cd)\le 1+B+12+\log_2(S+2)+\sqrt d\le d/(8K).
```

Since $`h\le d-d/(4K)+1`$, this gives the desired $`2^{\beta d}`$.
Every failure therefore has some finite $H$ with $`h(d)\le H\lt d`$,
which implies (1).

## What the algorithm obtains

The test at $d$ is finite. Use the integer condition
$`\ell^{8K}\le2^{(8K-1)d}`$ to avoid rounding, and enumerate words and
their finite runs up to that length. A failed test is charged to a
height in (1). At or after the next proposed onset the same height
can never be charged again. [Bands.lean](Bands.lean) verifies the
implication, jump and bound on revisions for a supplied finite list
of heights, without needing the heights to be distinct.

If the resulting stabilized distance is $a$, all lengths
$`\ell\ge 2^a`$ satisfy (1) of [the lower bound](lower.md).
Take $`d=\lfloor(\log_2\ell)/\beta\rfloor`$ and extend the witnessing
bit prefix. Then $`d\ge(\log_2(\ell+2))(1+1/(8K))-3`$ and
$`\log_2(\ell+2)\ge d_0\ge48K`$ absorb the rounding loss. So even the
length onset admits a computable approximation with boundedly many
upward revisions.

There is also a terminating bound for long stretches of success.
Given any desired finite interval end function $`b(a)\ge a`$ that is
computable, try $`24q^2+1`$ consecutive candidate intervals of distances,
starting at $`d_0`$ and taking each next start strictly larger than
$m b(a)/(m-1)$. At least one whole interval works. One may increase
the initial start at will. The last trial endpoint is computable from
$q$ and the requested interval function. This guarantee uses no test
for which component has infinite height.

These bounds do not compute a last exceptional length on the promise
of unbounded distance. A finite height can be very large. That fact
alone does not imply a late failure since the prefix bound can still
hold near the height. The [cap comparisons](caps.md) distinguish this
issue from recognition of a given envelope.
