# Keeping the earlier WIDTH charge locations

The [linear transfer](linear.md) initially chooses its large free set after laying out the tuple network. This argument preserves **the exact off-grid set** previously chosen in [grid.md](grid.md) at `2013ad8740719a7acebf6c57686fa2cd0f98ed98`. The allowed rate of sparse exceptions outside the set may decrease. No choice of grid depends on the charge or on which two host edges are lost.

Let $`d\ge9`$ be the fixed earlier spacing, $`m=\lfloor q/d\rfloor`$, $`r_a=\lfloor aq/m\rfloor`$ and $`\mathcal L`$ the set of all $`r_a`$ modulo $q$. The earlier set $A$ consists of the eight ports at every point with both coordinates outside $`\mathcal L`$. Thus $`|A|=8(q-m)^2\ge (1-1/d)^2N`$. Retain exactly the edges of $K$ from [grid.md](grid.md). In particular every row of $`\mathcal L`$ retains all horizontal matching links and all port edges joining 0 to 1 and 4 to 5. In each column of $`\mathcal L`$ the corresponding vertical pairs 2 to 3 and 6 to 7 are intact. At every crossing the full cycle remains. The vertices of $A$ are in one connected component using only edges outside $K$.

**Claim.** For $`\ell=\lfloor m/16\rfloor\ge1`$, $K$ contains a subdivision of the actual cubic port graph $`H_\ell`$. This is stronger than simulating its cuts with overlapping walks. It is useful here because each lost physical edge must cost at most one logical connection.

## Shifting the crossings

For all integer $i$ define

```math
Q_i=r_{\lfloor im/\ell\rfloor+3},\qquad
\rho=q/m,\qquad E_i=Q_i-iq/\ell.
```

Then $`Q_{i+\ell}=Q_i+q`$ and $`2\rho-1\lt E_i\le3\rho`$. The first rounding loses less than one index and the second less than one physical unit. Thus

```math
Q_{i+2j}\lt Q_i+2Q_j\lt Q_{i+2j+1}. \qquad (1)
```

Indeed the left difference is greater than $`3\rho-3`$ and the right difference is greater than $`q/\ell-7\rho-1\ge9\rho-1`$. These inequalities hold on integer lifts before reduction modulo $q$. They ensure the correct order of the incoming and outgoing port pairs. Without the shift this order can fail. For instance at $`q=295,d=9,m=32,\ell=2`$, unshifted indices give $`Q_0=0,Q_1=147,Q_2=295`$, so $`Q_0+2Q_1\lt Q_2`$.

## Actual subdivision

Use as branch vertices all eight ports of each $`(Q_i,Q_j)`$ modulo $q$, keeping the cycle edges there. Here $i,j$ are residues modulo $`\ell`$ and we take integer lifts when discussing their cyclic order. Along the row $`Y=Q_j`$, write a port number with its first coordinate as subscript. The retained horizontal edges contain one cycle with successive pieces

```math
4_{x+2Y},\quad 0_x,\quad 1_x,\quad 5_{x+2Y+1},\quad 4_{x+2Y+1},\quad 0_{x+1}.
```

The steps use a matching link backward, one port edge, the next matching link forward, one port edge and then the next backward link. As $x$ runs through the residues this visits every horizontal port once before returning. The outgoing pair at $x$ lies between the incoming pair at $x+2Y$ and the next incoming pair in that order.

On this cycle mark the incoming and outgoing pairs at the selected crossings. By (1), the outgoing pair at $`Q_i`$ is between the selected incoming pairs at $`Q_{i+2j}`$ and $`Q_{i+2j+1}`$. There is one such outgoing pair per interval since $`i\mapsto i+2j`$ permutes the coarse residues. Use the arc from the preceding selected port 4 to port 0 of this pair and the arc from port 1 to the next selected port 5. These realize precisely the two horizontal moves of $`H_\ell`$. The two edges within selected pairs already belong to the retained crossing cycles and are excluded from the arcs. All arc interiors are disjoint, contain no selected port, and may use other unselected crossings. This remains true for a move returning to the same coarse cell, since the ports are distinct.

Transpose this construction using ports 6, 2, 3 and 7 on each selected column. The vertical paths and horizontal paths use disjoint port types, and neither uses an interior vertex on a selected crossing cycle. Thus the specified graph is a subdivision.

## Applying the comparison

Set $`L_0=100000M^3`$ for the [WIDTH layout lemma](../lift-regular/minor.md) and use

```math
k=\lfloor\ell/L_0\rfloor=\lfloor q/(16dL_0)\rfloor .
```

Within $`H_\ell`$ use either of the two uncharged networks in [linear.md](linear.md). Subdividing again inside $K$ preserves disjointness of interiors and the single logical label per used physical edge. The first bulk correction in that proof stays outside $K$. We do not need the bound on the size of the network to obtain a free component here. The sparse correction and logical damage estimates apply unchanged with $`L=16dL_0`$. Thus for this earlier set $A$ the same $`\log_2 s\gt k^2/36864-2`$ applies at arbitrary charge bits on $A$, sufficiently sparse exceptions elsewhere and odd total. It also applies with the allowed deletions, copying and reversed-port promises.

**Checks.** Run `python3 -B subgrid.py` here. [The port check](subgrid.py) traces each arc, testing the actual matching and retained port edges, endpoint coverage and pairwise disjoint interiors. The eight examples have side lengths from 144 to 1,471, including both unequal gaps and exact divisibility. They trace 468 coarse matching paths and see 80 failures of the unshifted ordering test. [Loss.lean](Loss.lean) verifies the error inequalities after multiplying by $`m\ell`$. The quantities named `Q`, `C` and `B` in `interlace` stand for $`q\ell,m\ell,qm`$. The remainder bounds in `scaled` use $`u=im-\ell\lfloor im/\ell\rfloor`$ and $`v=q(\lfloor im/\ell\rfloor+3)-mQ_i`$. The global embedding is a hand argument building on WIDTH's port graph and the supervisor's damaged-connection transfer.
