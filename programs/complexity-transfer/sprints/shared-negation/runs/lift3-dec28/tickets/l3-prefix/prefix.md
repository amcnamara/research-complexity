# What short prefixes can prove on the minimizing sequence

**Candidate obstruction for the circuit obligation.** On the [ordered split family](../../../../SPRINT.md), one of the checked sixteen-saving separators defeats a universal improvement by [the weighted test](../../../../CONTROL.md). This holds for **all** eligible wire products, even chosen after the circuit, every order of fresh blocks and all ties among the minimizing positives. The NOTs select rank intervals used in the answer. There is no extra transcript attached to the separator.

Write $`\ell=\log_2 P`$. At every sufficiently large order there is a single exact separator with $`s=O(P^6)\le P^8`$ physical gates and $`k\le\lceil\ell\rceil-16`$ NOTs for which, simultaneously at all $`0\le j\le k`$,

```math
 \frac{\alpha(m+1)}{W}
 \ \le\ 2^j\left(1+\left\lfloor\frac{2^{k-j}-1}{h}\right\rfloor\right)
 \ \le\ 2^j+\frac{2^k-2^j}{h},\qquad
 h=\left\lfloor\frac{\lfloor\ell/2\rfloor+1}{4}\right\rfloor .
 \qquad (1)
```

Here $W\gt0$ is the uniform word mean of **any** nonnegative score depending only on the first $j$ actual NOT inputs, and $\alpha$ is any lower bound on its average on the $m+1$ selected positives. Thus even $`2^j=O(P/\ell)`$ permits only $`O(P/\ell)`$, including every $`j=O(\log\ell)`$. When $`2^{k-j}\le h`$, the best post hoc answer is exactly $`2^j`$ from a single visit. Counting complete words gives $`2^k`$ automatically. Neither conclusion constrains a hypothetical separator with an unbounded saving. A proof that conditions on such a saving need not handle this example.

## The score and the list

For a particular list, let $`n_u`$ count the visits with $j$-bit prefix $u$. Flatten any weighted sum of shorter prefix indicators, including overlaps, to one value $`g_u\ge0`$ per bin. Then

```math
 \frac{\sum_u n_u g_u}{2^{-j}\sum_u g_u}
 \le 2^j \max_u n_u . \qquad (2)
```

A unit weight on a busiest bin attains equality. This optimization allows the weights to use the entire list. For $`m+1=2^r`$ equally spaced words with $`k-r`$ trailing zeros in descending order, $`n_u=2^{r-j}`$ if $`j\le r`$, so every score gives the plain count. A circuit need not give that exact list. What sustains the obstruction here is a **minimum spacing forced by block hardness**. Arbitrary strict descent by itself gives only spacing one.

## A fixed separator with an ordered rank selector

Use the same labelled host, constants, split trees, requests and matching as the brief at `c060812c806717c8acbca153a2de1d39121b3dfc`, with $P=16v$ and the singleton charge on the first core vertex. Accept above any coherent address row and reject below any common two-entry edge tables satisfying the local parity checks. There is no error, randomness at evaluation or requirement in the gap. Count binary AND, binary OR and unary NOT gates once physically, including complements and shared gates. Wires, fan-out, constants, inputs and depth are free.

Use the [32-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) and [reviewed interval circuit](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) at the same pin. The groups have bounded size. The number $D$ of crossing incidences satisfies $`D\le0.0009v`$ eventually and $`D=\Omega(P)`$ by connectivity and the bounded group size. For a host word $z$ let $`Z_b(z)`$ list the crossing strings at group $b$ admitting an internal completion with all tuples present. Put $`A_b(z)=\mathrm{aff}_{\mathbb F_2} Z_b(z)`$ with empty hull for the empty list. Define

```math
 r(z)=\sum_b\dim A_b(z),\qquad
 S(z)=\{y:\ y|_b\in A_b(z)\text{ for every }b\}.
```

Here $y$ gives one common bit per crossing edge, and empty lists score zero. Each list, its hull and $S$ grow by inclusion with $z$. For any fixed $y$, membership in $S$ costs at most $CP$ **monotone** binary gates, with $C$ constant. Enumerate the internal completions for the list bits, then OR over subsets whose affine hull contains the specified local string, ANDing their list bits. All local tables have bounded size. Conjoin over the groups. Positives have a common assignment. On negatives the sum of each group's table equations holds on its entire hull, since a two-entry binary table is affine. Summing across groups would cancel every crossing term against odd total charge. Hence $S$ is empty on negatives.

The circuit decides nonemptiness of $S$ using width four. Use $`B=\lceil(D+1)/4\rceil`$, $`k=\lceil\log_2 B\rceil`$, padding unused leaves **on the right**. At each depth negate once the OR of active flags ANDed with the respective rank split tests. Use both polarities to select children. The sole active node and the increasing left-to-right leaf labels give the exact $k$-bit NOT-input word

```math
 p(z)=\lfloor r(z)/4\rfloor . \qquad (3)
```

Keep the flag wiring, including the left branches, so the NOTs depend successively on each other. All topological orders read them in this order. The shared start selected by these flags feeds all recursive hyperplane restrictions. The [rank recurrence](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem) replaces negative local tests by one shared call per test with width decreased by one. Each positive-width call uses $`O(P^3)`$ other gates, width zero uses $`O(P^2)`$, and there are $`O(P)`$ children per call. This gives $`O(P^6)`$ including the selector. Since $`B\le P/2^{16}`$, the stated NOT budget follows. No estimates on monotone hardness are used to build this circuit.

For the version of the test charging the **actual** $s$, specify the usual triangular prefix threshold table on the $D$ unary local dimension bits. It uses $`O(P^2)`$ binary gates. Already the split near the middle of the padded tree tests rank at $`4\cdot 2^{k-1}`$. To see a threshold with both sides of linear size, take the left child's split at $`4\cdot 2^{k-2}`$ for sufficiently large $k$. It lies between $`D/4`$ and $`(D+1)/2`$ up to a constant. Its table cone uses $`\Omega(D^2)`$ distinct cells, by the two predecessors at thresholds $a$ and $a-1$ for each interior threshold $a$. Thus this implementation has $`s=\Omega(P^2)`$. The proof for blocks hard at $`P^8`$ needs no lower bound on the implementation size.

## Why every fresh minimum is far away

Fix one substitution by positive wires and constants into the physical ports realizing the conjunction of $m$ independent promised tasks. All-positive completions must be host positives and any required negative completion a host negative. Each block has positive top and admits no monotone binary separator of size at most $s$ on the chosen positive and negative sets. Copies may be different. Repeated wires and unused variables are allowed.

At any step freeze earlier saved positives and later tops. Let $z$ be the current image with the active block at top. Every image $x$ from a positive in this block satisfies $`x\le z`$ and has $`S(x)\ne\varnothing`$. Then

```math
 \frac{|S(x)|}{|S(z)|}\ \ge\ 2^{-(r(z)-r(x))}. \qquad (4)
```

Indeed, inside each nonempty $`A_b(z)`$, the subspace $`A_b(x)`$ is cut out by as many additional affine equations as the dimension drop. Pull them back along the crossing restrictions. On the affine space $S(z)$ these equations remain consistent, since $S(x)$ is nonempty. Each halves the number of solutions at worst. Dependencies and repeated crossing coordinates only help.

Suppose every positive has loss at most $`d=\lfloor\ell/2\rfloor`$. At most $d$ groups change hull, since proper inclusion of nonempty affine spaces costs at least one dimension. A changed group and its new hull have at most $`C'P`$ descriptions for a fixed constant $C'$. List the changes with padding. There are at most $`(1+C'P)^d`$ possibilities for $S(x)$, even if the number of logical variables is unbounded.

Sample $`N=2^d(1+\lceil d\log_2(1+C'P)\rceil)`$ independent uniform elements of $S(z)$. Each $S(x)$ is missed with probability at most $`(1-2^{-d})^N\le 2^{-N/2^d}`$ by (4). The union bound is less than one. Hardwire a successful list. OR its membership tests on the active input. This accepts every positive, rejects every negative by emptiness, and costs at most

```math
 N(CP+1)=O(P^{3/2}\ell^2)=o(P^2).
```

All exterior settings are constants and the projection uses wires. This would separate the active task within its forbidden budget. Thus some positive loses at least $d+1$ in rank. By (3), minimizing the transcript loses at least $`h=\lfloor(d+1)/4\rfloor`$ in its integer value, regardless of which minimizer is saved. The argument restarts at the actual new top of the next step. There is no average over sequences or choice of a new map.

Each $j$-bit bin spans $`2^{k-j}-1`$ integer units. A descending list with spacing $h$ has at most $`1+\lfloor(2^{k-j}-1)/h\rfloor`$ visits there. This and (2) prove (1).

## What a certificate would have to do

For any circuit, a sufficient input is a **single** eligible product and a guarantee that at least $L$ selected positives share a $j$-bit prefix. Its indicator gives $`W=2^{-j}`$ and $`\alpha=L/(m+1)`$. By (2) this is also necessary up to the target factor for the entire class of short scores. A guarantee of $L$ visits to a union of $b$ bins buys $`2^j L/b`$. One way to supply a common prefix is to pin whole blocks to legal positives, forcing the first $j$ answers successively on all remaining product positives. If $M$ blocks were available and at most $c$ distinct blocks were consumed, use $`m=M-c`$ free blocks (discard excess by positive settings) and $L=m+1$. Negative answers can leave that prefix as in the [guard proof](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md). The guard uses $s-k$ cut binary gates and at most $k$ new binary gates. A typical-input guarantee alone gives no such $L$.

For $`2^j\asymp\ell`$ and $`M\asymp P/\ell`$, keeping a constant fraction with a common prefix would give $`2^k=\Omega(P)`$. On this implementation (1) forces $`m+1=O(1+P/(2^j\ell))`$ after any such fixing. Thus a universal certificate of that size is false. For a lower target $`P/\ell^\beta`$ with $`\beta\lt1`$, even partial coverage needs $`\max_u n_u=\Omega(P/(2^j\ell^\beta))`$. A proof must use further hypotheses, change the certified set of words or go beyond short prefixes. The obstruction concerns the stipulated **minima**, not all ways of finding strictly descending words. It proves neither optimality of the selector nor an improved bound on $`K_8`$.

## Scope and replay

This is a hand derivation, pending independent review. All earlier local files linked above are used at the brief's revision. The sampling step is elementary, as in the binary case of [Bishnoi, D'haeseleer, Gijswijt and Potukuchi, section 3, page 11](https://arxiv.org/pdf/2301.09457v3#page=11). We count only hull configurations below one fixed positive top. Priority is open.

Run `python3 -B check.py` here. The three-group crossing test counts 12,297 live nested hull systems including 11,572 strict losses and 2,638 tight strict instances of (4). It checks 2,657 union bounds using integer counts. All 328,747 nonempty descending list and depth pairs through four bits pass (1) with their actual minimum spacing in place of $h$, as do 6,112 interval roundings for the spacing step. These finite controls do not instantiate the asymptotic host or establish block hardness.
