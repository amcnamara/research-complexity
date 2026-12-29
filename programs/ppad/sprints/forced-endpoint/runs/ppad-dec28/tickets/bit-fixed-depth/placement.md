# What the original diagonal placement forces

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

The [wire bounds](cuts.md) for a **constant-output comparison** apply to labellers of the original tiles even with no intermediate routing requirement. They apply in two ways. With locality two and a unique blue answer they already apply at one predetermined tile as the printed truth tables vary. With locality one and possibly many blue answers they apply as only the coordinates and the printed permutation vary. Both use valid sources. These tests differ from requiring an algorithm for finding a triangle.

## Interface

Use the [control](../../../../../../CONTROL.md), [grid](../bit-simplex/geometry.md), [printed layout](../bit-shallow-labels/layout.md) and [cost conventions](../bit-layout-size/size.md) at the pinned sibling revisions below. The successor $S$ and predecessor $P$ each have $m$ output rows. With locality $K$ a row contains $K$ names of $`h=\max(1,\lceil\log_2 m\rceil)`$ bits each and a table of $`2^K`$ bits. Names are little-endian indices from zero into a big-endian word. The first named bit is the low digit of the table index. At $K=2$ the input $D$ has length $`2m(2h+4)`$. All other parts of the specialized circuit are fixed by length. The lower bounds allow unrestricted reuse of these logical input bits.

Accept precisely the pairs $`S(v)=w,\ P(w)=v`$ as edges. Require $`P(0)=0,\ S(0)\ne0,\ P(S(0))=0`$. A nonzero vertex with just one incident direction is an answer. A sink has sign $+1$, a source $-1$. The promised instances give all answers the same first bit. Blue means zero.

With $`M=2^m`$, a diagonal tile for $v$ has southwest corner $`(24M+16v,1+16v)`$, side $16$ and the fixed northwest to southeast split. Assume there is a fully labelled unit triangle **in that tile** exactly when $v$ is an answer. This weak condition suffices. Use one copy of the two-output labeller at each of the $`17^2`$ vertices. From the $578$ bits one can tell if the tile is occupied. There is no depth charge for this last step in the comparison lower bound. Thus a labeller of depth $d$ and $W$ wires would yield a test with the same depth and $`O(W+1)`$ wires. Even a different pattern of signs or a different local rule within the tile has to pass this test.

Throughout let $`\pi(i)=(i+s)\bmod n`$ vary over the $n$ shifts. Write $E$ for $`\forall i,\ Y_i=X_{\pi(i)}`$ on two independent $n$-bit words. A fixed circuit must cover all shifts. The shifts can be supplied in any encoding, including redundant control bits.

## A fixed location with varying literal slots

Take $`m=2n+3`$, vertex $`(b,U,T,z,c)`$ with $n$ bits each for $z,c$, and a fixed bit $r$. Put

```math
\begin{aligned}
 S(b,U,T,z,c)&=(r\land U,\neg U,U,(U\land X_i)_i,(U\land\neg z_i)_i),\\[0pt]
 P(b,U,T,z,c)&=(0,T,0,(c_i\land(z_{\pi(i)}\oplus Y_i))_i,0^n).
\end{aligned}
```

The capital words are parameters of the tables. Every printed bit is a constant, a control depending only on the shift, or a fixed signed literal of one of the two data words. In particular shifting changes the **name** in the fourth field of $P$. It never changes which data literal is at a given slot. Unused pins can be fixed to name zero.

Write $u$ for the unit vector at $U$. We have $`P(0)=P(u)=0,\ S(0)=u`$. For a tail $v$, substituting $`P(S(v))=v`$ forces $`b=T=0,\ c=0^n`$ and

```math
z_i= U\land\neg z_i\land(X_{\pi(i)}\oplus Y_i).
```

For $U=0$ only zero works. For $U=1$ a mismatch makes one equation impossible, while equality forces $`z=0^n`$. Thus the **entire** graph consists of $`0\to u`$, the additional edge $`u\to(r,0,1,X,1^n)`$ just when $E$ holds, and isolated vertices. Both possible paths have exactly one noninitial endpoint.

* For $r=0$ the answer is always blue. The tile of $u$ is occupied exactly for a mismatch. Even the restriction to prints with a unique blue answer forces the comparison bound. A circuit returning only the half on this restricted family could of course be constant.
* For $r=1$ the colour itself equals $E$. The same bound also holds for fixed-depth circuits required to decide the forced bit on these locality-two descriptions, even if tested only on unique answers. This conclusion uses a varying colour.

The patch coordinates here are constants. In the sensitivity argument one may charge just the maximum depth from the varying truth table literals. Subgraphs depending only on the shift or on fixed coordinates can supply free control values to a fixed topology. All gates and copying that combine these values with data are subject to the wire bound.

## A fixed description for each shift with varying coordinates

Take $`m=2n+4`$ with fields $`(b,H,t,x,y,p)`$ of lengths $`1,1,1,n,n,1`$. Use only constants and copies, padding to two pins if needed.

```math
\begin{aligned}
 S(b,H,t,x,y,p)&=(0,1,t,x,y,0),\\[0pt]
 P(b,H,t,x,y,p)&=(0,0,t,x,(x_{\pi(i)})_i,0).
\end{aligned}
```

The reciprocal edges are precisely

```math
(0,0,t,x,\pi x,0)\to(0,1,t,x,\pi x,0),\qquad
(\pi x)_i=x_{\pi(i)}.
```

Indeed the tail must be fixed by $`P\circ S`$, which sets the three fixed bits and replaces the second word. This includes the required initial edge and $P(0)=0$. Every answer is blue. Test at $`v=(0,0,1,X,Y,0)`$. Its tile has a negative triangle when $E$ holds, otherwise none.

The coordinate substitutions are literal. In $16v$ the five low bits vanish, so every offset from zero through $17$ fits beneath the data. The leading zero ensures $`16v\lt 8M`$, so adding $24M$ on the horizontal axis also has no overlap. The parameter slots depend only on the shift. Consequently even a depth bound from **coordinate inputs only** suffices for the obstruction with a fixed topology. Hardwiring a new topology for every shift would remove this hypothesis.

## Cost and checks

Either family permits extra zero padding in the graph words, with both proposals writing zero on the extra positions. This pads to all sufficiently large $m$ with $`n=\Theta(m)`$, retaining the trailing zero for the coordinate test. Constants, repetition and signed substitutions add no AND or OR depth. At fixed depth $d\ge3$ the resulting wire bound for the labeller is

```math
W=\Omega_d\!\left(
\frac{m^{1+1/(2d-4)}}{(\log m)^{((d-1)^2-2)/(2d-4)}}
\right).
```

At depth at most two it is $`\Omega(m^2)`$. At $`m\log^{O(1)}m`$ wires the depth is at least $`(1-o(1))\sqrt{\log m/\log\log m}`$. In comparison, requiring all simultaneous row reads gives the stronger [vector bound](cuts.md) directly by choosing even just one name bank of a map on an independent input word. These are distinct hypotheses. Neither asks for the evaluation time of an unrestricted algorithm.

The patch proof also rules out $`m^{o(1)}`$ predetermined candidate locations per tested endpoint at fixed depth and near-linear size if their joint labels decide this occupancy question. Indeed this factor multiplies the wire count and number of outputs, still leaving $`4bL^d=o(n)`$ in the comparison proof and a polynomial gap. See the [address length estimate](expanded.md#how-many-extra-bits-are-necessary-for-a-diagonal-placement) for the quantitative loss and the [wider grid](expanded.md) for a construction with a long trace.

[Probes.lean](Probes.lean) checks the source equations in the first family and both full edge classifications. Lean 4.19.0 reports only `propext` and `Quot.sound` for `start`, `edges` and `coordinates`. The conversion to printed literals, the geometry and the asymptotic charges are hand proofs. I authored all three parent constructions. The new restrictions use their conventions and the comparison bound in this ticket. There is no independent verification or priority claim.

[probes.py](probes.py) enumerates both words and all shifts up to $n=4$. It checks the printed column projections, the coordinate projections and the full reciprocal relation including loops on $2504$ fixed-tile and $20$ coordinate graphs. For $`n\le3`$ it also checks $980$ signed patches using the earlier fixed labeller. A separate replay compares all ports on $12544$ batches per router, using the earlier bitonic and bounded test circuits. It includes all data on four and eight ports with cyclic, all-equal and mixed batches. This last test exercises fan-out and the packed circuit's trial selection at finite lengths only.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-fixed-depth
git diff --exit-code 64e8ee8daecb756571a0202b1e0dd341d5f2e679 -- "$d/../bit-simplex"
git diff --exit-code fc7fbee0eed0741af8fab4080cbd5aa20e458783 -- "$d/../bit-shallow-labels"
git diff --exit-code fb38b43bb3e34507fe11fd3ff4cc755fd9401aab -- "$d/../bit-layout-size"
python3 -B "$d/probes.py"
(cd lean && ~/.elan/bin/lean "../$d/Probes.lean")
node graph/github_math.cjs "$d/placement.md"
```
