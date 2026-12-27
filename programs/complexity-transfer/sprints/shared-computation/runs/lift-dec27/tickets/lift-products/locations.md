# How many charge locations does the full Index transfer need?

**Additional SYNTH candidate.** On the original simple cubic WIDTH graph $`H_q`$, $`N=8q^2`$, let $b$ be any integer from a sufficiently large absolute constant through $N$. One can first reserve **exactly** $b$ vertices. At every odd charge arbitrary on the other $N-b$ vertices, with at most $`\delta b`$ ones on the reserved vertices, full-product one-bit AND search has

```math
\log_2 s=\Omega(b+\log N)
```

for some absolute $`\delta\gt0`$. This holds even with only vertex outputs and with up to $`\delta b`$ arbitrary host edges removed provided the remainder is connected. The choice of reserved vertices precedes these removals and the charge. We use the same exact full-root, overlapping binary rectangle DAG convention and external rational degree premise as in [linear.md](linear.md). The extra graph input is a classical expansion theorem for two unshifted shears. The simpler original linear-exponent statement needs no such extra input.

In particular, to obtain an exponent of order $`N/\log N`$, one may reserve only $`\Theta(N/\log N)`$ positions on this host. The order is necessary for a **uniform transfer by separate maps with fixed vertex or wrong-pattern labels from a hard full Index source of that order**, by [reference.md](reference.md). The conclusion concerns the transfer. No upper estimate for unrestricted search at other charges follows.

## Moving many charges using entire incidence trees

First consider any connected host with an uncharged subdivision of the [direct tuple network](linear.md) for a connected simple cubic logical graph $G$ on $t$ vertices with edge expansion at least $g$. Recall that each incidence tree identifies its leaves with the centers of the corresponding address tuples. All connections are wire-disjoint and may meet at centers. Suppose $A$ lies in a single connected component after removing the network edges. Allow a set $D$ of physical deletions preserving connectivity in the host, and let $a$ be the number of ones outside $A$. We claim the transfer works if

```math
3a+7|D|+3\le gt/16. \qquad (1)
```

This variation of the supervisor's damage argument charges three logical edges per remaining terminal, irrespective of distances. It avoids an additional logarithm when $t$ is much smaller than the host.

1. Pair charged sites of $A$ up to one along paths using no network edge, summing modulo two. Discard the edges of $D$ from this correction. Its support $F$ is still disjoint from the network. The residual $`c\oplus\partial F`$ has odd weight at most $`a+1+2|D|`$. Delete from $G$ every logical edge touched by $D$ in any of its connections, at cost at most $`|D|`$. There is a unique component $`G_0`$ with more than $t/2$ vertices by summing boundaries as in [linear.md](linear.md).
2. For **each** residual site take a path in the remaining host to its first hit on the union of connections of $`G_0`$, allowing length zero. Select a logical edge whose connection contains that hit. One endpoint $v$ of this edge has degree at least two in $`G_0`$, since $`G_0`$ is connected with more than two vertices. Mark $v$. After all sites have been treated, delete every edge of $`G_0`$ incident to a marked vertex. Charge at most three edges per site. By (1) the final strict majority component $`G_1`$ exists and lies inside $`G_0`$. Retain only its data connections. Call the remaining undeleted physical wires free, including intact connections for logical edges outside $`G_1`$.
3. At a marked vertex all the original tuple centers are connected by free wires. Indeed two distinct intact incidences are available by the degree test **before** marking. For any tuples $x,y$, choose a tuple with the first of those two addresses from $x$ and the second from $y$. Their corresponding incidence trees give a walk from $x$ through that tuple to $y$. All tuples are present for routing, even when some addresses will be fixed dummy letters for data. In particular the site can reach every center of its marked vertex via its first hit and the now free hit connection.
4. Choose a public logical path in $`G_0`$ from each marked vertex to its first vertex $w$ in $`G_1`$. All edges of that path lie outside $`G_1`$, including the last edge into it. All their connections are intact and free. Reachability of every center at one end implies reachability of every center at the other end, by choosing the appropriate shared address. Thus for each site there is a **fixed** final vertex $w$ all of whose centers are reachable by free wires. This includes the case of several sites using the same marked vertex, or a path through a discarded small component.
5. The source charge is the mod-two sum of these endpoint singletons on $`G_1`$, still odd. It is known before the input. Given the address row, Alice knows its selected centers, using fixed dummy letters at missing incidences. For each site she picks a free path to the selected center of its public $w$. On free wires she gives the XOR of all these path indicators and the fixed mask $F$. Bob supplies constant one there. Paths may overlap each other and $F$. The boundary identity moves exactly the residual to the selected centers with the prescribed logical charge. Data on the retained connections are as in [linear.md](linear.md). Only genuinely defective selected centers fail. Pullback costs no nodes.

These steps need no globally consistent choice of one address at a discarded vertex. A path inside its released star can pass through several different tuples. Releasing just one incidence might leave address classes disconnected.

Every middle cut of $`G_1`$ costs more than $gt/6-gt/16=5gt/48$. With $`d=\lceil5gt/144\rceil`$ the [external degree benchmark](positive.md) gives $`\log_2 s\gt d/256-2=\Omega_g(t)`$, as $t$ grows. Full covers, common sink validity, shared nodes, and the two separate input maps are unchanged.

## A cubic source using just the pure shears

Take a large odd prime $p$ and the nonzero column vectors over the field of $p$ elements. Use one undirected link per vector per forward permutation

```math
U(x,y)=(x+2y,y),\qquad V(x,y)=(x,y+2x).
```

Retain multiplicity and both incidences of loops. Use the classical Selberg consequence stated for **exactly the coefficient two generators** in [Bourgain and Gamburd, Annals of Mathematics 167 (2008), p. 626, the second generating set before Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p07.pdf#page=2). The Cayley graphs of $`\mathrm{SL}_2(\mathbb F_p)`$ generated by the two matrices and their inverses have expansion bounded below for large primes. Only this fixed-generator statement is used.

The same holds for the four-regular multigraph above. Map a group element to its first column. Every nonzero vector has equally many preimages since it extends to a determinant-one matrix and the group acts transitively. Left multiplication by a generator acts on the column by that generator. For a subset of columns, the two shore sizes and the number of crossing edges are therefore multiplied by the same fiber size in the lifted cut, counting the two forward labels once in each graph. This is also immediate by summing directed incidences out of one shore.

Replace each vector by a four-cycle of ports, using links from 0 to 2 for $U$ and 1 to 3 for $V$. This makes a simple cubic graph, including at fixed vectors since loop links join opposite ports. Its order is $`t=4(p^2-1)`$ and its expansion is at least some fixed $`g\gt0`$ by the [bounded-block cut estimate](regular.md). This source is used only inside the host. The host remains the original eight-port $`H_q`$.

## Realizing the network in fixed-size windows

Put $`M=2^{32784}`$ and $`W=100000M^3`$, both fixed. Suppose $`q/p\ge4W`$. The direct tuple network above needs a subdivision using at most

```math
4352 M^3 W p^2 \qquad (2)
```

physical edges of $`H_q`$, **independent of the pitch** $q/p$. This is why a growing ratio $q/p$ is useful. We adapt [WIDTH's interval layout](../lift-regular/minor.md) at `76e034c471ab67166c79a23d82874e61a1443002`. With no translated coarse move there is no need to carry a full cell distance.

Each cell has four logical vertices. There are $`16M^3-12M`$ network vertices, $`24M^3-20M`$ internal edges and $M$ external links per pure move. At the nonzero cell $(a,b)$ use integer fine points

```math
X=(q/p)a+Wu,\qquad Y=(q/p)b+Wv,\qquad 0.1\le u,v\le0.4.
```

Use all residues modulo $q$ for the fine host. We use only these windows and specified intermediate points.

**Unit steps.** A horizontal grid step uses the intermediate first coordinate $X-2Y$ if $`u\lt0.25`$, and $X+1+2Y$ otherwise. The first uses the untranslated shear backward then the translated one forward. The second reverses the order. Their new offsets relative to the corresponding cells with first indices $a-2b,a+2b$ lie respectively in $[-0.7,0.05)$ and $[0.45,1.201]$. Offsets are in units of $W$. They avoid the windows and each other even after changing cells or reducing modulo $q$, since the pitch is at least $4W$. For a fixed fine row and fixed sign the intermediate coordinate is a translation of $X$, hence injective. Transposition gives vertical steps. Horizontal and vertical intermediate points cannot coincide since their outside coordinates differ.

**External links.** For address $`j\in\{0,\ldots,M-1\}`$ let $s=j/(1000M)$. Target offsets $(0.12,0.12+s)$ at a $U$ tail and $(0.11,0.145+s)$ at a $V$ tail. Round up each actual fine coordinate and use the actual pure shear image. The nominal offsets at the heads are $(0.36+2s,0.12+s)$ and $(0.11,0.365+s)$, with error less than $3/W$. Indeed reducing modulo $q$ just changes the cell index by a multiple of $p$. These direct links have both ends in windows. In each cell the $3M$ left ends are below first offset $0.13$, the $M$ right ends above $0.35$. Each side has distinct heights since each of its groups has spacing $`1/(1000M)\gt3/W`$ and the three left groups have separated ranges. Their heights all exceed $0.11$.

**Internal layout.** Assign distinct consecutive columns beginning at first offset $0.15$ rounded up, all below $0.16$. Give the left ends the leftmost columns in increasing height from left to right, the right ends the rightmost columns in increasing height from right to left. Start each column at second offset $0.104$ rounded up and extend it for as many rows as internal edges. The top is below $0.106$. Extend columns with external ends to the appropriate height and turn outward to the end. Each turn crosses only columns on that side that ended earlier. For each internal edge give its two columns their own common low row, distinct for every edge of that cell. Use a direct $U$ link on both columns from that row and join the images horizontally. These segments lie in first offsets $[0.358,0.372)$ in the destination window at low rows below every external turn. Only one cell sends such segments to any given cell, since $U$ permutes the nonzero vectors. This works also for a loop. All direct moves have both ends in windows and all interior points of unit-step paths are outside. Thus the column branch sets, turns and linking paths give the minor. Passing to ports and choosing medians gives the subcubic subdivision.

The number of grid steps per segment is at most $W$. The vertex, internal-edge and turn counts are smaller than those of the direct eight-port layout in [linear.md](linear.md). Using its bound $`256M^3W`$ on fine-base edges per cell and factor 17 for port expansion proves (2). No divisibility assumption was made.

## Choosing the reserved set and proving the tradeoff

Use [Bertrand's postulate](https://math.stanford.edu/~ksound/Math152A10/Bertrand.pdf#page=1) with $`P=\lfloor\sqrt b/(1000W)\rfloor`$ to take a prime strictly between $P$ and $2P$. Assume $b$ sufficiently large. We obtain

```math
4Wp\le8\sqrt b/1000\lt q,\qquad
t\ge \alpha b,\qquad \alpha=1/(2\cdot10^6 W^2).
```

Here $`b\le8q^2`$ and $`P\ge\sqrt b/(2000W)`$. Substituting $`p\le 2\sqrt b/(1000W)`$ in (2) bounds the number of used physical edges by

```math
\frac{17408M^3}{10^6W}\,b\lt hb/4,\qquad h=1/40.
```

As in [linear.md](linear.md), deleting those network edges leaves a component missing at most $b/4$ of the $N$ vertices. Choose any $N-b$ vertices of that component as $A$, reserving the others. Take $`\delta=g\alpha/320`$. Then $`a,|D|\le\delta b`$ give $`3a+7|D|+3\le g\alpha b/32+3\le gt/16`$ for all sufficiently large $b$. The many-site argument proves the desired exponent. A connected host also needs at least $N$ terminals, since any vertex can be the sole defect by pairing paths and using Bob's all-one mask. This supplies the $`\log N`$ term.

The [occurrence and port comparisons](decision.md) remain valid, with proportional lengths and internal-gate counts. For each nonempty reversed-port promise at most two deletions suffice, within the budget for large $b$ and preserving connectivity. In particular one obtains the original $`\Omega(N/\log N)`$ logarithmic-size target while leaving all but $`O(N/\log N)`$ host vertices free to receive arbitrary charge bits.

**Necessity for the specified method.** Suppose a comparison worked for every odd charge supported in $N-b$ prescribed free locations, with at least one free vertex. Choose ones on all those locations, except omitting one if needed for odd total. There are at most $b+1$ zeros. If a full Index lift of a connected Tseitin source on $t$ vertices needs $`\exp(\Omega(t))`$ nodes, the [fixed-label test](reference.md) implies

```math
t=O(b+\log N+N/t)=O(b+\sqrt N).
```

For the last step either $`t\le\sqrt N`$ or $`N/t\lt\sqrt N`$. This argument also applies to the [fixed forward-port labels](decision.md), replacing the constant list size by 350. Hence for $`t=\Theta(N/\log N)`$ we need $`b=\Omega(N/\log N)`$, and for $`t=\Theta(N)`$ we need $`b=\Omega(N)`$. Both orders are attained here, with absolute constants under the stated premises. These statements concern fixed-label source transfers, leaving the actual complexity of all-charge product search open.

## Verification boundary

[Stars.lean](Stars.lean) checks the two-incidence connection, propagation between tuples indexed by the same three positions, the unit-step offset bounds and (1)'s damage accounting. The incidences can be permuted to put their shared coordinate first. Run from `lean/` using `~/.elan/bin/lean` and the relative path. Lean 4.19.0 reports at most `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B stars.py` and `python3 -B windows.py` here. [The star test](stars.py) checks address reachability on the eight-vertex logical example with up to four initial losses preserving connectivity and up to three released stars, after contracting free tree interiors. There were 16,488 cases with a surviving strict majority, 131,672 hit-address tests, 360,512 reachable goal tuples and 352 further free edges counted over these cases. There were also 21,584 adverse cases losing the majority beyond the budget. [The window test](windows.py) checks the actual rounded external placements, disjoint turns and internal row endpoints on five instances with prime side 3, 5, 7 or 11 and two or three addresses. It represents whole intervals, without enumerating the large host.

This argument builds on the supervisor's connection deletion and the WIDTH layout. It uses Selberg's expansion consequence as reported above, alongside the earlier premises. The full geometric, parity and communication claims are hand deductions. Neither priority nor independent verification is established.
