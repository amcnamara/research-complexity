# Adaptive choice against masked and weighted rank selectors

**PREFIX · circuit · candidate.** On the actual width-four and width-seven circuits, there is a single product giving $`\Theta(P)`$ effective count with **every jump one**. This survives the [earlier menu construction](../l3-prefix/menu.md) at `ddaa00813d6ea76f65071e01ae413d937232889c` even together with an arbitrary affordable monotone filter accepting all positives. The filter can block every earlier edge probe. A more general cost bound covers linearly many weighted conjunctions with a bound on **mean** jump.

Keep the [full model and three premises](comparison.md#fixed-model-and-resources) at `1d70969bf7302a25727958663195553d42afd944`. In particular the price is the physical size of one deterministic separator on the fixed ordered split graph and singleton charge, with zero error on both full closures, at most $`P^8`$ gates. The applications have $`K=2^k=\Theta(P)`$. They are controls for a proposed proof, outside the hypothetical growing saving.

## A producer condition and its cost

Group vertices into bounded-size groups as in the [width-four proof](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` or the [width-seven proof](../l3-window/proof.md) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`. Count $D$ crossing incidences. It is $`\Theta(P)`$ by bounded group size and connectivity. At each group form the list of crossing strings extendible internally through enabled tuples. Sum the dimensions of the binary affine hulls of the lists, empty contribution zero, to get $r(x)$. Allow

```math
 R(x)=r(x)+\sum_A w_A c_A(x),\qquad
 c_A(x)=\bigwedge_{e\in A}x_e,\qquad
 U(h)=\sum_A\min(w_A,h). \qquad (10)
```

Here $A$ can be any sets of physical ports, with repetitions of sets allowed, and $`w_A`$ are positive integers. Let $G$ be any monotone binary circuit of size at most $`P^8`$ accepting all host positives. The case $G=1$ is allowed. Suppose the actual producer obeys this finite test for some integer $`b\ge1`$ on host negatives $y$ and positives $x$.

```math
 G(y)=1,\quad R(y)\ge R(x)+b
 \quad\Longrightarrow\quad p(y)\gt p(x). \qquad (11)
```

It suffices to check just the pairs of the construction below. A structural example on $G=1$ is any strictly increasing integer recoding of $`\lfloor R/b\rfloor`$. More generally, nondecreasing functions of $R$ with no constant stretch longer than $b$ consecutive rank values work. There is no condition on the number of skipped **transcript** values.

Start with $M$ probe pieces, $M$ reserve hard factors and $`L=\Theta(\ell)`$ repairs per probe as in [the failure-cost proof](filters.md) at `f2449d46778af62890a731e346e8b93980333b17`. For integer $`h\ge1`$ suppose

```math
 U(h)\le h L M/8 . \qquad (12)
```

There are $`N=\Theta(P)`$ pins and at least $`M/2`$ remaining probes on which **every** comparison (2) wins for $d=b+h$ whenever $`d\le N`$. For $`K\le2P`$ choose $`j=\lceil\log_2(4P/M)\rceil`$, so that $`Q=K/2^j\le M/2`$ and $`j\le k`$ eventually by the ordinary guard. Hence one actual sequence with $`\alpha=1`$, $`W=2^{-j}`$ gives

```math
 K\ge(m+1)2^j\ge\lfloor N/(b+h)\rfloor. \qquad (13)
```

For $`K=o(P)`$ one can use $`j=\lceil\log_2\ell\rceil`$ eventually. Since $`LM=\Theta(P)`$, any $`\sum_A w_A=O(P)`$ admits constant $h$. Even unbounded weights on $o(P)$ conjunctions admit $h=1$. Thus at bounded $b$ these changes cannot reduce the best adaptive score to $`O(P/\ell)`$. More quantitatively, such a score limit under (11) would force $`b+h=\Omega(\ell)`$ for **every** admissible $h$. For $`b=o(\ell)`$ this requires $`\sum_A w_A=\Omega(P\ell)`$ and $`\Omega(P)`$ terms by (12), taking $h$ a sufficiently small constant times $`\ell`$ rounded down. These are necessary costs in (10). They neither suffice to defeat adaptive choice nor measure the size of an unrestricted circuit.

## Surviving the filter

Choose crossing edges with pairwise disjoint endpoint groups, avoiding groups meeting any reserved region. Reducing the constant in $M$ makes the total number of incidences at all touched groups less than $D/8$. Greedy selection then gives $`N=\Theta(P)`$ edges, since each choice removes only boundedly many. Use one zero pin per edge at a specified endpoint. Each decreases rank by exactly one in any subset of these pins. At these groups all other addresses are unrestricted, so the lists are full cubes with just the named coordinates pinned. These changes are disjoint from every probe.

Independently draw full columns on the probe pieces using the [one-sided laws](filters.md#turning-cheap-tests-into-one-selected-run) and then an independent uniform one of the $L$ repairs on each. Keep the hard factors at top. For each piece $i$ remove its repair and consider $G$ with all $N$ pins in place. Conditional on all other repaired choices, this restriction of $G$ costs at most $`P^8`$ and accepts all local positives by gluing. Thus the probability of rejection is at most $`P^{-2}`$. Except on an event of probability at most $`M/P^2`$ all probes survive simultaneously. By monotonicity this works for **every subset** of pins. There is no conditioning of the original law on a successful circuit evaluation.

Why use columns in place of simpler conflicts? For each graph edge and bit, form at each endpoint the OR of its eight ports with that bit. AND the endpoint results for each bit and OR the two. Conjoin over edges. This $G$ costs at most $`32|E|\le4P`$ binary gates and accepts all positives. It rejects every pair of opposite endpoint requirements. Given a separator, AND each actual NOT producer with $G$ before negation, keeping the order, and AND the final output with $G$. This costs at most $`32|E|+k+1`$ extra gates, no additional NOT. On $G=1$ all original values survive. On $G=0$ the output and the entire NOT-input word are zero. This defeats every simple conflict comparison with any positive, even after adaptive placement, while preserving both closures. At a full cap one needs slack for this change. It fits on both stated rank circuits. A failed probe does not bound the maximum over other negatives.

## Paying for all conjunctions at once

Condition on the sampled columns, before drawing their repairs. For each $A$ look first at the word without repairs or pins. If $`c_A`$ is already true, removing a repair after additions cannot hurt it. If it cannot be made true, it also contributes nothing. Otherwise every missing port of $A$ is one possible repair, with at most one missing port per piece. If $`q\ge1`$ pieces are required, the probability of satisfying the conjunction is $`L^{-q}`$. On this event deleting the chosen repair hurts that conjunction in exactly $q$ one-piece tests. Since $`L\ge2`$ eventually, $`q L^{-q}\le1/L`$.

At the repaired word before pins, sum over pieces the losses of the extra terms from erasing one repair, clipping **each weight** at $h$. The expected sum is at most $`U(h)/L\le h M/8`$. With probability at least $3/4$ the sum is at most $hM/2$. Therefore some simultaneous choice also survives $G$ and leaves at least $M/2$ probes with loss strictly less than $h$. For these probes the **unclipped** loss is at most $h-1$. This remains true after arbitrary pinning. A conjunction lost on removing a repair after pinning had to be true before pinning and to include that same repair port. Keep every discarded probe at its repaired word as a constant.

Each retained probe costs at most **one** more rank unit on removing its repair. Only the group of the repaired vertex can change. The slope-one component has size at least $L$, larger than any group eventually. From the repaired vertex fix a simple slope-one path to the first exit from its group, within the component. A group assignment using the added tuple violates just that vertex's original parity there. Flip the bits on the path through and including the crossing edge at the exit. This corrects the parity at the start and changes two active bits at every intermediate vertex, preserving all other local requirements. The crossing string changes in one fixed coordinate. Thus the original list is nonempty and its repaired list lies in the union of the original list and its translate by that unit vector. The affine hull gains at most one dimension. This works even when a group also meets other repaired pieces. No assumption that the repaired local relations are affine is needed.

Starting before a step, the probe negative loses at most $h$ adjusted rank in total. The positive with $b+h$ further pins loses at least $b+h$. Both pass $G$ and their adjusted ranks differ by at least $b$ in the required direction. This proves (13) by [the actual predecessor construction](comparison.md#making-each-target-the-actual-maximum). At constant $b,h$ it gives a bounded mean jump and $`m=\Theta(P/\ell)`$.

## Consecutive words for the two implementations

Take $`p=\lfloor R/w\rfloor`$ on $G=1$, for $w=4$ or $w=7$, with $o(P)$ conjunctions. This includes the menu terms for $`F=o(\ell)`$ preselected layouts since they number at most $`FP/\ell`$. Use $h=1$. Before starting, for each conjunction that a pin can kill choose one such pin and impose it as a constant. This costs $o(P)$ pins. All conjunctions are then unchanged on the remaining pin sequence. At every retained probe deletion they too are unchanged by the zero-loss property. Impose at most $w-1$ more pins to set $`R\bmod w=1`$. These are physical constants of the final substitution.

Take successive groups of $w$ fresh pins. At **every** reached exterior, removing any retained repair loses at most one rank unit and hence **no word value**. With all repairs kept, the $w$ pins lose exactly one word value and restore the phase. There are $`\Theta(P)`$ such drops available as candidate rows, in one uninterrupted sequence. Group into bins as for (13), or start with the first complete bin along this sequence. For the latter choice note that $`Q\le M/2=o(P)`$ and $`Q=\Theta(P/\ell)`$ here. Fix all earlier pins as constants. Use distinct probes and reserve factors in that bin. Its $Q$ consecutive positive words have jumps exactly one, with true negative maximum the preceding word at each step. Thus $`m=Q-1`$, $`\alpha=1`$, $`W=2^{-j}`$ and **the score is exactly** $`Q2^j=K`$. Arbitrarily many ties of the producer within a rank interval are harmless. A strictly increasing recoding also preserves the comparison and the chosen predecessor rule. The [extra digit example](holes.md) at `a34e88184a4822277a6a484c7008500a7143e3d3` illustrates how large individual jumps can then appear.

### Total hard factors

For this consecutive case, the completed walk also works on possibly different **total** tasks. Use [PRODUCT's direct total installation](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a` for the reserve factors **from the beginning**, keeping all unused exterior ports high outside their regions and probes. Here $`f_i(F)`$ is feasibility of the permission system on the packed sockets. The tuple coefficient and parity-tree constraints use only the reserved region. Unused incidences there are zero. Its coherent positive assignments extend by zero off internal edges. On a failed factor, the enabled local affine relations there alone are inconsistent even with all exterior ports free. A binary sum yielding a contradiction and the offset path correction give a covering column with unrestricted exterior, as in the cited installation. The designated local tops are positive, so the filter proof and crossing-pin reserves apply verbatim with their physical images.

For each selected step give its $w$ matched pin edges shared logical bits $z,a$. At the first end allow zero always and one on $z$. At the second end allow one always and zero on $a$. All other coordinates there remain free. Give its probe repair one bit $u$. The local total task is

```math
 f_i(F)\land u\land(z\lor a).
```

It retains the hard restriction with all three bits high. Every positive completion glues, choosing an allowed common bit at each matched edge. Failure of $u$ leaves a covering probe column. Failure of the OR gives an endpoint conflict, covered by slope one on that edge with mark at the end requiring one, corrected by a path from the physical charge. Failure of $`f_i`$ has the preceding certificate. All negative cases allow arbitrary other words. Use $u=0$ alone for the negative and $z=0$ alone for the positive, with the hard input at top. No extra positive can improve on a unit predecessor. This version uses the cited total installation as an additional input. The identical partial version of (5) needs only the raw pieces.

## Gate check

The unmodified selectors physically read $`\lfloor r/w\rfloor`$ because the active flag at each level compares to the ordered midpoint, with empty leaves padded on the right. The [width-four selector](../l3-prefix/prefix.md) uses the 32-cycle grouping with $`D/P\le9/160000`$ eventually. The [reviewed width-seven selector](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197` uses the 64-cycle grouping with $`D+1\le P/19200`$. The width-seven recursion uses $g=6$. Both cost $`O(P^6)`$. Adding a private unconstrained coordinate with permission $`c_A`$ for each weight unit realizes (10) as in the cited menu calculation. With total weight $`W_0=O(P)`$ the number of bounded-size lists stays linear and computing the conjunctions costs $`O(P^2)`$ gates even separately. The NOT count is

```math
 k=\left\lceil\log_2\left\lceil(D+W_0+1)/w\right\rceil\right\rceil .
```

The earlier menu has $`W_0\le P/2^{20}`$, so the respective upper bounds $`\lceil\ell\rceil-16`$ and $`\lceil\ell\rceil-17`$ persist. For any added mask of actual cost $`g_G`$ allow $`g_G+k+1`$ further physical gates as above, requiring the sum to fit $`P^8`$. In particular this holds for the edge mask and eventually for any $`g_G=o(P^8)`$. Statements with a merely analytic $G$ in (11) leave the actual separator unchanged. No universal claim that all producers satisfy (11) is made.
