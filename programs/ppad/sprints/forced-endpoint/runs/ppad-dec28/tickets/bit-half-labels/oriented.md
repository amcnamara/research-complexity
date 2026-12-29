# When witnesses must preserve orientation

Use the four [rounded groups](half.md), with the same exact first bit. Strengthen the requirement in both directions. Every nonzero new **source** should have a sufficiently close old nonzero **source**, every new sink a sufficiently close old sink, and conversely. Here closeness always includes equality of colour and distance at most $`\lfloor(m-1)/2\rfloor`$. The eight-stage construction alone can create a new source in a group containing only old sinks. The following variant meets the stronger requirement with either fixed list still making $O(m)$ physical reads.

## Keep a prefix and separated pairs

For each index of the fixed tables take $S$ to be the groups of old nonzero sources, $T$ the groups of old sinks. There is at least one sink. The total number of sinks is one more than the number of nonzero sources by balance, so if $S$ is empty, $T$ is a singleton. For malformed or invalid indices use empty $S$ and $`T=\{0\}`$. Choose $`d=\min T`$.

Apply [the device](device.md) with $K=36$. Give times $1,2,3,4$ groups $0,1,2,3$ respectively. For each ordered pair $i,j$ of groups, give times $`a_{ij},a_{ij}+1`$ groups $i,j$ respectively, where

```math
                      a_{ij}=5+2(4i+j).
```

All times from 5 to 36 are covered once. Keep precisely the edges with tail times

```math
            0\le t\le d
       \quad\text{or}\quad
            t=a_{ij}\quad(i\in S,\ j\in T).                        \qquad (5)
```

As before these rules on table **indices** determine constants. Edge zero is automatic. The zero path ends with group $d$. The step at time four is absent. Each retained later edge has the step before and the step after absent, including the boundary at time 36. Its source has group $i$ and its sink group $j$. There are $`|S||T|`$ nonzero sources and $`1+|S||T|`$ sinks. When $S$ is nonempty, the product covers both sets. When it is empty, the zero path already covers the only sink group. The two directions of the matching follow because any old endpoint in a group is close to its representative. This does not require a bijection, preserve endpoint multiplicities or match the components of individual answers.

## Realizing the time labels at locality two

A fixed bit of the label is prescribed by a subset $A$ of the positive times. We give a fresh coordinate the value $`[t\in A]`$ at each time $t$. Both its values on a candidate step must be forced, including at a step with no adjacent retained steps. The backward map must still vanish at zero.

For an empty set take both rows zero. For an integer interval $A=[i,j]$ take

```math
       F_A(x)=x_{i-1}\land\neg x_j,\qquad
       G_A(y)=y_{i+1}\land\neg y_{j+2}.                             \qquad (6)
```

Each subscript denotes a fresh copy of the corresponding clock layer. Substitute the virtual layers as in the device and simplify, including dropping the entire backward test if $i=K$. On a step $`t\to t+1`$ the rows give membership at $t+1$ and $t$, respectively.

For a noninterval define

```math
       A^-=\{i-1:i\in A\},\qquad
       A^+=\{i+1:i\in A,\ i\lt K\}.
```

Partition each into at most two nonempty parts of size strictly below $`|A|`$.

* If zero occurs, isolate it and take the remainder. Zero can occur only in $`A^-`$.
* Otherwise split at the middle gap between runs of consecutive integers, using the later gap in a tie. A single run needs no split. It can arise here only if $`A^+`$ lost the last point of $A$.

Use a separate recursive copy for each positive part, even for equal sets. The forward row takes the OR of the parts of $`A^-`$ on $x$. For the exceptional part $`\{0\}`$, negate a fresh first-layer input inside this row. No physical coordinate should be one at time zero. The backward row takes the OR of the parts of $`A^+`$ on $y$. Each part consumes one name at its parent, including the negated input. Single inputs use unary rows.

Induction on $`|A|`$ forces the values of every child at both ends. Consequently the two rows force membership at $t+1$ and $t$, and those assignments satisfy both equations. The backward row vanishes on zero since its parts are positive. On all permitted steps the assignments to the auxiliary coordinates are unique and depend only on time. No condition on other components is needed. The induction is finite with size bounded solely in terms of $K$.

Use one such tree for times in groups 1 or 2 and $m-1$ disjoint trees for times in groups 2 or 3. Their root coordinates come first, in that order. They provide exactly the label in (5). This replaces all the extra label rows of the eight-stage version.

## Counting the two lists

For a tree let $u,v$ count forward and backward names, $h$ its largest number of clock reads **at any one layer**, and $n$ its number of coordinates. For (6) count the remaining physical taps after substitution. At every split add the number of parts on that side and **both** directional costs of every recursive tree to their respective totals. Add one node per physical coordinate. Sum the taps by layer, including the negated first-layer inputs, before taking their maximum. [The finite count](orientation.py) gives

| Root | $u$ | $v$ | $h$ | $n$ |
|---|---|---|---|---|
| Colour | 282 | 277 | 27 | 141 |
| One tail position | 242 | 239 | 21 | 123 |

Reserve $R=6+27+21(m-1)$ clock copies per layer. Each tree has its own range of copy indices beginning after the first six. Within a tree assign distinct indices **within each layer**. Each clock tap consumes at most the third use, and every auxiliary tree coordinate is read at most once in total. The original clock, markers and tests retain their use guarantees.

On every print the counts before the 35 tests are

```math
\begin{aligned}
 f&=35R+34+71+282+242(m-1)=977m+565,\\[0pt]
 g&=35R+69+277+239(m-1)=974m+527.
\end{aligned}
```

With $`B=2^L`$ the two possible choices give $(f+70,g+35(B+1))$ or $(f+35(B+1),g+70)$ forward and backward. Each old print bit occurs 35 times in the small list and $35B$ times in the large one. For the width take the least multiple $P$ of $B$ at least $36R+72+141+123(m-1)$ and use $M=P+70B$. This leaves space for every marker and latch even before accounting for marker placement in the banks. Print every reserved row. Thus $`M=\Theta(m+2^L)`$ and the description still costs $`\Theta(L2^L)`$ for the full old format. The linear bound also follows directly from the finite recursion without the numerical table.

## Adverse examples

* On old words $(c,a,b)$ use successor $(c,1,a)$ and predecessor $(c,b,0)$. The two paths are $`000\to010\to011`$ and $`100\to110\to111`$. Here $`S=\{1\}`$ and $`T=\{2,3\}`$. The new primary sink is at time 3 and the detached edges are $`17\to18`$ and $`19\to20`$. Both colours survive, with only red nonzero sources. The old distinguished path was blue. Matching its particular terminal colour on mixed prints is outside the requirement. If desired one may choose its sink group as $d$ in (5) since the proof uses only $`d\in T`$.
* The red path $`00\to10\to11`$ has $S$ empty and $`T=\{2\}`$. Only the first three steps survive.
* For the **eight-stage** version consider the old blue path from zero to the second unit word and then the sum of the second and third unit words at width eight. The only group is zero. Cutting just the step at time one leaves $`2\to\cdots\to8`$. The last sink has all seven tail bits set, hence five errors against a budget of four. Rule (3) removes all seven later steps.

[Oriented.lean](Oriented.lean) checks the primary endpoint conditions, coverage of the later times by pairs, both adjacent gaps and the interval identity. The recursion and allocation are hand proofs. [orientation.py](orientation.py) evaluates every tree row at both ends of every candidate step and tests the backward rows at zero. It checks the schedule for the 225 pairs of nonempty group sets and the four remaining singleton cases, and enumerates the three small old controls above. These are synthetic tests of the additional rows and the schedule. They use the bank theorem separately.
