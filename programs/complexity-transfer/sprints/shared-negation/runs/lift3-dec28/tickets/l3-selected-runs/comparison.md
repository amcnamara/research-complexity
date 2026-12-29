# From two evaluations to one product

**PREFIX · circuit · candidate.** Compare one negative edit with $d$ positive pins in a random exterior. Under the three Lift2 premises, a win probability $`\delta`$ gives one eligible product with effective count at least $`\delta\lfloor N/d\rfloor`$, where $`N=\Theta(P)`$ pins are available. This uses the **largest positive below the negative maximum**, with chosen ties. Both the product and the score may depend on the circuit. We give a stronger test for sparse wins below.

The condition uses only two actual NOT-input words per trial. It does not ask for a chain, any scores, equality on all positives, or an analysis of the output on the gap. It is a sufficient condition. Already the strict drops along a coupled chain will imply a capacity bound. The extra conclusion is realizing the score by the stipulated rule on **one** product.

## Fixed model and resources

Use [SPRINT](../../../../SPRINT.md) and [CONTROL](../../../../CONTROL.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the ordered Lift2 split host, constants, labelled link trees, requests and matching before the circuit. Keep the singleton charge at the first core vertex. On $P=16v$ tuple ports require deterministic acceptance above coherent binary edge-address rows and rejection below words allowed by common two-entry tables at the prescribed local parities. Other answers are free. Count physical binary AND, OR and unary NOT once, including input complements and shared producers. Inputs, wires, depth, constants and fan-out are free. For any nonuniform separator of size $`s\le P^8`$ fix one topological order of its $k$ NOTs. Set $`K=2^k`$, $`\ell=\log_2 P`$. The integer $p$ formed by the actual NOT inputs, high bit first, is nondecreasing in the host word. At the first disagreement all earlier NOT outputs match and the producer is monotone after they are fixed.

Here and below the supply of hard pieces uses the [induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at the same pin. Use the [direct installation and constants](../l3-prefix/switch.md#direct-installation) at `86776e03576e6c0ac760925189493f018671a5f0`. In particular, for $`M=\lfloor c P/\ell\rfloor`$, with $c$ a sufficiently small fixed constant, reserve $2M$ disjoint connected regions of $`\Theta(\ell)`$ vertices using owner scale $`\lceil C\ell\rceil`$ with $`\lambda\lceil C\ell\rceil\gt768\lceil\log_2(4P^{12}+2)\rceil`$ in that calculation. The exponent twelve is hardness slack on the auxiliary tasks. The separator cap remains eight.

* Reserve $M$ regions for hard factors. All their ports start high. A local positive contains a coherent row supported on internal edges. Use as negatives the full columns on the region with internal binary slopes $`s_e`$ and equation $`\sum_{e\ni u}s_e x_e=[u=o]`$ at each vertex $u$, with mark $o$ in the region. Slopes vanish on other edges. Even one designated anchor for the mark suffices for monotone hardness above $`P^{12}`$ by the cited installation. A column covers the full exterior by extending the slopes by zero and using as offsets the indicators of a path from the physical charge to the mark. This corrects the local right sides and leaves all other tuples enabled. The physical charge stays fixed.
* In each of the other $M$ regions take one such negative $`y_i`$ and a **repair** $`u_i`$, obtained by adding a single missing tuple so there is a coherent row supported on internal edges. The all-zero tuple at the mark always works. These regions are probes. For this test they can be any such fixed pairs. More flexible choices will be useful against masks.
* Elsewhere start with all ports high. Choose $`N=\Theta(P)`$ distinct unused vertices with an incident edge outside the regions and at each allow the option of **pinning** its address on that edge to zero. This disables the eight tuples having a one there. All pins can coexist with the rows above by using zero on every other edge. The bounded degree and sufficiently small $c$ suffice. One may fix some further compatible pins as constants.

Write $X(A)$ for the positive physical word with all repairs, all hard factors at top and pin set $A$. Write $`Y_i(A)`$ for the same word with repair $i$ removed. The latter is negative by the path argument, even with arbitrary choices elsewhere. No added probe answers are required of the circuit.

## A local comparison

Fix $`1\le d\le N`$, $`n=\lfloor N/d\rfloor`$. Choose a uniform integer $r$ from $1$ through $n$, a uniform set $A$ of $`(r-1)d`$ pins and a uniform set $B$ of $d$ further pins. Independently sample a uniform probe $i$. Test

```math
 p(Y_i(A))\gt p(X(A\cup B)). \qquad (2)
```

Let $`\delta`$ be its probability. One can use any fixed order of the pins instead, with $A$ the first $`(r-1)d`$ and $B$ the next $d$, or any mixture of orders. The test can be checked by enumeration, including just $nM$ cells for a specified order. The randomness is for existence only. At a tie the test **fails**.

Choose $`0\le j\le k`$ with $`Q=2^{k-j}\le M`$. For $`0\lt\delta`$ there is a single product with $m$ active blocks, a prefix of length $j$ of uniform word mass $`W=2^{-j}`$ and a selected sequence all in this prefix, so $`\alpha=1`$ and

```math
 K\ \ge\ \frac{\alpha(m+1)}{W}
      =(m+1)2^j\ \ge\ \delta n . \qquad (3)
```

If the right side is at most $`2^j`$ this may use just the start. Otherwise the mean jump is at most $`(Q-1)/m`$. For $`\delta n\ge 2^{j+1}`$ this is at most $`2K/(\delta n)`$. The fraction of steps with jump at least $`h\gt0`$ is then at most $`2K/(h\delta n)`$. A pointwise bound has a [separate obstruction](holes.md).

### Coupling and distinct probes

Use a random permutation of the pins to couple all rows $r$ of (2). Its successive prefix sets $`A_r`$ of size $rd$ have the required two-set marginals. Thus some permutation realizes at least $`\delta n M`$ winning cells. Fix it. Put $`x_r=p(X(A_r))`$ including $r=0$. Each row with a win satisfies

```math
 x_{r-1}\ge p(Y_i(A_{r-1}))\gt x_r . \qquad (4)
```

The $`x_r`$ are nonincreasing, so winning rows have distinct targets. Group the winning rows by the first $j$ bits of the **target**. There are at most $Q$ such rows in any bin. Number probes starting at zero. For a uniform shift $`a\in\{0,\ldots,M-1\}`$ assign each row to $`(a+(x_r\bmod Q))\bmod M`$. This is injective within a bin since the residues there are distinct and $`Q\le M`$. Each row sees a uniform probe. The expected number of wins retained is the number of winning cells in the bin divided by $M$. Keep a maximum matching of rows to winning probes there. Summing these matching sizes over all bins gives at least $`\delta n`$. Only one bin, with largest matching size $L$, will be used. In particular $`L2^j\ge\delta n`$.

**Sparse version.** In any given order let $T$ count the rows with at least $Q$ winning probes. Even if their fraction among all probes tends to zero, all such rows in each bin can be matched greedily, as fewer than $Q$ probes have been used before each choice. Thus $`L2^j\ge T`$. More generally when $`a\le Q`$ and $`a\ge1`$, counting rows with at least $a$ neighbours gives at least the fraction $a/Q$ of that count after summing matchings. This follows by matching at least the smaller of $a$ and the bin count. One can use the exact maximum matching sizes without any density assumption.

### Making each target the actual maximum

List the $L$ matched rows in order. Pre-pin through the first target as constants. Leave the ports for pins after the last target high. From one retained row $r$ to the next $t$ use one fresh block. Its probe is the one matched to $t$. Give the block a fresh hard factor, a wire $u$ enabling the probe's one repair port, and a wire $z$ enabling all tuples to be deleted by the pins in $`A_t\setminus A_r`$. Other probe ports are constants. All skipped pins are thus bundled into this step. Unused hard regions and repairs stay at their initial words. These choices define the entire substitution before starting the walk.

Use the following designated promise on the hard variables $F$ and the two wires. Write $`R_F,D_F`$ for the hard promises, and $`\mathbf1`$ for the hard top.

```math
\begin{aligned}
 R&=\{(\mathbf1,1,1)\}\ \cup\ \{(f,1,0):f\in R_F\},\\[0pt]
 D&=\{(\mathbf1,0,1)\}\ \cup\ \{(f,1,0):f\in D_F\}.
\end{aligned} \qquad (5)
```

These are partial block promises inside the unchanged **full** host closures. Restricting $u=1,z=0$ leaves the hard task. All positive completions glue by internal rows and zero outside. Each negative completion has either the failed probe or a hard negative, covering arbitrary other words by the offset construction. If identical partial tasks are required, use the [slot argument](../l3-prefix/switch.md#if-the-partial-tasks-must-be-identical) at the same revision. Each copy has the product of block positives and the product of block negatives, reading only its own slot. The images of each designated sign stay the same. The input count per slot is at most $P$. A monotone separator of size $`P^8`$ for the common promise would distinguish a hybrid slot by $`1/m`$ on the hard laws there. The cited finite voting bound gives laws with gap below $`1/(2m)`$ since the boosted price $`O(P^{11})`$ fits below $`P^{12}`$.

At the reached exterior the top value is $`x_r`$. The probe negative gives value $`p(Y_i(A_r))\ge p(Y_i(A_{t-1}))\gt x_t`$ by (4). Thus the true negative maximum $b$ satisfies $`x_t\lt b\le x_r`$. All non-top positives in (5) are bounded coordinatewise by $`(\mathbf1,1,0)`$, whose value is exactly $`x_t`$. The top cannot qualify. Consequently

```math
 \max\{p(\text{positive}):p(\text{positive})\lt b\}=x_t . \qquad (6)
```

Save the indicated hard top at $u=1,z=0$ to break ties. This gives precisely the required exterior for the next step, including every skipped pin. Induction gives $L=m+1$ distinct actual words. Taking the bin indicator proves (3). Unlisted logical assignments in (5) need no block sign. If one additionally requires a **total** task per block, intermediate positives might fill a gap. When $`x_r=x_t+1`$ no such issue arises and one may use a total hard installation in place of (5).

## Scale and first missing input

Under the three premises the ordinary guard on $M$ hard pieces already gives $`K\ge M+1`$. Take $`j=\lceil\log_2\ell\rceil`$. In any hypothetical $`K=o(P)`$ family this gives $`Q=o(M)`$ eventually. For a comparison covering also $`K\le 2P`$, take $`j=\lceil\log_2(2P/M)\rceil=\log_2\ell+O(1)`$ instead. In either case $`j\le k`$ eventually.

* If $`\delta/d=\Omega(\ell^{-\beta})`$ for fixed $`0\le\beta\lt1`$, then $`m+1=\Omega(P/\ell^{1+\beta})`$ and the score gives $`k\ge\ell-\beta\log_2\ell-O(1)`$. Any $`\delta\ell/d\to\infty`$ gives an unbounded factor over the old effective count. The same conclusions hold with $T/P$ in place of $`\delta/d`$.
* Conversely, on any $`K=o(P)`$ family the test necessarily has $`\delta\le K/n`$ for **every** such choice, and $`T\le K`$. At constant $d$, even the fraction of rows with $Q$ winning probes tends to zero. Any positive constant lower bound would rule out that family. The condition does not follow here from low NOT or from ordinary block hardness.
* The guard supplies a reversed pair on a hard slice. It gives no density of reversals between a **one-tuple deletion** and the specified $d$ **other** pins. This is the first failed implication in applying the test universally. In particular a long sequence of ties costs nothing in this count. A sparse or vanishing test on one layout does not preclude another layout.

The calculation concerns the original selected positives, without charging any extra gates to the separator. It does not change the unconditional lower bound.
