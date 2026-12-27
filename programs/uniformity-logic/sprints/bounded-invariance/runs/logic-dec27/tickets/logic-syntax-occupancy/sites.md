# How many middle positions can actually be read?

This strengthens the [two-reader estimate](projection.md) in a
different direction. The ignored name can now change without
a bound on the number of changes. It suffices that a fixed
ordered window admit only boundedly many placements where the
**middle** bit matters.

Use the same all-input model and the same bit paths. After leaving
the left marker, fix a control state outside the designated states,
two distinct physical names $`U,W`$ for rear and front, and a binary
word $x$ of length $g+1$ between them inclusive. Denote the remaining
name by $J$. Let $M(n)$ be the maximum, over these choices, of the
number of distinct $`h\in[0,g]`$ for which the following hold.

1. On a bit path from the initial vertex realizable at length $n$,
   these are the state, names and closed word, with
   $`J-U=h`$ in position units.
2. Flipping the $J$ bit in the transition table, fixing the readings
   of $`U,W`$, changes the next state or at least one move.

Include ties. The histories witnessing different offsets may
differ. Only the state, named endpoints and the **same whole word**
are fixed. This definition does not require the different histories
to be shortest. It imposes no restriction during requests.
Bit paths extend to longer input lengths, so $M$ is nondecreasing.

**Claim.** Under the unit span bound with any fixed additive
allowance, unbounded span implies for all sufficiently large $m$

```math
P(m)=\Omega_A\left(\frac{\log_2 m}{1+\log_2(1+M(2m))}\right). \qquad (1)
```

In particular the logarithmic lower bound holds if the middle
bit can affect a request-free instruction only within a fixed
distance of an extreme. Even when all three names affect the
instruction, the number of usable placements on the same word
is what counts here. There is no bound on how often the active
names change, nor an assumption about factors absent from an
interval.

A machine saving a diverging factor over the logarithm would
therefore need arbitrarily many **reachable sensitive middle
positions on one fixed window**. The conclusion concerns the
full instruction table, including moves of the middle head itself.

## Transfer to the first use of a bit

Take a shortest prefix as in [projection.md](projection.md).
Fix a request-free component stretch $`S=[s,e)`$ and an order
$`U,J,W`$ nonpositive for $W-U$. In this component any later signed
distance $W-U$ is at most the current one plus $8q$, by deleting
cycles in the independent projection with $q$ states. This applies
even when the names change order. The span of any cut counted in
this order is at most

```math
G_0=\lceil\log_2(s+2)\rceil+b+8q
```

with the fixed integral additive allowance $b$. Put
$`D=\lceil\log_2(2e+2)\rceil+b`$. Consider one span $`g\le G_0`$
with $`g\gt8q`$ that occurs in this order. Let $z$ be its **last**
such cut in the stretch.

Group the cuts counted at this span by control and complete closed
word. There are at most $`q2^{g+1}`$ groups. The offset of $J$ is
distinct at all members of a group by simplicity. Call an instruction
sensitive if its $J$ bit matters as in condition 2, whether or
not $J$ is still in the middle.

Suppose a member $i$ has a sensitive instruction in $`[i,z]`$.
Fix the actual path from $i$ up to the first such instruction, at
cut $t$. From **every member of that group** take the same
continuation up to the test at $t$.

Indeed, relative to the starting position of $U$ the known
interval is identical. Use the same bits as on the chosen
continuation to its right. They are fresh, since $W$ was the
front name at the start. The heads never move left. Until $t$
only the readings of $`U,W`$ can affect the control and any of
the three moves, so the same instructions follow. The $J$ head
may read totally different symbols. Even if it overtakes both
other heads its readings come from the same specified input,
padded with bits if needed. The copies are all realizable at
length $2e$, since their initial cuts are before $e$ and the
additional path has length at most $e$. No equality request or
end marker intervenes. Sensitivity **at** $t$ is the same in
all copies, since the table entries for the two possible $J$
bits have different outcomes with the other two bits fixed.

At $t$ the two projected positions have signed separation $d$.
The actual path still reaches $z$ in the same component. Consequently

```math
d\ge g-8q\gt0 . \qquad (2)
```

The $J$ offsets relative to $U$ have all been shifted by the same
amount. For those now between $0$ and $d$ the fixed control and
closed word at $t$ give at most $M(2e)$ choices. The others are
in $`[d-D,-1]`$ or $`[d+1,D]`$, giving at most $2(D-d)$ choices.
This proves the group bound

```math
M(2e)+2(D-g+8q). \qquad (3)
```

It was only necessary to reach a test of the bit on the copied
word. We make no assumption about the next state it will produce.

## The part after the last use

If a group has no such member, all its cuts lie in the terminal
interval of instructions ignoring $J$ through $z$, starting
immediately after the last sensitive instruction at or before $z$
in $S$, or at $s$ if none exists. This is **one interval for the
span**, shared by all remaining groups. It may be empty. Apply
the [pump and erase argument](projection.md#pump-the-projection-then-erase)
on this interval ending at $z+1$. Its two margins cost $`O_A(D+1)`$
cuts. In its interior no two projections to $`U,W`$ repeat. At
this order and span the projections are exactly the group keys.
The remaining cost is at most $`q2^{g+1}`$ cuts. The argument allows
the very next instruction to use $J$ again.

For $`g\le 8q`$ count all records directly at constant cost.
Summing (3) and the terminal estimates over spans and the at most
six nonpositive orders bounds their total count $N(S)$ by

```math
O_A\left((G_0+1)(D+1)+
  2^{G_0}\big(1+M(2e)+(D-G_0)_+\big)\right). \qquad (4)
```

Here $`y_+=\max(y,0)`$. The sum of the terms containing $`G_0-g`$
uses the convergent series of $`j2^{-j}`$ for nonnegative integers
$j$. The original stretch estimate gives
$`D=O_A(\log_2(s+2))`$, so the first term in (4) is $`O_A(s+1)`$.

## Absorb the possible crossings

Use $`e\le C_A(s+1+N(S))`$ from
[the scale argument](projection.md#count-only-the-nonpositive-orders).
Write $`R=(e+1)/(s+1)`$. Since $`2^{G_0}=O_A(s+1)`$ and
$`(D-G_0)_+\le 2+\log_2 R`$, (4) yields

```math
R\le C'_A(1+M(2e)+\log_2 R).
```

Above a machine constant the logarithmic term on the right is at
most $R/2$. Increasing the constant to cover smaller values gives

```math
e+1\le C''_A(s+1)(1+M(2e)). \qquad (5)
```

Thus even **unrestricted** sensitivity of an outside head does
not cost another placement factor. The estimate uses the maximum
over all inputs to bound the span of the copied histories.

Multiply (5) over the component stretches of a shortest prefix
of length $m$ with $p$ requests. There are at most $8q(p+1)$
stretches, and the requests multiply elapsed time plus one by at
most $`2^p`$. The left-marker part has bounded length. Using
$`M(2e)\le M(2m)`$ gives (1), since this prefix is realizable at
length $m$. For arbitrary tables $`M(2m)=O_A(\log m)`$ from the
span cap alone. The estimate still leaves a gap for such tables.
