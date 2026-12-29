# Where the description hypothesis matters

[Socket estimate (5)](sockets.md) at `893d29e39f70d80513b86acdc3233872f70acc88` · [Fixed experiment](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`

## One correct implementation outside every fixed depth

Take $`j=\lceil\log_2\ell\rceil`$, with $`\ell=\log_2 P`$. Here is a full separator within the physical cap whose first $j$ producers have at most $`2P`$ leaves each, use a common subcomputation on linearly many ports, and have no polynomial-size fixed-depth positive descriptions. The early NOTs change actual answers in the free part of the promise. This separates the two sufficient hypotheses on implementations. It makes no necessity claim about an optimal redesign.

**An interval of free answers.** Fix a vertex $u$ of the simple four-regular host. The lower word permits precisely $`1100,1010,0110`$ there and just $0000$ at every other vertex. The upper word has the same three entries at $u$, requires the address at the opposite end of every edge incident to $u$ to be zero, and allows everything else. The upper word admits no coherent row, since it forces $0000$ at $u$. No common table column covers the lower word. Add the three local equations at $u$ modulo two. On each incidence the entry at address one occurs an even number of times, leaving the entry at zero. Adding the equations at all other vertices now cancels each edge twice against an odd right side. Let $A$ be the AND of the bits in the lower word's support and $B$ the OR of the bits outside the upper word's support. Every positive has $B=1$, every negative has $A=0$ and the interval $A=1,B=0$ is free. Its unfixed ports number $`\Theta(P)`$.

**Positive formulas.** On the free ports choose $j$ disjoint groups of $m$ pairs, $`m=2^{\lfloor\ell/2\rfloor}`$. There is room since $`2jm=o(P)`$. Let $G$ be the OR on another $`\Theta(P)`$ free ports. In each group build two positive formulas representing even and odd parity when a pair is $`(1-y_i,y_i)`$. Leaves are the two supplied ports. Combining the answers on equal halves gives

```math
 (E,O)=\big((E_L\land E_R)\lor(O_L\land O_R),
             (E_L\land O_R)\lor(O_L\land E_R)\big).
```

Each formula has $`m^2`$ leaves by the recurrence with four half-size children. The $i$th NOT input is $`H_i=G\lor O_i`$ using the odd formula of group $i$. All its leaves are positive. The complementary setting is only a test of description depth. There are no input complement gates in the implementation of $`H_i`$. The actual gate count for all these producers is at most $`P+jm^2`$ by sharing $G$. The descriptions each have at most $`P+m^2\le2P`$ leaves even counting $G$ afresh. Each input of $G$ is essential on the full cube by setting the other inputs and the odd formula to zero.

**Connecting the gates.** Use the [reviewed width-four separator](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) $F$ with any gates having only constant ancestors folded out. Define

```math
 g=B\lor\bigvee_{i=1}^j\neg H_i,\qquad
 y_a=x_a\land g\quad(1\le a\le P),\qquad
 F'(x)=F(y)\lor A(y).
```

On positives $y=x$. On negatives $`y\le x`$ is negative by closure. On the free interval the answer is $g$, since zero is negative and $A(x)=1$. Setting $G=0$ and choosing complementary pairs shows that each of the $j$ NOT results can affect the output with the others fixed. Every remaining NOT in this DAG depends through a gated port on every early NOT. Thus in any topological order the first $j$ are exactly this set. Each is independent of earlier NOTs as a producer. The wrapper uses at most $`jm^2+O(P+j)`$ physical gates in addition to $`O(P^6)`$ for $F$, eventually below $`P^8`$, with at most $`j+\lceil\ell\rceil-16`$ NOTs. This example spends $j$ additional NOTs.

**Why depth fails.** For any one of these producers set $G=0$, fix unused ports and substitute the complementary pairs. Any polynomial-size fixed-depth positive description on the full cube would give the same kind of unbounded fan-in circuit with input literals for parity of $`m=\Theta(\sqrt P)`$ bits. This contradicts [Håstad, STOC 1986, section 4, Theorem 1](https://johanhastad.se/largesmalldepth.pdf), an established comparison.

The qualitative implication can also be read off the [reviewed switching calculation](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/survival.md) directly. At each of $h$ fixed depth levels use independent restrictions, star probability $`1/(1+64W)`$ and fair fixed bits, $`W=\lceil C\log_2 m\rceil`$. Replacing a star by either bit multiplies probability by $32W$. Bottom fan-in is a width-one DNF or CNF. A child tree of depth at most $W$ supplies either form of width at most $W$ for combining at its parent. In the reviewed term-by-term encoding, at each of $r$ queries the record has at most $4W$ choices for literal position, answer and end of term. The resulting bound per node is at most $`\sum_{r\ge W}8^{-r}\le2\cdot8^{-W}`$. Choose $C$ large for the polynomial size, so some restriction has both final tree depth at most $W$ and more than $W$ live variables. Indeed the expected live count $`m/(1+64W)^h`$ dominates $W$ and its variance is at most its mean. Parity or its complement still needs every live bit on each path. This contradicts the depth bound using only the elementary switching argument.

## Why the shared rank test escapes

Inspect the [pinned selector](https://github.com/amcnamara/research-complexity/blob/77502b1a38b160fc759a7eb50fb447cf271af927/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix/prefix.md#a-fixed-separator-with-an-ordered-rank-selector). It uses $`D=\Theta(P)`$ **crossing incidences** in its bounded groups, counting both ends. Here $D$ is the selector's parameter. The earlier table-cone argument of PREFIX counts cells of one implementation. The following test lower bounds the size of any monotone formula describing a particular producer on all input words.

At every vertex enable the all-zero tuple. For each crossing incidence enable its unit tuple by its own independent bit. Disable all other tuples. Within a group the zero boundary vector and each enabled unit vector extend by zero internal edges. No other coordinate can occur. The affine hull is therefore the coordinate subspace on those enabled incidences. Its dimension counts the enabled bits in that group, even when several are at one vertex. The total rank $r$ is their ordinary Hamming weight. The two ends of an edge can vary independently here because a **local list** precedes the test for agreement across groups. In fact the all-zero row always works on these words.

For $`k_*=\lceil\log_2\lceil(D+1)/4\rceil\rceil`$, put $`t=4\cdot2^{k_*-2}`$. The root reads $`[r\ge2t]`$. Freeze only its NOT output high. The second producer reads

```math
 [r\ge t]\ \lor\ \big([r\ge2t]\land[r\ge3t]\big)=[r\ge t].
```

This includes the still live **positive** root wire. Since $`2t\le D\lt4t`$ eventually, the smallest one and zero certificates have sizes $t$ and $`D-t+1`$. Any formula describing this frozen producer has at least $`t(D-t+1)=\Omega(P^2)`$ leaves by [the product inequality (4)](proof.md#force-a-positive-prefix). Substitution costs no extra leaves. Even if agreement were required only when the first NOT output really is high, the two adjacent layers $`t-1,t`$ occur there. Monotonicity then fixes the whole threshold. This explains the first failed description premise by the second producer. It says nothing about a lower bound on the physical cost of arbitrary redesigns, or whether an unrestricted growing saving exists.

## Controls

Run [examples.py](examples.py) with Python 3. It checks 2,326 parity and monotonicity cases. For the five-vertex complete graph it tests all 1,024 edge assignments and all 1,048,576 common tables for the free interval. It checks the wrapper truth conditions, 5,632 local lists with multiple incidences at a vertex, and 525,780 frozen threshold values. The general constructions and depth comparison are hand arguments.
