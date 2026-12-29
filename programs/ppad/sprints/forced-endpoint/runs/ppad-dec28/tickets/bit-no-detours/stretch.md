# How much stretch is necessary?

**Claim for structure.** At old locality two, some single-edge input of width $`m\ge2`$ must acquire at least $`2^m-1`$ edges if both crossing counts are fixed by width and imbalance, crossings form a matching and only subdivision and isolates are allowed. There is also a single-long-path obstruction of exponential size at a fixed input locality. These arguments permit arbitrary preprocessing. Below is a sharper count bound for the affine dependence used in the construction.

## Definitions and packing

Use the [mutual-edge and source conventions](../../../../../../CONTROL.md). For blue-to-red and red-to-blue counts $`a,d`$ write $`\delta=a-d`$. It equals the forced bit on promise. Measure the stretch of an old edge by the number of directed edges replacing it. An old loop becomes a closed path with private interior. New unused vertices must be isolated. We keep the colours of the embedded old vertices.

For any replacement path with endpoint bits $`c,e`$, its forward count minus its reverse count equals $`e-c`$ by telescoping. In particular every old directed crossing contributes at least one of its own sign to the new count. If an old graph is just one edge and isolates then the new graph has just one path and isolates. For $k$ crossing edges that path needs at least $2k$ vertices because the crossings are a matching, hence stretch at least $`2k-1`$. This particular argument only needs the colours of endpoints preserved.

## A sharp order at input locality two

Take two high bits, with colour first. On every assignment of the other $`m-2`$ bits use the path

```math
00\longrightarrow10\longrightarrow01 .
```

Use successor rows $`(10,01,01,00)`$ and predecessor rows $`(00,10,00,00)`$ on the high pair in binary order, copying every other bit. Thus $11$ is isolated. These are source-valid acyclic graphs, all endpoints blue, with $`a=d=2^{m-2}`$. Compare one blue edge from zero to the word beginning $01$ with remaining bits zero. Set all successors to this head and all predecessors to zero. These two descriptions can even have the same wiring. Their output counts agree by hypothesis. Thus at least $`2^{m-1}`$ crossings must occur on the image of the single edge. Packing gives the stated $`2^m-1`$ lower bound. Neither controls with detached cycles nor one-sided proposals at isolated vertices are needed.

## What is the best affine count?

For fixed old locality $`K\ge1`$, put

```math
h=2^{m-1},\qquad k=\min(K,m-1),\qquad
s=h/2^k,\qquad D_*=h-s .
```

At most $`D_*`$ blue labels can receive a mutual edge from red. Indeed on blue inputs set to zero every suffix bit named by the first predecessor output. This forces the same first output as at zero, namely blue. Extending the set of fixed names to $k$ suffix positions if necessary gives $s$ guaranteed exceptions. Below we show optimality at **both promised imbalances** of

```math
(a',d')=(D_*+\delta,D_*). \qquad (1)
```

Assume both counts are affine in $`\delta`$ at each width on **all** source-valid inputs and the original colours at the ends of each replaced edge are kept. This hypothesis includes constant reverse targets. At $`m\ge2`$, both values $`\delta=0,1`$ occur on single edges using constant proposals. Let $`D=d'(0)`$ and $`E=d'(1)`$. The reverse count is $`D+(E-D)\delta`$ with integral slope.

1. On $k$ fixed suffix bits let $g$ be their OR. Use first outputs $`S_1=\neg g`$, $`P_1=g`$, copying the suffix. For each suffix there is one mutual edge, from blue to red when $`g=0`$ and from red to blue otherwise. Zero is a valid source. This realizes $`d=D_*`$ at $`\delta=2s-h\le0`$, generally with mixed endpoints. Every one of those reverse crossings must survive.
2. Taking $g$ identically zero realizes $`\delta=h`$. The output reverse count there must be nonnegative.

If the slope is nonnegative the first example gives $`E\ge D\ge D_*`$. Otherwise the second gives $`D\ge h`$ and $`E\ge h-1\ge D_*`$, using integrality. Formula (1) attains both inequalities at their common lower target. At $`m=1`$ only the red answer is possible and (1) has no reverse crossings. There is no pointwise optimality claim for nonlinear functions on the mixed imbalances. With (1), on the single red edge the packing requirement becomes $`4D_*+1`$.

## One alternating path and nothing else

For a comparison involving just one nontrivial component on each side, adapt the moving carry of [bit-occurrence, fixed-arity obstruction](../bit-occurrence/two.md#a-fixed-arity-obstruction) at `35be748c1f539418f2a954ecfce889e1b1f267cc`. There the path was blue, with a separate red loop and no need to exclude every malformed component. Here the path alternates, has a red terminal and no other incidences anywhere.

Take $`r\ge1`$ little-endian data bits $`x_i`$ and one token in the positions $`C_i,R_i`$ for $`0\le i\lt r`$. Write $`t=r-1`$. At index $i$ all bits below $i$ are zero. Require colour $`(t-i)\bmod 2`$ at $`R_i`$, and its complement at $`C_i`$. Use a unary cursor $`u_j=[j\le i]`$ with $`u_0=1,u_r=0`$ constants.

Start with $`R_t`$ and zero data. Return tokens move down one place, with $`R_0`$ passing to $`C_0`$. At $`C_i`$ a zero bit is set to one and the token goes to $`R_i`$. A one bit is cleared and the token passes to $`C_{i+1}`$, except at $`C_t`$ on a one, which is terminal. The inverse of a return at a one is the carry at that position, and the inverse at a zero is the higher return, except at the initial word. A carry comes from the preceding carry, or from $`R_0`$ at index zero.

Every legal word lies on the displayed traversal. The successive $`C_0`$ words have data $`0,\ldots,2^r-1`$. A $`C_i`$ word of value $z$ occurs in the increment starting at $`z+2^i-1`$, since all low ones have just cleared. An $`R_i`$ word with data zero occurs in the initial descent. A nonzero $`R_i`$ value $z$ occurs after incrementing $`z-1`$ because at least $i$ trailing ones were cleared before the first zero was set. Each description of the round is unique. Thus there are exactly

```math
2\sum_{i=0}^{r-1}2^{r-i}=2^{r+2}-4
```

vertices and one fewer edges, all crossing. Comparing with a single red edge at the same width requires at least $`2(2^{r+2}-5)-1`$ edges in its replacement. The long control here needs only input locality four.

### Locality and malformed words

Use one bit for each token position, denoted by the same symbol. One private [guard triple](occupancy.md) per forbidden event certifies each of the following six tests at every index, retaining even the boundary tests with constant arguments.

- $`u_i\ge u_{i+1}`$.
- $`C_i,R_i`$ are not both one.
- $`C_i\lor R_i`$ is the indicator of $`u_i\gt u_{i+1}`$.
- $`u_{i+1}=1`$ implies $`x_i=0`$.
- $`C_i=1`$ implies its prescribed colour.
- $`R_i=1`$ implies its prescribed colour.

These tests imply exactly one token and the stated data and colour conditions. The unguarded width is $4r$, hence the total width is $22r$. At any mutual incidence both ends pass all tests with guard triples zero.

For completeness these are the total updates before shifting the source. Each right side uses old bits. Set $`C_r=R_r=0`$ and ignore any term having a nonexistent lower neighbour. Use $`F,G`$ for forward and backward proposals.

```math
\begin{aligned}
F(x_i)&=\begin{cases}x_i\oplus C_i&i\lt t,\\[0pt] x_i\lor C_i&i=t,\end{cases}
& G(x_i)&=C_{i+1}\lor(x_i\land\neg R_i),\\[0pt]
F(C_i)&=\begin{cases}R_0&i=0,\\[0pt] C_{i-1}\land x_{i-1}&i\gt0\end{cases}
\lor([i=t]\land C_i\land x_i),
& G(C_i)&=(R_i\land x_i)\lor C_{i+1},\\[0pt]
F(R_i)&=(C_i\land\neg x_i)\lor R_{i+1},
& G(R_i)&=\begin{cases}C_0&i=0,\\[0pt] R_{i-1}\land\neg x_{i-1}&i\gt0\end{cases}
\lor([i=t]\land R_i\land\neg x_i).
\end{aligned}
```

For internal cursor indices use

```math
F(u_j)=(u_j\land\neg R_j)\lor(C_{j-1}\land x_{j-1}),\qquad
G(u_j)=(u_j\land\neg C_j)\lor(R_{j-1}\land\neg x_{j-1}).
```

Both proposals flip the colour except that $F$ retains it if $`C_t\land x_t`$, and $G$ retains it if $`R_t\land\neg x_t`$. These rules use at most four names in every row. They fix the terminal in the forward proposal and the initial word in the backward proposal. Neither self proposal is mutual. Conjugating by the initial word makes the source zero and preserves the colour. The entire print costs $`O(r\log(r+1))`$ bits. The single-edge control at this width and locality uses constant outputs, with the same padded record format.

## Checks

[stretch.py](stretch.py) checks the two short controls, parallel paths and extreme affine examples at widths 2 through 12. It checks all 69,904 unguarded words through $`r=4`$ against the token tests, and both proposals on every legal word through $`r=10`$ against an independent ordering by rounds. The path lengths begin $`3,11,27,59`$ and reach $4091$.

[Stretch.lean](Stretch.lean) proves telescoping, retention of a directed crossing, packing on arbitrary colour lists with separated changes, and the two affine inequalities. Lean 4.19.0 reports `propext` and `Quot.sound`, also `Classical.choice` for `promised_optimum`. Construction of the controls, locality and the application of the lemmas to subdivisions are by hand. There is no lower bound here on the cost of deciding the forced bit.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-no-detours
python3 -B "$dir/stretch.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Stretch.lean")
```
