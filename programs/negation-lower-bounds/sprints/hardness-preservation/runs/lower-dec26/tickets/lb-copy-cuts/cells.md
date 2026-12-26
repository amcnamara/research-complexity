# A linear map surviving even pins to satisfied pairs

Use [the original costs](probes.md#same-experiment-and-costs) and [the smaller cost for pins to satisfied pairs](pairs.md). There is one positive map with $`O_\delta(h)`$ gates such that for every realization of the sparse tests, every positive implementation of the map and every cut,

```math
r_{\pm}\ \ge\ m-O_\delta(m^2/h)
\quad\text{or}\quad
\left(e_B\ge m\ \text{ and }\ q\ge 2^{\Omega_\delta(m^2/h)}\right).
\qquad (9)
```

Here $`m^2/h=o(m/J)`$ and $`m^2/h\gg\log_2 h`$. Thus even the [sharper necessary inequality (8)](pairs.md) cannot exclude this map. The first alternative need only count the worst minimum over a **specified subfamily with the nonendpoints low**. The second counts sections on the original site cube, as required in (13).

## The subfamily forces information in a short part of the input

Let $`n_b=\lfloor\sqrt{b/C}\rfloor^2`$ be the number of sites per copy. Take $`p=\lceil36m/n_b\rceil`$ whole logical copies. There are enough since $`m=o(M)`$ and $`n_b=o(m)`$. Their unit graphs have at least $2m$ disjoint edges by the closed-neighborhood argument for [equation (1)](probes.md). Divide $2m$ such edges into $m$ cells of two edges each. All four sites per cell are distinct and cells are disjoint.

For each $`x\in\{0,1\}^m`$, take the edge indexed by $`x_i`$ in cell $i$. These are admissible systems of $m$ length-one paths. Let $`u_x`$ be the assigned controls and let $`c(x)`$ be their restriction to the controls of the $p$ copies, in a fixed order. Its length $`N'=p(3b-n_b)`$ is at most $`A m`$ for a fixed $`A\ge1`$. We have

```math
x\ne y\ \Longrightarrow\ c(x)\ne c(y).
\qquad (10)
```

Indeed the all-high site assignment accepts, so the other logical copies accept with their sites high. Keep those sites high and vary the selected copies on their entire site cube. Their product has exactly the selected endpoints as essential variables. Thus control words differing only outside these copies cannot realize different choices. This argument works even if flag settings communicate the choices redundantly to all other copies.

## Distributing control positions among columns

Put $`a=\lfloor M/(4m)\rfloor=\Theta_\delta(h/m)`$. Use an array of $a$ rows and $m$ columns. Column one contains zeros. Each other entry names a position of the $`N'`$ controls, with repetition allowed. For

```math
k=\lceil K m/a\rceil,\qquad K=8A(1+A),
```

choose the entries so **any** $k$ columns among columns two through $m$ name all but fewer than $`m/4`$ of the controls. This is possible eventually since $`k=o(m)`$. Indeed fill each such entry independently and uniformly. For a fixed choice of $k$ columns and $`\lceil m/4\rceil`$ avoided positions, the chance of avoidance is at most $`\exp(-ak/(4A))`$. The sum over all choices is at most $`2^{m+N'}\exp(-ak/(4A))\lt1`$. Fix one successful array once, **before** choosing any control realization or cut. This is a nonuniform choice of wires. It requires no randomness in the circuit.

## Slots and actual matching values

Let $`Z_i`$ be the OR of all four sites of cell $i$. Write $`b_{li}(u)`$ for the array entry read at the input, zero for column one. Compute

```math
H_l=\bigwedge_{i=1}^{m}(b_{li}(u)\lor Z_i),\qquad
Y_{lj}=H_l\lor z_{lj}\quad (1\le l\le a,\ 1\le j\le m).
\qquad (11)
```

Use separate site tags $`z_{lj}`$ outside all cells. Also expose $`Y_0=(\bigwedge_i Z_i)\lor z_0`$ with one more such tag. This fits since $`4m+am+1\le M`$ eventually. The shared $`Z_i`$ cost $`3m`$ gates. The $a$ rows cost at most $`a(3m-1)`$ gates including all tag ORs, and $`Y_0`$ costs $m$ more. Use one edge of a fixed physical perfect matching per output, all its other edges high and all other slots low. The physical answer is exactly the AND of the displayed outputs. All slots used for them have a purpose. With $`Z_1=0`$ all aggregates are low, so each tag can change the answer when all other tags are high.

For **every** $x$ and **every** allowed representative $`u_x`$, set all nonendpoints low. Each $`Z_i`$ is now the OR of the chosen pair. Their conjunction is necessary by $`Y_0`$ and sufficient at every slot. This gives exact agreement on all $`2^{2m}`$ endpoint words for each of the $`2^m`$ systems.

**Failure on the full cube.** Keep the same controls. At one cell lower both chosen endpoints and raise an unchosen endpoint there. At every other cell raise both chosen endpoints. Keep all tags low. Every $`Z_i`$ is high so the physical answer accepts. The logical answer rejects by the whole-cube requirement on the representative. Thus the active endpoint tests alone would miss the incorrect use of an unchosen site.

## Reading a common probe after arbitrary orientations

Let $`g_u(z)`$ be the actual cut vector in any redesign and $`P_{lj}(z,u,v)`$ the remaining function. All are increasing in the site bits and the remaining map is increasing in the independent bits $v$. Suppose that for every $x$, setting nonendpoints low, we can pin at most $`m-k-1`$ groups to satisfying orientations and keep the whole actual cut vector constant on the remaining endpoint cube. Denote this vector by $`v_x`$. Otherwise the first alternative of (9) holds with $`r_{\pm}\ge m-k`$.

For a still free group $i$, take the compatible word $y$ setting this pair low, the other free pairs high and keeping all pins. The actual value of (11) is $`b_{li}(u_x)`$. Now define a **common** probe $`w^i`$, independent of $x$ and the cut. Set all four sites of every other cell high, and every other site low, including all four sites in cell $i$ and all tags. Then $`y\le w^i`$ and the actual answer at this slot is unchanged. Positivity gives

```math
\begin{aligned}
b_{li}(u_x)
&=P_{lj}(y,u_x,v_x)\\[0pt]
&\le P_{lj}(w^i,u_x,v_x)\\[0pt]
&\le P_{lj}(w^i,u_x,g_{u_x}(w^i))
=b_{li}(u_x).
\end{aligned}
\qquad (12)
```

Here $`g_{u_x}(y)=v_x\le g_{u_x}(w^i)`$. In particular we do **not** assume that any cut stays fixed upon raising an unused site. The accounting in $q$ and $`e_B`$ includes these sections at the independent setting $`v_x`$. Their inputs are the entire site cube. The actual implementation must compute the given slot map there.

## Counting across the same free columns

For each slot let $`A_{lj}`$ count the distinct sections $`P_{lj}(\cdot,u_x,v_x)`$ over the subfamily. Choose one fixed $`j_l`$ in each row minimizing this count. To specify $x$ it suffices to give

1. the tuple of these $a$ sections,
2. any $k$ free columns other than column one, available because at least $`k+1`$ groups remain, and
3. the bits of $`c(x)`$ in the positions missed by those columns, in their fixed order.

Equation (12) recovers all named positions from the same $k$ probes in every row. Equation (10) then determines $x$. Thus

```math
2^m\ \le\ \left(\prod_l A_{l j_l}\right)\binom{m-1}{k}2^{\lceil m/4\rceil}.
\qquad (13')
```

Since $`k=o(m)`$, the log of the binomial is $`o(m)`$. Some row has all $`A_{lj}\ge 2^{m/(2a)}`$ eventually. At most two sections in each count are constant. Even after subtracting those and $M$ possible site wires, one slot alone gives the claimed lower bound for $q$. All $m$ slots in the row exceed $B$ nonconstant sections. They remain distinct functions of $`(z,u,v)`$ because equality would imply equality after substituting the same actual vector at every input. Setting $`Z_1=0`$ and distinguishing their two tags contradicts this for any representative in the subfamily. This proves (9).

The test is uniform over systems. The example uses a subfamily concentrated in $`o(t)`$ copies and the common probes use sites outside the chosen endpoints. A test allowed to discard those systems or count sections only on the active cubes would need a separate argument.
