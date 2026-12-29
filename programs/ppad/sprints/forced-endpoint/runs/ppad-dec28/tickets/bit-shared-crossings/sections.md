# Programming the colour with almost all name bits free

This is a family of restrictions of the [full explicit input](pins.md). It gives a [total gate cost for unrestricted circuits](size.md), regardless of a private cut. In each restriction the remaining inputs vary **independently over the entire cube**, and every pair has a single source path and no other edges. All vertices outside that path are isolated. The path has at most five edges.

## Printed variables

Let $`\ell=\lceil\log_2(m+1)\rceil`$ and $`N=2m(6+2\ell)`$ with the two arity bits, two one-based name fields and four table bits per row. For large $m$ take

```math
 r=\ell-2\lceil\log_2\ell\rceil,\qquad D=2^r,\qquad B=D .
```

Use coordinates 1 through 30 for colour, a clock and guards. Reserve eleven consecutive blocks of $D$ coordinates with starting labels $`B+hD`$, $`0\le h\le 10`$. For small tests one can use any positive $r$ and a multiple $B$ of $D$ at least 31 with $`B+11D-1\le m`$. Every other coordinate is a data row. Each map contributes

```math
 n=2r(m-30-11D)
```

data pins, the low $r$ bits of **both** printed names of every data row. Write $x$ for these pins in $S$ and $y$ for those in $P$. For large $m$, $`D=O(m/\ell^2)`$ and $`r=\ell-O(\log\ell)`$, so $`2n=N-o(N)`$.

Every setting below fixes all other pins to constants before varying $`x,y`$. Identify a data pin by its row, field and bit position within the field. For **each** indicated choice of indices, the colour on the whole cube can be set to

* $`y_i`$ or $`x_i`$,
* $`x_i\land x_j`$ or $`x_i\oplus x_j`$ for distinct $`i,j`$,
* $`x_j\land(x_i\oplus x_l)`$ for distinct $`i,j`$ and any $l$ whose row differs from both their rows.

The variables $`i,j`$ may occupy the same row, even the same field. No earlier computation gets to choose which of the data pins matter. One circuit must cover **all** settings. This is the point of using a family of restrictions in the [count](size.md).

In a data record select a block by fixing the high bits of a name. Its low bits are an arbitrary offset $`z\in[0,D)`$. Blocks 0 and 10 are always zero, with constant zero outputs in both maps. Unused data records OR these two blocks. Unused first or second fields of otherwise active records read block 0 or 10 respectively, keeping the first printed name strictly smaller. Every unused auxiliary record is constant zero. All gates of the construction use at most two names. In auxiliary records order names numerically and permute the truth table accordingly. Names refer to coordinates of the input vertex of the map, never to another output evaluated in the same step.

## Clock

Write primes for the head of a candidate edge, so primed equations are successor rows, unprimed equations are predecessor rows. Use a clock of length $L$ at coordinates 2 through $`L+1`$, with out-of-range high indices interpreted as zero. Its equations are

```math
 t'_1=1,\quad t'_2=t_1,\quad
 t'_a=t_{a-1}\land t_{a-2}\ (3\le a\le L),\qquad
 t_a=t'_{a+1}\ (1\le a\le L).
```

Every tail has $`t_L=0`$ and $`t_a=t_a\land t_{a-1}`$ for $`2\le a\lt L`$. Thus the only possible clock steps are the prefixes of $k$ ones to the prefixes of $`k+1`$ ones, $`0\le k\lt L`$. At time $k$ the bit $`t_a`$ means $`k\ge a`$.

## Selecting a predecessor bit

Use $`L=2`$ and the colour equations $`c'=\neg t_1`$ and $`c=t'_2`$. In the requested predecessor row $d$ read block 1 in the chosen field and use OR. At each coordinate $w$ of that block let $`w'=t_1`$ when the desired offset bit of its label is one, and zero otherwise. Set $`w=0`$ through the predecessor. Call the single extra guard at coordinate 4 $g$, with $`g'=d\land\neg g`$ and $`g=g'`$. Here and below a coordinate label used in a logical expression denotes its vertex bit.

The tail value $d$ is zero on the first step and the selected $`y_i`$ on the second. The guard has the unique zero solution when $`d=0`$ and none otherwise. All other payloads are forced. The first step is genuine from zero. Its red head is the sink if $`y_i=1`$. Otherwise the only further step has that same tail and a blue head. Directly $`P(0)=0`$. These are all possible mutual edges.

**Why the asymmetric list of tests matters.** The earlier [fixed-successor result](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/slice.md) already rules out XOR in the following case. With $S$ fixed and only two bits in distinct predecessor rows varying freely, the four promised colours cannot be XOR. Follow the common successor orbit up to the first step failing mutuality for any of the four inputs. Such a step exists by finiteness and the valid source, since a mutual path from the source cannot repeat. One failing row already fails independently of at least one bit. Holding its inputs fixed makes two of the four paths end at that same vertex. This contradicts the required two different colours. This obstruction explains why we charge the two halves at different rates.

## Holding a successor observation without stray edges

Take $`L=5`$. Up to three data rows serve as sensors. A sensor $d$ turns on at time $b$, where $`b=2`$ or $`b=4`$. Its successor, constructed below, produces the same requested bit at **all** head times at least $b$, and zero at earlier times. First arrange for every mutual edge to have the corresponding tail.

In the predecessor data row $d$ read a dedicated block from 7 through 9 as first field and the high zero block as second field, with table OR. Every coordinate $w$ of the dedicated block has equations

```math
 w'=t_b\land d,\qquad w=t'_{b+2}\land d'.
```

Whatever the low predecessor name, $`d=t_b\land d`$. This forces zero before $b$. After $b$ this equation alone would allow an arbitrary payload.

For each of the two literals $`A(d)=d,\neg d`$ give this sensor a disjoint four-coordinate guard. Its equations are

```math
\begin{aligned}
 a'&=t_b\land\neg u, & v&=a', & g'&=v\land A(d), & u&=g'\land\neg A(d'),\\[0pt]
 v'&=t_{b-1}, & a&=t'_{b+2}, & u'&=0, & g&=t'_{b+2}\land A(d').
\end{aligned}
```

There are at most 24 guard coordinates. Substitution in the first line requires

```math
 u=t_b\land\neg u\land A(d)\land\neg A(d').
```

After activation, any disagreement between $d$ and $`d'`$ makes one guard impossible. Otherwise the unique solution in both guards has $`u=0`$. Together the equations force $`d=t_b\land d'`$. There is no free copied payload. The second line makes the forced values match at consecutive steps. In detail, at vertex time $k$ the bit $v$ is one from $b$ on, $a$ is one from $`b+1`$ on, and $u$ is zero. The bits $w$ and $g$ are zero before $`b+1`$ and thereafter equal the stable observation and its chosen literal respectively. In particular this works for a negated literal even at the source.

## Setting the observed values

Use blocks 1 through 6 in successive pairs, one pair per sensor. Each selected field has its own block within that pair in printed order. For the three-variable test use the row containing $l$ as an early sensor $E$ with $`b=2`$. Its chosen field reads a block whose offset $z$ determines the desired low bit. When this bit is one give the block coordinate the equations $`w'=1`$ and $`w=t'_2`$. Use zero equations when it is zero. The data row uses OR with the unused field. Thus this block is active from vertex time one, and $E$ observes $`x_l`$ from vertex time two. With no early sensor omit all uses of $E$.

Every remaining queried row is a late sensor with $`b=4`$. Its field observes the specified data bit, except that $i$ in the three-variable test contributes $`x_i\oplus E`$. The combination of two contributions is XOR for the two-bit XOR test and AND for the other two nontrivial tests. In a single field combine its contributions directly at each offset. For a fixed offset this produces a constant or a literal of $E$, since the offset fixes the requested bit or bits of that field.

* For value zero, use the zero equations. For value one, use $`w'=t_2`$ and $`w=t'_4`$.
* For a literal $A$ of $E$, use $`w'=t_2\land A(E)`$ and $`w=t'_4\land A(E')`$.

These coordinates have the desired value from vertex time three. For two active fields of one row, combine them in its successor table. For one active field use OR with the unused field. When there are two late rows, combine their observations in $`c'`$. With only one late row copy its observation to $`c'`$. Set $`c=0`$ through the predecessor. Both possible combinations applied to two zeros give zero. The first nonzero colour can therefore occur only at vertex time five.

To check all mutual edges, fix any possible clock step. The early block values are determined by the clock, so the early head is fixed. Its tail and guards are then forced by the preceding equations. This fixes both ends of every late address block. The late heads, tails, copies and guards are now forced in that order. All other rows and the colour are determined. The time profiles just given satisfy every row and coincide between consecutive steps. All initial coordinates vanish, $`P(0)=0`$ by inspection, and the first head has a nonzero clock. Thus there is exactly the intended five-edge path and its final colour is the desired function even when both queried late bits are in the same row.

## Replay

[full.py](full.py) builds the printed control settings, changes only the actual low pins, decodes the two record arrays, enumerates all clock candidates and checks the feedback choices after the forced substitutions. It tests the matching of consecutive vertices, both map equalities, source conditions, length and colour. For the two larger runs every selected bit pattern is tested with deterministic pseudorandom values elsewhere. The first run enumerates all eight data pins for every setting.

| $m$ | $r$ | Pins per half | Control settings | Blue | Red |
|---|---|---|---|---|---|
| 54 | 1 | 4 | 40 | 6,400 | 3,840 |
| 55 | 1 | 6 | 144 | 594 | 246 |
| 77 | 2 | 12 | 960 | 4,716 | 1,764 |

[Selectors.lean](Selectors.lean) proves `feedback` and `last_edge` for the reduced Boolean equations. The complete construction and forcing order are hand proofs. See [replay commands and coverage](size.md#verification).
