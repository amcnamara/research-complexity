# One full decision against every direct installation

**Candidate negative answer for adaptive placement in the direct construction.** For fixed $0\lt\epsilon\le1/6$ there is a single full decision on the unchanged host with exactly

```math
 g=\lfloor\ell/128\rfloor,\qquad
 k=\lceil\log_2(1+\lfloor P/g\rfloor)\rceil=\ell-L+O(1)
```

NOTs and $o(P^8)$ gates. On **every** direct installation described below having at least $P^{2/3+\epsilon}$ fresh tasks, a matching of $\Omega_\epsilon(k)$ pairs of physical NOTs is missing from the common witness graph. More precisely, a rectangle of that many rows and columns is missing. For each row there is an order on which **no** choice of minimizing ties gives even one witness to any column in the rectangle. One may pool the points from all ties in the order. The DAG forces the gate order. Each of the six inserted NOTs has both constant replacements fail on the original residual in this implementation.

This rules out recovering the common witness claim by selecting the direct pieces, their scale, roots, exterior padding, order of hosts within the fixed family or any sufficiently large subinstallation after inspecting the circuit. Even a subinstallation of order $P^{2/3+\epsilon}$ is covered, a polynomial loss from $P/\ell$. The statement uses the direct permission format. The end of this note specifies the distinction from general positive wire substitutions.

## What can be chosen after the circuit

Use [the comparison and hard premises](middle.md#experiment) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The [fixed host](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) has a skeleton of $n\le P/16$ owners. Each owner has a socket cycle and one reserved socket. Each skeleton edge has its designated sockets and split link trees. All physical incidences used below are determined by the labelled host. Use the [direct map](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a` and the [common stem](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428` for residual trials.

Allow arbitrary disjoint connected sets of at least $\ell$ owners each, with a retained connected link graph on each set and no links retained between sets. Use all cycles. The proof only needs the following properties of the assignments, so a change in the stem or connection outside the sets is immaterial.

1. Each set is a fresh permission task. Every fresh successful input exposes at least one tuple at each socket. A successful setting exposing exactly one tuple everywhere in the task is available. At top at least one socket offers two. In the direct map a coherent address row gives the single choices, every feasible assignment has odd coefficient sum at every socket, and top permits all tuples.
2. Exposing a tuple means enabling its nonzero coefficient port, with both cycle incidences one. On a retained link its incidence is also one at every exposed tuple. At an omitted link there is no such exposed incidence. The unit-tree incidence among exposed tuples occurs precisely at one chosen reserved socket per task. This is the direct map with arbitrary choice of the unit socket. Other ports at these tuple vertices follow the fixed direct convention, including the zero star and the pins on unused tuple vertices.
3. The only varying ports in the direct assignment are one raw permission per tuple. Exterior values, including arbitrary allowed constant padding, are independent of the fresh trials. Entire additional tasks may be held at **any** successes. Choose any subcollection to remain fresh. Keep the requirement of the original residual and the individual task price for the hard-interval interpretation.

Thus the circuit does not know even the owner sets. It works for the original total permission tasks or just their coherent rows and top. The standard order $\lceil H\ell\rceil$ is included. Here and below all labels are the actual NOT **inputs**. The [witness rule](../l3-common-contacts/orders.md#setting-and-quantifiers) counts a drop with a sole earlier gain, testing every comparable pair on the increasing chain. All quantifiers over choices of successes refer to the fresh minimum rule.

## A marker that has to change

The following fixed **positive** measurements use the raw host ports. At each socket, test for each tuple vertex whether any enabled port has the two cycle incidences on. Detect an ambiguous socket by two such distinct vertices. Test a link end by existence of such a port also having the link incidence on. Use the link when both its ends pass. Compute owner reachability, including length zero, by the usual Boolean transitive closure.

An owner is marked if its reserved socket has an enabled port with both cycle incidences and the unit incidence one, and it can reach an owner with an ambiguous socket. Write $M_i$ for this bit. Also give every owner the bit $A_i$ indicating that some marked owner is reachable. On the entire all-success experiment, each fresh task is exactly one connected component of the detected graph. Indeed every internal retained link passes at both ends and any outgoing link fails at the inner end. Arbitrary outside padding cannot change this. So only the chosen root can be marked, it is marked precisely when the component has an ambiguous socket, and all owners of the component receive its bit. Everything in other components is unaffected by changing this task between successes.

Let $x$ be the raw weight, $N=P+2n$ and

```math
 R=x+\sum_i M_i+\sum_i A_i,\qquad w=96g,\qquad
 a=\lfloor R/w\rfloor.
```

We have $0\le R\le N$ and $1+\lfloor N/w\rfloor\le2^{k-6}$ for large orders by $N\le9P/8$ and $P/g\lt 2^k$. A single-choice success on a task of size $T$ has minimum raw weight on it. Every success with a multiple choice costs at least $T+1$ **additional** units in $R$ through the marker and reachability. Since $T\ge\ell\gt w$, it increases $a$ by at least one. All single-choice successes give identical $R$ and marker vector with the exterior held fixed. We next make the actual word prefer them strictly even though it contains additional digits.

## The word

Let $s=\lfloor\epsilon\ell/4\rfloor$, $U_0=2^s$, $W=wU_0$ and

```math
 I=\{\lceil 2\ell/5\rceil,\ldots,\lfloor9\ell/20\rfloor\}.
```

On $k-6$ digits write $a$ in binary. Its prefix $u=\lfloor R/W\rfloor$ has $k-6-s$ digits, including all of $I$. Put the candidates of $I$ cyclically into three classes of sizes differing by at most one. Compute the three counts of [the permutation lemma](steer.md#fixed-measurements) from the **whole owner list** of markers in fixed label order, with the width $W$ here. We have $`|I|W=o(P^{\epsilon/2})`$. The three classes each receive two extra digits between the prefix and the last $s$ digits of $a$.

For a triple of count guesses, the desired two-digit output for a class is $01$ unless an index $i$ in that class is active under the centre rule. In that case it is $00$ when $u_i=0$ and $11$ when $u_i=1$. Use the bitwise OR of these desired outputs over all triples $f$ with coordinates in $[0,D]$ passing the six tests

```math
 R+F_j\ge uW+f_j,\qquad R-F_j\ge uW-f_j,\qquad 1\le j\le3.              \qquad (1)
```

The true triple passes, and every passing guess differs in each coordinate by less than $W$. The actual word consists of the prefix, the six OR answers, then the suffix of $a$.

All six tests use positive circuits at a guessed prefix. For a group of markers with count $r$, let $b_j(r)$ be its indicated residue bit. In $R\pm F_j$ replace that group's contribution $r$ to the marker count by $r\pm b_j(r)$. Both maps are nondecreasing nonnegative integer functions since the bit changes by at most one per unit increase and vanishes at zero. Give their unary values by thresholds on $r$, then add all the groups, raw ports and owner reach bits. In particular no residue bit or subtraction is offered as a free input.

At fixed prefix and fixed markers, increasing $R$ can only turn on more terms of (1), so all six bits increase weakly. Changing a fresh task between successes from single to multiple increases $R$ and changes **one** marker from zero to one, with all other marker bits fixed. Every $R\pm F_j$ also increases weakly. Thus if the prefix stays fixed, the extra bits cannot decrease and $a$ increases strictly. Otherwise the prefix already increases. This proves that every fresh minimizer is single-choice, including all adaptive ties. Every step switches exactly its own designated marker off. The actual word on every step of any fixed permutation is independent of the choices of single tuples.

## One physical implementation

Build a full binary search tree. At each prefix or suffix depth use positive upper-half thresholds on $R$ at the appropriate multiples of $w$, ignoring any inserted digits in that threshold. At one of the six inserted depths use its OR from (1) for the prefix at the parent. At each depth OR the products of the parent flags with their tests, use that sum as input of a single NOT and conjoin the two signs with each parent to make the child flags. Induction gives exactly the specified actual word and a single live leaf. Keep all parent gates. The output of each NOT has a positive path via flags to the next input, forcing the topological order. The gates are shared by every potential placement.

Take the raw port columns and singleton target of [the reviewed transfer](../l3-review-middle/review.md), adding private independent unit columns in fresh coordinates with target zero there. Use $2n$ of these columns with masks $M_i,A_i$, six more with masks the actual six inserted inputs, then $N+6$ columns with a prefix enabled. The prefix length is

```math
           N-wa+\sum_{j=1}^6\overline H_j,
```

where $H_j$ are those inserted inputs and the bars are their actual physical NOT outputs. Use ORs of the leaf flags with thresholds on the six outputs to produce these permissions. With no live leaf this prefix is empty. The total mask weight is exactly $N+6+(R\bmod w)$.

Use the [positive interval theorem](../l3-review-images/review.md) checked at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` for `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f`, on this one matrix of $2N+12$ columns and $O(P)$ rows. Complete its output by zero below the specified interval and one above, using positive count thresholds. On the actual masks the desired answer is unchanged by the independent coordinates. A coherent row sums to the marked column by cancellation and odd total charge. A covering table gives a functional killing every enabled raw column with value one on the mark. Extend it by zero on the private block. This proves both full closures, with raw bypasses and without supplied signs.

The socket tests have linear cost at fixed alphabet. Reachability costs $O(P^3)$. All thresholds in (1) are shared from quadratic positive count tables, and there are $O(2^k(D+1)^3)=O(P^2)$ possible prefix and triple combinations. Leaf decoding and identity masks fit $O(P^2)$ gates. Constants, wires, fan-out and depth are free, with every physical gate counted once. In total,

```math
                 P^4 2^{2w+O(\sqrt\ell)}+O(P^3)=o(P^8).
```

At any fixed $\alpha\gt4$ take $g=\lfloor\gamma\ell\rfloor$ for fixed $0\lt\gamma\le1/128$ and $192\gamma\lt\alpha-4$. The same example has cost $o(P^{\min(8,\alpha)})$ with $k=\ell-L+O_\alpha(1)$. The three lower inputs enter only in supplying the hard trials, choosing the hard constant for the larger comparison if needed.

## Orders eliminating a rectangle

Now let the analyst choose the installation with $m\ge P^{2/3+\epsilon}$ fresh tasks. The score drops from top to minima have a fixed sum at most $N$. Flag moves whose decrease in $R$ exceeds $P^{1/3}$ as large. There are $O(P^{2/3})$ such moves. Apply [steering](steer.md#after-seeing-the-installation) to the prescribed switches. Eliminate the classes containing the at most two recorded endpoint indices. Fix any remaining class. For each $i$ in it use the permutation targeting $i$.

Throughout the middle part the inserted pair of this class is exactly $(u_i,u_i)$, by (1) and the uniform error conclusion. At each end it is either that value or $01$, or their bitwise OR. In particular if $u_i=0$ the code is $00$ or $01$, and if $u_i=1$ it is $01$ or $11$.

Each end part changes $a$ by at most $1+42S P^{1/3}/w$. This is $o(2^{k-6-\max I})$, since $S=\lceil P^{\epsilon/2}\rceil$. The two resulting end ranges are contained in intervals of this length anchored at the two **fixed** endpoints, independently of the chosen target and ties. In each interval there is at most one carry in the first $\max I$ digits, hence at most one position there can gain in the increasing reading. Exclude those at most two additional candidate indices. Also the full change in $a$ is at least $m$ since each step changes it by at least one. A point from each end therefore differs in the prefix **before** $\min I$, whose block length $2^{k-6-\min I+1}=O(P^{3/5}/\ell)$ is much smaller than the intervening range.

Fix a remaining $i$. If two points witness a gain at $i$ as the only gain before a suffix digit, they cannot be in the same end part or in opposite ends. At least one must be in the middle. On a gain $0\to1$, the earlier code has integer value at most one and the later at least one. When the earlier point is in the middle its code is zero, and when the later is in the middle its code is two. Hence at least one **extra** digit also gains before the suffix. This contradiction excludes every pair from this $i$ to the suffix on the designated order, including nonadjacent comparisons. Since ties leave the word sequence unchanged, pooling them cannot help.

There are at least $`\lfloor |I|/3\rfloor-2`$ such indices and $s$ suffix positions. The resulting missing rectangle in the intersection has a matching of size $\Omega_\epsilon(\ell)$. Deleting its vertex cover costs that many gates. All direct paths through positive gates in this tree can still be present. This conclusion concerns witnessed activation on each traversal.

## Both clamps really fail

The following test concerns this precise implementation and its off-interval completion. Choose one standard residual product of linear total owner mass and $m=\Theta(P/\ell)$ fresh tasks using the common stem. Leave a linear number of independent padding ports at exterior core vertices available to vary as constants between test inputs, keeping their zero stars. This freedom follows from the [padding calculation](../../reports/2026-12-29-003129-core.md#translate-the-whole-cube-and-count) with small fixed stem and installation constants. It affects $x$ but none of the owner tests. Every trial still lies in the original residual.

For any one class choose an index in it and use steering up to the first state with all three sums at the chosen centres. The middle activation is available for **any** target. The recorded endpoint classes were excluded only for the all-comparisons argument. This point has only successes. For a negative test set a remaining nonreserve task to failure by turning off its permissions. Such a task exists since the $S$ reserve groups use at most $S\lceil P^{2/3}\rceil=o(m)$ markers. The selected component may break up, but it cannot acquire any new links to other sets. Its sole unit site is now off, so at most one marker changes. Each count changes by at most one, leaving the same active index at every permitted triple.

On the positive test choose padding to have $R\bmod w=0$ and $u_i=0$. On the negative choose $R\bmod w=w-1$ and $u_i=1$. These choices exist because the available linear intervals contain full periods of both conditions. The digit period in $R$ is $w2^{k-6-i+1}=o(P)$ and the half-period is a multiple of $w$. Thus either inserted input in the class is zero on the first word and one on the second.

* Clamping its NOT output to zero on the first kills all live flags. The remaining weight is at most $N+5$ because one of the six inputs was zero. The positive completion rejects.
* Clamping its NOT output to one on the second activates two branches. For this prefix the subsequent tests are identical in the two branches, since they ignore earlier inserted digits. Their live leaves specify the same $a$, with all other NOT inputs unchanged. The enabled prefix grows by one, to give total weight $N+6+w$. The completion accepts.

Thus neither constant can replace that output on the full decision as implemented. This does not assert a minimum under arbitrary resynthesis.

## Scope and verification

The first failed premise of thinning is that many remaining tasks remove the analyst's sensitivity to the positions of the switched controls. The residues can be steered even after all the other markers are set adversarially. The location of a component, its chosen root, the stem and the constant padding can all depend on the circuit. The mechanism above uses the specific broadcast and one-switch properties of the direct map. A [general wire product](../l3-product/product.md#result-for-a-single-product) need not visibly mark exactly one root per logical task. Regrouping several pieces as one task is already a change of this premise. The argument does not silently assume such a reduction for all wire products.

[Diffuse.lean](Diffuse.lean) checks component detection and broadcast given connectivity, group monotonicity, comparison error, room for six digits, the extra gain in integer form and padding arithmetic. [diffuse.py](diffuse.py) checks 16,384 component tests, 5,832 threshold boxes, 768 positive transitions, 3,080 gain cases, 109,440 mask counts and 4,995 size checks, including both clamp errors. The [steering checks](steer.md#checks) are separate. The uniform host application, circuit, asymptotics and quantifier implications are hand arguments.
