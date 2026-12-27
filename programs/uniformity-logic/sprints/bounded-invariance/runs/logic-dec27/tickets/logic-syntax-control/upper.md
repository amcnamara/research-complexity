# One forbidden aligned digit gives exponentially small excess

Use the [same all-input model and definition of the infimum](lower.md).
For $`q\ge11`$ let $`r=\lfloor(q+1)/6\rfloor`$. Then

```math
f(q)\le \frac{r}{\log_2(2^r-1)}-1
     \le\frac{4}{r\,2^r}. \qquad (1)
```

This is a family of fixed controls. For any one member, neither its
alphabet nor its control depends on the input length. We give a
[bit transition table generator](counter.py) for the entire family.

## The rows

Fix $`r\ge2`$ and set $`M=2^r-1`$. A digit is an $r$-bit block in little
endian order with value $`x\in\{1,\ldots,M\}`$. Its numerical contribution
as a digit in base $M$ is $`x-1`$. Only the block of value zero is a marker.
Blocks are aligned from the start. No search for a substring is used.

Width $n$ means $n$ digits followed by one marker. In order, write the
$`M^n`$ rows for counter values $`0,\ldots,M^n-1`$, least significant digit
first. Begin with width zero, a single marker. Concatenate these lists for
$`n=0,1,\ldots`$ to specify an infinite bit stream. The machine checks
successive rows on one finite input, with the trailer on the old one.
The intended gap is $(n+1)r$ while reading the old width $n$.

After the two heads move together off the left marker, the leader alone
checks one zero block. Begin each row comparison with carry one. In
lockstep read a block of old value $x$ and new value $y$. The complete
block rules are as follows.

| Incoming carry | Old value | Required new value | After the block |
| --- | --- | --- | --- |
| zero | $`x\ne0`$ | $x$ | copy |
| zero | $0$ | $0$ | begin next comparison with carry one |
| one | $`1\le x\lt M`$ | $x+1$ | copy |
| one | $M$ | $1$ | continue with carry one |
| one | $0$ | $1$ | leader alone checks a zero block, then begin with carry one |

In the last case the new block of value one is an extra digit. Checking
the additional marker grows the gap by $r$. This happens only after
checking that every old digit was maximal, including the empty list
at initialization. After each old marker the trailer is at the first
bit of the new row and the leader ends just past the new marker, or a
check fails. Thus row lengths require no register.

## Exact control on bits

Every successful paired step advances both heads once. Every successful
leader-only step advances just the leader once. All unspecified pairs,
misplaced endmarkers and premature ends reject with no advance. One
invalid carry can also reject on its last paired advance. No state has
an unpaid operation on a block.

There is one start state, one terminal reject state, and two states for
the first paired bit of a block, `+` for carry and `=` for copy. There
are $r$ states `Z` counting down a leader-only zero block. The remaining
five modes have one state per remaining suffix length from one through
$r-1$. In the table a pair lists old bit then new bit. Each suffix
step decrements that length. At its last bit use the exit of the
**resulting** mode.

| Mode | Permitted pairs and next modes | Exit |
| --- | --- | --- |
| `+` | `01` to `G`, `11` to `W`, `10` to `P` | suffix begins |
| `=` | `00` to `C`, `11` to `E` | suffix begins |
| `G` | `00` to `G`, `11` to `E` | `Z` with $r$ zeros left |
| `W` | `10` to `W` | `+` |
| `P` | `10` to `P`, `01` to `E` | reject |
| `C` | `00` to `C`, `11` to `E` | `+` |
| `E` | `00` or `11` to `E` | `=` |

Mode `G` tracks a possible old marker during increment. Mode `C`
does the same during copy. Mode `E` checks equality after a nonzero
old value is established. Mode `W` requires an all-ones old digit and
new value one. For a low old bit one the new low bit distinguishes
`W` from ordinary propagation `P`. A false wrap is caught at the first
higher old zero and a false ordinary increment on an all-ones digit
rejects when `P` runs out of bits. Either failure precedes any
leader-only step. Only a complete `G` suffix can enter `Z` after
initialization. Mode `Z` exits to `+`.

This costs $`4+r+5(r-1)=6r-1`$ states, including marker handling and
rejection. An empty set of accepting states suffices for the distance
question. A convention requiring a separate unused accept state would
charge $6r$ instead. Each paired block costs $r$ original instructions
and the additional marker costs $r$ more only at expansion. The alphabet
decoder is precisely the table above. No counter digit is held in full.

## Every growth step and the limit

Induction starting with the empty marker row forces all completed rows
before a successful expansion. Even a partly checked additional marker
follows a verified carry through the entire previous width. The $j$-th
bit of the extra marker increases the distance by one only after reading
that very bit as zero. Landing on the right marker charges the new gap.
An incomplete paired block, a false carry or a failed zero check cannot
add a further unearned step.

Write $`L_{-1}=0`$ and set

```math
L_n=r\sum_{a=0}^n(a+1)M^a .
```

Exactly $`L_n`$ bits contain all rows through width $n$. For
$`1\le j\le r`$ the first length at which distance $nr+j$ can occur is

```math
L_{n-1}+nr+j . \qquad (2)
```

For $`n=0`$ these are just the initial zeros. For $`n\ge1`$ the previous
width has been completed, the new $n$ digits have already been
read by the leader, and $j$ marker bits have been consumed. The prefix
of the stated stream of exactly that length realizes the distance.
It also works with any further suffix. This proves (2) on the maximum
over all inputs including truncations.

On $`L_n\le\ell\lt L_{n+1}`$ the gap maximum lies between $(n+1)r$
and $(n+2)r$. Since
$`\log_2 L_n=n\log_2 M+O_r(\log(n+2))`$, the ratio to
$`\log_2(\ell+2)`$ tends to $`r/\log_2 M`$. Finally
$`\log_2 M\ge r-1`$ and
$`-\log_2(1-2^{-r})\le2\cdot2^{-r}`$ for $`r\ge2`$ by
$`-\ln(1-z)\le z/(1-z)`$ and $`\ln 2\gt2/3`$. This proves (1).

## Finite checks

Run `python3 -B counter.py` from this directory. The table has an
instruction for all sixteen pairs of symbols at every nonterminal
state. A separate arithmetic generator computes the rows and growth
positions. The run checked 174,752 old and new block pairs with incoming
mode for $`2\le r\le8`$, all 131,068 word and width combinations through
length 14 for $`2\le r\le5`$, and 3,141 one-bit changes on prefixes
through growth. The longest stream in these checks had 4,602 bits.
The exact counting and unbounded limit use the argument above.
