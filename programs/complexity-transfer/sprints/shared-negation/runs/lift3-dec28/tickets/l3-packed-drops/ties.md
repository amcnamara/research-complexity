# One product and one order suffice for the large packing

**Strengthening of [the ring test](rings.md).** Keep the same actual circuit, projected fields, gate prices and physical NOT order. There is one fixed positive-wire product of $M+2$ hard comparisons, processed in **one fixed order**, for which varying the tie among highest winning positives on just the first move yields $`\Theta(P/w)`$ disjoint singleton intervals across paths. This even permits identical promised tasks. The second move takes different lengths because the circuit reuses projected data that the first move can alter without altering its rank. No information is supplied to the circuit about the tie that was chosen.

Use [the common geometry and guards](products.md). We retain all the old local tests for the strengthened disagreement. Decrease constants in $`M=\Theta(P/t)`$ and the permitted upper width as necessary. Take $w=4u$, $`2\le u\le w_0/4`$, and

```math
                       B=1+\lfloor c_3 t/u\rfloor
                         =\Theta(t/u)
```

for sufficiently small fixed $`c_3\gt0`$. Take $`w_0`$ small enough that $`B\ge 2`$. Here $`t=\lceil CX\ell\rceil`$ is subpolynomial and $B=o(M)$ eventually. The factors in order are $A$, $C'$ and the $M$ ordinary factors. Each has a different hard retained trial, a single-repair probe ring with wire $a$ and a separate ring with **two** disjoint sets of $u$ singly repairable links controlled by bits $v,z$. The other swaps on that ring cannot be repaired. Thus the basic demand in a factor is

```math
                          F\land a\land(v\lor z).
```

Every trial has designated positives consisting of its coherent rows and its top, and the retained negative columns. The controls range independently of these full designated trial sets. Turning off one of $v,z$ loses exactly one unit of rank on the separate ring. Use different wires per factor. Name this pair in the second factor $`y_0,y_1`$ in place of $v,z$.

## A shared link that can be repaired from either end

At a link distinguished for a swap put a repair on its swap side as before, the added zero pair. At the other, equality, side allow independently one additional **unequal** pair, say incident ring symbols $0,1$ in traversal order. Each requires one permission. The first repair alone removes one swap. The second alone introduces one swap. With either repair one can start the ring at that fixed pair and propagate consistently because all other transmissions have precisely the required parity. Without repairs the ring is impossible. When several repairs are available use one and ignore the others.

Initially the link has exactly two components on two rows each. Either extra incidence joins them, and neither introduces a new row. With both available the row relation is exactly the same as with one. Thus the paired link contributes the constant two plus **four times the OR of its controls** to $R$ in (13). Both physical switches can be decisive after the other is removed. As before this uses one socket per end and leaves the all-symbol release test false. On any old catalogue test, use just the unmodified paths on the part of the ring seen there.

For $`i=1,\ldots,B-1`$ give the first factor two extra controls $`x_i,x'_i`$ and require $`x_i\lor x'_i`$, using one such paired link on its own ring with all other repairs off. Each of these bits is decisive on this product. These rings have **constant projected fields** on their positives. The input bits themselves are available as positive wires elsewhere.

Take $M$ further rings. In **each** of them, for every $i$ give $u$ paired links the controls $`x_i,y_0`$ and another $u$ the controls $`x_i,y_1`$. Their total per ring is $`2u(B-1)\le2c_3t`$, available among the swaps. Whenever the second factor is positive, every such ring is repaired regardless of the first factor. Whenever that factor fails, the full word is already negative independently of these rings. Thus these shared physical links introduce no extra restriction on the product domain. Their joint weight when one second-factor bit is cleared is sensitive to just which of the first-factor bits are still present.

## Why the large second drop is a highest winner

A shortcut must be prevented. On its own the second hard trial might have a different positive with a much smaller rank loss than the desired jump, even with the control bits left at one. Use the allowed repetition of **logical wires**, with a fixed allocation before any paths.

Write $`n_0`$ for the raw logical permissions on that trial and $`\delta_0`$ for the minimum number missing on any of its coherent rows. Every socket retains its two cycle coordinates, so at least $`q^2`$ permissions are possible there and a coherent row takes exactly one. Thus $`\delta_0\ge n_0/2`$ and $`n_0=O(t)`$. For each permission wire supply

```math
               d=\left\lceil u(1+(B-1)M)/\delta_0\right\rceil
```

additional single repairs on **different** links, on separate reserved rings with a fixed repair on each. The extra rings never constrain the product. Each such switch still changes its own row relation. The fixed repairs are used in the common law. The needed slots satisfy

```math
                 n_0d\le 2u(1+(B-1)M)+n_0 .
```

With long rings of at least $`\rho t`$ swappable positions up to an additive constant, $M$ more rings suffice by taking $`c_3`$ small. Indeed $`n_0+2u=O(t)`$ whereas $`Mt=\Theta(P)`$. This prices all copies even with the fixed large alphabet. There are enough packed sets after a fixed reduction in $M$. The guard and release properties in [the first ring construction](rings.md#many-consequential-repair-permissions) apply. These are physical positions on the fixed graph, with zero extra gates for fan-out. The trial still enters the parity region by its original contact links.

Now **every** second-factor coherent row loses at least $`4d\delta_0\ge w(1+(B-1)M)`$ fields from those repeated wires alone. No lost field can be offset by an increase below the starting top. This does use the designated row promise. If arbitrary feasible supersets of coherent rows also had to be allowed as trial positives, the bound on $`\delta_0`$ would fail. The circuit itself is exact on the full physical closures in either case.

## The paths

Use one calibration ring with a fixed repair and up to $u-1$ additional single repairs to set $`R\bmod w\ge4`$ at the common top. Let $`p_0`$ be that initial actual label. Every reached positive below has the same residue. For each path choose $`b=0,\ldots,B-1`$ in advance.

1. In factor $A$ turn off $v$ and $`x_1,\ldots,x_b`$, keeping $z$, every $`x'_i`$, the probe and the trial high. Every shared link still has an active $y$ control. The extra OR tests retain the same projected fields. Exactly $w$ fields are lost, a highest winning save of label $`p_0-1`$.
2. In factor $C'$ turn off just $`y_0`$. This loses $w$ fields of its own basic pair and $4buM$ fields from the shared links. The drop is $1+bM$. A positive leaving the trial at top and changing anything in the second factor must turn off exactly one of $`y_0,y_1`$, giving **this same drop**. All lower trial rows lose at least as much by the repeated-wire calculation. This proves maximality among winning positives.
3. Process the ordinary factors, clearing only $v$ in each and saving the other controls and trial at top. Each loses $w$ fields. At **every** step of the three parts, turning off just the fresh probe $a$ from its current top loses four fields and attains the current label. That is the negative maximum. Thus every indicated save is a highest winning positive, including the first and second.

The $M$ ordinary drops on path $b$ charge exactly the following singleton integers, for both definitions of interval,

```math
                      p_0-2-bM-i,\qquad 0\le i\lt M.
```

Equality of two integers forces equal $b$ and $i$ by division with remainder. Hence the union of these disjoint intervals has size $`BM=\Theta(P/w)`$. The second drops themselves overlap. No copy of their length is added to this count. The proof handles one NOT order, one factor order and one wire substitution **including the repeated trial wires**. It varies only the first allowed tie, then follows the same prescriptions. Its scope does not require that a single deterministic tie rule choose different outputs on an identical initial input.

For each path $m=M+2$, $j=0$, $k=k'$ of (13), $`W=\alpha=1`$. Use the same law on every path with $`d_*\le a`$ initially as in [the reserve proof](products.md#distinct-paths-and-common-laws). Use the repair with the always saved bit at every basic OR, the $`x'_i`$ repairs at the extra ORs, one $`y_1`$ repair on every shared ring, and the fixed repair on each repeated-wire ring. These witnesses exist on every selected positive at once. Uniform untouched edges are retained. The $B$ deterministic ties require zero further conditioning. Prescribing a random tie and then selecting a specific one would instead cost its negative log probability, $`\log_2 B`$ for the uniform distribution.

## Identical promised tasks

Use the [slot and voting proof](../l3-prefix/switch.md#if-the-partial-tasks-must-be-identical) at `86776e03576e6c0ac760925189493f018671a5f0` if all copies have to use one task. Put the positive promises of the $m=M+2$ factors in direct product and likewise their negative promises. Leave mixed signs unspecified. Make $m$ copies and read only slot $i$ of copy $i$, at **every** occurrence of its variables. The physical images at every step of all paths are unchanged. Each slot alone costs more than $`P^{15}`$ by fixing the controls high. Its logical bit count is at most $P$ eventually. If every pair of positive and negative laws admitted a test at $`P^8`$ with signed gap at least $1/(2m)$, the cited voting argument would give an exact monotone test in $`O(P^{11})`$ gates. Fix the contrary pair of laws per slot. A test at $`P^8`$ on the common task can gain less than $1/(2m)$ in each hybrid changing one slot law with all others fixed independently. Its total gap is below $1/2$, impossible for an exact separator. No unread slot is charged to the evaluated circuit or used to select a path.

The small **global full minimum** packing on exactly this circuit still follows from [the projected support cover](rings.md#why-the-same-circuit-resists-all-full-minima). Changing its width to $`w_0`$ still suppresses the entire numerical union across all these and all other covered products. The strengthened example establishes that changing the map, order, law or which trial stays hard is unnecessary to extract the large pooled count on the first implementation.
