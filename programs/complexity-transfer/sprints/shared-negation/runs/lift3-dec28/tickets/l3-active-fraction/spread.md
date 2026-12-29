# How many control settings must one hit serve?

**Candidate obstruction with unrestricted raw access in every pair.** Use the [same fixed host, prices and regional disagreement](order.md#exact-cost-of-using-the-two-counts) and all three [lower premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of simultaneous induced packing, full-alphabet Index lifting and connected rational Tseitin degree. We test the requested **bank**, even when the decoder need never report its individual hits or a control value. A general separator need not use this representation.

## Quantifiers and bounds

Fix any positive integer $d$ independently of the order and saving. On the host there are $d$ simultaneous control counts with $`r_i=\Theta(P)`$ nested settings each, and a common path of $`h=\Theta(P/\ell)`$ successful data settings. Put $`R=\prod_{i=1}^d r_i`$ and $k=d+1$. The grid and the **law** of the path are fixed before choosing a circuit. All $Rh$ grid words are actual residual positives. One fresh data failure at any step gives an actual residual negative.

For any bank of $T=O(P)$ pairs $`B_i\le A_i`$ of positive binary circuits, with joint price at most $`P^8`$, write $`a=\sum_i A_i`$, $`b=\sum_i B_i`$ and $D=a-b$. Suppose $a=b$ on all $Y$ and $`D\ge1+\lfloor b/M\rfloor`$ on all $X$, $`M=\lfloor P/g\rfloor`$, $`1\ll g\le\ell`$. The proof only needs these promises on the displayed grid family and its failures. On a realized path let $`K_i`$ be the number of control vectors where $`A_i-B_i=1`$ at **some** path position. With probability $1-o(1)$ over the common path, at least $`\Omega(h)`$ separate slots satisfy

```math
 K_i=\Omega\left(\frac{Rh}{M(\log_2 g)^k}\right). \qquad (1)
```

Under the extra requirement $`D\ge1+(b/M)^2/8`$ on $X$, at least $`\Omega(h)`$ slots satisfy

```math
 K_i=\Omega\left(\frac{Rh}{M}\right). \qquad (2)
```

There is no prior fixing of which slots, what activates them, how they are grouped or what side wires they use. The count is of positions in the bank, so copies of a wire have their own multiplicities in the inequalities. One physical producer is still charged once. The exceptional path set can depend on the bank. The weaker existential conclusions also follow.

For $d=1$, even $`O(P/\ell)`$ possible large counts per hit excludes **every** divergent $g$ under the linear requirement, allowing $o(h)$ unrestricted exceptions. The necessary width is $`\Omega(Pg/(\ell(\log_2 g)^2))`$. In the quadratic case it is $`\Omega(Pg/\ell)`$, linear at $`g=\ell`$. At $`g=\sqrt\ell`$ this last bound is $`\Omega(P/\sqrt\ell)`$. More generally (1) and (2) charge a fraction of all simultaneous settings, respectively of order at least $`g/(\ell(\log_2 g)^k)`$ and $`g/\ell`$. These are bounds on the methods with the stated locality of hits, independent of whether the control values themselves are computed. They hold at any other fixed polynomial gate degree after a fixed increase in the block constant below.

## A hard product inside the controls

Use [the three large tasks and small product](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep). Recall what is used. The large direct tasks $`C_R,C_L,Q`$ are on disjoint expanding pieces, with small direct tasks $`D_j`$ on $`T_0=\lceil C\ell\rceil`$ owners each. Each task asks for binary coefficients supported on allowed tuples with matching cell sums and one unit demand. One logical permission is one physical port. The common stem has a junction where the outgoing demands sum to one. Copy one branch to $`C_R`$, the other to $`C_L,Q`$ and every $`D_j`$. The decision is $`C_R\lor(C_L\land Q\land\bigwedge_j D_j)`$. Success extends to a coherent row. Failure gives inconsistent affine lists whose contradiction supplies common slopes and an odd total of right sides. A spanning tree moves the offsets to the prescribed singleton charge. Every regional neighborhood misses a stem vertex and can take zero on all tasks past that vertex. A supported response at the source cannot reach across that omission. Thus all completions lie in $Z$, with the true signs in $U,V$.

Pin $`C_R`$ to bottom and $`C_L`$ to top. Use $h$ small tasks, fixing leftovers to top. Take $C$ sufficiently large in terms of the gate exponent and $d$ alone. There is a row law for each small task under which **every** positive circuit of the indicated degree rejecting all failures accepts a fraction at most $`P^{-d-5}`$. Indeed [the direct price](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) grows as $`2^{\Omega(T_0)}`$. Start with the coherent logical rows. If such a test always removed a fraction exceeding $`P^{-d-5}`$ of the remaining rows, the OR of $`O(P^{d+6})`$ tests would cover them all by geometric decay from at most $`2^P`$. This contradicts the price for sufficiently large fixed $C$. Use the uniform law on the nonempty remainder. This is the [earlier single-piece deletion argument](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-013129-game.md#a-distribution-attaining-the-old-scale).

Keep one coherent row present in $Q$. Split the remaining permissions into $d$ nearly equal sets and enable an arbitrary fixed prefix of each. There are linearly many such permissions, since each of linearly many sockets has at least two independent label positions. Each control count ranges over the prefix lengths in its set, including zero. This varies genuine permissions at the large task, independently of the raw data. The argument works about **any** fixed coherent row.

Start all small tasks at top. In a fixed order replace them independently by their successful row draws. Use the $h$ post-step settings in reverse order as the last increasing grid axis. For a fixed control vector and any one pair, at a fresh replacement with $`B_i=0`$ before it, $`B_i`$ stays zero on every substitute. Thus $`A_i`$ rejects all failures there. Conditional on past draws the probability of a hit at that step is at most $`P^{-d-5}`$. A union bound over $RTh$ choices shows that except with probability $o(1)$, **every** hit at every control vector occurs with the lower bit falling from one to zero on that replacement. It can do so at most once per control vector. Work on this event. Each slot hits at exactly $`K_i`$ grid points. Monotonicity of each upper bit holds simultaneously in all increasing directions.

## The rectangle charge

Remove any $m$ exceptional slots and call a cell bad if a removed slot hits there. At most $mR$ cells are bad. Suppose each other slot hits at most $K$ cells, with $`K\ge1`$. Write $N=Rh$. If a box contains $n$ good cells of difference at least $v$, every point coordinatewise above the box satisfies

```math
                    a\ge nv/K. \qquad (3)
```

Indeed all $nv$ hit occurrences come from remaining slots and each contributes at most $K$ of them. Every such upper bit is now one. This uses no claim about the lower bits staying off. In particular the cost of the same true upper appearing at many later settings is paid by (3).

On every grid word the linear condition gives $`D\ge1`$ and $`D\ge a/(2M)`$ since $`b\lt MD`$ and $a=b+D$. In the quadratic case

```math
                    D\ge (a/M)^2/18 . \qquad (4)
```

Indeed $`a^2\le2b^2+2D^2\le16M^2D+2M^2D`$ since $`D\le T\le M^2`$ eventually. Put $`U_0=N/(MK)`$. Also $a/M=O(g)$ everywhere.

### Equal boxes for the linear condition

Let $`s=\lceil4\log_2 g\rceil`$. In each dimension of length $`n_i`$ take $s$ consecutive intervals of length $`\lfloor n_i/(2s)\rfloor`$, starting at a uniformly chosen position in the first half, independently across dimensions. Use the $s$ diagonal boxes in order. Number positions from zero and take starts below $`\lfloor n_i/2\rfloor`$. Each box has volume at least $`N/(4s)^k`$ eventually. At any particular offset within any box, the starting positions inject into the full grid. Hence its expected bad fraction is at most $`3^k m/h`$. For $`m\le h/(8\cdot3^k)`$ some translation has at least $s/2$ boxes each at least half good, by averaging. Keep just those in increasing order.

If $`U_0\ge8(4s)^k`$, (3) takes a lower bound $v$ on $D$ in a kept box to $`a/M\ge4v`$ on the next box and at the final grid maximum. Thus the successive lower bounds double from one. At the maximum this contradicts $a/M=O(g)$, since $`2^{s/2}\ge g^2`$. Consequently $`K\gt N/(8M(4s)^k)`$. Removing the slots above a sufficiently small constant times the bound in (1) proves that assertion.

### Shrinking boxes for the quadratic condition

Use $`s=\lceil\log_2 g\rceil`$. In each dimension choose an endpoint in the upper half of the grid, at least $`\lceil n_i/2\rceil`$ and below $`n_i`$. For $`j=1,\ldots,s`$ take diagonal boxes with coordinate intervals

```math
 [e_i-\lfloor n_i/2^j\rfloor,\ e_i-\lfloor n_i/2^{j+1}\rfloor).
```

The boxes increase in order toward the endpoint. Each side is at least $`n_i/2^{j+2}`$ eventually since $`2^s\le2g`$ and even the shortest dimension is $`\Theta(P/\ell)`$.

We can choose an endpoint for which **every** box is at least half good, provided $`m\le c_k h`$ for a sufficiently small positive constant. Here are the details to avoid a loss depending on $s$. Call an endpoint poor if one of its boxes is more than half bad. From all such witness boxes greedily take disjoint boxes in order of increasing $j$, skipping any intersecting a chosen box. The total volume chosen is at most $2mR$. Every poor endpoint belongs to the expanded neighborhood of a chosen box at some scale $j$. Indeed its own witness at scale $`j'\ge j`$ meets the chosen box, or was chosen itself. From an intersection point to its endpoint the displacement is at most $`n_i/2^j`$ in every dimension, at most four times that chosen side length. Enlarging each side by four lengths at both ends therefore covers all poor endpoints. Their number is at most $`2\cdot9^k mR`$, less than the $`N/3^k`$ candidate endpoints for small enough $`c_k`$.

At such an endpoint, suppose $`U_0\ge 16\cdot2^{4k}`$. Inductively $`D\ge 2^{2k(j-1)}`$ in box $j$, starting with one. By (3) on the half-good portion,

```math
 a/M\ge \tfrac12 U_0\,2^{-k(j+2)}2^{2k(j-1)}
          \ge8\cdot 2^{kj}
```

on the next box and at the endpoint. Equation (4) gives the next inductive bound. The endpoint estimate for $j=s$ contradicts $a/M=O(g)$ since $`k\ge2`$. Removing the slots above a sufficiently small constant times the bound in (2) proves the claim.

Thus a small number of globally reusable hits cannot rescue a bank of narrowly selected cells. This argument does not assume that the raw observations or the signed circuits inside any cell have small support. It concerns the resulting **sets of actual hits**. It does assume sound individual hits, automatic for $a=b$ on all $Y$. When using a calibrated bank after false hits, apply it to the resulting sound slots, which can have different and larger hit sets.
