# When the additive allowance can be removed

> The later [unit theorem](unit.md) handles all fixed allowances
> directly. This earlier argument compares constant delays.

**Conditional normalization under `syntax`.** Write
$`L(m)=\lceil\log_2(m+2)\rceil`$. For a fixed machine obeying the cap
with allowance $b$, put

```math
e_{ij}=\limsup_{m\to\infty}
\left(\max_{\text{words of length }m,\ \text{cuts}}(p_i-p_j)-L(m)\right)
\quad(i\ne j),
```

where $`p_i`$ is the position of head $i$. Include all the charged cuts
in [windows.md](windows.md). Each excess is an integer at most $b$ or
minus infinity. Use an edge from $i$ to $j$ of weight $`e_{ij}`$ for
each finite excess.

Suppose every directed cycle has nonpositive total weight. One can then
build a machine of the same type with **zero allowance**, preserving
unboundedness if present. This is an existence statement. No way to
compute the excesses from the original promised machine is assumed.

Choose nonnegative integer delays $`a_i`$ with

```math
e_{ij}+a_i-a_j\le0.
```

For example, give $`a_j`$ the maximum weight of a walk ending at $j$,
including empty walks. Removing cycles never lowers its weight, so a
simple path realizes the maximum. Conversely a positive cycle precludes
these inequalities by addition. In particular, the normalization applies
when the heads have a fixed weak order up to bounded errors over all
sufficiently long inputs. Crossings of bounded extent need no detection.

After skipping a fixed prefix of length $r$ in lockstep, simulate on
the suffix of length $m$, using the last skipped bit as a virtual left
marker. On shorter inputs reject in lockstep. Head $i$ physically reads
at

```math
r+\min(p_i+a_i,m+1).
```

Fill the lookahead by initial individual advances at cost in span at
most $`a=\max_i a_i`$. The queue of $`a_i`$ previous symbols supplies the
virtual read, or use the current symbol for delay zero. Treat the
virtual marker specially in the initial control. Continue the symbol
stream by repeating EOF for buffer purposes. Each logical advance pushes
the physical symbol into the queue and advances the physical head, with
the ordinary clipping. At virtual EOF the head can simply stay.
These rules implement simultaneous instructions, including a move
entering a halt, without any order observation.

For all sufficiently large $m$, every untruncated shifted difference
$`p_i+a_i-p_j-a_j`$ is at most $L(m)$ by integrality and the limsup
inequalities, also on missing edges. Applying the same clipping function
to all shifted positions cannot increase their span. Thus the physical
span is at most $L(m+r)$. Choose $`r\ge1`$ so that $L(r)$ covers $a$ and
all $m+1$ for the finitely many smaller suffix lengths. This charges
initialization and all short inputs. Every virtual position is advanced
by between zero and $a$ after subtracting $r$, so unboundedness survives.
The prefix only pays for bounded exceptions. A fixed prefix alone would
not remove an arbitrary positive asymptotic allowance.

## A necessary obstruction if the two answers differ

Suppose an unbounded example exists for $b$ but none for zero. We may
restrict the original simulation to inputs starting with any chosen
finite bit prefix $w$. For the initial check in this restriction use
fixed lookahead of $`|w|`$ at all heads, then run the virtual machine by
the same queues. A mismatch can reject during initialization. This
check alone can have a finite startup cost. In the normalization above
one can instead add $`|w|`$ to **all** delays and include the check at
initialization, increasing the padding to cover that cost. On matches
this common addition cancels in all untruncated differences.

Define the excesses using only inputs beginning with $w$. At every
prefix still allowing unbounded growth there must be a positive cycle,
by the same normalization. In fact some single positive cycle persists
over all further restrictions that still allow unbounded growth, after
a suitable initial restriction. To see this, truncate each excess from
below at $-2b$, including minus infinity. A positive simple cycle uses
at most three edges of weights at most $b$, so this truncation cannot
create such a cycle or change any of its weights. The six truncated
entries take only finitely many values and cannot increase upon further
restriction. Among prefixes allowing unbounded growth choose one with
minimum sum of truncated entries. All its extensions still allowing
unbounded growth have the identical truncated vector, proving persistence.

This is a necessary condition for distinct answers at zero and positive
allowance. A cycle is an obstruction to these particular constant
offsets. It does not construct a counterexample or preclude other
normalizations.
