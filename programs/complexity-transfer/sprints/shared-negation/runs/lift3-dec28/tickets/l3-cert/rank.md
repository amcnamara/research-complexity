# A hard positive step must lose logarithmic rank

CERT · circuit · candidate obstruction to prefix fixing

Use the [ordered split experiment](../../../../SPRINT.md) and [positive sequence](../../../../CONTROL.md), both at `c060812c806717c8acbca153a2de1d39121b3dfc`. The following circuit defeats **every choice of the positive wire product**, including choices made after inspecting all the gates. It is the reviewed circuit saving sixteen NOTs. It uses its transcript to make the decision. There is no extra output.

Write $`P=16v`$, $`\ell=\log_2 P`$, $`h=\lfloor6\ell\rfloor`$ and $`b=\lfloor(h+1)/4\rfloor`$. At every sufficiently large order the circuit has size $`s=O(P^6)\le P^8`$ and $`k\le\lceil\ell\rceil-16`$ NOT gates. For every eligible product of $m$ factors hard at $`P^8`$ and every order and tie choice in the minimizing positive sequence, its actual NOT-input words as integers satisfy

```math
 a_{i-1}-a_i\ge b\quad(1\le i\le m).
 \qquad (1)
```

Consequently, at every $`0\le j\le k`$,

```math
\begin{aligned}
 \text{one common positive prefix of length }j
 &\ \Longrightarrow\ m\le \left\lfloor\frac{2^{k-j}-1}{b}\right\rfloor ,\\[0pt]
 \text{nonnegative prefix weights through depth }j
 &\ \Longrightarrow\ \frac{\alpha(m+1)}{W}
 \le 2^j+\frac{2^k-2^j}{b}
 =O(2^j+P/\ell).
\end{aligned}
\qquad (2)
```

Thus fixing one prefix cannot give an unbounded gain over $`P/\ell`$ in the count $`(m+1)2^j`$ for any $`m\ge1`$. Even the weighted test cannot do so through $`j\le k-\log_2\ell+O(1)`$, which includes every fixed multiple of $`\log_2\ell`$. The obstruction for **this** correct implementation does not exclude a proof specific to circuits saving a growing number of NOTs or one that first changes the implementation. There is no new bound on the optimum here.

## Which products and which circuit

Fix the labelled four-regular graph, split link trees, ordering of requests, matching, constants and first-core-vertex singleton charge before all circuits. A positive port word contains the chosen tuple at every vertex of some common binary edge assignment. A negative word is contained in a column from one pair of table bits per edge, enabling tuples when the addressed bits sum modulo two to the local charge. Require deterministic exact answers on these full closures. Other answers are free. Physical binary AND, OR and unary NOT gates are paid once, including input complements and shared producers. Inputs, constants, wires, fan-out and depth are free.

Use one map by constants and uncomplemented wires to the $P$ ports. Repetitions are allowed. In each factor choose positives containing its all-ones input, and negatives, with **no** monotone binary separator of size at most $`P^8`$. Require every all-positive completion to map to a positive and every required negative completion to a negative. In fact we need only the single-negative cases with all other factors positive. A projection realizing the full conjunction as in the brief meets this condition. Factors, number, sizes, exteriors fixed to positives, and map can all depend on the circuit. The hypothesis is hardness after any restrictions **inside** each retained factor. No assumption on the shape, origin or number of its positive words enters the proof. Even the three lower-bound premises are unnecessary for the obstruction. They remain premises for producing actual hard factors by Lift2's method.

Use [the 32-cycle grouping](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#count-whole-runs-of-core-cycles) on this very host. The groups have bounded size and $`D\le0.0009v`$ total crossing incidences eventually. At group $t$ list all strings of crossing bits having an internal extension using only enabled tuples, and take the binary affine hull $`A_t(x)`$ of this list. Empty lists have empty hull. Let $`R(x)=\sum_t\dim A_t(x)`$ with empty contribution zero. The set $`F(x)`$ of assignments of **one bit per crossing edge** belonging locally to every hull is affine or empty. All these sets increase by inclusion when ports are added. A positive supplies an assignment. On a negative the sum of Bob's vertex equations in each group holds on the list and thus on its hull because each two-entry table is affine in the address. Internal edges cancel first, crossing edges then cancel between groups, contradicting odd total charge for any common assignment. Thus $`F(x)`$ is empty on every negative.

Use the [paid width-four circuit](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) for nonemptiness, with
$`k=\lceil\log_2\lceil(D+1)/4\rceil\rceil`$. Put consecutive bins of four ranks at leaves starting at index zero and pad on the right. The shared monotone thresholds of $R$ and the live parent flags give a single right-child bit at each depth, by OR of the respective conjunctions. Negate it once and route both signs. One parent is live, so the entire actual NOT-input integer is exactly $`\lfloor R/4\rfloor`$. The flag dependencies order the NOTs. The original chosen start serves all recursive calls. As in the cited review, local lists cost linear total size, unary rank thresholds and endpoint selection cost $`O(P^2)`$ per call. A positive-width call uses $`O(P^3)`$ gates and $`O(P)`$ shared smaller calls for hyperplane restrictions, a width-zero call uses $`O(P^2)`$. There are no further NOTs. This gives the stated $`O(P^6)`$ including the linear selector overhead beyond thresholds, with no change of degree for (1).

## A monotone cover below one positive

Fix **any** positive top word $z$. For each positive $`x\le z`$ put $`d=R(z)-R(x)`$. All local hulls are nonempty. In the product of the larger hulls, membership in the smaller ones adds just $d$ affine equations, by extending a basis in each local direction space. Restriction to common edge assignments can create dependencies, yet cannot increase the number of equations. Since $`F(x)`$ is nonempty,

```math
 \frac{|F(x)|}{|F(z)|}\ge 2^{-d}.
 \qquad (3)
```

Equivalently, take a common witness in $`F(x)`$ as origin and map the top direction space to the product of local quotient spaces. Its kernel is the smaller direction space. This accounts for all overlaps, even a single change affecting both endpoints of a crossing edge.

There is a constant $C$ such that for every integer $`h\ge0`$ all positives below this top with $`d\le h`$ are accepted by **one** monotone circuit of size at most

```math
 C P\, 2^h (1+h\log_2(CP))
 \qquad (4)
```

rejecting all host negatives, including negatives outside the top. Indeed, at most $h$ groups can change hull, as a strict inclusion of nonempty affine spaces costs at least one dimension. The number of possible new local hulls per group is bounded by a fixed constant. Hence there are at most $`(C_0P)^h`$ distinct smaller systems for fixed $z$, by listing changed groups and new hulls with padding. At $`h=0`$ there is just one. Draw $`\lceil2^h(1+h\ln(C_0P))\rceil`$ independent uniform members of $`F(z)`$. By (3) the chance of missing any system is at most $`(C_0P)^h\exp(-1-h\ln(C_0P))\lt1`$. Fix a successful list. These are wiring choices, with no randomness or advice query at execution.

For each group and local boundary string compute membership in its hull by OR over subsets of listed strings whose affine hull contains this string, ANDing the required list bits. These positive finite tables, including the internal extensions, cost $`O(P)`$ in total and are shared. For each sampled assignment AND its local membership bits, then OR over the samples. Each assignment costs at most $`O(P)`$ more. This proves (4). For $`h=\lfloor6\ell\rfloor`$ the price is $`O(P^7\ell^2)=o(P^8)`$. The circuit is a hypothetical monotone separator used to contradict hardness, so it is never added to the rank implementation.

## Why the actual sequence has gaps

Fix any exterior of positive factors, starting the current factor at ones. The image $z$ is a positive top for this step. If all its positive alternatives lost at most $h$ rank, (4) composed with the same wires and positive exterior constants would separate this factor within budget, rejecting all its required negatives. Hence some positive loses at least $`h+1`$ rank. Its bin index drops by at least $b$. Every minimizing transcript is at least this far below the previous one, proving (1). The argument repeats at the **actual** new exterior. There is no assumption that successive hypothetical covers share their choices. A single cheap cover at one failed step already contradicts the premise.

A prefix of length $r$ spans $`2^{k-r}`$ consecutive integers. It contains at most $`1+\lfloor(2^{k-r}-1)/b\rfloor`$ selected words. This proves the first line of (2). For the second let $`w_u\ge0`$ be the prefix weights, $`W=\sum_u w_u2^{-|u|}\gt0`$, and $`\alpha`$ a lower bound on the selected mean score. Multiply the occupancy bound by each weight and sum. After dividing by $W$ the upper bound is a weighted average of numbers at most $`2^r+(2^k-2^r)/b`$, increasing in $r$. This also covers any nonnegative score determined by the first $j$ bits, by putting its values at depth $j$. For the common-prefix test and $`m\ge1`$, $`(m+1)2^j\le2m2^j\le2(2^k-2^j)/b`$. Arbitrary deeper scores need not satisfy a small bound. Complete words can isolate individual samples.

**Actual size versus cap.** More generally if factors are hard at $`P^a`$ for any fixed $`a\gt1`$, use $`h=\lfloor(a-1)\ell/2\rfloor`$ in (4). This changes the hardness test only. For hardness at the actual size $s$ of the displayed implementation one may take $`h=\lfloor\ell/2\rfloor`$. Indeed connectedness and the bounded groups give linearly many crossing edges. The implementation uses the ordinary full unary prefix threshold table on $D$ dimension bits, with $`\Theta(D^2)=\Theta(P^2)`$ binary gates, so (4) is $`o(s)`$. These variants have the same asymptotic obstruction. No assertion about a linear-size implementation follows.

**Comparison.** The rank implementation is prior Lift2 work. [Lift2's single-product test](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/counter.md) limited a comparison on a decoded two-address source via weights. Here the rank loss follows from monotone hardness alone below a top, with a correct continuation at the same cap. [Bishnoi et al., §3](https://doi.org/10.1112/jlms.12938) use random points to block binary affine subspaces. The sampling method is standard. We use the small number of possible hull changes to pay for a common monotone circuit, then force gaps on the minimizing sequence. This is a hand proof pending review. Priority is open.

**Finite control.** Run `python3 -B affine.py` in this directory. On a triangle of three boundary groups with binary plane lists, [the check](affine.py) exhausts all 4,096 inputs, including 1,543 words under odd-charge common tables. It tests (3) on 12,297 nested live hull pairs, with strict inequality on 8,934. It builds 2,657 small covers by greedily hitting the average fraction and checks 751,284 prefix spacings, including bin widths other than four. This overlapping triangle tests the local argument only. It need not have any hard factor and does not simulate the large ordered host.
