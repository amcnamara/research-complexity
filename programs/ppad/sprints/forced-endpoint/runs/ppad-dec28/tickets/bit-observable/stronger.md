# Charging fixed names as well as free ones

Every exact separator of the [two promised sides](../../../../../../CONTROL.md) has the following physical gate costs along a sequence of printed lengths, for each fixed locality $K\ge1$ in the ordered format below.

| Allowed binary gates | Lower bound with free negations and fan-out |
| --- | --- |
| Any binary truth table | $`(2-1/K-o(1))N`$ |
| AND and OR | $`(3-2/K-o(1))N`$ |

These costs hold even when correctness is required only on instances with just one other endpoint and no edges except a path of length one or two. In particular they apply to **every completion**. For $K=2$ this improves the coefficients in the [first restriction](wiring.md) from one and three halves to three halves and two. The extra cost comes from bits fixed on the restriction that must still be connected to the output elsewhere. There is no assumption that the circuit ever computes an endpoint.

The [gate approximation test](cover.md) gives a separate necessary condition and a ceiling on its power. The [fixed successor argument](slice.md) explains a limit on strengthening the restriction through independent predecessor records.

## Printed bits

Take $`m=2^w`$, with coordinates numbered from zero and colour at zero. Use the [same header](wiring.md) of $w$ ones, a zero and $`m-1`$ in $w$ bits. Each of the $m$ successor and then $m$ predecessor records has $`c_K=\lceil\log_2(K+1)\rceil`$ arity bits, $K$ ordered $w$-bit names and $`2^K`$ truth table bits in lexicographic order. Zero-pad unused slots and trailing entries. Write $W$ for the number of name positions in bits.

```math
B=c_K+Kw+2^K,\qquad N=2w+1+2mB,\qquad W=2mKw.
```

Only these lengths and this chosen encoding are used. Permuting ordered slots within a record can matter. The proof does not assume that arbitrary recodings preserve individual bit flips.

## All name positions matter

Assume $`m\ge K+4`$ and $`w\ge3`$. Fix a side, row, name slot and bit position in that slot. We construct two promised words differing in that single bit. Write $`e_i`$ for a unit vertex and $s$ for zero. Unspecified outputs of both maps are zero.

For a changed name select a pair of addresses differing only at the requested bit, both outside the colour and the row under test. The $`m/2`$ possible disjoint pairs lose at most two choices to these exclusions. In the other slots put $`K-1`$ distinct dummy names outside these at most four coordinates. The table in the changed row is always the selected bit AND the negations of all the dummy bits, in the specified slot order. Denote this test on a vertex $x$ by $`T_a(x)`$, with $a$ the selected name. Every slot matters to the table.

**Changing predecessor row $i$.** Call the two addresses $`j,j'`$. Set $`P_i(y)=T_a(y)`$ with $`a\in\{j,j'\}`$, and $`S_j(x)=x_i`$. If $`i\ne0`$ take $`S_i=1`$ and $`S_0(x)=x_i`$. If $i=0$ take $`S_0(x)=\neg x_0`$. Then $`S(s)=e_i`$ and $`P(s)=P(e_i)=s`$. The only possibly nonzero coordinate of $`P(S(x))`$ is $i$. It is $`x_i`$ for $a=j$ and zero for $`a=j'`$. The source edge is therefore the only edge unless $a=j$, in which case there is also an edge out of $`e_i`$. Its head is $`e_0+e_i+e_j`$ if $`i\ne0`$, and $`e_j`$ if $i=0$. In both cases that head has the opposite colour from $`e_i`$.

**Changing successor row $j$.** Call the addresses $`i,i'`$. Set $`S_j(x)=T_a(x)`$ with $`a\in\{i,i'\}`$, $`S_i=1`$, $`P_i(y)=y_j`$, and, only if $`j\ne0`$, $`S_0(x)=x_i`$. Again $`S(s)=e_i`$ and $`P(s)=P(e_i)=s`$. The support of $`P(S(x))`$ is contained in $`\{i\}`$, so only $s$ and $`e_i`$ can be tails. At $`e_i`$ all dummy inputs are zero and the edge is present just for $a=i$. Its head is red while $`e_i`$ is blue, including when the changed row is the colour itself.

All source conditions and the full endpoint promise thus hold in both words of every pair. Even a circuit taking advantage of all free choices elsewhere must contain each of the $W$ inputs in its output cone.

## Additive gate count for a restriction

Consider a binary circuit with signed edges. Absorb NOTs and unary operations, and retain the ancestors of the output. Let a restriction leave $n$ name bits free and fix everything else, giving a nonconstant function. Mark as fixed the inputs set to constants and each gate whose **two** parents are marked. The root is unmarked. Write $G$ for the set of gates and $F$ for the set of marked vertices, including inputs. Let $A,B'$ be the gate sets with marked left and right parent, respectively.

Each marked vertex feeds some gate. Count parent positions, even if the same parent occupies several. Then

```math
|F|\le |A|+|B'|=|A\cup B'|+|F\cap G|,\qquad
W-n\le |F\setminus G|\le |A\cup B'|.
```

All gates in the union become constant or unary and disappear. This proves the following inequality, where the cost on the right uses the same basis with free negations.

```math
\text{original binary gates}\ \ge\ W-n+\text{minimum restricted cost}. \qquad (1)
```

There is no charge for repeated use of a fixed input or a gate. [GateCount.lean](GateCount.lean) proves the finite-set inequality using the two parent maps, the closure property and the use of each marked vertex. For $K=1$, connectivity alone gives $`W-1`$ gates, as required. It follows by counting two parent positions per gate and at least one use per non-root vertex.

## Use every slot except the feedback slot

For $`K\ge2`$ put $`h=K-1`$ and $`q=2^r`$. Take $`w=r+1+\lfloor\log_2(r+1)\rfloor`$ with $r$ sufficiently large. Use a colour, a tag, $h$ blocks of $q$ data bits at the disjoint address intervals $`[bq,(b+1)q)`$ for $`1\le b\le h`$, and $`p=m-2-hq`$ flags. Each data block stores the same fixed table $d$ in the middle vertex. Denote their concatenation by $D$. The tag and colour are at positions one and zero.

Each flag $j$ chooses a name in each block, independently on the two sides. Write $`a_{jb},a'_{jb}`$ for the low $r$ bits of these names, with the high bits fixed by the block alignment. Define

```math
\begin{aligned}
 L_j(z,a)&=\bigwedge_{b=1}^h z_{b,a_{jb}},\\[0pt]
 S(c,t,z,u)&=(t,\neg t,D,(L_j(z,a)\land\neg u_j)_j),\\[0pt]
 P(c,t,z,u)&=(0,c,cD,(L_j(z,a')\land u_j)_j).
\end{aligned}
```

The last slot reads the flag itself. The source goes to $`A=(0,1,D,0)`$ and has predecessor proposal zero. The equation $`P(S(x))=x`$ forces $`c=0`$, $`z=tD`$ and $`u_j=L_j(D,a')\land L_j(tD,a)\land\neg u_j`$. At tag zero only the source is a tail. At tag one the only possible tail is $A$, and its successor is red. The extra edge occurs precisely when every flag equation has the solution zero. All other vertices outside the resulting path are isolated. The forced colour is therefore

```math
\bigwedge_{j=1}^p \bigvee_{b=1}^h
  (\neg d_{a_{jb}}\lor\neg d_{a'_{jb}}).
```

With $`k=2hp`$ separate blocks of $r$ free bits, $`n=kr`$. Use two choices of $d$ in the [block elimination arguments](wiring.md#restrict-any-separator-and-eliminate-physical-gates). For the parity table the De Morgan restriction has exact cost $`3n-2k-1`$. For the indicator of weight divisible by three the full binary restriction costs at least $`2n-6k`$. These are disjoint blocks of **printed bits**, even when two names happen to point to the same vertex coordinate. Substitution in (1) gives

```math
C_{\mathrm{DM}}\ge W+2n-2k-1,\qquad
C_{\mathrm{binary}}\ge W+n-6k. \qquad (2)
```

Since $`q/m\to0`$, $`r/w\to1`$ and $`p/m\to1`$, we have $`W/N\to1`$, $`k/N\to0`$ and $`n/N\to1-1/K`$. This gives the table. The two simple restrictions still admit linear circuits. Increasing a coefficient at fixed locality leaves the superpolynomial inequality in [the gate test](cover.md#where-the-implication-stops) open.

## Comparison and replay

The first two-name restriction and its block elimination comparisons are at [the original checkpoint](https://github.com/amcnamara/research-complexity/blob/2bd2920fbf9834665227d28a92ca6e42dfa70dc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md). After deriving that construction, I compared the [unary copy cycle for communication](https://github.com/amcnamara/research-complexity/blob/135468ef792083e013aca77b1e9478cd22faf3a1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md). This prompted the one-coordinate feedback tests here. That example prices communication between sides with one-based names. The present claim prices physical gates with ordered zero-based names and uses a different family. No communication lower bound is used.

Run `python3 -B "$here/sensitivity.py"` using the path in the [replay instructions](comparison.md#replay). At $m=8$ this checks all 48, 96, 144 and 192 pairs respectively for locality one through four. It re-reads the printed records, verifies the differing position, and checks the source, all tails and the unique other endpoint. At $K=3,r=1$ it also checks all 1,024 combinations of fixed table and names, giving 318 blue and 706 red instances. For the formal count substitute `GateCount.lean` for `Probe.lean` in the same instructions. Lean 4.19.0 reported `propext`, `Classical.choice` and `Quot.sound` for `charge`. The encoding, restrictions, elimination argument and asymptotics are by hand. The [earlier Lean verification](Wiring.lean) covers the graph for $K=2$.
