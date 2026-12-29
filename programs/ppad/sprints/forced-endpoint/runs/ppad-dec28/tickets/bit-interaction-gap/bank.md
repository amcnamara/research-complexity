# Polynomially many comparisons using private names

**Encoding lemma.** Fix $D$ public binary words of length $p$, indexed by an alphabet of size $D$. Repetitions are harmless. Alice and Bob each privately select $n$ letters with replacement. At position $j$, compare all $n$ pairs of selected bits simultaneously. Let $`E_j`$ be the indicator of equality of the two resulting vectors. Put $`E_0=1`$ and $`E_{p+1}=0`$. Require the parity of the change indices $j$ with $`E_j\ne E_{j+1}`$ if all those indices have the same parity. All other answers are free.

This entire partial communication problem is realized by separate successor and predecessor descriptions at locality two, with **only names private**, on

```math
 m=4n+O\!\left(Dp\log(p+1)\right)
```

vertex bits. Optional zero padding can increase $m$. The communication costs agree in both directions on this family, with no additive message cost. In particular we can take $`D=p=\lfloor n^{1/3}\rfloor`$. Then $`m=\Theta(n)`$ with $`\Theta(n\log n)`$ private bits of input choices per side. The public layout and all truth tables are included in the printing charge $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$. The lemma alone is **not** a communication lower bound.

The [earlier bank](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/wiring.md) used a bit for every subset of $`2p+1`$ times, costing $`2^{2p+1}`$ even for a small set of patterns. We change the control computation and check the effect of every added time.

## Shifted subintervals

Use one-based times. Put

```math
 T=2p+1,\quad d=\lceil\log_2 T\rceil,\quad a=d+1,\quad
 b=a+2p,\quad L=b+d.
```

The $L$ clock coordinates represent time $`0\le k\le L`$ by $`t_i=[i\le k]`$. As before, the successor outputs one, $`t_1`$, then $`t_{i-1}\land t_{i-2}`$ for $`3\le i\le L`$. The predecessor outputs $`t_2,\ldots,t_L,0`$. A mutual pair has tail ending in zero with every one preceded by ones, by composing the two rules. Thus its clocks advance from $k$ to $`k+1`$ with $`0\le k\lt L`$. Each such step really is mutual on the clock coordinates.

For each desired public pattern $`H\subseteq[a,b]`$, take a binary tree of contiguous intervals, starting with $`[a,b]`$ and splitting into halves differing in length by at most one until singletons. Height is at most $d$. For each node $I$ of depth $e$ and each integer shift $`-e\le z\le e`$, install a control coordinate with intended value

```math
 R_{I,z}(k)=[k\in(H\cap I)+z].
```

All translated sets stay within $`[1,L]`$. Each pattern has at most $`(2T-1)(2d+1)`$ coordinates. Different patterns, intervals and shifts may have distinct names even when their values agree.

* At an internal node the successor reads the two children at shift $`z-1`$, taking their OR. The predecessor uses shift $`z+1`$. These child shifts exist at depth $`e+1`$. The set identity for a disjoint union and the time shift give the intended next and previous values.
* At a leaf with empty translated set use constant zero. For a singleton $`\{i\}`$ the successor uses $`\neg t_1`$ when $`i=1`$, and $`t_{i-1}\land\neg t_i`$ otherwise. The predecessor uses $`t_{i+1}\land\neg t_{i+2}`$ with clock positions past $L$ set to zero.

At a mutual pair, both clocks are already forced. Induction **from the leaves at both ends** therefore forces every control coordinate, and the indicated values satisfy every equation. Each output uses at most two input names, including the OR at a parent. These are constraints on the two endpoints of a mutual edge. No sequence of gates within one evaluation is assumed. At time zero all intended bits vanish and the predecessor maps the all-zero controls and clock to zero.

## Active and idle times

Use one public root for colour with $`H=\{a+2j:0\le j\le p,\ j\text{ odd}\}`$, placed first. For each letter $u$ with word $`w(u)`$ and each literal $`h\in\{0,1\}`$ create the following three roots. All sets range over $`1\le j\le p`$.

```math
\begin{aligned}
 A_{u,h}&=\{a+2j-2:w(u)_j=h\},\\[0pt]
 B_{u,h}&=\{a+2j-1:w(u)_j\ne h\},\\[0pt]
 F_{u,h}&=\{a+2j:w(u)_j=h\}.
\end{aligned}
```

There are $`6D+1`$ trees. Refer to each root by its set name with its value evaluated at the input vertex. Give each row and literal a two-bit slot $`(z,w)`$. With Alice letter $u$ and Bob letter $v$ in this row, require

```math
 (z',w')=(B_{u,h}\land w,\ A_{u,h}\land\neg z),\qquad
 (z,w)=(B_{v,h}\land w',\ F_{v,h}\land\neg z').
```

The first pair is the successor output at the tail and the second is the predecessor output at the head. These are the [previous slot equations](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/Slots.lean). An equation $`z=c\land\neg z`$ is impossible for $`c=1`$ and forces $`z=0`$ otherwise. Applying this to $z$ and $`z'`$ rules out overlaps of the tail $A$ with the head $B$, and the tail $B$ with the head $F$. Without conflicts the unique slot values are $`(0,F_{v,h})`$ at the tail and $`(0,A_{u,h})`$ at the head.

Add a **single extra two-bit slot** with equations

```math
 (z',w')=(0,t_b\land\neg z),\qquad
 (z,w)=(t'_{b+1}\land w',0).
```

It is zero on any step with tail time below $b$. At every later tail the feedback equation is $`z=\neg z`$. This removes the entire padded suffix. Without this check the graph would continue beyond the last comparison.

* At all steps with tail time below $a$ no data masks conflict, and the unique payloads are zero on both ends. In particular the zero source has a nonzero successor mapped back to zero. Direct evaluation gives $`P(0)=0`$.
* At time $`a+2j-2`$ a tail $A$ and head $B$ overlap for some row and literal precisely on a mismatch. At time $`a+2j-1`$ the tail $B$ and head $F$ test the same mismatch. If the two vectors agree, the intermediate slots carry their common literal values in $w$, with $z$ zero. The two outside payloads vanish. This gives both edges together, meeting at one vertex. If the vectors differ, neither edge exists.
* No tail remains at or beyond $b$. Thus the only other endpoints occur at times $`a+2j`$ with $`E_j\ne E_{j+1}`$, all with zero payload. The colour root gives $`j\bmod2`$. The unused assignments of auxiliary coordinates and every padded nonzero bit are isolated, by forced controls and zero padding. The clocks with times below $a$ introduce no extra endpoints besides the source.

## Cost, reverse direction and tests

The width before padding is at most $`4n+2+L+(6D+1)(2T-1)(2d+1)`$. The public tables, names and the private choice of the root in each data output give the required printed records directly. Conversely the root name in a fixed literal slot identifies the letter even if two words coincide. These conversions are independent and local. For example the explicit bank can be printed with $`O(m\log^2(m+1))`$ bit work by enumerating the intervals and shifts and using indexed name tables. A scan of either half suffices to recover all private letters given the numbering. No advice about the other input is needed.

Run `python3 -B bank.py`. The [implementation](bank.py) prints and decodes every half, verifies all clocks of length at most 15 directly, checks canonical values at every step, checks decreasing dependencies and tries every two-bit tail per independent slot. This includes the slot that suppresses trailing edges. It compares the entire resulting edge set against the desired paths. The first four cases use the full word lists at those small lengths. The last uses just three patterns over six tests.

| $p$ | $D$ | $n$ | Padding | $m$ | Single change | Multiple, common | Mixed |
|---|---|---|---|---|---|---|---|
| 1 | 2 | 1 | 0 | 234 | 4 | 0 | 0 |
| 2 | 4 | 2 | 1 | 1,047 | 208 | 0 | 48 |
| 3 | 8 | 1 | 2 | 3,402 | 32 | 0 | 32 |
| 4 | 16 | 1 | 3 | 9,823 | 80 | 16 | 160 |
| 6 | 3 | 2 | 2 | 3,320 | 9 | 16 | 56 |

The [prefix ceiling](checkpoints.md) still applies to a single change. The [nonmonotone tests](jumps.md) further limit attempts to obtain an interactive lower bound by compressing conjunctions or structured linear combinations.
