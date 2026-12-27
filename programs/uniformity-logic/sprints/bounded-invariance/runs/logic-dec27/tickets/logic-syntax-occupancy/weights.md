# Transporting a variable displacement

Here is a way to account for failed scans, and a limitation on
using it to certify the end of a row. We use three heads on fixed
size blocks and the physical order $`T\le P\le L`$. At a block
boundary $`L-T=r`$. Mark blocks by a fixed map $w$ to $`\{0,1\}`$ and
write $W$ for the sum on $`[T,L)`$. Use the signed quantity

```math
p=L-P-W.
```

This quantity is for the proof. It need not be in finite control.

## A local rule

Whenever $`T,L`$ advance one block with weights $`u,v`$ respectively
at their old positions, advance $P$ by $1+u-v$ blocks. The
controller can serialize the moves with bounded extra span. In
particular $P$ never retreats. For the new sum $`W'=W-u+v`$,

```math
(L+1)-(P+1+u-v)-W'=p.
```

This works for any stream and for any changes of the marks. On a
sequence of such ticks the necessary and sufficient safety condition
at aligned cuts is $`-W\le p\le r-W`$ for **every** visited sum.
For $`p=0`$ it is automatic. For transport between arbitrary
positive and negative variations one needs bounds on both sides.
For instance a rule allowing all $r$ blocks to become marked can
put $P$ behind $T$ by $p$ blocks if $`p\gt0`$. At the other extreme
a completely unmarked interval is unsafe for $`p\lt0`$.

## Allocating moves before a proposed return

Let $`T=0`$ and $`L=r`$ initially. Consider an attempt to consume $s$
blocks at $`T,L`$, writing only marked blocks. Require a header at
$r$, and let $s$ be the first header seen by $T$. In particular
$`s\le r`$. Advance $P$ by one for each marked block consumed at
$T$, plus $k$ extra advances indicated by the individual blocks,
at most one extra per block. Require that $P$ sees a header upon
stopping at $h$, and forbid consuming a header at $P$. Ignore
the trivial zero-length case. Let $A$ be the number of **unmarked**
blocks originally in $`[s,r)`$. Then

```math
s\le h\le r,\qquad h-s=A+k-p,\qquad p'=p-k .\qquad (1)
```

Indeed the header at $h$ prevents $`s\gt h`$ and the one at $r$
prevents $`h\gt r`$. The new number of unmarked blocks is $A$.
The unmodified rule would have left $p$ unchanged, so the extras
reduce it by exactly $k$. In particular a full scan forces $`k=p`$
without any explicit position test. This permits an attempt to
supply a displacement in unary on a launch and have it checked
by the geometry of a **true** scan. At intermediate cuts the
trailer cannot pass the stopped measuring head on a successful
scan. On a failing scan the controller can insist that $P$ be
at a header whenever $T$ is. To guard prefixes before that
point with $`p\gt0`$ one still needs the corresponding inequality
at each cut. Endpoint checks alone do not justify safety.

If $`s=h\lt r`$, which is the problematic coincidence of
[capture.md](capture.md), the true suffix thus has at most $p$
unmarked blocks. In particular it cannot contain any anchor
requiring more than $p$ unmarked blocks. This bound concerns
the old suffix. It says nothing about an anchor lying inside the
first $s$ blocks.

If the nominal work rows following the header all have weight
one, reading and writing them at unit speed preserves $p'$.
During a final sweep against an all-marked old row, one can move
$P$ **twice** per unmarked output and once per marked output.
Skipping the second advance at $j$ selected outputs then leaves

```math
p''=p-k+j. \qquad (2)
```

This illustrates the distinction between two uses of a framed
sweep. The rule keeps exact accounts of the positions. A second
advance of $P$ may destroy a required comparison of corresponding
blocks at $`T,P`$.

## Why the account alone does not authenticate a row

Take $`s\ge2`$, $`b\ge2`$, $`r=s+b`$ and $`p=1`$. Place unmarked
nonheaders through $`[0,s)`$, a marked header at $s$, and only
marked nonheaders through the rest of the old interval except
for **one** unmarked nonheader at the very end. Then $`W=b-1`$
and $`P=s`$. With $`k=0`$ the measuring head stays still. At $r$
supply a marked header and let the other writes be marked
nonheaders. The two rear heads now coincide at $s$ before
the real header and (1) holds. The header at $s$ could even be
followed by many marked blocks spelling a borrowed computation.
Comparisons between the two rear readings then provide no
validation. Moreover, (2) permits net growth on a succession
of short scans unless one can control the difference $j-k$
on those scans too.

This is an example on a single inherited interval. It gives
no lower bound on the length of an initial path reaching such
an interval. The two constraints to check in an application
are the full range of visited sums and the effect of all
unverified updates on the next launch.
