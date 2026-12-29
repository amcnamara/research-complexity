# One extra pair, one path and one changed table entry

Given a Boolean circuit with output $H$, the following controls account for **every mutual edge**, including disconnected ones. They use the [forced bit conventions](../../../../../../CONTROL.md) at `42aa24a52fe90123a9fdf7eb7d71019900045588`. The table describes the intact cases. The switches below also test mixed inputs.

| Locality | Observable equal to $H$ | Forced colour |
|---|---|---|
| $2$ | Number of sources other than zero | $b$ |
| $3$ | Number of red to blue crossings on the only path | $b$ |
| $3$ after changing one table entry at $b=0$ | Same crossing count | $H$ |

## Printing the controls

Each input is a gate holding one free bit. All other gates have at most two earlier inputs. Let $g\ge1$ count all gates, with the output last. Gate $i$ has rule $`G_i`$ and value $`a_i`$, so $`H=a_g`$.

Fix the locality $K$ first. Use $`1^m0`$ followed by rows for $S$ then $P$ in vertex coordinate order, starting with colour. With $`w=\lceil\log_2(m+1)\rceil`$ and $`a=\lceil\log_2(K+1)\rceil`$, each row has an $a$-bit arity, $K$ one-based $w$-bit names and $`2^K`$ table bits. Pad unused names and trailing entries with zeros. Order the addressed entries lexicographically. The length is

```math
N=m+1+2m(a+Kw+2^K)=\Theta_K(m\log(m+1)).
```

In both templates $`m=O(g)`$. Given the gate list, local rows and names can be printed by a uniform scan with index arithmetic, in polynomial time even on tapes. No circuit evaluation is needed. **Each free input occupies exactly one printed bit.** In the path template a noninitial input gate has table $`(0,x_i)`$ on one clock bit. The initial one just has table $`(x_i)`$. Constants are nullary in the pair template. The varying inputs form a literal subcube at fixed wiring.

## A pair for each fixed point

Use $`F:\{0,1\}^k\to\{0,1\}^k`$ with two-local outputs. For bits $b,d$, tag $t$, phase $r$ and word $z$, take $`m=k+3`$ and

```math
\begin{aligned}
S(c,t,r,z)&=(b\oplus dt,t,1,F(z)),\\[0pt]
P(c,t,r,z)&=(bt,t,0,tz).
\end{aligned}
```

Here $`tz`$ multiplies each bit by $t$. All occurrences of $b,d$ are constants in local tables. A mutual edge starts precisely at a fixed point of $`P\circ S`$. With tag zero this forces the all-zero source, whose successor is $`(b,0,1,F(0))`$. With tag one the only edges are

```math
(b,1,0,z)\longrightarrow(b\oplus d,1,1,z)
\qquad\text{for } F(z)=z.
```

The zero vertex is fixed by $P$. Every edge goes from phase zero to one, so the listed edges are disjoint and all other vertices are isolated.

Put $`k=g+1`$. The first $g$ outputs of $F$ evaluate the gate rules on the proposed word. The last output is $`(\neg z_g)\land(\neg z_{g+1})`$. Topological induction forces the first $g$ fixed-point bits to be the correct gate values. The last bit has exactly one choice, zero, when $H=1$, and no choice when $H=0$. This gives exactly $H$ extra sources and $`1+2H`$ non-distinguished endpoints. At $d=0$ all are colour $b$. At $d=1$ the graph is mixed precisely when $H=1$. In every case the first entry of the first row returns $b$.

## A single path whose excursion has value $H$

Here $`L=g+3`$ and $`m=1+L+g`$. A vertex consists of colour $c$, clock bits $`u_1,\ldots,u_L`$ and gate bits $`z_1,\ldots,z_g`$. Use $`u_0=1`$ as a constant. The following subscripts label output coordinates. All right sides use the incoming vertex only.

```math
\begin{aligned}
S^u_i&=u_{i-1} &&(1\le i\le L),\\[0pt]
P^u_i&=u_i u_{i+1} &&(1\le i\lt L,\ i\ne g+1),\\[0pt]
P^u_{g+1}&=u_{g+1}u_{g+2}(\neg d\lor u_{g+3}),\qquad P^u_L=0,\\[0pt]
S^z_i&=u_{i-1}G_i(z),\qquad P^z_i=u_{i+1}z_i &&(1\le i\le g),\\[0pt]
S^c&=(u_{g+2}\land b)\lor(\neg u_{g+1}\land z_g),\\[0pt]
P^c&=u_{g+2}\land\neg u_{g+3}\land z_g .
\end{aligned}
```

Every row has at most three named inputs. Keep $`(u_{g+2},u_{g+1},z_g)`$ as the first row's input list even when one input is immaterial. Entry $110$ is $b$.

Let $`V_t`$, for $`0\le t\le L`$, have the first $t$ clock bits set, correct gate values through position $`\min(t,g)`$, and zeros in later gate positions. Its colour is $H$ at $`t=g+1`$, $b$ at $`t=L`$, and zero elsewhere.

**Claim.** The entire mutual edge set is $`V_t\to V_{t+1}`$ for $`0\le t\lt L`$, omitting just $`t=g+1`$ if $d=1$.

1. In a fixed point of $`P\circ S`$ the last clock bit vanishes. Every earlier set bit forces the preceding bit set. Hence the clock is a prefix of length $`t\lt L`$. At position $`g+1`$ the extra condition becomes $`\neg d\lor u_{g+2}`$ if $`u_{g+1}=1`$. Exactly the claimed step is excluded.
2. The gate equation is $`z_i=u_i u_{i-1}G_i(z)`$. It forces zero beyond the prefix. Earlier gates see their correct inputs by induction, so the data are exactly those of $`V_t`$. Applying $S$ advances these data and the clock one step.
3. The returned colour from $P$ is forced to zero except when the advanced prefix has length $`g+2`$, when it is $H$. Thus the starting vertex must be $`V_t`$. In the forward direction the stored $`z_g`$ vanishes before step $g$, then equals $H$. The successor colour rule gives exactly $`V_{t+1}`$. Substitution verifies the reverse proposal at every retained step.

Also $`P(V_0)=V_0=0^m`$, and step zero is always retained. Clock prefixes distinguish all path vertices. No cycles, stray paths or hidden endpoints remain at $d=0$. Deleting the specified edge at $d=1$ gives precisely two paths with non-distinguished endpoint colours $`H,0,b`$. Those inputs are mixed unless $`H=b=0`$. The blue-to-red and red-to-blue counts are respectively $`b+H`$ and $`(1-d)H`$. The difference on mixed inputs can be $2$, and its parity can disagree with the completion $b$.

## Making the excursion mandatory

Fix $`b=d=0`$ and set just entry $111$ of the first row to one. This replaces $`u_{g+2}\land b`$ by $`u_{g+2}\land z_g`$ in $`S^c`$. The remaining disjunct already covers the other changed product case $101$. The predecessor ignores incoming colour, so the fixed-point test has not changed. The only possible change on the path is its terminal colour, now $H$. Every input is promised, with exactly one other endpoint.

In particular, any fan-in-two Boolean circuit on $n$ inputs with $g$ gates including the inputs is a restriction of **every** completion at the corresponding length, by leaving $n$ truth-table bits free and pinning the rest. This is a projection statement for a supplied circuit skeleton. It gives no algorithm for unrestricted descriptions.

## Checks and provenance

[Mutual.lean](Mutual.lean) proves the two fixed-point classifications, the last-bit test, forward path steps and the promoted variant. Each bit is a proposition. Words are indexed by natural numbers, with unused slots zero on canonical vertices. `Circuit.stable` assumes agreement of earlier values suffices for the correct gate output, as supplied by a topological gate list. Locality, printed bits and counts are by hand. All six axiom reports give only `propext`, `Classical.choice` and `Quot.sound`.

[controls.py](controls.py) checks the edge sets on every string for all 256 two-bit maps with both switches and colours (1,024 graphs, 350 mixed), plus 296 path controls (111 mixed) and 74 single-entry changes. The path circuits have one constant, a unary gate after one constant, or a binary gate after two constants, with all choices of values and tables. The script also checks the padded length, visible bit and changed entry. It evaluates rows before serialization. These are 371,328 finite vertex cases and author checks only.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-optional-statistic
python3 -B "$D/controls.py"
T="$PWD/$D"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/Mutual.lean")
node graph/github_math.cjs "$D/maps.md"
```

The [locality preprint by Liao, Sotiraki and Zampetakis, v1, 8 December 2026](https://arxiv.org/pdf/2612.13413v1#page=15) already uses unary progress and partially computed traces in the proof of Theorem 3.16 for local LEAF. [Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) concerns completeness for exact directed search at constant locality. Here the two maps directly enforce prefix validity by mutuality at locality three on a single circuit trace. The prescribed crossing and one-entry comparison are derived above. No completeness result or priority claim for the promised decision is used.
