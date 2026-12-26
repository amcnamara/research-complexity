# The first separating width and the worst case in clause count

Use the [exact endpoint rules](replay.md#conventions) with all assignments and any violated clause index as the source answer. Denote the optimal costs with separate bits and whole values by $B$ and $H$ respectively, counting an additive one and taking logarithms to base two. Let $M$ be the number of clauses and $s$ the fewest forming an unsatisfiable subformula. This is a nonuniform complexity comparison. A smallest subformula, if used, is fixed before seeing the input. The claims hold for both the line and the square grid.

* At width at most two, $`H,B=\Theta(1+\log s)`$. There is no asymptotic loss.
* At any fixed width, $`B=O(\sqrt s)`$ and $`H=O(\min(s,B^2))`$. Thus the ratio $H/B$ is at most $`O(\sqrt s)`$.
* Already at width three with every variable occurring exactly four times, there are families with $`s=\Theta(M)`$, $`H=\Theta(M)`$ and $`B=\Theta(\sqrt M)`$. They have a linear number of variables. They also require linear **real degree** for signed identities, regardless of size.

This gives a self-contained control for [the separation on the three blocks](pyramid.md). Its proof needs no count or product estimate. The two conventions always refer to the same formula and the same answer set. At the separating optima we can require that every valid answer actually occur.

## General upper and lower tests

The union of all indices ever returned at decoder leaves forms an unsatisfiable subformula. Every assignment has some legal endpoint and its decoded clause is false. With $m$ sites and decoder depth $g$ this gives
```math
s\le m 2^g . \qquad (6)
```
Extraneous invalid indices can be dropped. If one requires full image equality on each input, replace $s$ in (6) by the number of non-tautological clauses, since each one can fail somewhere.

In width two take a smallest unsatisfiable subformula. An empty clause ends the problem. Otherwise use the [implication characterization of Aspvall, Plass and Tarjan, Theorem 1](https://mathweb.ucsd.edu/~sbuss/CourseWeb/Math268_2007WS/2SAT.pdf#page=2). Each binary clause gives the implications from the complement of each literal to the other, repeating a literal for a unit. Some variable and its negation are mutually reachable. Indeed if all complementary literals lie in distinct strong components, choose the later one in a topological order to be true. Each implication and its contrapositive rule out a true-to-false edge, so all clauses would hold. Choose simple paths between the two literals in both directions. Each has length at most $4s$.

Read that variable and select the path starting true and ending false. Query the midpoint and keep a half with the same boundary values, until one implication remains. Its clause fails. With a fixed source and sink this needs only a sink decoder of depth $`O(1+\log s)`$, proving the first claim with (6). For full image equality add [one gated pair](replay.md#construction) per non-tautological clause. This matches the corresponding modification of (6).

**Batches of clauses.** More generally fix a width bound $`w\ge1`$ and take pointer-bit allowance $`d\ge1`$ and decoder allowance $`0\le g\le d`$. We can achieve
```math
1+\log m=O_w\left(1+s/d+\log^+(s/(g+1))\right). \qquad (7)
```
Here $`\log^+ z=\max(0,\log z)`$. If $`d\lt w`$, ask separately for each bit in the $s$ clauses and give a fixed answer per completed history. Otherwise partition the list into batches of size at most $`a=\min(s,\lfloor d/w\rfloor)`$. In order, test whether any clause of the batch fails. Stop at the first yes. Each such question takes at most $wa$ bit queries, even on an assignment with many local failures. Halve that batch by the same test until at most $`b=\min(a,\max(1,\lfloor g/w\rfloor))`$ clauses remain. The number of questions is at most $`\lceil s/a\rceil+\lceil\log(a/b)\rceil`$. For $`g\ge w`$ rescan this last group in one decoder. Otherwise it is a singleton and the proposed history determines the answer. With $`b=\Omega_w(\min(s,g+1))`$, [replay of the stored prefix](replay.md#construction) gives (7).

Taking $`d=\lceil\sqrt s\rceil`$ suffices even with $g=0$. A single decoder can instead read all $ws$ bits. Concatenating the trees for one pointer takes at most $`\lceil\log(m+1)\rceil d`$ queries. Together these prove the second claim, including the ratio bound by $`\min(s/B,B)\le\sqrt s`$. For full image equality replace $s$ in the upper bounds by the number of non-tautological clauses and use the extra pairs at the optima. Equation (7) itself uses ordinary decoding.

The batch argument also works for any known list covering the input with answer predicates of bounded decision-tree depth. A list of all violated-clause candidates costs $M$ here. On the three blocks $M$ grows cubically in the parameter while the [pyramid protocol](pyramid.md#the-upper-bound-uses-one-block) only spends a linear total along its simple walk. Thus the general bound in $M$ alone would miss the requested scale there.

## Width three requires the full loss

Linear degree for parity on expanders is classical. See [Grigoriev, Theorem 1](https://logic.pdmi.ras.ru/~grigorev/pub/thue_tseitin_2columns.pdf#page=3) for Nullstellensatz and [Buss, Grigoriev, Impagliazzo and Pitassi, Theorem 8](https://logic.pdmi.ras.ru/~grigorev/pub/binomial_journal1.pdf#page=12) for polynomial calculus on the sign equations. We give the direct calculation for our clause and degree conventions. It adapts the [permutation and cut argument](../ge-synth-intersection/scale.md) at `70665e01efc6b4883750f64eb64cab94b116ba8e`. Only existence of a graph at each sufficiently large parameter is used.

### A cubic graph

On $h$ vertices take eight independent permutations and one fixed spanning cycle. Each permutation contributes one directed edge from each vertex to its image. Orient the cycle consistently as well. Count crossings in either direction with multiplicity. Some choice has **no** cut of at most $`D=\lfloor h/1024\rfloor`$ edges with both shores of size at least $h/3$. For a fixed shore of size $`h/3\le j\le 2h/3`$, its image under a uniform permutation is a uniform set of size $j$. The probability that at most $D$ of its vertices leave is
```math
\frac{\sum_{i=0}^D\binom ji\binom{h-j}i}{\binom hj}
\le (D+1)(eh/D)^{2D}2^{-h/3}\le 2^{-h/4}
```
for large $h$. The denominator bound uses $`k=\min(j,h-j)`$ and $`\binom hk\ge(h/k)^k`$. For the last estimate $`(2/1024)\log_2(1024e)\lt 1/12`$. A small cut implies this event for every permutation, so the union bound over at most $`2^h`$ shores works.

Replace each original vertex by a cycle of 18 ports, one for each incidence. Attach each old edge between its two ports and forget directions. Even a loop uses two distinct ports. The resulting connected cubic graph has $18h$ vertices and $27h$ edges. Parallel edges are distinct variables. Mark one representative per cycle.

Every cut of size at most $`p=\lfloor h/32768\rfloor`$ has a shore with fewer than $h/3$ representatives. Indeed at most $p$ cycles are split. Rounding each to its representative gives a cut of at most $`p+18p\le D`$ in the original graph without changing the representative counts. Connectivity ensures that the set of cut edges determines the shores up to complementation. Thus for each small cut there is a unique such shore.

### Testing a signed identity

Let each edge have an input bit. At vertex $v$ require the product of signs $`(-1)^{x_e}`$ on its three incident edges to equal $`\sigma_v`$, where exactly one vertex has sign $-1$ and the others have sign one. Multiplying all equations gives a contradiction. Include one clause for each forbidden local pattern. There are four per vertex, each on three distinct variables, so $M=72h$. Each variable occurs eight times. All stars are distinct since the graph is connected with more than two vertices.

Use the real character basis $`\chi_S=\prod_{e\in S}(-1)^{x_e}`$. Define a linear functional on these basis elements by zero except on edge cuts $S$ of size at most $p$. There use
```math
\Lambda(\chi_S)=\prod_{v\in U}\sigma_v,
```
where $U$ is the unique shore with fewer than $h/3$ representatives. In particular $`\Lambda(1)=1`$.

Let $W$ be the indicator of any refinement of a violation at $v$, fixing a set $T$ of at most $p$ variables. This includes the entire star $A$ at $v$. In the character expansion of $W$, every support $S$ and its symmetric difference with $A$ are contained in $T$. Toggling $A$ preserves cut membership because it is itself a cut. For a cut it toggles vertex $v$ in the selected shore. This changes the number of representatives by at most one, keeping it below half for large $h$. Consequently the selected shore stays the toggled one. Thus
```math
\Lambda(\chi_A W)=\sigma_v\Lambda(W).
```
But $`\chi_A W=-\sigma_v W`$ pointwise. Hence $`\Lambda(W)=0`$, precluding any real identity of full degree at most $p$ in violation refinements. This also rules out real identities with ordinary polynomial multipliers at that degree, by expanding the multipliers. It uses no lower bound on coefficient mass.

The [four-pointer charge](pyramid.md#two-lower-bounds) yields an identity of full degree at most $`4D_{\mathrm{ptr}}+g`$, where $`D_{\mathrm{ptr}}`$ is whole-pointer depth. The decoder scan yields degree at most $m(g+3)$. Hence
```math
4D_{\mathrm{ptr}}+g\gt p,\qquad m(g+3)\gt p. \qquad (8)
```
This forces linear whole-pointer cost. Since $`D_{\mathrm{ptr}}\le d\lceil\log(m+1)\rceil`$ for bits, (8) matches (7) with $s$ replaced by $M$ throughout the range $`1\le d,\ 0\le g\le d`$. Also $`s=\Omega(M)`$, since a tree reading at most $3s$ variables gives an identity of at most that degree. In particular there can be no general passage from **bit** depth $d$ to unary degree $O(d)$, even allowing arbitrary proof size.

### Keeping exactly four occurrences

Apply just the relay and filling steps of [UNARY's construction](../ge-unary-three/four.md#relays-and-exactly-three-literals) at `3196cb25c9e761a94437950b8a624065cbcce549` to the eight appearances of each edge. No XOR or split is needed. For clarity, the following counts use their [Berman, Karpinski and Scott enforcer](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3).

* Use nine relays $`r_0,\ldots,r_8`$ and eight leaves $`p_1,\ldots,p_8`$, one per old occurrence. Enforce each triangle $`r_{i-1}\to p_i\to r_i\to r_{i-1}`$. Each implication $`u\to v`$ uses $`\neg u\lor v\lor\neg t`$ and six forcing clauses with five private variables including $t$. These five occur $4,4,4,3,4$ times respectively in the seven clauses. Each triangle gives two appearances per vertex. Both end relays have two missing occurrences apiece. Each leaf needs one more after its use in the original clause. The 24 enforcers each need one. Thus there are 36 missing occurrences per old variable.
* For each missing occurrence of $x$ take fresh $a,b,c,d,e$, add $`x\lor a\lor b`$, and form six positive triples using one from $a,b$ and two from $c,d,e$. All fresh variables have exactly four appearances. This gives $`9+8+24\cdot5+36\cdot5=317`$ variables per old edge. Every clause still has exactly three distinct variables. Private clauses are distinct, and the replacement of each original clause uses its own leaves.

Identify each relay and leaf with its old edge bit and set all private variables to one. Every auxiliary clause is then satisfied for every assignment to the old bits, and each copied clause becomes the original one. An identity on the new inputs projects to an identity on the old inputs at no increase of full degree, since a cube becomes a cube or zero. This proves (8) on the new formula for the same $p$, still linear in the new clause count. For the upper bound use the batch tests on **all new clauses**, including every auxiliary failure. There is no promise of copy consistency in either direction. Extra gated pairs give the full image at both optima. Four occurrences per variable are minimal as a maximum for unsatisfiability under this exact clause convention, by [the Hall argument](../ge-unary-three/four.md).

## Finite control

Run `python3 -B width.py` in this directory. [The test](width.py) uses the complete bipartite graph with three vertices per side and tests degree four. It checks the character calculation on all 312 violation refinements through that degree, checks the exact projection and incidence counts of 3,804 final clauses on 2,853 variables, and tests the batch procedure 18,432 times across all original inputs. The finite example only tests the local identities and accounting. The graph existence argument and asymptotic bounds are hand proofs.
