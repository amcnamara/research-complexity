# Independent choices of source and sink names at locality two

Fix $`m\ge4`$ and set $`n=\lfloor m/2\rfloor`$. Fix two colours $`\sigma,b\in\{0,1\}`$ independently. We can prescribe **any** $`k-1`$ names from a pool of $`n-1`$ nonzero sources of colour $`\sigma`$ and independently **any** $k$ names from a pool of $n$ sinks of colour $b$, for $`1\le k\le n`$. The names in each pool stay fixed across all choices, including the choice of the opposite pool. In addition there is always the blue source zero.

Every graph below is a matching with isolates. The outputs of both proposal maps are explicit tables on at most two input bits. The construction uses an ordered matching to keep the wires local. The matched pairs will be invisible to a polynomial of the source and sink indicators.

## Names and wiring

Use colour $c$, address $`x_1,\ldots,x_n`$, guards $`z_1,\ldots,z_{n-1}`$, then one unused bit if $m$ is odd. The unused output is always zero. Let $`U_t^{(l)}`$ denote a word of length $l$ beginning with $t$ ones followed by zeros. Use the following names with zero padding understood.

```math
\begin{aligned}
p_a^\sigma&=(\sigma[a\ne0],U_a^{(n)},U_a^{(n-1)}) && (0\le a\lt n),\\[0pt]
q_v^b&=(b,0^{n-v}1^v,0^{n-1}) && (1\le v\le n).
\end{aligned}
```

The last address bit distinguishes the two kinds. Write the selected lengths in increasing order as

```math
0=a_0\lt a_1\lt\cdots\lt a_{k-1}\lt n,\qquad
1\le v_0\lt v_1\lt\cdots\lt v_{k-1}\le n.
```

For the successor address, count slots from the right. At right slot $j$, let $`E_j(x)`$ be $`x_{a_l}`$ for the first index $l$ with $`v_l\ge j`$, using $`x_0=1`$. With no such index use zero. For the predecessor address, given an ordinary address $y$, let $`D_i(y)`$ be $`y_{n+1-v_l}`$ for the first $l$ with $`a_l\ge i`$, otherwise zero. All indices start at one except the ordered list indices. The choices of first index are made **when printing the tables**. Each $E$ or $D$ output is a constant or one named bit.

Take the proposals to be

```math
\begin{aligned}
S(c,x,z)&=\big(b,(E_n(x),\ldots,E_1(x)),(x_{i+1}\land\neg z_i)_{1\le i\lt n}\big),\\[0pt]
P(c,y,w)&=\big(\sigma D_1(y),(D_i(y))_{1\le i\le n},(D_i(y)\lor w_i)_{1\le i\lt n}\big).
\end{aligned}
```

In each guard of $P$ the projection is wired directly from the input. Each map has $m$ independent output records. With $`L=\lceil\log_2 m\rceil`$, two zero-based names of $L$ bits each and four truth bits per record cost $`2m(2L+4)`$ bits in all, plus $`O(\log m)`$ for a dimension header. Pad constant and unary tables by ignoring unused inputs. Computing both lists of threshold choices by increasing scans and printing all records takes polynomial time. No routing metadata beyond the tables is needed.

## All edges, including invalid addresses

Every mutual edge starts at a fixed point of $`P\circ S`$ and goes to its unique successor. The returned address at $i$ is $`x_{a_l}`$ for the least $`a_l\ge i`$, or zero if there is none. Indeed, at right slot $`v_l`$ the successor selects precisely the same index $l$. In particular $`x_n=0`$ is necessary at a fixed point.

If the address returns unchanged, each guard must obey

```math
z_i=x_i\lor(x_{i+1}\land\neg z_i).
```

For $`(x_i,x_{i+1})=(0,1)`$ this is impossible. Otherwise it forces $`z_i=x_i`$, and the outgoing guard is zero. Hence all surviving addresses are prefixes of length $`t\lt n`$ with exactly the canonical guards. Omitting this test would allow independently chosen bits in the selected positions and could produce exponentially many extra tails.

The returned prefix equals the original exactly for a selected length. For $`t=0`$ the returned address vanishes. For $`t\gt0`$ selected, every position $`i\le t`$ copies from a position at most $t$, and later positions return zero. For unselected positive $t$, position $t$ returns zero instead of one. The colour must be $`\sigma[t\ne0]`$. Thus the complete edge list is

```math
p_{a_l}^\sigma\longrightarrow q_{v_l}^b\qquad (0\le l\lt k).
```

The formula for the heads follows because exactly the rightmost $`v_l`$ successor slots read one. Their guards are all zero, so their names carry **no record** of which tail was matched. All other vertices are isolated. Zero maps under $P$ to zero, its successor differs in the last address bit, and the first edge proves mutuality. This is the [normalized source convention](https://github.com/amcnamara/research-complexity/blob/5bf60450c1c773a2e03d280c593bd7930de101fa/programs/ppad/CONTROL.md).

For $`k=1`$ the sole eligible endpoint has bit $b$. For larger $k$ agreement holds exactly when $`\sigma=b`$. In particular, singleton sinks can have **any** name in either pool. The first successor colour is a constant printed bit on this restricted family. This is a useful check on the scope of an indicator-degree argument.

## Checks

[Routing.lean](Routing.lean) checks the guard and fixed-point step, conditional on the described address copying. In `active` take $`r(i)`$ to round up to the next selected length, using $n$ when none remains up to $n$, and the identity beyond $n$. This is nondecreasing, extensive and fixes zero. Extend words by zeros. Once the last address bit is zero, copying it for a missing threshold is identical to returning zero. The extra zero guards stay fixed. The colour, projection wiring and physical lengths above are hand arguments. Lean 4.19.0 with Std, trust zero and warnings as errors reports at most `propext` and `Quot.sound`.

[tables.py](tables.py) constructs the actual two-name truth tables, evaluates them on every vertex, and compares all edges to the sorted matching. For each $m$ from four through eleven it checks $`4\binom{2n-1}{n}`$ parameter choices, including repetitions when $`k=1`$. At $`n=4`$ the full lists with the successor guards cleared have eight tails instead of four.

From the repository root run

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree
python3 -B "$d/tables.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Routing.lean")
```
