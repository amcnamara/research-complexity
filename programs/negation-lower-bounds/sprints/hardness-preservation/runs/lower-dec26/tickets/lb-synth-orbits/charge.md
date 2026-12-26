# Edge growth for many terms per output

**Transfer for the two matching sources.** The [supervisor's rectangle comparison](https://github.com/amcnamara/research-complexity/blob/8cc8a541c0bb510a89a6cb15ddc61f6bbb54e16d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/rectangle-cuts.md) charges a selected term for each active output and gets a denominator proportional to $T2^T$ for $T$ alternatives. The [direct clique comparison](growth.md) uses individual wires but allows general colour parameters. For the [plant against pairs](pair.md) and [GLOBAL's balanced rectangle](https://github.com/amcnamara/research-complexity/blob/9c86d220d4322ead1058b9b47dea084b0457990f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#a-balanced-pair-of-orbits-from-matching) the following argument charges the chance that **one distinguished missing pair** blocks an output. It handles many more alternatives.

## Claim

Use a common map from the source to a graph on $v$ vertices with $`N=\binom v2`$ edge coordinates. Each output edge is an OR of at most $T$ conjunctions of positive source bits. Allow constants, arbitrary lengths, repeated bits and shared computations. The same map must send **every** plant to a yes and **every** negative to a no for HALF-CLIQUE. The argument needs only an increasing target. Use either row of this table, always taking the uniform laws for counting.

| Source | Plant | Negative | $B$ |
|---|---|---|---|
| All pairs on $2h$ vertices | Clique on $h+1$ vertices | Complement of a perfect matching | $`\binom{2h}{h+1}`$ |
| Board of side $2h-1$ | $h$ by $h$ rectangle | Complement of a permutation matrix | $`\binom{2h-1}h`$ |

Fix $`0\le\nu\lt1/2`$, $`1\le T\le 2^{h^\nu}`$ and assume $`B\ge4NT`$. Let $Y,Z$ be the expected output edge counts for the plant and the negative. For sufficiently large $h$,

```math
Z-Y\ \ge\ \Omega_\nu\left(\frac{h^2}{1+\log^4(2hT)/h}\right).
\qquad (13)
```

In particular $`T\le 2^{h^{1/4}}`$ still gives quadratic growth. Any fixed polynomial in $h$ fits eventually. For each fixed $`\nu\lt1/2`$ this gives at least order $`h^{\min(2,\,3-4\nu)}`$ for $`\nu\gt0`$, always superlinear. The proof pays nothing for evaluating the map. Transferring **hardness** through the map requires price for the actual shared gates or, crudely, $O(NTh^2)$ binary gates.

The same conclusion holds for fixed edge counts of target orbits when every planted image contains a member of the yes orbit and every negative image is contained in a member of the no orbit. Thinning yes and enlarging no only increase the difference. These inclusions remove any need for uniformity of the actual source gap witnesses.

## One collision

Write $M$ for a uniform missing matching, $Q$ for its complement, and choose $e$ uniformly in $M$. For the clique plant take both ends of $e$ and one uniform endpoint independently from each other pair. For the board take both ends of $e$, the rows of a uniform $h-1$ other pairs and the columns of the rest. In either case the resulting plant $P$ is uniform and

```math
P\cap M=\{e\}.
```

Conditional on $P$, $e$ is uniform on its cells by symmetry. Conditional on $M$, $e$ is uniform on its missing pairs by construction. Both conditionings will matter.

Remove terms that never pass a plant. Remove also every term using all $h+1$ plant vertices in the clique case or all $h$ rows or all $h$ columns in the board case. Such a term passes a uniform plant with probability at most $1/B$. Thus the expected number of lost output ones on plants is at most $`\epsilon=NT/B\le1/4`$. The negative output only decreases. For each trimmed edge function $f$ put

```math
p=\Pr[f(P)=1],\quad q=\Pr[f(Q)=1],\quad
\mu=\Pr[f(P)=1,\ f(Q)=0].
```

Except on plants of probability at most $`\epsilon`$, the trimmed positive image is unchanged. It cannot be contained in the trimmed negative image. Hence $`\sum_f\mu\ge1-\epsilon`$, counting edges with multiplicity.

Write $m$ for the number of vertices used by a term, or the larger of the numbers of rows and columns on a board. Put

```math
L=\lceil40\log_2(2hT)\rceil,\quad
\rho=L^2/h,\quad J=\lfloor h/4\rfloor,\quad
D=\left\lceil\frac8{1-2\nu}\right\rceil .
```

A term is short when $`m\le L`$. For all large $h$ we have $`D\lt J`$, $`(4\rho)^D\le h^{-4}`$ and $`N\rho^J=o(1)`$. The last fact uses $`N\le B\le 4^h`$. All estimates below are uniform over allowed $T$.

We will prove with $`C=C_0(h^{-2}+L^4h^{-3})`$ for a sufficiently large constant $C_0$ depending only on $`\nu`$ that

```math
\mu\le C(q-p)+2\rho^J.
\qquad (14)
```

The constant functions satisfy this immediately.

## Long terms alone

For a remaining term $U$ write $p_U,q_U$ for its two success probabilities. The plant probability is at most $`(2/3)^m`$ for large $h$. On the clique source the negative contains the term whenever all $m$ vertices come from distinct pairs of $M$. Thus

```math
\frac{q_U}{p_U}\ge
\frac{2^m\binom hm}{\binom{h+1}m}
=2^m\frac{h+1-m}{h+1}
\ge\frac{2^m}{m+1}.
```

For the board, put $r=2h-1$ and suppose $U$ uses $m$ rows and $j\le m$ columns, transposing if needed. It suffices to miss their whole box. Since $m\le h-1$,

```math
\frac{q_U}{p_U}\ge
\frac{\binom rm}{\binom hm}\frac{\binom{r-m}j}{\binom hj}
\ge(3/2)^m.
```

These are counts of full promises. The second is [the rectangle estimate (3)](https://github.com/amcnamara/research-complexity/blob/8cc8a541c0bb510a89a6cb15ddc61f6bbb54e16d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/rectangle-cuts.md#from-selected-cells-to-a-difference-of-means). For $`m\gt L`$ both bounds exceed $T(1+m^2)$. If all terms are long, $q$ dominates $`\sum_U q_U/T`$, and $p$ is at most $`\sum_U p_U`$. Hence $`q-p\ge\sum_U m_U^2 p_U`$. Any term that passes $P$ but fails $Q$ must use $e$. Given $P$ this has probability at most $`2m_U^2/h^2`$ for a passing term. Summing proves (14).

## Exposing a short term at a time

Suppose a short term exists. Consider a tree whose node records $j$ disjoint pairs already required to be in $M$. At the node choose one short term avoiding those pairs, if available, by a fixed rule. In order for $Q$ to fail that term, some new pair of $M$ must hit it. Branch over its at most $L^2$ compatible cells, requiring the chosen cell to occur. For $`j\lt J`$, conditional on the node's specified pairs, each possible new pair has probability at most $1/h$. The remaining denominators are $2h-2j-1$ on the clique source and $2h-1-j$ on the board. The total mass of all compatible paths to depth $i\le J$ is at most $`\rho^i`$ by iteration. This union bound conditions only on specified pairs. There is no conditioning on the failure of earlier alternatives.

### When almost every plant passes

Put $a=1-p$ and $`a_0=4^{-D}/2`$. Suppose $`a\le a_0`$. At any node with $j\lt J$ and $`a\le4^{-j}/2`$, there is still an available short term.

Indeed forbid one designated endpoint of each specified pair on the plant, choosing the row on the board. The probability is at least $4^{-j}$ by sequential sampling. Conditional on avoiding them the chance of passing $f$ is at least $1/2$. Each term of parameter $m$ still has probability at most $`(2/3)^m`$. For $`h\ge6`$, use $`(h+1)/(2h-j)\le2/3`$ or $`h/(2h-1-j)\le2/3`$, respectively. All the long terms together have conditional probability at most $`T(2/3)^L\le h^{-4}`$. Thus a short term passes on some such plant and avoids the specified pairs.

Take the largest $`i\le J`$ with $`a\le4^{-(i-1)}/2`$. We have $`i\ge D`$. Failure of $Q$ forces a compatible path to depth $i$, so $`b=1-q\le\rho^i`$. If $`i\lt J`$ then $`a\gt4^{-i}/2`$ and $`b\le2(4\rho)^i a\le2h^{-4}a`$. If $i=J$ use $`b\le\rho^J`$. Since $`\mu\le b`$, $`h^{-2}\le C\le1`$ eventually and $q-p=a-b$, both cases give (14).

### All other short-term outputs

Now $`a\gt a_0`$. One short term gives $`1-q\le\rho`$ by a union bound. Hence $`q-p\ge a_0/2`$ eventually. We need an absolute bound on $`\mu`$. We may discard the case in which a long term passes $P$, costing at most $`h^{-4}`$. Thus some short term must pass $P$.

On failure of $Q$, the tree can continue until its specified pairs hit **every short term**, or reach depth $D$, the latter costing at most $`\rho^D`$. If a hitting leaf at depth below $D$ exists, fix one of least depth, breaking ties using only $M$. Its set of pairs must contain $e$, since it hits the short term passing $P$.

* For a leaf of depth one, $e$ belongs to the intersection $F$ of **all** short terms. In particular $F$ is contained in $P$. If it uses parameter $m$ then $`|F|\le m^2`$ and $`\Pr[F\subseteq P]\le(2/3)^m`$. Conditioning on $P$ bounds this contribution by $`2m^2(2/3)^m/h^2\le60/h^2`$. The empty intersection contributes zero.
* Depth at least two requires a compatible path to depth two, costing at most $`\rho^2`$. Given $M$, the selected leaf of depth below $D$ contains at most $D$ pairs. The chance that $e$ belongs to it is at most $D/h$. This uses the other conditioning.

Together the cost is at most $`h^{-4}+\rho^D+60/h^2+D\rho^2/h`$. This proves (14). Charging the whole first term instead would lose a factor as large as $L^2$ even for one common blocking cell.

## Summation and scope

Summing (14) gives $`1-\epsilon\le C(Z-Y+\epsilon)+2N\rho^J`$, proving (13). The claim needs the full promise and a common map. The output functions can be implemented in any fashion if they admit the stated disjunctive normal forms. No bound on arbitrary positive maps follows.

If the source supports a gap below one at price $2N^2$, then eventually $`B\ge4NT`$. Otherwise $`2^{h-1}\le B\lt4N2^{h^\nu}`$ implies $`h=O(\log N)`$. Both sources have exact separators of price $O(Bh^2)$, which in that case is at most $`N^{1+o(1)}`$. On the clique source enumerate all plants. On the board enumerate all $h$-row sets, count all-one columns on those rows and test for at least $h$. The price contradicts the gap, also excluding bounded $h$. Hence $`h=\Omega(\log N)`$.

In a single-orbit list with test price at least $2N^2$ and gaps below one, every link has nondecreasing weight. Thus maps as above with one fixed $`\nu\lt1/2`$ can provide only $`o(N/\log N)`$ forward links. For $`T\le2^{h^{1/4}}`$ this improves to $`O(N/\log^2 N)`$. For mixed lists with the same uniform counting laws on qualifying links the [mean budget](https://github.com/amcnamara/research-complexity/blob/8cc8a541c0bb510a89a6cb15ddc61f6bbb54e16d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/rectangle-cuts.md#what-follows-for-alternating-lists) is $`N+(2K-1)N\delta`$ for $K$ pairs at gap $`\delta`$. The other links cost at worst $`N\delta`$ each by input tests. This extension requires the actual means, for example through common-index mixtures of the uniform comparisons.

## Checks

[Charge.lean](Charge.lean) verifies the distinguished-pair implication, the union bound for trees from local mass budgets, the near-saturation arithmetic and the final finite sum. The source counts, construction of the tree and asymptotics are hand arguments. The four declarations passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`.

[charge.py](charge.py) verifies uniformity and uniqueness by exhausting both couplings through $h=4$, including 705,600 rectangle draws at four. At $h=2$ it tests the hitting-set argument on one or two terms of one or two cells. Across 11,592 comparisons with rejected negatives, 3,600 pass the plant and 2,427 of those use a chosen hitting set of size two. It checks 11,310 parameter pairs for the finite ratios and exclusions starting at $h=6$. The displayed conditional $2/3$ clique estimate would fail at $h=4,j=1$. Run here with [the same Lean setup](cover.md#checks).

```sh
python3 -B charge.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Charge.lean")
```
