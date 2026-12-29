# Three agreeing answers on a cube of wiring bits

[Promise obligation](../../../../../../OBLIGATIONS.md) · [Probe consequence](replay.md) · [Lean](Clock.lean) · [Table checks](check_cube.py)

For every $`m\ge64`$ there is an explicit family of [source-valid graphs](../../../../../../CONTROL.md) at $K=2$, varying just $d$ independent positions in their printed descriptions. Every description in the cube has exactly three other endpoints. Their common first bit is the parity of the varying bits. With the binary record format below,

```math
\frac{d}{N}\ \longrightarrow\ \frac14.
```

The construction adapts the [single-path parity clock](../bit-free-completion/wiring.md) at `c0b6412568df691ae070706fa38f1510439fa803`. We use a common clock tick for an entire layer, read **two** variable names per bottom gate and remove one edge after the output has stabilized. A [different construction using two names](../bit-observable/wiring.md) at the same revision places one name in each direction of a flag and yields a conjunction of conditions. Here all variable names belong to the forward map.

## Layout

Print the $m$ outputs of $S$, then the $m$ outputs of $P$. Each has two distinct ordered zero-based coordinate names of $`w=\lceil\log_2 m\rceil`$ bits each and four table bits, using a fixed different argument for padding a unary gate. The two names for a constant are fixed. Thus $N=2m(2w+4)$. A fixed length header of $O(w)$ bits or $O(1)$ further fixed bits per record would preserve the limit. There is no free layout supplied with the input.

Set

```math
\ell=\lfloor\log_2(m/w)\rfloor,\qquad n=2^\ell,\qquad
T=\left\lfloor\frac{m-2n-2w-6}{2}\right\rfloor,\qquad
h=\lceil\log_2 T\rceil,\qquad H=h+1 .
```

For this range $`3n\le m`$ and $`T\ge2`$. Use data positions in levels $0$ through $H$.

* **Level zero.** Two banks have $n$ positions each. The bits at positions $n+j$ and $2n+j$ both have prescribed value $`\pi(j)`$, parity of the $`\ell`$ bits of $j$, for $`0\le j\lt n`$. Their forward tables are constants.
* **Level one.** Choose independent $`\ell`$-bit names $`a_i,b_i`$ for $`1\le i\le T`$. Gate $i$ writes the XOR of the old bits at $`n+a_i`$ and $`2n+b_i`$. Their disjoint aligned blocks make the two prefixes constant and leave each suffix literally free.
* **Levels two through $H$.** Pair consecutive entries of the preceding level and write their XORs. If a final entry has no partner, copy it forward. There is one root at level $H$. Place this root at physical position zero, the colour bit. Padding the arguments never depends on the variable names.

Use $H+3$ clock bits $`t_0,\ldots,t_{H+2}`$ and two further bits $a,b$ for removing the edge. Apart from the aligned banks and the root, assign positions in a fixed order. Set surplus positions to zero in **both** directions. For example, [the printer](check_cube.py) assigns clocks and the two extra bits first among the available positions, then data in increasing level and left-to-right order.

The level sizes above the banks sum to $`\sum_{i=0}^h \lceil T/2^i\rceil\le2T+h`$. All fields therefore fit in $`2n+2T+2h+6\le m`$ slots. Exactly $`d=2T\ell`$ distinct printed bits vary. We have $`2T/m\to1`$ and $`\ell/w\to1`$, giving the claimed ratio. In particular the name positions cost as much as any other printed bits. Construction time is polynomial, and the layout requires no information about the input-dependent parity.

## Proposals

Write $z$ for the data, $`\sigma(i)`$ for the level of position $i$, and $V$ for the vector obtained by evaluating the data layers in order. The forward data proposal $U(z)$ is the **parallel** gate update defined above. Every nonconstant gate reads only the preceding level. The remaining forward outputs are

```math
\begin{aligned}
t'_0&=1,& t'_1&=t_0,& t'_{j+1}&=t_j\land t_{j-1} &&(1\le j\le H+1),\\[0pt]
a'&=t_H\land\neg t_{H+1},& b'&=a\land\neg b.
\end{aligned}
```

Backward proposals shift the clock, gate each datum by the shifted clock and copy the extra bits.

```math
\widehat t_j=t_{j+1}\quad(j\lt H+2),\qquad
\widehat t_{H+2}=0,\qquad
\widehat z_i=t_{\sigma(i)+1}\land z_i,\qquad
(\widehat a,\widehat b)=(a,b).
```

Each proposal bit has at most two arguments. The clock indices in the backward data rule are fixed at printing time.

## All components

Let $`v_k`$ have clock $`t_j=[j\lt k]`$, data $`z_i=[\sigma(i)\lt k]\land V_i`$ and all other bits zero. We claim the mutual edges are exactly

```math
v_k\to v_{k+1}\quad (0\le k\le H+2,\ k\ne H+1).
```

Take **any** tail $x$ satisfying $P(S(x))=x$. Its final clock bit is zero and each $`t_j`$ for $`1\le j\le H+1`$ implies $`t_{j-1}`$. Thus it has a prefix of $`k\le H+2`$ ones. The extra bits satisfy $`b=a\land\neg b`$, so $a=b=0$. The first extra equation excludes exactly $k=H+1$. The data equations are $`z_i=t_{\sigma(i)}\land U_i(z)`$ by clock restoration. Inactive levels vanish. By induction every active level is exact, starting with the constants. Surplus bits vanish, so $`x=v_k`$.

Conversely each listed step advances the clock, and every newly active gate sees all its parents. A later inactive gate sees zeros and writes zero, including the unpaired copy case. The update of $a,b$ preserves zero on this step. Backward masking restores the tail. Thus the list is exact. In particular no malformed word can have even one incident edge, since the head of every mutual edge is also on the list.

The all-zero vertex $`v_0`$ proposes itself backward and has the mutual first step to $`v_1\ne v_0`$. The other endpoints are the first path's sink $`v_{H+1}`$ and the two ends of the detached edge $`v_{H+2}\to v_{H+3}`$. They all hold the full root value

```math
\bigoplus_{i=1}^T\bigl(\pi(a_i)\oplus\pi(b_i)\bigr).
```

This also shows that the lower bound on this cube concerns short paths. The longer path has only $H+1$ edges.

## Checks and premises

[Clock.lean](Clock.lean) proves the full mutual edge list, the answer set, source equations and root colour. Its `Layers.correct` requires exact output when the preceding level has its prescribed values. At level zero this requires constant gates. Its `Layers.empty` requires zero on zero parents at positive levels. XOR and copy obey both conditions for the values defined above. The formal clock has a zero extension and its proposals access only physical positions. Unused zero padding is omitted, since both proposals force it to zero on a mutual pair. Realizing the level assumptions by the printed gates, the parity formula and the width accounting are hand arguments. At trust zero the source lemma uses `propext` and `Quot.sound`. The other three printed Lean 4.19.0 reports also use `Classical.choice`.

[check_cube.py](check_cube.py) serializes the two maps, parses the bits again and compares the mutual graph to a reference path with one edge removed. Exhaustive tests with one-bit addresses and one, two or three bottom gates cover 84 graphs and 34,095,104 labels. They use compact toy widths 12, 15 and 19. At widths 64, 79 and 128 it checks 520 reprints changing one bit apiece, sampling the resulting paths and their one-bit corruptions. It checks layout sizes through width 100,000. These are author checks.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bad-seeds
python3 -B "$d/check_cube.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Clock.lean")
```
