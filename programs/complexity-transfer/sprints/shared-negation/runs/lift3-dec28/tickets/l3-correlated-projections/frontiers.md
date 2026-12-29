# Simultaneous choices across changing cuts

**PRIOR · compare · candidate.** There is a single cheap monotone circuit for a class containing all the [marker examples](histories.md#realizing-the-comparisons), even with logarithmically many overlapping private rows and arbitrary additions. But even a union of interactive tests, each using its own balanced partition and its own summary functions, has an exponential obstruction if each accepts soundly and communicates too little across its partition. This holds on one common distribution at any one interior weight. The same test does not bound the price of an AND of unsound partial checks.

Use the [fixed model and installation](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/regions.md#fixed-installation), including the ordered family, all-owner direct cube $Q$, charge at the first core vertex, physical gate convention and both full closures.

## A raw circuit for joint references

Fix any order of the $N$ sockets. At each cut $i$, prescribe a set $`A_i`$ of binary labelings of all crossing edges. Start and finish with the empty labeling. At a socket process every old labeling and every binary tuple there agreeing with it. The pair determines the next labeling. Keep it only if in the next set. AND the old possibility with the **raw tuple permission** and OR the results by new labeling. Also require the $D$ pinned ones. By induction this accepts exactly when the pins are present and some coherent binary row with allowed boundary words is present. If desired, restrict tuples further in advance. In either case all physical negatives are rejected even away from $Q$, since any acceptance contains a direct positive with extra ports only. No constraint is put on unused permissions.

There are at most eight extensions per old labeling. Thus at most

```math
 D+16\sum_{i=0}^{N-1}|A_i|
```

physical AND/OR gates suffice with zero NOTs, regardless of the number of full rows. A family of orders can share the pins, add the respective table costs and use one OR. The table is simultaneous over all possibilities. It never labels a selected witness on output.

Apply this to the marker layout with $k$ blocks of $b$ digits, $`2^b`$ markers per block and $t$ private parity rows in total, split between the two sides. Let each chain sum in block and digit order. For definiteness form each common digit $`x_i=u_i+v_i`$ once, keeping its two free inputs local, and distribute it to all consumers by a chain of copies. Cutting this chain to define the separate projections just supplies the same digit on both sides. There are $`O(kb(2^b+t)+t\ell)`$ guest sites including long pin wires. Assume this is at most a sufficiently small constant times $`P/\ell^2`$. Embed with the elementary routing already used in [the supplier](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#encoding-the-left-side-of-1).

Process one block at a time. Store the $t$ partial parities and at most $b$ current digits on wires. Generate the digits successively. Process markers one at a time, carrying one marker along its own copy chain through the digit tests on both sides. Then send one digit at a time through its coefficient tests and update each affected chain in turn. The copy chains can be chosen in exactly this order. Each operation replaces an old wire by its continuation with only constantly many temporary wires. Insert the interiors of a routed wire in transmission order immediately after processing its earlier endpoint. This adds only constant temporary storage. Every edge outside the layout is set to zero. Thus all binary labelings on the live wires with those exterior zeros give

```math
 |A_i|\le 2^{t+b+O(1)} .
```

Signs and the direction of traversal cost no input complements. Every coherent row using these wires and binary labels with zero exterior is covered, even with arbitrary additional permissions. In particular the circuit accepts the hard positive marker inputs without knowing coefficients, targets, markers or their presentations. It may also admit coherent rows outside the chosen templates, which is sound.

For $`b=\lfloor\ell/2\rfloor`$, even $`t=\lfloor 6\ell\rfloor`$ and $`k=\Theta(\ell)`$ meet the placement condition. This gives $`O(P^{15/2})`$ gates, below the literal cap for large orders. With $`t=\lfloor\ell\rfloor`$ it costs $`O(P^{5/2})`$. Both prices work at every weight at once **with this restriction on positive witnesses**. Increasing $k$ up to the placement condition does not change the displayed price. These are supplies for restricted positive duties only. The small boundary description is the missing premise for general $`R_3`$.

## One distribution for every proposed receiver

Use the existing [induced packing premise](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) on the **actual owner skeleton**, of order $`n_0=\Theta(P)`$. Take two disjoint expanding sets of $`T=\lfloor c n_0\rfloor`$ owners for a sufficiently small fixed $`c\gt0`$ below a third of the packing fraction. Keep their full cycles and internal links. These two connected socket graphs have $`m=(\Delta+1)T=\Theta(P)`$ vertices each. In the first one, called $J$, each cut with at least $`m/3`$ vertices on each side has $`\Omega(m)`$ edges across it by [cycle rounding](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once).

Attach a simple path to one vertex of $J$ that leaves $J$ immediately, never returns and has more than $`H\ell`$ internal sites. Here $`H\ell`$ bounds the number of observed ports in any region. Take a shortest connection between the two graphs in the full socket graph and extend inside the second. The connection is $`O(\ell)`$ by expansion. In the second graph a depth-first search has a linear stack at one third finished by the middle-cut bound. Indeed every edge out of the finished set meets the stack. Connect the entry to that simple path by a shortest path and follow its longer half from the meeting point. Truncate after the necessary $`O(\ell)`$ sites. This uses only sockets of the original installation.

Each vertex of $J$ is a terminal. Give it exactly two tuples.

* The fixed **dormant** tuple uses label two on every edge of $J$ incident to it and on the attached path if present.
* The varying **live** tuple is all zero or has one incident edge of $J$ labeled one. It always uses zero on the attached path.

All remaining incidences are zero. Each terminal's group of varying permission ports represents **one local input**. Choices are independent across terminals. At each internal site of the path permit just the equal pairs $00$ and $22$ on its two incidences. Pin its far end to zero. As usual use zero for all unused incidences at these sites, even at chords. Enable unused zero tuples and pad once at unused sockets to any chosen interior weight. The numbers of extra required ones and unavailable permissions compared with unrestricted padding are each at most $`q^3(m+O(\ell))`$. Choose $c$ to make this smaller than either fixed margin. All product words now have the same weight.

In the direct test the marginal of label two propagates unchanged along the path and on every edge of $J$. It equals the dormant coefficient at each terminal. The pin forces it to zero everywhere. By oddness the live coefficient is one. Hence even the odd test fails on any disagreement of two endpoint choices. This gives a physical negative. Consistent choices correspond exactly to matchings of $J$ and give coherent **binary** rows, with one-edges forming a matching. This meets the short-path promise with room to spare. For every regional observation choose a missed site on the long path. Give all terminals their dormant tuples and use label two up to the missed site, then zero to the pin. Enabling the missing tuple at that site gives a positive agreeing on all observed ports. The anchor still defeats the response on $Q$. Thus every product word is in $Z$. The symbol two in the repairs is never needed in the required positive witnesses.

### Count communication even when the cut changes

Consider any cover by rectangles in this product of terminal choices. Each rectangle may use **its own** partition of the terminals into two parts, each of size at least $`m/3`$. Each must accept only consistent words. No semantic restriction on either factor is made. A nonempty rectangle fixes the value on every crossing edge across all its accepted words. Otherwise combine the left choices of one word and right choices of another. That product word is inconsistent, still at the tested weight and still in $Z$.

Independently mark each guest edge with probability one half. Keep just the marked edges having no marked neighbor. This is a matching. Each cut crosses $`\Omega(m)`$ edges. From them greedily choose $`\Omega(m)`$ edges with disjoint closed neighborhoods in the line graph, since its degree is at most four. Their kept bits are independent. Each is one with probability between $`1/32`$ and $`1/2`$. Consequently **every** allowed rectangle has mass at most $`2^{-\delta m}`$ for a fixed $`\delta\gt0`$ under the same positive distribution.

In particular, consider a disjunction of sound receivers. Receiver $j$ is allowed arbitrary private decisions and interactive communication across its own balanced partition, with at most $`c_j`$ bits on each computation. This includes arbitrary summaries of correlated projections, and no consistency across presentations is assumed. A deterministic binary protocol with public output at the leaves accepts a union of at most $`2^{c_j}`$ rectangles, by restricting just the speaker's side at each move. Charge a final decision bit if needed. A receiver using shared inputs can be included by first transmitting their values and charging these bits as well. A nondeterministic union may simply count the accepting rectangles. Necessarily

```math
 \sum_j 2^{c_j}\ge 2^{\delta m}.
```

More generally the fraction of positives covered under the distribution is bounded by the left side times $`2^{-\delta m}`$. This rules out a polynomial bank with $`o(m)`$ bits apiece even when partitions vary, independently of the complexity of any message. It does not assign distinct physical gates to different receivers. To apply it to a physical circuit one needs the stated communication or rectangle cover. Shared, input-dependent information crossing a proposed cut cannot be silently dropped.

Each order table above has a cut just after half the terminals. Fixing its boundary labeling separates a prefix witness from a suffix witness, giving one rectangle on the terminal product after fixing all other ports. This uses the *same labeling* in both halves. Arbitrary choices of orders and arbitrary local compression at these joins are therefore subject to the bound whenever they give the prescribed cover. The same argument allows different balanced cuts for different certificates. A joint decision can escape by sending many bits, by mixing the sides before a proposed split, or by combining partial tests which need not be sound separately. In fact on the product alone an AND of separate checks of endpoint agreement (OR over the two agreeing bits at each edge) is cheap. This last control gives no sound test on arbitrary additions by itself.

### Local control for the activity argument

An earlier version used a separate decoding site at each incidence. In decoded coordinates its triples of terminal label, activity and value were $`(0,1,0),(1,1,1),(2,0,0)`$. An odd choice with activity one matching the marginal of a terminal singleton forces the live value, since each first label determines the entire triple. The [finite control](controls.py) retains this test. Directly matching the dormant symbol above avoids all these extra sites and an embedding of a separate guest graph.
